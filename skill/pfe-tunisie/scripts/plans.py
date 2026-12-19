"""Plans de chapitres par spécialité, issus des rapports tunisiens réels (voir reference/specialites/*.md).

Chaque plan = liste de chapitres ; chaque chapitre = (titre, [sections], consigne).
Les titres contiennent {projet} : le skill le remplace par le nom court du projet, car les titres génériques
(« Conception », « Réalisation ») sont une critique récurrente des jurys (notes INSAT).
"""

PLANS = {
"logiciel-scrum": {
  "nom": "Génie logiciel / web / mobile — Scrum (plan dominant depuis 2018)",
  "ref": "specialites/informatique.md",
  "chapitres": [
    ("Cadre général du projet {projet}", ["Présentation de l'organisme d'accueil", "Contexte du projet et problématique",
      "Étude et critique de l'existant", "Solution proposée", "Méthodologie de travail", "Planification prévisionnelle"],
     "Organisme ≤ 4 pages ; tableau comparatif de l'existant (\\begin{comparatif}) ; tableau des méthodologies → choix de Scrum justifié ; \\cyclescrum ; Gantt."),
    ("Analyse et spécification des besoins de {projet}", ["Identification des acteurs", "Besoins fonctionnels",
      "Besoins non fonctionnels", "Diagramme de cas d'utilisation global", "Backlog produit", "Planification des sprints",
      "Architecture générale de la solution"],
     "Backlog : \\begin{backlogproduit} ; planning : \\begin{planningsprints} ; architecture logique + physique."),
    ("Sprint 1 : {sprint1}", ["Backlog du sprint", "Spécification fonctionnelle", "Conception", "Réalisation",
      "Tests", "Revue du sprint"], "Fiche CU (\\begin{fichecu}) ; séquence système puis détaillé (PAS l'authentification comme vitrine) ; classes participantes ; captures selon UN scénario."),
    ("Sprint 2 : {sprint2}", ["Backlog du sprint", "Spécification fonctionnelle", "Conception", "Réalisation",
      "Tests", "Revue du sprint"], "Même structure que le sprint 1."),
    ("Déploiement, tests et validation de {projet}", ["Environnement de travail", "Architecture de déploiement",
      "Stratégie de tests et résultats", "Intégration et déploiement continus"],
     "Environnement LOGICIEL (tableau) ; le matériel seulement s'il influence l'application ; résultats de tests chiffrés."),
  ]},
"logiciel-2tup": {
  "nom": "Génie logiciel — 2TUP / RUP / cascade (plan classique)",
  "ref": "specialites/informatique.md",
  "chapitres": [
    ("Contexte général du projet {projet}", ["Présentation de l'organisme d'accueil", "Étude et critique de l'existant",
      "Problématique", "Solution proposée", "Choix méthodologique"], "\\deuxtup pour la figure 2TUP."),
    ("Analyse et spécification des besoins", ["Acteurs", "Besoins fonctionnels", "Besoins non fonctionnels",
      "Cas d'utilisation et raffinements"], "Une fiche CU par cas important."),
    ("Conception de {projet}", ["Architecture logique et physique", "Diagramme de déploiement", "Diagramme de classes",
      "Diagrammes de séquence", "Choix technologiques"], "Branche technique de 2TUP = choix technologiques justifiés."),
    ("Réalisation de {projet}", ["Environnement de travail", "Implémentation", "Présentation des interfaces", "Tests"],
     "Captures selon un scénario d'utilisation."),
  ]},
"data-ia": {
  "nom": "Data science / Intelligence artificielle — CRISP-DM",
  "ref": "specialites/data-ia.md",
  "chapitres": [
    ("Contexte général et méthodologie du projet {projet}", ["Présentation de l'organisme d'accueil",
      "Problématique métier et objectifs", "Étude de l'existant", "Solution proposée et pipeline général",
      "Méthodologie CRISP-DM", "Planification"], "\\crispdm + tableau « phase → chapitre → livrable » ; objectifs mesurables."),
    ("État de l'art", ["Concepts fondamentaux", "Travaux connexes", "Synthèse comparative et positionnement"],
     "Tableau approche × données × métrique × limites. Pas un cours : uniquement ce qui sert le projet."),
    ("Compréhension et préparation des données", ["Sources et collecte des données", "Description et exploration",
      "Qualité des données", "Nettoyage et ingénierie des caractéristiques", "Partition des données"],
     "\\begin{jeuxdonnees} ; protection des données (loi organique 2004-63) ; stratification ; garde contre la fuite de données."),
    ("Modélisation et évaluation", ["Modèle de référence", "Modèles candidats", "Protocole expérimental",
      "Optimisation des hyperparamètres", "Résultats comparatifs", "Analyse des erreurs et discussion"],
     "\\begin{resultatsmodeles} ; matrice de confusion ; AUCUN chiffre inventé : chaque valeur vient des expériences."),
    ("Déploiement et intégration de {projet}", ["Architecture de déploiement", "Service du modèle",
      "Intégration applicative", "Supervision"], "FastAPI/Flask, Docker, captures, latence mesurée."),
  ]},
"bi": {
  "nom": "Informatique décisionnelle (BI)",
  "ref": "specialites/informatique.md",
  "chapitres": [
    ("Contexte du projet décisionnel {projet}", ["Présentation de l'organisme d'accueil", "Systèmes opérationnels et limites",
      "Problématique et objectifs", "Méthodologie (Kimball / GIMSI)"], ""),
    ("Analyse des besoins et indicateurs", ["Acteurs et besoins", "Indicateurs de performance (KPI)", "Solutions existantes"], ""),
    ("Conception de l'entrepôt de données", ["Modèle dimensionnel", "Tables de faits et dimensions", "Granularité"],
     "Schéma en étoile / constellation (figure)."),
    ("Mise en place du processus ETL", ["Zone de préparation", "Transformation", "Chargement", "Validation"], ""),
    ("Restitution et tableaux de bord", ["Tableaux de bord", "Analyse des résultats"], "Chaque tableau de bord répond à un KPI énoncé."),
  ]},
"reseaux-cyber": {
  "nom": "Réseaux / cybersécurité / DevOps",
  "ref": "specialites/informatique.md",
  "chapitres": [
    ("Étude préalable du projet {projet}", ["Présentation de l'organisme d'accueil", "Architecture existante",
      "Critique de l'existant", "Problématique et objectifs", "Méthodologie"], "Schéma de l'architecture existante."),
    ("État de l'art et choix des outils", ["Concepts fondamentaux", "Étude comparative des solutions", "Choix retenus"],
     "Tableaux comparatifs d'outils (ex. Wazuh / ELK / Splunk)."),
    ("Spécification et architecture cible", ["Besoins", "Architecture cible", "Topologie et plan d'adressage"], ""),
    ("Mise en place de {projet}", ["Installation et configuration", "Intégration", "Automatisation"],
     "Configurations longues en annexe."),
    ("Tests et validation", ["Scénarios de test", "Résultats", "Discussion"], "Attaques simulées, bascule, charge : résultats mesurés."),
  ]},
"mecanique-conception": {
  "nom": "Génie mécanique / électromécanique — conception",
  "ref": "specialites/mecanique.md",
  "chapitres": [
    ("Présentation de l'entreprise et cadre du projet {projet}", ["Présentation de l'entreprise", "Processus de fabrication",
      "Étude de l'existant", "Problématique et cahier des charges", "Planification"], ""),
    ("Étude bibliographique", ["Généralités", "Solutions existantes sur le marché", "Synthèse"], ""),
    ("Analyse fonctionnelle", ["Analyse du besoin", "Analyse fonctionnelle externe", "Caractérisation des fonctions de service",
      "Cahier des charges fonctionnel", "Analyse fonctionnelle interne"],
     "\\betecornes, \\pieuvre, \\begin{cdcf}, \\sadt, \\begin{fast}."),
    ("Recherche et choix des solutions", ["Solutions envisagées par fonction technique", "Matrice de décision",
      "Solution retenue"], "\\begin{matricedecision} avec critères pondérés ; \\choix sur la colonne gagnante."),
    ("Conception détaillée et dimensionnement de {projet}", ["Description de la solution retenue", "Modélisation CAO",
      "Dimensionnement des éléments", "Choix des composants"],
     "Formule → \\begin{avec} → \\AN → \\resultat → \\verif ; références catalogue."),
    ("Simulation numérique et validation", ["Modèle éléments finis", "Conditions aux limites et maillage", "Résultats",
      "Comparaison avec le calcul analytique"], "Convergence du maillage ; facteur de sécurité."),
    ("Étude économique", ["Nomenclature et coûts", "Gains attendus", "Temps de retour"], "\\begin{nomenclature} en DT."),
  ]},
"industriel-lean": {
  "nom": "Génie industriel — Lean / amélioration continue (DMAIC)",
  "ref": "specialites/industriel-maintenance.md",
  "chapitres": [
    ("Présentation de l'entreprise et cadrage du projet {projet}", ["Présentation de l'entreprise", "Problématique (QQOQCP)",
      "Objectifs et périmètre (SIPOC)", "Démarche adoptée et planification"], "\\dmaic."),
    ("État de l'art du Lean Manufacturing", ["Principes du Lean", "Outils mobilisés"], "Uniquement les outils utilisés."),
    ("Définition et mesure de la performance actuelle", ["Choix de la famille de produits", "Cartographie des flux actuelle (VSM)",
      "Chronométrage et indicateurs (TRS)"], "TRS = TD × TP × TQ (NF E60-182)."),
    ("Analyse des causes", ["Diagramme d'Ishikawa", "Analyse des 5 pourquoi", "Analyse de Pareto"], "\\ishikawa."),
    ("Amélioration et contrôle", ["Plan d'actions", "Mise en œuvre (SMED, 5S, implantation)", "Cartographie future (VSD)",
      "Standardisation et suivi"], ""),
    ("Évaluation des gains", ["Gains quantitatifs", "Gains qualitatifs"], "Gains en DT/an, m², points de TRS."),
  ]},
"maintenance": {
  "nom": "Maintenance industrielle",
  "ref": "specialites/industriel-maintenance.md",
  "chapitres": [
    ("Présentation de l'entreprise et du projet {projet}", ["Présentation de l'entreprise", "Processus de production",
      "Problématique et objectifs"], ""),
    ("Généralités sur la maintenance", ["Définitions (NF EN 13306)", "Types et niveaux de maintenance", "Méthode AMDEC"], ""),
    ("Analyse de l'existant", ["Historique des pannes", "Analyse ABC", "Indicateurs FMD", "Modèle de Weibull"], ""),
    ("Analyse AMDEC de la machine critique", ["Décomposition fonctionnelle", "Grille de cotation", "Tableau AMDEC",
      "Hiérarchisation des modes de défaillance"], "\\begin{landscape}\\begin{amdec} … \\criticite{C}."),
    ("Plan de maintenance préventive", ["Actions préventives", "Plan de maintenance", "Gestion des pièces de rechange",
      "Évaluation des gains"], "\\begin{planmaintenance}."),
  ]},
"genie-civil": {
  "nom": "Génie civil — bâtiment en béton armé",
  "ref": "specialites/genie-civil.md",
  "chapitres": [
    ("Présentation du projet {projet}", ["Situation et description architecturale", "Intervenants", "Données géotechniques"], ""),
    ("Conception structurale", ["Choix du système porteur", "Choix des planchers", "Joints et contraintes architecturales"], ""),
    ("Caractéristiques des matériaux et hypothèses de calcul", ["Béton", "Acier", "Hypothèses (BAEL 91 modifié 99)"], ""),
    ("Évaluation des charges et prédimensionnement", ["Charges permanentes", "Charges d'exploitation", "Prédimensionnement"], ""),
    ("Modélisation et descente de charges", ["Modélisation sur Arche Ossature", "Descente de charges"], ""),
    ("Calcul des éléments de la structure", ["Nervure", "Poutre continue", "Poteau", "Semelle isolée", "Escalier"],
     "Calcul manuel complet d'un élément par famille + \\begin{ferraillage} pour les autres ; comparaison manuel / logiciel."),
    ("Estimation du coût du gros œuvre", ["Métré", "Estimation"], "\\begin{metre}."),
  ]},
"energetique": {
  "nom": "Génie énergétique (bilan, dimensionnement, audit)",
  "ref": "specialites/mecanique.md",
  "chapitres": [
    ("Présentation du site et problématique énergétique de {projet}", ["Présentation de l'entreprise", "Situation énergétique",
      "Problématique et objectifs"], ""),
    ("Généralités et état de l'art", ["Principes", "Technologies"], ""),
    ("Données de base et bilan énergétique", ["Données climatiques", "Hypothèses", "Bilan"], ""),
    ("Dimensionnement des équipements", ["Choix technologiques", "Dimensionnement", "Simulation"], ""),
    ("Étude technico-économique", ["Investissement", "Économies", "Temps de retour, VAN, TRI"], ""),
  ]},
"procedes": {
  "nom": "Génie des procédés / chimique",
  "ref": "specialites/mecanique.md",
  "chapitres": [
    ("Présentation de l'usine et description du procédé", ["Présentation", "Description du procédé", "Problématique"], "Schéma de procédé (PFD) ; réactions avec \\ce{}."),
    ("Étude bibliographique", ["Opérations unitaires", "Thermodynamique et cinétique"], ""),
    ("Bilans de matière et d'énergie", ["Base de calcul", "Bilans de matière", "Bilans énergétiques"], ""),
    ("Diagnostic et dimensionnement", ["Diagnostic de l'unité", "Dimensionnement", "Simulation et comparaison"], ""),
    ("Étude économique et sécurité", ["Coûts", "Hygiène, sécurité, environnement"], ""),
  ]},
"automatisme": {
  "nom": "Automatisme / informatique industrielle",
  "ref": "specialites/electrique.md",
  "chapitres": [
    ("Présentation de l'entreprise et du procédé", ["Présentation de l'entreprise", "Description du procédé",
      "Étude de l'existant", "Problématique et solution retenue"], "Table des E/S existante si elle existe."),
    ("Cahier des charges et analyse fonctionnelle", ["Cahier des charges", "Analyse fonctionnelle", "Modes de marche et d'arrêt"],
     "GEMMA si pertinent."),
    ("Choix du matériel", ["Choix de l'automate", "Choix des capteurs et préactionneurs", "Choix de l'interface homme-machine"],
     "Tableaux comparatifs avec prix en DT."),
    ("Programmation et simulation de {projet}", ["Table des entrées/sorties", "GRAFCET de sécurité, de conduite et de production",
      "Programmation sous TIA Portal", "Simulation et validation"], "\\begin{tableES} ; IEC 60848, IEC 61131-3 cités."),
    ("Supervision et étude économique", ["Architecture de supervision", "Vues de supervision", "Étude économique"], ""),
  ]},
"electrotechnique": {
  "nom": "Électrotechnique — installation BT, armoire, TGBT",
  "ref": "specialites/electrique.md",
  "chapitres": [
    ("Présentation du projet {projet}", ["Présentation de l'entreprise", "Description de l'installation", "Cahier des charges"], ""),
    ("Étude d'éclairage", ["Notions photométriques", "Choix des luminaires", "Simulation DIALux"], ""),
    ("Bilan de puissance et dimensionnement", ["Bilan de puissance", "Choix du transformateur", "Sections des câbles",
      "Chutes de tension", "Courants de court-circuit", "Choix des protections"], "\\begin{bilanpuissance} ; NF C 15-100."),
    ("Réalisation et essais", ["Matériel", "Montage et câblage", "Essais et mise en service"], ""),
  ]},
"photovoltaique": {
  "nom": "Énergie photovoltaïque — installation",
  "ref": "specialites/electrique.md",
  "chapitres": [
    ("Contexte du projet {projet}", ["Présentation de l'entreprise", "Contexte énergétique tunisien", "Problématique et objectifs"], ""),
    ("Généralités sur les systèmes photovoltaïques", ["Effet photovoltaïque", "Composants d'une installation", "Protections"], ""),
    ("Étude du site et dimensionnement", ["Étude du site", "Bilan de consommation", "Dimensionnement du générateur",
      "Dimensionnement des câbles et protections"], "UTE C15-712-1 ; ΔU_DC ≤ 3 %."),
    ("Simulation et étude économique", ["Simulation PVsyst", "Schémas et plans", "Étude économique (VAN, TRI)"], ""),
  ]},
"embarque": {
  "nom": "Électronique / systèmes embarqués / IoT",
  "ref": "specialites/electronique-telecom.md",
  "chapitres": [
    ("Contexte et cahier des charges de {projet}", ["Présentation de l'organisme", "Problématique", "Cahier des charges"], ""),
    ("État de l'art", ["Solutions existantes", "Technologies"], ""),
    ("Conception matérielle", ["Architecture matérielle", "Choix des composants", "Étude des blocs", "Schéma électrique et PCB"],
     "Tableaux comparatifs des composants ; \\usepackage{circuitikz} pour les petits circuits."),
    ("Développement logiciel embarqué", ["Architecture logicielle", "Organigrammes", "Implémentation"], "Code complet en annexe."),
    ("Tests, mesures et validation", ["Protocole de test", "Résultats de mesure", "Étude économique"],
     "Tableau test | attendu | mesuré | ✓ ; consommation MESURÉE."),
  ]},
"telecom": {
  "nom": "Télécommunications / réseaux mobiles",
  "ref": "specialites/electronique-telecom.md",
  "chapitres": [
    ("Cadre du projet {projet}", ["Présentation de l'opérateur", "Étude de l'existant", "Problématique et objectifs"], ""),
    ("État de l'art de la technologie", ["Architecture", "Interface radio", "Qualité de service"], "Spécifications 3GPP citées par numéro."),
    ("Dimensionnement du réseau", ["Processus de dimensionnement", "Dimensionnement de couverture (bilan de liaison)",
      "Dimensionnement de capacité", "Nombre de sites"], "\\begin{bilanliaison}."),
    ("Conception et réalisation de l'outil de dimensionnement", ["Spécification des besoins", "Conception", "Réalisation"], ""),
    ("Planification et validation", ["Planification sous Atoll", "Comparaison outil / Atoll", "Optimisation"], ""),
  ]},
"fpga": {
  "nom": "Électronique numérique / FPGA",
  "ref": "specialites/electronique-telecom.md",
  "chapitres": [
    ("Contexte et normes du projet {projet}", ["Contexte", "Normes applicables", "Présentation du projet"], ""),
    ("Flot de conception et de vérification", ["Cycle en V", "Méthodes de vérification"], "\\cycleenV."),
    ("Spécification et conception", ["Spécification fonctionnelle", "Choix de la cible", "Architecture", "Synthèse"], ""),
    ("Vérification fonctionnelle et résultats", ["Banc de test", "Couverture", "Résultats"], ""),
  ]},
"gestion": {
  "nom": "Gestion / économie / commerce (mémoire)",
  "ref": "specialites/gestion-humanites.md",
  "chapitres": [
    ("Cadre théorique et revue de la littérature", ["Concepts clés", "Revue de la littérature", "Hypothèses de recherche"], ""),
    ("Méthodologie de la recherche", ["Démarche", "Terrain et échantillon", "Outils de collecte", "Outils d'analyse"], ""),
    ("Présentation et analyse des résultats", ["Description de l'échantillon", "Résultats", "Test des hypothèses"], ""),
    ("Discussion et recommandations", ["Discussion", "Recommandations managériales", "Limites"], ""),
  ]},
"stage-gestion": {
  "nom": "Rapport de stage (gestion, licence appliquée)",
  "ref": "specialites/gestion-humanites.md",
  "chapitres": [
    ("Présentation de l'organisme d'accueil", ["Fiche signalétique", "Organisation", "Activités"], ""),
    ("Étude du service d'accueil", ["Présentation du service", "Procédures", "Analyse critique"], ""),
    ("Travaux réalisés et recommandations", ["Tâches réalisées", "Recommandations"], ""),
  ]},
"humanites": {
  "nom": "Humanités / éducation (mémoire de licence)",
  "ref": "specialites/gestion-humanites.md",
  "chapitres": [
    ("Cadre théorique", ["Concepts", "Revue de la littérature"], ""),
    ("Cadre empirique et méthodologique", ["Terrain", "Population", "Outils"], ""),
    ("Résultats et discussion", ["Résultats", "Discussion"], ""),
  ]},
}

FAMILLES = {
    "informatique": ["logiciel-scrum", "logiciel-2tup", "data-ia", "bi", "reseaux-cyber"],
    "mecanique-industriel": ["mecanique-conception", "industriel-lean", "maintenance", "energetique", "procedes"],
    "civil": ["genie-civil"],
    "electrique": ["automatisme", "electrotechnique", "photovoltaique"],
    "electronique-telecom": ["embarque", "telecom", "fpga"],
    "gestion-humanites": ["gestion", "stage-gestion", "humanites"],
}
PAQUETS = {"automatisme": ["circuitikz"], "electrotechnique": ["circuitikz"], "photovoltaique": ["circuitikz"],
           "embarque": ["circuitikz"], "procedes": ["[version=4]{mhchem}"], "genie-civil": ["stanli"],
           "data-ia": ["[french,ruled,linesnumbered]{algorithm2e}"]}
