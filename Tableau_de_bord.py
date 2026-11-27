import matplotlib.pyplot as plt
import streamlit as st

import interface
from src import commun

st.set_page_config(page_title="Salaires des développeurs en France", layout="wide")

population = interface.obtenir_population()
resume = commun.resumer_salaires(population)
par_tranche = commun.resumer_par_groupe(commun.ajouter_tranche(population), "tranche", commun.TRANCHES)
par_tranche = par_tranche[par_tranche["assez"]]
debut = par_tranche["mediane"].iloc[0]
fin = par_tranche["mediane"].iloc[-1]

st.title(f"Avec l'expérience, la rémunération médiane passe de {interface.euros(debut)} à {interface.euros(fin)}")
st.write(
    "Pour la DRH d'une ESN qui révise sa grille salariale : parmi les développeurs salariés en France "
    "qui ont répondu à l'enquête Stack Overflow 2026, l'expérience est le repère le plus net. "
    "Le métier, la taille de l'entreprise, le mode de travail et les écarts entre salariés se lisent dans les cinq axes du menu."
)

colonne1, colonne2, colonne3 = st.columns(3)
colonne1.metric("Répondants", resume["repondants"])
colonne2.metric("Rémunération médiane", interface.euros(resume["mediane"]))
colonne3.metric("Moitié centrale des répondants", f"{interface.euros(resume['bas'])} à {interface.euros(resume['haut'])}")

fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(par_tranche["tranche"], par_tranche["mediane"], color=interface.COULEUR)
for x, (mediane, nombre) in enumerate(zip(par_tranche["mediane"], par_tranche["repondants"])):
    ax.text(x, mediane + 1500, f"{interface.euros(mediane)}\n{nombre} répondants", ha="center", fontsize=9)
ax.set_ylim(0, fin * 1.3)
ax.set_xlabel("Années d'expérience professionnelle")
ax.set_ylabel("Rémunération médiane (€)")
ax.set_title("Rémunération annuelle médiane par tranche d'expérience", loc="left")
ax.spines[["top", "right"]].set_visible(False)
st.pyplot(fig)
interface.afficher_population(int(par_tranche["repondants"].sum()))
