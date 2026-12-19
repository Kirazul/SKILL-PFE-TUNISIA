# Génie industriel (Lean, qualité, logistique) and maintenance

Evidence: ENSIT/COFAT, ULT/Valeo, ENIB/Safran, UTM/ERP, ISET Mahdia/SOMOCER, IHEC Sousse/SITEX. Full detail is in `sources/03-…`.

## Génie industriel: Lean / continuous improvement (DMAIC structure)
1. **Entreprise + cadrage**: group, site, products, clients, organigramme, process; **SWOT** (optional); problem framed with **QQOQCP**; SMART objectives; scope via **SIPOC**; project charter; Gantt. The `\dmaic` figure shows the approach.
2. **État de l'art**: Lean (the TPS house, the 7/8 mudas), Lean Six Sigma, DMAIC, and only the tools actually used.
3. **Define / Measure**:
   - product family (**Pareto / ABC**)
   - process mapping, **chronométrage** (n readings, confidence interval)
   - cadence, **takt time**
   - **TRS = TD × TP × TQ** (NF E60-182)
   - **current-state VSM** (lead time vs value-added time)
4. **Analyse**: **Ishikawa 5M/6M** (`\ishikawa`), **5 Pourquoi**, Pareto of stoppages, spaghetti diagram, load/capacity, line balancing.
5. **Improve**: **SMED** (internal → external operations, NF X50-310), **5S** (audit grid before/after), Kanban/supermarket, FIFO, poka-yoke, standard work, **new layout** (Guerchet surface method + comparison of scenarios); **future-state VSM / VSD**.
6. **Control**: KPI dashboard, standards, 5S audits, visual management, PDCA.
7. **Chiffrage des gains**: labour, m², stock value, TRS points gained, in **DT/year**; optionally MILP optimisation or simulation (ARENA, FlexSim).

Logistics variant (ENIB/Safran): flow and zone diagnosis → layout scenarios (comparison table) → standards (work instructions, KPIs, quality procedures).

## Maintenance
1. Company + process + problem (stoppages, costs).
2. Generalities: definitions per **NF EN 13306**; maintenance types (corrective / systematic preventive / condition-based / predictive); **5 maintenance levels**; TPM; X60-010.
3. Analysis of the existing situation:
   - **failure history**, then **ABC / Pareto analysis** (by count, downtime and cost) to pick the critical machine
   - **FMD**: MTBF, MTTR, **D = MTBF / (MTBF + MTTR)**
   - **Weibull** model (β, η, γ) → R(t), λ(t)
4. Functional decomposition of the machine (SADT or tree), then **machine AMDEC** (`amdec` table in `landscape`):
   - columns: Élément | Fonction | Mode | Cause | Effet | Détection | F | G | N | **C = F×G×N** | Action
   - the criticality grid (`\criticite{C}` colours it) **with its thresholds justified** (e.g. C < 12 negligible, C ≥ 27 critical)
   - standard NF EN 60812
5. Ishikawa on the dominant failure modes.
6. **Preventive maintenance plan** (`planmaintenance`): task, frequency, technician, duration, level; maintenance sheets; spare parts (safety stock); proposal of a **GMAO** tool.
7. Gains: downtime avoided, maintenance cost vs cost of failure.

## Standards to cite (and that juries expect)
NF E60-182 (TRS) · NF X50-310 (SMED) · NF X50-150/151 (value analysis, CdCF) · ISO 9001 / IATF 16949 (as company context) · ISO 22400 (KPIs) · NF EN 13306 · NF X60-010 · X60-500 (FMD) · NF EN 60812 (AMDEC) · NF EN 15341 (maintenance KPIs).

## Field-specific jury criticisms
Gains with no figures; time studies with too few readings; criticality thresholds with no justification; a future VSM that does not follow from the analysis; 5S shown only as photos with no audit grid.
