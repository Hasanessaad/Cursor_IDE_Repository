/**
 * Encontra o maior número em um array usando Math.max()
 * @param {Array} arr - Array de números
 * @returns {number|null} O maior número ou null se o array estiver vazio
 * @throws {Error} Se a entrada não for um array ou contiver elementos não numéricos
 */
function encontrarMaiorNumeroMathMax(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    if (arr.length === 0) {
        return null;
    }
    
    // Verifica se todos os elementos são números
    for (let i = 0; i < arr.length; i++) {
        if (typeof arr[i] !== 'number' || isNaN(arr[i])) {
            throw new Error(`Elemento na posição ${i} não é um número válido: ${arr[i]}`);
        }
    }
    
    return Math.max(...arr);
}

/**
 * Encontra o maior número em um array usando reduce()
 * @param {Array} arr - Array de números
 * @returns {number|null} O maior número ou null se o array estiver vazio
 * @throws {Error} Se a entrada não for um array ou contiver elementos não numéricos
 */
function encontrarMaiorNumeroReduce(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    if (arr.length === 0) {
        return null;
    }
    
    // Verifica se todos os elementos são números
    for (let i = 0; i < arr.length; i++) {
        if (typeof arr[i] !== 'number' || isNaN(arr[i])) {
            throw new Error(`Elemento na posição ${i} não é um número válido: ${arr[i]}`);
        }
    }
    
    return arr.reduce((maior, atual) => atual > maior ? atual : maior);
}

/**
 * Encontra o maior número em um array usando for loop tradicional
 * @param {Array} arr - Array de números
 * @returns {number|null} O maior número ou null se o array estiver vazio
 * @throws {Error} Se a entrada não for um array ou contiver elementos não numéricos
 */
function encontrarMaiorNumeroForLoop(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    if (arr.length === 0) {
        return null;
    }
    
    // Verifica se todos os elementos são números
    for (let i = 0; i < arr.length; i++) {
        if (typeof arr[i] !== 'number' || isNaN(arr[i])) {
            throw new Error(`Elemento na posição ${i} não é um número válido: ${arr[i]}`);
        }
    }
    
    let maior = arr[0];
    for (let i = 1; i < arr.length; i++) {
        if (arr[i] > maior) {
            maior = arr[i];
        }
    }
    
    return maior;
}

/**
 * Encontra o maior número em um array usando forEach()
 * @param {Array} arr - Array de números
 * @returns {number|null} O maior número ou null se o array estiver vazio
 * @throws {Error} Se a entrada não for um array ou contiver elementos não numéricos
 */
function encontrarMaiorNumeroForEach(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    if (arr.length === 0) {
        return null;
    }
    
    // Verifica se todos os elementos são números
    for (let i = 0; i < arr.length; i++) {
        if (typeof arr[i] !== 'number' || isNaN(arr[i])) {
            throw new Error(`Elemento na posição ${i} não é um número válido: ${arr[i]}`);
        }
    }
    
    let maior = arr[0];
    arr.forEach(numero => {
        if (numero > maior) {
            maior = numero;
        }
    });
    
    return maior;
}

/**
 * Encontra o maior número em um array usando sort()
 * @param {Array} arr - Array de números
 * @returns {number|null} O maior número ou null se o array estiver vazio
 * @throws {Error} Se a entrada não for um array ou contiver elementos não numéricos
 */
function encontrarMaiorNumeroSort(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    if (arr.length === 0) {
        return null;
    }
    
    // Verifica se todos os elementos são números
    for (let i = 0; i < arr.length; i++) {
        if (typeof arr[i] !== 'number' || isNaN(arr[i])) {
            throw new Error(`Elemento na posição ${i} não é um número válido: ${arr[i]}`);
        }
    }
    
    // Cria uma cópia para não modificar o array original
    const copia = [...arr];
    copia.sort((a, b) => b - a);
    return copia[0];
}

/**
 * Função principal que usa a abordagem mais eficiente (Math.max)
 * @param {Array} arr - Array de números
 * @returns {number|null} O maior número ou null se o array estiver vazio
 */
function encontrarMaiorNumero(arr) {
    return encontrarMaiorNumeroMathMax(arr);
}

/**
 * Encontra o maior número e também retorna sua posição no array
 * @param {Array} arr - Array de números
 * @returns {Object|null} Objeto com valor e índice do maior número, ou null se array vazio
 */
function encontrarMaiorNumeroComIndice(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    if (arr.length === 0) {
        return null;
    }
    
    // Verifica se todos os elementos são números
    for (let i = 0; i < arr.length; i++) {
        if (typeof arr[i] !== 'number' || isNaN(arr[i])) {
            throw new Error(`Elemento na posição ${i} não é um número válido: ${arr[i]}`);
        }
    }
    
    let maior = arr[0];
    let indice = 0;
    
    for (let i = 1; i < arr.length; i++) {
        if (arr[i] > maior) {
            maior = arr[i];
            indice = i;
        }
    }
    
    return { valor: maior, indice: indice };
}

