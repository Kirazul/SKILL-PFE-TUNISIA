# 01 — Official PFE report rules of Tunisian higher-education institutions

Research date: 2026-12-19. Goal: rules a LaTeX PFE-report skill must encode.

## How to read this file

Every rule has a source tag:

- **[P]** = **primary, verified**: I downloaded or fetched the institution's own document (its own site, or a file that is the institution's/department's own template) and read the text myself.
- **[P-tpl]** = verified from a **template** published by a faculty member, department or recent graduate. The file is real, but it is not a published "rule".
- **[S]** = **second-hand**: a search-engine snippet, a Scribd/Studocu/PDFCoffee copy I could not open in full, or a student report. Treat it as a hint and do not hard-code it.

Already known before this pass (not repeated unless I add something): ISET Kairouan 2 cm + 0.5 reliure; ISGIS Sfax 2.5/2 cm; ISEAHM 35–45 pages; ISET Nabeul ≤30 pages with the page number bottom-right; ESPRIT Times 12 pt, 2.5 cm.

### Key structural finding: guides are copied from each other

Several "official" guides are the same text with different numbers.

- **Family A, the "Guide de rédaction du rapport de PFE" text:** ISGIS Sfax, ISET Nabeul and ESIP Gafsa. ESIP's copy even still says "La bibliothèque de l'ISGI…". The three share the same order table, captions, equations and citation rules. Only these change: page limit (60 / 30 / 70), margins (2.5-2 / 2 / 2), and where the page number sits.
- **Family B, the "Guide de rédaction de mémoire" (MS-Word) text:** ESSTS Sfax (2017) and EPI Sousse (2025, a machine-translated copy). Both have a 40-character running header, the "NOTE. —" convention, and 10 pt footnotes with 11 pt leading.

So the skill can implement **one base profile** plus small per-school overrides.

---

## 1. Engineering schools (public)

### ENIT — École Nationale d'Ingénieurs de Tunis (Univ. Tunis El Manar)
- **Guide de l'élève ingénieur 2024-2025** (ID.121 V02, 26/08/2024) [P]: https://enit.rnu.tn/wp-content/uploads/2024/Guide%20-Eleve-Ing-ENIT-2024-2025_v03.pdf
  - A student may defend the PFE only after passing the 3rd-year exams **and depositing the mémoire on time**. The PFE is supervised by at least one teacher and defended before a jury. [P]
  - **Plagiarism:** "Tous les rapports (PFA, PFE, stage, ...) sont systématiquement analysés avec des outils de lutte contre le plagiat (**Compilatio ou PlagPrevent**)". No threshold is published in this guide. [P]
  - The guide has **no formatting rules** (font, margins and so on).
- **ENIT TIC Report Template** on Overleaf, maintained by the ICT department (authors Moez Ben Haj Hmida and Meriem Kassar; file header dated 2025-04-04; CC BY 4.0) [P-tpl]: https://www.overleaf.com/latex/templates/enit-tic-report-template/zttxvtcrmytf
  - `report` class, `a4paper,12pt`, lmodern/T1, English babel. Page number **centred in the footer**. Bibliography style **IEEEtran**.
  - Front-matter order: cover (PFA or PFE variant) → **signatures page (PFE only)** → Dedication (PFE only) → Acknowledgment → Abstract → blank → ToC → LoF → LoT → Acronyms → Introduction → Ch. 1–4 → Conclusion → Bibliography.
  - The cover fields are in `pagePFE.tex`, which was not visible to me.
- **Not found:** an official ENIT writing guide or margin rule. The PFA-Designer project also reports "INSAT/ENIT margin rules not found publicly" [S]: https://github.com/sinfoo/PFA-Designer

### ENSI — École Nationale des Sciences de l'Informatique (Univ. Manouba)
- No official guide found online (ensi-uma.tn has none indexed).
- A sample 2020 PFE report circulates on PDFCoffee [S]: https://pdfcoffee.com/modelerapportensi-pdf-free.html
  - The cover carries a **report code "2020/II3/29"** (year / option+level / number), which is the equivalent of an N° d'ordre, and the session "juin 2020".
  - It also carries: Université de la Manouba; ENSI; "Rapport de stage/PFE présenté en vue de l'obtention du diplôme d'ingénieur en informatique"; author; subject; host organisation; company supervisor and academic supervisor; company address and phone.
  - It has **signature + stamp blocks for both supervisors**.
  - Preliminary pages in **roman** numerals: appraisal/signature page → dédicaces (ii) → remerciements (iii) → ToC → LoF → LoT → acronyms. Arabic numbering starts at the general introduction.
  - Figures and tables are numbered by chapter (Figure 3.2). Web sources are listed as a "Netographie" with `[URL n]` labels.

### INSAT — Institut National des Sciences Appliquées et de Technologie (Univ. Carthage)
- **Template repo ahmedsilinii/INSAT-PFE-Report-Template** (2026 graduate, Software Engineering) [P-tpl]: https://github.com/ahmedsilinii/INSAT-PFE-Report-Template
  - **Cover, English, 2025/2026** (`PageDeGarde_English.pdf`), in this order:
    1. REPUBLIC OF TUNISIA
    2. Ministry of Higher Education and Scientific Research
    3. University of Carthage
    4. National Institute of Applied Sciences and Technology
    5. **Graduation Project**
    6. "To obtain the **National Engineering Diploma** In Applied Sciences and Technology"
    7. Specialty
    8. Title
    9. Presented by
    10. Hosted By (company logo)
    11. "Defended on the … in front of a jury composed of:" with President of the jury, Reviewer, Supervisor at the Company, Supervisor at INSAT
    12. University year 2025 / 2026
  - **Page 2 of the cover file is a mandatory inner "validation" page:** the same header block, then "Supervisor at the Company / Supervisor at INSAT", each with a **Date** and a signature space. The skill notes say the file "must stay a 2-page document (cover + inner declaration page)".
  - **Back cover** (`LastPage.pdf`, one page): header block → **Arabic title + ملخص + Arabic keywords** → French title + **Résumé + Mots clés** → English title + **Abstract + Keywords** → "**Corporate Information**: Company, Address…".
  - `main.tex`: `report` class, 12pt, A4, `geometry margin=2.5cm`, `\onehalfspacing`. Chapter heading reads "Chapter N" with the title underneath. Bibliography is **biblatex style=ieee**. Roman numbering for front matter and arabic from the General Introduction.
  - Front-matter order: cover (gobbled page number) → validation page → Acknowledgements → (Dedication) → Abstract/Résumé → ToC → LoF → LoT → Acronyms → General Introduction → Ch. 1–5 → General Conclusion → References → Appendices → LastPage.
