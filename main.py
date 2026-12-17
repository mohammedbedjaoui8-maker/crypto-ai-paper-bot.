
import random
from datetime import datetime

# ROBOT CRYPTO - MODE SIMULATION
CAPITAL_INITIAL = 50.0
capital = CAPITAL_INITIAL

cryptos = ["BTC", "ETH", "SOL"]

print("ROBOT CRYPTO DEMARRE")
print("Capital virtuel :", capital, "€")
print("Date :", datetime.now())

for crypto in cryptos:
    variation = random.uniform(-2, 2)

    print("\n--- ANALYSE ---")
    print(crypto, round(variation, 2), "%")

    if variation > 1:
        print("Signal : ACHAT SIMULE")
    elif variation < -1:
        print("Signal : VENTE SIMULE")
    else:
        print("Signal : ATTENDRE")

print("\nCapital virtuel :", capital, "€")
print("Analyse terminee.")
