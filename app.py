
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/index.html")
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
    return render_template("gl.html")

@app.route("/commercants")
def commercants():
    return render_template("/com.html")

if __name__ == "__main__":
    app.run(debug=True)