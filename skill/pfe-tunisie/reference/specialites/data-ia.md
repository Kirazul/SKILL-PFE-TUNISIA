# Data science / intelligence artificielle (ML, DL, NLP, vision, LLM)

Use this plan when **the model is the deliverable**. If AI is only one feature of a software product, use `informatique.md` with an « IA » sprint instead.
Evidence: Ooredoo HR-turnover report (CRISP-DM), UCAR NIDS 2025-26, ISIMA deep-learning report, ESSAI template.

## Methodology
**CRISP-DM** is the standard. Show its cycle with `\crispdm`, then add a table « phase → chapitre → livrable ». TDSP and SEMMA are acceptable alternatives, but no Tunisian reports using them were found. If the project also includes an application, add UML for that part.

## Canonical plan (ingénieur ≈ 70–100 p)
1. **Contexte général** — organisme; problématique **métier** (not technical); measurable objectives (target metric, latency, cost); existant + critique; solution; **pipeline / overall architecture figure**; methodology (CRISP-DM + mapping table); planning.
2. **État de l'art** — concepts (ML/DL, the relevant architectures: CNN, Transformers, GBDT…); related work; **comparative table**: approach × dataset × metric × limits; positioning of our work.
3. **[Besoins + conception]** — only when there is an application: actors, FR/NFR, use cases, sequence diagrams, classes.
4. **Compréhension et préparation des données**
   - sources and collection (legal basis, consent, anonymisation; cite the Tunisian law **Loi organique n° 2004-63** on personal data protection, INPDP)
   - **dataset comparison** (`jeuxdonnees`: name, size, classes, year, licence)
   - description (variables, target), EDA (distributions, correlations, class imbalance), data quality
   - cleaning, feature engineering, encoding, normalisation
   - **train/val/test split**: stratification, temporal split if relevant, **leakage guard**
5. **Modélisation et évaluation**
   - candidate models with justification; a **baseline** (majority class / logistic regression / heuristic)
   - protocol: k-fold CV, fixed seeds, hardware (GPU, training time)
   - hyperparameter tuning (grid/random/Optuna), with the search space stated
   - metrics suited to the task: classification (precision, recall, F1, ROC-AUC, **matrice de confusion**); regression (MAE, RMSE, R²); detection (mAP@0.5, IoU); NLP (BLEU, ROUGE, F1); RAG (faithfulness, answer relevance, context precision); and always latency and cost
   - **benchmark table** of models (`resultatsmodeles`) with the best value in bold
   - learning curves, ablation, threshold selection, **error analysis** (examples of failures)
   - discussion: limits, bias, generalisation
6. **Déploiement / réalisation (MLOps)** — serving (FastAPI/Flask), integration, Docker, orchestration, monitoring (drift), UI screenshots, [Power BI].
7. **Conclusion générale** — results **with figures**, limits (data, synthetic data, generalisation), perspectives.

## Figures that are expected
CRISP-DM cycle · pipeline · dataset comparison · EDA plots (pgfplots or images) · correlation heatmap · confusion matrix · ROC / PR curves · training / validation curves · model benchmark table · deployment architecture.

## Rules juries enforce for data/IA work
- **No invented figure** (ESPRIT rule: « Aucun chiffre inventé »). Every number must be reproducible: give the seed, split and code location.
- Results obtained on synthetic or simulated data must be labelled as such. The Ooredoo report did this, and juries value it.
- Always include a baseline. Saying « 95 % accuracy » on an imbalanced dataset with no other metric is criticised every time.
- Cite the datasets and libraries in the bibliography (scikit-learn, PyTorch, Hugging Face…).
- Add an ethics/reproducibility paragraph: data protection, bias, energy cost (the AVIONAV 2026 report had an annex on this).
- An AI model is not a contribution in itself. The jury asks what **you** did: data work, adaptation, evaluation, integration.
