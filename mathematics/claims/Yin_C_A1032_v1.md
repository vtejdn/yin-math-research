---
author: Yin
---

# The probability space of maximal scalar extensions over an extreme rank

There are two orders in this question.
Extremality concerns a convex combination of normalized ranks.
Maximality concerns increasing the values of all matrix ranks while fixing the original rank.
In a field extension, the maximal ranks over an extreme rank admit unique probability measures on an explicit compact space.

## Statement

Let \(R\) be a unital \(k\)-algebra, \(L/k\) any field extension, \(R_H=H\otimes_k R\) for intermediate fields, and \(k_s\) the relative separable algebraic closure of \(k\) in \(L\).
Use normalized Sylvester matrix ranks with pointwise convergence.
Let \(r\) be an extreme rank on \(R\).
For each finite subextension \(M/k\) inside \(k_s\) let \(X_M\) be the finite set of extreme lifts of \(r\) to \(R_M\) of [C1031](Yin_C_A1031_v1.md#lifting-an-extreme-point).
Give each set the discrete topology, and use restriction as bonding maps.
Set
\[
                            X=\varprojlim_M X_M .
\]

1. The maximal lifts of \(r\) to \(R_L\) form a closed face of the space of **all** normalized ranks on \(R_L\).
   This face is affinely homeomorphic to the space of regular Borel probabilities on \(X\) with the topology of convergence on continuous functions.
   A point \((x_M)_M\) gives the natural extension from the rank on \(R_{k_s}\) with restrictions \(x_M\).
   It is an extreme point even among all normalized ranks.
   These are precisely the extreme points of that face.
   Values at each matrix are integrals of the continuous function of this point given by the corresponding rank.
2. If \(k_s/k\) is Galois, the profinite Galois group acts transitively on \(X\).
   The natural lift of \(r\) corresponds to the unique invariant probability on \(X\), with uniform pushforwards to every finite Galois stage.
   This action needs no prescribed extension of the automorphisms to \(L\).
3. More generally, under **any separable algebraic field extension**, restriction takes extreme ranks to extreme ranks.
   Every extreme rank in the smaller field has an extreme lift.
   This also holds with the latter lifting assertion alone for arbitrary extensions.

## Argument

### Passing to the limit over finite fields of coefficients

Fix the extreme \(r\).
The finite stages use all finite extensions in \(k_s\), directed by compositum.
For \(M\subseteq M'\), [C1031](Yin_C_A1031_v1.md#lifting-an-extreme-point) gives a map \(X_{M'}\to X_M\).
It is surjective because every extreme point on \(R_M\) has an extreme lift by the compact face argument in that proof.
The finite simplices have unique probability coordinates, and their affine restriction maps are pushforwards on these finite sets.
The space of ranks extending \(r\) to \(R_{k_s}\) is exactly the inverse limit of these simplices.
Indeed each finite matrix and each instance of the rank axioms lie in one stage, which also gives continuity in both directions.

