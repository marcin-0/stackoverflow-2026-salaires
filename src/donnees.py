from pathlib import Path
from urllib.request import urlretrieve

import pandas as pd

ADRESSE = "https://media.githubusercontent.com/media/StackExchange/Survey/main/packages/archive/2026/"
FICHIERS = ["survey_results_public.csv", "survey_results_schema.csv"]
DOSSIER_DONNEES = Path(__file__).parent.parent / "data"
FICHIER_REPONSES = DOSSIER_DONNEES / "survey_results_public.csv"

COLONNES_UTILES = ["Country", "Employment", "Currency", "Compensation", "Role", "WorkExp", "OrgSize", "WorkSetting"]
SALAIRE_MIN = 15000
SALAIRE_MAX = 250000

FAMILLES = {
    "Developer, full-stack": "Développement full-stack",
    "Developer, back-end": "Développement back-end",
    "Developer, front-end": "Autre développement",
    "Developer, mobile": "Autre développement",
    "Developer, desktop or enterprise applications": "Autre développement",
    "Developer, embedded applications or devices": "Autre développement",
    "Developer, game or graphics": "Autre développement",
    "Developer, QA or test": "Autre développement",
    "Software engineer": "Autre développement",
    "Architect, software or solutions": "Architecture",
    "Data engineer": "Data et IA",
    "Data scientist": "Data et IA",
    "AI/ML engineer": "Data et IA",
    "Applied scientist": "Data et IA",
    "Data or business analyst": "Data et IA",
    "DevOps engineer or professional": "Infrastructure, DevOps et sécurité",
    "System administrator": "Infrastructure, DevOps et sécurité",
    "Cloud infrastructure engineer": "Infrastructure, DevOps et sécurité",
    "Site reliability engineer": "Infrastructure, DevOps et sécurité",
    "Cybersecurity or InfoSec professional": "Infrastructure, DevOps et sécurité",
    "Engineering manager": "Management",
    "Senior executive (C-suite, VP, etc.)": "Management",
    "Project manager": "Management",
    "Product manager": "Management",
    "Founder or entrepreneur": "Management",
    "Academic researcher": "Recherche et enseignement",
    "Educator or instructor": "Recherche et enseignement",
}
AUTRES_METIERS = "Autres métiers"
ORDRE_FAMILLES = [
    "Développement full-stack",
    "Autre développement",
    "Développement back-end",
    "Architecture",
    "Data et IA",
    "Infrastructure, DevOps et sécurité",
    "Management",
    "Recherche et enseignement",
    AUTRES_METIERS,
]

TAILLES = {
    "Less than 20 employees": "Moins de 20 salariés",
    "20 to 99 employees": "20 à 99 salariés",
    "100 to 499 employees": "100 à 499 salariés",
    "500 to 999 employees": "500 à 4 999 salariés",
    "1,000 to 4,999 employees": "500 à 4 999 salariés",
    "5,000 to 9,999 employees": "5 000 salariés et plus",
    "10,000 or more employees": "5 000 salariés et plus",
}
ORDRE_TAILLES = ["Moins de 20 salariés", "20 à 99 salariés", "100 à 499 salariés", "500 à 4 999 salariés", "5 000 salariés et plus"]

MODES = {
    "In-person": "Sur site",
    "Hybrid (some remote, leans heavy to in-person)": "Hybride, surtout sur site",
    "Hybrid (some in-person, leans heavy to flexibility)": "Hybride, surtout à distance",
    "Remote": "Entièrement à distance",
    "Your choice (very flexible, you can come in when you want or just as needed)": "Au choix du salarié",
}
ORDRE_MODES = ["Sur site", "Hybride, surtout sur site", "Hybride, surtout à distance", "Entièrement à distance", "Au choix du salarié"]


def telecharger_donnees():
    DOSSIER_DONNEES.mkdir(exist_ok=True)
    for nom in FICHIERS:
        cible = DOSSIER_DONNEES / nom
        if cible.exists():
            print(f"Déjà présent : {cible}")
        else:
            print(f"Téléchargement de {ADRESSE + nom} ...")
            urlretrieve(ADRESSE + nom, cible)
            print(f"Enregistré : {cible} ({cible.stat().st_size / 1e6:.1f} Mo)")


def charger_reponses():
    if not FICHIER_REPONSES.exists():
        telecharger_donnees()
    return pd.read_csv(FICHIER_REPONSES, usecols=COLONNES_UTILES)


def selectionner_population(reponses):
    garder = (
        (reponses["Country"] == "France")
        & (reponses["Employment"] == "Employed")
        & reponses["Currency"].str.startswith("EUR", na=False)
        & reponses["Compensation"].between(SALAIRE_MIN, SALAIRE_MAX)
        & (reponses["Role"] != "Student")
    )
    population = reponses[garder]
    return pd.DataFrame({
        "salaire": population["Compensation"],
        "experience": population["WorkExp"],
        "famille": population["Role"].map(FAMILLES).fillna(AUTRES_METIERS),
        "taille_entreprise": population["OrgSize"].map(TAILLES),
        "mode_travail": population["WorkSetting"].map(MODES),
    }).reset_index(drop=True)
