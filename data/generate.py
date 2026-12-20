"""Gera uma base fictícia de casos de KYC para treinar SQL, dbt e BI.

Tudo é inventado: nomes, países, casos e analistas. A base tem defeitos de propósito
(linhas duplicadas, textos com maiúsculas misturadas, datas como texto, valores vazios),
porque limpar isso é o trabalho da camada staging do dbt.

    python data/generate.py        # grava os CSVs em dbt/seeds/
"""
from __future__ import annotations

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "dbt" / "seeds"
SEED = 7
N_CASES = 2000
START = datetime(2026, 1, 1)
COUNTRIES = ["GB", "DE", "FR", "ES", "IT", "NL", "PT", "IE", "SG", "JP", "HK", "IN", "AE", "BR"]
QUEUES = ["Onboarding", "Periodic Review", "Offboarding Review", "Escalations"]
FIRST = ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Felipe", "Gabi", "Hugo", "Iara", "João", "Lia", "Marcos"]
LAST = ["Silva", "Souza", "Lima", "Costa", "Rocha", "Alves"]


def main(seed: int = SEED) -> dict:
    rnd = random.Random(seed)
    OUT.mkdir(parents=True, exist_ok=True)

    analysts = []
    for i in range(1, 13):
        analysts.append({"analyst_id": f"A{i:02d}", "analyst_name": f"{FIRST[i - 1]} {rnd.choice(LAST)}",
                         "team": "Europe" if i <= 7 else "Asia", "hired_on": f"202{rnd.randint(2, 6)}-0{rnd.randint(1, 9)}-15"})

    cases, events = [], []
    eid = 0
    for n in range(1, N_CASES + 1):
        cid = f"KYC-{n:05d}"
        created = START + timedelta(minutes=rnd.randint(0, 340 * 24 * 60))
        risk = rnd.choices(["LOW", "MEDIUM", "HIGH"], [0.55, 0.32, 0.13])[0]
        country = rnd.choice(COUNTRIES)
        analyst = rnd.choice(analysts)
        hours = rnd.lognormvariate(2.2 if risk != "HIGH" else 3.0, 0.9)  # cauda longa: média > mediana
        closed = created + timedelta(hours=hours)
        is_open = closed > datetime(2026, 12, 10) or rnd.random() < 0.04
        decision = None if is_open else rnd.choices(["APPROVE", "OFFBOARD", "RFI"], [0.7, 0.18, 0.12])[0]
        row = {
            "case_id": cid,
            "customer_country": country,
            "risk_level": rnd.choice([risk, risk.lower(), risk.title()]) if rnd.random() < 0.15 else risk,
            "queue": rnd.choice(QUEUES),
            "created_at": created.strftime("%Y-%m-%d %H:%M:%S"),
            "closed_at": "" if is_open else closed.strftime("%Y-%m-%d %H:%M:%S"),
            "decision": decision or "",
            "analyst_id": analyst["analyst_id"],
            "_loaded_at": (created + timedelta(minutes=5)).strftime("%Y-%m-%d %H:%M:%S"),
        }
        cases.append(row)
        if rnd.random() < 0.03:  # duplicata da carga, com _loaded_at mais novo
            dup = dict(row)
            dup["_loaded_at"] = (created + timedelta(hours=1)).strftime("%Y-%m-%d %H:%M:%S")
            cases.append(dup)

        def ev(kind, when):
            nonlocal eid
            eid += 1
            events.append({"event_id": f"E{eid:06d}", "case_id": cid, "event_type": kind,
                           "event_at": when.strftime("%Y-%m-%d %H:%M:%S"), "actor": analyst["analyst_id"]})

        ev("CREATED", created)
        ev("ASSIGNED", created + timedelta(minutes=rnd.randint(5, 240)))
        # Controle: caso HIGH deveria ter EDD_REVIEW. Cerca de 6% não tem (as exceções do exercício 7).
        if risk == "HIGH" and rnd.random() > 0.06:
            ev("EDD_REVIEW", created + timedelta(hours=hours * 0.6))
        elif risk != "HIGH" and rnd.random() < 0.05:
            ev("EDD_REVIEW", created + timedelta(hours=hours * 0.6))
        if decision == "RFI" or rnd.random() < 0.1:
            ev("RFI_SENT", created + timedelta(hours=hours * 0.4))
        if not is_open:
            ev("DECISION", closed)

    rnd.shuffle(cases)
    _write("raw_kyc_cases.csv", cases)
    _write("raw_kyc_events.csv", events)
    _write("raw_analysts.csv", analysts)
    return {"cases": len(cases), "events": len(events), "analysts": len(analysts)}


def _write(name, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    print(main())
