import numpy as np

# --- Simulation Parameters ---
N      = 1_000_000  # Number of simulated particle pairs
THRESH = 0.0        # Detection threshold (exploiting the detection loophole)
NOISE  = 0.0        # Baseline probability of a dark count/noise firing
SEED   = 42

rng = np.random.default_rng(SEED)

# --- CHSH Measurement Angles (in radians) ---
# Standard Bell test angles: 0, 45, 22.5, 67.5 degrees
A  = np.radians(0.0)
A2 = np.radians(45.0)
B  = np.radians(22.5)
B2 = np.radians(67.5)

# Counters for detection efficiency
kept_total    = 0
visible_total = 0

def correlator(ta, tb):
    """Calculates the correlation E(a,b) for a Local Hidden Variable model."""
    global kept_total, visible_total
    
    # 1. Generate local hidden variables (uniform random polarization angles)
    lam = rng.uniform(0, 2 * np.pi, N)
    
    # 2. Calculate deterministic intensities at 4 detectors (Alice+, Alice-, Bob+, Bob-) via Malus's Law
    I = [np.cos(lam - ta)**2, np.sin(lam - ta)**2,
         np.cos(lam - tb)**2, np.sin(lam - tb)**2]
         
    # 3. Probability model: Intensity must exceed THRESH to scale detection probability
    def p(intensity):
        return NOISE + (1 - NOISE) * np.maximum(0, intensity - THRESH) / (1 - THRESH + 1e-12)
        
    # 4. Simulate whether each detector fires (boolean arrays)
    fires = [rng.random(N) < p(i) for i in I]
    
    # 5. Coincidence filter: keep only events where exactly one detector fires per side (XOR)
    keep = (fires[0] ^ fires[1]) & (fires[2] ^ fires[3])
    
    # Track events where at least one detector fired anywhere
    visible = fires[0] | fires[1] | fires[2] | fires[3] 
    
    kept_total    += keep.sum()
    visible_total += visible.sum()
    
    # 6. Assign +1/-1 based on which detector fired, then multiply Alice * Bob and take the mean
    return np.mean(np.where(fires[0][keep], 1, -1) * np.where(fires[2][keep], 1, -1))

# --- Calculate CHSH Value (S) ---
# This LHV model mimics quantum entanglement (S > 2) by exploiting the detection efficiency loophole.
S = abs(correlator(A,B) - correlator(A,B2) + correlator(A2,B) + correlator(A2,B2))

print(f"S = {S:.4f}")
print(f"efficiency = {kept_total / visible_total:.4f}")
