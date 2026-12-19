# 05 — Pages de garde (cover pages) of Tunisian PFE / mémoire / rapport de stage reports

Research date: 2026-12-19. Scope: front cover and back cover (4e de couverture) only. General formatting guides are covered in another file.

**Status legend**
- **VERIFIED**: the actual cover was seen, either as a rendered image or as the full text of a template or real report. The year is given.
- **PARTIAL**: the cover text was seen, but some lines are missing or the layout was not seen.
- **INFERRED**: no cover was found. The section gives the expected layout, built from the institution's guide, sibling schools or the generic skeleton.

**How the evidence was gathered**
- Overleaf compiled PDFs: append `.pdf` to the template URL.
- GitHub raw files.
- Official `.docx`/`.pdf` files from `*.rnu.tn` school sites.
- Transcripts from memoireonline, pdfcoffee and slideshare.
- Covers were rendered with PyMuPDF (images in `C:/Users/KIRA/AppData/Local/Temp/claude/s/997081141389/scratchpad/img/`, which is temporary).

**Limits of the sources**
- Scribd, Studocu and docplayer were mostly paywalled or not indexed.
- Many `rnu.tn` guide PDFs returned 404, timed out or were blocked by a WAF.
- The GitHub API rate limit was hit, so GitHub coverage is partial.

**Headline findings**
1. **No national standard exists.** Each school, and sometimes each department, ships its own Word model (for example ISSAT Gafsa's "PAGE DE GARDE OFFICIELLE 2025", ISITCom's .docx files, ISBS's PDFs and ESIP's accreditation appendix). Even the ISETs, under one Direction Générale (DGET), have no common canevas: models are "fournis par le département".
2. **A shared skeleton does exist**, described in the "generic Tunisian cover" section at the end. It runs: state/ministry/university/school header, then document type, diploma line, speciality, title, author, supervisors, host organisation, jury (for PFE ingénieur and mastère) and academic year.
3. **The distinctive features worth modelling** are:
   - **Order-number codes**:
     - ENIS "Serial N: 2015/DIMA-033" plus the form code "ST-EN07/00"
     - ENIB "N° I19-15"
     - ENSIT "Réf : Ing-GI-2016-13"
     - ENIG "N° d'ordre"
     - ENISo "Réf : p27"
     - ISSAT Gafsa "N°d'ordre: 2025 – TIC"
     - ISAMM "Code IM47"
     - ESIP "Ref : 2022/N°…"
     - ENIM "N° :" box
     - ISET Bizerte "Référence | Dép. | A.U | N°"
   - **Trilingual or bilingual headers**: ENICarthage FR + logo + AR; ISET Kairouan FR + coat of arms + AR; SUP'COM AR letterhead.
   - **Coloured bands or backgrounds**: ESPRIT's full-page graphic background; ENIM's navy bands and "Born on … in …" line.
   - **Jury on the cover or not**: ingénieur covers almost always have it; licence and stage covers usually do not.
