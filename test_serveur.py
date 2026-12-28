from flask import Flask
from genie_logiciel.routes import genie_bp
app = Flask(__name__)
app.register_blueprint(genie_bp)
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )