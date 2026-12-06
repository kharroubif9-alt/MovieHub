import produit
import donnees
def main():
    while True:
        print("\n===== MOVIEHUB =====")
        print("1. Ajouter un film")
        print("2. Afficher la bibliotheque")
        print("3. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
<<<<<<< HEAD
            produit.produit()
=======
            produit.chercher_titre()

>>>>>>> 2d5b34180969852ddd5594137df0b45ad174c161
        elif choix == "2":

            elements = donnees.charger_films()

            if elements:
                for element in elements:
                    print("--------------------")
                    print("Titre :", element["titre"])
                    print("Type :", element["type"])
                    print("Date :", element["date"])
                    print("Note :", element["note"])

            else:
                print("Bibliotheque vide.")

        elif choix == "3":
            print("Au revoir !")
            break

        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()
