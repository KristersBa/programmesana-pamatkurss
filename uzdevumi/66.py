
"""
Viktorīna ar rezultātu tabulu.
Autors: Kristers, 2026-12-17
Mērķis: jautājumi no CSV faila, TOP 5 rezultāti JSON failā.
"""

import csv
import json
from pathlib import Path

PROJEKTA_MAPE = Path(__file__).resolve().parent.parent
DATI = PROJEKTA_MAPE / "pd3" / "dati"

def ielasit_jautajumus(cels):
    """Nolasa jautājumus no CSV faila."""
    jautajumi = []

    with open(cels, "r", encoding="utf-8") as fails:
        for rinda in csv.DictReader(fails):
            rinda["pareiza"] = rinda["pareiza"].strip().lower()
            jautajumi.append(rinda)

    return jautajumi


def uzdot_jautajumus(jautajumi):
    """Uzdod jautājumus un saskaita punktus."""
    punkti = 0

    for nr, j in enumerate(jautajumi, 1):
        print(f"\n{nr}. {j['jautajums']}")
        print(f"a) {j['a']}   b) {j['b']}   c) {j['c']}")

        while True:
            atbilde = input("Tava atbilde (a/b/c): ").strip().lower()
            if atbilde in ["a", "b", "c"]:
                break
            print("Ievadi tikai a, b vai c!")

        if atbilde == j["pareiza"]:
            print("Pareizi!")
            punkti += 1
        else:
            print(f"Nepareizi. Pareizā atbilde: {j['pareiza']}")

    return punkti


def ielasit_rezultatus(cels):
    """Nolasa rezultātus no JSON faila."""
    try:
        with open(cels, "r", encoding="utf-8") as fails:
            return json.load(fails)
    except FileNotFoundError:
        return []


def saglabat_rezultatus(cels, rezultati):
    """Saglabā rezultātus JSON failā."""
    with open(cels, "w", encoding="utf-8") as fails:
        json.dump(rezultati, fails, indent=4, ensure_ascii=False)


def pec_punktiem(ieraksts):
    """Atgriež rezultāta punktus kārtošanai."""
    return ieraksts["punkti"]


# Viktorīnas sākums
jautajumi = ielasit_jautajumus(DATI / "jautajumi_66.csv")

print(f"Ielādēti {len(jautajumi)} jautājumi.")

vards = input("Tavs vārds: ").strip()

punkti = uzdot_jautajumus(jautajumi)

print(f"\n{vards}, tev ir {punkti} no {len(jautajumi)} punktiem.")

# Rezultātu saglabāšana
rezultati = ielasit_rezultatus(DATI / "rezultati_66.json")

rezultati.append({"vards": vards, "punkti": punkti})

rezultati.sort(key=pec_punktiem, reverse=True)
rezultati = rezultati[:5]

saglabat_rezultatus(DATI / "rezultati_66.json", rezultati)

print("\nTOP 5:")

for vieta, ieraksts in enumerate(rezultati, 1):
    print(f"{vieta}. {ieraksts['vards']} - {ieraksts['punkti']}")

videjais = sum(r["punkti"] for r in rezultati) / len(rezultati)
print(f"Vidēji: {videjais:.1f}")
