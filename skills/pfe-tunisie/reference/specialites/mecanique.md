# Génie mécanique, électromécanique, mécatronique, énergétique, procédés, textile

Evidence: ENIT GM 2020 (SOTUVER), ISET Nabeul/Kairouan/Radès, Polytech Intl, FSS Sfax, ENIM title lists, the ISET Kairouan/Médenine guides. Full detail is in `sources/03-reports-mecanique-civil-industriel.md`.

## Conception mécanique / électromécanique (the most common shape)
1. **Présentation de l'entreprise et cadre du projet**: fiche signalétique, organigramme, produits; manufacturing process (synoptique); existing installation + critique; problématique; travail demandé; planning (Gantt).
2. **Étude bibliographique / état de l'art**: machine families, competing products, sometimes a **market-price table**.
3. **Analyse fonctionnelle**
   - Besoin: **bête à cornes** (`\betecornes`) plus its validation (« Pourquoi le besoin existe-t-il ? Qu'est-ce qui pourrait le faire disparaître ? »).
   - Analyse externe: **diagramme pieuvre** (`\pieuvre`), for each life-cycle phase if relevant.
   - Fonctions de service FP/FC: **tri croisé**, then a hierarchy histogram (`pgfplots` bars).
   - **CdCF** (`cdcf` table: fonction | critère | niveau | flexibilité F0–F3), per NF X50-151.
   - Analyse interne: **SADT A-0** (`\sadt`) and **FAST** (`fast` environment), first descriptive, then creative.
4. **Recherche et choix des solutions**: for each technical function, 2–4 principles (sketches), then a **matrice de décision** (`matricedecision`; criteria weighted K = 1…5, scores 0–3, Σ K×note, winning column highlighted with `\choix`), then a summary table of the retained solutions.
5. **Conception détaillée**: CAD model (SolidWorks, sometimes CATIA), exploded views, kinematic diagram.
6. **Dimensionnement**, one structure per component (see the equation rule below):
   - PFS and RDM: flexion, cisaillement, **flambement d'Euler**, von Mises, safety factor *s*
   - transmissions: gears (module per Lewis), belts, keys (DIN 6885 / NF E22-177), bearings (L10h life)
   - jacks: F = p·S, rod diameter, stroke taken from the catalogue
   - motor / motoréducteur: power, torque, speed
   - **catalogue references** for each choice (SKF, FESTO, SMC, Parker, INA…)
7. **Simulation numérique (éléments finis)**: SolidWorks Simulation (ISET) or ANSYS/Abaqus (ENIT, ENIM). Show the mesh with its **convergence**, the boundary conditions, the von Mises map, the displacement and the safety factor, and **compare with the hand calculation**.
8. **[Electromechanical] Partie commande**: GRAFCET (system view → operative part → control part; see `electrique.md`), PLC choice, sensors, pneumatic diagram (FluidSIM image) and electrical diagram.
9. **Étude économique**: bill of materials with prices in DT (`nomenclature`), machining cost, cycle time, productivity gain, **temps de retour**.
10. **Dossier technique** (annex): drawing of the assembly + bill of materials + definition drawings (dimensions, tolerances ISO 286 / ISO 2768, title block per ISO 7200). Insert them with `\includepdf[landscape]`.

## Énergétique (sizing, audit, thermal, refrigeration, PV)
Entreprise/site + energy problem (bills, tariffs) → generalities (thermodynamic cycles) → **base data** (Tunisian climate, ANME/RTEBNT zones, hypotheses) → **bilan thermique/frigorifique/énergétique** (gains through walls, air renewal, occupants, lighting, products; +10–15 % margin) → **sizing** (heat exchanger by NUT/DTLM, compressor, boiler, ducts and pipes with pressure losses) → simulation (TRNSYS, EES, Carrier HAP, CoolPack, Fluent) → regulation/supervision → **technico-economic study** (investment, savings in DT/year and toe, TRB, NPV/IRR, CO₂ avoided) → annexes (datasheets, P&ID). Cite the ANME audit specifications and RTEBNT. For PV, see `electrique.md`.

## Génie des procédés / chimique (ENIG; hosts GCT, SIAPE, STIR, ICF): *inferred, low evidence*
Plant presentation + **process description with a PFD** and the chemical reactions (`mhchem`: `\ce{...}`, with ΔH) → problem (yield, consumption, emissions, capacity) → bibliography (unit operations, thermodynamics, kinetics) → **material balances** (basis of calculation, stream tables) and **energy balances** → unit diagnosis (measured vs design values, efficiency, fouling Rf) → **sizing** (shell-and-tube exchanger per Kern, column per McCabe-Thiele, pump HMT/NPSH, pipe ΔP per Darcy-Weisbach/Colebrook, PSV per API 520) → simulation (Aspen Plus/HYSYS/ProSim) **vs hand calculation** → economics + HSE (ATEX, discharges). Standards: TEMA, API 520/521, ASME B31.3.

## Textile (ENIM, ISET Ksar Hellal): *inferred*
- **Finishing / textile chemistry**: process (preparation, dyeing, finishing, washing) → state of the art → materials and methods (recipes; tests **ISO 105** colour fastness, ISO 5077, ISO 13934, NF EN ISO 139) → **design of experiments** (factorial/Taguchi, ANOVA, response surfaces) → results and discussion → cost and industrialisation.
- **Garment making / production engineering**: assembly sequence → time study (MTM/GSD) → **line balancing** (takt time, efficiency) → layout → Lean (see `industriel-maintenance.md`) → gains.

## Equations: the house style (observed in every engineering report)
1. The formula, numbered per chapter, e.g. (3.2), using `\begin{equation}`.
2. The `avec` environment, one `\symb{σ}{contrainte normale}{MPa}` per symbol.
3. The numerical application, `\AN{...}`, in SI units with a **decimal comma** (siunitx handles it).
4. The boxed result, `\resultat{...}`.
5. **The check**, `\verif{σ_max = 11,7 MPa < σ_adm = 150 MPa}{condition vérifiée}`.
Never leave a sized value unchecked; juries pick on this first.

## Field-specific jury criticisms
Values that contradict between chapters (a 10 kN jack against a 21 kN load); FE results with no mesh convergence or no justified boundary conditions; software results never compared with a hand calculation; components chosen with no catalogue reference or decision matrix; no costing; unreadable plans; units missing on curves.

## LaTeX for this family
`siunitx` (preloaded: daN, DT, bar, tr/min, kWc, tep) · `\usepackage[version=4]{mhchem}` (procédés) · `pgfplots` (abacuses, curves) · `pdfpages` (plans) · `landscape` + `amdec`.
