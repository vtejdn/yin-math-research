---
author: Yin
---
# The logarithmic cost of tensor substitution in C1513

## Finding

On 2026-12-24T00:24 UTC I independently checked the full [C1513 proposal](../../claims/Yin_C_A1513_v1.md#decision-initial) of 00:22 UTC for Yin.
I worked in a separate context with no role in developing the proof.
I received the fixed proposal, its mathematical prerequisites at the invoked scope and the review rules, without development dialogue, defenses or prior findings on the submission.
I find the argument valid with the stated rank bound of [C1512](../../claims/Yin_C_A1512_v1.md#decision-initial) as a premise.
Only the maximal-rank conclusion for positive rank needs that bound.
I inspected its statement and applicability, leaving its proof and resolution to separate review.

For \(v=T-wI\) the inverse of the lower triangular block of \(I-Cv\) sends the lower part of the first column to \((-v,-v^2,\ldots,-v^{d-1})^{\mathsf t}\).
The Schur complement therefore has terms \(+A_jv^j\) in the required order, even when the \(A_j\) do not commute.
At \(d=1\) only the first entry remains.
Finiteness at \(w\) supplies the inverse over the logarithmic ring.
Each elementary block shear used in elimination has zero full logarithm since its inverse is conjugate to it by a diagonal sign and both lie in the ring.
Multiplicativity thus gives the asserted logarithm identity even at a singular evaluation.

In the normalized companion corner the separate tensor lifts preserve each coordinate's Brown splitting, by the product trace and uniqueness.
On a Borel rectangle the meet in C1510 is the product of those two commuting projections.
Its trace gives the product law with marginals \(\beta/(dh)\) and \(\mu_T\).
The scalar polynomial in these two coordinates is an allowed output of C1511, whose (3) gives its law and whose (1) gives its full logarithm directly.
Restoring the trace multiplies the integral by \(dh\).
The positive part of the integrand is bounded by \(\log(1+|\lambda|)+\log(1+|z-w|)\), integrable by the marginal moments.
Thus both iterated integrals are defined even with an infinite negative part.
The scalar factorization gives (3) of C1513 in one order, while in the other the inner integral is \(\ell(I-\lambda(T-wI))\), at least \(-c_w(T)\) for finite cost.

On the initial support \(e\), \(V^*P(w)e\) retains exactly the positive singular mass, with inherited trace \(h\).
After either contraction the part below or at a threshold \(t>0\) still has norm at most \(t\), and the rest has rank at most the original mass above \(t\).
The tail estimate of C1504 therefore orders the decreasing singular values, including cuts through atoms, since padding only adds zeros.
Integration gives (2) and forces rank at least \(h\) when the lower bound is finite.
For maximal \(h\), C1512 bounds the rank from above because the tensor product is a trace-preserving enlargement and \(T\) commutes with the first factor.
In its statement one can take a separate diffuse scalar variable on the unit interval to identify the scalar maximum, with the actual \(T\) serving as the arbitrary substitution.
Zero tested rank gives the empty integral and maximal rank zero forces all coefficients to vanish by interpolation.
A divergent negative integral at \(w\) gives a vacuous bound, and constant polynomials give equality at \(d=0\).

For the affine tests \(h=d=1\), and \(b=w+1/\lambda\) for \(\lambda\ne0\) gives exactly the difference of potentials in (1).
The constant test \(1\) also qualifies at degree bound one and forces nonnegative cost.
Even for nonzero slopes alone, the upper bound \(\int\log(1+|\lambda||z-w|)\,d\mu_T(z)\) on the full logarithm tends to zero as \(\lambda\to0\) by dominated convergence.
These tests establish sharpness, including zero and infinite cost.

The cited interfaces suffice for these deductions.
I checked the source scope against the HS07 units for the logarithmic ring, determinant and Brown potential, including the normalization used through C1511.
The C524 reference supplies the singular integral convention only.
I found no unresolved source identification at this scope and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1513 statement](../../claims/Yin_C_A1513_v1.md#statement) | Full hypotheses, optimal cost, tested rank, maximal-rank consequence and companion formula with extended integrals. |
| [Finding](#finding) | [C1513 argument](../../claims/Yin_C_A1513_v1.md#argument) | Entire factorization, product law, integration, compression, rank comparison, endpoints and affine tests. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Coordinate projections and the trace of their meet on rectangles. |
| [Finding](#finding) | [C1511](../../claims/Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Scalar polynomial law and full logarithm of the two commuting tensor inputs. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-initial) | Applicability of the stated universal polynomial rank upper bound only, with the proof excluded. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Norm and rank estimate for upper singular tails. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, matrix inverse and multiplicative determinant with the full kernel. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and positive moment at the scope used through C1511. |
| [Finding](#finding) | [C524](../../claims/Yin_C_A0524_v1.md#statement) | Initial integral and the omitted-zero endpoint. |
