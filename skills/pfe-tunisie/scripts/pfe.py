#!/usr/bin/env python3
"""pfe.py — l'outil en ligne de commande du skill « PFE Tunisie ».

Commandes (toutes en français, pensées pour un débutant) :
  doctor                       vérifie que tout est prêt (Python, LaTeX, biber…)
  outils                       installe Tectonic + biber (Windows, macOS, Linux) et les paquets Python
  ecoles [mot]                 liste / recherche des 299 établissements (statut de vérification inclus)
  plans                        liste des plans de chapitres par spécialité
  init  projet.json  dossier   crée le rapport complet (profil de l'école, page de garde, chapitres)
  build [dossier]              compile le PDF (Tectonic, sinon latexmk/xelatex)
  apercu [dossier] [pages]     rend des PNG des pages (vérification visuelle de la page de garde, etc.)
  lint  [dossier]              contrôle qualité : règles des jurys + anti-IA + cohérence
  manquants [dossier]          ce qui reste à fournir (figures, informations \\afaire)
  verifier [dossier]           audit complet avant dépôt (build + lint + manquants + pages)
  soutenance [dossier]         diapositives Beamer de soutenance (mêmes données que le rapport)
  importer fichier.docx|.pdf   extrait le texte d'un ancien rapport pour le reprendre au bon format
  logos [dossier]              télécharge les logos publics connus (armoiries, dépôts publics)

Aucune dépendance obligatoire hors Python 3.9+. Optionnels : PyMuPDF (apercu, importer pdf), python-docx (importer docx).
"""
from __future__ import annotations
import json, os, re, shutil, subprocess, sys, pathlib, urllib.request

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent
DATA = RACINE / "data" / "ecoles.json"
TEMPLATE = RACINE / "template"
sys.path.insert(0, str(ICI))
from plans import PLANS, FAMILLES, PAQUETS  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

# ============================================================================ utilitaires
def charger_registre() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))

def trouver_ecole(reg: dict, cle: str) -> dict:
    cle_n = norm(cle)
    for e in reg["ecoles"]:
        if cle_n in (norm(e["id"]), norm(e["sigle"]), norm(e["nom"])):
            return e
    cands = [e for e in reg["ecoles"] if cle_n in norm(e["nom"]) or cle_n in norm(e["sigle"])]
    if len(cands) == 1:
        return cands[0]
    raise SystemExit(f"Établissement « {cle} » introuvable ou ambigu. Essayez : pfe.py ecoles {cle}\n"
                     + "\n".join(f"  {c['id']:<18} {c['nom']}" for c in cands[:15]))

def norm(s: str) -> str:
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))

def tex(s: str) -> str:
    """Échappe les caractères spéciaux LaTeX d'une valeur saisie par l'étudiant."""
    if s is None:
        return ""
    rep = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
           "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(rep.get(c, c) for c in str(s))

def kv(d: dict) -> str:
    return ",\n".join(f"  {k} = {{{v}}}" for k, v in d.items())

# ============================================================================ ecoles / plans
def cmd_ecoles(args):
    reg = charger_registre()
    q = norm(" ".join(args)) if args else ""
    marque = {"verifie": "✔ vérifiée", "partiel": "◐ partielle", "deduit": "○ déduite"}
    n = 0
    for e in reg["ecoles"]:
        if q and q not in norm(e["nom"] + e["sigle"] + e["ville"] + e["id"]):
            continue
        n += 1
        print(f"{e['id']:<20} {e['sigle']:<20} {marque[e['statut']]:<13} {e['nom']} ({e['ville']})")
    print(f"\n{n} établissement(s). ✔ page de garde vue sur une source réelle · ◐ texte vu, mise en page déduite · "
          "○ aucune source publique : demander le modèle Word du département.")

def cmd_plans(_):
    for fam, ids in FAMILLES.items():
        print(f"\n[{fam}]")
        for i in ids:
            p = PLANS[i]
            print(f"  {i:<22} {p['nom']}  ({len(p['chapitres'])} chapitres)")

# ============================================================================ init
def fusion_profil(reg: dict, ecole: dict, projet: dict) -> tuple[dict, dict, str, str, list]:
    cat = reg["categories"].get(ecole["categorie"], {})
    niveau = projet.get("niveau", "ingenieur")
    niv = reg["niveaux"].get(niveau)
    if not niv:
        raise SystemExit(f"Niveau « {niveau} » inconnu. Valeurs : {', '.join(reg['niveaux'])}")
    mep = dict(reg["mise_en_page_commune"])
    mep.update(cat.get("mise_en_page", {}))
    mep.update(ecole.get("mise_en_page") or {})
    garde = dict(cat.get("garde", {}))
    garde.update(ecole.get("garde") or {})
    # libellés de diplôme : l'école prime, sinon le niveau
    if niveau in ("pfa", "stage") or "type-document" not in garde:
        garde["type-document"] = niv["type"]
    if "diplome" not in (ecole.get("garde") or {}):
        garde["diplome"] = niv["diplome"]
    if "jury-sur-garde" not in (ecole.get("garde") or {}):
        garde["jury-sur-garde"] = "oui" if niv["jury"] else "non"
    if niveau in ("pfa", "stage"):
        garde["mention-diplome"] = ""
    # couleur : clé de mise en page
    if "couleur" in garde:
        mep["couleur"] = garde.pop("couleur")
    biblio = ecole.get("biblio") or cat.get("biblio") or "numerique"
    dos = ecole.get("dos-ordre") or cat.get("dos-ordre") or "fr,en,ar"
    if not projet.get("arabe", True):
        dos = ",".join(x for x in dos.split(",") if x != "ar")
    lim = ecole.get("liminaires") or cat.get("liminaires") or reg["liminaires_communs"]
    # surcharges explicites de l'étudiant (modèle de son département)
    for k, v in (projet.get("surcharges") or {}).items():
        (mep if k in reg["mise_en_page_commune"] or k == "couleur" else garde)[k] = v
    if projet.get("langue") == "en":
        garde.update(LIBELLES_EN.get(niveau, {}))
        garde.update(LIBELLES_EN["commun"])
        for k, v in (projet.get("surcharges") or {}).items():
            if k in garde:
                garde[k] = v
    garde["dos-ordre"] = dos
    return mep, garde, biblio, dos, lim

