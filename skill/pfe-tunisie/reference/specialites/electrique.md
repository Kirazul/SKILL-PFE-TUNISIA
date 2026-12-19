# Génie électrique: automatisme, informatique industrielle, électrotechnique, photovoltaïque

Evidence: ISET Radès ×2, ISET Nabeul, ESPRIT, Polytech Central, ESSTHS, ENSIT, FSS Sfax (16 reports in total). Full detail is in `sources/04-reports-electrique-electronique-telecom.md`.

## Automatisme / informatique industrielle (Siemens, Schneider, supervision)
1. **Entreprise + procédé**: identity sheet, organigramme, **description of the production process** (list of stages or synoptic diagram).
2. **Existing installation**: how it works today (relay logic, old OMRON / S7-200 / S7-300), with the **existing I/O table** and the existing GRAFCET.
3. **Problem → proposed solutions → chosen solution**: an explicit three-step argument.
4. **Specification + functional analysis**: bête à cornes, pieuvre, SADT A-0, FAST (`mecanique.md`).
5. **Hardware choice**, each item justified by a comparison table with prices in DT:
   - PLC: S7-1200 1214C / S7-1500 / S7-300, or a comparison against Arduino
   - TOR and analogue modules
   - HMI: KTP700, TP1500
   - sensors: PT100, 4–20 mA transmitters, ultrasonic, level floats
   - pre-actuators and drives
6. **I/O table** (`tableES`: Mnémonique | **Adresse %I0.0 / %Q0.0 / %IW64** | TOR/ANA | Désignation). Check every address. Real reports list outputs at %I addresses, or give two lamps the same tag.
7. **GRAFCET** per **IEC 60848**, using the TikZ styles `etape`, `etapeinit`, `transition`, `receptivite`, `action`:
   - levels: system view → operative part → control part
   - structure: **safety GRAFCET** (emergency stop) → **operating-mode GRAFCET** (Auto/Manu, initialisation) → **production GRAFCET** (+ fault GRAFCET)
   - **GEMMA** for the operating modes
   - **step and output equations** when the program is translated to Ladder: X_i = (X_{i−1}·R_{i−1} + X_i)·¬X_{i+1}
8. **TIA Portal programming** per **IEC 61131-3** (cite it; none of the Tunisian reports read does):
   - hardware configuration (screenshot)
   - PLC tag table
   - blocks OB1/FC/FB/DB
   - Ladder (LD) for the logic, **SCL** for calculations (KPIs, scaling)
   - analogue scaling with NORM_X / SCALE_X (0–27 648)
9. **Wiring**: input, output and analogue module diagrams (QElectroTech / SEE Electrical; symbols per IEC 60617).
10. **Supervision**: WinCC (Basic/Advanced/Unified) or LabVIEW. Show the home view, synoptic, alarms, trends and user management. Communication over PROFINET / PROFIBUS / OPC UA.
11. **Simulation / validation**: S7-PLCSIM, Factory I/O, plus a **test table** (scenario | expected | observed | ✓).
12. **Economic study** (quote in DT). Annexes: full program (**readable export**, not images), symbol table, panel plans, datasheets.

Industry 4.0 variant (ESPRIT): KPIs TRS/OEE, MTBF/MTTR computed in SCL; MindSphere / Node-RED / cloud; PackML (ISA-TR88.00.02).

## Électrotechnique: low-voltage installation, TGBT, electrical panel (ISET Radès, Nabeul)
1. Description of the installation and specification.
2. **Lighting study** (DIALux): photometric notions, choice of luminaires.
3. **Bilan de puissance** (`bilanpuissance`): P_a = P_n / η; S = P / cos φ; S_used = Σ(Ku·S)·Ks; S_transfo = Ke·S_used (Ke ≈ 1,2–1,25), **rounded up to a standard rating** (63/100/160/250/400/630 kVA).
4. Circuit sizing per **NF C 15-100 / IEC 60364**:
   - I_B = S / (√3·U)
   - cable section via the selection letter and **K = K1·K2·K3**, with I_z ≥ I_n / K
   - **voltage drop** ΔU = b(ρL cos φ / S + λL sin φ)·I_B; limits 3 % lighting / 5 % other uses (6 % / 8 % for a private substation)
   - short-circuit currents Icc (sum of R and X); breaker ratings and trip curves; earthing system (TT + RCD)
   - CANECO BT calculation notes
5. Detailed example calculation for one circuit (e.g. « circuit 20 : lave-vaisselle »).
6. Building the TGBT: equipment, form of separation (**IEC 61439**), assembly, wiring, tests, delivery.
7. Annexes: lighting reports, single-line diagrams, IP ratings.

## Photovoltaïque
**Installation (licence / ingénieur)**:
1. STEG/ANME context (PROSOL ELEC, renewable-energy law); installer company.
2. PV generalities; composition of a system (modules, inverter, DC/AC cables, protections: fuses, surge protectors, DC switch-disconnector, RCD, earthing).
3. **Site study**: coordinates, irradiation (PVGIS/Meteonorm), orientation and tilt, shading.
4. **Consumption assessment** (STEG bills, kWh/year) → **peak power** P_c = E_year / specific yield (≈ 1 600 kWh/kWc/year in Tunisia).
5. **Sizing**:
   - number of modules
   - modules in series: U_oc(−10 °C)·k ≤ U_max of the inverter, and U_mpp(70 °C) ≥ U_mpp,min
   - strings in parallel; inverter compatibility
   - cable sections, **ΔU_DC ≤ 3 % (1 % recommended)**, per **UTE C15-712-1**
6. **PVsyst simulation**: annual production, PR, loss diagram.
7. Plans: **single-line diagram**, layout, labelling.
8. **Economic study**: DT/kWc, annual savings, payback; **compute NPV/IRR** (better than the simple payback most reports stop at).
9. Annexes: datasheets, PVsyst report, a table of the standards applied (IEC 61215, IEC 62446, UTE C15-712-1, STEG connection specifications).

**Control / research (master's)**: single-diode model → boost converter + **MPPT** (P&O, INC) → PWM inverter, PLL, PI regulators in the dq frame → Simulink → power quality (THD, active filter).

## Notation (whole family)
Units always written: kVA, kW, A, mm², V, kWc (never kWp), tr/min, DT. **Decimal comma** everywhere, including tables (`siunitx` does it). Italic variables with upright descriptive subscripts: `P_{\mathrm{a}}`, `K_{\mathrm{u}}`. A separate **symbols list** (`\symbole`) for power and PV reports.

## LaTeX
`\usepackage{circuitikz}` (small circuits, single-line diagrams) · GRAFCET via the tnpfe TikZ styles · `listings` for SCL/ST (language Pascal is close) · `landscape` for large I/O tables.

## Field-specific jury criticisms
Version inconsistencies (TIA V13 vs V16; CPU 314C-2 vs 314-2); I/O address errors; no measured tests; IEC 61131-3 / 60848 / 60617 not cited; components chosen with no comparison table; no power balance or cost study; programs pasted as unreadable images.