- **"INSAT Report Notes"** (the classic Lilia Sfaxi / Souheib Yousfi template, Département Math-Info, 2015), shipped in the same repo [P-tpl]:
  - The inside Résumé/Abstract must be **longer and more detailed** than the one on the back cover.
  - 3 heading levels are enough. Each chapter has an un-numbered Introduction and Conclusion that do **not** appear in the ToC.
  - Use "nous", never "je" or "on". At most 2 colours, no fancy font. Never a 1.1 without a 1.2.
  - Mandatory UML diagrams are use-case, class and sequence. Show 2–3 sequence diagrams, "and no, authentication is not one of them".
  - Bibliography: more books and articles than websites; alphabetical or thematic order; key either [1] or [Kuntz, 1987]; web entries need title, link and consultation date. Not citing = plagiarism.
- No public margin or font rule from INSAT itself.

### SUP'COM — École Supérieure des Communications de Tunis (Univ. Carthage)
- **Formations > Ingénieurs page** [P]: https://www.supcom.tn/formations/Ing%C3%A9nieurs
  - The report must follow "**le format standard exigé par SUP'COM**". The format itself is not published.
  - Subjects are validated by a commission (Directeur des études + department heads). The student reports progress to the supervisor at least once a week.
  - **Deposit:** "**cinq copies papier du rapport**, une copie électronique en format «pdf» et une copie électronique en format «word» du résumé" (the résumé follows the class "document de présentation" model). Two sessions (June / September); the PFE needs ≥ 10/20.
- **Procédure de lutte contre le plagiat ID.103 v01** [P]: https://supcom.tn/storage/app/public/pages/D%C3%A9marche%20qualit%C3%A9/proc%C3%A9dure%20de%20lutte%20contre%20le%20plagiat.pdf
  - Applies to master's reports, P2M, tutored projects and the engineering PFE.
  - Tools: **COMPILATIO and TURNITIN**. "**Le taux de similitude maximal autorisé 10 %**".
  - "chaque rapport déposé doit inclure un rapport de similitudes favorable"; the final authorisation depends on it.
  - Legal basis: **décret n° 2008-2422 du 23 juin 2008** + ISO 21001 §8.5.4.
- A "SupCom PFE charter" is cited by PFA-Designer but is not public [S].

### ENIM — École Nationale d'Ingénieurs de Monastir
- Cover model 2012/2013 (Scribd/PDFCoffee) [S]: https://pdfcoffee.com/page-de-garde-pfe-enim-pdf-free.html
  - Order: Ministère de l'Enseignement Supérieur et de la Recherche Scientifique → Université de Monastir → ENIM → Année Universitaire → "**MEMOIRE DE PROJET DE FIN D'ETUDES**" → "présenté en vue de l'obtention du **DIPLÔME NATIONAL D'INGENIEUR**" → Spécialité : Génie … → "Par Prénom NOM" (with **date and place of birth**) → Titre du sujet → "Soutenu le … devant le jury : Président, Membre, Encadrant, **Invité**".

### ENIS — École Nationale d'Ingénieurs de Sfax
- "Procédure de Stage PFE" (services.enis.rnu.tn; copy on dokumen.tips returns 403) [S]: https://dokumen.tips/documents/procedure-de-stage-pfe-une-copie-finale-de-son-memoire-de-pfe-qui-doit-etre.html
  - Mémoires must follow the **guide de rédaction du mémoire de PFE (DSE-03-09)** and the **page de garde (DSE-03-10)**, and a cover model **DE-PFE-05-005** is held by the department secretary.
  - After the defence, a **final copy signed by the Président de Jury** is mandatory.
  - The guides themselves are not public.

### ENISo — École Nationale d'Ingénieurs de Sousse
- The "Stages & PFE" page lists a "**Modèle du rapport PFE exigé par l'ENISo 2025**" and a "**Page de garde exigée par l'ENISo**" [S]: http://www.eniso.rnu.tn/fr/content_detail.php?cid=47
  - The site was unreachable (TLS host mismatch / timeouts), so the content is **not verified**.

### ENET'Com — École Nationale d'Électronique et des Télécommunications de Sfax
- Overleaf "EnetCom Template" (FR, by Nizar Tenzekhti, CC BY 4.0, ~2019) [P-tpl]: https://www.overleaf.com/latex/templates/enetcom-template/kmgfwggdmvgy
  - Custom class `enetcom-pfe-report`, `12pt, oneside, a4paper`. Body in **`\doublespacing`**. Roman front matter, arabic body. `\dominitoc` (a mini-ToC per chapter).
  - Files `00-PageDeGarde` and **`10-DosDuRapport`** (a back cover exists; its content was not visible).
  - English version, updated 2023-07-13: https://www.overleaf.com/latex/templates/enetcom-report-template-en/bxdbxhvcwxsk

