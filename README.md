# 📖 cook_book — Lecteur & Compilateur de Recettes PDF

> **Problème résolu :** lire automatiquement des fichiers PDF qui partagent tous le même format, extraire leurs données structurées, puis les compiler dans un seul PDF propre et mis en page.

---

## 🛠️ Outils utilisés

| Bibliothèque | Rôle |
|---|---|
| [**pdfplumber**](https://github.com/jsvine/pdfplumber) | Extraction de texte depuis les PDFs sources |
| [**ReportLab**](https://www.reportlab.com/) | Génération du PDF de sortie mis en page |
| [**pandas**](https://pandas.pydata.org/) | Manipulation tabulaire des données extraites (optionnel) |
| **re** (stdlib) | Parsing des champs via expressions régulières |

### Pourquoi ces outils ?

- **pdfplumber** est basé sur `pdfminer.six` et offre une API haut niveau pour extraire du texte *et* des tableaux, tout en étant très fiable sur les PDFs générés par ordinateur (formulaires, exports Word/Excel, etc.).
- **ReportLab** est la référence Python pour créer des PDFs depuis zéro : mise en page fine, styles, images, tableaux.
- Si vos PDFs contiennent des **tableaux**, envisagez aussi `camelot-py` ou `tabula-py`.
- Si vos PDFs sont des **scans** (images), ajoutez `pytesseract` + Tesseract OCR dans le pipeline.

---

## 📂 Structure du projet

```
cook_book/
├── requirements.txt            # Dépendances Python
├── src/
│   ├── pdf_reader.py           # Lecture & extraction des PDFs sources
│   ├── pdf_writer.py           # Génération du PDF compilé
│   └── main.py                 # Script principal (CLI)
├── examples/
│   ├── generate_sample_pdfs.py # Génère des PDFs de démo
│   └── input_pdfs/             # Dossier des PDFs sources
└── tests/
    ├── test_pdf_reader.py
    └── test_pdf_writer.py
```

---

## 🚀 Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ Utilisation

### 1. Générer des PDFs de démo (optionnel)

```bash
python examples/generate_sample_pdfs.py
```

### 2. Compiler les PDFs

```bash
python src/main.py --input examples/input_pdfs --output mon_livre.pdf
```

Options disponibles :

| Option | Description | Défaut |
|---|---|---|
| `--input` | Dossier contenant les PDFs sources | *(obligatoire)* |
| `--output` | Chemin du PDF de sortie | `livre_de_recettes.pdf` |
| `--title` | Titre du livre compilé | `Livre de Recettes` |

---

## 📐 Format attendu des PDFs sources

Chaque PDF doit contenir les champs suivants (la casse est ignorée) :

```
Nom de la recette : Tarte aux pommes
Portions          : 6 personnes
Temps de préparation : 20 minutes
Temps de cuisson  : 40 minutes
Ingrédients       : pommes, farine, beurre, sucre, œufs
Instructions      : Préchauffez le four à 180 °C.
                    Étalez la pâte…
```

### Adapter les patterns à votre propre format

Modifiez le dictionnaire `FIELD_PATTERNS` dans `src/pdf_reader.py` :

```python
FIELD_PATTERNS = {
    "nom":          r"Recipe Name\s*:\s*(.+)",
    "portions":     r"Serves\s*:\s*(.+)",
    "ingredients":  r"Ingredients\s*:\s*(.+)",
    "instructions": r"Method\s*:\s*([\s\S]+?)(?=\n[A-Z]|\Z)",
}
```

Vous pouvez aussi passer un dictionnaire de patterns personnalisé directement à `read_pdfs_from_folder()` :

```python
from src.pdf_reader import read_pdfs_from_folder

recipes = read_pdfs_from_folder("mes_pdfs/", patterns=MON_DICT_PATTERNS)
```

---

## 🧪 Tests

```bash
python -m pytest tests/ -v
```

---

## 🗺️ Guide de recherche pour aller plus loin

| Besoin | Outil à explorer |
|---|---|
| PDFs scannés (images) | `pytesseract` + Tesseract OCR |
| Extraction de tableaux | `camelot-py`, `tabula-py` |
| Formulaires PDF (champs interactifs) | `pypdf` (ex `PyPDF2`) |
| Stocker les données en base | `SQLite` (stdlib) ou `SQLAlchemy` |
| Interface graphique | `tkinter` (stdlib) ou `PyQt6` |
| Traitement par lots / parallélisme | `concurrent.futures` (stdlib) |
