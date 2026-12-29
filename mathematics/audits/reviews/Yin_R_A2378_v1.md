---
author: Yin
---

# Independent review of the matching trace and rank faces

## Finding

On 2026-12-29T18:26 UTC I independently reviewed the entire statement and argument of [C2408 v1](../../claims/Yin_C_A2408_v1.md#statement) for Yin.
I worked in an isolated agent context outside proof development, with the fixed Claim, the relevant Task contract, the rules and the mathematical inputs.
I received no prior verdict on this Claim, development discussion or author defense.
At checkout revision `51df165c58c34d839f49f65ce434cb24be5fb489` the working copies of C2408 v1 and C2405 v1 had Git blob identifiers `353cf6c8bafc120fc89f61a57d572282008438ff` and `5c884762a8435c7cbd26832da9b40dc8e42eb36f`, respectively.

**Verdict.** The proof establishes both parts of the statement, including the choice of a single countable field before the space and cutoff are specified.
I found no unresolved premise for these conclusions.
The review covers the trace and rank comparison for [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) only.
It gives no assessment of Task completion.

### Restriction and refinement

For each fixed matrix and positive gap, the forbidden midpoint test is closed on the product of the compact parameter set and two compact boxes.
Each individual rank axiom and midpoint equality uses only finitely many matrices.
A finite inconsistent subfamily therefore works uniformly over the entire compact set.
Once the entries of all matrices in that subfamily are present, a violating decomposition on the smaller ring would satisfy the finite constraints regardless of how the remaining box coordinates are filled.
This argument requires no extension of a rank to the larger ring.
The separate one-box test for pointwise domination works even for an empty parameter set.
Every matrix over the union occurs at a finite stage, and every positive discrepancy exceeds some \(1/n\).
Generating a field with the conjugates at each stage preserves countability and all previous tests.

I checked [Liu and Zhang, Theorem C](../../literature/pdf/LZ26--arxiv-v1.pdf#page=2) in arXiv v1 against Definition 4.1 and the argument on pp. 8–13.
The order used for refinement requires the difference to be an unnormalized rank.
In particular, the chain formula for the positive part respects the two coordinate intervals of a direct sum, and the valuation identity then gives additivity on that sum.
Evaluation on image formulas recovers the rank inequalities and the least upper bound in this order.
I accept the lattice and simplex conclusions for both unital group rings, using the cited valuation and simplex criteria without reauditing their original proofs.
The lattice splitting in the Claim distributes one row among the available columns, after which subtraction leaves the same problem for the remaining rows.

For traces the form associated to a dominated functional is bounded by the product of the two Hilbert space norms, including when the total trace has a null space before taking the quotient.
Commutation with both actions recovers traciality in the converse construction.
The estimate \(\lvert\tau(c^*ba)\rvert\le\|c\|\|b\|_2\|a\|_2\) for the total trace makes the two iterated limits agree by joint continuity on the two Hilbert space factors.
Thus the contractions commute on the vector represented by the algebra unit and consequently on the dense algebra.
Their products are positive and have the required two sets of sums.

### Closed faces and uniqueness

Both normalized bases are compact in the indicated topologies, with mass given by evaluation at the unit.
For compact metrizable \(L\), the regular probabilities form a compact space and the barycenter is continuous by testing with continuous linear functionals.
These tests determine convergence on a compact base even in a nonmetrizable ambient space, since they separate points.
The interval of measures dominated by a finite measure is weak star compact by positivity and the mass bound.

For a positive summand of a barycenter, refinement against a finite partition gives the required cell ratios in \([0,1]\).
For a fixed test \(f\), cells of ratio below \(\epsilon\) contribute at most \(2\epsilon\lambda(L)\sup_B|f|\) to the error.
On the other cells any persistent discrepancy would survive in a subnet whose normalized cell barycenters converge to a point of \(L\) and whose first components retain positive weight.
Every point of \(L\) is extreme in the ambient base.
Extremality forces that component to equal the barycenter, also when the limiting weight is one.
The resulting dominated measure represents the summand, so normalizing both terms of any proper decomposition proves the face property.

A nonzero positive common lower bound for the barycenters of measures on disjoint compact sets would give cells on the first set with ratios bounded below by the total mass ratio.
The normalized summands also lie in the closed convex hull of the second set by domination.
Passing to a subnet would put a point of the first set in that hull, impossible by separation of a different support point and splitting the probability there.
For two distinct probabilities with equal barycenter the Jordan parts give mutually singular probabilities after normalization.
Refining their restrictions of mass greater than \(3/4\) on disjoint compact sets against their complements forces a common entry of mass greater than \(1/2\).
This proves uniqueness.
For any closed face containing a barycenter, shrinking positive-mass neighborhoods recover each support point from normalized restrictions in the face.

### Joint realization and exposure

I checked the interfaces of C2405 v1 and C2393 v2 using their proved statements, without repeating their full proof reviews.
For scalar coefficients every normalized rank restricts to ordinary matrix rank by elimination, so the greatest rank in C977 applies to all ranks on the free group ring.
The matrices of C2405 (1) survive over \(\mathbb Q(\mathrm i)G\).
Successive differences of the doubled deficits recover the finite masses and hence the remaining mass at infinity.
For the first positive finite mass the next deficit lies in \((0,1/2]\), which rules out an integer rank even after restriction.
The compact family for \(J_2\) includes all the tails used later.

The embedding weights at finite indices sum to at most \(a(x)\) and have uniformly summable tails.
The first weight determines \(a(x)\), and away from its possible single zero the dense sequence of distance tests separates points.
This covers singleton spaces and both choices at infinity.
For integer \(N\ge1\) the tail \(J_{2N+2}\) gives exactly the hypothesis of C2405 (2).
If a real cutoff is allowed, its ceiling suffices.
Agreement includes every scalar, giving faithfulness since the regular representation is injective on the group ring and its trace is faithful.

For an \(h\)-by-\(d\) matrix \(M\) the resolvent tests on \(M^*M\) increase to its support projection in the tracial representation.
By polar decomposition the summed trace of this projection equals the range dimension of \(M\).
The scalar tests are continuous in the trace and bounded by \(d\).
Monotone convergence identifies each mixture rank with the rank of the mixture trace, coordinate by coordinate.
The three barycenter homeomorphisms therefore intertwine both trace maps and restriction, without requiring global continuity of trace ranks.
The support rule and C2393 v2 now give the two exact intersections with the division face.

There are countably many matrix coordinates on \(kG\), so the nonempty rank simplex there is metrizable.
Its constructed face is proper since the trivial representation has rank zero on \(r-1\).
I checked [Edwards, Proposition 2, p. 126](../../literature/pdf/Edw67.pdf#page=6) for the entire closed \(G_\delta\) face.
The negative of the stated affine function attains its maximum precisely there.
I accept this proposition at statement level and use the recorded standard compactness and measure representation results at their cited scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2408 v1 statement](../../claims/Yin_C_A2408_v1.md#statement) | Both simultaneous face constructions and the general countable restriction principle, with all quantifiers and topologies. |
| [Finding](#finding) | [C2408 v1 argument](../../claims/Yin_C_A2408_v1.md#argument) | Entire proof from finite rank constraints through refinement, domination, uniqueness, support, embedding, mixtures, agreement and exposure. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Tracial comparison with the scalar rank spectrum on these two group rings only. |
| [Finding](#finding) | [C2393 v2](../../claims/Yin_C_A2393_v2.md#decision-reviewed-division-face) | Closed face with precisely the integer ranks as its extreme points on either ring. |
| [Finding](#finding) | [C2405 v1](../../claims/Yin_C_A2405_v1.md#decision-reviewed-induced-free-ranks) | Continuous compact extreme families, matching summed trace dimensions, deficits on matrices over the Gaussian rational group ring and tail agreement. |
| [Finding](#finding) | [C977 v1](../../claims/Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) | Scalar coefficient specialization underlying the pointwise maximum used in C2405. |
| [Finding](#finding) | [C2361 v1](../../claims/Yin_C_A2361_v1.md#logarithmic-growth-gives-a-rank) | Comparison of the support projection with the normalized trace rank convention. |
| [Finding](#finding) | [LZ26 v1](../../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C, Definition 4.1 and the argument for the cone order and normalized simplex. |
| [Finding](#finding) | [Edw67](../literature/Edw67/readme.md#yin) | Proposition 2 applied to a closed face which is a countable intersection of open sets. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of positive functionals on compact metric spaces. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Product compactness, pointwise topology and compact to Hausdorff homeomorphism criterion. |
