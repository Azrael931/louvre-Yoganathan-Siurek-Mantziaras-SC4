from utils import charger_fichier


def _lire_personnages(nom_fichier):
    personnages = ()
    for personne in charger_fichier(nom_fichier):
        personnages += ((personne["code"], personne["nom"], personne["role"]),)
    return personnages


VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES = {}
for code, nom, role in VISITEURS + EMPLOYES:
    CODES[code] = nom
