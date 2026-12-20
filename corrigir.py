"""Corrige suas respostas dos exercícios de SQL.

    python corrigir.py          # corrige tudo que estiver em exercicios/respostas/
    python corrigir.py 07       # só o exercício 07

Compara o resultado da sua consulta com o do gabarito: mesmas colunas e mesmas linhas.
A ordem das linhas só importa quando o gabarito tem ORDER BY.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent
DB = os.environ.get("TREINO_DB", str(ROOT / "dbt" / "treino.duckdb"))
GAB, RESP = ROOT / "exercicios" / "gabarito", ROOT / "exercicios" / "respostas"


def connect():
    if not Path(DB).exists():
        sys.exit("Base não encontrada. Rode antes:  cd dbt && dbt seed --profiles-dir . && dbt build --profiles-dir .")
    con = duckdb.connect(DB, read_only=True)
    con.execute("SET search_path = 'main_marts,main_staging,main_raw'")
    return con


def run(con, sql: str):
    cur = con.execute(sql)
    cols = [d[0].lower() for d in cur.description]
    rows = [tuple(round(v, 4) if isinstance(v, float) else v for v in r) for r in cur.fetchall()]
    return cols, rows


def ordered(sql: str) -> bool:
    return bool(re.search(r"order\s+by[^)]*$", sql.strip().lower()))


def check(con, n: str, answer_sql: str) -> tuple[bool, str]:
    ref_sql = (GAB / f"{n}.sql").read_text()
    try:
        cols, rows = run(con, answer_sql)
    except duckdb.Error as e:
        return False, f"a consulta deu erro: {str(e).splitlines()[0]}"
    rcols, rrows = run(con, ref_sql)
    if cols != rcols:
        return False, f"colunas diferentes. Esperado {rcols}, veio {cols}"
    key = lambda r: tuple((x is None, str(x)) for x in r)  # noqa: E731
    same = rows == rrows if ordered(ref_sql) else sorted(rows, key=key) == sorted(rrows, key=key)
    if same:
        return True, f"certo! ({len(rows)} linhas)"
    if ordered(ref_sql) and sorted(rows, key=key) == sorted(rrows, key=key):
        hint = "as linhas estão certas, mas a ordem importa aqui"
    elif len(rows) == len(rrows):
        hint = f"o número de linhas bate ({len(rows)}), mas algum valor está diferente"
    else:
        hint = f"esperado {len(rrows)} linhas, veio {len(rows)}"
    return False, f"resultado diferente: {hint}"


def main(argv):
    con = connect()
    files = sorted(RESP.glob("*.sql"))
    if argv:
        files = [RESP / f"{a.zfill(2)}.sql" for a in argv]
    if not files:
        print("Nenhuma resposta em exercicios/respostas/. Crie, por exemplo, exercicios/respostas/01.sql")
        return 0
    ok = 0
    for f in files:
        if not f.exists():
            print(f"{f.stem}: arquivo não encontrado")
            continue
        good, msg = check(con, f.stem, f.read_text())
        ok += good
        print(f"{'✅' if good else '❌'} {f.stem}: {msg}")
    print(f"\n{ok} de {len(files)} certos.")
    return 0 if ok == len(files) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
