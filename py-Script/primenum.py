"""
Verificação de Números Primos - Demonstração de Refatoração
Primeiro mostra lógica redundante, depois refatora para usar uma única função.
"""

import math
from typing import List, Set, Generator
import time


# ==================== VERSÃO INICIAL (COM LÓGICA REDUNDANTE) ====================

def listar_primos_ate_n_redundante(n: int) -> List[int]:
    """
    Lista todos os primos até n com lógica redundante.
    """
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


def contar_primos_ate_n_redundante(n: int) -> int:
    """
    Conta quantos primos existem até n com lógica redundante.
    """
    contador = 0
    
    for num in range(2, n + 1):
        # Lógica redundante: mesma verificação de primo
        eh_primo = True
        for i in range(2, num):
            if num % i == 0:
                eh_primo = False
                break
        
        if eh_primo:
            contador += 1
    
    return contador


def encontrar_proximo_primo_redundante(n: int) -> int:
    """
    Encontra o próximo primo após n com lógica redundante.
    """
    candidato = n + 1
    
    while True:
        # Lógica redundante: mesma verificação de primo
        eh_primo = True
        for i in range(2, candidato):
            if candidato % i == 0:
                eh_primo = False
                break
        
        if eh_primo:
            return candidato
        
        candidato += 1


def verificar_primo_redundante(n: int) -> bool:
    """
    Verifica se um número é primo com lógica redundante.
    """
    if n < 2:
        return False
    
    # Lógica redundante: mesma verificação
    for i in range(2, n):
        if n % i == 0:
            return False
    
    return True


def fatorar_numero_redundante(n: int) -> List[int]:
    """
    Fatora um número em primos com lógica redundante.
    """
    if n < 2:
        return []
    
    fatores = []
    divisor = 2
    
    while n > 1:
        # Lógica redundante: verificação de primo para cada divisor
        eh_primo = True
        for i in range(2, divisor):
            if divisor % i == 0:
                eh_primo = False
                break
        
        if eh_primo and n % divisor == 0:
            fatores.append(divisor)
            n //= divisor
        else:
            divisor += 1
    
    return fatores


def encontrar_gemeos_redundante(limite: int) -> List[tuple]:
    """
    Encontra pares de primos gêmeos com lógica redundante.
    """
    gemeos = []
    
    for i in range(2, limite - 1):
        # Lógica redundante: verificação dupla de primos
        eh_primo_i = True
        for j in range(2, i):
            if i % j == 0:
                eh_primo_i = False
                break
        
        eh_primo_i_plus_2 = True
        for j in range(2, i + 2):
            if (i + 2) % j == 0:
                eh_primo_i_plus_2 = False
                break
        
        if eh_primo_i and eh_primo_i_plus_2:
            gemeos.append((i, i + 2))
    
    return gemeos


# ==================== VERSÃO REFATORADA (FUNÇÃO ÚNICA) ====================

