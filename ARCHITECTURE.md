# Architecture technique

## Les fichiers

```
stackoverflow-2026-salaires/
├── app.py                  tableau de bord principal (page d'accueil)
├── pages/
│   ├── 1_Métiers.py        axe métiers       (Marcin 1)
│   ├── 2_Expérience.py     axe expérience    (Marcin 2)
│   ├── 3_Entreprises.py    axe entreprises   (Marcin 3)
│   ├── 4_Télétravail.py    axe télétravail   (Marcin 4)
│   └── 5_Dispersion.py     axe dispersion    (Marcin 5)
├── interface.py            fonctions Streamlit partagées par toutes les pages
├── src/                    l'analyse, sans Streamlit
│   ├── donnees.py          téléchargement, chargement, population
│   ├── commun.py           filtres et résumés partagés
│   ├── metiers.py          calculs de l'axe métiers
│   ├── experience.py       calculs de l'axe expérience
│   ├── entreprises.py      calculs de l'axe entreprises
│   ├── teletravail.py      calculs de l'axe télétravail
│   └── dispersion.py       calculs de l'axe dispersion
├── get_data.py             télécharge les données dans data/
├── notebooks/              explorations partagées
└── data/                   les données, jamais versionnées
```

L'analyse est séparée de l'interface : les fichiers de `src/` n'importent jamais Streamlit. Ils reçoivent un tableau pandas et renvoient un tableau ou un nombre, ce qui permet de les tester dans un notebook. Les fichiers `app.py`, `interface.py` et `pages/` ne font que choisir les filtres, appeler `src/` et dessiner.

## Les fonctionnalités

| Fonctionnalité | Fichiers | Fonctions |
| --- | --- | --- |
| Télécharger les données | `get_data.py`, `src/donnees.py` | `telecharger_donnees()` |
| Charger les réponses utiles | `src/donnees.py` | `charger_reponses()` |
| Définir la population et regrouper les réponses | `src/donnees.py` | `selectionner_population(reponses)` |
| Filtrer selon le profil choisi | `src/commun.py` | `filtrer_profil(population, familles, experience)` |
| Résumer les rémunérations d'un groupe | `src/commun.py` | `resumer_salaires(population)`, `mediane_par_tranche(population)` |
| Écrire la population sous chaque figure | `src/commun.py`, `interface.py` | `texte_population(nombre)`, `afficher_population(nombre)` |
| Charger une seule fois la population | `interface.py` | `obtenir_population()` |
| Choisir et garder les filtres | `interface.py` | `choisir_profil()` |
| Tableau de bord principal | `app.py` | `resumer_salaires`, `mediane_par_tranche` |
| Axe métiers | `pages/1_Métiers.py`, `src/metiers.py` | `mediane_par_famille(population)` |
| Axe expérience | `pages/2_Expérience.py`, `src/experience.py` | `salaires_par_tranche(population)` |
| Axe entreprises | `pages/3_Entreprises.py`, `src/entreprises.py` | `salaires_par_taille(population)` |
| Axe télétravail | `pages/4_Télétravail.py`, `src/teletravail.py` | `salaires_par_mode(population)`, `phrase_ecart(table)` |
| Axe dispersion | `pages/5_Dispersion.py`, `src/dispersion.py` | `quartiles(population)`, `classes_salaires(population)` |
