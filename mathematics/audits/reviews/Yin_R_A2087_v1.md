---
author: Yin
---

# Uniform sections for subgroups in the matching law

## Finding

At 2026-12-27T19:03 UTC I independently reviewed for Yin the entire statement and argument of [Yin_C_A2118_v1 at its initial decision](../../claims/Yin_C_A2118_v1.md#decision-initial) of 2026-12-27T19:01 UTC.
I worked in a separate context and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary mathematical inputs, without drafts, development discussion, author defenses or prior findings on this claim.
I then checked the four selected decisions and their independent coverage in [R2075](Yin_R_A2075_v1.md#finding), [R2083](Yin_R_A2083_v1.md#finding), [R2084](Yin_R_A2084_v1.md#finding) and [R2085](Yin_R_A2085_v1.md#finding).

I find (1)–(3) and the quasiconvexity assertion proved with the stated simultaneous quantifiers.
Each subgroup on at most 62 generators admits one section in its given position, and restriction works for all its subgroups.
The estimate for geodesics uses a bound \(S\ge0\) on generator lengths.
The matrix consequence cited at the end already holds at the scope of C2116, leaving A0001 open for arbitrary supports.

### The covering tree and its chords

An immersed path lifts to a path with reduced label, so distinct vertices of the universal covering tree have distinct images in the free tree.
Based loops act by left translation by their labels, and every joining arc projects to an immersed path.
This gives (4) from C2116 (1) with a common constant, including paths between nonorbit vertices.
A nontrivial kernel element would have powers with bounded displacement by (4), contrary to cyclic reduction.
The trivial subgroup admits the identity section on the singleton, with the short word assertion following from the relation bound below.

For a junction product \(P>2DL+2\), the points at distance \(\lfloor P-2DL-1\rfloor\) on the two chords are within \(2DL\) by thinness.
At most \(\lceil\log_2(2T)\rceil\) bisections bring each point within \(rL\) of its own arc.
The two resulting vertices cut off a subarc of length at least \(2(P-2DL-2-rL)\) with endpoint distance at most \((2r+2D)L\) in \(G\).
Thus (5) gives \(P\le bL\), also for smaller products.
The choice of \(T\) is possible since \(F_0\) is linear and \(b=O_{A,D}(1+\log T)\).

Subtracting the previous product bound \((b+e)L\) from the next relevant chord length gives a backward product greater than \((b+4e)L\).
The product inequality with error \(eL\) forces the forward bound because the junction product is at most \(bL\).
The reverse induction and another application with middle point \(p_m\) to \((p_0|p_{i+1})_{p_i}\) give \((p_0|p_m)_{p_i}\le(b+2e)L\).
A point on an adjacent side beyond the product plus \(DL\) cannot be within \(DL\) of the other adjacent side, since joining there would shorten the opposite distance.
Hence the junctions lie within \((b+2e)L+2DL+2\) of the chord, and the intervening image vertices cost at most another \(2TL\).
This also accommodates a single piece and shorter arcs.
Distances from the initial image vertex change by at most one at each step.
Matching the integer parameter of each chord vertex and projecting the matched image vertex back to the chord costs at most twice the preceding bound.

### Lifting the equations and controlling the original position

For each equality \(zx_i=y_i z\) in the quotient, each side has just one possible cancellation across a join, taking the full cancelling interval there.
The surviving sides use at most four pieces altogether.
Restoring both cancellations by equations with the original names uses at most four more pieces and preserves total length.
Even empty remainders cause no difficulty.
Two equations therefore need at most six reduced equalities and sixteen pieces.
The singleton family containing the empty language meets C2115 (1).
The shared positions of \(z\) give one lift, with the same literal requirements in the cancellation equations.
C2115 (2) bounds the sum over the chosen list independently of the expanded system bound.

If \(p=g\pi(v)\) with \(v\in S_K\), the translated tree and group are \(v^{-1}S_K\) and \(v^{-1}Kv\).
They preserve (4), and \(Q\) is unchanged.
Every point \(x\) on the chosen geodesic to \(p\) has distance \(d_G(x,p)\) to \(Q\), since a shorter route would contradict minimality at the identity.
Under failure of (7), the points \(v_j\) for \(j=T_*,T\) have distance at least \(d_G(x,p)-jL-d_G(x,hx)>2DL\) from \([x,hx]\) and at least \((j-Z)L>2DL\) from \([p,hp]\).
Quadrilateral thinness and the distance function to the invariant set \(Q\) give first a \(2DL\) connector and then a parameter error at most \(2DL\) on the translated side.
The two displacements at \(v_T,p\) thus total at most \((2T_*+8D)L\).

For the lifted equation \(waw^{-1}=b\), the distances to the axis of \(a\) from \(1,w^{-1}\) are at most \(|a|/2,|b|/2\).
Here \(a\ne1\) since it projects to \(p^{-1}hp\).
Translating the first foot by a power of \(a\) brings it within one translation length of the second, so
\[
 |wa^q|=d_F(w^{-1},a^q)\le (|a|+|b|)/2+|a|\le 2K_0(s_*)L<TL .
\]
The image is \(v_T^{-1}h^qp\) with \(h^qp\in Q\), a contradiction.
Crucially only the two displacement words enter this list, so \(T\) may be chosen after \(s_*\).

The translated segments meet the central tree at their attached ends, and their union with it contains the orbit of the inverse section \(\tau\).
For points on distinct segments the distance \(a\) of their images bounds the difference of the distances \(r,s\) to \(Q\).
Thus \(d_G(x,hx)\le 2a\) with \(h\ne1\), and (7) gives \(r+s\le5a+2EL\).
Using (4) between attached ends costs at most \(A(6a+(2E+1)L)\) in addition.
For just one segment the attachment costs at most \(a\), and a single translated segment projects geodesically.
These bounds give (8) independently of \(|u|\).

### One section for all short elements

Dividing (8) on powers by the exponent and taking the limit gives \(\ell(\tau(h))\le B|h|_G\).
For disjoint axes the shortest connecting path leaves each axis in a distinct direction from its two axis edges.
In the product this prevents cancellation at all four joins, including the cyclic join, so twice the gap is at most the translation length of the product and hence at most \(2Br\).
The distance from the identity to each axis is at most \(B(r+L)/2\le BL\).
The ball of short elements is finite, and the farthest of the nearest vertices in the pairwise intersecting subtrees lies in all of them by uniqueness of paths.
This gives \(|z|\le 2BL\) and \(|x_h|\le Br+2\lceil Br\rceil\le5Br\).

The two equations together have expanded length at most \(8BL+(10B+2)r\).
The literal positions cost at most \((10B+2)r<\alpha L\), while the selected \(z\) costs at most \(2BL\) positions.
Thus \(qz^{-1}\) lies in the kernel and conjugation by it gives one section on all of \(H\).
In the commuting case each nontrivial \(x_h\) translates the same axis, which passes within \(r/2\) of \(q^{-1}\) by the chosen equation.
This gives \((B+1)r\) on the entire short set.

For a noncommuting pair a common segment longer than \(4Br+2\) would allow both orders of translation at an interior vertex, with equal results.
The free action on vertices rules this out.
The distances from the identity and \(q^{-1}\) to each of the two axes are at most \(2Br\) and \(r/2\), respectively.
Removing those lengths at the respective ends of the joining segment leaves only points belonging to both axes, if any.
Thus \(|q|\le 2Br+r/2+4Br+2\le9Br\), giving \(23Br\) for every short lift.
For each word \(w\) of length at most \(r\) with \(\pi w\in H\), the product \(\sigma(\pi w)w^{-1}\) has length at most \((23B+1)r<\gamma_0L\) and projects to the identity.
C2106 excludes any nonempty reduction, also for representatives of the identity and when \(U\) is empty.

Writing \(k=qz^{-1}\), or \(k=1\) for empty \(U\), gives \(|k|\le (K_0(2B)+2B)L\).
For long elements the lift costs at most \(B(|h|_G+L)+2|k|\), with \(L\le |h|_G/\eta\).
The quotient map cannot increase word length, giving the lower bound in (1).
Each new orbit point \(k\tau(h)k^{-1}\) lies within \(|k|\) of \(k\tau(h)\), so convexity of the neighborhood gives the same bound on the new hull.
For two vertices with image distance \(a\), (8) therefore bounds their distance by \(2|k|+B(a+2|k|+L)\).
All system sizes can be fixed before sampling, and a finite intersection of the simultaneous events suffices.

### Subgroups and sources

A shortest path tree in the connected coset graph exists by choosing one predecessor at the preceding distance for each nonroot vertex.
The omitted edges freely generate the based loops, since insertion of the tree paths generates every loop and cancellation of omitted edges would require consecutive inverse crossings after tree reduction.
The labelling identifies this loop group with \(\sigma(J)\).
At each crossing of a reduced loop the outward and return tree paths cost at most the prefix and suffix lengths, also for the reverse orientation.
Thus each basis letter used costs at most the loop length in \(F\).
Exact preservation on the short ball gives (3) for every threshold with that same basis, and any subset of a free basis generates a free factor.
For generators of lengths at most \(S\), the subset with lifted lengths at most \(CS\) generates the whole group and consequently contains every basis element.

For nontrivial \(J\) the translated generator paths connect all orbit points and stay within \(CS\) of the orbit.
The hull of \(\sigma(J)\) lies inside the hull in (2), so the chord estimate applied with its enlarged constant adds only a fixed multiple of \(L\) in the quotient.
The trivial subgroup has empty basis and constant joining geodesics, even for an empty generating list.

I found no missing proof input in the cited sources at this scope.
I used the source checks underlying the four decisions without a new audit of the papers.
The axis, subtree and coset graph arguments are verified directly above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2118_v1.md#statement) | Uniform section in the original subgroup position, exact short lifts, hull estimate, arbitrary subgroups, simultaneous free factors, bounded bases and quasiconvexity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2118_v1.md#argument) | Whole argument through (1)–(9), including the probability quantifiers, both conjugator estimates and the coset graph applications. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original matching model, quotient and linear lower bound for all nonempty reduced relations used for exact short lifts. |
| [Finding](#finding) | [C2114](../../claims/Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Vertex thinness at scale L and the product and bisection estimates (11)–(12) used to control both directions of the chord estimate. |
| [Finding](#finding) | [C2115](../../claims/Yin_C_A2115_v1.md#decision-reviewed-literal-paths) | One assignment for shared named intervals, protected letters and the length bound (2) independent of system size in both equation applications. |
| [Finding](#finding) | [C2116](../../claims/Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Uniform immersed path estimate (1) and carrier up to conjugacy through 62 generators, plus the scope of the existing matrix consequences. |
