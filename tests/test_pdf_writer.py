"""
tests/test_pdf_writer.py
------------------------
Integration-style tests for src/pdf_writer.py.
Verifies that a PDF file is actually created and is non-empty.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from pdf_writer import compile_recipes_to_pdf

SAMPLE_RECIPES = [
    {
        "nom":           "Crêpes",
        "portions":      "8 crêpes",
        "temps_prep":    "10 min",
        "temps_cuisson": "20 min",
        "ingredients":   ["farine", "lait", "œufs", "beurre"],
        "instructions":  "Mélangez tout.\nFaites cuire dans une poêle.",
    },
    {
        "nom":           "Omelette",
        "portions":      "2 personnes",
        "temps_prep":    "5 min",
        "temps_cuisson": "5 min",
        "ingredients":   ["œufs", "sel", "beurre"],
        "instructions":  "Battez les œufs.\nFaites cuire à feu doux.",
    },
]


def test_pdf_is_created(tmp_path):
    output = tmp_path / "test_output.pdf"
    result = compile_recipes_to_pdf(SAMPLE_RECIPES, output)
    assert result.exists(), "Le fichier PDF de sortie n'a pas été créé."
    assert result.stat().st_size > 0, "Le fichier PDF est vide."


def test_pdf_starts_with_pdf_header(tmp_path):
    output = tmp_path / "header_test.pdf"
    compile_recipes_to_pdf(SAMPLE_RECIPES, output)
    with open(output, "rb") as f:
        header = f.read(4)
    assert header == b"%PDF", "Le fichier n'est pas un PDF valide."


def test_empty_recipes_list_creates_pdf(tmp_path):
    output = tmp_path / "empty.pdf"
    result = compile_recipes_to_pdf([], output, book_title="Vide")
    assert result.exists()


def test_recipe_with_missing_fields(tmp_path):
    """compile_recipes_to_pdf must not crash when optional fields are None."""
    output = tmp_path / "missing_fields.pdf"
    recipes = [{"nom": "Test", "portions": None, "ingredients": None, "instructions": None}]
    result = compile_recipes_to_pdf(recipes, output)
    assert result.exists()


def test_custom_title(tmp_path):
    output = tmp_path / "custom_title.pdf"
    result = compile_recipes_to_pdf(SAMPLE_RECIPES, output, book_title="Ma Cuisine")
    assert result.exists()
