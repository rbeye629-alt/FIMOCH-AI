
from flask import Flask, render_template,request, jsonify

app = Flask(__name__)

@app.route("/")
def accueil():
    return render_template("index.html")

@app.route("/connexion")
def connexion():
    return render_template("connexion.html")

@app.route("/discussion")
def discussion():
    return render_template("discussion.html")

@app.route("/genie-logiciel")
def genie_logiciel():
    return render_template("genie_logiciel.html")

@app.route("/commercants")
def commercants():
    return render_template("commercants.html")
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "").strip()
    if not message:
        return jsonify({"reponse":"Écris un message pour commencer."})

    reponse = "Bonjour ! Je suis Fichmack AI. Comment puis-je t'aider ?"

    return jsonify({"reponse": reponse})
if __name__ == "__main__":
    app.run(debug=True)
