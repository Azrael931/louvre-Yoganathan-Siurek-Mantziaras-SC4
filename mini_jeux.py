import random
from utils import charger_fichier


def _charger_enigme(identifiant):
    for enigme in charger_fichier("enigmes.json"):
        if enigme["id"] == identifiant:
            return enigme

    return {}


def _normaliser(texte):
    texte = texte.lower()
    texte = texte.strip()

    texte = texte.replace("é", "e")
    texte = texte.replace("è", "e")
    texte = texte.replace("ê", "e")
    texte = texte.replace("ë", "e")
    texte = texte.replace("à", "a")
    texte = texte.replace("â", "a")
    texte = texte.replace("ä", "a")
    texte = texte.replace("ù", "u")
    texte = texte.replace("û", "u")
    texte = texte.replace("ü", "u")
    texte = texte.replace("ô", "o")
    texte = texte.replace("ö", "o")
    texte = texte.replace("î", "i")
    texte = texte.replace("ï", "i")
    texte = texte.replace("ç", "c")

    return texte


def enigme_logique(detective):
    enigme = _charger_enigme("E01")

    if enigme == {}:
        print("Impossible de charger cette énigme.")
        return False

    print("\n--- ÉNIGME LOGIQUE ---")
    print(enigme["titre"])
    print(enigme["question"])

    tentatives = 3

    while tentatives > 0:
        reponse = input("Votre réponse : ").strip()

        if reponse == enigme["reponse"]:
            print("Bonne réponse !")
            detective["score"] += 10
            return True

        tentatives -= 1
        print("Mauvaise réponse. Tentatives restantes :", tentatives)
        if tentatives > 0:
            print("Indice :", enigme["indice"])

    print("Vous avez échoué.")
    detective["score"] -= 10
    return False


def mots_cles(detective):
    enigme = _charger_enigme("E02")

    if enigme == {}:
        print("Impossible de charger cette énigme.")
        return False

    print("\n--- MOTS-CLÉS ---")
    print(enigme["titre"])
    print(enigme["texte"])

    texte = _normaliser(enigme["texte"])

    texte = texte.replace(".", " ")
    texte = texte.replace(",", " ")
    texte = texte.replace(";", " ")
    texte = texte.replace(":", " ")
    texte = texte.replace("!", " ")
    texte = texte.replace("?", " ")

    mots = texte.split()
    frequences = {}

    for mot in mots:
        if mot in frequences:
            frequences[mot] += 1
        else:
            frequences[mot] = 1

    mot_max = ""
    frequence_max = 0

    for mot in frequences:
        if frequences[mot] > frequence_max:
            mot_max = mot
            frequence_max = frequences[mot]

    tentatives = 3
    while tentatives > 0:
        reponse = _normaliser(input("Quel est le mot le plus présent ? "))

        if reponse == mot_max:
            print("Bonne réponse !")
            detective["score"] += 10
            return True

        tentatives -= 1
        detective["score"] -= 2
        print("Mauvaise réponse. Tentatives restantes :", tentatives)

    print("Bonne réponse :", enigme["reponse"])
    return False


def incoherence(detective, verite):
    enigme = _charger_enigme("E03")

    if enigme == {}:
        print("Impossible de charger cette énigme.")
        return False

    print("\n--- DÉTECTER L'INCOHÉRENCE ---")
    print(enigme["titre"])

    reponse_correcte = ""
    for version in enigme["versions"]:
        if version["type"] == verite["type_affaire"]:
            print(version["question"])
            choix = version["choix"]
            for lettre in choix:
                print(lettre, "-", choix[lettre])
            reponse_correcte = version["bonne_reponse"]

    if reponse_correcte == "":
        print("Aucune version ne correspond à cette affaire.")
        return False

    tentatives = 3
    while tentatives > 0:
        reponse = input("Votre réponse (A, B ou C) : ").strip().upper()

        if reponse == reponse_correcte:
            print("Bonne réponse !")
            detective["score"] += 10
            return True
        elif reponse in choix:
            tentatives -= 1
            detective["score"] -= 3
            print("Mauvaise réponse. Tentatives restantes :", tentatives)
        else:
            print("Saisissez une réponse proposée.")

    print("Bonne réponse :", reponse_correcte)
    return False


def horaires(detective):
    enigme = _charger_enigme("E04")

    if enigme == {}:
        print("Impossible de charger cette énigme.")
        return False

    print("\n--- RECONSTITUTION DES HORAIRES ---")
    print(enigme["titre"])
    print("Retrouvez l'ordre chronologique des événements.")

    evenements = []
    for evenement in enigme["evenements"]:
        evenements.append(evenement)

    random.shuffle(evenements)

    for evenement in evenements:
        print(evenement["lettre"], "-", evenement["evenement"])

    reponse_correcte = ""
    for evenement in enigme["evenements"]:
        reponse_correcte += evenement["lettre"]

    tentatives = 3
    reussi = False
    while tentatives > 0 and not reussi:
        reponse = input("Entrez l'ordre chronologique des lettres : ")
        reponse = reponse.lower().replace(" ", "")

        if reponse == reponse_correcte:
            print("Bonne réponse !")
            detective["score"] += 10
            reussi = True
        else:
            tentatives -= 1
            detective["score"] -= 3
            print("Mauvaise réponse. Tentatives restantes :", tentatives)

    print("Chronologie correcte :")
    for evenement in enigme["evenements"]:
        print(evenement["heure"], "-", evenement["evenement"])
    return reussi
