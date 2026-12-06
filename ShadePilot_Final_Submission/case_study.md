# ShadePilot — Batch-start shade-correction assistant
**Banao Technologies | Task 2 case study | Client A — ceramic tiles**  
**Prepared by:** Poorvika N P | **Status:** Discovery-stage proposal

> **Evidence labels used in this proposal:** *Client-reported* means stated in the brief/discovery material and still subject to verification. *Proposal* means a recommended design or pilot target, not a demonstrated client result. *Synthetic* means generated solely for the prototype and not measured on a real factory line.

## 1. Executive summary

Client A can compare a fired production tile with its master using laboratory colour measurements. The difficult step is deciding **which printer-file channels to adjust, and by how much**, so that the next fired tile moves closer to the approved master without damaging the design.

I recommend **ShadePilot**, a lab-side, batch-start correction assistant for a tightly scoped pilot: one plant, one printer/line, one stable SKU or SKU family. It will combine paired master/sample Lab measurements, printer-channel settings and a small amount of process context to estimate a local print-to-fired-colour response. It will recommend a bounded adjustment only when the data support one. QC/design reviews and approves every change; the system never writes directly to a printer, PLC or kiln.

**Target outcome (proposal, supported so far only by a synthetic simulation):** median 2 correction rounds instead of about 3-4, and roughly 4× fewer live test tiles per changeover, with QC keeping full approval. The value hypothesis is fewer trial variants and fewer correction/re-fire cycles—not eliminating physical firing validation. A calculation may take minutes; the fired result still needs to be measured. The pilot is designed to prove or disprove the underlying mapping before any multi-plant rollout.

## 2. Problem understanding and current workflow

### The real problem behind the request

The initial request is framed as comparing a master tile with a production tile and suggesting a printer input-file change. A camera or image-comparison model could detect a visual difference, but detection alone does not answer the operational question: **how should the controllable printer channels change to reduce the fired-tile Lab error?**

The proposed system therefore focuses on the inverse relationship between printer-file settings and the *measured fired output*. It does not assume that every shade mismatch is caused by the digital file. Glaze, body/raw-material variation and kiln conditions can also affect the fired result.

### Current-state process (to confirm during discovery)

1. A batch/changeover is prepared using an existing reference file and master tile.
2. A test tile is printed, fired and measured/visually checked.
3. If the result is outside QC acceptance, an operator edits the file and creates multiple variants.
4. Variants are printed/fired/measured; QC selects a candidate and may repeat the cycle.
5. Production may continue while correction is in progress, creating potential off-shade output.

The discovery material reports approximately **6–7 hours per correction round** and **6–7 variants** in the current trial loop. It also mentions **5,000–10,000 m²** potentially affected, but that quantity is unclear and must not be used as a confirmed financial baseline. The client has indicated that the immediate need is at batch start rather than continuous line monitoring. These points will be validated with QC and production.

### Stakeholders and adoption needs

| Stakeholder | Role / concern | What ShadePilot must provide |
|---|---|---|
| Special Projects Lead / sponsor | Business outcome and proof | Measured baseline, pilot gates, clear go/no-go |
| IT & OT procurement | Security, hardware, OEM dependencies | No OT write access; deployment and support plan |
| QC / laboratory team | Daily users and acceptance authority | Explainable suggestions, measurement SOP, override and sign-off |
| Design team | Master artwork and design intent | Versioned file changes and design-preservation limits |
| Production / plant manager | Line schedule and off-shade exposure | Minimal disruption and agreed batch-release workflow |
| Printer/RIP OEM or vendor | Supported channel controls and file format | Verified, safe import/export path |

## 3. Unknowns and priority discovery questions

The following questions are ranked because the answers determine feasibility, scope and the safety of the recommendation.

