# MovieHub

### Application de recherche et de gestion de films et de séries

## À propos du projet

MovieHub est une application développée en Python qui permet aux utilisateurs de rechercher des films et des séries télévisées à partir de leur titre.

Grâce à l'API The Movie Database (TMDB), l'application récupère les informations correspondantes et permet de les enregistrer dans une bibliothèque personnelle.

## Fonctionnalités

- Rechercher un film ou une série par son titre.
- Choisir le type de média : film ou série télévisée.
- Récupérer les informations depuis l'API TMDB.
- Afficher le titre, le type, la date de sortie et la note.
- Enregistrer les médias dans une bibliothèque.
- Consulter les médias enregistrés.

## Technologies utilisées

- **Python** : langage de programmation.
- **Requests** : envoi de requêtes HTTP.
- **TMDB API** : récupération des informations sur les films et les séries.
- **JSON** : stockage des données.
- **Git et GitHub** : gestion des versions et collaboration.

## Structure du projet

```text
MovieHub/
│
├── main.py       # Programme principal
├── api.py        # Communication avec l'API TMDB
├── produit.py    # Interaction avec l'utilisateur
├── donnees.py    # Gestion des données JSON
└── README.md     # Documentation du projet
```

## Installation et exécution

### 1. Cloner le dépôt

```bash
git clone https://github.com/kharroubif9-alt/MovieHub.git
```

### 2. Accéder au dossier

```bash
cd MovieHub
```

### 3. Installer la bibliothèque nécessaire

```bash
pip install requests
```

### 4. Configurer l'API TMDB

Ajouter un token d'accès TMDB valide dans la variable `API_TOKEN` du fichier `api.py`.

### 5. Lancer l'application

```bash
python main.py
```

## Membres de l'équipe

- **Ranim** : gestion des données (`donnees.py`).
- **Isra** : interaction avec l'utilisateur (`produit.py`).
- **Farah** : intégration de l'API (`api.py`) et programme principal (`main.py`).

## Source des données

MovieHub utilise [The Movie Database (TMDB)](https://www.themoviedb.org/) et ses API pour récupérer les informations sur les films et les séries.

Cette application utilise TMDB et ses API, mais n'est ni soutenue, ni certifiée, ni autrement approuvée par TMDB.

## Objectif du projet

Ce projet a été réalisé dans le cadre d'un apprentissage de la programmation afin de mettre en pratique Python, l'intégration d'API, la gestion des fichiers JSON et le travail collaboratif avec GitHub.
