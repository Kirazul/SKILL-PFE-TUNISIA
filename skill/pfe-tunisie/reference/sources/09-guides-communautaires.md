# 09 — Community, teacher, blog and platform guidance on the Tunisian PFE (rapport + soutenance)

Research date: 2026-12-19. Scope: the non-official layer (blogs, job sites, platforms, teacher course material, slide decks, company PFE books, YouTube, press/opinion), plus the evaluation grids and juries found along the way. Official school guides are covered in `01-school-guides.md`. Real reports are in 02–04, cover pages in 05, and competitor AI skills in 06.

Verification legend:
- **[R]** means the document was opened and read, and the quotes are verbatim.
- **[S]** means the content is known only from a search-engine snippet. The page or file could not be opened (404, timeout or paywall), so treat it as weaker evidence.
- **[X]** means the page exists but no usable content could be extracted.

Quotes keep the original French or English.

---

## A. Resource catalogue

### A1. Blogs and platforms

**1. Researa: "Ace your PFE presentation in front of the jury"** [R]
URL: https://researa.tn/blog/ace-pfe-presentation-jury. Org: Researa (Tunisian LaTeX editor and slides SaaS), no individual author. Date: 2026-05-10.
- Build the talk around what the jury wants to know: problem, why it matters, what was built, whether the results are credible, and whether you understand your choices. *"Your presentation is the compressed version of your entire project, and it heavily shapes the final impression."*
- Order: context/problem, objectives, methodology, design/implementation, results, limitations, conclusion. Skip heavy institutional formality. *"The jury should understand within the first two minutes what your project is about and why it deserves attention."*
- *"Each slide should communicate one main point."* Do not paste big blocks from the report. No slide count is given.
- Example split of a 15-minute talk: about 2 min context, 2 min objectives, 4 min method and implementation, 4 min results, 3 min conclusion and transition to questions.
- Memorise the logic, not a script (*"Do not try to memorize a perfect script word for word."*). Record yourself once or twice. *"Clarity matters more than sounding impressive."*
- Use active first person: "I implemented, I compared, I tested". This **contradicts** the "nous" rule in teacher guides, but the advice is about speaking, not writing (see section E).
- Questions to prepare for: why this method, the limitations, what you would improve, how the results compare to alternatives, and the hardest part. *"A good defense is not pretending the project is perfect."*
- Slides and report must use the same titles, terminology, diagrams and numbers.
- Last 24 hours: *"stop making cosmetic changes unless something is genuinely broken"*, test the file on the presentation machine, and *"Sleep matters more than one extra animation"*.

**2. Researa: "How Tunisian PFE Students Can Write a Better Rapport with LaTeX"** [R]
URL: https://researa.tn/blog/pfe-report-latex-guide-tunisia. Date: 2026-04-10.
- A typical PFE report includes *"a title page, abstract, table of contents, chapter structure, bibliography, annexes, tables, and screenshots."*
- *"Start by defining the document skeleton"* (cover page, acknowledgements, abstract, chapters, conclusion, bibliography). *"write section by section instead of polishing styles too early."*
- *"Keep bibliography management consistent from the first week."* Keep one source of truth. Do not paste formulas as images, and avoid manual spacing hacks near the deadline.
- No package list and no cover layout are given, so this is shallow content.

**3. Researa: "Common LaTeX mistakes in PFE reports"** [R]
URL: https://researa.tn/blog/latex-mistakes-in-pfe-reports. Date: 2026-04-24.
The seven mistakes and their fixes:
1. Manual formatting mixed with sectioning. Fix: use real `\chapter`/`\section` commands with one hierarchy throughout.
2. Weak tables and pasted screenshots of tables. Fix: use proper `tabular` environments.
3. Formulas pasted as images. Fix: *"Math should stay editable and consistent with the rest of the report."*
4. Margins, page size and line spacing set too late. Fix: set them early.
5. Hand-typed bibliography. Fix: use a reference manager.
6. Captions that do not explain the figure. Fix: write self-explanatory captions.
7. Compiling too late. *"The worst time to discover errors is the night before submission."*

**4. Researa: "A Simple PFE Workflow: Report, Slides, and Final Corrections"** [R]
URL: https://researa.tn/blog/pfe-presentation-and-report-workflow. Date: 2026-05-02.
- *"Your slides should come from the structure of the report"*, in the order problem, method, implementation, results, conclusion.
- Keep supervisor corrections centralised in one clean environment. Supervisor comments mix wording, formatting and section order.
- Review the common mistakes before submission. The post is also a product pitch (Researa Slides). It does not cover the post-defence corrected version.