| Priority question | Why it matters | Temporary assumption / action |
|---|---|---|
| 1. What printer, RIP/controller, file format and six controllable channels are used? Can we receive a safe sample file and channel mapping? | Determines whether a suggested adjustment can be represented and applied safely. | Assume QC/design can manually apply an approved file change; no direct machine write. Verify with OEM. |
| 2. Are there paired records linking channel settings/file versions to fired-tile Lab readings and QC outcomes? How many, and for which SKUs/lines? | Tile readings without the corresponding input change cannot teach the model the channel response. | Audit available logs; if inadequate, run a controlled calibration design on a small number of SKUs. |
| 3. What are the agreed colour/gloss tolerances and measurement SOP? | “Match” must be measurable and repeatable. | QC defines SKU-specific acceptance limits, instrument geometry, illuminant/observer, measurement locations and repeat procedure before testing. |
| 4. What changes between batches—body, glaze, ink lots, recipe, line speed, kiln curve/temperature/dwell? | These may shift fired colour independently of printer-file changes. | Start on one stable line/recipe and capture available process metadata. |
| 5. What are site security, workstation, data-retention and approval requirements? Who releases the final file? | Determines deployment and governance. | Propose a local workstation/edge deployment, manual file exchange and named QC/design approval. |

Before extending to the UAE, India and Bangladesh plants, verify whether printers, RIP profiles, instruments, recipes and acceptance tolerances are comparable. No cross-site model transfer is assumed.

## 4. Options considered and recommendation

| Option | Strength | Limitation / decision |
|---|---|---|
| Image-only computer vision | Visual record, pattern/defect inspection | Lighting, gloss and camera conditions affect RGB; does not infer a safe channel correction. Not the correction engine. |
| Lab dashboard | Makes master/sample differences visible and traceable | Reports error but does not map it to a printer adjustment. Include as UI functionality, not the whole solution. |
| **ShadePilot correction assistant** | Learns local channel-to-fired-Lab response and proposes bounded changes | **Recommended** for a controlled, advisory pilot. |
| Full colour-management / ICC workflow rebuild | Potentially broader long-term consistency | OEM- and workflow-dependent; defer until printer/RIP constraints are understood. |
| Full process digital twin / root-cause AI | Could study kiln/material effects | Requires broader sensors, process data and domain work; out of scope for this first pilot. |

**Recommendation:** build the smallest useful lab-side assistant. Do not build continuous video analytics, automated printer/PLC/kiln writes, a multi-plant platform or a root-cause engine in this phase.

## 5. End-to-end solution engineering

### Workflow

1. **Select job:** operator selects plant, line, printer/RIP profile, SKU, batch and approved master version.
2. **Capture baseline:** import the master and current fired-sample Lab readings at agreed measurement locations. Record gloss separately if the instrument/data are available.
3. **Validate inputs:** check instrument metadata, repeatability, missing values, SKU/profile match and whether the sample is within the calibration envelope.
4. **Estimate error:** calculate ΔL, Δa, Δb and an agreed colour-difference metric (for example CIEDE2000/ΔE00 once the measurement method is confirmed). Display components, not only one score.
5. **Recommend:** estimate a local sensitivity matrix J, where each column describes the change in fired Lab associated with a small change in one printer channel. Solve a regularised, bounded optimisation for a small channel adjustment. Prefer a simple adjustment that changes as few channels as practical.
6. **Guardrail:** show a recommendation only if the input is within the calibrated operating range, the predicted improvement exceeds a validation threshold, and no channel/design/OEM limit is breached. Otherwise abstain and route to QC.
7. **Human approval:** QC/design reviews the reason, proposed channel delta, expected residual error, confidence/coverage status and before/after file diff. An authorised user applies or rejects it.
8. **Physical validation:** print and fire the approved test tile, measure it using the same SOP, record the outcome and update the calibration dataset.
9. **Release and learn:** QC accepts the result and designates the approved file version. Store the complete audit trail; do not overwrite the master silently.

### Data required