# Libellés anglais observés sur les pages de garde réelles (INSAT EN, ENIT TIC, ENIS, ESIP, ENET'Com EN)
LIBELLES_EN = {
    "commun": {"republique": "Republic of Tunisia", "ministere": "Ministry of Higher Education\\\\and Scientific Research", "dget": "General Directorate of Technological Studies",
               "mention-diplome": "In partial fulfillment of the requirements for the", "label-auteurs": "Presented by",
               "label-encadres": "Supervised by", "label-enc-acad": "Academic supervisor",
               "label-enc-pro": "Company supervisor", "label-organisme": "Hosted by", "label-soutenu": "Defended on",
               "label-jury": "in front of a jury composed of", "label-annee": "Academic year",
               "label-specialite": "Specialty", "label-code": "Serial N°",
               "validation-texte": "I authorize the student to submit the graduation project report for the defense."},
    "ingenieur": {"type-document": "Graduation Project Report", "diplome": "National Engineering Diploma"},
    "licence-appliquee": {"type-document": "Graduation Project Report", "diplome": "National Applied Bachelor's Degree"},
    "licence": {"type-document": "Graduation Project Report", "diplome": "National Bachelor's Degree"},
    "licence-fondamentale": {"type-document": "Graduation Project Report", "diplome": "Fundamental Bachelor's Degree"},
    "mastere-professionnel": {"type-document": "Master's Thesis", "diplome": "Professional Master's Degree"},
    "mastere-recherche": {"type-document": "Master's Thesis", "diplome": "Research Master's Degree"},
    "pfa": {"type-document": "End-of-Year Project Report"},
    "stage": {"type-document": "Internship Report"},
}

LIMINAIRES_TEX = {
    "pagevalidation": r"\pagevalidation",
    "dedicaces": r"\input{pages/dedicaces}",
    "remerciements": r"\input{pages/remerciements}",
    "resumes": None,  # calculé (langues)
    "tables": r"\tables",
    "abreviations": r"\listeabreviations",
    "symboles": r"\listesymboles",
    "nonplagiat": r"\chartenonplagiat",
    "fichesynthese": r"\input{pages/fiche-synthese}",
    "pagetitre": r"\clearpage\pagedegarde",
}

def ecrire_profil(dossier: pathlib.Path, ecole: dict, mep: dict, garde: dict, biblio: str):
    statut = {"verifie": "VÉRIFIÉ (page de garde réelle vue)", "partiel": "PARTIEL (texte vu, mise en page déduite)",
              "deduit": "DÉDUIT (aucune source publique : demander le modèle du département)"}[ecole["statut"]]
    lignes = [f"%% Profil GÉNÉRÉ par pfe.py — {ecole['sigle']} ({ecole['nom']})",
              f"%% Statut : {statut}", *[f"%% Source : {s}" for s in ecole.get("sources", [])],
              "%% Pour corriger un détail du modèle de votre département : ajoutez la clé dans « surcharges » de projet.json",
              "%% puis relancez `pfe.py init` (ou modifiez ce fichier directement).",
              r"\pfeset{", kv(mep) + ",", kv(garde), "}", rf"\pfebiblio{{{biblio}}}", ""]
    (dossier / "config" / "profil.tex").write_text("\n".join(lignes), encoding="utf-8")

def ecrire_projet(dossier: pathlib.Path, reg: dict, ecole: dict, projet: dict, garde: dict):
    univ = reg["universites"].get(ecole.get("universite_id") or "", {"nom": "", "nom_ar": ""})
    org = projet.get("organisme") or {}
    vals = {
        "universite": projet.get("universite") or univ["nom"],
        "universite-ar": univ["nom_ar"],
        "etablissement": ecole["nom"], "etablissement-court": ecole["sigle"],
        "etablissement-ar": ecole.get("nom_ar", ""),
        "departement": tex(projet.get("departement", "")),
        "specialite": tex(projet.get("specialite", "")), "domaine": tex(projet.get("domaine", garde.get("domaine", ""))),
        "mention": tex(projet.get("mention", "")), "option": tex(projet.get("option", "")),
        "parcours": tex(projet.get("parcours", "")),
        "titre": tex(projet.get("titre", "Titre du projet")), "titre-court": tex(projet.get("titre_court", "")),
        "sous-titre": tex(projet.get("sous_titre", "")), "titre-en": tex(projet.get("titre_en", "")),
        "titre-ar": projet.get("titre_ar", ""),
        "organisme": tex(org.get("nom", "")), "organisme-adresse": tex(org.get("adresse", "")),
        "logo-universite": projet.get("logos", {}).get("universite", "images/logos/universite.png"),
        "logo-etablissement": projet.get("logos", {}).get("etablissement", "images/logos/etablissement.png"),
        "logo-organisme": projet.get("logos", {}).get("organisme", "images/logos/organisme.png"),
        "logo-republique": projet.get("logos", {}).get("republique", "images/logos/armoiries.png"),
        "annee": tex(projet.get("annee", "2025-2026")).replace("-", "--", 1) if "--" not in projet.get("annee", "") else projet.get("annee"),
        "date-soutenance": tex(projet.get("date_soutenance", "")), "code": tex(projet.get("code", "")),
        "periode": tex(projet.get("periode", "")), "classe": tex(projet.get("classe", "")),
    }
    if projet.get("langue") == "en":
        vals["universite"] = projet.get("universite") or univ.get("nom_en") or vals["universite"]
        vals["etablissement"] = ecole.get("nom_en") or ecole["nom"]
        if garde.get("presente-a"):
            vals["presente-a"] = "presented at the " + vals["etablissement"]
    if ecole["universite_id"] == "dget":
        vals["universite"] = ""
    if projet.get("naissance"):
        vals["naissance"] = tex(projet["naissance"])
    L = ["%% Identité du projet — GÉNÉRÉ par pfe.py depuis projet.json (modifiable à la main)", r"\pfeset{",
         kv({k: v for k, v in vals.items() if v is not None}), "}"]
    for a in projet.get("auteurs", []):
        L.append(rf"\pfeauteur{{{tex(a['nom'] if isinstance(a, dict) else a)}}}")
    for e in projet.get("encadrants_academiques", []):
        L.append(rf"\pfeencadrant[academique]{{{tex(e['nom'])}}}{{{tex(e.get('qualite', ''))}}}")
    for e in projet.get("encadrants_professionnels", []):
        L.append(rf"\pfeencadrant[professionnel]{{{tex(e['nom'])}}}{{{tex(e.get('qualite', ''))}}}")
    roles_en = {"président": "President", "présidente": "President", "rapporteur": "Reviewer",
                "rapporteure": "Reviewer", "examinateur": "Examiner", "examinatrice": "Examiner", "membre": "Member",
                "encadrant académique": "Academic supervisor", "encadrante académique": "Academic supervisor",
                "encadrant professionnel": "Company supervisor", "encadrante professionnelle": "Company supervisor",
                "encadrant": "Supervisor", "invité": "Guest"}
    for j in projet.get("jury", []):
        role = j["role"]
        if projet.get("langue") == "en":
            role = roles_en.get(role.strip().lower(), role)
        L.append(rf"\pfejury{{{tex(role)}}}{{{tex(j.get('nom', ''))}}}")
    L.append(r"\input{pages/resumes}")
    (dossier / "config" / "projet.tex").write_text("\n".join(L) + "\n", encoding="utf-8")

