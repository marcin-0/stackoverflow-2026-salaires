import matplotlib.pyplot as plt
import streamlit as st

import interface
from src import commun, teletravail

st.set_page_config(page_title="Télétravail", layout="wide")
st.title("La rémunération déclarée change-t-elle selon le mode de travail ?")

familles, annees = interface.choisir_profil()
population = commun.filtrer_profil(interface.obtenir_population(), familles, annees)
table = teletravail.salaires_par_mode(population)
affichees = table[table["assez"]]
masquees = table[~table["assez"] & (table["repondants"] > 0)]

if affichees.empty:
    interface.avertir_trop_peu()
    st.stop()

dessin = affichees.iloc[::-1]
fig, ax = plt.subplots(figsize=(10, 0.6 * len(dessin) + 1.5))
ax.barh(dessin["mode_travail"], dessin["mediane"], color=interface.COULEUR)
for y, (mediane, nombre) in enumerate(zip(dessin["mediane"], dessin["repondants"])):
    ax.text(mediane + 1000, y, f"{commun.euros(mediane)} ({nombre} répondants)", va="center", fontsize=9)
ax.set_xlim(0, dessin["mediane"].max() * 1.4)
ax.set_xlabel("Rémunération annuelle médiane (€)")
ax.set_title(f"Rémunération médiane par mode de travail, de {annees[0]} à {annees[1]} ans d'expérience", loc="left")
ax.spines[["top", "right"]].set_visible(False)
st.pyplot(fig)
interface.afficher_population(int(affichees["repondants"].sum()))

st.write(teletravail.phrase_ecart(table))
if not masquees.empty:
    liste = ", ".join(f"{mode} ({nombre})" for mode, nombre in zip(masquees["mode_travail"], masquees["repondants"]))
    st.write(f"Modes masqués car ils comptent moins de {commun.SEUIL} répondants : {liste}.")
