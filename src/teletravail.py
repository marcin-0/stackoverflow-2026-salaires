from src import commun, donnees


def salaires_par_mode(population):
    avec_mode = population.dropna(subset=["mode_travail"])
    return commun.resumer_par_groupe(avec_mode, "mode_travail", donnees.ORDRE_MODES)


def phrase_ecart(table):
    affichees = table[table["assez"]].sort_values("mediane")
    if len(affichees) < 2:
        return f"Un seul mode de travail compte au moins {commun.SEUIL} répondants pour ce profil : il n'y a pas d'écart à décrire."
    basse = affichees.iloc[0]
    haute = affichees.iloc[-1]
    return (
        f"Pour ce profil, la médiane déclarée va de {commun.euros(basse['mediane'])} ({basse['mode_travail']}) "
        f"à {commun.euros(haute['mediane'])} ({haute['mode_travail']}), soit un écart de "
        f"{commun.euros(haute['mediane'] - basse['mediane'])}. C'est un écart observé entre groupes de répondants : "
        "il ne montre pas que le mode de travail en est la cause, car ces groupes diffèrent aussi par l'expérience, "
        "le métier et d'autres points que l'enquête ne mesure pas."
    )
