# Rédaction : le style des rapports tunisiens, sans aucune trace d'IA

Un jury tunisien lit 10 à 30 rapports par session. Il reconnaît en une page un texte généré : les mêmes tics,
le même rythme, les mêmes mots. Un rapport qui « sent l'IA » perd la confiance du jury, même s'il est juste.
Ce fichier décrit (1) la voix attendue, (2) la banque de formulations réellement utilisées dans les rapports
tunisiens, (3) la liste noire anti-IA, vérifiée automatiquement par `pfe.py lint`.

## 1. La voix attendue

- **« Nous »** partout (nous de modestie), même pour un rapport individuel. Jamais « je », jamais « on »
  (INSAT, ISET Zaghouan, ESPRIT, tous les guides). Les remerciements et la dédicace peuvent passer au « je ».
- **Présent** pour décrire (le système permet, l'architecture se compose), **passé composé** pour ce qui a été
  fait (nous avons développé, nous avons choisi). Pas de futur dans le corps (« nous allons voir ») sauf dans les
  introductions de chapitre, où « nous allons présenter » est l'usage.
- **Phrases courtes** : 15 à 25 mots (guide ISET Kairouan). Une idée par phrase. Un paragraphe = 3 à 6 phrases.
- **Factuel, mesuré, sobre.** Pas de superlatifs (« révolutionnaire », « parfait »), pas de point d'exclamation,
  pas de jugement de valeur (« il faut », « malheureusement »).
- **Chaque affirmation est soit chiffrée, soit sourcée, soit démontrée.** « Le temps de réponse est faible » est
  refusé ; « le temps de réponse moyen est de 180 ms sur 1 000 requêtes » est accepté.
- **Termes anglais** : donner une fois l'équivalent français, puis le terme anglais en *italique*
  (`\textit{framework}`), sauf noms propres et sigles (INSAT notes).
- **Sigles** : développés à la première occurrence via `\gls{}` (la classe le fait seule).
- **Typographie française** (gérée par babel) : espace insécable avant « : ; ? ! », guillemets « », « M. » et non
  « Mr », « Mme », « deuxième » et non « 2ème » (ou « 2e »), « etc. » jamais « etc... », nombres avec virgule
  décimale (`\num{3,14}`), unités avec `\SI{}`.

## 2. Banque de formulations réelles (à adapter, ne jamais copier mot pour mot partout)

Relevées dans les rapports du corpus (ENIT, INSAT, ISI, ISET, ESEN, EPMPT, ESPRIT, 2012–2026).

**Introduction de chapitre** (3 à 6 lignes, annonce du contenu dans l'ordre)
- « Dans ce chapitre, nous présentons l'organisme d'accueil ainsi que le contexte général du projet. »
- « Ce chapitre est consacré à l'analyse et à la spécification des besoins fonctionnels et non fonctionnels. »
- « Après avoir présenté le contexte du projet dans le chapitre précédent, nous abordons à présent… »
- « La conception est une étape décisive du cycle de développement. Dans ce chapitre, nous détaillons… »
- « Ce chapitre décrit la réalisation du premier sprint, dont l'objectif est de… »

**Conclusion de chapitre** (bilan + transition)
- « Dans ce chapitre, nous avons présenté… Le chapitre suivant est consacré à… »
- « Ce chapitre nous a permis de dégager les besoins fonctionnels et non fonctionnels de la solution.
  Nous passons, dans le chapitre suivant, à la phase de conception. »
- « À l'issue de ce sprint, nous disposons d'un incrément fonctionnel qui… »

**Organisme d'accueil**
- « Fondée en 2005, la société X est spécialisée dans… Elle emploie environ 120 personnes et compte parmi ses
  clients… » (chiffres vérifiés et sourcés, sinon `\afaire{}`)
- « Le projet s'est déroulé au sein du département …, sous la responsabilité de… »

**Étude de l'existant / critique**
- « Actuellement, le suivi des … est assuré manuellement au moyen de fichiers Excel, ce qui entraîne… »
- « L'étude de l'existant a révélé les insuffisances suivantes : … »
- « Aucune des solutions étudiées ne couvre à la fois … et …, ce qui justifie le développement d'une solution
  adaptée. »

**Choix justifiés**
- « Notre choix s'est porté sur … pour les raisons suivantes : … »
- « Le tableau X compare … selon les critères de … Il en ressort que … »
- « Nous avons opté pour la méthodologie Scrum, qui convient à un projet dont les besoins évoluent… »

**Résultats**
- « Les tests réalisés montrent que … (tableau X). »
- « Le modèle retenu atteint un score F1 de 0,87 sur le jeu de test, contre 0,71 pour le modèle de base. »
- « Le temps de cycle passe de 42 s à 31 s, soit un gain de 26 %. »

**Introduction générale** (4 temps : contexte → problématique → objectifs → plan)
- « Le présent rapport s'articule autour de quatre chapitres. Le premier chapitre … Le deuxième … Nous
  clôturons ce rapport par une conclusion générale qui dresse le bilan de notre travail et en propose des
  perspectives. »

**Conclusion générale** (bilan objectif par objectif, difficultés, perspectives)
- « Ce projet de fin d'études, réalisé au sein de …, avait pour objectif de … »
- « Au terme de ce travail, nous avons pu … »
- « Comme perspectives, nous envisageons … »
- Interdit en argument central : « Ce stage a été une expérience très enrichissante » (INSAT : le jury « ne veut pas
  voir » cela). Une phrase sobre en fin de conclusion est tolérée, pas plus.

**Remerciements** (ton chaleureux mais sobre, 1 page)
- « Au terme de ce projet, nous tenons à exprimer notre profonde gratitude à … pour … »
- « Nous adressons également nos sincères remerciements aux membres du jury pour avoir accepté d'évaluer ce
  travail. »

## 3. Liste noire anti-IA (vérifiée par `pfe.py lint`)

### 3.1 Ponctuation et typographie qui trahissent l'IA
| Interdit | Pourquoi | À la place |
|---|---|---|
| Tiret cadratin ou demi-cadratin comme ponctuation (« — », « – », « -- » en milieu de phrase) | Signature n° 1 des textes générés ; quasi absent des rapports tunisiens réels | virgule, deux-points, parenthèses, ou deux phrases |
| Tiret « - » en début de ligne pour une liste dans le texte | Liste Markdown déguisée | `itemize` LaTeX, ou une phrase |
| Gras au milieu des phrases pour « mettre en valeur » | Tic de chatbot | rien ; le gras est réservé aux libellés de tableaux |
| Deux-points suivis d'une liste après chaque phrase | Rythme « slide » | prose liée |
| Points de suspension, points d'exclamation, émojis | Non académique | rien |
| Guillemets droits "…" | Anglais/IA | « … » (\enquote{} ou saisie directe) |

### 3.2 Mots et tournures à bannir (français)
« crucial », « essentiel » (en série), « primordial », « incontournable », « véritable », « robuste » (sans mesure),
« innovant », « révolutionnaire », « de pointe », « à l'ère de », « dans un monde en constante évolution »,
« dans le paysage actuel », « il est important de noter que », « il convient de souligner que »,
« il est à noter que », « force est de constater », « en somme », « en définitive », « en conclusion » (en début
de paragraphe hors conclusion), « par ailleurs » (en série), « de plus » en début de trois phrases successives,
« ainsi », « en effet » à chaque paragraphe, « permettant ainsi de », « offrant ainsi », « jouer un rôle clé »,
« un levier », « un atout majeur », « une valeur ajoutée significative », « optimiser » sans chiffre,
« fluidifier », « booster », « synergie », « holistique », « écosystème » (hors sens technique), « au cœur de »,
« plonger dans », « naviguer », « déverrouiller », « tirer parti de » (en série), « garantir » sans preuve,
« seamless », « une solution complète et intuitive », « simple, rapide et efficace ».

### 3.3 Structures à bannir
- **Le triplet automatique** : trois adjectifs ou trois noms à chaque phrase (« une solution fiable, évolutive et
  sécurisée »). Garder un seul qualificatif, prouvé.
- **L'opposition creuse** : « Il ne s'agit pas seulement de …, mais aussi de … ».
- **La question rhétorique d'ouverture** : « Comment garantir … ? C'est la question à laquelle… » (sauf la
  problématique de l'introduction générale, où une question est légitime).
- **La phrase-résumé en fin de paragraphe** qui répète le paragraphe.
- **L'annonce vide** : « Dans cette section, nous allons voir en détail… » en tête de chaque section (seules les
  introductions de chapitre annoncent).
- **Les paragraphes de longueur identique** et les listes à puces partout : alterner prose et listes, une liste
  seulement quand les éléments sont réellement parallèles.
- **Les généralités de manuel** (« Le Machine Learning est une branche de l'IA qui… » sur deux pages) : l'état de
  l'art sert le projet, il n'est pas un cours.

### 3.4 Ce qui rend un texte humain et crédible
- Des **détails concrets du terrain** : noms de services, versions exactes, contraintes réelles rencontrées,
  chiffres mesurés, dates.
- Des **difficultés vraies** et la façon dont elles ont été surmontées (une ou deux, pas une liste).
- Des **limites honnêtes** (« les résultats ont été obtenus sur un jeu de données synthétique »).
- Un **rythme varié** : phrases courtes et moyennes mêlées.
- Une **cohérence parfaite** des termes : un concept = un mot dans tout le rapport.

## 4. Pourquoi ces règles (contexte pour le modèle, à ne pas prêcher à l'étudiant)

Les rapports tunisiens passent par Compilatio, PlagPrevent (DGET/ISET, ENIT), Turnitin ou GPTZero
(`sources/08-anti-ia.md`). Ces outils signalent : (1) le texte proche de sources publiées (plagiat) ;
(2) le texte au vocabulaire et au rythme typiques des LLM. Le modèle écrit donc de façon à ce que le rapport
soit **original et naturel** :
- **Originalité** : jamais de copie ni de paraphrase serrée d'une source ; les définitions (Scrum, UML, MVC…) et
  l'état de l'art sont réécrits avec ses propres mots à partir des sources lues, puis cités ; les citations
  textuelles sont courtes, entre « », avec la référence. Les formules toutes faites de dédicace et de remerciements
  sont les premières sources de faux positifs : les personnaliser.
- **Naturel** : le détail concret du projet dans chaque paragraphe (noms de modules, versions, chiffres mesurés,
  difficultés réelles, alternatives rejetées), le rythme varié, la liste noire du § 3. C'est ce qui distingue un
  texte humain d'un texte générique.
- Ne pas sur-corriger : une grammaire parfaite, un registre soutenu, un connecteur isolé ne sont pas des signes
  d'IA ; seules les accumulations comptent. « Est », « a », « permet » sont des verbes normaux.
- Pas de faux « humaniseurs » (fautes volontaires, caractères invisibles, lettres sosies, paraphrase automatique
  d'un texte d'autrui) : les détecteurs les ciblent explicitement et le rapport se dégrade.

Le skill **rédige le rapport complet** pour l'étudiant, en respectant ces règles d'écriture.

## 5. Règle d'or

Le skill rédige à partir des **faits fournis** (projet.yaml, dépôt de code, notes, journal de stage, réponses de
l'étudiant). Il n'invente **jamais** un chiffre, une date, un nom, un résultat de test, une information sur
l'entreprise. Une information manquante devient `\afaire{…}` (visible en rouge, comptée par `pfe.py manquants`),
puis une question posée à l'étudiant.
