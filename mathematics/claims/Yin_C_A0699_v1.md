---
author: Yin
---

# Three copies recover a rank limit on a subgroup

The delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The purpose is to use a function on a cyclic subgroup an unbounded number of times in finite systems without accumulating errors from approximation in rank.
The only discreteness required concerns projections supported on the subgroup.
The traces of projections over the ambient groups may have no common denominator.

## Statement

Let \(H\le G\) be discrete groups and set
\[
           \Gamma_j=*_{H,\,1\le i\le j}G_i,\qquad
           \Gamma_\infty=*_{H,\,i\ge1}G_i ,
\]
where the copies use the given embedding of \(H\).
Use the group von Neumann algebra \(M_J\), its affiliated algebra \(U_J\), left convolution and the group trace summed on matrix diagonals as \(\operatorname{tr}\).
Write \(\operatorname{rk}\) for the trace of the range projection.
For a conjugation-stable subfield \(K\subseteq\mathbb C\), let \(R_K(J)\) be the actual \(*\)-regular closure of \(KJ\) in \(U_J\) and \(E_K(J)\) its rank closure as in [C417](Yin_C_A0417_v1.md#operations-and-limits).

Assume that for some \(\gamma>0\), every nonzero matrix projection over
\[
                         E_{\mathbb C}(\Gamma_\infty)\cap U_H         \tag{1}
\]
has trace at least \(\gamma\).
Then the following assertions hold.

1. For a matrix projection \(P\) over \(E_{\mathbb C}(G)\cap U_H\), let \(D\) be a projection of the same size over \(R_K(G)\) with \(\operatorname{rk}(D-P)\le\gamma/3\).
   The three copies of \(D\) in \(\Gamma_3\) satisfy
   \[
                         P=(D_1\wedge D_2)\vee(D_2\wedge D_3)
                                            \vee(D_3\wedge D_1).    \tag{2}
   \]
   The constant \(1/3\) is optimal for this formula on projections.
2. In all finite matrix sizes,
   \[
               E_K(G)\cap U_H\ \subseteq\ R_K(\Gamma_3)\cap U_H,
               \qquad
               E_K(\Gamma_\infty)\cap U_H=R_K(\Gamma_\infty)\cap U_H.
                                                                        \tag{3}
   \]
   For the first inclusion one approximation over \(R_K(G)\) within \(\gamma/3\) in rank suffices even for an input over \(E_{\mathbb C}(G)\cap U_H\).
3. For every matrix projection \(A\) over \(R_K(G)\), the support \(V=s(\mathbb E_H A)\) of the entrywise trace-preserving expectation belongs to \(R_K(\Gamma_n)\) in the same matrix size for some finite \(n\).
   In fact it is the join of the first \(n\) copies of \(A\).
   The [exact criterion below](#how-many-copies-recover-an-expected-support) gives \(n=\lceil \operatorname{tr}V/\operatorname{tr}A\rceil\) when \(\operatorname{tr}V=\gamma\).

Under individual determinant class throughout all groups, the hypothesis holds with \(\gamma=1\) for every torsion-free abelian \(H\), including every infinite cyclic \(H\).
It also holds with \(\gamma=1/s\) if \(H\) contains a torsion-free abelian subgroup of finite index \(s\).
The same deductions hold under individual determinant class just for torsion-free groups if \(G\) is torsion-free.
In both cases the weaker spectral condition [C694, (8)](Yin_C_A0694_v1.md#statement) on the respective class suffices.
No failure of strong Atiyah is required.

The first inclusion in (3) does not give membership in \(R_K(G)\) itself or identify the resulting field on an infinite cyclic subgroup with its rational function field.
The finite joins in part 3 extend the [argument of C377 v7](Yin_C_A0377_v7.md#recovering-the-support-of-an-edge-expectation-in-a-larger-graph), which used discreteness on the whole larger group.
There is no uniform bound for \(n\) here in terms of just \(\gamma\) and matrix size.

## Argument

### A dimension bound for disjoint lists

We use subgroup inclusions with the same traces, ranks and relative inverses by right coset decomposition.
The [rank continuity and projection lattice facts of C417](Yin_C_A0417_v1.md#operations-and-limits) apply equally over \(K\), since finite matrix relative inverses, supports and finite joins and meets have the same constructions.
In particular arbitrary joins of projections in a fixed matrix size over a rank closure remain there by taking the rank limit of finite joins.

If \(B\) is a projection over \(E_{\mathbb C}(\Gamma_j)\) for some finite \(j\), then
\[
                      s(\mathbb E_H B)\ \text{is over (1)}.         \tag{4}
\]
Indeed use countably many disjoint lists of size \(j\), including the original one, and take the join of the copies of \(B\).
As in [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup), this join is invariant under permutations of the lists and hence supported on \(H\) by square summability of its Fourier coefficients.
The group normal form gives infinite permutation orbits off \(H\), since a reduced word with a letter outside \(H\) can be moved to disjoint lists whose subgroups meet just in \(H\).
A projection over \(M_H\) dominates \(B\) if and only if it dominates \(s(\mathbb E_H B)\), by faithfulness applied to compression to its complement.
It then dominates every copy as well, so the join is precisely that support.
This argument needs no commutativity of \(H\).

Let \(A_1,A_2\) be two matrix projections over the respective complex rank closures for two disjoint finite lists.
If
\[
                           \operatorname{tr}A_1+\operatorname{tr}A_2
                                                   \le\gamma ,
\]
then \(A_1\wedge A_2=0\).
Indeed the subgroups form their free product over \(H\).
With \(B=A_1\wedge A_2\) and \(Q=s(\mathbb E_H B)\), the [two-row identity of C7 v13, (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) on \(1-A_i\) gives
\[
               \operatorname{tr}B=\operatorname{tr}(A_1\wedge Q)
                            +\operatorname{tr}(A_2\wedge Q)-\operatorname{tr}Q .
                                                                        \tag{5}
\]
If \(B\ne0\), then (4) gives \(\operatorname{tr}Q\ge\gamma\), and (5) gives \(\operatorname{tr}B\le0\), impossible.
In particular a family of projections over disjoint finite lists with total trace at most \(\gamma\) has join of trace equal to the sum.
Apply the two-projection assertion inductively with the previous join and the next projection, using the projection dimension formula.

### The formula with three copies

Write \(F_i=P-(P\wedge D_i)\) and let \(L_i\) be the left support of \((1-P)D_i\).
Here \(P\) belongs to the complex rank closure of each individual copy of \(G\), since it is in that of \(G\) and is supported on \(H\).
Thus \(F_i,L_i\) are projections over those individual closures, and
\[
                 \operatorname{tr}F_i+\operatorname{tr}L_i
                   =\operatorname{tr}P+\operatorname{tr}D_i
                          -2\operatorname{tr}(P\wedge D_i)
                   =\operatorname{rk}(P-D_i)\le\gamma/3 .
\]
The first equality uses the kernel of \(1-P\) on \(D_i\), and the second is the [projection distance identity of C417](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace).

For \(i\ne j\), \(L_i\wedge L_j=0\) by (5).
Applying \(1-P\) to any vector in the intersection of \(D_i,D_j\) therefore gives zero.
Consequently
\[
                         D_i\wedge D_j=P-(F_i\vee F_j).
\]
The three \(F_i\) have join of trace equal to the sum by the same dimension bound.
Hence \((F_1\vee F_2)\wedge(F_2\vee F_3)=F_2\) by inclusion and the dimension formula.
Intersecting further with \(F_3\vee F_1\) gives zero.
Taking complements inside \(P\) proves (2).
The argument only needs \(\operatorname{tr}F_i\le\gamma/3\) and \(\operatorname{tr}L_i\le\gamma/2\) separately.

To see sharpness, take \(H=\{1\}\), \(\gamma=1\), \(G\) a finite cyclic group and \(K=\mathbb C\).
The hypothesis holds since the matrices over (1) are scalar matrices.
Let \(P=1\) and \(D\) be the sum of character projections of trace in total \(1-\delta\), where \(1/3<\delta<1/2\) is rational with denominator dividing the group order.
Two different copies of \(1-D\) have zero meet by (5).
Thus each \(D_i\wedge D_j\) has trace \(1-2\delta\), and the right side of (2) has trace at most \(3(1-2\delta)<1\).
We can take \(\delta\) arbitrarily close to \(1/3\).

For an affiliated matrix \(f\) of size \(a\) by \(b\), use the graph projection given by the left support of the vertical stack of \(I_b\) and \(f\).
The rank distance of two such projections is twice the rank of the difference of the matrices.
Indeed each graph has trace \(b\), and their meet has trace \(b-\operatorname{rk}(f-g)\) by projection of the intersection of the affiliated graphs to its input, with image exactly \(\ker(f-g)\).
The affiliated graph description is the one in [C516, (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
Both \(\operatorname{tr}F_i\) and \(\operatorname{tr}L_i\) for two graphs therefore equal \(\operatorname{rk}(f-g)\), so any approximation as in part 2 gives a graph \(D\) satisfying the separate bounds for (2).
The resulting graph projection of \(f\) belongs to the actual regular closure over \(K\) of \(\Gamma_3\) by finite meets and joins.
Its upper left and lower left blocks are \((I_b+f^*f)^{-1}\) and \(f(I_b+f^*f)^{-1}\), so multiplication of the second by the inverse of the first recovers \(f\).
This gives the first assertion of (3).
For the second, a finite approximation to \(f\in E_K(\Gamma_\infty)\cap U_H\) uses only a finite list.
Use three disjoint copies of this list inside \(\Gamma_\infty\).
The projection of \(f\) itself is now only known over \(E_K(\Gamma_\infty)\).
For the dimension argument, partition the countable set of copy indices into three infinite lists containing the three finite lists.
Each infinite list gives a rank closure containing the graph, by relabeling the original countable family of copies and fixing \(H\).
Formula (4) also holds for \(B\) over \(E_{\mathbb C}(\Gamma_\infty)\), since the amalgam of countably many copies of \(\Gamma_\infty\) over \(H\) is again \(\Gamma_\infty\) after relabeling and the relabeling fixes \(H\).
Thus the dimension bound applies to the infinite lists, giving (2) inside \(\Gamma_\infty\) and proving (3).

One can also work in \(G*_{H}(H\times\langle u\rangle)\) with an infinite cyclic generator \(u\).
The conjugates \(u^j G u^{-j}\) for nonnegative integers \(j\) generate a copy of \(\Gamma_\infty\) over \(H\), since a reduced word in different successive copies has nonzero powers of \(u\) between its letters outside \(H\).
This gives a single finitely generated extension for finitely generated \(G\).

### How many copies recover an expected support

For \(A,V\) in part 3, write \(A_i\) for the copies and \(J_n=\bigvee_{i\le n} A_i\).
By (4), \(V\) is over (1) and \(J_n\uparrow V\).
If \(A=0\) the assertion is immediate.
Otherwise
\[
  J_n=V\quad\Longleftrightarrow\quad
      n\ \ge\
       \sup_{\substack{0\ne U\le V\\U\ \text{a projection over (1)}}}
                   \frac{\operatorname{tr}U}{\operatorname{rk}(A U)}. \tag{6}
\]
The right hand side is finite.
For a nonzero \(U\le V\) over \(M_H\), \(A U\ne0\) since \(A U=0\) would give \(U\mathbb E_H(A)U=0\) and \(U\le 1-V\).

Indeed if \(J_n=V\), stacking the \(A_i\) on \(U\) gives full rank \(\operatorname{tr}U\) there.
Each row block has rank \(\operatorname{rk}(A U)\) by permutation of the copies.
This proves necessity.
Conversely take \(B_n=V-J_n\), and \(Q_n=s(\mathbb E_H B_n)\le V\).
The preceding countable version of (4) puts \(Q_n\) over (1).
The rows \(L_i=1-V+A_i\) for \(1\le i\le n\) have common kernel \(B_n\), and
\[
                         \operatorname{tr}B_n
                              =\operatorname{tr}Q_n-n\operatorname{rk}(A Q_n).
                                                                        \tag{7}
\]
Indeed the restricted rows \(L_i Q_n=A_i Q_n\) have common kernel \(1-Q_n+B_n\) with full expected support, since \(B_n\le Q_n\).
Any sublist has common kernel containing this one, hence also with full expected support.
On joining two disjoint sublists apply [C7 v13, (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) to their two stacked matrices with expected support the identity.
Thus their ranks add, since the two groups are free over \(H\).
Induction gives (7).
If \(B_n\ne0\), then \(Q_n\) is an admissible nonzero \(U\) in (6) with ratio strictly above \(n\), proving sufficiency.

To see finiteness, choose \(m\) with \(\operatorname{tr}(V-J_m)\le\gamma/2\) by normality.
Two disjoint lists of \(m\) copies have defects with zero meet by (5), using two disjoint infinite lists containing them so that the common \(V\) is available in both rank closures.
Thus \(J_{2m}=V\).
If \(\operatorname{tr}V=\gamma\), the only nonzero \(U\) in (6) is \(V\) itself, since \(V-U\) has trace below \(\gamma\).
In particular with \(H\) trivial, \(G\) cyclic of order \(a\), \(A\) its averaging projection and \(\gamma=1\), exactly \(a\) copies are needed.

### The gap on a virtually abelian subgroup

Assume the spectral condition [C694, (8)](Yin_C_A0694_v1.md#statement) for the selected class of groups.
Individual determinant class there implies this condition by summability of the nonincreasing dyadic positive counts.
Every amalgam used here belongs to the same class as \(G\) by the [amalgam normal form](Yin_C_A0545_v1.md#conditional-trace-of-the-meet).

First, for every torsion-free abelian subgroup \(L\le J\) in that class,
\[
                            F=E_{\mathbb C}(J)\cap U_L
                                \quad\text{is a field}.
\]
Indeed a projection in this commutative intersection commutes with every member of \(L\).
All its Fourier coefficients at nonidentity elements vanish by C694, since those elements have infinite order.
The projection is therefore constant and any nonzero member of the intersection has full support and its relative inverse there.
A matrix projection over this field has integer trace by choosing bases of image and kernel as in [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup).

Now suppose \(L\le H\) has index \(s<\infty\) and is torsion-free abelian.
Apply the field assertion with
\[
                             J=*_{L,\,j\ge1}(\Gamma_\infty)_j .
\]
Choose representatives \(h_i\) with \(H=\bigsqcup_{i=1}^s h_i L\).
For a bounded \(b\in E_{\mathbb C}(\Gamma_\infty)\cap U_H\) write
\[
                      b=\sum_i h_i b_i,\qquad
                      b_i=\mathbb E_L(h_i^{-1}b)\in M_L .
\]
This identity follows by the disjoint Fourier supports.
All \(b_i\) lie in \(F\), by the [coefficient extraction in C548](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) with the following substitution.
Take the row \(X=(h_1,\ldots,h_s,b)\).
The support \(C=s(\mathbb E_L(X^*X))\) is also \(s(\mathbb E_L(s(X^*X)))\), since a compression of a positive operator is zero exactly when that compression of its support is zero.
Thus \(C\) is over \(F\) by (4) applied to \(s(X^*X)\) with amalgamated subgroup \(L\) inside \(J\).
Writing \(w=(b_i)_i\) as a column gives
\[
                    \mathbb E_L(X^*X)=
                           \begin{pmatrix}I_s&w\\w^*&w^*w\end{pmatrix}.
\]
Its kernel is the line generated by the column with entries \(-w,1\).
Divide the last column of \(1-C\) by its last entry, which is \((1+w^*w)^{-1}\), to obtain that column over \(F\).

For a matrix projection \(P\) over (1), represent left multiplication on the \(s\) cosets by the matrices with entries
\[
                         \mathbb E_L(h_i^{-1}P_{ab}h_j).
\]
These are in \(F\) by applying the extraction to \(b=P_{ab}h_j\).
This representation is unitary on the trace Hilbert spaces by the orthogonal sum of \(h_i\ell^2(L)\), so the resulting matrix is a projection.
Its trace is \(s\operatorname{tr}P\) by traciality on each diagonal block.
The field assertion makes this an integer, proving the gap \(1/s\) in (1).

## Current assessment

[Selected decision](#decision-reviewed-three-copies)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:37 |
| status | open |
| reason | The disjoint-list dimension calculation gives an exact three-copy formula using only a trace gap over the subgroup. Its finite and infinite list versions and the fields of coefficients await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery by three copies, sharpness for projections, two inclusions for affiliated elements, recovery of the expected support and the virtually abelian case. |
| argument | [Argument](#argument) | Trace gap on the common subgroup, disjoint lists and the three-copy formula. |
| argument | [Expected support](#how-many-copies-recover-an-expected-support) | Number of copies, exact criterion and finiteness. |
| argument | [Virtually abelian case](#the-gap-on-a-virtually-abelian-subgroup) | Coefficient extraction and trace normalization without normality. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Operations over the rank closures and the [projection distance identity](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace). |
| dependency | [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Support from a countable amalgam, normal form and the trace of a projection over a field. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Identity (4) on the support of the common kernel, for two disjoint lists. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graphs as affiliated column modules. |
| dependency | [C694](Yin_C_A0694_v1.md#statement) | Fourier coefficients at infinite-order elements under (8). |
| dependency | [C548](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Last column of a kernel projection for extracting coefficients on cosets. |
| support | [C377 v7](Yin_C_A0377_v7.md#recovering-the-support-of-an-edge-expectation-in-a-larger-graph) | Comparison with the earlier gap on the ambient group. |

### Decision reviewed-three-copies

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:52 |
| status | proved |
| reason | Only the subgroup intersection in the countable amalgam needs a trace gap. Three copies correct both one-sided projection errors, and the two errors of a graph are each the operator rank error. I accept the result in the indicated overgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery by three copies, sharpness for projections, two inclusions for affiliated elements, recovery of the expected support and the virtually abelian case. |
| argument | [Argument](#argument) | Trace gap on the common subgroup, disjoint lists and the three-copy formula. |
| argument | [Expected support](#how-many-copies-recover-an-expected-support) | Number of copies, exact criterion and finiteness. |
| argument | [Virtually abelian case](#the-gap-on-a-virtually-abelian-subgroup) | Coefficient extraction and trace normalization without normality. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Operations over the rank closures and the [projection distance identity](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace). |
| dependency | [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Support from a countable amalgam, normal form and the trace of a projection over a field. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Identity (4) on the support of the common kernel, for two disjoint lists. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graphs as affiliated column modules. |
| dependency | [C694](Yin_C_A0694_v1.md#statement) | Fourier coefficients at infinite-order elements under (8). |
| dependency | [C548](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Last column of a kernel projection for extracting coefficients on cosets. |
| support | [C377 v7](Yin_C_A0377_v7.md#recovering-the-support-of-an-edge-expectation-in-a-larger-graph) | Comparison with the earlier gap on the ambient group. |
| support | [C150](Yin_C_A0150_v1.md#statement) | Earlier variational formula over all edge projections including attainment at the support in (7). The restricted test in (6) and finiteness use the additional subgroup gap. |
| review | [R650](../audits/reviews/Yin_R_A0650_v1.md#finding) | Independent review including the sharp projection threshold, the finite recovery test and the gap under the spectral hypothesis. |
