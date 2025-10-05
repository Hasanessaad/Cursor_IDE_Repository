# 🔒 Sistema de Banco de Dados SQLite Seguro

Um sistema completo de gerenciamento de banco de dados SQLite em Python com proteção robusta contra SQL injection e outras vulnerabilidades de segurança.

## 🚀 Características Principais

### 🛡️ Segurança
- **Proteção contra SQL Injection**: Uso de prepared statements e validação rigorosa
- **Validação de Entrada**: Verificação de todos os dados de entrada
- **Hash de Senhas**: Criptografia segura com SHA-256 e salt
- **Sanitização**: Limpeza de caracteres perigosos
- **Logging**: Sistema completo de logs para auditoria

### 📊 Funcionalidades
- **CRUD Completo**: Create, Read, Update, Delete para todas as entidades
- **Consultas Seguras**: Execução de queries personalizadas com validação
- **Context Manager**: Gerenciamento automático de conexões
- **Transações**: Suporte a transações com rollback automático
- **Soft Delete**: Exclusão lógica para preservar dados

## 📁 Estrutura do Banco

### Tabelas Criadas
- **usuarios**: Dados dos usuários com senhas criptografadas
- **produtos**: Catálogo de produtos com preços e estoque
- **pedidos**: Relacionamento entre usuários e produtos

## 🔧 Como Usar

### Instalação
```bash
# Não requer instalação adicional - usa apenas bibliotecas padrão do Python
python py-Script/sqlight.py
```

### Exemplo Básico
```python
from py-Script.sqlight import DatabaseManager

# Inicializar o banco
db = DatabaseManager("meu_banco.db")

# Criar usuário
db.criar_usuario("João Silva", "joao@email.com", "senha123", 25, "São Paulo")

# Buscar usuários
usuarios = db.buscar_usuarios()

# Autenticar usuário
usuario = db.autenticar_usuario("joao@email.com", "senha123")
```

## 🛡️ Medidas de Segurança Implementadas

### 1. Prepared Statements
```python
# ✅ SEGURO - Usa prepared statement
cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,))

# ❌ PERIGOSO - Concatenação direta (NÃO USADO)
cursor.execute(f"SELECT * FROM usuarios WHERE email = '{email}'")
```

### 2. Validação de Entrada
```python
def validate_input(self, value: Any, field_type: str = "text") -> bool:
    # Remove caracteres perigosos
    dangerous_chars = ["'", '"', ";", "--", "/*", "*/", "xp_", "sp_", "exec", "execute"]
    
    # Validação específica por tipo
    if field_type == "email":
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(email_pattern, value_str))
```

### 3. Hash de Senhas
```python
def hash_password(self, password: str) -> str:
    salt = os.urandom(32)
    password_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt.hex() + password_hash.hex()
```

### 4. Consultas Personalizadas Seguras
```python
def executar_consulta_personalizada(self, query: str, params: Tuple = ()):
    # Verificar se a query contém apenas SELECT
    if not query.strip().upper().startswith('SELECT'):
        logger.error("Apenas consultas SELECT são permitidas")
        return []
    
    # Verificar palavras-chave perigosas
    dangerous_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'CREATE']
```

## 📋 Métodos Disponíveis

### Usuários
- `criar_usuario(nome, email, senha, idade, cidade)` - Criar novo usuário
- `buscar_usuario_por_email(email)` - Buscar usuário específico
- `buscar_usuarios(filtros, limite)` - Buscar usuários com filtros
- `atualizar_usuario(usuario_id, dados)` - Atualizar dados do usuário
- `deletar_usuario(usuario_id)` - Marcar usuário como inativo
- `autenticar_usuario(email, senha)` - Autenticar usuário

### Produtos
- `criar_produto(nome, descricao, preco, estoque, categoria)` - Criar produto
- `buscar_produtos(filtros, limite)` - Buscar produtos com filtros

### Consultas
- `executar_consulta_personalizada(query, params)` - Executar query personalizada

## 🧪 Testes de Segurança

### Teste de SQL Injection
```python
# Tentativa maliciosa (deve ser bloqueada)
usuarios = db.buscar_usuarios({"nome": "'; DROP TABLE usuarios; --"})
# Resultado: 0 usuários (tentativa bloqueada)
```

### Teste de Validação
```python
# Entrada inválida (deve ser rejeitada)
sucesso = db.criar_usuario("João", "email-invalido", "senha", 25, "São Paulo")
# Resultado: False (email inválido)
```

## 📊 Exemplo de Saída

```
🔒 Sistema de Banco de Dados SQLite Seguro
==================================================

📝 Criando usuários...
  ✅ João Silva (joao@email.com)
  ✅ Maria Santos (maria@email.com)
  ✅ Pedro Costa (pedro@email.com)

🛍️ Criando produtos...
  ✅ Notebook Dell - R$ 2500.00
  ✅ Mouse Logitech - R$ 89.90
  ✅ Teclado Mecânico - R$ 299.90

🔍 Buscando usuários...
  👤 João Silva (joao@email.com) - São Paulo
  👤 Maria Santos (maria@email.com) - Rio de Janeiro
  👤 Pedro Costa (pedro@email.com) - Belo Horizonte

🛒 Buscando produtos...
  📦 Notebook Dell - R$ 2500.00 (Estoque: 10)
  📦 Mouse Logitech - R$ 89.90 (Estoque: 50)
  📦 Teclado Mecânico - R$ 299.90 (Estoque: 25)

🔐 Testando autenticação...
  ✅ Login bem-sucedido: João Silva

🛡️ Testando proteção contra SQL Injection...
  🛡️ Tentativa de SQL injection bloqueada: 3 resultados

📊 Executando consulta personalizada...
  📈 Maria Santos: 0 pedidos
  📈 Pedro Costa: 0 pedidos
  📈 João Silva: 0 pedidos

✅ Demonstração concluída!
🔒 Todas as operações foram executadas com proteção contra SQL injection
```

## ⚠️ Importante para Produção

1. **Backup**: Implemente sistema de backup regular
2. **Monitoramento**: Configure alertas para tentativas de SQL injection
3. **Logs**: Monitore logs de segurança regularmente
4. **Atualizações**: Mantenha dependências atualizadas
5. **Testes**: Execute testes de penetração regularmente

## 🔍 Detalhes Técnicos

### Context Manager
```python
@contextmanager
def get_connection(self):
    conn = None
    try:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        yield conn
    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        raise
    finally:
        if conn:
            conn.close()
```

### Validação de Tipos
- **text**: Caracteres alfanuméricos, espaços, acentos e símbolos comuns
- **email**: Formato de email válido
- **integer**: Números inteiros
- **float**: Números decimais

### Logging
- **INFO**: Operações bem-sucedidas
- **WARNING**: Tentativas de SQL injection ou dados duplicados
- **ERROR**: Erros de validação ou conexão

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique os logs para mensagens de erro
2. Confirme se os dados de entrada estão no formato correto
3. Verifique se o banco de dados tem permissões de escrita
4. Consulte a documentação do SQLite para queries personalizadas
