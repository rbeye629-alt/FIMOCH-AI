from genie_logiciel.analyseur import analyser_python
from genie_logiciel.analyseur import analyser_code
def test_code_python_correct():
    resultat = analyser_python(
        "nom = 'Rokhaya'\nprint(nom)"
    )
    assert resultat["statut"] == "success"
def test_code_python_incorrect():
    resultat = analyser_python(
        "print('Bonjour')"
    )
    assert resultat["statut"] == "error"
def test_code_python_vide():
    resultat = analyser_python("")
    assert resultat["statut"] == "error"
def test_langage_non_supporte():
    resultat = analyser_code("bonjour", "java")
    assert resultat["statut"] == "error"
