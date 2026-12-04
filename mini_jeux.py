import json

def _charger_enigme(identifiant) :
    fichier = open("enigmes.json", "r", encoding="utf-8")
    donnees = json.load(fichier)
    for enigme in donnees :
        print(enigme)

