# 📘 SIMAC LaTeX Template

En fuldt konfigureret **LaTeX-template** designet til projektrapporter på **Syddansk Maskinmesterskole (SIMAC)**.  
Skabelonen indeholder forside, sektioner, opsætning, mappestruktur og automatisk formatering efter skolens stil.

---

## ⚙️ Funktioner
✅ Komplet klar-til-brug LaTeX-projektstruktur  
✅ SIMAC-forside med logoer (`simac-da.pdf`, `simac-farve.pdf`)  
✅ Automatisk linjeafstand og luft mellem afsnit  
✅ Klar mappeopdeling til billeder, tabeller, data og bilag  
✅ Dansk opsætning (`babel`, æ/ø/å understøttelse)  
✅ Nem at udvide til nye projekter  

---

## 📂 Mappestruktur
```
SIMAC_LaTeX_Template/
├── main.tex
├── simac-forside.sty
├── assets/
│   ├── simac-da.pdf
│   └── simac-farve.pdf
├── sections/
│   ├── introduction.tex
│   ├── method.tex
│   ├── results.tex
│   ├── discussion.tex
│   └── conclusion.tex
├── figures/
├── tables/
├── data/
├── appendix/
└── kilder.bib
```

---

## 🚀 Kom i gang

### 1️⃣ Installer LaTeX
Sørg for at du har en fungerende LaTeX-distribution installeret, fx:

- **Windows:** [MiKTeX](https://miktex.org)  
- **Mac/Linux:** [TeX Live](https://tug.org/texlive)

---

### 2️⃣ Kompiler projektet
Navigér til projektmappen og kør:
```bash
pdflatex main.tex
bibtex main.aux
pdflatex main.tex
pdflatex main.tex
```
eller brug `latexmk`:
```bash
latexmk -pdf main.tex
```

---

## 🧩 Sektioner
Alle afsnit ligger i mappen `sections/` og kan frit tilføjes eller omdøbes.  
Inkludér dem i `main.tex` med fx:
```latex
\input{sections/01-indledning}
```

---

## 📄 Forside
Forsiden bruger pakken `simac-forside.sty`, der automatisk placerer logo og tekstfelter.  
Du kan ændre oplysninger direkte i `main.tex`:

```latex
\titel{Maritime Challenge}
\undertitel{Udvikling af prototype og læringsprocessen}
\opgave{Semesterprojekt}
\forfatter{Gruppe 14}
\gruppemedlemmer{Jean Johnsen | Jakob Jensen | Kaare Sørensen | Magnus Hansen}
\vejleder{Rasmus Bjerregaard Aaby}
\dato{SIMAC – Oktober 2025}
```

---

## 📘 Tips
- Alle billeder lægges i mappen `figures/` og inkluderes med fx:
  ```latex
  \includegraphics[width=0.8\textwidth]{figures/diagram.pdf}
  ```
- Kilder samles i `kilder.bib` og bruges med `\cite{}` i teksten.  
- Rapporten har automatisk **1.65 linjeafstand** og **ingen indryk**.  

---

## 🧠 Avanceret brug
Vil du oprette en ny projektmappe automatisk, kan du bruge Python-scriptet `create_simac_template.py` som genererer hele strukturen inkl. logoer og filer.

---

## 📄 Licens
Frit anvendeligt og tilpasbart til egne SIMAC-projekter.  
Udviklet af [Jean Johnsen](https://github.com/Jeanjohnsen).
