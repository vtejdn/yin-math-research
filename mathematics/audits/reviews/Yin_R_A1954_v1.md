---
author: Yin
---

# Independent review of the logarithmic bounds for adjacent coefficients

## Finding

At 2026-12-26T18:20 UTC I found the full statement and argument of [C1987 v1](../../claims/Yin_C_A1987_v1.md#decision-initial) correct under their stated hypotheses.
I worked as an isolated reviewing agent for Yin with no role in developing the proof.
I formed my judgment from the fixed proposal of 2026-12-26T18:18 UTC, the relevant mathematical inputs and the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract), without development discussions, drafts or prior findings on the proposal.
I then checked the selected decisions and review coverage of the four direct dependencies at the scopes below.
The conclusions are necessary estimates and do not supply a periodic numerator or resolve the torsion-free determinant question.

### The two coordinates and the trace

The unit in each slot may be obtained from an injective column \(V\) by setting \(M=|V|\).
Indeed \(VM^{-1}\) is an isometry, and \(M=(VM^{-1})^*V\) is a left combination with bounded coefficients.
Both membership conditions in (1) therefore hold for \(M\), even when individual entries have kernels.
This uses only the column identity and the tracial rank proof of the ring property in C1959, which work over any finite von Neumann algebra with a faithful normal tracial state.

For every index, the determinants of \((v_{i-1},v_{i+1})\) and \((v_i,v_{i+1})\) are both \(-1\).
In the notation of (5), C1962's multiplication law therefore gives \(BC=e^{d/2}A\) and \(AC=e^dCA\).
Writing \(M_{i-1}=sB^{-1}+tA^{-1}\) and \(M_i=uA^{-1}+vC^{-1}\) with logarithmic coefficients gives
\[
 M_{i-1}A=e^{-d/2}sC+t,\qquad
 M_iCA=vA+e^{-d}uC .
\]
Thus the rightmost inverse in (5) recovers \(AD^{-1}\) in the top coordinate.
The shear adds \(vAD^{-1}\) to \(e^{-d}uCD^{-1}\), giving \(M_iCAD^{-1}\) in the lower coordinate.
After the second inverse, \(Z^*\) gives \(DAD^{-1}\) since \(Z^*(1,C)^{\mathsf T}=D\).
Only \(D^{-1}\) and \(CD^{-1}\) need to be bounded in forming the input column, and both are contractions.

In summed trace each diagonal inverse contributes exactly \(J_T(M_k)\) by polar decomposition and the zero positive cost of the other diagonal entry.
The positive product bound follows by applying C1962 (7) to the inverse product in the normalized matrix algebra and multiplying by its size.
For contractions on either side of a rectangular product, cutting the middle operator at \(e^t\) leaves a bounded part of norm at most \(e^t\) after multiplication and an error of rank at most the original strict upper tail.
Integration over \(0<t<T\) proves the required comparison without any change of dimension factor.
C1191 (8) bounds the positive logarithmic integral of an \(h\)-entry matrix by the sum of those of the entries plus \(h\log h\).
This controls the shear and \(z\), and \(\tfrac12\log(1+r^2)\le\log^+r+\tfrac12\log 2\) controls the square factor for \(z\) by polar decomposition.
The remaining factor is contractive since \(r/\sqrt{1+r^2}\le1\).
Thus (6) has one charge per inverse and a constant independent of \(T\) for any fixed six choices.

### Area and universal choices

The list contains both signs of a basis and each \(D_i\) is a fixed affiliated unit.
The polygon of C1962 (1) lies inside \(K_T\) by (6), so the lower limit of its area ratio gives the same lower bound \(d/4\) for \(K_T\).
Writing \(m=h_{(1)}\) and \(n=h_{(2)}\), the three absolute constraints on \(x_1,x_2,x_1-x_2\) give area at most \(3(2m+c)^2\).
If \(h_j=m\), neither the \(j+2\) nor the \(j+5\) bound uses \(h_j\).
These opposite sides give width at most \(4n+2c\), while the \(j,j+3\) width is at most \(4m+2c\).
The coordinate determinant has absolute value one, so the product bounds area even when the maximizing index changes or there are ties.
Every \(h_i/T\) tends to zero by bounded convergence and injectivity.
Consequently the two area upper bounds divided by \(T\) give exactly the constants \(\sqrt{d/48}\) and \(d/64\) in (2).

