
import json

FICHIER = "films.json"


def charger_films():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)

    except FileNotFoundError:
        return None

    except json.JSONDecodeError:
        return None


def sauvegarder_films(films):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(films, f, ensure_ascii=False, indent=2)
