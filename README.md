# Mathematical Derivation: Classical CHSH Violation via "the Detection Loophole"

This document outlines the mathematical derivation of the expected correlation for a classical local-hidden-variable model that exploits the detection loophole. This model yields a CHSH statistic of $`S \approx 2.514`$, violating the classical limit of $`S \le 2`$.

## 1. The Firing Probabilities

Let $`\lambda`$ be a uniformly distributed hidden variable in $`[0, 2\pi)`$. For detector angles $`a`$ (Alice) and $`b`$ (Bob), the probabilities of the detectors firing are directly proportional to the simulated light intensities (assuming zero threshold and zero noise):

- Alice's detectors: $`P(A_0) = \cos^2(\lambda - a)`$ and $`P(A_1) = \sin^2(\lambda - a)`$
- Bob's detectors: $`P(B_0) = \cos^2(\lambda - b)`$ and $`P(B_1) = \sin^2(\lambda - b)`$

## 2. The Post-Selection Logic

The simulation discards trials unless **exactly one** of Alice's detectors fires and **exactly one** of Bob's detectors fires.

For Alice, the probability of a valid event $`V_A`$ given $`\lambda`$ is:

$$
P(V_A \mid \lambda) = P(A_0)\,(1 - P(A_1)) + (1 - P(A_0))\,P(A_1)
$$

Since $`\cos^2 x + \sin^2 x = 1`$, this simplifies to:

$$
P(V_A \mid \lambda) = \cos^4(\lambda - a) + \sin^4(\lambda - a) = 1 - \frac{1}{2}\sin^2\bigl(2(\lambda - a)\bigr)
$$

Because Alice's and Bob's detectors fire independently given $`\lambda`$, the total probability of keeping the event is:

$$
P(\text{keep} \mid \lambda) = P(V_A \mid \lambda)\,P(V_B \mid \lambda)
$$

## 3. Deriving the Expected Correlation

When an event is kept, a detector firing yields a value of $`+1`$ (for $`A_0, B_0`$) or $`-1`$ (for $`A_1, B_1`$). The expected product of their outputs for a specific $`\lambda`$ is the difference in joint probabilities divided by the keep probability:

$$
E(a,b \mid \lambda) = \frac{\bigl(\cos^4(\lambda - a) - \sin^4(\lambda - a)\bigr)\bigl(\cos^4(\lambda - b) - \sin^4(\lambda - b)\bigr)}{P(\text{keep} \mid \lambda)}
$$

Using the identity $`\cos^4 x - \sin^4 x = \cos(2x)`$, the numerator simplifies to $`\cos\bigl(2(\lambda - a)\bigr)\cos\bigl(2(\lambda - b)\bigr)`$.

To find the global correlation $`E(\Delta)`$ where $`\Delta = \lvert a - b \rvert`$, we average the numerator and the keep probability separately over the uniform distribution of $`\lambda`$ and take their ratio (this is the correct post-selected expectation):

$$
E(\Delta) = \frac{\displaystyle\int_0^{2\pi} \cos\bigl(2(\lambda - a)\bigr)\cos\bigl(2(\lambda - b)\bigr)\, d\lambda}{\displaystyle\int_0^{2\pi} \Bigl(1 - \tfrac{1}{2}\sin^2\bigl(2(\lambda - a)\bigr)\Bigr)\Bigl(1 - \tfrac{1}{2}\sin^2\bigl(2(\lambda - b)\bigr)\Bigr)\, d\lambda}
$$

Evaluating these integrals yields the exact closed-form expression for the correlation:

$$
E(\Delta) = \frac{16\cos(2\Delta)}{17 + 2\cos^2(2\Delta)}
$$

## 4. Calculating the Final CHSH Value

The CHSH inequality evaluates the sum:

$$
S = \bigl\lvert E(A,B) - E(A,B_2) + E(A_2,B) + E(A_2,B_2) \bigr\rvert
$$

Standard optimal angles yield phase differences of either $`\Delta = \pi/8`$ (22.5°) or $`\Delta = 3\pi/8`$ (67.5°).

For these angles, $`\cos^2(2\Delta) = 1/2`$.

For $`\Delta = \pi/8`$, we have $`\cos(2\Delta) = 1/\sqrt{2}`$, so:

$$
E(\pi/8) = \frac{4\sqrt{2}}{9}
$$

For $`\Delta = 3\pi/8`$, we have $`\cos(2\Delta) = -1/\sqrt{2}`$, so:

$$
E(3\pi/8) = -\frac{4\sqrt{2}}{9}
$$

Substituting these into the CHSH statistic:

$$
S = \left\lvert \frac{4\sqrt{2}}{9} - \left(-\frac{4\sqrt{2}}{9}\right) + \frac{4\sqrt{2}}{9} + \frac{4\sqrt{2}}{9} \right\rvert = \frac{16\sqrt{2}}{9}
$$

$$
S \approx 2.5142
$$
