import json

FICHIER = "films.json"

def charger_films():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)

<<<<<<< HEAD
    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


=======
    except (FileNotFoundError, json.JSONDecodeError):
        return []
>>>>>>> 2d5b34180969852ddd5594137df0b45ad174c161

def sauvegarder_films(films):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(films, f, ensure_ascii=False, indent=2)

