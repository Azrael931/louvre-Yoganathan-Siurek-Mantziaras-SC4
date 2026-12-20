from personnages import VISITEURS, CODES
from utils import charger_fichier, trier


def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        return ["I01", "I07", "I09", "I10"]

    indices = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        indices.append("I08")
    return indices


def _cibles(role, verite):
    implique = []
    innocente = []
    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piege = verite["innocente"]

    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice != None:
            implique.append(complice)
        elif coupable != None:
            implique.append(coupable)
    elif role == "empreinte_gants" or role == "chronologie_trou" or role == "extrait_camera":
        if coupable != None:
            implique.append(coupable)
        if role == "extrait_camera" and verite["type_affaire"] == "mise_en_scene" and piege != None:
            implique.append(piege)
    elif role == "mise_en_scene":
        if piege != None:
            implique.append(piege)
    elif role == "alibi_solide" or role == "faux_vol":
        for code, nom, fonction in VISITEURS:
            if role == "faux_vol" or (code != coupable and code != piege):
                innocente.append(code)

    return implique, innocente


def cartes_trouvees(detective, verite):
    cartes = []
    for carte in charger_fichier("indices.json"):
        if carte["id"] in detective["indices_trouves"]:
            carte["implique"], carte["innocente"] = _cibles(carte["role"], verite)
            cartes.append(carte)
    return cartes


def analyser(detective, verite):
    scores = {}
    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]

    for carte in cartes_trouvees(detective, verite):
        for code in carte["implique"]:
            scores[code] += 15
            if scores[code] > 100:
                scores[code] = 100
        for code in carte["innocente"]:
            scores[code] -= 20
            if scores[code] < 0:
                scores[code] = 0

    hypotheses = []
    for code in scores:
        if scores[code] >= 70:
            hypotheses.append(CODES[code] + " : très suspect, concentrez vos recherches.")
        elif scores[code] >= 45:
            hypotheses.append(CODES[code] + " : suspect, à interroger en priorité.")
        elif scores[code] <= 10:
            hypotheses.append(CODES[code] + " : quasiment innocenté.")

    detective["hypotheses"] = hypotheses
    return scores


def afficher_cartes(detective, verite):
    for carte in cartes_trouvees(detective, verite):
        print(carte["id"], "-", carte["titre"])
        print(carte["texte"])
        for code in carte["implique"]:
            print("Implique :", CODES[code])
        for code in carte["innocente"]:
            print("Innocente :", CODES[code])


def afficher_scores(scores):
    for code, score in trier(scores):
        print(code, "-", CODES[code], ":", str(score) + "/100")
