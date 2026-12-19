# projet.json — schéma (écrit par le skill à partir des réponses de l'étudiant)

```json
{
  "ecole": "insat",                      // id, sigle ou nom (pfe.py ecoles <mot>)
  "niveau": "ingenieur",                 // ingenieur | licence-appliquee | licence | licence-fondamentale |
                                          // mastere-professionnel | mastere-recherche | pfa | stage
  "langue": "fr",                        // fr | en
  "arabe": true,                         // résumé arabe (dos + page résumés)
  "plan": "logiciel-scrum",              // pfe.py plans
  "departement": "Département Génie Informatique et Mathématiques",
  "specialite": "Génie Logiciel",
  "domaine": "",                         // ex. INSAT : « en Sciences Appliquées et Technologie » (sinon profil)
  "mention": "", "option": "", "parcours": "",
  "titre": "Conception et développement d'une plateforme …",
  "titre_court": "Plateforme X",          // en-tête de page
  "nom_projet": "la plateforme X",        // injecté dans les titres de chapitres
  "titre_en": "…", "titre_ar": "…", "sous_titre": "",
  "sprints": ["Gestion des comptes", "Suivi des interventions"],
  "auteurs": [{"nom": "Prénom NOM"}],
  "naissance": "",                        // ENIM seulement : « Né le … à … »
  "encadrants_academiques": [{"nom": "M. Prénom NOM", "qualite": "Maître assistant, INSAT"}],
  "encadrants_professionnels": [{"nom": "Mme Prénom NOM", "qualite": "Cheffe de projet, Société"}],
  "jury": [{"role": "Président", "nom": "M. …"}, {"role": "Rapporteur", "nom": "Mme …"}],
  "organisme": {"nom": "Société X", "adresse": "…, Tunis"},
  "annee": "2025-2026", "date_soutenance": "", "code": "", "periode": "", "classe": "",
  "logos": {"universite": "images/logos/universite.png", "etablissement": "images/logos/etablissement.png",
            "organisme": "images/logos/organisme.png"},
  "surcharges": {},                       // toute clé \pfeset (modèle du département), ex. :
                                          // {"page-de-garde": "pdf", "page-de-garde-pdf": "images/garde.pdf"}
                                          // {"label-auteurs": "Élaboré par", "garde-titre": "encadre"}
  "regenerer_chapitres": false            // true = réécrit les squelettes de chapitres (attention : écrase)
}
```
Champs vides = non affichés. Les commentaires `//` ci-dessus sont explicatifs : le vrai fichier est du JSON pur.
