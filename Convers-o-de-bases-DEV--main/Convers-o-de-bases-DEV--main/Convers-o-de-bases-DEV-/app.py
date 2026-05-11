from flask import Flask, render_template, request, jsonify, redirect
from converter import converter_tudo

app = Flask(__name__)

# Página principal → abre o conversor
@app.route('/')
def home():
    return redirect('/conversor')

# Página do conversor
@app.route('/conversor')
def conversor():
    return render_template('conversor.html')

# Página da equipe
@app.route('/grupo')
def grupo():
    return render_template('grupo.html')

# API de conversão
@app.route('/api/converter', methods=['POST'])
def api_converter():
    try:
        dados = request.get_json(force=True)

        valor = dados.get('valor')
        base = dados.get('base')

        if not valor or not base:
            return jsonify({"erro": "Dados inválidos"}), 400

        resultado = converter_tudo(valor, base)

        return jsonify(resultado)

    except Exception as e:
        print("ERRO:", e)
        return jsonify({"erro": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)