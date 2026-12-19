# 04 — Real Tunisian PFE reports: génie électrique, électronique, automatique, énergie, télécom

Research date: 2026-12-19. Goal: capture the conventions of real Tunisian PFE (projet de fin d'études) reports in the electrical, electronic and telecom fields, so an AI-agent skill can write LaTeX PFE reports that look and read like the real thing.

## How this was gathered (and its limits)

- Sources: pdfcoffee.com, slideshare, memoireonline.com, scribd (preview pages only), Overleaf, school guides. Studocu and most Scribd pages are paywalled or garbled for automated fetches, so their content could not be verified. Those are listed as "metadata only".
- Search results are crowded with Algerian (Béjaïa, Blida, UMMTO, Laghouat) and Moroccan (FST Fès, ENSA, BTS Settat) mémoires. They follow almost the same structure, but **only Tunisian reports are counted below**. Non-Tunisian ones that were read are listed separately for comparison and flagged.
- Every TOC below was read from the actual document text, not inferred. Where a fetch was truncated it says so.
- Coverage gaps: **no full SUP'COM report text** was reachable (only a Scribd title and the school's PFE charter link). **No Tunisian biomedical or instrumentation/métrologie PFE** was found in open text. ENIS/ENIT embedded PCB reports were not found in open text either. The skill should rely on the general electronics pattern for those (see section 3.2) and mark the gaps.

---

## 1. Corpus: 16 Tunisian reports (read) + 2 metadata-only

| # | School | Level | Year | Host company | Topic | Sub-field | URL |
|---|---|---|---|---|---|---|---|
| R1 | ENIG (Gabès), Génie des Communications et Réseaux | Ingénieur | 2012/2013 | Tunisie Télécom | Dimensionnement et planification d'un réseau 4G LTE (Lac, Tunis) + outil Java | Télécom radio | https://pdfcoffee.com/151279101-dimensionnement-et-planification-d-un-reseau-4g-lte-pour-tunisie-telecom-pdf-free.html |
| R2 | ISITCOM (Hammam Sousse) | Ingénieur Téléinformatique | 2015/2016 | Tunisie Télécom (Tozeur) | Outil d'optimisation/dimensionnement LTE-Advanced + Atoll | Télécom radio | https://pdfcoffee.com/rapport-pfe-ing-lte-planning-pdf-free.html |
| R3 | ENIT | Ingénieur Télécom | 2011/2012 | Tunisie Télécom (optimisation radio) | Plateforme de monitoring QoS Data 2G/3G (modems USB, KPIs) | Télécom QoS | https://www.memoireonline.com/10/12/6366/Conception-et-developpement-dune-plateforme-pour-le-Monitoring-de-la-QoS-Quality-of-Service-Da.html |
| R4 | ISSAT Mateur | Licence appliquée TIC (télécom) | 2023 | Tunisie Télécom | Dimensionnement et planification d'un réseau 5G TDD + outils de calcul | Télécom 5G | https://www.scribd.com/document/665541300/PFE-dimensionnement-5G (preview only) |
| R5 | ISET'COM (Tunis), Dépt Télécom | Technicien supérieur (TS5 Transmission) | 2009 | — | Réalisation d'un brouilleur GSM 900/1800 + antennes patch | Électronique RF | https://www.memoireonline.com/03/12/5504/m_Realisation-et-mise-au-point-d-un-systeme-de-brouillage-GSM-900-18000.html |
| R6 | ISET Radès, Génie Électrique | Licence appliquée GE (AII) | 2015/2016 | SOTEMAIL (groupe SOMOCER) | Supervision d'une chaîne d'alimentation de four + remplissage cuve (S7-416, LabVIEW) | Automatisme | https://fr.slideshare.net/mohsensadok/rapport-pfe-gnie-electrique-2016 |
| R7 | ISET Radès, Génie Électrique | Licence appliquée GE | 2015/2016 | ONAS | Étude, conception et réalisation d'une armoire électrique, station de pompage SP2 + télégestion | Électrotechnique + automatisme | https://www.slideshare.net/slideshow/projet-pfe-ralisation-dune-armoire-lectrique/84038151 |
| R8 | ISET Nabeul, GE (Électricité industrielle) | Licence / technicien | 2017/2018 | ELEK (bureau TELEC Engineering) | Étude d'installation électrique et réalisation du TGBT (restaurant KFC La Marsa) | Installation électrique BT | https://www.slideshare.net/slideshow/etude-dinstallation-lectrique-et-ralisation-dun-tgbt-102792913/102792913 |
| R9 | ESPRIT | Ingénieur | 2019/2020 | 3IA-Technology (revendeur Siemens) | Surveillance des performances (TRS/MTBF/MTTR) d'une machine de tri; WinCC Unified, MindSphere | Automatisme / Industrie 4.0 | https://pdfcoffee.com/rapport-p-fef-pdf-free.html |
| R10 | Polytech Central (Tunis) | Ingénieur | 2016/2017 | UATS (groupe Dräxlmaier), Sousse | Commande et supervision de 3 compresseurs à vis (S7-300, WinCC flexible) | Automatisme | https://pdfcoffee.com/rapport-pfe-final-10-pdf-free.html |
| R11 | (Sousse, école non nommée) | Ingénieur | n.d. | A.A.F Production (groupe WISI), Messadine | Conception et automatisation d'un support de contrôle HF (Moeller EASY, pneumatique) | Automatisme / mécatronique | https://pdfcoffee.com/rapport-pfe-25-pdf-free.html |
| R12 | ESSTHS (Hammam Sousse) | Licence appliquée STIC | 2015/2016 | METS (Dräxlmaier) | Dispositif d'alerte SMS aux temps d'arrêt machines (Arduino vs S7-200) | Embarqué + automatisme | https://www.memoireonline.com/12/18/10481/Dispositif-d-alerte-aux-temps-d-arrts-machines.html |
| R13 | ISET Djerba, Mécatronique | Licence appliquée | 2020/2021 | IGREEN Collaboration (startup agritech) | Armoire agricole (serre) à base d'Arduino Mega 2560 utilisé comme « automate » | Embarqué | https://www.memoireonline.com/10/22/13159/Realisation-dune-armoire-agricole-a-base-dun-carte-arduino-mega2560.html |
| R14 | ENISo, Électronique industrielle | Ingénieur | 2009/2010 | HCELL-engineering (Sousse) | Vérification FPGA (ProASIC3) du contrôle trains d'atterrissage A350, DO-254 DAL A | Électronique numérique / FPGA | https://pdfcoffee.com/rapport-pfe-14-pdf-free.html |
| R15 | Faculté des Sciences de Sfax, Physique | Licence appliquée (Énergie) | 2016/2017 | STEG (district Sfax Sud) | Dimensionnement d'une installation PV ~20 kWc raccordée réseau (bâtiment FSS) | PV | https://www.slideshare.net/slideshow/dimensionnement-dune-installation-photovoltaque-la-facult-des-sciences-de-sfax/224666893 |
| R16 | ENSIT (Univ. Tunis) | Mastère de recherche GE | 2014/2015 (soutenu 2016) | — (laboratoire) | Chaîne PV connectée au réseau + qualité de l'énergie (MPPT, onduleur, filtre actif) | PV / électronique de puissance | https://www.memoireonline.com/10/18/10424/tude-et-conception-d-une-chane-photovoltaque-connectee-au-reseau-et-etude-de-la-qualite-de.html |

