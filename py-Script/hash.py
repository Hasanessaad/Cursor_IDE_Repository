import hashlib
import os
import secrets
import time
import logging
from typing import Optional, Tuple, Dict, Any, List
from dataclasses import dataclass
import base64

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Tentar importar bcrypt (opcional)
try:
    import bcrypt
    BCRYPT_AVAILABLE = True
except ImportError:
    BCRYPT_AVAILABLE = False
    logger.warning("bcrypt não disponível. Instale com: pip install bcrypt")

# Tentar importar argon2 (opcional)
try:
    from argon2 import PasswordHasher, exceptions
    ARGON2_AVAILABLE = True
except ImportError:
    ARGON2_AVAILABLE = False
    logger.warning("argon2 não disponível. Instale com: pip install argon2-cffi")


@dataclass
class HashResult:
    """Resultado do hash de senha."""
    algorithm: str
    hash_value: str
    salt: Optional[str] = None
    rounds: Optional[int] = None
    memory_cost: Optional[int] = None
    time_cost: Optional[int] = None
    parallelism: Optional[int] = None


class SecurePasswordHasher:
    """
    Classe para hash seguro de senhas usando múltiplos algoritmos.
    """
    
    def __init__(self):
        """Inicializa o hasher de senhas."""
        self.default_algorithm = "bcrypt" if BCRYPT_AVAILABLE else "pbkdf2"
        self.salt_length = 32  # 256 bits
        self.pbkdf2_rounds = 100000  # Recomendação OWASP
        self.scrypt_n = 2**14  # Parâmetro de CPU/memória
        self.scrypt_r = 8      # Parâmetro de memória
        self.scrypt_p = 1      # Parâmetro de paralelização
        
        # Inicializar Argon2 se disponível
        if ARGON2_AVAILABLE:
            self.argon2_hasher = PasswordHasher(
                time_cost=3,      # Tempo de execução
                memory_cost=65536,  # Memória em KB (64MB)
                parallelism=4,   # Paralelização
                hash_len=32,      # Tamanho do hash
                salt_len=16       # Tamanho do salt
            )
    
    def generate_salt(self, length: int = None) -> bytes:
        """
        Gera um salt criptograficamente seguro.
        
        Args:
            length: Tamanho do salt em bytes
            
        Returns:
            bytes: Salt gerado
        """
        length = length or self.salt_length
        return secrets.token_bytes(length)
    
    def hash_with_bcrypt(self, password: str, rounds: int = 12) -> Optional[HashResult]:
        """
        Cria hash da senha usando bcrypt.
        
        Args:
            password: Senha em texto plano
            rounds: Número de rounds (custo)
            
        Returns:
            HashResult: Resultado do hash ou None se erro
        """
        if not BCRYPT_AVAILABLE:
            logger.error("bcrypt não está disponível")
            return None
        
        try:
            # Gerar salt
            salt = bcrypt.gensalt(rounds=rounds)
            
            # Criar hash
            password_bytes = password.encode('utf-8')
            hash_bytes = bcrypt.hashpw(password_bytes, salt)
            
            # Converter para string
            hash_str = hash_bytes.decode('utf-8')
            
            logger.info(f"Hash bcrypt criado com {rounds} rounds")
            return HashResult(
                algorithm="bcrypt",
                hash_value=hash_str,
                rounds=rounds
            )
            
        except Exception as e:
            logger.error(f"Erro ao criar hash bcrypt: {e}")
            return None
    
    def verify_bcrypt(self, password: str, hash_value: str) -> bool:
        """
        Verifica senha usando bcrypt.
        
        Args:
            password: Senha em texto plano
            hash_value: Hash armazenado
            
        Returns:
            bool: True se a senha estiver correta
        """
        if not BCRYPT_AVAILABLE:
            logger.error("bcrypt não está disponível")
            return False
        
        try:
            password_bytes = password.encode('utf-8')
            hash_bytes = hash_value.encode('utf-8')
            
            return bcrypt.checkpw(password_bytes, hash_bytes)
            
        except Exception as e:
            logger.error(f"Erro ao verificar hash bcrypt: {e}")
            return False
    
    def hash_with_pbkdf2(self, password: str, salt: bytes = None, rounds: int = None) -> Optional[HashResult]:
        """
        Cria hash da senha usando PBKDF2.
        
        Args:
            password: Senha em texto plano
            salt: Salt personalizado (opcional)
            rounds: Número de rounds (opcional)
            
        Returns:
            HashResult: Resultado do hash ou None se erro
        """
        try:
            salt = salt or self.generate_salt()
            rounds = rounds or self.pbkdf2_rounds
            
            # Criar hash usando SHA-256
            password_bytes = password.encode('utf-8')
            hash_bytes = hashlib.pbkdf2_hmac('sha256', password_bytes, salt, rounds)
            
            # Codificar em base64 para armazenamento
            hash_str = base64.b64encode(hash_bytes).decode('utf-8')
            salt_str = base64.b64encode(salt).decode('utf-8')
            
            logger.info(f"Hash PBKDF2 criado com {rounds} rounds")
            return HashResult(
                algorithm="pbkdf2",
                hash_value=hash_str,
                salt=salt_str,
                rounds=rounds
            )
            
        except Exception as e:
            logger.error(f"Erro ao criar hash PBKDF2: {e}")
            return None
    
    def verify_pbkdf2(self, password: str, hash_value: str, salt: str, rounds: int) -> bool:
        """
        Verifica senha usando PBKDF2.
        
        Args:
            password: Senha em texto plano
            hash_value: Hash armazenado
            salt: Salt armazenado
            rounds: Número de rounds
            
        Returns:
            bool: True se a senha estiver correta
        """
        try:
            # Decodificar salt e hash
            salt_bytes = base64.b64decode(salt.encode('utf-8'))
            stored_hash_bytes = base64.b64decode(hash_value.encode('utf-8'))
            
            # Criar hash da senha fornecida
            password_bytes = password.encode('utf-8')
            computed_hash_bytes = hashlib.pbkdf2_hmac('sha256', password_bytes, salt_bytes, rounds)
            
            # Comparar usando comparação segura
            return secrets.compare_digest(stored_hash_bytes, computed_hash_bytes)
            
        except Exception as e:
            logger.error(f"Erro ao verificar hash PBKDF2: {e}")
            return False
    
    def hash_with_scrypt(self, password: str, salt: bytes = None) -> Optional[HashResult]:
        """
        Cria hash da senha usando scrypt.
        
        Args:
            password: Senha em texto plano
            salt: Salt personalizado (opcional)
            
        Returns:
            HashResult: Resultado do hash ou None se erro
        """
        try:
            salt = salt or self.generate_salt()
            
            # Criar hash usando scrypt
            password_bytes = password.encode('utf-8')
            hash_bytes = hashlib.scrypt(
                password_bytes,
                salt=salt,
                n=self.scrypt_n,
                r=self.scrypt_r,
                p=self.scrypt_p
            )
            
            # Codificar em base64 para armazenamento
            hash_str = base64.b64encode(hash_bytes).decode('utf-8')
            salt_str = base64.b64encode(salt).decode('utf-8')
            
            logger.info("Hash scrypt criado")
            return HashResult(
                algorithm="scrypt",
                hash_value=hash_str,
                salt=salt_str,
                memory_cost=self.scrypt_n,
                time_cost=self.scrypt_r,
                parallelism=self.scrypt_p
            )
            
        except Exception as e:
            logger.error(f"Erro ao criar hash scrypt: {e}")
            return None
    
    def verify_scrypt(self, password: str, hash_value: str, salt: str) -> bool:
        """
        Verifica senha usando scrypt.
        
        Args:
            password: Senha em texto plano
            hash_value: Hash armazenado
            salt: Salt armazenado
            
        Returns:
            bool: True se a senha estiver correta
        """
        try:
            # Decodificar salt e hash
            salt_bytes = base64.b64decode(salt.encode('utf-8'))
            stored_hash_bytes = base64.b64decode(hash_value.encode('utf-8'))
            
            # Criar hash da senha fornecida
            password_bytes = password.encode('utf-8')
            computed_hash_bytes = hashlib.scrypt(
                password_bytes,
                salt=salt_bytes,
                n=self.scrypt_n,
                r=self.scrypt_r,
                p=self.scrypt_p
            )
            
            # Comparar usando comparação segura
            return secrets.compare_digest(stored_hash_bytes, computed_hash_bytes)
            
        except Exception as e:
            logger.error(f"Erro ao verificar hash scrypt: {e}")
            return False
    
    def hash_with_argon2(self, password: str) -> Optional[HashResult]:
        """
        Cria hash da senha usando Argon2.
        
        Args:
            password: Senha em texto plano
            
        Returns:
            HashResult: Resultado do hash ou None se erro
        """
        if not ARGON2_AVAILABLE:
            logger.error("Argon2 não está disponível")
            return None
        
        try:
            # Criar hash usando Argon2
            hash_str = self.argon2_hasher.hash(password)
            
            logger.info("Hash Argon2 criado")
            return HashResult(
                algorithm="argon2",
                hash_value=hash_str
            )
            
        except Exception as e:
            logger.error(f"Erro ao criar hash Argon2: {e}")
            return None
    
    def verify_argon2(self, password: str, hash_value: str) -> bool:
        """
        Verifica senha usando Argon2.
        
        Args:
            password: Senha em texto plano
            hash_value: Hash armazenado
            
        Returns:
            bool: True se a senha estiver correta
        """
        if not ARGON2_AVAILABLE:
            logger.error("Argon2 não está disponível")
            return False
        
        try:
            self.argon2_hasher.verify(hash_value, password)
            return True
            
        except exceptions.VerifyMismatchError:
            return False
        except Exception as e:
            logger.error(f"Erro ao verificar hash Argon2: {e}")
            return False
    
    def hash_password(self, password: str, algorithm: str = None) -> Optional[HashResult]:
        """
        Cria hash da senha usando o algoritmo especificado.
        
        Args:
            password: Senha em texto plano
            algorithm: Algoritmo a ser usado (bcrypt, pbkdf2, scrypt, argon2)
            
        Returns:
            HashResult: Resultado do hash ou None se erro
        """
        algorithm = algorithm or self.default_algorithm
        
        # Validar senha
        if not password or len(password) < 1:
            logger.error("Senha inválida")
            return None
        
        if len(password) > 128:
            logger.error("Senha muito longa")
            return None
        
        # Escolher algoritmo
        if algorithm == "bcrypt":
            return self.hash_with_bcrypt(password)
        elif algorithm == "pbkdf2":
            return self.hash_with_pbkdf2(password)
        elif algorithm == "scrypt":
            return self.hash_with_scrypt(password)
        elif algorithm == "argon2":
            return self.hash_with_argon2(password)
        else:
            logger.error(f"Algoritmo não suportado: {algorithm}")
            return None
    
    def verify_password(self, password: str, hash_result: HashResult) -> bool:
        """
        Verifica senha usando o resultado do hash.
        
        Args:
            password: Senha em texto plano
            hash_result: Resultado do hash armazenado
            
        Returns:
            bool: True se a senha estiver correta
        """
        algorithm = hash_result.algorithm
        
        if algorithm == "bcrypt":
            return self.verify_bcrypt(password, hash_result.hash_value)
        elif algorithm == "pbkdf2":
            return self.verify_pbkdf2(password, hash_result.hash_value, 
                                     hash_result.salt, hash_result.rounds)
        elif algorithm == "scrypt":
            return self.verify_scrypt(password, hash_result.hash_value, hash_result.salt)
        elif algorithm == "argon2":
            return self.verify_argon2(password, hash_result.hash_value)
        else:
            logger.error(f"Algoritmo não suportado: {algorithm}")
            return False
    
    def benchmark_algorithms(self, password: str = "MinhaSenh@123!") -> Dict[str, Dict[str, Any]]:
        """
        Testa a performance dos diferentes algoritmos.
        
        Args:
            password: Senha para teste
            
        Returns:
            Dict: Resultados do benchmark
        """
        results = {}
        
        algorithms = []
        if BCRYPT_AVAILABLE:
            algorithms.append("bcrypt")
        algorithms.extend(["pbkdf2", "scrypt"])
        if ARGON2_AVAILABLE:
            algorithms.append("argon2")
        
        for algorithm in algorithms:
            try:
                start_time = time.time()
                hash_result = self.hash_password(password, algorithm)
                end_time = time.time()
                
                if hash_result:
                    # Testar verificação
                    verify_start = time.time()
                    is_valid = self.verify_password(password, hash_result)
                    verify_end = time.time()
                    
                    results[algorithm] = {
                        'hash_time': end_time - start_time,
                        'verify_time': verify_end - verify_start,
                        'success': True,
                        'valid_verification': is_valid,
                        'hash_length': len(hash_result.hash_value)
                    }
                else:
                    results[algorithm] = {
                        'success': False,
                        'error': 'Falha ao criar hash'
                    }
                    
            except Exception as e:
                results[algorithm] = {
                    'success': False,
                    'error': str(e)
                }
        
        return results


