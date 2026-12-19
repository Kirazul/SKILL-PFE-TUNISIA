"""Génère data/ecoles.json — le registre des établissements tunisiens (source de vérité du skill).

Chaque établissement = catégorie (valeurs par défaut) + différences observées.
`statut` : "verifie" (page de garde réelle vue), "partiel" (texte vu, mise en page non vue),
"deduit" (aucune source : modèle de la catégorie). Le skill DOIT dire à l'étudiant quand le
profil est "deduit" et lui demander le modèle officiel de son département s'il existe.

Lancer :  python data/build_ecoles.py   (réécrit data/ecoles.json)
"""
import json, pathlib

UNIV = {
    "utm":  ("Université de Tunis El Manar", "جامعة تونس المنار"),
    "ucar": ("Université de Carthage", "جامعة قرطاج"),
    "ut":   ("Université de Tunis", "جامعة تونس"),
    "uma":  ("Université de la Manouba", "جامعة منوبة"),
    "uso":  ("Université de Sousse", "جامعة سوسة"),
    "um":   ("Université de Monastir", "جامعة المنستير"),
    "us":   ("Université de Sfax", "جامعة صفاقس"),
    "uk":   ("Université de Kairouan", "جامعة القيروان"),
    "ug":   ("Université de Gabès", "جامعة قابس"),
    "ugf":  ("Université de Gafsa", "جامعة قفصة"),
    "uj":   ("Université de Jendouba", "جامعة جندوبة"),
    "uz":   ("Université Zitouna", "جامعة الزيتونة"),
    "uvt":  ("Université Virtuelle de Tunis", "الجامعة الافتراضية بتونس"),
    "dget": ("", ""),  # ISET : pas d'université, ligne DGET à la place
}

# ---------------------------------------------------------------- mise en page par défaut (profil commun)
MISE_EN_PAGE_COMMUNE = {
    "marge-haut": "2.5cm", "marge-bas": "2.5cm", "marge-gauche": "2.5cm", "marge-droite": "2.5cm",
    "reliure": "0cm", "interligne": "1.5", "espace-paragraphe": "6pt", "alinea": "0pt",
    "numero-page": "centre", "entete": "chapitre", "chapitre-style": "moderne",
    "chapitre-numeros": "arabe", "intro-conclusion-toc": "non", "legende-tableau": "dessus",
    "legende-style": "gras-italique", "legende-sep": "deuxpoints", "numerotation-objets": "chapitre",
    "couleur": "1F3864",
}
LIMINAIRES_COMMUNS = ["pagevalidation", "dedicaces", "remerciements", "resumes", "tables", "abreviations"]

# ---------------------------------------------------------------- catégories
CATEGORIES = {
    "ingenieur-public": {
        "garde": {"garde-entete": "logos", "garde-titre": "filets", "garde-cadre": "non",
                  "garde-blocs": "entete,departement,type,diplome,specialite,titre,auteurs,encadrants,organisme,jury,annee",
                  "jury-sur-garde": "oui", "label-auteurs": "Réalisé par",
                  "type-document": "Mémoire de Projet de Fin d'Études"},
        "biblio": "numerique", "dos-ordre": "fr,en,ar",
        "regles": {"pages_corps": "≈ 70 (≤ 70 hors annexes, modèle ENIT)"},
    },
    "prive-ingenieur": {
        "garde": {"garde-entete": "logos", "garde-titre": "filets", "garde-republique": "oui",
                  "garde-blocs": "entete,type,diplome,specialite,titre,auteurs,encadrants,organisme,jury,annee",
                  "jury-sur-garde": "oui", "type-document": "Rapport de Projet de Fin d'Études"},
        "biblio": "numerique", "dos-ordre": "fr,en",
        "regles": {"agrement": "Afficher le numéro d'agrément de l'établissement privé s'il figure sur le modèle (ex. ESIP « agréé sous le n° 05-2013 »)."},
    },
    "iset": {
        "garde": {"garde-entete": "logos", "garde-republique": "non", "garde-dget": "oui",
                  "garde-titre": "filets", "label-auteurs": "Élaboré par",
                  "label-enc-acad": "Encadreur ISET", "label-enc-pro": "Encadreur entreprise",
                  "garde-blocs": "entete,departement,type,diplome,specialite,titre,auteurs,encadrants,organisme,jury,annee",
                  "jury-sur-garde": "oui", "type-document": "Rapport de Projet de Fin d'Études"},
        "mise_en_page": {"marge-haut": "2cm", "marge-bas": "2cm", "marge-gauche": "2cm", "marge-droite": "2cm",
                         "reliure": "0.5cm", "numero-page": "droite"},
        "biblio": "numerique", "dos-ordre": "fr,en,ar",
        "liminaires": ["dedicaces", "remerciements", "abreviations", "resumes", "tables"],
        "regles": {"pages_corps": "30 à 50 selon l'ISET (Nabeul ≤ 30, Kairouan 30–50, Béja 30–50)",
                   "plagiat_max": "< 15 % hors bibliographie (plateforme DGET PlagPrevent)",
                   "note": "Aucun modèle DGET commun : la page de garde est « fournie par le département ». Demander le modèle à l'étudiant ; à défaut, profil ci-dessous."},
    },
    "institut-universitaire": {
        "garde": {"garde-entete": "logos", "garde-titre": "filets",
                  "garde-blocs": "entete,departement,type,diplome,specialite,titre,auteurs,encadrants,organisme,jury,annee",
                  "jury-sur-garde": "non", "type-document": "Rapport de Projet de Fin d'Études"},
        "biblio": "numerique", "dos-ordre": "fr,en,ar",
    },
    "gestion": {
        "garde": {"garde-entete": "logos", "garde-titre": "simple", "label-auteurs": "Élaboré par",
                  "garde-blocs": "entete,type,diplome,specialite,titre,auteurs,encadrants,organisme,annee",
                  "jury-sur-garde": "non", "type-document": "Projet de Fin d'Études"},
        "biblio": "apa", "dos-ordre": "fr,en,ar",
        "liminaires": ["dedicaces", "remerciements", "resumes", "tables", "abreviations"],
    },
    "humanites": {
        "garde": {"garde-entete": "texte", "garde-titre": "simple", "label-auteurs": "Présenté par",
                  "label-encadres": "Sous la direction de", "garde-encadrants": "liste",
                  "garde-blocs": "entete,diplome,titre,type,auteurs,encadrants,annee",
                  "jury-sur-garde": "non", "type-document": "Mémoire de fin d'études"},
        "biblio": "apa", "dos-ordre": "ar,fr,en",
        "liminaires": ["dedicaces", "remerciements", "tables"],
    },
    "sante": {
        "garde": {"garde-entete": "logos", "garde-titre": "simple",
                  "garde-blocs": "entete,type,diplome,specialite,titre,auteurs,encadrants,annee",
                  "jury-sur-garde": "non", "type-document": "Mémoire de Projet de Fin d'Études"},
        "biblio": "auteur-annee", "dos-ordre": "fr,en,ar",
    },
}

def E(id, sigle, nom, univ, cat, ville, statut, sources=(), nom_ar="", garde=None, mep=None,
      liminaires=None, biblio=None, dos=None, regles=None, prive=False, logos=None, site="", niveaux=None):
    return {"id": id, "sigle": sigle, "nom": nom, "nom_ar": nom_ar, "universite_id": univ,
            "categorie": cat, "ville": ville, "prive": prive, "statut": statut, "sources": list(sources),
            "site": site, "niveaux": niveaux or [], "garde": garde or {}, "mise_en_page": mep or {},
            "liminaires": liminaires, "biblio": biblio, "dos-ordre": dos, "regles": regles or {},
            "logos": logos or {}}

