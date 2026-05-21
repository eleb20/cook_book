"""
pdf_reader.py
-------------
Reads PDF files that share a common structure and extracts data into
Python dictionaries.

Expected PDF format (one section per line / regex pattern):
    Nom de la recette : <name>
    Portions          : <servings>
    Temps de prep     : <prep_time>
    Temps de cuisson  : <cook_time>
    Ingrédients       : <comma-separated list>
    Instructions      : <multi-line block until next field or end>

You can customise FIELD_PATTERNS to match your own PDF layout.
"""

import re
from pathlib import Path
from typing import Any

import pdfplumber

# ---------------------------------------------------------------------------
# Mapping: field name  ->  regex pattern that captures its value
# Each pattern must contain exactly one capturing group.
# ---------------------------------------------------------------------------
FIELD_PATTERNS: dict[str, str] = {
    "nom":          r"Nom de la recette\s*:\s*(.+)",
    "portions":     r"Portions\s*:\s*(.+)",
    "temps_prep":   r"Temps de pr[ée]paration\s*:\s*(.+)",
    "temps_cuisson": r"Temps de cuisson\s*:\s*(.+)",
    "ingredients":  r"Ingr[ée]dients\s*:\s*(.+)",
    "instructions": r"Instructions\s*:\s*([\s\S]+?)(?=\n[A-ZÀ-Ÿ]|\Z)",
}


def extract_text_from_pdf(pdf_path: str | Path) -> str:
    """Return the full plain text extracted from *pdf_path*."""
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not trouvé : {pdf_path}")

    pages: list[str] = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                pages.append(text)
    return "\n".join(pages)


def parse_fields(text: str, patterns: dict[str, str] | None = None) -> dict[str, Any]:
    """
    Apply *patterns* (or the default FIELD_PATTERNS) to *text* and return
    a dictionary of extracted values.

    Fields that are not found receive the value ``None``.
    """
    if patterns is None:
        patterns = FIELD_PATTERNS

    data: dict[str, Any] = {}
    for field, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            raw = match.group(1).strip()
            # Split comma-separated fields into a list
            if field == "ingredients":
                data[field] = [i.strip() for i in raw.split(",") if i.strip()]
            else:
                data[field] = raw
        else:
            data[field] = None
    return data


def read_pdf(pdf_path: str | Path, patterns: dict[str, str] | None = None) -> dict[str, Any]:
    """
    High-level helper: open *pdf_path*, extract text, apply *patterns*, and
    return the resulting data dictionary.
    """
    text = extract_text_from_pdf(pdf_path)
    return parse_fields(text, patterns)


def read_pdfs_from_folder(
    folder: str | Path,
    patterns: dict[str, str] | None = None,
    glob: str = "*.pdf",
) -> list[dict[str, Any]]:
    """
    Iterate over every PDF matching *glob* inside *folder* and return a list
    of data dictionaries (one per PDF).
    """
    folder = Path(folder)
    results: list[dict[str, Any]] = []
    for pdf_file in sorted(folder.glob(glob)):
        entry = read_pdf(pdf_file, patterns)
        entry["_source"] = str(pdf_file)
        results.append(entry)
    return results
