from flask import Blueprint, request, jsonify
from genie_logiciel.analyseur import analyser_code
from genie_logiciel.diagnostic import generer_diagnostic
from genie_logiciel.modelisation import (valider_mcd, generer_mld)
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


@genie_bp.route("/api/genie/diagnostic", methods=["POST"])
def diagnostic():
    donnees = request.get_json(silent= True)
    if not isinstance(donnees, dict):
        return jsonify({
            "statut": "error",
            "message":"Requête JSON invalide."
        }), 400
    code = donnees.get("code")
    langage = donnees.get("langage")
    if not isinstance(code, str) or not isinstance(langage, str):
        return jsonify({
            "statut":"error",
            "message":"Code et langage obligatoires."
        }), 400
    if len(code) > 50000:
        return jsonify({
            "statut":"error",
            "message":"Code trop volumineux."
        }), 413
    resultat = analyser_code(code, langage)
    diagnostic = generer_diagnostic(
        resultat,
        code,
        langage
    )
    return jsonify(diagnostic), 200

@genie_bp.route("/api/genie/modelisation/valider", methods=["POST"])
def valider_modele():
    donnees = request.get_json(silent=True)
    if not isinstance(donnees, dict):
        return jsonify({
            "statut": "error",
            "message": "Données JSON invalides."
        }), 400
    resultat = valider_mcd(donnees)
    if not resultat["valide"]:
        return jsonify({
            "statut": "error",
            "message": "Le modèle contient des erreurs.",
            "erreurs": resultat["erreurs"]
        }), 400
    return jsonify({
        "statut": "success",
        "message": "MCD valide.",
        "erreurs": []
    }), 200

@genie_bp.route("/api/genie/modelisation/generer-mld",methods=["POST"])
def creer_mld():
    donnees = request.get_json(silent=True)
    if not isinstance(donnees, dict):
        return jsonify({
            "statut": "error",
            "message": "Données JSON invalides."            
        }), 400
    resultat = generer_mld(donnees)
    if resultat["statut"] = "error":
        return jsonify(resultat), 400
    return jsonify(resultat), 200




















