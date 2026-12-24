---
author: Yin
---
# Arithmetic lower bounds after selecting ordered row and column blocks

When a polynomial matrix satisfies the group substitution hypotheses of [C1530](Yin_C_A1530_v1.md#statement), one can keep just the first independent parts of its row blocks and column blocks in any two orders.
The same logarithmic lower bound holds on this square corner.
The projections used for the selection can depend on the substituted operators and need have no integral description.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines the section count of [C1539](Yin_C_A1539_v1.md#statement) with the alternating products of [C1523](Yin_C_A1523_v1.md#statement).

## Statement

Let \(M=\mathcal N(H)\) for a discrete group satisfying \(\mathcal P_H(X)\ge0\) for each square integral group matrix.
Let \(T_1,\ldots,T_b\) in a finite tracial enlargement of \(M\) satisfy (1) and (2) of C1530 with the commutation and boundedness hypotheses there.
Thus they commute with \(M\), their separate von Neumann algebras commute with each other and are independent conditionally over \(M\), and each has common scalar potential tests on the nonzero central parts of \(M\) with cost \(c_i\ge0\).
Use the same Gaussian integer tests as in C1530, including the allowed test at infinity.
Use tracial states, summed traces on matrices, full logarithms \(\ell\), and \(\mathcal P\) omitting zero singular values.

Take a rectangular polynomial matrix \(P\) over the Gaussian integer group ring of \(H\) in the \(b\) central variables of degrees at most \(d_i\).
Put
\[
  A=P(T),\qquad r=\max_{z\in\mathbb C^b}\operatorname{rk}P(z),
                       \qquad c=\sum_i d_i c_i .
\]
Choose any ordered partitions of the row and column coordinates into blocks, with the corresponding coordinate projections.
Use \(R(x),K(x),E,F\) of C1539 for \(A\), and write \(\gamma\) for the sum of the two weights called \(a,b\) there.
Then \(\operatorname{rk}(EAF)=\operatorname{rk}A=r\) and
\[
 \begin{split}
        \mathcal P(R(s)A K(s))&\ge\gamma\log s-rc
                                                     &&(0<s\le1),\\
        \mathcal P(EAF)&\ge-rc .                                      \tag{1}
 \end{split}
\]
In particular a nonnegative lower bound survives every such selection when the costs are zero.

## Argument

### Independent copies and a reference evaluation

Take a tuple \(T'\) with the same joint trace with \(M\) as \(T\), commuting with the first tuple and its adjoints, and conditionally independent of it over \(M\).
The [copy construction in C1533](Yin_C_A1533_v1.md#commuting-copies) uses (1) of C1530 and realizes all these algebras with their original traces.
Thus we may work in this representation.
Take a further independent central Haar tuple \(u\) of length \(b\).
For \(M_0=M\bar\otimes L^\infty(\mathbb T^b)\) the enlarged coefficient group \(H\times\mathbb Z^b\) satisfies the determinant inequality by [cyclic permanence](Yin_C_A1515_v1.md#integrality-of-the-sections).

The doubled tuple \(T,(T')^*\) satisfies the hypotheses of C1530 with coefficients in \(M_0\).
For the second tuple use polynomials with conjugated scalar coefficients in each test, since adjoints reflect the potentials in the real axis.
The zero and exceptional values of the tests also reflect, with unchanged costs.
For the enlargement by \(u\), conditional products have the old expectations tensored with \(1\), by testing against products in \(M_0\).
For any central projection of \(M_0\) its expectation onto \(M\) is a positive central contraction.
The potential inequalities extend to such weights by positive linear combinations and spectral approximation of central projections.
Here for each fixed point the logarithm is integrable by its finite lower bound on the whole trace and bounded positive part.
This proves the required inequalities even for nonsimple central projections of \(M_0\).

Put \(A_0=P(u)=V|A_0|\) with initial projection \(e\) and final projection \(f\), using the corner notation of C1523.
By C1530 and [C1512](Yin_C_A1512_v1.md#statement), \(A\) and \(A_0\) have rank \(r\), and every corresponding block prefix has the same rank for both evaluations.
Thus C1539 gives identical sums \(\gamma\) of weights for \(A,A_0\), as well as the claimed rank of \(EAF\).
Assume \(r>0\), since rank zero is immediate.

### Sections in the scaling parameter

Write \(P^\sharp(w)=\sum_\alpha P_\alpha^* w^\alpha\) for \(P(z)=\sum_\alpha P_\alpha z^\alpha\).
For \(m\ge1\) set
\[
 \begin{split}
  L(x,z)&=R(x)P(z)K(x),\qquad L^\sharp(x,w)=K(x)P^\sharp(w)R(x),\\
  B(x,z,w)&= A_0^*\big(L(x,z)L^\sharp(x,w)\big)^m L(x,z) A_0^*,\\
  D(x)&= B(x,T,(T')^*)V .
 \end{split}
\]
As \(B=eBf\), \(D\) is a square polynomial in the \(e\) corner.
The length \(n\) lower triangular section \(W_n\) in \(x\) of \(D\) has the same positive singular law as that of \(B\) at the doubled tuple, by right multiplication by copies of \(V\).
The sections of \(B\) before substitution are polynomial matrices with Gaussian integer group coefficients over \(H\times\mathbb Z^b\).
They have degrees at most \((m+1)d_i\) in \(z_i\) and \(md_i\) in \(w_i\).
Their evaluated ranks are at most \(nr\) by the outside factors.
C1530 therefore gives
\[
            \mathcal P(W_n(D))\ge -nr(2m+1)c.                        \tag{2}
\]
It also gives the maximum scalar rank in \(z,w\) for these sections.
By the universal upper bound of C1512 this dominates the rank at \(z=u,\ w=u^*\), since the latter commute with each other and all coefficients.
At that substitution the polynomial \(B\) is exactly the product in C1539 (3) for \(A_0\).
Consequently
\[
                     nr-\operatorname{rk}W_n(D)\le(2m+1)\gamma .      \tag{3}
\]

The polynomial \(D\) has full generic rank on \(e\).
Indeed at \(x=1\) the rank of \(B\) at the doubled tuple dominates the rank at \(z=u,\ w=u^*\) by the same two results.
There \(BV=|A_0|^{2m+3}\) has support \(e\).
Apply [C1514 (1)](Yin_C_A1514_v1.md#statement) with (2) and (3), allowing degree bound one for a constant.
For \(0<s\le1\) and Haar probability \(d\xi\) this gives
\[
 \int_{\mathbb T}\ell_e(D(s\xi))\,d\xi
        \ \ge\ (2m+1)\gamma\log s-r(2m+1)c.                          \tag{4}
\]
In fact the limiting section deficiency multiplies \(\log s\le0\), so its upper bound suffices.

### Removing both outside factors

The finite lower bound in (4) shows that the product \(B\) there has rank \(r\) for almost every \(\xi\).
Its omitted logarithm is then the full corner logarithm of \(D\).
Each factor has rank \(r\).
Both types of inside factors have the positive singular law of \(R(s) A K(s)\).
For \(L\) this follows by removing the unitary diagonal phases on the outside.
For \(L^\sharp\) also use the adjoint and the equality of the joint traces of \(M,T\) and \(M,T'\).
Apply the [equal-rank product bound of C1523](Yin_C_A1523_v1.md#products-of-equal-rank) to obtain the following upper bound on the integral in (4).
\[
                     2\mathcal P(A_0)+(2m+1)\mathcal P(R(s)A K(s)).
\]
All terms have bounded positive parts, so (4) excludes a divergent negative part in either logarithm.
Divide by \(2m+1\) and send \(m\) to infinity to obtain the first bound of (1).
Now [C1539 (2)](Yin_C_A1539_v1.md#statement) gives the second by the exact leading limit.

## Current assessment

[Selected decision](#decision-reviewed-selected-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:55 |
| status | open |
| reason | The doubled tuple, the two rank specializations and the passage to the selected corner await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of the logarithmic lower bound on the selected row and column parts in any order, with the original degree costs. |
| argument | [Argument](#argument) | Use independent copies and a reference Haar evaluation, take sections of alternating products in the scaling parameter and use the exact leading limit. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks at the reference evaluation and the upper bound for dependent substitutions. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | The section lower bound with slope given by the limiting deficiency. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence of the determinant inequality for the extension by independent Haar variables. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | The upper bound on the omitted logarithm of a product with unchanged rank. |
| dependency | [C1530](Yin_C_A1530_v1.md#decision-reviewed-central-tests) | The hypotheses and arithmetic estimate for all evaluated section matrices and their ranks. |
| dependency | [C1533](Yin_C_A1533_v1.md#decision-reviewed-central-ranks) | Copies with conditional independence and preserved joint traces with the coefficients. |
| dependency | [C1539](Yin_C_A1539_v1.md#decision-initial) | The block weights, rank and limit of the selected corner, and the section bound for alternating products. |

### Decision reviewed-selected-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:58 |
| status | proved |
| reason | I accept the transfer after checking the doubled potential tests, the reference ranks, the deficiency sign and the two successive limits. The three assertions of C1539 assumed by R1499 have been inspected independently in R1498 and accepted without mathematical change. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of the logarithmic lower bound on the selected row and column parts in any order, with the original degree costs. |
| argument | [Argument](#argument) | Use independent copies and a reference Haar evaluation, take sections of alternating products in the scaling parameter and use the exact leading limit. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks at the reference evaluation and the upper bound for dependent substitutions. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | The section lower bound with slope given by the limiting deficiency. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence of the determinant inequality for the extension by independent Haar variables. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | The upper bound on the omitted logarithm of a product with unchanged rank. |
| dependency | [C1530](Yin_C_A1530_v1.md#decision-reviewed-central-tests) | The hypotheses and arithmetic estimate for all evaluated section matrices and their ranks. |
| dependency | [C1533](Yin_C_A1533_v1.md#decision-reviewed-central-ranks) | Copies with conditional independence and preserved joint traces with the coefficients. |
| dependency | [C1539](Yin_C_A1539_v1.md#decision-reviewed-ordered-selection) | The block weights, rank and limit of the selected corner, and the section bound for alternating products. |
| review | [R1499](../audits/reviews/Yin_R_A1499_v1.md#finding) | Independent inspection of the full deduction assuming the stated C1539 identities, including both rank comparisons and the zero cost case. |