### ENSIT, ENIG, ENIB, ENIGA, ENICarthage, EPT (Polytechnique de Tunisie)
- **Nothing official found online.** ENSIT appears only as an industrial report in PFA-Designer's evidence base [S].
- Nearby Gabès institutes publish cover models instead: ISSAT Gabès "Page de garde mémoire PFE" (https://issatgb.rnu.tn/fra/articles/1229/page-de-garde-memoire-pfe---em--) and ISIMG (below).

---

## 2. Private engineering schools

### ESPRIT
- An old Word model (2012) circulates on SlideShare [S]: https://www.slideshare.net/slideshow/modele-rapport-pfe-esprit-12248689/12248689
  - Cover: REPUBLIQUE TUNISIENNE → "Mémoire de projet de fin d'études" → "Cycle d'Ingénieur National" → "En génie …" → title → "Préparé par" → "Encadré par" → internship note → entreprise d'accueil → "juin …".
  - Résumé + mots-clés, then an Abstract that must **not be a word-for-word translation**.
  - Chapters of **20–25 pages**, roughly balanced. **Annexes ≤ 1/3** of the document. Glossary in alphabetical order. Numbered bibliography/netography.
- zied-snoussi/pfe-esprit-template, which claims to follow the "note pédagogique ESPRIT" [P-tpl]: https://github.com/zied-snoussi/pfe-esprit-template (`.claude/rules/latex.md`, `redaction.md`)
  - Times 12, margins 2.5 cm, **line spacing 1.15** (not 1.5), first-line indent 0.5 cm, "Fig."/"Tab." labels, **page number as x/N**.
  - Official pages: cover on a background image → **`validation-depot` page right after the cover** → single-page résumé + abstract → … → **quatrième de couverture** as the last page.
  - Table captions above. Code only in annexes. Body ≈ 40 pages without annexes. Résumé = abstract ≈ 10 lines.
  - Plan: context → state of the art → needs → design → realisation → tests/deployment.

### EPI Sousse (Groupe PEV, ASIIN-accredited) — "Final Project Report Preparation Guide", 2025 [P]
- https://www.episup.com/sites/default/files/2025-02/Guide%20PFE.pdf (the French is machine-translated; values below are read carefully)
  - Cover from the model on episup.com/fr/stages.
  - Front matter: Dédicaces → Remerciements → Abstract (**150–250 words**) → **5–7 keywords** → ToC → lists. Pagination starts at the General Introduction, and **each chapter starts with a title page**.
  - Introduction ≤ 2 pages and conclusion ≤ 2 pages. Four chapters: Context → Market study and state of the art → Theoretical/analytical framework → Implementation.
  - **Times New Roman 12, line spacing 1.5**, no automatic hyphenation, emphasis in italic/bold and never underline. **Margins 2.5 cm all sides, header/footer 1.0 cm.** Running header = chapter title (≤ 40 characters), Times 10. Page number in the footer.
  - Headings left-aligned with decimal numbering. Footnotes 10 pt. Captions TNR 12 centred: tables caption **above**, figures caption **below**, numbered consecutively. Equations numbered (n) on the right.
  - Bibliography alphabetical by surname; a separate "netographic" list with full URL and consultation date.

### ESIP — École Supérieure d'Ingénieurs Privée de Gafsa — "Guide de rédaction du rapport (PFE)" [P]
- https://www.esip.tn/intership/Guide%20redaction%20de%20PFE%20ESIP.pdf
- A Family-A copy. Body **≤ 70 pages**. Margins **2 cm all sides + 0.5 cm reliure**. Times 12, line spacing 1.5. Page number **bottom-right**. Cover must follow the model at https://www.esip.tn/intership/

### Polytechnique Sousse, TEK-UP, Polytech Intl, Honoris
- **Nothing public found.**
- MIT Polytech / MIT Monplaisir publish an anti-plagiarism policy (< 25 %, "Plagiarism Checker") [S]: https://mit-polytech.tn/lutte-contre-le-plagiat/

---

## 3. Instituts supérieurs (informatique, technologie)

### ISI — Institut Supérieur d'Informatique (Ariana, Univ. Tunis El Manar)
- Community LaTeX cover package (2012; layout "adapted by M. Sabri Bahrini") [P-tpl]: https://github.com/TuniLame/Page-de-garde-PFE-ISI-Sty-Paquage
  - Order: RÉPUBLIQUE TUNISIENNE / MINISTÈRE DE L'ENSEIGNEMENT SUPÉRIEUR [ET] DE LA RECHERCHE SCIENTIFIQUE / UNIVERSITÉ DE TUNIS EL MANAR (blue, bold) → ISI logo → INSTITUT SUPÉRIEUR D'INFORMATIQUE → "**RAPPORT DE STAGE DE FIN D'ÉTUDES**" → "Présenté en vue de l'obtention du Diplôme : Licence Appliquée, Option : …" → "Par …" → subject → "Organisme d'accueil" + logo → "Encadrant à l'entreprise / Encadrant à l'ISI" → footer "Année Universitaire …".
  - Cover-page geometry: top 13 mm, bottom 25 mm, left 2.5 cm, right 2 cm.

### FST — Faculté des Sciences de Tunis, Département des Sciences de l'Informatique
- "Template Rapport PFE FST" 2015-2016 (PDFCoffee copy) [S]: https://pdfcoffee.com/template-rapport-pfe-fst-pdf-free.html
  - Cover: REPUBLIQUE TUNISIENNE / MINISTERE DE L'ENSEIGNEMENT SUPERIEUR ET DE LA RECHERCHE SCIENTIFIQUE / UNIVERSITE TUNIS EL MANAR / FACULTE DES SCIENCES DE TUNIS / DEPARTEMENT DES SCIENCES DE L'INFORMATIQUE / "RAPPORT De Projet de Fin d'Etudes" / SUJET / title / Présenté par / Encadré par / Organisme d'accueil / Année Universitaire. A note says "**IF5 : Rapport en LaTeX** obligatoire / LFI3 : facultatif".
  - Front matter: **Fiche de synthèse** (formation, year, session, author, title, host, country, supervisor contacts, 4–5 keywords max) → **Charte de non-plagiat (signed)** → Remerciements → **Synthèse en français (≥ 4 pages) if the report is in English** → ToC → LoT → LoF → List of annexes.
  - 4–6 chapters (usually 5): bibliography/state of the art → general and detailed design → results/validation. Each chapter ends with a conclusion + transition.
  - Bibliography in a consistent format, alphabetical by author.
  - **Last pages: Résumé + Mots-clés, Abstract + Keywords, and ملخص + Arabic keywords (the Arabic one is the very last page).**
- FST master's deposit (official FST page) [S]: one copy of the mémoire + evaluation report signed by the supervisor + authorisation form. https://fst.rnu.tn/fr/service-des-masteres

### ISIMG — Institut Supérieur d'Informatique et de Multimédia de Gabès
- Official cover models for licence PFE (2012-2013, internal and external versions) [S]: http://www.isimg.rnu.tn/fra/articles/105/pages-des-gardes-pour-les-rapports-pfe-en-licences
- PFE procedure [S]: http://www.isimg.rnu.tn/fra/articles/155/procedure-pour-les-pfe
  - Deposit requires the internal supervisor's authorisation, **1 paper copy + 1 CD**, and **no jury names on the deposited copy**.

### ISET network (Direction Générale des Études Technologiques)
- **ISET Nabeul — "Guide de Rédaction du Rapport de Fin d'études"** (official community portal) [P]: https://www.isetncommunity.clouds.tn/web/content/slide.slide/78/binary_content?download=true
  - **Element order and status:** Page de garde (obligatoire) → Dédicaces (facultatif) → Remerciements (obligatoire) → Liste des acronymes (selon besoin) → Résumé (obligatoire) → Sommaire (obligatoire) → LoF / LoT (selon besoin) → **Introduction (pagination starts)** → Conclusion générale → **Références (pagination ends)** → Annexes.
  - Résumé ≈ **150 words (½ page)** containing objective, problem/method, main results, conclusions/recommendations. Keywords and an English ABSTRACT are "conseillés".
  - Body **≤ 30 pages**, 2–3 balanced chapters.
  - A4, recto only. **Margins 2 cm all sides + 0.5 cm reliure.** Justified, line spacing **1.5**, **Times 12**, 6 pt before/after paragraphs.
  - Headings: chapter/section **Times 16 bold (1.)**; sub-section **14 bold (1.1)**; sub-sub-section **12 bold (1.1.1)**; lower levels 12 italic/underlined a). Never a heading at the bottom of a page.
  - All pages numbered except the cover. Preliminaries may be i, ii, iii. Arabic numbering elsewhere, **bottom-right**. Sections are numbered from the introduction.
  - **Table caption above** with the number on the left. **Figure caption below.** Call tables and figures by number ("tableau 1.3"), never "ci-dessus".
  - Equations (n) on the last line, right margin, with a legend of the symbols. Quotes ≤ 3 lines inline in « », longer ones as an indented block.
  - References numbered **[1], [2] in order of appearance**. Annexes lettered A, B, C with local pagination.
