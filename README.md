# Salaires des développeurs en France : enquête Stack Overflow 2026

Application en ligne : https://salaires-developpeurs-france-ece.streamlit.app/

Projet final du module Data Visualisation (ECE). Application d'analyse Streamlit construite en groupe de cinq sur l'enquête Stack Overflow 2026, thème **salaires**.

## Lancer l'application

Depuis ce dossier, dans un terminal :

```bash
uv sync                                  # crée .venv et installe les dépendances épinglées
uv run python get_data.py                # télécharge l'enquête 2026 dans data/ (une fois, environ 120 Mo)
uv run streamlit run Tableau_de_bord.py  # démarre l'application sur http://localhost:8501
```

Si `data/` est vide au lancement, l'application télécharge elle-même les données. Les données ne sont jamais versionnées : `data/` est ignoré par Git.

## Organisation

| Dossier ou fichier | Rôle |
| --- | --- |
| `Tableau_de_bord.py` | Le tableau de bord principal et son message pour la DRH |
| `pages/` | Les cinq axes d'approfondissement, un par membre |
| `interface.py` | Les fonctions Streamlit partagées : chargement en cache, filtres, population sous chaque figure |
| `src/` | L'analyse, sans Streamlit |
| `CADRAGE.md` | Le commanditaire, le message, les cinq axes et la maquette |
| `ARCHITECTURE.md` | Les fichiers, les fonctions, la circulation des données, le cache et les données de session |
| `get_data.py` | Télécharge les réponses et les questions de l'enquête 2026 depuis l'archive officielle de Stack Overflow |
| `notebooks/` | Les explorations : 01 à 03 en commun, 04 à 08 une par axe, et les notes partagées |
| `data/` | Les données, jamais versionnées |
