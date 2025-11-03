// Calculadora Simples em JavaScript
// Implementa operações básicas: soma, subtração, multiplicação e divisão
// Com tratamento adequado para divisão por zero

class Calculadora {
    constructor() {
        this.resultado = 0;
        this.historico = [];
    }

    // Função para somar dois números
    somar(a, b) {
        const resultado = a + b;
        this.adicionarAoHistorico(`${a} + ${b} = ${resultado}`);
        return resultado;
    }

    // Função para subtrair dois números
    subtrair(a, b) {
        const resultado = a - b;
        this.adicionarAoHistorico(`${a} - ${b} = ${resultado}`);
        return resultado;
    }

    // Função para multiplicar dois números
    multiplicar(a, b) {
        const resultado = a * b;
        this.adicionarAoHistorico(`${a} × ${b} = ${resultado}`);
        return resultado;
    }

    // Função para dividir dois números com tratamento de divisão por zero
    dividir(a, b) {
        if (b === 0) {
            const erro = "Erro: Divisão por zero não é permitida!";
            this.adicionarAoHistorico(`${a} ÷ ${b} = ${erro}`);
            throw new Error(erro);
        }
        
        const resultado = a / b;
        this.adicionarAoHistorico(`${a} ÷ ${b} = ${resultado}`);
        return resultado;
    }

    // Função auxiliar para adicionar operações ao histórico
    adicionarAoHistorico(operacao) {
        this.historico.push(operacao);
        console.log(operacao);
    }

    // Função para obter o histórico de operações
    obterHistorico() {
        return this.historico;
    }

    // Função para limpar o histórico
    limparHistorico() {
        this.historico = [];
        console.log("Histórico limpo!");
    }

    // Função para validar se a entrada é um número válido
    validarNumero(numero) {
        if (typeof numero !== 'number' || isNaN(numero)) {
            throw new Error("Erro: Entrada inválida! Digite apenas números.");
        }
        return true;
    }
}

// Função principal para demonstrar o uso da calculadora
function demonstrarCalculadora() {
    console.log("=== CALCULADORA SIMPLES ===");
    console.log("Operações disponíveis: soma, subtração, multiplicação, divisão");
    console.log("");

    // Criar instância da calculadora
    const calc = new Calculadora();

    try {
        // Exemplos de uso das operações
        console.log("--- EXEMPLOS DE OPERAÇÕES ---");
        
        // Soma
        console.log("1. Soma:");
        calc.somar(10, 5);
        calc.somar(3.5, 2.5);
        
        // Subtração
        console.log("\n2. Subtração:");
        calc.subtrair(10, 3);
        calc.subtrair(7.5, 2.5);
        
        // Multiplicação
        console.log("\n3. Multiplicação:");
        calc.multiplicar(4, 6);
        calc.multiplicar(2.5, 4);
        
        // Divisão normal
        console.log("\n4. Divisão:");
        calc.dividir(15, 3);
        calc.dividir(10, 2.5);
        
        // Tentativa de divisão por zero
        console.log("\n5. Tentativa de divisão por zero:");
        try {
            calc.dividir(10, 0);
        } catch (error) {
            console.log(`❌ ${error.message}`);
        }
        
        // Validação de entrada
        console.log("\n6. Validação de entrada:");
        try {
            calc.validarNumero("abc");
        } catch (error) {
            console.log(`❌ ${error.message}`);
        }
        
        // Mostrar histórico
        console.log("\n--- HISTÓRICO DE OPERAÇÕES ---");
        const historico = calc.obterHistorico();
        historico.forEach((operacao, index) => {
            console.log(`${index + 1}. ${operacao}`);
        });
        
    } catch (error) {
        console.log(`❌ Erro: ${error.message}`);
    }
}

// Função para interface interativa simples (para uso no navegador)
function criarInterfaceCalculadora() {
    console.log(`
=== INTERFACE INTERATIVA DA CALCULADORA ===

Para usar a calculadora, execute os seguintes comandos no console:

const calc = new Calculadora();

// Exemplos de uso:
calc.somar(10, 5);           // Resultado: 15
calc.subtrair(10, 3);        // Resultado: 7
calc.multiplicar(4, 6);      // Resultado: 24
calc.dividir(15, 3);         // Resultado: 5

// Para ver o histórico:
calc.obterHistorico();

// Para limpar o histórico:
calc.limparHistorico();

// Tratamento de erros:
try {
    calc.dividir(10, 0);     // Lança erro
} catch (error) {
    console.log(error.message);
}
    `);
}

