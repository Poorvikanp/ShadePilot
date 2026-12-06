# ShadePilot synthetic simulation
Run: `pip install numpy matplotlib && python shadepilot_sim.py && python plot.py` -> `results.json`, `results.png`.

**What it tests:** after a small designed calibration (default 24 tiles per SKU), does a regularised Lab-to-channel recommender need fewer rounds and fewer live test tiles than a by-eye variant loop, and where does it stop helping?

**What it is not:** evidence of factory performance. The plant is made up; the by-eye baseline is a model of the process described on the discovery call; dE is CIE76 (pilot uses CIEDE2000). Real client history replaces both in the pilot. Never use outputs on real equipment.
