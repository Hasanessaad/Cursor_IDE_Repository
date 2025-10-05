def fatorial(n):
    """
    Calcula o fatorial de um número usando recursão.
    
    Args:
        n (int): Número para calcular o fatorial
        
    Returns:
        int: O fatorial do número
        
    Raises:
        ValueError: Se n for negativo
    """
    # Caso extremo: número negativo
    if n < 0:
        raise ValueError("Fatorial não está definido para números negativos")
    
    # Caso base: fatorial de 0 é 1
    if n == 0:
        return 1
    
    # Caso recursivo: n! = n * (n-1)!
    return n * fatorial(n - 1)


def main():
    """
    Função principal para testar a função fatorial com diferentes casos.
    """
    # Casos de teste
    casos_teste = [0, 1, 5, 10]
    
    print("Testando a função fatorial:")
    print("-" * 30)
    
    for num in casos_teste:
        resultado = fatorial(num)
        print(f"fatorial({num}) = {resultado}")
    
    # Teste com número negativo
    print("\nTestando caso extremo (número negativo):")
    print("-" * 40)
    try:
        fatorial(-5)
    except ValueError as e:
        print(f"Erro capturado: {e}")


if __name__ == "__main__":
    main()