class PrimoUtils:
    """Classe utilitária para operações com números primos."""
    
    @staticmethod
    def eh_primo(n: int) -> bool:
        """
        Função única e otimizada para verificar se um número é primo.
        
        Args:
            n: Número a ser verificado
            
        Returns:
            True se o número for primo, False caso contrário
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
    
    @staticmethod
    def eh_primo_otimizado(n: int) -> bool:
        """
        Versão ainda mais otimizada usando cache de primos pequenos.
        """
        if n < 2:
            return False
        
        # Primos pequenos conhecidos
        primos_pequenos = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47}
        if n in primos_pequenos:
            return True
        
        if n % 2 == 0 or n % 3 == 0:
            return False
        
        # Verifica divisibilidade por 6k ± 1
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        
        return True
    
    @staticmethod
    def gerar_primos(limite: int) -> Generator[int, None, None]:
        """
        Gerador de números primos até um limite.
        """
        if limite >= 2:
            yield 2
        
        for num in range(3, limite + 1, 2):
            if PrimoUtils.eh_primo(num):
                yield num


# ==================== VERSÕES REFATORADAS DAS FUNÇÕES ====================

def listar_primos_ate_n(n: int) -> List[int]:
    """
    Lista todos os primos até n usando a função única.
    """
    return [p for p in PrimoUtils.gerar_primos(n)]


def contar_primos_ate_n(n: int) -> int:
    """
    Conta quantos primos existem até n usando a função única.
    """
    return sum(1 for _ in PrimoUtils.gerar_primos(n))


def encontrar_proximo_primo(n: int) -> int:
    """
    Encontra o próximo primo após n usando a função única.
    """
    candidato = n + 1
    while not PrimoUtils.eh_primo(candidato):
        candidato += 1
    return candidato


def verificar_primo(n: int) -> bool:
    """
    Verifica se um número é primo usando a função única.
    """
    return PrimoUtils.eh_primo(n)


def fatorar_numero(n: int) -> List[int]:
    """
    Fatora um número em primos usando a função única.
    """
    if n < 2:
        return []
    
    fatores = []
    divisor = 2
    
    while n > 1:
        if PrimoUtils.eh_primo(divisor) and n % divisor == 0:
            fatores.append(divisor)
            n //= divisor
        else:
            divisor += 1
    
    return fatores


def encontrar_gemeos(limite: int) -> List[tuple]:
    """
    Encontra pares de primos gêmeos usando a função única.
    """
    gemeos = []
    for i in range(2, limite - 1):
        if PrimoUtils.eh_primo(i) and PrimoUtils.eh_primo(i + 2):
            gemeos.append((i, i + 2))
    return gemeos


def encontrar_primos_em_sequencia(limite: int, tamanho: int = 3) -> List[List[int]]:
    """
    Encontra sequências de primos consecutivos.
    """
    sequencias = []
    primos = list(PrimoUtils.gerar_primos(limite))
    
    for i in range(len(primos) - tamanho + 1):
        sequencia = primos[i:i + tamanho]
        if all(sequencia[j] == sequencia[j-1] + 2 for j in range(1, len(sequencia))):
            sequencias.append(sequencia)
    
    return sequencias


def calcular_densidade_primos(limite: int) -> float:
    """
    Calcula a densidade de primos até um limite.
    """
    total_primos = contar_primos_ate_n(limite)
    return total_primos / limite if limite > 0 else 0


# ==================== FUNÇÕES DE DEMONSTRAÇÃO ====================

def demonstrar_versao_redundante():
    """Demonstra a versão com lógica redundante."""
    print("VERSÃO COM LÓGICA REDUNDANTE")
    print("="*50)
    
    n = 20
    
    print(f"\n1. Primos até {n}:")
    primos = listar_primos_ate_n_redundante(n)
    print(f"   {primos}")
    
    print(f"\n2. Quantidade de primos até {n}:")
    quantidade = contar_primos_ate_n_redundante(n)
    print(f"   {quantidade} primos")
    
    print(f"\n3. Próximo primo após {n}:")
    proximo = encontrar_proximo_primo_redundante(n)
    print(f"   {proximo}")
    
    print(f"\n4. Verificação de primos:")
    for num in [17, 18, 19, 20]:
        eh_primo = verificar_primo_redundante(num)
        print(f"   {num} é primo: {eh_primo}")
    
    print(f"\n5. Fatoração de 60:")
    fatores = fatorar_numero_redundante(60)
    print(f"   {fatores}")
    
    print(f"\n6. Primos gêmeos até {n}:")
    gemeos = encontrar_gemeos_redundante(n)
    print(f"   {gemeos}")


def demonstrar_versao_refatorada():
    """Demonstra a versão refatorada."""
    print("\n\nVERSÃO REFATORADA - FUNÇÃO ÚNICA")
    print("="*50)
    
    n = 20
    
    print(f"\n1. Primos até {n}:")
    primos = listar_primos_ate_n(n)
    print(f"   {primos}")
    
    print(f"\n2. Quantidade de primos até {n}:")
    quantidade = contar_primos_ate_n(n)
    print(f"   {quantidade} primos")
    
    print(f"\n3. Próximo primo após {n}:")
    proximo = encontrar_proximo_primo(n)
    print(f"   {proximo}")
    
    print(f"\n4. Verificação de primos:")
    for num in [17, 18, 19, 20]:
        eh_primo = verificar_primo(num)
        print(f"   {num} é primo: {eh_primo}")
    
    print(f"\n5. Fatoração de 60:")
    fatores = fatorar_numero(60)
    print(f"   {fatores}")
    
    print(f"\n6. Primos gêmeos até {n}:")
    gemeos = encontrar_gemeos(n)
    print(f"   {gemeos}")


def demonstrar_funcionalidades_extras():
    """Demonstra funcionalidades extras da versão refatorada."""
    print("\n\nFUNCIONALIDADES EXTRAS (VERSÃO REFATORADA)")
    print("="*50)
    
    print("\n1. Sequências de primos:")
    sequencias = encontrar_primos_em_sequencia(30, 3)
    for seq in sequencias:
        print(f"   {seq}")
    
    print("\n2. Densidade de primos:")
    for limite in [10, 100, 1000]:
        densidade = calcular_densidade_primos(limite)
        print(f"   Até {limite}: {densidade:.3f}")
    
    print("\n3. Gerador de primos:")
    print("   Primos até 30:", end=" ")
    for primo in PrimoUtils.gerar_primos(30):
        print(primo, end=" ")
    print()
    
    print("\n4. Comparação de algoritmos:")
    numero_teste = 97
    inicio = time.time()
    resultado1 = PrimoUtils.eh_primo(numero_teste)
    tempo1 = time.time() - inicio
    
    inicio = time.time()
    resultado2 = PrimoUtils.eh_primo_otimizado(numero_teste)
    tempo2 = time.time() - inicio
    
    print(f"   {numero_teste} é primo: {resultado1} (tempo: {tempo1:.6f}s)")
    print(f"   {numero_teste} é primo (otimizado): {resultado2} (tempo: {tempo2:.6f}s)")


def demonstrar_uso_direto():
    """Demonstra o uso direto da função única."""
    print("\n\nUSO DIRETO DA FUNÇÃO ÚNICA")
    print("="*50)
    
    print("\nVerificação de primos:")
    numeros_teste = [2, 3, 4, 5, 17, 18, 19, 97, 100]
    for num in numeros_teste:
        eh_primo = PrimoUtils.eh_primo(num)
        print(f"   {num:3d} é primo: {eh_primo}")
    
    print("\nPróximos primos:")
    for num in [10, 20, 30, 40, 50]:
        proximo = encontrar_proximo_primo(num)
        print(f"   Próximo primo após {num:2d}: {proximo}")


def main():
    """Função principal que demonstra ambas as versões."""
    demonstrar_versao_redundante()
    demonstrar_versao_refatorada()
    demonstrar_funcionalidades_extras()
    demonstrar_uso_direto()
    
    print("\n\n" + "="*50)
    print("VANTAGENS DA REFATORAÇÃO:")
    print("="*50)
    print("[OK] Elimina lógica redundante")
    print("[OK] Função única otimizada")
    print("[OK] Melhor performance")
    print("[OK] Código mais limpo")
    print("[OK] Fácil manutenção")
    print("[OK] Funcionalidades extras")
    print("[OK] Algoritmos otimizados")


if __name__ == "__main__":
    main()
