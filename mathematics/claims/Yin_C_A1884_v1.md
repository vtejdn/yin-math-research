---
author: Yin
---

# A determinant inequality at the regular spectral radius of a directed walk

On every torsion-free group the critical diagonal minus an integral directed walk has nonnegative omitted logarithm when its type graph is strongly connected.
The diagonal need only dominate the spectral radius after normalization in the regular representation.
Allowing smaller complex edge weights preserves injectivity and the full lower bound when some directed cycle has nonidentity return.
For general type graphs one can allow several singular components provided none reaches another.
Already two levels of singular components can realize the full torsion-free determinant questions.

I derived this consequence of [C1883](Yin_C_A1883_v1.md#statement) on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).

## Statement

Let \(\Gamma\) be torsion-free.
Use the finite directed type graph of [C1883](Yin_C_A1883_v1.md#statement).
Each edge \(e:i\to j\) contributes \(w_e g_e\) from column \(i\) to row \(j\) in \(W\), with \(w_e\) a positive integer and \(g_e\in\Gamma\).
Let \(D\) be a positive integral diagonal and assume
\[
            r(D^{-1}W)\le1                                          \tag{1}
\]
for the operator spectral radius in the regular representation.
Use complex edge weights \(z_e\) with \(|z_e|\le w_e\) on the same labels to form \(Z\), and set \(T=D-Z\).
Write \(\ell\) for the full logarithm, \(\mathcal P\) for the logarithmic integral omitting zero, and \(\nu\) for kernel dimension, all with the summed regular trace.

Call a strongly connected component balanced if every directed cycle in it has identity label product, in order of action.
This can be checked on simple cycles.
Use brackets for principal submatrices.

* On an unbalanced component \(J\), \(T[J]\) is injective and
  \[
       \ell(T[J])\ \ge\
        \max_{\mathcal C}\ \sum_{C\in\mathcal C}\sum_{e\in C}\log w_e
        \ \ge\ 0 ,                                                  \tag{2}
  \]
  where the maximum uses vertex-disjoint simple directed cycles in \(J\) of nonidentity return.
* On a balanced component \(J\), \(T[J]\) is unitarily conjugate by diagonal group labels to a scalar matrix.
  With integral \(z_e\) its omitted logarithm is nonnegative.

Call a component singular when \(T[J]\) has nonzero kernel.
If no directed path joins two distinct singular components, then
\[
            \nu(T)=\sum_J\nu(T[J]),\qquad
            \mathcal P(T)\ge\sum_J\mathcal P(T[J]).                  \tag{3}
\]
The two kernel projections of \(T,T^*\) have entries in the division closure of \(\mathbb C\Gamma\) in the affiliated algebra, and the nullity is integral.
In particular for \(Z=W\), or for integral \(z_e\), this gives \(\mathcal P(T)\ge0\).
The conclusions under the path condition apply in particular to every strongly connected graph and to every graph with strict inequality in (1).

Conversely, even for \(D=I,\ Z=W\), the individual and uniform torsion-free questions of A0006 are equivalent to the corresponding questions on graphs satisfying (1) with just two levels of singular components.
Here each component consists of two vertices with a unit edge of identity label in each direction and all other edges go from the first level to the second.
The analogous nullity test on finitely presented torsion-free groups is equivalent to A0004.
The projection test on this graph class with complex edge weights allowed is equivalent on each fixed finitely generated torsion-free group to complete deletion in A0003.

## Argument

### Balanced components

If all simple directed cycles in a component have identity return, deleting closed subwalks inductively proves this for all closed walks.
Fix a root and a directed path to each type from the root.
Its label product \(h_i\) is independent of the path, by appending any one path back to the root.
Thus \(g_e=h_j h_i^{-1}\) for each internal edge \(i\to j\).
Diagonal conjugation by the \(h_i\) removes all labels there.
The scalar matrix has ordinary kernel dimension in the summed trace and kernel projections obtained from scalar ones by the inverse changes.
For an integral scalar matrix the product of its positive squared singular values is a positive integer by the characteristic polynomial of its Gram matrix, with one for the empty product.
This proves the balanced assertion.

### A proper balanced block cannot be critical inside a larger component

Fix a strongly connected component \(J\), and set \(K=(D^{-1}W)[J]\).
Its spectral radius is at most one by entrywise domination of powers.
Let \(I\) be a proper nonempty subset of \(J\) whose induced graph is strongly connected and balanced.
We claim that \(1-K[I]\) is invertible.

Otherwise after the diagonal changes on \(I\), the scalar nonnegative walk matrix there has eigenvalue one.
For \(0<u<1\) its inverse series at \(u\) has at least one entry tending to infinity as \(u\uparrow1\), by finiteness of the size, monotonicity and the eigenvalue.
Appending a fixed path inside \(I\) to close those walks shows that at some type \(i\) the total weight \(F(u)\) of walks from \(i\) to itself staying in \(I\), with the weights of \(uK\), tends to infinity.
Every such walk has identity return.

Take a fixed walk from \(i\) back to \(i\) leaving \(I\) once and entering it once, using strong connectivity in \(J\) and in \(I\).
Let its label be \(g\) and weight \(b(u)\), positive at \(u=1\).
Repeat \(n\) times a free internal return at \(i\) followed by the fixed walk.
Different choices give different edge sequences since the exits from \(I\) locate the fixed pieces uniquely.
In the norm convergent nonnegative series for \((1-uK)^{-1}\), the entry from \((i,1)\) to \((i,g^n)\) is at least
\[
                            (F(u)b(u))^n .
\]
For \(u<1\) close enough to one this is unbounded in \(n\), contradicting boundedness of the inverse.
This proves the claim regardless of the order of \(g\).

### Nonidentity cycles

In an unbalanced \(J\), enlarge any family from (2) to a maximal one.
This does not decrease its weight in (2).
It contains at least one cycle and every selected return has infinite order by torsion-freeness.
Every strongly connected component of the remaining induced graph is balanced, since no further disjoint cycle of nonidentity return exists.
It is a proper subset of \(J\), so its block of \(D-W\) is invertible by the preceding argument.
That block has nonnegative full logarithm by integrality and the balanced calculation.
After ordering the remaining components the matrix is triangular by blocks.
Its full logarithm is their sum by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Apply [C1883 (3)](Yin_C_A1883_v1.md#statement) on \(J\) including its boundary case.
This proves (2), and its finite lower bound on the full logarithm implies injectivity.

### Incomparable singular components

In the absence of paths between distinct singular components, order the blocks with edges pointing to earlier blocks, putting all strict descendants of singular components first, the singular components next and the remaining components last.
Indeed the descendants are closed under following edges, and each edge out of a singular component to another component reaches a descendant.
This gives
\[
             T=\begin{pmatrix}A&U&V\\0&H&W'\\0&0&C\end{pmatrix}
\]
where \(H\) is the direct sum of the singular component matrices.
The matrices \(A,C\) are units of the logarithmic ring with full logarithms equal to the sums on their diagonal blocks, by the preceding results and [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
With strict inequality in (1), every normalized complex principal walk has spectral radius less than one by absolute domination, so there is no singular component.
Omit all empty blocks.

Let \(p,q\) be the kernel projections of \(H,H^*\).
In the affiliated algebra the right kernel of \(T\) is the range module of the column
\[
                      R=(-A^{-1}Up,\ p,\ 0)^{\mathsf T},
\]
writing the three entries vertically without transposing the individual maps.
Indeed the last variable vanishes, the middle one lies in \(p\), and the first equation determines the first one.
The left kernel has the analogous column with entries \(0,q,-(C^*)^{-1}(W')^* q\).
For \(R\), the middle coordinate gives initial support \(p\), so the range projection has trace \(\mathrm t(p)\) by polar decomposition.
That projection is \(R(R^*R+I-p)^{-1}R^*\).
The same description applies on the left.
Since \(p,q\) are over the complex group ring, all these expressions lie over the division closure by [matrix inversion in C132](Yin_C_A0132_v1.md#argument).

Compress \(T\) away from \(p\) on the input and \(q\) on the output in the middle block.
After identifying the remaining middle spaces by the polar isometry of \(H\), the resulting triangular matrix has full logarithm \(\ell(A)+\mathcal P(H)+\ell(C)\).
Its rank is exactly the rank of \(T\) by the kernel calculation.
Thus its positive singular values in decreasing order are no larger than those of \(T\), by [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) applied to the two projections and padding by zero.
Integration proves (3).

### Two levels

Given a square integral matrix \(B\) of size \(s\) over the group, split its signed list as \(B=B_+-B_-\) with both \(B_\pm\) nonnegative sums of group elements.
Set
\[
             F=\begin{pmatrix} B_+&B_-\\ I&I\end{pmatrix}.
\]
Eliminating the last block gives \(B\), keeping the first variables and setting the second equal to their negatives on the kernel.
Now take \(2s\) two-site components at each level, with the indicated internal edges.
Between levels use \(F\) from source to target with each entry repeated at all four pairs of sites.
The normalized walk \(W\) has spectral radius one since its diagonal blocks are flips and the sole off-diagonal block gives at most linear norm growth of powers.
In the scalar orthonormal coordinates of constants and differences on each pair, \(I-W\) is the direct sum of \(2I\) on the differences and, ordering targets first,
\[
                     \begin{pmatrix}0&-2F\\0&0\end{pmatrix}
\]
on the constants.
Hence the nullity is \(2s+\nu(B)\), and the omitted logarithm is
\[
           4s\log2+\mathcal P(F)+\operatorname{rank}(F)\log2 .
\]
The two shears eliminating \(F\) have norms and inverse norms bounded at fixed size and coefficient sum.
Thus [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) transfers both determinant questions, including simultaneous negative divergence.
At fixed template one can use the same formal lists throughout.
The converse holds by inclusion.
The integral nullity test suffices for A0004 by [C779](Yin_C_A0779_v1.md#three-equivalent-tests), with zero padding to square as needed.

For a complex \(B\) put \(F=B\) directly between the two levels with the complex entries repeated in \(Z\), taking positive integer majorants for the individual coefficients in \(W\).
The kernel projection of the resulting \(T\) is the identity on the target constants, the kernel projection of \(B\) on the source constants and zero on differences.
Thus membership over the division closure transfers both ways, and [C137](Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors) gives the equivalence on each fixed group since zero padding only adds known projections.

## Current assessment

[Selected decision](#decision-reviewed-critical-walks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:13 |
| status | open |
| reason | The critical subgraph exclusion, the compression at singular components and the two-level tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonnegative omitted logarithm for directed walks with incomparable singular components, including the critical case, and the full tests at two levels. |
| argument | [Argument](#argument) | Exclusion of a critical balanced subgraph by repeated excursions, maximal disjoint cycles, a compression at full rank and a two-level construction. |
| dependency | [C1883](Yin_C_A1883_v1.md#decision-reviewed-directed-edges) | Cycle inequality for complex dominated weights up to the regular spectral radius boundary. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and triangular factors with finite full logarithms. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inversion over the division closure. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparison after two projections. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Bounded changes of variables for the omitted logarithm. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral rank tests for finitely presented torsion-free groups. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | All matrix kernel projections as a criterion for complete deletion. |

### Decision reviewed-critical-walks

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:16 |
| status | proved |
| reason | I accept the proof after R1847 verified the repeated excursions, the compression at equal rank, the affiliated graph formulas and the two-level reductions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonnegative omitted logarithm for directed walks with incomparable singular components, including the critical case, and the full tests at two levels. |
| argument | [Argument](#argument) | Exclusion of a critical balanced subgraph by repeated excursions, maximal disjoint cycles, a compression at full rank and a two-level construction. |
| dependency | [C1883](Yin_C_A1883_v1.md#decision-reviewed-directed-edges) | Cycle inequality for complex dominated weights up to the regular spectral radius boundary. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and triangular factors with finite full logarithms. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inversion over the division closure. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparison after two projections. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Bounded changes of variables for the omitted logarithm. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral rank tests for finitely presented torsion-free groups. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | All matrix kernel projections as a criterion for complete deletion. |
| review | [R1847](../audits/reviews/Yin_R_A1847_v1.md#finding) | Independent inspection of the full statement and argument, including the critical case and the three tests. |
