# Rules shared by Tunisian report guides, and where they differ

Sources: `sources/01-school-guides.md`, which gives the source of every rule. Tags: [P] the school's own document, [P-tpl] a published template, [S] second-hand.

Key fact: **none of the big engineering schools publishes a formatting guide.** The available guides copy each other in two families:
- **Family A**: ISGIS, ISET Nabeul, ESIP.
- **Family B**: ESSTS, EPI.
So the most reliable approach is one base profile plus overrides for each school.

## Common profile (the `tnpfe` class defaults)
| Item | Value | Class setting |
|---|---|---|
| Paper | A4, printed on one side only | built in |
| Font | Times 12 pt (TeX Gyre Termes) | built in |
| Line spacing | 1.5 (exceptions: ESPRIT 1.15, ENET'Com double, ISITCom single) | `interligne` |
| Alignment | justified | built in |
| Margins | 2.5 cm (variant: 2 cm + 0.5 cm binding margin, used by ISETs, ESIP, ISEAHM) | `marge-*`, `reliure` |
| Headings | decimal numbering 1. / 1.1 / 1.1.1, at most 3 levels, Times 16/14/12 bold | built in, `chapitre-numeros` |
| Never | a heading at the bottom of a page; underlining; « je » or « on »; a 1.1 without a 1.2 | `needspace` + lint |
| Front-matter order | cover → (validation page) → dedications → acknowledgements → abstract → table of contents → list of figures → list of tables → abbreviations | `pages/liminaires.tex` (generated) |
| Page numbering | cover not numbered; front matter in roman numerals; arabic numbering from the **Introduction générale**; number at the bottom | `\debutpreliminaires`, `\introductiongenerale`, `numero-page` |
| Body | Introduction générale (1–2 pages: context, problem, objectives, plan; no results) → 3 to 5 balanced chapters, each with an introduction and a conclusion → Conclusion générale + perspectives → Bibliographie + Netographie → Annexes A, B, C | template |
| Abstract | about 150 words (150–250 at EPI), 5 to 7 keywords, plus an English abstract | `pages/resumes.tex` |
| Back cover | abstract in Arabic + French + English with keywords (INSAT, ISEAHZ, ISET Zaghouan, FST, ENET'Com, ENSIT) | `\quatriemecouverture`, `dos-ordre` |
| Captions | **table caption above, figure caption below**, numbered by chapter (Tableau 2.1), always cited in the text by number, never « ci-dessus » | `legende-*`, lint |
| Equations | numbered (2.1) on the right, followed by a key to the symbols (« avec : ») | `avec` environment |
| Citations | [1] in order of first appearance (engineering schools, Family A); IEEE style | `\pfebiblio{numerique}` |
| Web sources | full URL + consultation date; avoid Wikipedia | `@online` + `urldate`, lint |

## Differences between schools (all set in the profile)
| Parameter | Values seen |
|---|---|
| Page limit for the body | ≤ 20 (ESSTS) · ≤ 30 (ISET Nabeul) · 30–50 (ISET Béja) · 35–45 (ISEAHM) · ≈ 40 (ESPRIT) · ≤ 50 (Université de Tunis, gestion) · 50–60 (ISEAHZ) · ≈ 60 (ISGIS, FSGF) · 50–80 (ISET Kairouan) · ≤ 70 (ESIP, ENIT) |
| Page-number position | bottom right (ISET Nabeul, ESIP) · bottom centre (ENIT) · bottom left (ISITCom) · x/N (ESPRIT) |
| Running header | chapter title (ISET Zaghouan, EPI) · thesis title + author (ESSTS) · none |
| Chapter numbering | arabic « Chapitre 2 / 2.1 » (ISET Zaghouan forbids roman numerals) · roman « Chapitre I / I.1 » (INSAT Sfaxi template) |
| Bibliography style | numeric (engineering) · APA (ISEAHZ, Université de Tunis gestion) · Harvard (ISG Tunis) · AFNOR Z 44-005 (ISET Zaghouan) · author-year (ESSTS, ESSAI) |
| Abstracts | front only · back only (ISEAHZ, ISET Zaghouan) · **both**, the inside one longer (INSAT) · last pages with the Arabic one last (FST) |
| Validation page | INSAT, ENIT (PFE), ESPRIT, ENSI (signature + stamp), ENIS (jury president signs the final copy), FST (non-plagiarism charter + fiche de synthèse) |
| Jury on the cover | engineering schools: yes; ISIMG: **forbidden** on the deposited copy; licence: usually no |

## Plagiarism (similarity report required before deposit is authorised)
| Institution | Threshold |
|---|---|
| SUP'COM | **10 %** (Compilatio + Turnitin); a favourable report is bound into every copy |
| ISEFC (master) | 10 % |
| DGET / ISET, ISEFC (licence) | 15 % (excluding bibliography) |
| ISEAHZ, ESC Sfax, ISLAI, ISGIS (master), ISEAH Kef (master) | 20 % |
| ISEAH Kef (licence), MIT | 25 % |
| ISGIS (licence) | 30 % |
| ENIT | Compilatio / PlagPrevent, threshold not published |

National legal basis: **décret n° 2008-2422 du 23 juin 2008**.

AI detection: Compilatio and Turnitin now also flag AI-generated text. Hence `reference/redaction.md` and the requirement that every figure and fact be real.

## Deposit
SUP'COM: 5 paper copies + PDF + abstract as a Word file · ESEN: 4 copies + unprotected PDF on ePFE · ISEAHM: 4 + CD · ISEAHZ: 3 · ISGIS: 2 + online upload · ISIMG: 1 + CD, with no jury names · ENIS: final copy signed by the jury president · a corrected version is usually due about 15 days after the defence.