ECOLES = [
    # ============================================================ écoles d'ingénieurs publiques
    E("enit", "ENIT", "École Nationale d'Ingénieurs de Tunis", "utm", "ingenieur-public", "Tunis", "verifie",
      ["https://www.overleaf.com/latex/templates/enit-tic-report-template/zttxvtcrmytf (dépt TIC, 2025)"],
      nom_ar="المدرسة الوطنية للمهندسين بتونس", site="enit.rnu.tn", niveaux=["ingenieur"],
      garde={"garde-cadre": "simple", "garde-republique": "non", "garde-ministere": "non",
             "garde-blocs": "entete,departement,type,auteurs,diplome,specialite,titre,organisme,jury,annee",
             "label-auteurs": "Présenté par", "label-organisme": "Entreprise d'accueil",
             "type-document": "Rapport de Projet de Fin d'Études"},
      mep={"numero-page": "centre"},
      liminaires=["pagevalidation", "dedicaces", "remerciements", "resumes", "tables", "abreviations"],
      regles={"pages_corps": "≤ 70 hors annexes (PFA1 30, PFA2 50)", "plagiat": "Compilatio ou PlagPrevent (seuil non publié)",
              "note": "Modèle vérifié = département TIC (anglais). Autres départements : demander le modèle Word du département."}),
    E("ensi", "ENSI", "École Nationale des Sciences de l'Informatique", "uma", "ingenieur-public", "Manouba", "deduit",
      ["pdfcoffee modelerapportensi (2020, second-hand)"], nom_ar="المدرسة الوطنية لعلوم الإعلامية", site="ensi-uma.tn",
      niveaux=["ingenieur"],
      garde={"label-code": "Code", "garde-code-position": "haut-droite",
             "type-document": "Rapport de Projet de Fin d'Études", "label-enc-acad": "Encadrant ENSI",
             "label-enc-pro": "Encadrant entreprise"},
      regles={"note": "Code du rapport « AAAA/II3/NN » (année/option-niveau/numéro). Signatures + cachets des deux encadrants (page de validation)."}),
    E("insat", "INSAT", "Institut National des Sciences Appliquées et de Technologie", "ucar", "ingenieur-public", "Tunis",
      "verifie", ["https://github.com/ahmedsilinii/INSAT-PFE-Report-Template (PageDeGarde + LastPage, 2025-2026)",
                  "INSAT Report Notes (Sfaxi & Yousfi, 2015)"],
      nom_ar="المعهد الوطني للعلوم التطبيقية والتكنولوجيا", site="insat.rnu.tn", niveaux=["ingenieur", "licence", "mastere"],
      garde={"garde-logos-inverses": "oui", "type-document": "Projet de Fin d'Études", "domaine": "en Sciences Appliquées et Technologie",
             "garde-blocs": "entete,type,diplome,specialite,titre,auteurs,organisme,jury,annee",
             "label-auteurs": "Présenté par", "label-organisme": "Accueilli par",
             "label-enc-acad": "Encadrant à l'INSAT", "label-enc-pro": "Encadrant à l'entreprise"},
      liminaires=["pagevalidation", "remerciements", "dedicaces", "resumes", "tables", "abreviations"],
      dos="ar,fr,en",
      regles={"note": "Le résumé intérieur doit être plus long et détaillé que celui du dos. 4e de couverture : titre + ملخص, Résumé, Abstract + encadré « Informations sur l'entreprise ». 2 à 3 diagrammes de séquence, pas l'authentification. « nous », jamais « je » ni « on ». Max 2 couleurs.",
              "dos_pied": "organisme"},
      logos={"etablissement": "https://raw.githubusercontent.com/ahmedsilinii/INSAT-PFE-Report-Template/main/assets/Logos/insat.png"}),
    E("supcom", "SUP'COM", "École Supérieure des Communications de Tunis", "ucar", "ingenieur-public", "Ariana", "partiel",
      ["memoireonline Dammak 2013", "https://supcom.tn (procédure plagiat ID.103, page Ingénieurs)"],
      nom_ar="المدرسة العليا للمواصلات بتونس", site="supcom.tn", niveaux=["ingenieur", "mastere"],
      garde={"garde-entete": "bilingue", "type-document": "Rapport de Projet de Fin d'Études",
             "mention-diplome": "Cycle de formation des ingénieurs en", "diplome": "Télécommunications",
             "label-titre": "Thème :", "label-encadres": "Encadrant(s)", "garde-encadrants": "liste",
             "label-organisme": "Travail proposé et réalisé en collaboration avec",
             "garde-blocs": "entete,type,diplome,specialite,titre,auteurs,encadrants,organisme,annee",
             "jury-sur-garde": "non"},
      regles={"plagiat_max": "10 % (Compilatio + Turnitin) ; rapport de similitude favorable relié dans chaque exemplaire",
              "depot": "5 copies papier + PDF + résumé au format Word", "note": "Option sur la page de garde (ex. « Option : Ingénierie des Réseaux »). SUP'COM relève de deux ministères (Enseignement supérieur + Technologies de la communication)."}),
    E("ept", "EPT", "École Polytechnique de Tunisie", "ucar", "ingenieur-public", "La Marsa", "deduit", [],
      nom_ar="المدرسة التونسية للتقنيات", site="ept.rnu.tn", niveaux=["ingenieur"],
      garde={"type-document": "Mémoire de Projet de Fin d'Études"},
      regles={"note": "Aucun modèle public trouvé : demander le modèle à la scolarité."}),
    E("enicarthage", "ENICarthage", "École Nationale d'Ingénieurs de Carthage", "ucar", "ingenieur-public", "Tunis",
      "verifie", ["freelances.tn PFA 2022-2023 (en-tête trilingue)"], nom_ar="المدرسة الوطنية للمهندسين بقرطاج",
      site="enicarthage.rnu.tn", niveaux=["ingenieur"],
      garde={"garde-entete": "bilingue", "garde-republique": "non", "label-auteurs": "Présenté par",
             "label-specialite": "Filière"}),
    E("enib", "ENIB", "École Nationale d'Ingénieurs de Bizerte", "ucar", "ingenieur-public", "Bizerte", "partiel",
      ["pdfcoffee rapport-pfe-dhia-gi2019 (2019)"], nom_ar="المدرسة الوطنية للمهندسين ببنزرت", site="enib.rnu.tn",
      niveaux=["ingenieur"],
      garde={"label-code": "N°", "garde-code-position": "haut-droite",
             "presente-a": "Présenté à l'École Nationale d'Ingénieurs de Bizerte",
             "mention-diplome": "pour obtenir le",
             "garde-blocs": "entete,type,presentea,diplome,specialite,auteurs,titre,jury,annee",
             "label-soutenu": "Présenté et soutenu le", "label-jury": "devant le jury d'examen"},
      regles={"code_format": "I<AA>-<NN> (ex. I19-15)"}),
    E("ensit", "ENSIT", "École Nationale Supérieure d'Ingénieurs de Tunis", "ut", "ingenieur-public", "Tunis", "partiel",
      ["pdfcoffee oumayma-pfe (2016)", "https://ensit.rnu.tn (Régime des études 2025-2026)"], site="ensit.rnu.tn", niveaux=["ingenieur", "mastere"],
      garde={"label-code": "Réf", "garde-code-position": "haut-droite", "type-document": "Rapport de Projet de Fin d'Études",
             "mention-diplome": "pour l'obtention du", "label-auteurs": "par", "label-soutenu": "Présenté et soutenu publiquement le",
             "label-enc-acad": "Encadrant ENSIT", "garde-blocs": "entete,type,diplome,specialite,auteurs,titre,jury,annee"},
      regles={"code_format": "Ing-<DEPT>-<AAAA>-<NN> (ex. Ing-GI-2016-13)", "analyse": "Tous les rapports (PFA, PFE, stage) sont analysés par des outils anti-plagiat et de détection d'IA (régime des études 2025-26) : texte original, concret, fondé sur le projet."}),
    E("enis", "ENIS", "École Nationale d'Ingénieurs de Sfax", "us", "ingenieur-public", "Sfax", "verifie",
      ["https://www.overleaf.com/latex/templates/national-school-of-engineers-of-sfax-enis-report/xjrnfvzfxqrn"],
      nom_ar="المدرسة الوطنية للمهندسين بصفاقس", site="enis.rnu.tn", niveaux=["ingenieur", "mastere"],
      garde={"garde-entete": "troiscolonnes", "garde-code-position": "entete", "label-code": "N° d'ordre",
             "presente-a": "présenté à l'École Nationale d'Ingénieurs de Sfax", "mention-diplome": "en vue de l'obtention du",
             "label-auteurs": "par", "garde-titre": "doublefilet", "couleur": "5B2C83",
             "garde-blocs": "entete,type,presentea,diplome,auteurs,titre,jury,annee"},
      regles={"code_format": "AAAA/<DEPT>-NNN (ex. 2015/DIMA-033) ; code formulaire ST-EN07/00",
              "note": "Guide interne DSE-03-09, page de garde DSE-03-10 (non publics) : demander le modèle au département. Copie finale signée par le président du jury."}),
    E("enetcom", "ENET'Com", "École Nationale d'Électronique et des Télécommunications de Sfax", "us", "ingenieur-public",
      "Sfax", "verifie", ["https://www.overleaf.com/latex/templates/enetcom-template/kmgfwggdmvgy (2019)",
                          "https://www.overleaf.com/latex/templates/enetcom-report-template-en/bxdbxhvcwxsk (2023)"],
      site="enetcom.rnu.tn", niveaux=["ingenieur", "mastere", "licence"],
      garde={"garde-entete": "troiscolonnes", "garde-code-position": "entete", "label-code": "N° d'ordre",
             "type-document": "Mémoire", "presente-a": "présenté à l'École Nationale d'Électronique et des Télécommunications de Sfax",
             "mention-diplome": "en vue de l'obtention du", "label-auteurs": "par", "garde-titre": "doublefilet",
             "label-soutenu": "Soutenu le", "label-jury": "devant la commission d'examen",
             "garde-blocs": "entete,type,presentea,diplome,specialite,auteurs,titre,jury"},
      mep={"interligne": "2"},
      regles={"code_format": "GEC-aaa-0-00-00", "note": "Pas de ligne « Année universitaire » sur le modèle. Dos : Résumé, Abstract, تلخيص."}),
    E("eniso", "ENISo", "École Nationale d'Ingénieurs de Sousse", "uso", "ingenieur-public", "Sousse", "partiel",
      ["pdfcoffee rapport-pfe-14 (2010)", "http://www.eniso.rnu.tn/fr/content_detail.php?cid=47 (modèle 2025 non accessible)"],
      nom_ar="المدرسة الوطنية للمهندسين بسوسة", site="eniso.rnu.tn", niveaux=["ingenieur"],
      garde={"label-code": "Réf", "garde-code-position": "haut-droite", "garde-annee-position": "haut",
             "label-annee": "AU", "type-document": "Mémoire de Projet de Fin d'Études", "label-titre": "Titre du projet",
             "garde-blocs": "entete,type,diplome,specialite,titre,auteurs,jury"},
      regles={"note": "Un « Modèle du rapport PFE exigé par l'ENISo 2025 » existe sur le site : à récupérer en priorité."}),
    E("enim", "ENIM", "École Nationale d'Ingénieurs de Monastir", "um", "ingenieur-public", "Monastir", "verifie",
      ["https://github.com/SKCH-GE/ENIM-PFE-Template-LaTex (2025-2026)"], nom_ar="المدرسة الوطنية للمهندسين بالمنستير",
      site="enim.rnu.tn", niveaux=["ingenieur"],
      garde={"garde-bandes": "oui", "couleur": "1B2A6B", "garde-republique": "non", "label-code": "N°",
             "garde-code-position": "bas", "label-auteurs": "Présenté par",
             "garde-blocs": "entete,type,diplome,specialite,espace,auteurs,titre,jury"},
      regles={"note": "Date et lieu de naissance de l'étudiant sous son nom (clé naissance). L'année figure dans la bande bleue du bas.",
              "naissance": "Né(e) le JJ/MM/AAAA à <ville>"}),
    E("enig", "ENIG", "École Nationale d'Ingénieurs de Gabès", "ug", "ingenieur-public", "Gabès", "partiel",
      ["pdfcoffee LTE Tunisie Télécom (2013)"], nom_ar="المدرسة الوطنية للمهندسين بقابس", site="enig.rnu.tn",
      niveaux=["ingenieur"],
      garde={"label-code": "N° d'ordre", "garde-code-position": "haut-droite",
             "presente-a": "Présenté à l'École Nationale d'Ingénieurs de Gabès",
             "label-jury": "devant la commission d'examen",
             "garde-blocs": "entete,departement,type,titre,presentea,diplome,auteurs,encadrants,jury"}),
    E("eniga", "ENIGA", "École Nationale d'Ingénieurs de Gafsa", "ugf", "ingenieur-public", "Gafsa", "deduit",
      ["eniga.rnu.tn (listes de sujets uniquement)"], site="eniga.rnu.tn", niveaux=["ingenieur"],
      garde={"label-code": "N° d'ordre", "garde-code-position": "haut-droite"}),
    E("essai", "ESSAI", "École Supérieure de la Statistique et de l'Analyse de l'Information", "ucar", "ingenieur-public",
      "Tunis", "verifie", ["https://github.com/inestej/TemplatesLatexESSAI (2018)"], site="essai.rnu.tn",
      niveaux=["ingenieur"],
      garde={"garde-entete": "embleme", "type-document": "Rapport de Projet de Fin d'Études",
             "mention-diplome": "soumis afin d'obtenir le",
             "diplome": "Diplôme National d'Ingénieur en Statistique et Analyse de l'Information",
             "label-organisme": "Projet de Fin d'Études fait à",
             "garde-blocs": "entete,type,diplome,auteurs,titre,jury,organisme"},
      biblio="auteur-annee",
      regles={"note": "Rapport de mi-parcours en semaine 8 ; avis de l'encadrant entreprise requis ; pré-soutenance. Pas de ligne année (date de soutenance à la place)."},
      logos={"republique": "https://raw.githubusercontent.com/inestej/TemplatesLatexESSAI/master/embleme.jpg",
             "universite": "https://raw.githubusercontent.com/inestej/TemplatesLatexESSAI/master/universite-carthage.jpg",
             "etablissement": "https://raw.githubusercontent.com/inestej/TemplatesLatexESSAI/master/logo-essai.jpg"}),
    # ============================================================ instituts / facultés (informatique, sciences)
    E("isi", "ISI", "Institut Supérieur d'Informatique", "utm", "institut-universitaire", "Ariana", "verifie",
      ["slideshare projet-fin-dtude-iwan (2018)", "https://github.com/TuniLame/Page-de-garde-PFE-ISI-Sty-Paquage"],
      nom_ar="المعهد العالي للإعلامية", site="isi.rnu.tn", niveaux=["licence", "mastere", "ingenieur"],
      garde={"garde-republique": "non", "type-document": "Rapport de Stage de Fin d'Études",
             "diplome": "Diplôme National de Licence Appliquée en Sciences et Technologies",
             "label-auteurs": "Par", "label-organisme": "Réalisé au sein de",
             "garde-blocs": "entete,type,diplome,specialite,titre,auteurs,encadrants,organisme,annee"},
      regles={"note": "Mention : Informatique ; Spécialité : … (LMD). Dos : تلخيص + Résumé + Abstract."}),
    E("fst", "FST", "Faculté des Sciences de Tunis", "utm", "institut-universitaire", "Tunis", "verifie",
      ["slideshare rapport-76316191 (2016)", "pdfcoffee template-rapport-pfe-fst (2015-2016)"],
      nom_ar="كلية العلوم بتونس", site="fst.rnu.tn", niveaux=["licence", "mastere", "ingenieur"],
      garde={"type-document": "Rapport de Projet de Fin d'Études", "label-auteurs": "par", "jury-sur-garde": "oui",
             "garde-blocs": "entete,departement,type,diplome,auteurs,titre,jury,encadrants,annee"},
      liminaires=["fichesynthese", "nonplagiat", "remerciements", "tables"], dos="fr,en,ar",
      regles={"note": "Fiche de synthèse + charte de non-plagiat signée ; synthèse en français (≥ 4 p.) si le rapport est en anglais ; résumés FR, EN puis AR en dernières pages (l'arabe en tout dernier). IF5 : rapport en LaTeX obligatoire (2015-16)."}),
    E("isamm", "ISAMM", "Institut Supérieur des Arts Multimédias de la Manouba", "uma", "institut-universitaire", "Manouba",
      "verifie", ["slideshare rapportpfelicenceisamm (2020)", "pdfcoffee rapport-pfe-crm (2017)"], site="isa2m.rnu.tn",
      niveaux=["licence", "mastere"],
      garde={"garde-republique": "non", "type-document": "Mémoire de Projet de Fin d'Études", "label-code": "Code",
             "garde-code-position": "haut-droite", "garde-encadrants": "liste",
             "garde-blocs": "entete,type,titre,auteurs,encadrants,annee"},
      regles={"code_format": "IM<NN> (ex. IM47)", "note": "Pas de ligne diplôme ni de jury ; affiliation de l'encadrant après un tiret."}),
    E("esen", "ESEN", "École Supérieure de l'Économie Numérique", "uma", "institut-universitaire", "Manouba", "partiel",
      ["https://esen.rnu.tn/portail/avis-esen/pfes-licences-procedure-et-date-limite-du-depot-1401.html",
       "fichier-pdf.fr mise-en-forme-rapport-pfe (modèle ESCE, 2011)"], site="esen.rnu.tn", niveaux=["licence", "mastere"],
      garde={"garde-republique": "non", "garde-ministere": "non", "label-code": "Réf", "garde-code-position": "haut-droite",
             "label-auteurs": "Par", "label-titre": "Sujet :", "garde-encadrants": "liste",
             "garde-blocs": "entete,type,diplome,auteurs,titre,organisme,encadrants,annee"},
      regles={"note": "Page de garde à télécharger depuis l'espace ePFE (générée par l'école) ; PDF non protégé ; 4 exemplaires + page du taux de plagiat. Couverture identique à la page de titre, fond blanc."}),
    E("isitcom", "ISITCom", "Institut Supérieur d'Informatique et des Technologies de Communication de Sousse", "uso",
      "institut-universitaire", "Hammam Sousse", "verifie",
      ["https://isitcom.rnu.tn/fra/pages/331/Stages (Page de Garde Licence 2025, DNI 2024 .docx)"],
      nom_ar="المعهد العالي للإعلامية وتكنولوجيات الاتصال بسوسة", site="isitcom.rnu.tn",
      niveaux=["licence", "ingenieur", "mastere"],
      garde={"garde-entete": "etablissement", "garde-republique": "non", "garde-ministere": "non", "garde-titre": "ombre", "couleur": "1F4E79",
             "type-document": "Rapport de stage de fin d'études", "label-organisme": "Réalisé au sein de",
             "garde-encadrants": "colonnes",
             "pied-garde": "Institut Supérieur d'Informatique et des Technologies de Communication de Sousse -- ISITCom -- Tél/Fax : +216 73 37 15 71 / +216 73 36 44 11",
             "garde-blocs": "entete,type,diplome,specialite,titre,auteurs,encadrants,organisme,annee,pied"},
      mep={"interligne": "1", "numero-page": "gauche"},
      regles={"note": "Licence : pas de ligne ministère/université, pas de jury, titre dans un encadré ombré lavande. DNI : ajoute ministère + Université de Sousse, titre dans un encadré bordé bleu foncé avec barre (garde-titre=barre). Times 12, interligne simple, marges 2,5 cm, numérotation en bas à gauche à partir de l'introduction ; 1re page du rapport de plagiat signé jointe."}),
    E("isimm", "ISIMM", "Institut Supérieur d'Informatique et de Mathématiques de Monastir", "um", "institut-universitaire",
      "Monastir", "deduit", ["extrait pdfcoffee non vérifié"], site="isimm.rnu.tn", niveaux=["licence", "mastere", "ingenieur"],
      garde={"type-document": "Mémoire de Projet de Fin d'Études"}),
    E("isims", "ISIMS", "Institut Supérieur d'Informatique et de Multimédia de Sfax", "us", "institut-universitaire",
      "Sfax", "partiel", ["memoireonline Guermazi (2010)"], site="isims.usf.tn", niveaux=["licence", "mastere", "ingenieur"],
      garde={"type-document": "Mémoire de fin d'études", "jury-sur-garde": "oui"}),
    E("isimg", "ISIMG", "Institut Supérieur d'Informatique et de Multimédia de Gabès", "ug", "institut-universitaire",
      "Gabès", "deduit", ["http://www.isimg.rnu.tn/fra/articles/105/pages-des-gardes-pour-les-rapports-pfe-en-licences"],
      site="isimg.rnu.tn", niveaux=["licence", "mastere"],
      garde={"jury-sur-garde": "non"},
      regles={"note": "Modèles par département (DII, DIM, DMW), versions Interne/Externe. AUCUN nom de jury sur l'exemplaire déposé. Dépôt : 1 exemplaire + CD."}),
    E("isigk", "ISIGK", "Institut Supérieur d'Informatique et de Gestion de Kairouan", "uk", "institut-universitaire",
      "Kairouan", "deduit", [], site="isigk.rnu.tn", niveaux=["licence", "mastere"]),
    E("isikef", "ISIKef", "Institut Supérieur d'Informatique du Kef", "uj", "institut-universitaire", "Le Kef", "deduit",
      [], niveaux=["licence"]),
    E("issat-sousse", "ISSAT Sousse", "Institut Supérieur des Sciences Appliquées et de Technologie de Sousse", "uso",
      "institut-universitaire", "Sousse", "deduit", [], site="issatso.rnu.tn", niveaux=["licence", "mastere", "ingenieur"]),
    E("issat-mateur", "ISSAT Mateur", "Institut Supérieur des Sciences Appliquées et de Technologie de Mateur", "ucar",
      "institut-universitaire", "Mateur", "deduit", [], niveaux=["licence", "mastere"]),
    E("issat-gafsa", "ISSAT Gafsa", "Institut Supérieur des Sciences Appliquées et de Technologie de Gafsa", "ugf",
      "institut-universitaire", "Gafsa", "verifie",
      ["https://issatgf.rnu.tn/fra/pages/891/stages_pfe (PAGE DE GARDE OFFICIELLE 2025 ISSATGF.docx)"],
      site="issatgf.rnu.tn", niveaux=["licence", "mastere"],
      garde={"garde-entete": "troiscolonnes", "garde-code-position": "entete", "label-code": "N° d'ordre",
             "type-document": "Projet de fin d'études",
             "presente-a": "Présenté à l'Institut Supérieur des Sciences Appliquées et de Technologie de Gafsa",
             "mention-diplome": "En vue de l'obtention du diplôme de", "diplome": "LICENCE NATIONALE",
             "label-auteurs": "Par", "garde-titre": "doublefilet", "label-annee": "A.U", "jury-sur-garde": "oui",
             "garde-blocs": "entete,type,presentea,departement,diplome,specialite,auteurs,titre,jury,annee"},
      regles={"code_format": "AAAA – <DISCIPLINE> (ex. 2025 – TIC)", "note": "Variantes Mastère de Recherche / Professionnel : type « MEMOIRE ». Badge ISO 9001:2015 sous le logo."}),
    E("issat-gabes", "ISSAT Gabès", "Institut Supérieur des Sciences Appliquées et de Technologie de Gabès", "ug",
      "institut-universitaire", "Gabès", "deduit",
      ["https://issatgb.rnu.tn/fra/articles/1229/page-de-garde-memoire-pfe---em--"], niveaux=["licence", "mastere"]),
    E("esshts", "ESSTHS", "École Supérieure des Sciences et de la Technologie de Hammam Sousse", "uso",
      "institut-universitaire", "Hammam Sousse", "deduit", ["https://essths.rnu.tn/public/actualite/347"],
      niveaux=["licence", "mastere"], liminaires=["dedicaces", "remerciements", "resumes", "tables", "nonplagiat"],
      regles={"note": "Déclaration sur l'honneur observée dans un rapport ESSTHS 2016."}),
    E("fss", "FSS", "Faculté des Sciences de Sfax", "us", "institut-universitaire", "Sfax", "verifie",
      ["https://www.overleaf.com/latex/templates/faculty-of-sciences-of-sfax-report-template/rxfdchjjtnmk"],
      nom_ar="كلية العلوم بصفاقس", niveaux=["licence", "mastere"],
      garde={"garde-entete": "troiscolonnes", "type-document": "Mémoire de Mastère", "presente-a": "présenté à la Faculté des Sciences de Sfax",
             "garde-titre": "doublefilet", "label-auteurs": "par", "jury-sur-garde": "oui",
             "garde-blocs": "entete,type,presentea,diplome,auteurs,titre,jury,annee"}),
    E("fsm", "FSM", "Faculté des Sciences de Monastir", "um", "institut-universitaire", "Monastir", "deduit", [],
      niveaux=["licence", "mastere"]),
    E("fsb", "FSB", "Faculté des Sciences de Bizerte", "ucar", "institut-universitaire", "Bizerte", "deduit", [],
      niveaux=["licence", "mastere"]),
    E("fsg", "FSG", "Faculté des Sciences de Gabès", "ug", "institut-universitaire", "Gabès", "deduit", [],
      niveaux=["licence", "mastere"]),
    E("fsgf", "FSGF", "Faculté des Sciences de Gafsa", "ugf", "institut-universitaire", "Gafsa", "deduit",
      ["fsgf.rnu.tn guide (bloqué) : modèle DE-PFE-2023"], niveaux=["licence", "mastere"],
      regles={"pages_corps": "≤ 60", "note": "Page de garde conforme au modèle DE-PFE-2023 du département."}),
    E("isbs", "ISBS", "Institut Supérieur de Biotechnologie de Sfax", "us", "institut-universitaire", "Sfax", "verifie",
      ["http://www.isbs.rnu.tn/fra/articles/664/page-de-garde-pfe_isbs-2016"], niveaux=["licence", "mastere"],
      garde={"type-document": "Projet de Fin d'Études", "label-auteurs": "Élaboré par", "label-code": "Numéro d'ordre",
             "garde-code-position": "bas", "couleur": "A0522D", "jury-sur-garde": "oui",
             "garde-blocs": "entete,type,diplome,specialite,auteurs,organisme,titre,jury,annee"}),
    E("isbm", "ISBM", "Institut Supérieur de Biotechnologie de Monastir", "um", "institut-universitaire", "Monastir",
      "deduit", ["isbm.rnu.tn guide (oct. 2023)"], niveaux=["licence"],
      garde={"type-document": "Rapport de Stage"},
      regles={"note": "Couverture cartonnée + plastique transparent ; résumé ou abstract ≤ 250 mots + 4–5 mots-clés au dos."}),
    E("istmt", "ISTMT", "Institut Supérieur des Technologies Médicales de Tunis", "utm", "institut-universitaire", "Tunis",
      "deduit", [], niveaux=["licence", "mastere", "ingenieur"]),
    E("isams", "ISAMS", "Institut Supérieur des Arts et Métiers de Siliana", "uj", "institut-universitaire", "Siliana",
      "verifie", ["https://isamsl.rnu.tn (GUIDE REDACTION stage en design 25-26)"], niveaux=["licence", "mastere"],
      garde={"garde-republique": "non", "garde-ministere": "non", "type-document": "Rapport de stage professionnel",
             "label-enc-acad": "Encadrant universitaire",
             "garde-blocs": "entete,type,diplome,specialite,organisme,auteurs,encadrants,annee"},
      mep={"marge-gauche": "3.5cm", "marge-droite": "2cm"},
      regles={"note": "Couverture cartonnée blanche ; « Période du stage : du … au … » ; secteur d'activité de l'organisme. Arabe : Simplified Arabic 16."}),
    # ============================================================ gestion, commerce, économie
    E("isg-tunis", "ISG Tunis", "Institut Supérieur de Gestion de Tunis", "ut", "gestion", "Tunis", "partiel",
      ["https://fr.scribd.com/document/842646307/Guide-PFE-2024-2025-1"], niveaux=["licence", "mastere"],
      biblio="auteur-annee", regles={"pages_corps": "≈ 30 (≤ 50 de l'introduction à la conclusion)", "biblio": "Harvard / APA"}),
    E("ihec-carthage", "IHEC Carthage", "Institut des Hautes Études Commerciales de Carthage", "ucar", "gestion",
      "Carthage", "partiel", ["memoireonline 2009", "ihec.rnu.tn guide de l'étudiant 2024-25"], niveaux=["licence", "mastere"],
      regles={"note": "Charte d'intégrité académique / IA ; dépôt sur la plateforme + convention et cahier de stage."}),
    E("essect", "ESSECT", "École Supérieure des Sciences Économiques et Commerciales de Tunis", "ut", "gestion", "Tunis",
      "partiel", ["memoireonline 2010", "essect.rnu.tn Guide PFE Consolidé 2024"], niveaux=["licence", "mastere"]),
    E("fsegt", "FSEGT", "Faculté des Sciences Économiques et de Gestion de Tunis", "utm", "gestion", "Tunis", "deduit", [],
      niveaux=["licence", "mastere"]),
    E("esct", "ESCT", "École Supérieure de Commerce de Tunis", "uma", "gestion", "Manouba", "deduit",
      ["https://esct.rnu.tn/fr/vie-estudiantine/informations-etudiants/memoires-pfe/guide-d-elaboration-de-pfe"],
      niveaux=["licence", "mastere"], regles={"note": "Modèle de couverture obligatoire, conformité notée."}),
    E("iscae", "ISCAE", "Institut Supérieur de Comptabilité et d'Administration des Entreprises", "uma", "gestion",
      "Manouba", "deduit", [], niveaux=["licence", "mastere"]),
    E("isgis", "ISGIS", "Institut Supérieur de Gestion Industrielle de Sfax", "us", "gestion", "Sfax", "verifie",
      ["https://isgis.rnu.tn/userfiles/files/FORMULAIRES/Guide%20de%20r%C3%A9daction%20du%20rapport%20PFE.pdf"],
      niveaux=["licence", "mastere"], biblio="numerique",
      mep={"marge-haut": "2.5cm", "marge-bas": "2.5cm", "marge-gauche": "2cm", "marge-droite": "2cm", "reliure": "0.5cm"},
      liminaires=["dedicaces", "remerciements", "abreviations", "resumes", "tables"],
      regles={"pages_corps": "≈ 60", "plagiat_max": "30 % licence / 20 % master",
              "note": "La page de garde complète est générée depuis le compte étudiant : utiliser page-de-garde=pdf. Titres Times 16/14/12 gras."}),
    E("ihec-sfax", "IHEC Sfax", "Institut des Hautes Études Commerciales de Sfax", "us", "gestion", "Sfax", "deduit",
      ["https://ihecsf.rnu.tn/fra/articles/3287 (Page de garde 3e LA, 2021)"], niveaux=["licence", "mastere"]),
    E("ihec-sousse", "IHEC Sousse", "Institut des Hautes Études Commerciales de Sousse", "uso", "gestion", "Sousse",
      "deduit", [], niveaux=["licence", "mastere"]),
    E("isg-sousse", "ISG Sousse", "Institut Supérieur de Gestion de Sousse", "uso", "gestion", "Sousse", "deduit",
      ["http://www.isgs.rnu.tn"], niveaux=["licence", "mastere"], regles={"note": "Dépôt en ligne PDF + Word en un fichier."}),
    E("fseg-sfax", "FSEG Sfax", "Faculté des Sciences Économiques et de Gestion de Sfax", "us", "gestion", "Sfax",
      "deduit", [], niveaux=["licence", "mastere"]),
    E("fseg-sousse", "FSEG Sousse", "Faculté des Sciences Économiques et de Gestion de Sousse", "uso", "gestion",
      "Sousse", "deduit", [], niveaux=["licence", "mastere"]),
    E("fseg-nabeul", "FSEG Nabeul", "Faculté des Sciences Économiques et de Gestion de Nabeul", "ucar", "gestion",
      "Nabeul", "deduit", [], niveaux=["licence", "mastere"]),
    E("esc-sfax", "ESC Sfax", "École Supérieure de Commerce de Sfax", "us", "gestion", "Sfax", "deduit",
      ["https://escs.rnu.tn/fr/article/545/lutte-contre-le-plagiat"], niveaux=["licence", "mastere"],
      regles={"plagiat_max": "≤ 20 % (Turnitin)"}),
    # ============================================================ humanités, santé
    E("iseahz", "ISEAH Zaghouan", "Institut Supérieur des Études Appliquées en Humanités de Zaghouan", "ut", "humanites",
      "Zaghouan", "verifie", ["https://iseahz.rnu.tn (Guide de rédaction ID.171 v3, 2025-2026)"], niveaux=["licence"],
      regles={"pages_corps": "50–60", "plagiat_max": "≤ 20 % (Turnitin)", "arabe": "Sakkal Majalla 14",
              "depot": "3 exemplaires + copie numérique", "note": "Annexes non paginées ; légende des tableaux au-dessus à gauche ; couverture blanche 250–300 g."}),
    E("iseahm", "ISEAH Mahdia", "Institut Supérieur des Études Appliquées en Humanités de Mahdia", "um", "humanites",
      "Mahdia", "partiel", ["https://iseahm.rnu.tn/userfiles/files/GIDE%20PFE%20ISEAHM%202025-2026.pdf"],
      niveaux=["licence"], mep={"marge-haut": "2cm", "marge-bas": "2cm", "marge-gauche": "2cm", "marge-droite": "2cm", "reliure": "0.5cm"},
      regles={"pages_corps": "35–45", "depot": "4 exemplaires + PDF sur CD + autorisation + rapport de plagiat",
              "note": "Modèles de page de garde en arabe, français et anglais (annexes E, F, G) + modèle de 4e de couverture (H)."}),
    E("essts-sfax", "ESSTS", "École Supérieure des Sciences et Techniques de la Santé de Sfax", "us", "sante", "Sfax",
      "partiel", ["https://www.esstssfax.org/useruploads/files/redaction.pdf"], niveaux=["licence"],
      mep={"entete": "titre-auteurs"},
      regles={"pages_corps": "≤ 20", "note": "En-tête : titre (≤ 40 caractères) + auteurs ; titres niveaux 1–2 : 24 pt avant / 12 pt après ; notes 10 pt."}),
    E("upsat", "UPSAT", "Université Privée des Sciences Appliquées et Technologies", "", "sante", "Tunis", "partiel",
      ["https://upsat.tn/wp-content/uploads/2025/12/Guide-PFE.pdf"], prive=True, niveaux=["licence"],
      regles={"pages_corps": "25–40 (IMRAD)", "note": "La page de garde est remise par l'établissement. Titre ≤ 15 mots. Infirmiers : page « Serment de Florence Nightingale » après la couverture."}),
    E("uvt", "UVT", "Université Virtuelle de Tunis", "uvt", "gestion", "Tunis", "partiel", ["slideshare MPMP 2015"],
      niveaux=["mastere"], garde={"jury-sur-garde": "oui", "type-document": "Rapport de Stage de Fin d'Études"}),
    # ============================================================ écoles privées
    E("esprit", "ESPRIT", "École Supérieure Privée d'Ingénierie et de Technologies", "", "prive-ingenieur", "Ariana",
      "verifie", ["https://github.com/zied-snoussi/pfe-esprit-template (2026-27)",
                  "https://github.com/AmmamiRiadh/latex_template_pfe_esprit (EN)"], prive=True, site="esprit.tn",
      niveaux=["ingenieur"],
      garde={"page-de-garde": "esprit", "couleur": "C1272D", "garde-republique": "non", "garde-ministere": "non",
             "jury-sur-garde": "non", "label-enc-acad": "Encadrant ESPRIT", "label-enc-pro": "Encadrant Entreprise"},
      mep={"interligne": "1.15", "alinea": "0.5cm", "numero-page": "xsurn", "legende-sep": "point"},
      liminaires=["pagevalidation", "dedicaces", "remerciements", "resumes", "tables", "abreviations"],
      regles={"pages_corps": "≈ 40 hors annexes ; annexes ≤ 1/3", "plagiat_max": "< 18 % (rapport anti-plagiat exigé au dépôt)", "note": "Couverture = fond graphique officiel (PNG fourni par l'école) + champs à coordonnées fixes ; formulaire de validation du dépôt signé après la couverture ; 4e de couverture graphique avec adresse. Code uniquement en annexe. « Aucun chiffre inventé ». Résumé = abstract ≈ 10 lignes, abstract qui n'est pas une traduction mot à mot."}),
    E("esprim", "ESPRIM", "École Supérieure Privée d'Ingénieurs de Monastir", "", "prive-ingenieur", "Monastir",
      "partiel", ["https://github.com/mootezbourguiba/ESPRIM_PFE_Template_EN_Final_Overleaf (2026, modèle étudiant)"],
      prive=True, niveaux=["ingenieur"], garde={"garde-republique": "non", "garde-ministere": "non",
      "confidentialite": "Confidentialité : Public"}),
    E("polytech-sousse", "Polytechnique Sousse", "École Supérieure Polytechnique Privée de Sousse", "", "prive-ingenieur",
      "Sousse", "partiel", ["memoireonline génie civil 2012 (texte de la page de garde)",
                            "https://www.polytecsousse.tn (règlement intérieur 2026-2027)",
                            "https://www.cti-commission.fr/wp-content/uploads/2024/07/polytech_sousse_tunisie_rmad_202406.pdf"],
      prive=True, site="polytecsousse.tn", niveaux=["ingenieur", "licence"],
      garde={"type-document": "Rapport de Projet de Fin d'Études", "label-encadres": "Encadré par",
             "garde-encadres-titre": "oui", "garde-logos-inverses": "oui",
             "label-enc-acad": "École", "label-enc-pro": "Professionnel",
             "label-organisme": "Travail proposé et réalisé en collaboration avec", "jury-sur-garde": "non",
             "garde-blocs": "entete,type,diplome,specialite,titre,auteurs,encadrants,organisme,jury,annee"},
      regles={"specialites": "Génie informatique (parcours Génie Logiciel, Business Intelligence, Data Science & AI, Cybersécurité, Internet des Objets) · Génie électromécanique (parcours Systèmes industriels et robotique, Mécatronique) · Génie électrique et automatique · Génie civil · Génie télécom et réseaux · Génie biotechnologique. Génie mécanique et mathématiques appliquées fermés depuis 2023-24.",
              "pfe": "16 à 24 semaines, 30 ECTS, convention tripartite, au moins un encadrant de l'école ; jury d'enseignants et de professionnels ; pas de rattrapage (RI 2026-27 art. 17).",
              "annee_format": "Année Universitaire : 2025/2026 (barre oblique)",
              "note": "Aucun modèle de page de garde, guide ou seuil de plagiat public : demander le modèle Word au service des stages (stage@polytecsousse.tn). Programme : module « enjeux énergétiques et environnementaux » (un paragraphe ou une annexe de durabilité est bienvenu)."},
      logos={"etablissement": "https://www.polytecsousse.tn/wp-content/uploads/2020/09/cropped-logo-polytech.png"}),
    E("epi-sousse", "EPI Sousse", "École Pluridisciplinaire Internationale de Sousse", "", "prive-ingenieur", "Sousse",
      "partiel", ["https://www.episup.com/sites/default/files/2025-02/Guide%20PFE.pdf"], prive=True,
      niveaux=["ingenieur", "licence", "mastere"], biblio="alphabetique",
      mep={"entete": "chapitre", "legende-tableau": "dessus"},
      regles={"note": "Résumé 150–250 mots, 5–7 mots-clés ; chaque chapitre commence par une page de titre ; intro et conclusion ≤ 2 p. ; pas de césure ; netographie séparée."}),
    E("esip", "ESIP", "École Supérieure d'Ingénieurs Privée de Gafsa", "", "prive-ingenieur", "Gafsa", "verifie",
      ["https://www.esip.tn/accreditation/APPENDIXES/APPENDIX_009/End_Study_Project_Cover_Page-English.pdf"], prive=True,
      niveaux=["ingenieur"],
      garde={"garde-cadre": "simple", "label-code": "Ref", "garde-code-position": "haut-droite",
             "agrement": "Établissement privé d'enseignement supérieur agréé sous le n° 05-2013", "couleur": "2E7D32"},
      mep={"marge-haut": "2cm", "marge-bas": "2cm", "marge-gauche": "2cm", "marge-droite": "2cm", "reliure": "0.5cm",
           "numero-page": "droite"},
      regles={"pages_corps": "≤ 70", "code_format": "AAAA/N°…"}),
    E("itbs", "ITBS", "École Supérieure Privée des Technologies de l'Information et de Management de Nabeul", "",
      "prive-ingenieur", "Nabeul", "verifie",
      ["https://www.overleaf.com/latex/templates/latex-pfe-memoire-template-it-business-school-2024/ytpwzyhsnbbr"],
      prive=True, niveaux=["ingenieur", "licence"],
      garde={"garde-entete": "embleme", "mention-diplome": "soumis afin d'obtenir le", "garde-encadrants": "ligne",
             "label-organisme": "Projet de Fin d'Études fait à", "jury-sur-garde": "non",
             "garde-blocs": "entete,type,diplome,auteurs,titre,encadrants,organisme,annee"},
      biblio="auteur-annee", dos="en,fr"),
    E("epmt", "EPMT", "École Polytechnique Méditerranéenne Privée de Tunis", "", "prive-ingenieur", "Tunis", "partiel",
      ["https://fr.slideshare.net/slideshow/rapport-du-projet-fin-detudes-112787020/112787020 (2018)"], prive=True,
      niveaux=["ingenieur"], garde={"label-auteurs": "Par", "label-organisme": "Réalisé au sein de",
                                     "label-jury": "devant la commission composée de"}),
    E("tekup", "TEK-UP", "Université Privée TEK-UP", "", "prive-ingenieur", "Ariana", "deduit", ["https://tek-up.de"],
      prive=True, niveaux=["ingenieur"]),
    E("sesame", "SESAME", "Université SESAME", "", "prive-ingenieur", "Ariana", "deduit", [], prive=True,
      niveaux=["ingenieur", "licence"]),
    E("polytech-intl", "Polytech Intl", "École Polytechnique Internationale Privée de Tunis", "", "prive-ingenieur",
      "Tunis", "partiel", ["slideshare Ben Sghaier 2019"], prive=True, niveaux=["ingenieur"]),
    E("polytech-central", "Polytech Central", "École Polytechnique Centrale Privée de Tunis", "", "prive-ingenieur",
      "Tunis", "deduit", [], prive=True, niveaux=["ingenieur"]),
    E("ult", "ULT", "Université Libre de Tunis", "", "prive-ingenieur", "Tunis", "deduit", [], prive=True,
      niveaux=["ingenieur", "licence", "mastere"]),
    E("medtech", "MedTech", "Mediterranean Institute of Technology (South Mediterranean University)", "", "prive-ingenieur",
      "Tunis", "deduit", [], prive=True, niveaux=["ingenieur"],
      regles={"langue": "en", "note": "Enseignement en anglais : « Capstone Project Report », sans lignes ministère."}),
    E("universite-centrale", "Université Centrale", "Université Centrale (Honoris United Universities)", "",
      "prive-ingenieur", "Tunis", "deduit", [], prive=True, niveaux=["ingenieur", "licence", "mastere"]),
    E("mit-polytech", "MIT", "Mediterranean Institute of Technology Polytech", "", "prive-ingenieur", "Tunis", "deduit",
      ["https://mit-polytech.tn/lutte-contre-le-plagiat/"], prive=True, niveaux=["ingenieur"],
      regles={"plagiat_max": "< 25 %"}),
]

