"""
Gerador de Tabuadas de Multiplicação
Imprime as tabuadas de multiplicação de 1 a 10 usando funções para evitar repetição.
"""

from typing import List, Optional


def gerar_tabuada(numero: int, limite: int = 10) -> List[tuple]:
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


def imprimir_tabuada(numero: int, limite: int = 10, formato: str = 'simples') -> None:
    """
    Imprime uma tabuada formatada.
    
    Args:
        numero: Número base para a tabuada
        limite: Limite superior da multiplicação
        formato: Tipo de formatação ('simples', 'detalhado', 'compacto')
    """
    tabuada = gerar_tabuada(numero, limite)
    
    if formato == 'simples':
        print(f"\nTabuada do {numero}:")
        print("-" * 20)
        for multiplicador, resultado in tabuada:
            print(f"{numero} x {multiplicador:2d} = {resultado:3d}")
    
    elif formato == 'detalhado':
        print(f"\n{'='*30}")
        print(f"    TABUADA DO {numero}")
        print(f"{'='*30}")
        for multiplicador, resultado in tabuada:
            print(f"  {numero} × {multiplicador:2d} = {resultado:3d}")
        print(f"{'='*30}")
    
    elif formato == 'compacto':
        print(f"\nTabuada do {numero}: ", end="")
        resultados = [str(resultado) for _, resultado in tabuada]
        print(" | ".join([f"{numero}×{i}={resultado}" for i, resultado in enumerate(resultados, 1)]))


def imprimir_todas_tabuadas(inicio: int = 1, fim: int = 10, formato: str = 'simples') -> None:
    """
    Imprime todas as tabuadas de um intervalo.
    
    Args:
        inicio: Número inicial (padrão: 1)
        fim: Número final (padrão: 10)
        formato: Tipo de formatação
    """
    print(f"\n{'='*50}")
    print(f"    TABUADAS DE MULTIPLICAÇÃO ({inicio} a {fim})")
    print(f"{'='*50}")
    
    for numero in range(inicio, fim + 1):
        imprimir_tabuada(numero, formato=formato)
    
    print(f"\n{'='*50}")


def imprimir_tabuada_em_linha(inicio: int = 1, fim: int = 10, multiplicador: int = 1) -> None:
    """
    Imprime uma linha específica de todas as tabuadas.
    
    Args:
        inicio: Número inicial das tabuadas
        fim: Número final das tabuadas
        multiplicador: Qual linha das tabuadas (ex: 1x, 2x, 3x...)
    """
    print(f"\nLinha {multiplicador}x de todas as tabuadas:")
    print("-" * 50)
    
    resultados = []
    for numero in range(inicio, fim + 1):
        resultado = numero * multiplicador
        resultados.append(f"{numero}×{multiplicador}={resultado:2d}")
    
    print(" | ".join(resultados))


def imprimir_tabuada_em_coluna(inicio: int = 1, fim: int = 10, limite: int = 10) -> None:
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


def salvar_tabuadas_arquivo(arquivo: str, inicio: int = 1, fim: int = 10, limite: int = 10) -> None:
    """
    Salva as tabuadas em um arquivo de texto.
    
    Args:
        arquivo: Nome do arquivo para salvar
        inicio: Número inicial das tabuadas
        fim: Número final das tabuadas
        limite: Limite superior da multiplicação
    """
    try:
        with open(arquivo, 'w', encoding='utf-8') as f:
            f.write(f"TABUADAS DE MULTIPLICAÇÃO ({inicio} a {fim})\n")
            f.write("=" * 50 + "\n\n")
            
            for numero in range(inicio, fim + 1):
                f.write(f"Tabuada do {numero}:\n")
                f.write("-" * 20 + "\n")
                
                tabuada = gerar_tabuada(numero, limite)
                for multiplicador, resultado in tabuada:
                    f.write(f"{numero} x {multiplicador:2d} = {resultado:3d}\n")
                f.write("\n")
        
        print(f"Tabuadas salvas com sucesso no arquivo: {arquivo}")
    
    except Exception as e:
        print(f"Erro ao salvar arquivo: {e}")


def menu_interativo() -> None:
    """
    Menu interativo para o usuário escolher opções.
    """
    while True:
        print("\n" + "="*50)
        print("    GERADOR DE TABUADAS")
        print("="*50)
        print("1. Imprimir tabuada específica")
        print("2. Imprimir todas as tabuadas (1-10)")
        print("3. Imprimir linha específica de todas as tabuadas")
        print("4. Imprimir tabuadas em colunas")
        print("5. Salvar tabuadas em arquivo")
        print("6. Sair")
        print("-"*50)
        
        try:
            opcao = input("Escolha uma opção (1-6): ").strip()
            
            if opcao == '1':
                numero = int(input("Digite o número da tabuada: "))
                formato = input("Formato (simples/detalhado/compacto) [simples]: ").strip() or 'simples'
                imprimir_tabuada(numero, formato=formato)
            
            elif opcao == '2':
                formato = input("Formato (simples/detalhado/compacto) [simples]: ").strip() or 'simples'
                imprimir_todas_tabuadas(formato=formato)
            
            elif opcao == '3':
                multiplicador = int(input("Digite o multiplicador (1-10): "))
                imprimir_tabuada_em_linha(multiplicador=multiplicador)
            
            elif opcao == '4':
                imprimir_tabuada_em_coluna()
            
            elif opcao == '5':
                arquivo = input("Nome do arquivo [tabuadas.txt]: ").strip() or 'tabuadas.txt'
                salvar_tabuadas_arquivo(arquivo)
            
            elif opcao == '6':
                print("Saindo...")
                break
            
            else:
                print("Opção inválida! Tente novamente.")
        
        except ValueError:
            print("Erro: Digite um número válido!")
        except KeyboardInterrupt:
            print("\nSaindo...")
            break


def main():
    """Função principal com exemplos de uso."""
    
    print("EXEMPLOS DE TABUADAS")
    print("="*50)
    
    # Exemplo 1: Tabuada simples
    print("\n1. Tabuada simples do 5:")
    imprimir_tabuada(5, formato='simples')
    
    # Exemplo 2: Tabuada detalhada
    print("\n2. Tabuada detalhada do 7:")
    imprimir_tabuada(7, formato='detalhado')
    
    # Exemplo 3: Tabuada compacta
    print("\n3. Tabuada compacta do 3:")
    imprimir_tabuada(3, formato='compacto')
    
    # Exemplo 4: Linha específica
    print("\n4. Linha 5x de todas as tabuadas:")
    imprimir_tabuada_em_linha(multiplicador=5)
    
    # Exemplo 5: Tabuadas em colunas (apenas 1-5 para não ficar muito longo)
    print("\n5. Tabuadas em colunas (1-5):")
    imprimir_tabuada_em_coluna(1, 5, 10)
    
    # Exemplo 6: Salvar em arquivo
    print("\n6. Salvando tabuadas 1-3 em arquivo...")
    salvar_tabuadas_arquivo('exemplo_tabuadas.txt', 1, 3, 10)
    
    # Menu interativo
    print("\n" + "="*50)
    resposta = input("Deseja usar o menu interativo? (s/n): ").strip().lower()
    if resposta in ['s', 'sim', 'y', 'yes']:
        menu_interativo()


if __name__ == "__main__":
    main()
