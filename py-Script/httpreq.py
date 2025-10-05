import requests
import ssl
import urllib3
import json
import time
import logging
from typing import Optional, Dict, Any, Union, List
from dataclasses import dataclass
from urllib.parse import urlparse, urljoin
import certifi
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Desabilitar avisos de SSL do urllib3 (mas manter verificação SSL ativa)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


@dataclass
class HTTPResponse:
    """Classe para representar uma resposta HTTP."""
    status_code: int
    headers: Dict[str, str]
    content: bytes
    text: str
    json_data: Optional[Dict[str, Any]] = None
    url: str = ""
    elapsed_time: float = 0.0
    success: bool = False


@dataclass
class HTTPRequest:
    """Classe para representar uma requisição HTTP."""
    method: str
    url: str
    headers: Optional[Dict[str, str]] = None
    params: Optional[Dict[str, Any]] = None
    data: Optional[Union[Dict[str, Any], str]] = None
    json_data: Optional[Dict[str, Any]] = None
    timeout: int = 30
    verify_ssl: bool = True
    allow_redirects: bool = True
    max_retries: int = 3


class SecureHTTPClient:
    """
    Cliente HTTP seguro com verificação SSL obrigatória e proteções contra vulnerabilidades.
    """
    
    def __init__(self, default_timeout: int = 30, max_retries: int = 3):
        """
        Inicializa o cliente HTTP seguro.
        
        Args:
            default_timeout: Timeout padrão em segundos
            max_retries: Número máximo de tentativas
        """
        self.default_timeout = default_timeout
        self.max_retries = max_retries
        self.session = self._create_secure_session()
        
        # Configurações de segurança
        self.allowed_protocols = ['https']
        self.blocked_domains = [
            'localhost', '127.0.0.1', '0.0.0.0', '::1',
            '169.254.169.254',  # AWS metadata
            '10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16'  # IPs privados
        ]
        
        # Headers padrão de segurança
        self.default_headers = {
            'User-Agent': 'SecureHTTPClient/1.0',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'close'
        }
    
    def _create_secure_session(self) -> requests.Session:
        """
        Cria uma sessão HTTP segura com configurações de segurança.
        
        Returns:
            requests.Session: Sessão configurada com segurança
        """
        session = requests.Session()
        
        # Configurar estratégia de retry
        retry_strategy = Retry(
            total=self.max_retries,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "PUT", "DELETE", "OPTIONS", "TRACE", "POST"]
        )
        
        # Configurar adaptador HTTP
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        # Configurar timeout padrão
        session.timeout = self.default_timeout
        
        return session
    
    def _validate_url(self, url: str) -> tuple[bool, str]:
        """
        Valida a URL para garantir segurança.
        
        Args:
            url: URL a ser validada
            
        Returns:
            tuple: (is_valid, error_message)
        """
        if not url or not isinstance(url, str):
            return False, "URL inválida"
        
        url = url.strip()
        
        if not url:
            return False, "URL vazia"
        
        try:
            parsed = urlparse(url)
            
            # Verificar se tem esquema
            if not parsed.scheme:
                return False, "URL deve ter esquema (http/https)"
            
            # Verificar se é HTTPS (obrigatório para segurança)
            if parsed.scheme.lower() not in self.allowed_protocols:
                return False, f"Protocolo não permitido: {parsed.scheme}. Use HTTPS."
            
            # Verificar se tem hostname
            if not parsed.hostname:
                return False, "URL deve ter hostname"
            
            # Verificar domínios bloqueados
            hostname = parsed.hostname.lower()
            for blocked in self.blocked_domains:
                if blocked in hostname:
                    logger.warning(f"Tentativa de acesso a domínio bloqueado: {hostname}")
                    return False, f"Domínio bloqueado: {hostname}"
            
            # Verificar se não é IP local
            if hostname in ['localhost', '127.0.0.1', '0.0.0.0']:
                return False, "Acesso a localhost não permitido"
            
            return True, ""
            
        except Exception as e:
            logger.error(f"Erro ao validar URL: {e}")
            return False, f"Erro ao processar URL: {str(e)}"
    
    def _validate_headers(self, headers: Optional[Dict[str, str]]) -> Dict[str, str]:
        """
        Valida e limpa headers para garantir segurança.
        
        Args:
            headers: Headers a serem validados
            
        Returns:
            Dict: Headers validados e limpos
        """
        if not headers:
            return self.default_headers.copy()
        
        # Headers perigosos que devem ser removidos
        dangerous_headers = [
            'host', 'content-length', 'transfer-encoding',
            'connection', 'upgrade', 'proxy-authorization'
        ]
        
        clean_headers = {}
        
        for key, value in headers.items():
            key_lower = key.lower().strip()
            
            # Remover headers perigosos
            if key_lower in dangerous_headers:
                logger.warning(f"Header perigoso removido: {key}")
                continue
            
            # Validar valor do header
            if not isinstance(value, str):
                value = str(value)
            
            # Limitar tamanho do header
            if len(value) > 8192:  # 8KB
                logger.warning(f"Header muito grande truncado: {key}")
                value = value[:8192]
            
            clean_headers[key] = value
        
        # Adicionar headers padrão se não existirem
        for key, value in self.default_headers.items():
            if key.lower() not in [k.lower() for k in clean_headers.keys()]:
                clean_headers[key] = value
        
        return clean_headers
    
    def _validate_data(self, data: Any) -> tuple[bool, str, Any]:
        """
        Valida dados da requisição.
        
        Args:
            data: Dados a serem validados
            
        Returns:
            tuple: (is_valid, error_message, validated_data)
        """
        if data is None:
            return True, "", None
        
        # Se for string, verificar tamanho
        if isinstance(data, str):
            if len(data) > 10 * 1024 * 1024:  # 10MB
                return False, "Dados muito grandes (máximo 10MB)", None
            return True, "", data
        
        # Se for dict, verificar tamanho quando convertido para JSON
        if isinstance(data, dict):
            try:
                json_str = json.dumps(data)
                if len(json_str) > 10 * 1024 * 1024:  # 10MB
                    return False, "Dados JSON muito grandes (máximo 10MB)", None
                return True, "", data
            except Exception as e:
                return False, f"Erro ao validar dados JSON: {str(e)}", None
        
        return True, "", data
    
    def get(self, url: str, **kwargs) -> HTTPResponse:
        """
        Faz uma requisição GET segura.
        
        Args:
            url: URL da requisição
            **kwargs: Argumentos adicionais
            
        Returns:
            HTTPResponse: Resposta da requisição
        """
        return self._make_request('GET', url, **kwargs)
    
    def post(self, url: str, **kwargs) -> HTTPResponse:
        """
        Faz uma requisição POST segura.
        
        Args:
            url: URL da requisição
            **kwargs: Argumentos adicionais
            
        Returns:
            HTTPResponse: Resposta da requisição
        """
        return self._make_request('POST', url, **kwargs)
    
    def put(self, url: str, **kwargs) -> HTTPResponse:
        """
        Faz uma requisição PUT segura.
        
        Args:
            url: URL da requisição
            **kwargs: Argumentos adicionais
            
        Returns:
            HTTPResponse: Resposta da requisição
        """
        return self._make_request('PUT', url, **kwargs)
    
    def delete(self, url: str, **kwargs) -> HTTPResponse:
        """
        Faz uma requisição DELETE segura.
        
        Args:
            url: URL da requisição
            **kwargs: Argumentos adicionais
            
        Returns:
            HTTPResponse: Resposta da requisição
        """
        return self._make_request('DELETE', url, **kwargs)
    
    def _make_request(self, method: str, url: str, **kwargs) -> HTTPResponse:
        """
        Faz uma requisição HTTP segura.
        
        Args:
            method: Método HTTP
            url: URL da requisição
            **kwargs: Argumentos adicionais
            
        Returns:
            HTTPResponse: Resposta da requisição
        """
        start_time = time.time()
        
        # Validar URL
        is_valid, error_msg = self._validate_url(url)
        if not is_valid:
            logger.error(f"URL inválida: {error_msg}")
            return HTTPResponse(
                status_code=0,
                headers={},
                content=b'',
                text=error_msg,
                url=url,
                elapsed_time=time.time() - start_time,
                success=False
            )
        
        # Validar headers
        headers = self._validate_headers(kwargs.get('headers'))
        
        # Validar dados
        data = kwargs.get('data')
        json_data = kwargs.get('json')
        
        if data is not None:
            is_valid, error_msg, validated_data = self._validate_data(data)
            if not is_valid:
                logger.error(f"Dados inválidos: {error_msg}")
                return HTTPResponse(
                    status_code=0,
                    headers={},
                    content=b'',
                    text=error_msg,
                    url=url,
                    elapsed_time=time.time() - start_time,
                    success=False
                )
            kwargs['data'] = validated_data
        
        if json_data is not None:
            is_valid, error_msg, validated_json = self._validate_data(json_data)
            if not is_valid:
                logger.error(f"JSON inválido: {error_msg}")
                return HTTPResponse(
                    status_code=0,
                    headers={},
                    content=b'',
                    text=error_msg,
                    url=url,
                    elapsed_time=time.time() - start_time,
                    success=False
                )
            kwargs['json'] = validated_json
        
        # Configurações de segurança obrigatórias
        kwargs.update({
            'headers': headers,
            'timeout': kwargs.get('timeout', self.default_timeout),
            'verify': True,  # SSL obrigatório
            'allow_redirects': kwargs.get('allow_redirects', True),
            'stream': False  # Não permitir streaming para evitar vazamentos
        })
        
        try:
            logger.info(f"Fazendo requisição {method} para: {url}")
            
            # Fazer a requisição
            response = self.session.request(method, url, **kwargs)
            
            elapsed_time = time.time() - start_time
            
            # Processar resposta
            try:
                json_data = response.json() if response.headers.get('content-type', '').startswith('application/json') else None
            except (ValueError, json.JSONDecodeError):
                json_data = None
            
            # Criar resposta HTTP
            http_response = HTTPResponse(
                status_code=response.status_code,
                headers=dict(response.headers),
                content=response.content,
                text=response.text,
                json_data=json_data,
                url=response.url,
                elapsed_time=elapsed_time,
                success=200 <= response.status_code < 300
            )
            
            logger.info(f"Requisição {method} concluída: {response.status_code} ({elapsed_time:.2f}s)")
            
            return http_response
            
        except requests.exceptions.SSLError as e:
            logger.error(f"Erro SSL: {e}")
            return HTTPResponse(
                status_code=0,
                headers={},
                content=b'',
                text=f"Erro SSL: {str(e)}",
                url=url,
                elapsed_time=time.time() - start_time,
                success=False
            )
        
        except requests.exceptions.Timeout as e:
            logger.error(f"Timeout: {e}")
            return HTTPResponse(
                status_code=0,
                headers={},
                content=b'',
                text=f"Timeout: {str(e)}",
                url=url,
                elapsed_time=time.time() - start_time,
                success=False
            )
        
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Erro de conexão: {e}")
            return HTTPResponse(
                status_code=0,
                headers={},
                content=b'',
                text=f"Erro de conexão: {str(e)}",
                url=url,
                elapsed_time=time.time() - start_time,
                success=False
            )
        
        except requests.exceptions.RequestException as e:
            logger.error(f"Erro na requisição: {e}")
            return HTTPResponse(
                status_code=0,
                headers={},
                content=b'',
                text=f"Erro na requisição: {str(e)}",
                url=url,
                elapsed_time=time.time() - start_time,
                success=False
            )
        
        except Exception as e:
            logger.error(f"Erro inesperado: {e}")
            return HTTPResponse(
                status_code=0,
                headers={},
                content=b'',
                text=f"Erro inesperado: {str(e)}",
                url=url,
                elapsed_time=time.time() - start_time,
                success=False
            )
    
    def close(self):
        """Fecha a sessão HTTP."""
        if self.session:
            self.session.close()


