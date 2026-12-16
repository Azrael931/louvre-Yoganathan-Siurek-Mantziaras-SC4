import json
import random

def _charger_enigme(identifiant) :
    fichier = open("enigmes.json", "r", encoding="utf-8")
    donnees = json.load(fichier)
    fichier.close()
    
    for enigme in donnees:
        if enigme["id"] == identifiant :
            return enigme

return {}

def _normaliser(texte) :
    texte = texte.lower()
    texte = texte.strip()

    texte = texte.replace("é", "e")
    texte = texte.replace("è", "e")
    texte = texte.replace("ê", "e")
    texte = texte.replace("à", "a")
    texte = texte.replace("â", "a")
    texte = texte.replace("ù", "u")
    texte = texte.replace("û", "u")
    texte = texte.replace("ô", "o")
    texte = texte.replace("î", "i")
    texte = texte.replace("ï", "i")
    texte = texte.replace("ç", "c")
    
    return texte

def enigme_logique(detective) :
    enigme = _charger_enigme("E01")

    if enigme == {} :
        print("Impossible de charger cette enigme.")
        return

    print