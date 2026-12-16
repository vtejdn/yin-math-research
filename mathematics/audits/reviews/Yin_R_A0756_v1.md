---
author: Yin
---

# Independent review of the angle obstruction for paths of character projections

## Finding

At 2026-12-16T16:20 UTC I checked the entire statement and argument of [C804 v1](../../claims/Yin_C_A0804_v1.md#decision-initial) at Git blob `ebcec6bb5b98ef0853771e7d3b525d85b059b06d` as an isolated agent for Yin with no role in developing the proof.
I formed my first findings from the mathematics, the needed parts of C800 and the two original texts before consulting the assessments.
I relied on no prior review.
I find the angle obstruction, both metric consequences and the stated amenable extension proved.
The obstruction concerns the complex with all paths included and leaves existence of a vanishing triple open.

For the input from [C800](../../claims/Yin_C_A0800_v1.md#coset-equations), choosing a common representative on each adjacent intersection gives the inner product modulus \(1/\sqrt{ab}\) or \(1/\sqrt{cd}\) in C804 notation.
All these entries are nonzero by compatibility.
At outer degree one the kernel equations kill the inputs, and at degree two they propagate constant modulus along the component.
The latter component contains infinitely many middle cosets because the subgroup generated with \(F\) properly contains \(F\) of maximal finite order.
Square summability and the adjoint argument therefore force \(a,c\ge3\) under (1).
Each intervening coset gives one nonzero term in the matrix coefficient between the outer character lines, so vanishing forces multiplicity at least two at every outer edge.

The stabilizer of an outer coset permutes its points transitively and hence acts transitively on the adjacent middle cosets.
Including every path gives the outer link parameters \((a,d),(c,b)\) and the complete middle link.
For each triangle orbit the number incident at a fixed vertex of a given type is the vertex stabilizer order divided by the triangle stabilizer order.
Normalizing cancels the numerator and gives the same orbit weights at all three types.
Each middle link edge lies in \((b-1)(d-1)\) four-cycles, yielding the middle mean bound.

In the first graph estimate each edge has unit total weight in either position.
The four-cycle test permits at most one positive deficit per pair.
A deficit with weighted value above \(1/2\) requires a degree-two witness, which cannot also witness a pair involving a third vertex.
If both pairs involving that third vertex have positive deficits, their paths share a middle vertex of degree at least three or complete a simple six-cycle with the first path.
Both cases give the required sum bound, and equal row sums give \(2X<n\) strictly.

In the second estimate uniformity holds separately at each orientation by summing the incoming probabilities.
The \(i\) departures from the first side give the conditional path probability bound, while the mean length \(i\mu\) uses the uniform start.
The indicator of length at least one is bounded by the length.
Positive lengths and the circuit bound exclude repeats and endpoint collisions among nonbacktracking walks of length less than one from that start, giving (4) after averaging.
For \(j=2\) the endpoint differences after multiplication by \(n\) are \(D(D-2)/2\) and \(D(D^2-7D/2+2)\), both positive for \(D\ge3\).
For \(k=2\) the excess over \(3D\) is \(1+D(D^2-10)/4\), positive even at \(D=3\).
The new term at the next \(k\) exceeds \(D\) and all retained terms increase.
Thus both strict estimates hold, including the shared case \(n=D\) by the first estimate.

The reciprocal identity for \(f\) and \(ac\le bd\) force the two outer means to sum to more than \(\pi/2\), contradicting (2) since the middle mean is at least \(\pi/2\).
For the right action, translating a corner by \(h\) changes its orbit function from \(g\mapsto A(g)\) to \(g\mapsto A(hg)\).
The triangle bound gives boundedness, and a left invariant mean preserves the common positive lower bound and every finite circuit inequality.

**Source checks.**
I checked [Babu and Radhakrishnan, arXiv:1011.1058v1, §3.1, p. 2](../../literature/pdf/BR10b--arxiv-v1.pdf#page=2) for the distinct-endpoint argument.
C804 supplies the metric cutoff and its probability estimate itself.
I accept [McCammond, author manuscript of 9 August 2004, Theorem 1.14, p. 6](../../literature/pdf/McC09--author.pdf#page=6) at statement level without rechecking the underlying link theorem.
The [compactness convention on p. 5](../../literature/pdf/McC09--author.pdf#page=5) suffices here.
At a vertex the finite closed star has the ambient germ and the full link.
Elsewhere in that star each point has a neighborhood in a single triangle or in a finite union of triangles glued along one common radial edge.
These compact models have tree vertex links and hence are locally \(\mathrm{CAT}(\kappa)\) by the same theorem for \(\kappa=0,-1\).
Thus ambient local curvature at the center makes the entire closed star locally \(\mathrm{CAT}(\kappa)\).
The theorem excludes short closed local geodesics in its central link, where every simple circuit is locally geodesic.
Triangle angles in either model are positive with sum at most \(\pi\), so an invariant metric would give the excluded assignment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0804_v1.md#statement) | Full path complex, invariant angles, both local curvature bounds and uniformly positive angles for amenable groups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0804_v1.md#argument) | Complete path and orbit counts, both strict graph estimates, their combination and averaging over the right action. |
| [Finding](#finding) | [C800](../../claims/Yin_C_A0800_v1.md#decision-reviewed-three-projections) | Adjacent character overlaps and injectivity at outer index at most two on either side. |
| [Finding](#finding) | [McC09](../../literature/pdf/McC09--author.pdf#page=6) | Theorem 1.14 applied to finite stars for the necessary circuit bound. |
| [Finding](#finding) | [BR10b](../../literature/pdf/BR10b--arxiv-v1.pdf#page=2) | Section 3.1 for counting nonbacktracking paths with distinct endpoints. |
