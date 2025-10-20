"""
Gerenciador de Arquivos Multi-Formato
Lê e escreve arquivos em formatos TXT, JSON e CSV usando funções reutilizáveis.
"""

import json
import csv
import os
from typing import List, Dict, Any, Union, Optional
from pathlib import Path


class GerenciadorArquivos:
    """Classe para gerenciar operações de leitura e escrita em diferentes formatos."""
    
    def __init__(self, diretorio_base: str = "."):
        """
        Inicializa o gerenciador de arquivos.
        
        Args:
            diretorio_base: Diretório base para operações de arquivo
        """
        self.diretorio_base = Path(diretorio_base)
        self.diretorio_base.mkdir(exist_ok=True)
    
    def _validar_arquivo(self, caminho: Union[str, Path]) -> Path:
        """
        Valida e normaliza o caminho do arquivo.
        
        Args:
            caminho: Caminho do arquivo
            
        Returns:
            Path normalizado
            
        Raises:
            ValueError: Se o caminho for inválido
        """
        caminho = Path(caminho)
        if not caminho.is_absolute():
            caminho = self.diretorio_base / caminho
        
        # Cria diretório pai se não existir
        caminho.parent.mkdir(parents=True, exist_ok=True)
        
        return caminho
    
    def _tratar_erro(self, operacao: str, arquivo: Path, erro: Exception) -> None:
        """
        Trata erros de operações de arquivo.
        
        Args:
            operacao: Tipo de operação ('leitura' ou 'escrita')
            arquivo: Caminho do arquivo
            erro: Exceção ocorrida
        """
        print(f"Erro na {operacao} do arquivo '{arquivo}': {erro}")
    
    # ==================== OPERAÇÕES TXT ====================
    
    def ler_txt(self, arquivo: Union[str, Path], encoding: str = 'utf-8') -> Optional[str]:
        """
        Lê conteúdo de um arquivo de texto.
        
        Args:
            arquivo: Caminho do arquivo
            encoding: Codificação do arquivo
            
        Returns:
            Conteúdo do arquivo ou None em caso de erro
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            with open(caminho, 'r', encoding=encoding) as f:
                return f.read()
        except Exception as e:
            self._tratar_erro('leitura', caminho, e)
            return None
    
    def escrever_txt(self, arquivo: Union[str, Path], conteudo: str, 
                    encoding: str = 'utf-8', modo: str = 'w') -> bool:
        """
        Escreve conteúdo em um arquivo de texto.
        
        Args:
            arquivo: Caminho do arquivo
            conteudo: Conteúdo para escrever
            encoding: Codificação do arquivo
            modo: Modo de abertura ('w', 'a', 'x')
            
        Returns:
            True se sucesso, False caso contrário
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            with open(caminho, modo, encoding=encoding) as f:
                f.write(conteudo)
            return True
        except Exception as e:
            self._tratar_erro('escrita', caminho, e)
            return False
    
    def ler_linhas_txt(self, arquivo: Union[str, Path], encoding: str = 'utf-8') -> Optional[List[str]]:
        """
        Lê linhas de um arquivo de texto.
        
        Args:
            arquivo: Caminho do arquivo
            encoding: Codificação do arquivo
            
        Returns:
            Lista de linhas ou None em caso de erro
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            with open(caminho, 'r', encoding=encoding) as f:
                return f.readlines()
        except Exception as e:
            self._tratar_erro('leitura', caminho, e)
            return None
    
    def escrever_linhas_txt(self, arquivo: Union[str, Path], linhas: List[str], 
                           encoding: str = 'utf-8', modo: str = 'w') -> bool:
        """
        Escreve linhas em um arquivo de texto.
        
        Args:
            arquivo: Caminho do arquivo
            linhas: Lista de linhas para escrever
            encoding: Codificação do arquivo
            modo: Modo de abertura
            
        Returns:
            True se sucesso, False caso contrário
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            with open(caminho, modo, encoding=encoding) as f:
                f.writelines(linhas)
            return True
        except Exception as e:
            self._tratar_erro('escrita', caminho, e)
            return False
    
    # ==================== OPERAÇÕES JSON ====================
    
    def ler_json(self, arquivo: Union[str, Path], encoding: str = 'utf-8') -> Optional[Any]:
        """
        Lê dados de um arquivo JSON.
        
        Args:
            arquivo: Caminho do arquivo
            encoding: Codificação do arquivo
            
        Returns:
            Dados JSON ou None em caso de erro
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            with open(caminho, 'r', encoding=encoding) as f:
                return json.load(f)
        except Exception as e:
            self._tratar_erro('leitura', caminho, e)
            return None
    
    def escrever_json(self, arquivo: Union[str, Path], dados: Any, 
                     encoding: str = 'utf-8', indent: int = 2) -> bool:
        """
        Escreve dados em um arquivo JSON.
        
        Args:
            arquivo: Caminho do arquivo
            dados: Dados para escrever
            encoding: Codificação do arquivo
            indent: Indentação para formatação
            
        Returns:
            True se sucesso, False caso contrário
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            with open(caminho, 'w', encoding=encoding) as f:
                json.dump(dados, f, ensure_ascii=False, indent=indent)
            return True
        except Exception as e:
            self._tratar_erro('escrita', caminho, e)
            return False
    
    # ==================== OPERAÇÕES CSV ====================
    
    def ler_csv(self, arquivo: Union[str, Path], encoding: str = 'utf-8', 
                delimiter: str = ',', tem_cabecalho: bool = True) -> Optional[List[Dict[str, str]]]:
        """
        Lê dados de um arquivo CSV.
        
        Args:
            arquivo: Caminho do arquivo
            encoding: Codificação do arquivo
            delimiter: Separador de campos
            tem_cabecalho: Se o arquivo tem cabeçalho
            
        Returns:
            Lista de dicionários com os dados ou None em caso de erro
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            dados = []
            
            with open(caminho, 'r', encoding=encoding, newline='') as f:
                leitor = csv.DictReader(f, delimiter=delimiter) if tem_cabecalho else None
                
                if tem_cabecalho and leitor:
                    for linha in leitor:
                        dados.append(dict(linha))
                else:
                    # Lê sem cabeçalho
                    leitor = csv.reader(f, delimiter=delimiter)
                    for i, linha in enumerate(leitor):
                        dados.append({f'coluna_{j+1}': valor for j, valor in enumerate(linha)})
            
            return dados
        except Exception as e:
            self._tratar_erro('leitura', caminho, e)
            return None
    
    def escrever_csv(self, arquivo: Union[str, Path], dados: List[Dict[str, Any]], 
                    encoding: str = 'utf-8', delimiter: str = ',', 
                    incluir_cabecalho: bool = True) -> bool:
        """
        Escreve dados em um arquivo CSV.
        
        Args:
            arquivo: Caminho do arquivo
            dados: Lista de dicionários com os dados
            encoding: Codificação do arquivo
            delimiter: Separador de campos
            incluir_cabecalho: Se deve incluir cabeçalho
            
        Returns:
            True se sucesso, False caso contrário
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            
            if not dados:
                return False
            
            with open(caminho, 'w', encoding=encoding, newline='') as f:
                campos = list(dados[0].keys())
                escritor = csv.DictWriter(f, fieldnames=campos, delimiter=delimiter)
                
                if incluir_cabecalho:
                    escritor.writeheader()
                
                for linha in dados:
                    escritor.writerow(linha)
            
            return True
        except Exception as e:
            self._tratar_erro('escrita', caminho, e)
            return False
    
    def ler_csv_simples(self, arquivo: Union[str, Path], encoding: str = 'utf-8', 
                       delimiter: str = ',') -> Optional[List[List[str]]]:
        """
        Lê CSV como lista de listas (sem conversão para dicionário).
        
        Args:
            arquivo: Caminho do arquivo
            encoding: Codificação do arquivo
            delimiter: Separador de campos
            
        Returns:
            Lista de listas com os dados ou None em caso de erro
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            dados = []
            
            with open(caminho, 'r', encoding=encoding, newline='') as f:
                leitor = csv.reader(f, delimiter=delimiter)
                for linha in leitor:
                    dados.append(linha)
            
            return dados
        except Exception as e:
            self._tratar_erro('leitura', caminho, e)
            return None
    
    def escrever_csv_simples(self, arquivo: Union[str, Path], dados: List[List[str]], 
                           encoding: str = 'utf-8', delimiter: str = ',') -> bool:
        """
        Escreve CSV como lista de listas.
        
        Args:
            arquivo: Caminho do arquivo
            dados: Lista de listas com os dados
            encoding: Codificação do arquivo
            delimiter: Separador de campos
            
        Returns:
            True se sucesso, False caso contrário
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            
            with open(caminho, 'w', encoding=encoding, newline='') as f:
                escritor = csv.writer(f, delimiter=delimiter)
                for linha in dados:
                    escritor.writerow(linha)
            
            return True
        except Exception as e:
            self._tratar_erro('escrita', caminho, e)
            return False
    
    # ==================== OPERAÇÕES UTILITÁRIAS ====================
    
    def listar_arquivos(self, extensao: Optional[str] = None) -> List[Path]:
        """
        Lista arquivos no diretório base.
        
        Args:
            extensao: Extensão para filtrar (ex: '.txt', '.json')
            
        Returns:
            Lista de caminhos de arquivos
        """
        arquivos = []
        for arquivo in self.diretorio_base.iterdir():
            if arquivo.is_file():
                if extensao is None or arquivo.suffix == extensao:
                    arquivos.append(arquivo)
        return arquivos
    
    def existe_arquivo(self, arquivo: Union[str, Path]) -> bool:
        """
        Verifica se um arquivo existe.
        
        Args:
            arquivo: Caminho do arquivo
            
        Returns:
            True se existe, False caso contrário
        """
        caminho = self._validar_arquivo(arquivo)
        return caminho.exists()
    
    def obter_info_arquivo(self, arquivo: Union[str, Path]) -> Optional[Dict[str, Any]]:
        """
        Obtém informações sobre um arquivo.
        
        Args:
            arquivo: Caminho do arquivo
            
        Returns:
            Dicionário com informações do arquivo ou None
        """
        try:
            caminho = self._validar_arquivo(arquivo)
            if not caminho.exists():
                return None
            
            stat = caminho.stat()
            return {
                'nome': caminho.name,
                'tamanho': stat.st_size,
                'extensao': caminho.suffix,
                'modificado': stat.st_mtime,
                'caminho_completo': str(caminho.absolute())
            }
        except Exception as e:
            print(f"Erro ao obter informações do arquivo: {e}")
            return None