# ---------------------------------------------------------------- ISET (réseau DGET) : 25 établissements
ISETS = [
    ("rades", "Radès", "verifie", ["slideshare rapport-stage-pfe 78669270 (2016)"],
     {"label-auteurs": "Réalisé par", "label-organisme": "Entreprise d'accueil", "jury-sur-garde": "non"}),
    ("charguia", "Charguia", "deduit", [], {}),
    ("nabeul", "Nabeul", "verifie", ["https://www.isetncommunity.clouds.tn (Guide de rédaction)"], {}),
    ("bizerte", "Bizerte", "verifie", ["https://github.com/RAYEN311/Rapport-pfe-iset (2024)", "pdfcoffee 2017"],
     {"label-organisme": "Effectué à", "label-code": "Référence", "garde-code-position": "bas",
      "label-annee": "A.U", "garde-blocs": "entete,departement,type,diplome,titre,organisme,auteurs,encadrants,jury"}),
    ("sousse", "Sousse", "deduit", ["Guide des stages ISET Sousse (page de garde à télécharger sur le site)"], {}),
    ("sfax", "Sfax", "deduit", ["scribd page de garde licence 702470603"], {}),
    ("kairouan", "Kairouan", "verifie", ["Google Docs modèle ISET Kairouan (années 2020)"],
     {"garde-entete": "bilingue", "type-document": "Mémoire de projet de fin d'études", "label-auteurs": "Réalisé par",
      "label-encadres": "Encadrant(s)", "garde-encadrants": "liste",
      "label-organisme": "Travail proposé et réalisé en collaboration avec", "jury-sur-garde": "non",
      "garde-blocs": "entete,departement,type,diplome,titre,auteurs,encadrants,organisme,annee"}),
    ("gabes", "Gabès", "deduit", [], {}), ("gafsa", "Gafsa", "deduit", [], {}),
    ("djerba", "Djerba", "verifie", ["pdfcoffee rapport-de-stagedocx-9 (2018)"],
     {"garde-majuscules-entete": "oui", "label-code": "Réf", "garde-code-position": "bas"}),
    ("beja", "Béja", "deduit", ["Guide GE 08 V1 (studocu)"], {}), ("jendouba", "Jendouba", "deduit", [], {}),
    ("kef", "Le Kef", "deduit", ["Guide de stage d'initiation 2017/2018"], {}), ("siliana", "Siliana", "deduit", [], {}),
    ("zaghouan", "Zaghouan", "verifie", ["https://guideisetzg.tn/documents/stages/pfe/Guide-de-PFE%20SEG.pdf (GD02-02)"], {}),
    ("mahdia", "Mahdia", "deduit", [], {}), ("ksar-hellal", "Ksar Hellal", "deduit", [], {}),
    ("kasserine", "Kasserine", "deduit", [], {}), ("sidi-bouzid", "Sidi Bouzid", "deduit", [], {}),
    ("tozeur", "Tozeur", "deduit", [], {}), ("kebili", "Kébili", "deduit", [], {}), ("medenine", "Médenine", "deduit", [], {}),
    ("tataouine", "Tataouine", "deduit", [], {}), ("kelibia", "Kélibia", "deduit", [], {}),
]
DE = {"Radès": "برادس", "Nabeul": "بنابل", "Bizerte": "ببنزرت", "Sousse": "بسوسة", "Sfax": "بصفاقس",
      "Kairouan": "بالقيروان", "Gabès": "بقابس", "Gafsa": "بقفصة", "Djerba": "بجربة", "Béja": "بباجة",
      "Jendouba": "بجندوبة", "Le Kef": "بالكاف", "Siliana": "بسليانة", "Zaghouan": "بزغوان", "Mahdia": "بالمهدية",
      "Ksar Hellal": "بقصر هلال", "Kasserine": "بالقصرين", "Sidi Bouzid": "بسيدي بوزيد", "Tozeur": "بتوزر",
      "Kébili": "بقبلي", "Médenine": "بمدنين", "Tataouine": "بتطاوين", "Kélibia": "بقليبية", "Charguia": "بالشرقية"}
