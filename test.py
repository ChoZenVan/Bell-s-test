import numpy as np

# --- Simulation Parameters ---
N      = 1_000_000
THRESH = 0.31
NOISE  = 0.0
SEED   = 42

rng = np.random.default_rng(SEED)

# --- CHSH angles (radians) ---
A  = np.radians(0.0)
A2 = np.radians(45.0)
B  = np.radians(22.5)
B2 = np.radians(67.5)

# --- Counters, exactly as logged in a real acquisition ---
singles_A = singles_B = 0
coinc     = 0
coinc_acc = 0
coinc_kept = 0
trials    = 0


def correlator(ta, tb):
    global singles_A, singles_B, coinc, coinc_acc, coinc_kept, trials

    lam = rng.uniform(0, 2 * np.pi, N)

    I = [np.cos(lam - ta)**2, np.sin(lam - ta)**2,
         np.cos(lam - tb)**2, np.sin(lam - tb)**2]

    def p(intensity):
        return NOISE + (1 - NOISE) * np.maximum(0, intensity - THRESH) / (1 - THRESH + 1e-12)

    fires = [rng.random(N) < p(i) for i in I]

    keep = (fires[0] ^ fires[1]) & (fires[2] ^ fires[3])

    nA = fires[0].astype(np.int64) + fires[1]
    nB = fires[2].astype(np.int64) + fires[3]

    singles_A  += nA.sum()
    singles_B  += nB.sum()
    coinc      += (nA * nB).sum()             # all detector-pair coincidences
    coinc_acc  += (nA[:-1] * nB[1:]).sum()    # accidentals (Bob delayed one pulse)
    coinc_kept += keep.sum()
    trials     += N

    return np.mean(np.where(fires[0][keep], 1, -1) * np.where(fires[2][keep], 1, -1))


# --- CHSH ---
S = abs(correlator(A, B) - correlator(A, B2) + correlator(A2, B) + correlator(A2, B2))

# --- Efficiencies from recorded events ---
dark = 2 * NOISE * trials

# Klyshko efficiency (standard in loophole-free Bell tests):
#   numerator   = true coincidences (measured − accidentals)
#   denominator = geometric mean of dark-subtracted singles on each side
eta = (coinc - coinc_acc) / np.sqrt((singles_A - dark) * (singles_B - dark))

# Efficiency estimate for the post-selected sample entering E:
#   coinc_kept / sqrt(singles_A * singles_B), using logged raw singles
eta_used = coinc_kept / np.sqrt(singles_A * singles_B)

print(f"S = {S:.4f}")
print(f"efficiency (Klyshko, accidentals and dark subtracted) = {eta:.4f}")
print(f"efficiency (coincidences used in E)                   = {eta_used:.4f}")