- **ISET Zaghouan, Dépt SEG — "Guide de PFE" GD02-02 rév. 00, 20/04/2015** (official guide site) [P]: https://guideisetzg.tn/documents/stages/pfe/Guide-de-PFE%20SEG.pdf
  - Structure: Page de garde → **blank page → repeated title page** → Dédicaces → Remerciements → (Avant-propos, Errata) → Sommaire, or ToC if ≤ 3 pages → LoF → LoT → Introduction → Développement → Conclusion → Bibliographie → Acronymes → Annexes → (ToC at the end if long) → blank page → **back cover with the résumé in Arabic, French and English + keywords in the three languages**.
  - Cardboard, ideally plastified, cover following the department model.
  - **Times New Roman 12; margins 2 cm all sides; line spacing 1.5**. Page numbers at the **bottom, starting at the introduction**.
  - **Chapter numbering in arabic decimals (Chapitre 2 / 2.1); avoid "Chapitre II / II.1"**, never mix roman and alphabetic numbering.
  - **Running header = chapter title.** Each chapter has an intro and a conclusion. Use "nous", never "on". Avoid colour printing.
  - Bibliography **AFNOR Z 44-005** style, alphabetical by author, then chronological (1995a, 1995b).
- **ISET Béja "Guide de Rédaction du Rapport de PFE – GE 08 V1"**: 30–50 pages, cover model included [S]: https://www.studocu.com/row/document/institut-superieur-des-etudes-technologiques-de-beja/rapport-de-stage/guide-de-redaction-du-rapport-de-pfe-ge-08-version-1/126324719
- **ISET Jendouba** (snippet): margins 2.5 cm all sides, justified, first-line indent 0.8 cm, 1.5, 6 pt before/after, TNR 12 [S].
- **ISET Kairouan** (Scribd "Charte PFE ISET Kairouan"): TNR for the whole document, 12 pt justified 1.5; each chapter starts on a new page; **50–80 pages**; title ≤ 10 words [S]: https://www.scribd.com/document/723185500/Charte-PFE-ISET-KAIROUAN
- **ISET Djerba** (2012 notice): deposit in **5 copies** [S]: http://www.isetjb.rnu.tn/fr/actualites/depot-rapport-pfe-l3-ti-2012.html
- **DGET plagiarism platform:** "< 15 % (hors bibliographie)" acceptable, subject to each institute's rules [S]: https://dget.plagprevent.com/

### ISIMM, ISITCom, ISAMM, ISSAT Sousse, ISIGK, ISTMT, FSB, FSS, FSM
- **No guide found online.** There is an "ISSAT Guide PFE (Ch2 mini projet)" on Scribd, contents not visible [S]: https://www.scribd.com/document/508086834/Ch2-Mini-projet-Guide-PFE-ISSAT

---

## 4. Management, economics and humanities institutions

