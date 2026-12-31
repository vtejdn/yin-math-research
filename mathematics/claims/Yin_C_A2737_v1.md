---
author: Yin
---

# Supports over subgroups of a normal free group with a permuted basis

For A0006 v2 on S49, [C2735](Yin_C_A2735_v1.md#intersection) identifies the intersection of the regular closure with the affiliated algebra of the normal free subgroup.
To compare ranks after changing commutations we need the support after taking an expectation.
A finite join of copies as in [C2711](Yin_C_A2711_v1.md#recovering-the-support-in-k-copies) keeps the action on the free basis.

## Statement

### A finite join

Let \(F\) be free on a nonempty basis \(I\) and let \(Q\) act by permutations of \(I^\pm\) respecting inverses.
Take \(\Gamma=F\rtimes Q\).
Use the notation \(M_J,U_J,D_J,R_J\) of C2735 for group von Neumann algebra, affiliated algebra, division closure and actual star-regular closure of \(\mathbb C J\) in the affiliated algebra.
Use left convolution, regular probability trace summed over the matrix diagonals, and \(s\) for the support of a positive operator.
Write \(E_L\) for trace preserving subgroup expectation, also on matrices.

Let \(P\) be a projection of size \(k\ge1\) over \(R_\Gamma\).
For \(j\ge1\), in the amalgam \(\Omega_j=*_{F,\,1\le i\le j}\Gamma_i\) of \(j\) copies of \(\Gamma\), set \(Z_j=\bigvee_{i=1}^j P_i\), the join of the copies of \(P\).
Take \(Z_0=0\).
Suppose that, for some \(m\ge1\),
\[
                             \mathrm t(Z_m)=\mathrm t(Z_{m+1}).         \tag{1}
\]
It suffices for (1) at \(m=kd\) that the traces of these joins through \(kd+1\) all lie in \(d^{-1}\mathbb Z\), for a positive integer \(d\).
In particular \(m=k\) works if all complex group-ring matrices on \(\Omega_{k+1}\) have integer ranks.

Then
\[
        s(E_F P)=Z_m\in M_k(D_F),\qquad
        s(E_L P)\in M_k(D_L)\quad\text{for every }L\le F.                \tag{2}
\]
If \(P=\pi_{\overline{\operatorname{ran}(C\pi_{\ker A})}}\) with \(A\) a group-ring matrix and \(C\) constant as in [C2735](Yin_C_A2735_v1.md#number-of-letters), put \(h=8m l(A)\).
There is a subset \(I_0\subseteq I\) of size at most \(h\) such that **simultaneously** for all \(L\le F\),
\[
                  s(E_L P)\in M_k(D_{L\cap F(I_0)}).                    \tag{3}
\]
The support for \(F\) itself is determined by its complex coefficients through length \(4h^2\) in \(I_0\).
Here \(F(I_0)\) denotes the subgroup on that subset.
The count concerns the number of active basis letters, without a bound on their positions in any orbit of \(Q\).

### Multiplication

If (1) holds for each matrix projection over \(R_\Gamma\) with some \(m\) allowed to depend on the projection, then multiplication induces injections
\[
                    R_\Gamma\otimes_{D_L}U_L\longrightarrow U_\Gamma
                                 \qquad(L\le F).                       \tag{4}
\]
In particular this holds when \(Q\) is torsion-free and complex strong Atiyah holds for every torsion-free group.
The argument uses only the specified joins.

## Argument

### Recovering the join

The amalgam \(\Omega_j\) is \(F\rtimes (*_{i=1}^j Q_i)\), with each copy acting as prescribed.
The generator maps both ways preserve the common \(F\), the \(Q_i\) and their conjugation relations, and are inverse.
In particular the basis is still permuted up to inversion.
The amalgams are nested by normal form and the group traces are preserved.
If \(Q\) is torsion-free, the free product of the copies is torsion-free by cyclic reduction, so \(\Omega_j\) is torsion-free.

Each \(Z_j\) is a projection over \(R_{\Omega_j}\), being the support of \(\sum_i P_i\), with subgroup inclusion preserving all relative inverses.
If complex group-ring ranks are integers in \(\Omega_{k+1}\), this applies also to the traces of projections over its regular closure.
Indeed realize the projection as the closed range of a coordinate selection on a polynomial kernel by C2735.
Its trace is the nullity of the polynomial system minus the nullity after adjoining the selecting rows.
The same reasoning applies to the smaller amalgams by inclusion.

Under the stated denominator condition there must be equal consecutive ranks somewhere among the joins from \(0\) through \(kd+1\), since they lie between zero and \(k\).
For any equality at \(j,j+1\), faithfulness gives equality of the nested projections.
If \(j=0\), \(P=0\) suffices for all assertions about the joins.
Otherwise the join of the first \(j+1\) projections agrees with that omitting any one copy by permutation of the factors.
It belongs to the algebra over the intersection of the subamalgams obtained by those omissions.
The intersection is \(F\), since in the quotient free product a nonidentity reduced word uses at least one factor.
Subgroup algebras intersect in the algebra of the intersection by Fourier coefficients.

For any projection \(P\), \(s(E_F P)\) is the smallest projection over \(M_F\) dominating \(P\).
Indeed testing the complementary projection against \(P\) in trace is the same as testing against \(E_F P\), and zero trace of the positive compression means orthogonality of the supports.
Every copy therefore lies under the same \(s(E_F P)\).
The join over \(M_F\) just obtained dominates the first copy and lies below that support, hence equals it.
All later joins are unchanged, proving the sufficiency for (1) and the equality in (2).

### Computing the smaller supports

We have \(Z_m\in M_k(R_{\Omega_m}\cap U_F)\), so (1) of C2735 puts it over \(D_F\).
More precisely use the block diagonal \(A'\) of the \(m\) copies of \(A\), followed on its kernel by the row of blocks \(C'=[C\ \cdots\ C]\).
The joint closed range is the closed sum of the \(m\) ranges, with projection \(Z_m\).
The free length in each copy is unchanged in the semidirect product, so \(l(A')=m l(A)\).
Now (3) and the reconstruction statement of C2735 give \(I_0\) and the length bound for \(Z_m\), including the case of a constant matrix with empty \(I_0\).

For every \(L\le F\), the least majorant argument gives
\[
                           s(E_L P)=s(E_L Z_m).
\]
Indeed every projection over \(M_L\) above \(P\) is above \(Z_m\) and conversely.
Since \(Z_m\) is supported on \(F(I_0)\), its expectation here equals that onto \(L\cap F(I_0)\) computed inside \(F(I_0)\).
This free group is locally indicable, and \(Z_m\) has entries in its regular closure by the reconstruction.
Use [C1596, part 2](Yin_C_A1596_v1.md#statement) with trivial normal subgroup, coefficient field \(\mathbb C\), nilpotence bound one and \(X=Z_m\), which is its own range projection.
It gives the required support over the regular closure of \(L\cap F(I_0)\).
For a subgroup of a free group this is the division ring \(D_{L\cap F(I_0)}\), since the subgroup is free by its [action on the Cayley tree](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) and [C398, part 4](Yin_C_A0398_v1.md#conclusions) applies to a graph of trivial groups.
Here the edge support condition is automatic over the scalar field.
For the trivial subgroup the conclusion holds directly.
This proves (3) and the remaining inclusion in (2).

### Eliminating a tensor relation

For (4), \(D_L\) is a division ring by the same free group argument.
Use right cosets to regard \(R_\Gamma\) as a right vector space over it.
Write a proposed kernel element of (4) as
\[
                            \sum_{j=1}^n a_j\otimes u_j
\]
with \(a_j\) right independent over \(D_L\), by choosing a basis for their finite-dimensional span.
Thus \(a u=0\) on affiliated columns, where \(a\) is the row of the \(a_j\) and \(u\) the column of the \(u_j\in U_L\).
Let \(P\) be the initial support of \(a\), a projection over \(R_\Gamma\) by regularity.
Then \(P u=0\), so the range projection of \(u\), which is over \(M_L\), is orthogonal to \(P\).
By the least majorant property this projection is under \(I-s(E_L P)\).
If this difference were nonzero, a nonzero column in it would be over \(D_L\) by (2) and would be annihilated by \(a\).
That contradicts right independence, so \(u=0\) and (4) follows.

## Current assessment

[Selected decision](#decision-reviewed-free-supports)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite join hypothesis, descent of all subgroup supports, active basis count and multiplication on the affiliated tensor product. |
| argument | [Argument](#argument) | Normal semidirect amalgams, least majorants, reconstruction over a free subgroup and a projected right relation. |
| dependency | [C2735](Yin_C_A2735_v1.md#decision-reviewed-permuted-basis) | Regular closure descent and the numerical bounds from a presentation of a projection. |
| dependency | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Finite stabilization through a common support, using the argument with equality of successive joins. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Part 2 on support computation for a subgroup of a locally indicable group. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Part 4 on free groups, including the division ring conclusion. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms and freeness from free action on a tree. |

### Decision reviewed-free-supports

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:12 |
| status | proved |
| reason | The independent review verifies the finite stabilization condition and the descent through the common free subgroup. The same active alphabet suffices for all smaller subgroup supports and the tensor statement allows separate stabilization indices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite join hypothesis, descent of all subgroup supports, active basis count and multiplication on the affiliated tensor product. |
| argument | [Argument](#argument) | Normal semidirect amalgams, least majorants, reconstruction over a free subgroup and a projected right relation. |
| dependency | [C2735](Yin_C_A2735_v1.md#decision-reviewed-permuted-basis) | Regular closure descent and the numerical bounds from a presentation of a projection. |
| dependency | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Finite stabilization through a common support, using the argument with equality of successive joins. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Part 2 on support computation for a subgroup of a locally indicable group. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Part 4 on free groups, including the division ring conclusion. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms and freeness from free action on a tree. |
| review | [R2722](../audits/reviews/Yin_R_A2722_v1.md#finding) | Full independent review including the integer-rank specialization and the active alphabet bound. |