**5. PFEPro (beta.pfepro.com)** [R]
URL: https://beta.pfepro.com. Tunisian SaaS on a waiting list ("47 places restantes pour l'accès gratuit"). Contact: contact@pfepro.com. No date or author.
- Claims: templates with *"Structure formatée selon les normes (ENIT, ENSI...)"*, real-time collaboration with the supervisor, grammar and style correction "en français et en anglais", export to PDF, Word or LaTeX, autosave, AI suggestions (mockup example: "add a comparison with XGBoost"), chart generation, reference checking, plagiarism detection, and a French/Arabic UI.
- Schools named: ENIT, ENSI, SUP'COM, EPT, INSAT, Polytechnique, ISI, ISTIC, ISET, ISG, TBS, "et plus...". The signup form adds Esprit and Dauphine Tunis. The FAQ says templates cover *"les formats standards des principales écoles d'ingénieurs tunisiennes (ENIT, ENSI, SUP'COM, EPT, INSAT, Polytechnique)"*.
- **No per-school format details are published.** There are no margins, fonts or cover specs, only "Conforme aux normes universitaires locales". Its claimed per-school formats **cannot be verified**.
- Pricing: "Entre 10-30 TND / mois", "Accès gratuit à vie pour les 100 premiers", or a one-off payment. The About and Privacy links are empty (#), so this is pre-launch vapour.

**6. Tanitjobs: "Guide stage PFE, CIVP, emploi junior Tunisie 2026"** [R]
URL: https://www.tanitjobs.com/blog/1027/guide-stage-pfe-civp-emploi-junior-tunisie-2026/. Org: Tanitjobs (blog "Conseils Emploi & Carrière"), no named author. Updated 2026-10-30.
- Timeline: start 4–6 months before the internship (field, target companies, CV, school topic bank). Apply 3–4 months before. Get the topic validated and the convention started 2–3 months before. PFE offers peak in December–January: *"les offres qui mentionnent « PFE » dans leur titre sont publiées surtout en décembre et en janvier"*.
- PFE (Bac+5): "4 à 6 mois — projet structurant avec rapport et soutenance", with an allowance of "200-800 TND/mois selon l'entreprise" [S, from the sister page https://www.tanitjobs.com/emploi/stage-tunisie/].
- A topic like "Participer aux projets de l'équipe" is too vague. If you propose your own topic, write half a page covering the problem, the approach and the expected result.
- Convention: *"Ne commence pas avant que toutes les signatures soient réunies."* Check dates, topic, supervisor, hours, allowance, confidentiality and accident cover.
- In weeks 1–2, write a short framing document (need, scope, steps, review dates) validated by both supervisors.
- Keep a logbook (daily work, difficulties, technical choices). Escalate supervisor problems early: *"Un problème signalé au deuxième mois se règle ; au cinquième, il pénalise ta note."*
- Report: follow the school template. Otherwise use summary, introduction, host organisation, existing solutions, method, results, conclusion, bibliography, annexes. Write as you go and get an outside proofreader.
- AI and plagiarism: *"un passage copié ou un texte généré sans être déclaré peut annuler ton travail."* Ask what is confidential, then anonymise it or move it to an annex.
- The report is graded by the university jury **and read by the company supervisor** [S, from the stage-tunisie page].
- Soutenance: one idea per slide, a short demo plus a **backup video**, at least three timed rehearsals (one in front of peers). *"Si tu ne sais pas, dis-le simplement et explique comment tu chercherais la réponse."* Arrive early and invite the company supervisor.
- After the defence: get the internship certificate and a recommendation.

**7. pfebooks.com and The Tunisian Engineers (PFE-book aggregators)** [R]
- https://www.thetunisianengineers.com/pfe/2026 lists 173 PFE books and 2,287+ positions; 63% are in Tunis. Entries include Tunisie Telecom (48 positions, by email, added 23/11/2025), Sofrecom (60, Master/Engineering/Bachelor, 10/11/2025), Orange Tunisie (60), Actia Engineering Services (44), Ooredoo (23), and Telnet. Vermeg and Talan are not listed.
- https://pfebooks.com/catalogue/2026/pfe-book-ey-2026-2027/ (published 2026-11-09): EY Tunisie has 98 topics and 140 places, lasting 3–6 months, in Assurance, Consulting, Parthenon, TAX, Cortex AI, and others. *"Choisissez un seul sujet et notez sa référence"*. There is one individual form per student, even for pairs. *"Les candidatures reçues après la date limite ne sont pas traitées."* The deadline was 30/11/2026.
- The pfebooks.com catalogue also lists PwC (60 topics), KPMG (22), Inetum (24, deadline 06/12/2026) and Bourse de Tunis (24, deadline 31/12/2026) [S, search snippets].
- **Neither site gives report or soutenance advice**, only application guides. The topic sheets show reference, title, domain, location and places.

**8. Orange Tunisie "Challenge PFE" (press: Webmanagercenter, Tunisie Numérique, Webdo, Business News)** [R]
URL: https://www.webmanagercenter.com/2026/07/07/569789/orange-tunisie-poursuit-son-engagement-aupres-de-la-generation-z-avec-la-3eme-edition-du-challenge-pfe-2026/ (2026-07-07). Same story at https://www.tunisienumerique.com/orange-tunisie-poursuit-son-engagement-aupres-de-la-generation-z-avec-la-3eme-edition-du-challenge-pfe-2026/.
- The PFE Book is sent to partner universities and published on social media. 143 interns were selected *"pour leur potentiel, leur motivation et la qualité de leurs candidatures"*.
- During the internship there are workshops on the **soutenance pitch**, communication and stress management. The process then runs: first evaluation, 21 pre-selected, jury of Orange experts, 7 finalists, 3 winners judged on *"qualité, originalité et pertinence"*.
- Takeaway: companies also evaluate the PFE as a *pitch*, which is a different register from the academic defence.

**9. Najim Gestion Academy: "Soutenance PFE : PowerPoint gratuit, discours et questions du jury"** [R]
URL: https://najimacademy.com/fr/soutenance-pfe/. Moroccan (business/ENCG/ISCAE context), © 2026, no author. Included because it is the most complete public question bank. It is **not Tunisian**.
- 14-slide model: title, plan, context, problématique and hypotheses, methodology, theoretical framework, host organisation, results (2–3 slides), recommendations, conclusion/limits/perspectives, thanks.
- Timing for 15 / 20 min: intro+context+plan 2/2, problématique+hypotheses+method 2/3, organisation+theory 1/1, results 6/8, recommendations 2/4, conclusion+limits 2/2.
- Nine typical questions with answer patterns (see section C). For each answer: thank the jury, rephrase, answer in 2–3 sentences, then stop.

**10. 4geniecivil: "Soutenance PFE génie civil – Exemple PowerPoint"** [R]
URL: https://www.4geniecivil.com/2025/03/soutenance-pfe-genie-civil-exemple.html. 2025-03-07, anonymous civil engineer (Maghreb audience).
- 10 slides: title (project, name, institution, date), introduction (context, why chosen), objectives (main and specific), methodology (methods and tools), development (3 slides: phases, studies, plans, calculations), results, conclusion, Questions. It links a "Recueil de Questions Pour Soutenance" whose content was not accessible.

**11. Tuniscope: "La soutenance vécue comme un calvaire"** [R]
URL: https://www.tuniscope.com/article/4316/etude/vie/la-soutenance-vecue-comme-un-calvaire-100817. By "Y.L", 2018-03-06.
- Opinion piece only, with no practical tips. The soutenance is *"vécu pour la plupart, comme une période de stress, d'angoisse et de tourmente"*. It criticises juries that skim reports and students who take shortcuts.

**12. Leaders.com.tn: "Réhabiliter l'encadrement des projets de fin d'études en formation d'ingénieurs"** [R]
URL: https://www.leaders.com.tn/article/21446-rehabiliter-l-encadrement-des-projets-de-fin-d-etudes-en-formation-d-ingenieurs. By Mohamed Ali Mahjoub, maître de conférences at ENISo, 2017-01-17.
- Engineering PFE: 4–6 months. Evaluation is based on the internship report, the host-company evaluation form, and an oral defence *"appuyée par un rapport d'environ soixante pages"*.
- Jury: president (teacher), rapporteur (teacher), academic tutor, and company tutor.
- Supervisor's role: provides the existing state of the art and technical sheets, and runs periodic "État d'avancement et Questions" meetings. At the end, the supervisor is responsible for preparing the oral, the **report plan and its correction**, and for anticipating questions that were not answered convincingly.

**13. Tunisie Numérique / Business News / AllAfrica (La Presse) on AI and academic work** [S]
- https://businessnews.com.tn/2026/01/16/triche-a-lia-a-la-fac-des-sciences-ce-que-cette-affaire-revele-vraiment/1383175/ (2026-01-16) covers an AI cheating case at a Tunis faculty.
- https://fr.allafrica.com/stories/202611190616.html (2026-11) is an op-ed: "Recherches académiques et intelligence artificielle – La fin de l'esprit critique ?"
- https://www.tunisienumerique.com/?p=925304 gives generic advice: use AI as an assistance tool, not for copying, and personalise its output.
- None of these give PFE-specific rules. Context only.

### A2. Teacher course material and grids

**14. Taieb NAILI (Technologue en Génie Mécanique, ISET Médenine): "Guide PFE", 2012/2013** [R]
URL: https://www.slideshare.net/slideshow/guidepfepdf/266194779 (also hosted at https://cahier-de-prepa.fr/taieb/download?id=40, now offline [X]).
- Report: at least 30 pages excluding annexes (*"devrait comporter au moins 30 pages"*). A4, single-sided, bound on the left.
- Order: cover, dedications, thanks, TOC, list of figures, list of tables, general introduction, 2–3 technical chapters, general conclusion, bibliography and netography, annexes, then **abstracts and keywords in Arabic, French and English**.
- Abstract: 100–150 words in all three languages.
- TOC is generated automatically, with at most 3 sub-levels. A list of tables is required if there are more than 3 tables.
- Introduction: 1–3 pages covering the problem, interest, objectives and method, plus a one-line announcement of each chapter.
- Each chapter has its own introduction, development and conclusion. Numbering is hierarchical (1, 1.1, 1.1.1).
- General conclusion: recall the objectives, summarise, then give limits and perspectives.
- Bibliography is alphabetical by author. Netography gives a short description of each site and the **last visit date**.
- Typography: Times New Roman 12, line spacing 1.5, justified, 2.5 cm margins. No underlining, bold or italics except in citations.
- Header and footer ≤ 9 pt: report title on the left and "ISET de Médenine" on the right; students on the left, page number centred and academic year on the right. They appear only on numbered pages.
- Figure captions go **below**, table captions **above**, numbered per chapter, and must not be split from their content.
- Use **"nous", not "je"** (except in the acknowledgements), and avoid "on". No copy-paste.
- If several students worked on the project, the acknowledgements must state each one's contribution.
- Submission: before the defence, paper copies, the signed specification (cahier des charges) and a CD (DOC report and PPT). After the defence, paper copy and CD (final DOC, PDF, PPT and CAD files). Pass mark ≥ 10/20.
- Soutenance: *"La durée de l'exposé est de 20 minutes, suivi d'une discussion de 15 minutes environ."* **15–20 slides max.** Required content: title page (title, students, supervisors), plan, introduction, host company and context, objectives, technical content, conclusions, perspectives.
- Slides: font > 20 pt, preferably bold; bullets, not paragraphs; prefer figures; high contrast; slide number at the bottom right.
- Delivery: never read the slides, speak loudly and slowly, keep eye contact, and never turn your back to the jury. Note the jury's remarks afterwards.

**15. Mohamed Sahbi (Microsoft Student Partner): "Comment réussir sa soutenance PFE"** [R]
URL: https://pt.slideshare.net/slideshow/comment-russir-sa-soutenance-pfe/22531698. Upload about June 2013 (inferred from the file name). 22 slides, 83.5K views, so widely circulated among Tunisian students.
- *"15 -20 diapositives en totale"*. Timing: *"15 minutes : monome + binome"*, *"20 : trinome"*. *"Il faut s'entraîner au moins 5 fois sur l'exposé avant de passer en scène."*
- Plan: Introduction, Contexte général (problématique and solution), Conception, Réalisation et Tests, Conclusion et perspectives. Introduction: *"1 ou 2 diapositives maximum"*. Perspectives: *"2 ou 3 points maximum"*.
- Titles are one line of 5–6 words at 32–44 pt. Body text is 22–28 pt. *"Ne pas écrire de texte en majuscule"*.
- White background with *"2 ou 3 couleurs pour toute la présentation"*. Avoid red/green pairs (colour-blind viewers) and yellow on white.
- *"2 ou 3 types d'animations"*, no transitions, slides numbered.
- KISS: one key idea per slide, the 6×6 rule, short phrases. **Exclude source code.** Avoid internet images.
- Do not judge your own work. Put the answers to anticipated questions in **backup slides after the "Merci" slide**.

**16. ISET Nabeul: "Préparer une soutenance" and "Recommandations pour la rédaction du rapport de stage de fin d'études"** [S, both files now 404]
URLs: https://isetn.rnu.tn/useruploads/files/Pr%C3%A9parer%20une%20soutenance.pdf and https://isetn.rnu.tn/useruploads/files/RECOMMANDATIONS%20POUR%20LA%20REDACTION%20DU%20RAPPORT%20DE%20STAGE%20DE%20FIN%20D'ETUDES.pdf
The search snippets show:
- A section titled *"Les critères d'évaluation du rapport de PFE et de sa soutenance ; FORME ET CONTENU. Présentation du plan à suivre, annoncer ses intentions."*
- Present the problem studied and the plan, one slide per main idea, eye contact, non-verbal communication.
- Answer questions *briefly without sounding curt*. Questions are of three kinds: information, interpretation and methodology (the snippet attributes this material to Université de Sousse).
- *"Faire des phrases courtes et précises ; Soigner l'orthographe et la grammaire"*. Dedications are not compulsory. Thanks fit on one page.

**17. ISET Siliana: "Stages" page** [R] (updated 2025-03-07)
URL: https://isetsl.rnu.tn/fr/article/656/stages
- Documents: demande de stage, *"Fiche de description du sujet de PFE … à signer par l'encadreur professionnel et l'encadreur universitaire"*, lettre d'affectation, fiche de suivi et d'évaluation (filled in by the company supervisor), attestation de stage, and the company evaluation form *"remplie (sous pli fermé)"*.
- Report: three signed copies plus a CD, submitted *"au plus tard une semaine avant les soutenances de PFEs"*.
- Soutenance: *"vous aurez 15 à 20 mn pour présenter votre travail"*. Results are posted within one week.
- The guide PDF (https://isetsl.rnu.tn/useruploads/files/guide%20de%20stage%20iset%20siliana.pdf, now 404) is described in snippets as having a section on "erreurs classiques". It also advises numbering slides, using a legible font, not overloading slides, and starting the *journal de stage* on day one, noting each task.

**18. Scribd and Coggle teacher/student guides** [X]
- https://fr.scribd.com/document/1059745146/Guide-Rapport-PFE: snippets mention **using the same zoom for all screenshots** and **never typing the table of contents by hand**. The body text was not accessible.
- https://fr.scribd.com/document/1055549836/h: "Guide de rédaction et de présentation orale d'un PFE", 34 pages; content not accessible.
- https://fr.scribd.com/document/1020494098/Guide-PFE: 5 pages on structure and layout; not accessible.
- https://fr.scribd.com/document/1099598660/Guide-Rapport-pdf: ISET Béja mini-project guide; not accessible.
- https://coggle.it/diagram/aQITx4MU2FNA8i3D/t/guide-de-r%C3%A9daction-du-rapport-pfe: mind map, title only.

**19. Overleaf templates by Tunisian teachers and students** (already covered in 00/05; noted here for the community rules they embed) [S]
- ENIT ICT department template (main.tex dated 2025/04/04): page limits excluding annexes are 30 pages for PFA1, 50 for PFA2 and **70 for the PFE**. Expand every acronym on first use.
- Ines Abdeljaoued Tej (Univ. Carthage, ESSAI) template, CC BY 4.0.
- ENETCOM template by Sarah Ouerghemmi (one file per chapter via `\input`).

### A3. Company PFE books (what employers expect)

**20. Inetum Tunisia PFE Book 2025 / 2022-23** [S, PDFs now 404]
https://www.inetum.com/upload/public/media/document/2024-11/inetum-tunisia-pfebook-2025.pdf. Students pick **2 subjects** from the book as the first step.

**21. Groupe 3S PFE Book 2023-24, EY (ENETCOM host)** [S]
https://enetcom.rnu.tn/userfiles/files/AU_2023-2024/PFE/catalogue_3S.pdf and https://enetcom.rnu.tn/userfiles/files/AU_2023-2024/PFE/EY.pdf. Not opened.

**22. ACTIA 2022 catalogue and Sofrecom/Orange posts on LinkedIn** [S]
- https://www.linkedin.com/posts/malek-boujebli-24603893_catalogue-des-stages-pfe-actia-2022-activity-6868519707847208961-9TSM
- No Tunisie Telecom, Vermeg or Talan book PDF is publicly indexed. Tunisie Telecom's book is distributed **by email** (per The Tunisian Engineers).

What the PFE books show, from the listings that were read (EY, The Tunisian Engineers, Orange):
- Each topic has a reference (e.g. "#Audit 01"), a domain, a location and a number of places, often for a pair (binôme).
- Duration is 3–6 months.
- Companies then judge **quality, originality, relevance**, and Orange trains interns to **pitch**.
- Consequence for the report: put the company's topic reference and title verbatim on the cover or in the introduction, and frame the context as the company's business problem.

### A4. YouTube (titles and channels only; descriptions were not retrievable)

Titles and channels come from oEmbed.
- "Rédiger un rapport de PFE avec LaTeX et une template professionnelle", channel BOUDRIBILA. https://www.youtube.com/watch?v=Z0c3Km0rujc
- "Initiation Overleaf - Rédaction du rapport PFE", channel USMSTutorials (Moroccan university, USMS). https://www.youtube.com/watch?v=AEYqwr0xkF8
- "Tuto 15: Création d'un rapport (PPF) avec une table de matière avec LATEX sous OVERLEAF", channel JaneDeveloppeuse. https://www.youtube.com/watch?v=v5B4qJpn6YI
- "Réussir la Préparation de Ta Soutenance (PFE): 2026 – أسرار نجاح مشروع نهاية الدراسة نصائح و أمثلة", channel Lets Learn with Fadoua. https://www.youtube.com/watch?v=f75e_3PQrpc
- "[PFE] Présentation de PFE sur PowerPoint (Soutenance)", channel Biowlogy. https://www.youtube.com/watch?v=7USXFmUe1vk
- "Réussir son support de soutenance de PFE". https://www.youtube.com/watch?v=Hq7RUYUD-b4 (the oEmbed lookup failed)

No Tunisia-specific LaTeX PFE video with a readable description was found.

### A5. Real Tunisian defence decks (structure evidence)

- ISET Tozeur / Curiosity Agency, "Application de Gestion Scolaire avec Approche DevOps": 8 slides. Order: title, Introduction, Contexte du Projet, Méthodologie SCRUM, Architecture et DevOps, Analyse et Conception, Réalisation, Conclusion [R]. https://es.slideshare.net/slideshow/devops-devops-devops-cloud-cloudet-cloud-pptx/280852269
- SlideShare decks of 28, 33 and 38 slides (ISG Sousse 2016, a mobile banking app, a generic defence) [S]. Real decks often exceed the 15–20 slide recommendation.

### A6. Not found or not reachable

- **No posts were found on Medium or dev.to** by Tunisian students about PFE writing.
- **No LinkedIn Pulse articles** titled "conseils rapport PFE", "erreurs PFE" or "remarques du jury PFE" by Tunisian professors are indexed. The LinkedIn hits are only personal "I defended my PFE" posts and topic announcements.
- **No public Facebook group content** is reachable.
- **No PFE content was found on jobi.tn, keejob or emploitunisie.**
- **No espacemanager article** on writing or defending a PFE was found. These sites only cover company PFE challenges.

---

## B. Evaluation grids found (criteria and weights)

**G1. ISGIS Sfax: "Fiche d'évaluation d'un PFE", réf ID.FO19 v02, 10/06/2026** [R]. Annex to the "Charte des PFE à l'ISGIS" (ID.MA66, 18/06/2026), https://isgis.rnu.tn/userfiles/files/charte%20pfe%20isgis.pdf

| Block | Criteria | Points |
|---|---|---|
| Encadrant | Assiduité, Réalisation, Autonomie | /5 |
| Rapporteur | Contenu du rapport, Rédaction, Apport | /5 |
| Présentation | Présentation, Expression orale, Pertinence des réponses | /7 |
| Subtotal | | **/17** |
| Excellence bonus | Brevet (attestation de dépôt), déploiement industriel complet avec résultats mesurables (company attestation), article scientifique accepté (lettre d'acceptation) | /3 |
| Total | | /20 |

- *"Toute attribution d'une note supérieure à 17/20 doit faire l'objet d'un rapport circonstancié et argumenté"*. Without supporting proof, the grade is *"automatiquement plafonnée à 17/20"*.
- The form also asks: "Recommandez-vous ce projet pour la foire universitaire ? Oui / Non".

**G2. ESIP Gafsa (private engineering school): "Fiche d'évaluation du Jury de Soutenance – PFE Cycle Ingénieur"** [R]. Accreditation annex; the school was authorised in 2013. https://www.esip.tn/accreditation/APPENDIXES/APPENDIX_011/evaluation_form_end_study-French.pdf
Jury: Président, Rapporteur, Encadrant ESIP, Encadrant industriel. Soutenance criteria, scored per student:

| Domain | Criterion | Points |
|---|---|---|
| FORME | Présentation | 2 |
| FORME | Expression orale | 2 |
| FOND | Qualité de la discussion : aptitude à dialoguer | **4** |
| FOND | Mise en contexte du travail | 2 |
| FOND | Description de la problématique | 2 |
| FOND | Conception de la solution | **4** |
| FOND | Réalisation et tests | 2 |
| FOND | Maîtrise des connaissances théoriques | 2 |
| Total | Note de la soutenance | /20 |

Final PFE grade: **0.3 × note du rapporteur + 0.4 × note de la soutenance + 0.3 × note des encadrants**.

**G3. SUP'COM: "Charte du Jury des Soutenances des Projets", réf ID.373 v01** [R]. https://www.supcom.tn/storage/app/public/documents/June2025/LYMPsN3yvZDV2g6bv2M1.pdf
Criteria, unweighted:
1. *"Qualité du rapport écrit (structure, clarté, rigueur scientifique)"*
2. *"Présentation orale (clarté, maîtrise du sujet, capacité de synthèse)"*
3. *"Pertinence des résultats, de la démarche méthodologique, du prototype"*
4. *"Réponses aux questions du jury"*

The jury also checks *"la cohérence entre les objectifs initiaux et les résultats obtenus"*. The academic supervisor's grade must be taken into account in the final grade.

**G4. ESPRIT: "Règlement de la scolarité, cours du jour 24-25", art. 7-10** [R]. https://www.esprit.tn/wp-content/uploads/2025/02/Reglement-de-la-scolarite_cours-du-jour-24-25.pdf
- Components: *"évaluations périodiques, suivi académique, suivi professionnel, suivi technique, évaluation de la soutenance finale, jury final"*. No weights are given.
- Pass mark ≥ 10/20.

**G4b. ISEAHM Mahdia: Guide PFE 2025-2026 (licence), p. 19** [R]. https://iseahm.rnu.tn/userfiles/files/GIDE%20PFE%20ISEAHM%202025-2026.pdf
- *"La qualité du document écrit (Note 1 : (09/20)), la qualité de la présentation orale et de la discussion (Note 2 : (09/20)), la communication de l'étudiant avec l'encadrant (Note 02/20). La note attribuée du PFE est la somme des trois Notes"*. Annex K is an image only.
- The defence is *"une présentation orale par le binôme, d'une durée de 10 minutes, suivie de questions … Elle ne doit pas dépasser 45 minutes."* Jury: president, rapporteur and supervisor.
- The jury looks at *"l'authenticité du travail présenté et la qualité de votre expression orale"*.
- Slides: font size *"taille 18 par exemple"*, *"25 mots au maximum : titre et mots clés"*, one idea per slide, a short demo video is allowed.
- Report: *"varie entre 35 et 45 pages (tout mémoire dépassant 45 pages sera refusé par le service PFE)"*. Times 12; chapter titles Times 16 bold; sub-sections 14 bold; sub-sub-sections 12 bold. Preliminary pages in lowercase Roman numerals.
- Questions are likely on *"des points non développés ou des propos non justifiés"* and on *"les perspectives et ouvertures possibles"*. Group your answers by theme (méthodologie, résultats). Saying "je ne sais pas" is better than improvising.
- Avoid: tears, freezing, aggressiveness, interrupting, looking at the ceiling, leaving early.
- The final version is deposited only after the jury president validates the corrections.

**G5. Other grids referenced but not readable**
- ESSECT Guide PFE 2024, annex 1: "pertinence du thème, rigueur méthodologique" [S].
- ISET Nabeul "critères … FORME ET CONTENU" [S].
- **Company evaluation forms:** ISET Siliana uses a sealed envelope [R]. ISGIS uses an "encadrant" block of assiduité, réalisation and autonomie.

**Pattern across the grids:**
- The defence and Q&A carry the largest share: 40% at ESIP and 7/17 at ISGIS. ISEAHM is the exception, where the written report and the oral weigh the same (9/9/2).
- "Aptitude à dialoguer" and "conception" are the two heaviest oral criteria at ESIP.
- The report itself is worth only about 25–30% (rapporteur /5 at ISGIS, 0.3 at ESIP).
- The supervisor and company provide the remaining 30%.

---

## C. Typical jury questions (consolidated)

Sources: Researa [1], Tanitjobs [6], Najim [9], Leaders/Mahjoub [12], Sahbi [15], ISETN/Sousse [16], SUP'COM grid [G3], ESIP grid [G2].

Generic questions (every field):
1. Why this subject, and what was your personal contribution compared with the team or the existing system? (Najim, ISET Mahdia [S]: "insister sur votre apport personnel")
2. Why this methodology, tool or technology rather than alternatives? What is the comparison or benchmark? (Researa, Najim, Tanitjobs)
3. What are the limitations of your work? (Researa, Najim, Sahbi: "don't judge your own work", but give an honest answer)
4. What would you improve or do differently if you started again? (Researa, Najim)
5. Which part was the hardest, and how did you solve it? (Researa)
6. Where do these figures or data come from, and over what period? (Najim)
7. Do the results meet the initial objectives and the specification? (SUP'COM: "cohérence objectifs/résultats")
8. Define concept X that you used. (Najim; ESIP: "maîtrise des connaissances théoriques")
9. Are your recommendations or solution applicable (cost, deadline, owner, deployment)? (Najim; ISGIS bonus for "déploiement industriel")
10. Is it deployed, tested, and with which tests? (ESIP: "réalisation et tests")

Question types: information, interpretation and methodology (ISETN/Sousse [S]).

Field-specific (inferred from the grid criteria and deck plans, not from a published list):
- **Informatics / software:** Why this architecture or framework? Why Scrum? How is security handled? How many users or what load was tested? Why this ML model versus a baseline, and what metrics? How do you deal with overfitting?
- **Mechanical / civil:** Which standards or codes were applied (e.g. API 598 appears in ENIT GM 2026 titles)? What safety factors and simulation assumptions (FEM/CFD mesh, boundary conditions) did you use? Was the prototype validated?
- **Telecom:** What dimensioning assumptions did you use? What performance metrics? (SUP'COM requires a main telecom-engineering component: *"conception/dimensionnement … validation/évaluation des performances"*.)
- **Management / finance:** Are the hypotheses validated? How large is the sample? Are the recommendations feasible?

Answering rules:
- Thank the jury, rephrase, answer in 2–3 sentences, then stop (Najim).
- Do not interrupt (ISEAHM).
- If you do not know, say so and explain how you would find out (Tanitjobs, Najim).
- Keep prepared answers in backup slides after "Merci" (Sahbi).

---

## D. PFE timeline and administrative documents

| Phase | When | Documents | Sources |
|---|---|---|---|
| Topic hunting | Sept–Jan of the final year. PFE books are released Nov–Dec, and offers peak Dec–Jan | CV, PFE-book application (one topic per form at EY; 2 choices at Inetum) | Tanitjobs [6], EY [7], TTE [7] |
| Topic validation | 2–3 months before the start | *Fiche de description du sujet* signed by both supervisors (ISET Siliana). Topic validated by the academic supervisor and pedagogical coordinator, or the master committee (ISGIS art. 4). SUP'COM pedagogical committee | [17], ISGIS, SUP'COM |
| Convention | Before day 1, with all signatures | **Convention tripartite** (school–company–student) stating topic, planning, resources, deliverables and *"points d'évaluation réguliers"* (SUP'COM charter ID.142). Demande de stage and lettre d'affectation (ISET) | SUP'COM, [17], Tanitjobs |
| Start / framing | Weeks 1–2 | Framing note (need, scope, steps, review dates), validated by both supervisors | Tanitjobs |
| Follow-up | Throughout | **Fiche de suivi d'encadrement**: dated rows of activities (choix du sujet, plan, données, chapitre…) signed by the supervisor and student (ISGIS ID.FO75). **Journal / cahier de stage**, daily (ISET Siliana, ENIT *journal de stage*). "État d'avancement" meetings | ISGIS, [17], Mahjoub [12] |
| Mid-term | Not documented publicly as a "visite mi-parcours". ESPRIT lists "évaluations périodiques" | — | ESPRIT |
| Duration | ESPRIT: minimum 6 months / 26–28 weeks, 30 ECTS, in S10. Engineering in general: 4–6 months. EY: 3–6 months | — | ESPRIT, Mahjoub, Tanitjobs |
| Deposit before the defence | ≥ 1 week before (ISET Siliana) | Report **signed by both supervisors with the company stamp**. **Anti-plagiarism report < 18%** (ESPRIT). Attestation de stage. Company evaluation in a sealed envelope. 3 printed copies and a CD (ISET). Supervisor authorisation to defend (ISGIS art. 16; ISET Médenine) | ESPRIT, [17], [14] |
| Rapporteur review | Before the defence | The rapporteur may file a *rapport motivé de non-validation* ≥ 48 h before; the president and director then decide (ISGIS art. 20) | ISGIS |
| Soutenance | Engineering: often **September**. ENIT GM 2025-26 was 1–3 Sept 2026, with **75-min slots** (08:30 / 09:45 / 11:00) and a jury of president, rapporteur, examinateur, ENIT supervisor and company supervisor | PV de soutenance; supervisor identity is checked by the president (SUP'COM) | ENIT planning [R] https://kedux.enit.tn/media/document/document_gB67uAqWPgLwTBikzbNvzoq5euzR72T7GJjXjuEqfPgs06Pyeh.pdf/180 , SUP'COM |
| Corrected version | **≤ 15 calendar days** after the defence (ISGIS art. 21) | Validated by the supervisor, then approved by the jury president, who writes *"L'étudiant (ou le binôme) a réalisé l'ensemble des corrections demandées par le jury."* | ISGIS |
| Final deposit | After corrections | Mandatory **digital version** for archiving (ISGIS art. 23). ISET Médenine: paper copy and CD (DOC, PDF, PPT, CAD). Confidential projects get restricted access | ISGIS, [14] |
| Results | ≤ 1 week after the defences (ISET Siliana) | — | [17] |

Defence duration by source:
- ISET Siliana: 15–20 min talk.
- ISET Médenine (Naili): 20 min talk + ~15 min Q&A.
- ISET Mahdia guide [S]: ≤ 20 min.
- Sahbi: 15 min (solo or pair), 20 min (trio).
- SUP'COM: 30–60 min total including Q&A.
- ENIT GM 2026: 75-min slot.
- Licence (education) guide [S]: 10–15 min talk + 5–10 min Q&A.
- ISEAHM (licence, pair): 10 min talk, ≤ 45 min total.
- Researa example: 15 min talk.

Slide counts:
- 15–20 (Naili, Sahbi).
- 10 (4geniecivil).
- 14 (Najim).
- Real Tunisian decks range from 8 to 38.

---

## E. Master list of rules and advice (deduplicated, with source counts)

The count is the number of distinct sources in this file (community and teacher layer) that state the rule.

**Report writing**
1. Follow the school template and cover page first; generic advice comes second. (4: Tanitjobs, Researa-LaTeX, Naili, ISGIS charte)
2. Write progressively from the start of the internship, not at the end. (4: Tanitjobs, Researa ×2, ISET Siliana [S])
3. Order: cover, (dedication), thanks, abstract with keywords, TOC, list of figures, list of tables, general introduction, chapters, general conclusion, bibliography/netography, annexes. Trilingual abstracts (AR/FR/EN) at ISETs. (4: Naili, Researa, ISGIS charte, Tanitjobs)
4. Every chapter has a mini introduction and a mini conclusion. (1: Naili; recurring in the official guides)
5. The introduction states the problem, objectives and method and announces the chapters. It **does not give the results** (ISGIS [S]). (2)
6. The conclusion recalls the objectives, summarises, then gives limits and perspectives. (3: Naili, Researa, Najim)
7. Generate the TOC and lists automatically; never type them by hand. (3: Naili, Scribd guide [S], Researa-mistakes)
8. Figure captions go below, table captions above, numbered per chapter, never split from their content; captions must be self-explanatory. (2: Naili, Researa-mistakes)
9. Use editable math, never formula images. (2: Researa ×2)
10. Use a consistent bibliography from week one with a reference manager. Netography entries carry the last visit date. (3: Researa ×2, Naili)
11. Use "nous", not "je"; avoid "on". Short, precise sentences. Careful spelling and grammar. (3: Naili, ISETN [S], ISGIS [S])
12. No copy-paste. Cite or quote everything. Plagiarism is defined by **décret n°2008-2422 du 23 juin 2008** and checked with Turnitin/GPTZero. (5: Naili, Tanitjobs, ISGIS, IHEC, ESPRIT)
13. **Declare any AI use.** At IHEC, generating text or a literature synthesis with AI is fraud. AI is tolerated for planning, visuals and slides (with mention), grammar, translation and summarising, and the student must cite it (Harvard: "(ChatGPT, 2025)"; bibliography entry "OpenAI. (2025). ChatGPT 4.5 (version du 13 mars) [grand modèle de langage]. URL"). ISGIS allows AI only as an assistance tool for writing, translation and research. (3: IHEC, ISGIS, Tanitjobs)
14. Confidential company data goes in an annex or gets anonymised. (2: Tanitjobs, ISGIS art. 24)
15. Use consistent screenshots (same zoom) and legible figures. (2: Scribd [S], Naili)
16. Expand acronyms at first use. (1: ENIT template)
17. Do not overload the report with literature-review material. (1: ISEAHM)
18. The report is read by the company supervisor too, so keep it professional and accurate about the company. (1: Tanitjobs)
19. Page budget (see contradictions below):
    - ≥ 30 pages (ISET Médenine)
    - 35–45 pages (ISEAHM)
    - ≤ 60 pages (ISGIS, FSG Gafsa)
    - about 60 pages (Mahjoub)
    - ≤ 70 pages (ENIT ICT)

**Soutenance**

20. The slides are derived from the report, with the same titles, terms and numbers. (2: Researa ×2)
21. One idea per slide; KISS, 6×6; bullets, not paragraphs; figures over text. (6: Researa, Tanitjobs, Sahbi, Naili, ISETN [S], ISET Siliana [S])
22. 15–20 slides for about 15–20 minutes, roughly one slide per minute. (3: Naili, Sahbi, Najim 14)
23. Plan: title, plan, context and host company, problem, objectives, method and design, implementation and tests, results, conclusion and perspectives, thanks. (6: Researa, Naili, Sahbi, Najim, 4geniecivil, ISET Tozeur deck)
24. Put the problem up front: the jury should understand it within about 2 minutes, and the introduction takes at most 1–2 slides. (2: Researa, Sahbi)
25. Spend most of the time on your own work and results. Results take 6/15 or 8/20 minutes (Najim) or 4/15 (Researa). (3)
26. Typography: titles 32–44 pt, body 22–28 pt (Sahbi) or > 20 pt (Naili). 2–3 colours, high contrast, no red/green, no all-caps. Slides numbered. (3: Sahbi, Naili, ISET Siliana [S])
27. Few animations and no transitions. **No source code** on slides. (1: Sahbi)
28. Rehearse with a timer: ≥ 3 times (Tanitjobs), ≥ 5 times (Sahbi), and record yourself (Researa). (3)
29. Do not read the slides. Keep eye contact, never turn your back, speak slowly and loudly. (3: Naili, ISETN [S], Sahbi)
30. Run a demo, but keep a **backup video**. Test the file on the room's machine. (2: Tanitjobs, Researa)
31. Keep backup slides with answers after "Merci". (1: Sahbi)
32. Questions: listen, take notes, rephrase, answer briefly, never interrupt, admit what you do not know. (5: Researa, Tanitjobs, Najim, ISEAHM, ISETN [S])
33. Stress your **personal contribution**. (2: ISET Mahdia [S], Najim)
34. No cosmetic changes in the last 24 hours; sleep. (1: Researa)
35. Afterwards: note the jury's remarks, make the corrections within the deadline, get the attestation, then archive the digital version. (3: Naili, ISGIS, Tanitjobs)

**Process**

36. Do not start before the convention is fully signed. (2: Tanitjobs, SUP'COM charter)
37. Keep a journal or fiche de suivi signed at each meeting. (4: Tanitjobs, ISGIS, ISET Siliana, ENIT journal)
38. Escalate supervisor problems early. (1: Tanitjobs)

---

## F. Contradictions and divergences (vs the official guides and between sources)

1. **Jury composition.**
   - **SUP'COM:** *"Les encadrants académiques et industriels ne peuvent en aucun cas faire partie du jury"*. They may attend and discuss, but not deliberate.
   - **ISGIS:** the supervisor is a *mandatory* jury member, and *"L'absence de l'encadrant entraîne systématiquement le report de la soutenance"*.
   - **ESPRIT:** the jury includes *"le ou les encadrants (académiques et professionnels)"* plus an invited member.
   - **ESIP and ENIT GM:** both supervisors are listed alongside president, rapporteur and examinateur.
   - The skill must not hard-code jury roles on the cover or in the thanks. Make them per-school variables (Président, Rapporteur, Examinateur, Encadrant académique, Encadrant professionnel).
2. **Page limits differ by a factor of 2+.**
   - ≥ 30 pages (ISET Médenine teacher guide)
   - 35–45 pages, with "> 45 refusé" (ISEAHM)
   - ≤ 60 pages (ISGIS, FSG Gafsa)
   - ~60 pages (Mahjoub, ENISo)
   - ≤ 70 pages (ENIT ICT template)
3. **First person.** Teacher guides require "nous" and forbid "je" and "on" (Naili, consistent with most official guides). Researa recommends "I implemented, I tested" for the *oral*. The skill should use "nous" in the written report; first person singular is acceptable only when speaking.
4. **Talk length and slide count.**
   - Talk length: 15 min (Sahbi, pairs), 15–20 min (ISET Siliana), 20 min (Naili, Mahdia), 10 min (a licence guide [S]).
   - Total slot: 30–60 min (SUP'COM), 75 min (ENIT).
   - Slides: community decks contain 8–38 slides, while the guides say 15–20.
5. **AI use.**
   - IHEC forbids AI-generated text and literature syntheses, and requires a mention and citation for tolerated uses.
   - ISGIS allows AI "uniquement comme outil d'assistance à la rédaction, à la traduction ou à la recherche documentaire". Its declaration clause is cut off in the published PDF ("doit être.").
   - Tanitjobs: undeclared generated text "peut annuler ton travail".
   - PFEPro sells AI suggestions and text generation with no mention of declaration duties.
   - An AI-writing skill must emit an AI-use statement and never ghost-write the état de l'art.
6. **Plagiarism threshold.** ESPRIT requires an anti-plagiarism report under 18%. Other schools give no number (ISGIS: "logiciel de détection de similitudes"; IHEC: Turnitin plus human review).
7. **Grade ceiling.** ISGIS caps the PFE at **17/20** unless there is a patent, a full industrial deployment or an accepted paper. No other source does this, so it is a school-specific rule worth flagging in the skill's advice.
8. **Report weight.** Community advice (Tanitjobs, Researa) treats the report as central. The grids give the defence ≥ 40% (ESIP 0.4; ISGIS 7/17), and the rapporteur's report grade is only 25–30%. Welcome to the Jungle (French, generic) says the soutenance can exceed 50%.
9. **Report outline.** Tanitjobs' generic outline (summary, intro, host organisation, existing solutions, method, results, conclusion…) omits the ISET trilingual abstracts and the per-chapter intro and conclusion that the teacher guides require.
10. **Researa claims** that its order (context, objectives, methodology, implementation, results, limitations, conclusion) "fits most PFEs in Tunisia". The ISET decks and guides instead put **host company and context** before the problem, and **conception before réalisation** (the classic Tunisian IT plan: état de l'art, analyse/spécification, conception, réalisation).
11. **PFEPro** claims school-conformant templates (ENIT, ENSI, SUP'COM, EPT, INSAT…) but publishes no specifications. Treat it as an unverified marketing claim.

---

## G. Sources

- [Researa: Ace your PFE presentation](https://researa.tn/blog/ace-pfe-presentation-jury)
- [Researa: PFE report LaTeX guide](https://researa.tn/blog/pfe-report-latex-guide-tunisia)
- [Researa: LaTeX mistakes in PFE reports](https://researa.tn/blog/latex-mistakes-in-pfe-reports)
- [Researa: PFE workflow](https://researa.tn/blog/pfe-presentation-and-report-workflow)
- [PFEPro beta](https://beta.pfepro.com)
- [Tanitjobs guide PFE 2026](https://www.tanitjobs.com/blog/1027/guide-stage-pfe-civp-emploi-junior-tunisie-2026/)
- [Tanitjobs stage Tunisie](https://www.tanitjobs.com/emploi/stage-tunisie/)
- [The Tunisian Engineers PFE 2026](https://www.thetunisianengineers.com/pfe/2026)
- [pfebooks EY 2026-2027](https://pfebooks.com/catalogue/2026/pfe-book-ey-2026-2027/)
- [pfebooks catalogue](https://pfebooks.com/catalogue/)
- [Webmanagercenter Orange Challenge PFE 2026](https://www.webmanagercenter.com/2026/07/07/569789/orange-tunisie-poursuit-son-engagement-aupres-de-la-generation-z-avec-la-3eme-edition-du-challenge-pfe-2026/)
- [Tunisie Numérique Orange Challenge PFE 2026](https://www.tunisienumerique.com/orange-tunisie-poursuit-son-engagement-aupres-de-la-generation-z-avec-la-3eme-edition-du-challenge-pfe-2026/)
- [Najim Academy soutenance PFE](https://najimacademy.com/fr/soutenance-pfe/)
- [4geniecivil soutenance PFE](https://www.4geniecivil.com/2025/03/soutenance-pfe-genie-civil-exemple.html)
- [Tuniscope 2018](https://www.tuniscope.com/article/4316/etude/vie/la-soutenance-vecue-comme-un-calvaire-100817)
- [Leaders.com.tn Mahjoub 2017](https://www.leaders.com.tn/article/21446-rehabiliter-l-encadrement-des-projets-de-fin-d-etudes-en-formation-d-ingenieurs)
- [Naili, Guide PFE ISET Médenine (SlideShare)](https://www.slideshare.net/slideshow/guidepfepdf/266194779)
- [Sahbi, Comment réussir sa soutenance PFE](https://pt.slideshare.net/slideshow/comment-russir-sa-soutenance-pfe/22531698)
- [ISET Tozeur DevOps deck](https://es.slideshare.net/slideshow/devops-devops-devops-cloud-cloudet-cloud-pptx/280852269)
- [ISET Siliana Stages](https://isetsl.rnu.tn/fr/article/656/stages)
- [ISET Nabeul Préparer une soutenance (404)](https://isetn.rnu.tn/useruploads/files/Pr%C3%A9parer%20une%20soutenance.pdf)
- [ISGIS Charte PFE + fiche d'évaluation](https://isgis.rnu.tn/userfiles/files/charte%20pfe%20isgis.pdf)
- [ESIP fiche d'évaluation jury](https://www.esip.tn/accreditation/APPENDIXES/APPENDIX_011/evaluation_form_end_study-French.pdf)
- [SUP'COM Charte du jury](https://www.supcom.tn/storage/app/public/documents/June2025/LYMPsN3yvZDV2g6bv2M1.pdf)
- [SUP'COM Charte des PFE](https://www.supcom.tn/storage/app/public/documents/June2025/J2WpbDFQtqfLDFqqsB9W.pdf)
- [ESPRIT Règlement de la scolarité 24-25](https://www.esprit.tn/wp-content/uploads/2025/02/Reglement-de-la-scolarite_cours-du-jour-24-25.pdf)
- [ENIT GM soutenances 2025-2026 planning](https://kedux.enit.tn/media/document/document_gB67uAqWPgLwTBikzbNvzoq5euzR72T7GJjXjuEqfPgs06Pyeh.pdf/180)
- [IHEC Carthage charte intégrité et IA](https://ihec.rnu.tn/userfiles/files/Charte%20sur%20l%E2%80%99inte%CC%81grite%CC%81%20acade%CC%81mique%20et%20l%E2%80%99usage%20raisonne%CC%81%20de%20l%E2%80%99Intelligence%20Artificielle%20de%20l%E2%80%99%20IHEC%20CARTHAGE%20(1)%20(2).pdf)
- [ISEAHM Guide PFE 2025-2026](https://iseahm.rnu.tn/userfiles/files/GIDE%20PFE%20ISEAHM%202025-2026.pdf)
- [ESSECT Guide PFE 2024 (timed out)](https://essect.rnu.tn/useruploads/files/Guide%20PFE_Consolid%C3%A9_2024.pdf)
- [Inetum PFE book 2025 (404)](https://www.inetum.com/upload/public/media/document/2024-11/inetum-tunisia-pfebook-2025.pdf)
- [Business News AI cheating 2026](https://businessnews.com.tn/2026/01/16/triche-a-lia-a-la-fac-des-sciences-ce-que-cette-affaire-revele-vraiment/1383175/)
- [AllAfrica/La Presse AI op-ed](https://fr.allafrica.com/stories/202611190616.html)
- YouTube: [BOUDRIBILA LaTeX PFE](https://www.youtube.com/watch?v=Z0c3Km0rujc), [USMSTutorials Overleaf PFE](https://www.youtube.com/watch?v=AEYqwr0xkF8), [JaneDeveloppeuse Tuto 15](https://www.youtube.com/watch?v=v5B4qJpn6YI), [Lets Learn with Fadoua soutenance](https://www.youtube.com/watch?v=f75e_3PQrpc), [Biowlogy PFE PowerPoint](https://www.youtube.com/watch?v=7USXFmUe1vk)
