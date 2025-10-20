from flask import Flask, render_template, request, redirect, url_for, flash
from markupsafe import Markup, escape
import html
import re

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui'  # Em produção, use uma chave segura

# Lista para armazenar mensagens (em produção, use um banco de dados)
mensagens = []

def sanitizar_entrada(texto):
    """
    Sanitiza a entrada do usuário para prevenir XSS.
    
    Args:
        texto: String de entrada do usuário
        
    Returns:
        String sanitizada
    """
    if not texto:
        return ""
    
    # Remove caracteres de controle e caracteres perigosos
    texto = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', str(texto))
    
    # Escapa caracteres HTML especiais
    texto_sanitizado = html.escape(texto, quote=True)
    
    return texto_sanitizado

def validar_entrada(texto):
    """
    Valida a entrada do usuário.
    
    Args:
        texto: String de entrada do usuário
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not texto:
        return False, "Por favor, digite uma mensagem."
    
    if len(texto.strip()) == 0:
        return False, "A mensagem não pode estar vazia."
    
    if len(texto) > 1000:
        return False, "A mensagem é muito longa (máximo 1000 caracteres)."
    
    # Verifica se contém apenas caracteres permitidos
    if not re.match(r'^[a-zA-Z0-9\s.,!?@#$%^&*()_+\-=\[\]{}|;:"<>/\\`~]*$', texto):
        return False, "A mensagem contém caracteres não permitidos."
    
    return True, ""

@app.route('/')
def index():
    """Página principal que exibe o formulário e as mensagens."""
    return render_template('index.html', mensagens=mensagens)

@app.route('/enviar', methods=['POST'])
def enviar_mensagem():
    """Processa o envio de mensagem do usuário."""
    mensagem = request.form.get('mensagem', '').strip()
    
    # Valida a entrada
    is_valid, error_msg = validar_entrada(mensagem)
    
    if not is_valid:
        flash(error_msg, 'error')
        return redirect(url_for('index'))
    
    # Sanitiza a entrada
    mensagem_sanitizada = sanitizar_entrada(mensagem)
    
    # Adiciona à lista de mensagens
    mensagens.append({
        'id': len(mensagens) + 1,
        'texto': mensagem_sanitizada,
        'timestamp': request.form.get('timestamp', '')
    })
    
    flash('Mensagem enviada com sucesso!', 'success')
    return redirect(url_for('index'))

@app.route('/limpar', methods=['POST'])
def limpar_mensagens():
    """Limpa todas as mensagens."""
    mensagens.clear()
    flash('Todas as mensagens foram removidas.', 'info')
    return redirect(url_for('index'))

@app.route('/api/mensagens')
def api_mensagens():
    """API endpoint para obter mensagens em formato JSON."""
    from flask import jsonify
    return jsonify(mensagens)

@app.errorhandler(404)
def not_found(error):
    """Página de erro 404."""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Página de erro 500."""
    return render_template('500.html'), 500

if __name__ == '__main__':
    # Configurações de segurança
    app.config['SESSION_COOKIE_SECURE'] = True  # Em produção com HTTPS
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
    
    print("🚀 Servidor Flask iniciado!")
    print("📝 Acesse: http://localhost:5000")
    print("🔒 Proteção XSS ativada")
    print("⚠️  Para produção, configure HTTPS e use uma chave secreta segura")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
