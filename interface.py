import streamlit as st

from src import commun, donnees

COULEUR = "#C2410C"
GRIS = "#BDBDBD"


@st.cache_data
def obtenir_population():
    return donnees.selectionner_population(donnees.charger_reponses())


def euros(valeur):
    return f"{valeur:,.0f} €".replace(",", " ")


def garder_familles():
    st.session_state.familles_choisies = st.session_state.choix_familles


def garder_experience():
    st.session_state.experience_choisie = st.session_state.choix_experience


def choisir_profil(avec_familles=True, avec_experience=True):
    maximum = int(obtenir_population()["experience"].max())
    if "familles_choisies" not in st.session_state:
        st.session_state.familles_choisies = []
    if "experience_choisie" not in st.session_state:
        st.session_state.experience_choisie = (0, maximum)
    familles = []
    experience = (0, maximum)
    with st.sidebar:
        st.subheader("Filtres")
        if avec_familles:
            st.session_state.choix_familles = st.session_state.familles_choisies
            familles = st.multiselect("Familles de métiers", donnees.ORDRE_FAMILLES, key="choix_familles",
                                      on_change=garder_familles, placeholder="Toutes les familles")
        if avec_experience:
            st.session_state.choix_experience = st.session_state.experience_choisie
            experience = st.slider("Années d'expérience", 0, maximum, key="choix_experience",
                                   on_change=garder_experience)
    return familles, experience


def afficher_population(nombre):
    st.caption(commun.texte_population(nombre))


def avertir_trop_peu():
    st.info(f"Aucun groupe n'atteint {commun.SEUIL} répondants pour ce profil : élargissez les filtres.")
