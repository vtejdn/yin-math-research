---
author: Yin
---

# All lifts when one field has transcendence degree at most one

The curve calculation gives a description even for a tensor product of fields that is not Noetherian.
Finitely generated coefficient fields give a directed family of rings of dimension at most one.
A positive order at a point in one ring is unchanged on further extension above that point.
This yields a compact space of extreme ranks, with a unique regular probability for every rank.

## Statement

### Two fields

Let \(F,L\) be field extensions of a field \(k\) of characteristic zero and assume
\[
           \min\{\operatorname{trdeg}_k F,\operatorname{trdeg}_k L\}\le1 .
\]
Let \(E\) be simple unital von Neumann regular, complete for a faithful normalized Sylvester rank, \(Z(E)=F\).
Put \(B=F\otimes_k L\), \(S=E\otimes_k L=E\otimes_F B\).
Then restriction gives an affine homeomorphism
\[
                     \mathcal P(S)\longrightarrow \mathcal P(B)              \tag{1}
\]
preserving and reflecting pointwise order on normalized Sylvester ranks.
The extreme boundary is compact, and every rank is given by a unique regular Borel probability on this boundary, by integration of matrix values.

Here is an explicit description.
Use all subfields \(L_i\subseteq L\) finitely generated over \(k\), and \(B_i=F\otimes_k L_i\).
Each \(B_i\) is a finite product of fields and Dedekind domains of dimension one.
At a prime \(\mathfrak p\) of \(B\) use its contractions \(\mathfrak p_i\) to \(B_i\).
Call a contraction of height one a closed point of a curve component.

