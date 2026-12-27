from flask import Blueprint, request, jsonify
from genie_logiciel.analyseur import analyser_code
genie_bp = Blueprint("genie", __name__)
@genie_bp.route("/api/genie/analyser", methods = ["POST"])
def analyser():
    donnees = request.get_json(silent=True)
    if not isinstance(donnees, dict):
        return jsonify({
            "statut": "error",
            "message": "Requête JSON invalide."
        }), 400
    code = donnees.get("code")
    langage = donnees.get("langage")
    if not isinstance(code, str) or not isinstance(langage, str):
        return jsonify({
            "statut": "error",
            "message": "Le code et le langage son obligatoires."
        }), 400
    if len(code) > 50000:
        return jsonify({
            "statut": "error",
            "message": "Code trop volumineux."
        }), 413
    resultat = analyser_code(code, langage)
    return jsonify(resultat), 200