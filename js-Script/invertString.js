// Função para inverter string com suporte completo a Unicode
// Funciona corretamente com emojis e caracteres especiais

/**
 * Inverte uma string preservando caracteres Unicode (emojis, acentos, etc.)
 * @param {string} str - String a ser invertida
 * @returns {string} - String invertida
 */
function inverterString(str) {
    // Validação de entrada
    if (typeof str !== 'string') {
        throw new Error('Erro: A entrada deve ser uma string!');
    }
    
    if (str === '') {
        return '';
    }
    
    // Usar Array.from() para dividir corretamente caracteres Unicode
    // Isso preserva emojis e caracteres especiais
    const caracteres = Array.from(str);
    
    // Inverter o array e juntar novamente
    return caracteres.reverse().join('');
}

/**
 * Função alternativa usando spread operator (mais concisa)
 * @param {string} str - String a ser invertida
 * @returns {string} - String invertida
 */
function inverterStringSpread(str) {
    if (typeof str !== 'string') {
        throw new Error('Erro: A entrada deve ser uma string!');
    }
    
    return [...str].reverse().join('');
}

/**
 * Função recursiva para inverter string
 * @param {string} str - String a ser invertida
 * @returns {string} - String invertida
 */
function inverterStringRecursiva(str) {
    if (typeof str !== 'string') {
        throw new Error('Erro: A entrada deve ser uma string!');
    }
    
    if (str.length <= 1) {
        return str;
    }
    
    const caracteres = Array.from(str);
    const primeiro = caracteres[0];
    const resto = caracteres.slice(1).join('');
    
    return inverterStringRecursiva(resto) + primeiro;
}

/**
 * Função para inverter string palavra por palavra
 * @param {string} str - String a ser invertida
 * @returns {string} - String com palavras invertidas
 */
function inverterPalavras(str) {
    if (typeof str !== 'string') {
        throw new Error('Erro: A entrada deve ser uma string!');
    }
    
    return str.split(' ')
             .map(palavra => inverterString(palavra))
             .join(' ');
}

/**
 * Função para inverter string mantendo ordem das palavras mas invertendo caracteres
 * @param {string} str - String a ser invertida
 * @returns {string} - String invertida
 */
function inverterOrdemPalavras(str) {
    if (typeof str !== 'string') {
        throw new Error('Erro: A entrada deve ser uma string!');
    }
    
    return str.split(' ').reverse().join(' ');
}

// Função para demonstrar diferentes métodos
function demonstrarInversao() {
    console.log("=== DEMONSTRAÇÃO DE INVERSÃO DE STRINGS ===");
    console.log("Testando diferentes tipos de caracteres Unicode\n");
    
    const testes = [
        "Olá Mundo!",
        "Hello World",
        "JavaScript é incrível! 🚀",
        "Emojis: 😀😃😄😁😆😅😂🤣",
        "Acentos: àáâãäåæçèéêë",
        "Símbolos: ★☆♠♣♥♦",
        "Números: 123456789",
        "Misto: A1b2C3!@#",
        "Espaços:   múltiplos   espaços  ",
        "Vazio: ",
        "Unicode: 🎉🎊🎈🎁🎂🍰🎵🎶"
    ];
    
    testes.forEach((teste, index) => {
        console.log(`\n${index + 1}. Teste: "${teste}"`);
        console.log(`   Invertido: "${inverterString(teste)}"`);
        
        // Mostrar caracteres individuais para strings com emojis
        if (teste.includes('🎉') || teste.includes('😀')) {
            const chars = Array.from(teste);
            console.log(`   Caracteres: [${chars.map(c => `"${c}"`).join(', ')}]`);
        }
    });
}

// Função para comparar métodos
function compararMetodos() {
    console.log("\n=== COMPARAÇÃO DE MÉTODOS ===");
    
    const teste = "JavaScript 🚀 é incrível!";
    
    console.log(`String original: "${teste}"`);
    console.log(`Array.from(): "${inverterString(teste)}"`);
    console.log(`Spread operator: "${inverterStringSpread(teste)}"`);
    console.log(`Recursiva: "${inverterStringRecursiva(teste)}"`);
    console.log(`Inverter palavras: "${inverterPalavras(teste)}"`);
    console.log(`Inverter ordem: "${inverterOrdemPalavras(teste)}"`);
}

