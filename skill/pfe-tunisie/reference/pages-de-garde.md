# Pages de garde: how they work and how to set them up

Source: `sources/05-pages-de-garde.md`, which covers 67 institutions (37 with a primary source) and gives the exact text of each cover.

## What the research found
1. **There is no national model.** Each school, often each department, issues its own Word file. Even the ISETs have no common DGET model; their guides say the model is « fourni par le département ».
2. **The skeleton is shared** (top to bottom): official header → document type → diploma line → speciality → **title** → author(s) → supervisors → host organisation → jury (engineering degrees) → année universitaire.
3. **Schools differ in five ways**, and each one maps to a key:
   - **block order** → `garde-blocs`. Examples: ENIS puts the author before the title, INSAT after it; ESSAI has no year line.
   - **exact wording**:
     - author label → `label-auteurs`: « Réalisé par » (most schools), « Élaboré par » (ISET, management schools), « Présenté par » (INSAT, ISSAT Gafsa), « Par » (ISI, FST, ESCE)
     - supervisors → `label-enc-acad` / `label-enc-pro`: « Encadrant ESPRIT », « Encadreur ISET », « Encadrant ENSIT »
     - host → `label-organisme`: « Organisme d'accueil », « Réalisé au sein de », « Travail proposé et réalisé en collaboration avec », « Effectué à », « Projet de Fin d'Études fait à »
     - jury → `label-soutenu` / `label-jury`: « devant le jury composé de », « devant la commission d'examen »
     - year → `label-annee`: « Année universitaire », « A.U », « AU »
   - **header style** → `garde-entete`:
     - `logos`: university logo | text | school logo (the most common)
     - `bilingue`: FR | logo | AR (ENICarthage, ISET Kairouan, SUP'COM)
     - `troiscolonnes`: official text | logo | diploma + code (ENIS, ENET'Com, ISSAT Gafsa, FSS)
     - `embleme`: coat of arms at the top (ESSAI, ITBS, ISITCom)
     - `texte`: text only (humanities)
     - The ISETs use `garde-dget=oui` with `garde-republique=non` (Ministère / DGET / ISET de X).
   - **codes** → `code`, `label-code`, `garde-code-position`:
     - ENIS « N° d'ordre : 2015/DIMA-033 »
     - ENIB « N° I19-15 »
     - ENSIT « Réf : Ing-GI-2016-13 »
     - ISSAT Gafsa « N° d'ordre : 2025 – TIC »
     - ISAMM « Code : IM47 »
     - ENSI « 2020/II3/29 »
     - ISET Bizerte « Référence … N° 25-24 »
     - ESIP « Ref : 2022/N°… »
   - **decoration**:
     - `garde-cadre` (`simple`: ENIT, ESIP)
     - `garde-bandes` (ENIM: navy bands with the year at the bottom)
     - `garde-titre`: `filets`, `doublefilet` (ENIS, ENET'Com, ISSAT Gafsa), `ombre` (ISITCom licence, lavender), `barre` (ISITCom DNI), `encadre`, `bande`
     - full-page graphic background → `page-de-garde=esprit` plus `images/logos/esprit-fond.png`, which the school supplies

## Decision rule (apply in this order)
1. **The student has the department's official Word/PDF model**:
   - Export it to PDF after filling it in Word.
   - In `projet.json`, set `"surcharges": {"page-de-garde": "pdf", "page-de-garde-pdf": "images/garde.pdf"}`.
   - The result is exact by construction. This is what INSAT and ESPRIT students do, and ISGIS and ESEN even generate the cover from the student portal.
2. **Status `verifie`**: the profile reproduces the real cover. Show the preview and have the student compare it with a validated report from their department.
3. **Status `partiel` / `deduit`**:
   - Generate the profile, then say clearly: « je n'ai pas trouvé de modèle public pour ton département ».
   - Ask for a photo or PDF of a cover validated in the last 2–3 years and adjust the keys (`surcharges`) to match it line by line.
4. **Never** invent a code (N° d'ordre / Réf). Leave it empty and make it `\afaire{}` if the school assigns one; it is usually handed out at deposit.

## Logos
- The coat of arms of Tunisia is public: `pfe.py logos` downloads it.
- University, school and company logos belong to their owners. The student places them in `images/logos/` (`universite.png`, `etablissement.png`, `organisme.png`), taking them from the school website or the department's Word model.
- Until then, a dashed frame labelled « Logo … » holds the exact spot, so the cover always compiles.
- Some logo files are public in student repositories (INSAT, ESSAI). `pfe.py logos` fetches them when they are listed in `ecoles.json`.

## English covers (`langue = en`)
Wording observed:
- Document type: « Graduation Project » (INSAT), « Capstone Final Report » (ENIT), « Graduation Project Report » (ENIS), « End of studies project » (ESIP)
- Diploma line: « To obtain the » / « In partial fulfillment of the requirements for the » / « Presented to obtain the degree of »
- Diploma: « National Engineering Diploma in … »
- Author: « Presented by / Submitted by / By »
- Supervisors: « Academic supervisor / Company supervisor » (« Supervisor at the Company / Supervisor at INSAT »)
- Host: « Hosted by / Host Company »
- Jury: « Defended on … in front of a jury composed of: President, Reviewer, … »
- Year: « Academic Year / University year »

`pfe.py init` switches the labels to English automatically when `"langue": "en"`.

## Back cover (4e de couverture)
- Default: an Arabic, French and English abstract, each with its keywords. `dos-ordre` sets the order (INSAT: `ar,fr,en`).
- Each block is preceded by the title in that language (`titre-ar`, `titre`, `titre-en`).
- Optional host details at the bottom (INSAT « Corporate Information »).
- The school address (`dos-pied`) at the bottom, as at ISET Bizerte and ESPRIT.
