# The `tnpfe` class: full reference

Engine: **XeLaTeX** (or Tectonic). Files: `tnpfe.cls` (layout), `tnpfe-garde.sty` (covers), `tnpfe-tableaux.sty` (tables), `tnpfe-diagrammes.sty` (TikZ diagrams).

Class options: `english` (English report), `sansarabe` (no Arabic), `brouillon` (DRAFT watermark).

## `\pfeset{…}` keys

### Identity
`universite`, `etablissement`, `etablissement-court`, `departement`, the `-ar` variants (`universite-ar`, `etablissement-ar`), `logo-universite`, `logo-etablissement`, `logo-organisme`, `logo-republique`.

### Diploma
`type-document`, `mention-diplome`, `diplome`, `domaine`, `specialite`, `label-specialite`, `mention`, `option`, `parcours`, `code`, `classe`, `periode`.

### Project
`titre`, `titre-court`, `sous-titre`, `titre-en`, `titre-ar`, `organisme`, `organisme-adresse`, `date-soutenance`, `annee`, `naissance`, `agrement`, `confidentialite`.

### Layout
| Key | Values |
|---|---|
| `marge-haut`, `marge-bas`, `marge-gauche`, `marge-droite`, `reliure` | lengths |
| `interligne` | `1`, `1.15`, `1.5`, `2` |
| `espace-paragraphe`, `alinea` | lengths |
| `numero-page` | `centre`, `droite`, `xsurn`, `aucun` |
| `entete` | `chapitre`, `titre`, `titre-auteurs`, `aucun` |
| `pied-gauche`, `pied-droite` | text |
| `chapitre-style` | `moderne`, `classique`, `sobre`, `encadre` |
| `chapitre-numeros` | `arabe`, `romain` |
| `chapitre-nouvelle-page` | `oui`, `non` |
| `intro-conclusion-toc` | `non`, `oui` |
| `legende-tableau` | `dessus`, `dessous` |
| `legende-style` | `gras-italique`, `italique`, `normal` |
| `legende-sep` | `deuxpoints`, `tiret`, `point` |
| `numerotation-objets` | `chapitre`, `continue` |
| `couleur` | hex code, e.g. `1F3864` |

### Cover page
| Key | Values |
|---|---|
| `page-de-garde` | `classique`, `pdf`, `esprit` |
| `page-de-garde-pdf` | file path |
| `garde-blocs` | ordered list taken from: `entete`, `departement`, `type`, `presentea`, `diplome`, `specialite`, `auteurs`, `titre`, `encadrants`, `organisme`, `jury`, `annee`, `pied`, `espace` |
| `garde-entete` | `logos`, `bilingue`, `troiscolonnes`, `embleme`, `texte`, `aucun` |
| `garde-titre` | `filets`, `doublefilet`, `encadre`, `barre`, `ombre`, `bande`, `simple` |
| `garde-police-titre` | font size |
| `garde-cadre` | `non`, `simple`, `double` |
| `garde-bandes` | `oui`, `non` |
| `garde-encadrants` | `colonnes`, `liste`, `ligne` |
| `garde-republique`, `garde-ministere`, `garde-dget`, `garde-majuscules-entete` | `oui`, `non` |
| `garde-code-position` | `haut-droite`, `entete`, `bas` |
| `garde-annee-position` | `bas`, `haut` |
| `garde-fond` | background image |
| `jury-sur-garde` | `oui`, `non` |
| `entete-droite` | text |
| `presente-a` | text |
| `pied-garde` | text |

### Labels
`label-auteurs`, `label-encadres`, `label-enc-acad`, `label-enc-pro`, `label-organisme`, `label-soutenu`, `label-jury`, `label-annee`, `label-code`, `label-titre`, `validation-texte`, `republique`, `ministere`, `dget`.

### Back cover
`dos-ordre` (e.g. `ar,fr,en`), `dos-entete` (`oui`/`non`), `dos-pied`, `dos-pdf`.

## People and abstracts (in `config/projet.tex`)
```latex
\pfeauteur{Prénom NOM}
\pfeencadrant[academique]{M. Prénom NOM}{Maître assistant, ENIT}
\pfeencadrant[professionnel]{Mme Prénom NOM}{Cheffe de projet, Société X}
\pfejury{Président}{M. Prénom NOM}
\pferesume{fr}{Texte…}{mot-clé 1, mot-clé 2}   % also en and ar
```