**Minimum required:** SKU and batch ID; plant/line/printer/RIP profile; master and sample IDs; file version/hash; six channel values and units (to be confirmed); paired Lab readings at fixed locations; measurement instrument and method metadata; QC accept/reject outcome; approved final file version.

**Useful context where available:** body/glaze/ink lot, recipe, line speed, kiln curve/zone temperatures, peak temperature and dwell. Capture these to detect confounding, not to claim root-cause capability in v1.

A controlled-light photograph may support traceability or pattern inspection, but it is not the primary colour measurement. Gloss is recorded and displayed as a separate quality dimension; v1 does not promise to correct gloss by changing ink channels.

### Model and optimisation

- Start with a transparent local linear/response-surface model for one SKU/line/printer profile. Use Ridge regression or another regularised regression as a baseline.
- Estimate the local channel-response matrix from **controlled, measured perturbations** and/or reliable historical paired records. A pooled prior may be explored only if cross-SKU transfer is validated.
- For measured Lab error e (ΔL, Δa, Δb), solve a regularised constrained problem: choose the channel change Δc that minimises |J·Δc + e|² + λ|Δc|², subject to OEM/channel limits and a conservative per-round step cap.
- Penalise unnecessary channel changes and preserve design constraints. Refit/update the local response only from observed input-output pairs.
- Keep a held-out validation set. Report recommendation coverage and abstention rate as well as accuracy; never hide difficult cases.
- If the relationship is unstable, the input is out of range, or process variation appears dominant, return **“No reliable recommendation — QC investigation required.”**

This is a decision-support model, not a causal claim that printer-file changes explain every shade shift.

### Architecture and deployment

A lightweight local web UI/API with a small relational store is sufficient for the pilot: CSV/manual import for spectrophotometer exports and printer settings; model service for calibration/inference; versioned recommendation and audit log; CSV/exported corrected file for QC/design review. Use role-based access, least privilege, encryption where supported, backups and a documented retention policy. No OT network connection or machine write access is required for the pilot. Any future integration requires separate OEM, IT/OT and safety approval.

## 6. Evaluation plan, metrics and stop conditions

### Baseline and validation design

- First collect at least **10 comparable historical changeovers** if available to estimate baseline rounds, variants, elapsed time, final colour/gloss acceptance and affected area. The reported 6–7-hour and 6–7-variant figures are hypotheses until measured.
- Conduct a measurement repeatability study before modelling: repeat readings on the same tile/locations and confirm the instrument/SOP is stable enough for the intended tolerance.
- Build calibration data using available paired records plus a safe, QC-approved designed set of channel perturbations. Do not use uncontrolled production changes as experiments.
- Validate chronologically on held-out runs, not random rows from the same changeover. If fewer than 20 blind cases are available, report feasibility and uncertainty rather than claiming production-grade validation.
- Run a controlled pilot on one plant, one line, one stable SKU/SKU family. QC owns measurement and acceptance; production records elapsed time and affected area; the project team logs all suggestions, abstentions and outcomes.

### Proposed pilot gates (to be agreed with the client before testing)

| Metric | Proposed gate |
|---|---|
| Recommendation latency | Median ≤10 minutes and 90th percentile ≤15 minutes after complete data capture; excludes print/firing/cooling. |
| Colour acceptance | On blind chronological cases: median ≤ 2 rounds to QC-approved tolerance; ≥ 60% of changeovers pass within 2 rounds and ≥ 90% within 4; remainder escalated to QC, never forced. |
| Manual comparison | Final accepted colour no worse than the current QC process (paired difference reported). |
| Test tiles | ≥ 50% fewer live test tiles per accepted changeover versus the measured baseline (one-time calibration tiles reported separately). |
| Affected area | ≥ 20% less off-shade area per changeover versus the measured baseline (this is the number the value case rests on). |
| Governance | 100% of released files have named human approval, version traceability and rollback; zero unapproved machine writes. |
| Coverage | Report percentage of cases receiving a recommendation versus abstention; review out-of-range cases separately. |

