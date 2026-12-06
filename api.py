import requests
API_TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJkZmMzYzE3MWE2NGE1MjI5Y2JmZWRlZWRhNzgwNjI0MCIsIm5iZiI6MTc5NjU2NTY4Mi40MjgsInN1YiI6IjZiMTU2YWIyY2Q2NTNkYjhmNDA4NTk4ZSIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.4_wKfRiFnj8EBapUECS_OWY9cIPWdT2ALhcuyymdCqk"  
BASE_URL = "https://api.themoviedb.org/3"
def chercher_titre(nom, type_media):
    if type_media !="movie":
        print("Type invalide.")
        return None
    if not nom.strip():
        print("Veuillez saisir un titre.")
        return None
    url = BASE_URL + "/search/" + type_media
    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {API_TOKEN}"
    }
    params = {
        "query": nom,
        "language": "fr-FR"
    }
    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            resultats = data.get("results", [])
            if resultats:     
                element = resultats[0]
                if type_media == "movie":
                    titre = element.get("title", "Inconnu")
                    date = element.get("release_date", "Inconnue")
                else:
                    titre = element.get("name", "Inconnu")
                    date = element.get("first_air_date", "Inconnue")
                infos = {
                    "id": element["id"],
                    "titre": titre,
                    "type": type_media,
                    "date": date,
                    "note": element.get("vote_average", 0),
                    "description": element.get("overview", "")
                }
                return infos
            else:
                return None
        else:
            print("Erreur API :", response.status_code)
            return None
    except requests.exceptions.RequestException:
        print("Erreur de connexion.")
        return None