for slug, ville, statut, src, garde in ISETS:
    de = "d'" if ville[0] in "AEIOUÉ" else "de "
    ECOLES.append(E(f"iset-{slug}", f"ISET {ville}", f"Institut Supérieur des Études Technologiques {de}{ville}",
                    "dget", "iset", ville, statut, src, nom_ar=f"المعهد العالي للدراسات التكنولوجية {DE.get(ville, '')}".strip(),
                    garde=garde, niveaux=["licence"]))
# précisions vérifiées par ISET
for e in ECOLES:
    if e["id"] == "iset-nabeul":
        e["regles"] = {"pages_corps": "≤ 30, 2–3 chapitres", "note": "Marges 2 cm + 0,5 cm de reliure ; numéro en bas à droite ; titres Times 16/14/12 ; légende du tableau au-dessus, numéro à gauche ; références [1] dans l'ordre d'apparition ; annexes A, B, C à pagination locale."}
    if e["id"] == "iset-zaghouan":
        e["mise_en_page"] = {"reliure": "0cm"}
        e["biblio"] = "alphabetique"
        e["liminaires"] = ["pagetitre", "dedicaces", "remerciements", "tables"]
        e["regles"] = {"note": "Page de garde → page blanche → page de titre répétée ; 4e de couverture : résumés AR, FR, EN + mots-clés ; chapitres « Chapitre 2 / 2.1 » (jamais en chiffres romains) ; en-tête = titre du chapitre ; bibliographie AFNOR Z 44-005 alphabétique."}
    if e["id"] == "iset-kairouan":
        e["regles"] = {"pages_corps": "50–80 (charte) ; titre ≤ 10 mots", "note": "Times New Roman 12, 1,5 ; marges 2 cm + 0,5 cm ; en-tête : titre du projet ; pied : ISET | page | entreprise ; légendes centrées en italique, sous les figures."}

