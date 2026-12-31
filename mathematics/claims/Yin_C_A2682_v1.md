---
author: Yin
---

# A Fourier estimate for small singular spaces at distinct cosets

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), a test with many input columns can put only a small fraction of the regular trace on the proposed small space.
We show that this fraction can be bounded below by a positive constant when the off-diagonal entries of its projection are sufficiently spread among Fourier coefficients.
The independent coordinates of [C2575](Yin_C_A2575_v1.md#the-full-section) permit this estimate without a hypothesis on closed paths, any output equations or any bound on the diameter of the output.

## Statement

### A compression estimate

Let \(H\le G\) be discrete groups, and let \(W=(w_x)_{x\in F}\) be a row of group elements in distinct left \(H\)-cosets, with \(N=|F|\ge1\).
Form the sets
\[
                            L_{xy}=w_x H w_y^{-1}.
\]
Suppose at most \(a\) members can be marked in each \(L_{xy}\), \(x\ne y\), so that each group element other than the identity occurs unmarked at most \(b\) times among **all** the sets.
Allow no marks on the diagonal, and take \(a,b\) nonnegative integers.

Use left convolution, regular probability traces \(\tau\), their sum \(\mathrm t\) on matrix diagonals and \(\|U\|_2^2=\mathrm t(U^*U)\).
For a projection \(R\in M_N(\mathcal N(H))\) set
\[
       D=\mathrm t R>0,\qquad
       M(R)=\sum_{x\ne y}\sup_{h\in H}
                    |\tau_H(h^{-1}R_{xy})|^2 .
\]
Then \(\|W R\|_2^2=D\).
For every scalar projection \(Q\in\mathcal N(G)\) of trace \(q\),
\[
             \|Q W R\|_2^2\le
                 qD+\sqrt{q(1-q)}\,\big(\sqrt{a N M(R)}+\sqrt{bD}\big).
                                                                         \tag{1}
\]
For \(G=H_0^P\rtimes P\) with the regular shift on the factors of the unrestricted direct product, \(H=(H_0)_e\) and distinct projections of the \(w_x\) in \(P\), one can take \(a=b=1\).

### Promotion from shrinking thresholds

Suppose such data vary along a sequence, with \(G\) torsion-free and \(Y\in\mathbb ZG\) a nonzero scalar of uniformly bounded coefficient sum in absolute value.
Allow the groups and labels to change.
For \(s>0\) put \(Q=\mathbf1_{[0,s]}(|Y|)\), including the possible kernel, and
\[
             \epsilon=\frac{\|Y W R\|_2^2}{s^2 D},\qquad
             B=\sqrt{a N M(R)}/D+\sqrt{b/D}.
\]
Then
\[
                        1-\epsilon\le q+B\sqrt{q(1-q)} .             \tag{2}
\]
If \(s\to0\), \(\epsilon\to0\) and \(B\) stays bounded, there is a torsion-free group with a nonzero integral scalar having nonzero kernel.
Consequently by [C1114](Yin_C_A1114_v1.md#statement) there is a fixed injective integral matrix on a finitely generated torsion-free group with omitted logarithm \(-\infty\).
If \(B\to0\), the indicated sequence is impossible even without the torsion-free assumption.
These are conditional tests on columns, and neither produces an unconditional counterexample.

### A family testing the estimate

Suppose \(H\) contains free generators \(g_1,g_2\) of a free subgroup.
Take
\[
          U=\operatorname{diag}(g_1,g_2)\,
             \frac15\begin{pmatrix}3&4\\4&-3\end{pmatrix}.
\]
For \(d,r\ge1\), write \(D=2r,\ N=dD\), and stack \(I_r\otimes U^j\) for \(0\le j<d\), multiplying the stack by \(d^{-1/2}\) to form a column matrix \(V\).
Then \(V^*V=I_D\) and
\[
                       M(VV^*)\le C D/d                              \tag{3}
\]
for an absolute constant \(C\).
In particular, at independent coordinates, \(\|Y W V\|_2^2/D\to0\) alone for nonzero integral scalars of bounded coefficient sum would imply the individual counterexample.
It is enough that a proposed family of columns differs from this one by \(o(\sqrt D)\) in summed trace Hilbert norm, allowing extra rows of zeros for \(V\) and extra distinct representatives for the proposed columns.
The estimate needs no particular rate in \(d\).
For comparison, when \(D/N\to0\), a dimension bound of \(D/N\) on its own would give no positive limiting mass.

## Argument

### Counting repeated coefficients

Write \(E_H\) for restriction of Fourier coefficients to \(H\), the trace preserving conditional expectation.
It is the compression to the subgroup on the regular representation, as follows on group elements and then by normality.
Use it entrywise and put \(T=E_H(W^* Q W)\).
Since \(0\le Q\le I\) and \(E_H(W^* W)=I_N\) by the distinct left cosets, \(T\) is a positive contraction.
Every diagonal entry has trace \(q\), and
\[
                  \|Q W R\|_2^2=\mathrm t(R T R)=\mathrm t(T R)
\]
by the bimodule property and traciality.
Using \(Q=I\) gives the first identity on the norm of \(W R\).
Moreover
\[
                    \|T-qI_N\|_2^2
                      =\mathrm t(T^2)-Nq^2\le N q(1-q) .
\]
The coefficient of \(T_{xy}\) at \(h\) is the coefficient of \(Q\) at \(w_x h w_y^{-1}\).
Removing \(qI_N\) deletes precisely the identity coefficients of \(Q\) in this array.
The squared sum of the remaining coefficients in the unmarked positions is at most \(b q(1-q)\) by the multiplicity assumption and \(\|Q-qI\|_2^2=q(1-q)\).
In the marked positions the sum of squared coefficients of \(R\) is at most \(a M(R)\).
Apply Cauchy–Schwarz separately in the two sets of positions, using \(\|R\|_2^2=D\) for the unmarked comparison.
This proves (1).

For the independent coordinates, fix a displacement \(p\in P\) and consider all the sets \(L_{xy}\) projecting to \(p\).
Writing \(p_x\) for the projection of \(w_x\), they have \(p_x p_y^{-1}=p\).
Thus the first indices \(x\) are different.
Identify the fiber with \(H_0^P\) by removing \(p\) on the right.
Each set now consists of the points varying freely in just coordinate \(p_x\), since \(w_x H w_x^{-1}\) is that coordinate group.
The incidence graph of sets and points is a forest.
In a simple cycle each successive pair of points at a set differs in its specified coordinate, and no other set on the cycle could change that coordinate back.
This argument uses distinct coordinates and applies without commutativity inside a coordinate group.

For \(p\ne1\) root every component at a point and mark at each set its parent point.
Each point is incident to at most one set at which it is unmarked, namely its own parent if present.
For \(p=1\) the only sets are the diagonal coordinate groups, intersecting only at the identity, so use no marks there.
This proves the assertion with \(a=b=1\).

### From mass to a kernel

Spectral calculus gives \(\|(1-Q)W R\|_2^2\le\epsilon D\), proving (2).
For any subsequential limits \(q_*,B_*\) with finite \(B_*\) and \(\epsilon\to0\), (2) gives
\[
                             q_*\ge \frac1{1+B_*^2}
\]
by squaring if \(q_*<1\).
In particular bounded \(B\) forces nonvanishing mass.
When \(B\to0\) this would give \(q\to1\), whereas
\[
               1\le\tau(Y^*Y)\le s^2 q+\|Y\|_{\ell^1}^2(1-q)
\]
by integrality and nonvanishing, a contradiction.

When \(G\) is torsion-free with bounded \(B\), keep a subsequence with \(q\) convergent.
Pass to the subgroups generated by the collected support of \(Y\), with no change of law by right cosets.
Fix the number of terms and their nonzero integer coefficients on a further subsequence.
By diagonal extraction every word in these labels and their inverses has eventually constant triviality.
The free group on these slots modulo the eventually trivial words is torsion-free since a power being eventually trivial forces the word to be eventually trivial.
The limiting scalar \(Y_*\) is nonzero since the different labels stay distinct.
Every moment of the Gram converges by finite expansion, hence the singular measures converge weakly on a common compact interval by polynomial approximation.
For every fixed \(t>0\), the limiting mass of the closed interval \([0,t]\) is at least the limit of \(q\) because \(s\to0\).
Taking \(t\downarrow0\) proves the positive kernel claim.
Its dimension is strictly below one by faithfulness, giving the stated application of C1114.

### The unitary example

The two-by-two matrix \(U\) is unitary.
For \(j\ge1\) each entry of \(U^j\) has Fourier coefficients of modulus at most \((4/5)^j\).
Indeed a path with fixed last column has group word recording all its preceding row indices in order.
These positive words on the free generators are distinct, and each numerical factor has modulus at most \(4/5\).
Negative powers give the same estimate with absolute exponent by taking adjoints.
The stack is isometric and its projection has block \((i,j)\) equal to \(d^{-1}I_r\otimes U^{i-j}\).
The diagonal blocks have no off-diagonal entries.
In the sum \(M\), at each pair of different layers only \(2D\) entries can be nonzero.
Thus
\[
                 M(VV^*)\le
                    \frac{4D}{d^2}\sum_{a=1}^{d-1}(d-a)(4/5)^{2a}
                        \le C D/d ,
\]
as asserted.
For \(R=VV^*\) we have \(\|Y W R\|_2^2=\|Y W V\|_2^2\).
A sequence with this quantity divided by \(D\) tending to zero admits \(s\to0\) with \(\epsilon\to0\), for example the fourth root of that ratio plus the reciprocal sequence index.
Use (2) with bounded \(B\) by (3).

Finally for a difference \(Z\) of column matrices over \(\mathcal N(H)\) on the enlarged list of distinct cosets we have \(\|W Z\|_2^2=\|Z\|_2^2\) by the same conditional expectation.
The uniform norm bound on \(Y\) transfers the stated small output to the padded stack, where the unused representatives can be dropped before applying (3).

## Current assessment

[Selected decision](#decision-reviewed-compression)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:50 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A trace comparison through maximal Fourier coefficients of a projection, promotion to a positive limiting atom and a family of sparse unitary gates. |
| argument | [Argument](#argument) | Marking incidences of coordinate cosets, two trace Hilbert estimates, passage to a marked limit and path coefficients of powers on a free subgroup. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence if complex strong Atiyah fails. |
| support | [C2575](Yin_C_A2575_v1.md#decision-reviewed-independent-outputs) | Comparison with the independent-coordinate setting, now without a flatness hypothesis. |

### Decision reviewed-compression

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:55 |
| status | proved |
| reason | The independent coordinate sets form a forest in each displacement. Centering at the identity and counting the discarded coefficients separately gives the estimate. The isolated review checked the promotion assuming torsion-freeness and uniformly bounded nonzero integral scalars, including the unitary example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A trace comparison through maximal Fourier coefficients of a projection, promotion to a positive limiting atom and a family of sparse unitary gates. |
| argument | [Argument](#argument) | Marking incidences of coordinate cosets, two trace Hilbert estimates, passage to a marked limit and path coefficients of powers on a free subgroup. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence if complex strong Atiyah fails. |
| support | [C2575](Yin_C_A2575_v1.md#decision-reviewed-independent-outputs) | Comparison with the independent-coordinate setting, now without a flatness hypothesis. |
| review | [R2665](../audits/reviews/Yin_R_A2665_v1.md#finding) | Independent review of both traces, marking, the limiting scalar kernel argument and the hypotheses of the unitary application. |
