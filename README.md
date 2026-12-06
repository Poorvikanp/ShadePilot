ShadePilot --- Synthetic Shade-Correction Simulation
ShadePilot is a small, synthetic proof-of-concept that demonstrates how a bounded recommendation workflow could support ceramic-tile shade correction.
It is intended for review and discussion only. It is not a production system, and its simulated results are not evidence of performance in a real factory.
Problem context
In a typical shade-matching workflow, an operator may adjust printer colour-channel percentages, print and fire test tiles, measure the fired result, and repeat until the result is within an agreed tolerance.
This prototype simulates a simplified version of that iterative process:
Start with a target/master shade and a current fired-tile measurement.
Estimate a bounded adjustment to six simulated printer input channels.
Simulate the next print-and-fire measurement.
Repeat until the simulated result meets the configured tolerance or the iteration limit is reached.
What is included
shadepilot_sim.py --- runs the synthetic correction-loop simulation.
plot.py --- creates a visualisation from the simulation results.
results.json --- example output from a synthetic run.
results.png --- visualisation of the example output.
requirements.txt --- Python dependencies.
Run locally
Python 3.10 or newer is recommended.
python -m venv .venv
Activate the environment:
Windows PowerShell
.venv\Scripts\Activate.ps1
macOS / Linux
source .venv/bin/activate
Install dependencies:
pip install -r requirements.txt
Run the simulation:
python shadepilot_sim.py
Generate the plot:
python plot.py
The scripts generate or use local simulation outputs. See the source code for the exact configuration and output paths.
Example results
The checked-in results are from a synthetic simulation, not from a customer's plant or production line.
In the example base scenario, the simulation reported:
Measure                          Modelled manual baseline   ShadePilot simulation
Median correction rounds                                3                       2 Runs passing within 2 rounds                        42.5%                   69.3% Average live test tiles                              23.6                     5.7
These values are illustrative outputs from the included simulation. They must not be interpreted as measured customer performance, guaranteed savings, or validated production results. The modelled manual baseline is also simulated, not a measured factory baseline.
Scope and limitations
This prototype deliberately has a narrow scope.
All plant, printer, tile, measurement, noise, and outcome data are synthetic.
The six printer channels and their relationship to fired colour are simplified and simulated.
Colour difference uses the CIE76 approach in this prototype.
Gloss is not modelled or corrected by the simulation.
Real printer/RIP behaviour, kiln dynamics, raw-material variation, instrument repeatability, and production constraints are not validated here.
The prototype does not connect to printers, PLCs, kilns, factory systems, or production databases.
It must not be used to make live production adjustments.
A real pilot would require customer-approved historical paired data, instrument and process checks, controlled calibration, and blind validation before any operational use. Recommendations should remain subject to qualified operator approval.
