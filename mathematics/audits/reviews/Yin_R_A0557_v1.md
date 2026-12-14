---
author: Yin
---

# Independent review of sparse modular factorizations of a central binomial

## Finding

At 2026-12-14T12:54 UTC I independently reviewed for Yin the entire [C607 v1 candidate](../../claims/Yin_C_A0607_v1.md#decision-initial) dated 2026-12-14T12:49 UTC.
The unfiltered Git blob hash was `0f71aa52063516ccc9a658d39b862e3d6dacbf86`.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed input and scope without development dialogue, author defenses or prior findings on C607.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the relevant arguments of C479 and the original sources before consulting [R421](Yin_R_A0421_v1.md#modular-factorizations) and a review format example.

The proof establishes (1), the dimension and entry bounds, (2), the multiplicity estimate and finite constructibility for every prime \(p\ge10000\).
The group and the central element may depend on \(p\).
The bound \(2N\) counts distinct products even when their coefficients later cancel.
The number of occurrences of each product is bounded separately.
The simultaneous integral lift and the determinant questions in A0006 remain outside this finding.

### Incidences and rectangle sizes

Each direction gives \(Q^2\) parallel lines partitioning the \(Q^3\) points.
Two distinct points exclude a four-cycle by uniqueness of the line through them.
A six-cycle would have three pairwise intersecting distinct lines, hence distinct directions.
The three nonzero displacements would give a relation among the three columns of an invertible Vandermonde matrix.

Since \(d\ne0\), two distinct parameters on one line use disjoint coordinate membership trials, even when values of different coordinates coincide.
This gives the binomial law with success probability \(20^{-3}\) for each fixed line.
The logarithms of the two tail estimates per unit \(Q\) are bounded above by \(1/20-(\log 2)/10<-1/100\) and \(((\log 2)-1)/16000<-1/64000\), respectively.
At \(Q=10^8\) one has \(3\log Q<56\) and \(Q/64000>1500\).
The derivative \(3/Q-1/64000\) stays negative thereafter, so the union bound succeeds without independence across lines.

Any \(k\) lines contain at least \(kD\) grid incidences and each point accounts for at most \(D\) of them.
This verifies Hall's condition for the finite family of intersections with the grid.
In the local proof, a shortest path to an unmatched point would augment the matching, while in its absence the reachable lines outnumber their whole neighborhood by one.
Distinct marks therefore exist and remove at most one incidence at any point.
Here \(D-1\ge Q/16000-2\ge4R^2\).
The congruence \(v_l\equiv l\bmod R\) ensures integrality of \(u_l\), with numerator at least \(2R^2-R+1\).
Thus the two rectangles partition all labels at each point, with sides at least \(R\).
The upper bound follows from \(R+1\le 2R\le p/8\), \(v_l<2R\) and \(u_l\le D/R\le p/8\).

### The universal cover and the edge classes

At an apex the two shifted residues determine a unique label, so a circuit in the bipartite link needs at least four edges of angle \(\pi/2\).
At a leg in a tip link the shift determines at most one opposite index since the relevant modulus is at least \(R\).
At an \(x\)-germ the point and label determine the block and the remaining leg.
Consequently the tip maps preserve the absence of immediate reversals.
A nonempty projected closed walk without internal reversals contains a simple cycle by taking a shortest positive segment with equal endpoints.
Its length is at least eight, giving an angular bound of \(2\pi\) both for circuits and for paths joining distinct germs of the same label.

The three vertices of every triangle are distinct and its boundary is embedded.
Barycentric subdivision distinguishes parallel edges by their midpoints and gives a simplicial complex with the same length metric.
The old links are subdivided isometrically, a circuit at a midpoint needs at least two semicircles, and the face centers have circular links of length \(2\pi\).
The lifted complex has finitely many shapes, zero face curvature and zero geodesic curvature along each subedge in every incident triangle.
The completeness statement and Theorem E of Osajda and Przytycki apply including equality in the link bound.
The universal cover is connected and simply connected, so Theorem 2.1 gives \(\mathrm{CAT}(0)\).

For a minimizing sequence of \(h\) the squared distance between any two terms is bounded by twice the sum of their excesses over \(\inf h\).
Completeness, continuity and the same midpoint bound give a unique minimizer.
A finite cyclic deck group preserves the orbit and fixes this point, hence acts trivially.
Thus \(G\) is torsion-free, and the finite complex supplies a finite presentation.

The link convention on pp. 3–4 gives Alexandrov angle \(\pi\) at each reduced turn of a single label, including the case of disconnected germs.
The edges are locally straight away from their endpoints, also through subdivision points.
Theorem 2.2 therefore makes every lifted reduced path of that label geodesic.
This proves injectivity on fundamental groups.
From \(W_0\) the tree path to \(V_u\) uses \(x_{iu0}^{-1}\), and the return from \(W_v\) uses \(x_{i0v}^{-1}x_{i00}\).
The inserted paths to the intermediate vertices cancel, giving exactly the free basis (5).
For fixed \(u,v\), equality of two \(g_{iuv}\) would identify the endpoints of the two lifted edges from the same lift of \(V_u\).
Uniqueness of the geodesic would then identify their projected interiors, impossible for distinct labels.
This last check is needed for multiplicities even though no joint freeness is required.

### The two factors and their products

The based boundary in (4) gives \(g_x=g_L^{-1}g_D\) in this order.
For fixed \(u,v\) the two shifts permute the residue pairs, so every label in a rectangle contributes one product in (6).
The two rectangles give width two at every point.
Distinct grid marks give \(f(a_i)\) equal to the \(i\)-th coordinate vector, and the degree of every product \(f_j f_k\) is below \(3Q/5<Q-1\).
The full line sum vanishes by characteristic \(p\) for the constant and by rescaling for each positive exponent.
The coefficient of \(Y_i\) in block \((j,k)\) of the right side of (7) is thus \(-\sum_{z\in\ell_i\setminus\{a_i\}}f_j(z)f_k(z)=\delta_{ij}\delta_{ik}\).
The signed concatenation has width \(w=2Q^3\).
Left and right multiplication in the stated order and deletion of index zero in each block leave \(M\) of size \(n=N(R-1)\) with entries (5) in its diagonal blocks.

Each \(F_i\) admits the prescribed character by freeness.
The twists by \(\chi_i\) and \(-\chi_i\) are inverse automorphisms of \(F_i\times\langle s\rangle\).
In Diekert and Weiß, Example 3.12, take \(y=\gamma_i^{-1}\) and use the positive twist for conjugation by \(y^{-1}\).
Corollary 3.9 preserves the preceding group and hence all still needed subgroups.
If a Britton-reduced conjugate minimizes the stable letter count and that count is positive, a pinch across the join of two copies would shorten a cyclic permutation.
Its positive powers therefore retain all stable letters by Proposition 3.3 and Remark 3.13(ii).
Finite-order elements are consequently conjugate into the preceding group, proving torsion-freeness by induction.
The finitely many generators of each associated subgroup suffice for its conjugation relations.
Every letter fixes \(s\), which remains central of infinite order.

Conjugation changes precisely the diagonal entries in the nonzero blocks, giving difference \((1-s)e_{iuu}\).
Right multiplication by \(\Delta^{-1}\) cancels the last factor, and (8) uses \(2w\) coordinates.
The multiplication matrices over \(\mathbb F_p\) commute with the images \(gI_2\), so scalar restriction gives \(r=4w=8p^6\) and \(t=2n\).
The bounds \(Q/32000\le D\le Q/16000\) and \(p/2000\le R-1\le p/1000\) give both stated endpoints for \(t\).
Each factor entry after restriction is a scalar multiple of a translate of a single leg sum, hence has at most \(p/8\) terms.

For each fixed output pair the multipliers on either side of \(g_{kuv}\) depend only on the output indices and the chosen half of (8).
Even in the second half, \(\gamma_j^{-1}\) precedes \(e_{jvv}^{-1}\) on the right, independently of the point and rectangle.
Within each half, cancellation of these fixed group multipliers and distinctness of the edge classes recover \(k\) from a product.
There are therefore at most \(2N\) possible group elements.
Each \(k\) appears at precisely \(Q-1\) punctured points before scalar weighting and in one residue pair at each.
The two intermediate basis indices and two halves give at most \(4(Q-1)\) occurrences even if the halves overlap.
Zero scalar entries can only decrease this count.
The grid, matching, rectangle bijections, base paths along a spanning tree and field basis can all be chosen in finite sets.
The construction produces relators and factor entries as finite words without needing to decide equality of arbitrary group words.

### Sources and limits

I found no outstanding source or attribution issue for these uses.
I checked the cited passages in the original editions listed below.
I accept the geometric statements in OP22 and the normal form and embedding in DW13 at the level of statements and applicability, without auditing their general proofs.
Hall's criterion and the fixed-point assertion used in MD26 are proved locally.
I checked the triangle relations, interpolation and link arguments in MD26b and the corresponding parts of C479.
C607 uses the local rectangle and character hypotheses of C479, independently establishing the incidence and Euclidean geometry for the new parameters.
The previous hyperbolic argument and its large prime threshold supply no geometric estimate here.
I did not run the finite search or inspect any Lean development.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0607_v1.md#decision-initial) | The open decision of 2026-12-14T12:49 UTC and its declared inputs at the revision identified above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0607_v1.md#statement) | All primes in range, the group and central element, (1), both dimensions, factor sizes, (2), multiplicities and finite search. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0607_v1.md#argument) | Whole proof from the directions and marks through the Euclidean cover, group extensions, scalar restriction and products before cancellation. |
| [Finding](#finding) | [C479 v1](../../claims/Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) | Rectangle identities, interpolation, normalization and the common multiplier for \(x=s\), including the HNN argument checked in [R421](Yin_R_A0421_v1.md#modular-factorizations). |
| [Finding](#finding) | [Euclidean geometry](../../literature/pdf/OP22.pdf#page=2) | Osajda and Przytycki, published §§1–2, pp. 1–4, completeness, Theorem E, Theorems 2.1–2.2 and the link interpretation of the Alexandrov angle. |
| [Finding](#finding) | [HNN normal form](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Diekert and Weiß, arXiv:1307.8297v3, pp. 22–25, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii), applied at each extension. |
| [Finding](#finding) | [Distinct representatives](../../literature/pdf/Hal35.pdf#page=2) | Hall, Theorem 1, p. 27, for the matching criterion. |
| [Finding](#finding) | [Triangle construction](../../literature/pdf/MD26b.pdf#page=10) | Mghirbi and Douglas, arXiv:2611.36189v1, §§4.2–4.3 and proofs of Lemmas 5.1–5.2, pp. 10–13, for (4)–(7) and the link maps. |
| [Finding](#finding) | [Finite orbit](../../literature/pdf/MD26.pdf#page=35) | Mghirbi and Douglas, arXiv:2611.04599v1, proof of Theorem D, p. 35, attribution for the finite subgroup fixed-point fact. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the modular construction relative to the integral lower-bound questions. |
