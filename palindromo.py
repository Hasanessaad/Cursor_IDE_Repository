import re
import unicodedata


def eh_palindromo(texto):
    """
    Verifica se uma string é um palíndromo, ignorando espaços, pontuação e diferenças de maiúsculas/minúsculas.
    
    Args:
        texto: String a ser verificada
        
    Returns:
        bool: True se for palíndromo, False caso contrário
    """
    if not texto or not isinstance(texto, str):
        return False
    
    # Remove acentos e normaliza caracteres especiais
    texto_normalizado = unicodedata.normalize('NFD', texto)
    texto_sem_acentos = ''.join(c for c in texto_normalizado if unicodedata.category(c) != 'Mn')
    
    # Remove tudo que não seja letra ou número (espaços, pontuação, etc.)
    texto_limpo = re.sub(r'[^a-zA-Z0-9]', '', texto_sem_acentos)
    
    # Converte para minúsculas
    texto_limpo = texto_limpo.lower()
    
    # Verifica se está vazio após limpeza
    if not texto_limpo:
        return True  # String vazia ou só com espaços/pontuação é considerada palíndromo
    
    # Compara com sua versão invertida
    return texto_limpo == texto_limpo[::-1]


def eh_palindromo_simples(texto):
    """
    Versão mais simples usando apenas métodos básicos do Python.
    
    Args:
        texto: String a ser verificada
        
    Returns:
        bool: True se for palíndromo, False caso contrário
    """
    if not texto or not isinstance(texto, str):
        return False
    
    # Remove espaços e converte para minúsculas
    texto_limpo = ''.join(c.lower() for c in texto if c.isalnum())
    
    # Verifica se está vazio após limpeza
    if not texto_limpo:
        return True
    
    # Compara com sua versão invertida
    return texto_limpo == texto_limpo[::-1]


def verificar_palindromo_detalhado(texto):
    """
    Versão detalhada que mostra o processo de verificação.
    
    Args:
        texto: String a ser verificada
        
    Returns:
        dict: Informações detalhadas sobre a verificação
    """
    resultado = {
        'texto_original': texto,
        'eh_palindromo': False,
        'texto_limpo': '',
        'texto_invertido': '',
        'processo': []
    }
    
    if not texto or not isinstance(texto, str):
        resultado['processo'].append("❌ Texto inválido ou vazio")
        return resultado
    
    # Passo 1: Normalizar acentos
    texto_normalizado = unicodedata.normalize('NFD', texto)
    texto_sem_acentos = ''.join(c for c in texto_normalizado if unicodedata.category(c) != 'Mn')
    resultado['processo'].append(f"1️⃣ Removendo acentos: '{texto_sem_acentos}'")
    
    # Passo 2: Remover espaços e pontuação
    texto_limpo = re.sub(r'[^a-zA-Z0-9]', '', texto_sem_acentos)
    resultado['processo'].append(f"2️⃣ Removendo espaços/pontuação: '{texto_limpo}'")
    
    # Passo 3: Converter para minúsculas
    texto_limpo = texto_limpo.lower()
    resultado['processo'].append(f"3️⃣ Convertendo para minúsculas: '{texto_limpo}'")
    
    resultado['texto_limpo'] = texto_limpo
    
    if not texto_limpo:
        resultado['eh_palindromo'] = True
        resultado['processo'].append("✅ Texto vazio após limpeza - considerado palíndromo")
        return resultado
    
    # Passo 4: Inverter texto
    texto_invertido = texto_limpo[::-1]
    resultado['texto_invertido'] = texto_invertido
    resultado['processo'].append(f"4️⃣ Texto invertido: '{texto_invertido}'")
    
    # Passo 5: Comparar
    resultado['eh_palindromo'] = texto_limpo == texto_invertido
    if resultado['eh_palindromo']:
        resultado['processo'].append("✅ Textos são iguais - É PALÍNDROMO!")
    else:
        resultado['processo'].append("❌ Textos são diferentes - NÃO é palíndromo")
    
    return resultado


def exibir_teste_palindromo(texto):
    """
    Exibe um teste completo de verificação de palíndromo.
    
    Args:
        texto: String a ser testada
    """
    print("=" * 60)
    print(f"🔍 TESTANDO: '{texto}'")
    print("=" * 60)
    
    # Teste simples
    resultado_simples = eh_palindromo_simples(texto)
    print(f"📝 Resultado simples: {'✅ É PALÍNDROMO' if resultado_simples else '❌ NÃO é palíndromo'}")
    
    # Teste detalhado
    resultado_detalhado = verificar_palindromo_detalhado(texto)
    print(f"📊 Resultado detalhado: {'✅ É PALÍNDROMO' if resultado_detalhado['eh_palindromo'] else '❌ NÃO é palíndromo'}")
    
    print("\n🔧 PROCESSO DETALHADO:")
    for passo in resultado_detalhado['processo']:
        print(f"  {passo}")
    
    print()


# Casos de teste
if __name__ == "__main__":
    print("🔄 VERIFICADOR DE PALÍNDROMOS")
    print("=" * 60)
    print("Testando diferentes tipos de palíndromos...")
    print()
    
    # Lista de testes
    testes = [
        # Palíndromos simples
        "arara",
        "ovo",
        "radar",
        "ana",
        
        # Palíndromos com espaços
        "a base do teto desaba",
        "socorram me subi no onibus em marrocos",
        "a torre da derrota",
        
        # Palíndromos com pontuação
        "A man, a plan, a canal: Panama!",
        "Was it a car or a cat I saw?",
        "Madam, I'm Adam.",
        
        # Palíndromos com maiúsculas/minúsculas
        "Ana",
        "RADAR",
        "ArArA",
        
        # Palíndromos com acentos
        "Açúcar",
        "Açaí",
        
        # Palíndromos complexos
        "A Santa at NASA.",
        "Eva, can I see bees in a cave?",
        "Mr. Owl ate my metal worm.",
        
        # Não palíndromos
        "python",
        "programação",
        "hello world",
        
        # Casos especiais
        "",
        "   ",
        "!@#$%",
        "a",
        "ab",
        "abc"
    ]
    
    # Executa todos os testes
    for i, teste in enumerate(testes, 1):
        print(f"🧪 TESTE {i:2d}:")
        exibir_teste_palindromo(teste)
    
    # Demonstração das funções básicas
    print("🔧 DEMONSTRAÇÃO DAS FUNÇÕES BÁSICAS:")
    print("=" * 60)
    
    exemplos = [
        "A man, a plan, a canal: Panama!",
        "socorram me subi no onibus em marrocos",
        "python"
    ]
    
    for exemplo in exemplos:
        resultado = eh_palindromo(exemplo)
        print(f"'{exemplo}' → {'✅ É palíndromo' if resultado else '❌ NÃO é palíndromo'}")
    
    print("\n🎯 RESUMO:")
    print("- A função ignora espaços, pontuação e diferenças de maiúsculas/minúsculas")
    print("- Remove acentos automaticamente")
    print("- Trata casos especiais como strings vazias")
    print("- Retorna True para palíndromos, False caso contrário")