- If no contraction has height one, take just the residue rank at \(\mathfrak p\).
- Otherwise take one rank at \(\mathfrak p\) for each integer \(n\ge1\).
  Its restrictions to \(E\otimes_F B_i\) are the ranks of length \(n\) in [C1050](Yin_C_A1050_v1.md#ranks-on-the-curve) where the contraction has height one, and the residue ranks elsewhere.

This gives all extreme ranks without repetitions.
Their topology is the inverse limit topology in these finite-stage labels.
For a curve component the topology is the one-point compactification of the discrete pairs of a closed point and a length, with the generic point added.
A field component contributes just one point.

### Complex lifts of a tracial rank

In the setting of [C1042](Yin_C_A1042_v1.md#the-space-of-lifts), suppose \(\operatorname{trdeg}_{\mathbb Q}F=1\).
Fix a transcendental \(x\in F\).
Every extreme lift in \(\mathcal L\) is either a maximal lift or has the form
\[
                         J_n r^\gamma ,\qquad n\ge1,                \tag{2}
\]
for a coefficient conjugate indexed by an embedding \(\alpha=\gamma|_F:F\to\mathbb C\).
Here \(J_n\) is taken for any derivation with constants \(\overline{\mathbb Q}\) and \(\partial(\alpha(x))=1\).
Each embedding gives one strictly increasing sequence in (2), independent of the indicated choice of derivation and of the extension \(\gamma\).
The limit is the unique maximal lift above the first term.
The least denominator at term \(n\) is \(n\,d(r_{\mathbb C})\) with the infinity convention.
This includes the case of the canonical rational rank of an ICC group if its scalar field has this transcendence degree.

## Argument

### The rings at a finite stage

The ring \(B_i\) is Noetherian, since a finitely generated field over \(k\) is a localization of a finitely generated algebra and extending to \(F\) gives the same description over \(F\).
It is normal by [geometric normality of separable field extensions](../audits/literature/The26b/readme.md#yin-on-tensor-products-of-fields).
This applies to arbitrary \(F/k\) in characteristic zero.

The needed upper dimension bound is the following case of the [Grothendieck–Sharp dimension formula](../audits/literature/The11/readme.md#yin).
Choose the field of transcendence degree at most one on one side, and write \(J\) for the other field.
The smaller side is algebraic over either \(k\) or \(k(z)\) for one transcendental \(z\).
The tensor product is integral over \(J\) or over a localization of \(J[z]\), since the algebraic generators satisfy monic equations and each finite list generates a finite module.
All inclusions here hold by tensoring vector spaces over a field.
Two comparable primes with the same contraction would become comparable primes of a ring integral over the residue field, by passing to the fiber.
They would remain distinct if initially distinct, by the prime property on localization and then taking the quotient.
But every prime of a ring integral over a field is maximal, since each nonzero element of a domain algebraic over a field has an inverse by its minimal polynomial.
This gives the bound.

A Noetherian normal ring here is a finite product of normal domains.
Indeed every radical ideal is a finite intersection of primes.
Otherwise choose a maximal counterexample \(I\) and take \(a,b\notin I\) with \(ab\in I\).
The radicals of \(I+(a)\) and \(I+(b)\) intersect in \(I\) by multiplying powers.
This contradicts maximality.
The ring is reduced since all local rings are domains, so zero is the intersection of finitely many minimal primes by removing redundant primes.
Two distinct minimal primes cannot lie under the same maximal ideal because localization there is a domain.
They are therefore comaximal and the product decomposition follows by the Chinese remainder theorem.
Each factor is a field or a normal domain of dimension one, with normality checked on the same local rings.

### Rank spaces and order before taking limits

At a field component (1) is [C1023](Yin_C_A1023_v1.md#statement).
On a curve component it is [C1050](Yin_C_A1050_v1.md#statement), since every residue extension of \(F\) is separable in characteristic zero.
On either finite product the ranks are mixtures with weights given by the ranks of the component idempotents.
Indeed orthogonal central idempotents summing to the unit split every image by their components, which can equivalently be measured by the commuting splittings of [C1034](Yin_C_A1034_v1.md#splitting-at-one-central-function).
For two pointwise comparable ranks the weights are equal by comparison on the idempotents and summation.
Thus the affine order assertion passes to each entire finite product.

For an arbitrary directed union each finite matrix and each instance of the rank axioms lie in one stage.
Consequently compatible rank families give exactly the ranks on the union, with pointwise convergence.
Lifting compatible scalar restrictions stage by stage gives compatible ranks by uniqueness there.
The converse and order reflection follow on each stage, proving (1).

At a finite stage an extreme rank selects one component.
For a curve the ranks at the pairs \((\mathfrak p,n)\) are isolated among the extreme points by the weight formula (1) of C1050.
At the generic point, on each fixed matrix and for any positive tolerance, only finitely many such pairs can exceed the tolerance in absolute difference.
Indeed the residue loss is at least as large as the loss for each length and is at least that tolerance at only finitely many primes.
At any one of these primes the loss tends to zero with length.
Thus the indicated one-point compactification maps continuously and bijectively to the extreme set, and is its topology by compactness.
All regular probabilities on this compactification are concentrated on countably many points, since the discrete open part is a union of isolated points and each compact subset of it is finite.
The weight classification in C1050 therefore gives uniqueness of a regular representing probability at each stage, also after allowing the finite product.

### What changes when the coefficient field grows

For \(L_i\subseteq L_j\), restriction of every extreme rank at stage \(j\) gives an extreme rank at \(i\).
By (1) at those stages it suffices to check scalar matrices.
Let \(\mathfrak q\) be the selected prime at \(j\), contracting to \(\mathfrak p\) at \(i\).
If \(\mathfrak p\) has height zero, the local ring there is a field.
In a length representation at \(\mathfrak q\) each element outside \(\mathfrak p\) still acts invertibly, so the restriction goes through this field and its rank is determined there.
The same is true for residue representations.

Suppose \(\mathfrak p\) has height one.
The local ring \(U=(B_i)_{\mathfrak p}\) is a discrete valuation ring.
Write \(a\) for a uniformizer.
The local extension \(V=(B_j)_{\mathfrak q}\) is flat over \(U\), since tensoring with the field \(L_j\) over \(L_i\) is free before localization.
In particular multiplication by \(a\) is injective on the nonzero ring \(V\), by tensoring the injection on \(U\) and localizing.
Since its image lies in the maximal ideal, \(V\) is not a field and \(\mathfrak q\) has height one.
Now
\[
                    V/aV
       \quad\text{is a localization of}\quad
                    \kappa(\mathfrak p)\otimes_{L_i} L_j .
\]
This is reduced by the [same normality result](../audits/literature/The26b/readme.md#yin-on-tensor-products-of-fields).
In a discrete valuation ring a nonzero nonunit giving a reduced quotient must have order one.
Thus \(a\) is still a uniformizer of \(V\).
Local diagonalization over \(U\) computes the rank on the quotient of length \(n\) over \(V\) by the same truncated orders as over \(U\).
This gives precisely the length \(n\) label, without changing its size.
These checks also show that the prime at the earlier stage is always the contraction.

### All extreme ranks and probabilities

Take the inverse limit \(Y\) of the compact extreme sets with the continuous restrictions just proved.
It is compact and embeds in the rank space by compatible evaluation.
The corresponding labels select compatible primes.
Taking their union gives a prime of \(B\), since all the ideal and product tests lie in finite stages.
Once a contraction has height one, all larger ones have height one and all lengths there are the same.
A common enlargement makes the length unique even for two incomparable finite stages of height one.
The converse construction gives compatible labels by the restriction calculation.
A path of residue ranks is the corresponding residue rank over \(B\) by C1023 and the inclusions of residue fields.
All points of \(Y\) are extreme, since this can be tested on their extreme restrictions at every stage.

To prove exhaustiveness and the probability assertion, take any rank and its unique regular probabilities on the stage boundaries.
They are compatible by uniqueness, since restriction takes extreme points to extreme points.
In the product of all the compact stage boundaries impose the closed conditions on regular probabilities of having these marginals and of being supported on the graph of each required restriction in the two coordinates.
These are closed since a continuous map of compact Hausdorff spaces takes probabilities continuously to probabilities and the probabilities on a closed subset form a compact image.
Here we use [Riesz representation](../audits/literature/BHV08/readme.md#regular-probability-measures) and the bounded intervals on continuous tests.
Any finite set of conditions holds by using the measure at a common larger stage and sending it to the indicated coordinates, with arbitrary fixed points elsewhere.
The spaces are nonempty because each stage has at least one component.
Compactness gives one probability satisfying all conditions.
Its support lies in the intersection of the closed conditions on points, since the complement of any one such set is open of measure zero.
The support has full measure by regularity, so this gives a regular probability on \(Y\).
Its integral recovers the rank on all matrices.
It is unique since the clopen partitions from the finite stages have common refinements at larger stages and give a basis of \(Y\), as in [C1032](Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients).
A nonpoint probability splits nontrivially by such a clopen, giving different barycenters by uniqueness.
This proves the full extreme boundary assertion and the affine homeomorphism with probabilities by compactness.

### One transcendental direction in a tracial rank

Use \(k=\mathbb Q\), \(L=\mathbb C\) and the countable field \(F\) in the last part of the statement.
It is countable since it is algebraic over \(\mathbb Q(x)\).
By [C1042](Yin_C_A1042_v1.md#statement) the rank space on \(S\) identifies with the given face of complex lifts.
If all contractions have height zero, the corresponding rank is maximal even among all these lifts.
At each stage a dominating rank must give the same component weight one, and within that component the generic rank is greatest by C1050 or the field case.
Equality at every stage forces equality.

If some contraction has height one, the corresponding prime of \(B\) is maximal.
Any larger prime would restrict to the same maximal ideal at every stage above it.
Hence by [C1041](Yin_C_A1041_v1.md#specializing-the-measure) it is the kernel at some embedding \(\alpha:F\to\mathbb C\).
Extend \(\alpha\) to a field automorphism \(\gamma\) of \(\mathbb C\).
At this prime the element
\[
                           b=1\otimes \alpha(x)-x\otimes 1
\]
is a uniformizer at every stage containing \(\alpha(x)\).
To see this take first \(L_i=\mathbb Q(\alpha(x))\).
Then \(B_i\) is a localization of a polynomial ring over \(F\) in one variable, and the kernel there is generated by this linear polynomial.
Apply the uniformizer calculation at every larger stage.
In particular every embedding has a contraction of height one.

Use [C1049](Yin_C_A1049_v1.md#the-chain-of-lifts) by a ring automorphism for every embedding, without assuming that it preserves adjoints.
On \(S\) first act on the second factor by \(\gamma^{-1}\).
This carries the stated prime to the original multiplication kernel and \(b\) to \(1\otimes x-x\otimes1\).
Conjugate \(\partial\) by \(\gamma^{-1}\) to get a derivation sending \(x\) to one with the same constant field.
The triangular formula for \(J_n r^\gamma\) is exactly the corresponding Taylor rank of the original reference pulled back by this coefficient change.
The homeomorphism in C1042 respects this transport by uniqueness of the lifts.
Thus C1049 gives extremality, the specified prime for the scalar power limits, rank \(1-1/n\) on \(b\), the strict increase, the maximal limit and the denominator formula.
The prime and the rank of this uniformizer uniquely specify the length \(n\) label, which proves (2) and independence of choices.

## Current assessment

[Selected decision](#decision-reviewed-two-fields)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:46 |
| status | open |
| reason | Check the dimension and product decomposition of the stages, the exact behavior of length under further field extensions and the asserted probability classification without countability assumptions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order isomorphism for all ranks, compact extreme boundary and unique regular probabilities, all stage labels and the explicit Taylor chains at transcendence degree one. |
| argument | [Argument](#argument) | Noetherian field tensors, local valuation rings and reduced fibers, compatibility and compact probability arguments, and transport of the Taylor construction under arbitrary coefficient automorphisms. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-tensor-products-of-fields) | Geometric normality of field extensions in characteristic zero. |
| dependency | [The26b on finite stages](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity of a localized algebra of finite type. |
| dependency | [The26b on valuations](../audits/literature/The26b/Yin_U001.md#local-valuation-interface) | Normal local domains in dimension one. |
| dependency | [C1050](Yin_C_A1050_v1.md#statement) | Rank and order on each curve component, all length labels and finite exceptional sets. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Field components and residue ranks under field inclusion. |
| dependency | [C1034](Yin_C_A1034_v1.md#splitting-at-one-central-function) | Splitting on product components. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Compactness of probabilities and uniqueness from continuous tests. |
| dependency | [C1032](Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) | Clopen approximation on compact inverse limits. |
| dependency | [C1042](Yin_C_A1042_v1.md#statement) | Tracial lifts as a face with scalar parameters and the extension of embeddings. |
| dependency | [C1041](Yin_C_A1041_v1.md#specializing-the-measure) | Maximal ideals in the countably generated algebra. |
| dependency | [C1049](Yin_C_A1049_v1.md#statement) | Extreme Taylor lifts and the maximal limit. |
| support | [The11](../audits/literature/The11/readme.md#yin) | Secondary attribution of the dimension formula to Grothendieck and Sharp. The needed upper bound is proved directly. |

### Decision reviewed-two-fields

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:50 |
| status | proved |
| reason | Local parameters retain order one on passage to any larger stage in characteristic zero. The probability argument works on arbitrary directed families and the transported Taylor rank has the claimed prime and length. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order isomorphism for all ranks, compact extreme boundary and unique regular probabilities, all stage labels and the explicit Taylor chains at transcendence degree one. |
| argument | [Argument](#argument) | Noetherian field tensors, local valuation rings and reduced fibers, compatibility and compact probability arguments, and transport of the Taylor construction under arbitrary coefficient automorphisms. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-tensor-products-of-fields) | Geometric normality of field extensions in characteristic zero. |
| dependency | [The26b on finite stages](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity of a localized algebra of finite type. |
| dependency | [The26b on valuations](../audits/literature/The26b/Yin_U001.md#local-valuation-interface) | Normal local domains in dimension one. |
| dependency | [C1050](Yin_C_A1050_v1.md#statement) | Rank and order on each curve component, all length labels and finite exceptional sets. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Field components and residue ranks under field inclusion. |
| dependency | [C1034](Yin_C_A1034_v1.md#splitting-at-one-central-function) | Splitting on product components. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Compactness of probabilities and uniqueness from continuous tests. |
| dependency | [C1032](Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) | Clopen approximation on compact inverse limits. |
| dependency | [C1042](Yin_C_A1042_v1.md#statement) | Tracial lifts as a face with scalar parameters and the extension of embeddings. |
| dependency | [C1041](Yin_C_A1041_v1.md#specializing-the-measure) | Maximal ideals in the countably generated algebra. |
| dependency | [C1049](Yin_C_A1049_v1.md#statement) | Extreme Taylor lifts and the maximal limit. |
| support | [The11](../audits/literature/The11/readme.md#yin) | Secondary attribution of the dimension formula to Grothendieck and Sharp. The needed upper bound is proved directly. |
| review | [R1012](../audits/reviews/Yin_R_A1012_v1.md#finding) | Both assertions, all rank and measure comparisons, finite-stage inputs, transition maps, choice independence and the conditional application to ICC groups. |
