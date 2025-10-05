def segundo_maior(lista):
    """
    Encontra o segundo maior número em uma lista.
    
    Args:
        lista: Lista de números
        
    Returns:
        O segundo maior número, ou None se não houver segundo maior
    """
    # Verifica se a lista está vazia ou tem apenas um elemento
    if len(lista) < 2:
        return None
    
    # Remove duplicatas e ordena em ordem decrescente
    numeros_unicos = sorted(set(lista), reverse=True)
    
    # Se após remover duplicatas só restou um número, não há segundo maior
    if len(numeros_unicos) < 2:
        return None
    
    # Retorna o segundo elemento (índice 1) da lista ordenada
    return numeros_unicos[1]


def segundo_maior_alternativo(lista):
    """
    Versão alternativa que encontra o segundo maior sem usar set().
    Mais eficiente para listas grandes.
    """
    if len(lista) < 2:
        return None
    
    # Encontra o maior número
    maior = max(lista)
    
    # Encontra o segundo maior (maior número que não seja igual ao maior)
    segundo_maior = None
    for num in lista:
        if num < maior and (segundo_maior is None or num > segundo_maior):
            segundo_maior = num
    
    return segundo_maior


# Casos de teste
if __name__ == "__main__":
    # Teste 1: Lista normal com valores diferentes
    lista1 = [3, 1, 4, 1, 5, 9, 2, 6]
    print(f"Lista: {lista1}")
    print(f"Segundo maior: {segundo_maior(lista1)}")
    print(f"Segundo maior (alternativo): {segundo_maior_alternativo(lista1)}")
    print()
    
    # Teste 2: Lista com valores repetidos
    lista2 = [5, 5, 5, 3, 3, 2]
    print(f"Lista: {lista2}")
    print(f"Segundo maior: {segundo_maior(lista2)}")
    print(f"Segundo maior (alternativo): {segundo_maior_alternativo(lista2)}")
    print()
    
    # Teste 3: Lista com apenas um elemento
    lista3 = [42]
    print(f"Lista: {lista3}")
    print(f"Segundo maior: {segundo_maior(lista3)}")
    print(f"Segundo maior (alternativo): {segundo_maior_alternativo(lista3)}")
    print()
    
    # Teste 4: Lista vazia
    lista4 = []
    print(f"Lista: {lista4}")
    print(f"Segundo maior: {segundo_maior(lista4)}")
    print(f"Segundo maior (alternativo): {segundo_maior_alternativo(lista4)}")
    print()
    
    # Teste 5: Todos os elementos iguais
    lista5 = [7, 7, 7, 7]
    print(f"Lista: {lista5}")
    print(f"Segundo maior: {segundo_maior(lista5)}")
    print(f"Segundo maior (alternativo): {segundo_maior_alternativo(lista5)}")
    print()
    
    # Teste 6: Lista com números negativos
    lista6 = [-1, -5, -3, -10, -2]
    print(f"Lista: {lista6}")
    print(f"Segundo maior: {segundo_maior(lista6)}")
    print(f"Segundo maior (alternativo): {segundo_maior_alternativo(lista6)}")
