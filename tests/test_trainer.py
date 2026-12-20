"""O gabarito roda, o corretor aceita respostas equivalentes e recusa as erradas, o dbt construiu o esperado."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("corrigir", ROOT / "corrigir.py")
corrigir = importlib.util.module_from_spec(spec)
spec.loader.exec_module(corrigir)
CON = corrigir.connect()
GAB = sorted((ROOT / "exercicios" / "gabarito").glob("*.sql"))


@pytest.mark.parametrize("path", GAB, ids=lambda p: p.stem)
def test_answer_key_is_correct_by_definition(path):
    assert corrigir.check(CON, path.stem, path.read_text())[0]


def test_equivalent_answer_is_accepted():
    alt = """SELECT COUNT(*) AS casos FROM fct_kyc_cases
             WHERE CAST(created_at AS DATE) BETWEEN DATE '2026-11-01' AND DATE '2026-11-30'"""
    assert corrigir.check(CON, "02", alt)[0]


def test_the_between_trap_is_rejected():
    trap = "select count(*) as casos from fct_kyc_cases where created_at between '2026-11-01' and '2026-11-30'"
    good, msg = corrigir.check(CON, "02", trap)
    assert not good and "diferente" in msg


def test_wrong_columns_and_errors_are_explained():
    assert "colunas" in corrigir.check(CON, "10", "select case_id from raw_kyc_cases")[1]
    assert "erro" in corrigir.check(CON, "01", "selec 1")[1]


def test_staging_removes_load_duplicates():
    raw = CON.execute("select count(*), count(distinct case_id) from raw_kyc_cases").fetchone()
    stg = CON.execute("select count(*) from stg_kyc__cases").fetchone()[0]
    assert raw[0] > raw[1] == stg


def test_control_exceptions_exist_to_be_found():
    n = len(corrigir.run(CON, (ROOT / "exercicios/gabarito/07.sql").read_text())[1])
    assert 3 <= n <= 30


def test_median_below_mean_long_tail():
    mean, med = CON.execute("select avg(handling_hours), median(handling_hours) from fct_kyc_cases").fetchone()
    assert med < mean
