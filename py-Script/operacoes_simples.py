"""
Versão Simples - Demonstração de Refatoração de Operações Aritméticas
Mostra código duplicado e depois a versão refatorada.
"""

# ==================== VERSÃO COM CÓDIGO DUPLICADO ====================

def calculadora_duplicada(a, b):
    """Versão com código duplicado para cada operação."""
    # Soma
    resultado_soma = a + b
    
    # Subtração  
    resultado_subtracao = a - b
    
    # Multiplicação
    resultado_multiplicacao = a * b
    
    # Divisão
    if b != 0:
        resultado_divisao = a / b
    else:
        resultado_divisao = "Erro: Divisão por zero"
    
    return {
        'soma': resultado_soma,
        'subtracao': resultado_subtracao,
        'multiplicacao': resultado_multiplicacao,
        'divisao': resultado_divisao
    }


def estatisticas_duplicadas(numeros):
    """Cálculo de estatísticas com código duplicado."""
    if not numeros:
        return {}
    
    # Soma (código duplicado)
    soma = 0
    for num in numeros:
        soma = soma + num  # Operação de soma duplicada
    
    # Média (código duplicado)
    if len(numeros) > 0:
        media = soma / len(numeros)  # Operação de divisão duplicada
    else:
        media = 0
    
    # Produto (código duplicado)
    produto = 1
    for num in numeros:
        produto = produto * num  # Operação de multiplicação duplicada
    
    return {
        'soma': soma,
        'media': media,
        'produto': produto,
        'quantidade': len(numeros)
    }


# ==================== VERSÃO REFATORADA ====================

def operacao_aritmetica(operacao, a, b):
    """
    Função única para operações aritméticas.
    
    Args:
        operacao: 'somar', 'subtrair', 'multiplicar', 'dividir'
        a: Primeiro número
        b: Segundo número
    
    Returns:
        Resultado da operação
    """
    if operacao == 'somar':
        return a + b
    elif operacao == 'subtrair':
        return a - b
    elif operacao == 'multiplicar':
        return a * b
    elif operacao == 'dividir':
        if b == 0:
            return "Erro: Divisão por zero"
        return a / b
    else:
        return "Operação inválida"


def calculadora_refatorada(a, b):
    """Versão refatorada usando a função única."""
    return {
        'soma': operacao_aritmetica('somar', a, b),
        'subtracao': operacao_aritmetica('subtrair', a, b),
        'multiplicacao': operacao_aritmetica('multiplicar', a, b),
        'divisao': operacao_aritmetica('dividir', a, b)
    }


def estatisticas_refatoradas(numeros):
    """Cálculo de estatísticas usando a função única."""
    if not numeros:
        return {}
    
    # Soma usando função única
    soma = numeros[0]
    for num in numeros[1:]:
        soma = operacao_aritmetica('somar', soma, num)
    
    # Média usando função única
    if len(numeros) > 0:
        media = operacao_aritmetica('dividir', soma, len(numeros))
    else:
        media = 0
    
    # Produto usando função única
    produto = numeros[0]
    for num in numeros[1:]:
        produto = operacao_aritmetica('multiplicar', produto, num)
    
    return {
        'soma': soma,
        'media': media,
        'produto': produto,
        'quantidade': len(numeros)
    }


# ==================== DEMONSTRAÇÃO ====================

def demonstrar_duplicacao():
    """Demonstra a versão com código duplicado."""
    print("VERSÃO COM CÓDIGO DUPLICADO")
    print("="*40)
    
    print("\n1. Calculadora:")
    resultado = calculadora_duplicada(10, 3)
    for op, valor in resultado.items():
        print(f"   {op}: {valor}")
    
    print("\n2. Estatísticas:")
    numeros = [2, 4, 6, 8]
    stats = estatisticas_duplicadas(numeros)
    for stat, valor in stats.items():
        print(f"   {stat}: {valor}")


def demonstrar_refatoracao():
    """Demonstra a versão refatorada."""
    print("\n\nVERSÃO REFATORADA - FUNÇÃO ÚNICA")
    print("="*40)
    
    print("\n1. Calculadora (Refatorada):")
    resultado = calculadora_refatorada(10, 3)
    for op, valor in resultado.items():
        print(f"   {op}: {valor}")
    
    print("\n2. Estatísticas (Refatoradas):")
    numeros = [2, 4, 6, 8]
    stats = estatisticas_refatoradas(numeros)
    for stat, valor in stats.items():
        print(f"   {stat}: {valor}")
    
    print("\n3. Uso Direto da Função Única:")
    print(f"   5 + 3 = {operacao_aritmetica('somar', 5, 3)}")
    print(f"   5 - 3 = {operacao_aritmetica('subtrair', 5, 3)}")
    print(f"   5 * 3 = {operacao_aritmetica('multiplicar', 5, 3)}")
    print(f"   5 / 3 = {operacao_aritmetica('dividir', 5, 3):.2f}")
    print(f"   5 / 0 = {operacao_aritmetica('dividir', 5, 0)}")


def main():
    """Função principal."""
    demonstrar_duplicacao()
    demonstrar_refatoracao()
    
    print("\n\n" + "="*50)
    print("BENEFÍCIOS DA REFATORAÇÃO:")
    print("="*50)
    print("[OK] Elimina duplicação de código")
    print("[OK] Centraliza lógica de operações")
    print("[OK] Facilita manutenção")
    print("[OK] Melhora legibilidade")
    print("[OK] Permite reutilização")


if __name__ == "__main__":
    main()
