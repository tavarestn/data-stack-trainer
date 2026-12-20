"""O quiz tem perguntas bem formadas: 7 campos, tema conhecido, 4 opções diferentes."""
import json
import re
from pathlib import Path

JS = (Path(__file__).resolve().parents[1] / "docs" / "questions.js").read_text(encoding="utf-8")


def _load(name):
    m = re.search(rf"window\.{name}\s*=\s*(\[.*?\]);\s*(?:window\.|$)", JS, re.S)
    return json.loads(m.group(1))


def test_questions_are_well_formed():
    topics = _load("TOPICS")
    qs = _load("QUESTIONS")
    assert len(qs) >= 50
    for q in qs:
        assert len(q) == 7 and q[0] in topics
        assert len(set(q[2:6])) == 4, q[1]
    assert {q[0] for q in qs} == set(topics)
