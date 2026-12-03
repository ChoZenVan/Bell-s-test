[# Mathematical Derivation: Classical CHSH Violation via "the Detection Loophole"

This document outlines the mathematical derivation of the expected correlation for a classical local-hidden-variable model that exploits the detection loophole. This model yields a CHSH statistic of $S \approx 2.514$, violating the classical limit of $S \le 2$.

## 1. The Firing Probabilities
Let $\lambda$ be a uniformly distributed hidden variable in $[0, 2\pi)$. For detector angles $a$ (Alice) and $b$ (Bob), the probabilities of the detectors firing are directly proportional to the simulated light intensities (assuming zero threshold and zero noise):

* Alice's detectors: $P(A_0) = \cos^2(\lambda - a)$ and $P(A_1) = \sin^2(\lambda - a)$
* Bob's detectors: $P(B_0) = \cos^2(\lambda - b)$ and $P(B_1) = \sin^2(\lambda - b)$

## 2. The Post-Selection Logic
The simulation discards trials unless **exactly one** of Alice's detectors fires and **exactly one** of Bob's detectors fires.

For Alice, the probability of a valid event $V_A$ given $\lambda$ is:
$$
P(V_A|\lambda) = P(A_0)(1 - P(A_1)) + (1 - P(A_0))P(A_1) 
$$

Since $\cos^2 x + \sin^2 x = 1$, this simplifies to:
$$
P(V_A|\lambda) = \cos^4(\lambda - a) + \sin^4(\lambda - a) = 1 - \frac{1}{2}\sin^2(2(\lambda - a)) 
$$

Because Alice and Bob's detectors fire independently given $\lambda$, the total probability of keeping the event is:
$$
P(\text{keep}|\lambda) = P(V_A|\lambda)P(V_B|\lambda) 
$$

## 3. Deriving the Expected Correlation
When an event is kept, a detector firing yields a value of $+1$ (for $A_0, B_0$) or $-1$ (for $A_1, B_1$). The expected product of their outputs for a specific $\lambda$ is the difference in joint probabilities divided by the keep probability:

$$
E(a,b|\lambda) = \frac{(\cos^4(\lambda - a) - \sin^4(\lambda - a))(\cos^4(\lambda - b) - \sin^4(\lambda - b))}{P(\text{keep}|\lambda)} 
$$

Using the identity $\cos^4 x - \sin^4 x = \cos(2x)$, the numerator simplifies to $\cos(2(\lambda - a))\cos(2(\lambda - b))$.

To find the global correlation $E(\Delta)$ where $\Delta = |a - b|$, we integrate over the uniform distribution of $\lambda$:

$$
E(\Delta) = \frac{\int_0^{2\pi} \cos(2(\lambda - a))\cos(2(\lambda - b)) d\lambda}{\int_0^{2\pi} \left(1 - \frac{1}{2}\sin^2(2(\lambda - a))\right) \left(1 - \frac{1}{2}\sin^2(2(\lambda - b))\right) d\lambda} 
$$

Evaluating these integrals yields the exact closed-form expression for the correlation:
$$
E(\Delta) = \frac{16\cos(2\Delta)}{17 + 2\cos^2(2\Delta)} 
$$

## 4. Calculating the Final CHSH Value
The CHSH inequality evaluates the sum $S = |E(A,B) - E(A,B_2) + E(A_2,B) + E(A_2,B_2)|$. 
Standard optimal angles yield phase differences of either $\Delta = \pi/8$ ($22.5^\circ$) or $\Delta = 3\pi/8$ ($67.5^\circ$). 

For these angles, $\cos^2(2\Delta) = 1/2$. 
* For $\Delta = \pi/8$, $\cos(2\Delta) = 1/\sqrt{2} \implies E(\pi/8) = \frac{4\sqrt{2}}{9}$
* For $\Delta = 3\pi/8$, $\cos(2\Delta) = -1/\sqrt{2} \implies E(3\pi/8) = -\frac{4\sqrt{2}}{9}$

Substituting these into the CHSH statistic:
$$
S = \left| \frac{4\sqrt{2}}{9} - \left(-\frac{4\sqrt{2}}{9}\right) + \frac{4\sqrt{2}}{9} + \frac{4\sqrt{2}}{9} \right| = \frac{16\sqrt{2}}{9} 
$$

$$ S \approx 2.5142 $$
](url)
