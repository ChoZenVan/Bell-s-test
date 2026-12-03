# Mathematical Derivation: Classical CHSH Violation via the Detection Loophole

This document outlines the mathematical derivation of the expected correlation for a classical local-hidden-variable model that exploits the detection loophole. This model yields a CHSH statistic of approximately \(S = 2.514\), exceeding the classical bound of \(S \leq 2\).

## 1. The Firing Probabilities

Let \(\lambda\) be a uniformly distributed hidden variable in the interval \([0,2\pi)\).

For detector angles \(a\) (Alice) and \(b\) (Bob), the probabilities of the detectors firing are directly proportional to the simulated light intensities (assuming zero threshold and zero noise):

- Alice's detectors:

  $$
  P(A_0) = \cos^2(\lambda-a)
  $$

  $$
  P(A_1) = \sin^2(\lambda-a)
  $$

- Bob's detectors:

  $$
  P(B_0) = \cos^2(\lambda-b)
  $$

  $$
  P(B_1) = \sin^2(\lambda-b)
  $$

## 2. The Post-Selection Logic

The simulation discards trials unless **exactly one** of Alice's detectors fires and **exactly one** of Bob's detectors fires.

For Alice, the probability of a valid event \(V_A\), given \(\lambda\), is:

$$
\begin{aligned}
P(V_A \mid \lambda)
&= P(A_0)(1-P(A_1)) \\
&\quad + (1-P(A_0))P(A_1)
\end{aligned}
$$

Since \(\cos^2 x+\sin^2 x=1\), this simplifies to:

$$
\begin{aligned}
P(V_A \mid \lambda)
&= \cos^4(\lambda-a)+\sin^4(\lambda-a) \\
&= 1-\frac{1}{2}\sin^2(2(\lambda-a))
\end{aligned}
$$

Similarly, for Bob:

$$
\begin{aligned}
P(V_B \mid \lambda)
&= \cos^4(\lambda-b)+\sin^4(\lambda-b) \\
&= 1-\frac{1}{2}\sin^2(2(\lambda-b))
\end{aligned}
$$

Because Alice and Bob's detectors fire independently given \(\lambda\), the total probability of keeping an event is:

$$
P(\text{keep} \mid \lambda)
=
P(V_A \mid \lambda)P(V_B \mid \lambda)
$$

## 3. Deriving the Expected Correlation

When an event is kept, a detector firing yields a value of \(+1\) (for \(A_0\) and \(B_0\)) or \(-1\) (for \(A_1\) and \(B_1\)).

The conditional expected product of their outputs for a specific \(\lambda\) is:

$$
E(a,b \mid \lambda)
=
\