### ISGIS — Institut Supérieur de Gestion Industrielle de Sfax
- **"Guide de rédaction du rapport de PFE" (Direction des Stages)** [P]: https://isgis.rnu.tn/userfiles/files/FORMULAIRES/Guide%20de%20r%C3%A9daction%20du%20rapport%20PFE.pdf (Family A; additions to what was already known)
  - Order: Page de garde → Dédicaces (facultatif) → Remerciements → Liste des acronymes (facultatif) → **Résumé** → Sommaire → LoF → LoT → Introduction générale (**pagination starts**) → Chapitres → Conclusion générale (**pagination ends**) → Références → Annexes.
  - **Cover: "La page de garde complète sera téléchargée à partir des comptes des étudiants"**, i.e. generated by the school system.
  - Résumé ~150 words + keywords; an English ABSTRACT is advised. Introduction 1–2 pages in 4 parts (mise en situation, problématique, objectifs, plan); it never gives results.
  - **≈ 60 pages**, 3–4 balanced chapters. Avoid web references, especially Wikipedia.
  - Headings Times **16 bold, 12 pt before / 12 after (1.)**; **14 bold, 6/6 (1.1)**; **12 bold, 3/3 (1.1.1)**; 12 italic a).
  - Page number "**au bas de la page**" (no side given); preliminaries i, ii, iii.
  - **Tables and figures numbered per chapter (Tableau 1.1, Figure 2.1)**, table caption above, figure caption below.
  - References **[1] in order of appearance**. Annexes A, B, C with local pagination.
- **Stages & PFE page** [P]: https://isgis.rnu.tn/fr/article/1582/stages-pfe
  - Electronic deposit via the ISGIS site. Authorisation requires supervisor validation **and a plagiarism rate ≤ 30 % (licence) / ≤ 20 % (master)**.
  - Then **2 printed copies** + "fiche de suivi d'encadrement" to the internship office.

### ISEAHZ — Institut Supérieur des Études Appliquées en Humanités de Zaghouan (Univ. Tunis)
- **"Guide de rédaction du mémoire de PFE – licence Éducation et Enseignement", Réf ID.171 v3, year 2025-2026** [P]: https://iseahz.rnu.tn/storage/app/public/plaquette-pedagogiques/March2026/zC1svbb7DJG5zHyXQR7L.pdf
  - **50–60 pages**. Cover "conforme au modèle ci-joint" → Dédicaces, Remerciements, Sommaire, LoF, LoT → body (Introduction générale; Cadre théorique; Cadre empirique et méthodologique; Résultats/discussion; Conclusion et perspectives) → Références → Annexes (**unpaginated**) → **3 résumés (Arabic, French, English) + 5 keywords on the quatrième de couverture**.
  - A4 recto, justified. **Arabic text in Sakkal Majalla 14; French in Times New Roman 12.** Line spacing **1.5**. Margins **2.5 cm**. Continuous page numbering **from the introduction**.
  - **Figure titles below and centred; table titles above and left-aligned.**
  - **White cover, 250–300 g card**, same format as the text.
  - **APA** references: in-text (Bachelard, 1938), (Astolfi et al., 2006). Full APA models for article, book, chapter, web page, thesis and Tunisian law.
  - **Deposit:** authorisation + **Turnitin similarity ≤ 20 %**, then **3 paper copies** to the internship office + one digital copy. The jury validates the corrected version before the diploma is released.
  - **Cover model (annex 1), in order:** REPUBLIQUE TUNISIENNE / MINISTERE DE L'ENSEIGNEMENT SUPERIEUR ET DE LA RECHERCHE SCIENTIFIQUE / UNIVERSITE DE TUNIS / INSTITUT … DE ZAGHOUAN / LICENCE … / **Titre du mémoire** / MEMOIRE DE FIN D'ETUDES / présenté par / Prénom Nom / **Sous la direction de** / Prénom Nom / Année universitaire 2025-2026.
  - **Back-cover model (annex 2):** Intitulé du mémoire / Mots-clés / Résumé → Title of dissertation / Keywords / Abstract → the same three fields in Arabic.

### ISEAHM — Institut Supérieur des Études Appliquées en Humanités de Mahdia — "Guide PFE pour l'étudiant 2025-2026"
- https://iseahm.rnu.tn/userfiles/files/GIDE%20PFE%20ISEAHM%202025-2026.pdf. The PDF uses obfuscated (shifted) fonts, so I could verify only the table of contents [P]. Everything else is from snippets [S].
  - The ToC [P] confirms annexes for: **Page de garde en arabe (E), en français (F), en anglais (G), Modèle de la quatrième de couverture (H)**, Autorisation du dépôt (J), Grille d'évaluation (K), Fiche PFE (B).
  - Structure items listed: pages préparatoires (page de garde, remerciements/dédicace, sommaire, LoT/LoF, symboles/abréviations), then the body (introduction générale et problématique, méthodologies, résultats/discussion, conclusion générale et perspectives/recommandations), notes, illustrations, equations, bibliographie, annexes, **résumé et mots-clés**.
  - From snippets [S]: margins **2 cm all sides + 0.5 cm reliure**, justified, 1.5. **4 copies** to the internship service + **PDF on CD** + authorisation letter signed by the supervisor + plagiarism report.

### Université de Tunis — Guide PFE 2024-2025 (licences en gestion/économie) [S]
- Scribd copy: https://fr.scribd.com/document/842646307/Guide-PFE-2024-2025-1
  - **Max 50 pages from the general introduction to the general conclusion, excluding annexes.** A4 recto, TNR 12, line spacing 1.5, margins 2.5 cm on all four sides, footnotes 10 pt single-spaced.
  - Bibliography in alphabetical order, **APA "ou autres selon les spécialités"**. Online deposit.
  - Grading: 5 pts form (including compliance with the presentation rules), 15 pts report, and the oral defence.

