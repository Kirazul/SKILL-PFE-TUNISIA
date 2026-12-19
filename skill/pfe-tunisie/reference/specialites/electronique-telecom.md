# Électronique, systèmes embarqués / IoT, FPGA, télécommunications, biomédical

Evidence: ISET'COM, ISET Djerba, ESSTHS, ENISo FPGA DO-254, ENIG / ISITCOM / ENIT / ISSAT Mateur (telecom). Full detail is in `sources/04-…`.

## Electronics / embedded / IoT
1. Context + specification (functional and non-functional requirements; bête à cornes / pieuvre at ISET).
2. State of the art and existing solutions on the market.
3. **Hardware architecture**: block diagram (supply → acquisition → processing → communication → actuators/display), drawn in TikZ with the `pfe/bloc` style.
4. **Component choices**, each backed by a comparison table:
   - µC: ATmega328 / Mega 2560 / **ESP32** / STM32 / PIC / Raspberry Pi. Criteria: frequency, memory, I/O, ADC, connectivity, **power consumption**, price in DT.
   - sensors (DHT22 vs DHT11…)
   - communication: GSM SIM800/900, Wi-Fi, **LoRa**, BLE, MQTT
5. **Theoretical study of each block**, with numbered equations: power supply (LM7805/LM317, regulators, rectifier bridge), isolation (PC817/MOC3021), power stage (triac, MOSFET), converters (inductance, capacitors, ESR).
6. **Schematic** (KiCad / Altium / Proteus ISIS) + **simulation** (LTspice, ISIS, ADS for RF). Draw small circuits with `circuitikz`; insert full schematics as PDFs.
7. **PCB**: routing, 3D view, fabrication (photos).
8. **Firmware**: flowcharts for each mode, an architecture with a state machine or RTOS, short code excerpts (full code in the annexes), IoT dashboard if any.
9. **Tests and measurements**. This is where most reports are weak. Include:
   - oscilloscope captures, spectrum and network analyser readings
   - a **validation table** (test | expected | measured | ✓)
   - autonomy and power consumption **measured**, not estimated
10. Costing (`composants` table / BOM). Annexes: **datasheets** (only the relevant pages), BOM, source code, Gerber/typon files.

## Digital electronics / FPGA (ENISo DO-254)
Context and standards chapter (DO-254, DAL level) → design flow (**cycle en V**: `\cycleenV`) → functional specification (interfaces: SPI, UART, ARINC 429, watchdog) → choice of target (ASIC vs FPGA; SRAM vs Flash) → VHDL/Verilog architecture → synthesis (resources, timing) → **verification** (testbench, stimuli, checkers, **coverage**, regression, post-layout simulation, timing) → results.

## Telecommunications / mobile networks (the stable Tunisie Télécom / Ooredoo / Orange pattern)
1. Project frame: operator, existing network, problem, objectives, timeline.
2. Technology state of the art: GSM → UMTS → HSPA → LTE → LTE-A → **5G NR** (NG-RAN / 5GC), air interface (OFDMA / SC-FDMA, frame, RBs, numerology), MIMO, AMC, carrier aggregation, QoS (QCI / 5QI).
3. **Dimensioning**:
   - process: pre-dimensioning → coverage → capacity
   - **link budget** UL/DL (`bilanliaison`): EIRP = P_Tx + G_Tx − L_Tx; sensitivity = −174 dBm/Hz + 10 log B + NF + SINR_req; MAPL; margins (penetration, shadowing, interference, body loss)
   - propagation models: Okumura-Hata, **COST-231 Hata**, Walfisch-Ikegami; for 5G, **3GPP TR 38.901** (UMa/UMi)
   - cell radius; tri-sector site area = 1,95·R²
   - **number of sites = max(coverage, capacity)**
4. **Software tool built by the student** (Java/C#/Python): requirements, UML, interfaces. Juries treat it as the « contribution ingénieur ».
5. **Atoll planning**: project, UTM projection, DTM/clutter, sites (azimuth, tilt, height), RSRP/SINR/throughput predictions, PCI allocation, optimisation, then **comparison between the tool and Atoll**.
6. Optimisation / KPIs / drive test (CSSR, drop rate, HOSR, throughput; TEMS, Nemo).
7. Annexes: MCS/CQI tables, PRBs per band, Atoll screenshots.

Cite the specifications **by number**: 3GPP TS 36.xxx (LTE), TS 38.xxx (NR), TR 38.901. In an academic variant, use MATLAB / NS-3 simulation.

Network engineering (IMS, core, transport, SDN/NFV): use the network variant of `informatique.md`, adding architecture, protocols (SIP, Diameter), dimensioning and tests.

## Biomedical / instrumentation: *inferred; no open Tunisian report found*
Clinical context (hospital, department) → physiological principle → **acquisition chain** (sensor → instrumentation amplifier → filtering: band-pass, 50 Hz notch → ADC → µC) → **patient electrical safety (IEC 60601-1)** → signal processing (MATLAB/Python) → validation (simulator, healthy volunteers, ethics committee).
- Biomedical maintenance topics: CMMS, equipment inventory, preventive/corrective maintenance, quality control.
- Metrology: measurement chain, **calibration**, **uncertainties (GUM, ISO/IEC 17025)**.

## Field-specific jury criticisms
No measured test results (« la carte fonctionne »); BOM contradicting the text (320 Ω vs 380 Ω); datasheets pasted in full; theory chapters copied from a textbook with a thin personal contribution; a decimal point in one table and a decimal comma in the next; 3GPP specifications not cited by number.