The bounded operator \((1+Y_iY_i^*)^{-1}Y_i\) gives an affiliated unit in every space.
Five choices with finite negative logarithmic integrals would bound \(n\), forcing \(mn/T\to0\) for any fixed sixth choice.
Likewise six individual upper limits strictly below the first constant would put their maximum strictly below it.
These contradictions justify the fixed indices with their universal quantifiers over finite stacks.
In cyclic order the six letters are proportional to \(Q,X_3^{-1},P,Q^{-1},X_3,P^{-1}\).
Inversion interchanges the two positions of a left fraction, so each ordered pair of distinct roles occurs once, and nonzero scalar multiples leave the spaces unchanged.

### Periodic application

C1960 (8) gives \(PQ=\lambda^{-6}QP=\lambda^{-3}R(X^{-1})pq\).
Thus \(e^{d/2}=\lambda^3\) gives the exact coefficient of \(Y_1\).
For \(i=0,1,2\), conjugating \(R^i(X)\) by \(g_i^{-1}\) applies \(R^{i+3}\alpha R^{-i}\), giving \(R^{i+3}(X^{-1})\).
Inverting \(Y_i\) therefore gives the asserted next three letters and \(R^i(X)=g_iY_{i+3}\) for all six indices.
For \(M=aX+bR^{-1}(X)\) the two terms in \(R^{i-2}(M)\) are
\[
 R^{i-2}(a)g_{i-2}Y_{i+1},\qquad R^{i-2}(b)g_{i-3}Y_i .
\]
The left factors are logarithmic, and the subgroup inclusion by right cosets and the automorphisms preserve the singular laws, including those of column moduli.
All six costs coincide, so (2) gives \(\sqrt{6\log\lambda/48}=\sqrt{2\log\lambda}/4\).
At scale two C1959 (B) identifies exactly this intersection, with its injective generator and all the rotated coefficients inside it.
Finally \(u=\alpha(u)X\) puts \(u,R^{-1}(u)\) in the intersection for general \(\lambda\).
Applying \(R\) to their stack and permuting the entries preserves the cost, also for several representations of the same \(X\), proving (4).

### Sources and limits

I found no missing substantive source for these deductions.
The used parts of C1962, C1191, C1959 and C1960 are covered respectively by [R1929](Yin_R_A1929_v1.md#finding), [R1142](Yin_R_A1142_v1.md#finding), [R1926](Yin_R_A1926_v1.md#finding) and [R1927](Yin_R_A1927_v1.md#finding).
I checked those interfaces and the calculations above without a fresh audit of all earlier proofs.
C1983 supplies the comparison with the earlier one-pair conclusion and the interpretation of the roles.
Its overlap estimates are unnecessary here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1987 v1 proposal](../../claims/Yin_C_A1987_v1.md#decision-initial) | Fixed proposal of 2026-12-26T18:18 UTC and its declared inputs. |
| [Finding](#finding) | [C1987 v1 statement](../../claims/Yin_C_A1987_v1.md#statement) | All hypotheses and conclusions (1)–(4), universal indices, ordinary fractions, injective stacks, largest ideal and translated numerators. |
| [Finding](#finding) | [C1987 v1 argument](../../claims/Yin_C_A1987_v1.md#argument) | Whole proof including (5)–(7), summed trace, constants, limit and quantifier arguments and the periodic application. |
| [Finding](#finding) | [C1962 v1](../../claims/Yin_C_A1962_v1.md#decision-reviewed-log-area) | Monomial product, inversion, oriented product inequality (7) and polygon bound (1) with separate fixed similarities. |
| [Finding](#finding) | [C1191 v1](../../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Entry comparison (8) for strict upper tails in summed trace, including rectangular matrices. |
| [Finding](#finding) | [C1959 v1](../../claims/Yin_C_A1959_v1.md#decision-reviewed-rotated-coefficients) | Logarithmic ring and column identities and, at scale two, the ideal (B), its generator and inclusion of the rotated coefficients. |
| [Finding](#finding) | [C1960 v1](../../claims/Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Ordinary left fractions, actions in (8), lifts, product coefficient, scalar exponent and trace under inclusion. |
| [Finding](#finding) | [C1983 v1 comparison](../../claims/Yin_C_A1983_v1.md#conclusions) | Identification of the six ordered coefficient roles and the earlier fixed-pair conclusion only. |