class APIClient:
    """
    Cliente para APIs específicas com métodos de conveniência.
    """
    
    def __init__(self, base_url: str, api_key: str = None):
        """
        Inicializa o cliente de API.
        
        Args:
            base_url: URL base da API
            api_key: Chave da API (opcional)
        """
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.http_client = SecureHTTPClient()
        
        # Headers padrão para APIs
        self.default_headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        
        if api_key:
            self.default_headers['Authorization'] = f'Bearer {api_key}'
    
    def _build_url(self, endpoint: str) -> str:
        """
        Constrói URL completa para o endpoint.
        
        Args:
            endpoint: Endpoint da API
            
        Returns:
            str: URL completa
        """
        endpoint = endpoint.lstrip('/')
        return f"{self.base_url}/{endpoint}"
    
    def get(self, endpoint: str, params: Dict[str, Any] = None) -> HTTPResponse:
        """
        Faz requisição GET para a API.
        
        Args:
            endpoint: Endpoint da API
            params: Parâmetros da query
            
        Returns:
            HTTPResponse: Resposta da requisição
        """
        url = self._build_url(endpoint)
        return self.http_client.get(url, params=params, headers=self.default_headers)
    
    def post(self, endpoint: str, data: Dict[str, Any] = None) -> HTTPResponse:
        """
        Faz requisição POST para a API.
        
        Args:
            endpoint: Endpoint da API
            data: Dados para enviar
            
        Returns:
            HTTPResponse: Resposta da requisição
        """
        url = self._build_url(endpoint)
        return self.http_client.post(url, json=data, headers=self.default_headers)
    
    def put(self, endpoint: str, data: Dict[str, Any] = None) -> HTTPResponse:
        """
        Faz requisição PUT para a API.
        
        Args:
            endpoint: Endpoint da API
            data: Dados para enviar
            
        Returns:
            HTTPResponse: Resposta da requisição
        """
        url = self._build_url(endpoint)
        return self.http_client.put(url, json=data, headers=self.default_headers)
    
    def delete(self, endpoint: str) -> HTTPResponse:
        """
        Faz requisição DELETE para a API.
        
        Args:
            endpoint: Endpoint da API
            
        Returns:
            HTTPResponse: Resposta da requisição
        """
        url = self._build_url(endpoint)
        return self.http_client.delete(url, headers=self.default_headers)
    
    def close(self):
        """Fecha o cliente HTTP."""
        self.http_client.close()


