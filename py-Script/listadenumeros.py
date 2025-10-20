"""
Processador de Lista de Números
Remove duplicatas, ordena e calcula a média de uma lista de números.
"""

from typing import List, Union
import statistics


class ProcessadorNumeros:
    """Classe para processar listas de números com operações comuns."""
    
    def __init__(self, numeros: List[Union[int, float]]):
        """
        Inicializa o processador com uma lista de números.
        
        Args:
            numeros: Lista de números (int ou float)
        """
        self.numeros_originais = numeros.copy()
        self.numeros_processados = None
    
    def remover_duplicatas(self) -> List[Union[int, float]]:
        """
        Remove duplicatas da lista mantendo a ordem original.
        
        Returns:
            Lista sem duplicatas
        """
        numeros_unicos = []
        for numero in self.numeros_originais:
            if numero not in numeros_unicos:
                numeros_unicos.append(numero)
        return numeros_unicos
    
    def ordenar_crescente(self, numeros: List[Union[int, float]]) -> List[Union[int, float]]:
        """
        Ordena a lista em ordem crescente.
        
        Args:
            numeros: Lista de números para ordenar
            
        Returns:
            Lista ordenada
        """
        return sorted(numeros)
    
    def ordenar_decrescente(self, numeros: List[Union[int, float]]) -> List[Union[int, float]]:
        """
        Ordena a lista em ordem decrescente.
        
        Args:
            numeros: Lista de números para ordenar
            
        Returns:
            Lista ordenada
        """
        return sorted(numeros, reverse=True)
    
    def calcular_media(self, numeros: List[Union[int, float]]) -> float:
        """
        Calcula a média aritmética dos números.
        
        Args:
            numeros: Lista de números
            
        Returns:
            Média dos números
        """
        if not numeros:
            return 0.0
        return statistics.mean(numeros)
    
    def calcular_estatisticas(self, numeros: List[Union[int, float]]) -> dict:
        """
        Calcula estatísticas básicas da lista.
        
        Args:
            numeros: Lista de números
            
        Returns:
            Dicionário com estatísticas
        """
        if not numeros:
            return {
                'media': 0.0,
                'mediana': 0.0,
                'moda': None,
                'minimo': None,
                'maximo': None,
                'desvio_padrao': 0.0
            }
        
        return {
            'media': statistics.mean(numeros),
            'mediana': statistics.median(numeros),
            'moda': statistics.mode(numeros) if len(set(numeros)) < len(numeros) else None,
            'minimo': min(numeros),
            'maximo': max(numeros),
            'desvio_padrao': statistics.stdev(numeros) if len(numeros) > 1 else 0.0
        }
    
    def processar_completo(self, ordenacao: str = 'crescente') -> dict:
        """
        Processa a lista completa: remove duplicatas, ordena e calcula estatísticas.
        
        Args:
            ordenacao: 'crescente' ou 'decrescente'
            
        Returns:
            Dicionário com resultados do processamento
        """
        # Remove duplicatas
        numeros_unicos = self.remover_duplicatas()
        
        # Ordena conforme solicitado
        if ordenacao == 'decrescente':
            numeros_ordenados = self.ordenar_decrescente(numeros_unicos)
        else:
            numeros_ordenados = self.ordenar_crescente(numeros_unicos)
        
        # Calcula estatísticas
        estatisticas = self.calcular_estatisticas(numeros_ordenados)
        
        # Armazena resultado processado
        self.numeros_processados = numeros_ordenados
        
        return {
            'numeros_originais': self.numeros_originais,
            'numeros_unicos': numeros_unicos,
            'numeros_ordenados': numeros_ordenados,
            'estatisticas': estatisticas,
            'total_original': len(self.numeros_originais),
            'total_unicos': len(numeros_unicos),
            'duplicatas_removidas': len(self.numeros_originais) - len(numeros_unicos)
        }


def processar_lista_numeros(numeros: List[Union[int, float]], 
                           ordenacao: str = 'crescente') -> dict:
    """
    Função utilitária para processar uma lista de números.
    
    Args:
        numeros: Lista de números para processar
        ordenacao: 'crescente' ou 'decrescente'
        
    Returns:
        Dicionário com resultados do processamento
    """
    processador = ProcessadorNumeros(numeros)
    return processador.processar_completo(ordenacao)


def exibir_resultados(resultado: dict) -> None:
    """
    Exibe os resultados do processamento de forma formatada.
    
    Args:
        resultado: Dicionário com resultados do processamento
    """
    print("=" * 50)
    print("PROCESSAMENTO DE LISTA DE NÚMEROS")
    print("=" * 50)
    
    print(f"\n[INFO] Lista Original ({resultado['total_original']} números):")
    print(f"   {resultado['numeros_originais']}")
    
    print(f"\n[FILTRO] Duplicatas Removidas: {resultado['duplicatas_removidas']}")
    print(f"[UNICO] Lista Única ({resultado['total_unicos']} números):")
    print(f"   {resultado['numeros_unicos']}")
    
    print(f"\n[ORDENADO] Lista Ordenada:")
    print(f"   {resultado['numeros_ordenados']}")
    
    print(f"\n[STATS] Estatísticas:")
    stats = resultado['estatisticas']
    print(f"   • Média: {stats['media']:.2f}")
    print(f"   • Mediana: {stats['mediana']:.2f}")
    print(f"   • Mínimo: {stats['minimo']}")
    print(f"   • Máximo: {stats['maximo']}")
    print(f"   • Desvio Padrão: {stats['desvio_padrao']:.2f}")
    if stats['moda'] is not None:
        print(f"   • Moda: {stats['moda']}")
    else:
        print(f"   • Moda: Não há moda (todos os números são únicos)")


def main():
    """Função principal com exemplos de uso."""
    
    # Exemplo 1: Lista com duplicatas
    print("EXEMPLO 1: Lista com duplicatas")
    numeros1 = [5, 2, 8, 2, 1, 9, 5, 3, 7, 1, 4, 6, 8, 2]
    resultado1 = processar_lista_numeros(numeros1)
    exibir_resultados(resultado1)
    
    print("\n" + "=" * 70 + "\n")
    
    # Exemplo 2: Lista com números decimais
    print("EXEMPLO 2: Lista com números decimais (ordenação decrescente)")
    numeros2 = [3.5, 1.2, 4.8, 2.1, 3.5, 5.7, 1.2, 4.8, 2.9]
    resultado2 = processar_lista_numeros(numeros2, 'decrescente')
    exibir_resultados(resultado2)
    
    print("\n" + "=" * 70 + "\n")
    
    # Exemplo 3: Lista já sem duplicatas
    print("EXEMPLO 3: Lista sem duplicatas")
    numeros3 = [10, 7, 3, 1, 9, 4, 6, 2, 8, 5]
    resultado3 = processar_lista_numeros(numeros3)
    exibir_resultados(resultado3)
    
    print("\n" + "=" * 70 + "\n")
    
    # Exemplo 4: Lista vazia
    print("EXEMPLO 4: Lista vazia")
    numeros4 = []
    resultado4 = processar_lista_numeros(numeros4)
    exibir_resultados(resultado4)


if __name__ == "__main__":
    main()
