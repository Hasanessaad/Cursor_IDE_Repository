"""
Versão Simples - Gerador de Tabuadas
Imprime as tabuadas de multiplicação de 1 a 10 usando funções.
"""

def gerar_tabuada(numero, limite=10):
    """
    Gera a tabuada de multiplicação para um número específico.
    
    Args:
        numero: Número base para a tabuada
        limite: Limite superior da multiplicação (padrão: 10)
        
    Returns:
        Lista de tuplas (multiplicador, resultado)
    """
    tabuada = []
    for i in range(1, limite + 1):
        resultado = numero * i
        tabuada.append((i, resultado))
    return tabuada


def imprimir_tabuada(numero, limite=10):
    """
    Imprime uma tabuada formatada.
    
    Args:
        numero: Número base para a tabuada
        limite: Limite superior da multiplicação
    """
    tabuada = gerar_tabuada(numero, limite)
    
    print(f"\nTabuada do {numero}:")
    print("-" * 20)
    for multiplicador, resultado in tabuada:
        print(f"{numero} x {multiplicador:2d} = {resultado:3d}")


def imprimir_todas_tabuadas(inicio=1, fim=10):
    """
    Imprime todas as tabuadas de um intervalo.
    
    Args:
        inicio: Número inicial (padrão: 1)
        fim: Número final (padrão: 10)
    """
    print(f"\n{'='*50}")
    print(f"    TABUADAS DE MULTIPLICAÇÃO ({inicio} a {fim})")
    print(f"{'='*50}")
    
    for numero in range(inicio, fim + 1):
        imprimir_tabuada(numero)
    
    print(f"\n{'='*50}")


def imprimir_tabuada_em_linha(multiplicador=1, inicio=1, fim=10):
    """
    Imprime uma linha específica de todas as tabuadas.
    
    Args:
        multiplicador: Qual linha das tabuadas (ex: 1x, 2x, 3x...)
        inicio: Número inicial das tabuadas
        fim: Número final das tabuadas
    """
    print(f"\nLinha {multiplicador}x de todas as tabuadas:")
    print("-" * 50)
    
    resultados = []
    for numero in range(inicio, fim + 1):
        resultado = numero * multiplicador
        resultados.append(f"{numero}×{multiplicador}={resultado:2d}")
    
    print(" | ".join(resultados))


def imprimir_tabuada_em_coluna(inicio=1, fim=10, limite=10):
    """
    Imprime todas as tabuadas organizadas em colunas.
    
    Args:
        inicio: Número inicial das tabuadas
        fim: Número final das tabuadas
        limite: Limite superior da multiplicação
    """
    print(f"\n{'='*80}")
    print(f"    TABUADAS EM COLUNAS ({inicio} a {fim})")
    print(f"{'='*80}")
    
    # Cabeçalho
    cabecalho = "Nº | " + " | ".join([f"{i:2d}x" for i in range(1, limite + 1)])
    print(cabecalho)
    print("-" * len(cabecalho))
    
    # Linhas das tabuadas
    for numero in range(inicio, fim + 1):
        linha = f"{numero:2d} | " + " | ".join([f"{numero * i:2d}" for i in range(1, limite + 1)])
        print(linha)
    
    print(f"{'='*80}")


def main():
    """Função principal com exemplos de uso."""
    
    print("GERADOR DE TABUADAS - VERSÃO SIMPLES")
    print("="*50)
    
    # Exemplo 1: Tabuada específica
    print("\n1. Tabuada do 5:")
    imprimir_tabuada(5)
    
    # Exemplo 2: Todas as tabuadas de 1 a 3
    print("\n2. Todas as tabuadas de 1 a 3:")
    imprimir_todas_tabuadas(1, 3)
    
    # Exemplo 3: Linha específica (5x)
    print("\n3. Linha 5x de todas as tabuadas:")
    imprimir_tabuada_em_linha(5)
    
    # Exemplo 4: Tabuadas em colunas (1-5)
    print("\n4. Tabuadas em colunas (1-5):")
    imprimir_tabuada_em_coluna(1, 5, 10)
    
    # Exemplo 5: Demonstração de reutilização
    print("\n5. Demonstração - Tabuadas de 6 a 8:")
    for i in range(6, 9):
        imprimir_tabuada(i)


if __name__ == "__main__":
    main()
