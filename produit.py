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