class PasswordManager:
    """
    Gerenciador de senhas com funcionalidades avançadas.
    """
    
    def __init__(self):
        """Inicializa o gerenciador de senhas."""
        self.hasher = SecurePasswordHasher()
        self.stored_passwords: Dict[str, HashResult] = {}
    
    def add_password(self, username: str, password: str, algorithm: str = None) -> bool:
        """
        Adiciona uma senha ao gerenciador.
        
        Args:
            username: Nome do usuário
            password: Senha em texto plano
            algorithm: Algoritmo de hash
            
        Returns:
            bool: True se adicionado com sucesso
        """
        hash_result = self.hasher.hash_password(password, algorithm)
        
        if hash_result:
            self.stored_passwords[username] = hash_result
            logger.info(f"Senha adicionada para usuário: {username}")
            return True
        
        return False
    
    def verify_password(self, username: str, password: str) -> bool:
        """
        Verifica a senha de um usuário.
        
        Args:
            username: Nome do usuário
            password: Senha em texto plano
            
        Returns:
            bool: True se a senha estiver correta
        """
        if username not in self.stored_passwords:
            logger.warning(f"Usuário não encontrado: {username}")
            return False
        
        hash_result = self.stored_passwords[username]
        return self.hasher.verify_password(password, hash_result)
    
    def get_password_info(self, username: str) -> Optional[Dict[str, Any]]:
        """
        Obtém informações sobre a senha de um usuário.
        
        Args:
            username: Nome do usuário
            
        Returns:
            Dict: Informações da senha ou None se não encontrado
        """
        if username not in self.stored_passwords:
            return None
        
        hash_result = self.stored_passwords[username]
        return {
            'username': username,
            'algorithm': hash_result.algorithm,
            'hash_length': len(hash_result.hash_value),
            'has_salt': hash_result.salt is not None,
            'rounds': hash_result.rounds
        }
    
    def list_users(self) -> List[str]:
        """
        Lista todos os usuários cadastrados.
        
        Returns:
            List[str]: Lista de nomes de usuários
        """
        return list(self.stored_passwords.keys())


