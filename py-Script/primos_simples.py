"""
Versão Simples - Demonstração de Refatoração de Verificação de Primos
Mostra lógica redundante e depois a versão refatorada.
"""

import math


# ==================== VERSÃO COM LÓGICA REDUNDANTE ====================

def listar_primos_redundante(n):
    """Lista primos até n com lógica redundante."""
    primos = []
    
    for num in range(2, n + 1):
        # Lógica redundante: verificação de primo repetida
        eh_primo = True
        for i in range(2, num):
            if num % i == 0:
                eh_primo = False
                break
        
        if eh_primo:
            primos.append(num)
    
    return primos


def contar_primos_redundante(n):
    """Conta primos até n com lógica redundante."""
    contador = 0
    
    for num in range(2, n + 1):
        # Lógica redundante: mesma verificação
        eh_primo = True
        for i in range(2, num):
            if num % i == 0:
                eh_primo = False
                break
        
        if eh_primo:
            contador += 1
    
    return contador


def proximo_primo_redundante(n):
    """Encontra próximo primo com lógica redundante."""
    candidato = n + 1
    
    while True:
        # Lógica redundante: mesma verificação
        eh_primo = True
        for i in range(2, candidato):
            if candidato % i == 0:
                eh_primo = False
                break
        
        if eh_primo:
            return candidato
        
        candidato += 1


def verificar_primo_redundante(n):
    """Verifica se é primo com lógica redundante."""
    if n < 2:
        return False
    
    # Lógica redundante
    for i in range(2, n):
        if n % i == 0:
            return False
    
    return True


# ==================== VERSÃO REFATORADA ====================

def eh_primo(n):
    """
    Função única e otimizada para verificar se um número é primo.
    """
    if n < 2:
        return False
    
    if n == 2:
        return True
    
    if n % 2 == 0:
        return False
    
    # Otimização: só verifica até a raiz quadrada
    limite = int(math.sqrt(n)) + 1
    for i in range(3, limite, 2):
        if n % i == 0:
            return False
    
    return True


def listar_primos(n):
    """Lista primos até n usando a função única."""
    return [num for num in range(2, n + 1) if eh_primo(num)]


def contar_primos(n):
    """Conta primos até n usando a função única."""
    return sum(1 for num in range(2, n + 1) if eh_primo(num))


def proximo_primo(n):
    """Encontra próximo primo usando a função única."""
    candidato = n + 1
    while not eh_primo(candidato):
        candidato += 1
    return candidato


def verificar_primo(n):
    """Verifica se é primo usando a função única."""
    return eh_primo(n)


def fatorar_primos(n):
    """Fatora um número em primos usando a função única."""
    if n < 2:
        return []
    
    fatores = []
    divisor = 2
    
    while n > 1:
        if eh_primo(divisor) and n % divisor == 0:
            fatores.append(divisor)
            n //= divisor
        else:
            divisor += 1
    
    return fatores


def primos_gemeos(limite):
    """Encontra primos gêmeos usando a função única."""
    gemeos = []
    for i in range(2, limite - 1):
        if eh_primo(i) and eh_primo(i + 2):
            gemeos.append((i, i + 2))
    return gemeos


# ==================== DEMONSTRAÇÃO ====================

def demonstrar_redundancia():
    """Demonstra a versão com lógica redundante."""
    print("VERSÃO COM LÓGICA REDUNDANTE")
    print("="*40)
    
    n = 20
    
    print(f"\n1. Primos até {n}:")
    primos = listar_primos_redundante(n)
    print(f"   {primos}")
    
    print(f"\n2. Quantidade de primos até {n}:")
    quantidade = contar_primos_redundante(n)
    print(f"   {quantidade} primos")
    
    print(f"\n3. Próximo primo após {n}:")
    proximo = proximo_primo_redundante(n)
    print(f"   {proximo}")
    
    print(f"\n4. Verificação de primos:")
    for num in [17, 18, 19, 20]:
        resultado = verificar_primo_redundante(num)
        print(f"   {num} é primo: {resultado}")


def demonstrar_refatoracao():
    """Demonstra a versão refatorada."""
    print("\n\nVERSÃO REFATORADA - FUNÇÃO ÚNICA")
    print("="*40)
    
    n = 20
    
    print(f"\n1. Primos até {n}:")
    primos = listar_primos(n)
    print(f"   {primos}")
    
    print(f"\n2. Quantidade de primos até {n}:")
    quantidade = contar_primos(n)
    print(f"   {quantidade} primos")
    
    print(f"\n3. Próximo primo após {n}:")
    proximo = proximo_primo(n)
    print(f"   {proximo}")
    
    print(f"\n4. Verificação de primos:")
    for num in [17, 18, 19, 20]:
        resultado = verificar_primo(num)
        print(f"   {num} é primo: {resultado}")
    
    print(f"\n5. Fatoração de 60:")
    fatores = fatorar_primos(60)
    print(f"   {fatores}")
    
    print(f"\n6. Primos gêmeos até {n}:")
    gemeos = primos_gemeos(n)
    print(f"   {gemeos}")


def demonstrar_uso_direto():
    """Demonstra o uso direto da função única."""
    print("\n\nUSO DIRETO DA FUNÇÃO ÚNICA")
    print("="*40)
    
    print("\nVerificação de primos:")
    numeros_teste = [2, 3, 4, 5, 17, 18, 19, 97, 100]
    for num in numeros_teste:
        resultado = eh_primo(num)
        print(f"   {num:3d} é primo: {resultado}")
    
    print("\nPróximos primos:")
    for num in [10, 20, 30, 40, 50]:
        proximo = proximo_primo(num)
        print(f"   Próximo primo após {num:2d}: {proximo}")


def main():
    """Função principal."""
    demonstrar_redundancia()
    demonstrar_refatoracao()
    demonstrar_uso_direto()
    
    print("\n\n" + "="*50)
    print("BENEFÍCIOS DA REFATORAÇÃO:")
    print("="*50)
    print("[OK] Elimina lógica redundante")
    print("[OK] Função única otimizada")
    print("[OK] Melhor performance")
    print("[OK] Código mais limpo")
    print("[OK] Fácil manutenção")
    print("[OK] Reutilização de código")


if __name__ == "__main__":
    main()
