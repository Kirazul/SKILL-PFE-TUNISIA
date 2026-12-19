# PFE Tunisie — le skill IA pour des rapports de PFE parfaits

Un skill pour agents IA (Claude Code, Codex, Gemini CLI, Cursor, opencode, Antigravity…) qui **rédige, reprend,
corrige et vérifie** les rapports de PFE, PFA, stage et mémoire de **tous les établissements tunisiens**, en
LaTeX, au format exact de chaque école.

## Ce qu'il contient
- **97 établissements** (écoles d'ingénieurs, ISET, instituts, facultés, écoles privées) avec, pour chacun :
  noms officiels FR/AR, université, page de garde (ordre des blocs, libellés exacts, codes, décor), mise en page,
  pages liminaires, style bibliographique, seuil de plagiat, règles de dépôt, **sources** et **niveau de
  certitude** (26 vérifiés sur une page de garde réelle, 19 partiels, 52 déduits).
- **Une classe LaTeX `tnpfe`** pilotée par données : marges, interligne, numérotation, en-têtes, légendes,
  moteur de pages de garde (7 en-têtes × 7 styles de titre × ordre libre des blocs × codes × cadres/bandes,
  mode ESPRIT à fond graphique, mode « PDF officiel »), page de validation, déclaration de non-plagiat,
  4e de couverture trilingue (arabe, français, anglais).
- **20 plans de chapitres** par spécialité, tirés de rapports réels : logiciel (Scrum, 2TUP), data/IA (CRISP-DM),
  BI, réseaux/cyber, mécanique, industriel (Lean/DMAIC), maintenance (AMDEC), génie civil (BAEL), énergétique,
  procédés, automatisme, électrotechnique, photovoltaïque, embarqué, télécom, FPGA, gestion, humanités.
- **Tableaux et diagrammes tunisiens prêts** : backlog, fiche CU, CdCF, matrice de décision, AMDEC, table E/S,
  bilan de puissance, bilan de liaison, métré, ferraillage ; bête à cornes, pieuvre, SADT, FAST, Ishikawa,
  GRAFCET, Scrum, CRISP-DM, cycle en V, 2TUP, DMAIC, Gantt.
- **Un guide de rédaction** : formulations réelles des rapports tunisiens + **liste noire anti-IA** vérifiée
  automatiquement.
- **`pfe.py`** : `ecoles`, `plans`, `init`, `build`, `apercu`, `lint`, `manquants`, `verifier`, `importer`, `logos`.

## Démarrage
```
python install.py                       # installe le skill pour vos agents
```
Puis, dans votre agent : « Aide-moi à rédiger mon rapport de PFE (INSAT, génie logiciel) ».

Sans agent :
```
python skill/pfe-tunisie/scripts/pfe.py ecoles insat
python skill/pfe-tunisie/scripts/pfe.py init exemples/insat-ingenieur.json mon-rapport
python skill/pfe-tunisie/scripts/pfe.py build mon-rapport
```
Compilation : [Tectonic](https://tectonic-typesetting.github.io) (recommandé, un seul fichier), MiKTeX/TeX Live
(XeLaTeX), ou Overleaf (Menu → Compilateur → XeLaTeX).

## Recherche
`skill/pfe-tunisie/reference/sources/` contient la recherche brute avec toutes les URLs : guides officiels,
rapports réels par spécialité, pages de garde de 67 établissements, skills existants.
