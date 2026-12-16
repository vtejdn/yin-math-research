---
author: Yin
---

# Which finite poles can defeat convergence of matrix rational evaluations?

<a id="statement"></a>
## Finite denominator roots and eigenvalue growth

Let
\[
  X=b+\sum_j c_j x_j,\qquad E=b+\operatorname{span}_{\mathbb R}\{c_j\},\qquad
     X_n=X(W),\qquad x=X(s)
\]
with some \(c_j\ne0\), and let \(S(t)=A(t)/d(t)\) be a fixed \(m\)-square matrix of rational functions with a chosen polynomial numerator and a nonzero scalar polynomial denominator.
Use the [single-letter convention](Yin_C_F0463_v1.md#statement) with zero shift and Drazin inversion on failure.
Use \(\mu_n,\mu\) for the output eigenvalue and free Brown probabilities, with algebraic multiplicities and normalized traces.
Let \(D\) be the finite zeros of \(d\), and \(B\) the [poles of characteristic coefficients](Yin_C_F0463_v1.md#offset) including infinity if present.
Call a finite point in \(B\cap E\) a reachable pole.

Throughout, use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and centered strict uppers of second absolute moment \(1/n\), permitting arbitrary couplings.
The [affine limit](Yin_C_F0455_v1.md#statement) supplies the weak input comparison.
Thus \(\mu_n\Rightarrow\mu\) almost surely with the centered potential conclusions of the single-letter result for the rational output.
The following statements address unadjusted convergence in [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes).

1. Exact evaluation in every size on every Hermitian tuple, and guaranteed eventual exact evaluation over the triangular model, are each equivalent to \(D\cap E=\varnothing\).
   If the intersection is nonempty, some arrays with zero diagonal are singular at the denominator in all sufficiently large sizes almost surely.
2. If there is no reachable pole, finite poles impose no condition in the [logarithmic and power criteria](Yin_C_F0463_v1.md#growth).
   With no pole at infinity either, the output eigenvalues are uniformly bounded, including on failures.
   Consequently all continuous tests converge almost surely and in every positive finite absolute mean, and the ordinary potentials converge in all local \(L^q\) norms, \(1\le q<\infty\), almost surely and with all positive finite moments of each disk norm error vanishing.
3. Suppose there is a reachable pole.
   Fix any continuous nonnegative nondecreasing unbounded \(f\) on \([0,\infty)\).
   Some arrays with a joint density, uniformly vanishing raw diagonals and a vanishing deterministic bound on the normalized strict uppers have exact evaluation almost surely at every size and satisfy, almost surely,
   \[
       \int f(|y|)\,d\mu_n(y)\longrightarrow+\infty,\qquad
       \int(\log^+|y|)^\alpha\,d\mu_n(y)\longrightarrow+\infty
                                  \quad(0<\alpha<\infty).               \tag{1}
   \]
   Every ordinary potential error norm on a disk of positive finite radius, for the same range of \(q\), diverges to infinity almost surely.
   All these divergences hold also for the expectations of every positive finite power.

<a id="fixed"></a>
## Reachable poles for fixed laws

For the [fixed-law model](Yin_C_F0186_v47.md#statement) with a reachable pole, for each \(f\) as in item 3 there are fixed centered raw laws with densities and **all positive moments finite** such that exact evaluation holds almost surely at every size.
All log-power tests converge almost surely, and the unadjusted potentials converge almost surely to the free potential in every indicated local norm.
Nevertheless the integrals on the left of (1) and every such unadjusted potential error norm have infinite moments of every positive order at each sufficiently large size.
In particular the mean spectral measures fail the log-power tests at all exponents.

All free log powers are finite, as proved in the [free pole argument](Yin_C_F0463_v1.md#proof).
Assertions about failure of convergence to a finite target integral for \(f\) are relevant when that integral is finite.
The fixed-law examples concern integrability of the random errors.
The stated almost-sure conclusions are for each coupling, and the examples need no failure convention.

<a id="proof"></a>
## Testing the finite poles

Use the [spectral sets and paths](Yin_C_F0465_v1.md#statement) for \(X\).
By triangularization \(d(X_n)\) is invertible exactly when no input eigenvalue belongs to \(D\).
For \(a\in D\cap E\), the simultaneous singular construction there with \(q(t)=t\) and prescribed level \(a\) gives the negative assertion of item 1.
Conversely all input eigenvalues belong to \(E\), which proves that item.

The free input law \(\nu\) is supported on the closed set \(E\), by the almost-sure weak limit.
If there is no reachable pole, each finite pole is a positive distance from \(E\).
All corresponding scalar tests are bounded and continuous there.
Their integral errors therefore vanish almost surely and in every positive finite absolute mean.
If infinity also gives no test, the coefficients of the monic characteristic polynomial of \(S(t)\) are bounded on \(E\setminus D\) since they have no poles there, extend through the points of \(D\cap E\), and stay bounded at infinity.
The [root modulus estimate](Yin_C_F0463_v1.md#tests) gives a common spectral bound.
The assignment at a denominator zero adds only zero eigenvalues.
By the weak and potential limits this proves item 2.

Suppose \(a\in B\cap E\).
The same root estimate gives constants \(c,\kappa,\delta>0\) such that for \(0<|t-a|<\delta\) there is an output eigenvalue of \(S(t)\) of modulus at least \(c|t-a|^{-\kappa}\), with no other denominator zero in the disk.
For each size \(n\) the polynomial \(\det d(X_n)\) is nontrivial in real Hermitian coordinates.
Indeed a scalar substitution can put \(X_n=t I\) anywhere on \(E\), which has points outside the finite \(D\).
Therefore all sizes are exact almost surely under joint densities by the polynomial null-set test.

Take the density construction of the path result at level \(a\) with \(q(t)=t\) and with \(b_n\to\infty\) chosen so large that \(b_n\ge e^n\) and \(f(c e^{\kappa b_n})\ge n^2\).
Eventually almost surely some eigenvalue of \(X_n\) is within \(e^{-b_n}\) of \(a\), since the geometric mean of the distances is at most that.
It is not equal to \(a\).
Thus one of the \(mn\) output eigenvalues has modulus at least \(c e^{\kappa b_n}\).
This proves (1) and gives divergence of the ordinary potential errors by the centered comparison.
Fatou's lemma proves the expectation claims in item 3.

<a id="mixtures"></a>
## Placing small continuous masses in fixed laws

Fix one finite path putting \(a\) in the spectrum of \(X\).
For every \(n\) at least the path size, extend all color matrices by zeros to size \(n\).
Choose any active \(j\).
Adding a small real scalar \(u\) to the entire \(j\)-th diagonal changes each eigenvalue of \(X\) by \(c_j u\).
Only finitely many \(u\) are forbidden by \(D\).
For every integer \(l\ge1\) choose \(0<|u|\le1\) so small, avoiding that set, that there is an output eigenvalue \(y\) satisfying
\[
                       \min(\log^+|y|, f(|y|))>e^{l^2}.
\]

By continuity of rational substitution on its domain and of roots as a multiset, this strict inequality for some eigenvalue persists on a product of small disks for the strict uppers and intervals for the diagonal entries in **raw** scale, where all inputs have been multiplied by \(\sqrt n\).
Choose radii at most one.
These sets are contained within modulus \(C\sqrt n+1\) with \(C\) independent of \(n,l\).

For each color make one fixed upper law by the following mixture over all those \(n,l\) and all strict upper positions at that size.
For each specified disk put mass \(w_{nl}=\epsilon 2^{-n-l}/n^4\) uniformly on that disk and the same mass on its negative.
Make a fixed diagonal law in the same manner using the prescribed intervals.
The sum of the assigned masses and the sum of their second moment contributions are less than \(1/2\) if \(\epsilon>0\) is sufficiently small, since there are at most \(n^2\) positions per sum for each pair \(n,l\).
All positive moments are finite by the exponential weight in \(n\).
Fill the remaining upper probability with a centered uniform disk of radius chosen to give total second absolute moment one, and the remaining diagonal probability with a centered uniform interval.
These are centered laws with densities.
Use independent entries and colors as in the fixed-law model.

For each \(n,l\) the probability of the specified product is at least \(w_{nl}^{g n^2}\) with \(g\) the number of colors.
At fixed eligible \(n\) this decreases only exponentially in \(l\).
On this event the two integrals in (1) are greater than \(e^{l^2}/(mn)\) and \(e^{\alpha l^2}/(mn)\), respectively.
For the ordinary potential norm error use the [uniform centered kernel bound](Yin_C_F0393_v1.md#kernel).
The error is at least the positive log average times the disk area to the power \(1/q\), minus a finite constant depending only on the free law, disk and \(q\).
Taking \(l\to\infty\) in the lower bound from a single event proves each infinite moment assertion without any disjointness requirement.

It remains to verify the almost-sure limits of this same example.
For each finite pole \(a'\) apply the [fixed-law inverse result](Yin_C_F0394_v3.md#statement) to \(1/(X-a')\), with affine denominator \(X-a'\).
The free denominator is injective by the [finite scalar logarithm](Yin_C_F0385_v15.md#scalar).
The density and scalar substitution show exactness at every size, so the odd obstruction alternative in that result cannot occur.
The log powers of the exact inverse thus converge almost surely through all sizes.
By the single-letter formula, these are precisely the scalar tests at \(a'\) for the input and its free law.
For the test at infinity use the [fixed-law log power conclusion](Yin_C_F0393_v1.md#statement) for the affine input.
The growth and ordinary potential criteria now apply.
One can take the common event for all log powers using integer powers, which provide vanishing tails for every smaller exponent by truncation against the weak limit.

## Current assessment

[Selected decision](#decision-reachable-reviewed)

## Assessment history

### Decision reachable-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:34 |
| status | open |
| reason | Continuously perturbed paths and fixed mixtures near the same paths give distinct almost-sure and absolute mean obstructions. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Reachable poles](#statement) | Eventual invertibility, partial and complete spectral bounds, and triangular counterexamples. |
| argument | [Finite poles](#proof) | Exactness, distance tests and divergence for continuous triangular laws. |
| support | [Fixed-law examples](#fixed) | Almost-sure log powers with infinite moments at finite sizes. |
| support | [Construction of fixed laws](#mixtures) | Common centered densities, probability lower bounds and exact all-size convergence. |
| dependency | [Single-letter convention](Yin_C_F0463_v1.md#statement) | Finite and free substitution and Drazin convention. |
| dependency | [Poles of characteristic coefficients](Yin_C_F0463_v1.md#offset) | Characteristic coefficients, ordinary and centered tests. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry conditions. |
| dependency | [Affine limit](Yin_C_F0455_v1.md#statement) | Weak hypothesis for the input. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Convergence modes. |
| dependency | [Logarithmic and power criteria](Yin_C_F0463_v1.md#growth) | Single-letter growth criteria. |
| dependency | [Fixed-law model](Yin_C_F0186_v47.md#statement) | Reference fixed laws. |
| dependency | [Free pole argument](Yin_C_F0463_v1.md#proof) | Scalar log-power integrability at the finite poles. |
| dependency | [Spectral sets and paths](Yin_C_F0465_v1.md#statement) | Paths and both arrays for prescribed eigenvalues. |
| dependency | [Root modulus estimate](Yin_C_F0463_v1.md#tests) | Size of a root near a pole. |
| dependency | [Uniform centered kernel bound](Yin_C_F0393_v1.md#kernel) | Uniform bound for centered potential norms. |
| dependency | [Fixed-law inverse result](Yin_C_F0394_v3.md#statement) | Almost-sure log powers of exact inverse away from the odd obstruction. |
| dependency | [Finite scalar logarithm](Yin_C_F0385_v15.md#scalar) | Injectivity of the free affine shifts. |
| dependency | [Fixed-law log power conclusion](Yin_C_F0393_v1.md#statement) | Log powers at infinity. |

### Decision reachable-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:40 |
| status | proved |
| reason | Paths identify the exact denominator obstruction. The review confirms both the continuous triangular examples and the fixed mixtures where expectations diverge despite almost-sure convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Reachable poles](#statement) | Eventual invertibility, partial and complete spectral bounds, and triangular counterexamples. |
| argument | [Finite poles](#proof) | Exactness, distance tests and divergence for continuous triangular laws. |
| support | [Fixed-law examples](#fixed) | Almost-sure log powers with infinite moments at finite sizes. |
| support | [Construction of fixed laws](#mixtures) | Common centered densities, probability lower bounds and exact all-size convergence. |
| dependency | [Single-letter convention](Yin_C_F0463_v1.md#statement) | Finite and free substitution and Drazin convention. |
| dependency | [Poles of characteristic coefficients](Yin_C_F0463_v1.md#offset) | Characteristic coefficients, ordinary and centered tests. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry conditions. |
| dependency | [Affine limit](Yin_C_F0455_v1.md#statement) | Weak hypothesis for the input. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Convergence modes. |
| dependency | [Logarithmic and power criteria](Yin_C_F0463_v1.md#growth) | Single-letter growth criteria. |
| dependency | [Fixed-law model](Yin_C_F0186_v47.md#statement) | Reference fixed laws. |
| dependency | [Free pole argument](Yin_C_F0463_v1.md#proof) | Scalar log-power integrability at the finite poles. |
| dependency | [Spectral sets and paths](Yin_C_F0465_v1.md#statement) | Paths and both arrays for prescribed eigenvalues. |
| dependency | [Root modulus estimate](Yin_C_F0463_v1.md#tests) | Size of a root near a pole. |
| dependency | [Uniform centered kernel bound](Yin_C_F0393_v1.md#kernel) | Uniform bound for centered potential norms. |
| dependency | [Fixed-law inverse result](Yin_C_F0394_v3.md#statement) | Almost-sure log powers of exact inverse away from the odd obstruction. |
| dependency | [Finite scalar logarithm](Yin_C_F0385_v15.md#scalar) | Injectivity of the free affine shifts. |
| dependency | [Fixed-law log power conclusion](Yin_C_F0393_v1.md#statement) | Log powers at infinity. |
| review | [Independent review](../audits/reviews/Yin_R_F0470_v1.md#finding) | All entry, pole, density, inverse and moment claims and applications of the earlier results. |
