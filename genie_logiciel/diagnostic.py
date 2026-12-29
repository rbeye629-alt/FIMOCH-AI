def expliquer_erreur(erreur, langage):
    message = str(erreur.get("message", ""))
    type_erreur = erreur.get("type", "")
    langage = langage.lower()
    if langage == "python":
        if type_erreur == "SyntaxError":
            if "never closed" in message.lower:
                return {
                    "titre":"Parenthèse ou délimiteurnon fermé",
                    "explication":"Un élément ouvert dans ton code n'a pas été correctement fermé.",
                    "conseil":"Vérifie les parenthèses, les crochets et les guillemets."
                }
            if "invalid syntax" in message.lower:
                return {
                    "titre":"Erreur de syntaxe",
                    "explication":"Python ne reconnait pas la structure de cette instruction.",
                    "conseil":"Vérifie la syntaxe de ton code, notamment les indentations et les caractères spéciaux."
                }
            if "unexpected indent" in message.lower():
                return {
                    "titre":"Indentation inattendue",
                    "explication":"Il y a un problème avec l'indentation de ton code.",
                    "conseil":"Assure-toi que toutes les lignes sont correctement indentées selon les règles de Python."
                }
            return {
                "titre":"Erreur de syntaxe",
                "explication":"Python ne peut pas analyser correctement cette instruction.",
                "conseil":"Vérifie la ligne indiquée et les lignes qui la précèdent."
            }
    if langage == "css":
        return {
            "titre":"Problème de structure CSS",
            "explication":"La structure des accolades de ton CSS présente une incohérence.",
            "conseil":"Vérifie les blocs de règles CSS."
        }
    if langage == "javascript":
        return {
            "titre":"Erreur JavaScript",
            "explication":"Le moteur JavaScript à signalé un problème dans la syntaxe du programme.",
            "conseil":"Vérifie la ligne signalée et les instructions qui la précédent."
        }
    if langage == "html":
        return {
            "titre":"Problème HTML",
            "explication":"Un problème a été signalé pendant l'analyse HTML.",
            "conseil":"Vérifie la structure de tes balises."
        }
    return {
        "titre":"Erreur détectée",
        "explication":message,
        "conseil":"Vérifie ton code."
    }
def generer_diagnostic(resultat, code, langage):
    if resultat.get("statut") != "error":
        return {
            "statut": resultat.get("statut"),
            "message": resultat.get("message"),
            "diagnostics": [],
            "code_initial": code
        }
    diagnostics = []
    for erreur in resultat.get("erreurs", []):
        ligne = erreur.get("ligne")
        contenu_ligne = None
        if isinstance(ligne, int) and ligne > O:
            lignes = code.splitlines()
            if ligne <=len(lignes):
                contenu_ligne = lignes[ligne - 1]
        explication = expliquer_erreur(
            erreur,
            langage
        )
        diagnostic.append({
            "ligne":ligne,
            "code_concerne":contenu_ligne,
            "type":erreur.get("type"),
            "message_technique": erreur.get("message"),
            "titre": explication["titre"],
            "explication": explication["explication"],
            "conseil": explication["conseil"]
        })
    return {
        "statut":"error",
        "langage":langage,
        "message":"Analyse terminée : des problèmes ont été détectés.",
        "nombre_erreurs": len(diagnostics),
        "diagnostics": diagnostics,
        "code_initial": code
    }