### ISG Tunis — Guide PFE 2021-2022 [S]
- https://fr.scribd.com/document/556394240/Guide-PFE-2021-2022 and https://www.studocu.com/row/document/institut-superieur-de-gestion-de-tunis/theorie-de-decision/guide-des-projets-de-fin-detudes-pfe-2021-2022-en-gestion/166048093
  - ≈ 30 pages on average without annexes. 12 pt TNR or Arial. Margins 2.5 cm. **HARVARD** citation style.

### IHEC Carthage — "Guide pour la préparation du mémoire" (notes by Abdellatif Abbès) [S]
- https://www.scribd.com/document/400958360/Guide-Redaction-PFE-Mr-Abdellatif-Abbes
  - Line spacing 1.5, justified, a fixed front-matter order. Details not visible.

### ESC Tunis [S]
- https://esct.rnu.tn/fr/vie-estudiantine/informations-etudiants/memoires-pfe/guide-d-elaboration-de-pfe
  - A guide for L3 and MP2 with a **mandatory cover model**; compliance is graded. The page did not finish loading, so this is not verified.

### ISGS — Institut Supérieur de Gestion de Sousse [S]
- "Guide méthodologique d'élaboration d'un rapport de PFE et d'un plan d'affaires": http://www.isgs.rnu.tn/actualite/fr/4141/Guide-methodologique-d-elaboration-d-un-rapport-de-PFE-et-D-UN-PLAN-D-AFFAIRES.html
- Deposit online as **PDF and Word in one file**, plus a deposit-authorisation letter printed after supervisor validation: https://isgs.rnu.tn/fra/s1224/pages/339/Stage-obligatoire-PFE

### FSGF (Faculté des Sciences de Gestion?) [S]
- Cited by PFA-Designer: **TNR 12, 1.5, margins 2.5, ≤ 60 pages**. https://fsgf.rnu.tn/fra/articles/1004/guide-de-redaction-du-rapport-de-pfe (the site failed TLS from here)

### ESEN — École Supérieure de l'Économie Numérique (Manouba) — deposit notice 16/05/2024 [P]
- https://esen.rnu.tn/portail/avis-esen/pfes-licences-procedure-et-date-limite-du-depot-1401.html
  - The academic supervisor runs the plagiarism check and authorises the deposit online.
  - **Upload a non-protected PDF on the ePFE platform**, using the **cover downloaded from the ePFE space**.
  - Then **4 printed copies** + the printed plagiarism-rate page to the library.
  - After the defence, a corrected final copy goes to the PFE service; its receipt is needed for the diploma.

### ESSAI — École Supérieure de la Statistique et de l'Analyse de l'Information (Univ. Carthage)
- **inestej/TemplatesLatexESSAI** (by an ESSAI faculty member; FR + EN; also on Overleaf) [P-tpl]: https://github.com/inestej/TemplatesLatexESSAI
  - `extreport`, A4, oneside, 12pt. Roman numbering then arabic. Bibliography style **apalike**.
  - **Cover order:** République emblem → "République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique / Université de Carthage – ESSAI" (9 pt) → UCAR logo → "*Rapport de Projet de Fin d'Etudes soumis afin d'obtenir le*" → "**Diplôme National d'Ingénieur en Statistique et Analyse de l'Information**" → ESSAI logo → "Réalisé par" → author → title between two rules → "Soutenu le … devant le Jury composé de :" (President, members, supervisors) → "Projet de Fin d'Etudes fait à (host department/company)".
  - Then Dédicace → Remerciements → abstract → ToC → LoF → LoT → List of algorithms.
  - Process: a **mid-term report (rapport de mi-parcours) is deposited at week 8**. The **company supervisor's opinion is required for the authorisation to defend**. A pre-defence is held. An incomplete deposit is refused [S].

### ESSTS Sfax — École Supérieure des Sciences et Techniques de la Santé — "Guide de rédaction de mémoire de PFE" (Word file 2017) [P]
- https://www.esstssfax.org/useruploads/files/redaction.pdf (Family B)
  - **≤ 20 pages**. Times / TNR 12, line spacing 1.5, no hyphenation, no underline, few capitals.
  - **Margins 2.5 cm all sides, header and footer 1.0 cm.** Running header (Times 10): **thesis title (≤ 40 characters) + 5 spaces + author(s)**. Page number in the footer.
  - Cover: "conforme au modèle fourni par l'administration".
  - Headings left-aligned decimal, **level 1 and 2: 24 pt before / 12 pt after; level 3 and 4: 12 / 6**. Footnotes 10 pt with 11 pt leading.
  - Captions Times 12, centred, "**Figure x.**" in bold + caption text in italic; figure caption below, table caption above; 24 pt after.
  - French typography (non-breaking space before : ; ? %).
  - Bibliography **author-year (Kolski, 1997) / (Kolski et al., 1998)**, alphabetical, with the title in italic.

---

## 5. Plagiarism thresholds (cross-institution)

| Institution | Tool | Threshold | Source |
|---|---|---|---|
| SUP'COM (engineering PFE, master) | Compilatio + Turnitin | **≤ 10 %**; a favourable report is bound into every deposited copy | [P] supcom ID.103 |
| ENIT | Compilatio or PlagPrevent | not stated | [P] Guide élève 2024-25 |
| ISEAHZ (licence) | Turnitin | ≤ 20 % | [P] |
| ISGIS | (site) | ≤ 30 % licence / ≤ 20 % master | [P] |
| ESEN | checked by supervisor | "major plagiarism" → revise | [P] |
| ISEAH Kef | PlagScan | 25 % licence / 20 % master | [S] https://iseahkf.rnu.tn/fr/article/715/lutte-contre-le-plagiat |
| ESC Sfax | Turnitin | ≤ 20 % | [S] https://escs.rnu.tn/fr/article/545/lutte-contre-le-plagiat |
| ISLAI Béja | Turnitin | 20 %; a favourable report goes in each deposited copy | [S] https://islaib.rnu.tn/fr/article/758/lutte-contre-le-plagiat |
| ISEFC | PlagPrevent | 15 % licence / 10 % master | [S] https://isefc.rnu.tn/Plagiat.html |
| DGET (ISETs) | PlagPrevent | < 15 % excluding bibliography "acceptable" | [S] https://dget.plagprevent.com/ |
| MIT (private) | Plagiarism Checker | < 25 % | [S] |
| FST (2015-16 template) | — | signed "**charte de non-plagiat**" page in the front matter | [S] |

