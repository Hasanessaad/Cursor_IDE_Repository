import os
import sys
import pathlib
import logging
from typing import Optional, List
import mimetypes
import hashlib

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SecureFileReader:
    """
    Classe para leitura segura de arquivos com proteção contra path traversal.
    """
    
    def __init__(self, base_directory: str = None):
        """
        Inicializa o leitor de arquivos seguro.
        
        Args:
            base_directory: Diretório base permitido para leitura (opcional)
        """
        self.base_directory = base_directory or os.getcwd()
        self.allowed_extensions = {
            '.txt', '.py', '.js', '.html', '.css', '.json', '.xml', '.csv', 
            '.md', '.log', '.ini', '.cfg', '.conf', '.yml', '.yaml'
        }
        self.max_file_size = 10 * 1024 * 1024  # 10MB
        self.blocked_patterns = [
            '..', '../', '..\\', '..\\\\',
            '/etc/', '/proc/', '/sys/', '/dev/',
            'C:\\Windows\\', 'C:\\System32\\',
            'passwd', 'shadow', 'hosts'
        ]
    
    def validate_path(self, file_path: str) -> tuple[bool, str]:
        """
        Valida o caminho do arquivo para prevenir path traversal.
        
        Args:
            file_path: Caminho do arquivo fornecido pelo usuário
            
        Returns:
            tuple: (is_valid, error_message)
        """
        if not file_path or not isinstance(file_path, str):
            return False, "Caminho de arquivo inválido"
        
        # Remover espaços em branco
        file_path = file_path.strip()
        
        if not file_path:
            return False, "Caminho de arquivo vazio"
        
        # Verificar padrões bloqueados
        file_path_lower = file_path.lower()
        for pattern in self.blocked_patterns:
            if pattern in file_path_lower:
                logger.warning(f"Tentativa de path traversal detectada: {file_path}")
                return False, f"Padrão bloqueado detectado: {pattern}"
        
        # Converter para pathlib.Path para normalização
        try:
            path = pathlib.Path(file_path)
            
            # Resolver caminho absoluto
            if not path.is_absolute():
                path = pathlib.Path(self.base_directory) / path
            
            # Normalizar o caminho
            normalized_path = path.resolve()
            
            # Verificar se o caminho está dentro do diretório base
            base_path = pathlib.Path(self.base_directory).resolve()
            try:
                normalized_path.relative_to(base_path)
            except ValueError:
                logger.warning(f"Tentativa de acesso fora do diretório base: {file_path}")
                return False, "Acesso negado: arquivo fora do diretório permitido"
            
            # Verificar se o arquivo existe
            if not normalized_path.exists():
                return False, "Arquivo não encontrado"
            
            # Verificar se é um arquivo (não diretório)
            if not normalized_path.is_file():
                return False, "Caminho não aponta para um arquivo"
            
            # Verificar extensão do arquivo
            file_extension = normalized_path.suffix.lower()
            if file_extension not in self.allowed_extensions:
                logger.warning(f"Tentativa de acesso a arquivo com extensão não permitida: {file_extension}")
                return False, f"Tipo de arquivo não permitido: {file_extension}"
            
            # Verificar tamanho do arquivo
            file_size = normalized_path.stat().st_size
            if file_size > self.max_file_size:
                return False, f"Arquivo muito grande: {file_size} bytes (máximo: {self.max_file_size} bytes)"
            
            return True, str(normalized_path)
            
        except (OSError, ValueError) as e:
            logger.error(f"Erro ao validar caminho: {e}")
            return False, f"Erro ao processar caminho: {str(e)}"
    
    def get_file_info(self, file_path: str) -> Optional[dict]:
        """
        Obtém informações sobre o arquivo.
        
        Args:
            file_path: Caminho do arquivo
            
        Returns:
            dict: Informações do arquivo ou None se inválido
        """
        is_valid, result = self.validate_path(file_path)
        
        if not is_valid:
            logger.error(f"Caminho inválido: {result}")
            return None
        
        try:
            path = pathlib.Path(result)
            stat = path.stat()
            
            # Calcular hash MD5 do arquivo
            hash_md5 = hashlib.md5()
            with open(path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_md5.update(chunk)
            
            # Detectar tipo MIME
            mime_type, _ = mimetypes.guess_type(str(path))
            
            return {
                'path': str(path),
                'name': path.name,
                'size': stat.st_size,
                'size_human': self.format_file_size(stat.st_size),
                'extension': path.suffix,
                'mime_type': mime_type or 'unknown',
                'created': stat.st_ctime,
                'modified': stat.st_mtime,
                'md5_hash': hash_md5.hexdigest(),
                'permissions': oct(stat.st_mode)[-3:]
            }
            
        except Exception as e:
            logger.error(f"Erro ao obter informações do arquivo: {e}")
            return None
    
    def format_file_size(self, size_bytes: int) -> str:
        """
        Formata o tamanho do arquivo em formato legível.
        
        Args:
            size_bytes: Tamanho em bytes
            
        Returns:
            str: Tamanho formatado
        """
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"
    
    def read_file_content(self, file_path: str, encoding: str = 'utf-8') -> tuple[bool, str, str]:
        """
        Lê o conteúdo do arquivo de forma segura.
        
        Args:
            file_path: Caminho do arquivo
            encoding: Codificação do arquivo
            
        Returns:
            tuple: (success, content_or_error, file_info)
        """
        is_valid, result = self.validate_path(file_path)
        
        if not is_valid:
            return False, result, ""
        
        try:
            path = pathlib.Path(result)
            
            # Tentar diferentes codificações
            encodings_to_try = [encoding, 'utf-8', 'latin-1', 'cp1252']
            content = None
            
            for enc in encodings_to_try:
                try:
                    with open(path, 'r', encoding=enc) as file:
                        content = file.read()
                    break
                except UnicodeDecodeError:
                    continue
            
            if content is None:
                return False, "Não foi possível decodificar o arquivo com nenhuma codificação suportada", ""
            
            # Verificar se o conteúdo contém caracteres suspeitos
            suspicious_patterns = ['<script', 'javascript:', 'vbscript:', 'onload=', 'onerror=']
            content_lower = content.lower()
            
            for pattern in suspicious_patterns:
                if pattern in content_lower:
                    logger.warning(f"Conteúdo suspeito detectado no arquivo: {pattern}")
                    return False, f"Arquivo contém conteúdo suspeito: {pattern}", ""
            
            return True, content, str(path)
            
        except PermissionError:
            return False, "Permissão negada para ler o arquivo", ""
        except Exception as e:
            logger.error(f"Erro ao ler arquivo: {e}")
            return False, f"Erro ao ler arquivo: {str(e)}", ""
    
    def list_directory_contents(self, directory_path: str = None) -> List[dict]:
        """
        Lista o conteúdo de um diretório de forma segura.
        
        Args:
            directory_path: Caminho do diretório (opcional, usa base_directory se não fornecido)
            
        Returns:
            List[dict]: Lista de arquivos e diretórios
        """
        if directory_path is None:
            directory_path = self.base_directory
        
        is_valid, result = self.validate_path(directory_path)
        
        if not is_valid:
            logger.error(f"Diretório inválido: {result}")
            return []
        
        try:
            path = pathlib.Path(result)
            
            if not path.is_dir():
                return []
            
            contents = []
            for item in path.iterdir():
                try:
                    stat = item.stat()
                    contents.append({
                        'name': item.name,
                        'type': 'directory' if item.is_dir() else 'file',
                        'size': stat.st_size if item.is_file() else 0,
                        'size_human': self.format_file_size(stat.st_size) if item.is_file() else '-',
                        'extension': item.suffix if item.is_file() else '',
                        'modified': stat.st_mtime
                    })
                except (OSError, PermissionError):
                    continue
            
            return sorted(contents, key=lambda x: (x['type'], x['name']))
            
        except Exception as e:
            logger.error(f"Erro ao listar diretório: {e}")
            return []


def display_file_content(content: str, file_info: dict, max_lines: int = 100):
    """
    Exibe o conteúdo do arquivo de forma formatada.
    
    Args:
        content: Conteúdo do arquivo
        file_info: Informações do arquivo
        max_lines: Número máximo de linhas a exibir
    """
    print("=" * 80)
    print(f"📄 ARQUIVO: {file_info['name']}")
    print("=" * 80)
    print(f"📁 Caminho: {file_info['path']}")
    print(f"📊 Tamanho: {file_info['size_human']}")
    print(f"🔧 Tipo: {file_info['mime_type']}")
    print(f"🔐 Hash MD5: {file_info['md5_hash']}")
    print(f"📅 Modificado: {file_info['modified']}")
    print("=" * 80)
    
    lines = content.split('\n')
    total_lines = len(lines)
    
    if total_lines > max_lines:
        print(f"⚠️  Arquivo muito grande ({total_lines} linhas). Exibindo apenas as primeiras {max_lines} linhas:")
        print("=" * 80)
        lines = lines[:max_lines]
    
    for i, line in enumerate(lines, 1):
        print(f"{i:4d}| {line}")
    
    if total_lines > max_lines:
        print("=" * 80)
        print(f"... ({total_lines - max_lines} linhas restantes)")


def main():
    """
    Função principal do script.
    """
    print("🔒 LEITOR DE ARQUIVOS SEGURO")
    print("=" * 50)
    print("Proteção contra Path Traversal ativada")
    print("=" * 50)
    
    # Inicializar o leitor seguro
    reader = SecureFileReader()
    
    while True:
        print("\n📋 OPÇÕES DISPONÍVEIS:")
        print("1. 📄 Ler arquivo")
        print("2. 📁 Listar diretório atual")
        print("3. ℹ️  Informações do arquivo")
        print("4. 🔧 Configurações")
        print("5. ❌ Sair")
        
        try:
            choice = input("\n🎯 Escolha uma opção (1-5): ").strip()
            
            if choice == '1':
                # Ler arquivo
                file_path = input("📁 Digite o caminho do arquivo: ").strip()
                
                if not file_path:
                    print("❌ Caminho de arquivo não fornecido")
                    continue
                
                print(f"\n🔍 Processando arquivo: {file_path}")
                
                # Obter informações do arquivo
                file_info = reader.get_file_info(file_path)
                if not file_info:
                    print("❌ Não foi possível obter informações do arquivo")
                    continue
                
                # Ler conteúdo do arquivo
                success, content, actual_path = reader.read_file_content(file_path)
                
                if success:
                    display_file_content(content, file_info)
                else:
                    print(f"❌ Erro ao ler arquivo: {content}")
            
            elif choice == '2':
                # Listar diretório
                dir_path = input("📁 Digite o caminho do diretório (Enter para atual): ").strip()
                if not dir_path:
                    dir_path = None
                
                print(f"\n📂 Conteúdo do diretório:")
                contents = reader.list_directory_contents(dir_path)
                
                if contents:
                    print(f"{'Nome':<30} {'Tipo':<10} {'Tamanho':<10} {'Extensão':<10}")
                    print("-" * 70)
                    for item in contents:
                        print(f"{item['name']:<30} {item['type']:<10} {item['size_human']:<10} {item['extension']:<10}")
                else:
                    print("❌ Diretório vazio ou inacessível")
            
            elif choice == '3':
                # Informações do arquivo
                file_path = input("📁 Digite o caminho do arquivo: ").strip()
                
                if not file_path:
                    print("❌ Caminho de arquivo não fornecido")
                    continue
                
                file_info = reader.get_file_info(file_path)
                if file_info:
                    print("\n📊 INFORMAÇÕES DO ARQUIVO:")
                    print("=" * 50)
                    for key, value in file_info.items():
                        print(f"{key}: {value}")
                else:
                    print("❌ Não foi possível obter informações do arquivo")
            
            elif choice == '4':
                # Configurações
                print("\n🔧 CONFIGURAÇÕES ATUAIS:")
                print("=" * 50)
                print(f"📁 Diretório base: {reader.base_directory}")
                print(f"📄 Extensões permitidas: {', '.join(reader.allowed_extensions)}")
                print(f"📊 Tamanho máximo: {reader.format_file_size(reader.max_file_size)}")
                print(f"🚫 Padrões bloqueados: {len(reader.blocked_patterns)} padrões")
            
            elif choice == '5':
                # Sair
                print("\n👋 Encerrando o programa...")
                break
            
            else:
                print("❌ Opção inválida. Escolha entre 1-5.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrompido pelo usuário")
            break
        except Exception as e:
            logger.error(f"Erro inesperado: {e}")
            print(f"❌ Erro inesperado: {e}")


# Exemplo de uso e testes
def run_security_tests():
    """
    Executa testes de segurança para demonstrar a proteção.
    """
    print("\n🛡️ TESTES DE SEGURANÇA")
    print("=" * 50)
    
    reader = SecureFileReader()
    
    # Testes de path traversal
    malicious_paths = [
        "../../../etc/passwd",
        "..\\..\\..\\Windows\\System32\\config\\SAM",
        "/etc/shadow",
        "C:\\Windows\\System32\\drivers\\etc\\hosts",
        "....//....//....//etc//passwd",
        "..%2F..%2F..%2Fetc%2Fpasswd"
    ]
    
    print("🚫 Testando proteção contra Path Traversal:")
    for path in malicious_paths:
        is_valid, result = reader.validate_path(path)
        status = "❌ BLOQUEADO" if not is_valid else "⚠️  PERMITIDO"
        print(f"  {status}: {path}")
    
    # Teste com arquivo válido (se existir)
    valid_files = ["README.md", "requirements.txt", "py-Script/sqlight.py"]
    print("\n✅ Testando arquivos válidos:")
    for file_path in valid_files:
        if os.path.exists(file_path):
            is_valid, result = reader.validate_path(file_path)
            status = "✅ PERMITIDO" if is_valid else "❌ BLOQUEADO"
            print(f"  {status}: {file_path}")
            break


if __name__ == "__main__":
    # Executar testes de segurança
    run_security_tests()
    
    # Executar programa principal
    main()
