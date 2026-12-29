---
author: Yin
---

# Simultaneous realizations by simple locally matricial rings and their operator completions

For [the rank realization question in A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) one can ask for the same simplex on the algebraic and analytic sides, with the comparison continuous in the full matrix rank topology.
On 29 December 2026 UTC I worked out a common realization along [S116](../strategies/Yin_S_A0116.md#route).
It also specifies the rational stalk at every point.
The classical input to compare is [Goodearl and Handelman, pp. 635–637](../literature/pdf/GH86.pdf#page=3), in particular Theorem 1.5.
For the simple rational dimension groups used here we give the construction with identical block choices over all fields.

## Statement

### A single diagram over every field

Let \(K\) be a nonempty Choquet simplex of weight at most \(\aleph_1\).
There is a common directed system of finite products of full matrix algebras with unital embeddings given by repetitions of diagonal blocks and coordinate permutations.
For each field \(k\) let \(R_k\) be its algebraic limit over \(k\).
For \(k=\mathbb C\) take the usual adjoints, and denote the operator norm completion by \(A\).

1. All \(R_k\) are infinite dimensional simple unital locally matricial algebras, in particular von Neumann regular.
   The completion \(A\) is a simple unital \(C^*\)-algebra with a dense directed union of finite dimensional unital \(*\)-subalgebras.
   There is a system with at most \(\max(\aleph_0,w(K))\) stages, sequential for metrizable \(K\).
2. With the pointwise topologies there are affine homeomorphisms
   \[
             T(A)\ \cong\ K\ \cong\ P(R_k).
   \tag{1}
   \]
   Here \(P\) denotes normalized Sylvester matrix ranks and \(T\) denotes tracial states.
   All these ranks are faithful.
   For \(k\subseteq\mathbb C\) the resulting map from traces to ranks is exactly restriction of the trace rank, using the unnormalized matrix trace for amplifications.
   All changes of field by inclusions give the same identifications by restriction.
3. For each \(k\) the rational stalk \(U_x(R_k)\) is \(R_k\) with the rank at \(x\), and all comparison maps between these stalks are the identity on the ring.
   The common ordered group with unit \((K_0(R_k),[R_k])\) can be taken to be any uniformly dense rational vector subspace of \(\operatorname{Aff}_{\mathbb R}(K)\) containing one, of cardinality at most \(\aleph_1\), with strict order and unit one.
   When prescribing this subspace use its cardinality as the stage bound, with sequentiality for a countable subspace.

For clarity, without any weight bound a uniformly dense rational subspace containing one with strict order is always a simple dimension group with normalized state space \(K\).
It can be chosen to have cardinality \(\max(\aleph_0,w(K))\).
Only the ring construction here uses the small weight hypothesis.

### Probability measures in arbitrary weight

For a nonempty compact Hausdorff space \(X\) of any weight, the space of Radon probabilities on \(X\) is both \(T(C(X,\mathbb C))\) and \(P(R)\) for a unital unit-regular algebra \(R\) over a prescribed field.
One can take \((K_0(R),[R])=(C(X,\mathbb R),1)\) with pointwise order up to isomorphism.
For this choice put
\[
               I_F=\{a\in R:r_x(a)=0\text{ for every }x\in F\}
\]
for a closed set \(F\), with \(r_x\) the rank of the point mass.
Then
\[
               P(R/I_F)\cong\operatorname{Prob}(F),\qquad
               U_\mu(R)\cong R/I_{\operatorname{supp}\mu}.
 \tag{2}
\]
The first identification is restriction to \(R\) along the quotient map followed by the identification with measures supported on \(F\).
The second uses the induced rank.
The stalk comparison maps correspond precisely to the quotient maps for decreasing supports.

## Argument

### The ordered group

Write \(G\) for the rational subspace, with
\[
             G_+=\{0\}\cup\{f\in G:\min_K f>0\}.
\]
It is directed, unperforated and simple, since every nonzero positive element bounds each element in absolute order after multiplication by a large positive integer.
For interpolation of two lower by two upper bounds in \(G\), any equality between a lower and an upper bound supplies an interpolant.
Otherwise there is a uniform positive gap between all lower and upper bounds.
Move the lower functions up and the upper functions down by one third of the least gap.
The maximum of the moved lower bounds and the minimum of the moved upper bounds admit a continuous affine function between them by [Edwards, property (S) and Theorem 4, pp. 125–126](../literature/pdf/Edw67.pdf#page=5).
Uniform approximation within less than a third of the gap now gives an interpolant in \(G\) for the original strict order.
Thus \(G\) is a dimension group.

Its normalized positive additive maps to \(\mathbb R\) are exactly evaluations.
They are rational linear and bounded by the uniform norm by comparison with slightly larger rational constants.
If the values on a finite list did not occur on \(K\), one could separate them strictly from the compact convex image on that list by a rational affine expression, contradicting positivity.
Use compactness for simultaneous evaluation, and density for uniqueness and the topology.
To choose \(G\) of the stated size, finite covers by basis opens with rational approximations on each give a dense set in the continuous real affine functions.
More precisely, for each positive rational error and finite such description that is realized, choose one realizing function.
Any two realizing the same description differ by at most twice that error.
Take the rational span together with one.
A separating family of this size cannot have smaller infinite cardinality than the weight, by the compact embedding in a product of real lines.

### Finite multiplicities for countable groups

First let \(G\) be countable.
We use positive nonzero weights \(g_i\in G\) for the blocks \(M_{n_i}(k)\) of a finite product, with
\[
                              \sum_i n_i g_i=1 .
\]
An integer multiplicity \(m_{ji}\ge0\) repeats the \(i\)-th old block \(m_{ji}\) times on the diagonal of the \(j\)-th new block.
For new weights \(g'_j\) and sizes \(n'_j\) require
\[
                    g_i=\sum_j m_{ji}g'_j,\qquad
                    n'_j=\sum_i m_{ji}n_i .
 \tag{3}
\]
All old blocks occur, so the maps are injective.
Discard any new weights equal to zero.
Use the same matrices of multiplicities for the ordered groups \(\mathbb Z^{\#\text{blocks}}\) with coordinatewise cone and order unit given by sizes.
Their coordinate vectors map to the respective weights.
Start with weight and size one.

We need two operations.
Interpolation gives finite refinement of any equality of positive sums.
Indeed \(0\le h\le u+v\) splits as \(h=h_1+h_2\) with \(0\le h_1\le u,\ 0\le h_2\le v\), by interpolating between \(0,h-v\) and \(h,u\).
Repeatedly split one term against the other list and subtract the resulting parts.

* Include any \(x\in G_+\) in the image of the new positive cone.
  Choose \(N>0\) integral with \(x\le N1\).
  Refine \(x+(N1-x)=\sum_i Nn_i g_i\) into parts \(a_i,b_i\) of \(N n_i g_i\), with \(\sum_i a_i=x\).
  Use \(a_i/(Nn_i), b_i/(Nn_i)\) as the new weights under \(i\), with multiplicity one.
  This gives (3) and expresses \(x\) by nonnegative integer coefficients.
* Kill any integral relation among the present weights in the next coordinate group.
  Separate its nonzero coefficients into disjoint sides
  \(\sum_i a_i g_i=\sum_j b_j g_j\) with \(a_i,b_j>0\).
  Refine these terms with parts \(h_{ij}\).
  For each nonzero part use new weight \(h_{ij}/(a_i b_j)\) and multiplicities \(b_j\) from \(i\) and \(a_i\) from \(j\).
  Keep unaffected coordinates unchanged.
  This satisfies (3) and both sides of the relation now have identical coordinates term by term in the new blocks.

Enumerate the positive elements, introducing one after another.
After each introduction kill the kernel at the current stage in finitely many steps, following relations by their images under intervening maps.
This is possible since every subgroup of a finitely generated free abelian group is finitely generated.
Thus the ordered direct limit is \(G\), since every positive element occurs, the positives span and every relation eventually holds.
For the matrix rings the ordered group is exactly \(K_0\) with unit.
At a finite stage this is the list of ordinary ranks in the blocks, with the unit given by their dimensions, by decomposition into minimal column modules.
In a directed union, idempotents and the matrix identities witnessing isomorphism of their images are finite data appearing at individual stages.
This proves the assertion first for the monoid of finitely generated projectives and then for its ordered group completion.

### Passing through the first uncountable ordinal

For \(|G|=\aleph_1\) take an increasing continuous chain of countable rational subspaces with unit whose union is \(G\), indexed by the countable ordinals, each with interpolation in the inherited strict order.
For example at each successor include the next element of an enumeration, and iterate adjoining one interpolant for every eligible quadruple and taking rational spans countably often.
Do the same for the initial subspace starting at one.
Unions work at limit ordinals.
All subspaces are directed by the common order unit.

The following elementary lifting suffices.
Between two sequential constructions, a positive unit-preserving group map on their ordered limits that is injective can be lifted by block embeddings, allowing permutations.
For the first finite stage of the source, realize the positive images of its basis vectors in a target stage by nonnegative integer vectors.
Ensure the unit equation there by going far enough, since it holds in the limit.
Nonzero images give nonzero vectors.
This supplies a block map.
For the next source stage do the same, passing far enough that its restriction to the previous one and the existing lift have the same multiplicities at the common target stage.
Such a stage exists by equality on the finitely many old generators in the limit.
Within each target block a coordinate permutation then makes the restrictions equal, since the maps are diagonal copies up to permutations.
Apply that conjugation to the new lift.
Continuing gives the required embedding, with all equalities valid over every field and preserving the usual adjoints over \(\mathbb C\).

Use this lifting at successors to embed the preceding union in a sequential realization of the next subgroup.
At a countable limit take the union.
It is still sequential since there are countably many finite stages forming a directed family and one may pass to a cofinal increasing sequence.
Here the finite stages are the images of the original finite products, each lying in some finite stage of any later sequential system by the construction of the lifts.
Inclusions into such stages can still be taken as diagonal copies up to permutation, by using the specified lifts and at limits the indicated cofinal sequence.
Equivalently keep just these specified finite-stage arrows and their composites, with two composites identified on passage to a later stage by the exact commutations in the previous paragraph.
The ordered groups at limits are the desired unions by the finite identities argument.
Finally take the union over all countable ordinals.
This proves the stage bound and the simultaneous field and adjoint assertions.
The procedure follows the countable-stage strategy of [Goodearl and Handelman, Lemma 1.4 and Theorem 1.5](../literature/pdf/GH86.pdf#page=4).

### Reading the two spectra

On every \(R_k\) the rank on each finite product is determined by the weights of primitive idempotents.
Indeed elementary operations over the individual fields, using block components, bring each rectangular matrix to one with diagonal entries zero or one in those components.
Equivalently the image module splits into minimal columns, and dimensions of split images add by block additivity and factorization in both directions for isomorphic images.
Conversely nonnegative weights with weighted sum of block sizes one give exactly these ranks by summing ordinary ranks.
Compatibility is precisely (3) evaluated at a state.
These are also the tracial state parameters at the complex finite stages, since a trace vanishes on off-diagonal matrix units and agrees on each block's diagonal units.
The trace rank gives the same weighted sum, by the finite dimensional support projection.

Thus all ranks are states of \(G\).
The compatible complex traces extend by norm continuity from the dense union and remain positive, normalized and tracial.
The directed system is isometric for the maximum of the block operator norms since every old block occurs.
This gives the \(C^*\) completion and (1), with the pointwise topologies by the finite formulas and uniform norm bounds on the traces.
Ordinary ranks are unchanged by extension of fields, by the minors criterion, proving the field comparison.
A nonzero matrix over \(R_k\) has at least one nonzero rank component in a finite stage.
Every block weight is strictly positive on \(K\), so every rank is faithful.

These rings are simple.
For a nonzero element at a finite stage take a block on which it is nonzero.
The ideal contains a primitive idempotent there, by matrix multiplication.
The weight \(g\) of this idempotent is an order unit, so \(1\le N g\) in \(G\) for some integer \(N\).
At a later finite stage this inequality holds coordinatewise, by the direct limit description of the cone.
Thus the idempotent has nonzero image in every block there and generates the unit.
The complex completion is simple too.
Quotient by a proper closed ideal is injective on the dense simple algebra and therefore isometric on each finite stage by the \(C^*\) identity and spectral permanence for injective \(*\)-homomorphisms.
It is then isometric everywhere.
Finite dimensionality of the algebraic limit is impossible since its ordered group contains one divisible by every positive integer, whereas a single finite stage has a nonzero integral size vector.
Here a finite dimensional directed union would already be a finite stage.

Every finite stage is regular, so its directed union is regular.
By [C2413](Yin_C_A2413_v1.md#replacing-a-formula-by-a-matrix-on-a-regular-ring) the rational stalk at any rank on a regular ring is the quotient by its scalar rank-zero ideal.
This proves the assertion on stalks, including identity maps since each is induced by the original ring.

### Supports of probability measures

Use [Goodearl and Handelman, Theorem 5.2, p. 655](../literature/pdf/GH86.pdf#page=23) for the asserted ordered group of the unit-regular algebra over the prescribed field.
I use that result at statement level.
On a regular ring the ranks and normalized states of this ordered group agree.
Indeed every finite matrix has a split image, and its dimension is the state on the corresponding projective class.
This gives a rank since the image of a product is a summand of the left image and a quotient of the right one, and projection to the lower block of an upper triangular image splits with kernel containing the upper diagonal image as a summand.
Conversely an additive dimension on split images is recovered from a rank because isomorphic images give factorizations both ways.
These descriptions also give the two directions of continuity, since projective classes are represented by finite idempotents.
The normalized states of \(C(X,\mathbb R)\) are exactly Radon probabilities by the Riesz representation theorem, since positive normalized additive maps are continuous by rational bounds and hence real linear.
This identifies them also with the tracial states of \(C(X,\mathbb C)\).

For any element \(a\), its rank at \(\mu\) is the integral of the nonnegative continuous function \(x\mapsto r_x(a)\).
The integral vanishes exactly when that function vanishes on the support of \(\mu\), by regularity of the measure.
This gives the second part of (2) by the regular stalk rule.

A rank descends to \(R/I_F\) exactly when it vanishes on \(I_F\), by subadditivity and factoring into single-entry matrices.
If \(\mu\) is not supported on \(F\), take a nonnegative continuous function zero on \(F\) and positive at some support point outside \(F\), by normality.
As a positive class it is represented by some finite idempotent over \(R\).
The idempotent has every entry in \(I_F\) but positive rank at \(\mu\), precluding descent.
This proves the first part, also for the empty set with empty rank space.
It gives the affine homeomorphism by compactness, since measures on the closed set map continuously and injectively to measures on \(X\).

Finally the order \(x\succeq y\) of [C2409](Yin_C_A2409_v1.md#stalks-and-maps-between-them) tests zeros of nonnegative continuous affine functions.
On measures these functions are exactly integrals of nonnegative continuous functions on \(X\).
Indeed evaluate on point masses and use density of finitely supported probabilities, obtained by finite covers approximating any finite list of integrands.
Thus the comparison holds exactly for inclusion of the second support in the first, proving the last assertion of (2).

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-realization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:03 |
| status | open |
| reason | The simultaneous constructions and stalk comparisons await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common algebraic and analytic realization through weight aleph one, general strict orders and the probability case in every weight. |
| argument | [Argument](#argument) | Interpolation, coherent field-independent multiplicities, simplicity, trace ranks, ordered groups and stalks. |
| dependency | [C2413](Yin_C_A2413_v1.md#decision-reviewed-uniform-equations) | Splitting and the rank-zero quotient for stalks of regular rings. |
| dependency | [C2409](Yin_C_A2409_v1.md#decision-reviewed-stalk-criterion) | Convention for specialization among all rational stalks. |
| dependency | [GH86](../literature/pdf/GH86.pdf#page=23) | Theorem 5.2 for the unit-regular algebra in the probability case. |
| dependency | [Edw67](../literature/pdf/Edw67.pdf#page=5) | Property (S) and Theorem 4 on pp. 125–126 for interpolation on the simplex. |
| support | [GH86](../audits/literature/GH86/readme.md#yin) | Theorem 1.5 and proof for the ordered group realization and countable-stage strategy. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Convex separation, operator norm completion and injective star maps. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compact Hausdorff separation and product topologies. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=322) | Riesz representation in Appendix A.3. |

### Decision reviewed-simultaneous-realization

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:09 |
| status | proved |
| reason | I accept the joint realization in every field and the stated rational stalks. The separate probability realization in arbitrary weight uses the full pointwise order on continuous functions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common algebraic and analytic realization through weight aleph one, general strict orders and the probability case in every weight. |
| argument | [Argument](#argument) | Interpolation, coherent field-independent multiplicities, simplicity, trace ranks, ordered groups and stalks. |
| dependency | [C2413](Yin_C_A2413_v1.md#decision-reviewed-uniform-equations) | Splitting and the rank-zero quotient for stalks of regular rings. |
| dependency | [C2409](Yin_C_A2409_v1.md#decision-reviewed-stalk-criterion) | Convention for specialization among all rational stalks. |
| dependency | [GH86](../literature/pdf/GH86.pdf#page=23) | Theorem 5.2 for the unit-regular algebra in the probability case. |
| dependency | [Edw67](../literature/pdf/Edw67.pdf#page=5) | Property (S) and Theorem 4 on pp. 125–126 for interpolation on the simplex. |
| support | [GH86](../audits/literature/GH86/readme.md#yin) | Theorem 1.5 and proof for the ordered group realization and countable-stage strategy. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Convex separation, operator norm completion and injective star maps. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compact Hausdorff separation and product topologies. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=322) | Riesz representation in Appendix A.3. |
| review | [R2426](../audits/reviews/Yin_R_A2426_v1.md#finding) | Independent verification of the full statement and argument, ordinal limits, field choices, simplicity, the rank topology and the support rule. |
