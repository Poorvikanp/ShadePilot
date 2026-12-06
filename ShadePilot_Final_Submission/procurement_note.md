**To:** Special Projects Lead and Head of IT & OT Procurement  
**From:** Poorvika N P, Forward Deployed Engineer  
**Subject:** Proposal — a controlled pilot to reduce tile shade-correction iterations

### The issue we understood

At a batch changeover, the team compares a fired test tile with the approved master. When the shade is outside acceptance, operators adjust the printer file, create several variants, fire them and measure again. The discovery material reports 6–7 hours per correction round and 6–7 variants; these figures, and the stated 5,000–10,000 m² potentially affected, need confirmation with QC and production.

The gap is not simply seeing that two tiles differ. It is deciding which printer channels to adjust, and by how much, while recognising that glaze, raw materials and kiln conditions can also affect fired colour.

### What we propose

A small lab-side tool called **ShadePilot**. Your team continues using its existing measurement process. ShadePilot combines the master and fired-sample Lab readings with printer-channel settings and available process information. It then proposes a bounded channel adjustment only when the data support a reliable recommendation.

Your QC/design team remains in control: it reviews the reason and proposed file change, approves or rejects it, and validates the next fired tile. The pilot does **not** write to the printer, PLC or kiln. It does not require cameras, continuous line monitoring or a full factory digital twin.

The calculation can run in minutes after complete measurements are available. Printing, firing and cooling still take physical time; the pilot aims to reduce unnecessary variants and correction cycles, not eliminate validation.

### Pilot scope and timing

We propose a six-week pilot for one plant, one line/printer profile and one stable SKU or SKU family:

- **Week 2:** data-quality and measurement-feasibility report — the first decision point.
- **Week 4:** lab-side MVP with controlled file import/export and audit history.
- **Week 5:** blind validation against the current manual process.
- **Week 6:** results, handover and go/no-go recommendation.

The schedule begins after required data, access and test slots are available. Additional plants, SKUs, OEM integration and production rollout are outside this pilot.

### What we need from you

1. A QC, design, production and IT/OT contact for the pilot.
2. An approved master tile, representative fired samples, available historical correction records and spectrophotometer exports.
3. Printer/RIP details, the six channel definitions and a safe sample input file.
4. Agreement on the colour/gloss measurement method and SKU-specific acceptance limits.
5. A workstation/file-exchange approach approved by IT/OT, plus scheduled QC measurement and test-firing time.

If paired data or measurement repeatability are inadequate, we will report the limitation rather than force an unreliable recommendation.

### Commercial proposal

**Fixed-fee six-week pilot: US$44,000**, proposed milestone payments:
- 30% at kickoff: US$13,200
- 40% after the week-4 MVP demonstration: US$17,600
- 30% after the validation report and handover: US$13,200

After the pilot: about **US$2,500/month per plant** for support and recalibration, and US$25,000 to add a further plant. No hardware cost. Taxes, optional hardware, major OEM fees, additional plants/SKUs and post-pilot support are excluded and require separate approval.

### How value will be assessed

We will establish the actual baseline with your QC and production teams: correction rounds, variants/re-fires, elapsed time, final acceptance and affected area where measurable. Pilot targets: at least 50% fewer live test tiles and 20% less off-shade area per changeover, without degrading final QC acceptance. On our illustrative numbers (20 changeovers a month, 5,000 m², US$2 per m²) a 20% reduction is worth about US$40,000 a month, so the pilot would pay back in roughly 1-2 months after go-live, and in about 8 months even if the real figures are five times smaller. These are targets to test, not guarantees.

Any financial return estimate must use your verified changeover frequency, affected area and finance-approved avoidable loss per square metre. We will not present the unclear affected-area estimate as confirmed savings.

**Decision requested:** nominate the pilot owners and approve a week-1 discovery/data-access session. The week-2 feasibility report will determine whether the data justify proceeding.
