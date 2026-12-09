# Requêtes 311 de Montréal : analyse exploratoire (8PRO409)

Projet final du cours 8PRO409 (UQAC, automne 2026).  Aly Magassouba

## Contenu du dossier

- `analyse_311.ipynb` : notebook principal, à exécuter du début à la fin (Restart and Run All).
- `presentation_311.html` : présentation de 5 diapositives. Un seul fichier, il s'ouvre dans un navigateur et fonctionne sans Internet. Flèches ou espace pour avancer, F pour le plein écran, T pour le chronomètre.
- `Synthese_projet_311_Montreal.pdf` : synthèse de deux pages.
- `Declarations_individuelles/` : une déclaration de 100 à 150 mots par membre (PDF).
- `Scripts_presentation/` : le texte que chaque membre dit pendant la présentation (PDF).
- `requirements.txt` et `recuperer_donnees.py` : environnement Python et script de récupération des données.
- `population/` : population des 19 arrondissements au recensement de 2021 (PDF officiel de la Ville de Montréal et fichier CSV recopié), utilisée dans le notebook.
- `figures/` : images des figures Matplotlib et Seaborn produites par le notebook (elles sont recréées à chaque exécution).

## Données

Les quatre fichiers CSV du jeu *Demandes de services citoyennes (Requêtes 311)* de la Ville de Montréal doivent se trouver dans un dossier `311/` à côté du notebook (environ 2,4 Go, trop lourds pour la remise) :

- `requetes311_2014-2016.csv`
- `requetes311_2017-2018.csv`
- `requetes311_2019-2021.csv`
- `requetes311.csv` (2022 à 2026)

Page de téléchargement : https://www.donneesquebec.ca/recherche/dataset/vmtl-requete-311 (licence CC BY 4.0).

La Ville met ce jeu à jour chaque jour. Les chiffres du notebook viennent des fichiers téléchargés le 22 novembre 2026 ; avec un téléchargement plus récent, les résultats restent presque identiques (écarts de quelques demandes, surtout pour les statuts des demandes récentes).

Pour les télécharger automatiquement dans `311/`, lancez `python3 recuperer_donnees.py` (les fichiers déjà présents sont conservés).

## Exécution

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 recuperer_donnees.py
jupyter nbconvert --to notebook --execute --inplace analyse_311.ipynb
```

Le notebook s'exécute en quelques minutes. Il crée le dossier `data_clean/` (version nettoyée en Parquet) et réécrit le dossier `figures/`.