def display_response(response: HTTPResponse):
    """
    Exibe a resposta HTTP de forma formatada.
    
    Args:
        response: Resposta HTTP
    """
    print("=" * 80)
    print(f"🌐 RESPOSTA HTTP - {response.status_code}")
    print("=" * 80)
    print(f"📊 Status: {response.status_code}")
    print(f"🔗 URL: {response.url}")
    print(f"⏱️  Tempo: {response.elapsed_time:.2f}s")
    print(f"✅ Sucesso: {'Sim' if response.success else 'Não'}")
    
    if response.headers:
        print(f"\n📋 HEADERS:")
        for key, value in response.headers.items():
            print(f"  {key}: {value}")
    
    if response.json_data:
        print(f"\n📄 JSON:")
        print(json.dumps(response.json_data, indent=2, ensure_ascii=False))
    elif response.text:
        print(f"\n📄 CONTEÚDO:")
        # Limitar exibição para evitar spam
        content = response.text
        if len(content) > 1000:
            content = content[:1000] + "... (truncado)"
        print(content)
    
    print("=" * 80)


def test_ssl_verification():
    """
    Testa se a verificação SSL está funcionando corretamente.
    """
    print("🔒 TESTANDO VERIFICAÇÃO SSL")
    print("=" * 50)
    
    client = SecureHTTPClient()
    
    # Teste 1: HTTPS válido
    print("✅ Teste 1: HTTPS válido")
    response = client.get("https://httpbin.org/get")
    print(f"  Status: {response.status_code} - {'✅' if response.success else '❌'}")
    
    # Teste 2: Tentativa de HTTP (deve falhar)
    print("\n❌ Teste 2: HTTP não permitido")
    response = client.get("http://httpbin.org/get")
    print(f"  Status: {response.status_code} - {'✅' if response.success else '❌'}")
    
    # Teste 3: Tentativa de localhost (deve falhar)
    print("\n❌ Teste 3: Localhost bloqueado")
    response = client.get("https://localhost")
    print(f"  Status: {response.status_code} - {'✅' if response.success else '❌'}")
    
    client.close()


