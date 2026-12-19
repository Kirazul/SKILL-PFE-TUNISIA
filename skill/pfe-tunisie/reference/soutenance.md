# The defence (soutenance): grids, format, slides, jury questions

Source: `sources/09-guides-communautaires.md` (grids [R] read in full; the URLs are there).

## What actually counts (official grids)
| School | Breakdown |
|---|---|
| **ESIP** (engineering) | Final PFE grade = **0.3 rapporteur + 0.4 defence + 0.3 supervisors**. Defence /20: presentation 2, oral expression 2, **ability to engage in discussion 4**, context 2, problem statement 2, **solution design 4**, implementation and tests 2, mastery of theory 2 |
| **ISGIS** (fiche ID.FO19 v03, 04/09/2026) | encadrant /6 (assiduité, réalisation, autonomie) · rapporteur /6 (contenu, rédaction, apport) · présentation /8 (exposé, oral, pertinence des réponses) = /20 ; validation sous réserve de corrections en 15 jours ; le rapporteur peut refuser 48 h avant (rapport motivé) ; corps ≤ 60 pages |
| **ISEAHM** (licence) | report 9 + oral and discussion 9 + communication with the supervisor 2 |
| **SUP'COM** | report quality (structure, clarity, rigour) · oral (clarity, command of the subject, synthesis) · relevance of results, approach, prototype · answers · **consistency between objectives and results** |

Takeaway: the defence weighs ≥ 40 %, and the discussion plus the design are the heaviest criteria. The report is graded by the rapporteur, about 25–30 %.

Jury composition differs:
- SUP'COM: supervisors are **excluded** from the jury.
- ISGIS: the supervisor is **mandatory**; if absent, the defence is postponed.
- ESPRIT, ESIP, ENIT: supervisors sit on the jury.

Jury roles are therefore per-school data, never hard-coded.

## Format
- Talk length:
  - licence: 10–15 min (ISEAHM 10 min, ≤ 45 min in total)
  - ISET: 15–20 min + about 15 min of questions
  - engineering: 15–20 min; total slot SUP'COM 30–60 min, ENIT 75 min
- **15–20 slides**, about one per minute.

## Slide plan (6 sources agree)
1. Title (logos, title, names, supervisors, year)
2. Outline
3. Context + host organisation (≤ 1–2 slides)
4. Problem (understood within the first 2 minutes) + objectives
5. Existing solutions / state of the art + **justified choice** (comparison table)
6. Methodology
7. Design (diagrams)
8. Implementation + demo
9. **Tests and results with figures**
10. Conclusion: objectives achieved, limits, perspectives
11. Thank-you slide
12. **Backup slides with prepared answers after « Merci »**

## Slide rules
- Same titles, terms and numbers as the report.
- One idea per slide; at most 6 lines of 6 words; figures rather than text.
- Titles 32–44 pt, body ≥ 20–28 pt; 2–3 colours, high contrast, no all-caps.
- Slides numbered; no transitions; **no source code**.
- Live demo plus a **backup video**, tested on the room's computer.
- Spend most of the time on **your own work and results** (6–8 min out of 15–20).

## Typical jury questions (prepare an answer for each, drawn from the report)
1. Why this topic? What is **your personal contribution**?
2. Why this methodology, technology or architecture rather than the alternatives? What comparison did you make?
3. What are the limits of your work?
4. What would you do differently?
5. What was the hardest part, and how did you solve it?
6. Where do these figures and data come from, and over what period?
7. Do the results meet the initial objectives?
8. Define a concept you used.
9. Is the solution deployed and applicable (cost, timeline)?
10. Which tests did you run, and with what results?

Questions by field:
- IT: security, load, why Scrum, ML baseline vs model, overfitting.
- Mechanical / civil: standards, safety factors, FEA assumptions (mesh, boundary conditions), prototype validation.
- Telecom: dimensioning assumptions and KPIs.
- Management: hypotheses, sample, feasibility.

Answering: thank the jury, rephrase the question, answer in 2–3 sentences, stop. Never interrupt. « Je ne sais pas, mais je chercherais ainsi… » beats improvising.

## Timeline and documents
- Before starting: tripartite agreement (convention de stage) signed; subject description form.
- During the internship: supervision follow-up sheet (fiche de suivi), internship journal.
- Before submission:
  - report signed by both supervisors, with the company stamp
  - plagiarism report under the school's threshold (ESPRIT < 18 %)
  - internship certificate
  - authorisation to defend
- After the defence: corrections **within 15 days** (ISGIS), validated by the jury president, then the final digital submission.

## What the skill does for the defence (on request)
- Generates `soutenance/` from the same facts as the report:
  - Beamer slides with tnpfe colours, following the plan above;
  - a speaker script (timed notes);
  - backup slides;
  - the 10 questions above answered **from the report's content** (with page references).
- Runs a **mock jury**. Three roles each give a mark against the school's grid:
  - president (rigour, consistency)
  - rapporteur (has read everything, hunts for inconsistencies)
  - company supervisor (value, deployment)
- Reports the weakest page and the five most likely questions.
