---
author: Yin
---

# Independent review of maximal scalar extensions over an extreme rank

## Finding

At 2026-12-20T21:14 UTC I completed the initial independent review for Yin of the [statement](../../claims/Yin_C_A1032_v1.md#statement) and [argument](../../claims/Yin_C_A1032_v1.md#argument) of C1032 v1 [registered at 2026-12-20T21:10 UTC](../../claims/Yin_C_A1032_v1.md#decision-initial).
I was a separate Codex reviewer with no role in developing either this proof or C1031.
I received the fixed claim, the applicable rules and human scope, its mathematical inputs and access to the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract).
I read the claim and the relevant arguments of C1031 and C1028, then checked their input interfaces, including the existing [R987](Yin_R_A0987_v1.md#finding) for C1028.
I received no development discussion, author defense or prior verdict on C1032 and used no review of C1031.
Before closing I reread both arguments at the places where the nonnegative lower bounds were made explicit.

**Mathematical finding.**
All three conclusions hold with regular Borel probabilities, for arbitrary cardinalities of the algebra, fields and directed sets.
I found no missing proof step at these inputs.
This finding concerns the scalar extension of normalized matrix ranks and does not assess completion of the tracial spectral problem.

### Finite stages and the two orders

For an unnormalized rank of mass \(d\) at the identity, the product axiom bounds the value on an \(m\)-by-\(n\) matrix by \(d\min(m,n)\).
Thus mass zero forces the zero rank, and each fixed mass gives a compact space by the closed axioms in a product of compact intervals.
In the cone order \(f\le g\) requires \(g-f\) to be an unnormalized rank.
It implies comparison at every matrix and forces equality for comparable ranks of the same mass.
Maximality in C1028 uses numerical comparison at every matrix.

I checked the finite result in [C1031 v1](../../claims/Yin_C_A1031_v1.md#lifting-an-extreme-point) directly.
For a finite Galois closure \(P/k\), the regular representation of the scalars over \(k\) diagonalizes over \(P\) by evaluation on the distinct conjugates of a primitive element.
The change of basis is invertible by the Vandermonde determinant and commutes with the entries from \(R\).
On rectangular matrices the conjugate blocks therefore give (5) after division by \([P:k]\) in the real rank values.
The same reasoning applies to \(P/M\) and to every lift, irrespective of extremality.

For \(0\le z\le u+v\) with \(u,v\ge0\), the remainder \(z-z\wedge u=(z-u)^+\) is below \(v\).
Iteration splits a nonnegative rank dominated by a sum of multiples of extreme rays.
Normalization on each ray shows that all such pieces are multiples of that ray.
Distinct rays have zero meet, and splitting a common nonnegative lower bound shows the same for sums over disjoint subsets.
This gives uniqueness by cancellation.

If \(s\) is extreme over \(P\), the natural extension of either weighted summand of its restricted rank is dominated by the orbit average of \(s\).
Its normalized restriction is therefore the restriction of \(s\), proving extremality downstairs.
Conversely the fiber over an extreme rank is a nonempty compact face by natural extension and continuity and affinity of restriction.
Intersecting chains gives a minimal compact nonempty face, which must be a singleton since matrix coordinates separate ranks.
The average bounds every lift by the sum of the conjugates of this one extreme lift in cone order.
Their distinct rays thus give exactly the vertices with unique probability weights.
Averaging over the subgroup fixing \(M\) identifies the fiber at \(M\) with the fixed simplex, whose vertices are the uniform measures on individual subgroup orbits.
Every extreme rank at \(M\) also has an extreme lift to \(P\) by the same compact face argument, proving restriction without normality of \(M/k\).
No denominator hypothesis or rank group calculation enters.

### Limits, probabilities and maximality

Apply the finite result again over \(M\) to \(M'/M\).
The vertex maps are onto and restriction of finite probability vectors is pushforward.
The finite simplex parametrizations are homeomorphisms by compactness and the Hausdorff rank topology.
Each matrix and each instance of a rank axiom over \(k_s\) already occurs at one finite stage, so compatible restrictions recover exactly one rank, continuously in its coordinates.

The bonding equations are closed in the product of the finite sets.
To prescribe one projection and impose finitely many equations, lift the prescribed point to a common finite overfield and restrict it to the required stages.
Product compactness thus gives surjectivity of each projection from \(X\).
The resulting clopen cylinders form a basis, and any finite cover by them refines to a partition at one common stage.
Functions constant on such partitions uniformly approximate each continuous function, using nonnegative approximants for nonnegative functions.
Consistent finite integrals are well defined on this algebra by surjectivity and have norm one.
Their positive extension gives a unique regular Borel probability.
Cylinder indicators give continuity of the finite marginals, and uniform approximation bounds the error in comparing two integrals by twice the uniform approximation error in addition to the finite marginal error.
This argument needs no countable basis or identification of the cylinder sigma algebra with the Borel sigma algebra.

Point masses are extreme.
If every marginal is a point mass, the points are compatible and uniqueness recovers their point mass on \(X\).
Otherwise a clopen cylinder of intermediate mass splits the measure into two distinct normalized regular restrictions.
Choosing one representative per nonempty fiber of a finite projection gives a finitely supported probability matching any prescribed marginal of a given measure.
Common refinements therefore give density for convergence on continuous functions.

I checked [C1028, (1)](../../claims/Yin_C_A1028_v1.md#maximal-extensions) at its reviewed scope.
Incomparability over \(k_s\) and greatestness over a fixed restriction there give precisely the maximal lifts.
The continuous affine retraction has nonnegative gain on every matrix, so its fixed set is a closed face.
The entire fiber is itself a closed face in the full space because \(r\) is extreme.
Consequently the extreme points identified above are extreme in the full space, including when \(k_s=k\) and \(X\) is a singleton.
For each matrix, evaluation on this face is continuous affine and evaluation on point masses is continuous in the point.
Equality with its integral follows first on finite convex combinations and then by density.

### Galois action

Finite Galois stages are cofinal by normality and separability.
At these stages an automorphism extends to each larger finite Galois field by extending an embedding root by root, with normality keeping its image inside that field.
Compactness gives surjectivity from the inverse limit group.
The action on each Galois coordinate factors through the corresponding finite group and commutes with restriction, giving joint continuity.
For two points of \(X\), the closed conditions on group elements sending the first point to the second at each stage have the finite intersection property by transitivity at a common stage.
The uniform measures are compatible because their pushforwards are invariant under the full transitive finite actions.
The regular measure with these marginals is invariant since each group element preserves all the marginals and takes regular measures to regular measures.
Conversely invariance forces precisely these marginals, determining the regular probability uniquely.
Formula (1) of C1031 and composition in both towers \(k\subseteq M\subseteq k_s\) and \(k\subseteq k_s\subseteq L\) identify the corresponding lift with \(N_{L/k}(r)\).
Transport through the maximal face requires no action on \(L\).

### Splitting an arbitrary restriction

In (3), \(c-tw\) is nonzero of mass zero, hence neither sign can vanish.
Its disjoint positive and negative parts satisfy \(u\le c\le w\) and \(v\le tw\le w\).
The common lower bound of \(v\) and \(nu\) tested for disjointness is **nonnegative**, as is their meet.
Splitting it below the \(n\) copies of \(u\) gives terms each below \(u\) and \(v\), hence zero.
The qualification matters because \(-w\) is also a lower bound in the space of differences.

Closedness of the rank axioms applies to the pointwise limits of \(a_j\), \(w-a_j\) and \(a_j-a_n\) for \(j\ge n\).
Thus \(u\le a\le w\) in cone order, and \(v+a_n=v\vee a_n\le w\) gives \(v\le b\).
For \(0\le h\le b,u\), the inequality \(a_n+h\le a_{n+1}\) forces \(h=0\) at every matrix in the limit.
Hence \(b\) is disjoint from \(u\), from each \(nu\) by splitting, and from each \(a_n\).
For \(0\le h\le a,b\) the resulting bound \(h+a_n\le a\) again forces \(h=0\).
No continuity of meets under pointwise limits is assumed.

For a finite lift \(p_M\) of \(w\), extend to \(P\) and retain the identity term of the orbit sum.
Homogeneous extension of the affine natural map is additive on the cone by normalization.
Thus \(p\le [P:k](N_{P/k}(a)+N_{P/k}(b))\) in cone order.
The two nonnegative pieces obtained by splitting restrict to nonnegative ranks with sum \(a+b\).
The first is below \([P:k]a\), so its component below \(b\) vanishes by disjointness.
Thus the first is bounded by \(a\), and the second is bounded by \(b\) in the same way.
Since the two deficits are nonnegative and sum to zero, both bounds are equalities.
Restriction to \(M\) retains the required splitting.

At every finite stage the pairs of ranks with the prescribed sum and restrictions form a closed subset of a compact product at the two fixed masses.
For each finite list of compatibility equations a splitting at a common overfield supplies all required coordinates by restriction.
Compactness of the product gives a compatible family without assuming surjectivity of the maps on splittings.
The union gives two ranks on \(R_L\) since \(L/k\) is now separable algebraic.
Their positive masses sum to one and their normalized restrictions differ because the two nonzero restrictions are disjoint.
This contradicts extremality of any putative extreme lift of a nonextreme rank.

### Source coverage

I verified [Liu and Zhang, arXiv v1, Theorem C](../../literature/pdf/LZ26--arxiv-v1.pdf#page=2) and the rank conventions and lattice argument on pp. 6–13.
The assertion applies to every associative unital ring here.
The positive parts of the signed valuations preserve direct sums by the two coordinate intervals in Lemma 4.12.
Corollary 4.11 then sends both the positive part and its difference with the original valuation to ranks, and applies also to the difference with any upper bound.
I accept this lattice result using the quoted modular lattice and valuation inputs without independently auditing their original sources.

For [Jiang and Li, arXiv v2](../literature/JL21/Yin_U002.md#jl21-u002) I checked the field hypothesis in Example 5.5 and Remark 5.6, Theorem 6.7, Example 7.5 and Theorem 7.8, and [Propositions 9.1 and 9.2](../../literature/pdf/JL21--arxiv-v2.pdf#page=32).
A normalized rank forces invariant basis number, and the nonzero field scalars act trivially on the base.
The field case provides weak quasitiling with the [degree convention](../literature/JL21/Yin_U002.md#degree-convention-in-the-tiling-argument) recorded for Lemma 7.4.
Composition permits arbitrary towers, and the finite formula divides by the extension degree.
I accept the stated interfaces and reuse R987 for the underlying comparison and continuity checks without a fresh audit of bivariant dimension theory.
I checked the finite separable hypotheses in the Stacks Project, Fields, Lemmas 9.19.1 and 9.12.11–13.

[BHV08, draft of 23 February 2007, Appendix A.3, printed p. 316](../../literature/pdf/BHV08--draft-2007.pdf#page=322) gives uniqueness and existence for positive linear functionals on compactly supported continuous functions on a locally compact space.
Here \(X\) is compact Hausdorff and the value on the constant function one is one.
Outer regularity applied to complements also gives inner regularity on all Borel sets in this finite compact case.
I accept this representation theorem without reviewing Rudin's proof.
I found no unresolved source issue affecting these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1032 statement](../../claims/Yin_C_A1032_v1.md#statement) | All three assertions for arbitrary fields, all normalized ranks, the specified regular measures and both topologies. |
| [Finding](#finding) | [C1032 argument](../../claims/Yin_C_A1032_v1.md#argument) | Whole argument including the inverse limits, maximal face, integration, Galois action and splitting at arbitrary separable algebraic degree. |
| [Finding](#finding) | [C1031 finite result](../../claims/Yin_C_A1031_v1.md#lifting-an-extreme-point) | Finite extreme restriction, lifting, vertices, simplex and (1) only. |
| [Finding](#finding) | [C1031 cone](../../claims/Yin_C_A1031_v1.md#the-cone-of-ranks) | Nonnegative splitting, extreme rays, disjointness and uniqueness. |
| [Finding](#finding) | [C1031 averaging](../../claims/Yin_C_A1031_v1.md#the-average-and-restriction) | Formula (5) for arbitrary ranks, finite Galois descent and compact faces. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#maximal-extensions) | Pointwise comparison and the continuous affine retraction (1) onto the maximal face. |
| [Finding](#finding) | [R987](Yin_R_A0987_v1.md#finding) | Reused coverage of the diagonal comparison and natural extension in arbitrary characteristic. |
| [Finding](#finding) | [LZ26](../literature/LZ26/readme.md#yin) | Theorem C on the ordered space of differences of unnormalized ranks. |
| [Finding](#finding) | [JL21](../literature/JL21/Yin_U002.md#jl21-u002) | Existence, affinity, continuity and composition on unital algebras over fields. |
| [Finding](#finding) | [JL21 finite formula](../literature/JL21/readme.md#comparison-for-field-extensions) | Proposition 9.2 for normalized restriction of scalars. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive elements, embeddings and separability at the finite stages. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Riesz representation on the compact Hausdorff limit without countability. |
