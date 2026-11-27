import matplotlib.pyplot as plt
import streamlit as st

import interface
from src import commun, experience

st.set_page_config(page_title="Expérience", layout="wide")
st.title("Comment la rémunération évolue-t-elle avec l'expérience dans un métier ?")

familles, annees = interface.choisir_profil(avec_experience=False)
population = commun.filtrer_profil(interface.obtenir_population(), familles, annees)
table = experience.salaires_par_tranche(population)
affichees = table[table["assez"]]
masquees = table[~table["assez"] & (table["repondants"] > 0)]

if affichees.empty:
    interface.avertir_trop_peu()
    st.stop()

positions = list(range(len(affichees)))
fig, ax = plt.subplots(figsize=(10, 4))
ax.vlines(positions, affichees["bas"], affichees["haut"], color=interface.GRIS, linewidth=18)
ax.plot(positions, affichees["mediane"], "o", color=interface.COULEUR, markersize=10)
for x, (mediane, nombre) in enumerate(zip(affichees["mediane"], affichees["repondants"])):
    ax.text(x + 0.12, mediane, f"{commun.euros(mediane)}\n{nombre} répondants", va="center", fontsize=9)
ax.set_xticks(positions, affichees["tranche"])
ax.set_xlim(-0.5, len(affichees) - 0.2)
ax.set_xlabel("Années d'expérience professionnelle")
ax.set_ylabel("Rémunération annuelle (€)")
ax.set_title("Médiane (point) et moitié centrale des répondants (barre) par tranche d'expérience", loc="left")
ax.spines[["top", "right"]].set_visible(False)
st.pyplot(fig)
interface.afficher_population(int(affichees["repondants"].sum()))

st.write(experience.phrase_progression(affichees))
if not masquees.empty:
    liste = ", ".join(f"{tranche} ({nombre})" for tranche, nombre in zip(masquees["tranche"], masquees["repondants"]))
    st.write(f"Tranches masquées car elles comptent moins de {commun.SEUIL} répondants : {liste}.")
