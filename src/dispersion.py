def quartiles(population):
    salaires = population["salaire"]
    return {
        "repondants": len(salaires),
        "premier_decile": salaires.quantile(0.1),
        "premier_quartile": salaires.quantile(0.25),
        "mediane": salaires.median(),
        "troisieme_quartile": salaires.quantile(0.75),
        "dernier_decile": salaires.quantile(0.9),
    }
