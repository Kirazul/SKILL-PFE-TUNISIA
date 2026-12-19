# Existing AI-agent skills & LaTeX templates for Tunisian PFE reports

Researched 2026-12-19. Status = what was read on the page itself, not just search snippets.

## A. Agent skills (the "people who already did it")

| Project | Target | Output | Adoption | Verdict |
|---|---|---|---|---|
| [sinfoo/PFA-Designer](https://github.com/sinfoo/PFA-Designer) | Generic Tunisian engineering (PFA/PFE) | XeLaTeX → PDF | 1★, 3 commits, MIT | Best architecture, no school-specific rules |
| [zied-snoussi/pfe-esprit-template](https://github.com/zied-snoussi/pfe-esprit-template) | ESPRIT only | LaTeX + cahier + UML + PPT | 0★, 4 commits, MIT | Most complete *kit* (8 skills), single school |
| [jawherkh gist: insat-pfe-report](https://gist.github.com/jawherkh/52787520b448819ee9690cf0ee4acba5) → [ahmedsilinii/INSAT-PFE-Report-Template](https://github.com/ahmedsilinii/INSAT-PFE-Report-Template) | INSAT only | LaTeX (report class, biblatex IEEE) | gist 4★, template 31★ | Thin wrapper around a template; cover is a Word-exported PDF |
| [KILWA73/MiniSoc pfe-rapport-generator](https://skills.lc/KILWA73/MiniSoc/kilwa73-minisoc-agents-skills-pfe-rapport-generator-skill-md) | Generic "Mastère", Moroccan lineage | DOCX (not LaTeX) | 0 installs | Not relevant for LaTeX |

### 1. sinfoo/PFA-Designer
- `skill/rapport-pfa-elite-designer/`: SKILL.md; `reference/` (structure.md, front-matter-fr.md, humanized-writing.md, analysis-playbook.md, design-system.md, diagrams.md, evaluation.md); `template/` (XeLaTeX skeleton); `scripts/` (analyze_repo.py, build.sh, lint_report.py).
- Workflow: analyses the code repo, interviews the student, picks a chapter plan, draws diagrams from the code, builds the PDF, runs a QA lint.
- Defaults: A4, 2.5 cm margins, TeX Gyre Termes 12 pt, 1.5 spacing, sans-serif headings, one accent colour (`\RAccent` in meta.tex), header with the chapter title, footer with author and page, roman numerals for the front matter, IEEE references.
- Its README cites INSAT, ISI, EPMPT, ISET, ENSIT, ESPRIT, ENET'Com, ENIT TIC and SupCom, and admits it found **no** official INSAT/ENIT margin rules.
- Ideas worth taking: repo analysis, the "humanized writing" reference, the lint script.

### 2. zied-snoussi/pfe-esprit-template
- CLAUDE.md + PROJET.md (the single source of facts) + `.claude/rules/` + 8 skills: /pfe-init, /pfe-rapport, /pfe-diagrammes, /pfe-design-thinking, /pfe-cahier, /pfe-presentation, /pfe-coherence, /pfe-journal. MCP: Context7, Playwright. GitHub Actions build.
- ESPRIT rules: Times 12 pt, 2.5 cm margins, "Fig."/"Tab." captions, x/N pagination, cover on the ESPRIT background, signed validation form, back cover.
- Ideas worth taking: PROJET.md as the single source of facts, a coherence-check skill, a journal skill (a running log of the internship).

### 3. INSAT (jawherkh + ahmedsilinii)
- Installer copies the skill to .claude / .opencode / .codex / .agents skills folders. Bash/apt only.
- Template: main.tex, chapters/, "preliminary pages/", assets/Logos, "INSAT Report Notes.pdf", PageDeGarde_English + LastPage (.docx/.pdf).
- Weakness: the cover is a static PDF converted from Word, not generated in LaTeX.

## B. LaTeX templates by school (no agent)

| School | Source |
|---|---|
| ESSAI (Carthage), FR+EN, poster, stage | [inestej/TemplatesLatexESSAI](https://github.com/inestej/TemplatesLatexESSAI) · [Overleaf](https://www.overleaf.com/latex/templates/templates-latex-essai/pqhzhnrzqqdx) |
| INSAT | [ahmedsilinii/INSAT-PFE-Report-Template](https://github.com/ahmedsilinii/INSAT-PFE-Report-Template) |
| ESPRIT | [zied-snoussi/pfe-esprit-template](https://github.com/zied-snoussi/pfe-esprit-template) · [Word model (slideshare)](https://www.slideshare.net/slideshow/modele-rapport-pfe-esprit-12248689/12248689) |
| ENIT, TIC department | [Overleaf ENIT TIC](https://www.overleaf.com/latex/templates/enit-tic-report-template/zttxvtcrmytf) |
| ENIS Sfax (~9 years old) | [Overleaf ENIS](https://www.overleaf.com/latex/templates/national-school-of-engineers-of-sfax-enis-report/xjrnfvzfxqrn) |
| ENET'Com Sfax | [Overleaf EnetCom](https://www.overleaf.com/latex/templates/enetcom-report-template-en/bxdbxhvcwxsk) |
| ISI (example report) | [AtriOmar/pfe-report](https://github.com/AtriOmar/pfe-report) |
| Generic | [moh4ndis/PFE-Report-Template-Latex](https://github.com/moh4ndis/PFE-Report-Template-Latex), [MarouaneElkamel/RapportPFE](https://github.com/MarouaneElkamel/RapportPFE) |

## C. Commercial
- [PFEPro](https://beta.pfepro.com/): "writing platform for Tunisian PFEs", claims templates for ENIT, ENSI, SUP'COM, EPT, INSAT and Polytechnique. It is a direct competitor; we have not checked its formats.

## D. Generic (non-Tunisian) thesis skills worth borrowing from
- [PHY041/claude-skill-write-academic-report](https://github.com/PHY041/claude-skill-write-academic-report): 40–100+ pages written with parallel subagents, a LaTeX compile step, and a cross-reference audit.
- [Shubin-Wei/academic-report-skill](https://github.com/Shubin-Wei/academic-report-skill): reads the rules first, outlines before writing, checks citations, audits the output.
- [olafBobryk/tu-skills](https://github.com/olafBobryk/tu-skills): one skill per university (TU/e, TU Delft). The same pattern applies to Tunisian schools.
- [neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills): a curated list of research skills.

## Gap (the opportunity)
No skill covers **multiple Tunisian schools**, **non-informatique fields** (mécanique, électrique, civil, industriel), or **generates every cover page in LaTeX**. Each existing one covers a single school or is generic, and all of them are informatique-centric.
