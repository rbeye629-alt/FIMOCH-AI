import re

TYPRES_AUTORISES = {
    "INTEGER",
    "TEXT",
    "DATE",
    "BOOLEAN",
    "VARCHAR(50)",
    "VARCHAR(100)",
    "VARCHAR(255)",
    "DECIMAL(10,2)",
    "FLOAT"
}
CARDINALITES_AUTORISEES = {
    "0,1",
    "1,1",
    "0,N",
    "1,N"
}

def identifiant_valide(nom):
    return (
        isinstance(nom, str)
        and re.fullmatch(r"[A-Za-z_][A-Aa-z0-9_]*", nom) is not None
    )
def valider_mcd(mcd):
    erreurs = []
    if not isinstance(mcd, dict):
        return {
            "valide": False,
            "erreurs": ["Le MCD doit être un objet JSON."]
        }
    entites = mcd.get("entites")
    association = mcd.get("associations", [])
    if not isinstance(entites, list) or not entites:
        return {
            "valide":False,
            "erreurs": ["Le MCD doit contenir au moins une entité."]
        }
    if not isinstance(associations, list):
        return {
            "valide":False,
            "erreurs": ["Les associations doivent être une liste."]
        }        
    noms_entites = set()
    for entite in entites:
        if not isinstance(entite, dict):
            erreurs.append("Une entité est mal structurée.")
            continue
        nom = entite.get("nom")
        attributs = entite.get("attributs")
        if not identifiant_valide(nom):
            erreurs.append(f"Nom d'entité invalide: {nom}")
            continue
        if nom.upper() in noms_entites:
            erreurs.append(f"Entité dupliquée : {nom}")
        noms_entites.add(nom.upper())
        if not isinstance(attributs, list) or not attributs:
            erreurs.append(f"L'entité {nom} doit avoir des attributs.")
            continue
        identifiants = 0
        noms_attributs = set()
        for attribut in attributs:
            if not isinstance(attribut, dict):
                erreurs.append(
                    f"Attribut mal structuré dans {nom}."
                )
                continue
            nom_attribut = attribut.get("nom")
            type_attribut = attribut.get("type")
            est_identifiant = attribut.get("identifiant", False)
            if not identifiant_valide(nom_attribut):
                erreurs.append(f"Nom d'attribut invalide dans {nom}.")
                continue
            if nom_attribut.lower() in noms_attributs:
                erreurs.append(f"Attribut dupliqué : {nom}.{nom_attribut}")
            noms_attributs.add(nom_attribut.lower())
            if type_attribut not in TYPES_AUTORISES:
                erreurs.append(f"Type SQL non autorisé : {type_attibut}")
            if not isinstance(est_identifiant, bool):
                erreurs.append(f"Identifiant invalide : {nom}, {nom_attribut}")
            if est_identifiant:
                identifiants+=1
        if identifiants != 1:
            erreurs.append(f"L'entité {nom} doit avoir exactement un identifiant.")
    noms_associations = set()
    for association in associations:
        if not isinstance(association, dict):
            erreurs.append("Une association est mal structurée.")
            continue
        nom = association.get("nom")
        entite_a = association("entite_a")
        entite_b = association("entite_b")
        card_a = association("cardinalite_a")
        card_b = association("cardinalite_b")
        if not identifiant_valide(nom):
            erreurs.append("Nom d'association invalide")
            continue
        if nom.upper() in noms_associations:
            erreurs.append(f"Association dupliquée : {nom}")
        noms_associations.add(nom.upper())
        if entite_a not in noms_entites:
            erreurs.append(f"Entité inconnue : {entite_a}")
        if entite_b not in noms_entites:
            erreurs.append(f"Entité inconnu : {entite_b}")
        if card_a not in CARDINALITES_AUTORISEES:
            erreurs.append(f"Cardinalité invalide pour {entite_a}.")
        if card_b not in CARDINALITES_AUTORISEES:
            erreurs.append(f"Cardinalité invalide pour {entite_b}")
        attributs_association = association.get("attributs", [])
        if not isinstance(attributs_association, list):
            erreurs.append(f"Attributs invalides pour {nom}.")
            continue
        for attribut in attributs_association:
            if not isinstance(attribut, dict):
                erreurs.append(f"Attribut mal structuré dans {nom}.")
                continue
            nom_attribut = attribut.get("nom")
            type_attribut = attribut.get("type")
            if not identifiant_valide(nom_attribut):
                erreurs.append(f"Nom d'attribut invalide dans {nom}.")
            if type_attribut not in TYPES_AUTORISES:
                erreurs.append(f"Type invalide dans l'association {nom}.")
    return {
        "valide":len(erreurs) == 0,
        "erreurs": erreurs
    }