# ---------------------------------------------------------------- compléments vérifiés (recherche 10, déc. 2026)
MAJ = {
 "ensi": dict(statut="verifie", sources=["https://fr.slideshare.net/slideshow/rapport-pfe-talan2018doniahammami/103959267 (2018, image)",
              "https://pdfcoffee.com/modelerapportensi-pdf-free.html (2020)"],
   garde={"garde-entete": "etablissement", "garde-ministere": "non", "garde-universite": "oui", "garde-republique": "non", "garde-nom-ar": "non",
          "type-document": "Rapport de Mémoire de Fin d'Études", "mention-diplome": "Présenté en vue de l'obtention du titre",
          "diplome": "d'Ingénieur en Informatique", "label-titre": "Sujet :", "label-auteurs": "Réalisé par",
          "label-enc-pro": "Encadré par", "label-enc-acad": "Supervisé par", "jury-sur-garde": "non",
          "label-code": "Réf", "garde-code-position": "haut-droite",
          "garde-blocs": "entete,type,diplome,auteurs,titre,organisme,encadrants,annee"},
   regles={"code_format": "AAAA/II3/NN", "session": "« Soutenu à la session de Juin/Septembre AAAA » en en-tête",
           "note": "« Encadré par » = encadrant ENTREPRISE ; « Supervisé par » = encadrant ENSI. Page 2 : appréciations, signature et cachet de l'entreprise et de l'encadrant ENSI (page de validation). Pas de jury ni de ligne ministère sur la couverture."}),
 "iset-sfax": dict(statut="verifie", sources=["https://isetsf.rnu.tn/fr/vie-universitaire/stages/fin-detudes (modèles Word Licence et Mastère pro, 2026)"],
   garde={"garde-republique": "oui", "garde-dget": "oui", "garde-cadre": "simple", "label-auteurs": "Élaboré par", "label-organisme": "",
          "type-document": "Rapport de stage de fin d'études", "mention-diplome": "En vue de l'obtention du Diplôme National de",
          "diplome": "Licence", "label-titre": "Intitulé", "label-soutenu": "Présenté le", "label-jury": "devant la commission de jury",
          "jury-sur-garde": "oui", "label-code": "Code", "garde-code-position": "bas",
          "garde-blocs": "entete,departement,organisme,type,diplome,specialite,titre,auteurs,jury,annee"},
   regles={"note": "Nom de la structure d'accueil en titre (sans libellé) au-dessus du type de document ; jury : Président, Rapporteur, Encadrant (ISET) ×2, Encadrant (Société) ×2 ; cadre de page 3 pt. Mastère pro : « MEMOIRE DE MASTERE PROFESSIONNEL » et résumé trilingue ملخّص / RESUME / SUMMARY au dos. 4e de couverture : résumé + coordonnées de la structure d'accueil."}),
 "issat-gabes": dict(statut="verifie", sources=["https://issatgb.rnu.tn/documents/pfe (modèles .docx Licence et Mastère, 2026)"],
   garde={"garde-republique": "oui", "type-document": "Rapport de stage de fin d'études", "couleur": "C00000",
          "presente-a": "Présenté à l'Institut Supérieur des Sciences Appliquées et de Technologie de Gabès",
          "mention-diplome": "En vue de l'obtention de la", "label-auteurs": "Préparé par", "garde-encadrants": "liste",
          "label-soutenu": "Soutenu le", "label-jury": "devant le jury", "jury-sur-garde": "oui",
          "garde-blocs": "entete,type,presentea,diplome,specialite,auteurs,titre,encadrants,jury,annee"},
   regles={"note": "Jury : Président, Examinateur, Invité, Encadreur. Le modèle du département EM se télécharge depuis le compte ISSATG."}),
 "fseg-sousse": dict(statut="verifie", sources=["https://archive.org/download/MonPfe_201605/page%20de%20garde.pdf (2016)"],
   garde={"garde-cadre": "simple", "garde-titre": "encadre", "type-document": "Rapport de Stage",
          "mention-diplome": "Pour l'obtention du diplôme de", "label-auteurs": "Réalisé par", "garde-encadrants": "liste",
          "garde-blocs": "entete,type,diplome,specialite,auteurs,titre,encadrants,annee"}),
 "medtech": dict(statut="verifie", sources=["https://www.overleaf.com/latex/templates/medtech-int101-slash-102-internship-report-template/nfthzgycqbxn (2023)"],
   garde={"garde-entete": "etablissement", "garde-ministere": "non", "garde-universite": "non", "garde-republique": "non",
          "type-document": "Engineering Program Report", "label-auteurs": "By", "label-enc-acad": "Academic Supervisor",
          "label-enc-pro": "Institution Supervisor", "label-annee": "Tunis", "jury-sur-garde": "non",
          "garde-blocs": "entete,type,titre,auteurs,encadrants,annee"},
   regles={"langue": "en", "note": "Jury et approbations sur une page « APPROVAL » après la couverture (page de validation)."}),
 "esct": dict(statut="partiel", sources=["https://esct.rnu.tn (règle officielle : modèle de couverture obligatoire)"]),
 "isg-sousse": dict(statut="partiel", sources=["guide officiel ISG Sousse 2025/26 (éléments obligatoires de la couverture)"]),
 "esshts": dict(statut="partiel"), "istmt": dict(statut="partiel", sources=["istmt.rnu.tn (modèle officiel existant, fichier non public)"]),
 "universite-centrale": dict(statut="partiel", sources=["rapport 2014/15, École Supérieure Centrale Privée de Droit et de Gestion"]),
 "ihec-sfax": dict(statut="partiel", sources=["rapport 2007/08"]),
 "tekup": dict(statut="partiel", garde={"agrement": "Établissement privé d'enseignement supérieur agréé sous le n° 2014-05"}),
 "mit-polytech": dict(statut="partiel", garde={"label-auteurs": "Par", "label-organisme": "Réalisé au sein de"},
   regles={"note": "MIT Polytech = École Polytechnique Méditerranéenne Privée de Tunis (même modèle qu'EPMT)."}),
}
for e in ECOLES:
    m = MAJ.get(e["id"])
    if not m:
        continue
    e["statut"] = m.get("statut", e["statut"])
    e["sources"] = list(dict.fromkeys(m.get("sources", []) + e["sources"]))
    e["garde"] = {**e["garde"], **m.get("garde", {})}
    e["regles"] = {**e["regles"], **m.get("regles", {})}

