from src import commun


def salaires_par_tranche(population):
    return commun.resumer_par_groupe(commun.ajouter_tranche(population), "tranche", commun.TRANCHES)


def phrase_progression(table):
    debut = table.iloc[0]
    fin = table.iloc[-1]
    if len(table) == 1:
        return (
            f"Une seule tranche compte assez de répondants ({debut['tranche']}) : la médiane est de "
            f"{commun.euros(debut['mediane'])} et la moitié centrale des répondants va de "
            f"{commun.euros(debut['bas'])} à {commun.euros(debut['haut'])}."
        )
    return (
        f"La rémunération médiane passe de {commun.euros(debut['mediane'])} ({debut['tranche']}) "
        f"à {commun.euros(fin['mediane'])} ({fin['tranche']}). La moitié centrale des répondants "
        f"va de {commun.euros(debut['bas'])} à {commun.euros(debut['haut'])} dans la première tranche, "
        f"et de {commun.euros(fin['bas'])} à {commun.euros(fin['haut'])} dans la dernière."
    )
