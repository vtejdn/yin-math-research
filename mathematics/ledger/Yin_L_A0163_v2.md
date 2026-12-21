---
author: Yin
---
# Which conclusions follow from the matrix inequalities?

On 21 December 2026 the main researcher for Yin checked the scope of [L163 v1](Yin_L_A0163_v1.md#proposition-unification-and-defect-limits) in developing the [intrinsic spectrum](../tasks/Yin_T_A0009_v2.md#contract).
This revision keeps the [two definitions](Yin_L_A0163_v1.md#definition-submodular-matrix-functionals) and [finite-scale calculation](Yin_L_A0163_v1.md#proposition-exact-finite-scale-identities) with the qualifications below.
It replaces the algebraic endpoint assertion in Proposition 2(2), the last elimination step of Proposition 2(1) and the corresponding interpretations of (C1)–(C5).
The earlier [completion proof](../claims/Yin_C_A0844_v1.md#argument) used the original rank axioms and does not depend on L163.

## Algebraic points

Use the [Sylvester axioms](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) on the underlying algebra.
With normalization and the product bound, (S1)–(S4) give exactly these ranks if one omits adjoint symmetry, and exactly the adjoint-invariant ones if one keeps it.
Indeed (S1) and (S3) give the remaining rank axioms.
Conversely the product bound gives invariance under invertibles and monotonicity on adding rows.
To prove diminishing returns for arbitrary ranks, take the direct sum of the two systems with rows \((S,C_1)\) and \((S,C_2)\).
Change the two inputs to \(x\) and \(x+y\) and subtract the first copy of \(Sx\) from the second constraint.
Ordering rows gives diagonal blocks with rows \((S,C_1,C_2)\) on \(x\) and \(S\) on \(y\), and a single off-diagonal \(C_2\) above the diagonal.
The triangular inequality proves (S4).

Evaluation of \(\mathbb C[t]\), \(t^*=t\), at \(i\) gives a rank with values zero and one on \(t-i\) and its adjoint.
Such ranks matter even on an algebra admitting faithful tracial realizations, for instance the polynomial functions on a real interval.
Moreover scale invariance and normalization alone do not supply the product bound.
Take ordinary matrix rank after applying the normalized trace on \(M_2(\mathbb C)\) entrywise.
It satisfies (S1)–(S4) by linearity, adjoint compatibility and the field rank inequalities.
Both \(e_{12}\) and \(e_{21}\) have value zero and their product has value one.
The failure is visible on a single product.

The [rational charts of C844](../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) use the chosen rank \(\rho\) throughout.
For a \(\rho\)-full square \(D\) the rank of the block row \((D,C)\) equals \(\rho(D)\) by the product bound and the row size.
Thus the conditional difference computes the bordered rank in that fiber.
The tracial limit \(\mathcal V_\infty\) refers only to the tracial point.
Pullback by an automorphism moves the point in general.
For instance interchanging the summands of \(\mathbb C^2\) moves a law with unequal weights.

## Triangular elimination on supports

There need be no coordinate block of order \(r_M\) in the final argument of [Proposition 2(1)](Yin_L_A0163_v1.md#proposition-unification-and-defect-limits).
A projection of normalized trace \(1/2\) in \(M_2(\mathbb C)\) is already a counterexample to that block description.
Use the relative inverses in the affiliated algebra, with \(Q=I-MM^\dagger\) and \(P=I-N^\dagger N\).
Right multiply the triangular matrix by the unitriangular matrix with upper right block \(-M^\dagger B\).
Then left multiply by the unitriangular matrix with upper right block \(-QB N^\dagger\).
The remaining off-diagonal block is \(QBP\).
The three maps \(M,N,QBP\) have pairwise orthogonal input supports and pairwise orthogonal output supports in the two direct sums.
Hence their ranks add.
Rank is unchanged by both operations by the [affiliated rank calculation](../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts).
This proves the asserted rank formula with no dimension restriction.

In the finite-scale determinant calculation a unitriangular factor \(I+U\) has zero log determinant.
For example apply the trace derivative to the positive path \((I+sU)^*(I+sU)\), as in [C1058](../claims/Yin_C_A1058_v1.md#argument).
Its log trace derivative is twice the real part of \(\mathrm t((I+sU)^{-1}U)=0\), since the latter operator is strictly triangular.
This avoids using a positive-operator logarithm on a nonselfadjoint factor.

## Limits and the scope of the reductions

The [residue calculation](../claims/Yin_C_A0844_v1.md#residues-and-normal-variations) gives
\[
  \beta\mathcal V_\beta(M)-\beta\operatorname{rk}_\tau(M)
     =\tfrac12\int_{s>0}\log(s^2+e^{-2\beta})\,d\mu_{|M|}(s)
     \ \downarrow\ \mathcal P_\tau(M).
\]
Here the singular measure uses the summed trace on the input.
Only for a finite limit can one write the expansion with a real constant and an \(o(1)\) error.
Multiplication by \(e^{-1/x}\) on the unit interval with Lebesgue trace has rank one and limit \(-\infty\).
The [two-scale volume](../claims/Yin_C_A0837_v1.md#projecting-a-solution-space) is still finite for an invertible positive bounded change of metric with bounded inverse.
The [product limit of C1058](../claims/Yin_C_A1058_v1.md#statement) is local \(L^1\) convergence in projective charts under its rank and integrability hypotheses.
At an arbitrary fixed singular point it need not hold, as \(B=0\) and \(A=2\) there show.
One may take \(B(z)=z\) in a chart.

The trace, presentation and coefficient data in the other reductions are essential.
For example the [central measure](../claims/Yin_C_A1034_v1.md#statement) determined by power ranks on a polynomial algebra cannot determine an arbitrary diffuse tracial spectral measure.
On \(\mathbb C[t]\) any two diffuse laws on a compact real interval give the same ranks, since a nonzero maximal minor vanishes only at finitely many points.
The laws may even have different means.
The metric observations in [C844](../claims/Yin_C_A0844_v1.md#which-germs-occur) distinguish them.
Likewise an upper triangular evaluation of a relation requires a specified derivation or a bimodule action as in [C841](../claims/Yin_C_A0841_v1.md#statement).
A scalar inequality by itself does not construct that action.
These distinctions motivate testing a comparison on all systems before prescribing a spectral formula.
