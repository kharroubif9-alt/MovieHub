<<<<<<< HEAD
import api
import donnees
def produit():
    nom = input(" Donner le titre du film ou serie :")
    infos = api.chercher_titre(nom,"movie")
    if infos:
        elements = donnees.charger_films()
        elements.append(infos)
        donnees.sauvegarder_films(elements)
        print(" Element ajoute avec succes. ")
    else:
        print(" Aucun resultat trouve. ")
=======

import api
import donnees

def produit():
    nom = input("Donner le titre du film ou de la serie : ")

    type_media = input("Choisir le type (movie/tv) : ")

    infos = api.chercher_titre(nom, type_media)

    if infos:
        elements = donnees.charger_films()

        if elements is None:
            elements = []

        elements.append(infos)
        donnees.sauvegarder_films(elements)

        print("Element ajoute avec succes.")

    else:
        print("Aucun resultat trouve.")
>>>>>>> 2d5b34180969852ddd5594137df0b45ad174c161
