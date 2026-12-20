import os
import time
from utils import chemin, charger_fichier, ecrire_json


def verifier():
    if not os.path.exists(chemin("sauvegarde.json")):
        return False

    with open(chemin("sauvegarde.json"), "r", encoding="utf-8") as fichier:
        if fichier.read().strip() == "":
            return False

    donnees = charger_fichier("sauvegarde.json")
    for cle in ["detective", "contexte", "verite"]:
        if cle not in donnees or donnees[cle] == None:
            return False
    return True


def charger():
    donnees = charger_fichier("sauvegarde.json")
    return donnees["detective"], donnees["contexte"], donnees["verite"]


def sauvegarder(detective, contexte, verite):
    donnees = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite,
        "sauvegarde_le": time.strftime("%d/%m/%Y %H:%M:%S")
    }
    ecrire_json(donnees, "sauvegarde.json")


def effacer():
    ecrire_json({
        "detective": None,
        "contexte": None,
        "verite": None,
        "sauvegarde_le": None
    }, "sauvegarde.json")
