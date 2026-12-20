import random
from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier


def trouver_personne(code):
    for identifiant, nom, role in VISITEURS:
        if identifiant == code:
            return "visiteur", nom, role

    for identifiant, nom, role in EMPLOYES:
        if identifiant == code:
            return "employe", nom, role

    return None, None, None


def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)
    if categorie == None:
        print("Ce code ne correspond à personne.")
        return

    implique = code == verite["coupable_principal"] or code == verite["complice"]
    branche = "innocent"
    if implique:
        branche = "coupable"

    for personne in charger_fichier("temoignages.json"):
        if personne["code"] == code:
            temoignage = random.choice(personne[branche])

    nerveux = implique
    if random.randint(1, 10) <= 3:
        nerveux = not nerveux

    print("\nVous interrogez", nom, "(" + role + ").")
    print(nom, "déclare :", temoignage)
    if nerveux:
        print("Micro-attitude : le témoin semble nerveux.")
    else:
        print("Micro-attitude : le témoin paraît calme.")

    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"] += 5

    if categorie == "visiteur" and code not in detective["suspects_identifies"]:
        detective["suspects_identifies"].append(code)
