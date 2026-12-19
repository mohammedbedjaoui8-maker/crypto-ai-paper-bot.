
from datetime import datetime

CAPITAL_INITIAL = 50.0
MISE_MAX_PAR_CRYPTO = 10.0
SEUIL_ACHAT = 1.0
SEUIL_VENTE = -1.0
FRAIS = 0.001


def nouveau_portefeuille():
    return {
        "cash": CAPITAL_INITIAL,
        "positions": {},
        "historique": []
    }


def executer_trading(portefeuille, prix, variations):
    for crypto, cours in prix.items():

        variation = variations.get(crypto, 0)

        if cours <= 0:
            continue

        position = portefeuille["positions"].get(crypto)

        # ACHAT VIRTUEL
        if position is None and variation >= SEUIL_ACHAT:

            mise = min(
                MISE_MAX_PAR_CRYPTO,
                portefeuille["cash"]
            )

            if mise > 0:
                quantite = mise * (1 - FRAIS) / cours

                portefeuille["cash"] -= mise

                portefeuille["positions"][crypto] = {
                    "quantite": quantite,
                    "prix_achat": cours
                }

                portefeuille["historique"].append({
                    "date": datetime.now().isoformat(),
                    "crypto": crypto,
                    "action": "ACHAT",
                    "prix": cours,
                    "montant": mise
                })

        # VENTE VIRTUELLE
        elif position is not None and variation <= SEUIL_VENTE:

            quantite = position["quantite"]
            montant = quantite * cours * (1 - FRAIS)

            portefeuille["cash"] += montant

            portefeuille["historique"].append({
                "date": datetime.now().isoformat(),
                "crypto": crypto,
                "action": "VENTE",
                "prix": cours,
                "montant": montant
            })

            del portefeuille["positions"][crypto]

    return portefeuille


def valeur_portefeuille(portefeuille, prix):
    valeur = portefeuille["cash"]

    for crypto, position in portefeuille["positions"].items():
        valeur += position["quantite"] * prix.get(crypto, 0)

    return valeur
