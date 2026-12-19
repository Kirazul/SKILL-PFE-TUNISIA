# 02 — Real Tunisian PFE reports: informatique / génie logiciel / data / IA / cyber / réseaux

Research date: 2026-12-19. Scope: real reports and the LaTeX templates Tunisian students actually use, so that a
report-writing skill can reproduce their conventions. Sibling files: `00-existing-skills-and-templates.md`,
`01-school-guides.md`, `03-…`, `04-…`.

How the evidence was gathered and how far to trust it:
- **GitHub (best source):** the chapter and section headings were pulled straight from the `.tex` sources, so they
  are verbatim. School and year come from the cover-page `.tex`, the README or the repo description; where none of
  them names the school, it is marked "not stated".
- **SlideShare:** the tables of contents came from the page text, through a summarizer. Headings are near-verbatim,
  and numbering slips are kept as the source has them.
- **Scribd:** pages are mostly paywalled or truncated, so only partial tables of contents were recovered. Each one
  is flagged.
- memoireonline.com and several `*.rnu.tn` PDFs timed out or returned 404 during this session. Facts from those
  sources rest on search snippets only and are flagged.

---

## 1. Corpus: 19 real reports

| # | Source (URL) | School | Level | Year | Topic | Method |
|---|---|---|---|---|---|---|
| R1 | https://fr.slideshare.net/slideshow/rapport-du-projet-fin-detudes-112787020/112787020 | EPMPT (École Polytechnique Méditerranéenne Privée de Tunis) | Ingénieur, Informatique décisionnelle | 2017-18 | Web reporting/statistics app for Tunisie Telecom communication rejects (Spring Boot, Thymeleaf) | **2TUP** + UML |
| R2 | https://www.slideshare.net/slideshow/rym-dakhli-pfe2018/227927143 | ISET Radès, dept TI | Licence appliquée DSI (code DSI-18-17) | 2017-18 | CRM web platform (.NET, Azure), report in English | **Scrum** + "Sprint Zero" + IEEE 830 SRS |
| R3 | https://fr.slideshare.net/slideshow/front-office-back-office-caisse/59388722 | ISI (Univ. Tunis El Manar) | Master pro SSICE | 2015-16 | Point-of-sale front office/back office (JSF, Spring, Hibernate, Oracle) | **Scrum + XP** (TDD, pair programming), iceScrum |
| R4 | https://fr.slideshare.net/slideshow/mon-rapport-mmoire-de-master-de-stage-pfe-pour-lobtention-du-diplme-national-de-master/230147436 | ISI El Manar | Master pro SSICE | 2018-19 | Secure HR web app (Django) | **Cascade** (waterfall) + UML |
| R5 | https://fr.slideshare.net/slideshow/conception-et-dveloppement-dune-plateforme-dimportexport-avec-paiement-en-ligne/87574881 | ESEN (Univ. Manouba) | Licence appliquée, Commerce électronique | 2016-17 | Import-export marketplace with online payment (PHP/MySQL) | **Scrum** (compared against RUP, 2TUP and XP), 10 sprints in 5 releases |
| R6 | https://www.memoireonline.com/11/12/6484/m_Conception-et-realisation-dune-application-de-gestion-des-marches-par-appel-doffres-au-sein0.html | ISI | Ingénieur | 2012 | Call-for-tenders management app for ETAP | "Méthodologie adoptée" (not recovered). Only the chapter titles were recovered. |
| R7 | https://www.memoireonline.com/03/23/13987/m_Systme-de-gestion-des-exclusions-des-lves0.html | ISET Gafsa | Licence appliquée TI | 2016-17 | Student-exclusion management system for a lycée | Not stated (3-tier, UML). Structure inferred from the list of figures. |
| R8 | https://www.slideshare.net/slideshow/bi-project-report/231228856 | ISET Radès | Master BI | 2017-18 | Sales BI for a fast-fashion company (Talend ETL, star schema, Tableau) | None named (de facto Kimball). In English. |
| R9 | https://fr.scribd.com/document/1093418050/Samar-Rapport-Final-pdf | Not stated (host: Ooredoo Tunisie, Data Science dept) | Ingénieur | ~2025-26 | HR turnover: BI, prediction, segmentation (CatBoost F1 78.88 %, ROC-AUC 85.55 %, PCA, K-Means; Talend, PostgreSQL, Power BI, Angular + FastAPI) | **CRISP-DM**. Partial TOC (chapters 1–3). |
| R10 | https://github.com/Amira-BOUAFIF/pfe-nids-report | University of Carthage, "Software Engineering and Information Systems" | Ingénieur (two students) | 2025-26 | ML network intrusion detection system (NIDS), containerised and orchestrated | **CRISP-DM + UML** |
| R11 | https://github.com/MohamedDhiaSleimi/report-pfe | ISET, DSI track | Licence | 2025-26 | Production/traceability platform for MAVISION, with a sprint 5 "AI assistant" (Node, Python agent, Flutter). In English. | **Scrum**, 5 sprints, one chapter per sprint |
| R12 | https://github.com/salmaelheni/pfe-salma-ingenieur-rapport | Not stated (repo name says "ingénieur") | Ingénieur | 2025-26 | Dematerialised administrative services platform; sprint 5 adds a RAG chatbot (vector DB, LLM provider) | **Scrum**, 2 releases, 5 sprints |
| R13 | https://github.com/WiemSayeh/rapport_pfe | Not stated (host: Qartis Technologies) | PFE | 2025-26 | Automotive e-commerce + ERP (Spring Security/JWT, n8n automation) | **Scrum**, 5 sprints, "Bilan du sprint" |
| R14 | https://github.com/IMENBOUSSETTA/Rapport-PFE | Not stated (host: DECADE, client ETANCO) | PFE | 2025-26 | GenAI product-enrichment microservice integrated into SAP Commerce Cloud | **Scrum** (organised by module, not one chapter per sprint) |
| R15 | https://github.com/bendhiamalak/rapport_pfe | Not stated (host: PraxySanté) | PFE | 2025-26 | "ReportBot" (healthcare reporting bot) | Ch.1 only in the repo |
| R16 | https://github.com/AtriOmar/pfe-report | Compiled with the **ISI class `isipfe.cls`** (2016) | PFE | 2025-26 | "Riaya", an AI-first, voice-first medical booking platform (Next.js, Twilio, OpenAI Realtime, BullMQ). In English. | **Kanban** (compared with Scrum and the V-model) + BPMN |
| R17 | https://github.com/mootezbourguiba/My_PFE_Report | Not stated (host: AVIONAV) | Ingénieur | ~2026 | Avionics telemetry simulation + anomaly-detection engine + dashboard | **Scrum** (Sprint 0–3) + state of the art + test/validation chapter |
| R18 | https://fr.scribd.com/document/975462017/Smart-Story-Rapport | ISIMA Kairouan (per search snippet) | Stage/PFE | 2025-26 | Deep learning for interactive children's story reading (expressive TTS + dialogue) | **CRISP-DM**. Abstract only. |
| R19 | https://fr.scribd.com/document/1064907803/a | ISSAT Sousse (per search snippet) | PFE | n/a | Embedded people counting (YOLO on Raspberry Pi) | Abstract only |

