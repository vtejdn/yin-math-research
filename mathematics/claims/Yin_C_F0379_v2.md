---
author: Yin
---

# Products of central commutators on common finite-variance Wigner samples

<a id="statement"></a>
## Ordinary scalar determinant at the prescribed center

Use finitely many of the original independent real symmetric Wigner colors with fixed centered unit-variance raw upper laws, finite-second-moment centered diagonal laws and arbitrary coupling across dimensions.
For \(l=1,\ldots,k\) take \(X_l=a_l\cdot W,\ Y_l=b_l\cdot W\) with real coefficient vectors and positive definite two-row Gram matrix \(C_l\).
Put \(S_l=X_lY_l-Y_lX_l\).
The pairs may share any of the original colors.

Fix \(z_0\in\mathbb C\), and form \(P=z_0+F_1\cdots F_d\).
Each \(S_l\) occurs with a prescribed positive multiplicity \(n_l\).
The other factors, interleaved in any order, have one of the forms
\[
           H(W)-w,\quad H=H^*,\ w\notin\mathbb R,\qquad
           I+Q(W)^*Q(W),
\]
for fixed scalar polynomials with complex coefficients; the first equality means formal selfadjointness on selfadjoint variables.
At \(z_0\) the ordinary normalized logarithm of the scalar output has almost-sure limsup through all dimensions and along the dyadics equal to the free logarithmic determinant under every coupling.
There is one deterministic dyadic subsequence depending on the finite input data along which all the commutator logs and the product log converge almost surely under every coupling.
The value for the product is the sum of
\[
           \sum_l n_l\big(\log2-1+\tfrac12\log\det C_l\big)
\]
and the individual free logarithms of the other factors counted with multiplicity.
The determinant vanishes at every odd size whenever a commutator is present.
A linearly dependent pair gives the identically zero commutator and vanishing finite and free determinants in every size.
Adding real scalar constants to the linear forms does not change their commutator.

<a id="argument"></a>
## Choosing the same dimensions for every pair

Multiplication of each pair of coefficient rows by \(C_l^{-1/2}\) gives orthonormal rows on the same original independent raw colors.
The commutator transforms by the scalar determinant of the real two-row transformation at every finite size and in the free algebra.
The [two-axis ordinary comparison](Yin_C_F0376_v11.md#statement) and [free pivot calculation](Yin_C_F0379_v1.md#statement) therefore apply to each pair with the indicated additive correction.

For joint convergence fix a log tolerance and a failure tolerance.
The [bare second-moment proof](Yin_C_F0376_v10.md#order) and its [two-axis extension](Yin_C_F0376_v11.md#return) first choose the cutoffs, terminal dimensions and finitely many precision constants separately for each pair.
Beyond eventual largeness with these constants fixed, they impose the [two raw tail bounds](Yin_C_F0376_v10.md#sizes) along dyadic sizes at \(T_N=\sqrt N/(C_*\sqrt{\log(N+3)})\).
Use the largest of the finitely many \(C_*\) and the union of the original upper laws in the weighted-tail selection.
It gives arbitrarily large dyadic dimensions along one sequence for which both raw comparisons tend to zero simultaneously for all the pairs.
The remaining one-size errors then satisfy their allocated bounds simultaneously for sufficiently large sizes in that sequence.
In particular the diagonal modification probabilities tend to zero through all sizes.
Choose tolerance \(1/j\), allocate failure less than \(2^{-j}/k\) per pair with slack, and successively choose an increasing dyadic size satisfying those bounds for each \(j\).
No independence between pairs is used to take this union bound.
The first Borel--Cantelli lemma and the individual regularized pathwise upper bounds give the simultaneous limits on this deterministic extracted sequence for each original coupling.

<a id="products"></a>
## Multiplicativity and regular factors

Each \(H(W)-w\) has all singular values at least \(|\operatorname{Im}w|\), and each \(I+Q(W)^*Q(W)\) has all singular values at least one.
The free operators satisfy the same inequalities.
Their ordinary normalized logarithms converge almost surely through all dimensions by the [original weak laws and positive-log tail control](Yin_C_F0186_v4.md#log-statistics), using a fixed clip below the corresponding lower bound.
This does not require independence of the evaluated factors.

The finite determinant modulus of the ordered product is exactly the product of those of the factors, with a zero factor contributing zero.
The Fuglede--Kadison determinant is multiplicative in the tracial free algebra, and the free values in the positive-definite case are finite.
Thus the product log converges to the displayed sum on the chosen sizes.
The regularized upper bound for the full polynomial, or the individual upper bounds, gives the reverse inequality for both limsups.

In particular take a fixed scalar polynomial \(f\) with \(f(t)-f(0)=c\,t^j\prod_\alpha(t-\lambda_\alpha)\), \(c\ne0,\ j\ge1\), and each \(\lambda_\alpha\) outside the imaginary axis.
The same conclusion holds for \(f(S_l)\) at \(f(0)\).
Indeed \(iS_l\) is Hermitian and each nonzero root factor is a constant multiple of \(iS_l-i\lambda_\alpha\) with nonreal shift \(i\lambda_\alpha\).
Scalar factors add their ordinary logarithmic moduli.

## Current assessment
[Selected decision](#decision-common-commutators-reviewed)

## Assessment history

### Decision common-commutators-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:21 |
| status | open |
| reason | The raw-law favorable-size construction can be performed simultaneously for any finite list of overlapping commutators, after which multiplicativity gives a prescribed-point scalar theorem. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered products at a prescribed center](#statement) | Any fixed finite list of overlapping real linear pairs and the stated regular factors, under the original second moments. |
| argument | [Simultaneous favorable sizes](#argument) | Actual raw tail criteria, finite precision choices per pair, joint marginal failures and every coupling on a deterministic dyadic subsequence. |
| support | [Ordinary product logarithms](#products) | Uniform lower singular bounds of the other factors, exact determinant identities and the scalar-polynomial corollary. |
| dependency | [Central two-axis determinant](Yin_C_F0376_v11.md#statement) | The actual bare second-moment construction with orthonormal pairs and possibly shared independent colors. |

### Decision common-commutators-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:28 |
| status | proved |
| reason | The original raw-law favorable-size selection works simultaneously for the finitely many overlapping commutators, giving the prescribed central product logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite products at the specified center](#statement) | Arbitrary interleaving and overlap, bare real second moments, original scalar output, both limsups and the common deterministic dyadic subsequence. |
| argument | [One simultaneous choice of sizes](#argument) | Shared original tail conditions at the strongest cutoff and a joint summable selection for the specified factors. |
| support | [Regular factors and multiplicative normalization](#products) | Finite and free determinants, uniform regular lower bounds and the polynomial of a scalar commutator. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0385_v2.md#common-commutator-whole-proof) | Dependence between all raw pairs, whitening constants, convergence on the shared subsequence and the fixed-shift restriction. |
