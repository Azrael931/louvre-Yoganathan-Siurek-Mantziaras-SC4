import time


def titre():
    print("================================")
    message = "Bienvenue sur notre jeu d'enquête !\n Vous êtes sur le point de résoudre un mystère passionnant.\n Préparez-vous à mettre vos compétences de détective à l'épreuve !\n"
    for i in range(len(message)):
        print(message[i], end="", flush=True)
        time.sleep(0.1)
    print("================================")

if __name__ == "__main__":
    titre()


