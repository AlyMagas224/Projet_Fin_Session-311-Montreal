"""Télécharge les quatre fichiers CSV du jeu "Demandes de services citoyennes (Requêtes 311)" dans le dossier 311/.

Source : https://www.donneesquebec.ca/recherche/dataset/vmtl-requete-311 (Ville de Montréal, licence CC BY 4.0)

Usage depuis la racine du projet :
    python3 recuperer_donnees.py            # télécharge les fichiers manquants
    python3 recuperer_donnees.py --lister   # affiche seulement les adresses, sans rien télécharger
"""
import json
import ssl
import sys
import urllib.error
import urllib.request
from pathlib import Path

try:
    import certifi  # installé avec jupyter : évite les erreurs de certificat SSL de Python sur macOS
    CONTEXTE = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    CONTEXTE = ssl.create_default_context()

PAGE = "https://www.donneesquebec.ca/recherche/api/3/action/package_show?id=vmtl-requete-311"
FICHIERS = ["requetes311_2014-2016.csv", "requetes311_2017-2018.csv", "requetes311_2019-2021.csv", "requetes311.csv"]
DOSSIER = Path("311")
# le portail refuse l'identifiant par défaut de Python (erreur 403) : on se présente avec un nom simple
ENTETES = {"User-Agent": "recuperer_donnees.py (projet scolaire)"}

# on lit les adresses officielles dans le catalogue, au lieu de les écrire à la main
try:
    with urllib.request.urlopen(urllib.request.Request(PAGE, headers=ENTETES), timeout=60, context=CONTEXTE) as reponse:
        ressources = json.load(reponse)["result"]["resources"]
except urllib.error.URLError as erreur:
    sys.exit(f"Connexion impossible à Données Québec ({erreur.reason}). Si c'est un problème de certificat SSL, "
             "lancez le script avec l'environnement du projet (pip install -r requirements.txt) "
             "ou téléchargez les fichiers à la main depuis la page du jeu de données.")
adresses = {r["url"].rsplit("/", 1)[-1]: r["url"] for r in ressources if r["url"].lower().endswith(".csv")}

DOSSIER.mkdir(exist_ok=True)
for nom in FICHIERS:
    if nom not in adresses:
        sys.exit(f"{nom} introuvable dans le catalogue Données Québec : vérifiez la page du jeu de données.")
    destination = DOSSIER / nom
    if "--lister" in sys.argv:
        print(nom, adresses[nom])
    elif destination.exists():
        print(f"{nom} : déjà présent, on le garde")
    else:
        print(f"{nom} : téléchargement...")
        with urllib.request.urlopen(urllib.request.Request(adresses[nom], headers=ENTETES), timeout=120, context=CONTEXTE) as reponse, open(destination, "wb") as sortie:
            while bloc := reponse.read(1024 * 1024):
                sortie.write(bloc)
        print(f"{nom} : {destination.stat().st_size / 1e6:,.0f} Mo")
