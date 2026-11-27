# Architecture technique

## Les fichiers

```
stackoverflow-2026-salaires/
├── Tableau_de_bord.py      tableau de bord principal (page d'accueil)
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
├── notebooks/              explorations : 01 à 03 en commun, 04 à 08 une par axe
└── data/                   les données, jamais versionnées
```

L'analyse est séparée de l'interface : les fichiers de `src/` n'importent jamais Streamlit. Ils reçoivent un tableau pandas et renvoient un tableau ou un nombre, ce qui permet de les tester dans un notebook. Les fichiers `Tableau_de_bord.py`, `interface.py` et `pages/` ne font que choisir les filtres, appeler `src/` et dessiner.

## Les fonctionnalités

| Fonctionnalité | Fichiers | Fonctions |
| --- | --- | --- |
| Télécharger les données | `get_data.py`, `src/donnees.py` | `telecharger_donnees()` |
| Charger les réponses utiles (et les télécharger si `data/` est vide) | `src/donnees.py` | `charger_reponses()` |
| Définir la population et regrouper les réponses | `src/donnees.py` | `selectionner_population(reponses)` |
| Filtrer selon le profil choisi | `src/commun.py` | `filtrer_profil(population, familles, experience)` |
| Résumer les rémunérations | `src/commun.py` | `resumer_salaires(population)`, `resumer_par_groupe(population, colonne, ordre)` |
| Découper l'expérience en tranches | `src/commun.py` | `ajouter_tranche(population)` |
| Écrire un montant en euros | `src/commun.py` | `euros(valeur)` |
| Écrire la population sous chaque figure | `src/commun.py`, `interface.py` | `texte_population(nombre)`, `afficher_population(nombre)` |
| Charger une seule fois la population | `interface.py` | `obtenir_population()` |
| Choisir et garder les filtres | `interface.py` | `choisir_profil()`, `garder_familles()`, `garder_experience()` |
| Prévenir quand aucun groupe n'a assez de répondants | `interface.py` | `avertir_trop_peu()` |
| Tableau de bord principal | `Tableau_de_bord.py` | `resumer_salaires`, `resumer_par_groupe`, `ajouter_tranche` |
| Axe métiers | `pages/1_Métiers.py`, `src/metiers.py` | `mediane_par_famille(population)` |
| Axe expérience | `pages/2_Expérience.py`, `src/experience.py` | `salaires_par_tranche(population)`, `phrase_progression(table)` |
| Axe entreprises | `pages/3_Entreprises.py`, `src/entreprises.py` | `salaires_par_taille(population)` |
| Axe télétravail | `pages/4_Télétravail.py`, `src/teletravail.py` | `salaires_par_mode(population)`, `phrase_ecart(table)` |
| Axe dispersion | `pages/5_Dispersion.py`, `src/dispersion.py` | `quartiles(population)` |

## La circulation des données

```
data/survey_results_public.csv          30 903 réponses, 212 colonnes
        │
        │  charger_reponses()            télécharge les données si elles manquent, garde les 8 colonnes utiles
        ▼
toutes les réponses (8 colonnes)
        │
        │  selectionner_population()     salariés en France, euros, 15 000 à 250 000 €, hors étudiants
        │                                renomme les colonnes en français et ajoute les regroupements
        ▼
population : 453 répondants              colonnes salaire, experience, famille, taille_entreprise, mode_travail
        │
        │  obtenir_population()          mise en cache (@st.cache_data)
        ▼
        ├──► Tableau_de_bord.py          resumer_salaires(), resumer_par_groupe(), ajouter_tranche()
        │
        └──► pages/                      choisir_profil() puis filtrer_profil()
                  │
                  │  fonction de l'axe   par exemple mediane_par_famille()
                  ▼
             graphique matplotlib + afficher_population(nombre de répondants après filtrage)
```

Les regroupements (familles de métiers, tailles d'entreprise, modes de travail, tranches d'expérience) sont définis une seule fois, dans `src/donnees.py` et `src/commun.py`, comme décrit dans `CADRAGE.md`.

## Ce qui est mis en cache

`obtenir_population()` est décorée par `@st.cache_data`. Le fichier de 120 Mo est lu et la population calculée une seule fois ; toutes les pages et tous les changements de filtre réutilisent ce résultat. Les calculs des axes portent sur 453 lignes, ils sont assez rapides pour ne pas être mis en cache.

## Ce qui est gardé dans les données de session

| Clé de `st.session_state` | Contenu | Rôle |
| --- | --- | --- |
| `familles_choisies` | liste des familles de métiers choisies (vide = toutes) | garder le filtre métier d'une page à l'autre |
| `experience_choisie` | plage d'années d'expérience, par exemple `(0, 42)` | garder le filtre d'expérience d'une page à l'autre |

`choisir_profil()` affiche les filtres dans la barre latérale avec les valeurs gardées. Quand un filtre change, `garder_familles()` ou `garder_experience()` enregistre le nouveau choix dans `st.session_state`. La DRH peut donc choisir un profil sur une page et le retrouver sur les autres.