National legal basis: **décret n° 2008-2422 du 23 juin 2008** relatif au plagiat [P, cited in the SUP'COM procedure].

## 6. Deposit (copies / electronic)

| Institution | Paper copies | Electronic | Other | Source |
|---|---|---|---|---|
| SUP'COM | 5 | PDF + Word résumé | similarity report bound in | [P] |
| ESEN | 4 (library) | non-protected PDF on ePFE | plagiarism page printed | [P] |
| ISEAHZ | 3 | digital copy | authorisation + Turnitin ≤ 20 % | [P] |
| ISGIS | 2 | upload on the ISGIS site | fiche de suivi d'encadrement | [P] |
| ISEAHM | 4 | PDF on CD | authorisation letter + plagiarism report | [S] |
| ISIMG | 1 | CD | no jury names on the copy | [S] |
| ISET Djerba (2012) | 5 | — | — | [S] |
| ENIS | final copy **signed by the jury president** after the defence | — | — | [S] |
| FST master | 1 | — | supervisor's evaluation report + authorisation form | [S] |
| ISGS | — | PDF + Word in one file | authorisation letter | [S] |

---

## 7. Common denominator (what the skill can default to)

| Item | Default value | Agreement / evidence |
|---|---|---|
| Paper | A4, recto only | ISET Nabeul, ISGIS, ESIP, ISEAHZ, ISET Zaghouan [P] |
| Body font | Times / Times New Roman **12 pt** (LaTeX: `newtxtext`/`mathptmx` or TeX Gyre Termes) | every guide that specifies a font [P] |
| Line spacing | **1.5** | ISET Nabeul, ISGIS, ESIP, ISEAHZ, ISET Zaghouan, ESSTS, EPI, INSAT template [P]; ESPRIT 1.15 and ENET'Com double are the exceptions |
| Alignment | justified | all [P] |
| Margins | **2.5 cm** (alternative 2 cm + 0.5 cm reliure) | 2.5: ISEAHZ, ESSTS, EPI, INSAT tpl, ESPRIT tpl; 2 + 0.5: ISET Nabeul, ESIP, ISEAHM, ISET Kairouan; mixed 2.5 top-bottom / 2 sides: ISGIS |
| Headings | left-aligned, bold, **decimal** numbering (1. / 1.1 / 1.1.1), max 3 levels; Times 16/14/12 | Family A [P]; ISET Zaghouan forbids roman chapter numbers [P]; INSAT notes "3 levels suffice" [P-tpl] |
| Never | a heading at the bottom of a page; underline for emphasis; "je"/"on" (use "nous") | ISGIS/Nabeul, ESSTS/EPI, ISET Zaghouan, INSAT notes [P] |
| Front-matter order | Page de garde → (validation/signature page) → Dédicaces (optional) → Remerciements → Résumé/Abstract (+ ملخص) → Sommaire/ToC → LoF → LoT → Liste des abréviations | Family A, ENSI sample, INSAT, ENIT TIC, ESSAI (the abbreviation list sometimes comes before the résumé) |
| Page numbering | Cover not numbered. Preliminaries in **roman (i, ii…)**. **Arabic from the Introduction générale**. Number at the bottom of the page | ISGIS, ISET Nabeul, ESIP, ISET Zaghouan, ISEAHZ, EPI [P]; INSAT/ENET'Com/ESSAI/ENIT templates [P-tpl] |
| Body skeleton | Introduction générale (1–2 pages: context, problem, objectives, plan; no results) → 3–5 balanced chapters, each with an un-numbered intro + conclusion/transition → Conclusion générale et perspectives → Bibliographie (+ Netographie) → Annexes A, B, C | all |
| Résumé | ≈ 150 words (½ page); objective, problem/method, results, conclusion; + keywords (5–7); + English abstract | ISET Nabeul, ISGIS, ESIP [P]; EPI 150–250 words, 5–7 keywords [P]; ISEAHZ 5 keywords [P] |
| Back cover (4e de couverture) | trilingual résumé **Arabic + French + English with keywords** | ISEAHZ, ISET Zaghouan [P]; INSAT LastPage [P-tpl]; FST, ISEAHM, ENET'Com, ESPRIT [S/P-tpl] |
| Captions | **table caption above, figure caption below**, number on the left, numbered **per chapter** (Tableau 2.1) or consecutively; always referred to by number | Family A, ISEAHZ, ESSTS, EPI [P] |
| Equations | numbered (n), right-aligned, with a symbol legend | Family A, ESSTS, EPI [P] |
| Citations | numbered **[1] in order of appearance** (engineering / Family A) | ISGIS, ISET Nabeul, ESIP [P]; IEEE in the ENIT/INSAT templates |
| Web sources | full URL + **consultation date**; avoid Wikipedia | INSAT notes, EPI, ISGIS, Nabeul [P] |
| Plagiarism | similarity report required before the deposit is authorised | SUP'COM, ISEAHZ, ISGIS, ESEN, ENIT [P] |
| Cover header block | République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique / Université de X / École Y (+ logos) | ISEAHZ, INSAT, ESSAI, ISI, FST, ENIM [P/P-tpl/S] |
| Cover body | document type ("Rapport/Mémoire de Projet de Fin d'Études") → "présenté en vue de l'obtention du diplôme de …" + spécialité → **title** → "Réalisé/Présenté par" → encadrant(s) académique + professionnel → organisme d'accueil (+ logo) → (jury + defence date) → **Année universitaire** | same |

## 8. Points of divergence (must be per-school parameters)

| Parameter | Values seen | Who |
|---|---|---|
| Page limit (body) | ≤ 20 (ESSTS) · ≤ 30 (ISET Nabeul) · 30–50 (ISET Béja [S]) · 35–45 (ISEAHM) · ~40 (ESPRIT tpl) · ≤ 50 (Univ. Tunis gestion [S]) · 50–60 (ISEAHZ) · ~60 (ISGIS, FSGF [S]) · 50–80 (ISET Kairouan [S]) · ≤ 70 (ESIP) · 55–90 observed in engineering reports (PFA-Designer [S]) | — |
| Margins | 2 cm all + 0.5 reliure (Nabeul, ESIP, ISEAHM) · 2 cm all, no reliure (ISET Zaghouan) · 2.5 top-bottom / 2 sides + 0.5 (ISGIS) · 2.5 all (ISEAHZ, ESSTS, EPI, INSAT, ESPRIT) | — |
| Line spacing | 1.5 (most) · 1.15 (ESPRIT tpl) · double (ENET'Com tpl) | — |
| Arabic font | Sakkal Majalla 14 (ISEAHZ); everyone else unspecified (Amiri or Scheherazade are reasonable LaTeX substitutes) | ISEAHZ [P] |
| Page-number position | bottom-right (Nabeul, ESIP) · bottom, side unspecified (ISGIS, ISET Zaghouan) · bottom-centre (ENIT TIC tpl) · footer "x/N" (ESPRIT tpl) | — |
| Running header | chapter title (ISET Zaghouan, EPI; ≤ 40 characters in EPI) · thesis title + author (ESSTS) · none (others) | — |
| Chapter numbering | arabic "Chapitre 2 / 2.1" (ISET Zaghouan forbids roman) · roman "Chapter I / I.1, Figure I.1" (INSAT Sfaxi template) | — |
| Citation style | numeric [1] by appearance (Family A, IEEE in the ENIT/INSAT templates) · APA (ISEAHZ, Univ. Tunis [S]) · Harvard (ISG Tunis [S]) · AFNOR Z 44-005 (ISET Zaghouan) · author-year (ESSTS, apalike at ESSAI) | — |
| Bibliography order | order of appearance (Family A) · alphabetical (ISET Zaghouan, ESSTS, EPI, ISEAHZ, FST) | — |
| Abstract languages | FR + EN (most engineering schools) · **FR + EN + AR** (INSAT back cover, ISEAHZ, ISET Zaghouan, ISEAHM, FST) · FR synthesis ≥ 4 pages if written in EN (FST) | — |
| Where the abstracts go | front matter (ISGIS, Nabeul, ENIT TIC) · back cover only (ISEAHZ, ISET Zaghouan) · **both**, with the inside version longer (INSAT notes) · last pages with Arabic last (FST) | — |
| Validation/signature page | INSAT (company + INSAT supervisor, date, signature) · ENIT TIC "signatures" (PFE only) · ESPRIT "validation-dépôt" · ENSI (signature + stamp of both supervisors) · ENIS (jury president signs the final copy) · FST (signed non-plagiarism charter + fiche de synthèse) · none (Family A) | — |
| Cover extras | report code / N° (ENSI "2020/II3/29") · date and place of birth (ENIM 2012) · jury on the cover (INSAT, ESSAI, ENIM) vs **jury names forbidden on the deposited copy** (ISIMG) · "Sous la direction de" (ISEAHZ) · Arabic and English cover variants (ISEAHM) · cover generated by the school system (ISGIS, ESEN ePFE) | — |
| Cover paper | white 250–300 g card (ISEAHZ) · cardboard, ideally plastified (ISET Zaghouan) | — |
| Language | French by default; English allowed (INSAT and ESSAI templates exist in EN); FST requires a French synthesis for English reports | — |
| Paper copies | 1 (ISIMG, FST master) · 2 (ISGIS) · 3 (ISEAHZ) · 4 (ESEN, ISEAHM) · 5 (SUP'COM, ISET Djerba 2012) | — |
| Similarity threshold | 10 % (SUP'COM; ISEFC master) · 15 % (DGET; ISEFC licence) · 20 % (ISEAHZ, ESC Sfax, ISLAI, ISGIS master, ISEAH Kef master) · 25 % (ISEAH Kef licence, MIT) · 30 % (ISGIS licence) | — |
| LaTeX mandatory? | FST IF5 "rapport en LaTeX" (2015-16 [S]); nowhere else | — |

## 9. Gaps (what could not be verified)

- **No public writing guide at all** from ENIT, ENSI, INSAT, SUP'COM, EPT, ENIS, ENISo, ENIM, ENIG, ENIB, ENIGA, ENICarthage, ENSIT, ISI, ISIMM, ISITCom, ISAMM, ISSAT, ISIGK, ISTMT, FSB, FSS, FSM, FSEGT, IHEC, TEK-UP, Polytechnique Sousse or Honoris.
  - Engineering schools keep the "format standard" internal: SUP'COM says so explicitly; ENIS cites internal codes DSE-03-09/DSE-03-10/DE-PFE-05-005; ENISo has a 2025 model behind an unreachable site; ESPRIT relies on a "note pédagogique".
- So for the big engineering schools, the most reliable evidence is the **department or faculty LaTeX templates**: ENIT TIC, INSAT (Sfaxi + 2026 cover), ESSAI, ENET'Com.
- Not readable: Scribd/Studocu bodies (Université de Tunis 2024-25, ISG Tunis, IHEC, ISET Kairouan, ISET Béja); the ISEAHM PDF (obfuscated fonts); the ESC Tunis page (incomplete load).
- `*.rnu.tn` servers are very slow (≈ 1–5 kB/s) and several have TLS certificate mismatches. Re-try from a Tunisian network if needed.
- Recommendation for the skill: ask "does your school impose a cover/validation-page model?" first. If yes, import it as a PDF (the INSAT approach: `\includepdf` the official Word export). Otherwise use the common-denominator profile above.
