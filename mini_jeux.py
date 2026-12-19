
import json
import random


def _charger_enigme(identifiant):
    fichier = open("data/enigmes.json", "r", encoding="utf-8")
    donnees = json.load(fichier)
    fichier.close()

    for enigme in donnees:
        if enigme["id"] == identifiant:
            return enigme

    return {}


def _normaliser(texte):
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


def enigme_logique(detective):
    enigme = _charger_enigme("E01")

    if enigme == {}:
        print("Impossible de charger cette enigme.")
        return

    print("\n--- ENIGME LOGIQUE ---")
    print(enigme["titre"])
    print(enigme["question"])
    print("Indice :", enigme["indice"])

    tentatives = 3

    while tentatives > 0:
        reponse = input("Votre reponse : ")
        reponse = reponse.strip()

        if reponse == str(enigme["reponse"]):
            print("Bonne reponse !")
            detective.points += 10
            return
        else:
            tentatives -= 1
            print("Mauvaise reponse.")
            print("Tentatives restantes :", tentatives)

    print("Vous avez echoue.")
    detective.points -= 10


def mots_cles(detective):
    enigme = _charger_enigme("E02")

    if enigme == {}:
        print("Impossible de charger cette enigme.")
        return

    print("\n--- MOTS-CLES ---")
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
        reponse = input("Quel est le mot le plus present ? ")
        reponse = _normaliser(reponse)

        if reponse == mot_max:
            print("Bonne reponse !")
            detective.points += 10
            return
        else:
            tentatives -= 1
            print("Mauvaise reponse.")
            print("Tentatives restantes :", tentatives)

    print("Vous avez echoue.")
    detective.points -= 6


def incoherence(detective, verite):
    enigme = _charger_enigme("E03")

    if enigme == {}:
        print("Impossible de charger cette enigme.")
        return

    print("\n--- DETECTER L'INCOHERENCE ---")
    print(enigme["titre"])

    type_affaire = verite["type_affaire"]
    reponse_correcte = ""

    for version in enigme["versions"]:
        if version["type_affaire"] == type_affaire:
            print(version["question"])

            for choix in version["choix"]:
                print(choix)

            reponse_correcte = version["reponse"]

    if reponse_correcte == "":
        print("Aucune version ne correspond a cette affaire.")
        return

    tentatives = 3

    while tentatives > 0:
        reponse = input("Votre reponse (A, B ou C) : ")
        reponse = reponse.upper()

        if reponse == reponse_correcte:
            print("Bonne reponse !")
            detective.points += 10
            return
        else:
            tentatives -= 1
            print("Mauvaise reponse.")
            print("Tentatives restantes :", tentatives)

    print("Vous avez echoue.")
    detective.points -= 9


def horaires(detective):
    enigme = _charger_enigme("E04")

    if enigme == {}:
        print("Impossible de charger cette enigme.")
        return

    print("\n--- RECONSTITUTION DES HORAIRES ---")
    print(enigme["titre"])
    print(enigme["question"])

    evenements = []

    for evenement in enigme["evenements"]:
        evenements.append(evenement)

    random.shuffle(evenements)

    for evenement in evenements:
        print(evenement["description"])

    reponse_correcte = ""

    for evenement in enigme["evenements"]:
        reponse_correcte += evenement["lettre"]

    tentatives = 3

    while tentatives > 0:
        reponse = input("Entrez l'ordre chronologique des lettres : ")
        reponse = reponse.lower()
        reponse = reponse.replace(" ", "")

        if reponse == reponse_correcte:
            print("Bonne reponse !")
            detective.points += 10
            return
        else:
            tentatives -= 1
            print("Mauvaise reponse.")
            print("Tentatives restantes :", tentatives)

    print("Vous avez echoue.")
    detective.points -= 9
