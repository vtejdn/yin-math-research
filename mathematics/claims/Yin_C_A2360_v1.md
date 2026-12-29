---
author: Yin
---

# Amenable groups detected by a cocycle on cosets of a virtually polycyclic subgroup

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) for Yin.
The abelian subgroups in [C2332](Yin_C_A2332_v1.md#statement) lead to coset stabilizers of arbitrary finite rank.
We need the form of the group if some coset module has a nonprincipal cocycle, even with infinite dimensional fibers.
The main external input is the [relative torus theorem of Scott and Swarup](../audits/literature/SS25/Yin_U001.md#ss25-u001).

## Statement

Let \(L\) be a finitely generated torsion-free amenable group which is not cyclic.
Let \(D\le L\) be virtually polycyclic.
On
\[
                            V=\bigoplus_{x\in L/D}V_x
\]
take any complex linear action \(\pi\) carrying \(V_x\) onto \(V_{s x}\) under \(s\in L\).
All vectors have finite support on the coset space.
Suppose there is a cocycle
\[
                     c(st)=c(s)+\pi_s c(t)
\]
which is not of the form \(c(s)=(1-\pi_s)w\) for one \(w\in V\).
Then at least one of the following holds.

1. \(L\) is virtually polycyclic.
2. There are an infinite virtually polycyclic group \(E\le L\) and a homomorphism \(\chi:L\to\mathbb Z\) with \(\chi(t)=1\) for some \(t\in L\) such that
   \[
                   E\le tEt^{-1},\qquad
                   B=\ker\chi=\bigcup_{n\ge0} t^n E t^{-n}.           \tag{1}
   \]

In both cases we have the following subgroup data.
There are a normal subgroup \(B\triangleleft L\), subgroups
\[
                 \langle a\rangle=P_1\triangleleft P_2
                     \triangleleft\cdots\triangleleft P_k=P\le B ,
                 \qquad a\ne1,                                      \tag{2}
\]
and a noncyclic abelian subgroup \(N\le L\) with \(a\in N\).
Each inclusion marked with \(\triangleleft\) requires normality only in the next group.
Every \(b\in B\) belongs to some subgroup of \(B\) containing \(P\) with finite index over \(P\).
In particular some positive power of \(b\) lies in \(P\), and \(b^{-1}a^m b\in P\) for some \(m\ge1\).
We can take \(B=L\) in the first case.
One need not have \(N\le B\).

## Argument

### A cut and the subgroup preserving it

We may assume \(L\) is not virtually polycyclic.
It has one end by [C2259](Yin_C_A2259_v1.md#ends-of-the-ambient-group).
Every virtually polycyclic subgroup has infinite index.
Subgroups of virtually polycyclic groups are again virtually polycyclic, as seen by intersecting with a finite-index polycyclic subgroup and then with a subnormal series with cyclic factors.

Use the left Cayley graph of a finite symmetric generating set, with \(D\) acting by multiplication on the right.
For \(o=D\) and \(f(l)=c(l^{-1})_o\), [C2259 (4)](Yin_C_A2259_v1.md#a-potential-on-the-cayley-graph) gives
\[
 \begin{split}
 f(sl)-f(l)&=(\pi_{l^{-1}}c(s^{-1}))_o,\\
 f(ld)&=c(d^{-1})_o+\pi_{d^{-1}} f(l),\qquad d\in D .
 \end{split}                                                         \tag{3}
\]
Hence the edges of nonzero difference have endpoints in a finite union of \(lD\).
If \(f\) were constant equal to \(v\) off finitely many such cosets, the affine maps in the second line would fix \(v\).
Then \(w_{lo}=\pi_l(v-f(l))\) would give a well-defined finite primitive by the first line.
No condition on the action within a fiber is used.

Delete a nonempty finite union of \(lD\) covering those endpoints.
Every remaining component is adjacent to a deleted vertex.
There are just finitely many \(D\)-orbits of components by local finiteness.
The components meeting only finitely many cosets thus together meet finitely many cosets.
At least two components meet infinitely many cosets, since \(f\) is constant on each component.

Choose one of these components \(W\) and its stabilizer \(K\le D\).
There are finitely many \(D\)-orbits of oriented edges from the deleted set to its complement.
Two such edges entering \(W\) in the same \(D\)-orbit are in the same \(K\)-orbit, since the translating element carries the component of the endpoint to itself.
Thus the boundary of \(W\) is finite modulo \(K\).
Both \(W\) and its complement meet infinitely many \(lK\), already true with \(D\) in place of \(K\).
By inversion, \(W^{-1}\) is a nontrivial \(K\)-almost invariant set in the [conventions of SS25](../audits/literature/SS25/Yin_U001.md#specialization).
Indeed its symmetric differences for the generators lie in finite unions of \(K l\), which suffices by telescoping.
This is the ordinary graph version of the component argument of [SS25, Lemma 10.5](../audits/literature/SS25/Yin_U001.md#proof-and-limits-of-inspection).

### The first length

Let \(h\) be the least Hirsch length of **any** virtually polycyclic subgroup over which \(L\) admits a nontrivial almost invariant set.
It exists by \(K\) above.
It is positive since length zero means finite, and \(L\) is torsion-free with one end.
At every smaller length the pair has exactly one end by infinite index, since only the two constant classes remain.
Apply [Scott and Swarup, Theorem 15.2](../audits/literature/SS25/Yin_U001.md#specialization), with empty family and \(n=h-1\).
The virtually polycyclic case was set aside, leaving a splitting over a virtually polycyclic subgroup of length \(h\) or an infinite Fuchsian quotient which is not two-ended.
The theorem here needs finite generation and allows arbitrary \(h\).
We use the checked theorem statement as an input, with the [limits of inspection recorded there](../audits/literature/SS25/Yin_U001.md#proof-and-limits-of-inspection).

The quotient alternative contradicts amenability.
Here are details to include quotients with torsion.
Pass in the quotient to its subgroup of orientation preserving isometries of the hyperbolic plane, of index at most two.
This would give an infinite discrete amenable subgroup of \(\mathrm{PSL}_2(\mathbb R)\).
It preserves a probability measure on the projective line, by taking a weak limit along a subsequence of averages of a point mass over a Følner sequence.
The measure must have an atom.
Indeed an unbounded sequence of determinant one lifts exists by discreteness and infinitude.
After dividing by their norms and taking a subsequence with norms tending to infinity they converge to a rank one matrix.
Except at its kernel line the images converge to the image line, forcing an invariant nonatomic measure to be a point mass by bounded convergence.
An atom has a finite orbit since all its images have the same mass.
Its stabilizer has finite index and after conjugation acts on the affine line by \(x\mapsto r x+b\), \(r>0\).
A nonzero translation together with a dilation of ratio different from one would give nonzero translations tending to the identity.
Thus either the subgroup consists of translations, or the ratio homomorphism is injective.
In the latter case the subgroup is abelian and fixes the finite fixed point of any nonidentity element.
Discreteness in the translation group or the group of positive dilations then gives an infinite cyclic subgroup of finite index.
This makes the original quotient two-ended.
Indeed for a cyclic subgroup generated by \(z\) and a finite transversal \(r_i\) use the vertices \(z^n r_i\).
Right generators shift \(n\) by bounded amounts.
Adding the finitely many \(r_i^{-1} z r_i\) and \(r_i^{-1}r_j\) connects each of the two tails and leaves them separated by a finite band.
This proves the exclusion.

### The splitting

The nontrivial splitting gives an action on its tree with edge stabilizers virtually polycyclic of length \(h\).
By the [tree argument of C2259](Yin_C_A2259_v1.md#the-two-alternatives-give-a-normal-abelian-subgroup) there is a translating element and \(L\) preserves a line or fixes an end.
The argument through this alternative uses no restriction on edge groups.
It uses finite generation for a common fixed vertex if all elements are elliptic, and amenability to exclude two translations with disjoint end pairs.

In the line case the kernel \(E\) of the action on the line is the stabilizer of any edge of it, since there are no inversions.
The subgroup acting by translations has index at most two and is an extension of \(E\) by an infinite cyclic group.
It is virtually polycyclic.
Indeed \(E\) has a characteristic polycyclic subgroup of finite index, by intersecting all subgroups of index at most the index of a given polycyclic one.
There are finitely many such subgroups by finite generation and the permutation actions on cosets.
This characteristic subgroup together with a lift of the generating translation gives a polycyclic subgroup of finite index.
Thus we obtain case 1.

For a fixed end use the [integer height argument of C2289](Yin_C_A2289_v1.md#an-integer-height).
The eventual shift on a ray towards that end is a homomorphism with nonzero image by the translating element.
Divide by the positive generator of the image, obtaining \(\chi\), and take \(t\) of height one.
The kernel is the increasing union of stabilizers of the successive ray edges, since each stabilizer fixes the forward tail pointwise.
From some edge on, \(t\) shifts those edges by a fixed positive number of steps.
Use its starting edge stabilizer as \(E\), giving (1).
The length \(h\ge1\) ensures \(E\) is infinite.

### A cyclic subgroup at the start of the series

In case 1 take \(E=B=L\).
In case 2 each \(t^n E t^{-n}\) contains \(E\) with finite index.
To see this directly, a virtually polycyclic group has a finite bound on the number of infinite-index steps in any increasing chain of subgroups.
Passing to intersections with a finite-index polycyclic subgroup preserves infinite-index steps.
In a group with a normal subgroup and cyclic quotient, a step giving finite indices on both intersections with the normal subgroup and images in the quotient has finite index itself, by multiplying the two indices.
The images have at most one infinite-index step.
Induction on a polycyclic series gives the bound.
Hence a subgroup isomorphic to the group must have finite index, since otherwise one could extend a chain with the maximal number of infinite-index steps by one more.

Take \(P\) polycyclic of finite index in \(E\).
Thus the finite-index condition in (2) holds.
For \(b\in B\) the larger subgroup containing \(b\) has a normal finite-index subgroup contained in \(P\), by taking the core.
It contains positive powers of \(b\) and of every \(a\in P\), giving the two power assertions.

If \(P\) is noncyclic, take a subnormal series with cyclic factors and its first noncyclic group in increasing order.
Its predecessor is infinite cyclic, since the quotient is cyclic.
The quotient is infinite, since a torsion-free virtually cyclic group is cyclic by [C2259](Yin_C_A2259_v1.md#ends-of-the-ambient-group).
Start (2) at this predecessor \(\langle a\rangle\) and keep the rest of the series.
The square of a lift of a quotient generator centralizes \(a\).
It generates with \(a\) a group \(N\) isomorphic to \(\mathbb Z^2\).

If \(P\) is cyclic then \(E\) is infinite cyclic by the same argument.
Take \(P=E=\langle a\rangle\).
Case 1 is excluded by noncyclicity of \(L\).
In (1) the union \(B\) is abelian.
If it is noncyclic take \(N=B\).
Otherwise \(t^2\) centralizes \(B\), and \(\langle a,t^2\rangle\) gives \(N\).
This proves all the assertions.

## Current assessment

[Selected decision](#decision-reviewed-coset-cocycle)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:17 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A group structure forced by a nonprincipal cocycle on a coset module, with the normal subgroup, series and commuting elements needed for division. |
| argument | [Argument](#argument) | Component stabilizer, minimal Hirsch length, exclusion of the Fuchsian quotient, action on a tree and finite-index arguments. |
| dependency | [C2259](Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Ends, virtual cyclicity, the potential identities and the tree argument through the invariant line or end. |
| dependency | [C2289](Yin_C_A2289_v1.md#decision-reviewed-disjoint-directions) | The ray and height construction for an invariant end. |
| dependency | [SS25 U1](../audits/literature/SS25/Yin_U001.md#ss25-u001) | Ends, the component observation and the three alternatives of Theorem 15.2 for empty family. |
| support | [C2332](Yin_C_A2332_v1.md#statement) | Motivation from coset coefficients. |

### Decision reviewed-coset-cocycle

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:21 |
| status | proved |
| reason | R2330 verified the cut, the hypotheses and alternatives of the relative torus theorem in the original preprint, the quotient exclusion and the subgroup series. These yield (1) or virtual polycyclicity and the data in (2). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A group structure forced by a nonprincipal cocycle on a coset module, with the normal subgroup, series and commuting elements needed for division. |
| argument | [Argument](#argument) | Component stabilizer, minimal Hirsch length, exclusion of the Fuchsian quotient, action on a tree and finite-index arguments. |
| dependency | [C2259](Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Ends, virtual cyclicity, the potential identities and the tree argument through the invariant line or end. |
| dependency | [C2289](Yin_C_A2289_v1.md#decision-reviewed-disjoint-directions) | The ray and height construction for an invariant end. |
| dependency | [SS25 U1](../audits/literature/SS25/Yin_U001.md#ss25-u001) | Ends, the component observation and the three alternatives of Theorem 15.2 for empty family. |
| support | [C2332](Yin_C_A2332_v1.md#statement) | Motivation from coset coefficients. |
| review | [R2330](../audits/reviews/Yin_R_A2330_v1.md#finding) | Whole proof and statement with the cited interfaces, including SS25 Theorem 15.2 at the level of the statement and its use. |
