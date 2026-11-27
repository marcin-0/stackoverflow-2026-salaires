# Cadrage

## Le commanditaire

**La DRH d'une ESN qui révise sa grille salariale.** L'entreprise emploie des développeurs de tous profils et veut des repères extérieurs avant de fixer ses fourchettes de rémunération.

Sa question : **quels repères les rémunérations déclarées par les développeurs salariés en France donnent-elles pour construire une grille salariale ?**

## La population

Salariés en France ayant déclaré une rémunération annuelle en euros comprise entre 15 000 et 250 000 €, hors étudiants, enquête Stack Overflow 2026 : **453 répondants** (voir `notebooks/02_population_france.ipynb`).

La rémunération étudiée est la rémunération annuelle totale déclarée (salaire, primes et avantages, avant impôts). Les répondants sont des volontaires : les chiffres décrivent les répondants, pas tous les développeurs en France.

## Le message du tableau de bord principal

> **Avec l'expérience, la rémunération médiane passe de 32 500 € à 75 000 €.**

Parmi les répondants, la rémunération médiane est de 32 500 € entre 0 et 2 ans d'expérience, et de 75 000 € à partir de 21 ans. C'est l'écart le plus net de l'enquête : l'expérience est le premier repère d'une grille salariale. Les autres critères (métier, taille de l'entreprise, mode de travail) se lisent dans les axes.

Le tableau de bord principal montre :

- le message en titre ;
- trois indicateurs : le nombre de répondants, la rémunération médiane, la fourchette où se situe la moitié centrale des répondants ;
- un graphique : la rémunération médiane par tranche d'expérience, avec l'effectif de chaque tranche ;
- la population de la figure et le rappel que les répondants sont des volontaires.

## Les cinq axes

| Axe | Responsable | Branche | Question de la DRH | Filtres | Vue |
| --- | --- | --- | --- | --- | --- |
| Métiers | Marcin 1 | `axe-metiers` | Quels métiers sont les mieux rémunérés, à expérience comparable ? | Années d'expérience, familles de métiers | Barres horizontales : rémunération médiane par famille de métiers |
| Expérience | Marcin 2 | `axe-experience` | Comment la rémunération évolue-t-elle avec l'expérience dans un métier ? | Famille de métiers | Médiane et moitié centrale des rémunérations par tranche d'expérience |
| Entreprises | Marcin 3 | `axe-entreprises` | Les petites entreprises paient-elles moins pour un même profil ? | Famille de métiers, années d'expérience | Barres : rémunération médiane par taille d'entreprise, avec l'effectif de chaque groupe |
| Télétravail | Marcin 4 | `axe-teletravail` | La rémunération déclarée change-t-elle selon le mode de travail ? | Famille de métiers, années d'expérience | Barres : rémunération médiane par mode de travail, et une phrase qui décrit l'écart observé sans lui donner de cause |
| Dispersion | Marcin 5 | `axe-dispersion` | Entre quels montants se situent la plupart des salariés d'un profil ? | Famille de métiers, années d'expérience | Histogramme des rémunérations et quartiles (25 %, médiane, 75 %) |

## Les regroupements

Les réponses sont trop éclatées pour être affichées telles quelles. On les regroupe une seule fois, dans le socle commun.

**Familles de métiers** (colonne `Role`)

| Famille | Intitulés regroupés | Répondants |
| --- | --- | --- |
| Développement full-stack | Developer, full-stack | 154 |
| Autre développement | front-end, mobile, applications desktop ou d'entreprise, embarqué, jeux, tests, software engineer | 67 |
| Développement back-end | Developer, back-end | 60 |
| Architecture | Architect, software or solutions | 41 |
| Data et IA | data engineer, data scientist, AI/ML engineer, applied scientist, data or business analyst | 33 |
| Infrastructure, DevOps et sécurité | DevOps, administrateur système, cloud, SRE, cybersécurité | 33 |
| Management | engineering manager, direction, chef de projet, product manager, fondateur | 29 |
| Recherche et enseignement | academic researcher, educator | 24 |
| Autres métiers | tous les autres intitulés | 12 |

**Tailles d'entreprise** (colonne `OrgSize`) : moins de 20 salariés, 20 à 99, 100 à 499, 500 à 4 999, 5 000 et plus. Les réponses « je ne sais pas » et « freelance » sont écartées (4 répondants).

**Modes de travail** (colonne `WorkSetting`) : sur site, hybride surtout sur site, hybride surtout à distance, entièrement à distance, au choix du salarié.

**Tranches d'expérience** (colonne `WorkExp`) : 0 à 2 ans, 3 à 5 ans, 6 à 10 ans, 11 à 20 ans, 21 ans et plus.

## Les règles communes

1. La même population partout, définie dans une seule fonction.
2. Une médiane n'est affichée que si elle repose sur **au moins 20 répondants**. Avec 453 répondants, un seuil de 30 viderait la plupart des graphiques dès qu'on combine deux filtres.
3. Chaque figure indique sa population : qui, quelle année, combien de répondants après filtrage.
4. Si aucun groupe n'atteint le seuil, la page l'écrit au lieu d'afficher un graphique vide.
5. On parle des répondants, jamais de « tous les développeurs », et on décrit des écarts sans leur donner de cause.

## Quand une page est terminée

Une page est terminée quand un camarade peut changer un filtre, lire le graphique et répondre seul à ces questions : qui est représenté, en quelle année, dans quelle unité, sur combien de réponses ?

## Maquette

**Tableau de bord principal** (`app.py`)

```
+---------------------+--------------------------------------------------------------+
| Menu Streamlit      | Avec l'expérience, la rémunération médiane passe             |
|                     | de 32 500 € à 75 000 €                                       |
|  Tableau de bord    |                                                              |
|  Métiers            | [ Répondants : 453 ] [ Médiane : 54 000 € ] [ Moitié         |
|  Expérience         |                                    centrale : 42 000 à 73 000 € ] |
|  Entreprises        |                                                              |
|  Télétravail        |  Rémunération médiane par tranche d'expérience               |
|  Dispersion         |  |   ██  ██  ██  ██  ██                                       |
|                     |  |   0-2 3-5 6-10 11-20 21+                                  |
|                     |  Salariés en France · enquête Stack Overflow 2026 · n = ...  |
|                     |                                                              |
|                     |  Les répondants sont des volontaires ...                     |
+---------------------+--------------------------------------------------------------+
```

**Page d'un axe** (`pages/`), même organisation pour les cinq axes

```
+---------------------+--------------------------------------------------------------+
| Menu Streamlit      | Titre de l'axe : la question de la DRH                       |
|                     |                                                              |
| Filtres             |  Graphique de l'axe                                          |
|  Famille de métiers |                                                              |
|  [ ......... v ]    |                                                              |
|  Années d'expérience|  Salariés en France · enquête Stack Overflow 2026 · n = ...  |
|  [ 0 ======== 42 ]  |                                                              |
|                     |  Phrase de lecture du graphique                              |
+---------------------+--------------------------------------------------------------+
```

Les filtres choisis sont gardés quand on passe d'une page à l'autre.
