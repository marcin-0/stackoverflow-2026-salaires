import matplotlib.pyplot as plt
import streamlit as st

import interface
from src import commun, metiers

st.set_page_config(page_title="Métiers", layout="wide")
st.title("Quels métiers sont les mieux rémunérés, à expérience comparable ?")

familles, annees = interface.choisir_profil()
population = commun.filtrer_profil(interface.obtenir_population(), familles, annees)
table = metiers.mediane_par_famille(population)
affichees = table[table["assez"]].sort_values("mediane")
masquees = table[~table["assez"] & (table["repondants"] > 0)]

if affichees.empty:
    interface.avertir_trop_peu()
    st.stop()

fig, ax = plt.subplots(figsize=(10, 0.6 * len(affichees) + 1.5))
ax.barh(affichees["famille"], affichees["mediane"], color=interface.COULEUR)
for y, (mediane, nombre) in enumerate(zip(affichees["mediane"], affichees["repondants"])):
    ax.text(mediane + 1000, y, f"{commun.euros(mediane)} ({nombre} répondants)", va="center", fontsize=9)
ax.set_xlim(0, affichees["mediane"].max() * 1.4)
ax.set_xlabel("Rémunération annuelle médiane (€)")
ax.set_title(f"Rémunération médiane par famille de métiers, de {annees[0]} à {annees[1]} ans d'expérience", loc="left")
ax.spines[["top", "right"]].set_visible(False)
st.pyplot(fig)
interface.afficher_population(int(affichees["repondants"].sum()))

if len(affichees) > 1:
    haute = affichees.iloc[-1]
    basse = affichees.iloc[0]
    st.write(
        f"Pour ce profil, la médiane la plus haute est celle de la famille « {haute['famille']} » "
        f"({commun.euros(haute['mediane'])}), la plus basse celle de « {basse['famille']} » "
        f"({commun.euros(basse['mediane'])})."
    )
if not masquees.empty:
    liste = ", ".join(f"{famille} ({nombre})" for famille, nombre in zip(masquees["famille"], masquees["repondants"]))
    st.write(f"Familles masquées car elles comptent moins de {commun.SEUIL} répondants : {liste}.")
