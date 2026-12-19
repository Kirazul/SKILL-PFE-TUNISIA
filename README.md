# SKILL PFE TUNISIA

**FR** · Un skill pour agents IA qui rédige, reprend, corrige et vérifie les rapports de PFE, stage et mémoire
**au format exact de chaque établissement tunisien** (299 publics et privés), en LaTeX.

**EN** · An AI-agent skill that writes, revises and checks Tunisian graduation reports (PFE, internship, thesis)
**in the exact format of each Tunisian institution** (299 public and private), in LaTeX.

## Installation · Install

| Agent | Commande · Command |
|---|---|
| **Claude Code** | `/plugin install pfe-tunisie --marketplace Kirazul/SKILL-PFE-TUNISIA` |
| **Tous les agents** · All agents (Codex, Gemini CLI, Cursor, opencode, Copilot…) | `npx skills add Kirazul/SKILL-PFE-TUNISIA` |
| **Manuel** · Manual | `git clone https://github.com/Kirazul/SKILL-PFE-TUNISIA && python SKILL-PFE-TUNISIA/install.py` |

Ou donnez simplement le lien du dépôt à votre agent : il lit `AGENTS.md` et sait quoi faire.
Or just give your agent the repo link: it reads `AGENTS.md` and knows what to do.

Puis · Then: *« Aide-moi à rédiger mon rapport de PFE »* / *"Help me write my graduation report"*.

Tout s'installe automatiquement (LaTeX, biber, paquets Python), sous Windows, macOS et Linux.
Everything installs itself (LaTeX, biber, Python packages) on Windows, macOS and Linux.

## Contenu · What's inside
- **299 établissements** : page de garde, mise en page, règles, sources · **299 institutions**: cover, layout, rules, sources.
- **20 plans par spécialité** (informatique, IA, mécanique, civil, électrique, télécom, gestion…) · **20 chapter plans**.
- **Classe LaTeX `tnpfe`**, tableaux et diagrammes prêts, diapositives de soutenance · LaTeX class, tables, diagrams, defence slides.
- **Règles d'écriture et vérification automatique** (`pfe.py verifier`) · Writing rules and automatic checks.
- **Recherche complète avec URLs** : `skills/pfe-tunisie/reference/sources/` · Full research with sources.

## Sans agent · Without an agent
```bash
python skills/pfe-tunisie/scripts/pfe.py doctor
python skills/pfe-tunisie/scripts/pfe.py init exemples/insat-ingenieur.json mon-rapport
python skills/pfe-tunisie/scripts/pfe.py build mon-rapport
```
Le rapport se compile aussi sur Overleaf (XeLaTeX). · Reports also compile on Overleaf (XeLaTeX).

*Les logos appartiennent à leurs établissements ; ils sont fournis pour l'usage des étudiants dans leurs rapports.*
*Logos belong to their institutions; they are provided for students' use in their reports.*
