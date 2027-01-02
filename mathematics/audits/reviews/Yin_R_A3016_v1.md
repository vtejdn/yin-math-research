---
author: Yin
---

# Independent review of the bounded return and indicator formulas in C3022 v1

## Finding

At 2027-01-02T04:39 UTC an isolated agent for Yin reviewed the entire statement and argument of C3022 v1.
The reviewer had no part in developing the proof and received the fixed claim, the A0006 v2 contract and the specified mathematical inputs from C735, C1222 and C491.
No prior verdict, development discussion or author defense was consulted.
The argument establishes both formulas and all three assertions about the return operators in the stated left regular representation.

### Return distances and bounded inverses

For every positive integer \(b\), the common rotation can be realized in the semidirect product of \(b\) copies of the initial group by the free group on three generators.
The projection onto the free group preserves the freeness of those generators, even when the rotation has order one.
The partition uses only the commuting projections and their periodic indexing.
Writing \(H_l=P\prod_{i=1}^{l}(I-P_{-i})\), we have \(H_0=P\), \(H_b=0\) and \(F_l=H_{l-1}-H_l\).
These differences are mutually orthogonal and \(F_b=\Pi\).
This refines the marked-pattern partition of C735 and also works for repeated patterns and zero summands.

The geometric series converges in norm on the whole space since the step has norm at most \(1/2\).
Pulling a test back through \(i\) shifts gives \(V_j^{-i} Q V_j^i=P_{-1-i}\).
The intervening factors \(I-Q\) therefore allow \(l-1\) steps on \(F_l\) and block the next one.
Only the term of degree \(l-1\) can contribute after the final \(Q\), even if \(T^lF_l=0\).
Including the outer factors gives \(2^{1-l}V_j^{l-b}T^l F_l\).
Conjugating \(F_l\) by this shift gives \(G_l=P P_l\prod_{i=1}^{l-1}(I-P_i)\).
For \(l<r\), \(G_l\le P_l\) and \(G_r\le I-P_l\), independently of the two shift labels.
Thus both mixed products in \(R_0^*R_0(T)\) at distinct distances and cross terms in each difference row vanish.

On \(F_l\), \(R_0^*R_0(T)\) acts by \(4^{1-l}T^l\) and \(B\) by \(4^{1-l}I\).
On \(I-P\) the former is zero and \(B\) is the identity.
This proves the inverse bound \(\|B^{-1}\|\le4^{b-1}\) and gives the orthogonal direct sum of the contractions \(T^l\) and the zero block for \(W_b(T)\).
Every \(F_l\) reduces \(T\), so the conclusion on \(\Pi\) holds without any normality assumption on \(T\).
The inverse norm bound can depend on \(b\).
Counting each prescribed power as one label and forming \(Q\) by conjugation leaves a fixed rational formula.
For a projection commuting with all inputs, products, adjoints and sums preserve its two summands.
At each inverse step \(Ax=y\), applying the projection to the unique solution gives the unique solution for the projected right hand side.
Induction gives the asserted coordinatewise reduction of the auxiliary solutions.

### The lower bound and the indicator

The edge argument in C1222 applies to each right coset of any freely generated pair.
In the rooted tree the coefficients from the parent and three children total \(\sqrt3+3/\sqrt3=2\sqrt3\), and the root receives \(4/\sqrt3\).
Summing on finitely supported vectors and passing by density bounds the adjacency form, so subtracting it from \(4I\) gives (3).
For \(a=l-b\ne0\) the powers \(V_i^a\) freely generate by reduced words.
Writing \(X_i=V_i^a\), the substitution fixing \(X_0\) and sending \(X_j\) to \(X_0^{-1}X_j\) for \(j=1,2\) is inverted by left multiplication by \(X_0\) on those two generators.
Hence (3) applies after the common unitary left multiplication within each distance.
Before that multiplication, each difference row maps \(F_l\) into \(G_l\), so orthogonality lets the squared bounds sum with weights \(4^{1-l}\ge4^{1-b}\).
The first row contributes the whole squared norm on \(I-P\), and all rows kill \(F_b\).
For \(b=1\) the difference rows vanish, \(B=I\) and \(W_1(T)=TP\), consistent with (1).

For the second free pair let \(A=\sum_i(I-z_i)^*(I-z_i)\).
The same estimate gives a bounded global inverse.
On the common reducing subspace, \((I-D_i)E=(I-z_i)F\), so the numerator times \(E\) equals \(AF\) in precisely that order.
This proves (2) regardless of the bounded restrictions on the complementary subspace and without commuting \(F\) or any individual list letter past a \(z_i\).

### Sources and limits

The cited passages supply the return partition, the elementary tree estimate and the two motivating formulas at the indicated scopes.
I found no missing source input in the new argument.
The C491 comparison concerns its cyclic power and its choice between an identity label and a group label on a corner.
Using two lists requires the stipulated bounded \(D_i\) and common restriction with free labels.
This check gives no global boundedness assertion for the original affiliated expressions in C491.
The review covers the upstream interfaces used here and leaves their other conclusions outside its scope.
It establishes no determinant estimate or completion of either lower-bound question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3022 v1 statement](../../claims/Yin_C_A3022_v1.md#statement) | All hypotheses and conclusions, including the operation count, auxiliary solutions and two-list identity. |
| [Finding](#finding) | [C3022 v1 argument](../../claims/Yin_C_A3022_v1.md#argument) | Entire proof, including return ranges, both lower bounds, the free pairs and the order of the indicator factors. |
| [Finding](#finding) | [C735 v1 return partition](../../claims/Yin_C_A0735_v1.md#one-position-per-period) | Marked patterns and the next return, including shorter periods. |
| [Finding](#finding) | [C1222 v1 edge estimate](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) | The tree form bound on each right coset. |
| [Finding](#finding) | [C491 v1 cyclic power](../../claims/Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift) | Shift convention, final cut and correction power in (4). |
| [Finding](#finding) | [C491 v1 list formula](../../claims/Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) | The indicator on the list corner and the role of division by the single letter minus the identity. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope with the two determinant questions only. |
