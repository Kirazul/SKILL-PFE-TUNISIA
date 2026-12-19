# 03 — Tunisian PFE reports: mechanical, electromechanical, industrial, civil, process, energy, textile, maintenance

Research date: 2026-12-19. Goal: capture how real Tunisian *rapports de PFE* in the non-IT engineering fields are organised, so a LaTeX-writing agent skill can reproduce them.

## 0. How this was gathered, and how far to trust it

- Most Tunisian PFEs are not in any open repository. ENIT, ENIM, ENIS, ENIG, ENIB and the ISETs publish defense schedules and topic lists, not the full text. Full texts surface only on user-upload sites: pdfcoffee, slideshare, scribd, studocu, memoireonline.
- **Scribd** pages give only the title (the text is truncated or paywalled), and so does **studocu**. **pdfcoffee** and **slideshare** return the full text, so every TOC below comes from one of those two.
- I read 17 real Tunisian documents in full or in part: 14 reports plus 3 school guides. I also used 2 Moroccan reports, clearly labelled, only to confirm the GI method vocabulary. The weak spots are énergétique (one licence report, ingénieur topics only from title lists) and génie des procédés/chimique (no full Tunisian ingénieur report found; ENIG is the only school with that speciality, and it does not publish its reports). Section 2.6 is therefore built from topic lists, a partial report and general practice, and is marked as such.
- Statements marked **(observed)** were seen in the documents. Statements marked **(inferred)** are my generalisation.

---

## 1. Corpus: real reports examined

| # | URL | School | Level | Year | Field | Topic / host |
|---|-----|--------|-------|------|-------|--------------|
| R1 | https://pdfcoffee.com/pfe-enit20203agm1abidi-safouene-pdf-free.html | ENIT (Univ. Tunis El Manar), dépt Génie Mécanique | Ingénieur (DNI GM) | 2019/20 | Mech. design | *Conception d'une machine cartonneuse automatique*, SOTUVER |
| R2 | https://fr.slideshare.net/slideshow/pfe-83391945/83391945 | ISET Nabeul | Technicien supérieur / licence | ~2017 | Mech. design | *Étude et conception d'une table élévatrice*, Laboratoires Médis |
| R3 | https://pdfcoffee.com/rapport-final-pfe-7-pdf-free.html | ISET Kairouan | Licence | n/d | Electromech. design | *Étude et conception d'une machine coupe-câble semi-automatique*, COROPLAST Tunisie |
| R4 | https://pdfcoffee.com/rapport-pfe-25-pdf-free.html | (Sousse region, ISET/licence) | Licence | n/d | Electromech. / automation | *Conception et automatisation du support contrôle HF*, AAF Production (WISI) |
| R5 | https://www.slideshare.net/slideshow/rapport-de-projet-de-fin-dtude-de-oussama-ben-sghaier/177136248 | École Polytechnique Internationale Privée de Tunis | Ingénieur mécatronique | 2018/19 | Mechatronics design | *Maquette didactique boîte DSG-0AM*, ENNAKL Automobiles |
| R6 | https://pdfcoffee.com/pfe-enit1-pdf-free.html (also https://www.slideshare.net/slideshow/45865632-pfeenit1/48621324) | ENIT | Ingénieur GC | 2008 | Civil (bâtiment) | Bâtiment SS+RDC+mezz+5 étages, Sousse (Chaibi & Jenzri) |
| R7 | https://pdfcoffee.com/pfe--4-pdf-free.html | ENIT | Ingénieur GC | 2008/09 | Civil + thermal | Structure ISET Béja (blocs, amphi, voûtes) + étude énergétique (RTEBNT) |
| R8 | https://pdfcoffee.com/copie-finale-pfe-nejib-et-marwa-2017-pdf-free.html | ISSAT Gabès | Licence/PFE GC | 2016/17 | Civil | Bâtiment SS+RDC+mezz+4 étages, Médenine |
| R9 | https://www.slideshare.net/slideshow/projet-de-fin-dtude-touati-ahmed-conception-et-etude-structural-dun-amphitheatre/87392902 | ISET Médenine, dépt GC | Licence appliquée | 2016/17 | Civil | Amphithéâtre de Grombalia |
| R10 | https://www.slideshare.net/slideshow/pfe-gnie-civil/63385560 | ENIG, dépt GC | Ingénieur (defense slides) | 2015/16 | Civil (RC + steel) | Salle de sport, Metlaoui-Gafsa |
| R11 | https://fr.slideshare.net/slideshow/rapport-pfe-ingnieurs-ult2016-hamza-mefteh-fini/71780134 | Université Libre de Tunis | Ingénieur GI | 2015/16 | Industrial | Optimisation surface + jumelage lignes, Valeo Ben Arous |
| R12 | https://pdfcoffee.com/oumayma-pfe-pdf-free.html | ENSIT | Ingénieur GI (réf. Ing-GI-2016-13) | 2015/16 | Industrial (Lean) | Productivité zones d'épissure, COFAT Tunis (VSM/VSD) |
| R13 | https://pdfcoffee.com/rapport-pfe-dhia-gi2019-pdf-free.html | ENIB (Univ. Carthage) | Ingénieur GI | 2018/19 | Industrial / logistics | Capacité de stockage + standards Safran, CST/Safran Seats |
| R14 | https://fr.slideshare.net/slideshow/rapport-pfe-fatenchalbi/69915303 | Univ. Tunis El Manar (ENIT supervisors) | Ingénieur GI | 2015/16 | Industrial / maintenance | GPAO–GMAO interaction in ERP QAD + AHP decision tool |
| R15 | https://pdfcoffee.com/rapport-pfe-master-2020docx-pdf-free.html | ISET Mahdia, dépt GM | Mastère pro Productique & Performances Ind. | 2020 | Maintenance | Politique de maintenance, atelier poudre grès, SOMOCER |
| R16 | https://www.slideshare.net/slideshow/dimensionnement-dune-installation-photovoltaque-la-facult-des-sciences-de-sfax/224666893 | Faculté des Sciences de Sfax | Licence appliquée (énergie) | 2016/17 | Energy | PV 20 kWc on FSS buildings, host STEG |
| R17 | https://pdfcoffee.com/rapport-de-stage-pfe-chakroun-pdf-pdf-free.html | ISET Radès | Licence | 2017/18 | Electromech. / process utility | Armoire électrique pour station d'épuration, IAT |
| R18 | https://fr.slideshare.net/slideshow/dploiement-du-lean-management-au-sein-de-lentreprise-sitex/77151270 | IHEC Sousse | Mastère pro | 2016/17 | Textile (Lean, management angle) | Lean/DMAIC at SITEX Ksar Hellal (denim) |
| R19 | https://www.memoireonline.com/05/12/5860/m_Elaboration-dun-systeme-dautomatisme-et-de-regulation-dune-unite-daerocondenseur-de3.html | Univ. 7 Novembre à Carthage | Ingénieur | n/d | Process/energy (GCT Skhira) | Aérocondenseur remplaçant un condenseur à eau de mer: thermodynamic study + regulation |

