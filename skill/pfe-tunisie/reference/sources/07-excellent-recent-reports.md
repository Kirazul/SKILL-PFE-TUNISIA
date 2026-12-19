# 07 — Excellent recent Tunisian PFE reports (2022–2026), Polytechnique Sousse, and the new 2024–2026 rules

Research date: 2026-12-19. Sibling files: `00`–`05`. This file does not repeat their content. It adds three things:
reports from 2022 onward with a **known grade or mention**, a full **École Polytechnique de Sousse** profile, and the
**rule changes of 2024–2026** (AI use, plagiarism thresholds, language and carbon requirements).

## How to read this file

- **[V] verified**: I opened the primary document myself (PDF, `.tex` source, school web page or regulation) and read
  the passage.
- **[V-self]**: the document is real and I read it, but the **grade is self-reported** by the author (in a GitHub
  README). No school publishes PFE grades, so this is the best evidence available.
- **[S] second-hand**: a search-engine snippet, or a LinkedIn profile summarised by the search engine. LinkedIn returned
  HTTP 999 and academia.edu returned 403 to direct fetches, so none of those pages was opened.

### Honest limits of the evidence

- **No Tunisian school publishes graded PFE reports.** Not one public "best PFE" repository with grades exists.
  Graded reports appear only when a graduate pushes the PDF or LaTeX to GitHub and states the grade in the README.
- **Company "best PFE" contests do not publish reports or winners' theses.**
  - Orange Tunisie Challenge PFE: 2,538 applications, 120 interns, 26 finalists, 8 finalists in the grand final, 3 winners (2025). Webdo: https://www.webdo.tn/fr/actualite/national/orange-tunisie-celebre-la-creativite-de-la-generation-z-avec-la-2e-edition-du-challenge-pfe/378400/ [V]
  - OneTech "Ingenuity Award" (2nd edition, October 2025): 10 PFEs judged on "pertinence scientifique, originalité, approche environnementale", with themes of sustainability, Industry 4.0 and cybersecurity. https://www.webmanagercenter.com/2025/10/02/552821/onetech-groupe-celebre-les-laureats-de-la-2eme-edition-dingenuity-award/ [V]
  - Neither article names winners, schools or titles.
  - No IEEE Tunisia Section "best PFE" award was found. IEEE awards there go to student branches and papers. [S]
  - Nothing was found for Vermeg, Talan, Sofrecom, Ooredoo, Tunisie Telecom, ATCT or the OIT. Inetum and Capgemini publish **PFE Books** (topic catalogues), not prizes: https://www.inetum.com/upload/public/media/document/2024-11/inetum-tunisia-pfebook-2025.pdf [S]
- **Polytechnique Sousse:** no full report from 2022 or later is online (not on GitHub, Scribd, Studocu, SlideShare or Overleaf). The cover profile in §4 therefore combines:
  - the school's own documents (verified);
  - the only report text found online (2012);
  - the template conventions of its peer private schools.
  Every line is tagged.

---

## 1. Corpus: recent reports with a stated grade or mention

| # | Source | School / level | Year | Grade (evidence) | Topic |
|---|---|---|---|---|---|
| E1 | https://github.com/Fedi-Sn/desalination-automation, report at `docs/Rapport/Rapport finale.pdf` | Licence EEA (school not on the extracted pages; the cover is an image) | 2025-26 | **18/20 "Excellent"** [V-self] | Automation and IoT supervision of a mobile desalination unit, STEG CPS2 (Sousse) |
| E2 | https://github.com/GhassenMesghouni/from-data-to-decision-, report at `PFE_Report_Ghassen_Mesghouni.pdf` | Esprit School of Business (École Supérieure Privée de Management de Tunis), Master pro Business Analytics | defended July 2026 | **"mention très bien"** [V-self] | BI + ML commercial-analytics platform, Huawei Tunisia |
| E3 | https://github.com/omraneyakoubi/internship-management-platform, report at `backend/uploads/finalll rapport (1).pdf` | Université de Jendouba (licence) | 2023-24 | **18/20 "Très Bien"** [V-self] | Internship-management web platform |
| E4 | https://github.com/AbidAhmed1/ChequeProtect-PFE | ESEN Manouba, Licence BIS | ~2025-26 | **17.46/20 (Très Bien)** [V-self] (code only, no report file) | AI cheque processing: OCR, MTCNN/FaceNet KYC, Angular |
| E5 | https://github.com/MolkaJebali/PFE---Staff-Management-App | Licence (school not named), Biware Consulting | Feb–Jun 2025 | **Mention Très Bien** [V-self] (code only) | Data warehouse + ETL + Power BI Embedded + XGBoost effort-prediction chatbot |
| E6 | https://github.com/HmzaHch (profile; the PFE repo is empty) | ISIMG Gabès, Ingénieur, embedded systems and IoT | ~2025 | **18.00/20, félicitations du jury** [V-self] | IoT edge-to-cloud platform, custom PCB |
| E7 | LinkedIn https://www.linkedin.com/in/ala-brahem/ | **École Polytechnique de Sousse**, génie électromécanique | ~2025 | **Mention Très Bien** [S] | "Intégration de capteurs et caméras pour U-STORM et RALLY Observer", AVIONAV |
| E8 | LinkedIn https://www.linkedin.com/in/amani-mansar-a0a642202/ | **École Polytechnique de Sousse**, génie civil | 2020–2023 cycle | **PFE validé, mention "Très bien"** [S] | not recovered |
| E9 | https://github.com/malekbendrissia6-tech/orange-pfe-malek | Esprit School of Business, Licence Business Computing | 2026 | grade not stated | BI + forecasting for Orange Tunisie (XGBoost vs Prophet, **MAPE 3.6 %**) |

