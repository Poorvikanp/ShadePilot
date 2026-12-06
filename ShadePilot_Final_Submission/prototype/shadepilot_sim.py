"""
ShadePilot synthetic simulation (ALL DATA SYNTHETIC; not client data).

Question it answers: if QC measures a small designed calibration set on a SKU, does a
regularised Lab->channel recommender need fewer print-fire-measure rounds and far fewer
test tiles than a by-eye variant loop, and where does it stop working?

Plant: made-up non-linear 6-channel -> fired Lab map, per-SKU random response, hidden
shift vs master (kiln/raw material/old file), lab measurement noise.
By-eye baseline: a MODEL of today's loop (noisy perception, rough mental response,
7 variants per round). Replace with the client's real history in the pilot.
dE = CIE76 (Euclid in Lab) for brevity; pilot uses CIEDE2000. Pass = dE <= 1.0.
"""
import json, numpy as np
PASS, MAXR, CAP = 1.0, 8, 8.0

def make_plant(rng):
    A = np.array([[0.9,0.3,-0.4,0.2,-0.6,0.5],[0.2,-0.5,0.7,0.4,0.1,-0.3],[-0.3,0.6,0.1,-0.7,0.4,0.2]])
    A = A * (1 + 0.25 * rng.standard_normal(A.shape))
    B = 0.004 * rng.standard_normal((3, 6))
    cl = lambda c: np.clip(c, -30, 30)
    return lambda c: A @ cl(c) + B @ cl(c) ** 2

def meas(f, c, d, rng, noise): return f(c) + d + noise * rng.standard_normal(3)
dE = lambda x: float(np.linalg.norm(x))

def ridge(X, Y, a=0.5):
    X, Y = np.array(X), np.array(Y)
    return np.linalg.solve(X.T @ X + a * np.eye(6), X.T @ Y).T      # 3 x 6

def manual(f, d, rng, noise, perception=1.2, guess_err=0.5):
    Jt = np.array([(f(np.eye(6)[i]*1e-2) - f(np.zeros(6))) / 1e-2 for i in range(6)]).T
    Jm = Jt * (1 + guess_err * rng.standard_normal(Jt.shape))
    c, tiles = np.zeros(6), 0
    for r in range(MAXR + 1):
        e = meas(f, c, d, rng, noise)
        if dE(e) <= PASS: return r, tiles
        if r == MAXR: break
        base = -np.linalg.pinv(Jm) @ (e + perception * rng.standard_normal(3))
        best, bE = c, 1e9
        for s in np.linspace(0.4, 1.2, 7):
            cand = c + s * base * (1 + 0.15 * rng.standard_normal(6)); tiles += 1
            ee = dE(meas(f, cand, d, rng, noise))
            if ee < bE: best, bE = cand, ee
        c = best
    return MAXR, tiles

def tool(f, d, rng, noise, n_cal):
    # one-time per-SKU calibration: n_cal designed perturbations (2-3 channels at once, +-4%), measured on a no-shift basis
    X, Y = [], []
    for _ in range(n_cal):
        x = np.zeros(6); idx = rng.choice(6, rng.integers(2, 4), replace=False)
        x[idx] = rng.choice([-4.0, 4.0], len(idx))
        X.append(x); Y.append(meas(f, x, d, rng, noise) - meas(f, np.zeros(6), d, rng, noise))
    J = ridge(X, Y)
    c, tiles = np.zeros(6), 0                                       # live tiles only (calibration reported separately)
    cur = meas(f, c, d, rng, noise); tiles += 1
    for r in range(MAXR + 1):
        if dE(cur) <= PASS: return r, tiles
        if r == MAXR: break
        dc = np.clip(-np.linalg.solve(J.T @ J + 0.5*np.eye(6), J.T @ cur), -CAP, CAP)
        picks = []
        for s in (1.0, 0.6):
            cand = c + s * dc; y = meas(f, cand, d, rng, noise); tiles += 1
            X.append(cand - c); Y.append(y - cur); picks.append((dE(y), cand, y))
        J = ridge(X, Y)                                              # refit on all pairs seen so far
        _, c, cur = min(picks, key=lambda p: p[0])
    return MAXR, tiles

def run(n=400, noise=0.15, shift=4.0, n_cal=24, seed=1):
    rng = np.random.default_rng(seed); o = {k: [] for k in ("mr","mt","tr","tt")}
    for _ in range(n):
        f = make_plant(rng); u = rng.standard_normal(3); u /= np.linalg.norm(u)
        d = u * shift * (0.5 + rng.random())
        r, t = manual(f, d, rng, noise); o["mr"].append(r); o["mt"].append(t)
        r, t = tool(f, d, rng, noise, n_cal); o["tr"].append(r); o["tt"].append(t)
    S = lambda k: dict(median_rounds=float(np.median(o[k])), mean_rounds=round(float(np.mean(o[k])),2),
                       pass_within_2=round(float(np.mean(np.array(o[k]) <= 2)),3),
                       pass_within_4=round(float(np.mean(np.array(o[k]) <= 4)),3),
                       escalated_after_8=round(float(np.mean(np.array(o[k]) >= MAXR)),3))
    return {"by_eye": S("mr"), "shadepilot": S("tr"),
            "live_tiles_by_eye": round(float(np.mean(o["mt"])),1),
            "live_tiles_shadepilot": round(float(np.mean(o["tt"])),1),
            "one_time_calibration_tiles_per_sku": n_cal}

if __name__ == "__main__":
    res = {"base (24 cal tiles)": run(),
           "lab noise x3": run(noise=0.45),
           "only 12 cal tiles": run(n_cal=12),
           "48 cal tiles": run(n_cal=48),
           "large hidden shift (dE~10)": run(shift=10.0),
           "very noisy lab + 12 cal tiles": run(noise=0.45, n_cal=12)}
    print(json.dumps(res, indent=1)); json.dump(res, open("results.json","w"), indent=1)