## Pages
- `\pagedegarde` · `\pagevalidation` · `\chartenonplagiat` · `\begin{declarationIA}…\end{declarationIA}`
- `\begin{dedicaces}` containing `\begin{dedicace}[À …]…\end{dedicace}`, then `\end{dedicaces}` · `\begin{remerciements}`
- `\pageresumes[fr,en,ar]` · `\tables` (table of contents, list of figures, list of tables, each only if not empty) · `\listeabreviations` · `\listesymboles`
- `\debutpreliminaires` (roman numbering) · `\introductiongenerale` (switches to arabic numbering, page 1) · `\conclusiongenerale`
- `\chapitrenonnumerote{…}` · `\debutannexes` · `\quatriemecouverture`

## Inside a chapter
- `\introchapitre` / `\conclusionchapitre`: unnumbered sections, left out of the table of contents.
- `\cref{fig:x}` gives « figure 1.2 ». `\Cref` capitalises it. Labels: `fig:`, `tab:`, `eq:`, `chap:`, `annexe:`.
- `\sigle{API}{Application Programming Interface}`, then `\gls{API}` in the text. `\symbole{fc28}{$f_{c28}$}{Résistance…}{MPa}`.
- Citations: `\cite{cle}`. `\bibliographieetnetographie` prints the Bibliographie, then the Netographie (`@online`). `\pfebiblio{numerique|alphabetique|auteur-annee|apa}`.
- Units: `\SI{3,5}{\kilo\newton}`, `\num{12500}`, `\SI{20}{\kilowattcrete}`, `\SI{150}{\dinar}`. The decimal comma is automatic.
- Calculations:
  ```latex
  \begin{equation}…\end{equation}
  \begin{avec}\symb{σ}{contrainte}{MPa}\end{avec}
  \AN{…}
  \resultat{…}
  \verif{…}{condition vérifiée}
  ```
- `\figureafournir[hauteur]{ce que l'image doit montrer}{Légende}{fig:label}`: tracked placeholder.
- `\afaire{information manquante}`: shown in red and counted.
- `\begin{remarque}…\end{remarque}` · `\begin{lstlisting}[language=Java,caption=…]` (annexes).

## Ready-made tables
All are longtables (they break across pages), with the caption above and the header repeated on each page. Syntax: `\begin{nom}{Légende}{tab:label}` rows `\end{nom}`.

| Field | Environments |
|---|---|
| IT | `backlogproduit`, `backlogsprint`, `fichecu`, `planningsprints`, `environnementlogiciel` |
| Data / AI | `resultatsmodeles`, `jeuxdonnees` |
| Mechanical / industrial | `cdcf`, `nomenclature`, `amdec` (inside `landscape`, with `\criticite{C}`), `planmaintenance` |
| Civil | `metre`, `ferraillage` |
| Electrical / telecom | `tableES`, `bilanpuissance`, `bilanliaison`, `composants` |
| All fields | `devis` |

Free-column tables: `\begin{comparatif}{L{.3}C{.2}…}{Légende}{tab:x}{\entete{A}&\entete{B}}` and `matricedecision`, with `\oui`, `\non`, `\partiel` and `\choix` (highlighted cell). Column types: `L{fraction}`, `C{…}`, `R{…}`.

## Ready-made diagrams (inside a `figure`)
| Macro / style | Arguments or use |
|---|---|
| `\betecornes` | `{À qui ?}{Sur quoi ?}{Produit}{But}` |
| `\pieuvre` | `{Produit}{E1,E2,E3}{FP1/1/2, FC1/3}` |
| `\sadt` | `{Fonction}{Entrées}{Sorties}{Contrôles}{Support}{A-0}` |
| `fast` environment | forest syntax: `[FS [FT1 [Solution, solution]]]` |
| `\ishikawa` | `{Effet}{Matière/{c1,c2}, Méthode/{c1}, …}` |
| `\cyclescrum`, `\crispdm`, `\cycleenV`, `\deuxtup`, `\dmaic` | no arguments |
| GRAFCET | TikZ styles `etape`, `etapeinit`, `transition`, `receptivite`, `action` |
| Block diagram | styles `pfe/bloc`, `pfe/fleche` |
| Gantt | `\pfeganttstyle`, then `\begin{ganttchart}{1}{24}…` (pgfgantt) |

Packages added per specialty through `config/paquets.tex`: `circuitikz`, `mhchem`, `stanli`, `algorithm2e`.
