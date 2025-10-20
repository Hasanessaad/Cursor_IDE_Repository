"""
Exemplo simples de processamento de lista de números
"""

def processar_numeros(numeros):
    """
    Processa uma lista de números: remove duplicatas, ordena e calcula média.
    
    Args:
        numeros: Lista de números
        
    Returns:
        Dicionário com resultados
    """
    # Remove duplicatas mantendo ordem
    numeros_unicos = []
    for num in numeros:
        if num not in numeros_unicos:
            numeros_unicos.append(num)
    
    # Ordena a lista
    numeros_ordenados = sorted(numeros_unicos)
    
    # Calcula a média
    media = sum(numeros_ordenados) / len(numeros_ordenados) if numeros_ordenados else 0
    
    return {
        'original': numeros,
        'unicos': numeros_unicos,
        'ordenados': numeros_ordenados,
        'media': media,
        'total_original': len(numeros),
        'total_unicos': len(numeros_unicos)
    }


# Exemplo de uso
if __name__ == "__main__":
    # Lista com duplicatas
    lista = [5, 2, 8, 2, 1, 9, 5, 3, 7, 1, 4, 6, 8, 2]
    
    resultado = processar_numeros(lista)
    
    print("Lista Original:", resultado['original'])
    print("Duplicatas Removidas:", resultado['unicos'])
    print("Lista Ordenada:", resultado['ordenados'])
    print("Média:", round(resultado['media'], 2))
    print("Total Original:", resultado['total_original'])
    print("Total Únicos:", resultado['total_unicos'])
