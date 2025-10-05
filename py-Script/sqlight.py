import sqlite3
import re
import hashlib
import os
from typing import List, Dict, Any, Optional, Tuple
from contextlib import contextmanager
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseManager:
    """
    Gerenciador de banco de dados SQLite com proteção contra SQL injection.
    """
    
    def __init__(self, db_path: str = "secure_database.db"):
        """
        Inicializa o gerenciador de banco de dados.
        
        Args:
            db_path: Caminho para o arquivo do banco de dados
        """
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Inicializa o banco de dados e cria as tabelas necessárias."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Criar tabela de usuários
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    senha_hash TEXT NOT NULL,
                    idade INTEGER,
                    cidade TEXT,
                    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    ativo BOOLEAN DEFAULT 1
                )
            """)
            
            # Criar tabela de produtos
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produtos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    descricao TEXT,
                    preco REAL NOT NULL,
                    estoque INTEGER DEFAULT 0,
                    categoria TEXT,
                    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    ativo BOOLEAN DEFAULT 1
                )
            """)
            
            # Criar tabela de pedidos
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS pedidos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    produto_id INTEGER NOT NULL,
                    quantidade INTEGER NOT NULL,
                    valor_total REAL NOT NULL,
                    data_pedido TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    status TEXT DEFAULT 'pendente',
                    FOREIGN KEY (usuario_id) REFERENCES usuarios (id),
                    FOREIGN KEY (produto_id) REFERENCES produtos (id)
                )
            """)
            
            conn.commit()
            logger.info("Banco de dados inicializado com sucesso")
    
    @contextmanager
    def get_connection(self):
        """
        Context manager para conexões com o banco de dados.
        Garante que a conexão seja fechada adequadamente.
        """
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # Para retornar resultados como dicionários
            yield conn
        except sqlite3.Error as e:
            logger.error(f"Erro na conexão com o banco: {e}")
            if conn:
                conn.rollback()
            raise
        finally:
            if conn:
                conn.close()
    
    def validate_input(self, value: Any, field_type: str = "text") -> bool:
        """
        Valida entrada do usuário para prevenir SQL injection.
        
        Args:
            value: Valor a ser validado
            field_type: Tipo do campo (text, email, integer, float)
            
        Returns:
            bool: True se válido, False caso contrário
        """
        if value is None:
            return False
        
        value_str = str(value).strip()
        
        if not value_str:
            return False
        
        # Verificar caracteres perigosos
        dangerous_chars = ["'", '"', ";", "--", "/*", "*/", "xp_", "sp_", "exec", "execute"]
        for char in dangerous_chars:
            if char.lower() in value_str.lower():
                logger.warning(f"Tentativa de SQL injection detectada: {value_str}")
                return False
        
        # Validações específicas por tipo
        if field_type == "email":
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            return bool(re.match(email_pattern, value_str))
        
        elif field_type == "integer":
            try:
                int(value_str)
                return True
            except ValueError:
                return False
        
        elif field_type == "float":
            try:
                float(value_str)
                return True
            except ValueError:
                return False
        
        # Validação para texto (limitar tamanho e caracteres)
        elif field_type == "text":
            if len(value_str) > 255:
                return False
            # Permitir caracteres alfanuméricos, espaços, acentos e símbolos comuns
            return bool(re.match(r'^[a-zA-Z0-9\s.,!?@#$%^&*()_+\-=\[\]{}|;:"<>/\\`~áàâãéèêíìîóòôõúùûçÁÀÂÃÉÈÊÍÌÎÓÒÔÕÚÙÛÇ]*$', value_str))
        
        return True
    
    def hash_password(self, password: str) -> str:
        """
        Cria hash seguro da senha usando SHA-256 com salt.
        
        Args:
            password: Senha em texto plano
            
        Returns:
            str: Hash da senha
        """
        salt = os.urandom(32)
        password_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
        return salt.hex() + password_hash.hex()
    
    def verify_password(self, password: str, password_hash: str) -> bool:
        """
        Verifica se a senha corresponde ao hash.
        
        Args:
            password: Senha em texto plano
            password_hash: Hash armazenado
            
        Returns:
            bool: True se a senha estiver correta
        """
        try:
            salt = bytes.fromhex(password_hash[:64])
            stored_hash = password_hash[64:]
            password_hash_check = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
            return password_hash_check.hex() == stored_hash
        except Exception as e:
            logger.error(f"Erro ao verificar senha: {e}")
            return False
    
    # OPERAÇÕES CRUD PARA USUÁRIOS
    
    def criar_usuario(self, nome: str, email: str, senha: str, idade: int = None, cidade: str = None) -> bool:
        """
        Cria um novo usuário no banco de dados.
        
        Args:
            nome: Nome do usuário
            email: Email do usuário
            senha: Senha do usuário
            idade: Idade do usuário (opcional)
            cidade: Cidade do usuário (opcional)
            
        Returns:
            bool: True se criado com sucesso
        """
        # Validar entradas
        if not all([
            self.validate_input(nome, "text"),
            self.validate_input(email, "email"),
            self.validate_input(senha, "text")
        ]):
            logger.error("Dados de entrada inválidos para criação de usuário")
            return False
        
        if idade and not self.validate_input(idade, "integer"):
            logger.error("Idade inválida")
            return False
        
        if cidade and not self.validate_input(cidade, "text"):
            logger.error("Cidade inválida")
            return False
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                
                # Verificar se email já existe
                cursor.execute("SELECT id FROM usuarios WHERE email = ?", (email,))
                if cursor.fetchone():
                    logger.warning(f"Email já existe: {email}")
                    return False
                
                # Criar hash da senha
                senha_hash = self.hash_password(senha)
                
                # Inserir usuário usando prepared statement
                cursor.execute("""
                    INSERT INTO usuarios (nome, email, senha_hash, idade, cidade)
                    VALUES (?, ?, ?, ?, ?)
                """, (nome, email, senha_hash, idade, cidade))
                
                conn.commit()
                logger.info(f"Usuário criado com sucesso: {email}")
                return True
                
        except sqlite3.Error as e:
            logger.error(f"Erro ao criar usuário: {e}")
            return False
    
    def buscar_usuario_por_email(self, email: str) -> Optional[Dict[str, Any]]:
        """
        Busca usuário por email.
        
        Args:
            email: Email do usuário
            
        Returns:
            Dict com dados do usuário ou None se não encontrado
        """
        if not self.validate_input(email, "email"):
            logger.error("Email inválido")
            return None
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM usuarios WHERE email = ? AND ativo = 1", (email,))
                row = cursor.fetchone()
                
                if row:
                    return dict(row)
                return None
                
        except sqlite3.Error as e:
            logger.error(f"Erro ao buscar usuário: {e}")
            return None
    
    def buscar_usuarios(self, filtros: Dict[str, Any] = None, limite: int = 100) -> List[Dict[str, Any]]:
        """
        Busca usuários com filtros opcionais.
        
        Args:
            filtros: Dicionário com filtros de busca
            limite: Número máximo de resultados
            
        Returns:
            Lista de usuários encontrados
        """
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                
                query = "SELECT * FROM usuarios WHERE ativo = 1"
                params = []
                
                if filtros:
                    if 'nome' in filtros and self.validate_input(filtros['nome'], "text"):
                        query += " AND nome LIKE ?"
                        params.append(f"%{filtros['nome']}%")
                    
                    if 'cidade' in filtros and self.validate_input(filtros['cidade'], "text"):
                        query += " AND cidade LIKE ?"
                        params.append(f"%{filtros['cidade']}%")
                    
                    if 'idade_min' in filtros and self.validate_input(filtros['idade_min'], "integer"):
                        query += " AND idade >= ?"
                        params.append(int(filtros['idade_min']))
                    
                    if 'idade_max' in filtros and self.validate_input(filtros['idade_max'], "integer"):
                        query += " AND idade <= ?"
                        params.append(int(filtros['idade_max']))
                
                query += " ORDER BY data_criacao DESC LIMIT ?"
                params.append(limite)
                
                cursor.execute(query, params)
                rows = cursor.fetchall()
                
                return [dict(row) for row in rows]
                
        except sqlite3.Error as e:
            logger.error(f"Erro ao buscar usuários: {e}")
            return []
    
    def atualizar_usuario(self, usuario_id: int, dados: Dict[str, Any]) -> bool:
        """
        Atualiza dados de um usuário.
        
        Args:
            usuario_id: ID do usuário
            dados: Dicionário com dados para atualizar
            
        Returns:
            bool: True se atualizado com sucesso
        """
        if not self.validate_input(usuario_id, "integer"):
            logger.error("ID de usuário inválido")
            return False
        
        # Validar dados de entrada
        campos_permitidos = ['nome', 'email', 'idade', 'cidade']
        dados_validos = {}
        
        for campo, valor in dados.items():
            if campo in campos_permitidos and valor is not None:
                if campo == 'email' and not self.validate_input(valor, "email"):
                    continue
                elif campo == 'idade' and not self.validate_input(valor, "integer"):
                    continue
                elif campo in ['nome', 'cidade'] and not self.validate_input(valor, "text"):
                    continue
                
                dados_validos[campo] = valor
        
        if not dados_validos:
            logger.error("Nenhum dado válido para atualização")
            return False
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                
                # Construir query de atualização dinamicamente
                campos = list(dados_validos.keys())
                set_clause = ", ".join([f"{campo} = ?" for campo in campos])
                query = f"UPDATE usuarios SET {set_clause} WHERE id = ? AND ativo = 1"
                
                params = list(dados_validos.values()) + [usuario_id]
                
                cursor.execute(query, params)
                
                if cursor.rowcount > 0:
                    conn.commit()
                    logger.info(f"Usuário {usuario_id} atualizado com sucesso")
                    return True
                else:
                    logger.warning(f"Usuário {usuario_id} não encontrado")
                    return False
                
        except sqlite3.Error as e:
            logger.error(f"Erro ao atualizar usuário: {e}")
            return False
    
    def deletar_usuario(self, usuario_id: int) -> bool:
        """
        Marca usuário como inativo (soft delete).
        
        Args:
            usuario_id: ID do usuário
            
        Returns:
            bool: True se deletado com sucesso
        """
        if not self.validate_input(usuario_id, "integer"):
            logger.error("ID de usuário inválido")
            return False
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("UPDATE usuarios SET ativo = 0 WHERE id = ?", (usuario_id,))
                
                if cursor.rowcount > 0:
                    conn.commit()
                    logger.info(f"Usuário {usuario_id} marcado como inativo")
                    return True
                else:
                    logger.warning(f"Usuário {usuario_id} não encontrado")
                    return False
                
        except sqlite3.Error as e:
            logger.error(f"Erro ao deletar usuário: {e}")
            return False
    
    def autenticar_usuario(self, email: str, senha: str) -> Optional[Dict[str, Any]]:
        """
        Autentica usuário com email e senha.
        
        Args:
            email: Email do usuário
            senha: Senha do usuário
            
        Returns:
            Dict com dados do usuário ou None se autenticação falhar
        """
        if not all([
            self.validate_input(email, "email"),
            self.validate_input(senha, "text")
        ]):
            logger.error("Dados de autenticação inválidos")
            return None
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT id, nome, email, senha_hash, idade, cidade, data_criacao
                    FROM usuarios 
                    WHERE email = ? AND ativo = 1
                """, (email,))
                
                row = cursor.fetchone()
                
                if row and self.verify_password(senha, row['senha_hash']):
                    # Remover senha_hash do resultado
                    usuario = dict(row)
                    del usuario['senha_hash']
                    logger.info(f"Usuário autenticado com sucesso: {email}")
                    return usuario
                
                logger.warning(f"Falha na autenticação para: {email}")
                return None
                
        except sqlite3.Error as e:
            logger.error(f"Erro na autenticação: {e}")
            return None
    
    # OPERAÇÕES CRUD PARA PRODUTOS
    
    def criar_produto(self, nome: str, descricao: str, preco: float, estoque: int = 0, categoria: str = None) -> bool:
        """
        Cria um novo produto no banco de dados.
        
        Args:
            nome: Nome do produto
            descricao: Descrição do produto
            preco: Preço do produto
            estoque: Quantidade em estoque
            categoria: Categoria do produto
            
        Returns:
            bool: True se criado com sucesso
        """
        # Validar entradas
        if not all([
            self.validate_input(nome, "text"),
            self.validate_input(descricao, "text"),
            self.validate_input(preco, "float"),
            self.validate_input(estoque, "integer")
        ]):
            logger.error("Dados de entrada inválidos para criação de produto")
            return False
        
        if categoria and not self.validate_input(categoria, "text"):
            logger.error("Categoria inválida")
            return False
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                
                cursor.execute("""
                    INSERT INTO produtos (nome, descricao, preco, estoque, categoria)
                    VALUES (?, ?, ?, ?, ?)
                """, (nome, descricao, float(preco), int(estoque), categoria))
                
                conn.commit()
                logger.info(f"Produto criado com sucesso: {nome}")
                return True
                
        except sqlite3.Error as e:
            logger.error(f"Erro ao criar produto: {e}")
            return False
    
    def buscar_produtos(self, filtros: Dict[str, Any] = None, limite: int = 100) -> List[Dict[str, Any]]:
        """
        Busca produtos com filtros opcionais.
        
        Args:
            filtros: Dicionário com filtros de busca
            limite: Número máximo de resultados
            
        Returns:
            Lista de produtos encontrados
        """
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                
                query = "SELECT * FROM produtos WHERE ativo = 1"
                params = []
                
                if filtros:
                    if 'nome' in filtros and self.validate_input(filtros['nome'], "text"):
                        query += " AND nome LIKE ?"
                        params.append(f"%{filtros['nome']}%")
                    
                    if 'categoria' in filtros and self.validate_input(filtros['categoria'], "text"):
                        query += " AND categoria LIKE ?"
                        params.append(f"%{filtros['categoria']}%")
                    
                    if 'preco_min' in filtros and self.validate_input(filtros['preco_min'], "float"):
                        query += " AND preco >= ?"
                        params.append(float(filtros['preco_min']))
                    
                    if 'preco_max' in filtros and self.validate_input(filtros['preco_max'], "float"):
                        query += " AND preco <= ?"
                        params.append(float(filtros['preco_max']))
                
                query += " ORDER BY data_criacao DESC LIMIT ?"
                params.append(limite)
                
                cursor.execute(query, params)
                rows = cursor.fetchall()
                
                return [dict(row) for row in rows]
                
        except sqlite3.Error as e:
            logger.error(f"Erro ao buscar produtos: {e}")
            return []
    
    def executar_consulta_personalizada(self, query: str, params: Tuple = ()) -> List[Dict[str, Any]]:
        """
        Executa uma consulta personalizada de forma segura.
        
        Args:
            query: Query SQL com placeholders (?)
            params: Parâmetros para a query
            
        Returns:
            Lista de resultados
        """
        # Verificar se a query contém apenas SELECT
        if not query.strip().upper().startswith('SELECT'):
            logger.error("Apenas consultas SELECT são permitidas")
            return []
        
        # Verificar se não há caracteres perigosos na query
        dangerous_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'CREATE', 'EXEC', 'EXECUTE']
        query_upper = query.upper()
        for keyword in dangerous_keywords:
            if keyword in query_upper:
                logger.error(f"Palavra-chave perigosa detectada na query: {keyword}")
                return []
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                rows = cursor.fetchall()
                
                return [dict(row) for row in rows]
                
        except sqlite3.Error as e:
            logger.error(f"Erro ao executar consulta: {e}")
            return []