def ecrire_liminaires(dossier: pathlib.Path, lim: list, dos: str):
    L = ["%% Ordre des pages liminaires — GÉNÉRÉ selon le profil de l'établissement", r"\debutpreliminaires"]
    langs_devant = ",".join(x for x in dos.split(",") if x in ("fr", "en")) or "fr,en"
    for item in lim:
        if item == "resumes":
            L.append(rf"\pageresumes[{langs_devant}]")
        elif LIMINAIRES_TEX.get(item):
            L.append(LIMINAIRES_TEX[item])
    (dossier / "pages" / "liminaires.tex").write_text("\n".join(L) + "\n", encoding="utf-8")

def slug(s: str) -> str:
    return norm(s)[:28] or "chapitre"

def ecrire_chapitres(dossier: pathlib.Path, projet: dict):
    plan_id = projet.get("plan", "logiciel-scrum")
    if plan_id not in PLANS:
        raise SystemExit(f"Plan « {plan_id} » inconnu. Voir : pfe.py plans")
    plan = PLANS[plan_id]
    nom = projet.get("nom_projet") or projet.get("titre_court") or "du projet"
    sprints = projet.get("sprints", [])
    chap_dir = dossier / "chapitres"
    for f in chap_dir.glob("chap*.tex"):
        f.unlink()
    (chap_dir / "chapitre1.tex").unlink(missing_ok=True)
    entrees = []
    for i, (titre, sections, consigne) in enumerate(plan["chapitres"], 1):
        t = titre.replace("{projet}", nom)
        for k in (1, 2):
            t = t.replace(f"{{sprint{k}}}", sprints[k - 1] if len(sprints) >= k else f"\\afaire{{objectif du sprint {k}}}")
        f = f"chap{i:02d}-{slug(re.sub(r'{.*?}', '', titre))}.tex"
        corps = [f"%% Chapitre {i} — plan « {plan_id} » ({plan['ref']})",
                 f"%% Consigne : {consigne}" if consigne else "%%",
                 rf"\chapter{{{t}}}\label{{chap:{i}}}", "", r"\introchapitre",
                 rf"\afaire{{introduction du chapitre : 3 à 6 lignes annonçant, dans l'ordre, les sections du chapitre}}", ""]
        for s in sections:
            corps += [rf"\section{{{s}}}", rf"\afaire{{rédiger « {s} » à partir des faits du projet}}", ""]
        corps += [r"\conclusionchapitre",
                  r"\afaire{conclusion : bilan du chapitre en 3 à 5 lignes puis transition vers le chapitre suivant}", ""]
        (chap_dir / f).write_text("\n".join(corps), encoding="utf-8")
        entrees.append(rf"\input{{chapitres/{f[:-4]}}}")
    (dossier / "bib" / "references.bib").write_text(
        "% Bibliographie du rapport. Chaque entrée doit être citée dans le texte (\\cite{cle}).\n"
        "% Ouvrages, articles, normes : @book @article @inproceedings @manual -> « Bibliographie »\n"
        "% Sites web : @online avec urldate = {AAAA-MM-JJ} -> « Netographie » (consulté le …)\n"
        "% Ne jamais inventer une référence : vérifier qu'elle existe (URL, DOI, ISBN).\n", encoding="utf-8")
    (dossier / "annexes" / "annexes.tex").write_text(
        "%% Annexes A, B, C… : chacune citée dans le texte (\\cref{annexe:x}). Pas de remplissage (≤ 1/3 du rapport).\n"
        "\\chapter{Titre de l'annexe}\\label{annexe:a}\n\\afaire{contenu de l'annexe A, ou supprimer les annexes si inutiles}\n",
        encoding="utf-8")
    for f in ("introduction-generale.tex", "conclusion-generale.tex"):
        (chap_dir / f).write_text(
            "%% " + ("Introduction générale : contexte → problématique → objectifs → plan du rapport (1 à 2 pages, sans résultat). Écrite EN DERNIER."
                     if f.startswith("intro") else
                     "Conclusion générale : bilan objectif par objectif avec chiffres, difficultés, limites, perspectives.")
            + "\n\\afaire{" + ("introduction générale" if f.startswith("intro") else "conclusion générale") + "}\n", encoding="utf-8")
    (chap_dir / "chapitres.tex").write_text(f"%% Plan : {plan_id} — {plan['nom']}\n" + "\n".join(entrees) + "\n",
                                            encoding="utf-8")
    paq = ["%% Paquets propres à la spécialité (GÉNÉRÉ)"] + [rf"\usepackage{p if p.startswith('[') else '{' + p + '}'}"
                                                           for p in PAQUETS.get(plan_id, [])]
    (dossier / "config" / "paquets.tex").write_text("\n".join(paq) + "\n", encoding="utf-8")