### Recent (2025–2026) reports with LaTeX sources, ungraded, used for structure and statistics

All were read from the `.tex` sources [V]. Counts are `\begin{figure}`, `\begin{table}` and `\cite` occurrences.

| # | Repo | School | Year | Figures / tables / cites | Chapters (verbatim) |
|---|---|---|---|---|---|
| L1 | https://github.com/IMENBOUSSETTA/Rapport-PFE | ENSI (Univ. Manouba) | 2025/2026 | 37 / 11 / 82 | Introduction Générale · Contexte général · Conception, Modélisation et Architecture · Module d'enrichissement et de validation des produits · Intégration dans SAP Commerce Cloud · Conclusion et perspectives · Annexe 1 |
| L2 | https://github.com/Onizuka09/rapport_pfe_st | ISI (Univ. Tunis El Manar), STMicroelectronics | 2025-2026 | 66 / 6 / 52 | Project Framework · STM32 security theoretical background · Developing a secure IoT application · Technical Documentation and Community Contributions · Conclusion and Perspectives · Appendix · **Carbon Footprint** |
| L3 | https://github.com/idris-saddi/pfe-report | INSAT (Univ. Carthage) | 2025/2026 | 20 / 6 / 28 | General Context and Project Scope · Analysis and Requirements Specification · Architecture and Design · Technical realisation of the platform · The delivered platform · Conclusion and Perspectives. Abstract in **EN, DE, FR and AR (ملخص)** |
| L4 | https://github.com/ChamsFares/PFE-Report | ISTIC (jury listed on the cover) | 2026 | 64 / 30 / 66 | Presentation of the Project Framework · Foundations and Protocols · Fabric Architecture and Automation Framework · Implementation and Validation · General Conclusion |
| L5 | https://github.com/yasssmineee/rapport_pfe_latex | ESPRIT | 2026 | 25 / 14 / 0 (bibliography outside `\cite`) | Cadre général du projet et étude de l'existant · Analyse et spécification des besoins · Préparation des données et modélisation du risque de crédit · Quantification du risque, rentabilité et aide à la décision · Conception et architecture de la plateforme · Réalisation, validation et mise en œuvre. **7 annexes**, including "Tableaux détaillés d'évaluation des modèles" and "Extraits de résultats de tests" |
| L6 | https://github.com/mootezbourguiba/My_PFE_Report | ESPRIM (Monastir), Software Eng., AVIONAV | 2025/2026 | 14 / 8 / 2 (in progress) | Company Presentation · State of the art and project positioning · Requirements Analysis and Scrum Methodology · Sprint 0 · Design and Architecture. Annexes: traceability tables, **"Scientific integrity, generative AI and reproducibility"**, final checklist |
| L7 | https://github.com/hadilderouich/hirecue-intelligent-recruitment-pfe-LaTeX | not stated | 2026 | 71 / 22 / 28 | Cadre du projet · Spécifications des besoins et Planification · Conception et réalisation · **Validation, Expérimentation et Évaluation de la solution** · Conclusion générale et perspectives |
| L8 | https://github.com/WiemSayeh/rapport_pfe | not stated | 2025-2026 | 82 / 2 / 21 | Etude Préalable · Spécification des Besoins et Analyse · Sprint 1…Sprint 5 ("Intégration et automatisation avec n8n") |
| L9 | https://github.com/Yassine854/PFE-Latex-Report | ISSAT Sousse (EN cover) | 2024/2025 | 125 / 6 / 15 | Preliminary Study · Sprint 0 · Sprint 1…6 · Annexes |

---

## 2. Detailed reading of the graded reports

### E1. Licence EEA, 18/20 "Excellent": desalination automation for STEG (Centrale de Sousse, CPS2) [V-self]

- **Length.** 95 pages. 53 numbered figures, 24 tables, 22 references [1]–[22]. The PDF outline has 111 entries.
- **Front matter.** Remerciements, then a one-page **"Objectifs du projet"** with keywords, then the TOC, list of figures, list of tables and abbreviations.
- **Table of contents (verbatim from the outline):**
  - **Introduction Générale**
  - **Ch. 1 Présentation de l'entreprise et cahier des charges**
    - Organisme d'accueil (Historique et statut juridique, Mission, Structure organisationnelle de la STEG)
    - Centre d'accueil CPS2 (cycle combiné mono-arbre, systèmes auxiliaires, lien centrale/dessalement)
    - Système de dessalement par osmose inverse
    - **Cahier des charges**: Contexte et Justification, Besoins Fonctionnels, Non-Fonctionnels, Techniques, Résultats Attendus
  - **Ch. 2 Analyse des équipements et instrumentation**
    - Architecture physique
    - Instruments et capteurs
    - Actionneurs et préactionneurs
    - GRAFCET PVS, then a global correspondence table per pump, then GRAFCET PVC
    - Équations des transitions, asynchrones, gestion du parallélisme
  - **Ch. 3 Réalisation, Supervision et Validation**
    - Migration S7-313SC → S7-1215C (comparative analysis table), TIA Portal V20, PROFINET, OB/FC/FB/DB architecture
    - HMI TP1500 (Synoptique, Alarmes, Paramètres)
    - **Simulation et Limitations des outils Siemens** (PLCSIM V20, PLCSIM Advanced "S7-1200 non supporté", WinCC Unified RT "Erreur de connexion serveur")
    - Node-RED IoT (4 flows incl. OPC UA, Telegram), ThingsBoard, MQTT Explorer validation, Ngrok remote access
  - **Conclusion Générale**
  - **Annexes** (process schematics)
