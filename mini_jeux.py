import json

def _charger_enigme(identifiant) :
    fichier = open("enigmes.json", "r", encoding="utf-8")
    donnees = json.load(fichier)
    fichier.close()
    
    for enigme in donnees:
        if enigme["id"] == identifiant :
            return enigme
        return {}
