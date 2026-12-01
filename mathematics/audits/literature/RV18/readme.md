---
author: Yin
---

# Rebrova and Vershynin on regularizing the operator norm

The [39-page author manuscript](../../../literature/pdf/RV18--author.pdf) was obtained from [Roman Vershynin's university page](https://www.math.uci.edu/~rvershyn/papers/rv-matrix-regularization.pdf).
The bibliographic key RV18 refers to the [Advances in Mathematics article](https://doi.org/10.1016/j.aim.2017.11.001).

<a id="local-regularization"></a>
## Theorem 1.1 at statement-and-applicability depth

Theorem 1.1 on printed and PDF p. 2 applies to a square matrix of independent identically distributed real entries of mean zero and variance one.
For \(0<\varepsilon\le1/6\), outside probability \(7\exp(-\varepsilon n/12)\), it permits zeroing one submatrix with at most \(\varepsilon n\) row and column indices up to integer rounding.
The resulting norm is bounded by \(C\varepsilon^{-1/2}\log(1/\varepsilon)\sqrt n\).
The zero-variance case is deterministic and any other fixed finite variance is covered by scaling.
The present inspection covered the source statement and its real iid assumptions. In the Wigner application only a single real or imaginary part of an upper off-diagonal rectangle is sent to this theorem at a time.
