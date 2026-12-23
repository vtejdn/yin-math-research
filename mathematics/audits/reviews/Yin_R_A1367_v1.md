---
author: Yin
---
# One-sided amalgamation on hyperbolic graphs and the rank consequences

## Finding

At 2026-12-23T12:44 UTC I independently checked the full statement and argument of [C1411 v1 at its initial decision](../../claims/Yin_C_A1411_v1.md#decision-initial) for Yin.
I worked in a separate context, took no part in developing the proof and received the fixed proposal and access to its mathematical prerequisites without proposer discussions, defenses or prior findings on the proposal.
The proof establishes all the stated conclusions.

### The matching and the median

The finite generating sets obtained by approximating geodesics concern the edge group alone.
For example, the kernel of \(F(a,b)\to\mathbb Z\) taking \(a\) to \(1\) and \(b\) to \(0\) acts freely on the Cayley tree.
Its quotient is a line with a loop at each vertex, giving infinitely many free generators.

On the sampled geodesic for an edge orbit, successive approximations have distance at most \(2r+1\), and two samples \(i,j\) have distance at least \(|i-j|-2r\).
Freeness and finite balls give finitely many increments and identify both orbits bijectively with the group.
Comparison of the two word metrics preserves the linear lower bound up to uniform constants.
The bounded steps control interpolation on each unit interval, so stability applies intrinsically in the receiving graph.
The matching edges then give the claimed Hausdorff comparison in \(Z\) before its hyperbolicity is known.
The coset tree and connected fibers give connectivity, and a vertex determines at most one matching edge since its chosen basepoint has trivial stabilizer.
A vertex stabilizer in the new action is conjugate to the old trivial one.

For two distinct incidences on the \(X\) side each possible \(k=c^{-1}ad\) lies outside \(C\) in a fixed finite displacement set.
For fixed \(k,k'\) and \(v,w\in C\cap kC(k')^{-1}\), we have \(vw^{-1}\in C\cap kCk^{-1}\), a finite group by (1).
The resulting finite list of possible \(c^{-1}c'\) bounds the diameter in (2) after adding \(2s\).
This argument is uniform over the cosets even for infinitely many incidences.

On a segment to a nearest point, distance to the set equals remaining length by the triangle inequality.
This proves the exclusion near the opposite quasiconvex side in the projection triangle.
In the projection quadrilateral only end intervals of length at most \(r+4\delta\) can be close to the projection legs.
The middle has diameter bounded by \(M(r+2\delta)\), with a bounded rounding allowance.
Hence the nearest projection of \(b\) lies uniformly close to \(p\) in (3), since \(p\) is a projection of \(q\).
Applying the triangle comparison first at that projection and then at \(q\) gives both Hausdorff inclusions.
Singletons and coinciding closest points cause no exception.

At a \(Y\) median each incoming point is fixed along both routes using the arm.
At an \(X\) median the entry into the preceding \(Y\) is still fixed.
Projecting that entry once toward the median yields a common initial segment up to bounded error.
Only the residual segment between orbit points needs transfer, and its matched endpoints are precisely the fixed arm point and the route's closest-pair point.
Thus (3) compares the remaining middle with one side of the triangle on the three fixed points.
This uses distinct incidences only for two nonempty arms, allows any empty arms and incurs no error depending on arm length.
For adjacent endpoints the intrinsic edge or the unique prescribed matching gives diameter at most one.
Bowditch's two hypotheses therefore hold.

The Hausdorff conclusion gives quasiconvexity for each fiber and its intrinsically quasiconvex subsets.
For an excursion of length at most \(L\) the first return crosses the same tree edge, so induction at \(L-2\) bounds distance in the adjacent fiber and the inverse matching bounds the replacement length.
The resulting bound for fixed \(L\) suffices since consecutive ambient geodesic vertices approximated within \(D\) in the fiber have ambient separation at most \(2D+1\).
This proves linear intrinsic control, including for noncocompact actions.

### Cyclic groups, trees and ranks

Uniform properness extends over edges by rounding to a vertex at cost at most one in displacement.
Finite index gives a bounded cylinder quotient under the cyclic group, and changing the basepoint moves its orbit a bounded distance.
The cylinder's product inequality gives quasiconvexity on geodesics.
In the torsion-free case inversion of the normal cyclic core contradicts commutation with a nonzero power.
Permutation of the transversal makes the exponent sum additive.
It is injective since its restriction to the core multiplies exponents by the index and every nonidentity element has a nonidentity power in the core.
An infinite intersection of maximal cyclic groups forces equality by uniqueness for a common nonidentity element, and a normalizer preserves the endpoint pair.

In the rooted case the new vertex supplies the required side.
In the bipartite case an unused first-side subgroup meets every incident edge stabilizer of the partial tree in a finite group, including conjugates within the vertex stabilizer.
Moving the vertex forces the intersection to fix the first edge of the joining segment.
This proves almost malnormality in the partial group containing the first-side vertex.
Quasiconvexity persists at each joining by the intrinsic path comparison.

The orbit graph and lift in C1356 use only injective edge maps and normal forms.
Finite support puts every matrix over the kernel intersection into one finite stage.
Restriction of the constructed action there satisfies C1165(1), with \(x\cdot h=h^{-1}x\) for the right action convention.
Right cosets preserve the kernel trace, and rank equals the column count minus that trace.
No uniform graph constants across stages are needed.
The quotient embeds in a free group and is locally indicable, as required by C399 v3.
The division criterion applies in the actual affiliated ring, where nonzero division-ring elements are units and their relative inverses are ordinary inverses.
This gives equality with the star-regular closure and C131's test with existential fractions on each finite marking.

### Sources and limits

I checked the statements in Coulon and Osin, pp. 21–23, Bridson and Haefliger, p. 401, and Bowditch, pp. 275–276, against the applications above.
I found no missing source input.
The comparison with Dahmani concerns the earlier word-hyperbolic setting only.
I used the established project results at the interfaces below without reauditing the source proofs or the full prerequisite chains.
This finding concerns the claim alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1411_v1.md#statement) | Single amalgam, cyclic subgroups, both sufficient tree conditions, arbitrary finite joining orders satisfying the hypothesis and all subgroup rank and closure conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1411_v1.md#argument) | Whole proof, including transfer, overlap, both median cases, intrinsic lengths, successive joinings and the ordinary cover. |
| [Finding](#finding) | [CO19](../literature/CO19/readme.md#yin) | Section 2 on loxodromics, cylinders and endpoint stabilizers, and Proposition 3.3 on actions free on vertices. |
| [Finding](#finding) | [BH99](../literature/BH99/readme.md#yin) | Theorem III.H.1.7 for interpolated matched samples. |
| [Finding](#finding) | [Bow14](../literature/Bow14/readme.md#yin) | Proposition 3.1 for connected paths, including Hausdorff distance to any geodesic. |
| [Finding](#finding) | [C399 v2](../../claims/Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Coset trees, stabilizers, subgroup traces and the division criterion. |
| [Finding](#finding) | [C1356](../../claims/Yin_C_A1356_v1.md#decision-reviewed-finite-subtrees) | Identification and directed union of the kernel on the ordinary cover. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 1 for untwisted finite matrices in torsion-free subgroups at each stage. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Conclusion 1 with locally indicable quotient. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted finite-rank test under equality of the two closures. |