Leads that were found but not opened (kept for follow-up):
- ESPRIT PFE report by Lina Meddeb: https://www.slideshare.net/LinaMeddeb1
- DevOps PFEs on Scribd: Poulina Group with GitLab, Kubernetes and Prometheus
  (https://www.scribd.com/document/653786417/Rapport-Pfe), and https://www.scribd.com/document/729282247/Rapport-PFE-DevOps-1
- SOC/Wazuh PFE at the Agence Nationale de la Cybersécurité, 2025-26, 4 sprints
  (https://fr.scribd.com/document/1061071231/IMEN-Rapport)

Excluded as non-Tunisian (they surface constantly in search; do not use them as models): univ-bejaia.dz,
univ-blida.dz, univ-guelma.dz, ummto.dz, Mostaganem (slideshare 251565050), FSBM Casablanca (slideshare 70433593),
and the Moroccan ENSA/FST templates.

### 1.1 Tables of contents (verbatim, page numbers dropped)

**R1, EPMPT 2018, 2TUP (classic 4 chapters):**
Introduction générale
- **Ch.1 CONTEXTE GENERAL:** Introduction · Organisme d'accueil (Histoire, Activité, Organisation structurelle) ·
  Contexte du projet · Etude et critique de l'existant · Problématique · Solution proposée et objectifs globaux du
  projet · Limite exigée de la solution · Choix méthodologique (Méthodes agiles, 2TUP) · Conclusion
- **Ch.2 ANALYSE ET SPECIFICATION DES BESOINS:** Spécification des besoins (fonctionnels / non fonctionnels) ·
  Identification des acteurs · Diagrammes des cas d'utilisation et identification des scénarios (global + 7
  « Cas d'utilisation "X" » raffinés) · Conclusion
- **Ch.3 CONCEPTION ET CHOIX TECHNOLOGIQUES:** Conception détaillée (Modélisation statique : diagramme de classes ;
  Modélisation dynamique) · Conception architecturale (Diagramme de déploiement, Architecture logique) · Choix
  technologiques (Côté serveur, Côté client)
- **Ch.4 REALISATION:** Environnement de travail (matériel, logiciel) · Phase d'implémentation (one subsection per
  screen: Authentification, menu principal, onglets…)

Conclusion générale · Webographie · Annexes (Interfaces finales)

**R2, ISET Radès 2018, Scrum (in English):**
- General Introduction
- 1 Project's Frame: host company · purpose · state of the art (CRM, cloud) · agile methods, comparison, choice of
  Scrum
- 2 Sprint Zero: SRS (IEEE 830: purpose, scope, terminology, general description, minimal up-front design) · product
  backlog · technical choices
- 3 Sprint 1 "Accounts Management": sprint planning + sprint backlog · Daily Scrum (analysis by use cases; design by
  class and sequence diagrams; implementation; testing) · sprint review & retrospective
- 4 Sprint 2 "Ticketing System": same layout as Sprint 1
- General Conclusion and Perspectives · Bibliography and Netography
- Appendices: Scrum overview, academic meeting minutes, sprint planning, daily scrum, sprint review, story
  prioritisation

**R3, ISI master 2016, Scrum + XP, release-per-chapter:**
- Ch.1 Etude Préalable: organisme (entreprise, activités, organigramme) · Etude de l'existant (analysis of 2
  competing products, XL POS and EBP Caisse) → Solution proposée · Contexte et motivation (contexte, but, travail
  demandé) · Langage et méthodologie de conception (Pourquoi Scrum)
- Ch.2 Planification et spécification des besoins: Capture des besoins (acteurs, BF, BNF) · Planning du traitement
  des cas d'utilisation (priorités) · Prototypage des interfaces · Pilotage du projet avec Scrum (outils, équipe et
  rôles, backlog du produit, diagramme des cas d'utilisation global, architecture logique, planification des sprints)
- Ch.3 Release 1, Ch.4 Release 2, Ch.5 Release 3. Each sprint repeats the same block: Spécification fonctionnelle
  (diagramme de CU + description textuelle) → Conception (diagramme de séquence système, diagramme des classes) →
  Codage → Test (tests unitaires)
- Ch.6 La phase de closure: environnement (développement / test / production), environnement logiciel, langages,
  frameworks · Déploiement (diagramme de déploiement, interfaces)
- Conclusion et perspectives · Annexe A (rules for turning the class diagram into a relational model) ·
  Bibliographie

**R4, ISI master 2019, cascade (waterfall):**
1 Présentation de l'organisme d'accueil et étude de l'existant (cadre, organisme : activités, services,
organigramme ; description du projet ; problématique) · 2 État de l'art (définitions, historique, solutions
existantes, étude comparative des solutions) · 3 Solution proposée (objectifs, acteurs, BF/BNF, choix
méthodologique, langage de modélisation, **diagramme de GANTT**, CU général, **raffinement des cas d'utilisation**
×5) · 4 Conception (architecture MVT, UML + justification, vue statique, vue dynamique, séquences) · 5 Réalisation
(environnement matériel / logiciel / langages ; travail réalisé = interfaces by role) · Conclusion générale ·
Bibliographie · Annexes

**R5, ESEN licence 2017, Scrum with 5 releases (the "one chapter per release" pattern, at its longest):**
- I Étude préalable: organisme, organigramme · cadre (étude de l'existant: jumia.com.tn, promo.tn, wiizzstore.com ;
  critique de l'existant ; solution proposée) · méthodologie (comparaison des méthodologies, choix, Scrum,
  caractéristiques)
- II Spécification des besoins: acteurs, BF by interface, BNF · formalisation des besoins · Répartition des tâches
  (Backlog produit, structuration en packages, sprints, releases)
