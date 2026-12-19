# Gestion, économie, commerce, finance, marketing, humanités, éducation, santé (licence / mastère)

Evidence: ISGIS, ISET Zaghouan SEG, ISEAHZ 2025-26, ISEAHM 2025-26, Université de Tunis (guide PFE 2024-25), ISG Tunis, IHEC, ESSTS Sfax, ESEN. Full detail is in `sources/01-school-guides.md`.

## What is different from engineering reports
- The document is often called **« Mémoire de fin d'études »**, and the cover may read « **Sous la direction de** » (ISEAHZ) instead of « Encadré par ».
- **Citation style**: **APA** (ISEAHZ, Université de Tunis gestion), **Harvard** (ISG Tunis), **AFNOR Z 44-005** (ISET Zaghouan), author-year (ESSTS). Use `\pfebiblio{apa}` or `\pfebiblio{auteur-annee}`; **avoid the numeric style** unless the guide asks for it.
- **The trilingual résumé (AR / FR / EN) on the back cover** is close to universal (ISEAHZ, ISET Zaghouan, ISEAHM). ISEAHZ sets the Arabic font: **Sakkal Majalla 14** (in LaTeX, the closest available is Amiri).
- Page limits are lower (from ≤ 20 at ESSTS to ≤ 50–60).
- The structure is research-shaped rather than project-shaped.

## Plan: management / economics thesis (licence ≈ 30–50 p, mastère ≈ 60–90 p)
1. **Introduction générale**: context, problem stated **as a research question**, hypotheses, objectives, methodology, plan.
2. **Cadre théorique / revue de littérature**: concepts, models and authors, synthesised by theme. Never a list of authors one after another.
3. **Méthodologie**: approach (qualitative / quantitative / mixed); field (company, sector, sample); data collection tools (questionnaire, semi-structured interview, document review); analysis tools (SPSS, R, Excel, NVivo); limits.
4. **Présentation et analyse des résultats**: tables and graphs (pgfplots), statistical tests (χ², t, regression) with p-values, **testing of the hypotheses**.
5. **Discussion**: link back to the literature, managerial recommendations.
6. **Conclusion générale**: answer to the problem, contributions, limits, avenues for research.

Internship-report variant (BTS/licence appliquée in management at ISET): company presentation (identity sheet, organigramme, departments) → analysis of the internship department (procedures, flowchart) → tasks performed → critical analysis and recommendations.

## Plan: humanities / education (ISEAHZ « Licence Éducation et Enseignement »)
Introduction générale → **Cadre théorique** → **Cadre empirique et méthodologique** → **Résultats / discussion** → Conclusion et perspectives → Références (APA) → Annexes (**not paginated** at ISEAHZ) → **3 résumés (AR, FR, EN) + 5 keywords on the back cover**.

## Health (ESSTS Sfax)
≤ 20 pages, author-year citations, a running header with « titre (≤ 40 caractères) + auteur(s) », headings level 1 and 2 at 24 pt before / 12 pt after.

## APA in LaTeX
`\pfebiblio{apa}` (needs biber; works on Overleaf). In-text: `\textcite{bachelard1938}` → Bachelard (1938); `\parencite{astolfi2006}` → (Astolfi et al., 2006). Tunisian laws: use `@legislation` or `@misc` with the full title (« Loi n° 2004-63 du 27 juillet 2004… »).
