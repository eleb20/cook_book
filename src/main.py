"""
main.py
-------
Entry-point script: reads all PDFs from a folder, extracts recipe data,
then compiles everything into a single output PDF.

Usage:
    python src/main.py --input examples/input_pdfs --output mon_livre.pdf
    python src/main.py --input examples/input_pdfs --output mon_livre.pdf --title "Mes Recettes"
"""

import argparse
import sys
from pathlib import Path

from pdf_reader import read_pdfs_from_folder
from pdf_writer import compile_recipes_to_pdf


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Lit des PDFs de recettes et les compile en un seul PDF."
    )
    parser.add_argument(
        "--input",
        required=True,
        metavar="DOSSIER",
        help="Dossier contenant les PDFs sources (*.pdf).",
    )
    parser.add_argument(
        "--output",
        default="livre_de_recettes.pdf",
        metavar="FICHIER",
        help="Chemin du PDF de sortie (défaut : livre_de_recettes.pdf).",
    )
    parser.add_argument(
        "--title",
        default="Livre de Recettes",
        metavar="TITRE",
        help="Titre affiché en couverture du PDF compilé.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    input_folder = Path(args.input)
    if not input_folder.is_dir():
        print(f"Erreur : le dossier '{input_folder}' n'existe pas.", file=sys.stderr)
        return 1

    print(f"Lecture des PDFs dans : {input_folder}")
    recipes = read_pdfs_from_folder(input_folder)

    if not recipes:
        print("Aucun PDF trouvé dans le dossier spécifié.", file=sys.stderr)
        return 1

    print(f"{len(recipes)} recette(s) trouvée(s).")

    output_path = compile_recipes_to_pdf(
        recipes,
        output_path=args.output,
        book_title=args.title,
    )
    print(f"PDF compilé créé : {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
