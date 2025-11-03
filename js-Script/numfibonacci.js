/**
 * Calcula o n-ésimo número da sequência de Fibonacci usando recursão
 * @param {number} n - Posição na sequência de Fibonacci
 * @returns {number} O n-ésimo número de Fibonacci
 * @throws {Error} Se n for negativo ou não for um número inteiro
 */
function fibonacci(n) {
    // Validação de entrada
    if (typeof n !== 'number') {
        throw new Error('A entrada deve ser um número');
    }
    
    if (!Number.isInteger(n)) {
        throw new Error('A entrada deve ser um número inteiro');
    }
    
    if (n < 0) {
        throw new Error('A entrada não pode ser negativa');
    }
    
    // Casos base da recursão
    if (n === 0) {
        return 0;
    }
    
    if (n === 1) {
        return 1;
    }
    
    // Caso recursivo: F(n) = F(n-1) + F(n-2)
    return fibonacci(n - 1) + fibonacci(n - 2);
}

/**
 * Função auxiliar para calcular Fibonacci com memoização (otimização)
 * Evita recálculos desnecessários para melhor performance
 * @param {number} n - Posição na sequência de Fibonacci
 * @param {Object} memo - Objeto para armazenar resultados já calculados
 * @returns {number} O n-ésimo número de Fibonacci
 */
function fibonacciMemo(n, memo = {}) {
    // Validação de entrada
    if (typeof n !== 'number') {
        throw new Error('A entrada deve ser um número');
    }
    
    if (!Number.isInteger(n)) {
        throw new Error('A entrada deve ser um número inteiro');
    }
    
    if (n < 0) {
        throw new Error('A entrada não pode ser negativa');
    }
    
    // Casos base
    if (n === 0) return 0;
    if (n === 1) return 1;
    
    // Verifica se já foi calculado
    if (memo[n]) {
        return memo[n];
    }
    
    // Calcula e armazena o resultado
    memo[n] = fibonacciMemo(n - 1, memo) + fibonacciMemo(n - 2, memo);
    return memo[n];
}

/**
 * Função para gerar uma sequência de Fibonacci até um determinado índice
 * @param {number} n - Último índice da sequência
 * @returns {Array} Array com os números de Fibonacci de 0 até n
 */
function sequenciaFibonacci(n) {
    // Validação de entrada
    if (typeof n !== 'number') {
        throw new Error('A entrada deve ser um número');
    }
    
    if (!Number.isInteger(n)) {
        throw new Error('A entrada deve ser um número inteiro');
    }
    
    if (n < 0) {
        throw new Error('A entrada não pode ser negativa');
    }
    
    const sequencia = [];
    for (let i = 0; i <= n; i++) {
        sequencia.push(fibonacciMemo(i));
    }
    
    return sequencia;
}

// Exemplos de uso e testes
console.log('=== Testes da Função Fibonacci ===\n');

// Testes básicos
try {
    console.log('Fibonacci(0):', fibonacci(0)); // 0
    console.log('Fibonacci(1):', fibonacci(1)); // 1
    console.log('Fibonacci(2):', fibonacci(2)); // 1
    console.log('Fibonacci(3):', fibonacci(3)); // 2
    console.log('Fibonacci(4):', fibonacci(4)); // 3
    console.log('Fibonacci(5):', fibonacci(5)); // 5
    console.log('Fibonacci(10):', fibonacci(10)); // 55
} catch (error) {
    console.error('Erro nos testes básicos:', error.message);
}

console.log('\n=== Testes de Validação ===\n');

// Testes de validação
const testesInvalidos = [
    { input: -1, descricao: 'Número negativo' },
    { input: -5, descricao: 'Número negativo' },
    { input: 3.5, descricao: 'Número decimal' },
    { input: '5', descricao: 'String' },
    { input: null, descricao: 'null' },
    { input: undefined, descricao: 'undefined' }
];

testesInvalidos.forEach(teste => {
    try {
        fibonacci(teste.input);
        console.log(`❌ Falhou: ${teste.descricao} (${teste.input}) - Deveria ter lançado erro`);
    } catch (error) {
        console.log(`✅ Passou: ${teste.descricao} (${teste.input}) - ${error.message}`);
    }
});

console.log('\n=== Comparação de Performance ===\n');

// Comparação de performance entre recursão simples e memoização
const indice = 15;
console.log(`Calculando Fibonacci(${indice}):`);

// Teste com memoização (mais rápido)
console.time('Fibonacci com Memoização');
const resultadoMemo = fibonacciMemo(indice);
console.timeEnd('Fibonacci com Memoização');
console.log(`Resultado: ${resultadoMemo}`);

// Teste sem memoização (mais lento para números maiores)
console.time('Fibonacci Recursão Simples');
const resultadoSimples = fibonacci(indice);
console.timeEnd('Fibonacci Recursão Simples');
console.log(`Resultado: ${resultadoSimples}`);

console.log('\n=== Sequência de Fibonacci ===\n');

// Gerar sequência
try {
    const sequencia = sequenciaFibonacci(10);
    console.log('Sequência de Fibonacci de 0 a 10:');
    console.log(sequencia.join(', '));
} catch (error) {
    console.error('Erro ao gerar sequência:', error.message);
}

// Exportar funções para uso em outros módulos
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        fibonacci,
        fibonacciMemo,
        sequenciaFibonacci
    };
}