- **Why it scored 18.**
  - Objectives are stated as verbs on page ii and taken up again in the conclusion.
  - The legacy → new migration is argued with a comparison table.
  - The GRAFCET is formalised down to the transition equations.
  - The tool limitations are **documented with screenshots** instead of being hidden (the PLCSIM mode is "Softbus internal only", so no external connection is possible).
  - Results are **quantified**: command latency 180 ms against a target of < 500 ms (README).
  - It is a real industrial host (STEG) with an Industry 4.0 framing.

### E2. Master pro Business Analytics, mention très bien: Huawei Tunisia BI + ML [V-self]

- **Cover (p. 1, verbatim):**
  - `École Supérieure Privée de Management de Tunis`
  - `Esprit School of Business`
  - `RAPPORT DE STAGE`
  - `En vue de l'obtention du diplôme de Master professionnel en Business Analytics`
  - `Soutenu en : Juillet 2026`
  - `Réalisé par : …`
  - `« title »`
  - `15/04/2025 – 31/10/2025`
  - `Maître de stage : …`
  - `Encadrant académique : …`
  - `Année universitaire 2025/2026`
  - A signed and dated validation by the supervisor follows (`24/06/2026`).
- **Length.** 91 pages, 27 references. The outline has 93 entries.
- **Table of contents:**
  - **Introduction Générale**
  - **Ch. 1 Cadre général**
    - Huawei history, Tunisia site, organigram
    - Contexte, **Analyse de l'existant, Critique de l'existant, Problématique, Solution proposée**
    - Besoins fonctionnels / non fonctionnels
    - **Méthodologie: CRISP-DM vs Scrum, Comparaison des approches, Choix adopté**
  - **Ch. 2 Compréhension des données**
    - Sources, tables métiers, actors, dimensions, fact table, **Définition des KPIs**
    - Use-case diagram, Gantt
    - Hardware and software environment
    - **Choix des outils** (ETL, DBMS, BI, language)
  - **Ch. 3 Conception et implémentation du Data Warehouse**
    - Inmon vs Kimball, comparison and choice
    - Conceptual models (comparison and choice)
    - Dimensions and fact table
    - SSIS ETL (control flow, data flow, mappings, **Validation des données chargées**)
  - **Ch. 4 Machine Learning**
    - EDA, outliers, cleaning, correlations, preparation
    - **Modélisation supervisée et comparaison des algorithmes**
    - **Analyse critique des résultats**
    - K-Means segmentation
  - **Ch. 5 Reporting, BI et Déploiement**
    - Power BI connection, DAX measures, 4 dashboard pages
    - **Déploiement et industrialisation** (re-injecting predictions into the DWH, SQL view, **Restitution et reproductibilité**)
  - Conclusion
- **Why it is excellent.** It is the clearest example of **honest negative results**.
  - Table 4.1 benchmarks **7 algorithms under the same 5-fold stratified cross-validation**: Accuracy, F-score and AUC, all ≈ 0.50–0.58.
  - The report states that the available variables have **limited predictive power**. It therefore reframes the score as "un indicateur d'aide à la priorisation plutôt que … un classifieur déterministe" and proposes feature enrichment as the main perspective.
  - The jury still gave Très Bien. The lesson for the skill: **a measured, honestly framed weak result beats an unmeasured claim.**
  - Every technical choice gets a "comparison → choice" pair (CRISP-DM vs Scrum, Inmon vs Kimball, conceptual models, tools).

### E3. Univ. Jendouba licence, 18/20 "Très Bien": internship-management platform (2023-24) [V-self]

- **Length.** 124 pages (the PDF is partly damaged, so images are missing), 24 references. Outline of 117 entries.
- **Ch. 1 Présentation du cadre de projet:**
  - Organisme d'accueil (the university itself), Étude de l'existant
  - **Choix du modèle de développement**: Méthodes traditionnelles vs agiles, méthode adoptée, solution proposée
  - UML (definition, objectives, diagrams)
  - Architecture (MVC)
  - Actors, functional and non-functional needs, global use case
  - **Pilotage avec SCRUM**: organigramme des tâches, Gantt, équipe, backlog produit
  - Environnement matériel and technique
  - The remaining chapters are sprints.
