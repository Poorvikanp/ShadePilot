"""
ShadePilot synthetic calibration demo.

This is a toy demonstration only. It creates a synthetic 6-channel -> fired Lab
plant, performs a separate calibration experiment to estimate the local response
matrix, then recommends a bounded correction. The recommender is NOT given the
plant's hidden true response matrix.

Requires: numpy
Run: python shadepilot_demo.py
"""
from __future__ import annotations
import json
import numpy as np

SEED = 17
N_CAL = 120
N_TEST = 80
PASS_DE = 1.0
STEP_CAP = 3.0  # illustrative channel percentage points per recommendation
CHANNELS = ["C1", "C2", "C3", "C4", "C5", "C6"]

def delta_e76(x):
    return float(np.linalg.norm(np.asarray(x, dtype=float)))

def make_hidden_plant(rng):
    # Hidden synthetic process response: rows are Lab outputs, columns are channels.
    A = np.array([
        [0.55, 0.18, -0.24, 0.12, -0.32, 0.20],
        [0.12, -0.38, 0.48, 0.25, 0.08, -0.20],
        [-0.22, 0.42, 0.10, -0.46, 0.28, 0.14],
    ])
    A = A * (1.0 + 0.18 * rng.normal(size=A.shape))
    curvature = 0.0015 * rng.normal(size=(3, 6))
    def plant(c):
        c = np.clip(np.asarray(c, dtype=float), -12, 12)
        return A @ c + curvature @ (c ** 2)
    return plant

def make_calibration_data(plant, rng, n=N_CAL, noise=0.08):
    # Randomised safe perturbations around the nominal file; each input change
    # is paired with a synthetic fired-Lab measurement.
    X = rng.uniform(-5.0, 5.0, size=(n, 6))
    Y = np.vstack([plant(x) for x in X]) + rng.normal(0, noise, size=(n, 3))
    return X, Y

def fit_ridge_response(X, Y, alpha=1.0):
    # Centre the data and fit multi-output ridge. Intercept is not needed for
    # the local delta response, so fit the incremental mapping.
    x_mean = X.mean(axis=0)
    y_mean = Y.mean(axis=0)
    Xc, Yc = X - x_mean, Y - y_mean
    coef = np.linalg.solve(Xc.T @ Xc + alpha * np.eye(X.shape[1]), Xc.T @ Yc)
    return coef.T  # 3 Lab dimensions x 6 channels

def recommend(J, error, step_cap=STEP_CAP, ridge=0.35):
    # Minimise ||J dc + error||^2 + ridge ||dc||^2, then apply hard step bounds.
    dc = -np.linalg.solve(J.T @ J + ridge * np.eye(J.shape[1]), J.T @ error)
    return np.clip(dc, -step_cap, step_cap)

def run_demo():
    rng = np.random.default_rng(SEED)
    plant = make_hidden_plant(rng)
    X, Y = make_calibration_data(plant, rng)
    J_hat = fit_ridge_response(X, Y)

    # Held-out synthetic jobs. Disturbance is a Lab offset not seen by the
    # calibration model; the recommendation is based only on measured error
    # and the estimated J_hat.
    records = []
    for i in range(N_TEST):
        disturbance = rng.normal(0, 1.8, size=3)
        measured_error = disturbance + rng.normal(0, 0.08, size=3)
        before = delta_e76(measured_error)
        dc = recommend(J_hat, measured_error)
        after_error = disturbance + (plant(dc) - plant(np.zeros(6)))
        after_error += rng.normal(0, 0.08, size=3)
        after = delta_e76(after_error)
        # Simple abstention guard: do not recommend if outside the calibration
        # envelope or predicted residual does not improve sufficiently.
        predicted_residual = delta_e76(measured_error + J_hat @ dc)
        in_range = bool(np.max(np.abs(dc)) <= STEP_CAP and before <= 6.0)
        recommend_flag = bool(in_range and predicted_residual < before * 0.90)
        records.append({
            "before_deltaE76": before,
            "after_deltaE76_synthetic": after,
            "predicted_deltaE76": predicted_residual,
            "recommended": recommend_flag,
            "channel_delta_pct_points": {CHANNELS[j]: round(float(dc[j]), 3) for j in range(6)}
        })

    recommended = [r for r in records if r["recommended"]]
    summary = {
        "prototype_type": "synthetic demonstration; not client data",
        "seed": SEED,
        "calibration_samples": N_CAL,
        "held_out_synthetic_jobs": N_TEST,
        "metric": "CIE76 Euclidean Lab distance for simplicity; production metric and tolerance must be agreed with QC",
        "mean_before_deltaE76": round(float(np.mean([r["before_deltaE76"] for r in records])), 3),
        "mean_after_deltaE76_all_jobs": round(float(np.mean([r["after_deltaE76_synthetic"] for r in records])), 3),
        "recommendation_coverage": round(len(recommended) / N_TEST, 3),
        "mean_after_deltaE76_recommended_jobs": round(float(np.mean([r["after_deltaE76_synthetic"] for r in recommended])), 3) if recommended else None,
        "warning": "Synthetic model only. No real printer, glaze, kiln, tile, instrument or production data. Never apply outputs to production."
    }
    return summary, records

if __name__ == "__main__":
    summary, records = run_demo()
    print(json.dumps(summary, indent=2))
    with open("demo_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    with open("demo_jobs.json", "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)
