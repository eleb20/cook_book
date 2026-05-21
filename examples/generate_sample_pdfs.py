"""
generate_sample_pdfs.py
-----------------------
Creates a handful of sample recipe PDFs inside examples/input_pdfs/ so
you can test the pipeline without having real source files.

Run once:
    python examples/generate_sample_pdfs.py
"""

from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
from reportlab.lib.styles import getSampleStyleSheet

RECIPES = [
    {
        "nom":          "Tarte aux pommes",
        "portions":     "6 personnes",
        "temps_prep":   "20 minutes",
        "temps_cuisson": "40 minutes",
        "ingredients":  "pommes, farine, beurre, sucre, œufs",
        "instructions": (
            "1. Préchauffez le four à 180 °C.\n"
            "2. Épluchez et coupez les pommes en fines tranches.\n"
            "3. Préparez la pâte brisée avec la farine, le beurre et les œufs.\n"
            "4. Étalez la pâte et disposez les pommes.\n"
            "5. Saupoudrez de sucre et faites cuire 40 minutes."
        ),
    },
    {
        "nom":          "Soupe à l'oignon",
        "portions":     "4 personnes",
        "temps_prep":   "15 minutes",
        "temps_cuisson": "30 minutes",
        "ingredients":  "oignons, bouillon de bœuf, gruyère, baguette, beurre",
        "instructions": (
            "1. Faites revenir les oignons émincés dans le beurre 15 minutes.\n"
            "2. Ajoutez le bouillon et laissez mijoter 15 minutes.\n"
            "3. Versez dans des bols, posez une tranche de baguette gratinée au gruyère.\n"
            "4. Passez sous le gril 5 minutes et servez."
        ),
    },
    {
        "nom":          "Crêpes bretonnes",
        "portions":     "8 crêpes",
        "temps_prep":   "10 minutes",
        "temps_cuisson": "20 minutes",
        "ingredients":  "farine de blé noir, lait, œufs, beurre, sel",
        "instructions": (
            "1. Mélangez la farine, le sel et les œufs.\n"
            "2. Ajoutez le lait progressivement pour éviter les grumeaux.\n"
            "3. Faites chauffer une poêle beurrée à feu moyen.\n"
            "4. Versez une louche de pâte et faites cuire 2 minutes de chaque côté."
        ),
    },
]


def _write_recipe_pdf(recipe: dict, path: Path) -> None:
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(path), pagesize=A4,
                            rightMargin=2*cm, leftMargin=2*cm,
                            topMargin=2*cm, bottomMargin=2*cm)
    story = []
    normal = styles["Normal"]
    h1 = styles["Heading1"]

    story.append(Paragraph(f"Nom de la recette : {recipe['nom']}", h1))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph(f"Portions : {recipe['portions']}", normal))
    story.append(Paragraph(f"Temps de préparation : {recipe['temps_prep']}", normal))
    story.append(Paragraph(f"Temps de cuisson : {recipe['temps_cuisson']}", normal))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph(f"Ingrédients : {recipe['ingredients']}", normal))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("Instructions :", normal))
    for line in recipe["instructions"].splitlines():
        story.append(Paragraph(line.strip(), normal))

    doc.build(story)
    print(f"  Créé : {path}")


def main() -> None:
    output_dir = Path(__file__).parent / "input_pdfs"
    output_dir.mkdir(parents=True, exist_ok=True)

    print("Génération des PDFs de démo :")
    for recipe in RECIPES:
        filename = recipe["nom"].lower().replace(" ", "_").replace("'", "") + ".pdf"
        _write_recipe_pdf(recipe, output_dir / filename)

    print("\nDone ! Lancez maintenant :")
    print("  python src/main.py --input examples/input_pdfs --output mon_livre.pdf")


if __name__ == "__main__":
    main()