Supporting documents (not full reports):
- **ENIM 2010/11 list of graduating engineers and PFE titles** (Énergétique, Mécanique, Textile, Électrique): https://pdfcoffee.com/pfe-enim-pdf-free.html
- **ENIT GI defense schedules 2024**: https://enit.rnu.tn/pdf/PFE2024/PFE-GI.04septembre24.pdf (the SSL certificate did not verify, so not read)
- **ENIG Gafsa (eniga) validated PFE topics, GEM/GETE**: https://eniga.rnu.tn/useruploads/files/GEM%20PFE2023.pdf, https://eniga.rnu.tn/useruploads/files/GETE%20PFE2022(1).pdf
- **ENIB tronc-commun internship report at GCT Gabès** (nitric acid): https://fr.slideshare.net/slideshow/rapport2me-version/66875039 (an internship report, not a PFE, but it shows the process-plant chapter vocabulary)
- Scribd items whose title is visible but whose text is not: GCT AMDEC on granulateur WT3901 (https://fr.scribd.com/document/468217992/p2-3), ENIT Hôtel Jawhara with Arche Ossature (https://www.scribd.com/doc/51671890/PFE-ENIT), ENIS machine à plâtre-mur PFA2 (https://fr.scribd.com/document/831462907/PFA2), cadreuse automatique (https://fr.scribd.com/document/622411697/Rapport), chariot élévateur CAO (https://fr.scribd.com/document/906711991/Rapport), PV pompage Zrig-Gabès (https://www.scribd.com/document/730847464/Raed-et-Mouadh-Rapport-PFE-FINALE-3).

Comparison-only reports (Moroccan, used to confirm the GI vocabulary):
- ENSA Tanger, Lear Trim 3, WIP + Lean (DMAIC, VSM, TRS, ABC, Kanban, ARENA): https://fr.slideshare.net/slideshow/optimisation-du-wip-et-dploiement-du-lean-management-lear-corporation-trim-sa-112727171/112727171
- FST Settat, EOLANE CMS line (DMAIC, TRS = TD×TP×TQ per NF E60-182, SMED per NF X50-310): https://www.slideshare.net/slideshow/rapport-pfe-eolane-amlioration-de-la-productivit-de-latelier-cms/234472040

School writing guides (Tunisian):
- **ISET Kairouan, Guide PFE GE/GM** (2010/11): https://www.slideshare.net/slideshow/guide-pfe-ge-gmpdf/251900330
- **ISET Médenine, Guide PFE Génie Mécanique** (T. Naili, 2012/13): https://www.slideshare.net/slideshow/guidepfepdf/266194779 (also https://cahier-de-prepa.fr/taieb/download?id=40)
- **ISET Gafsa, Guide de projets bâtiments** (licence appliquée GC, 2016/17): https://ia903101.us.archive.org/25/items/broje/broje.pdf
- ISET Nabeul recommendations: https://isetn.rnu.tn/useruploads/files/RECOMMANDATIONS%20POUR%20LA%20REDACTION%20DU%20RAPPORT%20DE%20STAGE%20DE%20FIN%20D'ETUDES.pdf
- ISGIS guide (about 60 pages typical): https://isgis.rnu.tn/userfiles/files/2022/Guide%20de%20r%C3%A9daction%20du%20rapport%20PFE.pdf
- ENIT TIC LaTeX template (PFE at most 70 pages excluding annexes): https://www.overleaf.com/latex/templates/enit-tic-report-template/zttxvtcrmytf

---

## 2. Tables of contents, and the canonical structure per sub-field

### Common skeleton (all fields) (observed in R1–R17)

```
Page de garde (République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique /
   Université / École / Département ; "Projet de Fin d'Études" ; "présenté en vue de l'obtention du
   Diplôme National d'Ingénieur en <spécialité>" | "Licence appliquée en <…>" ; Titre ; "Réalisé par" ;
   "Encadré par" (encadrant académique + encadrant industriel) ; organisme d'accueil + logo ;
   Jury (Président, Rapporteur/Membre, Encadrant) ; "Soutenu le …" ; Année universitaire 20XX/20XX)
[Page de signatures / validation encadrants]          (ENIT-style; optional)
Dédicaces (one per student, 1–2 pages)
Remerciements (1 page)
Résumé / Abstract (+ ملخص in ISET guides) with Mots-clés / Keywords
Table des matières
Liste des figures
Liste des tableaux
Liste des abréviations / Nomenclature        (often absent; see §4)
Introduction générale (1–3 pages; ends with a "plan du rapport" paragraph)
Chapitre 1 : Présentation de l'organisme d'accueil + cadre/contexte du projet
   - historique, fiche signalétique, organigramme, produits/clients, processus de fabrication
   - problématique, objectifs, cahier des charges, démarche/planning (Gantt)
Chapitre 2 : Étude bibliographique / état de l'art / généralités
Chapitre 3..n : the technical core (field-specific; see below)
Chapitre final : étude technico-économique / chiffrage / gains          (most fields)
Conclusion générale (+ perspectives)
Bibliographie (+ Netographie)
Annexes (A, B… or 1, 2…; fiches techniques, plans, notes de calcul, tableaux de mesures)
4e de couverture: Résumé FR/EN/AR  (ISET Médenine puts the abstracts at the end)
```
Every chapter opens with "X.1 Introduction" and closes with "X.n Conclusion" (observed in R1, R8, R11, R13, R14, R15). This is near-universal and the jury expects it.

### 2.1 Génie mécanique, conception (R1 ENIT, R2 ISET Nabeul, R3 ISET Kairouan, R5 Polytech)

R1 (ENIT 2020, cartonneuse) TOC, verbatim structure:
1. Cadre du projet: entreprise (secteur, fiche signalétique, organigramme); cadre du projet (mise en situation, objectifs, contraintes, conduite de projet); étude bibliographique (emballage, carton ondulé, machines cartonneuses, **étude de marché of competing machines with prices**)
2. Analyse fonctionnelle et choix des solutions de principe: analyse du besoin; AFB; **choix et évaluation des solutions per sub-function**; mécanisme de réglage
3. Développement de la solution retenue: description per unit; **modèle CAO**; dimensionnement (fiche technique produit, market study of components, vacuum gripping circuit, ventouses, éjecteur, pliage, convoyeur); **simulation numérique** (tenue de la structure, bride support moteur)
4. Étude de la partie d'automatisation: structure, fonctionnement, choix automate, choix capteurs (GRAFCET)
5. Clôture du projet: temps de cycle; **chiffrage du coût**; clôture
Then Conclusion générale, Bibliographie, Annexe, **Dossier technique**.

R2 (ISET Nabeul, table élévatrice): I Présentation organisme → II Étude bibliographique → III Analyse fonctionnelle (bête à cornes, pieuvre/APTE, validation, caractérisation with flexibility levels, hiérarchisation) → IV Analyse fonctionnelle technique et choix des solutions (FAST créatif, weighted grid) → V Dimensionnement (réactions, flexion, **SolidWorks simulation**, ciseaux, chapes, durée de vie roulements, boulons, motoréducteur) → VI Dossier technique (dessins + nomenclature) → Annexes (matériaux, abaques, boulons, roulements).

R3 (ISET Kairouan, coupe-câble): I Entreprise + problématique + cahier des charges → II Étude bibliographique → III Analyse fonctionnelle et choix des solutions (bête à cornes, pieuvre, tri croisé, histogramme, CdCF, GRAFCET système, FAST) → IV Calcul et dimensionnement (vérin simple effet, matériau lame, capteur, vérin double effet, amortisseur, **Euler buckling**, circuit câblé, distributeurs) → V Étude économique et maintenance prévisionnelle → Annexes: Dossier technique, catalogues Parker.

**Canonical structure: conception mécanique / électromécanique**
1. Présentation de l'entreprise et contexte (problématique, existant + critique de l'existant, travail demandé, planning Gantt)
2. Étude bibliographique / état de l'art (existing machine families, competing products, sometimes a market price table)
3. Analyse fonctionnelle
   - Analyse du besoin: **bête à cornes** + validation (3 questions: pourquoi existe-t-il? qu'est-ce qui pourrait le faire disparaître/évoluer?)
   - Analyse externe: **diagramme pieuvre (APTE)**, in one or several life-cycle phases (utilisation / hors utilisation / maintenance)
   - Fonctions de service FP/FC: **tri croisé** → histogramme de hiérarchisation
   - **Cahier des charges fonctionnel (CdCF)**: fonction, critère, niveau, flexibilité F0–F3
   - Analyse interne: **SADT A-0** (and A0 sometimes) + **FAST** (descriptive then créatif)
4. Recherche et choix des solutions: per sub-function, several candidate principles with sketches → **matrice de décision / grille multicritère** (criteria weighted K = 1…5, notes 0–3 or 1–3, Σ K×note), then a summary table of the retained solutions
5. Conception détaillée: description of the retained solution, **modèle CAO (SolidWorks, sometimes CATIA)** with exploded views
6. Dimensionnement / calculs: PFS (principe fondamental de la statique), RDM (flexion, cisaillement, flambement d'Euler, von Mises), transmissions (Lewis for gear modulus, belts, keys DIN 6885 / NF E22-177, roulements L10 life), vérins (thrust F = p·S, rod diameter, stroke from catalogue), motor/motoréducteur selection (power, torque), **choice of catalogue components** (FESTO, SMC, Parker, SKF, INA, Michaud-Chailly)
7. Simulation numérique par éléments finis: SolidWorks Simulation most common, ANSYS or Abaqus at ENIT/ENIM, RDM6 for beams. Show the mesh, von Mises map, displacement map, safety-factor check
8. Partie commande (electromechanical variants): GRAFCET (point de vue système → PO → PC), PLC choice, capteurs, schéma pneumatique (FluidSIM), schéma électrique
9. Étude économique: bill of materials with prices in DT, cycle time / productivity gain, sometimes ROI / temps de retour
10. Dossier technique (in the body or in the annexes): **dessin d'ensemble + nomenclature + dessins de définition** (cotation, tolérances, title block)

### 2.2 Génie industriel (R11 ULT/Valeo, R12 ENSIT/COFAT, R13 ENIB/Safran, R14 UTM/ERP; Moroccan comparisons)

R12 (ENSIT 2016, COFAT) TOC: 1 Présentation du groupe (historique, activités, clients, organigramme, départements, **SWOT**) + problématique et objectifs → 2 Revue de littérature (valeur, VSM, étapes d'un projet VSM) → 3 Diagnostic et perspectives d'amélioration (identification famille produits [**Pareto**], collecte et analyse, **VSM actuelle**, diagnostic, **VSD future**, Kaizen: 8 gaspillages, **Ishikawa 5M**, plan d'action, configuration: **programmation linéaire** (exact) vs. heuristique (VBA)).

R11 (ULT 2016, Valeo): I Présentation (groupe, site, produits, clients) → II Étude, analyses et diagnostic de l'existant (méthodologie, **Ishikawa, 5 Pourquoi, QQOQCP**, cahier des charges) → III Planification et plan d'action (optimisation surface, jumelage lignes, **nouveau lay-out**, étude financière / devis).

R13 (ENIB 2019, Safran): I Cadre général (groupe, produits, process, problématique, méthodologie PDCA, Gantt) → II Étude et diagnostic de l'existant (flux logistiques, zones, diagnostic, plan d'action) → III Chantier magasin import (scénarios d'aménagement, comparaison, choix) → IV Chantier magasin externe → V Formalisation des standards (instructions de travail, **KPI**, procédure qualité).

R14 (UTM 2016): 1 Genèse du projet + revue de littérature → 2 Diagnostic et analyse (BPMN, critique de l'existant) → 3 Intellection et modélisation (**AHP**, compared with TOPSIS etc.) → 4 Tests et livrable.

**Canonical structure: génie industriel (Lean / amélioration continue)**
1. Présentation de l'entreprise + cadrage (problématique via **QQOQCP**, objectifs SMART, périmètre via **SIPOC**, charte projet, Gantt, sometimes AMDEC projet)
2. État de l'art: Lean (TPS house, 7/8 mudas), Lean Six Sigma, **DMAIC**, the tools to be used
3. **Define/Measure**: product family selection (**Pareto/ABC**), process mapping, **chronométrage**, cadence, takt time, **TRS = TD × TP × TQ** (NF E60-182), **VSM état actuel** with lead time vs. value-added time
4. **Analyse**: **Ishikawa 5M**, **5 Pourquoi**, Pareto of stops, spaghetti diagram, load/capacity study, line balancing
5. **Improve**: **SMED** (internal → external operations; NF X50-310), **5S**, Kanban/supermarket, FIFO lanes, line balancing, new layout (Guerchet surface method, scenario comparison), poka-yoke, standard work; **VSM future / VSD**
6. **Control**: KPI dashboard, standards, audits 5S, visual management
7. Chiffrage des gains (MAD/DT/€: labour, m², stock value, TRS gain), sometimes MILP or simulation (ARENA, FlexSim)

### 2.3 Maintenance (R15 ISET Mahdia/SOMOCER, R14, ENIM title "Programme de maintenance préventive… Total Tunisie", GCT AMDEC granulateur)

R15 TOC: 1 Entreprise d'accueil et environnement du projet (groupe, historique, certifications, organigramme, **processus de fabrication**, besoins exprimés, formalisation du problème, équipe projet, planning) → 2 Étude bibliographique: maintenance industrielle (types: corrective / préventive systématique / conditionnelle / prévisionnelle, **5 niveaux de maintenance**, **AMDEC**: definition, types, grille, methodology; plan de maintenance préventive) → 3 Mise en place du plan (analyse de l'existant, **inventaire et codification des équipements**, criticality selection, AMDEC machine, plan préventif, propositions) → Annexe A: inventaire et codification (codes like EG102030).

**Canonical structure: maintenance**
1. Entreprise + processus + problématique (downtime, costs)
2. Généralités maintenance (NF EN 13306 definitions, X60-010, levels, policies, TPM)
3. Analyse de l'existant: **historique des pannes** → **analyse ABC / Pareto** (by number of failures, downtime, cost) to pick the critical machine → **FMD**: MTBF, MTTR, disponibilité D = MTBF/(MTBF+MTTR), sometimes a Weibull fit (β, η, γ on papier d'Allan Plait) → R(t), λ(t)
4. **Décomposition fonctionnelle** of the machine (SADT or tree) → **AMDEC machine**: columns Élément | Fonction | Mode de défaillance | Cause | Effet | Détection | F | G | N(D) | **C = F×G×N** | Action; criticality grid with thresholds (e.g. C < 12 négligeable … C ≥ 27 critique, chosen per company)
5. **Ishikawa** on the dominant failure modes
6. **Plan de maintenance préventive** (tâches, périodicité, intervenant, durée, niveau), fiches de maintenance, gammes, spare parts (stock de sécurité), GMAO proposal
7. Gains: reduced downtime, cost of maintenance vs. cost of failure

### 2.4 Génie civil, bâtiment (R6 ENIT 2008, R7 ENIT 2008/09, R8 ISSAT Gabès 2017, R9 ISET Médenine 2017, R10 ENIG 2016, ISET Gafsa guide)

R6 (ENIT, 12 chapters), verbatim: 1 Présentation du projet, conception et caractéristiques des matériaux (problèmes rencontrés et solutions per level; hypothèses; planchers à corps creux, évaluation des charges) → 2 Modélisation par **ARCHE Ossature** (descente de charges, modules poutre/poteau/semelle/longrine) → 3 **Étude du contreventement** (vent NV65, centre de torsion) → 4 Dalle pleine → 5 Poutres et nervures → 6 Poteaux → 7 Escaliers → 8 Fondations (semelle isolée, semelle sous mur, longrines) → 9 Acrotères → 10 Poutre courbe (torsion) → 11 Mur voile → 12 **Estimation du coût du lot structure** → Conclusion → Bibliographie (BAEL 91, NV65, Perchat/Roux, Thonier, Mougin, Techniques de l'Ingénieur).

R8 (ISSAT Gabès 2017): I Description architecturale et conception structurale (systèmes porteurs, types de planchers, critères de choix, système retenu, contraintes architecturales, prédimensionnement) → II Caractéristiques des matériaux et hypothèses de calcul → III Évaluation des charges (G: corps creux / dalle pleine; Q; cloisons, acrotères) → IV Nervure → V Poutre → VI Dalle pleine → VII Poteau (descente de charges) → VIII Semelle → IX Escalier → X Longrine → XI Modélisation par Arche Ossature.

R9 (ISET Médenine 2017): Part 1 Description architecturale (présentation, conception architecturale) / Part 2 Étude structurale (conception structurale, **type de fondation from the geotechnical survey, FOXTA**, hypothèses et charges, modélisation **ARCHE + Robot**, calculs: poutre continue, poutre isostatique, nervure 16+5, poteau, semelle, escalier, gradins, portique) + étude thermique + étude économique. Annexe B: plans de coffrage; rapport géotechnique.

R7 (ENIT 2008/09): Part I Calcul et conception (généralités, **campagne géotechnique** (NF P94-110 pressiomètre), superstructure: poutres courbes, **voûtes** (Robot plaques/coques), escaliers, portiques; fondations) + Part II **Étude énergétique** (enveloppe, données climatiques, **RTEBNT** Tunisian thermal regulation, isolation and economic profitability with temps de retour).

ISET Gafsa guide, *démarche d'étude* (verbatim order): reconnaissance du terrain → conception de la structure → prédimensionnement → choix des matériaux et hypothèses → évaluation des charges → ferraillage des éléments → vérifications réglementaires → **plans de coffrage** → **cahiers de ferraillage, notes de calcul** → **avant-métré**. *Dossier à préparer*: rapport + plans de coffrage of every level (fondations + étages) at **1/50 or 1/100** + cahier de ferraillage of at least one level + note de calcul of one characteristic element with **comparison of hand calculation vs. software**.

**Canonical structure: génie civil, bâtiment en béton armé**
1. Présentation du projet (situation, plan de masse, description architecturale by level, intervenants: maître d'ouvrage, architecte, bureau d'études, bureau de contrôle)
2. Conception structurale (from the architect's plans to the *plan de coffrage*: placing axes, columns hidden in walls, spans, choice of plancher: **corps creux 16+5 / 19+6 / 25+5** vs. dalle pleine vs. dalle nervurée; joints de dilatation; problems met and solutions)
3. Caractéristiques des matériaux et hypothèses de calcul (BAEL 91 mod. 99: fc28, ft28, fbu, σbc, Fe400/FeE235, γb, γs, θ, η; fissuration peu préjudiciable / préjudiciable; enrobage; σsol from the geotechnical report)
4. Évaluation des charges (G per plancher type in kN/m², cloisons, acrotères, revêtements; Q per NF P06-001; vent NV65 if needed)
5. Prédimensionnement (L/16–L/22 rules, Br formula for columns)
6. Modélisation (**Arche Ossature** = the Tunisian default; **Robot**/CBS for frames, shells, steel; ETABS rare) + **descente de charges**
7. Étude manuelle of elements, one chapter or section each: **nervure**, poutre continue (méthode forfaitaire / **Caquot**), dalle pleine (panneau, Lx/Ly), poteau (flambement, λ), **semelle isolée** (méthode des bielles), longrine, escalier, acrotère, voile, sometimes poutre courbe, voûte, radier, mur de soutènement
8. (Variants) Étude du contreventement / vent; charpente métallique (pannes, fermes, contreventement, assemblages; CM66 / Eurocode 3) as in R10; étude géotechnique / fondations profondes; étude thermique (RTEBNT); sécurité incendie
9. Estimation / **métré** of the gros œuvre (béton m³, acier kg, coffrage m²) and cost
10. Annexes: **plans de coffrage, plans de ferraillage**, Arche/Robot output (notes de calcul), rapport géotechnique

Ponts / ouvrages d'art (ENIT GC) (inferred, no full report read): Fascicule 61 titre II loads (A(l), Bc, Bt, Br, Mc120), SETRA guides (PSI-DA, PRAD), Fascicule 62 titre V for foundations, ST1/Robot/CSiBridge.

### 2.5 Génie énergétique (R16 FSS PV, R19 aerocondenseur, ENIM topic list, R7 Part II)

R16 (licence PV 20 kWc, STEG): I Généralités (STEG, renewable energies, solar types, PV principles) → II Composition d'une installation PV (panneau, onduleur and its sizing by power/voltage/current, câbles and voltage drop, DC/AC protection, earthing) → III Étude de faisabilité et technique (site, climate data, available surface, **consumption from STEG bills**, module datasheet, inverter combinations, DC/AC boxes, **schéma unifilaire, plan d'implantation, étiquetage**, production and **étude de coût / temps de retour**) → Annexe (software, standards table).

ENIM Génie Énergétique PFE titles (2010/11 list) show the families: four à huile thermique, chambre froide solaire PV (Tozeur), centrale frigorifique (régulation/supervision), condenseur de cycle combiné (tubes titane, technico-économique), cogénération (STIP M'saken), pompe à chaleur solaire, puits canadien, dessalement éolien, stockage thermique en milieu poreux, TRNSYS simulation.

**Canonical structure: énergétique (sizing / audit project)** (inferred from R16, R19, the ENIM titles and the ANME audit cahier des charges)
1. Entreprise / site + problématique énergétique (bills, consumption, tariff)
2. Généralités / état de l'art (technology, thermodynamic cycles)
3. Données de base: climate (Tunisian base temperatures, ANME/RTEBNT zones), building/process description, hypotheses
4. Bilan thermique / frigorifique / énergétique (apports par parois, renouvellement d'air, occupants, éclairage, produits, ±10–15 % majoration); for audits, a three-year consumption analysis + measurement campaign (ANME procedure)
5. Dimensionnement of the equipment (échangeur by NUT/DTLM, compressor, évaporateur/condenseur, chaudière, réseau de gaines/tuyauterie with pertes de charge, PV string sizing per UTE C15-712-1)
6. Simulation (TRNSYS, EES, PVsyst, Carrier HAP, CoolPack, Fluent/CFD)
7. Régulation / supervision (if any): synoptique, I/O lists, PLC
8. **Étude technico-économique**: investment, savings in DT/an and tep, **temps de retour (TRB)**, VAN/TRI, CO₂ avoided
9. Annexes: datasheets, schémas unifilaires / P&ID, simulation reports

### 2.6 Génie des procédés / chimique (ENIG speciality; GCT/SIAPE/STIR hosts) (inferred, low evidence)

Evidence: R19 (GCT Skhira: company + process description + cahier des charges; thermodynamic study; control system; programming), the ENIB GCT nitric-acid report (company → process chemistry with reactions → plant services), ENIG Viadeo profiles (dimensionnement lignes/pompes/séparateurs/PSV, fouling factors in échangeurs; unité d'acide sulfurique III), ENIG programme text ("concevoir, dimensionner, optimiser des opérations unitaires et des réacteurs"): https://enig.rnu.tn/fra/pages/897/G%C3%A9nie-Chimique-Proc%C3%A9d%C3%A9s

**Canonical structure: procédés**
1. Présentation du groupe/usine (GCT, SIAPE, STIR, ICF, SCG, ONAS…) + **description du procédé** with a **schéma de procédé (PFD)** and chemical reactions (balanced, with ΔH)
2. Problématique (yield loss, consumption, environmental emission, capacity increase)
3. Étude bibliographique (unit operation theory, thermodynamics, kinetics)
4. **Bilans de matière** (per unit, with a basis of calculation, inlet/outlet stream tables) and **bilans énergétiques**
5. Diagnostic de l'unité (measured vs. design data, rendement, efficacité d'échangeur, fouling Rf)
6. **Dimensionnement** (échangeur tube-calandre per Kern, colonne: NET/McCabe-Thiele, diamètre, hauteur; pompe: HMT, NPSH; séparateur; ligne: ΔP Darcy-Weisbach / Colebrook; PSV per API 520)
7. Simulation (Aspen Plus / HYSYS / ProSim) vs. hand calculation
8. Étude économique + HSE (ATEX, rejets)
9. Annexes: PFD/P&ID, data sheets, analytical results

### 2.7 Textile (ENIM GT, ISET Ksar Hellal; R18 shows the Lean angle)

ENIM Génie Textile titles: optimisation recette teinture au soufre, stabilité dimensionnelle du denim, résines 3D sur denim, teinture par colorants végétaux, gestion de la coupe assistée par ordinateur, tissus tire-cord, microcapsules cosmétotextile, séchage.
Two structural families (inferred):
- **Ennoblissement / chimie textile**: entreprise → process (préparation, teinture, finissage, délavage) → état de l'art → matériel & méthodes (fibres/fabrics, recipes, machines; tests per **ISO 105** colour fastness, ISO 5077 dimensional change, ISO 13934 tensile, NF EN ISO 139 conditioning) → **plan d'expériences** (factorial/Taguchi, ANOVA, response surfaces) → résultats & discussion → coût / industrialisation.
- **Confection / productique**: entreprise → gamme de montage → **chronométrage / temps standard (MTM/GSD)** → **équilibrage de chaîne** (takt, efficiency) → implantation → Lean (5S, SMED on changeovers, VSM) as in §2.2 → gains (R18: DMAIC, SIPOC, Kano, Ishikawa, Pareto, spaghetti, 5S, cartes de contrôle, Gauge R&R).

---

## 3. Equations: presentation and numbering

- **Engineering-school reports number equations by chapter: (3.1), (3.2)…** (observed: R1 ENIT, "(3.1)…(3.6)"; ENIT LaTeX template `\numberwithin{equation}{section}` → (2.3.1)). Licence/ISET reports often **do not number at all** (R3, R4, R8, R9, R17) or number locally (1)–(6) (R2, R16). R7 mixes [1] for equations and for citations, which is a defect.
- The house style (observed) is: formula → *"avec :"* / *"Où :"* bulleted list of symbols with units → numerical application ("A.N. :") → boxed or bold result with unit → a **"Vérification"** line, e.g. *σ_max = 11,74 MPa < σ_adm = 150 MPa → condition vérifiée*. Civil reports chain these checks: *"τu = … ≤ τ̄u = … → Pas de risque de cisaillement"*.
- Civil calculations are mostly in **MN, MN·m, MPa, m** (BAEL formula units) with loads in kN/m² or daN/m², and results in **cm²** for steel sections, followed by a bar choice: *"Soit 3HA12 (A = 3,39 cm²)"*.
- Decimal **comma** (French typography) is used throughout. LaTeX needs `\usepackage[locale=FR]{siunitx}` or `icomma`.
- Tables of results per element (moment, A_calc, A_min, A_choisie) are the normal format for repeated elements; only one element per family is fully hand-calculated, and the rest come from Arche/Robot.

## 4. Units, symbols and nomenclature

- SI throughout (N, mm, MPa, bar for pneumatics, kW, kWh, °C, m³/h). Currency is DT/TND, sometimes €/$ for imported equipment (observed).
- A **dedicated nomenclature list is rare**. Symbols are usually defined inline after each formula (observed in R1, R3, R4, R6, R17). Where it exists, it is a table **Symbole | Désignation | Unité** placed after the lists of figures and tables, as in R7 Part II "Liste des abréviations, acronymes et symboles". ISET guides ask only for a glossary of acronyms (Médenine) or an abbreviations table "if needed" (Kairouan). A skill should **offer** a nomenclature (it makes the report look more rigorous) and generate it from the symbols used.
- Standard BAEL notation: fc28, ft28, fbu, σbc, σ̄st, fe, fed, γb=1,5, γs=1,15, θ, η=1,6, ψs, Nu, Ns, Mu, Mser, Vu, τu, Br, λ, lf, i, μbu, α, z, Ast, Asc, Amin, St, Φl, Φt, ELU/ELS, G/Q, 1,35G+1,5Q.
- Mechanical notation: F, p, S, d, Re, Rr, Rpe, σ, τ, s (coefficient de sécurité), E, I, lf, K (longueur de flambement), C, P, ω, N, η, L10h.
- Maintenance/GI: MTBF, MTTR, D, λ, R(t), β/η/γ (Weibull), F/G/N/C (AMDEC), TRS, TD/TP/TQ, TRG, TRE, takt time, lead time, cadence.

## 5. Figures and tables that recur

- **All fields**: company logo + organigramme, **Gantt** (MS Project), process flowchart / synoptique de fabrication, photos of the existing installation, comparison tables.
- **Mechanical**: bête à cornes, pieuvre, histogram of FS hierarchy, SADT A-0, FAST, sketches of candidate solutions, CAD renders and exploded views, kinematic schemes (schéma cinématique), FE maps (von Mises, displacement, factor of safety), free-body diagrams, GRAFCET, pneumatic/electric diagrams, 2D drawings with title block.
- **Industrial**: VSM current/future, SIPOC, Ishikawa, Pareto, spaghetti, layout before/after, radar charts, KPI bar/line charts, SMED charts (internal/external), 5S audit grids, Kanban loops.
- **Maintenance**: ABC curve, Weibull plot, AMDEC table (landscape, multi-page), criticality matrix, decomposition tree, preventive plan table.
- **Civil**: architectural plans, plans de coffrage, schéma mécanique of each element (beam with loads), moment/shear diagrams (Caquot), Arche 3D model screenshots, **schémas de ferraillage** (sections + elevation), stair geometry, footing section, geotechnical log.
- **Energy/process**: PFD/P&ID, thermodynamic cycle diagrams (log P–h, T–s), climate histograms, schéma unifilaire, plan d'implantation, sankey or energy balance tables, payback curves.

## 6. Standards cited in the corpus

- **Civil**: BAEL 91 révisé 99 (dominant, still the default in Tunisia), DTU 13.12 (shallow foundations) and DTU 20.1, Fascicule 62 titre V (foundations), Fascicule 61 titre II (bridges), NV65 (wind; Tunisian regions I–III), N84 (snow), **NF P06-001** (live loads), NF P94-110 / 090 / 070 (geotech tests), NF P94-261 / Eurocode 7 (via FOXTA), **Eurocodes 0/1/2/3** (newer reports and steel; CM66 for older steel work), NF EN 13200-1 (spectator sightlines), RTEBNT (Tunisian thermal regulation of new buildings). PS92 or RPA are cited only if seismic (Tunisia is mostly low seismicity; RPA is Algerian).
- **Mechanical**: ISO GPS / tolérancement (ISO 286, ISO 1101), drawings to NF E 04 / ISO 128, ISO 2768; keys DIN 6885/1; EN 13155 (lifting vacuum); EN ISO 12100 / Directive Machines 2006/42/CE (safety); ASME VIII (pressure vessels, ENIM title); company certifications quoted as context (ISO 9001, ISO 14001, IATF/ISO TS 16949, FSSC 22000).
- **Industrial**: NF E60-182 (TRS), NF X50-310 (SMED), NF X50-150/151 (analyse de la valeur / CdCF), NF EN 1325 (value management vocabulary), ISO 9001, ISO 22400 (KPIs).
- **Maintenance**: **NF EN 13306** (terminology), **NF X60-010**, X60-500 (FMD), NF EN 60812 / IEC 60812 (AMDEC), NF EN 15341 (KPIs).
- **Electrical / energy**: NF C 15-100, NF C 15-400, UTE C15-712-1, IEC 61215, UTE C61-740-51, DIN VDE 0126-1-1, IEC 61000-3-2; STEG connection rules; ANME audit cahier des charges (https://anme.tn/sites/default/files/2024-11/cahier_des_charges_audit_secteur_industriel_2011-07-07_0.pdf).
- **Process**: (inferred) TEMA, API 520/521, ASME B31.3, ATEX.
- **Tunisian NT standards are almost never cited**, even where they exist (observed in R17).

## 7. Annexes

Observed annex content, by frequency:
1. **Fiches techniques / catalogue extracts** (ventouses, vérins, roulements, motoréducteurs, PLC, onduleurs, PV modules, breakers): nearly universal in mech/electromech/energy
2. **Dossier technique**: dessin d'ensemble + nomenclature + dessins de définition (mechanical); ISET Kairouan wants "format normalisé avec cadre, cartouche et nomenclature"
3. **Plans de coffrage / ferraillage** (civil; A3 or larger folded, 1/50 or 1/100), rapport géotechnique, Arche/Robot notes de calcul
4. Data tables: historique des pannes, inventaire et codification, chronométrages, demande EDI, ABC classifications (GI/maintenance)
5. Code (Arduino/PLC/VBA), questionnaires, procedures and standards produced (IPL, fiches 5S)
6. Abaques (flexion, flambement), material property tables
Annexes are lettered A, B… or numbered 1–n, have titles, are listed in the TOC, and continue the page numbering (ISET guides).

## 8. Formatting rules from the Tunisian guides

| Rule | ISET Kairouan | ISET Médenine | ENIT TIC LaTeX template |
|------|---------------|---------------|-------------------------|
| Length (excluding annexes) | 30–50 pp | > 30 pp | PFE ≤ 70 pp (PFA1 30, PFA2 50) |
| Font | Times New Roman 12, justified, 1.5 spacing | Times New Roman 12, 1.5 spacing | lmodern 12pt |
| Margins | 2 cm + 0.5 cm binding | 2.5 cm | geometry |
| Chapter title | 20 pt bold, "Chapitre 1", new page | Titre 1 | report class chapters |
| Numbering of headings | 1 / 1.1 / a. | 1 / 1.1 / 1.1.1 (TOC ≤ 3 levels) | — |
| Figure/table captions | "Figure 1.5", "Tableau 2.1", centred, below, italic | Figure below, table **above**, "Figure 1.4" | caption package |
| Header/footer | header: project title; footer: ISET \| page \| company | header: title (L), "ISET de Médenine" (R); footer: names \| page \| year | fancyhdr |
| Pagination | Arabic from TOC | Roman for front matter, Arabic from introduction | — |
| Bibliography | alphabetical, cited-only | "[i] NOM, « Titre », lieu, éditeur, année, pages" + Netographie with visit date | IEEEtran numbered [n] |
| Equations | not specified | not specified | numbered within section |
| Person | "nous", no "je" | "nous" | — |

Defense (ISET Médenine): about 20 min talk + about 15 min questions, 15–20 slides, graded /20, pass ≥ 10.

## 9. Common jury criticisms

Sources: the guides (ISET Kairouan/Médenine; ISEAHM https://iseahm.rnu.tn/userfiles/files/GIDE%20PFE%20ISEAHM%202025-2026.pdf; ISET Zaghouan https://guideisetzg.tn/documents/stages/pfe/Guide-de-PFE%20SEG.pdf), plus defects **actually found** in the corpus.
1. **Overlong company presentation and literature padding**: "trop chargé d'informations issues de la littérature"; jurys read company detail as publicity. The guides say to keep generalities short and put background in annexes.
2. **Internal inconsistencies** (observed): R2 states a jack capacity of 10 kN for a computed load of 21 kN, a lift height of 1180 mm against a stroke of 1800 mm, and a summary table that contradicts the scoring text. R9 gives E_i28 = 55 000 MPa where its own formula yields about 32 164 MPa, an FeE235 bar with fe = 215 MPa, and σsol as both 0.2 and 0.3 MPa. R3/R4 have broken chapter numbering ("Chapitre VI" after "III"; "IIi"). R13 skips V.3/V.4. R16 writes "courant contenu". **A skill should run a consistency pass**: every number reused across chapters, chapter/section numbering, and units.
3. **Unchecked results**: a dimension computed without a verification against the allowable value; FE results with no mesh-convergence or boundary-condition justification; software results not compared with a hand calculation. The ISET Gafsa guide explicitly requires a hand-vs-software comparison.
4. **Missing justification of choices**: a solution adopted without a decision matrix; components chosen without a catalogue reference.
5. **No economics**: the conclusion does not state whether the objectives were met and gives no cost or gain figure.
6. **Weak figures**: screenshots without units or legends, unreadable plans, figures not referenced in the text (the Kairouan guide requires units on all curves and tables).
7. **Bibliography**: entries not cited, websites without a visit date, Wikipedia.
8. **Language**: typos, "je", value judgments ("il faut"), "2ème" instead of "deuxième", "Mr" instead of "M.", missing French spacing before ;:!? (Kairouan guide).
9. **Slides vs. report mismatch** at the defense (https://researa.tn/blog/ace-pfe-presentation-jury).

## 10. What the LaTeX skill needs

Base: `\documentclass[12pt,a4paper,oneside]{report}` (or `book` with `openany`), `babel[french]` (or `[main=french,english,arabic]` with polyglossia/XeLaTeX for the Arabic résumé), `fontenc T1`, `lmodern` or `mathptmx`/`newtxtext,newtxmath` (Times look, which the ISET guides demand), `geometry{margin=2.5cm}` (or 2 cm + `bindingoffset=5mm`), `setspace` (`\onehalfspacing`), `fancyhdr` (3-zone footer: school | page | company/year), `titlesec` ("Chapitre N" style), `tocbibind`, `hyperref`.

Field-specific packages:
- **`siunitx`** with `locale=FR` (decimal comma, `\SI{14,16}{\mega\pascal}`, `\si{\kilo\newton\per\square\metre}`, `daN` via `\DeclareSIUnit\decanewton{daN}`, `\DeclareSIUnit\bar{bar}`, `\DeclareSIUnit\tep{tep}`, `\DeclareSIUnit\dinar{DT}`, `\DeclareSIUnit\wattcrete{Wc}`).
- **`amsmath`** + `\numberwithin{equation}{chapter}` → (3.1) style; a macro for the "avec :" symbol-definition block, e.g. `\begin{conditions}` or `\begin{description}`; `\boxed{}` or `tcolorbox` for results; a `\verif{cond}{ok}` macro producing "→ condition vérifiée ✓".
- **`nomencl`** (or `glossaries` with `acronym`): grouped Latin / Greek / indices / abréviations, columns symbol | désignation | unité (`\nomenclature[A]{$f_{c28}$}{Résistance caractéristique… \nomunit{MPa}}`). `makeindex` is needed, so the build must run `makeindex main.nlo -s nomencl.ist -o main.nls`.
- **`pdfpages`**: `\includepdf[pages=-,landscape,scale=…]{plans/coffrage_RDC.pdf}` for coffrage/ferraillage plans, dessins de définition, datasheets and Arche notes de calcul. Also `pdflscape`/`rotating` for landscape AMDEC tables and VSMs.
- **`longtable`/`tabularx`/`booktabs`/`multirow`/`makecell`/`colortbl`**: AMDEC grids (multi-page, colour-coded criticality), CdCF tables, decision matrices, métré tables (N° | Désignation | U | Qté | PU | PT), plan de maintenance.
- **`tikz`**: bête à cornes, pieuvre, FAST (tree), SADT A-0 box (all reproducible with TikZ templates), Ishikawa (fishbone), Gantt (**`pgfgantt`**), simple beam schemes (loads, supports: `tikz` or **`stanli`** for structural load diagrams), moment/shear diagrams (**`pgfplots`**), Pareto/ABC curves (`pgfplots` bar+line with a secondary axis), Weibull plot, TRS charts. VSM and big plans are better as imported images/PDF.
- **`circuitikz`**: only for electromechanical variants (power/control schematics, schéma unifilaire). Pneumatic diagrams are imported from FluidSIM as images.
- **`chemfig`** + **`mhchem`** (`\ce{NH3 + O2 -> NO + H2O}`): process/chemical reactions; PFD as an imported image or TikZ blocks.
- `subcaption`, `float` (`[H]`), `caption` (`labelsep=colon`, "Figure 3.2 :"); `\captionsetup[table]{position=top}`.
- `biblatex` (style `numeric` or `ieee`, `urldate` for netographie) or plain `thebibliography` in the Médenine format; a separate "Netographie" section via `\printbibliography[type=online,title=Netographie]`.
- Cover page: a `titlepage` with a 3-logo header (university | ministry/République Tunisienne | school), the diploma line, title in a frame, Réalisé par / Encadré par (académique + professionnel), jury table, Année universitaire; the company logo is often bottom-centred.
- Back cover: résumé FR + abstract EN + ملخص AR with mots-clés (requires XeLaTeX/LuaLaTeX + `polyglossia`/`babel` arabic + an Amiri font).
- Annex management: `\appendix` + `\chapter*{Annexes}` with `\addcontentsline`, plus `appendix` package `\begin{subappendices}`; keep the page numbering continuous.

### Recommended skill behaviour (summary)
- Ask for the **sub-field** first and load the matching chapter skeleton from §2. Ask for the **level** (licence ISET ≈ 40–60 pp, 3–4 technical chapters, often unnumbered equations; ingénieur ≈ 70–110 pp, numbered equations, simulation + economics expected).
- Always generate: the intro/conclusion block per chapter, the "plan du rapport" in the introduction, a decision matrix wherever a choice is made, a verification line after every sizing result, a costing chapter, and a hand-vs-software comparison in civil reports.
- Run a final **consistency audit** (numbers reused across chapters, units, numbering, every figure/table cited in the text, every bibliography entry cited).
