from src import commun, donnees


def salaires_par_taille(population):
    avec_taille = population.dropna(subset=["taille_entreprise"])
    return commun.resumer_par_groupe(avec_taille, "taille_entreprise", donnees.ORDRE_TAILLES)