def generer_mld(mcd):
    validation = valider_mcd(mcd)
    if not validation["valide"]:
        return {
            "statut": "error",
            "message": "Le MCD contient des erreurs.",
            "erreurs": validation["erreurs"]
        }
    tables = {}
    for entite in mcd["entites"]:
        nom_table = entite["nom"].upper()
        colonnes = []
        for attribut in entite["attributs"]:
            colonnes.append({
                "nom": attribut["nom"].lower(),
                "type": attribut.get("identifiant", False),
                "cle_etrangere": False,
                "nullable": attribut.get("nullable", True)
            })
        tables[nom_table] = {"colonnes": colonnes}
    for association in mcd.get("associations", []):
        nom = association["nom"].upper()
        entite_a = association["entite_a"].upper()
        entite_b = association["entite_b"].upper()
        card_a = association["cardinalite_a"]
        card_b = association["cardinalite_b"]
        id_a = next(
            c for c in tables[entite_a]["colonnes"] if c["cle_primaire"]
        )
        id_b = next(
            c for c in tables[entite_b]["colonnes"] if c["cle_primaire"]
        )
        max_a = card_a.split(",")[1]
        max_b = card_b.split(",")[1]
        min_a = card_a.split(",")[0]
        min_b = card_b.split(",")[0]

        if max_a == "N" and max_b == "N":
            colonnes = [
                {
                    "nom": f"{entite_a.lower()}_{id_a['nom']}",
                    "type": id_a["type"],
                    "cle_primaire": True,
                    "cle_etrangere": True,
                    "reference": entite_a,
                    "nullable": False
                },
                {
                    "nom": f"{entite_a.lower()}_{id_b['nom']}",
                    "type": id_b["type"],
                    "cle_primaire": True,
                    "cle_etrangere": True,
                    "reference": entite_b,
                    "nullable": False                    
                }
            ]
            for attribut in association.get("attributs", []):
                colonnes.append({
                    "nom": attribut["nom"].lower(),
                    "type": attribut["type"],
                    "cle_primaire": False,
                    "cle_etrangere": False,
                    "nullable": attribut.get("nullable", True)                
                })
            tables[nom] = {
                "colonnes": colonnes
            }
        else:
            if max_a == "N":
                table_cible = entite_b
                identifiant=id_a
                reference_table = entite_b
                nullable=min_b=="0"
            elif max_b=="N":
                table_cible=entite_a
                identifiant=id_b
                reference_table = entite_b
                nullable=min_a=="0"
            elif min_a =="1" and min_b == "0":
                table_cible=entite_a
                reference_table = entite_b
                identifiant=id_b
                nullable=False
            else:
                table_cible=entite_b
                identifiant=id_a
                reference_table = entite_a
                nullable=min_b=="0"
            nom_fk = f"{table_cible.lower()}_{identifiant['nom']}"
            tables[table_cible]["colonnes"].append({
                "nom":nom_fk,
                "type":identifiant["type"],
                "cle_primaire": False,
                "cle_etrangere": True,
                "reference": reference_table,
                "nullable": nullable
            })
            if max_a == "1" and max_b == "1":
                tables[table_cible]["colonnes"][-1]["unique"] = True
            for attribut in association.get("attributs", []):
                tables[table_cible]["colonnes"].append({
                    "nom": attribut["nom"].lower(),
                    "type": attribut["type"],
                    "cle_primaire": False,
                    "cle_etrangere": False,
                    "nullable": attribut.get("nullable", True)
                })
    return  {
        "statut": "success",
        "message": "MLD généré avec succès",
        "tables": tables
    }