- **What it shows.** A classic "Scrum licence" report can reach 18 when it is complete: backlog, Gantt, per-sprint UML, and a deployed product with real users (the school's own internship office).

### E4–E6, E9 (code-only or profile evidence)

- **E4 (ESEN, 17.46).** AI pipeline plus web and mobile, framed around Tunisian banking cheques (a local problem with a national-scale relevance).
- **E5 (licence, TB).** DWH (3 layers) + ETL + embedded Power BI + an XGBoost chatbot.
- **E6 (ISIMG, 18/20, félicitations).** Hardware and software co-design (4-layer KiCad PCB, STM32G431, encrypted edge-to-cloud).
- **E9 (Orange, 2026).** A **baseline comparison with a metric**: XGBoost vs Prophet, MAPE 3.6 %.

Common pattern: each README leads with a **number**.

---

## 3. Jury evaluation grids, defence formats and grading (2022+)

### 3.1 Grids found

| Source | Date | Weights | Status |
|---|---|---|---|
| **ISGIS Sfax**, "Fiche d'évaluation d'un PFE", Réf ID.FO19 v03, annexed to the "Charte des PFE" ID.MA66 v02 | 04/09/2026 | **Encadrant /6** (assiduité, réalisation, autonomie) + **Rapporteur /6** (contenu du rapport, rédaction, apport) + **Présentation /8** (présentation, expression orale, pertinence des réponses) = **/20**. Also: "Observations et corrections demandées", "Recommandez-vous ce projet pour la foire universitaire ? Oui/Non". Signatures: Président, Rapporteur, Encadrant ISGIS, Co-encadrant, Encadrant prof., Invité. https://isgis.rnu.tn/userfiles/files/charte%20pfe%20isgis%281%29.pdf | [V] |
| ISGIS charter, same document | 2026 | Jury of at least président + rapporteur + encadrant. The encadrant's absence means postponement. The rapporteur can file a **motivated non-validation report 48 h before** the defence. Defence = oral presentation + Q&A + deliberation. Decisions: validation, or validation **sous réserve de corrections within 15 calendar days**, approved by the president. Digital deposit is mandatory. Report **≤ 60 pages** excluding annexes. | [V] |
| ESPRIM student template (L6), "Recommended evaluation scheme" | 2025/26 | Framing and analysis 10 % · State of the art and sources 10 % · Methodology and rigour 15 % · Design and implementation 20 % · **Validation and discussion 15 %** · Report quality 10 % · Oral defence 10 % · Answers and critical distance 10 %. Self-check targets: **≥ 25 references, ≥ 60 % indexed**, similarity **< 15 %**, IEEE style. | [V] (a template; not confirmed as official ESPRIM policy) |
| ENSIT, "Régime des études", A.U. 2025-2026, form GED-FR-33-00 | 28-10-2024 | PFE = "travail d'ingénierie encadré par un enseignant et un industriel". Jury of **3 teachers including the supervisor, plus the industrial supervisor**; the director may invite experts. Defence **no later than 31 December**, otherwise the student repeats the year. https://ensit.rnu.tn/storage/app/public/pages/August2025/RJnELkSxoh0VYpAEhkc2.pdf | [V] |
| ESPRIT, "Règlement de la scolarité, cours du jour 24-25" | Feb 2025 | PFE ≥ 6 months (table: 26 weeks, 30 ECTS). Jury of 3: president, supervisor(s) (academic and professional), invited member. Assessed through periodic evaluations plus academic, professional and technical follow-up, the defence and the final jury. Deposit: report **signed by both supervisors and stamped by the company**, an **anti-plagiarism report < 18 %**, and an internship certificate. PFE grade **≥ 10/20** required. Plagiarism: "le texte doit être placé entre guillemets". https://www.esprit.tn/wp-content/uploads/2025/02/Reglement-de-la-scolarite_cours-du-jour-24-25.pdf | [V] |
| ESSECT Guide PFE Consolidé 2024 / ISEAHM Guide 2025-26 (annexe K) | 2024 / 2025 | Grids exist as annexes (criteria include "pertinence de la thématique", "rigueur méthodologique"). The PDFs would not download in full (ESSECT returned HTML, ISEAHM was over 10 MB and truncated). | [S] |

### 3.2 Defence format (consensus)

- **Format.** 20–30 min presentation, then jury Q&A, then closed deliberation. [S: tanitjobs 2026 guide https://www.tanitjobs.com/blog/1027/guide-stage-pfe-civp-emploi-junior-tunisie-2026/; ISGIS charter V]
- **Grade.** Communicated as a mention; the numeric grade is often not given (ISEAHM guide snippet [S]).
- **Mention scale** (used on PVs, IHEC charter V): Passable / Assez Bien / Bien / Très Bien, plus "félicitations du jury". In practice: ≥ 16 → Très Bien, ≥ 18 → often "Excellent" or félicitations.
- **Plagiarism removes the mention.** IHEC Carthage: in case of plagiarism, the defence is postponed **"et suppression de toute mention (Assez Bien, Bien, Très Bien)"**. [V]

### 3.3 Polytechnique Sousse defence specifics [V]

- **Announcement.** The 2025-2026 page (https://www.polytecsousse.tn/soutenances-pfe-2025-2026/) says the PFE is "évalué par un rapport ainsi qu'une soutenance devant un jury" made up of "enseignants et professionnels", with supervisors and partner companies involved.
- **Preparation seminar.** A June/July 2023 seminar, "Comment réussir sa soutenance de PFE" (https://www.polytecsousse.tn/comment-reussir-sa-soutenance-de-pfe/), stressed "clarté et concision", "maîtrise du sujet" and "répondre aux questions avec précision et assurance". It gave no durations.
- **Ceremony.** A "Bal des soutenances" is held each July (https://www.polytecsousse.tn/bal-pfe/).

---

## 4. Polytechnique Sousse: full profile

### 4.1 Identity [V]

- **Legal name:** `École Supérieure Polytechnique Privée de Sousse` (règlement intérieur and CTI).
  - Brand: **Polytechnique Sousse**. Site logo alt text: "Ecole Polytechnique de Sousse". Students write "École Polytechnique de Sousse", "Polytech Sousse" or "EPS".
  - Do **not** confuse it with ENISo (public), EPI Sousse / episup.com (another private school), or Polytech Intl.
- **Domain:** **https://www.polytecsousse.tn/** (note "polytec", without the h).
  - The EUR-ACE database lists `polytechsousse.tn`, and a 2009 press release lists `polytecsousse.com`.
  - E-mail: contact@polytecsousse.tn; internships: stage@polytecsousse.tn.
  - Student intranet: https://polysys.polytecsousse.tn/espace/
- **Address:** Route Ceinture Sahloul, Entrée Kalaa Sghira, 4021 Sousse (site). The EUR-ACE record gives Boulevard Khalifa Karoui, 4054 Sousse.
- **Ownership and group:** created **2009**, run by **GFI – Groupe de Formation et d'Ingénierie** (SA). The campus has opened in 2019. Other units: a prep cycle, an architecture school (since 2014), the **Estim** business school, **PolyFC** (training and certification: TOEIC, DELF, Pearson VUE), "Poly Digital School" and the GFI Incubator (2023).
- **Students:** 1,169 in the engineering cycle in 2023-24.
- **Accreditation:** CTI audit presented 11 June 2024, renewal of the **EUR-ACE** label for 6 specialities.
  - CTI report: https://www.cti-commission.fr/wp-content/uploads/2024/07/polytech_sousse_tunisie_rmad_202406.pdf
  - EUR-ACE record: https://eurace.enaee.eu/node/18450
- **Leadership:** DG Boutheina GHARBI (CTI 2024). Director **Dr. Nadhem SAYARI** signs the règlement intérieur 2026-27.

### 4.2 Specialities ("Diplôme national d'ingénieur spécialité …") [V, CTI 2024 + site 2026]

| Speciality (diploma wording) | Parcours (from S4) |
|---|---|
| Génie informatique | Génie Logiciel · Business Intelligence · Data Science (site: "Data Science & AI") · Cybersécurité · Internet des Objets |
| Génie électromécanique | Systèmes industriels et robotique · **Mécatronique** |
| Génie électrique et automatique | — |
| Génie civil | — |
| Génie télécom et réseaux | — |
| Génie biotechnologique | (incl. "Intelligence artificielle et biotechnologie" content) |

- **Discontinued:** Génie mécanique, Génie mathématiques appliquées (closed **from 2023-24**) and Génie informatique de gestion. They are still offered in the internship-request form.
- **Mécatronique** is a parcours of génie électromécanique, not a separate diploma.
- **No génie industriel** diploma.
- **Licences:** Big Data et Analyse des Données, Réseaux et Cybersécurité, Business Intelligence, Génie Logiciel et SI, Bioressources et Économie Circulaire, and others.

### 4.3 PFE rules [V]

- **Règlement intérieur 2026-2027** (https://www.polytecsousse.tn/wp-content/uploads/2024/08/Reglement-Interieur-Ecole-Polytechnique-Sousse-2026-2027.pdf), Art. 4:
  > "En dernière année, la formation comprend un projet de fin d'études (PFE) à caractère professionnel … L'étudiant est tenu de respecter les délais fixés par le service des stages pour le démarrage, le déroulement et la soutenance de son PFE, faute de quoi la validation de celui-ci peut être compromise … Tout stage fait l'objet d'une convention entre l'établissement d'accueil, l'école et l'étudiant."
- **Art. 8 (diploma conditions):** validation of the PFE, plus **B2 in French and English** "attesté par une évaluation interne … ou, à défaut, par une certification internationale". This is **new**: in 2024 the CTI noted "aucun niveau n'est requis pour être diplômé".
- **Art. 17:** projects **cannot be re-sat** (no rattrapage).
- **Art. 11:** late reports are penalised.
- **Art. 15:** fraud goes to the conseil de discipline.
- **No plagiarism threshold, AI clause, page limit, formatting guide or cover template** is published anywhere on the site. The Documents utiles, Stages and Demande de stage pages were checked.
- **Durations** (règlement intérieur cited by the CTI 2024):
  - stage initiation 4–6 weeks
  - stage technicien 4–8 weeks
  - **PFE 16–24 weeks, 30 ECTS**
  - at least 28 weeks of internships in total
  - The 2026 site says "ingénieur ≥ 16 semaines".
- **Supervision:** "encadré par au moins un enseignant de Polytechnique Sousse" (CTI).
- **Teaching language:** French. English modules in years 1–2, German in year 3. The CTI notes that students learn "à examiner de manière critique des publications académiques … et à intégrer ces connaissances dans leurs rapports de stages". Expect a **state-of-the-art section with real papers**.
- **Since 2023-24**, all programmes have ≥ 1 AI module and a module "enjeux énergétiques et environnementaux" (extended to Génie informatique in 2024-25). A sustainability paragraph is aligned with the curriculum.

### 4.4 Recent Polytechnique Sousse PFE topics (2025–2026) [V: repos read, no report files, no grades]

| Repo | Speciality | Topic | Host | Evidence of quality |
|---|---|---|---|---|
| https://github.com/mohamedkhalilboujdey/Intelligent_Real-Time_OEE_Monitoring_And_AI-Powered_Decision_Support_System | Ingénieur (industrial IoT/AI) | Real-time OEE monitoring, RAG diagnostic engine (Sentence-BERT + DeepSeek-R1 1.5B via Ollama, 77 fault-cause-action pairs), MobileNetV2 vision re-check | A.E.C. S.r.l. Tunisia (automotive wire harness) | **Validated against the engineer's manual figure**: unplanned downtime 1237 s vs 1206 s (Δ31 s); availability 95.24 %, quality 97.19 %; OEE target 85.5 % |
| https://github.com/RawandBenAhmed/guideme-pfe | Génie informatique, Data Science | AI tutor agent for a VR chest-drain simulation (LangGraph 6 nodes, Whisper, LLaMA 3.3 70B, YOLOv8-cls **99.69 % top-1**) | Tadreex | metric-first README |
| https://github.com/amir-bendhiab/convoyeur-tri-intelligent | Génie électromécanique (academic project, Apr 2026) | Smart waste-sorting conveyor: TIA Portal, OpenCV, ROS2 | — | — |
| https://github.com/mariem-jouili/PredictiveMaintenance_MLOps | GI | Predictive maintenance + MLOps | — | — |

LinkedIn [S]: E7 (électromécanique, AVIONAV, TB), E8 (génie civil, TB), and an électromécanique PFE at Hutchinson Sousse ("amélioration de l'efficience et réduction du taux de rebut").

### 4.5 Polytechnique Sousse cover profile (same format as `05-pages-de-garde.md`)

**Status: PARTIAL.** The identity, wording and specialities are verified. The layout is **inferred**: no post-2012 cover image or template is public. The skill should mark every inferred line as a placeholder the student must confirm against the model the service des stages hands out.

| Field | Value | Tag |
|---|---|---|
| Header text lines | `République Tunisienne` / `Ministère de l'Enseignement Supérieur et de la Recherche Scientifique` / `École Supérieure Polytechnique Privée de Sousse` (or the brand `Polytechnique Sousse`) | ministry lines are **inferred** (the standard for private schools that award a *diplôme national*); the school name is [V] |
| Logos | **Polytechnique Sousse logo** (blue "Poly" with an orange hex-nut "o", "SOUSSE" small top-right, "technique" below), https://www.polytecsousse.tn/wp-content/uploads/2020/09/cropped-logo-polytech.png, top-left. **Host-company logo** top-right. Optional: Université Polytechnique / GFI. | logo [V]; placement inferred |
| Document type wording | `Rapport de Projet de Fin d'Études` | [V 2012 text: "Rapport de Projet de Fin d'Etudes"] |
| Diploma wording | `présenté en vue de l'obtention du Diplôme National d'Ingénieur en <Génie informatique / Génie électromécanique / Génie électrique et automatique / Génie civil / Génie télécom et réseaux / Génie biotechnologique>`, optional line `Parcours : <Data Science / Cybersécurité / Mécatronique …>`. The 2012 variant is `du Cycle d'ingénieur en génie civil`. | diploma name [V CTI]; sentence form inferred |
| Title | uppercase, centred, between rules | [V 2012] |
| Author | `Réalisé par :` (binômes allowed: 2012 had two students) | [V 2012] |
| Supervisors | `Encadré par :` with sub-labels **`École :`** and **`Professionnel :`** (two columns) | [V 2012] |
| Host organisation | `Travail proposé et réalisé en collaboration avec :` + organisation | [V 2012] |
| Jury | **Absent from the 2012 cover.** Recommended for 2025+: optional block `Soutenu le … devant le jury composé de : Président · Rapporteur · Encadrant académique · Encadrant professionnel`. The site confirms the jury is made of "enseignants et professionnels". | [V] absent in 2012; block is inferred |
| Year | `Année Universitaire : 2025/2026` (slash form) | [V 2012 format] |
| Code / order number | **None found.** Do not invent one. Leave an optional `Réf : ……` hook off by default. | [V absence] |
| Language | French by default. English covers occur in peer schools, and Polytechnique Sousse students' READMEs are often in English. Allow an EN variant: `Graduation Project Report` / `National Engineering Diploma in …` / `Academic year`. | inferred |
| Back cover | Résumé + Mots-clés / Abstract + Keywords (Tunisian norm; see `05`) | inferred |
| Report rules | No public guide. Apply the base profile (A4, 12 pt, 1.5 spacing, 2.5 cm margins, IEEE references). The ~60–70 page body comes from the family-A guides (see `01`). | inferred |

```latex
% Polytechnique Sousse cover: field map for the skill (inferred layout, verified wording)
\SchoolLegal{École Supérieure Polytechnique Privée de Sousse}
\SchoolBrand{Polytechnique Sousse}
\DocType{Rapport de Projet de Fin d'Études}
\Diploma{Diplôme National d'Ingénieur}
\Speciality{Génie informatique}        % one of the 6
\Parcours{Data Science}                 % optional
\Supervisors{École: …}{Professionnel: …}
\HostLine{Travail proposé et réalisé en collaboration avec :}
\AcademicYear{2025/2026}
\ShowJury{false} \ShowMinistry{true} \ShowCode{false}
```

---

## 5. Recent trends (2024–2026)

- **Topics.** LLMs and agents dominate IT PFEs (RAG, LangGraph, n8n automation, local LLMs via Ollama), as do BI + ML platforms, DevSecOps and MLOps, embedded and IoT security (Cyber Resilience Act, PSA, SESIP in L2) and Industry 4.0 (OEE, predictive maintenance, OPC UA/MQTT, PLC migration).
  - Evidence: L1–L9, E1–E9, §4.4, and the OneTech 2025 themes.
- **Structure.** Agile chapters ("Sprint 0 … Sprint n") remain standard for licence and software PFEs.
  - Engineering and data reports increasingly add a dedicated **validation / experimentation chapter** (L7: "Validation, Expérimentation et Évaluation"; E2: "Analyse critique des résultats").
  - Comparison tables before every choice (Inmon/Kimball, CRISP-DM/Scrum, PLC A/B).
- **New back matter.** Several new kinds of annexe appear:
  - carbon-footprint chapters (L2)
  - AI-use declarations (L6)
  - traceability matrices (L6)
  - reproducibility notes (L6)
  - detailed evaluation tables and test extracts (L5)
- **Multilingual abstracts.** Abstracts appear in FR + EN + **AR**, sometimes a fourth language (L3: German).
- **Artefacts.** Supporting material moves beyond the PDF: GitHub repos, demo videos (`demo_PFE.mp4`, YouTube) and Slidev or Typst decks. Examples: https://github.com/hamza-rx12/pfe-pres-slidev (a Typst report).

---

## 6. Rule changes 2024–2026

| Change | Institution / scope | Evidence |
|---|---|---|
| **Reports scanned for AI use, not only plagiarism.** "Tous les rapports (PFA, PFE, stage, ...) sont systématiquement analysés avec des outils de lutte contre le plagiat **et contre toute utilisation d'outils d'IA**." | ENSIT, Régime des études 2025-2026 | [V] https://ensit.rnu.tn/storage/app/public/pages/August2025/RJnELkSxoh0VYpAEhkc2.pdf |
| **AI charter.** Forbidden: using AI to paraphrase someone else's text, or **generating text or a literature synthesis ("considéré comme fraude")**. Tolerated: planning; visuals and slides ("**mentionner l'utilisation du modèle de langage génératif utilisé**"); explaining, translating and summarising (to be verified); literature search (verify the references); grammar; Copilot/M365 for data. Detection: **GPTZero or Turnitin** plus jury judgement; IHEC ethics committee. Plagiarism means a postponed defence and **all mentions removed**. Harvard citation style. | IHEC Carthage, charter created 13/03/2025, covers licence, master and PhD | [V] (rendered pages read) https://ihec.rnu.tn/userfiles/files/Charte%20sur%20l%E2%80%99inte%CC%81grite%CC%81%20acade%CC%81mique%20et%20l%E2%80%99usage%20raisonne%CC%81%20de%20l%E2%80%99Intelligence%20Artificielle%20de%20l%E2%80%99%20IHEC%20CARTHAGE%20(1)%20(2).pdf |
| **PFE charter Art. 15.** Generative AI is allowed "uniquement comme outil d'assistance à la rédaction, à la traduction ou à la recherche documentaire"; the student remains solely responsible; "**Toute utilisation substantielle … doit être** [déclarée]" (the sentence is truncated in the PDF). Art. 14: similarity software. | ISGIS Sfax, charter v01 18/06/2026 → v02 04/09/2026 | [V] https://isgis.rnu.tn/userfiles/files/charte%20pfe%20isgis.pdf |
| **DGET PlagPrevent.** The official plagiarism platform for all ISETs. "Il n'existe pas de seuil universel. C'est votre jury qui décide"; < 15 % (excluding the bibliography) is generally acceptable. **"Génération de sections entières sans déclaration"** is not permitted. | 24–25 ISETs | [V] https://dget.plagprevent.com/ |
| **Similarity thresholds** | **SUP'COM ≤ 10 %** (Compilatio/Turnitin; a favourable report is a condition for authorisation; covers PFE, P2M and theses) [V] https://supcom.tn/storage/app/public/pages/D%C3%A9marche%20qualit%C3%A9/proc%C3%A9dure%20de%20lutte%20contre%20le%20plagiat.pdf · **ESPRIT < 18 %** (24-25) [V] · ISEAH Kef 20 % master / 25 % licence (PlagScan) [S] · ISLAI Béja and ISEAH Zaghouan (2026) 20 %, Turnitin [S] · MIT Polytech < 25 % [S] · ENIT: Compilatio/PlagPrevent, no published threshold (see `01`) | mixed |
| **Carbon footprint of the PFE.** "Guide d'Estimation du bilan carbone d'un Projet de fin d'études", K. Marzouki and Z. Channouf, ISI (Univ. Tunis El Manar), 2026, v1.0. A 2025-26 ISI report adds a **"Carbon Footprint" chapter** (Scope-3 style; transport, IT equipment amortisation, electricity/cloud/AI-assisted development, printing; ADEME factors adjusted to 0.545 kg CO₂e/kWh for Tunisia). | ISI | [S] cited in L2's `biblio.bib`; the guide itself was not found online |
| **Language certification for the diploma.** B2 in French **and** English (internal test or international certificate) | Polytechnique Sousse RI 2026-27 (new since the 2024 CTI audit); ESPRIT 24-25 | [V] |
| **Curriculum** | Polytechnique Sousse: ≥ 1 AI module in every programme; "enjeux énergétiques et environnementaux" (2023-24, GI from 2024-25); Génie mécanique and GMA closed (2023-24) | [V] CTI 2024 |
| **AI-use declaration templates in student LaTeX** | ESPRIM 2025/26 template (L6) ships an annex "Declaration of generative AI usage" with example wording and a checklist item "Generative AI usage is declared if applicable" | [V] (not confirmed as official policy) |
| National framework | Ministry indicators on safe AI use in higher education are "en préparation" (December 2025) | [S] https://www.webmanagercenter.com/2025/12/10/557608/tunisie-vers-une-mise-a-jour-des-legislations-sur-lintelligence-artificielle-selon-lunesco/ |
| New cover models | ENIT TIC 2025 English template, ISSAT Gafsa "page de garde officielle 2025", ISITCom 2024/2025 .docx | see `05` [V] |

**Skill implication.** Ship an optional, **on-by-default** front-matter page called "Déclaration d'utilisation de l'IA générative". It should list the tools, the purposes (from the tolerated list) and a statement that the student takes responsibility. The model wording, adapted from the ESPRIM template and the IHEC rules:
> « Des outils d'IA générative (<outil, version>) ont été utilisés pour <reformulation / traduction / correction linguistique / génération de figures / exemples de code>. Tous les contenus ont été vérifiés, corrigés et validés par l'auteur, qui assume l'entière responsabilité scientifique et académique du travail. Aucune section n'a été générée intégralement par une IA. »

Never let the skill produce text that a school classes as "génération d'un texte" without this declaration. Keep the similarity target at **≤ 10 % for SUP'COM** and **≤ 15 %** elsewhere.

---

## 7. Traits of an excellent Tunisian PFE report 2022–2026: a checkable list

Derived from E1–E9, L1–L9, the ISGIS, ESPRIT and ESPRIM grids, and the IHEC and ENSIT rules. Each item can be checked mechanically or by a reviewer.

**Framing**
1. The introduction contains an explicit **Problématique** sentence, **3–6 objectives written as verbs**, and a chapter plan (one sentence per chapter). The general conclusion revisits each objective and says whether it was met (E1, ESPRIM grid).
2. The existing situation is shown as **Étude de l'existant → Critique de l'existant → Solution proposée** (E2, E3), with at least one quantified pain point (hours of manual work, an error rate, a cost).
3. Every major choice (methodology, architecture, tool, model, hardware) has a **comparison table followed by a "Choix adopté" paragraph** (E1 PLC table; E2 CRISP-DM/Scrum, Inmon/Kimball, tools). Count at least 3 such pairs.

**Evidence**

4. There is a **dedicated validation chapter or section** with a protocol (data split or cross-validation, test plan, measurement set-up) (E2, L5, L7, L2).
5. There is at least one **benchmark table** comparing ≥ 3 alternatives or a baseline under the **same protocol**, using standard metrics (AUC/F1/MAPE, latency, OEE…) (E2 7 models × 5-fold; E9 XGBoost vs Prophet).
6. **Numbers come with a target or a reference**: "180 ms vs < 500 ms"; "1237 s vs engineer 1206 s"; "MAPE 3.6 %".
7. **Honest limits.** A "Limites" or "Analyse critique" subsection names weak results and tool failures, with screenshots or causes, and turns them into perspectives (E1 PLCSIM/WinCC errors; E2 weak predictive power). Reports without one are average.
8. **Reproducibility notes**: versions, dataset source, size and date, hyperparameters, and a link to the repo or demo (L6 annex; Polytechnique Sousse repos).

**Scholarship**

9. **References.** Typical TB reports have 22–82. Aim for **≥ 25**, with **≥ 50–60 % papers, standards or books** (ESPRIM target); IEEE numeric style.
   - Every figure or table that is not original carries a citation.
   - Every bibliography entry is cited in the text (lint `\cite` vs `.bib`).
10. **State of the art** includes at least one comparison table of related work or solutions. Standards appear where relevant (CRA, PSA, SESIP, IEC 61131, Eurocodes).

**Form**

11. **Size bands observed in excellent reports.** 90–125 pages in total, a body of about 60–80 pages, **50–125 figures, 6–30 tables**, and 3–6 core chapters plus annexes. Respect the school's limit when it has one (ISGIS ≤ 60; ENIT TIC 70; family-A guides 60/70).
12. **Every figure and table is numbered** chapter.n, has a caption and is **referenced in the text** ("Le Tableau 2.6 présente…", E1). There are no orphan screenshots, and captions follow the school convention.
13. **Front matter is complete and in order.** Cover → (validation or signature page where required) → dédicace (optional) → remerciements → résumé/abstract (+ ملخص) with keywords → TOC → list of figures → list of tables → abbreviations. The "Objectifs du projet" page from E1 is a good optional addition.
14. **Clean UML/SysML/GRAFCET**: one global use case, then a per-sprint or per-module class, sequence and activity view. Diagrams are vector graphics and legible at 100 %. GRAFCET is formalised down to the equations (E1).
15. A **chapter introduction and conclusion** frame each chapter (all E/L reports).

**Integrity (2024+)**

16. A **similarity report** is below the school threshold (SUP'COM 10 %, ESPRIT 18 %, default 15 %). It is attached when required (ESPRIT, SUP'COM).
17. An **AI-use declaration** is present if any AI was used (IHEC, ISGIS, DGET, ESPRIM). There is no AI-generated literature synthesis.
18. Confidential data is masked or anonymised, with an "academic version" of the content where needed (L6 guide, ISGIS Art. 24).

**Optional differentiators (2025–26)**

19. A carbon-footprint annex (ISI 2026 guide), or a sustainability or "enjeux énergétiques" paragraph (Polytechnique Sousse curriculum; OneTech criterion "approche environnementale").
20. Deliverables beyond the PDF (repo, demo video, deployment URL), referenced in an annex.

---

## 8. Sources not reachable (for a follow-up pass)

- **LinkedIn profiles** (E7, E8): HTTP 999. **academia.edu** Polytechnique Sousse génie civil documents: HTTP 403. Both are https://polytecsousse.academia.edu/Departments/G%C3%A9nie_civil/Documents
- **ISEAHM Guide PFE 2025-26** (annexe K grid): the PDF exceeds 10 MB and the download was truncated.
- **ESSECT Guide PFE Consolidé 2024**: the server returned HTML instead of the PDF.
- **ISET Nabeul, "Préparer une soutenance"** (evaluation criteria): fetch timed out. https://isetn.rnu.tn/useruploads/files/Pr%C3%A9parer%20une%20soutenance.pdf
- **ISEAH Zaghouan 2026 guide**: TLS certificate error.
- **ISI carbon-footprint guide**: known only through the citation in L2.
- **Polytechnique Sousse**:
  - Ask stage@polytecsousse.tn for the official page-de-garde model, the PFE guide and the evaluation grid; none is public.
  - The CTI 2018 report (https://www.cti-commission.fr/en/seance-pleniere-du-11-septembre-2018) was not read.
