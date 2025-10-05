def calcular_media_notas(notas_alunos):
    """
    Calcula a média das notas dos alunos a partir de um dicionário.
    
    Args:
        notas_alunos: Dicionário com formato {nome: nota}
        
    Returns:
        A média das notas ou None se o dicionário estiver vazio
    """
    # Verifica se o dicionário está vazio
    if not notas_alunos:
        return None
    
    # Calcula a média das notas
    soma_notas = sum(notas_alunos.values())
    media = soma_notas / len(notas_alunos)
    
    return media


def calcular_media_notas_detalhada(notas_alunos):
    """
    Versão mais detalhada que retorna informações adicionais sobre as notas.
    
    Args:
        notas_alunos: Dicionário com formato {nome: nota}
        
    Returns:
        Dicionário com média, total de alunos, maior nota, menor nota
    """
    if not notas_alunos:
        return {
            'media': None,
            'total_alunos': 0,
            'maior_nota': None,
            'menor_nota': None,
            'soma_notas': 0
        }
    
    notas = list(notas_alunos.values())
    
    return {
        'media': sum(notas) / len(notas),
        'total_alunos': len(notas),
        'maior_nota': max(notas),
        'menor_nota': min(notas),
        'soma_notas': sum(notas)
    }


def exibir_relatorio_notas(notas_alunos):
    """
    Exibe um relatório completo das notas dos alunos.
    
    Args:
        notas_alunos: Dicionário com formato {nome: nota}
    """
    print("=" * 50)
    print("RELATÓRIO DE NOTAS DOS ALUNOS")
    print("=" * 50)
    
    if not notas_alunos:
        print("❌ Nenhuma nota encontrada!")
        return
    
    # Exibe as notas individuais
    print("\n📊 NOTAS INDIVIDUAIS:")
    for nome, nota in notas_alunos.items():
        print(f"  {nome}: {nota:.1f}")
    
    # Calcula estatísticas
    estatisticas = calcular_media_notas_detalhada(notas_alunos)
    
    print(f"\n📈 ESTATÍSTICAS:")
    print(f"  Total de alunos: {estatisticas['total_alunos']}")
    print(f"  Soma das notas: {estatisticas['soma_notas']:.1f}")
    print(f"  Média da turma: {estatisticas['media']:.2f}")
    print(f"  Maior nota: {estatisticas['maior_nota']:.1f}")
    print(f"  Menor nota: {estatisticas['menor_nota']:.1f}")
    
    # Classifica a média
    media = estatisticas['media']
    if media >= 9.0:
        classificacao = "EXCELENTE"
    elif media >= 8.0:
        classificacao = "MUITO BOM"
    elif media >= 7.0:
        classificacao = "BOM"
    elif media >= 6.0:
        classificacao = "REGULAR"
    else:
        classificacao = "PRECISA MELHORAR"
    
    print(f"  Classificação: {classificacao}")


# Casos de teste
if __name__ == "__main__":
    print("🎓 CALCULADORA DE MÉDIA DE NOTAS DOS ALUNOS")
    print("=" * 60)
    
    # Teste 1: Dicionário normal com várias notas
    print("\n📚 TESTE 1: Turma com várias notas")
    notas1 = {
        "Ana": 8.5,
        "Bruno": 7.2,
        "Carlos": 9.1,
        "Diana": 6.8,
        "Eduardo": 8.9
    }
    exibir_relatorio_notas(notas1)
    
    # Teste 2: Dicionário vazio
    print("\n📚 TESTE 2: Dicionário vazio")
    notas2 = {}
    exibir_relatorio_notas(notas2)
    
    # Teste 3: Apenas um aluno
    print("\n📚 TESTE 3: Apenas um aluno")
    notas3 = {"João": 7.5}
    exibir_relatorio_notas(notas3)
    
    # Teste 4: Notas com valores decimais
    print("\n📚 TESTE 4: Notas com valores decimais")
    notas4 = {
        "Maria": 9.7,
        "Pedro": 8.3,
        "Sofia": 7.9,
        "Lucas": 6.2,
        "Isabella": 8.8,
        "Gabriel": 7.1
    }
    exibir_relatorio_notas(notas4)
    
    # Teste 5: Notas baixas
    print("\n📚 TESTE 5: Turma com notas baixas")
    notas5 = {
        "Aluno1": 4.5,
        "Aluno2": 5.2,
        "Aluno3": 3.8,
        "Aluno4": 4.9
    }
    exibir_relatorio_notas(notas5)
    
    # Demonstração das funções básicas
    print("\n🔧 DEMONSTRAÇÃO DAS FUNÇÕES BÁSICAS:")
    print(f"Média simples (Teste 1): {calcular_media_notas(notas1):.2f}")
    print(f"Média simples (Teste 2): {calcular_media_notas(notas2)}")
    
    print(f"\nEstatísticas detalhadas (Teste 1):")
    stats = calcular_media_notas_detalhada(notas1)
    for chave, valor in stats.items():
        print(f"  {chave}: {valor}")