def cmd_init(args):
    if len(args) < 2:
        raise SystemExit("Usage : pfe.py init projet.json dossier-du-rapport")
    projet = json.loads(pathlib.Path(args[0]).read_text(encoding="utf-8"))
    dossier = pathlib.Path(args[1])
    reg = charger_registre()
    ecole = trouver_ecole(reg, projet["ecole"])
    neuf = not dossier.exists()
    if neuf:
        shutil.copytree(TEMPLATE, dossier)
    else:
        for f in ("tnpfe.cls", "tnpfe-garde.sty", "tnpfe-tableaux.sty", "tnpfe-diagrammes.sty"):
            shutil.copy2(TEMPLATE / f, dossier / f)
    mep, garde, biblio, dos, lim = fusion_profil(reg, ecole, projet)
    # logo de l'université (ou de la DGET pour les ISET), fourni avec le skill
    dest_logos = dossier / "images" / "logos"
    dest_logos.mkdir(parents=True, exist_ok=True)
    uid = ecole.get("universite_id") or ""
    for ext in (".png", ".jpg"):
        src = RACINE / "logos" / "universites" / (uid + ext)
        if uid and src.exists() and not (dest_logos / ("universite" + ext)).exists():
            shutil.copy2(src, dest_logos / ("universite" + ext))
            projet.setdefault("logos", {}).setdefault("universite", f"images/logos/universite{ext}")
    ecrire_profil(dossier, ecole, mep, garde, biblio)
    ecrire_projet(dossier, reg, ecole, projet, garde)
    ecrire_liminaires(dossier, lim, dos)
    if neuf or projet.get("regenerer_chapitres"):
        ecrire_chapitres(dossier, projet)
    opts = []
    if projet.get("langue") == "en":
        opts.append("english")
    if not projet.get("arabe", True):
        opts.append("sansarabe")
    main = (dossier / "main.tex").read_text(encoding="utf-8")
    main = re.sub(r"\\documentclass(\[[^\]]*\])?\{tnpfe\}", lambda m: r"\documentclass" + (f"[{','.join(opts)}]" if opts else "") + "{tnpfe}", main)
    (dossier / "main.tex").write_text(main, encoding="utf-8")
    shutil.copy2(args[0], dossier / "projet.json") if pathlib.Path(args[0]).resolve() != (dossier / "projet.json").resolve() else None
    print(f"Rapport prêt dans {dossier}/  —  établissement : {ecole['sigle']} (profil {ecole['statut']})")
    if ecole["statut"] != "verifie":
        print("⚠  Profil non vérifié sur une page de garde réelle. Si votre département fournit un modèle Word/PDF,"
              "\n   exportez-le en PDF et indiquez \"surcharges\": {\"page-de-garde\": \"pdf\", \"page-de-garde-pdf\": \"chemin.pdf\"}.")
    for k, v in (ecole.get("regles") or {}).items():
        print(f"   • {k} : {v}")
    print("Étape suivante : python scripts/pfe.py build " + str(dossier))

# ============================================================================ outils (installation automatique)
OUTILS = pathlib.Path.home() / ".pfe-tunisie" / "outils"
# Tectonic 0.17 embarque biblatex 3.17 : biber doit être en 2.17 (sinon erreur de version pour le style APA)
TECTONIC = "https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%400.17.0/"
BIBER = "https://sourceforge.net/projects/biblatex-biber/files/biblatex-biber/2.17/binaries/"
def _plateforme():
    import platform
    m = platform.machine().lower()
    if sys.platform.startswith("win"):
        return ("windows", TECTONIC + "tectonic-0.17.0-x86_64-pc-windows-msvc.zip", BIBER + "Windows/biber-MSWIN64.zip/download")
    if sys.platform == "darwin":
        arch = "aarch64" if m in ("arm64", "aarch64") else "x86_64"
        return ("macos", TECTONIC + f"tectonic-0.17.0-{arch}-apple-darwin.tar.gz", BIBER + "MacOS/biber-darwin_universal.tar.gz/download")
    return ("linux", TECTONIC + "tectonic-0.17.0-x86_64-unknown-linux-musl.tar.gz", BIBER + "Linux/biber-linux_x86_64.tar.gz/download")

def _telecharger(url, cible):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "pfe-tunisie-skill/1.0"})
        cible.write_bytes(urllib.request.urlopen(req, timeout=600).read())
        return True
    except Exception:
        curl = shutil.which("curl")
        return bool(curl) and subprocess.run([curl, "-fsSL", "-o", str(cible), url]).returncode == 0

def _extraire(archive, dossier):
    import tarfile, zipfile
    if zipfile.is_zipfile(archive):
        zipfile.ZipFile(archive).extractall(dossier)
    else:
        with tarfile.open(archive) as t:
            t.extractall(dossier)
    for f in dossier.iterdir():
        if f.is_file() and not f.suffix and sys.platform != "win32":
            f.chmod(0o755)

def cmd_outils(args):
    """Installe Tectonic + biber (versions appariées) et les paquets Python optionnels."""
    systeme, url_t, url_b = _plateforme()
    OUTILS.mkdir(parents=True, exist_ok=True)
    for nom, url in (("tectonic", url_t), ("biber", url_b)):
        exe = OUTILS / (nom + (".exe" if systeme == "windows" else ""))
        if exe.exists():
            print(f"✔ {nom} déjà installé : {exe}")
            continue
        print(f"Téléchargement de {nom} ({systeme})… (peut prendre quelques minutes)")
        archive = OUTILS / (nom + "-archive")
        if _telecharger(url, archive):
            _extraire(archive, OUTILS)
            archive.unlink(missing_ok=True)
            print(f"✔ {nom} installé dans {OUTILS}" if exe.exists() else f"✘ {nom} : archive extraite mais exécutable introuvable")
        else:
            print(f"✘ {nom} : échec du téléchargement ({url})")
    r = subprocess.run([sys.executable, "-m", "pip", "install", "--user", "-q", "pymupdf", "python-docx"])
    print("✔ paquets Python (aperçus PNG, import Word)" if r.returncode == 0 else "⚠ pip : installez « pymupdf python-docx » à la main (optionnel)")
    print("Ensuite : python scripts/pfe.py doctor")

def cmd_doctor(_):
    """Vérifie que tout est prêt et dit quoi faire sinon."""
    ok = True
    print(f"Python {sys.version.split()[0]} ✔" if sys.version_info >= (3, 9) else "✘ Python 3.9+ requis")
    moteur, exe = trouver_moteur()
    print(f"Moteur LaTeX : {moteur} ✔ ({exe})" if moteur else "✘ Aucun moteur LaTeX → python scripts/pfe.py outils (ou Overleaf : Compilateur XeLaTeX)")
    ok &= bool(moteur)
    chemin = os.pathsep.join([str(OUTILS), os.path.expanduser("~/tools/biber"), os.environ.get("PATH", "")])
    print("biber ✔ (style APA)" if shutil.which("biber", path=chemin) else "○ biber absent : nécessaire seulement pour le style APA (gestion, humanités) → pfe.py outils")
    for mod, usage in (("fitz", "aperçus PNG des pages"), ("docx", "import d'un ancien rapport Word")):
        try:
            __import__(mod); print(f"{mod} ✔ ({usage})")
        except ImportError:
            print(f"○ {mod} absent ({usage}) → pip install {'pymupdf' if mod == 'fitz' else 'python-docx'}")
    print(f"Registre : {len(charger_registre()['ecoles'])} établissements ✔")
    print("\n✔ Prêt." if ok else "\n→ Lancez : python scripts/pfe.py outils")

# ============================================================================ build / apercu
def trouver_moteur():
    for cand in (shutil.which("tectonic"), str(OUTILS / "tectonic.exe"), str(OUTILS / "tectonic"),
                 os.path.expanduser("~/tools/tectonic/tectonic.exe"), os.path.expanduser("~/tools/tectonic/tectonic")):
        if cand and os.path.exists(cand):
            return ("tectonic", cand)
    if shutil.which("latexmk") and shutil.which("xelatex"):
        return ("latexmk", shutil.which("latexmk"))
    if shutil.which("xelatex"):
        return ("xelatex", shutil.which("xelatex"))
    return (None, None)

