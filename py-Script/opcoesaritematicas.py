"""
Operações Aritméticas - Demonstração de Refatoração
Primeiro mostra código duplicado, depois refatora para usar uma única função.
"""

from typing import Union, List, Dict, Any
import operator


# ==================== VERSÃO INICIAL (COM CÓDIGO DUPLICADO) ====================

def calculadora_basica(a: float, b: float) -> Dict[str, float]:
    """
    Calculadora básica com código duplicado para cada operação.
    """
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
        resultado_divisao = float('inf')
    
    return {
        'soma': resultado_soma,
        'subtracao': resultado_subtracao,
        'multiplicacao': resultado_multiplicacao,
        'divisao': resultado_divisao
    }


def calcular_estatisticas(numeros: List[float]) -> Dict[str, float]:
    """
    Calcula estatísticas básicas com código duplicado.
    """
    if not numeros:
        return {}
    
    # Soma total
    soma_total = 0
    for num in numeros:
        soma_total = soma_total + num  # Código duplicado da operação de soma
    
    # Média (divisão)
    if len(numeros) != 0:
        media = soma_total / len(numeros)  # Código duplicado da operação de divisão
    else:
        media = 0
    
    # Produto de todos os números
    produto = 1
    for num in numeros:
        produto = produto * num  # Código duplicado da operação de multiplicação
    
    # Diferença entre maior e menor
    if len(numeros) > 1:
        maior = max(numeros)
        menor = min(numeros)
        diferenca = maior - menor  # Código duplicado da operação de subtração
    else:
        diferenca = 0
    
    return {
        'soma_total': soma_total,
        'media': media,
        'produto': produto,
        'diferenca': diferenca,
        'quantidade': len(numeros)
    }


def calcular_areas(comprimento: float, largura: float, altura: float = None) -> Dict[str, float]:
    """
    Calcula áreas e volumes com código duplicado.
    """
    # Área do retângulo (multiplicação)
    area_retangulo = comprimento * largura  # Código duplicado da multiplicação
    
    # Perímetro do retângulo (soma e multiplicação)
    perimetro = (comprimento + largura) * 2  # Código duplicado de soma e multiplicação
    
    # Volume (se altura fornecida)
    if altura is not None:
        volume = comprimento * largura * altura  # Código duplicado da multiplicação
    else:
        volume = 0
    
    # Área da superfície (se altura fornecida)
    if altura is not None:
        area_superficie = 2 * (comprimento * largura + comprimento * altura + largura * altura)
        # Múltiplas operações duplicadas: multiplicação e soma
    else:
        area_superficie = 0
    
    return {
        'area_retangulo': area_retangulo,
        'perimetro': perimetro,
        'volume': volume,
        'area_superficie': area_superficie
    }


def calcular_porcentagens(valor: float, porcentagem: float) -> Dict[str, float]:
    """
    Calcula porcentagens com código duplicado.
    """
    # Porcentagem do valor (multiplicação e divisão)
    valor_porcentagem = valor * porcentagem / 100  # Código duplicado de multiplicação e divisão
    
    # Valor aumentado (soma)
    valor_aumentado = valor + valor_porcentagem  # Código duplicado da soma
    
    # Valor diminuído (subtração)
    valor_diminuido = valor - valor_porcentagem  # Código duplicado da subtração
    
    # Razão (divisão)
    if valor != 0:
        razao = valor_porcentagem / valor  # Código duplicado da divisão
    else:
        razao = 0
    
    return {
        'valor_porcentagem': valor_porcentagem,
        'valor_aumentado': valor_aumentado,
        'valor_diminuido': valor_diminuido,
        'razao': razao
    }


# ==================== VERSÃO REFATORADA (FUNÇÃO ÚNICA) ====================