ΔE00 ≤1.0 may be evaluated only if QC confirms it is appropriate for the SKU, finish, instrument and viewing conditions. It is not presented as a universal tile acceptance standard. Gloss limits are agreed separately.

**Pause/stop if:** paired data are insufficient; instrument repeatability is poor relative to the tolerance; safe channel mapping cannot be verified; blind performance fails to outperform or match the manual baseline after one documented recalibration; process variation dominates the printer response; or any workflow requires bypassing QC, OEM constraints or IT/OT approval. If stopped, deliver the data-quality and feasibility findings rather than forcing a model into production.

## 7. Delivery plan and client dependencies

**Proposed six-week pilot, starting only after access and data prerequisites are met.**

| Week | Our work / deliverable | Client dependency |
|---|---|---|
| 1 | Discovery workshop, process map, security review, select one SKU/line, agree QC SOP and success criteria | QC, design, production and IT/OT owners; printer/RIP details |
| 2 | Data audit, repeatability check, baseline definition and feasibility report (**first client result**) | Master/sample tiles, paired records, instrument exports |
| 3 | Controlled calibration (about 24 designed test tiles per SKU, 1-2 kiln loads) and an **offline backtest on your historical records: first model result** | QC-approved test slots, safe channel variations, historical records |
| 4 | Working lab-side MVP, import/export and audit trail | Workstation access and file format confirmation |
| 5 | Chronological blind validation and operator feedback | QC measurement and production records |
| 6 | Pilot report, handover, risk register and go/no-go recommendation | Sponsor/QC review and decision |

The schedule pauses if client data, test firing slots or approvals are delayed. Additional SKUs, plants, OEM integration and production deployment are separately scoped.

## 8. Commercial model and illustrative value

### Proposed pilot price

**Proposed fixed-fee pilot: US$44,000** for the six-week scope above, subject to final staffing, travel, tax and procurement review. Milestones: 30% at kickoff (US$13,200), 40% after the week-4 MVP demonstration (US$17,600), 30% after the final validation report and handover (US$13,200). Optional hardware, major OEM fees, additional plants/SKUs and post-pilot production support are excluded and require written approval.

**Illustrative delivery-cost estimate (internal planning assumption):**

| Role / cost | Arithmetic | Estimate |
|---|---:|---:|
| FDE | 10 days × $700 | $7,000 |
| ML/data engineer | 15 days × $700 | $10,500 |
| Full-stack/integration | 8 days × $650 | $5,200 |
| QA/deployment | 5 days × $600 | $3,000 |
| Field engineering | 4 days × $650 | $2,600 |
| Travel | Allowance | $2,500 |
| Compute/storage | Allowance | $500 |
| Contingency/overhead | Allowance | $3,700 |
| **Estimated delivery cost** | **42 person-days + allowances** | **$35,000** |

At a proposed price of $44,000, the arithmetic difference is $9,000 (about 20.5% of price) before corporate overhead, tax and any unplanned work. These are planning assumptions, not Banao-approved rates.

### Running cost and post-pilot pricing

| Item | Arithmetic | Amount |
|---|---:|---:|
| Our monthly cost to run one plant | hosting $150 + 3 support/recalibration days × $600 | $1,950 |
| Proposed support retainer (charged to client) | per plant, per month | $2,500 |
| Our margin on support | $2,500 − $1,950 | $550 (22%) |
| Rollout to an additional plant | fixed fee, includes site calibration of up to 5 SKUs | $25,000 |
| Each extra SKU family calibration | 24 tiles + 2 days × $600 | $3,000 |

The client's running cost is therefore about **$2,500/month per plant** plus its own QC time and calibration tiles. There is no hardware cost. All figures are planning assumptions.

### Value model — illustrative, to be replaced with client finance data

