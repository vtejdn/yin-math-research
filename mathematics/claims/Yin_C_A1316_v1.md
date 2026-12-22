---
author: Yin
---

# Arbitrary subgroups in images built from finite and locally indicable groups

The [edge tests in C1315](Yin_C_A1315_v1.md#tests-at-one-edge) use locally indicable images or finite-index subgroups separately.
With complex integral ranks, the test can use any subgroup in an image obtained by alternating those two kinds of quotient arbitrarily often.
This covers all elementary amenable images.
Neither the subgroup in the image nor the image itself needs to have integral ranks.
The logarithmic conclusion may still use the rational field alone.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [the relative filtration theorem](Yin_C_A0399_v3.md#conclusions), [the graph theorem](Yin_C_A0417_v1.md#conclusions), [C513](Yin_C_A0513_v1.md#statement) and [the comparison to vertex-injective targets](Yin_C_A1313_v1.md#statement).
In particular, there is no need to assume integral rank passes through all finite extensions.

## Statement

### Quotients and actions

Write \(\mathcal E\) for the smallest class of groups up to isomorphism containing the trivial group and closed under directed unions and extensions with previous kernel and **either finite or locally indicable quotient**.
Locally indicable means that every nontrivial finitely generated subgroup maps onto the infinite cyclic group.
The class contains the elementary amenable groups and is closed under subgroups, extensions and finite products.

Use complex group matrices for the integral rank condition and a conjugation-stable subfield \(k\subseteq\mathbb C\) for determinant class.
Thus \(\mathrm{DC}_k(J)\) means that the integral of the logarithm on the positive singular values omitting the kernel is finite for all finite matrices over \(kJ\).
Use the regular representation and group trace summed on matrix diagonals.
We will consider complex integral ranks alone, or complex integral ranks together with \(\mathrm{DC}_k\).

1. Suppose \(N\lhd J,\ J/N\in\mathcal E\) and matrices over \(kJ\) have integral ranks.
   Then
   \[
                         \mathrm{DC}_k(J)\iff\mathrm{DC}_k(N).         \tag{1}
   \]
   Only this assertion makes no use of a complex rank condition.
2. Suppose \(P\) has complex integral ranks, and \(X\) is a \(P\)-set.
   At a representative of every orbit assume that the stabilizer is an intersection of subgroups
   \[
                           f^{-1}(D),\qquad f:P\to Q,\quad
                                    D\le Q,\quad Q\in\mathcal E,      \tag{2}
   \]
   allowing different homomorphisms and arbitrary subgroups.
   Then the free group on \(X\) with the permutation action gives
   \[
            \mathbb F(X)\rtimes P\quad\text{with complex integral ranks},
           \qquad
           \mathrm{DC}_k(\mathbb F(X)\rtimes P)\iff\mathrm{DC}_k(P).
                                                                         \tag{3}
   \]
   The class \(\mathcal E\) in (2) may also be used for tests given by subgroups of finite-index subgroups of \(P\) as specified below.

### Edge tests and iteration

In [C1315 (2)](Yin_C_A1315_v1.md#tests-at-one-edge) allow in place of each finite-index \(H\) any subgroup of the form (2) containing the incidence image.
Use the same assumptions of C1315 with the chosen property now being complex integral ranks, or those ranks and \(\mathrm{DC}_k\), for the mixed products there.
No product condition is needed on the groups \(Q\) used just in (2).
Both the graph conclusion and the iteration hold with this change.

In (2) one may equally use \(f^{-1}(D)\) inside \(P\) where \(f:L\to Q\) is defined just on a finite-index subgroup \(L\le P\), with the same conditions on \(Q,D\).
In particular, for \(P\in\mathcal E\), the subgroup test itself allows **every** subgroup of \(P\), using the identity map.
The compatibility of the vertex embeddings, the two intersections and the transporters are still required in the graph assertion.

## Argument

### Passing the logarithmic condition

Use ordinal stages from the trivial group, retaining earlier groups and adding the indicated directed unions and extensions at successors, with unions of the classes at limits.
Each stage is closed under subgroups by induction, since intersections with a directed family are directed and both kinds of quotient are closed under subgroups.
The union of the stages is closed under extensions within the class by induction on the stage of the quotient.
Indeed take inverse images of a directed family or first take the inverse image of the earlier kernel before one further finite or locally indicable extension.
A set of stages has an ordinal bound.
This also gives finite products.
Every abelian group is a directed union of finitely generated abelian groups, each an extension of a finite group by a free abelian quotient.
Thus the [elementary amenable hierarchy in C646](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) is included.
Also \(\mathcal E\) lies in [the quotient class \(\mathcal R\) of C399 v3](Yin_C_A0399_v3.md#two-classes-of-quotients).

Integral ranks and determinant class pass to subgroups by [coset decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Both pass to directed unions by finite supports.
To prove (1) in the upward direction induct on the quotient stage, using the same inverse images as above.
They have integral ranks over \(k\) by restriction from \(J\).
For a locally indicable step [C513](Yin_C_A0513_v1.md#statement) applies, since the rank hypothesis on the preceding kernel gives the division property there.
For a finite step the [finite-index calculation](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) writes the tested matrix on the right module over the subgroup using all left cosets.
It keeps coefficients in the same field and multiplies the full spectral trace by the index, including the zero atom.
Thus it preserves finiteness with zero omitted.
This proves (1).

### Free groups on permutation sets

First take \(X\) a union of finitely many orbits with the action factoring through \(P\to Q\) for one \(Q\in\mathcal E\).
Write \(N\) for the kernel, replacing \(Q\) by the image.
The group in (3) has the presentation
\[
           \left\langle P,t_i\ (i\text{ an orbit})
                       \ \middle|\ [t_i,s]=1\quad(s\in H_i)\right\rangle
                                                                         \tag{4}
\]
where \(H_i\) is the stabilizer at the representative.
Indeed \(t_i\) maps to that free generator, and conversely every site \(pH_i\) gives the element \(p t_i p^{-1}\), well-defined and equivariant.
This is a graph with one vertex and the two copies of \(H_i\) identified by the identity at its loop.

The vertex group is torsion-free since a nontrivial finite cyclic subgroup would give an averaging projection of trace strictly between zero and one in its complex group algebra.
For each \(H_i\), the filtrations of [C399 v3 (4)](Yin_C_A0399_v3.md#conclusions) agree for \(H_i\le P\), since \(N\le H_i\), \(P/N\in\mathcal R\), and the test for \(H_i\cap N=N\le N\) is tautological.
These are the filtration conditions in [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) since the ranks are integral.
By [C417 (5)](Yin_C_A0417_v1.md#conclusions) the additive group of nullities for (4) equals that for \(P\), since all edge groups too have integral ranks by subgroup inheritance.
This proves the complex integral rank condition.

The projection of (4) onto \(Q\) has kernel \(\mathbb F(X)\times N\) since \(N\) acts trivially on \(X\).
If \(P\) has \(\mathrm{DC}_k\), then \(N\) does also and the product has \(\mathrm{DC}_k\) by C513, since a free group is locally indicable.
Indeed its nontrivial subgroups are free by the [free tree action criterion](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank).
We can now apply (1) with the ranks supplied by the graph calculation.

For finite intersections in (2) and finitely many orbits, the action factors through the product of the finitely many images used.
This is again in \(\mathcal E\).
For arbitrary intersections use the same presentation (4), first imposing at each loop the commutations with the larger subgroups given by finite sublists of tests.
The directed net over the finite sublists has decreasing edge groups and a common rank denominator one.
By [C1313](Yin_C_A1313_v1.md#passage-to-an-intersection) this gives both conclusions for the intersection.
In particular for each fixed matrix over \(k\) the rank on the intersection graph is attained on a sufficiently late stage, where the image has finite logarithmic integral under the determinant hypothesis.
Arbitrarily many orbits follow by directed unions, since invariant subsets give subgroups in the free semidirect product.
The reverse implication in (3) follows from the inclusion of \(P\).

### Lifting a test on a finite-index subgroup

Take \(f:L\to Q\) with \(I=P/L\) finite.
Choose representatives \(s_i\in P\) of each left coset, with \(s_L=1\).
The action of \(P\) on \(I\) and the tuple
\[
             c_i(p)= f\big(s_i^{-1}p\,s_{p^{-1}i}\big)\qquad(i\in I)
\]
define a homomorphism to \(Q^I\rtimes\operatorname{Sym}(I)\) by permutation of the coordinates.
The arguments of \(f\) belong to \(L\) and multiplication gives \(c_i(pp')=c_i(p)c_{p^{-1}i}(p')\).
The subgroup fixing the coset \(L\) and having coordinate there in \(D\) pulls back precisely to \(f^{-1}(D)\), because for \(p\in L\) that coordinate is \(f(p)\).
The target belongs to \(\mathcal E\) by finite products and a finite extension.

### Changing the tests at all edges

Use [the first enlargement \(L\) in C1315](Yin_C_A1315_v1.md#making-all-homomorphisms-available), now with the two coefficient conventions.
Both properties on \(Y\times L\) in the logarithmic case follow from the corresponding mixed hypotheses there.
The independently prescribed tests (2) do not enter that enlargement.
For [the second enlargement \(M\)](Yin_C_A1315_v1.md#keeping-every-finite-index-test) take as \(U\) all subgroups of \(L\) expressible as a preimage as in (2) with domain \(L\).
These form a set, invariant under every automorphism of \(L\) by precomposition.
Use the same letters \(t_{U,j}\), \(j\in\mathbb Z\), commuting with \(U\).
Now \(Y\times M\) is (4) on \(Y\times L\), with stabilizers \(Y\times U\) of the stated form.
Thus (3) gives its required properties.
In particular the argument does not assume \(M\) has finite rank denominator before establishing it.

For each required preimage test on \(P\), its inverse image under \(L\to P\) is one of these \(U\).
Apply [the two shifts, swaps and conjugations of C1315](Yin_C_A1315_v1.md#arranging-the-exact-fixed-subgroup).
Only membership in \(U\) is used in the test by conjugating by \(t_{U,0}\), so all the fixed subgroups and both incidence intersections are as required.
Apply the [graph comparison of C1296](Yin_C_A1296_v1.md#keeping-a-direct-factor-fixed) over \(\mathbb C\) for integral ranks and also over \(k\) for the joint assertion, using that complex integral ranks imply integral ranks over \(k\).
The graph injection and [mixed product induction](Yin_C_A1315_v1.md#subgroups-in-locally-indicable-images-and-iteration) are unchanged.
This proves the stated extension without any uniform estimate over increasing stages.

## Current assessment

[Selected decision](#decision-reviewed-orbit-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:38 |
| status | open |
| reason | The quotient induction, arbitrary intersections, finite-index domains and extension of the graph result await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The quotient class, (1)–(3), finite-index domains, simultaneous edge tests and iteration. |
| argument | [Argument](#argument) | Closure, relative rank argument, kernel of the free extension, nets, induced action and larger graph. |
| dependency | [C646](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Hierarchy for elementary amenable groups. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inheritance. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Locally indicable quotient step over the given fields. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Restriction of scalars and spectral traces at finite index. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#conclusions) | Relative agreement (4) at the orbit stabilizers with quotient in its second class. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Rank group on a graph with finite-denominator edge groups under agreement, equation (5). |
| dependency | [C377 v4](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Subgroups of a free group are free by their action on its tree. |
| dependency | [C1313](Yin_C_A1313_v1.md#passage-to-an-intersection) | Transfer through intersections with common denominator and individual target finiteness. |
| dependency | [C1315](Yin_C_A1315_v1.md#argument) | Constructions and induction for the simultaneous edge tests, with the indicated larger family of letters. |
| dependency | [C1296](Yin_C_A1296_v1.md#keeping-a-direct-factor-fixed) | Graph step with fixed factor over both fields. |

### Decision reviewed-orbit-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:49 |
| status | proved |
| reason | Integral ranks on intermediate subgroups in (1) come from the total group. In the action result the complex relative filtration theorem supplies those ranks on the loop graph first. This separation also covers the finite-index domains and the two fields in iteration. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The quotient class, (1)–(3), finite-index domains, simultaneous edge tests and iteration. |
| argument | [Argument](#argument) | Closure, relative rank argument, kernel of the free extension, nets, induced action and larger graph. |
| dependency | [C646](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Hierarchy for elementary amenable groups. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inheritance. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Locally indicable quotient step over the given fields. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Restriction of scalars and spectral traces at finite index. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#conclusions) | Relative agreement (4) at the orbit stabilizers with quotient in its second class. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Rank group on a graph with finite-denominator edge groups under agreement, equation (5). |
| dependency | [C377 v4](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Subgroups of a free group are free by their action on its tree. |
| dependency | [C1313](Yin_C_A1313_v1.md#passage-to-an-intersection) | Transfer through intersections with common denominator and individual target finiteness. |
| dependency | [C1315](Yin_C_A1315_v1.md#argument) | Constructions and induction for the simultaneous edge tests, with the indicated larger family of letters. |
| dependency | [C1296](Yin_C_A1296_v1.md#keeping-a-direct-factor-fixed) | Graph step with fixed factor over both fields. |
| review | [R1269](../audits/reviews/Yin_R_A1269_v1.md#finding) | Independent review of the quotient and action arguments, intersection transfer and full extension of C1315. |