class OperacoesAritmeticas:
    """Classe para operações aritméticas reutilizáveis."""
    
    OPERACOES = {
        'somar': operator.add,
        'subtrair': operator.sub,
        'multiplicar': operator.mul,
        'dividir': operator.truediv
    }
    
    @staticmethod
    def calcular(operacao: str, a: Union[int, float], b: Union[int, float]) -> Union[float, None]:
        """
        Função única para realizar operações aritméticas.
        
        Args:
            operacao: Nome da operação ('somar', 'subtrair', 'multiplicar', 'dividir')
            a: Primeiro operando
            b: Segundo operando
            
        Returns:
            Resultado da operação ou None se operação inválida
        """
        if operacao not in OperacoesAritmeticas.OPERACOES:
            print(f"Operação '{operacao}' não suportada. Use: {list(OperacoesAritmeticas.OPERACOES.keys())}")
            return None
        
        try:
            if operacao == 'dividir' and b == 0:
                print("Erro: Divisão por zero!")
                return float('inf')
            
            return OperacoesAritmeticas.OPERACOES[operacao](a, b)
        except Exception as e:
            print(f"Erro na operação {operacao}: {e}")
            return None
    
    @staticmethod
    def calcular_multiplo(operacao: str, numeros: List[Union[int, float]]) -> Union[float, None]:
        """
        Aplica uma operação a uma lista de números.
        
        Args:
            operacao: Nome da operação
            numeros: Lista de números
            
        Returns:
            Resultado da operação aplicada sequencialmente
        """
        if not numeros:
            return None
        
        if len(numeros) == 1:
            return numeros[0]
        
        resultado = numeros[0]
        for num in numeros[1:]:
            resultado = OperacoesAritmeticas.calcular(operacao, resultado, num)
            if resultado is None:
                return None
        
        return resultado


# ==================== VERSÕES REFATORADAS DAS FUNÇÕES ====================

def calculadora_basica_refatorada(a: float, b: float) -> Dict[str, float]:
    """
    Calculadora básica usando a função única.
    """
    return {
        'soma': OperacoesAritmeticas.calcular('somar', a, b),
        'subtracao': OperacoesAritmeticas.calcular('subtrair', a, b),
        'multiplicacao': OperacoesAritmeticas.calcular('multiplicar', a, b),
        'divisao': OperacoesAritmeticas.calcular('dividir', a, b)
    }


def calcular_estatisticas_refatorada(numeros: List[float]) -> Dict[str, float]:
    """
    Calcula estatísticas usando a função única.
    """
    if not numeros:
        return {}
    
    # Soma total usando função única
    soma_total = OperacoesAritmeticas.calcular_multiplo('somar', numeros)
    
    # Média usando função única
    if len(numeros) > 0:
        media = OperacoesAritmeticas.calcular('dividir', soma_total, len(numeros))
    else:
        media = 0
    
    # Produto usando função única
    produto = OperacoesAritmeticas.calcular_multiplo('multiplicar', numeros)
    
    # Diferença usando função única
    if len(numeros) > 1:
        maior = max(numeros)
        menor = min(numeros)
        diferenca = OperacoesAritmeticas.calcular('subtrair', maior, menor)
    else:
        diferenca = 0
    
    return {
        'soma_total': soma_total,
        'media': media,
        'produto': produto,
        'diferenca': diferenca,
        'quantidade': len(numeros)
    }


def calcular_areas_refatorada(comprimento: float, largura: float, altura: float = None) -> Dict[str, float]:
    """
    Calcula áreas e volumes usando a função única.
    """
    # Área do retângulo
    area_retangulo = OperacoesAritmeticas.calcular('multiplicar', comprimento, largura)
    
    # Perímetro
    soma_lados = OperacoesAritmeticas.calcular('somar', comprimento, largura)
    perimetro = OperacoesAritmeticas.calcular('multiplicar', soma_lados, 2)
    
    # Volume
    if altura is not None:
        volume = OperacoesAritmeticas.calcular_multiplo('multiplicar', [comprimento, largura, altura])
    else:
        volume = 0
    
    # Área da superfície
    if altura is not None:
        area1 = OperacoesAritmeticas.calcular('multiplicar', comprimento, largura)
        area2 = OperacoesAritmeticas.calcular('multiplicar', comprimento, altura)
        area3 = OperacoesAritmeticas.calcular('multiplicar', largura, altura)
        soma_areas = OperacoesAritmeticas.calcular_multiplo('somar', [area1, area2, area3])
        area_superficie = OperacoesAritmeticas.calcular('multiplicar', soma_areas, 2)
    else:
        area_superficie = 0
    
    return {
        'area_retangulo': area_retangulo,
        'perimetro': perimetro,
        'volume': volume,
        'area_superficie': area_superficie
    }


def calcular_porcentagens_refatorada(valor: float, porcentagem: float) -> Dict[str, float]:
    """
    Calcula porcentagens usando a função única.
    """
    # Porcentagem do valor
    valor_porcentagem = OperacoesAritmeticas.calcular('dividir', 
        OperacoesAritmeticas.calcular('multiplicar', valor, porcentagem), 100)
    
    # Valor aumentado
    valor_aumentado = OperacoesAritmeticas.calcular('somar', valor, valor_porcentagem)
    
    # Valor diminuído
    valor_diminuido = OperacoesAritmeticas.calcular('subtrair', valor, valor_porcentagem)
    
    # Razão
    if valor != 0:
        razao = OperacoesAritmeticas.calcular('dividir', valor_porcentagem, valor)
    else:
        razao = 0
    
    return {
        'valor_porcentagem': valor_porcentagem,
        'valor_aumentado': valor_aumentado,
        'valor_diminuido': valor_diminuido,
        'razao': razao
    }


