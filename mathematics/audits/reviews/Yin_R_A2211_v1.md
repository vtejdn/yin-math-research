---
author: Yin
---

# Prescribed products on a finite set and the sharp estimate in C2245 v2

## Finding

At 2026-12-29T04:38 UTC a separate agent for Yin independently checked the entire statement and argument of the [initial decision](../../claims/Yin_C_A2245_v2.md#decision-initial).
The reviewer had no part in development or revision and read the fixed proposal and necessary input passages without prior review findings, development discussion or author defenses.
The product assertions, estimate, sharpness and obstruction pass at their stated scopes.

### Derivative and existence

In the basis representation a separation of the graph is a direct sum of column spans, and a direct sum forces each basis expansion to stay within its summand.
The connected graph thus has a spanning tree.
The two signs in the variations give the edge difference \(s_j-s_i\), and the signed incidence sum gives the derivative after fixing one input and omitting the corresponding output coordinate.
The incidence minors used in [C838, (10)](../../claims/Yin_C_A0838_v1.md#a-weighted-graph) are real integers.
Squaring them in Cauchy–Binet with an ordinary transpose keeps coefficient one for trees even with complex edge factors.
Distinct vertex powers of two give distinct edge exponents since the graph is simple.
The exchange on the cycle of the largest differing edge forces uniqueness of the maximum tree, so its leading coefficient survives.
An invertible derivative supplies fixed factors and a linear choice of both variations for every zero-sum target.

The Jacobian with one variable fixed remains invertible at the chosen point since the other variations rescale coordinates by nonzero scalars.
An ordinary open image there excludes polynomial relations.
The equality of transcendence degrees then gives algebraicity of all remaining variables.
After the indicated localization they generate a finite integral extension of an embedded output ring.
Further localization at any allowed output point is nonzero, and the maximal ideal contraction and finite residue field argument yield an actual complex preimage.
This proves density in the usual topology, needed for the limit.

### Estimate and boundary cases

In the greedy basis every nonbasis label follows all its basis neighbors in the chosen order, including ties.
Across the proposed split each crossing edge therefore has ratio at most \(a/b\).
Removing a leaf of a spanning tree of the component graph keeps the remainder connected.
The choice of side for \(S\) puts every crossing edge from \(I\cap S\) to \(J\setminus S\).
Hence the columns in \(S\) use only its basis vertices, and the two induced graphs give exactly the restriction and the quotient by their span.
The cut qualifies for (3), and summing the crossing terms costs at most \(rK\|w\|_1 a/b\), since each \(j\) has at most \(r\) neighbors.
Multiplying the consecutive bounds and using the first basis modulus as the overall minimum gives the claimed exponent \(r-1\).
At rank one the graph is a star and removing one nonbasis leaf gives the required test, also for \(n=2\).
Duality transposes the graph and exchanges the two connected minors on complementary sets, whose sums have equal modulus.
This gives the smaller exponent in (4).
There are finitely many tested sums, so their positive minimum stays bounded away from zero along sufficiently close approximations.
Reciprocal scaling and finite-dimensional compactness now give a solution at the original target.

On the path the signed sum of crossing edges has a nonzero contribution from the largest power in each nonempty class.
The entire small class has modulus sum below \(1/2\), so any large contribution survives and a cut using only small edges has modulus at least \(\epsilon\).
Every vertex sees a large edge.
Tree incidence determines all edge values, and the common neighbor \(j_b\) forces the ratio \(2/\epsilon\) at each of the \(r-1\) steps.
With \(|x_{i_1}y_{j_0}|=1\) this rules out every smaller exponent for the fixed representation as \(\epsilon\) decreases.

### Lifts and obstruction

[C2223](../../claims/Yin_C_A2223_v1.md#keeping-specified-columns-in-a-finite-3-connected-minor) allows any finite prescribed set in the coset.
When deletion disconnects the current configuration, the removed column has a nonzero projection to every component span, since otherwise the original configuration separates.
Each summand embeds after contraction and the minimal expansion gives a circuit through all the summands, retaining connectivity.
For the resulting minor the [restriction and lifting argument](../../claims/Yin_C_A2223_v1.md#lifting-the-two-finite-alternatives) uses density on the full finite union \(E\cup L\) before imposing zeros on \(L\).
Conjugating the relation space gives the bilinear annihilator of the lifted first restriction space.
The second lift vanishes outside the union, and the first vanishes on \(L\).
Both sections are bounded, so (2) follows by taking the minimum over all nonempty proper subsets and increasing the exponent where necessary.
The [operator application](../../claims/Yin_C_A2223_v1.md#applications) supplies the required densities and proper projection.
For integral \(x\), the kernel equations and the translate restrictions with their preimages are rational.
The nonzero polynomial permits a rational specialization and rational right inverse.
One denominator for the fixed factors, lifts of the difference basis and first-factor preimages suffices because the differences generate the integral zero-sum lattice.
Scaling both factors gives the multiplier \(d^2\).

For the six columns the only dependent triples are \(124,235,136\).
The last three have determinant of modulus two and would sum to zero in a binary representation.
Every four-set spans, and no pair of complementary triples is dependent on both sides, giving the required separation bounds.
In particular \(136\) has zero sum, a triangle restriction and a loopless rank-one contraction, so (3) fails.
The product equations give \(t(t+1)(t+2)=(1-t)(t+2)t\) with \(t\) and \(t+2\) nonzero.
Cancellation forces \(t=0\), a contradiction.
This example concerns finite configurations only.

### Source scope

The logarithmic differential vanishes on all row directions exactly when the coordinate quotients lie in the annihilator.
The radial direction contributes zero, and on \(u_j=1\) a form is constant exactly when it annihilates the kernel of the \(j\)-th form.
Thus all members of that parallel class disappear from the affine differential and their total weight is the weight at infinity.
The [recorded Var15 inspection](../literature/Var15/readme.md#yin) supports the comparison of conventions and the stated scope of the counts.
Neither count enters the proof.
The review checked the declared project inputs at their uses and the comparison against that source record.
It did not audit the original article, reprove the input Claims, compare the provenance version or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2245_v2.md#statement) | All finite and group assertions, constants, exceptional sums and comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2245_v2.md#argument) | Whole proof including sharpness, lifting, integral factors and six-site failure. |
| [Finding](#finding) | [C2223](../../claims/Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) | Coset connectivity, labelled minor, duality, lifting and operator hypotheses. |
| [Finding](#finding) | [C838](../../claims/Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | Incidence minors used in (10). |
| [Finding](#finding) | [Var15](../literature/Var15/readme.md#yin) | Recorded convention and comparison only. |
