def generer_sql(mld)
    if not isinstance(mld, dict):
        raise ValueError("MLD invalid.")
    if mld.get("statut") != "success":
        raise ValueError("Le MLD doit être valide.")
    tables = mld.get("tables")
    if not isinstance(tables, dict) or not tables:
        raise ValueError("Aucune table à générer.")
    instructions = []
    for nom_table, definition in tables.items():
        colonnes = definition.get("colonnes", [])
        if not colonnes:
            raise ValueError(f"La table {nom_table} est vide.")
        lignes = []
        cles_primaires = []
        for colonne in colonnes:
            nom = colonne["nom"]
            type_sql = colonne["type"]
            ligne = f" {nom} {type_sql}"
            if colonne.get("nullable") is False:
                ligne += "NOT NULL"
            if colonne.get("unique"):
                ligne += "UNIQUE"
            lignes.append(ligne)
            if colonne.get("cle_primaire"):
                cles_primaires.append(nom)
        if cles_primaires:
            cles = ", ".join(cles_primaires)
            lignes.append(f"PRIMARY KEY ({cles})")
        for colonne in colonnes:
            if colonne.get("cle_etrangere"):
                reference = colonne.get("reference")
                if not reference:
                    raise ValueError("Référence étrangrère manquante.")
                identifiant = colonne["nom"]
                lignes.append(
                    f"FOREIGN KEY ({identifiant})"
                    f"REFERENCES {reference}"
                    f"({reference.lower()}_id)"
                )
        definition_sql = ",\n".join(lignes)
        instruction = (
            f"CREATE TABLE {nom_table} (\n"
            f"{definition_sql}\n"
            f");"
        )
        instructions.append(instruction)
    return "\n\n".join(instructions)