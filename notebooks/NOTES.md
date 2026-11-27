# Ce que nous avons appris pendant la prise en main

Notes partagées par le groupe à la fin de la phase d'exploration commune (notebooks 01 à 03).

## Les données

- Source : archive officielle de Stack Overflow, `StackExchange/Survey`, dossier `packages/archive/2026`.
  - `survey_results_public.csv` : les réponses, 30 903 lignes et 212 colonnes (environ 120 Mo, stocké avec Git LFS : on télécharge depuis `media.githubusercontent.com`, jamais le lien « raw »).
  - `survey_results_schema.csv` : le texte de chaque question et le nombre de réponses non vides.
- Restitution officielle : [survey.stackoverflow.co/2026](https://survey.stackoverflow.co/2026) et sa page [méthodologie](https://survey.stackoverflow.co/2026/methodology).

## Comment l'enquête a été menée (page méthodologie)

- Questionnaire en ligne, rempli du **23 juin au 5 août 2026**.
- Diffusé sur stackoverflow.com, le blog Stack Overflow et la liste de diffusion : les répondants sont des **volontaires** de la communauté Stack Overflow, pas un échantillon représentatif des développeurs.
- 39 266 réponses enregistrées, dont 30 903 jugées valides (consentement, situation professionnelle renseignée, filtrage des robots).
- Pour ses propres statistiques de rémunération, Stack Overflow exclut les personnes sans emploi, les étudiants, les retraités et les valeurs très basses ou très hautes.

## Les questions utilisées

| Colonne | Question (traduite) | Utilisation |
| --- | --- | --- |
| `Country` | Où habitez-vous ? | Filtre France |
| `Employment` | Quelle est votre situation professionnelle actuelle ? | Garder les salariés |
| `Currency` | Quelle devise utilisez-vous au quotidien ? | Garder l'euro |
| `Compensation` | Quelle est votre rémunération annuelle totale (salaire, primes et avantages, avant impôts) ? | La variable étudiée |
| `Role` | Quel rôle décrit le mieux votre poste actuel ? | Axe métiers |
| `WorkExp` | Depuis combien d'années travaillez-vous professionnellement ? | Axe expérience |
| `OrgSize` | Combien de personnes votre employeur emploie-t-il ? | Axe entreprises |
| `WorkSetting` | Quelle est votre situation de travail actuelle ? | Axe télétravail |

## La population retenue

Salariés en France ayant déclaré une rémunération annuelle en euros comprise entre 15 000 et 250 000 €, hors étudiants : **453 répondants**.

| Étape | Répondants |
| --- | --- |
| Répondants en France | 794 |
| Salariés | 565 |
| Rémunération déclarée en euros | 467 |
| Entre 15 000 et 250 000 €, hors étudiants | 453 |

Rémunération médiane : 54 000 € ; moitié centrale entre 42 000 et 73 000 €.

## Premiers constats par axe

- **Métiers** : 32 intitulés, presque tous sous 20 répondants. Il faut regrouper en familles.
- **Expérience** : la médiane passe de 32 500 € (0 à 2 ans) à 75 000 € (21 ans et plus). C'est le constat le plus net.
- **Entreprises** : médianes proches autour de 55 000 €, plus basses sous 20 salariés (45 000 €).
- **Télétravail** : 68 000 € à distance contre 43 000 € en présentiel, mais les répondants à distance ont plus d'expérience. À comparer à expérience égale.
- **Dispersion** : de 36 000 € (10e centile) à 99 400 € (90e centile).

## Règles communes pour l'application

1. La même population partout, définie dans une seule fonction.
2. Une médiane n'est affichée que si elle repose sur **au moins 20 répondants** (seuil abaissé de 30 à 20 au cadrage, voir `CADRAGE.md`).
3. Chaque figure indique sa population : salariés en France, enquête Stack Overflow 2026, nombre de répondants après filtrage.
4. On parle toujours « des répondants », jamais « des développeurs français ».
5. On présente des écarts observés, jamais des causes.
