import ast 
import os
import shutil
import subprocess
import tempfile
def analyser_python(code):
    if not isinstance(code, str) or not code.strip():
        return {
            "langage": "Python",
            "statut": "error",
            "message": "Veuillez saisir un code Python.",
            "erreurs": []
        }
    try: 
        ast.parse(code)
        return {
                "langage": "Python",
                "statut": "success",
                "message": "Acune erreur de syntaxe détectée.",
                "erreurs": []
            }
    except SyntaxError as erreur:
        return {
            "langage": "Python",
            "statut": "error",
            "message": "Acune erreur de syntaxe détectée.",
            "erreurs": [{
                "ligne": erreur.lineno,
                "colonne": erreur.offset,
                "type": "SyntaxeError",
                "message": erreur.msg
            }]
        }
def analyser_code(code, langage):
    if not isinstance(code, str) or not code.strip():
        return {
            "statut": "error",
            "message": "Le code est vide.",
            "erreurs": []
        }
    if langage == "python":
        return analyser_python(code)
    return {
        "statut": "error",
        "message": "Ce langage n'est pas encore pris en charge.",
        "erreurs": []        
    }
from html.parser import HTMLParser
def analyser_python(code):
    try:
        ast.parse(code)
        return {
            "langage": "Python",
            "statut": "success",
            "message": "Syntaxe correcte.",
            "erreurs": []           
        }
    except SyntaxError as erreur:
        return {
            "langage": "Python",
            "statut": "error",
            "message": "Erreur de syntaxe détectée.",
            "erreurs": [{
                "ligne": erreur.lineno,
                "colonne": erreur.offset,
                "type": "SyntaxeError",
                "message": erreur.msg 
        }]          
        }
def analyser_javascript(code):
    node = shutil.which("node")
    if node is None:
        return {
            "langage": "JavaScript",
            "statut": "Non_verifie",
            "message": "Node.js n'est pas installé.",
            "erreurs": []                       
        }
    fichier = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".js",
            encoding="utf-8",
            delete= False
        ) as f:
            f.write(code)
            fichier =f.name
        resultat = subprocess.run(
            [node, "--check", fichier],
            capture_output=True,
            text=True,
            timeout=5
        )
        if resultat.returncode == 0:
            return {
            "langage": "JavaScript",
            "statut": "Succes",
            "message": "Syntaxe correcte.",
            "erreurs": []                                       
            }
        return {
            "langage": "JavaScript",
            "statut": "error",
            "message": "Erreur JavaScript détectée.",
            "erreurs": [{
                "type": "SyntaxError",
                "message": resultat.stderr[-2000:]
            }]                       
        }
    except subprocess.TimeoutExpired:
        return{
            "langage": "JavaScript",
            "statut": "Non_verifie",
            "message": "Délai d'analyse dépassé.",
            "erreurs": []                       
        }
    finally:
        if fichier and os.path.exists(fichier):
            os.remove(fichier)
def analyser_css(code):
    ouvertures = code.count("{")
    fermetures = code.count("}")
    if ouvertures != fermetures:
        return{
            "langage": "CSS",
            "statut": "erreur",
            "message": "Accolades non équilibrées",
            "erreurs": [{
                "type": "StructureError",
                "message": "Vérifiez les accolades CSS."
            }]
        }
    return {
            "langage": "CSS",
            "statut": "Success",
            "message": "Structure basique vérifiée.",
            "erreurs": []      
    }
def analyser_html(code):
    class ControleurHTML(HTMLParser):
        pass
    try:
        parser = ControleurHTML()
        parser.feed(code)
        parser.close()
        return {
            "langage": "HTML",
            "statut": "success",
            "message": "Analyse lexicale terminée.",
            "erreur": [],
            "limite": "Cette analyse ne valide pas toutes les règles HTML."            
        }
    except Exception as erreur:
        return {
            "langage": "HTML",
            "statut": "error",
            "message": str(erreur),
            "erreur": [{
                "type": "HTMLParserError",
                "message": str(erreur)
            }]           
        }
def analyser_code(code, langage):
    if not isinstance(code, str) or not code.strip():
        return {
            "statut": "error",
            "message": "Veuillez saisir un code.",
            "erreurs": []
        }
    analyseurs = {
        "python": analyser_python,
        "javascript": analyser_javascript,
        "html": analyser_html,
        "css": analyser_css
    }
    langage = langage.lower().strip()
    if langage not in analyseurs:
        return {
            "statut": "error",
            "message": "Désolé! Langage non pris en charge..",
            "erreurs": []            
        }
    return analyseurs[langage](code)





