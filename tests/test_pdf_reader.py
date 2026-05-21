"""
tests/test_pdf_reader.py
------------------------
Unit tests for src/pdf_reader.py.  These tests do NOT require real PDF
files on disk — they test the text-parsing logic directly.
"""

import sys
from pathlib import Path

import pytest

# Make src importable
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from pdf_reader import parse_fields, FIELD_PATTERNS


SAMPLE_TEXT = """\
Nom de la recette : Tarte aux pommes
Portions : 6 personnes
Temps de préparation : 20 minutes
Temps de cuisson : 40 minutes
Ingrédients : pommes, farine, beurre, sucre, œufs
Instructions : Préchauffez le four.
Étalez la pâte.
Faites cuire 40 minutes.
"""


def test_parse_nom():
    data = parse_fields(SAMPLE_TEXT)
    assert data["nom"] == "Tarte aux pommes"


def test_parse_portions():
    data = parse_fields(SAMPLE_TEXT)
    assert data["portions"] == "6 personnes"


def test_parse_temps_prep():
    data = parse_fields(SAMPLE_TEXT)
    assert data["temps_prep"] == "20 minutes"


def test_parse_temps_cuisson():
    data = parse_fields(SAMPLE_TEXT)
    assert data["temps_cuisson"] == "40 minutes"


def test_parse_ingredients_returns_list():
    data = parse_fields(SAMPLE_TEXT)
    assert isinstance(data["ingredients"], list)
    assert "pommes" in data["ingredients"]
    assert "farine" in data["ingredients"]


def test_parse_instructions_not_empty():
    data = parse_fields(SAMPLE_TEXT)
    assert data["instructions"] is not None
    assert "Préchauffez" in data["instructions"]


def test_missing_field_returns_none():
    text = "Nom de la recette : Quiche lorraine\n"
    data = parse_fields(text)
    assert data["nom"] == "Quiche lorraine"
    assert data["portions"] is None
    assert data["ingredients"] is None


def test_custom_patterns():
    text = "Title: Chocolate Cake\nServings: 8\n"
    patterns = {
        "title":    r"Title\s*:\s*(.+)",
        "servings": r"Servings\s*:\s*(.+)",
    }
    data = parse_fields(text, patterns)
    assert data["title"] == "Chocolate Cake"
    assert data["servings"] == "8"


def test_case_insensitive_match():
    text = "NOM DE LA RECETTE : Salade niçoise\n"
    data = parse_fields(text)
    assert data["nom"] == "Salade niçoise"