- Value at risk: 20 changeovers/month × 5,000 m² affected × $2/m² = **$200,000/month**. (The reported 5,000-10,000 m² is unclear, so I use the low end.)
- The simulation suggests about one round fewer per changeover (3.8 → 2.5 mean in the earlier run; median 3 → 2 here). I assume the pilot avoids **20%** of off-shade area: 0.20 × $200,000 = **$40,000/month**.
- Net of the $2,500 support retainer: $37,500/month. Pilot payback: $44,000 ÷ $37,500 ≈ **1.2 months** of run-rate savings after go-live.
- Bear case (everything 5× smaller): $8,000 − $2,500 = $5,500/month → payback ≈ 8 months.
- Not a forecast: frequency, area, $/m² and avoidable share are unverified. The pilot measures actual affected area and finance-approved loss per m² before any ROI claim, and the area gate above ties value to a measured number. Labour savings from fewer variants are reported separately to avoid double counting.

## 9. Risks and mitigations

| Risk | Mitigation / decision |
|---|---|
| No paired input-to-fired-output history | Audit first; design a small safe calibration experiment. Stop if the data cannot identify channel effects. |
| Kiln, glaze or raw-material drift dominates | Capture available process context, use a stable pilot line, include control samples; abstain if mapping is unstable. |
| Measurement noise / inconsistent geometry | Repeatability study, fixed locations and SOP, instrument metadata and repeat readings. |
| Channel interactions or non-linear response | Local model, conservative bounds, controlled perturbations, measured update after each trial. |
| Old or drifting master files | Re-measure and approve a physical master; version and hash all digital files; never silently replace master. |
| QC distrust or unsafe automation | Co-design with QC, explain each recommendation, require named approval, no direct machine writes. |
| Printer/RIP channel constraints | Verify with OEM and use approved manual file workflow; do not infer channel mapping. |
| Cross-plant variation | Keep calibration profiles separate; validate each site before transfer. |

## 10. Decision requested

Approve a six-week, one-plant feasibility pilot **only after** QC, design, production and IT/OT confirm the data, measurement SOP, safe channel mapping and workstation constraints. The week-2 feasibility report is the first decision point. Proceed to the MVP and blind validation only if data quality and repeatability are adequate. Scale only if the agreed blind-test gates are met and QC retains full release authority.

---

**Appendix A — Synthetic simulation (`prototype/`)**

400 simulated changeovers per scenario: a made-up non-linear 6-channel → fired-Lab plant, a hidden shift vs the master, lab noise, a modelled by-eye baseline (noisy perception, 7 variants/round) and ShadePilot (24-tile calibration, regularised bounded recommendation, refit after each round). Pass = ΔE ≤ 1.0 (CIE76 here).

| Scenario | By-eye: median rounds / pass ≤2 / pass ≤4 | ShadePilot: median rounds / pass ≤2 / pass ≤4 | Live tiles (eye → ShadePilot) |
|---|---|---|---|
| Base (24 calibration tiles) | 3 / 43% / 76% | 2 / 69% / 92% | 23.6 → 5.7 |
| Lab noise ×3 | 4 / 29% / 58% | 2 / 52% / 86% | 30.3 → 6.6 |
| Only 12 calibration tiles | 3 / 40% / 74% | 2 / 62% / 92% | 24.7 → 6.0 |
| Large hidden shift (ΔE≈10) | 4 / 21% / 54% | 4 / 23% / 64% | 32.3 → 9.1 |
| Very noisy lab + 12 tiles | 5 / 21% / 48% | 3 / 48% / 82% | 33.8 → 7.2 |

Reading it honestly: the gain is about one round and about 4× fewer live tiles; it shrinks when measurement noise is high and **disappears when the required correction is far outside the calibrated range**, which is why the tool abstains and escalates to QC in that case. The pilot gates above (median ≤2, ≥60% within 2, ≥90% within 4) were set from this, not guessed. One-time calibration costs about 24 tiles per SKU, roughly one manual round, so it pays back on the first repeat changeover of that SKU. This is not evidence about Client A's plant. It tells us what to measure first.
