---
author: Yin
---
# Uniqueness and conditional column laws of the optimal submatrix

At positive finite scale the entropy formula for the optimal submatrix determines the whole joint law of its rows and columns.
Given the chosen rows, the columns follow a projection process for the row restriction of the original matrix.
At the full rank even an infinite logarithmic loss leaves a finite optimum for a relative problem.
Its unique minimizing law samples the two supports independently.

I obtained these results for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They combine [the graph formula](Yin_C_A1633_v1.md#statement) with [the equality test](Yin_C_A1634_v1.md#statement).
It matters that the entropy of the graph sample may be computed with all row bits before any column bit, while the column bits then have their own independent uniform priorities.

## Statement

Use the stationary operator \(T\), background, admissible diagonal pairs \(E,F\), rank \(r\), functions \(\Psi,d\) and logarithms of [C1633](Yin_C_A1633_v1.md#a-prescribed-dimension).
Here \(E\) selects columns and \(F\) selects rows.
For the optimization results use the entropy \(h(E,F)\) with independent uniform priorities on all \(N=n+m\) types and their translates.
Use \(b_A(t)\) for the trace of the spectral projection for positive singular values at most \(t\), counting multiplicity as in [C1632](Yin_C_A1632_v1.md#projection-sampling).
Write \(P,Q\) for the respective supports of \(|T|\) and \(|T^*|\).

### A finite parameter

For \(x\in\mathbb R\) and any admissible pair put
\[
           g_x=\Psi(x)-x\mathrm t(E)-2\mathcal P(FTE)-h(E,F).
\]
The graph sample of [C1633](Yin_C_A1633_v1.md#finite-scale) is the unique conditional joint law attaining \(g_x=0\).
This gives uniqueness also for optimization at prescribed dimension \(d(x)\).

The graph sample has the following two successive conditional laws.

1. Given the background, \(F\) has determinantal kernel \(e^xTT^*(I+e^xTT^*)^{-1}\).
2. Given the background and \(F\), \(E\) has determinantal kernel
   \[
                     P_F=\operatorname{proj}\overline{\operatorname{ran}(T^*F)}.
   \]
   In particular the rule in this step does not depend on \(x\).

One may equally start with \(E\) and then use the range projection of \(TE\) to sample \(F\).

### The full rank

For any admissible pair of dimension \(r\) put
\[
   \Lambda(E,F)=\int_0^\infty(b_{FTE}(s)-b_T(s))\,\frac{ds}{s},
            \qquad g_\infty=2\Lambda(E,F)-h(E,F).
\]
The integrand is nonnegative, and
\[
                 \Lambda(E,F)=-\mathcal P(PE)-\mathcal P(QF),
                      \qquad \min g_\infty=0 .                     \tag{1}
\]
The unique minimizing conditional joint law samples \(E,F\) independently given the background, using \(P,Q\).
These claims include \(\mathcal P(T)=-\infty\), when every admissible pair at full rank gives the same divergent value in [C1633 (1)](Yin_C_A1633_v1.md#a-prescribed-dimension).
For finite \(\mathcal P(T)\), \(g_\infty\) equals the gap in that optimization.

### Stability

In either optimization, fix any pattern on at most \(k\ge1\) specified sites among the two selections.
Write \(p\) for its probability given the background and \(p_*\) for the corresponding conditional probability under the stated optimal law.
For \(g=g_x\) or \(g_\infty\) respectively,
\[
                 \mathbb E|p-p_*|
                  \le 2^k C_{N,k}\min\{1,g^{1/(2k+2)}\},           \tag{2}
\]
where the constant is that of [C1634 (1)](Yin_C_A1634_v1.md#statement).

## Argument

### Identifying the gaps

For finite \(x\) let \(R\) be the graph projection of \(e^{x/2}T\) and \(D=(I-E)\oplus F\).
The entropy of \(D\) equals \(h(E,F)\) by the bit flip.
By [the complementary corners of C1632](Yin_C_A1632_v1.md#complementary-corners) and [the graph restriction in C1633](Yin_C_A1633_v1.md#restricting-the-graph),
\[
 \begin{split}
      \ell(RD+(I-R)(I-D))&=2\mathcal P(DR)\\
                         &=2\mathcal P(FTE)+x\mathrm t(E)-\Psi(x).
 \end{split}
\]
Here \(\ell\) counts the whole space and \(DR:R\to D\) is injective with dense range by admissibility.
Hence \(g_x\) equals the gap in C1634 for \(R,D\).

At the full rank the product \((FQ)T(PE)\) has rank \(r\).
Thus the outer factors between the indicated spaces of equal trace \(r\) both have rank \(r\), making them injective with dense range.
Applying [C1632 (5)](Yin_C_A1632_v1.md#cost-of-an-injective-contraction) on the two sides gives (1) for the cost and proves the count comparison, including for divergent logarithms.
For finite \(\mathcal P(T)\) multiplicativity on the supports gives \(\mathcal P(FTE)=\mathcal P(T)-\Lambda(E,F)\).
For \(\mathcal P(T)=-\infty\) the count comparison alone gives divergence.
The same complementary corner formula now gives
\[
           \ell(RD+(I-R)(I-D))=-2\Lambda(E,F)
                  \quad\text{for }R=P\oplus Q,\quad D=E\oplus F .
\]
Thus \(g_\infty\) is the corresponding gap of C1634.
The conditional determinantal law of this direct sum is the independent product by factorization of all finite inclusion probabilities.
It is admissible by [C1632 (2)](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension).

In both cases C1634 gives the uniqueness and zero minimum.
The bound (2) follows from the same result by inclusion-exclusion on zeros of the prescribed pattern of \(D\).
Each pattern uses at most \(2^k\) inclusion probabilities, including after any input flips.

### Revealing the rows first

Take the graph sample.
Its joint entropy is unchanged if all rows precede all columns and independent uniform orders are used within the two parts.
Indeed [C1631 (1)](Yin_C_A1631_v1.md#entropy-and-singular-values) gives order independence for the determinantal sample \(D\) with the kernel and original background fixed.
Conditional entropy at a single site is unchanged by the input flips.
With this order the sum is \(h(F)+h(E\mid F)\), where the conditioning in the second term adds the whole field \(F\) to the background.
The independent order on the other part supplies no information in each term.

Write \(A=e^xTT^*\) and \(K=A(I+A)^{-1}\).
By C1633 the row sample has kernel \(K\).
The full logarithm of its pattern matrix satisfies
\[
          -h(F)=\ell(KF+(I-K)(I-F))
                 =-\Psi(x)+\ell(AF+I-F)
                 =-\Psi(x)+x d(x)+2\mathcal P(FT).                 \tag{3}
\]
Indeed multiply on the left by \(I+A\), whose logarithm is \(\Psi(x)\) by polar decomposition.
The second factor \(AF+I-F\) is block lower triangular in \(F\oplus(I-F)\) with diagonal \(FAF\) on \(F\) and identity on \(I-F\).
A bounded right shear removes the off-diagonal entry.
Here \(FAF=e^x(FT)(FT)^*\) on \(F\) is injective since \(FTE\) has dense range there.
The [bounded factorization and multiplicativity formulas](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) and C1631 give (3), in particular finiteness of \(\mathcal P(FT)\).

The projection \(P_F\) has trace \(\mathrm t(F)\).
As \(FTE=(FT)(P_F E)\) has full rank between the two selected spaces, \(P_F E:E\to P_F\) is injective with dense range.
By [multiplicativity between corners](Yin_C_A1632_v1.md#cost-of-an-injective-contraction),
\[
                 \mathcal P(FTE)=\mathcal P(FT)+\mathcal P(P_F E).
\]
Since \(g_x=0\) gives finiteness of the left hand side, subtraction of (3) in the joint identity gives
\[
                         h(E\mid F)=-2\mathcal P(P_F E).
\]
The complementary corner formula for \(P_F,E\) and C1634 with the enlarged background now give exactly the asserted conditional column law.
Finally the swap of \(E,F\) gives a zero gap for \(T^*\) because \(\Psi\), the logarithm of the selected operator and the entropy with independent uniform priorities are unchanged under this swap and adjoint.
Uniqueness for \(T^*\) gives the reversed procedure.

## Current assessment

[Selected decision](#decision-reviewed-conditional-minors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:50 |
| status | open |
| reason | The identification of the relative cost and the conditioning on whole selections await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unique joint laws at finite scale and at full rank for the relative cost, quantitative stability, and the conditional law given either side. |
| argument | [Argument](#argument) | Express both gaps as entropy defects of projections and compute the marginal determinant with one side revealed first. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Order independence and entropy of a determinantal sample. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction, complementary logarithms, product identities including the integrated count difference. |
| dependency | [C1633](Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Graph restriction, variational identity, admissibility and marginal kernels. |
| dependency | [C1634](Yin_C_A1634_v1.md#decision-reviewed-entropy-rigidity) | Quantitative equality test with independent uniform priorities, also with the enlarged background. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | A bounded shear has full logarithm zero. |

### Decision reviewed-conditional-minors

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:00 |
| status | proved |
| reason | I accept the proof after checking the conditional entropy with all rows first, the row factorization and the integrated cost in the divergent case against the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unique joint laws at finite scale and at full rank for the relative cost, quantitative stability, and the conditional law given either side. |
| argument | [Argument](#argument) | Express both gaps as entropy defects of projections and compute the marginal determinant with one side revealed first. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Order independence and entropy of a determinantal sample. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction, complementary logarithms, product identities including the integrated count difference. |
| dependency | [C1633](Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Graph restriction, variational identity, admissibility and marginal kernels. |
| dependency | [C1634](Yin_C_A1634_v1.md#decision-reviewed-entropy-rigidity) | Quantitative equality test with independent uniform priorities, also with the enlarged background. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | A bounded shear has full logarithm zero. |
| review | [R1595](../audits/reviews/Yin_R_A1595_v1.md#finding) | Independent review of the two uniqueness statements, stability, both successive sampling procedures and the invoked interfaces. |
