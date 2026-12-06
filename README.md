# ShadePilot — Synthetic Shade-Correction Simulation

ShadePilot is a small, synthetic proof-of-concept demonstrating how a recommendation workflow could support ceramic-tile shade correction.

It is intended for review and discussion only. It is NOT a production system, and its simulated results are not evidence of performance in a real factory.

## Problem Context

In a typical shade-matching workflow, an operator adjusts printer colour-channel percentages, prints and fires test tiles, measures the fired result, and repeats until the result meets the required tolerance.

This prototype simulates a simplified version of that process.

## How It Works

1. Start with a target/master shade and current fired-tile measurement.
2. Estimate a bounded adjustment to six simulated printer input channels.
3. Simulate the next print-and-fire measurement.
4. Repeat until the simulated result meets the configured tolerance or iteration limit is reached.

## Project Structure

- `shadepilot_sim.py` — Runs the synthetic correction-loop simulation.
- `plot.py` — Creates visualisations from simulation results.
- `results.json` — Example output from a synthetic run.
- `results.png` — Visualisation of example results.
- `requirements.txt` — Python dependencies.

## Installation and Setup

Python 3.10 or newer is recommended.

Create a virtual environment:

```bash
python -m venv .venv
