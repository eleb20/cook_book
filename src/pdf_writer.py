"""
pdf_writer.py
-------------
Takes a list of recipe dictionaries (as returned by pdf_reader.py) and
compiles them into a single, nicely formatted PDF file using ReportLab.
"""

from pathlib import Path
from typing import Any

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    HRFlowable,
    ListFlowable,
    ListItem,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

# ---------------------------------------------------------------------------
# Style helpers
# ---------------------------------------------------------------------------

def _build_styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()

    styles: dict[str, ParagraphStyle] = {
        "title": ParagraphStyle(
            "title",
            parent=base["Title"],
            fontSize=26,
            textColor=colors.HexColor("#2C3E50"),
            spaceAfter=6,
            alignment=TA_CENTER,
        ),
        "recipe_name": ParagraphStyle(
            "recipe_name",
            parent=base["Heading1"],
            fontSize=18,
            textColor=colors.HexColor("#E74C3C"),
            spaceBefore=14,
            spaceAfter=4,
        ),
        "meta": ParagraphStyle(
            "meta",
            parent=base["Normal"],
            fontSize=10,
            textColor=colors.HexColor("#7F8C8D"),
            spaceAfter=2,
            alignment=TA_LEFT,
        ),
        "section_heading": ParagraphStyle(
            "section_heading",
            parent=base["Heading2"],
            fontSize=13,
            textColor=colors.HexColor("#2980B9"),
            spaceBefore=8,
            spaceAfter=3,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["Normal"],
            fontSize=11,
            leading=15,
            spaceAfter=4,
        ),
    }
    return styles


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def compile_recipes_to_pdf(
    recipes: list[dict[str, Any]],
    output_path: str | Path,
    book_title: str = "Livre de Recettes",
) -> Path:
    """
    Render *recipes* into a PDF at *output_path*.

    Each recipe dict should contain the keys produced by
    ``pdf_reader.parse_fields`` (nom, portions, temps_prep, temps_cuisson,
    ingredients, instructions).  Missing keys are handled gracefully.

    Returns the resolved output path.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
        title=book_title,
    )

    styles = _build_styles()
    story = []

    # --- Book title ---
    story.append(Paragraph(book_title, styles["title"]))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor("#2C3E50")))
    story.append(Spacer(1, 0.5 * cm))

    for recipe in recipes:
        _append_recipe(story, recipe, styles)

    doc.build(story)
    return output_path


def _append_recipe(
    story: list,
    recipe: dict[str, Any],
    styles: dict[str, ParagraphStyle],
) -> None:
    """Append flowables for a single recipe to *story*."""

    name = recipe.get("nom") or "Recette sans titre"
    story.append(Paragraph(name, styles["recipe_name"]))

    # Meta information
    meta_parts = []
    if recipe.get("portions"):
        meta_parts.append(f"Portions : {recipe['portions']}")
    if recipe.get("temps_prep"):
        meta_parts.append(f"Préparation : {recipe['temps_prep']}")
    if recipe.get("temps_cuisson"):
        meta_parts.append(f"Cuisson : {recipe['temps_cuisson']}")
    if meta_parts:
        story.append(Paragraph("  •  ".join(meta_parts), styles["meta"]))

    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#BDC3C7")))
    story.append(Spacer(1, 0.2 * cm))

    # Ingredients
    ingredients = recipe.get("ingredients")
    if ingredients:
        story.append(Paragraph("Ingrédients", styles["section_heading"]))
        items = ingredients if isinstance(ingredients, list) else [ingredients]
        story.append(
            ListFlowable(
                [ListItem(Paragraph(i, styles["body"]), leftIndent=15) for i in items],
                bulletType="bullet",
                start="•",
            )
        )
        story.append(Spacer(1, 0.2 * cm))

    # Instructions
    instructions = recipe.get("instructions")
    if instructions:
        story.append(Paragraph("Instructions", styles["section_heading"]))
        for line in instructions.splitlines():
            line = line.strip()
            if line:
                story.append(Paragraph(line, styles["body"]))

    story.append(Spacer(1, 0.6 * cm))
