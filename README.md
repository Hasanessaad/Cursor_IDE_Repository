# 🔒 Servidor Flask Seguro

Um servidor web em Python usando Flask que aceita entrada do usuário e a exibe de volta, com proteção completa contra XSS (Cross-Site Scripting).

## 🚀 Características

- ✅ **Proteção XSS**: Todas as entradas são sanitizadas automaticamente
- ✅ **HTML Escaping**: Caracteres especiais são escapados
- ✅ **Validação de Entrada**: Validação de entrada e tamanho máximo
- ✅ **CSRF Protection**: Proteção contra ataques CSRF
- ✅ **Secure Cookies**: Cookies configurados com segurança
- ✅ **Interface Responsiva**: Design moderno e responsivo
- ✅ **Tratamento de Erros**: Páginas de erro personalizadas

## 📦 Instalação

1. Clone ou baixe os arquivos
2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Execução

Execute o servidor:
```bash
python py-Script/user.py
```

Acesse no navegador: `http://localhost:5000`

## 🛡️ Medidas de Segurança

### Proteção XSS
- **Sanitização**: Remove caracteres de controle perigosos
- **HTML Escaping**: Escapa caracteres HTML especiais
- **Validação**: Valida entrada contra padrões maliciosos

### Configurações de Segurança
- **Secure Cookies**: Cookies seguros configurados
- **Session Protection**: Proteção de sessão ativada
- **Input Validation**: Validação rigorosa de entrada

### Validações Implementadas
- Tamanho máximo de 1000 caracteres
- Apenas caracteres alfanuméricos e símbolos seguros
- Remoção de caracteres de controle
- Escape de caracteres HTML especiais

## 📁 Estrutura do Projeto

```
py-Script/
├── user.py              # Servidor Flask principal
├── templates/
│   ├── index.html       # Página principal
│   ├── 404.html         # Página de erro 404
│   └── 500.html         # Página de erro 500
├── requirements.txt      # Dependências Python
└── README.md           # Este arquivo
```

## 🔧 Funcionalidades

### Página Principal (`/`)
- Formulário para entrada de mensagens
- Exibição de mensagens recebidas
- Botão para limpar todas as mensagens
- Sistema de notificações (flash messages)

### API Endpoint (`/api/mensagens`)
- Retorna mensagens em formato JSON
- Útil para integração com outros sistemas

### Tratamento de Erros
- Página 404 personalizada
- Página 500 personalizada
- Tratamento de erros interno

## ⚠️ Importante para Produção

1. **Chave Secreta**: Altere a `secret_key` para uma chave segura
2. **HTTPS**: Configure HTTPS em produção
3. **Banco de Dados**: Substitua a lista em memória por um banco de dados
4. **Rate Limiting**: Implemente limitação de taxa
5. **Logs**: Configure sistema de logs
6. **Monitoramento**: Implemente monitoramento de segurança

## 🧪 Testando a Segurança

Para testar a proteção XSS, tente inserir:
```html
<script>alert('XSS')</script>
<img src="x" onerror="alert('XSS')">
<iframe src="javascript:alert('XSS')"></iframe>
```

Todas essas tentativas serão sanitizadas e não executarão código malicioso.

## 📝 Exemplo de Uso

1. Acesse `http://localhost:5000`
2. Digite uma mensagem no formulário
3. Clique em "Enviar Mensagem"
4. Veja sua mensagem exibida de forma segura
5. Use "Limpar Todas" para remover todas as mensagens

## 🔍 Código de Segurança

### Sanitização de Entrada
```python
def sanitizar_entrada(texto):
    # Remove caracteres de controle
    texto = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', str(texto))
    # Escapa caracteres HTML
    texto_sanitizado = html.escape(texto, quote=True)
    return texto_sanitizado
```

### Validação de Entrada
```python
def validar_entrada(texto):
    # Verifica tamanho máximo
    if len(texto) > 1000:
        return False, "Mensagem muito longa"
    # Verifica caracteres permitidos
    if not re.match(r'^[a-zA-Z0-9\s.,!?@#$%^&*()_+\-=\[\]{}|;:"<>/\\`~]*$', texto):
        return False, "Caracteres não permitidos"
    return True, ""
```

## 📞 Suporte

Para dúvidas ou problemas, verifique:
1. Se todas as dependências estão instaladas
2. Se a porta 5000 está disponível
3. Se não há erros no console
4. Se o firewall permite conexões na porta 5000
