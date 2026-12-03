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
\frac{
\begin{aligned}
&(\cos^4(\lambda-a)-\sin^4(\lambda-a)) \\
&\times(\cos^4(\lambda-b)-\sin^4(\lambda-b))
\end{aligned}
}{
P(\text{keep} \mid \lambda)
}
$$

Using the identity:

$$
\cos^4 x-\sin^4 x=\cos(2x)
$$

the numerator simplifies to:

$$
\cos(2(\lambda-a))\cos(2(\lambda-b))
$$

To find the global correlation \(E(\Delta)\), where \(\Delta=|a-b|\), we integrate over the uniform distribution of \(\lambda\), weighting each conditional correlation by its probability of being kept:

$$
E(\Delta)=
\frac{
\displaystyle\int_0^{2\pi}
\cos(2(\lambda-a))\cos(2(\lambda-b))\,d\lambda
}{
\displaystyle\int_0^{2\pi}
\begin{aligned}
&\left(1-\frac{1}{2}\sin^2(2(\lambda-a))\right)\\
&\times\left(1-\frac{1}{2}\sin^2(2(\lambda-b))\right)
\end{aligned}
\,d\lambda
}
$$

Evaluating these integrals yields:

$$
\boxed{
E(\Delta)=
\frac{16\cos(2\Delta)}
{17+2\cos^2(2\Delta)}
}
$$

## 4. Calculating the Final CHSH Value

The CHSH statistic is:

$$
S=
|E(A,B)-E(A,B_2)+E(A_2,B)+E(A_2,B_2)|
$$

Standard optimal angles yield phase differences of either:

$$
\Delta=\frac{\pi}{8}
\qquad \text{or} \qquad
\Delta=\frac{3\pi}{8}
$$

For these angles:

$$
\cos^2(2\Delta)=\frac{1}{2}
$$

For \(\Delta=\pi/8\):

$$
\begin{aligned}
\cos(2\Delta)&=\frac{1}{\sqrt{2}}\\
E\left(\frac{\pi}{8}\right)&=\frac{4\sqrt{2}}{9}
\end{aligned}
$$

For \(\Delta=3\pi/8\):

$$
\begin{aligned}
\cos(2\Delta)&=-\frac{1}{\sqrt{2}}\\
E\left(\frac{3\pi}{8}\right)&=-\frac{4\sqrt{2}}{9}
\end{aligned}
$$

Substituting these values into the CHSH statistic:

$$
\begin{aligned}
S
&=
\left|
\frac{4\sqrt{2}}{9}
-\left(-\frac{4\sqrt{2}}{9}\right)
+\frac{4\sqrt{2}}{9}
+\frac{4\sqrt{2}}{9}
\right|\\
&=\frac{16\sqrt{2}}{9}
\end{aligned}
$$

Therefore:

$$
\boxed{
S=\frac{16\sqrt{2}}{9}\approx 2.5142
}
$$

This exceeds the classical CHSH bound of \(2\).

**Important interpretation:** This apparent violation does not contradict Bell's theorem. The detection loophole allows the retained sample to depend on the measurement settings. Consequently, the post-selected correlations do not satisfy the assumptions required for the standard CHSH inequality to apply.