# ---------------------------------------------------------------- noms anglais (pages de garde en anglais), sources : recherche 10
UNIV_EN = {"utm": "University of Tunis El Manar", "ucar": "University of Carthage", "ut": "University of Tunis",
           "uma": "University of Manouba", "uso": "University of Sousse", "um": "University of Monastir",
           "us": "University of Sfax", "uk": "University of Kairouan", "ug": "University of Gabès",
           "ugf": "University of Gafsa", "uj": "University of Jendouba", "uz": "Ez-Zitouna University",
           "uvt": "Virtual University of Tunis", "dget": ""}
NOMS_EN = {"enit": "National Engineering School of Tunis", "ensi": "National School of Computer Sciences",
           "insat": "National Institute of Applied Sciences and Technology", "supcom": "Higher School of Communication of Tunis",
           "ept": "Tunisia Polytechnic School", "enis": "National Engineering School of Sfax",
           "eniso": "National School of Engineers of Sousse", "enim": "National Engineering School of Monastir",
           "enig": "National Engineering School of Gabès", "enib": "National Engineering School of Bizerte",
           "enicarthage": "National Engineering School of Carthage", "ensit": "National Higher School of Engineers of Tunis",
           "enetcom": "National School of Electronics and Telecommunications of Sfax",
           "essai": "Higher School of Statistics and Information Analysis", "isi": "Higher Institute of Computer Science",
           "isitcom": "Higher Institute of Computer Science and Communication Technologies of Sousse",
           "isimm": "Higher Institute of Computer Science and Mathematics of Monastir",
           "isims": "Higher Institute of Computer Science and Multimedia of Sfax", "fst": "Faculty of Sciences of Tunis",
           "fss": "Faculty of Sciences of Sfax", "fsm": "Faculty of Sciences of Monastir",
           "esip": "Private Higher School of Engineers of Gafsa", "medtech": "Mediterranean Institute of Technology",
           "mit-polytech": "Mediterranean Private Polytechnic School", "tekup": "TEK-UP University"}
