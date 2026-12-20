import json


def chemin(nom):
    return "data/" + nom


def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as fichier:
        return json.load(fichier)


def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=4)


def noter_au_journal(message):
    with open(chemin("journal_enquete.txt"), "a", encoding="utf-8") as fichier:
        fichier.write(message + "\n")


def remplacer_rapport(contenu):
    with open(chemin("rapport_final.txt"), "w", encoding="utf-8") as fichier:
        fichier.write(contenu)


def trier(scores):
    couples = []
    for code in scores:
        couples.append((code, scores[code]))

    for i in range(len(couples)):
        for j in range(i + 1, len(couples)):
            if couples[j][1] > couples[i][1]:
                couples[i], couples[j] = couples[j], couples[i]

    return couples
