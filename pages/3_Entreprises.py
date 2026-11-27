import matplotlib.pyplot as plt
import streamlit as st

import interface
from src import commun, entreprises

st.set_page_config(page_title="Entreprises", layout="wide")
st.title("Les petites entreprises paient-elles moins pour un même profil ?")

familles, annees = interface.choisir_profil()
population = commun.filtrer_profil(interface.obtenir_population(), familles, annees)
table = entreprises.salaires_par_taille(population)
affichees = table[table["assez"]]
masquees = table[~table["assez"] & (table["repondants"] > 0)]

if affichees.empty:
    interface.avertir_trop_peu()
    st.stop()

dessin = affichees.iloc[::-1]
fig, ax = plt.subplots(figsize=(10, 0.6 * len(dessin) + 1.5))
ax.barh(dessin["taille_entreprise"], dessin["mediane"], color=interface.COULEUR)
for y, (mediane, nombre) in enumerate(zip(dessin["mediane"], dessin["repondants"])):
    ax.text(mediane + 1000, y, f"{commun.euros(mediane)} ({nombre} répondants)", va="center", fontsize=9)
ax.set_xlim(0, dessin["mediane"].max() * 1.4)
ax.set_xlabel("Rémunération annuelle médiane (€)")
ax.set_title(f"Rémunération médiane par taille d'entreprise, de {annees[0]} à {annees[1]} ans d'expérience", loc="left")
ax.spines[["top", "right"]].set_visible(False)
st.pyplot(fig)
interface.afficher_population(int(affichees["repondants"].sum()))

if len(affichees) > 1:
    haute = affichees.sort_values("mediane").iloc[-1]
    basse = affichees.sort_values("mediane").iloc[0]
    st.write(
        f"Pour ce profil, la médiane la plus haute correspond au groupe « {haute['taille_entreprise']} » "
        f"({commun.euros(haute['mediane'])}), la plus basse au groupe « {basse['taille_entreprise']} » "
        f"({commun.euros(basse['mediane'])})."
    )
if not masquees.empty:
    liste = ", ".join(f"{taille} ({nombre})" for taille, nombre in zip(masquees["taille_entreprise"], masquees["repondants"]))
    st.write(f"Tailles masquées car elles comptent moins de {commun.SEUIL} répondants : {liste}.")
