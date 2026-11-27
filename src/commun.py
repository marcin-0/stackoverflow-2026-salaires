import pandas as pd

ANNEE = 2026
SEUIL = 20
LIMITES_TRANCHES = [0, 2, 5, 10, 20, 100]
TRANCHES = ["0 à 2 ans", "3 à 5 ans", "6 à 10 ans", "11 à 20 ans", "21 ans et plus"]


def filtrer_profil(population, familles, experience):
    garder = population["experience"].between(experience[0], experience[1])
    if familles:
        garder = garder & population["famille"].isin(familles)
    return population[garder]


def ajouter_tranche(population):
    tranche = pd.cut(population["experience"], bins=LIMITES_TRANCHES, labels=TRANCHES, include_lowest=True)
    return population.assign(tranche=tranche.astype("string"))


def resumer_salaires(population):
    return {
        "repondants": len(population),
        "mediane": population["salaire"].median(),
        "bas": population["salaire"].quantile(0.25),
        "haut": population["salaire"].quantile(0.75),
    }


def resumer_par_groupe(population, colonne, ordre):
    table = population.groupby(colonne)["salaire"].agg(
        mediane="median",
        bas=lambda salaires: salaires.quantile(0.25),
        haut=lambda salaires: salaires.quantile(0.75),
        repondants="size",
    )
    table = table.reindex(ordre)
    table["repondants"] = table["repondants"].fillna(0).astype(int)
    table["assez"] = table["repondants"] >= SEUIL
    return table.rename_axis(colonne).reset_index()


def euros(valeur):
    return f"{valeur:,.0f} €".replace(",", " ")


def texte_population(nombre):
    return (
        f"Salariés en France, enquête Stack Overflow {ANNEE} · {nombre} répondants · "
        "rémunération annuelle totale déclarée, en euros · répondants volontaires, "
        "ces chiffres ne valent pas pour tous les développeurs"
    )