def demonstrar_uso():
    """Demonstra o uso do GerenciadorArquivos."""
    
    print("DEMONSTRAÇÃO - GERENCIADOR DE ARQUIVOS")
    print("="*50)
    
    # Inicializa o gerenciador
    gerenciador = GerenciadorArquivos("arquivos_exemplo")
    
    # ==================== EXEMPLO TXT ====================
    print("\n1. OPERAÇÕES COM ARQUIVOS TXT")
    print("-" * 30)
    
    # Escreve arquivo TXT
    conteudo_txt = """Este é um arquivo de exemplo.
Contém múltiplas linhas.
Demonstra a funcionalidade de escrita e leitura.
"""
    if gerenciador.escrever_txt("exemplo.txt", conteudo_txt):
        print("[OK] Arquivo TXT criado com sucesso")
    
    # Lê arquivo TXT
    conteudo_lido = gerenciador.ler_txt("exemplo.txt")
    if conteudo_lido:
        print("[OK] Conteúdo lido do arquivo TXT:")
        print(conteudo_lido[:100] + "..." if len(conteudo_lido) > 100 else conteudo_lido)
    
    # ==================== EXEMPLO JSON ====================
    print("\n2. OPERAÇÕES COM ARQUIVOS JSON")
    print("-" * 30)
    
    # Dados para JSON
    dados_json = {
        "usuarios": [
            {"id": 1, "nome": "João Silva", "email": "joao@email.com", "idade": 30},
            {"id": 2, "nome": "Maria Santos", "email": "maria@email.com", "idade": 25},
            {"id": 3, "nome": "Pedro Costa", "email": "pedro@email.com", "idade": 35}
        ],
        "configuracoes": {
            "tema": "escuro",
            "idioma": "pt-BR",
            "notificacoes": True
        }
    }
    
    # Escreve arquivo JSON
    if gerenciador.escrever_json("dados.json", dados_json):
        print("[OK] Arquivo JSON criado com sucesso")
    
    # Lê arquivo JSON
    dados_lidos = gerenciador.ler_json("dados.json")
    if dados_lidos:
        print("[OK] Dados lidos do arquivo JSON:")
        print(f"  - {len(dados_lidos['usuarios'])} usuários encontrados")
        print(f"  - Tema configurado: {dados_lidos['configuracoes']['tema']}")
    
    # ==================== EXEMPLO CSV ====================
    print("\n3. OPERAÇÕES COM ARQUIVOS CSV")
    print("-" * 30)
    
    # Dados para CSV
    dados_csv = [
        {"nome": "João Silva", "idade": 30, "cidade": "São Paulo", "salario": 5000},
        {"nome": "Maria Santos", "idade": 25, "cidade": "Rio de Janeiro", "salario": 4500},
        {"nome": "Pedro Costa", "idade": 35, "cidade": "Belo Horizonte", "salario": 6000},
        {"nome": "Ana Oliveira", "idade": 28, "cidade": "Porto Alegre", "salario": 5200}
    ]
    
    # Escreve arquivo CSV
    if gerenciador.escrever_csv("funcionarios.csv", dados_csv):
        print("[OK] Arquivo CSV criado com sucesso")
    
    # Lê arquivo CSV
    dados_lidos_csv = gerenciador.ler_csv("funcionarios.csv")
    if dados_lidos_csv:
        print("[OK] Dados lidos do arquivo CSV:")
        print(f"  - {len(dados_lidos_csv)} funcionários encontrados")
        print("  - Primeiro funcionário:", dados_lidos_csv[0]['nome'])
    
    # ==================== OPERAÇÕES UTILITÁRIAS ====================
    print("\n4. OPERAÇÕES UTILITÁRIAS")
    print("-" * 30)
    
    # Lista arquivos
    arquivos = gerenciador.listar_arquivos()
    print(f"[OK] {len(arquivos)} arquivos encontrados no diretório:")
    for arquivo in arquivos:
        print(f"  - {arquivo.name}")
    
    # Informações de arquivo
    info = gerenciador.obter_info_arquivo("dados.json")
    if info:
        print(f"[OK] Informações do arquivo dados.json:")
        print(f"  - Tamanho: {info['tamanho']} bytes")
        print(f"  - Extensão: {info['extensao']}")
    
    # ==================== EXEMPLO DE CONVERSÃO ====================
    print("\n5. CONVERSÃO ENTRE FORMATOS")
    print("-" * 30)
    
    # Converte CSV para JSON
    if dados_lidos_csv:
        dados_convertidos = {
            "funcionarios": dados_lidos_csv,
            "total": len(dados_lidos_csv),
            "salario_medio": sum(float(f['salario']) for f in dados_lidos_csv) / len(dados_lidos_csv)
        }
        
        if gerenciador.escrever_json("funcionarios_convertido.json", dados_convertidos):
            print("[OK] CSV convertido para JSON com sucesso")
    
    print("\n" + "="*50)
    print("Demonstração concluída!")


def main():
    """Função principal."""
    demonstrar_uso()


if __name__ == "__main__":
    main()
