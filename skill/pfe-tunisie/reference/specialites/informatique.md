# Informatique : génie logiciel, web/mobile, BI, réseaux, cybersécurité, DevOps

Evidence: 19 real Tunisian reports (ESEN, ISI, ISET Radès/Gafsa, EPMPT, INSAT, ESPRIT, UCAR; 2012–2026) plus the INSAT notes « Pour bien écrire un rapport » (Sfaxi & Yousfi). Full detail is in `sources/02-reports-informatique-ia.md`.

## Pick the methodology first (it decides the plan)
| Methodology | Use when | Report shape |
|---|---|---|
| **Scrum** (default since about 2018: 10 of 19 reports) | Software built in increments in a company | Cadre → Besoins + backlog → **one chapter per sprint** (or per release) → [Déploiement/Tests] |
| 2TUP / RUP / cascade | Older or classic setting, or the supervisor asks for it | Cadre → Besoins → Conception → Réalisation |
| Kanban | Continuous-flow work (support, maintenance) | Like Scrum, organised by module |
| CRISP-DM | **Data-first** project, where the model is the deliverable | See `data-ia.md` |

Even when Scrum is chosen, chapter 1 compares methodologies in a table (cascade / V / RUP / 2TUP / Scrum / XP / Kanban → justified choice). Juries ask « pourquoi Scrum ? ».

## Canonical plan: génie logiciel with Scrum (ingénieur 70–100 p, licence 50–70 p)
**Chapitre 1 — Cadre général du projet** (personalise the title: « Cadre général du projet X »)
- Introduction
- Présentation de l'organisme d'accueil: activities, organigramme (figure), and why the project matters to it. Keep it to 2–4 pages; a longer section reads as advertising.
- Contexte du projet → **Problématique**
- Étude de l'existant: 2–4 competing products, or the current manual process, compared criterion by criterion (`comparatif` table with \oui/\non) → **Critique de l'existant**
- Solution proposée + objectifs (measurable)
- Méthodologie: comparison table → choice of Scrum → roles (PO = encadrant entreprise, Scrum Master, équipe) → events and artefacts → tool (Jira/Trello)
- Langage de modélisation (UML) · Planning prévisionnel (**Gantt**, `ganttchart`)
- Conclusion with a transition to chapter 2

**[Ingénieur] Chapitre 2 — État de l'art et choix technologiques**
Concepts → comparison of frameworks, databases and cloud options (benchmark table) → justified stack. Each choice gets a criterion table, not marketing copy.

**Chapitre — Analyse et spécification des besoins** (or « Sprint 0 »)
- Acteurs (table: actor | role)
- Besoins fonctionnels by actor (numbered list BF1…) · Besoins non fonctionnels (performance, sécurité, ergonomie, maintenabilité, disponibilité), each stated so it can be tested
- Diagramme de cas d'utilisation global
- **Backlog produit** (`backlogproduit`: ID | « En tant que… je veux… afin de… » | priorité MoSCoW | story points)
- Planification des releases/sprints (`planningsprints`)
- Architecture logique (layers, MVC) + physique (deployment diagram), and the work environment if it is not given its own chapter
- Conclusion

**Chapitres — Sprint n « titre fonctionnel »** (one chapter per sprint, or one per release holding 2–3 sprints; both are accepted)
1. Introduction (the sprint goal)
2. Backlog du sprint (`backlogsprint`: user story → tâches → heures)
3. Spécification fonctionnelle: CU du sprint + **raffinement** + **description textuelle** (`fichecu`: Nom, Acteurs, Pré-conditions, Scénario nominal, Scénarios alternatifs, Post-conditions)
4. Conception: diagramme de séquence système then détaillé (objets that **exist in the class diagram**), diagramme de classes participantes, [activité/états]
5. Réalisation: screenshots **following one scenario**, each captioned and commented in 1–2 lines
6. Tests (unitaires/intégration: what was tested and the result)
7. Revue / rétrospective du sprint (done vs planned)
8. Conclusion + transition

**Chapitre — Réalisation / Déploiement** (if not folded into the sprints)
Environnement **logiciel** (`environnementlogiciel` table: outil | version | rôle). Describe hardware **only if it affects the application** (INSAT: « Windows ou Ubuntu n'a aucune importance »). Global architecture, deployment diagram, global class diagram / DB schema, CI/CD, Docker.

**[Ingénieur] Chapitre — Tests, qualité et déploiement**: test strategy, coverage, performance, security (OWASP), pipeline.

## LLM / RAG / agent feature inside a software PFE (2025–26 pattern)
Make it **one sprint** (usually the last one), not a separate report type. Add these subsections:
- architecture: ingestion → chunking → embeddings → vector DB → retrieval → LLM → guardrails
- comparison table of LLM providers and models (quality, cost per 1M tokens, latency, data residency, licence)
- prompt / agent design (system prompt, tools)
- **evaluation**: test set + metrics (faithfulness, answer relevance, exact match, latency, cost per request)
- limits: hallucination, confidentiality of company data

## BI / décisionnel
Contexte (operational systems and their limits) → Besoins (KPIs, « metrics », actors) → Conception: **modèle dimensionnel** (star/constellation, facts, dimensions, granularity) → **ETL** (staging, transformation, loading; Talend/SSIS/Python) → Restitution (Power BI/Tableau dashboards, each answering a stated KPI) → [prediction module]. Name the methodology: Kimball, or GIMSI for performance dashboards.

## Réseaux / cybersécurité / DevOps
Étude préalable (current architecture **diagram** + critique) → État de l'art (concepts; **tool comparison tables**: Wazuh vs ELK vs Splunk, Jenkins vs GitLab CI, K8s vs Swarm) → Spécification (needs, target architecture, topology, addressing plan, VLANs) → Mise en place (configuration steps; long configs go to the annexes) → **Tests and validation** (attack simulation, failover, load tests with measured figures) → Conclusion. SOC and cyber reports also run in sprints now (ANCS SOC report: 4 sprints). Cite the standards: ISO/IEC 27001/27002, NIST CSF, OWASP Top 10, MITRE ATT&CK, and the ANCS guidelines (Tunisia).

## Mandatory figures and tables (jury checklist)
Organigramme · comparison of existing solutions · methodology comparison · technology benchmark · Gantt · global use-case diagram · product backlog · sprint planning · ≥ 1 textual use-case description per sprint · **2–3 sequence diagrams, and not authentication** (INSAT) · class diagram with layers/packages (**not a copy of the DB tables**) · architecture + deployment diagrams · scenario screenshots.

## Jury criticisms specific to IT reports
1. Generic titles such as « Conception » or « Réalisation » with no project name.
2. Several pages describing the student's laptop.
3. Screenshots dumped with no scenario.
4. Code in the body; it belongs in the annexes, with snippets of 15 lines at most.
5. Authentication used as the showcase sequence diagram.
6. Class diagram identical to the tables, with IDs everywhere.
7. State of the art written as a catalogue, with no analysis of why existing solutions fall short.
8. Technology choice with no justification.
9. Conclusion written as « expérience enrichissante » with no perspectives.
10. Objectives from the introduction not checked off in the conclusion.
11. Exposing the company's confidential data.