// Função para testar todas as implementações
function testarTodasImplementacoes(arr, nomeTeste) {
    console.log(`\n=== ${nomeTeste} ===`);
    console.log(`Array: [${arr.join(', ')}]`);
    console.log(`Tamanho: ${arr.length}`);
    
    const implementacoes = [
        { nome: 'Math.max()', funcao: encontrarMaiorNumeroMathMax },
        { nome: 'Reduce', funcao: encontrarMaiorNumeroReduce },
        { nome: 'For Loop', funcao: encontrarMaiorNumeroForLoop },
        { nome: 'ForEach', funcao: encontrarMaiorNumeroForEach },
        { nome: 'Sort', funcao: encontrarMaiorNumeroSort }
    ];
    
    implementacoes.forEach(impl => {
        try {
            const resultado = impl.funcao(arr);
            console.log(`${impl.nome}: ${resultado === null ? 'null (array vazio)' : resultado}`);
        } catch (error) {
            console.log(`${impl.nome}: ERRO - ${error.message}`);
        }
    });
}

// Exemplos de uso e testes
console.log('=== FUNÇÃO PARA ENCONTRAR O MAIOR NÚMERO EM ARRAY ===\n');

// Teste 1: Array vazio
testarTodasImplementacoes([], 'Array Vazio');

// Teste 2: Array com um elemento
testarTodasImplementacoes([42], 'Array com Um Elemento');

// Teste 3: Array com números positivos
testarTodasImplementacoes([1, 5, 3, 9, 2], 'Array com Números Positivos');

// Teste 4: Array com números negativos
testarTodasImplementacoes([-5, -1, -10, -3], 'Array com Números Negativos');

// Teste 5: Array com números mistos (positivos e negativos)
testarTodasImplementacoes([-5, 10, -3, 7, -1], 'Array com Números Mistos');

// Teste 6: Array com zeros
testarTodasImplementacoes([0, 5, 0, -3, 0], 'Array com Zeros');

// Teste 7: Array com números decimais
testarTodasImplementacoes([1.5, 2.7, 1.1, 3.2], 'Array com Números Decimais');

// Teste 8: Array com números grandes
testarTodasImplementacoes([1000000, 999999, 1000001], 'Array com Números Grandes');

// Teste 9: Array com todos os números iguais
testarTodasImplementacoes([5, 5, 5, 5], 'Array com Todos Números Iguais');

// Teste de validação de entrada
console.log('\n=== Testes de Validação ===');

const entradasInvalidas = [
    { input: null, descricao: 'null' },
    { input: undefined, descricao: 'undefined' },
    { input: 'string', descricao: 'String' },
    { input: 123, descricao: 'Número' },
    { input: {}, descricao: 'Objeto' },
    { input: [1, 'texto', 3], descricao: 'Array com string' },
    { input: [1, null, 3], descricao: 'Array com null' },
    { input: [1, NaN, 3], descricao: 'Array com NaN' }
];

entradasInvalidas.forEach(teste => {
    try {
        encontrarMaiorNumero(teste.input);
        console.log(`❌ Falhou: ${teste.descricao} - Deveria ter lançado erro`);
    } catch (error) {
        console.log(`✅ Passou: ${teste.descricao} - ${error.message}`);
    }
});

// Teste da função com índice
console.log('\n=== Teste da Função com Índice ===');

const arraysParaIndice = [
    [1, 5, 3, 9, 2],
    [-5, -1, -10, -3],
    [42],
    [5, 5, 5, 5]
];

arraysParaIndice.forEach(arr => {
    try {
        const resultado = encontrarMaiorNumeroComIndice(arr);
        if (resultado) {
            console.log(`Array [${arr.join(', ')}]: Maior = ${resultado.valor}, Índice = ${resultado.indice}`);
        } else {
            console.log(`Array [${arr.join(', ')}]: Array vazio`);
        }
    } catch (error) {
        console.log(`Array [${arr.join(', ')}]: ERRO - ${error.message}`);
    }
});

// Teste de performance
console.log('\n=== Teste de Performance ===');

// Array grande para teste de performance
const arrayGrande = [];
for (let i = 0; i < 100000; i++) {
    arrayGrande.push(Math.floor(Math.random() * 1000));
}

console.log(`Testando com array de ${arrayGrande.length} elementos:`);

console.time('Math.max()');
const resultadoMathMax = encontrarMaiorNumeroMathMax(arrayGrande);
console.timeEnd('Math.max()');
console.log(`Resultado: ${resultadoMathMax}`);

console.time('For Loop');
const resultadoForLoop = encontrarMaiorNumeroForLoop(arrayGrande);
console.timeEnd('For Loop');
console.log(`Resultado: ${resultadoForLoop}`);

console.time('Reduce');
const resultadoReduce = encontrarMaiorNumeroReduce(arrayGrande);
console.timeEnd('Reduce');
console.log(`Resultado: ${resultadoReduce}`);

// Exemplos práticos
console.log('\n=== Exemplos Práticos ===');

const notas = [8.5, 7.2, 9.1, 6.8, 8.9];
console.log('Notas dos alunos:', notas);
console.log('Maior nota:', encontrarMaiorNumero(notas));

const temperaturas = [-5, 2, -10, 8, -3, 12];
console.log('Temperaturas:', temperaturas);
console.log('Temperatura mais alta:', encontrarMaiorNumero(temperaturas));

const vendas = [1500, 2300, 1800, 2100, 1900];
console.log('Vendas mensais:', vendas);
const maiorVenda = encontrarMaiorNumeroComIndice(vendas);
console.log(`Maior venda: ${maiorVenda.valor} no mês ${maiorVenda.indice + 1}`);

// Exportar funções para uso em outros módulos
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        encontrarMaiorNumero,
        encontrarMaiorNumeroMathMax,
        encontrarMaiorNumeroReduce,
        encontrarMaiorNumeroForLoop,
        encontrarMaiorNumeroForEach,
        encontrarMaiorNumeroSort,
        encontrarMaiorNumeroComIndice
    };
}