// Função para criar uma calculadora com HTML (para uso em navegador)
function criarCalculadoraHTML() {
    const html = `
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Calculadora Simples</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 400px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f0f0f0;
        }
        .calculadora {
            background-color: white;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .display {
            width: 100%;
            height: 50px;
            font-size: 24px;
            text-align: right;
            margin-bottom: 20px;
            padding: 10px;
            border: 2px solid #ddd;
            border-radius: 5px;
        }
        .botoes {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 10px;
        }
        button {
            height: 60px;
            font-size: 18px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            background-color: #e0e0e0;
        }
        button:hover {
            background-color: #d0d0d0;
        }
        .operacao {
            background-color: #ff9500;
            color: white;
        }
        .operacao:hover {
            background-color: #e6850e;
        }
        .igual {
            background-color: #007aff;
            color: white;
        }
        .igual:hover {
            background-color: #0056b3;
        }
        .historico {
            margin-top: 20px;
            padding: 10px;
            background-color: #f8f8f8;
            border-radius: 5px;
            max-height: 200px;
            overflow-y: auto;
        }
    </style>
</head>
<body>
    <div class="calculadora">
        <h2>Calculadora Simples</h2>
        <input type="text" class="display" id="display" readonly>
        <div class="botoes">
            <button onclick="limpar()">C</button>
            <button onclick="apagar()">⌫</button>
            <button onclick="adicionarNumero('/')" class="operacao">÷</button>
            <button onclick="adicionarNumero('*')" class="operacao">×</button>
            
            <button onclick="adicionarNumero('7')">7</button>
            <button onclick="adicionarNumero('8')">8</button>
            <button onclick="adicionarNumero('9')">9</button>
            <button onclick="adicionarNumero('-')" class="operacao">-</button>
            
            <button onclick="adicionarNumero('4')">4</button>
            <button onclick="adicionarNumero('5')">5</button>
            <button onclick="adicionarNumero('6')">6</button>
            <button onclick="adicionarNumero('+')" class="operacao">+</button>
            
            <button onclick="adicionarNumero('1')">1</button>
            <button onclick="adicionarNumero('2')">2</button>
            <button onclick="adicionarNumero('3')">3</button>
            <button onclick="calcular()" class="igual" rowspan="2">=</button>
            
            <button onclick="adicionarNumero('0')" style="grid-column: span 2;">0</button>
            <button onclick="adicionarNumero('.')">.</button>
        </div>
        
        <div class="historico">
            <h3>Histórico:</h3>
            <div id="historico"></div>
        </div>
    </div>

    <script>
        let display = document.getElementById('display');
        let historicoDiv = document.getElementById('historico');
        let calculadora = new Calculadora();
        let operacaoAtual = '';
        let primeiroNumero = '';
        let segundoNumero = '';
        let operador = '';

        function adicionarNumero(numero) {
            if (operador === '') {
                primeiroNumero += numero;
                display.value = primeiroNumero;
            } else {
                segundoNumero += numero;
                display.value = segundoNumero;
            }
        }

        function calcular() {
            if (primeiroNumero === '' || segundoNumero === '' || operador === '') {
                return;
            }

            try {
                const num1 = parseFloat(primeiroNumero);
                const num2 = parseFloat(segundoNumero);
                let resultado;

                switch (operador) {
                    case '+':
                        resultado = calculadora.somar(num1, num2);
                        break;
                    case '-':
                        resultado = calculadora.subtrair(num1, num2);
                        break;
                    case '*':
                        resultado = calculadora.multiplicar(num1, num2);
                        break;
                    case '/':
                        resultado = calculadora.dividir(num1, num2);
                        break;
                }

                display.value = resultado;
                atualizarHistorico();
                
                // Resetar para próxima operação
                primeiroNumero = resultado.toString();
                segundoNumero = '';
                operador = '';

            } catch (error) {
                display.value = error.message;
                setTimeout(() => {
                    limpar();
                }, 2000);
            }
        }

        function limpar() {
            display.value = '';
            primeiroNumero = '';
            segundoNumero = '';
            operador = '';
        }

        function apagar() {
            if (operador === '') {
                primeiroNumero = primeiroNumero.slice(0, -1);
                display.value = primeiroNumero;
            } else {
                segundoNumero = segundoNumero.slice(0, -1);
                display.value = segundoNumero;
            }
        }

        function atualizarHistorico() {
            const historico = calculadora.obterHistorico();
            historicoDiv.innerHTML = historico.map(op => \`<div>\${op}</div>\`).join('');
        }

        // Adicionar operadores
        document.querySelectorAll('.operacao').forEach(btn => {
            btn.addEventListener('click', function() {
                if (primeiroNumero !== '') {
                    operador = this.textContent;
                }
            });
        });
    </script>
</body>
</html>
    `;
    
    return html;
}

// Executar demonstração se o arquivo for executado diretamente
if (typeof window === 'undefined') {
    // Ambiente Node.js
    demonstrarCalculadora();
    criarInterfaceCalculadora();
} else {
    // Ambiente navegador
    console.log("Calculadora carregada! Use 'criarCalculadoraHTML()' para obter o código HTML completo.");
}

// Exportar para uso em outros módulos
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { Calculadora, demonstrarCalculadora, criarCalculadoraHTML };
}