- III–VII Release n: Introduction · Backlog du release · then per sprint: Spécification fonctionnelle · Conception
  (DSS, diagramme de séquence détaillé, diagramme d'activité, diagramme de classe) · Réalisation · then Conclusion
- VIII Réalisation: environnement (architecture de déploiement, client/serveur, matériel, logiciel, technologies) ·
  diagramme de classe général · schéma de la base de données
- Conclusion générale · Nétographie · Glossaire · Annexe

**R6, ISI ingénieur 2012 (chapter titles only):**
Présentation générale (entreprise d'accueil, étude de l'existant, méthodologie adoptée) · Spécifications et analyse
des besoins · Conception · Implémentation et réalisation · Conclusion générale.
Chapter 1 opens with « Dans ce chapitre, nous exposons le contexte général de notre projet. »

**R8, ISET Radès master BI 2018 (BI variant, in English):**
1 Project context (operational systems: web, mobile, desktop; limits of operational systems) · 2 Requirements
Analysis and application design (existing solutions, requirements, **metrics**, project design: Sales Fact,
Cancelled Sales Fact) · 3 Implementation (environment, ETL techniques, Staging, Transformation and Load,
Transformation through Views) · 4 Data Visualization (Tableau, dashboards) · Bibliography

**R9, Ooredoo / CRISP-DM data science (partial):**
- Ch.1 Présentation du projet: organisme d'accueil · contexte / problématique · objectifs · spécification des
  exigences · **Méthodologie CRISP-DM** · **Organisation du projet selon CRISP-DM** (table mapping phases to
  chapters) · environnement technique · architecture générale de la solution
- Ch.2 Compréhension métier et des données: problématique métier et objectifs, questions analytiques ;
  présentation du jeu de données, groupes de variables, exploration structurelle, distributions numériques et de la
  cible, évaluation initiale de la qualité des données
- Ch.3 Construction de variables, entrepôt de données et ETL: création et analyse des variables, jeu de données
  analytique ; modèle dimensionnel, schéma en étoile ; ETL Talend (dimensions, faits) ; validation PostgreSQL ;
  pipeline global des données
- Ch.4–5 not recovered. The abstract shows they cover modelling (classifiers compared and tuned, PCA, K-Means),
  evaluation (F1, ROC-AUC) and deployment (Angular + FastAPI + Power BI).
- The report flags that the data is **synthetic** and the models are "prototypes analytiques". Juries reward this
  kind of honesty.

**R10, NIDS 2025-26, CRISP-DM + UML (the AI/ML-engineering shape):**
- Ch.1 Project Context: company (services, vision) · study of the existing · criticism of the existing · proposed
  solution · **project pipeline** · methodology and modeling language (CRISP-DM, UML)
- Ch.2 Requirements Specification: FR, NFR, actors, use case diagram
- Ch.3 Conceptual Design: sequence diagrams (« Trigger Network Analysis », « View Alerts List »), class diagram
- Ch.4 Data Collection and Preparation: data collection (**dataset comparison**, dataset overview) · data
  understanding (initial exploration, description, exploration, quality) · data preparation (cleaning, feature
  engineering, label encoding, train/test split)
- Ch.5 Modeling and Evaluation: **state of the art** · adopted approach · training and optimization (initial setup,
  baseline training, iterative experiments, final model configuration, hyperparameter tuning, adding thresholds,
  final results)
- Ch.6 Realization: tools · model integration · deployment (containerization, orchestration, inter-service
  communication) · user interfaces
- General Conclusion. Bibliography and **Webography printed separately** (biblatex `keyword=web`).

**R11, ISET DSI 2025-26, Scrum (licence, one chapter per sprint):**
- Ch.1 Global Project Context: host company (overview, expertise) · project context · state of the art (subject
  overview, problem statement, study of the existing situation, critical analysis, proposed solution, objectives,
  adopted methodology)
- Ch.2 Requirements Analysis and Specification: actors, requirements, global use case · **Backlog Features** ·
  **Sprint Plan** · global architecture (physical, software) · work environment
- Ch.3–7 Sprint n « title »: Sprint Backlog · Design (detailed use case, **textual use case description**, sequence,
  class) · Implementation (backend, REST API, frontend) · Testing and Validation (integration, system)

**R12, ingénieur 2025-26, Scrum by release:**
- Ch.1 Étude préalable: organisme (vision et mission, engagements qualité, secteurs) · contexte général (cadre,
  contexte, problématique, **étude de l'existant : benchmark des plateformes de référence**, solution proposée) ·
  méthodologies (traditionnelles, agiles, **synthèse**, méthode adoptée : Scrum) · modélisation UML · planification
- Ch.2 Spécification des besoins: acteurs, BF, BNF, **backlog du produit**, CU global, diagramme de classe ·
  structuration et planification des sprints (rôles, planification) · environnement matériel et logiciel ·
  architecture (logique, physique)
- Ch.3 Release 1 (Sprints 1–3) and Ch.4 Release 2 (Sprints 4–5). Each sprint repeats: Backlog du sprint ·
  spécification fonctionnelle · CU du sprint · classe du sprint · **raffinement et description textuelle** of one
  key CU · séquences of that CU · réalisation · **Revue du sprint**
- Sprint 5 (the AI part) adds: architecture de l'assistant conversationnel · base de données vectorielle · choix du
  fournisseur LLM et configuration des clés API

**R13, 2025-26, Scrum:**
- Ch.1 Étude préalable: organisme (domaines, technologies, client) · présentation · motivation et problématique ·
  étude de l'existant (e-commerce, ERP, solutions sectorielles, **comparaison des solutions existantes**) ·
  méthodologie (Scrum, rôles, sprint planning, outil)
- Ch.2 Spécification des besoins et analyse: besoins · environnements techniques · architecture (physique, logique)
- Ch.3–7 Sprint n: Analyse du sprint (Sprint Backlog) · Conception (CU, séquence, classes) · [Architecture de
  sécurité: Spring Security, JWT] · Réalisation · **Bilan du sprint**

**R14, 2025-26, GenAI + SAP (organised by module, not by sprint):**
- Ch.1 Contexte général: organisme and client · **Concepts de base** (e-commerce, SAP Commerce Cloud, IA
  générative, grands modèles de langage) · cadre (étude de l'existant) · problématique et solution · méthodologie
  (Scrum elements, roles, feedback loop)
- Ch.2 Conception, Modélisation et Architecture: besoins · modélisation (CU, séquence, activités) · architecture
  globale (components, communication, flux) · **justification des choix architecturaux / technologiques**
- Ch.3 Module d'enrichissement et de validation: microservice, generation, translation, response format,
  validation/quality control
- Ch.4 Intégration dans SAP Commerce Cloud: layers, REST, data-model extension, Backoffice UIs, workflows,
  end-to-end scenario, email notifications
- Conclusion et perspectives · Annexe

**R16, ISI class, Kanban, AI voice agent (in English):**
- Ch.1 Context, Presentation, and Needs Analysis: host · product (value proposition, pillars, business model) · FR
  by actor · NFR (performance, security, scalability, resilience, UX, regulatory) · existing solutions (Doctolib,
  local directories, classic IVR) + **comparative table and positioning** · BPMN
- Ch.2 Project Management Methodology and Modeling: Kanban (principles, pros, cons) · **comparative table Kanban vs
  Scrum vs Waterfall (V-Model)** with a cited source · justification · UML (CU, ERD, sequence, activity,
  **deployment**) + BPMN
- Ch.3 Technical Architecture, Implementation, and Deployment: architecture (microservices, event-driven) · stack ·
  screenshots per role and per console (Twilio, Azure, BullMQ, GitHub Actions, Docker) · security · **technical
  challenges and solutions adopted**

**R17, AI/telemetry 2026, Scrum + ML (8 chapters, the longest shape in the corpus):**
Company presentation · **State of the Art and Project Positioning** · Requirements Analysis and Scrum Methodology ·
**Sprint 0: Initialization and Architecture** · Sprint 1: Telemetry Simulation · Sprint 2: Anomaly Detection Engine
· Sprint 3: Dashboard and Integration · **Testing, Validation and Discussion** · General Conclusion · Annexes
(traceability, **ethics / AI reproducibility**, final checklist).
The front matter also includes an "integrated referential".

### 1.2 What the corpus shows
- **Methodology frequency:** Scrum 10, CRISP-DM 4, 2TUP 1, waterfall 1, Kanban 1, Scrum+XP 1, none named 2.
  2TUP and RUP show up mostly as foils in the comparison table ("Comparaison entre les différentes
  méthodologies → choix de Scrum"). Since about 2018, Scrum is the default for software PFEs.
- **AI is now a sprint, not a report type.** In 2025-26 software PFEs, AI/LLM/RAG features usually appear as the
  last sprint (R11, R12) or as one module (R14). The sprint still follows the software template, with a few added
  subsections: vector DB, LLM provider choice, API keys, prompt/agent architecture. Only data-first projects (R9,
  R10, R18) switch the whole report to CRISP-DM.
- **Language:** French dominates. English is common in ISET Radès (R2, R8), the INSAT template, the University of
  Carthage NIDS report and the ISI class (R16). Licence reports can be in English too.
- **Lengths seen:** licence about 50–70 pages, ingénieur about 70–100, with 4 to 8 chapters. The ESPRIT guide (via
  the zied-snoussi template) says « environ 40 pages hors annexes » for the body. Other sources say ≈ 20–25 pages
  per chapter, and an FSGF guide caps it at 60 pages (cited in sinfoo/PFA-Designer, see §5).

---

## 2. Canonical structures, by sub-field

### 2.0 Liminary pages (identical everywhere)
Page de garde (official school model) → [ESPRIT: formulaire de validation du dépôt] → Dédicace(s) (one per student
in pairs) → Remerciements → [Résumé/Abstract here or on the back cover] → Table des matières → Liste des figures →
Liste des tableaux → Liste des abréviations/acronymes → **Introduction générale** → chapters → **Conclusion générale
(et perspectives)** → Bibliographie / Webographie (Nétographie) → Annexes → 4e de couverture (résumé FR + abstract
EN [+ ملخص AR] + mots-clés).

Front matter uses Roman page numbers and starts Arabic numbering at the Introduction générale. The introduction and
conclusion générales are `\chapter*` added to the table of contents. They are **not** numbered chapters.

### 2.1 Génie logiciel / web / mobile, Scrum (the dominant shape)
1. **Cadre général du projet** (also titled *Contexte général*, *Étude préalable*, *Présentation générale*)
   - Introduction
   - Présentation de l'organisme d'accueil: activités / services, organigramme
   - Cadre / contexte du projet → Problématique
   - Étude de l'existant (2–4 competing products or the current manual process) → **Critique de l'existant**, usually
     a comparative table of criteria × solutions
   - Solution proposée (+ objectifs)
   - Méthodologie de travail: comparison table (cascade / V / RUP / 2TUP / Scrum / XP / Kanban) → justified choice of
     Scrum → roles (PO, Scrum Master, team) → events and artefacts → tool (Jira, Trello, iceScrum)
   - [Langage de modélisation: UML] · Planning prévisionnel (**Gantt**) · Conclusion
2. **Analyse et spécification des besoins** (in older reports *Sprint 0 / Planification*)
   - Identification des acteurs
   - Besoins fonctionnels (by actor)
   - Besoins non fonctionnels (performance, sécurité, ergonomie, maintenabilité, disponibilité)
   - Diagramme de cas d'utilisation global
   - [Raffinement / description textuelle of the main use cases: résumé, acteurs, pré-conditions, scénario nominal,
     alternatives, post-conditions]
   - **Backlog produit** table: ID, user story « En tant que… je veux… afin de… », priorité (MoSCoW), estimation in
     story points
   - **Planification des releases / sprints** (table or Gantt)
   - Architecture (logique and physique, or deployment diagram) and environnement de travail are often placed here,
     as "Sprint 0"
   - Conclusion
3. **Sprint n « titre fonctionnel »**: one chapter per sprint, or one chapter per *release* holding 2–3 sprints
   - Introduction
   - Backlog du sprint (user stories → tâches → estimation)
   - Analyse / Spécification fonctionnelle: CU du sprint, raffinement, description textuelle
   - Conception: diagramme de séquence (système then détaillé, i.e. *objet*), diagramme de classes (participantes),
     [activité, états]
   - Réalisation: interfaces (scenario-driven screenshots)
   - Tests (unitaires, intégration)
   - **Revue / rétrospective / bilan du sprint**
   - Conclusion
4. **Réalisation / Phase de clôture** (sometimes merged into the sprint chapters)
   - Environnement matériel et logiciel (see the jury warning in §3.4)
   - Technologies with logos and justification
   - Architecture (n-tier, MVC/MVT, microservices) + **diagramme de déploiement**
   - Diagramme de classes global and schéma de BD
   - [CI/CD, Docker, déploiement]
   - Conclusion
5. Optional at the ingénieur level: **Tests, qualité et déploiement** (test strategy, results, CI/CD, supervision),
   as in the ESPRIT template.

Variants:
- ESPRIT and the 2025-26 ingénieur reports add a separate **Ch.2 État de l'art et choix technologiques** with a
  benchmark table of technologies.
- Two layouts compete for the sprint chapters: **release = chapter** (R3, R5, R12) and **sprint = chapter** (R2,
  R11, R13, R17). Both are accepted.

### 2.2 Génie logiciel, 2TUP / RUP / cascade (older or classic shape)
Contexte général (organisme, existant, critique, problématique, solution, choix méthodologique) → Analyse et
spécification des besoins (acteurs, BF, BNF, CU global and raffinés) → Conception (architecture logique and
physique, déploiement, classes, séquences) [+ Choix technologiques in 2TUP's technical branch] → Réalisation
(environnement, interfaces).

2TUP reports sometimes label sections « branche fonctionnelle / branche technique / phase de réalisation ». In 2TUP
the technical branch becomes the « choix technologiques » section, and the INSAT notes explicitly mention that 2TUP
puts the technical study in parallel.

### 2.3 Data science / IA (CRISP-DM, or TDSP; TDSP was not seen in the Tunisian corpus)
1. **Contexte général / Présentation du projet:** organisme · problématique **métier** · objectifs (measurable
   ones: target metric, latency) · étude de l'existant + critique · solution proposée · **pipeline / architecture
   générale** figure · méthodologie (CRISP-DM figure with 6 phases + a table « phase → chapitre → livrables »;
   [UML as a modelling language when there is an app]) · planning
2. **État de l'art** (standalone chapter, or inside ch.1 or the modelling chapter): concepts (ML/DL, NLP, CV,
   LLM/RAG) · related work / existing approaches · **comparative table** (approach × dataset × metric × limits) ·
   positioning
3. **[Spécification des besoins + conception]** only if there is an application: actors, FR/NFR, CU, sequence,
   classes (R10 keeps this as Ch.2–3)
4. **Compréhension et préparation des données:** sources and collection · **dataset comparison table** (name,
   size, classes, year, licence) · description (variables, target) · EDA (distributions, correlations, imbalance) ·
   data quality · cleaning, feature engineering, encoding, normalisation · train/val/test split (leakage guard,
   stratification) · [ETL / entrepôt in BI hybrids, as in R9]
5. **Modélisation et évaluation:** candidate models with justification · **baseline** · protocol (CV, seeds,
   hardware) · hyperparameter tuning · metrics (accuracy, precision, recall, F1, ROC-AUC, confusion matrix; mAP/IoU
   for CV; BLEU/ROUGE/faithfulness for NLP/RAG) · **benchmark table of models** · iterative experiments / ablation ·
   threshold selection · error analysis · discussion of limits
6. **Déploiement / Réalisation (MLOps):** serving (FastAPI/Flask), integration into the app, containerisation
   (Docker), orchestration (K8s/Compose), monitoring, UI screenshots, [Power BI dashboards]
7. **Conclusion générale et perspectives:** results recap with numbers, limits (data, synthetic data,
   generalisation), future work

The ESSAI template (data/statistics school) uses a lighter version: Introduction (problématique and *données à
manipuler*) → Ch.1 context, problem, theory, metrics → Ch.2 methods/algorithms and justified choices → Ch.3
results → Conclusion. The ITBS BI template is just « Données étudiées » → « Modèles utilisés et Applications » →
Annexe « Code R ».

### 2.4 BI / décisionnel
Contexte (operational systems and their limits) → Analyse des besoins (KPIs / « Metrics », existing solutions) →
Conception (modèle dimensionnel, schéma en étoile / constellation, faits et dimensions) → ETL (staging,
transformation, chargement; Talend/SSIS) → Restitution (dashboards in Power BI/Tableau) → [prediction module].
Methodology is Kimball or GIMSI when one is named; R8 names none.

### 2.5 Réseaux / cybersécurité / DevOps (fewer Tunisian full texts recovered; shape from snippets and leads)
Étude préalable (organisme, existant: current architecture diagram, critique) → État de l'art (concepts:
SIEM/SOC/SOAR, IDS/IPS, virtualisation, conteneurs; **comparative tables of tools**, e.g. Kubernetes vs Docker
Swarm, Jenkins vs Travis CI vs GitLab CI, Docker Hub vs GitLab CR as in the Poulina DevOps PFE) → Spécification
(besoins, architecture cible, topology and addressing plan) → Mise en place / réalisation (installation and
configuration steps, pipelines, dashboards; long configs go in the annexes) → Tests and validation (attack
simulation, failover, load) → Conclusion.

Cyber PFEs now also run in **sprints** (the ANCS SOC report has 4 sprints).

---

## 3. Writing conventions the jury expects

### 3.1 Chapter introduction / conclusion
- **Every chapter** opens with an unnumbered *Introduction* and closes with an unnumbered *Conclusion*. LaTeX
  templates do this with `\section*{Introduction}` / `\section*{Conclusion}`. Older Word-style reports number them
  (« 1. Introduction … 5. Conclusion »), and both forms occur. INSAT notes: « Dans chaque chapitre, on doit trouver
  une introduction et une conclusion ». ESPRIT rule: the conclusion « fait la transition vers le chapitre
  suivant ».
- **Introduction:** 3–6 lines that announce the chapter's content in order. Stock openers from the corpus:
  - « Dans ce chapitre, nous allons présenter l'organisme d'accueil et ses principales activités. » (R1)
  - « Dans ce chapitre, nous exposons le contexte général de notre projet. » (R6)
  - « Dans ce chapitre, nous mettons notre projet dans son contexte le plus général. » (R5)
  - « Ce chapitre présente le contexte général du projet ainsi que les éléments nécessaires à sa compréhension. Nous
    introduisons dans un premier temps… » (R14)
  - Chapters 2 and up often open by linking back: « Après avoir présenté le contexte du projet, … dans le chapitre
    précédent, … » (R14)
  - Design chapter: « La conception est une étape décisive dans le cycle de développement de tout logiciel. » (R1)
  - Realisation chapter: « La réalisation constitue l'aboutissement d'un travail d'analyse et de conception. » (R1)
- **Conclusion:** 3–5 lines, a recap plus a bridge.
  - « Ce chapitre nous a permis de dégager les différents besoins fonctionnels et non fonctionnels… » (R1, which
    has the typo « décerner »)
  - « Dans ce chapitre, nous avons exposé la solution proposée… » (R4)
  - « A la fin de ce chapitre, nous avons réussi à produire un incrément ayant suffisamment de valeur » (R3, a
    sprint conclusion)
  - A bridge line such as « Une spécification des besoins s'avère indispensable pour dégager les principales
    fonctionnalités… » (R1)
  - INSAT notes: « Faire ici une petite récapitulation du chapitre, ainsi qu'une introduction du chapitre
    suivant. »
- **Introduction générale** has four parts (INSAT, Sfaxi & Yousfi 2015): contexte → problématique → contribution
  (brief, "introduire, pas résumer") → composition du rapport (« Le premier chapitre … Le deuxième chapitre … Nous
  clôturons par une conclusion générale… »). It is written last and runs 1–2 pages.
- **Conclusion générale** (INSAT): recap of the contribution, tools, approach and difficulties, then
  **perspectives**. What the notes « ne veut pas voir » here: « combien ce stage vous a été bénéfique ». R8's « it
  was a very nice and wonderful experience to pass my winter holiday » is exactly that anti-pattern, and so is the
  FSBM line « ce projet était une étape très importante dans mon cycle de formation ».

### 3.2 Standard figures and tables
| Element | Where | Notes |
|---|---|---|
| Logo/organigramme of the organisme | Ch.1 | Always present |
| Comparative table of existing solutions (criteria × products, ✓/✗) | Ch.1 étude de l'existant | INSAT model ships a « Tableau comparatif » template |
| Methodology comparison table (cascade/V/RUP/2TUP/Scrum/XP/Kanban) | Ch.1 | Ends with « Choix de Scrum ». R16 cites Kniberg & Skarin 2010 as its source |
| Scrum process figure, roles table | Ch.1 | Roles table: PO = encadrant entreprise, SM = encadrant/étudiant, team = étudiant(s) |
| **Gantt chart** (prévisionnel; sometimes also réel vs prévu) | Ch.1/2 | ESPRIT template uses `pgfgantt` |
| Use case diagram global + per sprint | Ch.2 / sprints | Plus a textual description table per CU |
| Product backlog table (ID, user story, priority, estimation) | Ch.2 | `longtable`. Sometimes moved to an annex (ESPRIT annexe e-backlog) |
| Release/sprint planning table or figure | Ch.2 | |
| Architecture logique (layers, MVC) and physique (n-tier / deployment diagram) | Ch.2 or Réalisation | |
| Sequence diagrams (système, détaillé) | Sprints | INSAT notes: pick **2–3**, « et non, l'authentification n'en fait pas partie ! » |
| Class diagram (per sprint + global), relational schema | Sprints / Réalisation | INSAT: stereotypes recommended; « ne pas confondre classes et tables » |
| Activity / state diagrams | Optional | |
| Benchmark of technologies (framework A vs B vs C) | État de l'art / Réalisation | « un comparatif, une synthèse et un choix d'outils » (INSAT) |
| Logos table of the software environment | Réalisation | |
| Screenshots | Réalisation | **Scenario-driven**, captioned, not a dump |
| IA: CRISP-DM cycle, pipeline figure, dataset comparison, EDA plots, confusion matrix, ROC, model benchmark table, training curves | Data chapters | |
| BI: star schema, ETL job screenshots, dashboards | | |
| Cyber/réseau: topology, addressing plan, tool comparison tables, SIEM dashboards | | |

### 3.3 Typography and form rules found in Tunisian sources
- **ESPRIT** (zied-snoussi template): Times New Roman 12 pt, interligne 1,15, justifié, marges 2,5 cm, alinéa
  0,5 cm; titres numérotés 1 / 1.1 / 1.1.1; captions « Fig. 1.1 » / « Tab. 1.1 », each cited in the text **before**
  it appears; pagination « x/N »; **no code in the body** (annexes only); « bibliographie et netographie »; ≈ 40
  pages hors annexes; résumé and abstract (≈ 10 lines each) on one page; official cover page and validation form.
  Calendar: PFE lasts 26–28 weeks, V0 of the report at week 18; chapter 1 and the état de l'art are written during
  Sprint 0.
- **INSAT** (Sfaxi & Yousfi, « Pour bien écrire un rapport », 2015, shipped inside the ahmedsilinii repo):
  - Table of contents ≤ 3 levels, chapters balanced in length.
  - **Personalised titles** (« Conception de l'application de gestion des… », not « Conception »).
  - Never « je » or « on »; always « nous ».
  - No 1.1 without a 1.2; no title at the bottom of a page.
  - At most two colours; no fancy fonts.
  - Define abbreviations at first use, and use a glossary if there are many.
  - French terms preferred; for an English term, give the French equivalent once, then the English term in
    *italique*.
  - Short sentences.
  - Bibliography favours books and articles over websites. Each entry has an identifier [1] or [Auteur, année]; for
    web sources give the title, URL and « date de consultation ». Uncited sources count as plagiarism.
  - Have the report proofread.
  - « votre rapport est le visage de votre travail : un mauvais rapport peut éclipser de l'excellent travail. »
- **ESSAI** (Abdeljaoued Tej): chapters balanced; every chapter has an intro paragraph and a conclusion; justify
  every choice (Power BI vs SQLite, R vs Python, Dash vs RShiny, GLM vs HMM); cite the R/Python libraries in the
  `.bib`; include flowcharts for the problem and the pipeline, and a mind map of choices; mid-term report at week
  8; a pre-defence before the real one.

### 3.4 Common jury criticisms and mistakes to avoid
These are consolidated from the INSAT notes (the most explicit source), the ESPRIT rules, ESSAI, and the anti-patterns
visible in the corpus. Tunisian Facebook and LinkedIn "remarques du jury" posts were not retrievable by search.

1. **Generic chapter titles** (« Conception », « Réalisation ») with no project name in them. (INSAT)
2. **Hardware-environment padding**: describing your own laptop or OS. « Que vous l'ayez développé sur Windows
   Vista ou sur Ubuntu n'a aucune importance » (INSAT). Only hardware that influences the application belongs here.
3. **Screenshot dumps.** Screenshots should follow one usage scenario, with brief commentary. (INSAT)
4. **Code in the body.** Short snippets only if indispensable; installation and configuration go in the annexes.
   (INSAT, ESPRIT)
5. **Too many or the wrong sequence diagrams**: authentication as the showcase, diagrams unreadable or split badly.
   Objects in sequence diagrams must exist in the class diagram. (INSAT)
6. **Class diagram = database tables**: "ids everywhere", no layers or packages for MVC. (INSAT)
7. **An état de l'art that is a catalogue** with no analysis of why existing solutions fail the problem. (INSAT)
8. **Unjustified technology or methodology choices.** Jury question number 1 is « pourquoi ce choix ? ». Answer it
   with a comparison and synthesis table. (INSAT, ESSAI, SUP'COM criteria "démarche méthodologique")
9. **Conclusion générale written as a personal-experience essay**; missing perspectives. (INSAT; R8 and FSBM show
   the anti-pattern)
10. **Missing chapter intro/conclusion**, or a conclusion with no bridge to the next chapter. (INSAT, ESPRIT; FSBM
    chapters with titles only)
11. **Undefined abbreviations; anglicisms** not in italics. (INSAT, ESPRIT)
12. **Figures and tables never referenced in the text**, captions missing, no source under borrowed figures.
    (ESPRIT)
13. **Web-only bibliography** (Wikipedia), entries without consultation dates, citations missing in the text.
    (INSAT)
14. **Spelling mistakes and long sentences.** Spelling mistakes are « rédhibitoires en Tunisie » (Tanitjobs); have
    the report proofread. (INSAT)
15. **Inconsistent numbering** (R1 repeats 1.1.1; R2 numbers chapters 3 and 4 as 4 and 5), and a title alone at
    the bottom of a page.
16. **Invented or unmeasured results.** ESPRIT rule: « Aucun chiffre inventé ». For data/IA work, a missing
    baseline, missing protocol, leakage, or claims without metrics. R9 shows the good practice of explicitly
    calling synthetic-data results prototypes.
17. **Confidentiality**: exposing the host company's clients, figures or code without its permission. (ESPRIT)
18. **Unstructured report or unmet objectives.** Webmanager Center (2020) names these as the main causes of failed
    PFEs. Objectives stated in the introduction must be checked off in the conclusion.

Defence context: the jury is président + rapporteur + examinateur (+ encadrants). Duration is 30–60 min including
questions (SUP'COM). The presentation is usually 20–30 min with 15–25 slides (Tanitjobs; ESCT says 25–35 slides).
Criteria: rapport (structure, clarity, rigour) · oral · relevance of results / méthodologie / prototype · answers.
The corrected version is due 15 days after the defence (ISGIS charter).

---

## 4. LaTeX templates actually used (packages and structure)

| Template | Class / engine | Language | Abbreviations | Bibliography | Code | Diagrams | Cover page |
|---|---|---|---|---|---|---|---|
| **INSAT, ahmedsilinii/INSAT-PFE-Report-Template** (31★) https://github.com/ahmedsilinii/INSAT-PFE-Report-Template | `report` 12pt a4, pdfLaTeX | `babel[english]`, csquotes | Manual `tabular` « List of Acronyms » | **biblatex `style=ieee`, backend=biber**, `heading=bibintoc` | `listings` (styled) | `tikz` (shapes, arrows.meta, positioning, fit), `pdflscape` + eso-pic for landscape class diagrams | **Word → PDF via `\includepdf`** (PageDeGarde_English.docx), plus LastPage.pdf |
| Its other files: geometry 2.5 cm, setspace onehalf, parskip, tabularx / longtable / booktabs, `xcolor[table]`, caption, fancyhdr, titlesec (display chapter "Chapter N"), hyperref, pdfpages. Each chapter: `\section*{Summary}`, `\section*{Introduction}`, sections, `\section*{Conclusion}`. | | | | | | | |
| **INSAT official older model** (inside the same repo's zip; Sfaxi & Yousfi 2015) | custom `aesm_edspia.cls` (book-based) | french/english/arabic babel (cover verso) | — | BibTeX (JabRef) | `listings` | — | `.tex` verso with Arabic |
| Its other files: `minitoc` (mini table of contents per chapter), `fncychap[Conny]`, `tocbibind`, `subfig`, `multirow`, `lettrine`, `spacing{1.2}`; résumé FR and AR; annexe numbering A.1. | | | | | | | |
| **ESPRIT, zied-snoussi/pfe-esprit-template** https://github.com/zied-snoussi/pfe-esprit-template | `report` 12pt, **XeLaTeX** | `fontspec` (Times New Roman → TeX Gyre Termes fallback) + **`polyglossia`** (no babel, no inputenc) | `pages/abreviations.tex` (alphabetical) | **natbib `numbers,sort&compress` + `plainnat`** (BibTeX), `\nocite{*}` | `listings` (annexes only) | **`pgfgantt`**, tcolorbox, pdflscape + afterpage, draw.io sources exported to PNG | `.tex` over the official Word background PNG, fields at absolute coordinates; `pdfpages` validation form; quatrième de couverture |
| Its other files: booktabs / tabularx / longtable / multirow, caption, lastpage (x/N), fancyhdr, titlesec, csquotes, hyperref, xurl. Chapters: Contexte général · État de l'art et choix technologiques · Analyse et spécification des besoins · Architecture et conception · Réalisation (Sprint 0, Releases 1–3, Planning réel et écarts) · Tests, qualité et déploiement. It also ships Claude Code skills (pfe-rapport, pfe-diagrammes, pfe-coherence…). | | | | | | | |
| **ESPRIT (older), AmmamiRiadh/latex_template_pfe_esprit** https://github.com/AmmamiRiadh/latex_template_pfe_esprit | `report` 12pt, pdfLaTeX | `babel[english]` | **`acronym`** package | BibTeX `alpha` | — | tikz, eso-pic | `\includepdf` of Garde-P2/P3 PDFs |
| Its other files: `minitoc`, tcolorbox, titlesec, tabularx / booktabs / longtable. Chapters: Contexte du projet (organisme, cadre, problématique, existant, solution, méthodologie, Choix de Scrum) · Analyse des besoins (BF, BNF, CU + tableaux de CU) · Diagramme de classes + séquences · Environnement + technologies + Tâches réalisées. | | | | | | | |
| **ISI, `isipfe.cls`** (2016, used by AtriOmar/pfe-report; cover by TuniLame/Page-de-garde-PFE-ISI-Sty-Paquage) | book-based 11pt oneside | — | — | webography file | — | — | `\includepdf` of a PDF cover, or the `pagedegardeisi.sty` package |
| **ENIT TIC** (Overleaf) https://www.overleaf.com/latex/templates/enit-tic-report-template/zttxvtcrmytf | `report` a4 12pt | `babel[english]`, lmodern, microtype | **`acronym`** | **BibTeX `IEEEtran`** | — (has `algorithm`/`algorithmic`) | tikz loaded | `\input{pagePFA}` / `\input{pagePFE}` `.tex`; `background` + `textpos` |
| Its other files: siunitx, tocbibind, makecell, indentfirst. Front matter: [signatures, Dedication — capstone only] → Acknowledgment → Abstract → ToC/LoF/LoT → Acronyms → Intro → Ch1–4 → Conclusion → refs. | | | | | | | |
| **ENET'Com Sfax** (Overleaf) https://www.overleaf.com/latex/templates/enetcom-template/kmgfwggdmvgy | custom `enetcom-pfe-report.cls` | (in the class) | `03-ListeDesAbr` | `08-Bibliographie` | — | — | `00-PageDeGarde` `.tex`; `10-DosDuRapport` back cover |
| Its other files: `minitoc` (`\dominitoc`); « TABLE DES MATIÈRES », « LISTE DES FIGURES » in capitals; numbered files 00–10. | | | | | | | |
| **ESSAI, inestej/TemplatesLatexESSAI** (19★) https://github.com/inestej/TemplatesLatexESSAI | **`extreport`** 12pt, pdfLaTeX or XeLaTeX switch | `babel[french]` | **`glossaries[acronym,toc,section=chapter]`** + `\newacronym` + `makeidx` index | BibTeX **`apalike`** (biblatex commented out, incl. split Webography/Bibliography) | — | **`algorithm2e`** (french, ruled, linesnumbered), amsthm (theorem/definition/exemple) | `titlepage` in `.tex` (emblème, République Tunisienne / Ministère / Université de Carthage, jury table with président/rapporteur/examinateur/encadrant) |
| Its other files: separate mi-parcours (mid-term) template; `\listofalgorithms`. | | | | | | | |
| **IT Business School (ITBS) BI**, Overleaf (Ahmad Ben Taleb, 2024) https://www.overleaf.com/latex/templates/latex-pfe-memoire-template-it-business-school-2024/ytpwzyhsnbbr | ESSAI-derived `extreport` | babel commented out | glossaries (acronym) | BibTeX apalike | — | algorithm2e | `.tex` titlepage, « Diplôme National d'Ingénieur en Business Intelligence » |
| **INSAT Typst**: omar-besbes/pfe-report-template (12★) | Typst, not LaTeX | | | | | | |

Patterns in real student repos (R10–R17):
- **Class:** `report` 12pt a4 is universal. A few use XeLaTeX with `fontspec`/`polyglossia` and Times (R11).
- **Language:** `babel` (french or english) dominates.
- **Bibliography:** biblatex+biber is now the majority (R10, R12, R15); BibTeX with `IEEEtran` (R13) or `alpha`
  is the rest. R10 splits Webography and Bibliography with biblatex keywords.
- **Abbreviations:** `acronym` (R13, R14), `nomencl` (R15) or a hand-made table. `glossaries` is rare outside
  ESSAI/ITBS.
- **Common extras:** `minitoc` (R11, R12, R15), `fncychap`, `titlesec`, `tcolorbox`, `pdflscape`/`lscape`,
  `longtable`, `multirow`, `pifont` (✓/✗ in comparison tables), `ragged2e`, `adjustbox`.
- **Code:** `listings` everywhere. `minted` was **never** seen, because it needs `-shell-escape`, which Overleaf
  users avoid.
- **Diagrams:** UML is exported from draw.io, StarUML, PlantUML or Visual Paradigm as PNG. TikZ is used for small
  schemas and Gantt charts only. `tikz-uml` was seen only in a Moroccan template.
- **Cover page:** either the school's official Word file exported to PDF and `\includepdf`'d (INSAT, ESPRIT-old,
  ISI, ISET DSI R11), or a `.tex` titlepage (ESSAI, ENIT, ENET'Com, ESPRIT-new over a background image).
  **Recommendation for the skill:** support both, and default to `\includepdf` of the official cover when the user
  supplies one.

---

## 5. Prior art to be aware of
- **sinfoo/PFA-Designer** (https://github.com/sinfoo/PFA-Designer): an agent skill that already writes Tunisian
  PFA/PFE reports. It has `reference/structure.md`, which claims an evidence base of INSAT GL 2014/15 (92 pp, 8
  sprints), ISI bank app (85 pp), EPMPT TT BI (69 pp), ISIMed (64 pp), ISET Charguia CI/CD (65 pp)…, plus
  `evaluation.md` (jury grid + QA checklist), a lint script and a template using biblatex-ieee, `pgfgantt` and
  cleveref. It gives page budgets: PFE body 55–90 pp, introduction 1–2 pp, chapter intro/conclusion 0.3–0.5 pp,
  20–70 figures, 6–27 references (mostly web).
- **zied-snoussi/pfe-esprit-template:** a full ESPRIT kit with `.claude/skills/pfe-*` and rules files
  (`redaction.md`, `latex.md`, `diagrammes.md`). Its rules are the most explicit ESPRIT formatting spec found.
- Also seen: mohamedbouaidoun/rapportensias-skill (Moroccan ENSIAS), and Israe-Tchich/generateur-rapport-pfe.

---

## 6. Ready-to-encode defaults for the skill (derived)
- **Front matter order:** as in §2.0. Introduction générale and Conclusion générale are `\chapter*` +
  `\addcontentsline`.
- **Every chapter:** `\section*{Introduction}` (3–6 lines, « Dans ce chapitre, nous… ») … `\section*{Conclusion}`
  (recap + « Dans le chapitre suivant, nous… »).
- **Software profile (default):** Cadre général → Analyse et spécification des besoins (+ backlog produit +
  planification des sprints) → Sprint 1..n (or Release k with sprints) → [Réalisation/Déploiement] → [Tests].
  - Each sprint: backlog du sprint → spécification (CU + description textuelle) → conception (séquence + classes) →
    réalisation (interfaces) → tests → revue.
  - For the ingénieur level, add a separate « État de l'art et choix technologiques » chapter.
- **Data/IA profile:** Contexte (+ CRISP-DM mapping table) → État de l'art → [Besoins + conception if there is an
  app] → Compréhension et préparation des données → Modélisation et évaluation (baseline, benchmark table, metrics,
  error analysis) → Déploiement/Réalisation.
- **LLM/RAG/agent feature inside a software PFE:** a dedicated sprint with architecture (ingestion → embeddings →
  vector DB → retrieval → LLM), a provider/model comparison table, prompt design, evaluation (faithfulness /
  answer relevance or a manual test set), and cost/latency.
- **Mandatory tables:** existing-solutions comparison, methodology comparison, technology benchmark, product backlog,
  sprint planning, CU textual descriptions, [dataset comparison, model results].
- **Mandatory figures:** organigramme, Gantt, CU global, ≥ 2 sequence diagrams (not login), class diagram,
  architecture/deployment diagram, scenario screenshots, [CRISP-DM cycle, pipeline, confusion matrix/ROC].
- **Lint rules (from §3.4):**
  - no « je » / « on »
  - no generic titles
  - every figure/table `\ref`'d before it appears
  - acronyms defined
  - no code longer than about 15 lines in the body
  - no 1.1 without a 1.2
  - no « expérience enrichissante » paragraph in the conclusion générale
  - every web reference carries « consulté le »
  - no unmeasured numbers