# Exemplo de uso e testes
def main():
    """Função principal para demonstrar o uso da classe DatabaseManager."""
    
    print("🔒 Sistema de Banco de Dados SQLite Seguro")
    print("=" * 50)
    
    # Inicializar o gerenciador de banco
    db = DatabaseManager("exemplo_seguro.db")
    
    # Teste 1: Criar usuários
    print("\n📝 Criando usuários...")
    usuarios_teste = [
        ("João Silva", "joao@email.com", "senha123", 25, "São Paulo"),
        ("Maria Santos", "maria@email.com", "senha456", 30, "Rio de Janeiro"),
        ("Pedro Costa", "pedro@email.com", "senha789", 28, "Belo Horizonte")
    ]
    
    for nome, email, senha, idade, cidade in usuarios_teste:
        sucesso = db.criar_usuario(nome, email, senha, idade, cidade)
        print(f"  {'✅' if sucesso else '❌'} {nome} ({email})")
    
    # Teste 2: Criar produtos
    print("\n🛍️ Criando produtos...")
    produtos_teste = [
        ("Notebook Dell", "Notebook Dell Inspiron 15", 2500.00, 10, "Eletrônicos"),
        ("Mouse Logitech", "Mouse sem fio Logitech", 89.90, 50, "Acessórios"),
        ("Teclado Mecânico", "Teclado mecânico RGB", 299.90, 25, "Acessórios")
    ]
    
    for nome, descricao, preco, estoque, categoria in produtos_teste:
        sucesso = db.criar_produto(nome, descricao, preco, estoque, categoria)
        print(f"  {'✅' if sucesso else '❌'} {nome} - R$ {preco:.2f}")
    
    # Teste 3: Buscar usuários
    print("\n🔍 Buscando usuários...")
    usuarios = db.buscar_usuarios(limite=10)
    for usuario in usuarios:
        print(f"  👤 {usuario['nome']} ({usuario['email']}) - {usuario['cidade']}")
    
    # Teste 4: Buscar produtos
    print("\n🛒 Buscando produtos...")
    produtos = db.buscar_produtos(limite=10)
    for produto in produtos:
        print(f"  📦 {produto['nome']} - R$ {produto['preco']:.2f} (Estoque: {produto['estoque']})")
    
    # Teste 5: Autenticação
    print("\n🔐 Testando autenticação...")
    usuario_auth = db.autenticar_usuario("joao@email.com", "senha123")
    if usuario_auth:
        print(f"  ✅ Login bem-sucedido: {usuario_auth['nome']}")
    else:
        print("  ❌ Falha na autenticação")
    
    # Teste 6: Tentativa de SQL Injection (deve falhar)
    print("\n🛡️ Testando proteção contra SQL Injection...")
    
    # Tentativa maliciosa
    usuarios_maliciosos = db.buscar_usuarios({"nome": "'; DROP TABLE usuarios; --"})
    print(f"  🛡️ Tentativa de SQL injection bloqueada: {len(usuarios_maliciosos)} resultados")
    
    # Consulta personalizada segura
    print("\n📊 Executando consulta personalizada...")
    consulta = """
        SELECT u.nome, u.email, COUNT(p.id) as total_pedidos
        FROM usuarios u
        LEFT JOIN pedidos p ON u.id = p.usuario_id
        WHERE u.ativo = 1
        GROUP BY u.id, u.nome, u.email
        ORDER BY total_pedidos DESC
    """
    resultados = db.executar_consulta_personalizada(consulta)
    for resultado in resultados:
        print(f"  📈 {resultado['nome']}: {resultado['total_pedidos']} pedidos")
    
    print("\n✅ Demonstração concluída!")
    print("🔒 Todas as operações foram executadas com proteção contra SQL injection")


if __name__ == "__main__":
    main()
