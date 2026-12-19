# SKILL PFE TUNISIA

**FR** · Un skill pour agents IA (Claude Code, Codex, Gemini CLI, Cursor…) qui rédige, reprend, corrige et vérifie
les rapports de PFE, stage et mémoire **au format exact de chaque établissement tunisien**, en LaTeX.

**EN** · An AI-agent skill that writes, revises and checks Tunisian graduation reports (PFE, internship, thesis)
**in the exact format of each Tunisian school**, in LaTeX.

## Contenu · What's inside
- **299 établissements** : page de garde, mise en page, règles, sources. · **299 schools**: cover, layout, rules, sources.
- **20 plans par spécialité** (informatique, IA, mécanique, civil, électrique, télécom, gestion…). · **20 chapter plans** by field.
- **Classe LaTeX `tnpfe`** + tableaux et diagrammes prêts (backlog, AMDEC, GRAFCET, Gantt…). · LaTeX class + ready-made tables and diagrams.
- **Règles d'écriture** des rapports tunisiens, vérifiées par `pfe.py lint`. · Writing rules, checked automatically.
- **Recherche complète avec URLs** dans `skill/pfe-tunisie/reference/sources/`. · Full research with URLs.

## Démarrage · Quick start
```bash
python install.py                                   # installe le skill · installs the skill
python skill/pfe-tunisie/scripts/pfe.py ecoles insat
python skill/pfe-tunisie/scripts/pfe.py init exemples/insat-ingenieur.json mon-rapport
python skill/pfe-tunisie/scripts/pfe.py build mon-rapport
```
Puis dans votre agent · Then in your agent: *« Aide-moi à rédiger mon rapport de PFE »*.

Compilation : [Tectonic](https://tectonic-typesetting.github.io), MiKTeX/TeX Live (XeLaTeX) ou Overleaf (XeLaTeX).
Les logos ne sont pas fournis : les déposer dans `images/logos/`. · Logos are not included: drop them in `images/logos/`.
