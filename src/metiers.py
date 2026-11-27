from src import commun, donnees


def mediane_par_famille(population):
    table = commun.resumer_par_groupe(population, "famille", donnees.ORDRE_FAMILLES)
    return table.sort_values("mediane", ascending=False)
