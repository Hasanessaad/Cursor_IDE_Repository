/**
 * Remove duplicatas de um array usando filter() e indexOf()
 * @param {Array} arr - Array de entrada
 * @returns {Array} Array sem duplicatas
 */
function removerDuplicatasFilter(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    return arr.filter((item, index) => arr.indexOf(item) === index);
}

/**
 * Remove duplicatas de um array usando reduce()
 * @param {Array} arr - Array de entrada
 * @returns {Array} Array sem duplicatas
 */
function removerDuplicatasReduce(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    return arr.reduce((acc, item) => {
        if (!acc.includes(item)) {
            acc.push(item);
        }
        return acc;
    }, []);
}

/**
 * Remove duplicatas de um array usando for loop tradicional
 * @param {Array} arr - Array de entrada
 * @returns {Array} Array sem duplicatas
 */
function removerDuplicatasForLoop(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    const resultado = [];
    for (let i = 0; i < arr.length; i++) {
        if (!resultado.includes(arr[i])) {
            resultado.push(arr[i]);
        }
    }
    return resultado;
}

/**
 * Remove duplicatas de um array usando Map (para objetos complexos)
 * @param {Array} arr - Array de entrada
 * @returns {Array} Array sem duplicatas
 */
function removerDuplicatasMap(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    const map = new Map();
    const resultado = [];
    
    for (const item of arr) {
        const key = JSON.stringify(item);
        if (!map.has(key)) {
            map.set(key, true);
            resultado.push(item);
        }
    }
    
    return resultado;
}

/**
 * Remove duplicatas de um array usando forEach()
 * @param {Array} arr - Array de entrada
 * @returns {Array} Array sem duplicatas
 */
function removerDuplicatasForEach(arr) {
    // Validação de entrada
    if (!Array.isArray(arr)) {
        throw new Error('A entrada deve ser um array');
    }
    
    const resultado = [];
    arr.forEach(item => {
        if (!resultado.includes(item)) {
            resultado.push(item);
        }
    });
    return resultado;
}

/**
 * Função principal que usa a abordagem mais eficiente (filter + indexOf)
 * @param {Array} arr - Array de entrada
 * @returns {Array} Array sem duplicatas
 */
function removerDuplicatas(arr) {
    return removerDuplicatasFilter(arr);
}

// Função para testar todas as implementações
function testarTodasImplementacoes(arr, nomeTeste) {
    console.log(`\n=== ${nomeTeste} ===`);
    console.log(`Array original: [${arr.join(', ')}]`);
    console.log(`Tamanho original: ${arr.length}`);
    
    const implementacoes = [
        { nome: 'Filter + indexOf', funcao: removerDuplicatasFilter },
        { nome: 'Reduce', funcao: removerDuplicatasReduce },
        { nome: 'For Loop', funcao: removerDuplicatasForLoop },
        { nome: 'ForEach', funcao: removerDuplicatasForEach },
        { nome: 'Map (JSON)', funcao: removerDuplicatasMap }
    ];
    
    implementacoes.forEach(impl => {
        try {
            const resultado = impl.funcao(arr);
            console.log(`${impl.nome}: [${resultado.join(', ')}] (tamanho: ${resultado.length})`);
        } catch (error) {
            console.log(`${impl.nome}: ERRO - ${error.message}`);
        }
    });
}

// Exemplos de uso e testes
console.log('=== FUNÇÃO PARA REMOVER DUPLICATAS DE ARRAY ===\n');

// Teste 1: Array vazio
testarTodasImplementacoes([], 'Array Vazio');

// Teste 2: Array com apenas um elemento
testarTodasImplementacoes([42], 'Array com Um Elemento');

// Teste 3: Array com elementos únicos
testarTodasImplementacoes([1, 2, 3, 4, 5], 'Array com Elementos Únicos');

// Teste 4: Array com duplicatas simples
testarTodasImplementacoes([1, 2, 2, 3, 3, 3, 4], 'Array com Duplicatas Simples');

// Teste 5: Array com strings
testarTodasImplementacoes(['a', 'b', 'a', 'c', 'b', 'd'], 'Array com Strings');

// Teste 6: Array misto (números e strings)
testarTodasImplementacoes([1, '1', 2, '2', 3], 'Array Misto');

// Teste 7: Array com valores falsy
testarTodasImplementacoes([0, false, null, undefined, '', 0, false], 'Array com Valores Falsy');

// Teste 8: Array com objetos (usando Map)
const objetos = [
    { id: 1, nome: 'João' },
    { id: 2, nome: 'Maria' },
    { id: 1, nome: 'João' },
    { id: 3, nome: 'Pedro' }
];

console.log('\n=== Array com Objetos ===');
console.log('Array original:', objetos);
console.log('Removendo duplicatas com Map:', removerDuplicatasMap(objetos));

// Teste 9: Array grande com muitas duplicatas
const arrayGrande = [];
for (let i = 0; i < 1000; i++) {
    arrayGrande.push(Math.floor(Math.random() * 100));
}

console.log('\n=== Performance com Array Grande ===');
console.log(`Array grande com ${arrayGrande.length} elementos`);

console.time('Filter + indexOf');
const resultadoFilter = removerDuplicatasFilter(arrayGrande);
console.timeEnd('Filter + indexOf');
console.log(`Resultado: ${resultadoFilter.length} elementos únicos`);

console.time('Reduce');
const resultadoReduce = removerDuplicatasReduce(arrayGrande);
console.timeEnd('Reduce');
console.log(`Resultado: ${resultadoReduce.length} elementos únicos`);

// Teste de validação de entrada
console.log('\n=== Testes de Validação ===');

const entradasInvalidas = [
    { input: null, descricao: 'null' },
    { input: undefined, descricao: 'undefined' },
    { input: 'string', descricao: 'String' },
    { input: 123, descricao: 'Número' },
    { input: {}, descricao: 'Objeto' }
];

entradasInvalidas.forEach(teste => {
    try {
        removerDuplicatas(teste.input);
        console.log(`❌ Falhou: ${teste.descricao} - Deveria ter lançado erro`);
    } catch (error) {
        console.log(`✅ Passou: ${teste.descricao} - ${error.message}`);
    }
});

// Demonstração de uso prático
console.log('\n=== Exemplo Prático ===');

const listaCompras = ['maçã', 'banana', 'maçã', 'laranja', 'banana', 'uva', 'maçã'];
console.log('Lista de compras original:', listaCompras);
console.log('Lista sem duplicatas:', removerDuplicatas(listaCompras));

const numeros = [1, 2, 3, 2, 4, 1, 5, 3, 6];
console.log('Números originais:', numeros);
console.log('Números únicos:', removerDuplicatas(numeros));

// Exportar funções para uso em outros módulos
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        removerDuplicatas,
        removerDuplicatasFilter,
        removerDuplicatasReduce,
        removerDuplicatasForLoop,
        removerDuplicatasMap,
        removerDuplicatasForEach
    };
}

