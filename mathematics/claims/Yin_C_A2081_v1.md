---
author: Yin
---

# Exact comparison from a single edge variation

For an amalgam \(G=J*_K H\) suppose \(H\ne K\) and \(J\) contains a nonabelian free group generating its free product with \(K\).
Then any two rationally presented kernels and cokernels can be compared at full rank over the **original** division closure.
In particular integer rank gives a rational kernel projection.
The analogue for a single stable letter is given below.
No centralizing word or free quotient is required.
One example has no nontrivial finite quotients and has trivial centralizer of the edge group.

I obtained the proof for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
In [C2079](Yin_C_A2079_v1.md#two-incompatible-large-projections) and [C2080](Yin_C_A2080_v1.md#application-to-the-two-kernels), the comparison uses many free generators in a quotient and has to pass to finite index.
Here all but one term of the new matrix stay fixed under a single variation.
These terms force large conditional supports for any failure of comparison.
The varying term then requires more coordinates in the edge calculation than the prescribed matrices can supply.

## Statement

### Two settings

Use countable groups and one of the following decompositions.

* \(G=J*_K H\) with \(K<H\) proper.
  Assume \(J\) contains two elements generating a free group of rank two in free product with \(K\).
* \(G\) is the HNN extension of \(J\) with stable letter \(h\) and relation \(h K' h^{-1}=K\) by a specified isomorphism \(K'\to K\) between subgroups of \(J\).
  Assume \(J\) contains two elements generating a free group of rank two in free product with \(L=\langle K,K'\rangle\).

In the first case set \(L=K\).
In either case when \(L\ne\{1\}\) it suffices to have one infinite cyclic group in free product with \(L\) inside \(J\).
We use the usual regular representation on the left, its group trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), and dimension of the range projection for rank.
Put \(M_D=\mathcal N(D)\) for a subgroup \(D\le G\), and \(U=L^0(M_G)\).
Let \(D_G,R_G\) be the actual division and star-regular closures of \(\mathbb CG\) in \(U\).
A rational matrix has entries in \(D_G\).
Use right modules of affiliated columns for kernels and images, and write \(\nu\) for nullity.

### Comparison and projection recovery

Given rational matrices \(C,B\), there exists a rational matrix \(V\) with
\[
  \operatorname{rk}\big(\pi_{\ker B^*} V \pi_{\ker C}\big)
                           =\min(\nu C,\nu B^*) .                    \tag{1}
\]
Equivalently it induces a map of maximum possible rank from \(\ker C\) to the cokernel of \(B\).
Neither of the displayed projections has to be available over the division closure to make this comparison.
A common \(V\) works on a finite list with the same input and output sizes for \(V\).

For every rational \(A\) one has
\[
        \pi_{\ker A}\ \text{rational}\quad\Longleftrightarrow\quad
           [-\operatorname{rk} A]\in\mathcal S_G ,                  \tag{2}
\]
where \(\mathcal S_G\) is the monoid of residues modulo \(\mathbb Z\) of ranks of finite matrices over \(\mathbb CG\).
Thus all rational numerical ranks give rational kernel projections.
Equality \(D_G=R_G\) is equivalent to \(\mathcal S_G\) being a group.
In particular this is the criterion for complete deletion on finitely generated torsion-free groups of the two kinds.
We do not decide existence of all the opposites.

## Argument

### Fixed and moving elements

In the first case choose \(h\in H\setminus K\) and put \(P=H\).
In the second put \(P=\langle L,h\rangle\).
We can choose any desired number of elements \(u_{ij}\) in \(J\) freely generating a free group in free product with \(P\).
Indeed the assumed rank-two group contains such a free family relative to \(L\) by using conjugates of one free generator by distinct powers of the other.
In the one-cyclic alternative, conjugate \(L\) by distinct powers of the cyclic generator.
These copies together with \(L\) generate their free product by the reduced word rule.
Use products of two nonidentity elements from disjoint pairs of other copies for the new free cyclic factors.

In the amalgam, \(\langle L,u_{ij}\rangle *_L H\) embeds by the same normal form as for \(J*_K H\).
The former group is the free product of \(H\) and the freely generated group.
For the HNN extension, the subgroup with vertex \(\langle L,u_{ij}\rangle\) and the same edge maps likewise embeds.
The forbidden pinches involve just membership in \(K,K'\), the same in both vertex groups.
This is the HNN normal form, or the reduced path calculation of [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) with group coefficients, where every nonempty reduced stable path has zero vertex expectation.
Since both edge images belong to \(L\), the subgroup presentation splits as the free product of the HNN extension on \(L\) and the free group on the \(u_{ij}\).
Use the analogous normal form for \(L\) to identify its extension with \(P\).

Use the [edge variation of C981 (7)–(10)](Yin_C_A0981_v1.md#a-variation-of-one-edge-including-a-tree-edge).
In a tracial extension take the centered symmetry \(s\) over \(M_K\) commuting with \(M_K\), with
\[
                        E_{M_G}(s X s)=E_K X
                              \qquad(X\in M_G).
\]
Here \(E_K\) is expectation onto \(M_K\).
Vary the stable letter to \(\exp(it s)h\) in the second case, and conjugate all of \(H\) by \(\exp(it s)\) in the first case.
Fix \(J\).
This is a trace-preserving representation of \(G\) for each real \(t\), since the defining relations persist and the closed path calculation of C981 applies with the variation on a loop or a tree edge respectively.
For the amalgam, write each syllable from \(H\) as a crossing to that vertex followed by the syllable and the reverse crossing.
This describes the conjugation also when the edge operator before the variation is the identity.
In particular every fixed group-ring matrix has constant rank under the variation.

Use \(\partial\) for the derivative at zero divided by \(\mathrm i\).
We have
\[
 \partial u_{ij}=0,\qquad
 \partial h=
 \begin{cases}
    s h-h s & \text{in the amalgam},\\
    s h     & \text{in the HNN extension}.
 \end{cases}                                                       \tag{3}
\]
Every derivative of a group-ring matrix is a finite sum of columns times \(s\) times rows over \(\mathbb CG\), by the product rule and differentiation of inverses.
The number of terms in one chosen expression is fixed before we choose the enlarged matrix size.

### Conditional support forced by the fixed letters

For a bounded matrix \(Z\), write
\[
           [Z]_D=\operatorname{supp} E_D(ZZ^*)
\]
for the least projection over \(M_D\) containing its range.
Indeed, a projection over the subgroup kills \(Z\) precisely when its compression of this expectation vanishes, by faithfulness.
Equivalently use the range projection in place of \(ZZ^*\).
For \(K\le P\) one has \([Z]_K=[[Z]_P]_K\) by minimality.

Fix positive integers \(n<d\), use \(d^2\) of the chosen elements and put
\[
           V_d=h I_d+(u_{ij})_{1\le i,j\le d},
             \qquad D_0=\operatorname{diag}(I_n,0_{d-n}).
\]
We claim that for any nonzero bounded matrix \(Z\) over \(M_G\) with \(d\) rows,
\[
           (I-D_0)V_d Z=0
              \quad\Longrightarrow\quad
                      \mathrm t([Z]_P)>d-n .                         \tag{4}
\]
The same holds for \(V_d^*\).

Let \(f=[Z]_P\).
The stack of \((I-D_0)V_d\) and \(I-f\) has nonzero kernel since it kills \(Z\).
Its coefficients are over the group von Neumann algebra of the free product of \(P\) and the free family.
Subgroup inclusion preserves the kernel and its dimension by right cosets, even when \(Z\) itself is only over the ambient group.
Apply [C1003 (1)–(3)](Yin_C_A1003_v1.md#several-transport-relations) with vertex \(M_P\) and trivial edge algebras for the free letters.
The smallest vertex projection \(p\) containing the kernel is nonzero and \(p\le f\).
The trace of \(p\) minus the dimension of the join of the individual transported coefficient images is the positive nullity.
For a free letter \(u_{ij}\), its coefficient in the first block is the matrix unit \(e_{ij}\) with the first \(n\) rows erased, and the second block coefficient is zero.
The edge projection used in this image is the least constant projection containing \(p\), nonzero.
Applying all the matrix units to a nonzero scalar subspace and retaining the last \(d-n\) rows fills these rows.
The join therefore has dimension at least \(d-n\).
This gives (4).
For \(V_d^*\) the letters are the inverses with the two indices exchanged, another free family with the same property.

### Cost of the single edge variation

First take \(C,B\) over the group ring with the width of \(C\) and height of \(B\) both \(n\), by adding identity blocks.
Write \(\partial C,\partial B\) as above, with \(r\) terms in all.
Choose
\[
                        d>2n+r .
\]
Use the block matrix
\[
       Y=\begin{pmatrix}
              (C,\ 0)&0\\
                V_d &\binom{B}{0}
          \end{pmatrix},\qquad
       Y(x,z,y)=(Cx,V_d(x,z)+(By,0)).                               \tag{5}
\]
Here \(x\) has size \(n\) and \(z\) size \(d-n\).
Let \(p=\pi_{\ker Y},\ q=\pi_{\ker Y^*}\).
Let \(Z\) consist of the first \(d\) rows of \(p\) and \(W\) of the last \(d\) rows of \(q\).

Suppose
\[
                  \nu Y>\nu B,\qquad \nu Y^*>\nu C^*.               \tag{6}
\]
Then \(Z,W\) are nonzero.
Indeed the kernel with the first \(d\) input coordinates zero is precisely the copy of \(\ker B\), and the adjoint kernel with the last \(d\) coordinates zero is the copy of \(\ker C^*\).
The last \(d-n\) output equations give \((I-D_0)V_d Z=0\).
The \(z\) coordinates of the adjoint equation give \((I-D_0)V_d^* W=0\).
Thus
\[
                  \mathrm t([Z]_P),\ \mathrm t([W]_P)>d-n .         \tag{7}
\]

By the [first variation of C976 (2)](Yin_C_A0976_v1.md#a-first-variation), constant rank of \(Y\) gives \(q(\partial Y)p=0\).
Using (3), this takes the form
\[
        L_1(I_{a d+r}\otimes s) R_1=0,\qquad
        L_1=(L_0,L'),\quad R_1=\binom{R_0}{R'},                     \tag{8}
\]
where the extra \(r\) columns and rows result from the terms of \(\partial C,\partial B\) with the outer projections applied.
The other blocks are
\[
\begin{array}{c|c|c|c}
    &a& L_0 & R_0\\ \hline
   \text{HNN} &1& W^* & h Z\\
   \text{amalgam}&2& (W^*,-W^* h)&\binom{h Z}{Z}.
\end{array}
\]
Since \(E_{M_G}(s X s)=E_K X\), multiplying (8) by its adjoint and taking expectation gives \(L_1 E_K(R_1 R_1^*)L_1^*=0\).
It follows that \([L_1^*]_K\) and \([R_1]_K\) are orthogonal, since the first matrix \(L_1\) vanishes on the latter support.
Coordinate projection of either containing module to the first \(a d\) positions gives a module over \(M_K\) containing the corresponding range.
Hence
\[
              \mathrm t([L_0^*]_K)+\mathrm t([R_0]_K)\le a d+r.       \tag{9}
\]

In the HNN case (7) bounds each term on the left of (9) below by \(d-n\) strictly.
Indeed \(h\in P\) gives \([h Z]_P=h[Z]_P h^*\), and going to the smaller algebra cannot decrease the trace of the containing projection.
In the amalgam, either \(L_0^*\) or \(R_0\) has the form \(T X\) where \(X\) is \(W\) or \(Z\), and \(T\) is a column of two unitary blocks over \(M_P\), one the identity and one \(h\) or \(-h^{-1}\).
We have
\[
           [T X]_P=\tfrac12 T[X]_P T^*,\qquad
           E_K([T X]_P)\le \tfrac12 E_K(TT^*)=\tfrac12 I_{2d}.
\]
The first formula follows by the isometry \(T/\sqrt2\) and minimality, or by taking the support of \(T E_P(XX^*)T^*\).
The last equality uses \(h\notin K\).
The trace of the positive contraction in the middle is \(\mathrm t([X]_P)\).
Thus its support has trace at least \(2\mathrm t([X]_P)\), and the support is exactly \([T X]_K\).
Both terms on the left of (9) now exceed \(2(d-n)\).
In either case (9) requires \(2a(d-n)<a d+r\), impossible by the choice of \(d\).
This disproves (6).

### Removing the extra coordinates

We always have \(\nu Y\ge\nu B\) and \(\nu Y^*\ge\nu C^*\).
Equality on one side suffices for (1) after eliminating the lower right \((d-n)\)-square block of \(V_d\).
That block is already invertible over \(U\).
Indeed the corresponding submatrix of \(hI_d+(u_{ij})\) has zero kernel by the proof of (4) with all its rows retained, since a positive kernel would require a projection of trace strictly exceeding its size.
Therefore the Schur complement is over \(D_G\) by [Gram elimination](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
Write it as \(V\).
After deletion of the invertible block, (5) has the form
\[
                       \begin{pmatrix} C & 0\\ V & B\end{pmatrix}.
\]
By the [two nullity calculations for a triangular matrix in C2079](Yin_C_A2079_v1.md#removal-of-the-added-coordinates), the resulting map on \(\ker C\) to the quotient by \(\operatorname{im}B\) is injective or onto respectively.
The quotient identifies with the image of \(\pi_{\ker B^*}\), giving (1).

The [rational coordinate changes of C2079](Yin_C_A2079_v1.md#removal-of-the-added-coordinates) remove identity blocks and permit arbitrary rational inputs by Schur presentations.
For a finite list in fixed sizes, take separate rational solutions, then vary on a scalar line between two choices.
The ranks of all the maps in (1) are at least their respective values at either endpoint outside a countable set by [the affiliated line argument of C2072](Yin_C_A2072_v1.md#operations-on-the-functions).
Induction gives one common choice.
For (2) apply [the recovery argument of C2079](Yin_C_A2079_v1.md#recovering-the-projection) directly in \(G\), without passing to a subgroup.
An integer nullity is matched with a zero matrix of that many rows, and the Gram projection recovers the kernel projection.
The converse and the remaining assertions then follow by the same rank arithmetic and the [complete deletion criterion](Yin_C_A0131_v1.md#statement).

### A torsion-free example with no nontrivial finite quotients

Use a nontrivial finitely generated torsion-free group \(D\) with no nontrivial finite quotients as in the [example of C2080](Yin_C_A2080_v1.md#an-example-without-any-choice-of-free-lifts-giving-a-gap).
Set
\[
  W=D*D,\qquad P_0=W*D,\qquad
  J=P_0\times P_0,\qquad K=\{(w,w):w\in W\},\qquad
                          G=J*_K J .
\]
In each \(J\), \(K\) and an infinite cyclic group generated by \((a,1)\) with \(1\ne a\) in the last \(D\) generate their free product.
Projection to the first coordinate proves this by reduction.
Hence the theorem applies.
The groups are finitely generated and torsion-free.
For amalgams this last assertion follows by conjugating a reduced word into one vertex or to a cyclically reduced alternating word whose powers have unbounded reduced length.
Every finite quotient kills the copies of \(D\), so is trivial.
Consequently \(G\) has no proper finite-index subgroup and no quotient onto a nonabelian free group.

We check the centralizer, without assuming malnormality of the diagonal subgroup.
If conjugating \((w,w)\) with \(w\ne1\) by \((x,y)\) gives an element of \(K\), then \(x,y\in W\) by malnormality of the free factor, and \(y^{-1}x\) centralizes \(w\).
The latter need not force \(x=y\).
What we use is that conjugating the **whole** \(K\) into itself does force \(x=y\), since \(W\) has trivial center by the free product normal form.
In particular the centralizer of \(K\) in either \(J\) is trivial.
The same is true in \(G\).
If \(g=g_1\cdots g_l\) has a nonempty reduced alternating expression outside \(K\), choose \(k\in K\) with \(g_l k g_l^{-1}\notin K\) by the property just proved.
The word \(g k g^{-1}\) is then reduced around that middle syllable and cannot equal \(k\).
An element of \(K\) centralizing \(K\) is trivial.
Thus the [centralizing elements in C2017](Yin_C_A2017_v1.md#statement) are unavailable for this splitting, and the [finite-index free quotient in C2080](Yin_C_A2080_v1.md#statement) is unavailable as well.

## Current assessment

[Selected decision](#decision-reviewed-single-edge)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:22 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact single-copy rational comparison (1) on an amalgam or HNN extension, simultaneous comparison, the residue criterion (2), and the example excluding both earlier hypotheses on the indicated splitting. |
| argument | [Argument](#argument) | The subgroup normal forms, first variation, large conditional supports (4), the relative dimension cost (7)–(9), rational elimination, arithmetic and the example. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced path representation and zero vertex expectation for the HNN normal form. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | The one-edge deformation at a tree edge or loop, its conditional expectation, and the support implication of (10). |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | First variation of any bounded rank-preserving pencil path. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | The least vertex projection, nullity and separate transported images in the free product over scalars. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Gram inverses and Schur presentations over the actual division closure. |
| dependency | [C2072](Yin_C_A2072_v1.md#decision-reviewed-compressed-comparison) | Simultaneously retaining ranks along an affine line of affiliated operators. |
| dependency | [C2079](Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | The stabilized triangular comparison, elimination, coordinate changes and recovery of the original projection without the finite-index step here. |
| dependency | [C2080](Yin_C_A2080_v1.md#decision-reviewed-whole-conjugation-gap) | Availability of a finitely generated torsion-free group with no nontrivial finite quotients. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with complete deletion on finitely generated torsion-free groups. |
| support | [C2017](Yin_C_A2017_v1.md#statement) | The centralizer hypothesis for comparison on the same splitting. |

### Decision reviewed-single-edge

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:28 |
| status | proved |
| reason | I accept the original-group maximum comparison and the resulting projection and deletion criteria. One edge suffices under the specified free subgroup condition, including in the example with no finite quotients and trivial edge centralizer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact single-copy rational comparison (1) on an amalgam or HNN extension, simultaneous comparison, the residue criterion (2), and the example excluding both earlier hypotheses on the indicated splitting. |
| argument | [Argument](#argument) | The subgroup normal forms, first variation, large conditional supports (4), the relative dimension cost (7)–(9), rational elimination, arithmetic and the example. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced path representation and zero vertex expectation for the HNN normal form. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | The one-edge deformation at a tree edge or loop, its conditional expectation, and the support implication of (10). |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | First variation of any bounded rank-preserving pencil path. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | The least vertex projection, nullity and separate transported images in the free product over scalars. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Gram inverses and Schur presentations over the actual division closure. |
| dependency | [C2072](Yin_C_A2072_v1.md#decision-reviewed-compressed-comparison) | Simultaneously retaining ranks along an affine line of affiliated operators. |
| dependency | [C2079](Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | The stabilized triangular comparison, elimination, coordinate changes and recovery of the original projection without the finite-index step here. |
| dependency | [C2080](Yin_C_A2080_v1.md#decision-reviewed-whole-conjugation-gap) | Availability of a finitely generated torsion-free group with no nontrivial finite quotients. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with complete deletion on finitely generated torsion-free groups. |
| support | [C2017](Yin_C_A2017_v1.md#statement) | The centralizer hypothesis for comparison on the same splitting. |
| review | [R2048](../audits/reviews/Yin_R_A2048_v1.md#finding) | Independent verification of the full statement and argument, including the two normal forms, the conditional ranks on the edge, rational elimination, the example and all inputs. |
