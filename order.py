def bubble_sort(lista):
    """
    Implementa o algoritmo Bubble Sort para ordenar uma lista de inteiros.
    
    Args:
        lista (list): Lista de inteiros para ordenar
        
    Returns:
        list: Lista ordenada (cópia da original)
    """
    # Cria uma cópia da lista para não modificar a original
    lista_ordenada = lista.copy()
    n = len(lista_ordenada)
    
    # Se a lista estiver vazia ou tiver apenas um elemento, já está ordenada
    if n <= 1:
        return lista_ordenada
    
    # Algoritmo Bubble Sort
    for i in range(n):
        # Flag para otimização: se não houve trocas, a lista já está ordenada
        trocou = False
        
        for j in range(0, n - i - 1):
            if lista_ordenada[j] > lista_ordenada[j + 1]:
                # Troca os elementos
                lista_ordenada[j], lista_ordenada[j + 1] = lista_ordenada[j + 1], lista_ordenada[j]
                trocou = True
        
        # Se não houve trocas nesta iteração, a lista está ordenada
        if not trocou:
            break
    
    return lista_ordenada


def selection_sort(lista):
    """
    Implementa o algoritmo Selection Sort para ordenar uma lista de inteiros.
    
    Args:
        lista (list): Lista de inteiros para ordenar
        
    Returns:
        list: Lista ordenada (cópia da original)
    """
    lista_ordenada = lista.copy()
    n = len(lista_ordenada)
    
    if n <= 1:
        return lista_ordenada
    
    # Algoritmo Selection Sort
    for i in range(n):
        # Encontra o menor elemento na parte não ordenada
        indice_menor = i
        for j in range(i + 1, n):
            if lista_ordenada[j] < lista_ordenada[indice_menor]:
                indice_menor = j
        
        # Troca o menor elemento com o primeiro elemento não ordenado
        lista_ordenada[i], lista_ordenada[indice_menor] = lista_ordenada[indice_menor], lista_ordenada[i]
    
    return lista_ordenada


def insertion_sort(lista):
    """
    Implementa o algoritmo Insertion Sort para ordenar uma lista de inteiros.
    
    Args:
        lista (list): Lista de inteiros para ordenar
        
    Returns:
        list: Lista ordenada (cópia da original)
    """
    lista_ordenada = lista.copy()
    n = len(lista_ordenada)
    
    if n <= 1:
        return lista_ordenada
    
    # Algoritmo Insertion Sort
    for i in range(1, n):
        chave = lista_ordenada[i]
        j = i - 1
        
        # Move elementos maiores que a chave uma posição à frente
        while j >= 0 and lista_ordenada[j] > chave:
            lista_ordenada[j + 1] = lista_ordenada[j]
            j -= 1
        
        lista_ordenada[j + 1] = chave
    
    return lista_ordenada


def merge_sort(lista):
    """
    Implementa o algoritmo Merge Sort para ordenar uma lista de inteiros.
    
    Args:
        lista (list): Lista de inteiros para ordenar
        
    Returns:
        list: Lista ordenada (cópia da original)
    """
    lista_ordenada = lista.copy()
    n = len(lista_ordenada)
    
    if n <= 1:
        return lista_ordenada
    
    def merge(left, right):
        """Função auxiliar para mesclar duas listas ordenadas."""
        resultado = []
        i = j = 0
        
        # Mescla as duas listas ordenadas
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                resultado.append(left[i])
                i += 1
            else:
                resultado.append(right[j])
                j += 1
        
        # Adiciona os elementos restantes
        resultado.extend(left[i:])
        resultado.extend(right[j:])
        
        return resultado
    
    def merge_sort_recursivo(arr):
        """Função recursiva para dividir e conquistar."""
        if len(arr) <= 1:
            return arr
        
        meio = len(arr) // 2
        esquerda = merge_sort_recursivo(arr[:meio])
        direita = merge_sort_recursivo(arr[meio:])
        
        return merge(esquerda, direita)
    
    return merge_sort_recursivo(lista_ordenada)


def testar_algoritmos():
    """
    Função para testar todos os algoritmos de ordenação com diferentes casos.
    """
    # Casos de teste
    casos_teste = [
        [],  # Lista vazia
        [1],  # Lista com um elemento
        [5, 2, 8, 1, 9],  # Lista normal
        [3, 3, 3, 3],  # Todos os elementos iguais
        [9, 8, 7, 6, 5, 4, 3, 2, 1],  # Lista em ordem decrescente
        [1, 2, 3, 4, 5],  # Lista já ordenada
        [5, 2, 8, 2, 9, 1, 5, 3],  # Lista com duplicatas
        [-3, 1, -1, 5, -2, 0],  # Lista com números negativos
    ]
    
    algoritmos = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }
    
    print("TESTE DE ALGORITMOS DE ORDENAÇÃO")
    print("=" * 50)
    
    for i, caso in enumerate(casos_teste, 1):
        print(f"\nCaso {i}: {caso}")
        print("-" * 30)
        
        for nome, algoritmo in algoritmos.items():
            resultado = algoritmo(caso)
            print(f"{nome:15}: {resultado}")
        
        # Verifica se todos os algoritmos produzem o mesmo resultado
        resultados = [algoritmo(caso) for algoritmo in algoritmos.values()]
        if all(resultado == resultados[0] for resultado in resultados):
            print("OK - Todos os algoritmos produziram o mesmo resultado")
        else:
            print("ERRO - Algoritmos produziram resultados diferentes!")


def comparar_desempenho():
    """
    Função para comparar o desempenho dos diferentes algoritmos.
    """
    import time
    import random
    
    # Gera uma lista aleatória para teste de desempenho
    tamanho = 1000
    lista_teste = [random.randint(1, 1000) for _ in range(tamanho)]
    
    algoritmos = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }
    
    print(f"\nCOMPARAÇÃO DE DESEMPENHO (Lista com {tamanho} elementos)")
    print("=" * 60)
    
    tempos = {}
    
    for nome, algoritmo in algoritmos.items():
        inicio = time.time()
        resultado = algoritmo(lista_teste)
        fim = time.time()
        
        tempo_execucao = fim - inicio
        tempos[nome] = tempo_execucao
        
        print(f"{nome:15}: {tempo_execucao:.4f} segundos")
    
    # Encontra o algoritmo mais rápido
    algoritmo_mais_rapido = min(tempos, key=tempos.get)
    print(f"\nAlgoritmo mais rapido: {algoritmo_mais_rapido}")


def main():
    """
    Função principal do programa.
    """
    print("PROGRAMA DE ORDENAÇÃO DE LISTAS")
    print("=" * 40)
    print("Este programa implementa diferentes algoritmos de ordenação")
    print("sem usar funções internas do Python.")
    print()
    
    # Executa os testes
    testar_algoritmos()
    
    # Executa a comparação de desempenho automaticamente
    print("\n" + "=" * 50)
    print("Executando comparação de desempenho...")
    comparar_desempenho()
    
    print("\nPrograma finalizado!")


if __name__ == "__main__":
    main()