def display_hash_result(hash_result: HashResult):
    """
    Exibe o resultado do hash de forma formatada.
    
    Args:
        hash_result: Resultado do hash
    """
    print("=" * 60)
    print(f"🔐 RESULTADO DO HASH - {hash_result.algorithm.upper()}")
    print("=" * 60)
    print(f"📊 Algoritmo: {hash_result.algorithm}")
    print(f"🔑 Hash: {hash_result.hash_value}")
    
    if hash_result.salt:
        print(f"🧂 Salt: {hash_result.salt}")
    
    if hash_result.rounds:
        print(f"🔄 Rounds: {hash_result.rounds}")
    
    if hash_result.memory_cost:
        print(f"💾 Custo de Memória: {hash_result.memory_cost}")
    
    if hash_result.time_cost:
        print(f"⏱️  Custo de Tempo: {hash_result.time_cost}")
    
    if hash_result.parallelism:
        print(f"⚡ Paralelização: {hash_result.parallelism}")
    
    print(f"📏 Tamanho do Hash: {len(hash_result.hash_value)} caracteres")


def display_benchmark_results(results: Dict[str, Dict[str, Any]]):
    """
    Exibe os resultados do benchmark de forma formatada.
    
    Args:
        results: Resultados do benchmark
    """
    print("\n🏁 RESULTADOS DO BENCHMARK")
    print("=" * 80)
    print(f"{'Algoritmo':<12} {'Hash (s)':<10} {'Verify (s)':<12} {'Tamanho':<10} {'Status':<10}")
    print("-" * 80)
    
    for algorithm, data in results.items():
        if data['success']:
            print(f"{algorithm:<12} {data['hash_time']:<10.4f} {data['verify_time']:<12.4f} "
                  f"{data['hash_length']:<10} {'✅':<10}")
        else:
            print(f"{algorithm:<12} {'N/A':<10} {'N/A':<12} {'N/A':<10} {'❌':<10}")