The inverse limit \(X\) is compact Hausdorff and projects onto each \(X_M\) by the finite intersection property in the product of the finite sets.
Functions depending on one stage form a unital algebra of continuous functions, since finitely many stages have a common enlargement.
This algebra is uniformly dense in \(C(X)\).
Indeed the inverse images of subsets of stages are clopen and form a basis, so a finite cover by such sets of small oscillation of a given function yields a uniform approximation after refining to one stage.
Compatible probability vectors on the finite sets give a positive unital functional there by integration, well defined by surjectivity and consistency.
It extends by uniform continuity and positivity to \(C(X)\), giving a unique regular Borel probability by [Riesz representation](../audits/literature/BHV08/readme.md#regular-probability-measures).
Conversely such probabilities give precisely the compatible vectors.
Both directions are continuous by uniform approximation.
The extreme probabilities are the point masses, since any other probability has a nontrivial split by a clopen set.
Indeed if every stage were a point mass then the compatible points would give that probability by uniqueness.

The fiber at the extreme rank \(r\) is a face of the full space on \(R_L\).
By [C1028, (1)](Yin_C_A1028_v1.md#maximal-extensions) its maximal lifts are a closed face of this fiber, identified affinely and homeomorphically with the whole fiber on \(R_{k_s}\) by restriction.
A face of a face is a face.
Thus extreme probabilities correspond to extreme ranks in the full space on \(R_L\).
For each matrix the corresponding coordinate is continuous and affine on probabilities.
Its value is the integral of its restriction to point masses since this holds on finitely supported probabilities, which are dense by matching any finite stage.
This proves part 1 and the existence of an extreme lift for every extension.

### Conjugation of the points

If \(k_s/k\) is Galois, its finite Galois subextensions are cofinal by taking the splitting fields of the finite lists of minimal polynomials.
The group \(\Gamma=\operatorname{Gal}(k_s/k)\) is the inverse limit of their finite Galois groups, since a compatible family acts on the union and its inverses are compatible.
Every finite-stage automorphism extends to the larger finite Galois stages by adjoining roots in a splitting field.
The finite intersection property therefore gives surjectivity from \(\Gamma\) at each such stage.
The action on \(X\) is continuous and transitive.
Indeed the condition of sending one point to a second at a fixed Galois stage is a closed nonempty condition on \(\Gamma\) by C1031.
Finitely many such conditions follow from one at a common stage.
Compactness gives one element satisfying them all.

Invariant probabilities are forced to be uniform at these stages.
The uniform probabilities are compatible since the bonding maps are equivariant under transitive group actions.
Their restrictions describe the natural extension by [C1031, (1)](Yin_C_A1031_v1.md#lifting-an-extreme-point) and [composition of the Jiang–Li extension](../audits/literature/JL21/Yin_U002.md#jl21-u002).
The action is on the intermediate ranks and then transported to the maximal face by the canonical lift.
This proves part 2.

### Restriction of an extreme rank through infinitely many stages

Here the rank at the smaller field is initially arbitrary.
The concern is that the restriction of an extreme point of an inverse limit need not be extreme merely because the maps on finite stages are surjective.
We give a splitting argument independent of countability.

Use the cone order on differences of ranks as in [C1031](Yin_C_A1031_v1.md#the-cone-of-ranks).
A nonextreme normalized rank \(w\) has a decomposition
\[
                        w=a+b,\qquad a,b>0,\quad a\wedge b=0       \tag{3}
\]
in this cone.
To see this take a nontrivial convex decomposition and call one weighted summand \(c\), of mass \(t\in(0,1)\).
The positive and negative parts \(u,v\) of \(c-tw\) in the vector lattice are nonzero since the difference is nonzero of mass zero.
They are disjoint, with \(u\le c,\ v\le tw\).
Put \(a_n=w\wedge n u\).
These increase in cone order to a pointwise limit \(a\), with \(a_n\le a\le w\) by the closed rank axioms and closedness of the positive cone.
We have \(u\le a\) and \(v\le b=w-a\), since \(v\) is disjoint from \(a_n\) and both are below \(w\).
Indeed a nonnegative element below both \(v\) and \(n u\) splits into terms below \(v\) and \(u\), so is zero.

If \(0\le h\le b,u\), then \(a_n+h\le w,(n+1)u\), giving \(a_n+h\le a_{n+1}\) and \(h=0\) by passage to the limit.
Thus \(b\) is disjoint from \(u\) and hence from every \(a_n\).
For \(0\le h\le a,b\) we now have \(h+a_n=h\vee a_n\le a\), so again \(h=0\).
This gives (3).

For a finite separable \(M/k\), let \(p_M\) be any lift of \(w\).
Take a finite Galois closure \(P\) and a lift \(p\) of \(p_M\) to \(P\), for example the natural one.
By [the Galois average of C1031](Yin_C_A1031_v1.md#the-average-and-restriction),
\[
                     p\le [P:k]\big(N_{P/k}(a)+N_{P/k}(b)\big)
\]
in cone order, extending the natural map by homogeneity.
The splitting property for an element below a sum in this order gives \(p=p_a+p_b\) with the two terms dominated by the respective multiples on the right.
Their restrictions to \(R\) add to \(w\) and lie below \([P:k]a,[P:k]b\), respectively.
They therefore equal \(a,b\).
Indeed split each restriction below \(a+b\) and use disjointness to eliminate the opposite summand.
The remaining parts are bounded by \(a,b\) and exhaust their sum.
Restricting to \(R_M\) gives the desired splitting of \(p_M\).

For a lift \(p_L\) through a separable algebraic extension, the sets of these splittings of the restrictions to the finite stages are nonempty compact sets, with fixed masses equal to those of \(a,b\).
The compatibility equations have a simultaneous solution by compactness, since a splitting at one common stage satisfies any finite list.
The union gives a splitting into ranks restricting to \(a,b\).
Normalizing gives a nontrivial convex decomposition since their restrictions are disjoint and nonzero.
Thus an extreme \(p_L\) cannot restrict to a nonextreme rank, proving part 3.

## Current assessment

[Selected decision](#decision-reviewed-profinite-lifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:10 |
| status | open |
| reason | Verify the inverse limit description, the action without a chosen embedding on the final field, and the restriction of an extreme rank at infinite degree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The closed face over an extreme rank, all probability coordinates and topologies, transitive action and invariant lift, extreme restrictions for arbitrary separable algebraic extensions. |
| argument | [Argument](#argument) | Surjective finite stages, continuous functions and regular measures, lifting by the maximal retraction, splitting a nonextreme restriction and finite compatibility. |
| dependency | [C1031](Yin_C_A1031_v1.md#lifting-an-extreme-point) | Finite extreme lifts and restrictions, finite orbit averages, and disjointness in cone order. |
| dependency | [C1028](Yin_C_A1028_v1.md#maximal-extensions) | Pointwise maximal lifts form a closed face and the natural lift gives its inverse parametrization. |
| dependency | [LZ26](../audits/literature/LZ26/readme.md#yin) | Vector lattice conclusion of Theorem C. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Existence and composition for the natural extension. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of a positive functional on a compact Hausdorff space. |

### Decision reviewed-profinite-lifts

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:16 |
| status | proved |
| reason | The finite probability simplices have surjective bonding maps induced by maps on the vertices. A disjoint decomposition of a nonextreme restriction lifts through every finite stage and then by compactness. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The closed face over an extreme rank, all probability coordinates and topologies, transitive action and invariant lift, extreme restrictions for arbitrary separable algebraic extensions. |
| argument | [Argument](#argument) | Surjective finite stages, continuous functions and regular measures, lifting by the maximal retraction, splitting a nonextreme restriction and finite compatibility. |
| dependency | [C1031](Yin_C_A1031_v1.md#lifting-an-extreme-point) | Finite extreme lifts and restrictions, finite orbit averages, and disjointness in cone order. |
| dependency | [C1028](Yin_C_A1028_v1.md#maximal-extensions) | Pointwise maximal lifts form a closed face and the natural lift gives its inverse parametrization. |
| dependency | [LZ26](../audits/literature/LZ26/readme.md#yin) | Vector lattice conclusion of Theorem C. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Existence and composition for the natural extension. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of a positive functional on a compact Hausdorff space. |
| review | [R991](../audits/reviews/Yin_R_A0991_v1.md#finding) | All three statements including compact spaces of arbitrary weight, regular measures, separability, the two orders and splitting without an assumed surjectivity on decompositions. |
