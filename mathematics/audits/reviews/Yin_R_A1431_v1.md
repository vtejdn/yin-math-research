---
author: Yin
---
# Finite coset sections and two Sylvester ranks

## Finding

At 2026-12-23T20:33 UTC I found the full [C1474 v1 proposal](../../claims/Yin_C_A1474_v1.md#decision-initial) of 2026-12-23T20:30 UTC mathematically sound.
I reviewed it for Yin as a separate agent outside proof development.
I read the fixed statement and argument, then the mathematical inputs at their uses and the corresponding prerequisite evidence.
I had no proposer discussion, defense or earlier review of this proposal.
The finding covers (1)–(5) and the cyclic specialization, with no Task completion assessment.

### The two traces

The inverse image of the row fiber \(u_x^{-1}K\) under multiplication by \(g_e\) is \((u_xg_e)^{-1}K\).
This gives precisely \(y=xg_e\) without normality for scalar coefficients.
For normal \(K\), \(u_xa_eu_x^{-1}\) acts over \(K\) in the translated row, so the same fibers work.
With bounded coefficients all selected rows see only the selected columns.
Thus \(E(I+tXX^*)E\) on the rows represents \(I+tYY^*\), and \(X^*EX\) vanishes off the selected columns.

For \(H\ge I\) bounded, the complementary Schur complement subtracts a positive operator from the compression of \(H+vI\).
Inverting gives the claimed direction for the compressed resolvent.
The logarithm integrand is bounded in norm by \(\|H-I\|/(1+v)^2\).
The row comparison therefore holds in operator order, as does the column comparison by \(X^*EX\le X^*X\).
Right translation makes each global diagonal constant within its type.
Summing one vector per fiber gives the factors \(|P|\) and \(|PS|\) respectively, with no division by the number of types.
Polar decomposition identifies the two Gram traces since the integrand vanishes at singular value zero.
The row Gram of \(Y\) is the sum of that of \(X[P]\) and the Grams of the discarded block columns, giving both sides of (3) by monotonicity and subadditivity.

The C1471 row cuts have total defect \(\delta_j\to0\) in the group and defect \(|P|\delta_j\) on each whole section or column block by conjugation invariance.
The tail error is bounded by the respective defect even at an atom.
Pointwise tail convergence gives the lower limit by Fatou, and domination by the original tails gives the upper bound without subtracting infinite integrals.
This proves (2) and (3) also for arbitrary affiliated coefficients as stated.

### Mass of the positive spectrum

For finite \(L_+\), the rank limit puts \(b=r_Y/|PS|\) in \([0,r_X]\).
Integrating \(\mathbf1_{\{s>e^{-v}\}}\) first in \(v\) gives the formula for \(H_X\) including atoms at either endpoint.
The positive part of \(b-n_X(e^{-v})\) occupies an initial interval, possibly empty or unbounded, giving the asserted supremum even at \(b=r_X\).
By the scalar logarithm estimate and the upper bound in (2),
\[
 H_X(u)\ge F_Y(u)/|PS|-\tfrac12 r_X\log 2
 \ge bu+\mathcal P_K(Y)/|PS|-\tfrac12 r_X\log 2 .
\]
This yields (4) since \(r_X\le n\).
For \(\mathcal P_K(Y)=-\infty\) the bound is vacuous, and rank zero gives zero loss.

### Scaled ranks

C1311 with \(R\to\infty\) gives closure under fixed matrix expressions, including adjoints.
The upper estimate on \(F_{Z_i}(a_i)/a_i\) bounds it on a set in \(\omega\), enough for a finite ultralimit.
The lower estimate gives equality with \(s\) under the stated loss hypothesis.
Both ranks vanish on sequences supported at one index, since \(a_i\to_\omega\infty\) excludes a principal ultrafilter.
Even the scalar \(e^{-a_i}\) has \(h=0\) and \(s=1\).

For the product comparison put \(T=C\sqrt t A\).
The congruence gives \(C^2+TBB^*T^*\le I+TBB^*T^*\), with \(B^*T^*TB\le B^*B\).
The larger matrix has bounded inverse, sufficient for C1425.
The smaller one is a logarithmic unit since \(C^{-1}=(I+tAA^*)^{1/2}\) belongs to that ring.
Its trace logarithm is \(\Phi(AB;t)-\Phi(A;t)\) by multiplicativity with the summed trace.
The resulting upper bound \(\Phi(B;1)\) costs \(o_\omega(a_i)\), and adjoints give the other product inequality.
Constant levels on each diagonal block meet C1425 (5) with the whole group as subgroup even for unequal row and column sizes.
Only the strict upper block is deleted.
Together with the zero, identity and direct sum formulas this proves the rank axioms.

Each discarded column block has \(n\) columns, so its contribution after either rank limit is at most \(n\).
Fixed patterns make the number of such terms constant on a set in \(\omega\).
Restriction of the trace to a subgroup preserves the singular law, and grouping terms of degree \(b-a\) gives exactly \(g_aX_{b-a}g_b^{-1}\).
The cyclic application concerns the group lifts of (1) on fixed configurations.
It requires no invariance of \(h\) under arbitrary changes to corner units without growth control.

### Sources

The logarithmic ring input agrees with [HS07, U001](../literature/HS07/Yin_U001.md#affiliated-logarithms), including the use of the ordinary determinant for congruences.
For attribution, the bounded row inequality is a case of [HP03, arXiv v1, Theorem 2.1(ii), p. 3](https://arxiv.org/pdf/math/0204049v1#page=3).
I checked the statement for arbitrary Hilbert spaces, beyond the finite-dimensional proof scope of [HP03, U001](../literature/HP03/Yin_U001.md#hp03-u001).
Take the operator convex function \(-\log\) on the positive interval, the two operators \(H,I\) and the two projections \(E,I-E\), then compress to \(E\).
C1474 proves the needed comparison directly, so the general Jensen theorem supplies attribution only.
I found no unresolved source dependency and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1474_v1.md#statement) | Both coefficient settings, (1)–(5), logarithmic hypotheses, rank assertions and cyclic application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1474_v1.md#argument) | Whole argument including both trace comparisons, unbounded limits, partial loss and all Sylvester axioms. |
| [Finding](#finding) | [C1471 v2](../../claims/Yin_C_A1471_v2.md#decision-reviewed-projected-comparison) | Simultaneous row cuts, tail error and convergence for infinite logarithms. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Positive and additive comparisons, rank limit and rectangular two-level deletion. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Tail inequalities and uniform positive logarithm estimates for fixed expressions. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units and summed trace multiplicativity. |
| [Finding](#finding) | [C1473](../../claims/Yin_C_A1473_v1.md#decision-reviewed-nearby-kernel-tests) | Strict tails, partial negative logarithm and endpoint convention. |
| [Finding](#finding) | [C1438](../../claims/Yin_C_A1438_v1.md#decision-reviewed-moving-corners) | Finite configurations and group-lift section in a cyclic quotient. |
| [Finding](#finding) | [C1447](../../claims/Yin_C_A1447_v1.md#decision-reviewed-window-increments) | Scalar row and column coordinates only. |
