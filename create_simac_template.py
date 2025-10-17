import os
import zipfile
from pathlib import Path

# === Projekt metadata ===
TEMPLATE_NAME = "SIMAC_LaTeX_Template"
LOGO_ZIP = "simac-da.zip"  # Skal indeholde simac-da.pdf og simac-farve.pdf
STY_FILE = "simac-forside.sty"

# === Mappestruktur ===
FOLDERS = [
    "sections",   # rapport-afsnit
    "figures",    # billeder og diagrammer
    "tables",     # LaTeX-tabeller
    "data",       # Excel, CSV og inputfiler
    "appendix",   # bilag og supplerende info
    "assets"      # diverse grafik, logoer, templates
]

# === Basis main.tex (kan genbruges i alle projekter) ===
MAIN_TEX = r"""\documentclass[10pt,reqno,usenames]{article}

% --- Encoding & sprog ---
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[danish]{babel}

% --- Layout ---
\usepackage[a4paper,hmargin={2.8cm,2.8cm},vmargin={2.5cm,2.5cm}]{geometry}
\usepackage{setspace}
\setstretch{1.65}
\setlength{\parskip}{0.8em}
\setlength{\parindent}{0pt}

% --- Matematik & symboler ---
\usepackage{amsmath,amssymb,amsthm}
\usepackage{siunitx}
\usepackage{gensymb}
\usepackage{enumitem}

% --- Farver og hyperlinks ---
\usepackage{xcolor}
\usepackage{hyperref}
\hypersetup{
    colorlinks=true,
    linkcolor=blue,
    urlcolor=blue
}

% --- SIMAC forside ---
\usepackage[da,farve,titelside]{simac-forside}

% --- Listings til kode ---
\usepackage{listings}
\lstset{
  inputencoding=utf8,
  literate={æ}{{\ae}}1 {ø}{{\o}}1 {å}{{\aa}}1 {Æ}{{\AE}}1 {Ø}{{\O}}1 {Å}{{\AA}}1,
  basicstyle=\ttfamily\small,
  keywordstyle=\color{blue},
  commentstyle=\color{gray},
  stringstyle=\color{teal},
  numbers=left,
  numberstyle=\tiny\color{gray},
  breaklines=true,
  tabsize=2,
  frame=single
}

% --- FORSIDEINFO ---
\titel{[Projektets titel]}
\undertitel{[Evt. undertitel]}
\opgave{Semesterprojekt / Rapport}
\forfatter{[Gruppe- eller forfatternavn]}
\gruppemedlemmer{%
[Navn 1] \quad | \quad [Navn 2] \quad | \quad [Navn 3]}
\vejleder{[Vejledernavn]}
\dato{SIMAC – [måned/år]}

% --- Dokumentstart ---
\begin{document}

\begin{singlespace}
\maketitle
\end{singlespace}
\thispagestyle{empty}
\pagenumbering{gobble}

\newpage
\tableofcontents

\newpage
\pagenumbering{arabic}
\setcounter{page}{1}

% === Sektioner ===
\input{sections/introduction.tex}
\input{sections/method.tex}
\input{sections/results.tex}
\input{sections/discussion.tex}
\input{sections/conclusion.tex}

% === Bilag og kilder ===
\newpage
\renewcommand{\refname}{Kilder}
\bibliographystyle{abbrv}
\bibliography{kilder}

\end{document}
"""

# === Standard sektioner ===
SECTIONS = {
    "introduction.tex": "% --- Introduction ---\n\nSkriv din indledning her.\n",
    "method.tex": "% --- Method ---\n\nBeskriv materialer, opbygning og fremgangsmåde.\n",
    "results.tex": "% --- Results ---\n\nPræsenter målinger, beregninger og resultater.\n",
    "discussion.tex": "% --- Discussion ---\n\nDiskuter resultaterne og fejlmuligheder.\n",
    "conclusion.tex": "% --- Conclusion ---\n\nSammenfat projektets vigtigste konklusioner.\n",
}

# === Funktion: Opret projektstruktur ===
def create_simac_template():
    root = Path(TEMPLATE_NAME)
    root.mkdir(exist_ok=True)
    print(f"📁 Opretter LaTeX-template: {root.resolve()}")

    # Opret mapper
    for folder in FOLDERS:
        (root / folder).mkdir(exist_ok=True)
        print(f"📂 Oprettet mappe: {folder}")

    # Skriv main.tex
    (root / "main.tex").write_text(MAIN_TEX, encoding="utf-8")
    print("✅ main.tex oprettet")

    # Opret sektioner
    for name, content in SECTIONS.items():
        (root / "sections" / name).write_text(content, encoding="utf-8")
    print("✅ Basisafsnit oprettet")

    # Tilføj placeholder bib-fil
    (root / "kilder.bib").write_text("% --- Bibliografi ---\n", encoding="utf-8")

    # Kopiér eller hent simac-forside.sty
    sty_path = Path(STY_FILE)
    if sty_path.exists():
        os.system(f'copy "{sty_path}" "{root}"' if os.name == "nt" else f'cp "{sty_path}" "{root}"')
        print("✅ simac-forside.sty kopieret")
    else:
        print("⚠️ simac-forside.sty ikke fundet — tilføj manuelt")

    # Udpak logoer fra ZIP
    zip_path = Path(LOGO_ZIP)
    if zip_path.exists():
        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(root / "assets")
        print("✅ simac-da.zip udpakket (logoer tilføjet under assets/)")
    else:
        print("⚠️ simac-da.zip ikke fundet — logoer mangler")

    print("\n🎉 SIMAC LaTeX-template oprettet! Du kan nu åbne main.tex i Overleaf eller VS Code.")

# === Kør script ===
if __name__ == "__main__":
    create_simac_template()
