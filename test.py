import numpy as np

# =============================================================================
# CHSH test with a local hidden variable (LHV) model
# =============================================================================
# DESIGN
#   Hidden variable : each pair carries a shared polarisation angle lam, drawn
#                     once per trial. Everything below is local: each side
#                     sees only lam and its own analyser angle.
#   PBS             : a polarising beam splitter (PBS) really splits the beam.
#                     By Malus's law a fraction cos²(lam - theta) of the
#                     intensity goes to the "+" port and sin²(lam - theta)
#                     to the "-" port.
#   Detectors       : one per port, probabilistic. Each clicks with a
#                     probability set by the local intensity it receives
#                     (above THRESH), independently of every other detector.
#   Post-selection  : like coincidence counting in the lab, only trials where
#                     each side registers exactly one click are used.
#   Outcome         : +1 if the "+" detector clicked, -1 if the "-" one did.
# =============================================================================

# --- Simulation parameters ---------------------------------------------------
N      = 1_000_000   # trials per setting pair
THRESH = 0.0         # intensity below this never clicks
NOISE  = 0.0         # dark-count probability per detector per trial
SEED   = 42

rng = np.random.default_rng(SEED)

# --- CHSH analyser angles (radians) ------------------------------------------
A  = np.radians(0.0)     # Alice setting a
A2 = np.radians(45.0)    # Alice setting a'
B  = np.radians(22.5)    # Bob   setting b
B2 = np.radians(67.5)    # Bob   setting b'

# --- Counters, as logged in a real acquisition -------------------------------
singles_A = singles_B = 0   # raw clicks per side (both ports summed)
coinc_kept = 0              # post-selected coincidences used in E


def correlator(ta, tb):
    """Correlation E(ta, tb) from N simulated trials."""
    global singles_A, singles_B, coinc_kept

    # Source: one shared hidden polarisation per trial
    lam = rng.uniform(0, 2 * np.pi, N)

    # PBS: intensity at each of the four ports (A+, A-, B+, B-), Malus's law
    I = [np.cos(lam - ta)**2, np.sin(lam - ta)**2,
         np.cos(lam - tb)**2, np.sin(lam - tb)**2]

    # Detector: click probability from local intensity, plus dark counts
    def p(intensity):
        return NOISE + (1 - NOISE) * np.maximum(0, intensity - THRESH) / (1 - THRESH + 1e-12)

    fires = [rng.random(N) < p(i) for i in I]      # independent click per detector

    # Post-selection: exactly one of the two detectors clicks on each side
    keep = (fires[0] ^ fires[1]) & (fires[2] ^ fires[3])

    # Bookkeeping: raw singles per side and post-selected coincidences
    # (int() gives Python integers, which can't overflow on any platform)
    singles_A  += int(fires[0].sum()) + int(fires[1].sum())
    singles_B  += int(fires[2].sum()) + int(fires[3].sum())
    coinc_kept += int(keep.sum())

    # Correlation on the post-selected sample: product of the two ±1 outcomes
    return np.mean(np.where(fires[0][keep], 1, -1) * np.where(fires[2][keep], 1, -1))


# --- CHSH: S = |E(a,b) - E(a,b') + E(a',b) + E(a',b')|  (LHV bound 2, QM 2.83)
S = abs(correlator(A, B) - correlator(A, B2) + correlator(A2, B) + correlator(A2, B2))

# --- Efficiency from the recorded counts -------------------------------------
# Coincidences used in E over the geometric mean of the raw singles on each side
eta = coinc_kept / np.sqrt(singles_A * singles_B)

print(f"S = {S:.4f}")
print(f"efficiency = {eta:.4f}")
