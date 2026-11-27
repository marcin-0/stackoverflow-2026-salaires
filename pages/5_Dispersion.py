import matplotlib.pyplot as plt
import streamlit as st

import interface
from src import commun, dispersion

st.set_page_config(page_title="Dispersion", layout="wide")
st.title("Entre quels montants se situent la plupart des salariés d'un profil ?")

familles, annees = interface.choisir_profil()
population = commun.filtrer_profil(interface.obtenir_population(), familles, annees)
resultat = dispersion.quartiles(population)

if resultat["repondants"] < commun.SEUIL:
    st.info(f"Moins de {commun.SEUIL} répondants pour ce profil ({resultat['repondants']}) : élargissez les filtres.")
    st.stop()

colonne1, colonne2, colonne3 = st.columns(3)
colonne1.metric("1er quartile (25 %)", commun.euros(resultat["premier_quartile"]))
colonne2.metric("Médiane (50 %)", commun.euros(resultat["mediane"]))
colonne3.metric("3e quartile (75 %)", commun.euros(resultat["troisieme_quartile"]))

fig, ax = plt.subplots(figsize=(10, 4))
ax.hist(population["salaire"], bins=range(10000, 260000, 10000), color=interface.GRIS)
ax.axvline(resultat["premier_quartile"], color=interface.COULEUR, linestyle="--")
ax.axvline(resultat["mediane"], color=interface.COULEUR)
ax.axvline(resultat["troisieme_quartile"], color=interface.COULEUR, linestyle="--")
ax.set_xlabel("Rémunération annuelle (€), par tranches de 10 000 €")
ax.set_ylabel("Répondants")
ax.set_title("Répartition des rémunérations : médiane (trait plein) et quartiles (pointillés)", loc="left")
ax.spines[["top", "right"]].set_visible(False)
st.pyplot(fig)
interface.afficher_population(resultat["repondants"])

st.write(
    f"La moitié centrale des répondants de ce profil déclare entre {commun.euros(resultat['premier_quartile'])} "
    f"et {commun.euros(resultat['troisieme_quartile'])}. 10 % déclarent moins de {commun.euros(resultat['premier_decile'])} "
    f"et 10 % plus de {commun.euros(resultat['dernier_decile'])}."
)
