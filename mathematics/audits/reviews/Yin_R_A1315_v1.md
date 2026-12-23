---
author: Yin
---

# Independent review of the revised six-generator triangle and quotient tests

## Finding

At 2026-12-23T05:52 UTC I accept the [statement](../../claims/Yin_C_A1359_v2.md#statement) and [whole argument](../../claims/Yin_C_A1359_v2.md#argument) of C1359 v2, including the repair of the local injections.
I reviewed the version bearing the initial decision of 2026-12-23T05:48 in an isolated agent context, with no role in the development or repair.
I read v2, consulted the [prior independent objection and checks on v1](Yin_R_A1314_v1.md#finding), compared the two versions and checked the argument and its inputs at the scopes below.
I received no development discussion or other verdict on this proof.
The statement and presentations agree with v1.
The conditional conclusions in the earlier review required a fresh check because the new proof dispenses with the asserted global intersections.

### Local injections and the metric complex

The [abstract pair presentation](../../claims/Yin_C_A1359_v2.md#a-triangle-of-three-groups) gives (6) before passage to any triangle quotient.
Left translation takes the commuting sites \(1,g\) to \(v,vg\), and the reverse map sends each site to the corresponding conjugate.
Thus each incident edge group embeds in its corner group, with trivial intersection of the two images by projection to \(B\).
These inclusions and the trivial face maps meet the compatibility condition in [BH99](../literature/BH99/readme.md#yin), II.12.11.
The universal property in II.12.12–13 identifies the direct limit with (5), since the three abstract pairs impose exactly the three families of commutations.

I checked the 1999 volume at II.12.26–29, pp. 388–390.
In the bipartite graph of II.12.29 the edge set here is \(W_i\) because the face group is trivial.
The graph is connected by generation and simple by the intersection inside the abstract pair.
In a four-cycle the \(B\)-letters must be inverse, leaving nonidentity letters at the distinct sites \(1,b\), impossible by projection to site \(1\).
Every circuit therefore has length at least \(6(\pi/3)=2\pi\), unchanged by subdivision.

There is a sign discrepancy in the source.
The [top of p. 390](../../literature/pdf/BH99.pdf#page=413) prints \(2\pi\ge\alpha\,\mathrm{girth}(\mathcal G)\), opposite to the criterion used in its next example.
I accept the graph description on p. 389 and the lower bound on circuit length from the [metric graph criterion at II.5.6, p. 207](../../literature/pdf/BH99.pdf#page=230).
This gives precisely the CAT(1) links required by II.12.27(2), independently of the reversed inequality.
The underlying triangle has no boundary identifications, its subdivision has finitely many shapes and it is simply connected.
The first assertion of II.12.28 thus applies at curvature zero, also for infinite local groups.
Strict developability gives injectivity in the direct limit by II.12.14–15 and the criterion preceding II.12.18.
This closes the [gap in v1](Yin_R_A1314_v1.md#the-failed-retractions).

I checked the coset poset in II.12.18, pp. 381–382, against the [subdivided complex](../../claims/Yin_C_A1359_v2.md#finite-subgroups-of-the-triangle).
A flag has a common representative from its smallest coset, so sits in a chamber.
Distinct face types within that chamber and the use of flags avoid any need to recover a face from its original endpoints.
The corner links are the local graphs just checked.
At a midpoint distinct pages share the two edge directions and otherwise give separate semicircles, and the center link is a full circle.

Finite shapes bound the Lipschitz constants of the barycentric coordinates on all pieces and hence in the length metric.
Near any point of an open star, sufficiently short paths stay there, so the simplexwise contractions to the vertex are continuous there as well.
The finite star subdivision of a loop therefore reduces it to an edge loop even at infinite valence.
Replacing successive chambers at a corner uses exactly the two generating groups of \(W_i\), with each intervening center and midpoint in the closed star of that corner.
Each multiplication relator or relation (5) likewise contracts in a corner star.
The action is free on chamber centers, so closed transition paths read trivial words and this proves simple connectivity.
I verified I.7.13, I.7.19, II.5.4 and II.5.6 for this complete CAT(0) conclusion.
The finite group fixed point of II.2.8(1) determines a unique original open face whose stabilizer is conjugate into a corner group.
This argument avoids the extra finiteness hypothesis in the second assertion of II.12.28.

### Torsion and words

The [site amalgam](../../claims/Yin_C_A0531_v1.md#group-constructions) uses valid retractions within a graph product.
Induction on a finite set of sites containing all syllables conjugates any finite subgroup into a clique product, using projection to the link in the factor containing the removed site.
In \(W_1\) the projection to \(S_2\) is trivial on a finite subgroup, whose order then divides the product of the orders of its clique projections.
In \(W_2\) both kernel and quotient are torsion-free, and in \(W_3\) the kernel is torsion-free.
The maximum clique size \(2\le r\le5\) for \(S_2\) is independent of \(L\).
A clique of this size supplies \(L^r\) and realizes \(|F|^r\) for each finite \(F\le L\), giving the asserted least common multiple even when infinite.

For the [word test](../../claims/Yin_C_A1359_v2.md#deciding-words), the site amalgam reduces words by comparison to link retractions.
In \(fb\) coordinates the two one-factor tests are exact, and \(AB,BA\) require support at \(1,b\) respectively.
For \(ABA\) the two site projections determine the only possible ordered product when \(b\ne1\), with a single-site test for \(b=1\).
For \(BAB\) any nontrivial single-site component must occur among the sites of the input.
Following successive common representatives shows that each alternating product test decides existence of an endpoint path of the corresponding type.
Paths of at most two full intermediate edges and the direct arc in a shared edge cover every possible shortcut of length less than \(\pi\) between link directions.
The two residual angles have sum at most \(2\pi/3\), so algebraic comparison of their combined cosine decides the threshold including equality.

Injectivity makes the supplied changes of chamber label unambiguous in the local groups.
I checked I.5.6, I.7.16 and II.1.4 for the local and global geodesic tests.
The cone metric truncates angular distance at \(\pi\), precisely the cutoff for a minimizing passage through the vertex.
At an open edge the two distinct pages unfold to a plane, with opposite directions required for continuation along the edge.
Each successful positive-length certificate thus separates the centers.
Conversely the geodesic between distinct centers is locally radial on either side of every point in a small cone neighborhood.
Compactness of its parameter interval gives finitely many pieces, and unfolding between original vertices or the given centers gives algebraic endpoints and crossings.
An interval lying on an edge needs no interior cut.
The finite certificates and their equality proofs are enumerable with the singleton word tests, so dovetailing with the trivial-word search costs no new jump.

### Unchanged inputs and consequences

I confirmed the unchanged [central argument, lists and tree checks](Yin_R_A1314_v1.md#parts-independent-of-the-missing-step) on v2.
The [C765 level](../../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) permits characteristic five and restriction of scalars preserves the width ratio.
For a target satisfying \(D\), the first deficit term at five in [C663 (2)](../../claims/Yin_C_A0663_v1.md#statement) contradicts the upper bound \(1/32\) for every nonidentity image of \(z\), since the finite cyclic logarithm is \((\log l)/l\) and the infinite-order rank is one.
I accept the [sofic determinant calculation](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes), [Kazhdan facts](../../claims/Yin_C_A0707_v1.md#two-finitely-presented-sources-for-the-tests) and [cyclic centralizers](../../ledger/Yin_L_A0099_v1.md#the-orbits-of-the-two-cyclic-subgroups) in the stated target classes.
The residue pattern survives the empty marking and deletion of \(L\) in each projected column.
The [C561 parsing argument](../../claims/Yin_C_A0561_v1.md#word-tests) works with the fixed cyclic tests decided by \(0'\) and the lifted equality checked with \(B_L\oplus0'\).
I used the [amalgam normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [Bass–Serre action](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) at the cited scopes.
The central labels vanish and rows three and four kill the two generators.
The commuting conjugate would act trivially on the axis of any translation in \(S_i\), contradicting the presence of the conjugate translation.
The bridge argument then forces the three fixed subtrees to meet.
The relator prefix table, this fixed vertex and projection to extension quotients give the target closure assertions.

I checked the [applications](../../claims/Yin_C_A1359_v2.md#applying-the-tests) with the actual embeddings.
[C561](../../claims/Yin_C_A0561_v1.md#statement) gives the two-letter input with unchanged finite subgroup orders, word degree and finite presentability when applicable.
Right cosets preserve the regular trace and tensor products multiply ranks, giving the power divisibility in the [rank group](../../claims/Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) by expansion of an integral combination for \(1/d(Q)\).
Inclusion alone suffices for infinite denominator.
Finite subgroup averages force \(\ell\mid d\), so iteration amplifies any finite ratio above one.
The fixed tests use [C414](../../claims/Yin_C_A0414_v1.md#two-choices-of-word-problem) and [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) in their respective classes.
If A0001 fails while the finitely presented assertion holds, [C447](../../claims/Yin_C_A0447_v1.md#statement) at \(X=0'\) supplies exactly the overgroup obstruction since (1) gives degree \(0'\) on the quotient.
The projection remains in the regular closure by subgroup inclusion, contradicting [C131](../../claims/Yin_C_A0131_v1.md#statement) under the proposed detection.
Subgroup inclusion preserves the original spectral measures and coefficient norms.
For uniform torsion-free tests the infimum in C561 (2) passes through \(V(U)\le P_{\rm fp}\) by inclusion in both comparisons, without an attainment claim.

I checked [Chiodo, arXiv v4](../literature/Chi14/readme.md#yin), Theorem 2.2, Proposition 3.8 and the construction of Theorem 3.9, with the positive power convention of C413.
The recursive free product preceding the embedding already contains a copy of the output as a factor, giving mutual rank group inclusions.
The output contains \(P_0\), excluding membership in \(\mathcal X\).
[C746](../../claims/Yin_C_A0746_v1.md#statement) supplies the separate denominator comparison only.

I accept the external results at these checked statements and applications, with the printed inequality qualification above.
I found no missing substantive source input.
Cornulier and Kar serve only as background.
I did not re-audit the full proofs of the established inputs or assess completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1359_v2.md#statement) | All target operations, fixed presentation, quotient properties and stated consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1359_v2.md#argument) | Whole argument including the replacement for deletion, metric development, torsion, word tests, applications and cited interfaces. |