// Função para testar casos especiais
function testarCasosEspeciais() {
    console.log("\n=== TESTES DE CASOS ESPECIAIS ===");
    
    const casosEspeciais = [
        { nome: "String vazia", valor: "" },
        { nome: "Um caractere", valor: "A" },
        { nome: "Dois caracteres", valor: "AB" },
        { nome: "Espaços", valor: "   " },
        { nome: "Quebras de linha", valor: "a\nb\nc" },
        { nome: "Tabs", valor: "a\tb\tc" },
        { nome: "Caracteres especiais", valor: "!@#$%^&*()" },
        { nome: "Emoji composto", valor: "👨‍👩‍👧‍👦" },
        { nome: "Texto com emojis", valor: "Olá 👋 como vai? 😊" }
    ];
    
    casosEspeciais.forEach(caso => {
        try {
            const resultado = inverterString(caso.valor);
            console.log(`${caso.nome}: "${caso.valor}" → "${resultado}"`);
        } catch (error) {
            console.log(`${caso.nome}: ERRO - ${error.message}`);
        }
    });
}

// Função para medir performance
function medirPerformance() {
    console.log("\n=== TESTE DE PERFORMANCE ===");
    
    const stringGrande = "JavaScript é uma linguagem incrível! 🚀".repeat(1000);
    
    // Teste Array.from()
    console.time("Array.from()");
    inverterString(stringGrande);
    console.timeEnd("Array.from()");
    
    // Teste Spread operator
    console.time("Spread operator");
    inverterStringSpread(stringGrande);
    console.timeEnd("Spread operator");
    
    // Teste Recursiva (pode ser mais lenta para strings grandes)
    console.time("Recursiva");
    inverterStringRecursiva(stringGrande);
    console.timeEnd("Recursiva");
}

// Função para demonstrar problemas com métodos tradicionais
function demonstrarProblemasTradicionais() {
    console.log("\n=== PROBLEMAS COM MÉTODOS TRADICIONAIS ===");
    
    const stringComEmoji = "Hello 🚀 World";
    
    console.log(`String original: "${stringComEmoji}"`);
    console.log(`Método correto (Array.from): "${inverterString(stringComEmoji)}"`);
    console.log(`Método incorreto (split('')): "${stringComEmoji.split('').reverse().join('')}"`);
    
    console.log("\nExplicação:");
    console.log("- split('') quebra emojis em múltiplos caracteres");
    console.log("- Array.from() preserva a integridade dos caracteres Unicode");
}

// Executar todas as demonstrações
function executarDemonstracoes() {
    demonstrarInversao();
    compararMetodos();
    testarCasosEspeciais();
    demonstrarProblemasTradicionais();
    medirPerformance();
}

// Interface interativa para uso no navegador
function criarInterfaceInterativa() {
    console.log(`
=== INTERFACE INTERATIVA PARA INVERSÃO DE STRINGS ===

Funções disponíveis:

1. inverterString(str) - Método principal usando Array.from()
2. inverterStringSpread(str) - Método usando spread operator
3. inverterStringRecursiva(str) - Método recursivo
4. inverterPalavras(str) - Inverte cada palavra separadamente
5. inverterOrdemPalavras(str) - Inverte a ordem das palavras

Exemplos de uso:
inverterString("Olá Mundo!")           // "!odnuM álO"
inverterString("JavaScript 🚀")        // "🚀 tpircSavaJ"
inverterString("😀😃😄")               // "😄😃😀"

Para testar todos os métodos:
executarDemonstracoes()
    `);
}

// Executar demonstrações se o arquivo for executado diretamente
if (typeof window === 'undefined') {
    // Ambiente Node.js
    executarDemonstracoes();
    criarInterfaceInterativa();
} else {
    // Ambiente navegador
    console.log("Funções de inversão de string carregadas! Use 'executarDemonstracoes()' para ver exemplos.");
}

// Exportar funções para uso em outros módulos
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        inverterString,
        inverterStringSpread,
        inverterStringRecursiva,
        inverterPalavras,
        inverterOrdemPalavras,
        executarDemonstracoes
    };
}

