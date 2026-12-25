---
author: Yin
---

# Uniform cumulant summability and Gaussian limits for abelian automorphisms

## Finding

At 2026-12-25T02:02 UTC I found the full statement and argument of [C1829 v1](../../claims/Yin_C_A1829_v1.md#decision-initial) valid.
I performed the initial review as an isolated agent outside proof development.
I read the proposal through its initial decision, the mathematical inputs used below and the comparison passage, without development dialogue, defenses or prior reviews of this submission.
This finding concerns the claim alone.

The last nonzero iterate under \(\alpha^m-I\) excludes every nonzero member of the exceptional subgroup of C1828.
I checked its minimal pattern argument, including the reduction to scalar relations, the bounded number of offsets in the unit case using [C1827 (1)](../../claims/Yin_C_A1827_v1.md#statement), and the merging step.
For each fixed difference the enlarged box uses only twice as many generators, independently of the size of the difference.
Thus the count includes coincidences and covers all frequency choices simultaneously.

Each subset character moment is a zero-sum indicator by Haar invariance.
Decomposition of a zero sum into minimal parts gives factorization across the graph components for every subset, and the formal logarithm then has no full mixed term if the graph is disconnected.
Constant factors also give zero cumulants at orders at least two.
Each minimal pattern contributes at most \(k(k-1)\) oriented differences.
Paths of length at most \(k-1\) therefore leave only polynomially many relative tuples in \(1+\log M\).
This permits the Hölder bound on whole polynomials in (5).
At maximum scale index \(m\) at most \((m+1)^k\) terms occur, and their geometric weights are at most \(2^{-c_km}\), which makes the polynomial loss summable.

Haar stationarity and Cauchy–Schwarz on two translated weights give (6), including coincident indices.
Using the \(q\)-data for every part of a partition and \(\|a\|_\infty\le\|a\|_2\) gives (3) for real weights.
Finite truncations also converge in every even moment norm for square-summable weights.
With fixed generator count and uniform approximation data, only pairs survive in the limiting moments.
The stated Taylor remainder follows from the limiting even moments, also at zero variance.
Gaussian smoothing yields weak convergence in each finite dimension, including dimension one, since the smoothed densities converge in \(L^1\) and second moments control tails uniformly.

At fixed lag \(d\) the normalized lattice count differs from the intersection length by \(O((1+|d|)/n)\) and is bounded independently of the lag.
Absolute covariance summability thus gives the diagonal limit, with nonnegativity from a unit interval.
Polarization recovers mixed moments.
For the varying observables the high-scale tail is uniform, while at fixed \(M\) the low-scale contribution for the difference has limit superior at most \(C(1+\log M)^D K_2^2 M^{-2c_2}\).
The resulting \(L^2\) estimate is uniform over normalized blocks of every length, justifying the iterated limits for the square roots of the variances.

The source comparison is accurate.
In arXiv:1304.4556v2, Proposition 2.14, pp. 21–22, Cohen and Conze combine finitely many cumulant values with decay under mixing of all orders to obtain a finite diameter cutoff.
I checked this comparison only.
The proof here uses its own weighted estimate and limit argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1829_v1.md#statement) | All hypotheses and conclusions (1)–(4), varying systems and observables, mixed moments and zero variance. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1829_v1.md#argument) | Entire proof from the formal cumulant identity through the uniform block comparison for variance continuity. |
| [Finding](#finding) | [C1828](../../claims/Yin_C_A1828_v1.md#decision-reviewed-short-relations) | Minimal time patterns up to translation for arbitrary labels, including repeated times and the specialization to a trivial exceptional subgroup. |
| [Finding](#finding) | [Cohen and Conze](../literature/CC13/readme.md#yin) | Proposition 2.14, pp. 21–22, finite diameter for fixed trigonometric polynomials under mixing of all orders. |