# ==================== FUNÇÕES DE DEMONSTRAÇÃO ====================

def demonstrar_versao_original():
    """Demonstra a versão original com código duplicado."""
    print("VERSÃO ORIGINAL - COM CÓDIGO DUPLICADO")
    print("="*50)
    
    # Teste calculadora básica
    print("\n1. Calculadora Básica:")
    resultado = calculadora_basica(10, 3)
    for operacao, valor in resultado.items():
        print(f"   {operacao}: {valor}")
    
    # Teste estatísticas
    print("\n2. Estatísticas:")
    numeros = [1, 2, 3, 4, 5]
    stats = calcular_estatisticas(numeros)
    for stat, valor in stats.items():
        print(f"   {stat}: {valor}")
    
    # Teste áreas
    print("\n3. Cálculo de Áreas:")
    areas = calcular_areas(5, 3, 2)
    for area, valor in areas.items():
        print(f"   {area}: {valor}")
    
    # Teste porcentagens
    print("\n4. Cálculo de Porcentagens:")
    porcentagens = calcular_porcentagens(100, 15)
    for calc, valor in porcentagens.items():
        print(f"   {calc}: {valor}")


def demonstrar_versao_refatorada():
    """Demonstra a versão refatorada com função única."""
    print("\n\nVERSÃO REFATORADA - FUNÇÃO ÚNICA")
    print("="*50)
    
    # Teste calculadora básica
    print("\n1. Calculadora Básica (Refatorada):")
    resultado = calculadora_basica_refatorada(10, 3)
    for operacao, valor in resultado.items():
        print(f"   {operacao}: {valor}")
    
    # Teste estatísticas
    print("\n2. Estatísticas (Refatoradas):")
    numeros = [1, 2, 3, 4, 5]
    stats = calcular_estatisticas_refatorada(numeros)
    for stat, valor in stats.items():
        print(f"   {stat}: {valor}")
    
    # Teste áreas
    print("\n3. Cálculo de Áreas (Refatorado):")
    areas = calcular_areas_refatorada(5, 3, 2)
    for area, valor in areas.items():
        print(f"   {area}: {valor}")
    
    # Teste porcentagens
    print("\n4. Cálculo de Porcentagens (Refatorado):")
    porcentagens = calcular_porcentagens_refatorada(100, 15)
    for calc, valor in porcentagens.items():
        print(f"   {calc}: {valor}")


def demonstrar_funcao_unica():
    """Demonstra o uso direto da função única."""
    print("\n\nDEMONSTRAÇÃO DA FUNÇÃO ÚNICA")
    print("="*50)
    
    print("\nOperações básicas:")
    print(f"   10 + 3 = {OperacoesAritmeticas.calcular('somar', 10, 3)}")
    print(f"   10 - 3 = {OperacoesAritmeticas.calcular('subtrair', 10, 3)}")
    print(f"   10 * 3 = {OperacoesAritmeticas.calcular('multiplicar', 10, 3)}")
    print(f"   10 / 3 = {OperacoesAritmeticas.calcular('dividir', 10, 3):.2f}")
    
    print("\nOperações com listas:")
    numeros = [2, 3, 4, 5]
    print(f"   Soma de {numeros} = {OperacoesAritmeticas.calcular_multiplo('somar', numeros)}")
    print(f"   Produto de {numeros} = {OperacoesAritmeticas.calcular_multiplo('multiplicar', numeros)}")
    
    print("\nTratamento de erros:")
    print(f"   10 / 0 = {OperacoesAritmeticas.calcular('dividir', 10, 0)}")
    print(f"   Operação inválida = {OperacoesAritmeticas.calcular('potenciar', 2, 3)}")


def main():
    """Função principal que demonstra ambas as versões."""
    demonstrar_versao_original()
    demonstrar_versao_refatorada()
    demonstrar_funcao_unica()
    
    print("\n\n" + "="*50)
    print("VANTAGENS DA REFATORAÇÃO:")
    print("="*50)
    print("[OK] Código mais limpo e organizado")
    print("[OK] Função única reutilizável")
    print("[OK] Tratamento de erros centralizado")
    print("[OK] Fácil manutenção e extensão")
    print("[OK] Menos duplicação de código")
    print("[OK] Melhor testabilidade")


if __name__ == "__main__":
    main()