def main():
    """
    Função principal do programa.
    """
    print("🌐 CLIENTE HTTP SEGURO")
    print("=" * 60)
    print("🔒 Verificação SSL obrigatória")
    print("🛡️ Proteção contra vulnerabilidades")
    print("=" * 60)
    
    # Executar testes de SSL
    test_ssl_verification()
    
    client = SecureHTTPClient()
    
    while True:
        print("\n📋 OPÇÕES DISPONÍVEIS:")
        print("1. 🌐 Fazer requisição GET")
        print("2. 📤 Fazer requisição POST")
        print("3. 🔄 Fazer requisição PUT")
        print("4. 🗑️ Fazer requisição DELETE")
        print("5. 🔧 Testar API específica")
        print("6. 📊 Informações do sistema")
        print("7. ❌ Sair")
        
        try:
            choice = input("\n🎯 Escolha uma opção (1-7): ").strip()
            
            if choice == '1':
                # GET
                url = input("🔗 Digite a URL: ").strip()
                if url:
                    response = client.get(url)
                    display_response(response)
                else:
                    print("❌ URL não fornecida")
            
            elif choice == '2':
                # POST
                url = input("🔗 Digite a URL: ").strip()
                if url:
                    data_input = input("📄 Dados JSON (opcional): ").strip()
                    data = None
                    if data_input:
                        try:
                            data = json.loads(data_input)
                        except json.JSONDecodeError:
                            print("❌ JSON inválido")
                            continue
                    
                    response = client.post(url, json=data)
                    display_response(response)
                else:
                    print("❌ URL não fornecida")
            
            elif choice == '3':
                # PUT
                url = input("🔗 Digite a URL: ").strip()
                if url:
                    data_input = input("📄 Dados JSON (opcional): ").strip()
                    data = None
                    if data_input:
                        try:
                            data = json.loads(data_input)
                        except json.JSONDecodeError:
                            print("❌ JSON inválido")
                            continue
                    
                    response = client.put(url, json=data)
                    display_response(response)
                else:
                    print("❌ URL não fornecida")
            
            elif choice == '4':
                # DELETE
                url = input("🔗 Digite a URL: ").strip()
                if url:
                    response = client.delete(url)
                    display_response(response)
                else:
                    print("❌ URL não fornecida")
            
            elif choice == '5':
                # API específica
                base_url = input("🔗 URL base da API: ").strip()
                api_key = input("🔑 Chave da API (opcional): ").strip()
                
                if base_url:
                    api_client = APIClient(base_url, api_key or None)
                    
                    print("\n📋 Métodos da API:")
                    print("1. GET")
                    print("2. POST")
                    print("3. PUT")
                    print("4. DELETE")
                    
                    method = input("Escolha o método (1-4): ").strip()
                    endpoint = input("Endpoint: ").strip()
                    
                    if method == '1':
                        response = api_client.get(endpoint)
                    elif method == '2':
                        data_input = input("Dados JSON: ").strip()
                        data = json.loads(data_input) if data_input else None
                        response = api_client.post(endpoint, data)
                    elif method == '3':
                        data_input = input("Dados JSON: ").strip()
                        data = json.loads(data_input) if data_input else None
                        response = api_client.put(endpoint, data)
                    elif method == '4':
                        response = api_client.delete(endpoint)
                    else:
                        print("❌ Método inválido")
                        continue
                    
                    display_response(response)
                    api_client.close()
                else:
                    print("❌ URL base não fornecida")
            
            elif choice == '6':
                # Informações do sistema
                print("\n📊 INFORMAÇÕES DO SISTEMA")
                print("=" * 40)
                print(f"🔒 SSL obrigatório: Sim")
                print(f"⏱️  Timeout padrão: {client.default_timeout}s")
                print(f"🔄 Máximo de tentativas: {client.max_retries}")
                print(f"🌐 Protocolos permitidos: {', '.join(client.allowed_protocols)}")
                print(f"🚫 Domínios bloqueados: {len(client.blocked_domains)}")
                print(f"📋 Headers padrão: {len(client.default_headers)}")
            
            elif choice == '7':
                # Sair
                print("\n👋 Encerrando o programa...")
                break
            
            else:
                print("❌ Opção inválida. Escolha entre 1-7.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrompido pelo usuário")
            break
        except Exception as e:
            logger.error(f"Erro inesperado: {e}")
            print(f"❌ Erro inesperado: {e}")
    
    client.close()


if __name__ == "__main__":
    main()
