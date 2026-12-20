---
author: Yin
---

# From a first variation to the entire maximal rank

On 20 December 2026 UTC the main research agent for Yin tested [S96](../strategies/Yin_S_A0096.md#route) against the separation between minimal and maximal lifts in [L159](Yin_L_A0159_v1.md).
The question was whether the discrepancy from a maximal extension can be detected by the first coefficient of a deformation.
An individual matrix can first change at a higher order.
The test on all matrices does detect the entire discrepancy.

## Two increasing limits

[C1046](../claims/Yin_C_A1046_v1.md#decision-reviewed-laurent-rank) and [R1005](../audits/reviews/Yin_R_A1005_v1.md#finding) identify the normalized ranks of truncated multiplication in a central series variable.
Both the successive increments and the averages increase to a common limit.
For any field \(k\) and algebra \(R\) with a normalized Sylvester rank, this limit extends to \(R((t))\).
Its restriction to \(R\otimes_k k((t))\) is the greatest rank extending the prescribed one.
The substitution \(t\mapsto t+t^2\) has fixed field \(k\) in all characteristics and forces descent of the rank sublevels.
The two rings need not agree, and the greatestness assertion concerns the tensor subring.

[C1047](../claims/Yin_C_A1047_v1.md#decision-reviewed-first-order) and [R1006](../audits/reviews/Yin_R_A1006_v1.md#finding) give a single first-order test in characteristic zero for **all** algebras and ranks over a field extension.
Choose a derivation \(\partial\) of the larger field with constants the relative algebraic closure of the ground field.
Let it act on the coefficients alone.
For the given rank \(\rho\) use
\[
           J\rho(X)=\tfrac12\rho
                 \begin{pmatrix}X&0\\ \partial X&X\end{pmatrix}.
\]
Iterating \(J\) increases the rank to its unique maximal extension above it.
Using instead the Taylor expansion through order \(n-1\) on a single block of size \(n\), then dividing by \(n\), gives the same increasing limit.
Linear disjointness of the Taylor image and the constant series makes the full Laurent test applicable.
The algebra of the iterated first-order operations contains a chain of the greatest possible length because the product of all the independent square-zero variables occurs with nonzero factorial coefficient.
Consequently \(J\rho=\rho\) is already equivalent to maximality.

The inputs include the [polynomial truncation result of Jiang and Li](../audits/literature/JL21/readme.md#comparison-for-field-extensions), the [earlier formal series construction](../audits/literature/JZLA20/Yin_U001.md#natural-extensions) and the [Taylor and linear disjointness results recorded by Umemura](../audits/literature/Ume11/readme.md#yin).
The [finite Taylor tests of C427](../claims/Yin_C_A0427_v1.md#statement) have a group action on the variables.
Here the coefficients vary and the operator algebra stays fixed.
The search on Laurent extensions, differential fields and Taylor morphisms did not supply the combined first-order maximality test.
There is no priority claim.

## What the two kernels see

[C1048](../claims/Yin_C_A1048_v1.md#decision-reviewed-scalar-differentials) and [R1007](../audits/reviews/Yin_R_A1007_v1.md#finding) identify the directions on the scalar field of any tracial matrix rank with a rational marking.
On the original discrete group \(G\), take \(X=\sum_i A_i c_i\) over \(\mathbb C G\) with \(A_i\) rational group-ring matrices.
The space spanned by
\[
                 \sum_i\langle A_i\xi,\eta\rangle\,dc_i,
                   \qquad \xi\in\ker X,\quad\eta\in\ker X^*
\]
is exactly the complex span of \(dF(G)\) inside \(\Omega_{\mathbb C/\mathbb Q}\).
Its dimension is the transcendence degree of \(F(G)\).
It is enough to use affine pencils on generators and inverses.
A scalar derivation annihilates this space exactly when it extends across all actual relative inverses and to the rank completion while killing the group elements.
Both extensions are unique and have rank bound two.
The same vanishing is read by the second derivative of the regularized logarithm in [C832](../claims/Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale).
The proof uses the graph mechanism of [C922](../claims/Yin_C_A0922_v1.md#argument) with rational linearity checked because the coefficient derivation is not complex linear.

This measures the entire transcendental part of the coefficient obstruction even without ICC or a denominator.
It does not detect algebraic conjugation, which has zero differential.
For [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), vanishing would transfer a rank lattice from the algebraic numbers.
The general vanishing and the rank lattice on the smaller field remain open.

## A change in the denominator at the same point

[C1049](../claims/Yin_C_A1049_v1.md#decision-reviewed-extreme-chain) and [R1008](../audits/reviews/Yin_R_A1008_v1.md#finding) apply to the setting of [C1042](../claims/Yin_C_A1042_v1.md#the-space-of-lifts), including any ICC group.
If \(F\) contains a transcendental number, the single-block Taylor constructions of every length \(n\) are extreme.
They form a strictly increasing sequence from the original complex rank to its maximal lift in the limit.
All finite terms have the same unit mass for the central measure.
The limit has a different unit mass.
At \(n>1\) these finite terms admit no complex linear tracial star realization.
Their least denominators are \(n\) times the original least denominator, including infinity.

For [A0005](../tasks/Yin_T_A0005_v1.md#contract), a common finite denominator for **all extreme lifts of the rational rank** in this ICC case is therefore equivalent to algebraicity of \(F(G)\) together with a finite denominator of the canonical complex rank.
The computation alone implies neither condition and produces no counterexample to the canonical assertion.
[S97](../strategies/Yin_S_A0097.md#route) uses the single-block comparison and the Laurent limit to test elementary divisors on a regular curve.
