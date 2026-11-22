"""Build the T26 experiment register without third-party spreadsheet packages."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "experiences.xlsx"


HEADERS = [
    "Ticket",
    "Expérience",
    "Modèle",
    "Stratégie",
    "Split évalué",
    "N entraînement",
    "N évaluation",
    "Graine",
    "Batch",
    "Époques max",
    "Époques exécutées",
    "Batches/époque",
    "Learning rate",
    "Patience",
    "Augmentation",
    "Balance train",
    "Seuil",
    "Accuracy",
    "Précision",
    "Rappel",
    "F1-score",
    "PR-AUC",
    "ROC-AUC",
    "Temps entraînement (min)",
    "Checkpoint / sortie",
    "Statut",
    "Source / remarque",
]


EXPERIENCES = [
    [
        "T21", "Baseline ML - validation", "Régression logistique",
        "Caractéristiques couleur/texture + standardisation", "val", 3000, 1000,
        42, "—", "—", "—", "—", "—", "—", "—", "—", 0.2,
        0.691, 0.9442, 0.406, 0.5678, 0.8997, "—", "—", "—",
        "—", "Documentée",
        "9 caractéristiques ; seuil 0,2 choisi sur la validation.",
    ],
    [
        "T21", "Baseline ML - test", "Régression logistique",
        "Caractéristiques couleur/texture + standardisation", "test", 3000, 1000,
        42, "—", "—", "—", "—", "—", "—", "—", "—", 0.2,
        0.585, 0.5467, 0.996, 0.7059, 0.7136, "—", "—", "—",
        "—", "Documentée",
        "Seuil fixé sur la validation, jamais sur le test.",
    ],
    [
        "T22", "Petit CNN - validation", "Petit CNN", "Entraîné de zéro", "val",
        302436, 34904, 42, 64, 10, 300, 0.001, 3, "Non", "Oui", 0.432,
        "—", 0.756, 0.900, "—", 0.913, 0.910, 7.0,
        "~/camelyon_data/modeles/T22_cnn.pt", "Documentée",
        "Seuil choisi avec la règle T08 : rappel cible 90 %.",
    ],
    [
        "T22", "Petit CNN - test", "Petit CNN", "Entraîné de zéro", "test",
        302436, 85054, 42, 64, 10, 300, 0.001, 3, "Non", "Oui", 0.432,
        "—", 0.916, 0.759, 0.759, "—", 0.926, 0.923, 7.0,
        "~/camelyon_data/modeles/T22_cnn.pt", "Documentée",
        "Résultats textuels du notebook ; métriques détaillées à compléter si disponibles.",
    ],
    [
        "T23", "ResNet18 - id_val", "ResNet18", "A - extracteur gelé", "id_val",
        302436, 33560, 42, 64, 10, 300, 0.001, 3, "Non", "Oui", 0.5,
        0.9173, 0.9750, 0.8549, 0.9110, 0.9801, 0.9767, 15.2,
        "~/camelyon_data/modeles/T23_resnet_A.pt", "Documentée",
        "Meilleure PR-AUC de suivi : 0,9454 à l'époque 3.",
    ],
    [
        "T23", "ResNet18 - val", "ResNet18", "A - extracteur gelé", "val",
        302436, 34904, 42, 64, 10, 300, 0.001, 3, "Non", "Oui", 0.5,
        0.8454, 0.9369, 0.7407, 0.8274, 0.9461, 0.9398, 15.2,
        "~/camelyon_data/modeles/T23_resnet_A.pt", "Documentée",
        "Évaluation sur le split val complet.",
    ],
    [
        "T23", "ResNet18 - test", "ResNet18", "A - extracteur gelé", "test",
        302436, 85054, 42, 64, 10, 300, 0.001, 3, "Non", "Oui", 0.5,
        0.9046, 0.9501, 0.8541, 0.8995, 0.9698, 0.9629, 15.2,
        "~/camelyon_data/modeles/T23_resnet_A.pt", "Documentée",
        "Checkpoint présent localement ; métriques issues du notebook.",
    ],
    [
        "T24", "ResNet18 fine-tuning - validation", "ResNet18", "B - fine-tuning", "val",
        302436, 34904, 42, 64, 10, "—", 300, 0.001, 3, "Oui", "Oui", 0.5,
        0.9319, 0.9068, 0.9627, 0.9339, 0.9894, 0.9875, "—",
        "~/camelyon_data/modeles/T24_resnet_B.pt", "Documentée",
        "Configuration retenue : dégel layer3 + layer4, lr backbone 1e-5. Notebook T24 sur la branche dédiée.",
    ],
    [
        "T24", "ResNet18 fine-tuning - test", "ResNet18", "B - fine-tuning", "test",
        302436, 85054, 42, 64, 10, "—", 300, 0.001, 3, "Oui", "Oui", 0.5,
        0.9416, 0.9687, 0.9126, 0.9398, 0.9854, 0.9811, "—",
        "~/camelyon_data/modeles/T24_resnet_B.pt", "Documentée",
        "Résultats issus de la configuration retenue de T24.",
    ],
    [
        "T25", "DenseNet121 - 3 000 patchs", "DenseNet121", "A - extracteur gelé", "val (échantillon fixe)",
        302436, 3000, 42, 64, 10, 10, 0.001, 3, "Non", "Oui", 0.5,
        0.8773, 0.9243, 0.8240, 0.8712, 0.9607, 0.9533, 618.77,
        "~/camelyon_data/modeles/T25_densenet121_A.pt", "Documentée",
        "Les 3 000 patchs servent aussi au suivi et à la sélection de l'époque 7.",
    ],
    [
        "T25", "ResNet18 - comparaison commune", "ResNet18", "A - extracteur gelé", "val (mêmes 3 000 patchs que T25)",
        302436, 3000, 42, 64, "—", "—", "—", 0.001, 3, "Non", "Oui", 0.5,
        0.8503333333, 0.9317073171, 0.7584381205, 0.8361911711,
        0.9453800720, 0.9374597478, "—",
        "~/camelyon_data/modeles/T23_resnet_A.pt", "Documentée",
        "Résultats finaux sur les mêmes 3 000 patchs que DenseNet121 ; seuil 0,5.",
    ],
]


SUMMARY = [
    ("Ticket", "T26 — Suivi des expériences"),
    ("Périmètre", "T21, T22, T23, T24 et T25 ; une ligne par expérience et split évalué."),
    ("Expériences documentées", "T21, T22, T23, T24 et T25 (DenseNet121 et ResNet18 sur 3 000 patchs communs)."),
    ("Expériences partielles", "Aucune dans le périmètre actuel du registre."),
    ("À exécuter", "Aucune dans le périmètre actuel du registre."),
    ("Règle", "Les scores inconnus restent vides ou marqués — ; aucune valeur n'est inventée."),
    ("Poids", "Les checkpoints restent hors Git dans ~/camelyon_data/modeles/."),
]


SOURCES = [
    ("T21", "notebooks/T21_modele_reference_ML_classique.ipynb", "Résultats validation/test, seuil 0,2, baseline logistique."),
    ("T22", "notebooks/T22_cnn_from_scratch.ipynb", "Configuration, scores validation/test et règle de seuil T08."),
    ("T23", "notebooks/T23_resnet18_extraction_caracteristiques_A.ipynb", "Configuration et métriques id_val/val/test."),
    ("T24", "origin/T24-resnet-fine-tuning + ~/camelyon_data/modeles/T24_resnet_B.pt", "Notebook, scores et checkpoint disponibles sur la branche T24 dédiée."),
    ("T25", "notebooks/T25_comparaison_architectures.ipynb", "Configuration DenseNet121, métriques sur 3 000 patchs et comparaison commune."),
]


def normalize_experiences():
    """Align rows with the 27-column register schema."""
    for row in EXPERIENCES:
        if row[0] == "T21":
            # Remove one placeholder accidentally duplicated before the status.
            del row[25]
        elif row[0] == "T22" and len(row) == 26:
            # The notebook records 5 epochs before early stopping.
            row.insert(10, 5)
        elif row[0] == "T23":
            # The notebook records 6 epochs before early stopping.
            row.insert(10, 6)
        elif row[0] == "T25" and row[1].startswith("DenseNet"):
            # 300 batches/epoch is part of the common T23/T25 budget.
            row.insert(11, 300)
    assert all(len(row) == len(HEADERS) for row in EXPERIENCES)


def col_letter(number):
    result = ""
    while number:
        number, remainder = divmod(number - 1, 26)
        result = chr(65 + remainder) + result
    return result


def cell_xml(row, col, value, style=0, shared_strings=None):
    if value is None:
        return ""
    ref = f"{col_letter(col)}{row}"
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return f'<c r="{ref}" s="{style}"><v>{value}</v></c>'
    text = str(value)
    if shared_strings is None:
        return f'<c r="{ref}" s="{style}" t="inlineStr"><is><t>{escape(text)}</t></is></c>'
    if text not in shared_strings:
        shared_strings.append(text)
    index = shared_strings.index(text)
    return f'<c r="{ref}" s="{style}" t="s"><v>{index}</v></c>'


def sheet_xml(title, headers, rows, widths, title_row=True, shared_strings=None):
    start_row = 4 if title_row else 1
    body = []
    if title_row:
        body.append('<row r="1">' + cell_xml(1, 1, title, 2, shared_strings) + '</row>')
        body.append('<row r="2"></row>')
        body.append('<row r="3"></row>')
    body.append(f'<row r="{start_row}">' + ''.join(cell_xml(start_row, i, h, 1, shared_strings) for i, h in enumerate(headers, 1)) + '</row>')
    for offset, row in enumerate(rows, start_row + 1):
        cells = []
        for col, value in enumerate(row, 1):
            style = 0
            if isinstance(value, float) and 0 <= value <= 1:
                style = 4
            if headers[col - 1] == "Statut":
                style = {"Documentée": 5, "Partielle": 6, "À exécuter": 7}.get(str(value), 0)
            cells.append(cell_xml(offset, col, value, style, shared_strings))
        body.append(f'<row r="{offset}">' + ''.join(cells) + '</row>')
    max_row = start_row + len(rows)
    max_col = len(headers)
    cols = ''.join(f'<col min="{i}" max="{i}" width="{width}" customWidth="1"/>' for i, width in enumerate(widths, 1))
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        f'<sheetViews><sheetView workbookViewId="0"><pane ySplit="{start_row}" topLeftCell="A{start_row + 1}" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>'
        f'<cols>{cols}</cols><sheetData>{"".join(body)}</sheetData>'
        f'<autoFilter ref="A{start_row}:{col_letter(max_col)}{max_row}"/>'
        '</worksheet>'
    )


def simple_sheet_xml(title, headers, rows, widths, shared_strings=None):
    return sheet_xml(title, headers, rows, widths, title_row=True, shared_strings=shared_strings)


def shared_strings_xml(strings):
    items = ''.join(f'<si><t>{escape(value)}</t></si>' for value in strings)
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        f'count="{len(strings)}" uniqueCount="{len(strings)}">{items}</sst>'
    )


def styles_xml():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
<numFmts count="1"><numFmt numFmtId="10" formatCode="0.00%"/></numFmts>
<fonts count="3"><font><sz val="11"/><name val="Aptos"/></font><font><b/><color rgb="FFFFFFFF"/><sz val="11"/><name val="Aptos"/></font><font><b/><sz val="16"/><name val="Aptos Display"/></font></fonts>
<fills count="4"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF1F4E78"/><bgColor indexed="64"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFD9EAF7"/><bgColor indexed="64"/></patternFill></fill></fills>
<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>
<cellXfs count="8"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/><xf numFmtId="0" fontId="1" fillId="2" borderId="0"/><xf numFmtId="0" fontId="2" fillId="0" borderId="0"/><xf numFmtId="0" fontId="0" fillId="3" borderId="0"/><xf numFmtId="10" fontId="0" fillId="0" borderId="0"/><xf numFmtId="0" fontId="0" fillId="3" borderId="0"/><xf numFmtId="0" fontId="0" fillId="3" borderId="0"/><xf numFmtId="0" fontId="0" fillId="3" borderId="0"/></cellXfs>
</styleSheet>'''


def build():
    normalize_experiences()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    workbook = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><fileVersion appName="xl" lastEdited="7" lowestEdited="7" rupBuild="1"/><bookViews><workbookView xWindow="0" yWindow="0" windowWidth="19200" windowHeight="10800" activeTab="0"/></bookViews><sheets><sheet name="Synthèse" sheetId="1" r:id="rId1"/><sheet name="Expériences" sheetId="2" r:id="rId2"/><sheet name="Sources" sheetId="3" r:id="rId3"/></sheets><calcPr calcId="191029" fullCalcOnLoad="1" forceFullCalc="1"/></workbook>'''
    rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/></Relationships>'''
    workbook_rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet3.xml"/><Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/sharedStrings" Target="sharedStrings.xml"/></Relationships>'''
    content_types = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/><Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet3.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/><Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/></Types>'''
    core_properties = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>T26 — Suivi des expériences</dc:title><dc:creator>Projet CAMELYON17</dc:creator><cp:lastModifiedBy>Projet CAMELYON17</cp:lastModifiedBy></cp:coreProperties>'''
    app_properties = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Excel Compatible</Application><AppVersion>16.0000</AppVersion><HeadingPairs><vt:vector xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes" size="2" baseType="variant"><vt:variant><vt:lpstr>Worksheets</vt:lpstr></vt:variant><vt:variant><vt:i4>3</vt:i4></vt:variant></vt:vector></HeadingPairs><TitlesOfParts><vt:vector xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes" size="3" baseType="lpstr"><vt:lpstr>Synthèse</vt:lpstr><vt:lpstr>Expériences</vt:lpstr><vt:lpstr>Sources</vt:lpstr></vt:vector></TitlesOfParts></Properties>'''
    summary_rows = [[k, v] for k, v in SUMMARY]
    source_rows = [list(row) for row in SOURCES]
    shared_strings = []
    with ZipFile(OUTPUT, "w", ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types)
        archive.writestr("_rels/.rels", rels)
        archive.writestr("docProps/core.xml", core_properties)
        archive.writestr("docProps/app.xml", app_properties)
        archive.writestr("xl/workbook.xml", workbook)
        archive.writestr("xl/_rels/workbook.xml.rels", workbook_rels)
        archive.writestr("xl/styles.xml", styles_xml())
        archive.writestr("xl/worksheets/sheet1.xml", simple_sheet_xml("T26 — Suivi des expériences", ["Élément", "Valeur"], summary_rows, [28, 110], shared_strings))
        archive.writestr("xl/worksheets/sheet2.xml", simple_sheet_xml("Registre des expériences", HEADERS, EXPERIENCES, [12, 28, 22, 30, 24, 14, 14, 10, 10, 13, 16, 15, 14, 10, 14, 14, 10, 12, 12, 12, 12, 12, 12, 20, 44, 16, 62], shared_strings))
        archive.writestr("xl/worksheets/sheet3.xml", simple_sheet_xml("Sources utilisées", ["Ticket", "Source", "Utilisation"], source_rows, [12, 70, 100], shared_strings))
        archive.writestr("xl/sharedStrings.xml", shared_strings_xml(shared_strings))
    print(f"Créé : {OUTPUT}")


if __name__ == "__main__":
    build()
