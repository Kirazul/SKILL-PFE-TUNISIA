# Génie civil (bâtiment, ouvrages d'art, géotechnique, routes)

Evidence: ENIT GC 2008–09, ISSAT Gabès 2017, ISET Médenine 2017, ENIG 2016, the ISET Gafsa project guide. Full detail is in `sources/03-…`.

## Reinforced-concrete building (the canonical shape)
1. **Présentation du projet**: location, site plan, architectural description level by level, stakeholders (client, architect, engineering office, inspection body).
2. **Conception structurale**: from the architect's plans to the **plan de coffrage**:
   - grid lines and columns (hidden in walls where possible), spans
   - choice of floor: **corps creux 16+5 / 19+6 / 25+5** vs solid slab vs ribbed slab
   - expansion joints
   - problems met and solutions adopted
3. **Caractéristiques des matériaux et hypothèses de calcul** per **BAEL 91 mod. 99** (still the Tunisian default; Eurocode 2 in recent reports):
   - concrete fc28, ft28, fbu, σbc; steel Fe400/FeE235
   - γb = 1,5, γs = 1,15; θ, η
   - cracking class (fissuration peu préjudiciable / préjudiciable); concrete cover
   - σsol taken from the **geotechnical report**
4. **Évaluation des charges**: G per floor type (kN/m²), partitions, parapets; Q per **NF P06-001**; wind per **NV65** (Tunisian regions I–III) if needed.
5. **Prédimensionnement**: L/16–L/22 rules, Br formula for columns.
6. **Modélisation**: **Arche Ossature** (the Tunisian default) / Robot / CBS (ETABS is rare) and the **descente de charges**.
7. **Hand calculation of the elements**, one section each:
   - rib; continuous beam (méthode forfaitaire / **Caquot**); solid slab (Lx/Ly)
   - column (buckling, λ); **isolated footing** (strut-and-tie method); tie beam
   - staircase, parapet, shear wall, and depending on the project: curved beam, vault, raft, retaining wall
8. Variants:
   - bracing / wind study
   - steel structure (purlins, trusses, bracing, connections; Eurocode 3, CM66 in older reports)
   - geotechnics / deep foundations (NF P94-110 pressuremeter, Fascicule 62 titre V)
   - thermal study (**RTEBNT**)
   - fire safety
9. **Métré / estimation** (`metre` table: N° | désignation | U | qté | P.U. | P.T.): concrete m³, steel kg, formwork m², total cost.
10. Annexes: **plans de coffrage** of every level (fondations + étages) at **1/50 or 1/100**, **plans de ferraillage** / reinforcement schedule (at least one level), Arche/Robot calculation notes, geotechnical report.

ISET Gafsa guide, mandatory: a calculation note for one characteristic element with a **comparison between hand calculation and software**.

## Ouvrages d'art (ENIT): *inferred*
Fascicule 61 titre II loads (A(l), Bc, Bt, Br, Mc120); SETRA guides (PSI-DA, PRAD); Fascicule 62 titre V for foundations; ST1 / Robot / CSiBridge.

## Notation and presentation
- Units used in BAEL formulas: **MN, MN·m, MPa, m**. Loads in kN/m² or daN/m². Steel areas in **cm²**, followed by the bar choice: « Soit 3HA12 (A = 3,39 cm²) ».
- Each check closes the calculation: `\verif{τ_u = 0,82 MPa ≤ τ̄_u = 3,33 MPa}{pas de risque de cisaillement}`.
- Repeated elements get a results table (`ferraillage`). Only one element per family is calculated in full by hand.
- Load combinations: **ELU 1,35G + 1,5Q**, ELS G + Q.

## LaTeX
`\usepackage{stanli}` (structural load diagrams) · `pgfplots` (moment/shear diagrams) · `pdfpages` + `landscape` for the plans · `siunitx` (kN/m², MPa, daN).

## Field-specific jury criticisms
Material constants inconsistent with their own formula (E_i28 = 55 000 MPa instead of ≈ 32 164 MPa); σsol given two different values in one report; no hand-vs-software comparison; plans unreadable or out of scale; no cost estimate.