for e in ECOLES:
    if e["id"].startswith("iset-"):
        e["nom_en"] = "Higher Institute of Technological Studies of " + e["ville"]
    else:
        e["nom_en"] = NOMS_EN.get(e["id"], "")

# ---------------------------------------------------------------- liste officielle complète (303 établissements, recherche 11)
# Tout établissement absent du registre détaillé reçoit le profil de sa catégorie (statut « deduit »).
import unicodedata, re as _re
def _n(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return _re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))
TUTELLE = {"Université de Tunis El Manar": "utm", "Université de Carthage": "ucar", "Université de Tunis": "ut",
           "Université de la Manouba": "uma", "Université de Sousse": "uso", "Université de Monastir": "um",
           "Université de Sfax": "us", "Université de Kairouan": "uk", "Université de Gabès": "ug",
           "Université de Gafsa": "ugf", "Université de Jendouba": "uj", "Université Ez-Zitouna": "uz",
           "Université Virtuelle de Tunis": "uvt"}
def _categorie(x):
    t, d = x["type"].lower(), (x["domaines"] or "").lower()
    prive = "priv" in t or "Privé" in x["tutelle"]
    if "iset" in t:
        return "iset"
    if "ingénieur" in t:
        return "prive-ingenieur" if prive else "ingenieur-public"
    if "santé" in t or any(k in d for k in ("médecine", "infirm", "santé", "pharmac", "dentaire", "paramédical")):
        return "sante"
    if any(k in d for k in ("gestion", "économ", "commerce", "financ", "comptab", "droit", "management", "marketing")):
        return "gestion"
    if any(k in d for k in ("lettres", "humaines", "langues", "arts", "éducation", "sport", "musique", "théolog",
                            "patrimoine", "journalisme", "information et communication", "théâtre", "design")):
        return "humanites"
    return "institut-universitaire"
