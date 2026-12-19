# Ce qui distingue un rapport noté Très Bien / 18+ (2022–2026) — liste vérifiable

Source : `sources/07-excellent-recent-reports.md` (rapports réels notés 18/20 et « Très Bien », grilles ISGIS,
ESPRIT, ESPRIM, modèles 2025-26). Le skill vise **tous** ces points ; `pfe.py verifier` en contrôle une partie.

## Cadrage
1. L'introduction générale contient une phrase de **problématique** explicite, **3 à 6 objectifs formulés par des
   verbes**, et le plan (une phrase par chapitre). La conclusion générale reprend **chaque objectif** et dit s'il
   est atteint.
2. **Étude de l'existant → Critique de l'existant → Solution proposée**, avec au moins une douleur **chiffrée**
   (heures de travail manuel, taux d'erreur, coût).
3. Chaque choix majeur (méthodologie, architecture, outil, modèle, matériel) = **tableau comparatif suivi d'un
   paragraphe « Choix adopté »**. Au moins **3** paires dans le rapport.

## Preuves
4. Un **chapitre ou une section de validation** avec un protocole (découpage des données / validation croisée,
   plan de test, montage de mesure).
5. Au moins un **tableau de référence** comparant ≥ 3 alternatives ou une base de référence **avec le même
   protocole** et des métriques standard.
6. **Chaque chiffre a une cible ou une référence** : « 180 ms contre un objectif < 500 ms » ;
   « 1 237 s contre 1 206 s mesurés par l'ingénieur ».
7. **Limites honnêtes** : une sous-section « Limites » ou « Analyse critique » qui nomme les résultats faibles et
   les échecs d'outils, avec leurs causes, transformés en perspectives. (Un rapport a obtenu « Très Bien » avec des
   scores faibles parce qu'il les analysait franchement.)
8. **Reproductibilité** : versions, source/taille/date des données, hyperparamètres, lien vers le dépôt ou la
   démonstration (annexe).

## Érudition
9. **≥ 25 références**, dont **50 à 60 % d'articles, normes ou ouvrages** ; style numérique IEEE ; toute figure
   ou tout tableau non original porte sa source ; toute entrée est citée.
10. L'état de l'art contient au moins un **tableau comparatif** des travaux ou solutions ; les **normes** sont
    citées quand elles s'appliquent (IEC 61131, Eurocodes, NF C 15-100, 3GPP…).

## Forme
11. Volumes observés : 90 à 125 pages au total, corps de 60 à 80 pages, **50 à 125 figures, 6 à 30 tableaux**,
    3 à 6 chapitres centraux (toujours dans la limite de l'école : ISGIS ≤ 60, ENIT TIC 70…).
12. Toute figure/tout tableau est numéroté (chapitre.n), légendé et **cité dans le texte** (« Le tableau 2.6
    présente… »).
13. Pages liminaires complètes et dans l'ordre de l'école.
14. Diagrammes propres (UML, SysML, GRAFCET) : un cas d'utilisation global puis des vues par sprint/module ;
    vectoriels et lisibles à 100 % ; GRAFCET formalisé jusqu'aux équations.
15. Introduction et conclusion à chaque chapitre.

## Intégrité
16. Rapport de similitude sous le seuil de l'école (SUP'COM 10 %, ESPRIT 18 %, 15 % par défaut).
17. Données confidentielles masquées ou anonymisées (version « académique » si besoin).

## Différenciateurs 2025-26 (optionnels)
18. Annexe **bilan carbone** du PFE (guide ISI 2026) ou paragraphe « enjeux énergétiques et environnementaux »
    (programme Polytechnique Sousse ; critère « approche environnementale » des concours d'entreprises).
19. Livrables au-delà du PDF : dépôt Git, vidéo de démonstration, URL de déploiement, cités en annexe.