4. **Back cover.** The ingénieur and mastère norm is **Résumé + Mots clés / Abstract + Keywords**, often with **ملخص + الكلمات المفاتيح**. Each block may be preceded by the title in that language (INSAT, ENSIT, ENET'Com, ISI). ESPRIT uses a graphic back cover; INSAT adds a "Corporate Information" box.

---

# Part A — Engineering schools, plus other covers found while searching


### ENIT — École Nationale d'Ingénieurs de Tunis (Univ. Tunis El Manar) — VERIFIED (ICT dept, English)
- Source: Overleaf "ENIT TIC Report Template", maintained by the ICT Department @ ENIT, dated 2025/04/04. https://www.overleaf.com/latex/templates/enit-tic-report-template/zttxvtcrmytf (compiled PDF: append `.pdf`). Page 1 is the PFA cover and page 2 the PFE cover; both were rendered and checked.
- The whole page has a thin black rectangle frame.
- Header: UTM logo **top-left** and ENIT logo **top-right**. Below them, centred:
  - "University of Tunis El Manar"
  - "**National Engineering School of Tunis**" (bold)
  - "Information and Communication Technologies Department"
- There is no République or Ministry line and no Arabic.
- PFE cover, top to bottom:
  - "**Capstone Final Report**"
  - *Submitted by:* **Firstname LASTNAME**
  - *In partial fulfillment of the requirements for the:* **National Engineering Diploma in Computer Science**
  - Title in large bold type between two horizontal rules
  - Host-company logo, centred
  - *Host Company:* **Company Name**
  - *Defense Date:* **date**
  - *Jury Members:* a two-column table:
    - President
    - Co-President
    - Reviewer
    - Company Supervisor
    - ENIT Supervisor
  - "Academic Year: 202x-202x"
- PFA cover (page 1):
  - "End-of-Year Project I (or II) Report"
  - Authors (two students)
  - "Class: 1rst (or 2nd) Year INFO/TEL"
  - "Supervised by:"
  - Academic Year
- The cover files are `pagePFE.tex` and `pagePFA.tex`. The template loads `background`, `textpos` and `tikz`. Logo files are in the Overleaf project.
- Page limits stated in the template: PFA1 30 pages, PFA2 50 pages, PFE 70 pages, excluding annexes.
- The traditional French ENIT cover (memoireonline, 2008–2012) uses "Projet de Fin d'Études — Présenté par — En vue de l'obtention du Diplôme National d'Ingénieur". I did not render it, so treat that wording as INFERRED.

### ENSI — École Nationale des Sciences de l'Informatique (Univ. La Manouba) — INFERRED
- I searched GitHub, Overleaf, scribd, slideshare, memoireonline, pdfcoffee and docplayer and found no ENSI cover. The only ENSI document found is the English internship agreement (scribd 495263454), which shows the school's English name: "National School of Computer Sciences (ENSI)".
- PFEPro (beta.pfepro.com) claims to have an ENSI template, but I have not verified it.
- Expected layout, following the Tunis/Manouba engineering pattern:
  - République Tunisienne / Ministère… / Université de la Manouba / École Nationale des Sciences de l'Informatique
  - "Rapport de Projet de Fin d'Études présenté en vue de l'obtention du **Diplôme National d'Ingénieur en Informatique**"
  - Title
  - "Réalisé par"
  - "Encadrant ENSI / Encadrant entreprise"
  - Host company and its logo
  - "Année universitaire"
- Use the logo-left/logo-right header (Université de la Manouba on one side, ENSI on the other).

### INSAT — Institut National des Sciences Appliquées et de Technologie (Univ. Carthage) — VERIFIED (EN cover + back cover)
- Source: github.com/ahmedsilinii/INSAT-PFE-Report-Template, files `PageDeGarde_English.pdf/.docx` and `LastPage.pdf/.docx`, 2025/2026. The cover is a Word document exported to PDF and inserted with `\includepdf`, not drawn in LaTeX.
- Header: INSAT round seal **left** and Université de Carthage logo **right**. Centred between them:
  - "REPUBLIC OF TUNISIA"
  - "Ministry of Higher Education and Scientific Research"
  - "University of Carthage"
  - "**National Institute of Applied Sciences and Technology**"
- A full-width rule sits under the header.
- Body, top to bottom:
  - "Graduation Project" (large)
  - "To obtain the"
  - "**National Engineering Diploma**" (very large)
  - "In Applied Sciences and Technology"
  - "Specialty : Software Engineering"
  - Bold title between two thin rules
  - "Presented by :" **Name**
  - "Hosted By" followed by the company logo
  - "Defended on the 9th of June 2026 in front of a jury composed of :" then a two-column table (right-aligned names, left-aligned roles):
    - President of the jury
    - Reviewer
    - Supervisor at the Company
    - Supervisor at INSAT
  - "**University year : 2025 / 2026**"
- French wording (inferred): "Projet de Fin d'Études — en vue de l'obtention du Diplôme National d'Ingénieur en Sciences Appliquées et Technologie — Spécialité : Génie Logiciel".
- Back cover (VERIFIED), top to bottom:
  - The same header
  - The Arabic title
  - **الملخص** with Arabic text and **الكلمات المفتاحية**
  - The French title in a box, then **Résumé** and **Mots clés**
  - The English title in a box, then **Abstract** and **Keywords**
  - A boxed "Corporate Information" block with Company and Address
- The INSAT logo is in the repo at `assets/Logos/insat.png`.

### SUP'COM — École Supérieure des Communications de Tunis (Univ. Carthage) — PARTIAL (text only, 2013)
- Source: Dammak, "Design et optimisation d'un réseau Wi-Fi offload 3G pour Tunisie Télécom", ingénieur Télécom, 2012-2013, on memoireonline: https://www.memoireonline.com/10/13/7503/m_Design-et-optimisation-d-un-reseau-Wifi-offload-3G-pour-Tunisie-Telecom0.html
- Cover lines in order (the logos are images):
  - "Cycle de formation des ingénieurs en Télécommunications"
  - "Option : Ingénierie des Réseaux"
  - "**Rapport de Projet de fin d'études**"
  - "Thème :" followed by the title
  - "Réalisé par :" followed by the student
  - "Encadrant (s) :" with "M. X / M. Y"
  - "Travail proposé et réalisé en collaboration avec" followed by the company logo
  - "Année universitaire : 2012-2013"
- There is no jury and no code.
- The phrases "Travail proposé et réalisé en collaboration avec" and "Encadrant (s) :" also appear, word for word, in the ISET Kairouan 2020s model below. This looks like a common national Word model.
- The SUP'COM PFE charter (June 2025, supcom.tn) gives no cover model. Its letterhead is bilingual, with Arabic in a column on the right: وزارة تكنولوجيات الاتصال / وزارة التعليم العالي والبحث العلمي / جامعة قرطاج / المدرسة العليا للمواصلات بتونس. SUP'COM reports to two ministries.

### EPT — École Polytechnique de Tunisie (Univ. Carthage) — INFERRED
- No cover was found. PFEPro claims to have an EPT template (not verified). The PFE lasts about 1.5 trimesters.
- Use the generic skeleton with:
  - "Université de Carthage — École Polytechnique de Tunisie"
  - "Mémoire de Projet de Fin d'Études"
  - "présenté en vue de l'obtention du Diplôme National d'Ingénieur" (EPT diplomas are "Ingénieur Polytechnicien")
  - Jury block on the cover

### ENIS — École Nationale d'Ingénieurs de Sfax (Univ. Sfax) — VERIFIED (template, EN)
- Source: Overleaf "National School of Engineers of Sfax (ENIS) report" (old ShareLaTeX template; sample serial 2015): https://www.overleaf.com/latex/templates/national-school-of-engineers-of-sfax-enis-report/xjrnfvzfxqrn
- Three-column header:
  - **Left:** "Republic of Tunisia / Ministry of Higher Education, Scientific Research and Information and Communication Technologies / Sfax University / National Engineering School of Sfax"
  - **Centre:** ENIS triangular logo (black and red)
  - **Right:** "Computer Engineering & Applied Mathematics Department" / "**ST-EN07/00**" (form code) / "GRADUATION PROJECT" (small caps) / "**Serial N: 2015 / DIMA-033**" (the N° d'ordre: year / department code-number)
- A **purple double rule** sits under the header.
- Body:
  - "GRADUATION PROJECT REPORT" in large small caps
  - *presented at* "National Engineering School of Sfax (Computer Engineering & Applied Mathematics Department)"
  - *in order to obtain the* "National Engineering Diploma in Computer Science"
  - *by* **FirstName LASTNAME** (surname in small caps)
  - Title between two thick rules
  - "Defended on dd/mm/yyyy in front of the committee composed of", then a table: President / Supervisor / Reviewer
- Distinctive features: the **form code "ST-EN07/00"** and the **"Serial N°" (N° d'ordre)** box.
- French equivalent (inferred from the same layout): "Mémoire de Projet de Fin d'Études présenté à l'École Nationale d'Ingénieurs de Sfax en vue de l'obtention du Diplôme National d'Ingénieur en … — N° d'ordre : 20xx / DIMA-xxx".

### ENISo — École Nationale d'Ingénieurs de Sousse (Univ. Sousse) — PARTIAL (text only, 2010)
- Source: pdfcoffee "rapport-pfe-14" (Selmi, FPGA A350, HCELL), 2009-2010: https://pdfcoffee.com/rapport-pfe-14-pdf-free.html
- Cover lines:
  - "**Réf : p27**"
  - "**AU : 2009-2010**" (at the top)
  - "Université de Sousse"
  - "École Nationale d'Ingénieurs de Sousse"
  - "**Mémoire de Projet de Fin d'Études**"
  - "Présenté en vue de l'obtention du diplôme d'Ingénieur en Génie Électronique Industrielle"
  - "Option : …"
  - "Titre du projet" followed by the title
  - "Réalisé par :"
  - "Soutenu le 23/06/2010 devant le jury", then:
    - "Président : M. X, ENISo"
    - "Membre du jury : M. Y, ENISo"
    - "Encadrant : M. Z, ENISo"
    - "Encadrant : M. W, <company>"
- There were no République or Ministry lines in the extracted text. The "Titre du projet" label appears to be a leftover from the school's official Word model.

### ENIM — École Nationale d'Ingénieurs de Monastir (Univ. Monastir) — VERIFIED (EN, 2025-2026)
- Source: github.com/SKCH-GE/ENIM-PFE-Template-LaTex (`main.pdf`; the cover is an external PDF/Word file in `title_page/`).
- Decoration: a **hatched navy band** across the top edge and a solid **navy band** across the bottom carrying the year "2025-2026" in white bold. A white box at the bottom-right reads "**N° :**".
- Header:
  - **Left:** "MINISTRY OF HIGHER EDUCATION AND SCIENTIFIC RESEARCH / University of Monastir / **National Engineering School of Monastir**", in navy serif
  - **Right:** ENIM logo (green and navy)
- Body:
  - "**THESIS** / **FINAL YEAR PROJECT REPORT**"
  - "Presented to obtain the degree of"
  - "**NATIONAL ENGINEERING DIPLOMA**" (large, blue)
  - "Specialization: ELECTRICAL ENGINEERING"
  - Large blank space
  - "Presented By:" **NAME & FAMILY-NAME**
  - "**Born on: XX/XX/XXXX in Monastir**" (unusual: date and place of birth on the cover)
  - Blue rules framing the italic blue title "Internship Project TITLE"
  - "Defended on 18/07/2026, Before the examination committee:" then:
    - Chair
    - Member
    - Academic Supervisor
    - Industrial Supervisor
- French version (inferred): "Mémoire de Projet de Fin d'Études — Présenté en vue de l'obtention du Diplôme National d'Ingénieur — Spécialité : Génie Électrique — Né(e) le … à …".

### ENIG — École Nationale d'Ingénieurs de Gabès (Univ. Gabès) — PARTIAL (text only, 2013)
- Source: pdfcoffee "Dimensionnement et planification d'un réseau 4G LTE pour Tunisie Télécom", Génie des Communications et Réseaux, 2013: https://pdfcoffee.com/151279101-dimensionnement-et-planification-d-un-reseau-4g-lte-pour-tunisie-telecom-pdf-free.html
- Cover lines:
  - "République Tunisienne"
  - "Ministère de l'Enseignement Supérieur et de la Recherche Scientifique"
  - "Université de Gabès"
  - "École Nationale d'Ingénieurs de Gabès"
  - "Département de Génie des Communications et des Réseaux"
  - "**Projet de Fin d'Études — N° d'ordre : 2013/…**" in a box at the top
  - "**Mémoire de Projet de Fin d'Études**" followed by the title
  - "Présenté à l'École Nationale d'Ingénieurs de Gabès en vue de l'obtention du **Diplôme National d'Ingénieur en Communications et Réseaux**"
  - "Réalisé par :"
  - "Encadré par : Mme X (ENIG), M. Y (Tunisie Telecom), M. Z (FSG)"
  - "Soutenu le 21/Juin/2013, devant la commission d'examen :" then four names in a table
- The year appears only in the running header ("2012/2013"), not on the cover.

### ENICarthage — École Nationale d'Ingénieurs de Carthage (Univ. Carthage) — VERIFIED (header; PFA 2022-2023)
- Source: "Mémoire de Projet de fin d'année", Génie Mécatronique, 2022-2023: https://www.freelances.tn/wp-content/uploads/2025/05/Rapport_Pfa_Zhani_Bdr_Eddine___Mejri_Louay-1747665283.pdf
- Header: one **trilingual banner image** with a thin blue rule under it:
  - **Left (FR, blue):** "Ministère de l'Enseignement Supérieur et de la Recherche Scientifique / Université de Carthage / École Nationale d'Ingénieurs de Carthage"
  - **Centre:** ENICARTHAGE logo with "المدرسة الوطنية للمهندسين بقرطاج"
  - **Right (AR):** "وزارة التعليم العالي و البحث العلمي / جامعة قرطاج / المدرسة الوطنية للمهندسين بقرطاج"
- Body:
  - "**Département génie électrique**"
  - "Filière : Génie Mécatronique"
  - "**Mémoire de Projet de fin d'année**" (for a PFE: "Mémoire de Projet de Fin d'Études")
  - Large title between two thin blue rules
  - "Présenté par" with two names side by side
  - "Encadré par"
  - "Année Universitaire 2022 – 2023"
- The PFE version (inferred) adds the diploma line and the jury block.

### ENSIT — École Nationale Supérieure d'Ingénieurs de Tunis (Univ. Tunis) — PARTIAL (text only, 2016)
- Source: pdfcoffee "oumayma-pfe" (COFAT, Génie Industriel), 2015-2016: https://pdfcoffee.com/oumayma-pfe-pdf-free.html
- Cover elements:
  - "**Réf : Ing-GI-2016-13**" (diploma, department, year and number)
  - "Rapport de Projet de Fin d'Études"
  - "pour l'obtention du Diplôme d'Ingénieur en Génie Industriel"
  - "Présenté et soutenu publiquement le 22 juin 2016"
  - "par" followed by the name
  - Title
  - Jury: Président, Rapporteur, Encadrant entreprise, **Encadrant ENSIT**
  - "Année universitaire 2015-2016"
- The back cover has a Résumé with Mots clés, an Abstract with Keywords, and an Arabic summary (**ملخص**).
- ENSIT's official forms have a coded header: "République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique / Université de Tunis / École Nationale Supérieure d'Ingénieurs de Tunis | Formulaire | Code : GSC-FR-13-00 | Date de création". This comes from an ensit.rnu.tn form dated 2025.

### ENIB — École Nationale d'Ingénieurs de Bizerte (Univ. Carthage) — PARTIAL (text only, 2019)
- Source: pdfcoffee "rapport-pfe-dhia-gi2019" (Safran), 2018-2019: https://pdfcoffee.com/rapport-pfe-dhia-gi2019-pdf-free.html
- Cover lines:
  - "République Tunisienne *** Ministère de l'Enseignement Supérieur et de la Recherche Scientifique *** Université de Carthage *** École Nationale d'Ingénieurs de Bizerte" (lines separated by `***`)
  - "**N° I19-15**" (diploma letter, 2-digit year and number)
  - "**MÉMOIRE DE PROJET DE FIN D'ÉTUDES**"
  - "Présenté à l'École Nationale d'Ingénieurs de Bizerte pour obtenir le Diplôme National d'Ingénieur en Génie Industriel"
  - "Réalisé par :"
  - Title
  - "Présenté et soutenu le 26 Juin 2019, devant le jury d'examen :" then:
    - Présidente
    - Rapporteur
    - Encadrante académique (×2)
    - Encadrant industriel
  - "Année Universitaire : 2018 / 2019"

### ENIGA (ENI Gafsa) — École Nationale d'Ingénieurs de Gafsa (Univ. Gafsa) — INFERRED
- eniga.rnu.tn publishes only PFE topic lists (GEM 2023, GETE) and the student guide (PFE of at least 16 weeks, with a report and a jury). No cover was found. Use the ENIG/ENIS southern pattern:
  - "Mémoire de Projet de Fin d'Études"
  - "Présenté à l'ENIGA en vue de l'obtention du Diplôme National d'Ingénieur en …"
  - N° d'ordre
  - Jury on the cover

### ENIKairouan — INFERRED
- No ENI-specific cover was found. Université de Kairouan institutes use the national Word model (see ISET Kairouan and ISIG Kairouan).

### ESSAI — École Supérieure de la Statistique et de l'Analyse de l'Information (Univ. Carthage) — VERIFIED (LaTeX source)
- Source: github.com/inestej/TemplatesLatexESSAI (`rapport.tex`, `report.tex`, `stage.tex`, `internship.tex`, `mi-parcours.tex`, poster), also on Overleaf as "templates-latex-essai". The sample is dated 2018.
- Layout, all centred:
  - `embleme.jpg` (the Tunisian coat of arms) at the top
  - In 9 pt: "République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique / Université de Carthage - École Supérieure de la Statistique et de l'Analyse de l'Information"
  - Université de Carthage logo
  - *Rapport de Projet de Fin d'Études soumis afin d'obtenir le*
  - **Diplôme National d'Ingénieur en Statistique et Analyse de l'Information**
  - ESSAI logo
  - ***Réalisé par***, followed by the name in bold small caps
  - Title at 27 pt between two 0.5\textwidth rules
  - "Soutenu le 12/06/2018 devant le Jury composé de :" then a two-column table: President / Examiner / Reviewer / Supervisor
  - ***Projet de Fin d'Études fait à*** (Entreprise d'accueil)
- There is no year line; the defence date stands in for it.
- Back page: **Résumé** ("Ce travail s'inscrit dans le cadre du projet de fin d'études réalisé au sein de … en vue de l'obtention du diplôme national d'ingénieur à l'École Supérieure de la Statistique et de l'Analyse de l'Information…"), **Mots clés**, then **Abstract** and **Keywords**.
- **Reusable assets in the repo:** `embleme.jpg` (coat of arms), `universite-carthage.jpg` and `logo-essai.jpg`.
- The ITBS Nabeul Overleaf template is a near-copy of this layout.

### Other institutions found while searching

#### ISAMS — Institut Supérieur des Arts et Métiers de Siliana (Univ. Jendouba) — VERIFIED (official guide 2025/26)
- Source: https://isamsl.rnu.tn/userfiles/files/GUIDE%20REDACTION%20stage%20en%20design%2025-26.pdf, p.10. The guide says the cover must be "**cartonnée et en blanc**" and that "chaque étudiant doit impérativement respecter le modèle".
- Header: Université de Jendouba logo **left** and ISAMS logo (orange square, Arabic name) **right**. There is no ministry line.
- Body:
  - "**Rapport de stage professionnel**"
  - "Licence/ Master professionnel en ....."
  - "Spécialité : ..........."
  - "Logo de l'établissement d'accueil"
  - "Nom complet de l'établissement d'accueil, avec spécification du secteur d'activité"
  - "Période du stage : du …/…/… Au …/…/…"
  - Left-aligned: "Réalisé par : / Encadrant universitaire : / Encadrant professionnel :"
  - "Année universitaire 2025/2026"
- Typography rules from the guide: Times New Roman 12 for French, Simplified Arabic 16 for Arabic, line spacing 1.5. Margins are 2.5 cm top and bottom, 3.5 cm on the binding side and 2 cm on the other side; the sides swap for Arabic documents.

#### ESIP — École Supérieure d'Ingénieurs Privée de Gafsa (private) — VERIFIED (official accreditation appendix, 2021/2022)
- Source: https://www.esip.tn/accreditation/APPENDIXES/APPENDIX_009/End_Study_Project_Cover_Page-English.pdf (a French file exists in the same folder).
- The page has a **single black frame**.
- Header:
  - **Left:** "Tunisian Republic / ***** / **ESIP-GAFSA** (green) / *****"
  - **Centre:** ESIP logo
  - **Right:** "**Ref : 2022/N°……**" / "Private Higher Education Institution, State-approved under N° 05-2013"
- Body:
  - "Private Higher School of Engineers of Gafsa" (large grey serif)
  - "**ESIP-Gafsa**" (green)
  - "**End of studies project**" (condensed display font)
  - "Submitted for the award of NATIONAL DIPLOMA IN COMPUTER ENGINEERING / FIELD: (…) / By …"
  - Title between double rules
  - *Defended on …, before a jury composed of :* then:
    - Chairman
    - Rapporteur
    - Academic supervisor
    - Industrial supervisor
    - Organization
  - "COMPANY / ORGANISATION LOGO" (red placeholder)
  - "Academic year: 2021/2022"
- Every private school must show its **state-approval number** ("agrément N° …").

#### EPMT — École Polytechnique Méditerranéenne Privée de Tunis / UMLT (private) — PARTIAL (text, 2018)
- Source: https://fr.slideshare.net/slideshow/rapport-du-projet-fin-detudes-112787020/112787020
- Cover lines:
  - "République Tunisienne"
  - "Ministère de l'Enseignement Supérieur et de la Recherche Scientifique"
  - "Université Méditerranéenne Libre Tunis"
  - "École Polytechnique Méditerranéenne Privée Tunis"
  - "**RAPPORT PROJET DE FIN D'ETUDES**"
  - "Présenté en vue de l'obtention du Diplôme National d'Ingénieur en Informatique"
  - "Spécialité : Informatique Décisionnelle"
  - "Par" followed by the name
  - Title
  - "Encadrant académique et professionnel : M. …"
  - "Réalisé au sein de Complexe ElKasbah TUNISIE TELECOM"
  - "Soutenu le 21 Juin 2018 devant la commission composée de :" then Président / Rapporteur / Membre
  - "Année Universitaire 2017 – 2018"

#### ISET Kairouan (DGET) — VERIFIED (Google-Docs model)
- Source: https://docs.google.com/document/d/1BPft2cG7BfFc06WH2NOqEXpujdfB6N5D/export?format=pdf
- Header, in one row, with a blue vertical double rule at the right edge and a solid blue band at the bottom:
  - **Left:** RESEAU ISET logo, then "Ministère de l'Enseignement Supérieur et de la recherche scientifique / Direction Générale des Études Technologiques / Institut Supérieur des Études Technologiques de Kairouan"
  - **Centre:** Tunisian coat of arms
  - **Right:** "وزارة التعليم العالي والبحث العلمي / الإدارة العامة للدراسات التكنولوجية / المعهد العالي للدراسات التكنولوجية بالقيروان", then a "PROCESSUS STAGES & PFE — La charte de l'excellence" logo
- Body:
  - "Département Technologies de l'informatique"
  - "Mémoire de projet de fin d'études"
  - "Présenté en vue de l'obtention du diplôme de Licence Appliquée en ……."
  - "Titre du projet" (large)
  - "Réalisé par : / Prénom Nom"
  - *Encadrant (s) :* "Mme/Mlle/M. prénom et nom de l'encadrant, Établissement"
  - *Travail proposé et réalisé en collaboration avec*
  - "Sigle et nom de l'établissement d'accueil" (in blue)
  - "Année universitaire : 20../20.."

#### ISSAT Gafsa — PARTIAL (memoireonline 2019, misfiled as ENICarthage)
- Source: https://www.memoireonline.com/01/23/13729/m_Automatisation-de-fonctionnement-du-carrousel-de-livraison-des-bagages-a-larriveacute0.html
- Cover elements: "Université de Gafsa / Institut Supérieur des Sciences Appliquées et de Technologie de Gafsa / Département Informatique et Télécommunications", "Licence Appliquée en informatique industrielle", "Présenté et soutenu par", the encadrante, "Soutenu le 29/06/2019", jury (Président, Rapporteur) and the year 2018/2019. There is no ministry line.

---

# Part B — Private schools (and ESSECT, IHEC, ISG)

Researched 2026-12-19. **VERIFIED** means I saw the actual cover text or a rendered image. **INFERRED** means the cover was reconstructed from guides, partial text or convention.
All downloaded content was treated as untrusted data. Logos and trademarks belong to the schools: a repo should load them from a user-supplied file, for example `logos/<school>.png`, and should not vendor them unless the licence is clear.

---

### ESPRIT (École Supérieure Privée d'Ingénierie et de Technologies): VERIFIED

**Sources**
- https://github.com/zied-snoussi/pfe-esprit-template, a 2026-27 student template. It reproduces the official Word model "Page Garde Rapport Stage (Fr)" as a full-page background with fields placed over it. Files used: `rapport/pages/page-de-garde.tex`, `rapport/figures/esprit/couverture-fond.png`, `quatrieme-fond.png`, `docs/apercu/rapport-garde.png` and `config/infos.tex`.
- https://github.com/AmmamiRiadh/latex_template_pfe_esprit, the English variant (2025-2026). Files: `resources/pdf/Garde-P3.pdf` (front background), `Garde-P2.pdf` (back) and `includes/garde_fin.tex`.

**How the official cover is built:** a full-bleed designed background (PNG or PDF), with the variable text placed at absolute coordinates. It is **not** a typeset layout.

**Background design**
- Light grey gradient.
- A column of red, dark-red, grey and outlined triangles down the left edge.
- A dark-red diagonal ribbon band across the page at about 30% height.
- The ESPRIT wordmark ("esprit", black, with "it" in grey and a red triangle) and the tagline "Se former autrement" at top right.
- A footer row of accreditation logos: UNESCO / UNESCO Chair, CDIO, EUR-ACE "Délivré par CTI", and Conférence des Grandes Écoles.

**Text top to bottom (FR)**

| # | Text | Position and style |
|---|------|--------------------|
| 1 | `2026 – 2027` (academic year) | red `#C1272D`, Arial Bold 24pt, at (198pt, 150pt) |
| 2 | `PROJET DE FIN D'ÉTUDES` | printed in the background, black, large, bold |
| 3 | `DIPLÔME NATIONAL D'INGÉNIEUR` | white text on the dark-red ribbon, printed in the background |
| 4 | `SPÉCIALITÉ :` + value in uppercase, e.g. `INFORMATIQUE` | value in bold 15pt at (312, 340) |
| 5 | Report title | centred, bold 15pt, text width 430pt, at most 3 lines, from (126, 368) |
| 6 | `Réalisé par :` Prénom NOM | 11pt, label bold, at (188, 478) |
| 7 | `Encadré par :` | (188, 531) |
| 8 | `Encadrant ESPRIT :` Mme/M. … | (188, 585) |
| 9 | `Encadrant Entreprise :` M. …, function | (188, 640) |
| 10 | Host-company logo | inside a dotted-outline box centred at (353, 702), height about 1.15 cm |

Coordinates are in pt from the top-left of an A4 page (595 × 842).

**What is not on the cover**
- No "République Tunisienne" or ministry lines.
- No Arabic.
- No jury.
- No "N° d'ordre" or other code.
- No explicit "Année universitaire" label: the year alone sits above the title.

**EN variant** (background `Garde-P3.pdf`)
- `GRADUATION PROJECT`, then `NATIONAL ENGINEERING DEGREE` on the ribbon, then `SPECIALTY :`.
- Fields used in that template: `By:`, `Academic supervisor:` and `Corporate Internship Supervisor:`, plus the year in red and the same dotted logo box.

**Back cover (quatrième de couverture)**
- An official background: a large inverted dark-red triangle with a white mortarboard-and-tie icon, the same dark-red band, and scattered triangles.
- Footer text: `ECOLE SUPÉRIEURE PRIVÉE D'INGÉNIERIE ET DE TECHNOLOGIES` (the EN version reads `ESPRIT SCHOOL OF ENGINEERING`), then `www.esprit.tn - E-mail : contact@esprit.tn`, then `Siège Social : 18 rue de l'Usine - Charguia II - 2035 - Tél. : +216 71 941 541 - Fax. : +216 71 941 889`, then `Annexe : Z.I. Chotrana II - B.P. 160 - 2083 - Pôle Technologique - El Ghazala - Tél. : +216 70 685 685 - Fax. : +216 70 685 454`.
- The résumé and abstract go on the pages before the back cover, not on it.

**Other notes**
- A signed "formulaire de validation de dépôt" page follows the cover.
- Reusability: both repos contain the backgrounds and `esprit.png`/`esprit.svg`. These are school artwork, so the user should drop them in themselves.
- LaTeX approach: a `tikz` overlay on `current page`, `\includegraphics[width=\paperwidth,height=\paperheight]`, then nodes at the coordinates above. Requires XeLaTeX or LuaLaTeX for Arial; TeX Gyre Heros is a substitute.

---

### IT Business School (ITBS Nabeul): VERIFIED (student template)

**Source:** Overleaf "LaTeX PFE Mémoire Template – IT Business School 2024" by Ahmad Ben Taleb, https://www.overleaf.com/latex/templates/latex-pfe-memoire-template-it-business-school-2024/ytpwzyhsnbbr. Compiled PDF: same URL + `.pdf`. Sample year 2023-2024.

**Layout:** plain black on white, centred `titlepage`, `extreport` 12pt.

**Text top to bottom**
1. Tunisian coat of arms (`embleme.jpg`, scale 0.20), centred at the top.
2. Header lines, about 9pt:
   - `République Tunisienne`
   - `Ministère de l'Enseignement Supérieur et de la Recherche Scientifique`
   - `Ecole Supérieure Privée des Technologies de l'Information et de Management de Nabeul`
3. ITBS logo (the black-and-red "it BUSINESS SCHOOL" mark, `logonoir.png`), large and centred.
4. *`Rapport de Projet de Fin d'Etudes soumis afin d'obtenir le`* (italic).
5. **`Diplôme National d'Ingénieur en Business Intelligence`** (bold, large).
6. ***`Réalisé par`***, then the student name in bold small caps at about 14pt.
7. Title between two thin horizontal rules (0.5 × text width), set at 27pt.
8. One line: `Encadrant Académique: M Foulen` (left) and `Encadrant Professionnel: M Foulen` (right, via `\hfill`).
9. ***`Projet de Fin d'Etudes fait à`***, then `Entreprise d'accueil`, then the company logo.
10. **`Année Universitaire 2023-2024`**

**What is not on the cover:** no university line, no jury, no codes, no Arabic, no colour band or frame.

**Back cover (last page):**
- `Abstract`: "The present work is part of a graduation project carried out within the company … in order to obtain the national diploma of engineer at the Ecole Supérieure Privée des Technologies de l'Information et de Management de Nabeul…", followed by `Keywords—`.
- Then `Résumé`: "Ce travail s'inscrit dans le cadre du projet de fin d'études réalisé au sein de … en vue de l'obtention du diplôme national d'ingénieur à l'…", followed by `Mots clés—`.

**Logos:** the template ships `embleme.jpg` and `logonoir.png`. The coat of arms is public; the ITBS logo is a trademark.

---

### ESPRIM (École Supérieure Privée d'Ingénieurs de Monastir, Honoris United Universities): VERIFIED (student template, EN)

**Source:** https://github.com/mootezbourguiba/ESPRIM_PFE_Template_EN_Final_Overleaf (2025/2026). Files: `sections/cover.tex`, `config.tex`, `main.pdf` and `assets/logo-esprim.png`. The template states it is aligned with ASIIN / EUR-ACE expectations.

**Layout:** sober and typeset, black on white, centred.

**Text top to bottom**
1. **`National Engineering Degree`** (bold, large)
2. `Academic year 2025/2026`
3. ESPRIM logo at 0.62 of the text width. The logo is the "esprim" wordmark with "im" in grey and a red flag, the line "ECOLE SUPÉRIEURE PRIVÉE D'INGÉNIEURS DE MONASTIR", a red rule, and "HONORIS UNITED UNIVERSITIES" underneath.
4. `Department …` / `Specialization …`
5. **`Final-Year Engineering Project Report`**, then `Discipline: Data Science`. The suggested disciplines are Data Science, EET (embedded electronics and telecom) and Mechatronics.
6. The EN title in `\Huge` bold and the FR title in italic below it, both between two 0.8pt rules at 0.9 of the text width.
7. A two-column table with bold labels: `Prepared by` / `Host organization` / `Industrial supervisor` / `Academic supervisor` / `Defense date` / `Confidentiality` (Public, Confidential or Redacted academic version).
8. A second table for the **jury on the cover**: `Jury chair`, `Examiner`, `Examiner`.

**What is not on the cover:** no ministry or République lines, no Arabic, no codes.

**Back matter:** an `Abstract` with `Keywords:`, plus an optional French summary with `Mots-clés :`.

**Caveat:** this is one student's template, not a confirmed official ESPRIM model. Wording such as "Prepared by" and the Confidentiality line may be the author's own.

---

### Polytechnique Sousse (École Supérieure Polytechnique Privée de Sousse): INFERRED, from partial text of a 2012 report

**Source:** memoireonline, a génie civil PFE from 2011/2012: https://www.memoireonline.com/06/12/5957/m_Calcul-de-la-stabilite-de-la-digue-en-terre-du-barrage-Tine-et-interpretations-donnees-daucult0.html. The CTI audit report (2024) confirms the national engineering diplomas: https://www.cti-commission.fr/wp-content/uploads/2024/07/polytech_sousse_tunisie_rmad_202406.pdf

**Cover lines recovered (text only, no image)**
- `Rapport de Projet de Fin d'Etudes`
- `du Cycle d'ingénieur en génie civil`
- Title in uppercase
- `Réalisé par :` (two students)
- `Encadré par :` with sub-labels `Ecole :` and `Professionnel :`
- `Travail proposé et réalisé en collaboration avec la :` followed by the host organisation
- `Année Universitaire : 2011/2012`

**Likely but unconfirmed:**
- Header lines République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique, with the school logo.
- "Diplôme National d'Ingénieur en <spécialité>".
- No current (2024+) template was found.

**UPSAT** (Université Privée des Sciences Appliquées et Technologies, the health and paramedical branch), guide at https://upsat.tn/wp-content/uploads/2025/12/Guide-PFE.pdf (Dec 2025). This is VERIFIED as guide text, but no image of the cover was found. The guide says the cover is **supplied by the school** ("C'est votre établissement qui vous la remet") and must contain:
- the name of the ministry and of the school;
- the student's name;
- a title of at most 15 words, including the keywords and the population studied;
- the encadrants' names;
- the année universitaire.

It covers a Licence PFE of 25 to 40 pages in IMRAD structure. Nursing reports add the "Serment de Florence Nightingale" page after the cover.

---

### TEK-UP (Université Privée TEK-UP): INFERRED

**Not found:** no template, report or cover image.

**Found** at https://tek-up.de: the final semester is a PFE of at least 15 weeks worth 30 ECTS. TEK-UP awards the Diplôme National d'Ingénieur in computer science (informatique) and telecom. The student guide is at https://tek-up.de/Student_guide/Students_Guide.pdf; I did not read it for cover rules.

**Recommended generic layout:**
- République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique
- TEK-UP logo
- "Rapport de Projet de Fin d'Études", then "En vue de l'obtention du Diplôme National d'Ingénieur en Informatique / Télécommunications"
- Title between rules
- Réalisé par / Encadrant académique / Encadrant professionnel / company logo
- Année universitaire

---

### SESAME (Université SESAME, Ariana / El Ghazala): INFERRED

**Not found:** no template or cover. GitHub "pfe-sesame" repos contain code only.

**Found:** a private, state-approved engineering and management school that has run engineering programmes since 2011.

**Use the generic Tunisian private-engineering layout** given under TEK-UP above.

---

### MSB / MedTech (South Mediterranean University, SMU; MedTech = Mediterranean Institute of Technology): INFERRED

**Not found:** no cover.

**Found**
- An Overleaf "MedTech internship report template", which follows MedTech guidelines and has a title page, abstract and acknowledgements, was listed around page 756 of Overleaf's "recent" templates, but it could not be located again.
- SMU teaches in English. MedTech's final-year work is a "Capstone Project", sometimes co-supervised by a partner university. MSB is AACSB-accredited.

**Expect:**
- an EN-only cover with the SMU and MedTech (or MSB) logos;
- "Capstone Project Report" / "Final Year Project", "Submitted in partial fulfillment of the requirements for the degree of …";
- "Prepared by", "Supervised by" (academic and industrial);
- "Academic Year".

---

### ULT (Université Libre de Tunis): INFERRED, from partial text

**Source:** memoireonline, a 2006 internship report: http://www.memoireonline.com/11/08/1636/Application-Informatique-dAudit-Comptable-et-FinancierDossier-globale.html. It only confirms "Université Libre de Tunis (U L T) – Maîtrise Informatique Appliquée aux sciences de Gestion", the document type "rapport de stage" and the host firm. The cover lines were not available.

**Use the generic layout.**

---

### ESSECT (École Supérieure des Sciences Économiques et Commerciales de Tunis, public, Université de Tunis): VERIFIED (text, older memoire) / INFERRED (current)

**Source:** memoireonline, a 2009/2010 maîtrise memoire: https://www.memoireonline.com/11/10/4110/m_Impact-des-TIC-dans-lacceleration-de-la-croissance-economique0.html

**Cover lines in order**
1. `La République Tunisienne`
2. `Ministère de l'Enseignement Supérieur de la Recherche Scientifique et de la Technologie`
3. `Université de Tunis`
4. School name and logo (ESSEC Tunis)
5. `Maîtrise : ECONOMIE FINANCIERE ET BANCAIRE`
6. Title in uppercase
7. `Elaboré par` (students), then `Encadré par` (`Mr. …`)
8. `Année universitaire : 2009 / 2010`

There is no jury on the cover.

**Current guide:** "Guide PFE Consolidé 2024" exists at https://essect.rnu.tn/useruploads/files/Guide%20PFE_Consolid%C3%A9_2024.pdf. It returned 404 and HTML when fetched. That guide describes the PFE as an internship report combined with an empirical study.

**For a modern cover:**
- Change the ministry line to "Ministère de l'Enseignement Supérieur et de la Recherche Scientifique".
- Use "Projet de Fin d'Études" and "Licence en …".

---

### IHEC Carthage (Institut des Hautes Études Commerciales de Carthage, public, Université de Carthage): INFERRED (partial)

**Sources**
- memoireonline, a 2008/2009 Licence PFE: https://www.memoireonline.com/07/09/2213/Credit-Scoring-Loctroi-des-Cartes-bancaires-PFE.html
- The 2024-25 student guide: https://ihec.rnu.tn/userfiles/files/Guide-de-lEtudiant-de-lIHEC-Carthage%20(2).pdf. It covers deposit procedures only, with no cover model.
- The academic-integrity / AI charter, which points to a "guide d'élaboration du rapport de stage" on the intranet. That guide is not public.

**Recovered lines (Licence Informatique Appliquée à la Gestion)**
- Title
- `Elaboré par :` (left column) and `Encadré par :` (right column), with names under each
- Year `2008/2009`

The header lines were not captured.

**Expect:**
- République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique / Université de Carthage
- IHEC logo
- "Projet de Fin d'Études" / "Mémoire de fin d'études en vue de l'obtention du diplôme de Licence / Mastère professionnel en …"
- Two-column Elaboré par / Encadré par (académique and professionnel)
- Organisme d'accueil
- Année universitaire

PFE deposit is through the school platform, together with the signed convention de stage and the cahier de stage.

---

### ISG Tunis (Institut Supérieur de Gestion de Tunis, public, Université de Tunis): VERIFIED (required elements, from the official guide) / INFERRED (layout)

**Source:** "GUIDE D'ELABORATION DES PROJETS DE FIN D'ETUDES (PFE) – LICENCE NATIONALE EN SCIENCES DE GESTION ET SCIENCES ECONOMIQUES 2024-2025" on Scribd: https://fr.scribd.com/document/842646307/Guide-PFE-2024-2025-1

**Guide header:**
- MINISTERE DE L'ENSEIGNEMENT SUPERIEUR ET DE LA RECHERCHE SCIENTIFIQUE
- UNIVERSITE DE TUNIS
- Institut Supérieur de Gestion de Tunis

**The cover must contain**
- Nom, prénom
- Intitulé (title of the memoire or project)
- L'encadrant académique, with academic title
- L'encadrant professionnel or maître de stage, with job title
- Nom + logo de l'entreprise d'accueil
- Name and logo of ISG Tunis, mentioning the university and the ministry (from the search snippet of the same guide)

**Other rules**
- The résumé page is optional.
- No jury on the cover.
- No back-cover rule is given.

---

### Université Centrale (Honoris; ISIT / UAS): INFERRED

**Not found:** no cover or template. Use the generic layout.

---

### ESTI / ISTIC, École Polytechnique Centrale, Dauphine Tunis: INFERRED

**Not found:** nothing.
- Dauphine Tunis issues Paris-Dauphine degrees, so expect a French-style memoire cover with the "Université Paris Dauphine – PSL / Dauphine | Tunis" logo and no Tunisian ministry lines. This is unverified.

---

## Cross-school pattern for INFERRED schools

Typeset, centred, black on white, with an optional school-colour rule:

1. `République Tunisienne` / `Ministère de l'Enseignement Supérieur et de la Recherche Scientifique`
   - Private schools often omit these: ESPRIT and ESPRIM do; ITBS keeps them.
   - Public schools add `Université de …`.
   - An Arabic mirror on the right is rare among private schools; none was seen.
2. Logos: university or coat of arms on the left (or centre), school on the right (or centre).
3. Document type: `Rapport de Projet de Fin d'Études` / `Mémoire de fin d'études` / `Rapport de stage`.
4. Diploma: `en vue de l'obtention du Diplôme National d'Ingénieur en …` or `Licence / Mastère professionnel en …`; then `Spécialité :` / `Option :`.
5. Title between two horizontal rules, or in a box.
6. Author: `Réalisé par` (engineering schools) or `Élaboré par` (management schools).
7. Supervisors: `Encadrant académique` / `Encadrant professionnel`; ESPRIT uses `Encadrant ESPRIT` / `Encadrant Entreprise`.
8. Host: `Organisme d'accueil`, with the company logo at the bottom.
9. `Année universitaire 20xx–20xx` at the foot.

**Jury:** on the cover only in the ESPRIM template; not on the ESPRIT, ITBS, ESSECT or IHEC covers.
**Codes:** no N° d'ordre or Réf code seen at any private school.
**Back cover:** where specified, Résumé + Mots clés and Abstract + Keywords; ESPRIT uses a branded graphic back cover.

---

# Part C — ISETs and non-engineering institutions of Tunis, El Manar, Carthage and La Manouba

Collected 2026-12-19. Network conditions were poor: most *.rnu.tn guide PDFs returned 404 or timed out, and Scribd/Studocu showed only paywalled previews or unrelated filler. Unless a section says otherwise, the evidence is user-uploaded student reports (GitHub, SlideShare transcripts, pdfcoffee) and not official canevas files.

Legend: **VERIFIED** means I saw the actual cover text, either extracted from the document or from a SlideShare/pdfcoffee transcript. **INFERRED** means it is derived from guides, search snippets or related institutions.

---

## Key finding: there is no single DGET canevas

- **Evidence against a common DGET page de garde.** The ISET "Guide des PFE, Département Génie des Procédés" (Code GD02-01 / GD01-01, Rév. 00, date d'application 20/04/2015; hosted at https://aceittn.vercel.app/docs/guidepfe.pdf, the ISET is not named in the extractable text) says the page de garde is a **"modèle fourni par le département pour les deux Parcours"**. Its consignes de forme also say "Utiliser le modèle de la page de garde proposé par le département." The ISET Sousse Guide des stages (search snippet) says "Télécharger la page de garde à partir du site de l'ISET". So the template is owned by the ISET or the department, not by the DGET. **VERIFIED (text of the guide)**
- **What the ISETs do share** (VERIFIED across Bizerte 2017/2024, Djerba 2018 and Radès 2016): the header block "Ministère de l'Enseignement Supérieur et de la Recherche Scientifique" / "Direction Générale des Études Technologiques" / "Institut Supérieur des Études Technologiques de <ville>". "République Tunisienne" is usually absent. The diploma is "Licence Appliquée en …", and the cover uses "Élaboré par" (Bizerte, Djerba) or "Réalisé par" (Radès).
- The same guide gives the back-cover rule: "Page de couverture (peut comprendre le résumé 150 mots au maximum)". It also sets a cover page followed by a "Page de titre répétée", 50 pages maximum, Times New Roman 12, 1.5 line spacing, 2 cm margins plus 0.5 cm reliure. **VERIFIED**
- The guide "Guide de stage et rédaction du rapport", Département Technologies de l'Informatique, comité des stages et PFE (https://aceittn.vercel.app/docs/guiderapport2emedetails.pdf, stage de perfectionnement, ISET not named) lists the order of contents: Page de garde → Remerciements → Sommaire → Acronymes → Figures → Tableaux → … It shows no cover model. The footer must carry "le type de stage". **VERIFIED (no cover model)**

---

### ISET Bizerte (Département Génie Électrique) — VERIFIED (2 reports, 2017 and 2024, identical layout)
Sources:
- https://github.com/RAYEN311/Rapport-pfe-iset ("rapport Final.docx", PFE, A.U 2023-2024, soutenu 20/06/2024). I extracted the document.xml text.
- https://pdfcoffee.com/projet-de-fin-d-etudes-pdf-free.html (PFE, soutenu 12/06/2017, A.U 2016-2017).

Cover text, top to bottom (2024 docx, verbatim):
1. Ministère de l'Enseignement Supérieur et de la Recherche Scientifique
2. Direction Générale des Études Technologiques
3. Institut Supérieur des Études Technologiques de Bizerte
4. (department or specialty box: "Électromécanique" in 2024; Département de Génie Électrique in 2017)
5. **Rapport de / Projet de Fin d'études**
6. **En vue de l'obtention de : Licence Appliquée en Génie Électrique**
7. TITLE (in capitals or styled)
8. **Effectué à :** STARZ ELECTRONICS (host organisation; ISET Bizerte in the 2017 report)
9. **Élaboré par :** student name(s) followed by the parcours code in parentheses, e.g. "(AII)"
10. **Encadré par :** Mme X (ISET de Bizerte) / Mr Y (SOCIETE: …)
11. **Soutenu le 20/06/2024 devant la commission composée de :** Président : … / Rapporteur : … / Encadreur : … (the 2017 report has "Membre")
12. **Reference box:** "Référence | Dép. Génie Électrique | A.U 2023-2024 | N° 25-24". In 2017 it read "AII 01.17": an order number per department and year.

- "République Tunisienne" is absent. No Arabic text was found in the docx.
- The **jury is on the cover**.
- Logo: the docx embeds images, but I did not render their placement. Logo placement is NOT verified.
- **Back cover (verified):** Résumé (with "Mots clés :"), then Abstract (with "Keywords:"), and a footer giving the ISET address: "Institut Supérieur des Études Technologiques de Bizerte / BP 65 Menzel Abderrahmane 7035 Bizerte - Tél : 72570601 - Fax : 72572455 - E-mail : ISETBZ@isetbz.rnu.tn". No ملخص.

### ISET Djerba (Département Génie Mécanique, rapport de stage, L1) — VERIFIED (pdfcoffee transcript, A.U 2017/2018)
Source: https://pdfcoffee.com/rapport-de-stagedocx-9-pdf-free.html
1. MINISTERE DE L'ENSEIGNEMENT SUPERIEUR ET DE LA RECHERCHE SCIENTIFIQUE
2. DIRECTION GENERALE DES ETUDES TECHNOLOGIQUES
3. Institut Supérieur des Études Technologiques de Djerba
4. Département : Génie Mécanique
5. RAPPORT DE STAGE
6. Organisme d'accueil : Société EYA
7. Élaboré par : …
8. Encadré par : Mr …
9. Période : du 09/01/2018 au 03/02/2018
10. Année Universitaire : 2017/2018
11. Classe : L1GM11
12. "Validation finale par" … "Réf" … ISET Djerba (a validation/reference box)

The capitalised header style differs from Bizerte. The cover also has a period line, a class code and a validation box.

### ISET Radès (Technologies de l'Informatique, PFE) — VERIFIED (SlideShare transcript, A.U 2015/2016)
Source: https://fr.slideshare.net/slideshow/rapport-stage-pfe/78669270

The transcript gives the elements in this order. Text-box order may not match the visual order.
- "Projet de Fin d'Etudes"
- "Pour l'obtention du : Diplôme de Licence Appliquée en Technologies de l'Information"
- "Réalisé par : …" (2 students)
- "Entreprise d'accueil : LYNA-ICT"
- "Encadré par : Encadreur Entreprise : Mr … / Encadreur ISET Radés : Mme …"
- "Année Universitaire : 2015/2016"
- Ministry line in its pre-2016 wording: "Ministère de l'Enseignement Supérieur, de la Recherche Scientifique et des Technologies de l'Information et de la Communication"
- "Institut Supérieur des Etudes Technologiques de Radés"
- Title

No DGET line appears in the transcript (possibly in a logo image). No jury and no codes. Back cover was not seen.

Other ISET Radès items (search snippets only, INFERRED): a 2023/24 "stage de perfectionnement" at STEG (Scribd 738513164), a "Livret de Stage ISET Rades" (Scribd 204530644), and an Économie-Gestion stage guide at https://aceittn.vercel.app/docs/manuel_stageEco.ppt.pdf, which I did not open.

### ISET Sousse — INFERRED
The "Guide des stages" (https://isetso.rnu.tn/useruploads/files/Guide_Stages_ISET_Sousse%20(1).pdf, which returned 404 when fetched) is headed Ministère / DGET according to the search snippet. It says the page de garde must be **downloaded from the ISET website**. Length limits are about 20 pages for an initiation report and 30 for a perfectionnement report. A Studocu "Rapport de stage – Licence Appliquée en Génie Électrique (ISET Sousse)" exists, but its preview was unusable.

### ISET Le Kef (Technologies de l'Informatique) — INFERRED
"Guide de stage d'initiation" 2017/2018 (https://isetkf.rnu.tn/useruploads/files/Guide%20de%20stage%20d'initiation.pdf, timed out). According to the snippet, it includes a cover model with fields to fill ("sigle et nom de la société …") under the DGET header.

### ISET Siliana — INFERRED
Guide de stage 2019/2020 by the Direction des études et des stages, with the DGET header (snippet only; the PDF returned 404).

### ISET Nabeul — INFERRED
"Recommandations pour la rédaction du rapport de stage de fin d'études" (404). Per the snippet, the page de garde is mandatory, the report is 30–50 pages excluding annexes, and the document specifies reliure, header/footer and heading styles.

### ISET Sfax — INFERRED
Scribd "page de garde licence" (doc 702470603) holds three PFE cover models for the Licence Appliquée at ISET Sfax. The text is not accessible.

### ISET Béja — INFERRED
A "Guide de rédaction du rapport de PFE – GE 08 Version 1" exists on Studocu (unreadable). Per the snippet, the cover must be "claire, sobre et professionnelle".

### ISET Kairouan, Sidi Bouzid, Gafsa, Zaghouan — INFERRED
Search snippets only. A Kairouan initiation cover shows organisme, période and student name. Sidi Bouzid has a "PFE11" template with blanks for diploma, parcours, title and année universitaire. Gafsa and Zaghouan have LASTIC reports (Zaghouan 2018). I opened none of them.

### Other ISETs (Charguia, Gabès, Kasserine, Jendouba, Kélibia, Mahdia, Ksar Hellal, Tozeur, Kébili, Tataouine, Médenine, ISET Com Tunis) — NOT FOUND
I found no cover. One snippet mentions an ISET Médenine Licence Appliquée Génie Mécanique stage guide under the DGET. By the department-template rule above, expect the shared Ministère/DGET/ISET header and "Licence Appliquée en …", with the rest varying. **INFERRED**

---

### ISI — Institut Supérieur d'Informatique (Ariana, Université de Tunis El Manar) — VERIFIED (Licence, A.U 2017/2018)
Source: https://fr.slideshare.net/slideshow/projet-fin-dtude-iwan/98367424
1. MINISTERE DE L'ENSEIGNEMENT SUPERIEUR ET DE LA RECHERCHE SCIENTIFIQUE
2. UNIVERSITE TUNIS EL MANAR
3. INSTITUT SUPERIEUR D'INFORMATIQUE
4. **RAPPORT DE STAGE DE FIN D'ETUDES**
5. **Présenté en vue de l'obtention du / Diplôme National de Licence Appliquée en Sciences et Technologies**
6. **Mention : Informatique**
7. **Spécialité : Administration des Systèmes et Réseaux**
8. Title
9. **Par** <student>
10. **Encadrant professionnel** … / **Encadrant académique** …
11. **Réalisé au sein de** <organisme> (CNSS)
12. **Année universitaire 2017/2018**

- No jury and no code on the cover.
- **Back cover verified:** "تلخيص" (Arabic, not ملخص) + "Résumé:" + "Mots clès:" + "Abstract:" + "Keywords:".
- An ISI engineering report (Scribd 715661631, per snippet) uses "République Tunisienne / Ministère … / Université de Tunis El Manar / Institut Supérieur d'Informatique d'El Manar" with the Ariana address. That variant is INFERRED.
- The AtriOmar repository was **not found**: github.com/AtriOmar has 26 repositories and the visible ones are JS/PHP apps. The GitHub search API returned nothing for "AtriOmar". The repository may be private or renamed.

### FST — Faculté des Sciences de Tunis (Tunis El Manar) — VERIFIED (Licence Fondamentale, A.U 2015-2016)
Source: https://fr.slideshare.net/slideshow/rapport-76316191/76316191
1. République Tunisienne
2. Ministère de l'Enseignement Supérieur, de la Recherche Scientifique et de la Technologie
3. "Université de Tunis" (as printed, though FST belongs to Tunis El Manar: an error in that report)
4. Faculté des Sciences de Tunis
5. Département des Sciences de l'Informatique
6. **RAPPORT / De Projet de Fin d'Etudes**
7. **présenté en vue de l'obtention du / Diplôme de Licence Fondamentale en Informatique**
8. **par** <student>
9. Title
10. **Soutenu le 28 juin 2016** + jury on the cover: **Président**, **Rapporteur** (each with grade and institution)
11. **Encadrants** (with grade and affiliation)
12. Année universitaire 2015-2016

No code on the cover. Back cover not seen. Newer FST reports (2023-2024, Studocu snippets) use "Encadré par" and "Année Universitaire 2023 - 2024" (INFERRED).

### ISAMM — Institut Supérieur des Arts Multimédias de la Manouba — VERIFIED (2 reports, 2016-17 and 2019-20, same layout)
Sources: https://www.slideshare.net/slideshow/rapportpfelicenceisamm/237525931 (2019-2020) and https://pdfcoffee.com/rapport-pfe-crm-pdf-free.html (2016-2017)
1. Ministère de l'Enseignement Supérieur et de la Recherche Scientifique
2. Université de la Manouba
3. Institut Supérieur des Arts Multimédias
4. **MEMOIRE DE PROJET DE FIN D'ETUDES**
5. **Code IM 32** / **Code IM47** (a project code: IM = Informatique & Multimédia plus a number)
6. TITLE (capitals) + subtitle
7. **Réalisé par** <name – 3IM / 3IM3> (with class group)
8. **Encadré par** <name – ISAMM> / <name – company> (affiliation after a dash, so there is no separate organisme line)
9. **Année Universitaire 2019-2020**

No "République", no diploma line, no jury on the cover. A Scribd "Template Rapport ISAMM PFE" (853790745) exists but was not readable.

### ESCE — École Supérieure de Commerce Électronique (Université de la Manouba) — VERIFIED (official-style model by "Hadjouni M.", 2011 upload)
Source: https://www.fichier-pdf.fr/2011/03/15/mise-en-forme-rapport-pfe/mise-en-forme-rapport-pfe.pdf. I extracted the PDF text.
1. Top: **Réf: ……** / **AU: …. / …** / **Soutenu à la session de: (MAI OU JUIN)**
2. Université de la Manouba
3. ECOLE SUPERIEURE DE COMMERCE ELECTRONIQUE
4. **Rapport De Projet de Fin d'Etudes**
5. **Présenté en vue de l'obtention du Diplôme de Licence Appliquée en ……**
6. **Par:** Nom 1 / Nom 2
7. **Sujet:** Titre
8. **Organisme d'accueil:**
9. **Encadré par:** ESCE: … / Entreprise: … ("Ne pas mettre si vous n'avez pas d'encadreur en entreprise")

Rules: "La couverture doit correspondre [à] la page de garde … Le fond de la couverture doit être blanc", and "La couverture et la page de titre doivent être présentées de manière identique."

### ESCT — École Supérieure de Commerce de Tunis (Manouba) — INFERRED
"Guide de stage LA+MP" exists at https://www.esct.rnu.tn/userfiles/files/Guide%20de%20stage%20LA%2BMP.pdf (timed out). No cover seen.

### ISCAE (Manouba) — NOT FOUND
No cover found. The closest sibling is the ESCE model above.

### ESSTT (Université de Tunis) — NOT FOUND (snippet only)
A snippet mentions an ESSTT "Licence Fondamentale en Informatique" report, which I did not open.

### ISEAH — INFERRED
ISEAH Mahdia's "GIDE PFE ISEAHM 2025-2026" (https://iseahm.rnu.tn/userfiles/files/GIDE%20PFE%20ISEAHM%202025-2026.pdf, timed out) reportedly has a French cover-page annex. It belongs to the DGET network, not to the Tunis universities.

### ISBST, ISTMT, ISLT, FSB Bizerte, ISSAT Mateur, IPEIT — NOT FOUND
- No cover found for ISBST, ISTMT, ISLT, FSB Bizerte or ISSAT Mateur.
- IPEIT is a preparatory institute and awards no licence, so no PFE cover is expected. INFERRED.

---

## Cross-cutting patterns (from the VERIFIED covers)
- University-run institutions (ISI, FST, ISAMM, ESCE) put the **Université** line after the Ministère line. ISETs put **Direction Générale des Études Technologiques** there instead.
- "République Tunisienne" appears only on some covers (FST, the ISI engineering variant). It is absent from ISET Bizerte, Djerba, Radès, ISAMM and the ISI licence cover.
- Diploma wording:
  - ISET: "Licence Appliquée en <domaine>"
  - ISI: "Diplôme National de Licence Appliquée en Sciences et Technologies, Mention …, Spécialité …"
  - FST: "Diplôme de Licence Fondamentale en …"
  - ESCE: "Diplôme de Licence Appliquée en …"
  - ISAMM: no diploma line
- Codes on the cover:
  - ISET Bizerte: "Référence Dép./A.U/N°"
  - ISET Djerba: "Réf" and "Classe"
  - ISAMM: "Code IMnn"
  - ESCE: "Réf/AU"
  - None on the ISI or FST covers
- Jury on the cover: ISET Bizerte and FST, yes. ISI, ISAMM, ESCE and ISET Radès, no.
- Back cover: Résumé/Abstract (ISET Bizerte). Arabic "تلخيص" + Résumé + Abstract (ISI). The ISET guide allows a 150-word résumé on the "page de couverture".

---

# Part D — Regional public institutions (Sfax, Sousse, Monastir, Kairouan, Gabès, Gafsa, Jendouba, Zitouna, UVT)

Research date: 2026-12-19. Engineering schools (ENIS, ENET'Com counts as one here too, ENISo, ENIM, ENIG, ENIB, ...) are covered elsewhere. ENET'Com is included below because the brief listed it under Université de Sfax.

Status legend:
- **VERIFIED**: I saw the actual cover, either as text plus a rendered image or as the institution's own .docx/.pdf template.
- **PARTIAL**: I saw cover text but not the image.
- **INFERRED**: only a guide's list of required elements, a link title, or nothing at all.

A general pattern holds across the verified covers. The institutional block sits at the top: `République Tunisienne` / `Ministère de l'Enseignement Supérieur et de la Recherche Scientifique` / `Université de X` / institution. Next come the document type, then "présenté en vue de l'obtention du diplôme de …", the specialty, the author, the title (usually set between rules or in a shaded box), the jury or supervisors, and finally `Année universitaire`. Covers are in French. Arabic appears only in the institution's name (ISITCom) or inside the logo.

---

## Université de Sfax

### ENET'Com Sfax (École Nationale d'Électronique et des Télécommunications de Sfax): VERIFIED
- Sources: Overleaf "Enet'Com Sfax LaTeX template" by Nizar Tenzekhti, 2019-08-08 (https://www.overleaf.com/latex/templates/enetcom-template/kmgfwggdmvgy, compiled PDF viewed). The English variant is by Sarah Ouerghemmi, 2023-07-12 (https://www.overleaf.com/latex/templates/enetcom-report-template-en/bxdbxhvcwxsk). Both are student-made templates and are not official.
- Layout: a header band in 3 columns, all in small font.
  - Left column, centred: `République Tunisienne` / `Ministère de l'Enseignement Supérieur` / `et de la Recherche Scientifique`, then a short double rule, `Université de Sfax`, another double rule, `École nationale d'électronique` / `et des télécommunications de Sfax`.
  - Centre column: the ENET'COM logo (blue/red wordmark with the Arabic and French school name).
  - Right column: **`Ingénieur en :`** / `Génie Systèmes Électroniques` / `et Communication`; **`Option :`** / `Systèmes Embarqués`; **`N° d'ordre :`** `GEC-aaa-0-00-00`.
- Body, centred:
  - `MEMOIRE` (very large, serif, not bold)
  - *`présenté à`* (italic, small)
  - **`L'École Nationale d'Électronique et des Télécommunications de Sfax`**
  - *`en vue de l'obtention du`*
  - **`Diplôme National d'Ingénieur en :`** / **`Génie Systèmes Électroniques et Communication`**
  - **`Option :`** / **`Systèmes Embarqués`**
  - *`par`*
  - **`Prénom NOM`** (large)
- Title: a thick+thin double rule above and below **`TITRE DU PROJET`** (bold caps).
- Jury: `Soutenu le jj/mm/aaaa, devant la commission d'examen :`, then a two-column list:
  - `M. Prénom Nom` – `Président`
  - `Mme. …` – `Rapporteur`
  - `M. …` – `Encadrant`
  - `Mme. …` – `Encadrant`
  - `Mme. …` – `Responsable Entreprise`
- No company logo, no année universitaire line, no frame, no colour except the logo.
- EN version: `Republic of Tunisia / Ministry of Higher Education and Scientific Research / University of Sfax / National School of Electronics and Telecommunications of Sfax`; `Engineer in :`; `Ordre Nb: GEC-aaa-0-00-00`; `Dissertation` / `Presented at` / … / `in order to obtain the` / `National Engineering Diploma in :` / `by` / `Presented on: dd/mm/yyyy, before the jury of commission:`; roles `President / Reporter / Supervisor / Entreprise Manager`.
- Back cover (last page), verified:
  - `TITRE DU PROJET` (bold, small caps), then `Prénom NOM` between double rules.
  - **`Résumé :`** (underlined) with text, then `Mots clés :`.
  - **`Abstract :`** with text, then `Key-words :`.
  - `تلخيص:` (right-aligned Arabic), then `الكلمات المفاتيح:`.

### FSS (Faculté des Sciences de Sfax): VERIFIED (student template, English master's version)
- Source: Overleaf "Faculty of Sciences of Sfax (FSS) Report Template" by Montasser Akermi, about 2022–2024 (https://www.overleaf.com/latex/templates/faculty-of-sciences-of-sfax-report-template/rxfdchjjtnmk, compiled PDF viewed).
- Header, 3 columns:
  - Left: `Republic of Tunisia` / `Ministry of Higher Education and` / `Scientific Research`; blank line; `University of Sfax` / `Faculty of Sciences of Sfax`.
  - Centre: the round FSS seal logo (gold/green, Arabic + "FACULTY OF SCIENCES OF SFAX").
  - Right: `Computer Science and Communication` / `Department`; blank line; **`Master's Thesis`** / `Research Master in Computer Science`.
- Body, centred:
  - `MASTER'S THESIS` (large small-caps)
  - *`Submitted to`*
  - `Faculty of Sciences of Sfax` / `Computer Science and Communication Department`
  - *`In partial fulfillment of the requirements for the degree of`*
  - `RESEARCH MASTER IN COMPUTER SCIENCE` (small caps)
  - *`By`*
  - **`Author Name`**
- Title: a thick double rule above and below `THESIS TITLE` (large small-caps).
- Jury, two columns: `Mr. President's Name` – `President`; `Ms. Reviewer's Name` – `Reviewer`; `Mr. Supervisor's Name` – `Supervisor`.
- Bottom: `July 2020`. No frame, no colour.
- French equivalent (INFERRED, same structure as ENET'Com): `République Tunisienne / Ministère… / Université de Sfax / Faculté des Sciences de Sfax`; `MÉMOIRE DE MASTÈRE` / `présenté à` / `en vue de l'obtention du diplôme de Mastère de Recherche en …` / `par` / title / `Soutenu le … devant le jury composé de`.

### ISBS (Institut Supérieur de Biotechnologie de Sfax): VERIFIED (2012 PDFs and 2016 .doc)
- Sources: http://www.isbs.rnu.tn/useruploads/files/pg-licence-17mai2012.pdf and `pg-master17mai2012.pdf` (both rendered), plus `page de garde PFE_ISBS 2016.doc` (text extracted) from http://www.isbs.rnu.tn/fra/articles/664/page-de-garde-pfe_isbs-2016. Download list: http://www.isbs.rnu.tn/fra/articles/116/documents-de-stage-et-memoire-fin-d-etude, which also has a guide at `/useruploads/files/guide-redaction-rapport-stage-17mai2012.pdf`.
- 2012 layout:
  - Top-left (bold serif, small): `Ministère de l'Enseignement Supérieur et de la` / `Recherche Scientifique` / `Université de Sfax`.
  - Top-right: the ISBS logo (green/orange DNA helix) with green text `Institut Supérieur de Biotechnologie de Sfax`.
  - Body centred, Garamond-like serif:
    - **`Mémoire de Fin d'Etudes`** (licence) or **`Mémoire`** (master)
    - *`présenté en vue de l'obtention de la`* (or *`du`*)
    - **`Licence Appliquée en Biotechnologies`** or **`Master Professionnel`**, in large brown/rust colour (~#A0522D)
    - *`Parcours:`* or *`Spécialité:`*
    - *`Par:`*
    - *`Titre`*
  - Bottom-left: **`Soutenu le ………., devant la commission de jury composé de :`**, then dotted names with `Président` / `Examinateur` / `Encadreur`.
  - Bottom-right: **`Année Universitaire: 2011-2012`** in blue-grey.
  - No frame.
- 2016 .doc text, in order:
  - `Projet de Fin d'Etudes` / `en vue de l'obtention du` / `Diplôme en Licence Appliquée en …` / `Parcours …`
  - `Elaboré par …` / `Organisme d'accueil …`
  - `Soutenu le …` / `Devant le jury composé de` / `Président` / `Examinateur` / `Encadreur`
  - `Année Universitaire : 2015/2016` / `Numéro d'ordre : ****`
  - Header text boxes: `Institut Supérieur de Biotechnologie de Sfax` / `Université de Sfax` / `Ministère de l'Enseignement Supérieur et de la Recherche Scientifique` / `ISBS` / `Titre du mémoire`.
- So from 2016: "Elaboré par", "Organisme d'accueil" and "Numéro d'ordre" were added.

### ISIMS (Institut Supérieur d'Informatique et de Multimédia de Sfax): PARTIAL (2010 report text)
- Source: memoireonline, Emna Guermazi, 2010 (https://www.memoireonline.com/04/11/4453/m_Application-web-pour-la-gestion-de-la-bibliotheque0.html). The header lines were not visible there.
- Cover text seen:
  - `Mémoire de fin d'études pour l'obtention du diplôme universitaire` / `d'Ingénieur en Informatique, Techniques Web et Multimédia`
  - title
  - `Soutenu le 11 Juin 2010 devant le Jury composé de :`
  - `M. … : Président` / `M. … : Rapporteur` / `M. … : Encadreur` / `M. … : Encadreur`
  - `Réalisé par : Emna GUERMAZI`
- Assume the standard Sfax header (République / Ministère / Université de Sfax / ISIMS logo). No current official template was found; isimsf.rnu.tn links nothing.

### IHEC Sfax: INFERRED
- Evidence: an article "Page de garde (3ème Année Licence Appliquée)" was posted on 31 May 2021 (https://ihecsf.rnu.tn/fra/articles/3287/…). The attachment is JS-rendered and could not be retrieved.
- Assume the generic business-school pattern: `Rapport de stage / Projet de fin d'études` / `présenté en vue de l'obtention de la Licence Appliquée en …` / `Élaboré par` / `Encadré par` / `Organisme d'accueil` / `Année universitaire`.

### FSEG Sfax, ISGI Sfax: INFERRED
- Nothing found online. fsegs.rnu.tn has no PFE links. Use the generic Sfax pattern.

---

## Université de Sousse

### ISITCom (Institut Supérieur d'Informatique et des Technologies de Communication, Hammam Sousse): VERIFIED (official .docx, 2024 and 2025)
- Sources, linked from https://isitcom.rnu.tn/fra/pages/331/Stages (rendered via Word and viewed):
  - `/useruploads/files/stage/2024-2025/Page de Garde Licence 2025 {IOT|Multimedia|telecom}.docx`
  - `/useruploads/files/stage/Stage 2023-2024/Page de Garde DNI 2024.docx` (engineering)
  - 2022 versions at https://isitcom.rnu.tn/fra/articles/1278/page-de-garde--sfe-
- **Licence 2025**, all centred:
  - **`INSTITUT SUPERIEUR D'INFORMATIQUE`** / **`ET DES TECHNOLOGIES DE COMMUNICATION DE SOUSSE`** (Times, bold caps, 14 pt)
  - ISITCom logo (blue "iSiT" with an orbit and "m")
  - `المعهد العالي للإعلامية وتكنولوجيات الاتصال بسوسة` (Arabic, 16 pt bold)
  - **`Rapport de stage de fin d'études`** (Arial, 22 pt bold)
  - `Présenté en vue de l'obtention du diplôme de Licence en Ingénierie des Systèmes Informatiques (Computer Engineering)` (Arial 13.5)
  - `Spécialité : Systèmes Embarqués et Internet des Objets`
  - Telecom variant: `…Licence en Technologies de l'Information et de la Communication` / `Spécialité : Télécommunications`
  - Title: dotted lines inside a light lavender/blue-grey shaded box (~#DCE3F2), full width, bold.
  - **`Réalisé par :`** / `…………`
  - Left-aligned, bold: `Encadrant académique : M. / Mme` and `Encadrant professionnel : M. / Mme`
  - `Société d'accueil` (centred)
  - **`Année universitaire : 2024/2025`** (Times, 16 pt bold), then a thin blue rule.
  - Footer (10 pt): `Institut Supérieur d'Informatique et des Technologies de Communication de Sousse` **`ISITCom`** / `Tél/Fax : +216 73 37 15 71 / +216 73 36 44 11`
  - No ministry or university lines; no jury on the cover.
- **DNI (ingénieur) 2024**:
  - Adds a first line `MINISTERE DE L'ENSEIGNEMENT SUPERIEUR ET DE LA RECHERCHE SCIENTIFIQUE` / `UNIVERSITE DE SOUSSE` (small bold caps).
  - `INSTITUT SUPERIEUR D'INFORMATIQUE` / `ET DES TECHNOLOGIES DE COMMUNICATION`, then the Arabic name, then a larger logo.
  - `Rapport de stage de fin d'études` / `Présenté en vue de l'obtention du Diplôme National d'Ingénieur` / `Spécialité : Téléinformatique` / `Réalisé Par` / dots.
  - Title: dotted line inside a white box with a dark-blue (#1F4E79) border and a blue top bar.
  - `Encadrant professionnel : M. / Mme` and `Encadrant académique : M. / Mme` (two columns), then `Réalisé au sein de` / `Société d'accueil` / `Année universitaire : 2023/2024`, then a rule and the same footer.
- Form rules ("Template Rapport PFE 2024", `/useruploads/files/stage/Stage 2023-2024/Template Rapport2024(conseils+ critères).pdf`):
  - Times New Roman 12, single spacing, 2.5 cm margins.
  - Numbering starts at the introduction générale, bottom-left.
  - Cover, title page, dedication, acknowledgements and table of contents are not numbered.
  - The running header carries the part or chapter title.
  - The first page of the signed plagiarism report must be submitted with the report.

### ESSTHS (École Supérieure des Sciences et de la Technologie de Hammam Sousse): INFERRED
- Sources: "Guide & page de garde PFE 2020-2021" (https://essths.rnu.tn/public/actualite/347, an SPA, so the file could not be retrieved). Guide "VIP-DOC-01-00 Guide de stage (Licence)" (https://essths.rnu.tn/storage/app/public/Avis2024/janvier/VIP-DOC-01-00-Guide-de-stage-(Licence).pdf; now returns HTML).
- From the guide snippet, the cover must present the établissement, diplôme, intitulé du sujet, nom/prénom of the student(s), names of the encadrants, and année universitaire.
- The "VIP-DOC" code suggests an ISO-style controlled template.

### ISSAT Sousse, IHEC Sousse, FSEG Sousse, ISG Sousse: INFERRED
- IHEC Sousse publishes only a "Procédure administrative des stages obligatoires 2022" (https://ihecso.rnu.tn/userfiles/files/Procédure administrative des stages obligatoires 2022 final (2).pdf), not a cover.
- issatso.rnu.tn returned an almost empty page.
- An ISSAT Sousse PFE exists on electronique-mixte.fr, but the download timed out.

---

## Université de Monastir

### ISBM (Institut Supérieur de Biotechnologie de Monastir): INFERRED (guide lists elements; the annex model is not in the PDF)
- Source: guide (https://isbm.rnu.tn/storage/app/public/posts/October2023/CNTwq9cJevS4BgXjDrJA.pdf, Oct 2023).
- "Page de garde (voir modèle en annexe)": heavy card paper with a transparent plastic cover.
- Required elements, in order:
  - Nom de l'Université + logo
  - Nom de l'Établissement + logo
  - Nom de la Licence et du Parcours
  - Nature du document and année de soutenance: `Rapport de Stage`
  - Nom de l'entreprise (logo if any)
  - Nom et prénom de l'étudiant
  - Nom et prénom des encadrants
- Back cover: `Résumé ou Abstract (Dos du mémoire)`, at most 250 words, plus 4–5 mots-clés.
- Body: Times New Roman 12, spacing 1.5, A4, bound.

### ISIMM (Institut Supérieur d'Informatique et de Mathématiques de Monastir): INFERRED
- The site is JS-rendered. isimm.rnu.tn/public/guide is empty to fetchers. Archives are at /public/pfe; forms at /public/formulaires.
- A search snippet (pdfcoffee, unverified) describes an ISIMM cover as `République Tunisienne` / `Ministère de l'Enseignement Supérieur et de la Recherche Scientifique` / `Université de Monastir` / `Institut Supérieur d'Informatique et de Mathématiques de Monastir`, then `Mémoire de Projet de Fin d'Etudes`.

### FSM (Faculté des Sciences de Monastir): INFERRED
- The page https://fsm.rnu.tn/fra/pages/73/Stages-&-PFE exists but exposes no files.

---

## Université de Kairouan

### ISIG Kairouan, ISMAI, FSEG Kairouan, ISAM Kairouan: INFERRED
- Nothing retrievable. isigk.rnu.tn only has "recrutement-stages-pfe". A Scribd "Rapport de Projet de Fin d'Études ISIGK" (licence appliquée in accounting) exists (https://fr.scribd.com/document/510153624/Stagext), but its cover is not exposed.
- Out of scope, but seen: an ISET Kairouan TI template. It has a 4-logo header band (ISET logo, Tunisian coat of arms, Arabic DGET/ISET name, a "Processus stages" logo), blue vertical margin rules and a blue footer band. Text: `Mémoire de projet de fin d'études` / `Présenté en vue de l'obtention du diplôme de Licence Appliquée en …` / `Réalisé par :` / `Encadrant (s) :` / `Travail proposé et réalisé en collaboration avec` / `Sigle et nom de l'établissement d'accueil` / `Année universitaire : 20../20..`. Use it only as a regional reference.

---

## Université de Gabès

### ISIMG (Institut Supérieur d'Informatique et de Multimédia de Gabès): INFERRED
- Evidence: the article "Pages des gardes pour les rapports PFE en licences" (http://www.isimg.rnu.tn/fra/articles/105/…) lists separate covers per department (DII, DIM, DMW), each in an **Interne** and an **Externe** version (2012-2013). The internal version is for a project done in the institute's lab; the external one adds the organisme d'accueil. Files were not retrievable.

### FSG Gabès, ISG Gabès (ISGG): INFERRED
- ISG Gabès announced a "Page de garde 2025" in its news; the file was not retrieved.
- ISGI Gabès (ISGIS, Sfax-side) guide snippet: the cover shows the project title, the students' names, the date, the organisme's name and logo, and the encadrants' names, and the full cover is "téléchargée à partir des comptes des étudiants".

---

## Université de Gafsa

### ISSAT Gafsa (Institut Supérieur des Sciences Appliquées et de Technologie de Gafsa): VERIFIED (official .docx, 2025)
- Source: `PAGE DE GARDE OFFICIELLE 2025 ISSATGF.docx` (http://www.issatgf.rnu.tn/useruploads/files/2025/…, rendered). It is linked from https://issatgf.rnu.tn/fra/pages/891/stages_pfe, together with `Mentions et spécialités 2025.docx` and a writing guide `Guide de rédaction_Issat_Gafsa (5).doc`.
- One file holds 3 pages: Licence, Mastère Recherche, Mastère Professionnel.
- Header in 3 columns, small font (Amasis MT Pro 9 pt):
  - Left: `République Tunisienne` / `Ministère de l'Enseignement Supérieur et de la recherche scientifique`, short grey rule, `Université de Gafsa` / `Institut Supérieur des Sciences Appliquées et de la Technologie de Gafsa`.
  - Centre: the ISSAT GAFSA logo with the ISO 9001:2015 badge below it.
  - Right: `Cycle de Formation en LICENCE` (or `en Mastère Recherche` / `en Mastère professionnel`) / `dans la discipline ……`, short rule, then **`PFE`** (or **`Mémoire de MASTERE`**) and **`N°d'ordre: 2025 – TIC`** (code per department/discipline; `ME`, `ESC` in the master versions).
- A blue horizontal rule spans the page.
- Body:
  - **`Projet de fin d'études`** (licence) or **`MEMOIRE`** (master), large serif bold
  - ***`Présenté à`***
  - `L'Institut Supérieur des Sciences Appliquées et de Technologie de Gafsa`
  - **`Département : …`** (Arial Black)
  - ***`En vue de l'obtention du diplôme de`***
  - **`LICENCE NATIONALE`** / **`Mastère DE RECHERCHE`** / **`Mastère PROFESSIONNEL`** (Arial Black, 20 pt)
  - **`Mention : ……`** / **`Spécialité : ……`** (serif 16 pt bold)
  - ***`Par :`*** / dots
- Title: a double rule above and below **`Titre ……`** (26 pt master, 16 pt licence).
- Jury: ***`Soutenu le … /…./ 2025, devant le jury composé de :`***, then `M. ……` – `Président` / `M. ……` – `Rapporteur` / `M. ……` – `Encadrant`.
- Bottom: **`A.U : 2024 – 2025`**.
- The docx has page borders defined (pgBorders); they were barely visible in the render.

### FSGF (Faculté des Sciences de Gafsa): INFERRED
- The guide (https://fsgf.rnu.tn/useruploads/files/Guide de rédaction de mémoire de  PFE.pdf) is blocked: TLS chain error for WebFetch and a CloudWAF 418 for curl.
- The search snippet says the cover "doit être conforme au modèle DE-PFE-2023 disponible auprès du Département de Filière technologique". So there is a coded departmental template, DE-PFE-2023.

---

## Université de Jendouba

### ISIKef, FSJEG Jendouba, ISLAIB Béja, ISSAT: INFERRED
- ISLAIB Béja has a "Documents Etudiants" page (http://www.islaib.rnu.tn/Fr/documents-etudiants_11_716) reported to hold licence and master PFE covers per discipline. It returned an empty page to curl.
- Nothing found for ISIKef or FSJEG.

---

## Université Zitouna: INFERRED
- Nothing found. Expect Arabic-first covers (Zitouna teaches mostly in Arabic): `الجمهورية التونسية` / `وزارة التعليم العالي والبحث العلمي` / `جامعة الزيتونة` / institute / `مذكرة …` / `إعداد الطالب` / `إشراف الأستاذ` / `السنة الجامعية`.

## UVT (Université Virtuelle de Tunis): PARTIAL
- Source: SlideShare, Aïda Sfar, MPMP, 2015 (https://fr.slideshare.net/slideshow/wbs-iso9001/239888656). Header lines were not visible.
- Cover elements seen:
  - **`RAPPORT DE STAGE DE FIN D'ETUDES`**
  - submitted for the `Mastère Professionnel en Management des Projets (MPMP)`
  - `Présenté par : Aïda SFAR`
  - `Soutenu le 22/12/2015`
  - jury: `Président`, `Encadrant universitaire`, `Rapporteur`, `Encadrant professionnel` (the company supervisor sits in the jury)
  - `Année universitaire : 2015 / 2016`
  - title
- No official template found.

---

## Practical defaults for an AI reproducing regional covers
1. Top block, left-aligned or in a 3-column header: `République Tunisienne` / `Ministère de l'Enseignement Supérieur et de la Recherche Scientifique` / `Université de <ville>` / `<Institution>`, with the institution logo centred or at right. Engineering and FSS/Gafsa style puts the diploma, option and N° d'ordre in the right column.
2. Document type in large type, chosen by level:
   - `Mémoire` / `MEMOIRE` (engineering, master)
   - `Projet de fin d'études` (licence)
   - `Rapport de stage de fin d'études` (ISITCom)
   - `Mémoire de Fin d'Etudes` (ISBS)
3. `présenté à <institution>` (optional), then `en vue de l'obtention du diplôme de` + `Licence Nationale` / `Licence Appliquée en …` / `Mastère de Recherche|Professionnel` / `Diplôme National d'Ingénieur`. Then `Mention :` + `Spécialité :` (LMD 2025 wording) or `Parcours :` / `Option :`.
4. Author line: `par` / `Par :` / `Réalisé par :` / `Élaboré par`.
5. Title between double rules (ENET'Com, FSS, ISSAT Gafsa) or in a shaded or bordered box (ISITCom).
6. Either the jury (`Soutenu le …, devant le jury composé de :` with Président / Rapporteur (or Examinateur) / Encadrant) for master and engineering, or encadrants plus `Société d'accueil` for licence (ISITCom).
7. Bottom: `Année universitaire : 20xx/20xx` or `A.U : 20xx – 20xx`.
8. Back cover where specified: Résumé + Mots clés / Abstract + Key-words / تلخيص + الكلمات المفاتيح (ENET'Com, ISBM).

---

# Part E — Generic Tunisian cover (skeleton with variable slots)

The skeleton below is the intersection of every VERIFIED cover. A slot in `[]` is optional, and `{}` is a value to fill in. The order is top to bottom.

```
┌───────────────────────────────────────────────────────────────────────────┐
│ {LOGO_LEFT}            [République Tunisienne]               {LOGO_RIGHT} │  header band
│   (university or      Ministère de l'Enseignement Supérieur  (school; or  │  (9–11 pt, centred,
│    school, or         et de la Recherche Scientifique        AR mirror    │   school name bold)
│    coat of arms)      [Direction Générale des Études          block)      │
│                        Technologiques]   ← ISETs only                     │
│                       Université {de X}                                   │
│                       {École / Institut …}                                │
│                       [Département {…}]          [{CODE}: N° d'ordre/Réf] │  code box at top-right
│ ───────────────────────────────────────────────────────────────────────── │  rule (optional colour)
│                    {DOC_TYPE}                                             │  20–28 pt
│     {DIPLOMA_INTRO} {DIPLOMA}                                             │
│                [Mention : {…}] / Spécialité|Option|Filière|Parcours : {…} │
│ ═════════════════════════════════════════════════════════════════════════ │
│                    {TITLE}                                                │  18–27 pt, bold,
│ ═════════════════════════════════════════════════════════════════════════ │  between 2 rules / in a box
│              {AUTHOR_LABEL} : {Prénom NOM} [, {Prénom NOM}]               │
│              [Né(e) le … à …]   ← ENIM only                               │
│      {HOST_LABEL} : {Organisme}   + {HOST_LOGO}                           │
│ [Soutenu(e) le {date} devant le jury composé de :]                        │
│    Président(e)       : {…}                                               │
│    Rapporteur         : {…}   (= Reviewer / Examinateur / Membre)         │
│    Encadrant(e) académique   : {…} ({school})                             │
│    Encadrant(e) professionnel(le) : {…} ({company})                       │
│ [ else, without a jury:  Encadré par : {…} / Encadrant(s) : {…} ]         │
│                Année universitaire : {20xx} – {20xx+1}                    │  sometimes "A.U :"
└───────────────────────────────────────────────────────────────────────────┘
```

**Values for each slot, as observed**
- **DOC_TYPE**
  - "Rapport de Projet de Fin d'Études" (ESSAI, ITBS, SUP'COM, ENSIT, ISET Bizerte, ESCE)
  - "Mémoire de Projet de Fin d'Études" (ENISo, ENIG, ENIB, ISAMM, ISET Kairouan)
  - "Projet de Fin d'Études" (ESPRIT, FST, ISET Radès)
  - "Rapport de stage de fin d'études" (ISI licence, ISITCom)
  - "Rapport de stage professionnel" (ISAMS)
  - "Mémoire de Mastère …" (ISSAT Gafsa, ISBS)
  - EN: "Graduation Project", "Capstone Final Report", "Final Year Project Report", "End of studies project"
- **DIPLOMA_INTRO**
  - "Présenté en vue de l'obtention du"
  - "soumis afin d'obtenir le"
  - "Présenté à l'École … pour obtenir le" or "… en vue de l'obtention du" (ENIB, ENIG, ENIS)
  - "pour l'obtention du"
  - EN: "To obtain the", "In partial fulfillment of the requirements for the", "Presented to obtain the degree of", "Submitted for the award of"
- **DIPLOMA**
  - "Diplôme National d'Ingénieur en {discipline}"
  - "Diplôme National de Licence (Appliquée|Fondamentale) en {domaine}" (ISI: "… en Sciences et Technologies, Mention : Informatique")
  - "Diplôme de Mastère (Professionnel|de Recherche) en …"
  - Before the LMD reform: "diplôme d'Ingénieur en …" without "National"
- **AUTHOR_LABEL**
  - "Réalisé par" (most common)
  - "Élaboré par" (ISETs, ESSECT, IHEC, ISBS)
  - "Présenté par" (INSAT EN, ENICarthage, ISSAT Gafsa)
  - "Par" (EPMT, ISI, FST, ESCE)
  - EN: "Presented by", "Submitted by", "By", "Authors"
- **Supervisor labels**
  - "Encadrant académique / Encadrant professionnel"
  - "Encadrant ESPRIT / Encadrant Entreprise"
  - "Encadrant ENSIT"
  - "Encadreur ISET / Encadreur Entreprise" (ISETs say "Encadreur")
  - "Encadrant universitaire" (ISAMS)
  - "Encadrant(s) :" (SUP'COM, ISET Kairouan)
  - EN: "Supervisor at the Company / Supervisor at INSAT", "Academic / Industrial Supervisor", "Company Supervisor / ENIT Supervisor"
- **HOST_LABEL**
  - "Organisme d'accueil"
  - "Entreprise d'accueil"
  - "Projet de Fin d'Études fait à" (ESSAI, ITBS)
  - "Réalisé au sein de" (EPMT, ISI)
  - "Travail proposé et réalisé en collaboration avec" (SUP'COM, ISET Kairouan)
  - "Effectué à" (ISET Bizerte)
  - EN: "Hosted By", "Host Company"
- **Jury role words**
  - Président(e)
  - Rapporteur (Reviewer)
  - Examinateur / Membre
  - Encadrant(e)(s)
  - Co-President (ENIT EN only)
- **Year format**: the forms below all occur. Pick one per school.
  - "Année universitaire : 2025-2026"
  - "Année Universitaire 2025 – 2026"
  - "A.U : 2024 – 2025"
  - "AU : 2009-2010" (at the top)
  - "University year : 2025 / 2026"
- **Codes** (where present they sit at the top-right or in a box):
  - "N° d'ordre :" / "Réf :" / "Code :"
  - Formats seen: `{dept}-{yy}-{nn}`, `{yyyy}/{dept}-{nnn}`, `I{yy}-{nn}`, `{yyyy} – {dept}`, `IM{nn}`
- **Arabic**
  - Mirrored header blocks: الجمهورية التونسية / وزارة التعليم العالي والبحث العلمي / جامعة … / المعهد العالي… / المدرسة الوطنية للمهندسين ب…
  - These appear on ENICarthage, ISET Kairouan and ISITCom (institution name) and on SUP'COM letterhead.
  - Most other covers are French only.
- **Colours and frames**
  - Most covers are black on white, with at most one accent colour (blue in most cases).
  - Seen:
    - full-page thin frame (ENIT, ESIP)
    - shaded or bordered title box (ISITCom)
    - navy bands (ENIM)
    - full graphic background (ESPRIT)
    - purple double rule (ENIS)
    - brown/blue-grey text (ISBS)
  - Guides require a white, "cartonnée" cover (ISAMS, ESCE).

**Back cover (4e de couverture) skeleton**
- [same header, or the school address footer]
- [Title in Arabic] **ملخص**: text, then **الكلمات المفاتيح** (or الكلمات المفتاحية)
- [Title in French] **Résumé**: 150–250 words, then **Mots clés** (3–6)
- [Title in English] **Abstract**, then **Keywords**
- [Host information box: company name and address] (INSAT "Corporate Information")
- If space is short, Résumé and Abstract may move to the back of the title page.

**LaTeX implementation notes**
- **Layout**: use `titlepage`, `\thispagestyle{empty}` and `geometry` with `margin=2cm` for the cover only.
- **Header**: build it as a 3-column `tabularx`: `{L}{X}{R}` with logos at `height=2.2cm`.
- **Title**: put it between `\rule{\linewidth}{0.8pt}` lines, or use `tcolorbox` for boxed variants.
- **Jury**: use a 2-column `tabular` with right-aligned names and left-aligned roles (INSAT, ESSAI), or "Rôle : Nom".
- **Backgrounds**: for ESPRIT-style covers, use `eso-pic` or `tikz` `remember picture, overlay` with absolute coordinates.
- **Arabic**: requires XeLaTeX or LuaLaTeX with `polyglossia` or `babel` [arabic] and Amiri or Noto Naskh Arabic, set right-to-left.
- **Missing logos**: keep a `\IfFileExists` fallback so a missing logo leaves a blank slot. Logos are trademarks, so load user-supplied files and do not bundle them.
- **Reusable logo files found**:
  - INSAT: `assets/Logos/insat.png` (ahmedsilinii repo)
  - ESSAI repo: coat of arms `embleme.jpg`, `universite-carthage.jpg`, `logo-essai.jpg`
  - ESPRIT: `esprit.png/svg` and the background PNGs (zied-snoussi repo)
  - ESPRIM: logo (mootezbourguiba repo)
  - Logos inside the ENIT, ENIS, ENET'Com, ITBS and FSS Overleaf projects
  - ENIM: logo inside its title-page PDF
  - Official Word models: ISITCom, ISSAT Gafsa and ISBS (school sites)
- **Prior art**: github.com/sinfoo/PFA-Designer (an agent skill with a single generic `cover.tex` and a `meta.tex` slot file). It does not model per-school differences.

---

# Part F — Summary table

| Institution | Verified? | Source (year) | Distinctive features |
|---|---|---|---|
| ENIT (UTM) | VERIFIED (EN, ICT dept) | Overleaf enit-tic-report-template (2025) | Full-page frame; UTM logo left, ENIT right; "Capstone Final Report"; host logo; 5-row jury incl. Co-President |
| ENSI (UMA) | INFERRED | none found | Generic ingénieur skeleton; "Diplôme National d'Ingénieur en Informatique" |
| INSAT (UCAR) | VERIFIED (EN + back) | github ahmedsilinii (2026) | Word→PDF cover; seal left, UCAR right; "Hosted By" logo; trilingual back cover with Corporate Information box |
| SUP'COM (UCAR) | PARTIAL (text) | memoireonline (2013) | "Cycle de formation des ingénieurs en Télécommunications"; "Thème :"; "Travail proposé et réalisé en collaboration avec"; no jury |
| EPT (UCAR) | INFERRED | none found | Generic ingénieur skeleton |
| ENIS (US) | VERIFIED (EN template) | Overleaf ENIS report (≈2015) | 3-column header; form code ST-EN07/00; "Serial N: 2015/DIMA-033"; purple double rule |
| ENISo (USo) | PARTIAL (text) | pdfcoffee rapport-pfe-14 (2010) | "Réf : p27", "AU" at top; "Mémoire de PFE"; jury with affiliations |
| ENIM (UM) | VERIFIED (EN) | github SKCH-GE (2026) | Navy hatched and solid bands; "Born on … in Monastir"; "N° :" box; year in bottom band |
| ENIG (UG) | PARTIAL (text) | pdfcoffee LTE (2013) | "N° d'ordre" box; "Présenté à l'ENIG en vue de…"; "commission d'examen"; no year line |
| ENICarthage (UCAR) | VERIFIED (header, PFA) | freelances.tn PFA (2023) | Trilingual banner FR / logo / AR; blue rules around title |
| ENSIT (UT) | PARTIAL (text + back) | pdfcoffee oumayma-pfe (2016) | "Réf : Ing-GI-2016-13"; "Encadrant ENSIT"; back cover Résumé/Abstract/ملخص |
| ENIB (UCAR) | PARTIAL (text) | pdfcoffee dhia-gi2019 (2019) | "N° I19-15"; header lines separated by `***`; two academic supervisors |
| ENIGA (UGf) | INFERRED | eniga.rnu.tn topic lists only | Southern ENI pattern with N° d'ordre |
| ENIKairouan | INFERRED | none found | n/a |
| ESSAI (UCAR) | VERIFIED (LaTeX source) | github inestej (2018) | Coat of arms on top; UCAR and ESSAI logos stacked; "soumis afin d'obtenir le"; "PFE fait à"; jury table; no year |
| ENET'Com (US) | VERIFIED (student template) | Overleaf Tenzekhti 2019 / Ouerghemmi 2023 | FR + EN; back cover Résumé/Abstract/تلخيص |
| FSS Sfax | VERIFIED (student, EN master) | Overleaf Akermi (≈2023) | Research master variant |
| ISBS Sfax | VERIFIED (official) | isbs.rnu.tn PDFs 2012, .doc 2016 | Brown diploma line, blue-grey year; "Numéro d'ordre"; "Elaboré par" |
| ISIMS Sfax | PARTIAL | memoireonline (2010) | Header not visible |
| IHEC Sfax | INFERRED | ihecsf article (JS-rendered) | Official LA cover exists, not retrieved |
| ISITCom (USo) | VERIFIED (official .docx) | isitcom.rnu.tn (2024, 2025) | Licence: no ministry line, no jury, shaded title box, phone footer; DNI: dark-blue bordered box |
| ESSTHS, ISSAT/IHEC/FSEG/ISG Sousse | INFERRED | snippets only | n/a |
| ISBM, ISIMM, FSM (UM) | INFERRED | ISBM guide lists elements | Résumé required on back cover (ISBM) |
| ISSAT Gafsa | VERIFIED (official .docx) | issatgf.rnu.tn (2025) | 3 variants (LN, MR, MP); ISO 9001 badge; "N°d'ordre: 2025 – TIC"; double rules; jury on cover; "A.U :" |
| FSGF Gafsa | INFERRED | guide blocked (WAF) | Must follow departmental model "DE-PFE-2023" |
| ISAMS Siliana (UJ) | VERIFIED (official guide) | isamsl.rnu.tn (2025/26) | UJ and ISAMS logos only; "Période du stage"; host sector; white "cartonnée" cover |
| ISIKef, FSJEG, ISLAIB (UJ) | INFERRED | n/a | n/a |
| ISIMG, FSG, ISG Gabès | INFERRED | department pages, files not retrieved | Internal and external variants (ISIMG) |
| ISIG / ISMAI / FSEG / ISAM Kairouan | INFERRED | n/a | n/a |
| Zitouna | INFERRED | none | Arabic-first cover assumed |
| UVT | PARTIAL | slideshare MPMP (2015) | Mastère professionnel |
| ISET Kairouan | VERIFIED (model) | Google-Docs export (2020s) | FR / coat of arms / AR header; "PROCESSUS STAGES & PFE" logo; blue band; "Mémoire de projet de fin d'études" |
| ISET Bizerte | VERIFIED (2 reports) | github RAYEN311 (2024), pdfcoffee (2017) | "Référence / Dép. / A.U / N°" box; "Effectué à"; jury; ISET address footer |
| ISET Djerba | VERIFIED (stage) | pdfcoffee (2018) | "Validation finale par / Réf" box; "Période"; "Classe" |
| ISET Radès | VERIFIED (text) | slideshare (2016) | "Encadreur Entreprise / Encadreur ISET Radés"; no jury |
| Other ISETs (≈20) | INFERRED / NOT FOUND | guides 404 | Common header: Ministère / DGET / ISET de X; models are per department |
| ISI Ariana (UTM) | VERIFIED (text, licence) | slideshare (2018) | "Mention : Informatique"; "Réalisé au sein de"; تلخيص/Résumé/Abstract |
| FST (UTM) | VERIFIED (text, LF) | slideshare (2016) | Jury (Président, Rapporteur) on licence cover |
| ISAMM (UMA) | VERIFIED (2 reports) | slideshare (2020), pdfcoffee (2017) | "Code IM47"; no diploma line, no jury |
| ESCE (UMA) | VERIFIED (model) | fichier-pdf.fr (2011) | "Réf / AU / Soutenu à la session de"; cover must equal the title page; white |
| ESCT, ISCAE, ESSTT, ISBST, ISTMT, ISLT, FSB, ISSAT Mateur, ISEAH | INFERRED / NOT FOUND | guides timed out | n/a |
| ESPRIT (private) | VERIFIED | github zied-snoussi (2026-27), AmmamiRiadh (EN) | Full graphic background (grey gradient, red triangles, ribbon); year in #C1272D; no ministry, no jury; graphic back cover |
| ITBS Nabeul (private) | VERIFIED (student template) | Overleaf Ben Taleb (2024) | ESSAI-like; "Encadrant Académique / Professionnel" on one line |
| ESPRIM / Honoris (private) | VERIFIED (student, EN) | github mootezbourguiba (2026) | Jury on cover |
| EPMT / UMLT (private) | PARTIAL (text) | slideshare (2018) | "Encadrant académique et professionnel"; "Réalisé au sein de" |
| ESIP Gafsa (private) | VERIFIED (official) | esip.tn accreditation appendix (2022) | Frame; "Ref : 2022/N°"; state-approval number; green school name; condensed display title |
| Polytechnique Sousse (private) | PARTIAL | memoireonline (2012) | n/a |
| UPSAT (private) | VERIFIED (elements) | upsat.tn Guide-PFE (Dec 2025) | Cover supplied by the school |
| ESSECT (UT) | PARTIAL (2010 text) | memoireonline | "Elaboré par / Encadré par" |
| IHEC Carthage | PARTIAL | memoireonline (2009) | "Elaboré par / Encadré par" columns |
| ISG Tunis | VERIFIED (elements) | Scribd official guide (2024-25) | Layout not seen |
| TEK-UP, SESAME, MSB/MedTech, Univ. Centrale, ESTI, EPC, Dauphine, ULT | INFERRED | n/a | Generic private pattern + agrément N° |

**Count**
- 37 institutions have a primary source (official model or guide, template, or real report). Of these:
  - about 25 are VERIFIED, with the full cover seen
  - about 12 are PARTIAL or list required elements only
- About 60 more are INFERRED or NOT FOUND, including most ISETs and most faculties outside the engineering and IT schools.