_officiels = json.loads(pathlib.Path(__file__).with_name("etablissements-officiels.json").read_text(encoding="utf-8"))
_connus = {}
for e in ECOLES:
    for k in (e["sigle"], e["nom"], e["id"]):
        _connus[_n(k)] = e
_ids = {e["id"] for e in ECOLES}
for x in _officiels:
    if "préparatoire" in x["type"]:
        continue   # instituts préparatoires : pas de PFE
    ALIAS = {"issatm": "issat-mateur", "esipgafsa": "esip", "esip": "esip"}   # même établissement, graphie différente
    cible = _connus.get(_n(x["nom"])) or _connus.get(_n(x["sigle"])) or \
        next((e for e in ECOLES if e["id"] == ALIAS.get(_n(x["sigle"]))), None)
    if not cible and x["type"] == "ISET":
        cible = next((e for e in ECOLES if e["id"].startswith("iset-") and _n(e["ville"]) in _n(x["nom"])), None)
    if cible:
        cible.setdefault("site", "") or cible.update(site=x["site"] or "")
        if not cible.get("nom_ar") and x["nom_ar"]:
            cible["nom_ar"] = x["nom_ar"]
            cible["regles"] = {**cible["regles"], "nom_ar": "nom arabe issu de la liste ministérielle, à vérifier avant impression"}
        continue
    cat = _categorie(x)
    ident = _n(x["sigle"])[:24] or _n(x["nom"])[:24]
    while ident in _ids:
        ident += "-" + _n(x["ville"])[:6]
    _ids.add(ident)
    niv = ["ingenieur"] if "ingénieur" in x["type"] else ["licence", "mastere"]
    ECOLES.append(E(ident, x["sigle"], x["nom"], TUTELLE.get(x["tutelle"], "dget" if x["type"] == "ISET" else ""),
                    cat, x["ville"], "deduit", [x["source"]], nom_ar=x["nom_ar"], prive="Privé" in x["tutelle"],
                    site=x["site"] or "", niveaux=niv,
                    regles={"domaines": x["domaines"], "tutelle": x["tutelle"],
                            "note": "Aucune page de garde publique : profil de la catégorie « " + cat + " ». Demander le modèle Word du département ou un rapport validé récent ; le nom arabe vient de la liste ministérielle, à vérifier."}))

# ---------------------------------------------------------------- formulation du diplôme par niveau
NIVEAUX = {
    "ingenieur": {"libelle": "Cycle d'ingénieur (PFE, 3e année)", "diplome": "Diplôme National d'Ingénieur",
                  "domaine_prefixe": "en", "type": "Rapport de Projet de Fin d'Études",
                  "pages": "70 à 100 pages (≤ 70 hors annexes à l'ENIT)", "jury": True},
    "licence-appliquee": {"libelle": "Licence appliquée", "diplome": "Diplôme National de Licence Appliquée",
                          "domaine_prefixe": "en", "type": "Rapport de Projet de Fin d'Études",
                          "pages": "30 à 60 pages", "jury": False},
    "licence": {"libelle": "Licence nationale (LMD, mention + spécialité)", "diplome": "Diplôme National de Licence",
                "domaine_prefixe": "en", "type": "Rapport de Projet de Fin d'Études", "pages": "30 à 60 pages",
                "jury": False},
    "licence-fondamentale": {"libelle": "Licence fondamentale", "diplome": "Diplôme de Licence Fondamentale",
                             "domaine_prefixe": "en", "type": "Rapport de Projet de Fin d'Études", "pages": "30 à 60 pages",
                             "jury": False},
    "mastere-professionnel": {"libelle": "Mastère professionnel", "diplome": "Diplôme de Mastère Professionnel",
                              "domaine_prefixe": "en", "type": "Mémoire de Mastère", "pages": "60 à 90 pages", "jury": True},
    "mastere-recherche": {"libelle": "Mastère de recherche", "diplome": "Diplôme de Mastère de Recherche",
                          "domaine_prefixe": "en", "type": "Mémoire de Mastère de Recherche", "pages": "60 à 100 pages",
                          "jury": True},
    "pfa": {"libelle": "Projet de fin d'année (PFA)", "diplome": "", "domaine_prefixe": "",
            "type": "Rapport de Projet de Fin d'Année", "pages": "30 (PFA1) à 50 (PFA2)", "jury": False},
    "stage": {"libelle": "Rapport de stage (initiation / perfectionnement / ouvrier / technicien)", "diplome": "",
              "domaine_prefixe": "", "type": "Rapport de Stage", "pages": "15 à 30 pages", "jury": False},
}

def main():
    import sys as _s
    try:
        _s.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    out = {"version": "2026-12-19", "universites": {k: {"nom": v[0], "nom_ar": v[1], "nom_en": UNIV_EN.get(k, "")} for k, v in UNIV.items()},
           "mise_en_page_commune": MISE_EN_PAGE_COMMUNE, "liminaires_communs": LIMINAIRES_COMMUNS,
           "categories": CATEGORIES, "niveaux": NIVEAUX, "ecoles": ECOLES}
    ids = [e["id"] for e in ECOLES]
    assert len(ids) == len(set(ids)), "identifiants en double"
    p = pathlib.Path(__file__).with_name("ecoles.json")
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    st = {s: sum(e["statut"] == s for e in ECOLES) for s in ("verifie", "partiel", "deduit")}
    print(f"{len(ECOLES)} établissements -> {p.name}  {st}")

if __name__ == "__main__":
    main()
