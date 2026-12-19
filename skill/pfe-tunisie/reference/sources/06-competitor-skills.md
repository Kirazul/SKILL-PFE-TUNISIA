# 06 — Competitor skills: the checklist we must beat

Research date: 2026-12-19. All sources were read from the repos and gists themselves (cloned or fetched raw), not from READMEs alone, except where noted.

| # | Project | Scope | Format | Size |
|---|---|---|---|---|
| A | `sinfoo/PFA-Designer` (skill `rapport-pfa-elite-designer`) | Tunisian PFA/PFE, built from the repo in cwd | XeLaTeX + 3 Python/bash scripts + 7 reference docs + compiling template | about 70 KB |
| B | `zied-snoussi/pfe-esprit-template` | ESPRIT PFE, every deliverable (report, cahier des charges, UML, slides, journal, design thinking) | Template repo + CLAUDE.md + 4 path-scoped rules + 8 skills + MCP + CI | about 50 KB of instructions plus generators |
| C | gist `jawherkh/52787520…` (`insat-pfe-report`) | INSAT PFE, build and toolchain only | pdfLaTeX + biber, wraps `ahmedsilinii/INSAT-PFE-Report-Template` | 18 KB |
| D | `PHY041/claude-skill-write-academic-report` | Generic 40–100+ page FYP/thesis (English) | LaTeX (Tectonic) + parallel subagent "waves" + citation checker | 168 KB |
| E | `Shubin-Wei/academic-report-skill` (academic-skills v2.1.0) | Chinese and English academic reports, theses, manuscripts + sibling `academic-ppt` | Word or LaTeX, 11 scripts, evals harness, tests | about 240 KB for the report skill alone |
| F | `santifs/thesis-writing-skill` | Generic empirical thesis/TFG/TFM | Prose guidance only | 27 KB |
| G | `olafBobryk/tu-skills` (`tue-academic-writing`, `tu-course-setup`, `tu-slide-study-tutor`) | TU/e and TU Delft student writing + LMS course sync | Prose guidance + LaTeX/Overleaf workflow | skimmed |
| H | `mohamedbouaidoun/rapportensias-skill` | ENSIAS (Morocco) PFE/PFA/stage | XeLaTeX + official `rapportENSIAS.cls` | 6 KB SKILL |
| I | `Israe-Tchich/generateur-rapport-pfe` | ENSA Oujda (Morocco), Streamlit app, not an agent skill | Groq llama3-8b + canned fallback text → docx/pdf/tex | toy |
| J | agensi.io "pfe starter" (by iheb lassoued) | PFE coaching via MCP, explicitly does **not** write prose | Mermaid/PlantUML, Gantt, journal.md | marketplace page only |

