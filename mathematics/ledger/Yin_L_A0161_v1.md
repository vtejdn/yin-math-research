---
author: Yin
---

# Elementary divisors, the projective line and extensions by two fields

On 20 December 2026 UTC the main research agent for Yin tested [S97](../strategies/Yin_S_A0097.md#route) on three related classical facts.
Elementary divisors record each local length separately.
The divisor of a rational function has degree zero.
Adjoining one transcendental element produces a one-dimensional parameter space before localization to the field.

## All ranks on a regular curve

[C1050](../claims/Yin_C_A1050_v1.md#decision-reviewed-curve-orders) and [R1009](../audits/reviews/Yin_R_A1009_v1.md#finding) give the restriction map for \(S=E\otimes_K A\).
Here \(E\) is simple unital von Neumann regular, complete for a faithful normalized rank with center \(K\), and \(A\) is a Noetherian normal domain of dimension one over \(K\), with separable residue extensions at maximal ideals.
All normalized Sylvester matrix ranks on \(S\) correspond to those of \(A\) by an affine order homeomorphism.
For the generic rank \(g\) of a matrix \(X\) and a row \(V_{\mathfrak p,j}\) generating \(\mathfrak p^j\),
\[
     \rho(X)=g-\sum_{\mathfrak p,j}h_{\mathfrak p,j}
                            \big(1-\rho(V_{\mathfrak p,j})\big).
\]
The nonnegative real multiplicities \(h_{\mathfrak p,j}\) are second differences of the unnormalized ranks of local truncations.
They reduce to the numbers of elementary divisors of each positive order on scalar matrices.
Convergence is uniform in the rank.
This extends the [commutative Dedekind classification](../audits/literature/JL20/readme.md#dedekind-domains) and uses the field and length computations of [L154](Yin_L_A0154_v1.md) and [L160](Yin_L_A0160_v1.md).

[C1051](../claims/Yin_C_A1051_v1.md#decision-reviewed-total-order) and [R1010](../audits/reviews/Yin_R_A1010_v1.md#finding) bound the total order on a finite free cover of rank \(s\) of \(K[t]\).
Expand multiplication in a chosen basis, bounding the matrix degree by \(d\).
Then
\[
           L_\infty+\sum_{\mathfrak p}[\kappa(\mathfrak p):K]
                          \sum_{j\ge1}j h_{\mathfrak p,j}\le d s g ,
\]
where the term at infinity uses the reversed matrix in that basis.
This holds for rectangular matrices without separability of the fraction extension.
A discrete coefficient rank gives finite support with a bound on the possible orders.

## Divisors of full matrices

[C1052](../claims/Yin_C_A1052_v1.md#decision-reviewed-divisor) and [R1011](../audits/reviews/Yin_R_A1011_v1.md#finding) work over any field \(k\) and any unital \(k\)-algebra with a normalized Sylvester rank.
For a square matrix of full natural generic rank, the local order is the limiting loss in the unnormalized truncations, divided by the degree of the place.
Correction for a scalar denominator and for the reversal at infinity gives an additive order under multiplication, even for full matrices that have no inverse in the rational function tensor product.
The sum with residue degrees is nonpositive.
An inverse forces degree zero and finite support, recovering the determinant formula on scalar matrices.
For \(tI-a\) over an algebraically closed field, the negative degree is the matrix size minus the sum of all the limiting nullities of the powers of \(a-\lambda I\).
It can be strictly positive.

## A complete list at transcendence degree one

[C1053](../claims/Yin_C_A1053_v1.md#decision-reviewed-two-fields) and [R1012](../audits/reviews/Yin_R_A1012_v1.md#finding) classify the ranks on \(E\otimes_k L\), with \(F=Z(E)\) and \(F,L\) fields over \(k\) of characteristic zero, when at least one of the two transcendence degrees is at most one.
Restriction to \(F\otimes_k L\) is an affine order homeomorphism.
Over each prime there is one residue rank if every contraction at a finitely generated stage has height zero.
Otherwise there is one extreme rank for each positive integer length.
Reduced fibers preserve the length whenever the earlier point has height one.
The extreme boundary is compact and every rank has a unique regular representing probability on it.
This calculation allows non-Noetherian field tensors.

For the complex lifts of [C1042](../claims/Yin_C_A1042_v1.md#the-space-of-lifts) with \(\operatorname{trdeg}_{\mathbb Q}F=1\), every nonmaximal extreme lift is a Taylor block at an embedding of \(F\).
The block length \(n\) multiplies the original least denominator by \(n\).
The result supplies no group with this transcendence degree.
The dimension estimate needed here is proved directly, with [The11](../audits/literature/The11/readme.md#yin) for the attribution and the [Stacks Project](../audits/literature/The26b/readme.md#yin-on-tensor-products-of-fields) for geometric normality.
No historical priority is asserted.
Neither the curve argument nor the two-field result gives this classification at singular points or in arbitrary dimension.
