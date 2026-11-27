# Salaires des développeurs en France : enquête Stack Overflow 2026

Projet final du module Data Visualisation (ECE). Application d'analyse Streamlit construite en groupe de cinq sur l'enquête Stack Overflow 2026, thème **salaires**.

## Installer et récupérer les données

Depuis ce dossier, dans un terminal :

```bash
uv sync                          # crée .venv et installe les dépendances épinglées
uv run python get_data.py        # télécharge l'enquête 2026 dans data/ (une fois, environ 120 Mo)
```

Les données ne sont jamais versionnées : `data/` est ignoré par Git.

## Organisation

| Dossier ou fichier | Rôle |
| --- | --- |
| `CADRAGE.md` | Le commanditaire, le message, les cinq axes et la maquette |
| `ARCHITECTURE.md` | Les fichiers, les fonctions, la circulation des données, le cache et les données de session |
| `get_data.py` | Télécharge les réponses et les questions de l'enquête 2026 depuis l'archive officielle de Stack Overflow |
| `notebooks/` | Les explorations partagées du groupe |
| `data/` | Les données, jamais versionnées |
