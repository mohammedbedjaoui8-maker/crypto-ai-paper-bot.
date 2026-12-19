
import streamlit as st
import requests
from datetime import datetime
from trading_engine import nouveau_portefeuille, executer_trading, valeur_portefeuille
st.set_page_config(
    page_title="Crypto AI Bot",
    page_icon="₿",
    layout="centered"
)

@st.fragment(run_every="5m")
def tableau_de_bord():

    st.title("🤖 CRYPTO AI BOT")
    st.caption("Tableau de bord - Mode simulation")

    cryptos = {
        "BTC": "bitcoin",
        "ETH": "ethereum",
        "SOL": "solana"
    }

    st.info("Analyse automatique toutes les 5 minutes")

    try:
        url = "https://api.coingecko.com/api/v3/simple/price"
        params = {
            "ids": ",".join(cryptos.values()),
            "vs_currencies": "eur",
            "include_24hr_change": "true"
        }

        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        prices = {}
        changes = {}

        for symbol, coin in cryptos.items():
            prices[symbol] = data[coin]["eur"]
            changes[symbol] = data[coin].get(
                "eur_24h_change", 0
            )

        if "base_prices" not in st.session_state:
            st.session_state.base_prices = prices.copy()

        if "capital_initial" not in st.session_state:
            st.session_state.capital_initial = 50.0

        capital_initial = st.session_state.capital_initial
        investissement = capital_initial / 3

        capital_actuel = 0

        st.subheader("💰 Capital virtuel")

        for symbol in cryptos:
            base = st.session_state.base_prices[symbol]
            capital_actuel += investissement * (
                prices[symbol] / base
            )

        gains = capital_actuel - capital_initial

        st.metric(
            "Capital actuel",
            f"{capital_actuel:.2f} €",
            f"{gains:+.2f} €"
        )

        st.metric(
            "Gains / pertes",
            f"{gains:+.2f} €",
            f"{(gains / capital_initial) * 100:+.2f}%"
        )

        st.subheader("📊 Analyse du marché")

        for symbol in cryptos:
            variation = changes[symbol]

            if variation > 1:
                signal = "ACHAT SIMULÉ"
            elif variation < -1:
                signal = "VENTE SIMULÉE"
            else:
                signal = "ATTENDRE"

            st.write(f"### {symbol}")
            st.write(f"Cours : {prices[symbol]:,.2f} €")
            st.write(f"Variation 24h : {variation:+.2f}%")
            st.info(signal)

        maintenant = datetime.now().strftime("%H:%M:%S")

        st.write(f"🕒 Dernière analyse : {maintenant}")
        st.success("Analyse du marché terminée !")

        st.caption(
            "Simulation théorique : portefeuille réparti "
            "à parts égales entre BTC, ETH et SOL."
        )
        st.caption(
            "Aucun ordre réel. Les gains sont indicatifs."
        )

    except Exception as erreur:
        st.error(f"Erreur de récupération des cours : {erreur}")
        st.warning("Réessaie dans quelques instants.")

tableau_de_bord()
