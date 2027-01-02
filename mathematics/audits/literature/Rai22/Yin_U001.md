---
author: Yin
---

<a id="rai22-u001"></a>
# Derivative bounds and the convolution of short intervals

I checked [Rai22, arXiv v2](readme.md#yin), selected passages on pp. 4–6 and 10–13, on 2 January 2027 UTC.
I use the global derivative bounds on periodic functions and the interval construction.
I did not inspect the later extension theorems.

<a id="weight-classes"></a>
## Weights, derivatives and uniqueness

**Definition.**
In [Sections 2.1–2.2, pp. 5–6](../../../literature/pdf/Rai22--arxiv-v2.pdf#page=5), a weight sequence \(M=(M_n)_{n\ge0}\) has positive terms, \(M_0=1\le M_1\), nondecreasing ratios \(\mu_n=M_n/M_{n-1}\), \(n\ge1\), and \(M_n^{1/n}\to\infty\).
The ratio condition is log-convexity.
Strong log-convexity requires log-convexity of \(m_n=M_n/n!\), or that \(\mu_n/n\) be nondecreasing.
As in the [notation on p. 4](../../../literature/pdf/Rai22--arxiv-v2.pdf#page=4), monotonicity here allows equality.

On an open set \(U\subseteq\mathbb R^d\), take a smooth function \(f\).
For each compact \(K\subset U\), require
\[
           \sup_K|\partial^\alpha f|\le C_{K,r} r^{|\alpha|}M_{|\alpha|}
                  \qquad(\alpha\in\mathbb N^d)
\]
with a finite constant independent of the multi-index.
In the Roumieu class \(\mathcal E^{\{M\}}\) some \(r>0\) suffices for each \(K\).
In the Beurling class \(\mathcal E^{(M)}\) every \(r>0\) is required.
The corresponding global classes \(\mathcal B\) use the whole domain in place of \(K\).
For lifts of torus functions the bounds on one compact period box are global.

By [Section 3.1, p. 10](../../../literature/pdf/Rai22--arxiv-v2.pdf#page=10), quasianalyticity means that the Taylor data at the origin determine the function on each connected open neighborhood of the origin.
Translation moves the base point.
[Theorem 3.6, p. 13](../../../literature/pdf/Rai22--arxiv-v2.pdf#page=13) gives the Denjoy–Carleman criterion for each of the two classes, namely \(\sum_{n\ge1}1/\mu_n=\infty\).
I checked the statement.
The divergent direction used here follows also from [the level argument in C1189](../../../claims/Yin_C_A1189_v1.md#from-derivative-bounds-to-a-size-estimate) along segments with nondecreasing ratios.
I have not audited all parts of the survey's derivation of the Beurling equivalence.

<a id="interval-density"></a>
## Smooth probability density from intervals

I accept the construction and derivative bounds of [Lemma 3.3, p. 12](../../../literature/pdf/Rai22--arxiv-v2.pdf#page=12), read with the averaging identity at the end of [p. 11](../../../literature/pdf/Rai22--arxiv-v2.pdf#page=11).
For nonincreasing \(a_j>0\), \(j\ge0\), with finite sum \(a\), convolve the probability densities \(\mathbf1_{(0,a_j)}/a_j\) through index \(k\).
The limit \(g\) is smooth, nonnegative, supported in \([0,a]\), has integral one and satisfies
\[
         \|g^{(j)}\|_\infty
                    \le \tfrac12\|g^{(j+1)}\|_1
                    \le \frac{2^j}{a_0\cdots a_j}\quad(j\ge0).
\]

Here is my check of the proof.
Two factors give a continuous piecewise linear density.
Each further average of a continuous function has derivative equal to its backward difference divided by the interval length.
At derivative order \(j\), with at least two unspent factors, the differences from the first \(j\) factors cost at most \(2^j/(a_0\cdots a_{j-1})\) in the integral norm.
Keeping one further factor for the supremum bound costs at most \(1/a_j\).
For fixed \(j\), taking enough factors gives a uniform derivative bound at order \(j+1\).
The effect of all later averaging on order \(j\) is at most that bound times the remaining sum of lengths.
This proves uniform convergence at every fixed derivative order, with norms passing to the limit by the common compact support.
The first inequality follows by integrating the derivative from either end to the given point and adding the two bounds.
The index \(k\) for the asserted finite regularity \(C^{k-1}\) can be taken from one onward, with the first single interval just an integrable density.
The survey cites Hörmander, Theorem 1.3.5, for comparison.
I checked the proof printed in this survey.

## Notation on the following page

The summability assumption in [Corollary 3.5, p. 13](../../../literature/pdf/Rai22--arxiv-v2.pdf#page=13) uses \(a_k\) although the given sequence is \(\alpha_k\).
The proof uses \(\sum_k\alpha_k<\infty\).
This notation does not enter the proof of Lemma 3.3.
The observation concerns arXiv v2.

<a id="product-cutoff"></a>
## Maximum norm cutoffs

I also checked the maximum norm case of [Proposition 3.11, pp. 14–15](../../../literature/pdf/Rai22--arxiv-v2.pdf#page=14).
For a compact set in an open subset of \(\mathbb R^d\), take positive nonincreasing lengths \(\ell_i\), \(i\ge1\), summing to less than the distance to the complement.
Center the density above with these lengths and take the product in all coordinates.
It has support in the cube with radius half the sum of lengths.
For a derivative of total order \(n\), the integral norm is at most \(2^n/(\ell_1\cdots\ell_n)\).
Indeed the integral norms multiply, and successive initial segments of the lengths have product at least the product of the first \(n\) lengths.
The convolution with the indicator of the neighborhood of half the given distance is one near the compact set, supported inside the open set and satisfies this same supremum bound on each partial derivative.
Expansion of directional derivatives gives the dimension cost for that norm.
This verifies the maximum norm construction used here.
I do not use the subsequent comparison of arbitrary norms.