Metadata-only (could not read body):
- M1 — "PFE Tayssir": PV raccordé réseau en Tunisie, entreprise Africa Solar, PVsyst, 75 p. Visible plan: étude bibliographique solaire/PV, présentation entreprise, dimensionnement des composants, simulation PVsyst. https://www.scribd.com/document/629514672/PFE-tayssir
- M2 — ISET Kairouan, automatisation de la porte d'une chambre froide, Siemens S7-1200 (Studocu, paywalled). https://www.studocu.com/row/document/universite-de-tunis/anglais-daffaire/pfe-final-good/14089039
- M3 — SUP'COM, "Dimensionnement d'une plateforme IMS", option Réseaux et Services Mobiles (Scribd title only). https://fr.scribd.com/document/50817542/BEN-AMMAR-Raja
- M4 — ENIM 2010/2011 list of ~340 PFE titles (useful as a topic catalogue: électronique de puissance, PV, automates, embarqué; hosts STEG, Sagemcom, Valeo, Total). https://pdfcoffee.com/pfe-enim-pdf-free.html
- M5 — Tunisie Télécom "PFE Book 2023-2024" (topics like LTE-TDD design, VoLTE radio optimisation). https://www.scribd.com/document/766289766/Pfe-Book-2023-2024-de-Tunisie-Telecom

Non-Tunisian reports read for comparison (NOT in the corpus): FS Ain Chock Casablanca licence (ONCF, S7-300 + TP1500) https://pdfcoffee.com/rapport-pfe-electronique-electrotechnique-automatique-et-informatique-industrielle-pdf-free.html; BTS Settat / REMITEC (S7-1200, GRAFCET normal/sécurité/défauts) https://www.slideshare.net/slideshow/rapport-pfe-remitec-automatisation-dune-installation-de-production-des-engrais-aux-oligolments/234472578; Univ. Béjaïa master (station d'épuration, S7-300, cites IEC 60848) https://pdfcoffee.com/automatisation-et-supervision-dune-station-de-purification-des-eaux-usees-pdf-free.html; ENSA Kénitra (chargeur PV, LTspice + Altium) https://fr.slideshare.net/slideshow/rapport-de-stage-pfe-65835720/65835720; EST Agadir DUT (carte de commande machine à laver, Proteus) https://pdfcoffee.com/rapport-de-pfe-quotrealisation-dx27une-carte-de-commande-pour-une-machine-a-laverquot-pdf-free.html. They confirm the Maghreb-wide pattern; the electronics ones fill the PCB/firmware gap.

---

## 2. Tables of contents (as written in the documents)

### R1 — ENIG 2013, LTE Tunisie Télécom (ingénieur)
Liminaires: Liste des acronymes; Introduction générale; **Cahier de charges**; **Présentation de l'organisme d'accueil**; Listes des figures/tableaux.
- **Ch. I La quatrième génération du réseau radio mobile LTE** — Évolution UMTS→LTE (W-CDMA, HSDPA, HSUPA, HSPA+); Architecture LTE (E-UTRAN, EPC); Interface air (OFDM/SC-FDMA, trame, bloc de ressources, canaux logiques/transport/physiques); MIMO; Modulation et codage adaptatifs; Exigences LTE (capacité, débits, latence, mobilité); QoS; Conclusion.
- **Ch. II Dimensionnement du réseau mobile LTE** — Processus; Dimensionnement de couverture (bilan de liaison RLB, modèle de propagation; UL: débit requis, SINR requis, sensibilité eNodeB, marges, EIRP par RB, équation du bilan UL; DL: pertes de trajet, débit, puissance par RB, bruit en bordure, équation DL, sensibilité UE, SINR bordure, limite du bilan, modes de transmission, **rayon de la cellule, nombre de sites**); Dimensionnement de capacité (débit cellule UL/DL, SINR, nombre de sites demandés).
- **Ch. III Conception et réalisation d'un outil de dimensionnement** — Spécification des besoins; UML (cas d'utilisation, classes, séquences) avec ArgoUML; Java/NetBeans/iText; interfaces de l'outil (onglets paramètres radio, abonnés, eNodeB/UE, lignes, UL-DL, système, solution); **Validation des résultats: planification avec Atoll** (zone géographique, ajout des sites).
- Conclusion et perspectives; Bibliographie; Webographie; Annexe 1 (bilan de trajet); Annexe 2 (Atoll: carte Grand Tunis, configuration sites/secteurs, prédiction de couverture).