def cmd_build(args):
    dossier = pathlib.Path(args[0] if args else ".").resolve()
    moteur, exe = trouver_moteur()
    if not moteur:
        print("Aucun moteur LaTeX trouvé : installation automatique de Tectonic et biber…")
        cmd_outils([])
        moteur, exe = trouver_moteur()
    if not moteur:
        raise SystemExit("Installation impossible (réseau ?). Relancez « pfe.py outils », ou compilez sur Overleaf "
                         "(Compilateur : XeLaTeX).")
    if moteur == "tectonic":
        cmd = [exe, "-X", "compile", "--keep-logs", "--keep-intermediates", "main.tex"]
    elif moteur == "latexmk":
        cmd = [exe, "-xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
    else:
        cmd = [exe, "-interaction=nonstopmode", "main.tex"]
    print("Compilation :", " ".join(os.path.basename(c) if i == 0 else c for i, c in enumerate(cmd)))
    env = dict(os.environ)
    for outil in (str(OUTILS), "~/tools/biber", "~/tools/tectonic"):   # outils locaux (biber pour le style APA)
        d = os.path.expanduser(outil)
        if os.path.isdir(d):
            env["PATH"] = d + os.pathsep + env.get("PATH", "")
    if "\\pfebiblio{apa}" in (dossier / "config" / "profil.tex").read_text(encoding="utf-8") and not shutil.which("biber", path=env["PATH"]):
        print("Style APA : biber manquant, installation automatique…")
        cmd_outils([])
        env["PATH"] = str(OUTILS) + os.pathsep + env["PATH"]
    r = subprocess.run(cmd, cwd=dossier, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    sortie = (r.stdout or "") + (r.stderr or "")
    erreurs = [l for l in sortie.splitlines() if re.search(r"^(error|!)|: error", l)]
    avert = [l for l in sortie.splitlines() if "Warning" in l and ("tnpfe" in l or "undefined" in l)]
    if r.returncode != 0:
        print(sortie[-6000:])
        raise SystemExit("✘ Échec de la compilation (voir ci-dessus).")
    pdf = dossier / "main.pdf"
    pages = nb_pages(pdf)
    print(f"✔ {pdf}  ({pages} pages)")
    for a in avert[:30]:
        print("  ", a.strip())
    return pdf

def nb_pages(pdf: pathlib.Path) -> int:
    try:
        import fitz
        with fitz.open(pdf) as d:
            return d.page_count
    except Exception:
        data = pdf.read_bytes()
        return len(re.findall(rb"/Type\s*/Page[^s]", data))

def module(nom_import, paquet):
    """Importe un module Python ; l'installe automatiquement (pip --user) s'il manque."""
    try:
        return __import__(nom_import)
    except ImportError:
        print(f"Installation de {paquet}…")
        subprocess.run([sys.executable, "-m", "pip", "install", "--user", "-q", paquet])
        import importlib, site
        importlib.invalidate_caches()
        sys.path.append(site.getusersitepackages())
        return __import__(nom_import)

def cmd_apercu(args):
    dossier = pathlib.Path(args[0] if args else ".")
    pages = [int(p) for p in args[1].split(",")] if len(args) > 1 else [1]
    fitz = module("fitz", "pymupdf")
    out = dossier / "apercu"
    out.mkdir(exist_ok=True)
    with fitz.open(dossier / "main.pdf") as d:
        for p in pages:
            if 1 <= p <= d.page_count:
                f = out / f"page-{p:03d}.png"
                d[p - 1].get_pixmap(dpi=110).save(f)
                print(f)

# ============================================================================ lint
ANTI_IA = [
    (r"\s[—–]\s|[a-zà-ü]—[a-zà-ü]|\w\s--\s\w", "tiret cadratin/demi-cadratin comme ponctuation (signature IA n°1)", "virgule, deux-points, parenthèses ou deux phrases"),
    (r"\b(crucial(e|es|s)?|primordial(e|es|aux)?|incontournable(s)?)\b", "mot surreprésenté dans les textes générés", "dire pourquoi c'est important, avec un fait"),
    (r"il est (important|essentiel|crucial|à noter|intéressant) de (noter|souligner|mentionner|rappeler)|il convient de (noter|souligner)|force est de constater", "formule de remplissage typique de l'IA", "supprimer : affirmer directement"),
    (r"dans un monde en (constante|perpétuelle) évolution|à l'ère (du|de la|des) |dans le paysage actuel|de nos jours,", "ouverture générique de texte généré", "commencer par le contexte concret du projet"),
    (r"\ben (somme|définitive)\b", "conclusion mécanique", "supprimer ou reformuler"),
    (r"jou(e|ent|er) un rôle (clé|crucial|essentiel|majeur)|un (véritable )?levier|un atout majeur|valeur ajoutée significative", "cliché IA", "décrire l'effet mesuré"),
    (r"\b(holistique|synergie(s)?|booster|fluidifier|révolutionn\w+|de pointe|seamless|game[- ]changer)\b", "jargon marketing / IA", "terme technique précis"),
    (r"\b(plonger dans|naviguer dans|déverrouiller|tirer pleinement parti)\b", "métaphore typique de l'IA", "verbe simple"),
    (r"il ne s'agit pas (seulement|uniquement) de .{3,80}mais (aussi|également)", "opposition creuse « non seulement… mais aussi »", "une seule affirmation, prouvée"),
    (r"\b(fiable|robuste|évolutive?|sécurisée?|performante?|intuitive?),\s+\w+(e|es|s)?\s+et\s+(fiable|robuste|évolutive?|sécurisée?|performante?|intuitive?)", "triplet d'adjectifs automatique", "un seul qualificatif, mesuré"),
    (r"\\textbf\{[^}]{3,60}\}(?=[^\n]*[a-zà-ü]{3,}[ ,.])", "gras au milieu d'une phrase (tic de chatbot)", "retirer le gras (réservé aux libellés)"),
    (r",\s(soulignant|reflétant|illustrant|garantissant|témoignant|favorisant|renforçant|offrant ainsi|permettant ainsi)\b", "participe présent décoratif", "énoncer le fait dans une phrase à part, ou couper"),
    (r"\b(témoigne(nt)? de|met(tent)? en (lumière|exergue)|s'inscri(t|vent) dans une (dynamique|démarche)|s'avère(nt)? être|marque(nt)? un tournant|l'avenir s'annonce|empreinte durable)\b", "inflation / autorité empruntée (catalogue anti-IA)", "verbe simple + fait précis"),
    (r"\b(c'est là (tout )?(l'enjeu|la clé)|cela (montre|souligne) (bien )?l'importance)\b", "fermeture-slogan de paragraphe", "couper la phrase"),
    (r"\b(voyons maintenant|plongeons|sans plus attendre|voici ce qu'il faut savoir|explorons ensemble)\b", "mise en scène avant le propos", "commencer par le fait"),
    (r"\b(au cœur de|fondamentalement|la véritable question|le nerf de la guerre)\b", "formule qui « sonne profond »", "affirmation précise"),
    (r"\b(selon les experts|de nombreuses études (montrent|ont montré))\b", "autorité empruntée sans source", r"citer \cite{…} ou couper"),
    (r"\b(pourrait potentiellement|il est possible que dans certains cas)\b", "réserves empilées", "une seule réserve, si les preuves l'exigent"),
    (r"\b(j'espère que cela|n'hésitez pas|bien sûr !|excellente question|en tant que modèle|en tant qu'ia|voici (un aperçu|la version))", "reste de conversation avec un chatbot", "supprimer"),
    (r"\b(à la date de mes connaissances|d'après les informations disponibles|à ma connaissance)\b", "limite de connaissance (signe IA)", r"\afaire{…} et demander l'information"),
    (r"\b(les données fournies|l'utilisateur a fourni|le prompt)\b", "auteur absent (signe de texte généré)", "parler de « nos données », « notre étude »"),
    (r"\*\*[^*]+\*\*|(?<!\\)`[^`]+`|^#{1,4}\s", "reste de Markdown", "syntaxe LaTeX (\\textit, \\texttt, \\section)"),
    (r"\b(XX/XX/XXXX|Votre Nom|Université X|\[insérer|TODO\b|lorem ipsum)", "espace non rempli", r"\afaire{…} explicite"),
    (r"\b(une solution (complète|innovante|robuste)|simple, rapide et efficace|haute disponibilité)\b", "formule publicitaire", "décrire ce que fait la solution, chiffre à l'appui"),
    (r"(as an ai( language)? model|as a large language model|en tant qu(e|')\s*(mod[eè]le de langage|intelligence artificielle))", "artefact de chatbot (R-A1)", "supprimer"),
    (r"(i hope this helps|let me know if|feel free to|voulez-vous que je|je suis l[àa] pour (vous )?aider)", "reste de conversation (R-A4)", "supprimer"),
    (r"(contentReference\[|oaicite|utm_source=(chatgpt|openai|claude|perplexity))", "trace de copier-coller depuis un chatbot (R-A5)", "supprimer, citer la vraie source"),
    (r"[\u2192\u2190\u21D2\u26A0\u2705\u274C\u2713\u2714]|[\U0001F300-\U0001FAFF]", "flèche, coche ou émoji dans la prose (R-P3/P4)", "mots, ou \\oui/\\non dans un tableau"),
    (r"[\u201C\u201D]", "guillemets anglais courbes (R-P7)", "« … »"),
    (r"\bil (est|demeure|reste) (crucial|essentiel|primordial|important|fondamental|indispensable) de (noter|souligner|comprendre|rappeler|garder [àa] l'esprit)\b", "formule IA de rang 1 (R-L4)", "affirmer directement"),
    (r"\b(en constante [ée]volution|monde de plus en plus (connect[ée]|num[ée]rique)|comme nous l'avons vu|pierre angulaire|cadre robuste|disruptif|fascinant|captivant)\b", "vocabulaire IA (R-L5/L6)", "fait précis"),
    (r"\b(les experts (estiment|s'accordent)|il est (largement|commun[ée]ment) (reconnu|admis)|selon (de nombreuses|plusieurs) sources)\b", "attribution vague (R-L7)", r"citer \\cite{…} ou couper"),
    (r"\b(en fin de compte|au final|pour r[ée]sumer|l'avenir s'annonce prometteur)\b", "résumé de fin de paragraphe (R-L8)", "couper ou donner un résultat"),
    (r"\b(delv(e|es|ed|ing)|underscor(e|es|ed|ing)|showcas(e|es|ed|ing)|meticulous(ly)?|intricat(e|ely|acies)|commendable|tapestry|pivotal|testament|multifaceted|seamless(ly)?|groundbreaking|ever-evolving)\b", "vocabulaire IA anglais mesuré (Kobak/Liang, R-L1/L2)", "mot simple et précis"),
    (r"\b(not only\b[^.]{0,80}\bbut also|it(?:'|’)s not\b[^.]{0,40}\bit(?:'|’)s)\b", "parallélisme négatif anglais (R-S1)", "une seule affirmation"),
    (r",\s+(mettant en (lumi[èe]re|[ée]vidence|valeur)|assurant|highlighting|underscoring|emphasizing|ensuring|reflecting|fostering|showcasing)\b", "queue participiale (R-S2, ×2 à ×5 chez les LLM)", "phrase séparée avec un fait"),
    (r"url\s*=\s*\{[^}]*(google\.[a-z.]+/search|bing\.com/search|chatgpt\.com|chat\.openai\.com/share)", "référence vers une recherche ou un chat (R-C2)", "citer la source réelle"),
]
REGLES_JURY = [
    (r"(?<![\w'])je (suis|ai|vais|pense|me|peux|dois)\b|\bj'ai\b", "« je » dans le corps du rapport", "utiliser « nous »"),
    (r"(?<![\w'])on (a|peut|va|doit|remarque|constate|trouve)\b", "« on » proscrit par les guides", "utiliser « nous »"),
    (r"\b\d+ ?(ème|eme)\b", "« 2ème » : forme fautive", "« deuxième » ou « 2e »"),
    (r"\betc\s*\.\s*\.|etc…", "« etc... »", "« etc. »"),
    (r"\bMr\.?\s", "« Mr »", "« M. »"),
    (r"!\s", "point d'exclamation", "phrase neutre"),
    (r"ci-dessus|ci-dessous", "renvoi « ci-dessus/ci-dessous » (interdit par les guides)", r"renvoi numéroté \cref{…}"),
    (r"\"[^\"]{2,80}\"", "guillemets droits", "« … »"),
    (r"expérience (très )?(enrichissante|bénéfique|formidable)", "« expérience enrichissante » (le jury ne veut pas la lire)", "bilan factuel + perspectives"),
    (r"wikip[ée]dia", "source Wikipédia", "source primaire (ouvrage, article, documentation officielle)"),
]
TITRES_GENERIQUES = {"conception", "realisation", "réalisation", "introduction", "contexte", "analyse", "implementation",
                     "implémentation", "etatdelart", "état de l'art"}

def iter_tex(dossier: pathlib.Path):
    for f in sorted(dossier.rglob("*.tex")):
        if f.name in ("main.tex",) or f.parent.name == "config":
            continue
        yield f

def sans_commentaires(ligne: str) -> str:
    return re.sub(r"(?<!\\)%.*$", "", ligne)

def cmd_lint(args, quiet=False):
    dossier = pathlib.Path(args[0] if args else ".")
    problemes = []
    labels, refs, cites = set(), set(), set()
    for f in iter_tex(dossier):
        txt = f.read_text(encoding="utf-8")
        dans_code = False
        for n, brut in enumerate(txt.splitlines(), 1):
            l = sans_commentaires(brut)
            if re.search(r"\\begin\{(lstlisting|verbatim|minted)\}", l):
                dans_code = True
            if re.search(r"\\end\{(lstlisting|verbatim|minted)\}", l):
                dans_code = False
                continue
            if dans_code or not l.strip() or l.strip().startswith("\\lstset"):
                continue
            for m in re.finditer(r"\{((?:tab|fig):[^}]+)\}", l if "\\begin{" in l else ""):
                labels.add(m.group(1))
            for m in re.finditer(r"\\figureafournir(?:\[[^\]]*\])?\{[^}]*\}\{[^}]*\}\{([^}]+)\}", l):
                labels.add(m.group(1))
            prose = re.sub(r"\\(label|ref|cref|Cref|cite|gls|url|href|includegraphics|input|SI|si|num)\{[^}]*\}", "", l)
            for rx, quoi, comment in ANTI_IA + REGLES_JURY:
                if quoi.startswith("gras") and f.name in ("remerciements.tex", "dedicaces.tex"):
                    continue  # usage tunisien : noms des encadrants en gras dans les remerciements
                if re.search(rx, prose, flags=re.I):
                    problemes.append((f, n, quoi, comment, brut.strip()[:110]))
            labels.update(re.findall(r"\\label\{([^}]+)\}", l))
            refs.update(re.findall(r"\\(?:c|C)?ref\{([^}]+)\}", l))
            for c in re.findall(r"\\(?:text|paren|foot)?cite\{([^}]+)\}", l):
                cites.update(x.strip() for x in c.split(","))
            m = re.match(r"\s*\\(chapter)\{([^}]*)\}", l)
            if m and norm(m.group(2)) in {norm(t) for t in TITRES_GENERIQUES}:
                problemes.append((f, n, f"titre générique « {m.group(2)} »", "personnaliser avec le nom du projet (critique INSAT)", brut.strip()))
        # structure de chapitre : intro + conclusion
        if "\\chapter{" in txt and "\\debutannexes" not in txt and f.parent.name == "chapitres":
            if "\\introchapitre" not in txt:
                problemes.append((f, 0, "chapitre sans introduction", r"\introchapitre + 3 à 6 lignes", ""))
            if "\\conclusionchapitre" not in txt:
                problemes.append((f, 0, "chapitre sans conclusion", r"\conclusionchapitre + bilan + transition", ""))
            for niv, sous in (("section", "subsection"), ("subsection", "subsubsection")):
                blocs = re.split(rf"\\{niv}\{{", txt)
                for b in blocs[1:]:
                    if len(re.findall(rf"\\{sous}\{{", b)) == 1:
                        problemes.append((f, 0, f"une seule \\{sous} dans une \\{niv} (« jamais de 1.1 sans 1.2 »)", "fusionner ou ajouter une sous-partie", b[:60].replace("\n", " ")))
    for lab in sorted(labels - refs):
        if lab.startswith(("fig:", "tab:", "eq:", "annexe:")):
            problemes.append((dossier, 0, f"« {lab} » n'est jamais cité dans le texte", r"ajouter un renvoi \cref{…} avant l'objet", ""))
    for ref in sorted(refs - labels):
        problemes.append((dossier, 0, f"renvoi vers « {ref} » inexistant", "corriger le label", ""))
    bib = dossier / "bib" / "references.bib"
    if bib.exists():
        cles = set(re.findall(r"@\w+\{([^,]+),", bib.read_text(encoding="utf-8")))
        for k in sorted(cles - cites):
            problemes.append((bib, 0, f"référence « {k} » jamais citée", r"la citer (\cite) ou la retirer (règle INSAT/ISET)", ""))
        for k in sorted(cites - cles):
            problemes.append((bib, 0, f"citation « {k} » absente du .bib", "ajouter l'entrée", ""))
        b = bib.read_text(encoding="utf-8")
        for m in re.finditer(r"@online\{([^,]+),(.*?)\n\}", b, flags=re.S):
            if "urldate" not in m.group(2):
                problemes.append((bib, 0, f"site web « {m.group(1)} » sans date de consultation", "ajouter urldate = {AAAA-MM-JJ}", ""))
    if not quiet:
        for f, n, quoi, comment, extrait in problemes:
            loc = f"{f.relative_to(dossier) if f != dossier and dossier in f.parents else f.name}:{n}" if n else (f.name if f != dossier else "rapport")
            print(f"• {loc} — {quoi}\n    → {comment}" + (f"\n    « {extrait} »" if extrait else ""))
        print(f"\n{len(problemes)} point(s) à corriger." if problemes else "✔ Aucun problème détecté par le lint.")
    return problemes

# ============================================================================ manquants
def cmd_manquants(args):
    dossier = pathlib.Path(args[0] if args else ".")
    n = 0
    log = dossier / "main.afournir"
    if log.exists():
        for l in log.read_text(encoding="utf-8").splitlines():
            if l.strip():
                n += 1
                print("•", l)
    else:
        for f in iter_tex(dossier):
            for i, l in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                for m in re.finditer(r"\\(afaire|figureafournir)(\[[^\]]*\])?\{([^}]*)\}", sans_commentaires(l)):
                    n += 1
                    print(f"• {f.relative_to(dossier)}:{i} — {m.group(3)}")
    print(f"\n{n} élément(s) à fournir." if n else "✔ Rien à fournir : toutes les figures et informations sont en place.")
    return n

# ============================================================================ verifier (audit complet)
def cmd_verifier(args):
    dossier = pathlib.Path(args[0] if args else ".")
    print("=== 1/4 Compilation ===")
    pdf = cmd_build([str(dossier)])
    print("\n=== 2/4 Contrôle qualité ===")
    probs = cmd_lint([str(dossier)])
    print("\n=== 3/4 Éléments manquants ===")
    manq = cmd_manquants([str(dossier)])
    print("\n=== 4/4 Volume ===")
    pages = nb_pages(pdf)
    pj = json.loads((dossier / "projet.json").read_text(encoding="utf-8")) if (dossier / "projet.json").exists() else {}
    reg = charger_registre()
    try:
        e = trouver_ecole(reg, pj.get("ecole", ""))
        print(f"{pages} pages au total. Règle de l'établissement : {(e.get('regles') or {}).get('pages_corps') or reg['niveaux'].get(pj.get('niveau', 'ingenieur'), {}).get('pages', '—')}")
    except SystemExit:
        print(f"{pages} pages au total.")
    ok = not probs and not manq
    print("\n" + ("✔ PRÊT POUR LE DÉPÔT." if ok else f"✘ PAS ENCORE PRÊT : {len(probs)} problème(s), {manq} élément(s) à fournir."))

# ============================================================================ importer (reprendre un ancien rapport)
def cmd_importer(args):
    if not args:
        raise SystemExit("Usage : pfe.py importer ancien-rapport.docx|.pdf [sortie.md]")
    src = pathlib.Path(args[0])
    out = pathlib.Path(args[1]) if len(args) > 1 else src.with_suffix(".extrait.md")
    lignes = []
    if src.suffix.lower() == ".docx":
        docx = module("docx", "python-docx")
        d = docx.Document(src)
        for p in d.paragraphs:
            st = (p.style.name or "").lower()
            t = p.text.strip()
            if not t:
                continue
            m = re.search(r"(heading|titre)\s*(\d)", st)
            lignes.append(("#" * int(m.group(2)) + " " + t) if m else t)
        for ti, tbl in enumerate(d.tables, 1):
            lignes.append(f"\n<!-- tableau {ti} -->")
            for row in tbl.rows:
                lignes.append("| " + " | ".join(c.text.strip() for c in row.cells) + " |")
        img = out.with_suffix("").parent / (src.stem + "-images")
        img.mkdir(exist_ok=True)
        for i, rel in enumerate([r for r in d.part.rels.values() if "image" in r.reltype], 1):
            (img / f"image{i}{pathlib.Path(rel.target_ref).suffix}").write_bytes(rel.target_part.blob)
        lignes.append(f"\n<!-- images extraites dans {img} -->")
    elif src.suffix.lower() == ".pdf":
        fitz = module("fitz", "pymupdf")
        with fitz.open(src) as d:
            for i, p in enumerate(d, 1):
                lignes.append(f"\n<!-- page {i} -->\n" + p.get_text())
    elif src.suffix.lower() == ".tex":
        lignes.append(src.read_text(encoding="utf-8"))
    else:
        raise SystemExit("Formats acceptés : .docx, .pdf, .tex")
    out.write_text("\n".join(lignes), encoding="utf-8")
    print(f"✔ Texte extrait : {out}  ({len(lignes)} blocs). Le skill le restructure ensuite dans le bon plan.")

# ============================================================================ soutenance
def cmd_soutenance(args):
    dossier = pathlib.Path(args[0] if args else ".").resolve()
    sd = dossier / "soutenance"
    if not sd.exists():
        shutil.copytree(TEMPLATE / "soutenance", sd)
        print(f"Diapositives créées : {sd / 'soutenance.tex'} (plan en 12 diapositives, à remplir depuis le rapport)")
    moteur, exe = trouver_moteur()
    if not moteur:
        cmd_outils([])
        moteur, exe = trouver_moteur()
    if not moteur:
        raise SystemExit("Aucun moteur LaTeX : relancez « pfe.py outils » ou utilisez Overleaf (XeLaTeX).")
    cmd = [exe, "-X", "compile", "soutenance.tex"] if moteur == "tectonic" else [exe, "-xelatex", "-interaction=nonstopmode", "soutenance.tex"] if moteur == "latexmk" else [exe, "-interaction=nonstopmode", "soutenance.tex"]
    r = subprocess.run(cmd, cwd=sd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(((r.stdout or "") + (r.stderr or ""))[-4000:])
        raise SystemExit("✘ Échec de la compilation des diapositives.")
    print(f"✔ {sd / 'soutenance.pdf'}  ({nb_pages(sd / 'soutenance.pdf')} diapositives)")

# ============================================================================ logos
LOGOS_PUBLICS = {
    "armoiries": "https://commons.wikimedia.org/wiki/Special:FilePath/Coat_of_arms_of_Tunisia.svg?width=500",
}
def cmd_logos(args):
    dossier = pathlib.Path(args[0] if args else ".")
    dest = dossier / "images" / "logos"
    dest.mkdir(parents=True, exist_ok=True)
    pj = json.loads((dossier / "projet.json").read_text(encoding="utf-8")) if (dossier / "projet.json").exists() else {}
    urls = dict(LOGOS_PUBLICS)
    if pj.get("ecole"):
        e = trouver_ecole(charger_registre(), pj["ecole"])
        for k, u in (e.get("logos") or {}).items():
            urls["armoiries" if k == "republique" else k] = u
    for nom, url in urls.items():
        suffixe = pathlib.Path(url.split("?")[0]).suffix.lower()
        cible = dest / (nom + (".png" if suffixe in (".svg", "") else suffixe))
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "pfe-tunisie-skill/1.0"})
            cible.write_bytes(urllib.request.urlopen(req, timeout=60).read())
            print(f"✔ {cible}")
        except Exception as ex:
            curl = shutil.which("curl")
            r = subprocess.run([curl, "-fsSL", "-A", "pfe-tunisie-skill/1.0", "-o", str(cible), url],
                               capture_output=True, text=True) if curl else None
            if r is not None and r.returncode == 0:
                print(f"✔ {cible}")
            else:
                print(f"✘ {nom} : {ex}")
    print("Les logos de l'université, de l'établissement et de l'organisme d'accueil appartiennent à leurs propriétaires :"
          "\ndéposez les fichiers officiels (site de l'école, modèle du département) dans images/logos/ :"
          "\n  universite.png · etablissement.png · organisme.png")

# ============================================================================
COMMANDES = {"ecoles": cmd_ecoles, "plans": cmd_plans, "init": cmd_init, "build": cmd_build, "apercu": cmd_apercu,
             "lint": cmd_lint, "outils": cmd_outils, "doctor": cmd_doctor, "manquants": cmd_manquants, "soutenance": cmd_soutenance, "verifier": cmd_verifier, "importer": cmd_importer,
             "logos": cmd_logos}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDES:
        print(__doc__)
        sys.exit(0 if len(sys.argv) < 2 else 1)
    COMMANDES[sys.argv[1]](sys.argv[2:])
