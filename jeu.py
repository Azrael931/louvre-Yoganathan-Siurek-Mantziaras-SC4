import random
from personnages import VISITEURS, EMPLOYES, CODES
from utils import charger_fichier, ecrire_json, noter_au_journal
from indices import choisir_indices
from enquete import interroger
from mini_jeux import enigme_logique, mots_cles
import sauvegarde


def entrer():
    input("Appuyez sur Entrée pour continuer...")


def _generer_partie():
    type_affaire = random.choice(["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"])
    coupable = None
    complice = None
    innocente = None

    if type_affaire != "faux_vol":
        coupable = random.choice(VISITEURS)[0]

    if type_affaire == "voleur_complice":
        complice = random.choice(EMPLOYES)[0]
    elif type_affaire == "mise_en_scene":
        autres_visiteurs = []
        for code, nom, role in VISITEURS:
            if code != coupable:
                autres_visiteurs.append(code)
        innocente = random.choice(autres_visiteurs)

    scores = {}
    for code in CODES:
        scores[code] = random.randint(5, 30)

    total = 0
    for objet in charger_fichier("objets_voles.json"):
        total += objet["valeur_estimee"]

    verite = {
        "coupable_principal": coupable,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": total,
        "scores_de_base": scores
    }

    ecrire_json(verite, "verite_partie.json")
    return verite


def _afficher_etat(detective, verite):
    print("\n--- État de l'enquête - Chapitre", detective["chapitre"], "---")
    print("Score du détective :", detective["score"])

    noms = []
    for code in detective["suspects_identifies"]:
        noms.append(CODES[code])

    print("Suspects identifiés ({}/{}) : {}".format(
        len(noms), len(VISITEURS), ", ".join(noms)))
    print("Indices trouvés ({}/{}) : {}".format(
        len(detective["indices_trouves"]),
        len(choisir_indices(verite["type_affaire"])),
        ", ".join(detective["indices_trouves"])))


def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]) and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)
        print("[+ Indice", code, "ajouté à votre dossier]")


def _chapitre1(detective, contexte, verite):
    print("\n================================")
    print("CHAPITRE 1 - DÉCOUVERTE DU VOL")
    print("================================")
    print("Paris, 8 h 05. Le directeur du musée du Louvre vous contacte.")
    print("Détective", detective["nom"] + ", quatre bijoux ont disparu de la Galerie d'Apollon !")
    print("\nListe des pièces disparues :")

    for objet in charger_fichier("objets_voles.json"):
        print(objet["id"], "-", objet["nom"], "-", objet["vitrine"],
              "-", objet["emplacement"], "-", objet["valeur_estimee"], "€")

    print("Valeur totale estimée :", verite["vol_au_depart"], "€")
    print("Vous arrivez sur les lieux du vol pour commencer votre enquête.")
    noter_au_journal("Chapitre 1 : découverte du vol.")
    detective["chapitre"] = 2
    entrer()


def _chapitre2(detective, contexte, verite):
    print("\n================================")
    print("CHAPITRE 2 - INSPECTION DE LA SCÈNE")
    print("================================")
    for objet in charger_fichier("objets_voles.json"):
        print("Vous examinez la vitrine", objet["vitrine"], "où se trouvait", objet["nom"])

    print("Les serrures présentent des rayures. L'alarme a été neutralisée de 23 h 52 à 00 h 01.")
    _relever_indice(detective, "I01", verite)
    print("Le directeur vous donne accès à la salle des caméras.")

    if enigme_logique(detective):
        print("Le code ouvre la porte de la salle des caméras.")
    else:
        print("Vous forcez la porte avec un pied-de-biche.")

    print("Vous récupérez les enregistrements. Leur analyse sera disponible plus tard.")
    noter_au_journal("Chapitre 2 : inspection de la scène et récupération des images.")
    detective["chapitre"] = 3
    entrer()


def _chapitre3(detective, contexte, verite):
    print("\n================================")
    print("CHAPITRE 3 - INTERROGATOIRES")
    print("================================")
    print("Visiteurs présents :")
    for code, nom, role in VISITEURS:
        print(code, "-", nom, "(" + role + ")")

    print("\nEmployés de service :")
    for code, nom, role in EMPLOYES:
        print(code, "-", nom, "(" + role + ")")

    print("Saisissez un code, 'aide' pour revoir la liste ou 'suite' pour continuer.")
    choix = input("Code : ").strip().upper()

    while choix != "SUITE":
        if choix == "AIDE":
            for code in CODES:
                print(code, "-", CODES[code])
        elif choix in CODES:
            interroger(detective, choix, verite, contexte)
        else:
            print("Code inconnu. Veuillez réessayer.")
        choix = input("Code : ").strip().upper()

    print("Un gardien vous remet le registre de nuit retrouvé sur une clé USB.")
    _relever_indice(detective, "I03", verite)

    if mots_cles(detective):
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre reste inexploitable.")

    if "I05" in choisir_indices(verite["type_affaire"]):
        print("Vous repérez une contradiction entre les témoignages.")
        _relever_indice(detective, "I05", verite)

    noter_au_journal("Chapitre 3 : interrogatoires terminés.")
    detective["chapitre"] = 4
    entrer()


def debuter_enquete(detective):
    reprendre = "non"
    if sauvegarde.verifier():
        reprendre = input("Une sauvegarde existe. Reprendre (oui/non) ? ").strip().lower()
        while reprendre != "oui" and reprendre != "non":
            reprendre = input("Répondez par oui ou non : ").strip().lower()

    if reprendre == "oui":
        detective, contexte, verite = sauvegarde.charger()
        _afficher_etat(detective, verite)
    else:
        contexte = {"interroges": []}
        verite = _generer_partie()
        noter_au_journal("Nouvelle enquête : " + detective["nom"])

    if detective["chapitre"] == 1:
        _chapitre1(detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)

    if detective["chapitre"] == 2:
        _chapitre2(detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)

    if detective["chapitre"] == 3:
        _chapitre3(detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)

    print("\nFin du chapitre 3. Votre enquête est sauvegardée.")
    _afficher_etat(detective, verite)