### R2 — ISITCOM 2016, LTE-A (ingénieur)
- **Ch. I Mise en cadre du projet** — présentation de Tunisie Télécom (organisation, stratégie, investissements); présentation du projet: **étude de l'existant, problématique, solution envisagée, objectifs et approche, chronogramme**.
- **Ch. II Introduction au réseau Advanced LTE** — architecture (UE, E-UTRAN, relais, HetNet, EPC: MME, HSS, SGW, PGW, PCRF); canaux/signaux physiques UL/DL; OFDMA, SC-FDMA, MIMO, TDD/FDD, agrégation de porteuses.
- **Ch. III Dimensionnement du réseau LTE-A** — processus eNodeB; couverture: bilan de liaison (marges de pénétration, shadowing, interférence, planification); modèles Okumura-Hata, COST 231-Hata, Walfisch-Ikegami; nombre de sites; capacité: débit moyen site, abonnés et trafic, nombre de sites.
- **Ch. IV Analyse et spécification des besoins** — besoins fonctionnels/non fonctionnels; MVC; cas d'utilisation, séquences, classes.
- **Ch. V Réalisation et planification** — environnement matériel/logiciel; interfaces (General / System Parameters, Coverage, Capacity, Results); **Planification Atoll** (type de projet, système de coordonnées, zone de couverture...).
- Conclusion générale et perspectives; Bibliographie; Webographie; Annexes A (tables MCS, PRB par CC, PUCCH, signaux de référence) et B (captures).

### R3 — ENIT 2012, QoS 2G/3G (ingénieur)
Ch.1 Contexte général (cadre, entreprise, sujet, planification) · Ch.2 État de l'art (concept cellulaire, GSM, GPRS, EDGE, UMTS, HSDPA, HSUPA, concept et critères de QoS) · Ch.3 Spécification et conception (besoins, architecture cible, client, serveur central, application opérateur, BD) · Ch.4 Environnement, réalisation et évaluation (Java/J2EE, diagnostic QoS) · Conclusion · Annexes A (commandes AT), B (modem via HyperTerminal), C (systèmes de mesure QoS).

### R4 — ISSAT Mateur 2023, 5G TDD (licence) — preview only
Introduction et contexte, présentation de l'organisme, généralités 5G (évolution, caractéristiques), simulation et évaluation du réseau, spécification des besoins, conception et développement d'outils de calcul. Same skeleton as R1/R2 ("théorie → dimensionnement → outil logiciel → validation").

### R5 — ISET'COM 2009, brouilleur GSM (technicien supérieur)
Introduction générale; **Cahier des charges** · Ch.1 État de l'art des antennes (caractéristiques, patch imprimés, substrats, alimentation, réseaux, modélisation ADS Momentum) · Ch.2 Étude et conception du brouilleur (solutions existantes, choix du scénario, fonctionnement électronique, adaptation, schéma électronique) · Ch.3 Conception et simulation des antennes (dimensionnement du patch, ligne quart d'onde, simulation 935–960 MHz et 1805–1880 MHz) · Ch.4 **Réalisation et mesures** (plaque d'essai LABEC, analyseur de spectre, analyseur de réseau, routage ARES) · Conclusion; Bibliographie; Annexes 1–7 (diode varicap, ISIS/ARES, résultats plaque d'essai, prototypes ADS, mesures antenne, étapes de fabrication PCB, **datasheets NE555, MAR6, LM317, NE612**).

### R6 — ISET Radès 2016, SOTEMAIL (licence GE)
- **Ch.1 Contexte du projet** — présentation de l'entreprise (fiche d'identité, organigramme); département production (11 étapes du procédé: matières premières → atomisation → pressage → séchage → émaillage → four → tri); **étude de l'existant**; **problématique**; solutions proposées et solution retenue; développement de la solution: **choix de l'automate, choix de l'environnement de programmation, choix de l'outil de supervision**; architecture du système de supervision.
- **Ch.2 Programmation de l'automate** — généralités; améliorations (cycle proposé, cuve); TIA Portal; programmation (chaîne, cuve); **câblage (module d'entrées, module de sorties, modules analogiques)**; **étude économique**.
- **Ch.3 Supervision** — LabVIEW (objectifs, modules, structure); communication (TCP/IP, PROFINET, Wi-Fi/tablette, synoptique); 8 interfaces (principale, user, contrôle, moteurs, énergie, statistiques, PID, info); diagramme de cas d'utilisation; diagramme de classes.
- Conclusion générale; Bibliographie (ouvrages, webographie, logiciels); **Annexes** 1 (généralités API + table des variables), 2 (choix API), 3 (TIA Portal), 4 (temporisations TOF/TP), 5 (câblage modules analogiques); Index.
- I/O tables: existing (Table 3) vs proposed (Table 5); GRAFCETs: existant, **sécurité/conduite (AU, AUTO/MAN, Reset)**, manuel, automatique; analogue scaling 0–27648 ↔ 0–3000 tr/min via SCALE/UNSCALE; thresholds 92 %/10 %.

