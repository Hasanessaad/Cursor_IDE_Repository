"""
Versão Simples - Gerenciador de Arquivos
Exemplos básicos de leitura e escrita em TXT, JSON e CSV.
"""

import json
import csv
from typing import List, Dict, Any


def ler_txt(arquivo: str) -> str:
    """Lê conteúdo de um arquivo de texto."""
    try:
        with open(arquivo, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Erro ao ler arquivo TXT: {e}")
        return ""


def escrever_txt(arquivo: str, conteudo: str) -> bool:
    """Escreve conteúdo em um arquivo de texto."""
    try:
        with open(arquivo, 'w', encoding='utf-8') as f:
            f.write(conteudo)
        return True
    except Exception as e:
        print(f"Erro ao escrever arquivo TXT: {e}")
        return False


def ler_json(arquivo: str) -> Any:
    """Lê dados de um arquivo JSON."""
    try:
        with open(arquivo, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Erro ao ler arquivo JSON: {e}")
        return None


def escrever_json(arquivo: str, dados: Any) -> bool:
    """Escreve dados em um arquivo JSON."""
    try:
        with open(arquivo, 'w', encoding='utf-8') as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Erro ao escrever arquivo JSON: {e}")
        return False


def ler_csv(arquivo: str) -> List[Dict[str, str]]:
    """Lê dados de um arquivo CSV."""
    try:
        dados = []
        with open(arquivo, 'r', encoding='utf-8', newline='') as f:
            leitor = csv.DictReader(f)
            for linha in leitor:
                dados.append(dict(linha))
        return dados
    except Exception as e:
        print(f"Erro ao ler arquivo CSV: {e}")
        return []


def escrever_csv(arquivo: str, dados: List[Dict[str, Any]]) -> bool:
    """Escreve dados em um arquivo CSV."""
    try:
        if not dados:
            return False
        
        with open(arquivo, 'w', encoding='utf-8', newline='') as f:
            campos = list(dados[0].keys())
            escritor = csv.DictWriter(f, fieldnames=campos)
            escritor.writeheader()
            for linha in dados:
                escritor.writerow(linha)
        return True
    except Exception as e:
        print(f"Erro ao escrever arquivo CSV: {e}")
        return False


def main():
    """Exemplos de uso das funções."""
    
    print("EXEMPLOS DE LEITURA E ESCRITA DE ARQUIVOS")
    print("="*50)
    
    # ==================== EXEMPLO TXT ====================
    print("\n1. ARQUIVO TXT")
    print("-" * 20)
    
    # Escreve arquivo TXT
    conteudo = "Olá, mundo!\nEste é um arquivo de exemplo.\nPython é incrível!"
    if escrever_txt("exemplo_simples.txt", conteudo):
        print("[OK] Arquivo TXT criado")
    
    # Lê arquivo TXT
    texto_lido = ler_txt("exemplo_simples.txt")
    if texto_lido:
        print("[OK] Conteúdo lido:")
        print(texto_lido)
    
    # ==================== EXEMPLO JSON ====================
    print("\n2. ARQUIVO JSON")
    print("-" * 20)
    
    # Dados para JSON
    dados = {
        "nome": "João Silva",
        "idade": 30,
        "cidade": "São Paulo",
        "hobbies": ["leitura", "música", "esportes"]
    }
    
    # Escreve arquivo JSON
    if escrever_json("dados_simples.json", dados):
        print("[OK] Arquivo JSON criado")
    
    # Lê arquivo JSON
    dados_lidos = ler_json("dados_simples.json")
    if dados_lidos:
        print("[OK] Dados lidos:")
        print(f"  Nome: {dados_lidos['nome']}")
        print(f"  Idade: {dados_lidos['idade']}")
        print(f"  Cidade: {dados_lidos['cidade']}")
    
    # ==================== EXEMPLO CSV ====================
    print("\n3. ARQUIVO CSV")
    print("-" * 20)
    
    # Dados para CSV
    funcionarios = [
        {"nome": "João Silva", "cargo": "Desenvolvedor", "salario": 5000},
        {"nome": "Maria Santos", "cargo": "Designer", "salario": 4500},
        {"nome": "Pedro Costa", "cargo": "Gerente", "salario": 6000}
    ]
    
    # Escreve arquivo CSV
    if escrever_csv("funcionarios_simples.csv", funcionarios):
        print("[OK] Arquivo CSV criado")
    
    # Lê arquivo CSV
    funcionarios_lidos = ler_csv("funcionarios_simples.csv")
    if funcionarios_lidos:
        print("[OK] Funcionários lidos:")
        for func in funcionarios_lidos:
            print(f"  - {func['nome']}: {func['cargo']} (R$ {func['salario']})")
    
    # ==================== CONVERSÃO ====================
    print("\n4. CONVERSÃO CSV -> JSON")
    print("-" * 20)
    
    # Converte CSV para JSON
    if funcionarios_lidos:
        dados_convertidos = {
            "funcionarios": funcionarios_lidos,
            "total": len(funcionarios_lidos)
        }
        
        if escrever_json("funcionarios_convertido.json", dados_convertidos):
            print("[OK] CSV convertido para JSON")
    
    print("\n" + "="*50)
    print("Exemplos concluídos!")


if __name__ == "__main__":
    main()
