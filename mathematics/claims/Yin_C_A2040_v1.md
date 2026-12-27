---
author: Yin
---

# Sparse powers after multiplication by one commuting matrix

A fixed integral multiplier can leave just six labels even when the powers themselves have linearly growing supports and no polynomial of high degree has small support.
If the multiplier is injective and commutes with the original matrix, one sparse subsequence of the products still forces a finite list of Brown radii.
The multiplier needs no logarithmic estimate.

I obtained this result on 27 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The result extends [C2029 (15)–(16)](Yin_C_A2029_v1.md#a-left-or-right-fraction-along-a-subsequence) in the direction of arbitrary numerator heights for a fixed commuting denominator, with a different conclusion on the sign.
Here the identities are exact.

## Statement

Let \(G\) be any discrete group and \(A,X\in M_k(\mathbb CG)\) with \(AX=XA\).
Use the regular representation, the group trace summed on matrix diagonals and Brown measures of mass \(k\).
Suppose for some \(b\ge1\)
\[
                 |\operatorname{supp}(AX^{n_j})|\le b,\qquad
                            1\le n_1<n_2<\cdots .                    \tag{1}
\]
Support means distinct labels after collection over all entries.
Then \(A^{b+1}X^n\) has an expansion of the form [C2035 (2)](Yin_C_A2035_v1.md#statement).
On each residue of a common positive period \(p\) it has, for all sufficiently large \(m\), the form
\[
              A^{b+1}X^{pm+r}=\sum_i g_i^m C_i(m)
               \qquad(0\le r<p),                                    \tag{2}
\]
where the list is finite and \(C_i(m)\) has fixed finite support by inclusion, with coefficients finite sums of polynomials in \(m\) times \(\alpha^m\) for nonzero complex bases \(\alpha\).
Here \(g_i\in G\) acts by left multiplication on all rows.

Under either of the following hypotheses the same assertion holds with \(A\) in place of \(A^{b+1}\), hence \(\sup_n|\operatorname{supp}(AX^n)|<\infty\).

* \(A\) is injective.
* \(A=f(X)\) for any scalar polynomial \(f\), even without injectivity.

Assume now \(A\) is injective.
The kernels of \(X^n\) stabilize after finitely many steps.
For an expansion of \(AX^{pm}\) as above, combine equal directions after refining the period so that distinct directions never have equal powers at a common positive exponent.
The positive Brown radii of \(X\) are exactly
\[
             \{|\alpha|^{1/p}:\alpha\text{ occurs with a nonzero
                                      polynomial coefficient}\}.      \tag{3}
\]
The Brown mass at zero is the stable kernel dimension.
Each radius \(r>0\) in (3) has mass equal to the regular rank of a finite group-ring matrix \(D_r\) formed from just the coefficient rows with that radius, as in (9) below.
In particular
\[
           \ker X=\ker X^2\quad\Longrightarrow\quad
            \mathcal P_G(X)\ \ge\ \sum_{r>0}\operatorname{rk}D_r\log r
                                \ >-\infty .                          \tag{4}
\]
The sum uses the radii in (3), with an empty sum interpreted as zero.
Equality holds in the first inequality for injective \(X\).
The estimate gives finiteness for any injective integral \(X\) admitting such an \(A\), without a restriction on the support sizes of the unweighted powers.
It does not give a common lower bound independent of the expansion.

## Argument

### Passing the multiplier through the induction

Use \(Tz=zX\) on \(\mathcal A=M_k(\mathbb CG)\).
For a subgroup \(L\le G\) write \(E_L\) for the space of \(z\) admitting the expansion (2) for \(T^n z\) with all \(g_i\in L\), as in [C2035](Yin_C_A2035_v1.md#expansions-with-a-prescribed-subgroup).
Only the moving powers are required to lie in \(L\).
Right multiplication by any fixed group-ring matrix commuting with \(X\) preserves \(E_L\), by multiplication of the fixed coefficients.
Here is the form of [C2035 (10)](Yin_C_A2035_v1.md#a-finite-list-of-coefficients-modulo-the-known-rows) we need when the unweighted \(X^{n_j}\) may have large support.

Suppose \(H\le Z(L)\), \(z X^{n_j}\) has bounded support sizes, and for fixed \(v_i\in\mathcal A\)
\[
           z X^{n_j}\in E_L+\sum_{i=1}^c a_{i,j}v_i,\qquad
           a_{i,j}\in\mathbb CH,\qquad
                  \sup_{i,j}|\operatorname{supp}a_{i,j}|<\infty .      \tag{5}
\]
Then \(z\in E_L\).
To check that the weaker sparsity suffices, use only the space
\[
       \mathcal B=\{w\in\mathcal A:
                   \sup_j|\operatorname{supp}(wX^{n_j})|<\infty\}.
\]
It contains \(E_L\) and \(z\) and is closed under left group-ring multiplication, addition and \(T\), the last by multiplication by \(X\) on the right.
The \(v_i\) need not lie in \(\mathcal B\).
Use exactly the localization of \(\mathcal A/E_L\) in C2035, before applying its two implications (6).
The implication \(Tw\in E_L\Rightarrow w\in E_L\) just shifts the expansion and holds on all of \(\mathcal A\).
Thus the same localized cyclic argument applies to (5).
It uses only the bounded supports of \(a_{i,j}\) after projecting onto the cyclic space, yielding
\[
                  a\prod_l(T^{d_l}-\lambda_l h_l)z\in E_L
\]
for a non-zero-divisor \(a\in\mathbb CH\), \(d_l\ge1\), \(\lambda_l\ne0\), \(h_l\in H\).
All intermediate vectors in removing these factors belong to \(\mathcal B\).
The division by \(a\) in C2035 uses bounded support sizes of the vector's own selected iterates to separate the components of its product by \(a\).
The first-order recurrence there uses bounded support sizes of the vector's own iterates in a residue class to bound the partial sums.
These steps use no other support estimate on \(X^{n_j}\), proving (5)'s assertion.
The same reasoning applies to subsequences throughout.

Write \(AX^{n_j}=\sum_{i=1}^b g_{i,j}M_{i,j}\), padding by zeros.
Use the [finite families over a left \(G\)-set](Yin_C_A2034_v1.md#intertwiners-indexed-by-a-group-action), so \((Y_\Omega B)_p=\sum_x xY_x B_{x^{-1}p}\) when \(Y=\sum_x xY_x\).
Require the two identities
\[
                         X_\Omega B=B X,\qquad A_\Omega B=B A .
\]
Then \((AX^{n_j})_\Omega B=B A X^{n_j}\).
For infinite \(J\), \(I(p,J)\) consists of positions for which \(g_{i,j}^{-1}p\) is constant on an infinite subset.
Let \(L(p,J)\) be generated by \(g_{i,j}g_{i,l}^{-1}\) for \(i\in I(p,J)\), \(j,l\in J\).
We prove, for \(a=|I(p,J)|\),
\[
                         B_p A^{a+1}\in E_{L(p,J)} .                 \tag{6}
\]
If \(B_p=0\) this holds directly.
For \(a=0\) the identity gives \(B_p A X^{n_j}=0\) for all sufficiently late \(j\in J\), so the entire sequence is eventually zero.

Use the thinning and lifting in [C2035 (11)](Yin_C_A2035_v1.md#keeping-the-directions-inside-the-previous-subgroup).
For precision, make the values \(g_{i,j}^{-1}r\) constant or pairwise distinct and outside the support of \(B\), for each row \(r\) in that support.
Keep the constant truth pattern of \(xg_{i,j}t=yg_{l,j}u\), using outside labels in the supports of **both** \(A,X\) and the identity and inside labels from \(B_r,B_r X,B_r A\).
Finally obtain a list \(J'\) on which each pair of groups generated by the differences in the two positions, allowing identical positions, commutes elementwise or fails to commute on every infinite further subset.
These are finitely many choices as in [C2034](Yin_C_A2034_v1.md#simultaneous-extractions).

Put \(c_i=(g_{i,j}g_{i,j_0}^{-1})_{j\in J'}\) for a fixed \(j_0\in J'\).
For a fixed \(j\in J'\), separate the terms \(g_{i,j}M_{i,j}B_{g_{i,j}^{-1}r}\) of \(B_r A X^{n_j}\) at each supported row by their coordinate \(c_i\), taking zero at the other rows.
The resulting family \(D^{(j)}\) on \(\Omega\times G^{J'}\), with simultaneous conjugation in the added coordinate, satisfies both intertwining identities.
Indeed commutation of \(AX^{n_j}\) with \(A\) and \(X\) gives both identities before separation.
In each identity coincident labels have equal added coordinates by dividing the matching equalities at every index by those at \(j_0\) on the right, exactly as in [C2034 (10)](Yin_C_A2034_v1.md#an-additional-coordinate).

Write \(L=L(p,J')\).
Retain the contributing positions at \(p\) whose differences commute with all of \(L\), generating \(H\le Z(L)\) with their differences.
For every other contributing position \(i\), the entry \(D^{(j)}_{p,c_i}\) has strictly fewer recurrent positions by [C2034 (11)](Yin_C_A2034_v1.md#decrease-of-the-induction-parameter), testing against all of \(I(p,J')\) as in C2035.
Indeed a position \(l\) violating commutation would, if recurrent on the new row, have differences on an infinite sublist commuting with every component of \(c_i\).
The new subgroup is contained in \(L\) by projection.
Apply induction to obtain \(D^{(j)}_{p,c_i} A^a\in E_L\), using right multiplication by any additional powers of \(A\) needed to reach \(a\).
The test is the same at coincident coordinates.
We conclude
\[
      B_p A^{a+1}X^{n_j}
        \in E_L+
                \sum_{i\text{ retained}}(g_{i,j}g_{i,j_0}^{-1})
                       g_{i,j_0}M_{i,j} B_{q(i,p)} A^a ,
\]
where \(q(i,p)=g_{i,j}^{-1}p\) is fixed.
This is (5) after expanding the numerical matrices in matrix units.
The required support bound follows from (1) by left multiplication by \(B_p A^a\).
This proves (6) by \(L\subseteq L(p,J)\).
The one-point family \(B=I\) gives (2).

### Removing redundant factors

For polynomial \(A=f(X)\), apply [C2035 (5)–(8)](Yin_C_A2035_v1.md#partial-sums-along-cyclic-subgroups) to \(z=A\) and its iterates, using \(H=\{1\}, L=G\).
When \(f\ne0\), factor \(f(T)^b\) into first-order factors and a scalar.
All intermediate vectors lie in \(\mathcal B\) by (1), so the division argument used for (5) applies to remove the nonzero-root factors, and zero roots only require shifting the sequence.
The zero polynomial is immediate.

Suppose \(A\) is injective.
Take a residue \(r\) of (2) containing infinitely many of the \(n_j\), after refining and grouping so that distinct directions have distinct powers at every positive common exponent as in C2035.
Write \(v_m=A X^{pm+r}\), \(F=A^b\).
Then
\[
           v_m F=\sum_i g_i^m C_i(m),\qquad v_{m+1}=v_m X^p ,
\]
where the first equality holds on a tail.
The sets \(g_i^m S\) for distinct \(i\) separate for any fixed finite \(S\), since two coincidences with a fixed pair of right labels would give equal powers.
In particular
\[
                         C_i(m)X^p=g_i C_i(m+1)
                                                                        \tag{7}
\]
on a tail, by separating the right supports after one step.
At sparse times the supports of \(v_m\) have uniformly bounded cardinality.
Connect input labels \(s,t\) if \(s\operatorname{supp}F\) and \(t\operatorname{supp}F\) meet.
Within each connected component the output labels have all quotients \(u^{-1}v\) in a fixed finite set, by bounded path length and the fixed label list of \(F\).
Outputs from distinct components are disjoint.
For large \(m\), no two different summands \(g_i^m C_i(m)\) contain labels with such a quotient, by the separation just proved after enlarging \(S\).
Thus at one sufficiently late sparse time every summand is separately of the form \(Y_i F\) with \(Y_i\) over the group ring.

Right multiplication by \(F\) is injective on group-ring matrices because the injective \(F\) has dense range by finiteness.
By (7) and commutation of \(F,X\), every later \(C_i(m)\) also has a unique right quotient by \(F\) over the group ring.
On the span of these coefficient matrices the quotient map is complex-linear with image in a fixed finite-dimensional space, so preserves the required form of the coefficient sequences.
Indeed take a basis from the tail vectors and apply its coordinate functionals.
Undoing the moving translations gives (2) for \(v_m\).
Bounded shifts forward by right multiplication by \(X^l\), \(0\le l<p\), give every residue.

### The positive Brown radii

Use \(r=0\) in the expansion just obtained, retaining \(p\) and replacing the coefficient matrices by those of \(AX^{pm}\).
Use (7) on these new matrices.
Write each as
\[
                   C_i(m)=\sum_{\alpha}\alpha^m
                        \sum_{j=0}^{d_{i,\alpha}}\binom mj B_{i,\alpha,j}.
\]
Omit zero polynomials and take the last coefficient of each displayed polynomial nonzero.
The scalar sequences used here are independent even on a tail, by applying powers of the shift minus all the other bases to isolate one base and using ordinary polynomial independence.
Comparing (7), with the coefficient after the last taken as zero, gives
\[
       B_{i,\alpha,j}X^p
                  =\alpha g_i(B_{i,\alpha,j}+B_{i,\alpha,j+1}).       \tag{8}
\]
All these \(B_{i,\alpha,j}\) are over the complex group ring.
Use \(D\) for their vertical stack and put
\[
                 D_r=\text{the substack for }|\alpha|=r^p.          \tag{9}
\]
Equation (8) gives \(D X^p=Z D\) where \(Z\) is a direct sum of invertible blocks, each a scalar \(\alpha\) times a unitary \(g_i\) times a constant unipotent Jordan block.
Its Brown measure is concentrated on the corresponding circles of radii \(|\alpha|\) by [invariant-corner additivity](../audits/literature/HS07/Yin_U002.md#invariant-corners) and the spectral law of the unitaries.
This statement includes atomic measures on those circles.
Use the same notation \(Z_r\) for the corresponding part with radius \(r^p\).

If \(X^n\xi=0\) for some \(n\), (8) and invertibility of \(Z\) imply \(D\xi=0\).
Conversely if \(D\xi=0\), the expansion gives \(A X^{pm}\xi=0\) for every sufficiently large \(m\), with threshold independent of \(\xi\).
Injectivity of \(A\) now shows stabilization with eventual kernel \(\ker D\).
In the empty-stack case this proves nilpotence directly.
On the stable kernel the action of \(X\) is nilpotent.
The complementary compression of \(X^p\) has the Brown measure of the restriction of \(Z\) to the closed image of \(D\) by [C1504](Yin_C_A1504_v1.md#statement), even though the inverse of the intertwiner between its supports may be unbounded.
Consequently no further zero mass occurs.

To compute the masses let \(F=\overline{\operatorname{ran}D}\).
The projection onto each \(Z_r\)-block is the Brown projection for that circle, since the blocks are orthogonal with disjoint Brown supports.
Apply [the invariant subspace and intertwining rules of C1505](Yin_C_A1505_v1.md#statement) to inclusion of \(F\).
The Brown subspace of the restriction at a single circle lies in its corresponding block.
These finitely many subspaces span densely in \(F\), by the join rule.
Being in different orthogonal blocks, they therefore give a direct orthogonal decomposition of \(F\).
Its projection on the \(r\)-block is exactly \(\overline{\operatorname{ran}D_r}\).
Thus the mass at \(r^p\) for \(X^p\) is \(\operatorname{rk}D_r\), strictly positive for each nonempty substack.
The [Brown power formula](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals) proves (3) and (9) with the stated mass convention for \(X\).

If \(\ker X=\ker X^2\), all positive kernels are equal by iteration.
In the orthogonal splitting by \(\ker X\), write \(X=\left(\begin{smallmatrix}0&C\\0&Y\end{smallmatrix}\right)\).
The compression \(Y\) has precisely the nonzero part of the Brown measure by the zero-mass assertion and triangular additivity.
Its full determinant logarithm is the sum in (4) by the Brown formula.
On the initial space \(X^*X=Y^*Y+C^*C\ge Y^*Y\).
Taking the traces of logarithms proves (4), first adding a positive scalar to both and then decreasing it to zero.
For the comparison one can integrate the reversed resolvent inequality for the two positive invertible arguments using the integral formula for the logarithm.
Equality follows when \(X\) is injective.

### A multiplier that hides linearly many terms

Take \(G=\mathbb Z^2\) with generators \(g,h\), and set
\[
          X=\begin{pmatrix}g&1\\0&h\end{pmatrix},
                         \qquad A=(g-h)I_2 .
\]
The multiplier commutes with \(X\) and is injective by Fourier transformation.
For \(n\ge1\) the off-diagonal entry of \(X^n\) is \(\sum_{j=0}^{n-1}g^j h^{n-1-j}\).
Thus the support of \(X^n\) has \(n+2\) labels and the multiplier reduces it to at most six labels, since the off-diagonal becomes \(g^n-h^n\).
The off-diagonal contributions from distinct positive degrees are disjoint by total degree.
Every polynomial of degree \(n\ge1\) in \(X\) therefore uses at least \(n\) labels.
In particular no fixed support bound admits infinitely many independent scalar polynomials with sparse values on this matrix.

If injectivity of \(A\) is dropped, an entire summand of \(X\) can be invisible in (1), for example with \(A\) the projection onto the other diagonal block.
The assertion (2) does not give a logarithm on this invisible part.

## Current assessment

[Selected decision](#decision-reviewed-commuting-multiplier)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:49 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted powers (1)–(2), exponential expansions, stabilization, an intertwiner for the positive Brown radii, the logarithm and the triangular example. |
| argument | [Argument](#argument) | Intertwining both matrices, induction with increasing powers of the multiplier, removal of factors, primary blocks and the trace comparison. |
| dependency | [C2034](Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | The extraction and lifting argument with coincidences, including the decrease for self-pairs. |
| dependency | [C2035](Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Both recovery steps (6), the centered coefficients, the cyclic localization argument and induction on available directions. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown measure comparison for a rectangular affiliated intertwiner. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Invariant subspaces for Brown cuts and compatibility with intertwiners. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential, powers and invariant corners with trace weights. |

### Decision reviewed-commuting-multiplier

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:53 |
| status | proved |
| reason | I accept the proof after independent review, with b a positive integer counting labels. The simultaneous lift gives the stated exponent and division recovers the first multiplier in the two specified cases. The estimate uses equality of the first two kernels and gives no general sign. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted powers (1)–(2), exponential expansions, stabilization, an intertwiner for the positive Brown radii, the logarithm and the triangular example. |
| argument | [Argument](#argument) | Intertwining both matrices, induction with increasing powers of the multiplier, removal of factors, primary blocks and the trace comparison. |
| dependency | [C2034](Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | The extraction and lifting argument with coincidences, including the decrease for self-pairs. |
| dependency | [C2035](Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Both recovery steps (6), the centered coefficients, the cyclic localization argument and induction on available directions. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown measure comparison for a rectangular affiliated intertwiner. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Invariant subspaces for Brown cuts and compatibility with intertwiners. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential, powers and invariant corners with trace weights. |
| review | [R2007](../audits/reviews/Yin_R_A2007_v1.md#finding) | Full independent verification of the statement, argument, dependencies and restrictions on the logarithm. |
