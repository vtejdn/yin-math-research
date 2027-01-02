---
author: Yin
---
# Original induced site actions and comparison with a regular wreath product

## Finding

On 2027-01-02T06:48 UTC, a separate agent for Yin independently checked the full statement and argument of C3040 v1.
The reviewer had no part in developing the proof and received the fixed mathematics and the task contract in isolation, without prior assessments, reviews, development discussions or author defenses.
The proof establishes the claimed existence of the extensions and the comparison in all three systems.
The choice of extensions matters.

### Extension and stabilizers

The quotient of the tree by \(N'\) has vertices \(\bar g\bar B\) and edges \((\bar g,d)\), since the epimorphism sends \(B\) onto \(\bar B\) and retains the letters.
There are no inversions.
On the induced fibers, traversing an edge and immediately returning undoes both the site bijection on its domain and the sign.
Reduction of a finite path therefore proves uniqueness over each vertex and consistency of orientations, including the prescribed orientation on the identity fiber.
Every site represented by \([g,i]\) is a translate of an old site, which also gives the countability and orbit bounds.

In the subtree for \(x\), equal projected forward edges based at \(gB\) give \(k_1b_1=k_2b_2\) and \(k_2^{-1}k_1\in N\).
Separation of the range orbits forces \(b_1=b_2\).
For reverse edges the same calculation uses the source sites \(a_i\).
In both cases \(gk_2k_1^{-1}g^{-1}\in N'_x\) identifies the lifts.
Only separation within each side of a single letter is used.
The resulting graph map in (2) preserves reduced paths, hence embeds into the quotient tree.
Lifting this subtree first and extending outward gives compatible representatives even for an infinite tree, since each vertex has a finite path to the root.
With trivial edge groups the two tree presentations identify the subgroup as the free product of the corresponding \(gN_i g^{-1}\) inside the free product of the \(gNg^{-1}\).
Splitting each such vertex factor gives the asserted free factor, and its generators have positive sign at \(x\) by the old stabilizer condition.
For transport between old sites, (2) puts \(B\) and \((n')^{-1}B\) in one \(N'_x\)-orbit, so \(n'h\in N'\cap B=N\) for the stated choice of \(h\).
This preserves distinct old orbits, and \(N'_x\cap N=N_x\) preserves properness.

### Finite and combined actions

The list quotient of C3038 retains the free coordinate and is injective on the fixed subgroup at each incidence.
Its kernel therefore has trivial edge stabilizers, and the preceding kernel at the vertex is a free factor even when the quotient graph has cycles.
The same conclusion holds for the free products, and retained direct factors leave the kernel unchanged.
Only the maps of acting groups are needed here.
On the original induced address set, transport within the identity fiber forces membership in \(J_1\), where \(N_2\cap J_1=N_1\) acts trivially through the flip coordinate.
Thus each original address has stabilizer \(N_1\) and the original addresses are separated.
Clock sites are individually fixed by \(N_2\), so separate letters for the optional comparison pairs satisfy the extension hypotheses.

Properness also holds when the additional data group is trivial.
If all unsigned labels were identity, the row and column sums of absolute values would be at most three by C482.
The ordinary norm would then be at most three, and the summed trace in C3034 would count at least \(n_0\) singular values through \(2^{-P/4}\).
Since \(M/(n_0P)=O(P^{-10^{-9}})\), the log absolute determinant would be strictly negative for sufficiently large \(P\), contradicting the nonzero integer determinant.
Thus \(N_1\) contains a nontrivial data group, and its conjugate at the next time vertex is nontrivial with trivial intersection by the edge calculation.

At scale \(j\), injectivity of \(\bar K_j\to\bar B\) identifies the intersection of the new kernel with \(K_j\) with the old kernel there.
Induction preserves its point stabilizers in the identity fiber, now free factors by transitivity.
For each \(d_l\) the height map separates the fixed source sites, while different scales use disjoint target sets and translation by \(a^{-j}\) preserves separation within a pair by normality.
The union of the orbits of the two origins contains the required pairs and their \(K_j\)-translates, in particular an address site with proper stabilizer.
Restriction to this invariant union preserves the stabilizers and the computations on those sites.
The two origins remain separated through the independent line construction, and adjoining four fixed points gives six separated sites for each signed assignment.

The extra sites introduce no extra orbit generators beyond the old representatives at each extension.
The ordinary acting presentations, the retractions used for the lengths and the torsion-free abelian lamp kernels persist.
The finite computations retain their regular laws by subgroup inclusion, and the interval substitutions use only the assigned images of the comparison pair.
In C2622 (5)–(6) all conjugations used on \(D\) are determined on the six coordinates, including the change of sign from interchanging \(z,z'\).
The diagonal elimination therefore retains its identities and bounded lifts.
The six lamps are independent, as are the roots of a common dyadic order on any finite set of distinct coordinates.
Dilation commutes with the signed permutations and gives the same binary word bound.
These checks preserve the stated uniform estimates without any control on the other images of the signed letters.

### Comparison and limits

The final \(K\) is countable and torsion-free with locally indicable quotient by the acting kernel \(N\).
The embedding from C3038 lands in the kernel of an epimorphism \(W\to\mathbb Z\), hence has infinite index.
For the reverse embedding the three distinct free prefixes \(1,v_1,v_2\) give free conjugate data factors at one scale, with two infinite cyclic subgroups from the nonidentity \(g\) by torsion-freeness.
There are at least two position generators even at \(R=2\).
The other scales remain free with these factors in the combined construction.
This places \(W\) inside \(N\), as required for C3039.

All hypotheses of C3039 thus hold for the indicated integral or dyadic lamp module.
Its normal subgroup in \(\Gamma\) is \([N,M]\rtimes N\), with the finitely generated subgroup qualification for embedding into \(V\) in the dyadic case.
The denominator equality includes infinity, determinant class uses finite denominator and omits zero, and the rank-field assertion retains the separate hypothesis of C3039.
The uniform equivalence concerns the property of having bounds for every fixed template with arbitrary labels under a common finite rational denominator.
The transfer may use a larger bounded collection of templates as in C3038 (3).
It gives neither a transfer from \(W\) to \(V\) nor a resolution of the full task.

The cited fixed results supply the mathematical inputs used here, including the tree presentation for infinite graphs recorded in C399 v3.
I found no missing source for a substantive step in the new argument.
This review checks applicability of the upstream results as given and does not independently recertify their proofs, the underlying publications or the reported search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3040 v1 statement](../../claims/Yin_C_A3040_v1.md#statement) | Both assertions, the three choices of action, estimates and all comparison hypotheses. |
| [Finding](#finding) | [C3040 v1 argument](../../claims/Yin_C_A3040_v1.md#argument) | Entire construction, signs, stabilizers, properness, preservation of the systems and both embeddings. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and scope of individual and uniform tests only. |
| [Finding](#finding) | [C3039 v1 statement](../../claims/Yin_C_A3039_v1.md#statement) | Hypotheses on the acting kernel, modules and embeddings, and the precise conclusions used. |
| [Finding](#finding) | [C3038 v1 acting quotients](../../claims/Yin_C_A3038_v1.md#quotienting-the-acting-groups) | Locally indicable quotients, kernel factors and edge injections. |
| [Finding](#finding) | [C3038 v1 embeddings](../../claims/Yin_C_A3038_v1.md#the-two-embeddings) | Free positions and embedding into the kernel of the cyclic projection. |
| [Finding](#finding) | [C3038 v1 uniform estimates](../../claims/Yin_C_A3038_v1.md#uniform-bounds-without-any-length-restriction) | Scope and change of template bounds in (3) as used by C3039. |
| [Finding](#finding) | [C3034 v1 argument](../../claims/Yin_C_A3034_v1.md#argument) | Padded matrix bounds, position factors, original induction, clock, lengths and finite estimates. |
| [Finding](#finding) | [C3035 v1 argument](../../claims/Yin_C_A3035_v1.md#argument) | Scale inclusions, pair assignments, orbit restriction, interval and smooth systems and uniformity. |
| [Finding](#finding) | [C399 v3 tree presentation](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree actions without inversions, compatible sections and free products with trivial edge groups. |
| [Finding](#finding) | [C482 v1 sparse matrix](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Three signed terms per row and column after padding. |
| [Finding](#finding) | [C2622 v1 argument](../../claims/Yin_C_A2622_v1.md#argument) | Six signed coordinates, dyadic tests, word bound and diagonal elimination. |