### R7 — ISET Radès 2016, armoire ONAS (licence GE)
Introduction; Présentation de l'entreprise · **Ch.1 Description et analyse de la station de pompage** (principe, Grafcet, problématique et cahier des charges, **analyse fonctionnelle SADT**, solution adoptée, régulation de niveau, équipements: électropompes, poires de niveau, sonde ultrason) · **Ch.2 Étude de puissance** (**bilan de puissance**, méthode de dimensionnement, choix du transformateur, choix des protections, courants d'emploi, sections des câbles, **chute de tension**, **courant de court-circuit**, références des protections, transformateur de commande, coffret) · **Ch.3 Commande** (S7-1200, **table des variables E/S**, Grafcets de sécurité et de conduite, programmation LD sous TIA Portal V13, télégestion IRIO Schneider + alarmes SMS, simulation) · Conclusion · **Annexes 1–12** (puissances, coefficient de réserve, sections, chutes de tension, Icc, choix matériel, contacteur auxiliaire, transformateur, plans d'armoire, programme Ladder, photos, ancien plan).
Numbers: Ku = 0,75 et Ks = 0,9 pompes; Ku = Ks = 1 prises/éclairage; S ≈ 39,44 kVA; Ke = 1,25 → 49,3 kVA → **transfo normalisé 63 kVA**; disjoncteurs 63/25/16/10 A; sections 10/6/2,5/1,5 mm²; Icc 2,08 → 1,93 kA; ΔU limits per NF C 15-100.

### R8 — ISET Nabeul 2018, TGBT (licence)
Introduction · Ch.1 Présentation de la société et cadre du projet · Ch.2 **Étude d'éclairage** (notions photométriques, choix des luminaires, **DIALux**) · Ch.3 **Dimensionnement des circuits** (méthode: section, chute de tension, courants de court-circuit, calibres; **exemple de calcul détaillé: circuit 20 (lave-vaisselle)**; notes de calcul **CANECO BT**) · Ch.4 **Réalisation pratique du TGBT** (matériel, centrales de mesure communicantes, montage, câblage, essais, livraison, pupitre) · Conclusion; Références; Annexes A (rapports d'éclairage), B (notes de calcul + schémas unifilaires/câblage), C (indices IP).
Method: lettre de sélection, facteurs K1·K2·K3, régime TT + DDR, courbe C, ΔU ≈ 1,1 %. Standards: NF C 15-100, IEC 60439-1 (formes d'armoire), guides Schneider/Merlin Gerin.

### R9 — ESPRIT 2020, machine de tri (ingénieur)
- **Ch.1 Aspect général du projet** — présentation de la société; problématique et exigences; Industrie 4.0 (historique, technologies, contexte tunisien); SCADA (fonctions, WinCC, SCADA & I4.0); **KPIs (TRS/OEE, MTBF/MTTR)**; gestion des modes de marche (**GEMMA, OMAC/PackML, comparaison**).
- **Ch.2 Conception et réalisation** — stations de tri (fonctionnement, simulation Factory I/O); modes, états et commandes; automatisation (choix automate S7-1214C DC/DC/DC); programmation TIA Portal V16 (LPMLV30, calcul KPI en SCL); supervision WinCC Unified; stockage cloud (AWS EC2, MariaDB); MindSphere (Node-RED, dashboard).
- Conclusion et perspectives; Bibliographie; Netographie; Annexes 1–6 (GEMMA, modes, états, commandes, transitions).
- I/O table = 4 columns: *Entrée | Équipement et rôle | Sortie | Équipement et rôle*. Standards: ISA-TR88.00.02, NF E60-182 (TRS), GEMMA (ADEPA). Note: **IEC 61131-3 not cited** — typical.

### R10 — Polytech Central 2017, compresseurs (ingénieur)
Ch.1 Généralités sur les systèmes de compression (présentation UATS, types de compresseurs, capteurs: thermocouple, transmetteur de pression; **problématique; cahier de charge**) · Ch.2 Étude du compresseur à vis (composants, circuits huile/air, salle; capteurs PT100 + CAL40, transmetteur 4362, sonde NTC Carel) · Ch.3 Conception et mise en œuvre (solution, modes de marche; **GRAFCET général + sous-GRAFCETs par compresseur; équations des étapes et des sorties**; S7-300, STEP 7, PLCSIM, Ladder; WinCC flexible, vues, simulation) · Conclusion · Annexes (Ladder, p.73–87).

### R11 — Sousse, support contrôle HF, A.A.F Production (ingénieur)
Ch.I Présentation générale (société, produits, existant, problématique, solution, travail demandé) · **Ch.II Analyse fonctionnelle** (besoin, exigences, cas d'utilisation, **pieuvre**, fonctions de service + pondération, **cahier des charges fonctionnel, SADT A0, FAST**) · Ch.III Analyse et choix du matériel (architecture PC/PO/IHM, API et pré-actionneurs, capteurs, câblage EASY, circuit pneumatique, choix logiciel) · Ch.V Réalisation (fonctionnement, **GRAFCET point de vue système et point de vue partie opérative**). Tools: EASY-SOFT, AUTOMGEN, FluidSIM, SolidWorks. (Document incomplete: empty chapter IV, numbering jumps V→"VI" — itself an instance of a jury-flagged defect.)

### R12 — ESSTHS 2016, alerte SMS (licence)
Ch.1 Présentation générale (société, processus, services, problématique, cahier des charges) · Ch.2 Étude et analyse des besoins (analyse fonctionnelle; **solution Arduino vs solution automate; comparaison; choix technologique** with prices in DT: Arduino ≈ 267 DT vs S7-200 ≈ 1 959 DT) · Ch.3 Réalisation (Grafcet, Arduino + SIM900 + commandes AT, S7-200 + TC35i: câblage, bibliothèque, allocation mémoire, fonctions SMS) · Conclusion et perspectives; Bibliographie; **Déclaration sur l'honneur**; Résumé.

### R13 — ISET Djerba 2021, armoire agricole Arduino (licence)
Ch.1 Entreprise d'accueil et existant · Ch.2 Étude bibliographique (serres intelligentes, API, Arduino, Raspberry Pi, composants) · Ch.3 **Étude fonctionnelle et économique** (bête à cornes, diagramme pieuvre, estimation du coût) · Ch.4 Conception et programmation (choix des composants, **schéma synoptique**, modules, principe, réalisation, **comparaison S7-300 vs automate Arduino** table, logiciel) · Conclusion et perspectives; Bibliographie (11 réf.); Annexes = **datasheets** (DHT22, humidité du sol, LDR, PIR). Tools: Proteus ISIS/ARES, Arduino IDE. Components: LM7805/7812/7824, PC817, IRF1010N, relais.

### R14 — ENISo 2010, FPGA DO-254 (ingénieur)
Ch.1 Système de contrôle des trains d'atterrissage et de freinage (systèmes critiques, **norme DO-254**, documents requis, présentation du projet) · Ch.2 Fondements de la conception et vérification HDL (flot, **cycle en V**, HDL; boîte noire/blanche/grise, méthodes formelles/dynamiques, HVL) · Ch.3 Conception et spécification fonctionnelles (**ASIC vs FPGA; SRAM vs Flash**; VHDL, Tcl; ModelSim, Libero; specs: watchdog, ARINC 429, SPI...; synthèse) · Ch.4 Vérification fonctionnelle (architecture du testbench, générateurs de stimuli LFSR, checkers, scripts Tcl, simulation RTL/post-layout, timing, résultats) · Conclusion; Annexes A–D.

### R15 — FSS 2017, PV 20 kWc STEG (licence)
Ch.I Contexte général (STEG, EnR, solaire thermique vs PV, historique, principe) · Ch.II Composition d'un système PV (modules, onduleurs, câblage DC/AC, protections, mise à la terre) · Ch.III **Étude de faisabilité et installation** (site et climat, consommation, choix modules et onduleur, coffrets DC/AC, **plans: schéma unifilaire, implantation, étiquetage**, production d'énergie, étude du coût) · Conclusion; Bibliographie; Annexes (logiciels, **tableau des normes**).
Method & numbers in section 4.3 below.

### R16 — ENSIT 2016, chaîne PV réseau (mastère)
Ch.I Générateurs PV (technologies, **modèle à une diode**, I-V/P-V, série/parallèle, effets T/E/Rs/Rsh, diodes by-pass/anti-retour, structures raccordées) · Ch.II Modélisation (hacheur boost, MPPT P&O, onduleur triphasé MLI sinus-triangle, réseau R-L, PLL, commande en courant, régulation du bus DC) · Ch.III Simulation MATLAB/Simulink (2 500 Wc = 10×250 Wc, profil d'éclairement variable) · Ch.IV Qualité de l'énergie (harmoniques, déséquilibre, creux, filtre actif parallèle, composantes symétriques, identification des courants perturbateurs, THD) · Conclusion; Références; Annexes. Front matter includes lists of abbreviations, indices and **nomenclature des grandeurs physiques**.

---

## 3. Canonical structure per sub-field (derived)

Universal skeleton seen in all 16 (order is stable across ISET licence and ingénieur):

```
Page de garde (République Tunisienne / Ministère de l'Enseignement Supérieur et de la Recherche Scientifique /
  Université / École / Département; "Rapport de Projet de Fin d'Études"; "en vue de l'obtention du diplôme de
  Licence appliquée en ... / Diplôme National d'Ingénieur en ..."; titre; "Réalisé par"; "Encadré par" (univ +
  entreprise); logo entreprise; "Soutenu le ... devant le jury" (président, rapporteur, encadrant); "Année universitaire 20XX/20XX")
Dédicaces (one per student in binômes) · Remerciements · Résumé / Abstract (+ ملخص at many schools) + mots-clés
Table des matières · Liste des figures · Liste des tableaux · Liste des acronymes (+ Nomenclature for power/PV/control)
Introduction générale (1–2 p: contexte → problématique → objectif → plan of chapters)
Ch.1 Contexte / Cadre général du projet: présentation de l'organisme d'accueil, étude de l'existant,
     problématique, solution proposée, cahier des charges, (méthodologie / chronogramme Gantt)
Ch.2 État de l'art / Étude théorique of the technology
Ch.3 Étude / Dimensionnement / Conception (the engineering core: choices justified by comparison tables)
Ch.4 Réalisation / Implémentation / Simulation + Tests & validation (+ étude économique)
Conclusion générale et perspectives
Bibliographie (+ Webographie / Netographie as a separate list)
Annexes
```

Licence (ISET) reports: 3 chapters, 30–50 p hors annexes (ISET Kairouan guide). Ingénieur: 4–5 chapters, ≤ 70 p hors annexes (ENIT TIC template states PFA1 30 / PFA2 50 / PFE 70). Every chapter opens with "Introduction" and closes with "Conclusion" sub-sections (seen in R1, R2, R6, R10, R14 — near-universal).

### 3.1 Automatisme / informatique industrielle (R6, R7, R9, R10, R11, R12, M2)

1. **Présentation de l'entreprise** — fiche d'identité, organigramme, produits, **description du procédé de production** (step list or synoptique).
2. **Étude de l'existant** — how it works today (often relay logic, old OMRON/S7-200/S7-300), with an **existing I/O table** and existing GRAFCET (R6).
3. **Problématique → solutions proposées → solution retenue** (explicit 3-step argument).
4. **Cahier des charges** + **analyse fonctionnelle**: bête à cornes, diagramme pieuvre (FP/FC), SADT A-0/A0, FAST (R7, R11, R13).
5. **Choix du matériel** — automate (S7-1200 1214C / S7-300 / S7-1500 / S7-416; comparison table of gammes or vs Arduino with prix in DT), modules TOR/analogiques, IHM (KTP700, TP1500, MP277), capteurs (PT100, 4–20 mA transmitters, ultrason, poires de niveau), pré-actionneurs (contacteurs, variateurs), justification of each.
6. **Table des entrées/sorties** (mnémonique | adresse %I0.0/%Q0.0/%IW64 | type TOR/ANA | description/rôle). ESPRIT variant: Entrée | Équipement et rôle | Sortie | Équipement et rôle.
7. **GRAFCET** — point de vue système / partie opérative / partie commande (= niveaux 1 et 2); structured as **GRAFCET de sécurité (AU), GRAFCET de conduite (Auto/Manu, init), GRAFCET de production (normal)**, sometimes **GRAFCET de défauts**; tables "étape | action | réceptivité"; **équations des étapes et des sorties** (R10) when translating to Ladder. Optionally GEMMA (R9).
8. **Programmation TIA Portal** — configuration matérielle (screenshot), table des variables API, blocs OB1/FC/FB/DB, Ladder (CONT) mostly, SCL for calculations (KPI, scaling); NORM_X/SCALE_X or SCALE/UNSCALE for analogue (0–27648).
9. **Câblage** — module d'entrées / sorties / analogiques (schémas, WinRelais/QElectroTech/SEE Electrical).
10. **Supervision** — WinCC (Basic/Advanced/Professional/Unified/flexible) or LabVIEW: vue d'accueil, vue process/synoptique, vue alarmes, courbes/trends, gestion utilisateurs; communication PROFINET/PROFIBUS/OPC.
11. **Simulation/validation** — S7-PLCSIM, Factory I/O, NetToPLCsim.
12. **Étude économique** (devis in DT) — R6, R12.
13. Annexes: programme Ladder complet, table des mnémoniques, plans d'armoire, datasheets.
- Electrical-cabinet variant (R7, R8): add **bilan de puissance** (Pi, Ku, Ks, Ke → S → transfo normalisé), choix protections, sections, ΔU, Icc, schéma unifilaire, CANECO/DIALux notes.

### 3.2 Électronique / systèmes embarqués / IoT (R5, R12, R13, R14 + non-TN ENSA/EST for PCB detail)

1. Contexte + cahier des charges (functional/non-functional, often bête à cornes/pieuvre in ISET).
2. État de l'art / solutions existantes on the market.
3. **Architecture matérielle** — schéma synoptique / schéma bloc (alimentation → acquisition → traitement → communication → actionneurs/affichage).
4. **Choix des composants** with **tableaux comparatifs**: µC (Arduino/ATmega328, Mega 2560, ESP32, STM32, PIC16F877, Raspberry Pi; criteria: fréquence, mémoire, E/S, ADC, connectivité, consommation, prix DT); capteurs (DHT22 vs DHT11, etc.); communication (SIM900/GSM, Wi-Fi, LoRa, BLE); FPGA: ASIC vs FPGA, SRAM vs Flash (R14).
5. **Étude théorique des blocs** — alimentation (LM7805/LM317, pont redresseur), isolation (PC817/MOC3021), puissance (triac BTA16, MOSFET IRF), dimensioning equations numbered (converter: inductance, condensateurs, ESR, Rsense — ENSA report has eqs 3.1–3.27).
6. **Schéma électrique** (Proteus ISIS dominant in ISET; Altium in ingénieur/industry; KiCad rare in found reports) + **simulation** (ISIS, LTspice, ADS for RF).
7. **PCB** — routage (ARES / Altium), vue 3D, typon, fabrication (insolation / transfert toner), photos.
8. **Firmware** — organigrammes (flowcharts) per mode, Arduino IDE / STM32CubeIDE, code excerpts (full code in annexe); cloud/IoT dashboard if any.
9. **Tests et mesures** — oscilloscope captures, analyseur de spectre/réseau (R5), validation tables. Weak spot in many reports (R12, R13 have no test section — a jury criticism).
10. Étude économique / coût (nomenclature with prix).
11. Annexes: **datasheets** (universal), nomenclature (BOM), code source, typons.

### 3.3 Énergies renouvelables / photovoltaïque (R15, R16, M1)

Engineering/licence "installation" flavour (R15, M1):
1. Contexte: STEG / ANME, programme PROSOL ELEC, EnR in Tunisia; présentation de l'entreprise (STEG district, installateur agréé like Africa Solar).
2. Généralités PV (effet PV, technologies mono/poly/amorphe, I-V, influence E et T).
3. Composition d'un système (modules, onduleur, câbles DC/AC, protections: fusibles, parafoudres, interrupteur-sectionneur DC, DDR, mise à la terre).
4. **Étude de site**: coordonnées, irradiation (PVGIS/Meteonorm/PVsyst), orientation/inclinaison (Google Earth Pro), ombrages.
5. **Bilan de consommation** (factures STEG kWh/an) → **puissance crête**.
6. **Dimensionnement**: nombre de modules, modules en série (tension) / chaînes en parallèle (courant), compatibilité onduleur, sections câbles + ΔU.
7. **Simulation PVsyst** (rapport: production annuelle, PR, pertes, diagramme des pertes).
8. Plans: **schéma unifilaire**, implantation, étiquetage.
9. **Étude économique**: coût DT/kWc, économie annuelle, temps de retour (simple payback; formal VAN/TRI rarely computed — upgrade opportunity).
10. Annexes: fiches techniques module/onduleur, rapport PVsyst, tableau des normes.

Research/mastère "control" flavour (R16): modèle à une diode → hacheur boost + MPPT (P&O, INC) → onduleur MLI + PLL + régulateurs PI (repère dq) → Simulink → qualité d'énergie (THD, filtre actif).

### 3.4 Télécommunications / réseaux mobiles (R1, R2, R3, R4, M3)

Highly stable, Tunisie Télécom-hosted pattern:
1. Cadre du projet: présentation de Tunisie Télécom (or Ooredoo/Orange), existant, problématique, objectifs, chronogramme.
2. État de l'art technology chapter (GSM→UMTS→HSPA→LTE→LTE-A→5G; architecture E-UTRAN/EPC or NG-RAN/5GC; interface air OFDMA/SC-FDMA, trame, RB, canaux; MIMO; AMC; CA; QoS/QCI).
3. **Dimensionnement**: processus (pré-dimensionnement → couverture → capacité → optimisation); **bilan de liaison UL/DL** (MAPL), marges (pénétration, shadowing, interférence, body loss), modèles de propagation (Okumura-Hata, COST-231 Hata, Walfisch-Ikegami; for 5G 3GPP TR 38.901 UMa/UMi expected), rayon de cellule, surface hexagonale tri-sectorielle, **nombre de sites = max(couverture, capacité)**; trafic par abonné.
4. **Outil logiciel** developed by the student (Java/C#/Python): besoins, UML (cas d'utilisation, séquences, classes), MVC, interfaces screenshots. (Almost every TT-hosted PFE adds this — it is the "ingénieur contribution".)
5. **Planification Atoll** (projet, système de coordonnées UTM, cartes/MNT/clutter, ajout de sites, paramètres secteurs: azimut/tilt/hauteur, prédictions RSRP/SINR/débit, affectation PCI, optimisation tilt/azimut), comparison tool vs Atoll.
6. Optimisation / KPI / drive test where present (CSSR, drop rate, HOSR, débit; thresholds like >95 % / <2 %, R3); drive-test tools (TEMS, Nemo, Genex Probe) expected but not seen in text.
7. Annexes: tableaux MCS/CQI, PRB par bande, captures Atoll, commandes AT.
Simulation stacks for academic variants: MATLAB, NS-3 (not observed in found TN reports; include as optional).

### 3.5 Électronique numérique / FPGA (R14)
Context + normative chapter (DO-254) → flot de conception (cycle en V) → spécification fonctionnelle (interfaces: SPI, ARINC 429, watchdog) → choix cible → synthèse → **vérification** (testbench, stimuli, checkers, couverture, régression, post-layout, timing) → résultats. Annexes: scénarios de test, planning.

### 3.6 Biomédical / instrumentation — GAP
No Tunisian open-text PFE found (ISTMT/ISBS/ENIM). Expected structure by analogy (electronics pattern + domain items): contexte clinique/hôpital, principe physiologique, chaîne d'acquisition (capteur → amplificateur d'instrumentation → filtrage (passe-bande, notch 50 Hz) → CAN → µC), sécurité électrique patient (IEC 60601-1), traitement du signal (MATLAB), validation sur simulateur/patient sain, for maintenance topics: GMAO, inventaire, maintenance préventive/corrective, contrôle qualité. For métrologie: chaîne de mesure, étalonnage, incertitudes (GUM, ISO/IEC 17025). Flag as unverified in the skill.

---

## 4. Technical conventions observed

### 4.1 Notation and units
- Units always explicit in tables and figure axes (ISET Kairouan guide: "unités obligatoires"). dB / dBm / dBi; MHz/kHz; Mbit/s or Mbps (both seen); kWc for PV peak power (Tunisian/French usage, not kWp); kVA, kW, A, mm², bar, °C, tr/min; prices in **DT** (dinar tunisien).
- Decimal comma in French prose, but decimal point often leaks into tables (R1) — inconsistency to avoid: use `siunitx` with `output-decimal-marker={,}`.
- Equations numbered per chapter: (III.1), (3.1). R2 numbers equations by chapter but figures continuously — mixed numbering is common; skill should number all three per chapter.
- Variables italic with roman descriptive subscripts (P_{Tx}, L_{max}, I_{cc}, V_{co}, U_{mpp}, K_u, K_s).
- Acronyms list in front matter; English acronyms in French text (MAPL, EIRP, SINR, MPPT, PLC/API).
- Mastère/power: a dedicated **Nomenclature** (symbols + units) list (R16).

### 4.2 Recurrent equations by field
- **Bilan de puissance (NF C 15-100 practice)**: P_a = P_n/η; S = P/cos φ; S_utilisée = Σ(K_u·S)·K_s; S_transfo = K_e·S_utilisée (K_e ≈ 1,2–1,25), round up to normalised rating (63/100/160/250/400/630 kVA). I_B = S/(√3·U). Section via lettre de sélection and K = K1·K2·K3, I_z ≥ I_n/K. ΔU = b(ρ L cos φ/S + λ L sin φ) I_B, limits 3 % éclairage / 5 % autres (public network), 6 %/8 % private HTA/BT. Icc via R/X sums of upstream network + transfo + câbles.
- **PV (R15)**: P_c = E_annuelle / productible spécifique (e.g., 32 556 kWh/an ÷ 1 600 kWh/kWc/an ≈ 20,3 kWc); N_modules = P_c/P_module; N_série bounded by U_co(−5 °C)·1,15–1,12 ≤ U_max,onduleur and U_mpp(70–80 °C) ≥ U_mpp,min (β ≈ −0,32 %/°C); N_parallèle = E(I_max / (1,25·I_cc)); S_câble = ρ·L·I/(ε·U), ΔU_DC ≤ 3 % (1 % recommended). Isolated sites: batterie C = E·N_autonomie/(DoD·U).
- **PV model (R16)**: I = I_ph − I_0[exp((V+R_sI)/(nV_T)) − 1] − (V+R_sI)/R_sh; FF, η; boost V_s = V_e/(1−α).
- **LTE link budget (R1/R2)**: EIRP = P_Tx + G_Tx − L_Tx; sensibilité = N_th + NF + SINR_req (N_th = −174 dBm/Hz + 10 log B, B_RB = 180 kHz); MAPL = EIRP − S_Rx − L_Rx − marges + gains; Okumura-Hata L = 69,55 + 26,16 log f − 13,82 log h_b − a(h_m) + (44,9 − 6,55 log h_b) log d; COST-231 for 1,5–2 GHz; R = 10^α; surface site tri-sectoriel = 1,95·R² (hexagonal: 9√3/8·R²); N_sites = ⌈S_zone/S_site⌉; capacity N_sites = N_abonnés/abonnés_par_site; cell throughput = BW × efficacité spectrale.
- **Automatisme**: equations of GRAFCET steps X_i = (X_{i−1}·R_{i−1} + X_i)·¬X_{i+1}; analogue scaling y = (x/27648)·(max−min)+min; KPIs TRS = Tdispo × Tperf × Tqualité, MTBF = temps de bon fonctionnement / nb pannes, MTTR = temps de réparation / nb pannes.

### 4.3 Figures and diagrams
- Captions "Figure X.Y : Légende [réf]" and "Tableau X.Y : Légende" — space before colon (French typography), figure caption below, table caption (in ISET Kairouan guide) also below, 12 pt italic centred; in LaTeX many put table captions above — pick one and be consistent.
- Diagram types to support: schéma synoptique / bloc (TikZ), GRAFCET (TikZ — no mainstream package; draw with TikZ nodes or include from AUTOMGEN/TIA screenshots), schéma unifilaire, schéma électrique (circuitikz for small circuits; real reports use Proteus/Altium/QElectroTech screenshots), SADT/pieuvre/bête à cornes/FAST (TikZ), UML (cas d'utilisation, classes, séquence — TikZ-uml or images), Gantt (pgfgantt), I-V/P-V curves and PVsyst plots (pgfplots or images), Atoll coverage maps (images), architecture réseau LTE/5G (TikZ).
- Screenshots dominate the réalisation chapters (TIA Portal config, WinCC views, Atoll predictions, PVsyst report pages). Skill should generate placeholders with precise captions.

### 4.4 Tables
- I/O table (Mnémonique | Adresse | Type | Désignation), table des variables API, comparatifs (critère × alternatives, last row "Choix"), bilan de puissance (Récepteur | Pn | η | cos φ | Ku | Ks | Pa | Qa | S), nomenclature/BOM (Réf | Désignation | Valeur | Boîtier | Qté | Prix unitaire DT | Total), devis/étude économique, link budget (Paramètre | UL | DL | Unité), KPI thresholds, PVsyst results summary.

### 4.5 Standards cited (observed → expected)
Observed in Tunisian corpus: NF C 15-100; UTE C 15-712-1; NF C 15-400; UTE C 61-740-51; IEC 61215; DIN VDE 0126-1-1; IEC 61000-3-2 (R15); IEC 60439-1 (R8); 3GPP Rel. 5–11 (R1, R2), modèles EPA/EVA/ETU; RTCA DO-254 (R14); ISA-TR88.00.02 / PackML, GEMMA (ADEPA), NF E60-182 (R9); AFNOR signals 0–10 V/4–20 mA (R6); ISO 9001/ISO/TS 16949/ISO 14001 (company context, R11). Non-TN comparison: IEC 60848 (GRAFCET).
**Frequently missing but jury-expected**: IEC 61131-3 (PLC languages — none of the TN automation reports cited it), IEC 60848 (GRAFCET), IEC 60617 (symbols), IEC 61439 (replaced 60439), IEC 62446 (PV commissioning), IEC 60364 (international NF C 15-100), STEG cahier des charges de raccordement BT/MT, 3GPP TS 36.xxx / TS 38.xxx / TR 38.901 by number, IEC 60601-1 (biomédical). The skill should cite these by number where relevant.

### 4.6 Bibliography
Numbered [1], [2] in order of citation (IEEE style; ENIT template uses IEEEtran), with **separate "Webographie"/"Netographie"** list — a Tunisian hallmark (R1, R2, R6, R9, R14). ISET Kairouan guide asks alphabetical author order and access dates for web sources. R6 even splits "ouvrages / webographie / logiciels". Datasheets cited as manufacturer references.

### 4.7 Annexes (observed)
Programme complet (Ladder pages, STEP 7/TIA export), table des mnémoniques, datasheets (always), plans d'armoire/schémas de câblage, notes de calcul (CANECO), rapports DIALux/PVsyst, tableaux de référence (MCS, PRB, sections, coefficients K), captures de l'outil, GEMMA, planning. Typical guidance: don't pad with annexes.

---

## 5. Common jury criticisms / defects (from guides + defects observed in the corpus)

From ISET Kairouan GE guide (https://www.slideshare.net/slideshow/guide-pfe-ge-gmpdf/251900330): use "nous", never "je"; "Deuxième" not "2ème"; "etc." not "etc..."; "M." not "Mr"; no superlatives/exclamation marks; no unexplained acronyms; sentences 15–20 words; no line starting with punctuation; every bibliography entry must be cited and vice versa; units mandatory; padding with annexes penalised; introduction ≤ 2 p, conclusion ≤ 1 p; chapters start on a new page; Times 12, interligne 1,5, marges 2 cm (+0,5 reliure), header = titre du projet, footer = ISET | page | entreprise.

Defects actually seen in the reports (what the skill must prevent):
1. Inconsistent versions/references (TIA Portal V11 vs V13; CPU 314C-2 vs 314-2 in one report) — keep a single source of truth for hardware/software versions.
2. I/O addressing errors (outputs given %I addresses, missing "%", same tag H3 for two lamps — R6 and the non-TN REMITEC).
3. Text references to the wrong figure number; numbering gaps/duplicates (two "IV.4.1" sections in R2; chapter IV empty and "VI" after IV in R11; "VIII" missing from TOC in R6) — use LaTeX \label/\ref only.
4. BOM values contradicting text (320 Ω vs 380 Ω; triac type changing).
5. No measured test results — "la carte fonctionne" without oscilloscope captures or a validation table (R12, R13, EST Agadir).
6. Bilan de puissance or étude économique missing where expected; payback without discounting.
7. Standards not cited (IEC 61131-3, IEC 60848 absent in all TN automation reports).
8. Decimal point/comma mixing; missing units in tables.
9. Programme annexes as unreadable images; datasheets dumped wholesale.
10. Over-long theory chapters (generic LTE/PV textbook material) with thin personal contribution — juries ask "qu'avez-vous fait vous-même ?"; the TT telecom pattern answers this with a self-developed tool + Atoll validation.
11. Choice of components not justified by a comparison table with criteria.
12. Author/uploader mismatches and missing jury composition on cover (metadata hygiene).

---

## 6. Implications for the LaTeX skill

- Ship sub-field templates: `automatisme`, `electrotechnique-installation`, `embarque-iot`, `pv-installation`, `pv-commande`, `telecom-radio`, `fpga` with the chapter skeletons in section 3.
- Front matter generator: Tunisian cover page (République Tunisienne, Ministère, Université, École, Département, diploma wording, binôme, encadrants univ + entreprise, jury, année universitaire), dédicaces per author, remerciements, résumé FR/EN (+ AR optional), acronymes, nomenclature.
- Packages: babel[french], siunitx (decimal comma), circuitikz, tikz (GRAFCET, synoptique, SADT, pieuvre), pgfplots, pgfgantt, booktabs/longtable, glossaries or acronym, biblatex/IEEE with separate webography (`\printbibliography[type=online,title=Webographie]`), listings for Ladder/SCL/C code, hyperref, cleveref (French).
- Ready-made table macros: I/O table, comparatif, bilan de puissance, BOM, link budget, KPI.
- Lint rules from section 5 (je→nous, 2ème, etc..., Mr, superlatives, unit presence, ref integrity, version consistency, test section present, standards cited).

## Sources
All URLs inline above. Additional references: ENIT TIC Overleaf template https://www.overleaf.com/latex/templates/enit-tic-report-template/zttxvtcrmytf ; ENIS template https://de.sharelatex.com/latex/templates/national-school-of-engineers-of-sfax-enis-report/xjrnfvzfxqrn.pdf ; SUP'COM "Charte des projets de fin d'études" (June 2025, fetch timed out — not read) https://www.supcom.tn/storage/app/public/documents/June2025/J2WpbDFQtqfLDFqqsB9W.pdf ; ISET Nabeul "Guide projet" https://www.slideshare.net/slideshow/guide-projet-iset/15376099 ; ESPRIT report model https://pdfcoffee.com/modele-rapport-pfe-esprit-5-pdf-free.html .