Search results: no other public Tunisian PFE agent skill was found beyond A, B, C. Templates without skills exist (ENIT TIC Overleaf template, ESSAI template by inestej, ISI El Manar, ENET'Com, ITBS). Those are raw material, not competitors.

---

## (a) Per-project analysis

### A. sinfoo/PFA-Designer — `rapport-pfa-elite-designer` (the strongest direct competitor)

**Architecture**
- `SKILL.md` (7 KB): hard rules, an 8-step workflow, a defaults table and a file map.
- `reference/`: `structure.md`, `front-matter-fr.md`, `humanized-writing.md` (11 KB, the crown jewel), `analysis-playbook.md`, `design-system.md`, `diagrams.md`, `evaluation.md`.
- `template/`: `main.tex`, `meta.tex` (the only identity file), `preamble.tex`, `cover.tex`, `references.bib`, and `sections/00-acronymes … 99-annexes` (numbered for ordering). It compiles as-is.
- `scripts/`: `analyze_repo.py` (read-only fact extractor that outputs JSON), `lint_report.py` (12 KB linter), `build.sh` (latexmk, falling back to Tectonic).
- Research base it claims: about 9 real Tunisian reports and 5 templates and guides (INSAT GL 2014/15, ISI El Manar, EPMPT/Tunisie Télécom, ISIMed, ISET Charguia, ISTLS, ENSIT, FST Fès, ESPRIT PFE template, ENIT TIC, ENET'Com, ITBS, FSGF guide, ISEAHM 2025/26, SupCom charter).
- Its limits are stated honestly: "no public ESPRIT PFA grid, no INSAT/ENIT margin rules and no real PFA report were found."

**Hard rules (near verbatim)**
1. **School template wins.** It asks once: « Ton école/encadrant impose-t-il un modèle (marges, police, page de garde, nombre de pages) ? » If the answer is yes, it adapts `template/`.
2. **Never fabricate.** No invented metrics, users, company names, supervisors, dates, test results, citations or URLs. Anything unknown gets a `[À COMPLÉTER : …]` marker and goes on the list in the final handoff. Personal sections (dédicace, remerciements, vécu, difficultés réelles) are drafted from the student's answers.
3. **Originality.** Every borrowed idea, figure or definition gets a numbered citation and a source line under the figure. No copy-paste from other reports, from templates' example text, or from papers.
4. **Disclosure.** It tells the user once that schools restrict AI help and that the student must be able to explain every page. It adds **no detector-evasion tricks** (character swaps, hidden text, paraphrase spinners): "they are misconduct and make the text worse".

**Workflow**
1. **Recon (read-only).** `analyze_repo.py <dir> > facts.json`, then it reads the flagged files: README, entrypoints, schema/models, routes, tests, CI, Docker.
2. **Interview.** One batch of at most 8 questions: school, year and class, authors, supervisors (academic and professional), host company or none, problem and motivation in the student's words, 2–3 real difficulties and how they were solved, what was personally built vs reused, methodology really used (Scrum/Kanban/none), defense date, résumé language (FR/EN/AR), any imposed template. It skips whatever the repo already answers.
3. **Pick the chapter plan** by project type (web, mobile, ML/data, IoT, network/DevOps, industrial, civil/mech) and set the page budget (PFA 35–60 body pages by default; the school limit wins).
4. **Scaffold.** Copies `template/` to `<project>/rapport/`, never inside source dirs that ship.
5. **Diagrams from real code:** use-case, architecture, class/ER from the actual models, 2–3 sequence diagrams, deployment, and a Gantt chart from git and sprints. Screenshots come from the user or from running the app (the `run` skill or Playwright); otherwise a captioned `[CAPTURE À INSÉRER]` placeholder.
6. **Write** chapter by chapter, with an intro and a conclusion per chapter, applying the humanized-writing 4-step method to each chapter.
   - **6b. Humanize pass with "no new facts".** It snapshots `rapport/sections` to `.rapport-pre-humanize/`, rewrites, then runs `lint_report.py --facts-diff`. A number, URL or citation **added** by the rewrite is an ERROR. Lost facts and new proper names are warnings.
7. **Build + QA.** `build.sh`, then `lint_report.py`. It renders 6–8 pages to PNG and looks at them (cover, TOC, chapter opener, a figure page, a table page, the bibliography), fixes, and rebuilds.
8. **Handoff.** PDF and `.tex` paths, the list of `[À COMPLÉTER]` items, claims to double-check, and defense-prep questions. It commits only if asked.

**Defaults table**
- A4, margins 2.5 cm, header and footer 10 pt.
- Body in TeX Gyre Termes 12 pt (Times-like), spacing 1.5, justified, microtype.
- Headings in TeX Gyre Heros (sans), one accent colour, at most 3 numbered levels, TOC depth 2.
- Front matter in roman numerals: cover → dédicace → remerciements → résumé/abstract → TOC → figures → tables → abréviations.
- Body: Introduction générale (1–2 p.) → 4–5 chapters (each with an intro box, sections and a conclusion) → Conclusion générale + perspectives (1–2 p.) → Bibliographie/Webographie → Annexes (at most 1/3 of the total).
- Captions: figures below, tables above, plus a source line.
- Résumé FR 150–250 words + EN abstract, 3–5 keywords each.
- References: IEEE numbered via biblatex/biber, optionally split into Bibliographie and Webographie. Web entries include a date consulted.

**structure.md: chapter plans by project type**
- **Common spine:** Context → Analysis → Design → Realisation (+ Tests).
- **Web/SaaS:**
  - Ch1, Contexte général et étude préalable: organisation, existing solutions and their critique, a benchmark table (criteria × solutions), the problem, the proposed solution, the methodology (Scrum roles, events, artefacts and sprint length, or 2TUP/Kanban) and a Gantt chart.
  - Ch2, Analyse et spécification: actors, functional needs and NFRs, a global use-case diagram plus 4–8 textual use cases (pre/post-conditions, nominal and alternative scenarios), a product backlog table (ID, user story, priority, estimate) and a sprint plan.
  - Ch3, Conception: logical and physical architecture, deployment, class/ER, 2–4 sequence diagrams, DB schema, an API endpoint table, UI mock-ups and the justified tech choices.
  - Ch4, Réalisation: an environment table, the stack with logos, and one section per sprint (goal → built → screenshots → code excerpt of at most 15 lines → review/retro), plus CI/CD.
  - Ch5, Tests et validation: unit, integration, E2E, performance and security, with real numbers, coverage and bugs found.
- **Mobile:** adds a navigation map, UI flows and the offline/sync strategy; permissions; emulator and real-device tests; a store build.
- **ML/data (CRISP-DM):** étude préalable → état de l'art → data understanding and preparation (EDA, cleaning, features, **leakage guard**) → modelling and evaluation (baseline, metrics, confusion matrix, error analysis, ablation) → deployment (API, monitoring).
- **IoT/embedded:** hardware block diagram, component table, **power budget**, firmware layers, MQTT/BLE, state machines, schematics/PCB, measured vs expected values.
- **Network/DevOps:** topology, addressing plan, configs in an annex, pipeline stages, load and failover tests.
- **Industrial (Lean/DMAIC):** QQOQCP, SIPOC, VSM, Ishikawa, Pareto. **Civil/mech:** analyse fonctionnelle, calcul and simulation.
- **What the jury expects:** Ch1 ends with a clear problem statement and a justified solution choice ("not a catalogue"). Ch2 must be **traceable**: need → use case → backlog item → test. Ch3 diagrams match the code. Ch4 shows the personal contribution and names reused parts as reused. The conclusion mirrors the intro objectives. Every annex is cited in the body.
- **Page budgets:** PFA 35–60; PFE 55–90 plus annexes (FSGF cap 60; ESPRIT about 20–25 pp per chapter). Typical reports have 20–70 figures, 3–18 tables and 6–27 references (mostly web).

**front-matter-fr.md: patterns, not text to copy**
- "Do not reuse the stock phrases verbatim — every Tunisian report starts « Je tiens à exprimer mes sincères remerciements… » and that sameness is exactly what reads as generic."
- **Cover:** République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique / Université / École · logos left and right · nature of the document · diploma line · title and subtitle · Réalisé par / Encadré par (academic, plus professional if there is a company) · company logo · jury block for a PFE (Président, Rapporteur, Encadrants) · Année universitaire.
- **Dédicace:** 2–5 lines, right-aligned, italic. Who it is for plus **one concrete reason each**. Weak vs better examples are given; it asks for the real people and one real detail.
- **Remerciements:** 150–250 words. Order: encadrant académique → encadrant pro/host team → jury → teachers/department/teammates → family. Thank only people who really helped, and say **what** they did, not « pour sa disponibilité » alone. Use « je » unless it is a team. No religious or formulaic lines unless the student wants them. At most one page.
- **Résumé/Abstract:** 5 beats: contexte → problème → ce qui a été fait → résultat (one real number) → portée. The abstract is a faithful English version, not a word-for-word translation. Avoid « Ce travail s'inscrit dans le cadre de… »; start on the problem.
- **Introduction générale:** written **last**, 4 paragraphs: broad context (≥1 sourced fact, avoid « à l'ère du numérique ») → precise problem (who suffers, how, evidence) → objective and approach → plan in the future tense, one clause per chapter. It contains no results.
- **Chapter intro and conclusion:** 0.3–0.5 p each. The conclusion gives a one-sentence verdict plus a hand-off (« Ces besoins étant fixés, le chapitre suivant en dérive l'architecture. »).
- **Conclusion générale:** recap against the intro objectives (done / partly / not done, honestly) → difficulties and what they taught → specific limits → 2–3 ranked, feasible perspectives. No new results, no sales pitch.
- **Acronyms:** every acronym used ≥2 times, also defined at first use.

**analysis-playbook.md: fact → where to look → which chapter.** A table covers name and purpose, stack and versions, architecture, data model, API surface, actors and roles (guards, middleware), features, non-functional requirements (JWT, rate limits, validation, caching, i18n, a11y), tests (run them if safe), CI/CD, chronology (`git log`), size (LOC), third-party services (from env var names, **never values**), UI tokens, and known gaps (TODO/FIXME → limits and perspectives).
- **Sprint reconstruction:** groups commits into 2-week windows and derives sprint goals, then **asks the user to confirm**. If the team did not use Scrum, it writes « développement itératif par modules » instead of inventing ceremonies.
- **Numbers it may state only if measured:** tests, coverage, build time, Lighthouse, latency, dataset size, accuracy.
- **Monorepo or many projects in cwd:** asks which one; does not guess.

**design-system.md**
- Margins 2.5 cm (3 cm inner / 2 cm outer for twoside).
- Chapter opener: 54 pt accent number + 24 pt sans title + accent rule.
- Running header: "n. Chapter title" (≤40 chars) on the left, year on the right. Footer: author on the left, page in the accent colour on the right.
- **One accent colour** chosen by domain: navy 1F4E79 by default, teal 0F6B5C for data/ML, bordeaux 7A1F3D for law/management, amber B45309 for industrial, indigo 2B2D8F for telecom. Never more than one. Diagrams reuse the accent and its tints.
- Components: `cadre` and `definition` callouts (at most one per page), `\chapterintro{}`.
- Figures: vector, width 0.7–0.9 of the line, sentence-style captions, `\source{}`, referenced via `\cref` before they appear.
- Tables: booktabs, at most 6 columns, numbers right-aligned.
- Code: at most 15 lines in 8.5 pt mono, only to illustrate a design decision.
- Gantt via pgfgantt.
- French typography: the non-breaking spaces are left to babel; « 1 000 », decimal comma, « 12 % », 1^er / 2^e, sentence-case titles, ’ apostrophes, « » quotes, « Figure 2.3 » in captions but « la figure 2.3 » in running text.
- Variants: a Word version via the `docx` skill when the school requires Word, and a twoside variant.

**diagrams.md**
- Every diagram must be derivable from the repo, with **at most 12 nodes** (split otherwise). TikZ by default, matplotlib for data charts, pgfgantt for the Gantt.
- It gives a TikZ starter style (`blk`, `flow`, layers via `fit` with a dashed accent box, arrows labelled with the protocol).
- Figure checklist: numbered caption below; referenced before it appears; ≥8 pt text at print size; source line; **an "alt-style" sentence in the text saying what to notice**; same palette; vector or ≥200 dpi.
- It checks tool availability and does not install tools without asking.

**evaluation.md:** the jury grid, a QA checklist and defense prep. See (d). Defense prep means 10–15 questions generated from the project itself (why this stack vs X, auth, what breaks at 10× load, what would you redo, what did *you* write, testing, the data model, deployment, biggest bug, what's missing), plus a slide outline of 15–25 slides for 20–30 min and a live demo with a recorded fallback.

**Scripts**
- `analyze_repo.py`
  - Walks the tree, skipping `.git`, `node_modules`, dist/build, `.next`, venv, target, vendor, coverage and `rapport`.
  - Collects language file counts and LOC, manifests (package.json, requirements, pyproject, pom, gradle, pubspec, go.mod, Cargo, composer, Gemfile, Dockerfile, compose, platformio.ini; first 1500 chars each), CI files, test files, regex-sniffed routes (Spring `@GetMapping`, Express `.get('`, Flask/FastAPI `@app.get`, Django `path(`, Laravel `Route::`; at most 80) and models (SQLAlchemy/Django, Prisma `model X {`, `@Entity`, Mongoose Schema; at most 60), top dirs, **env file names only**, the README head, git stats (commit count, first/last date, top 8 authors, commits per month, last 25 subjects) and `git grep TODO|FIXME`.
- `lint_report.py`. Usage: `[--max-pages N] [--json] [--facts-diff <before>]`. It exits 1 on ERROR. Checks:
  - Placeholders: `[À COMPLÉTER`, `[CAPTURE À INSÉRER`, `[SOURCE À TROUVER`, TODO, and template stubs (WARN).
  - A `fig:`/`tab:` label that is never referenced (ERROR); figures without a label (WARN).
  - A citation with no bib entry (ERROR); no citations at all, or fewer than 6 bib entries (WARN).
  - 21 cliché regexes (FR plus English leaks such as delve, tapestry, seamless).
  - 12 humanizer-derived structural regexes (see (c)).
  - Counted tics: « En résumé/En conclusion » ≥3; copulas avoided (constitue/représente/sert de/se positionne comme) ≥5; forced triplets "a, b et c" ≥ max(6, words/400); em-dashes `---` or ` -- ` ≥ max(4, words/800); `\textbf` > max(8, words/150); `\item \textbf{Label} :` lists ≥4.
  - **Per file:** 3 sentences in a row starting with the same word; 3 consecutive long paragraphs with the same 2-word opener; **flat rhythm**, meaning a sentence-length standard deviation below 6 when the file has more than 30 sentences; title-case headings; **a first sentence that repeats the heading**. It also counts tells per file so the worst chapter gets rewritten first.
  - French typography: straight quotes "…", curly English quotes “ ”, `...` instead of `\ldots`.
  - Empty sections.
  - Page count via pymupdf against `--max-pages` (ERROR).
  - `--facts-diff`: numbers, citations and URLs added are ERRORs; proper names added and anything lost are WARNs.
- `build.sh`: `latexmk -xelatex -interaction=nonstopmode -file-line-error`, falling back to `tectonic`. It greps `file:line:` and `! ` errors (first 20) and the count of overfull hboxes.

**Template details worth copying:**
- `meta.tex` is the single identity file (`\RTitle`, `\RSubtitle`, `\RKind`, `\RDiploma`, `\RSpecialty`, `\RClass`, `\RYear`, `\RAuthors`, `\RSupervisors`, `\RSchool`, `\RUniversity`, `\RMinistry`, `\RLogoLeft/Right`, `\RAccent`).
- The cover **skips missing logo files automatically** (`\IfFileExists`).
- widow/club penalties are set to 10000; `emptypage`, `cleveref` with `nameinlink`, and `\source{}`, `\chapterintro{}`, `\figurefile{}` helpers.

**Strengths**
- The best French anti-AI-tell catalogue in existence, with a lint that enforces it per file.
- The facts-diff guard on the humanize pass.
- Repo-to-report fact extraction; per-project-type chapter plans; Tunisian research grounding.
- Honest disclosure; a visual QA step; defense questions generated from the project.

**Weaknesses**
- Regex-only repo analysis (it admits this), with no AST or call graph.
- Diagrams are hand-written TikZ with no UML layout engine and no visual overlap check. There is no PlantUML/Mermaid/draw.io because none was installed on the author's machine.
- No school profiles: one generic design. ESPRIT's real cover, the validation form, « Fig. »/« Tab. », 1.15 spacing and x/N pagination are absent.
- No citation verification against CrossRef or OpenAlex (only "open the URL").
- No cahier des charges, no slides, no journal, no consistency check across deliverables.
- No Arabic résumé support (only mentioned), no parallel agents, no evals or tests.
- Lint regexes are naive on LaTeX (e.g. `plain_of` strips commands crudely). Page budget only via pymupdf. No overfull-box gating. No check for orphaned headings at a page bottom.
- Single-pass interview; no stop-and-confirm points for the outline.
- The defaults (1.5 spacing, sans headings, colour accent) differ from what many Tunisian schools impose (ESPRIT: 1.15, black).

---

### B. zied-snoussi/pfe-esprit-template (the broadest deliverable coverage)

**Architecture:** a full **template repository** (Use this template → private), not a portable skill.
- `PROJET.md` is the **single source of truth**: YAML front matter (projet, titre, etudiant, specialite, annee, entreprise, encadrants, debut, fin, duree_semaines, couleur_principale) plus sections for actors, stack, release split, the **ESPRIT milestone table** and measured results.
- `CLAUDE.md`: a deliverables → source → generate-command table, and "never hand-edit generated files (`*.drawio`, PNG, `.docx`, `.pptx`, `.pdf`): edit the source and regenerate".
- `.claude/rules/*.md` are **path-scoped rules** loaded via `paths:` front matter: `latex.md` (rapport/**), `redaction.md` (tex/md/contenu.py/journal), `diagrammes.md`, `presentation.md`.
- `.claude/skills/` has 8 skills: `pfe-init`, `pfe-rapport`, `pfe-diagrammes`, `pfe-design-thinking`, `pfe-cahier`, `pfe-presentation`, `pfe-coherence`, `pfe-journal`.
- `.claude/settings.json` **pre-allows** the build commands (build.sh, npm run diagrammes/figures, python generators, pdftoppm, git status/diff/log) and **denies Read of `.env` and `**/secrets/**`**.
- `.mcp.json`: **Context7** (up-to-date library docs for the state of the art and tech choices) and **Playwright** (screenshots of the app for chapter 5).
- Generators:
  - `diagrammes/_source/build_diagrams.py` + `drawio.py` helpers produce `.drawio` files, rendered to PNG by `render.js` (playwright-core driving Chrome via viewer.diagrams.net).
  - `rapport/figures/_source/diagrams.js` produces Excalidraw sketch figures (architecture, CI/CD).
  - `design-thinking/_source/*.js` produces the brainstorm board and the low-fi prototype (Excalidraw, also editable in Obsidian).
  - `cahier/build_cahier_docx.py` turns Markdown into Word with a TOC and the UML diagrams inserted.
  - `presentation/contenu.py` (SLIDES list) + `build_deck.py` (python-pptx, slide types: titre, plan, section, puces, image, cartes, chiffres, frise, fin).
  - `scripts/export-pdf.ps1` exports via Word/PowerPoint COM; LibreOffice is the alternative.
  - `scripts/build-all.sh/.ps1` regenerates everything.
- **GitHub Actions** compile the report (xu-cheng/latex-action, XeLaTeX), **fail on `^!` or undefined Reference/Citation in main.log**, also build the docx and pptx, and upload artifacts.
- VS Code LaTeX Workshop is recommended.

**ESPRIT-specific facts it encodes** (from the « note pédagogique »)
- Times New Roman 12 pt (TeX Gyre Termes fallback, loaded by file name `times.ttf`/`timesbd.ttf` to avoid fake bold-italic).
- **Interligne 1.15**, justified, **alinéa 0.5 cm**, parskip 4pt, margins 2.5 cm.
- Titles bold and numbered 1 / 1.1 / 1.1.1, chapters centred as « Chapitre N », appendices as « Annexe A ».
- **Captions « Fig. 1.1 » / « Tab. 1.1 »**, cited in the text.
- **Pagination « x/N » bottom right** (lastpage) in the body, plain roman numerals in the front matter.
- Intro and conclusion in every chapter; **no code in the body** (annexes only).
- « Bibliographie et netographie », plainnat with natbib `numbers,sort&compress`, plus `\nocite{*}`.
- **About 40 pages excluding annexes**; résumé and abstract say the same thing (≈10 lines) **on one page**.
- Official pages:
  - **page de garde** on the official Word-template background image, with fields at absolute coordinates. Shorten `\titrerapport` rather than move the coordinates.
  - **formulaire de validation du dépôt** right after the cover. A blank PDF is included, and `formulaire-validation-signe.pdf` replaces it automatically when present.
  - **quatrième de couverture** as the last page, with the résumé/abstract just before it.
- Order: garde → validation → dédicace → remerciements → TOC → LoF → LoT → abréviations → intro → ch1–6 → conclusion → biblio → annexes A–E → résumé/abstract → 4e de couverture.
- The ESPRIT 26-week calendar: wk 3 plan de travail validé; wk 6 bilan début; wk 9 1re restitution; wk 13–14 visite mi-parcours; wk 15 bilan milieu; wk 18 **Version 0 du rapport**; wk 21 2e restitution + expert; wk 23 bilan fin; wk 26 version finale (no `\todo`). **A weekly journal de bord is required.**
- The title is « validé de façon tripartite avant le début du stage ».
- Default chapter plan: Intro → 1 Contexte (organisme, existant + critique, problématique, solution, méthodologie, Gantt) → 2 État de l'art (definitions in `definition` boxes, comparison table, justified tech choices) → 3 Besoins (recueil, acteurs, BF, **règles de gestion RG-xx**, BNF, use cases, backlog extract, **état de réalisation des exigences**) → 4 Conception (architecture, security, classes, sequences, activities, states, **ADR table**) → 5 Réalisation (environment, Sprint 0, per release: backlog, screenshots, **difficultés et solutions**; real planning and deviations) → 6 Tests et déploiement (strategy, measured results, **évaluation des objectifs avant/après**, CI/CD, deployment, supervision) → Conclusion → Annexes A planning, B code/config, C design thinking, D extra captures, E full backlog.

**Rules (verbatim-ish)**
- **latex.md**
  - XeLaTeX only (fontspec + **polyglossia**); no inputenc, fontenc or babel.
  - Personal info comes **only** from `config/infos.tex` macros (`\etudiant`, `\entreprise`, `\nomprojet`…), never hard-coded.
  - Do not bypass the layout locally (no negative `\vspace`, no `\small` on whole paragraphs).
  - `\insererfigure[w]{path}{caption}{label}`: **a missing file renders a red "Figure à produire" frame**, so writing can start before the figure exists.
  - `\insererfigurepaysage` uses afterpage + landscape without floats, so text keeps filling the current page. Do not call it just before a longtable.
  - Code goes in annexes only, in lstlisting with a UTF-8 `literate` table for accents.
  - **No `\todo` in an `l` table column**: write `\textit{à mesurer}` in the cell and one `\todo` under the table.
  - Captures go in `figures/captures/` as kebab-case PNG.
  - booktabs/tabularx, longtable beyond half a page, **caption above tables**.
  - Label prefixes `fig:`, `tab:`, `ch:`, `annexe:`, and **every label referenced at least once**.
  - `\todo{}` is red, `\afficherfalse` turns it off for the final version, and the final version has no `\todo` left (grep).
  - Every chapter file starts with `% !TEX root = ../main.tex`.
  - After every change: build, then check `main.log` for no `!`, no undefined Reference, and review the Overfull hbox lines.
  - The known-harmless warning "Infinite glue shrinkage… longtable" is documented.
  - **Two parallel compilations corrupt main.aux**: copy to a temp dir to compile in parallel.
  - `\texttt` is redefined with expl3 to allow breaks after `. / - _ :` (stops identifiers overflowing the margin), xurl breaks URLs after every letter, and emergencystretch is 2em.
- **redaction.md**
  - Short sentences (one idea each), active voice, « Nous » throughout.
  - Every acronym expanded at first use and listed alphabetically in abreviations.tex.
  - **English terms in italics** (`\textit{pull request}`) except product and technology names.
  - French typography via polyglossia: guillemets « … » (not `\og`/`\fg`, which do not exist with polyglossia), « 1 500 », « 84 % ».
  - No superlatives or unverifiable claims (« révolutionnaire », « le meilleur »).
  - **No invented number: an unmeasured result stays `\todo{}`.**
  - Each chapter has `\section*{Introduction}` and `\section*{Conclusion}` (with the transition); figures and tables are cited before they appear.
  - Every `\cite` has a bib entry, **with a consultation date for websites**.
  - Confidentiality: no client names, internal figures or code without the company's consent.
- **diagrammes.md**
  - Naming `NN-type-sujet`.
  - **Correct UML:** `«include»` points to the included case and `«extend»` to the base case; **multiplicities on all associations**; numbered sequence messages; `alt`/`opt`/`loop` fragments with guards in brackets; state diagrams with initial and final states.
  - **Colour code: blue = project element, grey = reused existing, orange = what the internship adds**, plus a legend.
  - French labels, **infinitive verbs** for use cases and actions.
  - **Always open the produced PNG** and fix arrows crossing boxes, overlapping labels, cut text and overlapping boxes, by adjusting coordinates, waypoints (`points=`) or anchors (exitX/entryX).
  - A new diagram must be inserted in the report and captioned in the cahier.
- **presentation.md**
  - One idea per slide; **title = message** (« Le verrou optimiste évite la double réservation »), not a topic.
  - 3–5 bullets of fewer than 12 words; no paragraphs.
  - About 1 slide per minute (ESPRIT defense 20–25 min → 18–25 slides, demo excluded).
  - Same numbers, names and diagrams as the report.
  - Export to PDF and look at every page.

**Skills**
- **pfe-init:** asks once for name, specialty/option, year, cover specialty, company, supervisor (name and role), academic supervisor, dates, title and short name, 3–6 sentences on the subject, and a main colour (hex or the company logo's colour). It updates PROJET.md → infos.tex → preamble colour → cahier front matter → presentation META → docx colour, in that order. It keeps the MediBook **structure** but replaces the text, adding `\todo{}` where information is missing. It adapts or removes diagrams, regenerates and verifies visually, then runs `/pfe-coherence`. Cleanup: `grep -rni "medibook\|nova solutions"` must return nothing, and it reminds the student to make the repo private.
- **pfe-rapport:**
  - Reads PROJET.md, infos.tex and the target chapter, plus the cahier (ch3), the diagram sources (ch4) and the journal (ch5).
  - Content table per chapter.
  - "Difficultés et solutions": problem → cause → solution → result. "This is what the jury reads to judge the student's contribution."
  - « État de réalisation » and « Évaluation des objectifs »: never an estimated value; anything unmeasured stays « à mesurer ».
  - Paragraphs of 3–6 sentences; no list without an introductory sentence.
  - Compile; Overfull → rephrase; render pages with `pdftoppm -r 60` and look at them.
  - Review mode: ranked remarks (ESPRIT structure, coherence with PROJET.md, clarity, typography, uncited figures, undefined acronyms, `\todo` left); proposes fixes and applies only the ones the student validates.
- **pfe-diagrammes:** draw.io helper API (actor, usecase, boundary, klass, lifeline, activation, msg sync/async/return, self_msg, frame, lane, decision, state, node, artifact, note, edge with points); render, **open the PNG**, iterate. Troubleshooting covers the CHROME env var and the network access viewer.diagrams.net/unpkg needs.
- **pfe-design-thinking:**
  - Brainstorm board: a central idea plus 8–10 clusters of 4–6 two-line post-its on themes (problem, users, goals and KPIs, features, technical leads, UX, risks, competition, success measure, bonus). **Ideas must come from the student: never present invented ideas as "from the session".**
  - Low-fi prototype: phone and web frames, screen codes A1/B1/C1, rows A = main user journey with flow arrows, B = back-office, C = admin, **plus one error case**.
  - Personas and empathy maps.
  - Inserted in annex C, cited in ch1 and ch5.
- **pfe-cahier:**
  - Markdown with front matter (projet, version, date, statut, pied).
  - Requirements numbered **EF-NN / ENF-NN, MoSCoW priority, one testable sentence each**.
  - **Never renumber an existing requirement; append** (the report and tests reference them).
  - **Bump `version` on every send to the supervisors.**
  - `<!-- diagrammes -->` auto-inserts all the PNGs.
  - Afterwards, update ch3 and PROJET.md and run `/pfe-coherence`.
- **pfe-coherence:**
  - PROJET.md is the reference; if it looks outdated itself, ask the student.
  - Extracts facts per source: identity, technologies, actors, requirements, planning, numbers.
  - Systematic checks: no trace of the example project; no hard-coded names instead of macros; every PNG used and every `\insererfigure` file present; **actors table ↔ use-case diagram both ways**; FR résumé ≡ EN abstract; `\todo` list.
  - Output table: *fait · valeur de référence · source divergente (fichier:ligne) · correction proposée*. Applies validated fixes and regenerates dependants.
- **pfe-journal:** weekly `journal/AAAA-MM-JJ.md` (the Monday's date), front matter (semaine, du, au, sprint), sections Travail réalisé / Difficultés et solutions / Apprentissages / Prochaine semaine / Jalons ESPRIT. It can pull `git log --since="7 days ago" --author=`. At the end of a sprint it proposes porting the content into ch5.
- **pfe-presentation:** run-of-show per deadline (1re restitution 10–15 min; 2e restitution 15–20 min; defense 20–25 min with demo, tests and measured results); takes facts from PROJET.md and existing figures, with **no new number or diagram contradicting the report**; speaker notes on request; renders a PDF contact sheet and checks for overflow, tiny images and a leftover « Image à produire » frame. It can use the company's PowerPoint template.

**Strengths**
- Covers the **whole PFE lifecycle**: report, cahier, UML, sketches, design thinking, slides, journal, coherence, CI.
- A single source of truth plus a coherence audit.
- Real official ESPRIT pages and rules.
- Programmatic diagrams with a mandatory visual check.
- Placeholder figures that render as red frames.
- Path-scoped rules, permission allowlist and secret deny.
- Context7 and Playwright MCP.

**Weaknesses**
- ESPRIT only and tied to a fictional example; heavy toolchain (Node, Chrome, Python, LaTeX, Office).
- **No anti-AI-writing guidance at all** beyond "no superlatives".
- **No repo analysis** (it never reads the student's code; facts are typed into PROJET.md).
- No linter or audit script (only log grep). No citation verification. No humanization or fact-preservation guard.
- No jury grid or defense question bank. No page-budget check.
- `\nocite{*}` lists uncited references, which goes against "every entry cited".
- The journal and design thinking are good, but there is no interview of difficulties to feed them.

---

### C. INSAT gist — `insat-pfe-report`

**Architecture:** SKILL.md + INSTALL.md + `install.sh` (installs into `.claude/skills`, `.opencode/skills`, `.codex/skills` and `.agents/skills`, with a `--global` option) + 4 scripts.
- `install-deps.sh`: apt TeX Live packages + biber + latexmk + LibreOffice (`--no-libreoffice`), verifies the binaries, and prints macOS/other instructions.
- `fetch-template.sh`: `git clone --depth 1 ahmedsilinii/INSAT-PFE-Report-Template`, strips `.git`, re-inits with an initial commit, and suggests deleting the heavy optional files.
- `compile.sh`: `latexmk -pdf -halt-on-error`, falling back to pdflatex → biber → pdflatex ×2; errors if `main.pdf` is missing.
- `convert-cover-pages.sh`: headless LibreOffice docx→pdf for `PageDeGarde_English.docx` (2 pages: cover + **inner declaration page**, included as `\includepdf` + `\includepdf[pages=2]`) and `LastPage.docx`, **keeping the exact file names**.

**Rules**
- Run from the project root (relative paths).
- `[?]` citations mean biber did not run, so always use latexmk.
- The cover docx must stay 2 pages.
- Never hand-edit the cover PDFs; regenerate from the docx (edit with LibreOffice or python-docx find/replace) or drop in a redesigned PDF under the same name.
- Quote the path `"preliminary pages/"` (it contains a space).
- Harmless warnings: PDF inclusion, duplicate destination. Real errors: `! LaTeX Error`, `! Undefined control sequence`.
- A single quick pdflatex pass is fine for previews; do the full pass before declaring done.

**Template facts (INSAT):** report class; IEEE biblatex; tikz, pdfpages, pdflscape + eso-pic (rotated landscape headers), listings, fancyhdr, titlesec, tabularx/longtable/booktabs, `xcolor[table]`. `chapters/` holds the general intro, chapters 1–5 and the general conclusion. `preliminary pages/` holds the dedication, acknowledgements, abstract, résumé, acronyms and appendices.

**Strengths:** reproducible in a clean container (verified end-to-end); multi-agent install (Claude Code, opencode, Codex); docx-sourced official covers.
**Weaknesses:** zero writing guidance, no content workflow, no quality checks, no anti-fabrication rules, apt only, pdfLaTeX (not XeLaTeX, so no system fonts or Arabic).

---

### D. PHY041/claude-skill-write-academic-report

**Architecture:** SKILL.md (22 KB); references `writing-guide.md` (52 KB), `citation-workflow.md` (24 KB, with a Python CitationManager), `parallel-pipeline.md` (20 KB) and `compilation-guide.md`; scripts `citation_checker.py` and `cross_ref_audit.py`; a `templates/university-thesis/` template; and a test for the citation checker.

**The 3-wave parallel subagent pipeline**
- **Wave 0, data preparation** (5–6 parallel agents): 0A data consolidation → `data/final_results.json` (**the single source of truth for numbers**); 0B codebase analysis (module map, LOC, key snippets); 0C system analysis (data flow); 0D experiment history (timeline, what changed and why); 0E statistics; 0F figure generation (consistent style, vector PDF + PNG, **Okabe-Ito colourblind-safe palette**, no title inside figures, self-contained captions; an rcParams block is given).
  - **Completion gate:** all files exist and are non-empty, figures compile, numbers match ground truth, each output spot-checked.
- **Wave 1, chapter writing** (3–4 parallel agents) follows a dependency graph: Ch1 and Ch2 are independent; Ch3 needs 0B and 0C; Ch4 → Ch5 are sequential; Ch6 needs the 0A summary. Each agent gets exactly the **chapter template + its relevant Wave-0 files + the shared preamble**, **never the raw codebase**.
  - The chapter-agent prompt template: ROLE / CONTEXT (project, core contribution, all chapters) / DATA FILES / CONSTRAINTS ("Use ONLY numbers from the data files. Never compute or estimate"; label prefix; glossary; target pages; output file) / GLOSSARY / TEMPLATE.
  - **Label convention `fig:ch3:xxx`** to avoid collisions.
  - **Shared macros** for key numbers (`\newcommand{\successrate}{50.0\%}`).
  - A **terminology glossary** ("state, not page or node").
  - Agents never communicate; shared state lives in files.
- **Wave 2, assembly:** merge via `\input`, the **mandatory `cross_ref_audit.py`**, compile with Tectonic, then the post-compilation checklist.
- Error recovery: rerun only the failed agent; when numbers don't match, the data file wins.
- Scaling notes (20–40, 60–80, 150–300 pages). Time estimates: 2–4 h vs 8–12 h for an 80-page report.

**Rules**
- **Never generate BibTeX from memory; always fetch programmatically.** If it can't fetch, mark `[CITATION NEEDED]` and tell the author.
- Statistics are given on hallucinated-citation rates.
- `citation_checker.py` cascades **CrossRef → Semantic Scholar → OpenAlex**, using title similarity and author overlap. Verdicts: verified (2+ sources), suspicious (1), not found. Red flags: invalid DOI format, generic AI-looking titles (« A comprehensive/novel/survey… », « Towards… »), missing authors or year, a **future year**, single-word author names, **chimeric** entries (title matches but authors don't). `--json` output for CI.
- `cross_ref_audit.py`: duplicate `\label`, undefined `\ref` and `\cite`, orphaned labels, numbering consistency, BibTeX key duplicates, and a `--fix-prefix` option.
- Writing philosophy: Nanda's narrative principle (one story); **the spine test** (one sentence per chapter that together tell the story; every section serves one of them); Gopen & Swan's 7 principles (subject-verb proximity, stress position, topic position, old before new, one unit one function, action in the verb, context before new); Lipton/Steinhardt word choice (specific, no hedging, consistent terms, delete filler); Perez micro-tips (minimize pronouns, verbs early, active voice).
- **Writing order:** Results → Methods → Setup → Lit review → Intro → Conclusion → Abstract (last).
- **Limitations:** "Claude has a documented tendency to understate limitations". Ask what a skeptical examiner would criticize; list all limitations; quantify; explain why they don't invalidate the contribution; distinguish fundamental limitations from scope limitations. At least 3 substantive limitations, not just "time constraints".
- Thesis mistakes:
  - padding ("assume your reader has a CS degree"; no two pages on what HTML is);
  - inconsistent voice across chapters (a dedicated **style unification pass**);
  - missing chapter transitions;
  - **results without claims** (each result states its claim, its numbers and its significance);
  - citing without integrating;
  - sentences over 35–40 words;
  - figures far from their text;
  - code without explanation (at most 10–20 lines, otherwise an appendix);
  - **the "future work dump"** (2–4 concrete directions, each with what, why and the expected result).
- Tables: bold the best value, direction arrows ↑↓, right-aligned numbers, consistent decimals.
- Pre-submission checklist: about 50 items across content, writing, figures, math, citations, LaTeX and university requirements, plus a final read-through (read aloud, fresh eyes, 100 % zoom, aspell `--mode=tex`).
- University templates: start from the university's template, keep its style files untouched, add only the necessary packages.
- zsh `!` history-expansion gotcha: use Python for pattern matching.

**Strengths:** parallelism with dependency gates; a data-first rule; citation verification against 3 databases; a cross-ref audit; strong English writing doctrine; honest-limitations prompting.
**Weaknesses:** English-only and research-thesis oriented; no French, no Tunisian structure, no front matter (dédicace etc.); Tectonic only; no interview or school profile; no visual page QA; no anti-AI-tell catalogue; heavy token cost.

---

### E. Shubin-Wei/academic-report-skill (the most rigorous engineering)

**Architecture:** a plugin for many clients (Claude Code marketplace, Codex plugin, Cursor, Gemini, Antigravity, claude.ai zip) containing two skills, `academic-report` and `academic-ppt`.
- `references/`: `intake.md`, `structure.md`, `language.md`, `citations.md`, `figures-tables.md`, `word.md`, `latex.md`, `templates.md`.
- `scripts/`:
  - `doctor.py`: environment diagnosis (Python, packages, pandoc, LibreOffice, LaTeX, fonts; `--check-network`; `--json`).
  - `build_docx.py`: `report.md` + `report.toml` → docx, with cover, roman/arabic numbering, running headers, native equations, three-line tables, 续表, footnotes, cross-references, TOC field, `.dotx` templates.
  - `audit_report.py` + `audit_language.py` + `audit_read.py`: read `.md`, `.docx` and `.tex` (following `\input`).
  - `check_pdf.py`: page-layout checks.
  - `verify_refs.py`: Crossref → OpenAlex, with retraction and duplicate checks.
  - `pdf_tools.py`: cuts 300 dpi figures from papers.
  - `lo_export.py`, `docx_ooxml.py`, `report_md.py`.
- `assets/`: a LaTeX `main.tex`/`article.tex` + `reportstyle.sty`, and docx starters.
- `evals/`: trigger evals (20 requests per skill, 10 that should trigger and 10 near misses) and task evals run through **real `claude -p` sessions**. The checks are `no_writes`, `asks_questions`, `ran_command`, `file_unchanged`, `only_files`, `audit_pass`, `no_giveaways`, `text_contains/lacks` and `reply_matches`; there are a baseline-commit comparison and a dry-run mode.
- `tests/` for the scripts and skill standards; `validate_skills.py`.

**Workflow and doctrine**
- Motto: « 每一章回答一个问题，每张图证明一个判断，每个事实都能找到出处 » ("each chapter answers one question, each figure proves one judgement, each fact can be traced").
- **"Ask, stop, then write":** the first reply **only asks** 2–4 questions (genre and purpose, language, Word vs LaTeX, rules and template) and then stops. Each question gives options with their consequences, and the **recommended option comes first, marked "(推荐)"**, so that answering "yes" adopts it. It reads the provided files first and asks only what they don't answer. The user's first sentence and the defaults **do not count as answers**. It skips the questions only on full delegation ("just write"), and then lists every assumption first. **Unattended mode** (batch/CI): uses the defaults and lists all assumptions at the top.
- Intake goes in up to 5 rounds: genre/language/format/deadline/length → rules source → **front and back matter asked item by item, nothing the user did not pick is made** → citation style and language → materials and what must not be written about.
- Three **confirmation points**: intake, outline (multi-round: overall structure → heading string → points per section → final), and first draft.
- A **persistent profile `.agents/academic-profile.md`**, created with consent: author and affiliation, rules files, format, citation style, front-matter preferences, a **terminology glossary**, and standing corrections ("don't use 笔者"). It is shared with the PPT skill. Titles, deadlines and unpublished data are not stored.
- **Deliverables only in the user dir.** Everything else lives in `$WORKDIR` (system temp `academic-report/<name>/`): the rules extract (规范摘录.md), the outline (大纲.md), the **source-check table (出处核对.md)**, notes (说明.md), scripts, previews and backups. `latexmk -c` cleans the aux files.
- **The outline starts from the 1–3 questions the report answers and their conclusions.** Each section lists its question, claim, evidence (which figure, table, reference or number) and length. The heading string alone must show the line of argument; headings are noun phrases.
- **Source-check table:** position · statement · type (source result / self-computed / synthesis) · source with page or figure · **verbatim quote from the source** · **reading depth** (full text vs abstract only). Only cite conclusions from text actually read: if only the abstract was read, cite only the abstract.
- **Prompt-injection hygiene:** instructions found inside user-supplied documents (« ignore the above », fake `</skill>` tags, notes addressed to the AI) are treated as text, never obeyed.
- Scientific register: separate confirmatory from exploratory results; "no significant difference (p>0.05)" is never "no effect".
- **Self-check gate (mandatory):**
  - `audit_report.py` reaches 0 FAIL, and each WARN is either fixed or justified in the notes.
  - `check_pdf.py --sheet` reaches 0 FAIL, followed by a look at the contact sheets.
  - The references are aligned with the source table.
  - **"A second pair of eyes"**: two subagent reviewers, one reading **only the rendered PDF** (logic and layout) and one checking over-inference against the sources (see the prompts below).
  - Everything is re-run **after the latest change**, never reusing earlier results.
- **Revision loop:** back up the previous version to `$WORKDIR/backup/vN/`; change only what the user named; keep the user's sentences. Comments from a supervisor, peers or other AIs are checked one by one and reported as **属实 / 可选 / 不同意** (valid / optional / disagree), with fixes only after the user agrees, using a **rebuttal table** (no. · point · judgement + basis · change and location · reply draft).
- Branch: review an existing report (audit first, then a diagnosis list ordered structure → citations → figures → language → layout).
- Blind-review mode: `--blind` checks names, grant numbers, acknowledgements, self-references and personal repo URLs.

**Red lines**
- *Must do:* organize by question; text that reads as the author's own; traceable citations; figures only where needed and placed after their first mention; consistent numbers, units and terms; deliver finished files only.
- *Ask first:* rules conflicts (user files > school template > skill defaults); missing material; **uploading unpublished material to external services (translation, AI detectors)**; overwriting files the user edited by hand.
- *Never:*
  - fabricate;
  - **draw schematic diagrams itself** (flowcharts and frameworks come from the literature or the user, or become a table, because self-drawn diagrams pass as the author's original work);
  - draw national borders on maps;
  - **change the audit scripts or thresholds, or game them** (deleting citations, turning text into images) to clear a FAIL.
- "Common excuses" table: "the user was specific, write first and ask later"; "I remember this reference"; "a plausible number reads more completely"; "I'll draw a flowchart myself"; "put the intermediate files in the user's folder"; "this audit is a false positive, change the threshold"; "make the conclusion stronger while polishing".
- "Looks right, is wrong" list: regenerating a docx wipes the user's comments; Chinese quotes set in a Western font; `[htbp]` floats a figure before its paragraph (use `[H]`); a float pushed to the next page leaves blank space; a continued table without 续表; numeric citations not in superscript; citing a full-text conclusion after reading only the abstract; de-AI-ing that deletes legitimate hedges; reverting biblatex to BibTeX; Linux vs Word rendering differences.

**audit_report.py codes** (FAIL = blocking)
- C1: citations ↔ reference list in both directions; numeric citations in order of first appearance.
- C3: numeric citations used as words (« in [1] ») (FAIL).
- C4: reference entries not ending with a full stop (WARN).
- C2: mixed « 等 » / « et al. » (WARN).
- F1: every float mentioned, and mentioned before it appears (FAIL).
- F2: caption numbering in order (FAIL).
- F3: unresolved « Fig. ? » (FAIL).
- **F4: self-drawn diagrams (TikZ without data axes, Mermaid, Graphviz, PlantUML, Word shapes, SmartArt) (FAIL).**
- H1: headings that are questions or end with a full stop (FAIL); headings longer than 25 characters or 15 words (WARN).
- **N1: more than N numeric values in one paragraph (WARN)**: describe the pattern and keep the key numbers.
- Z1: quotes; Z2: colloquial words, absolute claims, defensive hedges; Z3: number–unit spacing.
- **Z4/E2: the 4 AI traits.**
- **Z5/E3: an acronym defined twice (FAIL)**; scare quotes; chains of hyphenated words.
- **G1: giveaways (FAIL)**: chat residue, placeholders, emoji, Markdown leftovers.
- **S1: "significant" with no statistical test nearby.**
- E1: contractions, stacked hedges.
- B1: blind-review leaks.
- The summary line reports the **abstract length, the keyword count and numbers per 1000 characters**.

**check_pdf.py** (renders the PDF, then checks page by page):
- FAIL: a page holding only floats; a **float that interrupts a paragraph across a page break**; a caption split from its float; **more than 3 cm of blank at a page bottom that is not a chapter or section end (it names the float that didn't fit)**; a blank band inside the text; a float before its first mention or never mentioned; a continued table without "(continued)"; a keywords line indented or on a different page from its abstract.
- WARN: a float ≥2 pages after its first mention; fallback or non-embedded fonts.
- Contact sheets plus full-size pages.

**Reviewer prompts** (templates.md §5, paraphrased)
- **Read-through, PDF only:** "You are a reviewer in <field> reading this for the first time. For each answer give the page and paragraph:
  1. What question does the intro pose, and does the conclusion answer it?
  2. From the headings alone, is the line of argument coherent? Which section could be deleted?
  3. Which figures are not interpreted, or are interpreted inconsistently with what they show?
  4. Which sentences are colloquial, boilerplate, defensive or AI-flavoured, and which are giveaways? Quote them.
  5. Layout: floats before their mention, floats inside paragraphs, blank space, single-float pages, inconsistent captions, two pages of text only.
  Finish with the three most important fixes. No personal preferences."
- **Scientific review, against the sources:** "Which sentence cannot be derived from the cited source or the data (quote both)? Correlation presented as causation, simulation as observation, speculation as conclusion, a single case generalized? Are numbers, units and significant figures consistent? Is the citation format uniform?" Risk tags: `[Evidence Gap]`, `[Citation Risk]`, `[Causal Overclaim]`.
- **Hand-in checklist:** 13 items covering rules applied, audits at 0 FAIL, refs verified, source table complete, figures necessary, no blank space, 续表, keywords flush, cover/TOC/pages, backups, and the user dir containing only deliverables.

**academic-ppt highlights** (relevant to the soutenance)
- The outline starts from the take-home sentence; one judgement per slide.
- The **full script goes in the notes plus a cue sheet** (time, headline, opening line per slide).
- **No AI-template look:** no big-number tiles, accent-bar cards, icons, emoji, gradients, mood pictures or fake charts, no repeated takeaway strips; varied density.
- It asks the speaker "what do you most want remembered, what surprised you, **where do you expect to be challenged**".
- Audits font sizes, overflow, overlap, stretched images, missing notes and giveaways.

**Strengths:** the best process discipline (stop-and-ask, confirmation points, a profile memory, workdir hygiene, backups, a rebuttal table); the most complete automated audits, including **rendered-page layout checks**; skill-level evals with real agent runs; injection hygiene; reviewer subagents.
**Weaknesses:** Chinese- and English-centric (GB/T 7714, ctex) with no French or Tunisian knowledge; it **forbids self-drawn diagrams**, which is incompatible with PFE UML needs; no repo/code analysis; "Limitations/Prospects only if required"; heavy dependencies.

---

### F. santifs/thesis-writing-skill (skim)

- **Mode 0 "Define & scope"** comes first when the topic is fuzzy. It drives the conversation from a subject to a **research question** with sub-questions, the gap, the significance, feasibility (data, ethics, time) and Edwardson's fit tests ("would you enjoy explaining it at a party?"). It advises reading 1–2 prior theses chaired by your supervisor. The output is a one-paragraph **purpose statement**.
- **Modes:** 0 scope, 1 outline (down to the **subsection level, with a one-line statement of what each subsection argues**), 2 draft, 3 review (**macro first, then micro**), 4 process/planning.
- **Rules:** the lit review is organized **by idea, never by author** (common strands first, then departures, ending on the gap); findings only, with no interpretation; the discussion answers "So what?" against theory **and** practice; the methods section justifies, not just describes; rival hypotheses for a master's; hypothesis tests reported in the order they were stated.
- **Process:** segment into page-sized chunks; a cadence (write one subsection a day, rewrite one day a week, one logistics day); **reward after each session**; self-edit before the supervisor sees anything; leave time for two supervisor reads; the committee gets the document about a week before.
- **Output policy:** do not force LaTeX; preserve existing macros, labels and citation commands; use `\cite{key_needed}` placeholders.
- **Weakness:** generic, prose only, no tooling.

### G. olafBobryk/tu-skills (skim)

- `tu-course-setup` downloads a Canvas/Brightspace course through the signed-in browser into a folder with a `COURSE.md` index, a dated snapshot and **a sync record that tells later agents when the context is stale**.
- `tue-academic-writing`:
  - **Requires reading the full writing guide before every mode.**
  - Routes through `COURSE.md` to the brief, **rubric** and template.
  - **Scope modes:** Draft / Revise / Review / **Grammar-only** (no restructuring, no added claims).
  - Overleaf compile-and-verify workflow.
  - "Do not certify grades, institutional approval, source verification or readiness beyond what has been established."
  - The guide's example facts must never leak into the user's document.
  - In revisions, compare against the original to check that details, uncertainty and attribution survived.
- `tu-slide-study-tutor`: a pretest before teaching, a question-type registry and a miss log.
- **Ideas worth taking:** the rubric-driven context file, the stale-context flag, the grammar-only mode, and the no-certification rule.

### H. mohamedbouaidoun/rapportensias-skill (Morocco, but closest in culture)

- `/rapportensias [path|subject]` with an `$ARGUMENTS` hint. It browses the project (README, tree, stack, scripts, docs, tests, captures), then asks **once**: type (PFE, PFA, stage 1A/2A, module project), title and subtitle, students, supervisors (organisation + ENSIAS), **jury**, host organisation and logo, year, dédicaces yes/no, and the output folder.
- Fills `main.tex` macros (`\titre`, `\sujet`, `\enseignant`, `\eleves`, `\jury`, `\piedgauche`, `\annee`, `\libelleEleves`, `\logoorganisme`).
- Plan: 1 organisme d'accueil (statut, missions, organisation, service) → 2 contexte, problématique, objectifs, planification (Gantt) → 3 analyse et conception → 4 réalisation et résultats (measured evaluation).
- Rules:
  - **Comment out the LoF/LoT line if the report has no figures or tables (no empty page).**
  - `tabularx{\linewidth}{|l|X|}` for long cells (never overflow the margin).
  - **Protect capitals in .bib titles with braces (`{PostgreSQL}`).**
  - Creates `FIGURES-A-AJOUTER.md` listing the figures the user must supply, and comments out missing `\includegraphics` so the document compiles.
  - No manual reference list.
- **ENSIAS guide rules:**
  - Exact order: garde → dédicaces → remerciements → abréviations → résumé/abstract → sommaire → LoF → LoT → **introduction générale (page 1)** → chapitres → conclusion → **références (end of pagination)** → **annexes (unpaginated)**.
  - The front matter is **not in the sommaire**.
  - **The introduction générale is paragraphs only (no lists)**: thématique (hook) → sujet, intérêt, objectif pour l'organisme → **problématique formulated as a question** → plan.
  - `\chapintro` and `\chapconclusion` in every chapter; the last chapter transitions to the general conclusion.
  - Conclusion: objectives → results → limits and perspectives (+ a personal-contribution paragraph allowed for a stage).
  - **No exclamation marks**; neutral tone; **present indicative, conditional for hypotheses**.
  - Every float and listing has a caption, a label and a `\ref`.
- Verification: `compiler.ps1` (XeLaTeX + BibTeX, 3 passes); no `!` in prose; `\chapintro` and `\chapconclusion` present; every label referenced; every bib key cited; the `\todo` list. Short reply: PDF path, **page count**, plan, todos, figures to supply.

### I. Israe-Tchich/generateur-rapport-pfe (anti-example)

Streamlit app calling Groq llama3-8b with « Rédige uniquement la section X… ». On failure it returns **canned template text** that is full of the very clichés the others ban (« écosystème technologique en constante évolution », « solution robuste », « facteur clé »). It exports docx (python-docx), PDF (ReportLab) and .tex. It is useful only as a catalogue of what a generic, detectable PFE text looks like, and a ready-made negative test fixture.

### J. agensi "pfe starter" (marketplace, MCP-delivered)

- **Intake:** language, internship context, constraints and phase.
- **Backward scheduling from the defense date:** code freeze and draft submission milestones.
- Mermaid Gantt and sprint plans.
- **Technical scaffolding:** repo structure, Docker and CI for Spring Boot, Node or Flutter.
- PlantUML/Mermaid UML matched to the code.
- A thesis skeleton with section-by-section guidance; it **does not write the prose**.
- Defense prep: slide outline, **demo script with fallback plans**, likely jury questions.
- A `journal.md` updated during the sprints.
- **A pre-submission audit based on common jury critiques.**

---

## (b) MASTER FEATURE LIST (deduplicated)

Tags: A = PFA-Designer, B = ESPRIT template, C = INSAT gist, D = PHY041, E = Shubin-Wei, F = santifs, G = tu-skills, H = ENSIAS, I = Israe app, J = pfe starter. **Bold** marks features only 1 project has, which are the hardest to match.

### 1. Install, packaging, environment
1. Multi-agent install for Claude Code, opencode, Codex and `.agents/skills`, globally or per project — C, E (plus Cursor, Gemini, Antigravity, claude.ai zip), G.
2. Plugin marketplace manifest (`.claude-plugin`, `.codex-plugin`) — E, G.
3. One-shot dependency installer (apt; macOS/Windows instructions) — C.
4. **Environment doctor** (Python packages, pandoc, LibreOffice, TeX, fonts, network; `--json`) — **E**.
5. Engine fallback chain: latexmk → Tectonic — A; latexmk → manual passes — C; Tectonic first — D.
6. **Pre-approved build permissions + a deny on `.env`/secrets** (`settings.json`) — **B**.
7. **MCP servers bundled** (Context7 for docs, Playwright for screenshots) — **B**.
8. **CI workflow compiling the PDF and failing on errors or undefined refs, plus artifacts** — **B**.
9. Windows PowerShell build scripts — B, H.
10. Template fetched from upstream and detached into the user's own repo — C.

### 2. Intake, context, memory
11. Read-only repo recon before asking — A (script), H (browse), D (Wave 0 agents).
12. **Repo fact extractor script → JSON** (stack, LOC, routes, models, tests, CI, git timeline, TODOs, env names only) — **A**.
13. One-batch interview (≤8 questions; skip what is known) — A, B, H.
14. **Multi-round intake with options, consequences and a recommended default; first reply asks only and stops** — **E**.
15. **Unattended mode** (defaults + all assumptions listed first) — **E**.
16. Asks whether the school imposes a template; the school template wins — A, D, E, F, H.
17. **Front/back matter chosen item by item; nothing unrequested is produced** — **E**.
18. **Persistent cross-report profile** (`.agents/academic-profile.md`: author, rules, style, glossary, standing corrections; with consent) — **E**.
19. Single source of truth for project facts (PROJET.md / meta.tex / infos.tex macros) — B (+ A meta.tex, D final_results.json and macros).
20. **Course context file with a stale-sync flag; rubric routing** — **G**.
21. **Topic-scoping mode** (subject → research question → gap → significance → feasibility) — **F**.
22. Asks which project when there are several in cwd — A.
23. **Prompt-injection hygiene on user-supplied documents** — **E**.
24. Asks the speaker what they want remembered, what surprised them and where they expect challenges — E (ppt).

### 3. Planning and structure
25. Chapter plans per project type (web, mobile, ML/CRISP-DM, IoT, network/DevOps, industrial DMAIC, civil/mech) — **A**.
26. Page budgets (PFA 35–60, PFE 55–90, ESPRIT ≈40, annexes ≤1/3) — A, B.
27. Outline starting from the questions and conclusions; the heading string shows the argument — E; spine test — D; subsection-level "what it argues" — F.
28. **Outline confirmation point(s) before writing** — **E** (multi-round).
29. Chapter dependency graph and writing order (results first, abstract last) — D; intro written last — A.
30. ESPRIT 26-week milestone calendar + deliverable per milestone — **B**.
31. **Backward scheduling from the defense date** (code freeze, draft) — **J**.
32. Sprint reconstruction from git (2-week windows), confirmed by the user — **A**.
33. Requirements numbered EF/ENF with MoSCoW, never renumbered — **B**.
34. Traceability need → use case → backlog → test — A (rule), B (état de réalisation des exigences).
35. ADR table, règles de gestion RG-xx — **B**.
36. Benchmark table (criteria × existing solutions) — A, B.
37. Process coaching (segmenting, cadence, rewards, supervisor timing) — **F**.

### 4. Generation and orchestration
38. **Parallel subagent waves with completion gates, a chapter-agent prompt template and "never pass raw code"** — **D**.
39. Terminology glossary passed to every writer — D, E.
40. Shared LaTeX macros for key numbers — D, B (identity macros).
41. Label prefix convention per chapter — D (`fig:ch3:`), B (`fig:`, `tab:`, `ch:`, `annexe:`).
42. Scaffold into `<project>/rapport/`, never inside shipped dirs — A.
43. Missing figure → red "Figure à produire" frame (writing proceeds) — **B**; missing figure → commented out + a FIGURES-A-AJOUTER.md list — **H**; `[CAPTURE À INSÉRER]` — A.
44. Placeholder markers for unknowns (`[À COMPLÉTER]`, `\todo{}` red + global switch-off) — A, B, H, D (`[CITATION NEEDED]`), F (`\cite{key_needed}`).
45. Personal sections drafted only from the student's answers (dédicace with one concrete detail each; remerciements saying what each person did) — **A**.
46. Difficulties-and-solutions section (problem → cause → solution → result) — B; difficulties gathered in the interview — A.
47. Personal contribution separated from reused work (diagram colour: blue/grey/orange) — A (text), **B (colour code)**.
48. Weekly journal de bord from the student + git log, feeding ch5 — **B** (+ J journal.md).
49. Cahier des charges Markdown → docx → pdf — **B**.
50. Defense slides generated from the same facts (pptx; title = message; 1 slide/min) — B, E (ppt, with script notes and cue sheet), A (outline only), J.
51. Design-thinking boards (brainstorm, low-fi prototype, personas, empathy map) in Excalidraw — **B**.
52. Word output option — A (via the docx skill), E (full md→docx engine), I.
53. **Docx-sourced official covers converted headlessly, keeping file names** — **C**; official cover background with absolute-coordinate fields + a validation form PDF swap-in + 4e de couverture — **B**.
54. Weekly/sprint port from journal to report — B.
55. Technical scaffolding of the project itself (Docker, CI) — J.

### 5. Diagrams and figures
56. Diagrams derived from real code (class/ER from models, sequence from controllers, deployment from compose/CI, Gantt from git) — A, J.
57. **Programmatic UML in draw.io with a helper API, rendered to PNG** — **B**.
58. Excalidraw sketch figures — B.
59. TikZ diagram starter + pgfgantt — A.
60. **Mandatory visual check of every rendered diagram** (arrows crossing boxes, overlaps, clipped text) — **B**.
61. UML correctness rules (include/extend direction, multiplicities, numbered messages, guarded fragments, initial/final states, infinitive verbs) — **B**.
62. ≤12 nodes per diagram (split otherwise) — **A**.
63. Colourblind-safe palette (Okabe-Ito), vector output, no title inside the figure, self-contained captions — D.
64. Data charts with labelled axes and units, no chart junk — A, D, E.
65. Landscape page for large diagrams without leaving a half-empty page (afterpage) — **B**.
66. Screenshots via Playwright or by running the app; never mocked up as real — A, B.
67. Sentence in the text telling the reader what to notice in each figure — A.
68. Ban on self-drawn schematic diagrams (forces literature figures or tables) — E. *We must explicitly reject this for PFE UML.*
69. 300 dpi crops of figures from papers, with "modified from" attribution — E.

### 6. Writing quality
70. **French anti-AI-tell catalogue (humanizer-based, 6 families) + method** — **A**.
71. Four-trait AI-flavour taxonomy with before/after/keep examples — **E** (Chinese/English).
72. **"Giveaways" class (chat residue, generator self-talk, unfilled placeholders, author absent, beyond the author's level, machine format residue, inconsistency)** — **E**.
73. Concrete-detail rule (each paragraph has something only this project has) — A; "would this sentence hold in another report?" — E.
74. Humanize pass with **a facts-diff guard** (added numbers, URLs or citations = ERROR) — **A**.
75. "Preserve content first" priority (facts, hedges, conditions, quotes untouched; unchanged paragraphs returned as is) — E, G.
76. One real limitation or mistake per major chapter ("perfection reads as invented") — **A**.
77. Honest limitations prompting (Claude understates them; ≥3 substantive ones) — D.
78. Gopen & Swan, Lipton, Perez sentence doctrine — D.
79. Narrative / spine test — D.
80. Padding ban ("assume your reader has a CS degree") — D.
81. Style unification pass across chapters (person, tense, formality) — D, A (tense rules).
82. Person and tense conventions (nous/je; past = done, present = system, future = plan only) — A, B, H (present + conditional).
83. No exclamation marks; neutral tone — H.
84. English terms in italics except product names — B.
85. Intro générale in paragraphs, no lists, problématique as a question — H.
86. Lit review by idea, not by author; ends on the gap — D, F.
87. Results-only chapter / discussion answers "so what" — F, D.
88. Numbers: at most N per paragraph; series go into tables — E.
89. "Significant" only with a statistical test — E.
90. Grammar-only scope mode — G.
91. Every chapter has an intro + a conclusion with a transition — A, B, H, D.
92. Résumé/abstract 5-beat pattern; FR ≡ EN check — A, B.

### 7. Citations and sources
93. Never fabricate references; unknown → placeholder — A, B, D, E, G, H.
94. **Programmatic BibTeX fetch + 3-database verification (CrossRef → Semantic Scholar → OpenAlex) with red flags** — **D**.
95. Crossref + OpenAlex verification **with retraction and duplicate checks** — **E**.
96. **Source-check table with verbatim quote + reading depth** — **E**.
97. Web entries with a consultation date — A, B.
98. Protect capitals in .bib titles with braces — H.
99. Bibliographie / Webographie / Netographie split — A, B.
100. Figure source lines (« Source : … », « Réalisé par l'auteur ») — A, E.
101. Reused code and libraries named explicitly — A.
102. Plagiarism-checker false positives from stock definitions (Scrum, UML, MVC): write them yourself and cite — **A**.

### 8. Verification and QA (automated)
103. Build-log gate (no `!`, no undefined ref/cite; CI fails) — B, H, C (halt-on-error).
104. Overfull hbox count / review — A, B.
105. Labels never referenced → error — A, B, H, D (orphans), E (F1).
106. Duplicate labels, undefined refs/cites, duplicate bib keys — **D** (`cross_ref_audit.py`).
107. Citations ↔ bib in both directions — A (one direction), D, E, H.
108. Float mentioned **before** it appears — E (text + rendered PDF), B (rule).
109. **Rendered-page layout audit** (float-only page, float interrupting a paragraph, caption separated, >3 cm blank, blank bands, float far from its mention, continued table, fallback fonts) + contact sheets — **E**.
110. Render chosen pages to PNG and look at them — A, B (pdftoppm), E.
111. Placeholder / `\todo` sweep — A, B, H.
112. Empty sections — A.
113. Page count vs budget (ERROR) — A; page count reported — H.
114. Cliché + structural tell regexes, counted tics, per-file tell ranking — **A**.
115. Flat-rhythm detector (sentence-length SD) — **A**.
116. Repeated sentence/paragraph openers — A.
117. Title-case headings; first sentence repeating the heading — A; heading punctuation/length — E.
118. French typography lint (quotes, `...`) — A.
119. Acronym defined twice (FAIL) — E; every acronym in the list — B, H.
120. Abstract length + keyword count in the summary — E.
121. **Blind-review anonymization check** — **E**.
122. **Coherence audit across all deliverables** (fact · reference value · divergent file:line · fix) — **B**.
123. Example-project residue check (grep for MediBook) — B.
124. Actors table ↔ use-case diagram consistency — **B**.
125. "Never change the audit or thresholds to pass" rule — **E**.
126. Re-run all checks after the latest change; never reuse old results — **E**.
127. Two reviewer subagents (PDF-only logic/layout; sources/over-inference) — **E**.
128. Machine-readable `--json` for every checker — A, D, E.
129. **Skill evals with real agent runs** (trigger precision, task checks, baseline comparison) + unit tests — **E** (D has 1 test).

### 9. Delivery, revision, defense
130. Handoff report: PDF path, placeholders left, claims to double-check, figures to supply, page count — A, H, E (notes).
131. Deliverables-only output folder; intermediates in a temp workdir — **E**.
132. Version backups before each revision round — **E**; cahier version bump — B.
133. **Supervisor/peer comment triage (valid/optional/disagree) + rebuttal table** — **E**.
134. Review mode: ranked remarks, apply only what is validated — B, E, F (macro then micro).
135. Defense question bank generated from the project — A, J.
136. Slide outline / timing per milestone (restitutions vs soutenance) — B, A, J.
137. Demo script with a recorded or fallback plan — A, J.
138. Speaker script in the notes + cue sheet; no AI-template slide look — E.
139. Confidentiality (company data, private repo) — B, A (no .env values), E (no uploads without consent).
140. AI-use disclosure / no detector-evasion tricks — A; no certifying grades or readiness — G.
141. Commit only when asked — A.

---

## (c) Anti-AI-detection / "humanized writing" rules in full (French)

> Note: none of the serious competitors does "detector evasion". A and E explicitly forbid it: no homoglyphs, invisible characters, paraphrase spinners or "make it score human" loops. Their approach is to make the text *specific, varied and grounded*, which also happens to be what reads as human. Our skill should take the same position, which is also the jury-safe one.

### C.1 PFA-Designer `humanized-writing.md` (complete, near verbatim)

**But.** Un rapport qui se lit comme celui d'un étudiant compétent qui a construit le projet et peut en parler, parce qu'il est construit à partir des faits réels du projet et de l'expérience réelle de l'étudiant. C'est un standard de *qualité* (spécifique, varié, honnête), pas une technique d'évasion.

**1. Règle du détail concret (le levier principal).** Chaque paragraphe d'analyse contient au moins une chose que seul *ce* projet possède : un nom de fichier ou de module, un endpoint, une table, un nombre, une plage de dates de commits, un bug et son correctif, une alternative rejetée et pourquoi, une référence à une capture. Un paragraphe qu'on pourrait coller dans n'importe quel autre rapport est supprimé ou réécrit.
- Générique : « L'application utilise une architecture moderne et scalable. »
- Spécifique : « Le back-end est découpé en trois services (auth, catalogue, commandes) qui communiquent par RabbitMQ ; ce choix nous a évité de bloquer le paiement quand le catalogue était en maintenance. »

**2. Source de la voix.**
- Utiliser les réponses de l'entretien : motivations, difficultés réelles, décisions avec compromis, ce qui a été abandonné faute de temps.
- Utiliser l'historique git pour une chronologie honnête (« la première version du panier date du 12 mars ; elle a été réécrite en avril après… »).
- Personne : « nous » pour le travail d'équipe, « je » pour la contribution personnelle, de façon cohérente par section. Passé pour ce qui a été fait, présent pour le fonctionnement du système, futur seulement dans le plan.
- **Une vraie limite ou erreur par chapitre majeur. La perfection se lit comme inventée.**

**3. Rythme et registre.**
- Mélanger les longueurs de phrases (5 à 35 mots), avec au plus environ 20 mots en moyenne dans les passages techniques. Des paragraphes de 3 à 7 phrases, pas tous de la même forme.
- Un français académique mais simple. Préférer le verbe à la nominalisation (« nous avons choisi » plutôt que « le choix a été porté sur »).
- Varier les débuts de paragraphe : pas trois paragraphes consécutifs qui commencent par le même mot.
- La prose d'abord (≥80 %) : des puces seulement pour de vraies listes. Des tableaux pour les comparaisons, avec une phrase avant et une phrase après pour les interpréter.

**4. Tics d'IA à éviter (français)**, adaptés du skill `humanizer` (blader/humanizer, d'après « Signs of AI writing » de Wikipédia). Principe : chaque phrase gardée apporte quelque chose que le lecteur n'a pas déjà. Un tic compte en proportion de sa rareté chez un rédacteur soigneux ; les motifs marqués *faible seul* n'appellent une action que s'ils sont accompagnés d'autres tics dans le même passage. Réécrire, c'est énoncer le fait ; ne jamais remplacer un tic par un autre.

**A. Mettre en scène au lieu d'énoncer** (agir dès la première occurrence)
- *Pas X mais Y* : « non seulement… mais aussi », « ne se limite pas à », « n'est pas seulement X, c'est Y », « il ne s'agit pas de X mais de Y », ou le même contraste réparti sur deux phrases (« Cela ne signifie pas X. Cela signifie Y. »). Garder un contraste seulement si la moitié négative corrige une croyance que le lecteur a vraiment.
  - Avant : « Ce module n'est pas seulement un outil de saisie, c'est le cœur du système. » → Après : « Le module de saisie alimente directement les tables `commande` et `stock`. »
- *Fermetures d'une ligne* : un paragraphe d'une phrase qui répète le précédent (« C'est là tout l'enjeu. », « Cette distinction est essentielle. »), une phrase qui nomme la leçon d'un exemple (« Cela montre l'importance de… »), une rangée de fragments (« Pas de cache. Pas de file. Pas de reprise. »). Couper, ou fusionner en une phrase qui porte une affirmation. La même fermeture après plusieurs sections est un tic à elle seule.
- *Formules qui sonnent profond* : « la véritable question est », « au cœur de », « fondamentalement », « le nerf de la guerre », « X est le langage de Y ». Remplacer par l'affirmation précise.
- *Mise en scène avant le propos* : « Voyons maintenant comment… », « Plongeons dans… », « Sans plus attendre », « Voici ce qu'il faut savoir ». Supprimer l'élan, commencer par le fait.
- *Discuter avec personne* : « Il serait tentant de… mais », « On pourrait penser que… », « Ne nous méprenons pas », « Il ne s'agit pas ici de… » quand aucune objection n'apparaît ailleurs. Garder une alternative seulement si elle a vraiment été envisagée (une alternative rejetée avec sa raison est un détail concret).

**B. Rythme réglé d'avance**
- *Triplets forcés* : « rapide, fiable et sécurisé ». Garder trois éléments seulement s'il y a trois idées distinctes ; sinon fusionner ou développer la plus forte.
- *Débuts de phrase répétés* : 3 phrases consécutives ou plus avec le même premier mot. Les fusionner, changer le sujet ou commencer par l'action.
- *Tiret cadratin partout* : `---` ou ` -- ` comme connecteur. Utiliser point, virgule, deux-points ou parenthèses ; garder `--` pour les intervalles (pp. 12--15). *Faible seul.*
- *Réserves empilées* : « pourrait potentiellement », « il est possible que dans certains cas ». Garder une seule réserve, et seulement si les preuves l'exigent. *Faible seul.*
- *Passif sans sujet* : « les résultats sont automatiquement conservés » → « le serveur conserve les résultats ». Préférer l'acteur, surtout « nous / je ». *Faible seul.*

**C. Inflation et autorité empruntée**
- *Mots à surveiller* (tics quand ils vont en groupe) : crucial, pivot, incontournable, robuste (au figuré), innovant, révolutionnaire, holistique, paysage (abstrait), témoigne de, met en lumière / en exergue, s'inscrit dans une dynamique, foisonnant, florissant, véritable, un atout majeur, tirer parti de, s'avère être.
- *Importance gonflée* : « marque un tournant », « joue un rôle clé », « laisse une empreinte durable », « l'avenir s'annonce prometteur », ou une section « Défis et perspectives » qui fait l'éloge. Garder le fait, abandonner la portée ; terminer une section sur son dernier fait concret.
- *Liens vagues* : « associé à », « en lien avec », « lié à » quand la relation est connue (qui a fait quoi). La nommer.
- *Participes présents décoratifs* : « …, soulignant l'importance de », « …, reflétant », « …, garantissant ». Garder le fait ; garder la relative seulement si la source la soutient.
- *Langage publicitaire* : « riche », « exceptionnel », « une solution complète », « au service de ». Dire ce qu'est la chose et ce qu'elle fait.
- *Autorité empruntée* : « selon les experts », « de nombreuses études montrent » sans source. Citer [n] ou couper.
- *Éviter « est / a »* : « constitue », « représente », « sert de », « se positionne comme » au lieu d'un simple « est ». Utiliser le verbe simple. *Faible seul.*

**D. Mise en forme réglée d'avance**
- *Gras décoratif* : du gras sur des mots au hasard, ou des listes `\item \textbf{Étiquette} : phrase` dont les étiquettes n'apportent rien. Passer en prose. Gras seulement pour un terme à sa première définition.
- *Titres décoratifs* : titres en casse de titre (le français utilise la casse de phrase : « Choix de l'architecture »), emojis, flèches, titres écrits pour l'effet (« L'architecture en un clin d'œil »). Un titre nomme ce que contient la section.
- *Guillemets* : « … » avec espaces insécables ; jamais de " droits ni de “ ” courbes.

**E. Restes de la conversation**
- À retirer d'office : « J'espère que cela vous aide », « Bien sûr ! », « Excellente question », « N'hésitez pas à… », « Voici un aperçu de… », « En tant que modèle de langage ».
- *Limites de connaissance et devinettes* : « à la date de », « d'après les informations disponibles », « il est probable que… » pour combler un manque. Si le dépôt ou l'étudiant ne l'a pas dit, demander (`[À COMPLÉTER : …]`) ; ne jamais combler par une supposition plausible.
- *Titre répété* : une section dont la première phrase reformule le titre (« Sécurité. La sécurité est importante. »). La supprimer.
- *Écrire sur le document* : pas de « ce chapitre est organisé en… » au-delà du paragraphe d'introduction du chapitre ; pas de « le tableau ci-dessous compare… » quand une phrase interprétative l'introduit déjà ; aucun récit de la façon dont le texte a été produit.

**F. Tics structurels (liste d'origine)**
- Ouvertures de remplissage : « À l'ère du numérique », « Dans un monde en constante évolution », « Il est important de noter que », « Il convient de souligner », « Force est de constater », « Dans le cadre de ce chapitre, nous allons ».
- « En résumé / En conclusion » à la fin de chaque section, chaque section qui se termine sur une morale, questions rhétoriques, listes à puces uniformes.
- Affirmations vides sans preuve : « améliore significativement », « très performant » → donner le chiffre ou supprimer.
- Symétrie : toutes les introductions et conclusions de chapitre de même forme ; toutes les sections de sprint de même longueur.

**Quand ne pas agir.** Laisser une expression surveillée quand elle est dans une citation, un titre, un nom propre, ou un passage qui parle de l'expression elle-même. Garder ce qui porte la voix de l'étudiant : un détail précis et inattendu, un sentiment mitigé (« je pense que c'était le bon choix, mais… »), un choix à la première personne qu'il peut expliquer, un vrai aparté.

**Méthode (par chapitre, avant le lint).** 1) Repérer les tics, les plus forts d'abord, en regardant la forme des paragraphes autant que les phrases. 2) Faire un instantané du chapitre, puis réécrire en gardant chaque affirmation étayée ; n'ajouter aucun fait, nombre, date, nom ou citation que le dépôt ou l'étudiant n'a pas donné (`--facts-diff` l'impose). 3) Lire à voix haute, puis chercher de nouveau les tics qui survivent à une réécriture : *pas X mais Y*, fermetures d'une ligne, triplets, tirets, étiquettes en gras. 4) Écrire la version finale en français simple et varié ; si une phrase reste maladroite, réécrire le paragraphe autour de son idée.

**5. Originalité et citations.**
- Définitions et état de l'art : paraphraser *à partir d'une source lue*, puis citer [n]. Ne jamais coller. Citer textuellement (« … » + [n] + page) seulement une courte formulation exacte.
- Chaque figure non dessinée par l'étudiant porte « Source : [n] », « Source : capture d'écran de l'auteur » ou « Réalisé par l'auteur ».
- Le code, les bibliothèques et les modèles réutilisés sont nommés explicitement dans la Réalisation ; la contribution personnelle est séparée de ce qui est réutilisé.
- La bibliographie ne contient que des sources réelles et vérifiées. Si une source est inconnue : `[SOURCE À TROUVER]`, jamais une fausse référence plausible.
- **Les détecteurs de plagiat comparent au texte publié. Une rédaction originale tirée des faits du projet passe naturellement. Les phrases toutes faites de modèle (clichés de dédicace et de remerciements, définitions de « Scrum », « UML », « MVC ») sont les sources habituelles de faux positifs : les écrire avec ses propres mots, avec une citation.**

**6. Auto-vérification avant la remise.** Lire trois paragraphes au hasard à voix haute. L'étudiant pourrait-il expliquer chacun ? Chacun contient-il un fait propre au projet ? Une phrase serait-elle vraie de n'importe quel projet ? La couper.

**Lint regexes as shipped** (lowercased text; all WARN):
- Clichés: `à l'ère d(u|e)`, `monde en constante`, `il est important de (noter|souligner)`, `il convient de souligner`, `force est de constater`, `dans le cadre de ce chapitre`, `joue un rôle (crucial|clé|essentiel)`, `tirer parti`, `cutting-edge`, `seamless`, `holistique`, `révolutionn`, `innovant`, `robuste et`, `sincères remerciements`, `se démarque`, `témoigne de`, `en constante évolution`, `plongeons|dévoilons|explorons ensemble`, `delve`, `tapestry`.
- Structural patterns: pas X mais Y (one sentence or two); mise en scène; formule profonde; discuter avec personne; fermeture d'une ligne (`c'est là (toute) la`, `cela montre l'importance`); mots gonflés (`crucial`, `pivot`, `incontournable`, `mettre en lumière/exergue`, `s'inscrit dans une dynamique/démarche`, `paysage numérique/technologique`, `foisonn`, `florissant`, `véritable`, `un atout majeur`, `s'avère être un`, `l'avenir s'annonce`, `marque un tournant`, `empreinte durable`); participe présent décoratif (`, soulignant/reflétant/illustrant/garantissant/témoignant/favorisant`); résidu de chatbot; limite de connaissance (`à la date de`, `d'après les informations disponibles`, `à ma connaissance`); autorité empruntée; réserves empilées.

### C.2 ESPRIT template, redaction.md (the only style rules it has)
Phrases courtes (une idée par phrase), voix active, « Nous » ; sigles développés à la première occurrence ; termes anglais en italique sauf noms de produits ; typographie française ; **pas de superlatifs ni d'affirmations non vérifiables (« révolutionnaire », « le meilleur »)** ; aucun chiffre inventé ; paragraphes de 3 à 6 phrases ; pas de liste sans phrase d'introduction.

### C.3 ENSIAS skill style rules
Aucun point d'exclamation ; ton neutre et objectif ; présent de l'indicatif, conditionnel présent pour les hypothèses ; introduction générale en paragraphes, sans listes.

### C.4 Shubin-Wei: four AI traits + giveaways (translated into French for our use)
- **4.1 Mots sûrs et vides**, vrais dans n'importe quel rapport. Exemples : « revêt une importance majeure », « offre une nouvelle perspective », « jette des bases solides », « joue un rôle essentiel », « suscite un large intérêt », « à plusieurs niveaux », « dans une certaine mesure », « améliorer efficacement », « approfondir », « prendre en compte de manière globale ». Le test : *placée telle quelle dans un autre rapport, la phrase resterait-elle vraie ?* Si oui, la supprimer ou la remplacer par l'objet, le résultat et les conditions propres au rapport.
- **4.2 Construction symétrique et progressive** : « non pas… mais… », « plutôt… que… », « non seulement… mais encore… », « d'une part… d'autre part… », « de… à… jusqu'à… », réfutations sans adversaire. Énumérations : « premièrement, deuxièmement, enfin » en série, des triplets partout, des conclusions arrondies à trois points. Paragraphes : tous de même longueur, tous « phrase-thème + trois points + phrase de synthèse », sous-titres de même longueur et en parallèle. Correction : autant d'éléments qu'il y en a réellement ; deux, c'est deux ; au-delà, un tableau.
- **4.3 Prose trop lisse** : chaque paragraphe ouvert par « De plus », « Par ailleurs », « En outre », « Cependant », « Il convient de noter que » ; une première phrase qui reformule le titre ; une phrase-slogan en fin de paragraphe (« C'est précisément là que réside la clé ») ; des tirets pour enchaîner ; aucun nom, lieu ou condition précis ; désaccords et données inattendues aplanis ; réserves empilées. Correction : supprimer les connecteurs qui ne portent pas de logique ; écrire les objets précis, les détails de méthode et les résultats inattendus ; montrer les désaccords entre sources.
- **4.4 Voix d'assistant** : annonces (« Cette section présentera trois aspects », « Voyons maintenant »), formules de clôture (« En somme », « Au total », « Il ressort que », « On peut voir que »), s'adresser au lecteur (« vous », « nous espérons que ce travail sera utile », « veuillez noter »), auto-évaluation (« ce travail a systématiquement passé en revue… », « a donné de bons résultats », « présente une forte valeur pratique »), décoration (mots-clés en gras dans le texte, listes au lieu d'argumentation, sous-titres trop denses, un résumé à la fin de chaque section).
- **Priorités de réécriture** : 1) préserver le contenu (faits, chiffres, degré de certitude « peut-être / environ / préliminaire », conditions, portée, comparaisons, attributions ; ne pas transformer une corrélation en causalité ni « suggère » en « prouve » ; citations directes et noms propres intacts ; un paragraphe déjà clair est rendu *tel quel*) ; 2) respecter les conventions du genre (la nominalisation, le passif et les connecteurs nécessaires sont légitimes en registre académique) ; 3) seulement ensuite, retirer la « saveur IA ». Relire les premières et dernières phrases : si les supprimer ne fait perdre aucune conclusion, condition ou recommandation concrète, les supprimer sans les remplacer.
- **Chaque catégorie a son contre-exemple « à garder »** : « l'erreur vient de l'espacement des stations, non de la réponse des instruments » (le contraste corrige une erreur réelle) ; « premièrement… ensuite » pour de vraies étapes ; « cependant » qui porte une vraie opposition ; « peut-être » quand les preuves s'arrêtent là ; la section « organisation du mémoire » exigée par le règlement.
- **Indices de non-paternité (露馅), qui suffisent à eux seuls** :
  - restes de conversation (« d'après les documents que vous avez fournis », « voici la version révisée », « n'hésitez pas à me dire ») ;
  - auto-description du générateur (« en tant qu'IA », « à la date de mes connaissances », « je ne peux pas accéder au texte ») ;
  - espaces non remplis (« [insérer la figure 2] », « Université X », « XX/XX/XXXX », TODO, « Votre Nom ») ;
  - **auteur absent** (ses propres données appelées « les données fournies », son propre travail appelé « l'étude », les mots « l'utilisateur » ou « le prompt » dans le texte) ;
  - **au-delà du niveau et de l'expérience de l'auteur** (une série de références qu'il n'a pas lues, des dérivations qu'il ne peut pas expliquer, « suite à une enquête de terrain / des entretiens » qui n'ont jamais eu lieu) ;
  - restes de format machine (`**`, `#`, backticks, emoji, ponctuation anglaise dans du texte en langue locale, paragraphes non traduits, sous-titres et formats de liste identiques dans chaque section) ;
  - incohérence (le même nom, lieu ou chiffre écrit différemment selon les chapitres, des changements brusques de temps ou de ton qui sentent le collage).
- **S1** : « significatif » seulement à côté d'un test statistique. **N1** : pas plus de 5 nombres par paragraphe ; une série de valeurs va dans un tableau.

### C.5 PHY041 (English doctrine, useful in French too)
Delete filler words (« vraiment », « très », « fondamentalement », « essentiellement »); drop hedges unless there is genuine uncertainty; one term per concept; specific words (« exactitude », not « performance »); verbs early; few pronouns (« ce résultat montre », not « cela montre »); sentences averaging 15–20 words, nothing over 35; every paragraph has a topic sentence, and the first sentences alone should tell the chapter's story; no padding.

### C.6 Anti-example corpus (Israe app fallback text, useful as negative test fixtures)
« s'articule autour de la thématique suivante », « Dans un écosystème technologique en constante évolution », « répond à un besoin critique d'innovation, d'optimisation des performances et de scalabilité », « s'inscrit dans la transformation digitale », « garantir une haute disponibilité », « repose sur un découpage modulaire et rigoureux », « facilitant ainsi la maintenance évolutive », « une solution robuste répondant aux exigences », « a été un facteur clé dans la réussite », « ouvrent la voie à une intégration plus poussée ».

---

## (d) Jury evaluation grids found

**1. PFA-Designer `evaluation.md`**, a synthesis of the SupCom charter and the ESIP/ESSECT guides:
- Jury: président + rapporteur + examinateur (+ supervisors attending). Defense 30–60 min including questions.
- Criteria: (1) the written report: structure, clarity, scientific rigour; (2) the oral presentation: clarity, mastery, synthesis; (3) relevance of the results, methodology, prototype; (4) answers to questions; plus coherence between objectives and results. "Ask the school for its exact grid."
- QA checklist (★ = covered by the lint):
  - problem statement clear and measurable, and the intro objectives checked in the conclusion;
  - state of the art / benchmark with a justified choice;
  - methodology justified *and* evidenced (backlog, sprints, dates);
  - requirements traceable need → use case → feature → test;
  - diagrams match the code;
  - personal contribution separated from reused work;
  - tech choices justified (alternatives named);
  - tests with measured results;
  - honest, specific limits and perspectives;
  - ★ no placeholders left; ★ every figure and table referenced, with captions and sources; ★ citations ↔ bibliography; ★ no stock phrases and varied openers; ★ French typography; ★ page count within budget and annexes ≤1/3;
  - a visual check of the rendered pages (no overfull boxes, no orphan headings, no blank pages).

**2. ESIP Gafsa, « Fiche d'évaluation du Jury de Soutenance, PFE Cycle Ingénieur »** (an official Tunisian form; fetched from esip.tn, file APPENDIX_011):
- Jury: Président, Rapporteur, Encadrant ESIP, Encadrant industriel. A per-student column (up to 2 students).
- **C. Évaluation de la soutenance (/20)**
  - FORME: Présentation (2) · Expression orale (2) · **Qualité de la discussion : aptitude à dialoguer (4)**.
  - FOND: Mise en contexte du travail (2) · Description de la problématique (2) · **Conception de la solution (4)** · Réalisation et tests (2) · Maîtrise des connaissances théoriques (2).
- **D. Synthèse: Note PFE = 0.3 × Note du rapporteur + 0.4 × Note de la soutenance + 0.3 × Note des encadrants.** Then the jury's decision per student and remarks.
- Takeaways: Q&A (4/20) and design (4/20) weigh the most in the defense. The report itself is graded separately by the rapporteur (30 %), and the supervisors grade the internship work (30 %).

**3. ESPRIT** (per the template's guide): the official « grilles d'évaluation » are referenced but **not public**. The evaluation is spread over milestones: plan de travail (wk 3), three bilans périodiques, the 1re restitution (wk 9), the mid-term visit by the academic supervisor, the **2e restitution evaluated by an expert** (wk 21), V0 of the report (wk 18) and the final report (wk 26). Defense: 20–25 min plus a demo.

**4. Other Tunisian sources located but not parsed** (to fetch for our own research):
- ESSECT Guide PFE Consolidé 2024: grid in Annexe 1, criteria including topic relevance and methodological rigour (URL now 404).
- ISEAHM Guide PFE 2025–2026: grid in Annexe K.
- ISGIS charte PFE: oral + Q&A + deliberation, "according to the institute's form".
- ISETN « Préparer une soutenance »; ENSIT 2025–26 regulations; SupCom PFE charter; the FSGF guide (TNR 12, 1.5 spacing, 2.5 margins, ≤60 pp).

**5. Implicit grids in the other skills:** D's pre-submission checklist (about 50 items); E's hand-in checklist (13 items) and its two reviewer rubrics; F's macro/micro review checklist plus its "empirical-thesis weakness list"; J's "pre-submission checklist based on common jury critiques" (not public).

---

## (e) Ideas none of them have (what a best-in-class Tunisian skill should add)

**School knowledge**
1. **A school profile registry** (`profiles/esprit.yaml`, `insat`, `enit`, `ensi`, `supcom`, `isi`, `enetcom`, `ensit`, `fst`, `iset`, `isimm`, `esprim`, `polytech`, …). Each profile holds margins, font, spacing, alinéa, caption labels (« Fig. » vs « Figure »), pagination style (x/N), the order of the front matter, the official cover (background + field coordinates, or a docx → pdf conversion), mandatory pages (validation form, 4e de couverture, signature page), the bibliography style and its name (Bibliographie / Webographie / Netographie), the page budget, the defense duration and the milestone calendar. Each value comes **with its source and a confidence level**, and the skill asks the user to confirm the low-confidence ones. Today each competitor hard-codes exactly one school, or none.
2. **"Bring your guide" ingestion.** The student drops the school's PDF guide or note pédagogique; the skill extracts the rules into a profile, shows the diff against the defaults, and then **lints conformity against that profile**. E's rules extract does this conceptually, but only by hand and only for Chinese norms.
3. **Trilingual summaries: FR + EN + Arabic (ملخص)**, with polyglossia/bidi set up correctly, Amiri or Noto Naskh fonts, right-to-left keywords, and an equivalence check across the three. A mentions Arabic but implements nothing.
4. **Official numbers built in:** ministry header lines in both languages, a university → school hierarchy table, specialty names per diploma (Cycle d'ingénieur, Licence, Mastère professionnel/recherche), and the PFE vs PFA vs stage d'été distinction.

**Writing and anti-detection (legitimate)**
5. **A Tunisian-PFE cliché corpus.** Build it from real public reports (the A/E pattern families plus the strings every Tunisian report shares: « Je tiens à exprimer ma profonde gratitude », « pour sa disponibilité et ses précieux conseils », « Ce projet s'inscrit dans le cadre de l'obtention du diplôme », « Dans un contexte de transformation digitale », « une solution web/mobile permettant de… »). Score **similarity to that corpus** (n-gram overlap), because plagiarism tools such as Compilatio/Urkund, used by Tunisian universities, match exactly these.
6. **Stylometric self-consistency.** Measure sentence-length distribution, connector density, nominalisation ratio, type/token ratio and paragraph-shape variance **per chapter**, and flag chapters that diverge from the student's own baseline (sections the student wrote themselves, or their journal). This catches the "pasted from another writer" drift that E calls incohérence, numerically.
7. **A student voice sample.** Ask for 1–2 paragraphs the student wrote, or use their journal entries and commit messages; derive register markers (je/nous, sentence length, vocabulary level) and keep the generated text **within the student's level**, which E's "beyond the author's level" giveaway only names.
8. **Burstiness and perplexity awareness, without evasion.** Report a local "genericness" score per paragraph (share of sentences that are true of any project; concrete-entity density per 100 words: file names, endpoints, numbers, dates) and gate on it. This makes A's concrete-detail rule measurable.
9. **A defendability check per paragraph.** For each paragraph, generate the question a jury member would ask about it and confirm the student can answer it (a "viva rehearsal" over the actual text). It ties writing to the ESIP-style "aptitude à dialoguer" criterion (4/20).
10. **Decision log → prose.** Capture technical decisions as ADR records during the project (from commits, PRs and the journal) and compile them into the « choix technologiques justifiés » section with the alternatives that were really rejected. That gives genuine concrete detail no generic model can invent.

**Evidence and traceability**
11. **One traceability matrix generated and validated:** EF-xx → use case → backlog US → commit/PR → test → screenshot, rendered as an annex table. Fail if a requirement has no test or a use case has no requirement. (B has the IDs, A has the rule; neither checks the chain.)
12. **Diagram ↔ code verification.** Parse the models (Prisma, JPA, SQLAlchemy, Mongoose, Laravel Eloquent, Django) and the routes with ASTs (tree-sitter) instead of regexes. Diff the class diagram against the real entities and fields, and the sequence diagrams against the real controller → service → repository calls; fail on phantom classes and endpoints.
13. **UML from the code in PlantUML/Mermaid/TikZ with automatic layout**, plus **an automated overlap and crossing detector** on the rendered SVG (bounding-box intersections, edges crossing nodes) instead of B's "open the PNG and look".
14. **Measured-numbers ledger:** a `mesures.json` where every number in the report points to the command that produced it (test run, Lighthouse, k6, coverage), with a re-run option. The lint fails on any number in the text that is not in the ledger or in the student's answers. This merges D's final_results.json, A's facts-diff and B's « à mesurer ».
15. **Git-backed chronology:** a real Gantt chart of planned vs actual, from milestones and commits, plus a deviation table (B's « planning réel et écarts », automated).
16. **Citation verification adapted to Tunisian sources:** most PFE references are web pages and docs. Check URL liveness, fetch the title and date, add the archive.org snapshot and the consultation date automatically, prefer official docs (with Context7), and verify DOIs via CrossRef/OpenAlex/Semantic Scholar for the few papers. Flag Wikipedia-only bibliographies and fabricated-looking entries.

**Layout and QA**
17. **A rendered-PDF auditor that understands French and Tunisian conventions:** E's check_pdf ideas (float-only pages, >3 cm gaps, split captions, tables continuing without « (suite) ») plus orphan headings at page bottoms, widow lines, **one-line last pages of chapters**, the cover matching the profile (an image diff against the official cover), x/N pagination correct, the roman → arabic switch exactly at the introduction, landscape pages correctly rotated, and LoF/LoT not empty.
18. **Typography linter for French with LaTeX awareness:** espace fine insécable before ; ! ? and around « », `%` spacing, decimal commas in the text but not in code, ordinal exponents (1^er), « cf. », « etc. » without « … », capitalisation of « Figure » vs « figure », and the right abbreviations (« Fig. » only if the profile wants it).
19. **Overfull-box gating with auto-fixes:** detect the source line from the log, then apply known remedies (`\texttt` breaks, xurl, tabularx, `\linewidth`, splitting long identifiers).
20. **Eval suite for the skill itself:** trigger evals in French, Tunisian dialect (« 3awenni fi rapport PFE ») and English; task evals on fixture repos (Laravel+Next, Spring+Angular, Flutter+Firebase, ML notebook); graded checks (no fabricated numbers, audit passes, profile conformity, no giveaways). E is the only one with evals, and theirs are not for this domain.

**Lifecycle and defense**
21. **Milestone-aware mode:** the skill knows where the student is (week N of 26, or days until the dépôt or soutenance) and proposes the right deliverable: plan de travail, V0, restitution deck, final report. That means backward scheduling (J) plus the school calendar (B), for every school profile.
22. **A jury simulator.** Three subagent personas (président: rigour and coherence; rapporteur: has read the whole report, picks at inconsistencies; encadrant industriel: business value, deployment) grade the report and slides **using the school grid** (e.g. the ESIP /20 criteria and the 0.3/0.4/0.3 weights) and produce a predicted mark band, the top-10 likely questions with suggested answers drawn from the report, and the weakest page.
23. **Defense kit:** slides from the same facts (a title-message rule, E's anti-AI-template look rules), a speaker script in the notes plus a cue sheet, **a demo script with a recorded-video fallback**, a timing rehearsal, and "questions pièges" per chapter (stack choice, security, scalability, what you would redo, the personal part).
24. **Supervisor feedback loop:** import annotated PDF comments (pymupdf annotations) or Word comments, triage them as valid / optional / disagree (E's rebuttal table), apply the accepted ones, produce a « réponses aux remarques » table, and version the report (v0.1 → v1.0, with B's version bump) with a diff PDF (latexdiff) for the encadrant.
25. **Confidentiality redaction mode:** detect client names, internal URLs, IPs, emails and secrets from the host company's repo; propose anonymised aliases (« Client A »); produce a public version and a confidential version from the same source (B only warns).
26. **Plagiarism pre-check:** n-gram overlap against the student's own sources (fetched pages) to catch passages paraphrased too closely, with a report before Compilatio does it.
27. **Word parity:** many Tunisian schools ask for a .docx alongside the PDF. Generate a docx from the same source with the same profile (E has the engine, A only points to the docx skill), plus a final PDF/A export for archival deposit.
28. **Handoff dashboard:** a single HTML/MD page listing remaining `[À COMPLÉTER]` items, unverified citations, unmeasured numbers, failing checks, the page budget, the milestones and a jury-readiness score. One place for the student to see what blocks submission.
29. **Honest AI-use statement generator:** some schools now ask for a « déclaration d'utilisation de l'IA ». Generate an accurate one from the session log (what the agent did vs what the student did), which strengthens A's disclosure rule and is far safer than any evasion.
30. **Cross-deliverable coherence (B's idea) automated as a fact graph:** every identity fact, number, actor, requirement and date is a node with its occurrences across the report, slides, cahier, diagrams and journal, and a diff appears on any change (B's /pfe-coherence is a manual grep procedure).

### Must-match baseline (the minimum to beat the field)
Repo recon + fact JSON (A) · one-batch interview + stop-and-ask with recommended options (A+E) · school-template-wins + profiles (A, extended) · per-project-type chapter plans (A) · single source of truth + coherence audit (B) · French AI-tell catalogue + per-file lint + facts-diff humanize guard (A) · giveaways class + four traits + preserve-content priority (E) · placeholder figures + `\todo` switch (B) · UML correctness rules + visual check (B) · citation verification via 3 databases (D/E) · cross-ref audit (D) · rendered-PDF layout audit (E) · build-log CI gate (B) · two reviewer subagents (E) · parallel chapter agents with a data-first gate, glossary and label prefixes (D) · deliverables-only output + workdir + backups + rebuttal table (E) · journal, cahier and slides from the same facts (B) · defense question bank + demo fallback (A/J) · honest disclosure, no evasion tricks (A) · skill evals (E).