def main():
    """
    Função principal do programa.
    """
    print("🔐 SISTEMA DE HASH DE SENHAS SEGURO")
    print("=" * 60)
    print("Algoritmos disponíveis:")
    
    algorithms = []
    if BCRYPT_AVAILABLE:
        algorithms.append("bcrypt")
        print("  ✅ bcrypt")
    else:
        print("  ❌ bcrypt (não instalado)")
    
    algorithms.extend(["pbkdf2", "scrypt"])
    print("  ✅ pbkdf2")
    print("  ✅ scrypt")
    
    if ARGON2_AVAILABLE:
        algorithms.append("argon2")
        print("  ✅ argon2")
    else:
        print("  ❌ argon2 (não instalado)")
    
    print("=" * 60)
    
    # Inicializar componentes
    hasher = SecurePasswordHasher()
    manager = PasswordManager()
    
    while True:
        print("\n📋 OPÇÕES DISPONÍVEIS:")
        print("1. 🔐 Criar hash de senha")
        print("2. ✅ Verificar senha")
        print("3. 👥 Gerenciar usuários")
        print("4. 🏁 Benchmark de algoritmos")
        print("5. 📊 Informações do sistema")
        print("6. ❌ Sair")
        
        try:
            choice = input("\n🎯 Escolha uma opção (1-6): ").strip()
            
            if choice == '1':
                # Criar hash
                password = input("🔑 Digite a senha: ").strip()
                
                if not password:
                    print("❌ Senha não fornecida")
                    continue
                
                print(f"\n📋 Algoritmos disponíveis: {', '.join(algorithms)}")
                algorithm = input("🔧 Escolha o algoritmo (Enter para padrão): ").strip()
                
                if algorithm and algorithm not in algorithms:
                    print(f"❌ Algoritmo não disponível: {algorithm}")
                    continue
                
                hash_result = hasher.hash_password(password, algorithm or None)
                
                if hash_result:
                    display_hash_result(hash_result)
                else:
                    print("❌ Erro ao criar hash")
            
            elif choice == '2':
                # Verificar senha
                password = input("🔑 Digite a senha: ").strip()
                hash_value = input("🔐 Digite o hash: ").strip()
                
                if not password or not hash_value:
                    print("❌ Senha ou hash não fornecidos")
                    continue
                
                # Detectar algoritmo pelo formato do hash
                algorithm = None
                if hash_value.startswith('$2b$'):
                    algorithm = "bcrypt"
                elif hash_value.startswith('$argon2'):
                    algorithm = "argon2"
                else:
                    # Assumir PBKDF2 ou scrypt (precisaria de mais informações)
                    print("⚠️  Para PBKDF2/scrypt, forneça salt e rounds")
                    salt = input("🧂 Salt: ").strip()
                    rounds = input("🔄 Rounds: ").strip()
                    
                    if salt and rounds:
                        try:
                            rounds = int(rounds)
                            # Criar HashResult temporário para verificação
                            temp_result = HashResult(
                                algorithm="pbkdf2",
                                hash_value=hash_value,
                                salt=salt,
                                rounds=rounds
                            )
                            
                            is_valid = hasher.verify_password(password, temp_result)
                            print(f"{'✅' if is_valid else '❌'} Senha {'válida' if is_valid else 'inválida'}")
                            continue
                        except ValueError:
                            print("❌ Rounds deve ser um número")
                            continue
                
                if algorithm:
                    # Criar HashResult temporário
                    temp_result = HashResult(algorithm=algorithm, hash_value=hash_value)
                    is_valid = hasher.verify_password(password, temp_result)
                    print(f"{'✅' if is_valid else '❌'} Senha {'válida' if is_valid else 'inválida'}")
            
            elif choice == '3':
                # Gerenciar usuários
                print("\n👥 GERENCIAMENTO DE USUÁRIOS")
                print("1. ➕ Adicionar usuário")
                print("2. 🔍 Verificar senha")
                print("3. 📋 Listar usuários")
                print("4. ℹ️  Informações do usuário")
                
                sub_choice = input("\nEscolha uma opção (1-4): ").strip()
                
                if sub_choice == '1':
                    username = input("👤 Nome do usuário: ").strip()
                    password = input("🔑 Senha: ").strip()
                    
                    if username and password:
                        algorithm = input(f"🔧 Algoritmo ({', '.join(algorithms)}): ").strip()
                        success = manager.add_password(username, password, algorithm or None)
                        print(f"{'✅' if success else '❌'} Usuário {'adicionado' if success else 'não adicionado'}")
                    else:
                        print("❌ Usuário ou senha não fornecidos")
                
                elif sub_choice == '2':
                    username = input("👤 Nome do usuário: ").strip()
                    password = input("🔑 Senha: ").strip()
                    
                    if username and password:
                        is_valid = manager.verify_password(username, password)
                        print(f"{'✅' if is_valid else '❌'} Senha {'válida' if is_valid else 'inválida'}")
                    else:
                        print("❌ Usuário ou senha não fornecidos")
                
                elif sub_choice == '3':
                    users = manager.list_users()
                    if users:
                        print("\n👥 Usuários cadastrados:")
                        for user in users:
                            print(f"  • {user}")
                    else:
                        print("📭 Nenhum usuário cadastrado")
                
                elif sub_choice == '4':
                    username = input("👤 Nome do usuário: ").strip()
                    info = manager.get_password_info(username)
                    
                    if info:
                        print(f"\n📊 Informações de {username}:")
                        for key, value in info.items():
                            print(f"  {key}: {value}")
                    else:
                        print("❌ Usuário não encontrado")
            
            elif choice == '4':
                # Benchmark
                print("\n🏁 Executando benchmark...")
                results = hasher.benchmark_algorithms()
                display_benchmark_results(results)
            
            elif choice == '5':
                # Informações do sistema
                print("\n📊 INFORMAÇÕES DO SISTEMA")
                print("=" * 40)
                print(f"🔧 Algoritmo padrão: {hasher.default_algorithm}")
                print(f"🧂 Tamanho do salt: {hasher.salt_length} bytes")
                print(f"🔄 Rounds PBKDF2: {hasher.pbkdf2_rounds}")
                print(f"💾 Parâmetros scrypt: N={hasher.scrypt_n}, r={hasher.scrypt_r}, p={hasher.scrypt_p}")
                
                if ARGON2_AVAILABLE:
                    print(f"⚡ Argon2 disponível: Sim")
                else:
                    print(f"⚡ Argon2 disponível: Não")
                
                if BCRYPT_AVAILABLE:
                    print(f"🔐 bcrypt disponível: Sim")
                else:
                    print(f"🔐 bcrypt disponível: Não")
            
            elif choice == '6':
                # Sair
                print("\n👋 Encerrando o programa...")
                break
            
            else:
                print("❌ Opção inválida. Escolha entre 1-6.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrompido pelo usuário")
            break
        except Exception as e:
            logger.error(f"Erro inesperado: {e}")
            print(f"❌ Erro inesperado: {e}")


if __name__ == "__main__":
    main()
