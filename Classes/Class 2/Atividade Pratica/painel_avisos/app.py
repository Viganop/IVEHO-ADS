from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def index():
    # Rota principal do sistema
    # Retorna a página HTML
    return render_template("index.html")

@app.route("/api/avisos")
def avisos():
    # Rota da API que fornece os dados
    return jsonify([
        {"id": 1, "titulo": "Prova de Programação", "descricao": "Dia 15/03"},
        {"id": 2, "titulo": "Feira Tecnológica", "descricao": "Inscrições abertas"},
        {"id": 3, "titulo": "Recesso Escolar", "descricao": "Início em 22/03"}
    ])

if __name__ == "__main__":
    # Inicia o servidor Flask
    app.run(host="127.0.0.1", port=5050, debug=True, use_reloader=False)
