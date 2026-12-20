import time

from jeu import debuter_enquete


def titre():
    print("================================")
    print("Le Mystère du Louvre")
    time.sleep(0.5)
    print("Bienvenue sur notre jeu d'enquête !")
    print("Quatre bijoux ont disparu de la Galerie d'Apollon.")
    print("Préparez-vous à mettre vos compétences de détective à l'épreuve !")
    print("================================")


def main():
    nom_saisi = input("Nom du détective : ").strip()
    while nom_saisi == "":
        nom_saisi = input("Veuillez saisir un nom : ").strip()

    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }
    titre()
    print("Bonne enquête, détective", detective["nom"] + " !")
    debuter_enquete(detective)


if __name__ == "__main__":
    main()
