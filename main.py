main.py 
import time
import random
from datetime import datetime

# ROBOT CRYPTO - MODE SIMULATION
CAPITAL_INITIAL = 50.0
capital = CAPITAL_INITIAL
analyse_interval = 300

cryptos = ["BTC", "ETH", "SOL"]

print("ROBOT CRYPTO DEMARRE")
print("Capital virtuel :", capital, "€")

while True:
    print("\n--- ANALYSE ---")

    for crypto in cryptos:
        variation = random.uniform(-2, 2)
        print(datetime.now(), crypto, variation, "%")

        if variation > 1:
            print("Signal : ACHAT SIMULE")
        elif variation < -1:
            print("Signal : VENTE SIMULE")
        else:
            print("Signal : ATTENDRE")

    print("Capital virtuel :", round(capital, 2), "€")
    print("Prochaine analyse dans 5 minutes")

    time.sleep(analyse_interval)
