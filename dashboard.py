
import streamlit as st
import random
from datetime import datetime

st.set_page_config(
    page_title="Crypto AI Bot",
    page_icon="₿",
    layout="centered"
)

st.title("🤖 CRYPTO AI BOT")
st.caption("Tableau de bord - Mode simulation")

if "capital" not in st.session_state:
    st.session_state.capital = 50.0

if "historique" not in st.session_state:
    st.session_state.historique = []

st.metric("💰 Capital virtuel", f"{st.session_state.capital:.2f} €")

st.subheader("📊 Analyse du marché")

for crypto in ["BTC", "ETH", "SOL"]:
    variation = random.uniform(-2, 2)

    if variation > 1:
        signal = "ACHAT SIMULÉ"
    elif variation < -1:
        signal = "VENTE SIMULÉE"
    else:
        signal = "ATTENDRE"

    st.write(f"**{crypto}** : {variation:.2f}%")
    st.info(signal)

st.write("Dernière analyse :", datetime.now().strftime("%H:%M:%S"))

if st.button("🔄 Lancer une analyse"):
    st.session_state.historique.append(datetime.now().strftime("%H:%M:%S"))
    st.success("Analyse simulée terminée !")

st.subheader("📜 Historique")
for heure in reversed(st.session_state.historique):
    st.write("Analyse effectuée à", heure)

st.caption("Simulation uniquement : aucun ordre réel.")
