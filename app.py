
import streamlit as st
from ui_user import show_users

st.title("Geräteverwaltung")

# Navigation zwischen den Verwaltungsbereichen
page = st.sidebar.radio(
    "Navigation",
    ["Geräteverwaltung", "Nutzerverwaltung"]
)

if page == "Nutzerverwaltung":
    show_users()

else:
    # Aktuell ausgewähltes Gerät
    if "current_device" not in st.session_state:
        st.session_state.current_device = "Kein Gerät ausgewählt"

    # Geräteübersicht
    st.header("Geräteübersicht")

    geraete = [
        {"ID": 1, "Name": "Bohrmaschine", "Status": "Verfügbar"},
        {"ID": 2, "Name": "Akkuschrauber", "Status": "Ausgeliehen"},
        {"ID": 3, "Name": "Multimeter", "Status": "Verfügbar"},
        {"ID": 4, "Name": "Schraubenzieher", "Status": "Verfügbar"}
    ]

    st.table(geraete)
