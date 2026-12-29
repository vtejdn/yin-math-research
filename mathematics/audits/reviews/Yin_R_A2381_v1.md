---
author: Yin
---

# Closed faces of tensor products and the rank counterexamples

## Finding

**2026-12-29T18:40 UTC.**
The independent review supports all three assertions of [C2411 v1](../../claims/Yin_C_A2411_v1.md#statement) and its negative answer to the question on p. 658 of GH86.
I found no unresolved mathematical or source dependency for this conclusion.

An agent outside proof development performed this initial review in isolation for Yin.
The inputs were the entire working Claim (Git blob `4a79e97fe77ac4109a2b15c168d942649ce248a2`), the relevant Task scope and the mathematical and source inputs below.
The Task and earlier Claims were checked at `ee86f366bc85c4eb0e501549e3d6890593b3e942`.
No development discussion, draft, strategy or prior verdict on C2411 was supplied or consulted.
The review concerns the Choquet simplex question among the [working milestones](../../tasks/Yin_T_A0009_v6.md#flexible-working-milestones).
It neither classifies all rank spectra nor establishes completion of A0009 v6.

### Tensor convention and source checks

I checked the journal pages of GH86.
The final paragraph on pp. 657–658 asks about affine homeomorphism to a closed face, allows arbitrarily many metrizable Choquet factors and specifies the state space of the tensor of their affine function groups.
The notation on p. 656, the positive cone on p. 638, unit insertions and direct limit on pp. 640–641, and pointwise topology and product states on pp. 646–647 agree with the Claim.
The nonempty finite subsets suffice even when the family is infinite.
Every group element comes from a finite stage and has two-sided integer order unit bounds there.
Consequently the state axioms cut out a closed convex subset of a compact product of intervals.

On one factor, rational homogeneity and the unit ball bound give continuity at zero and hence real linearity.
Continuous affine functions separate points by local convexity and the Hausdorff hypothesis.
If a state were outside the compact evaluation image, some finite coordinate projection would already separate it from that image.
Strict separation there would give a linear combination of the coordinates, shifted by a constant, nonnegative on the factor and negative at the state.
This proves the claimed affine identification, including uniqueness.

In Edw67, pp. 122–123 and 125–126, the wedge of continuous concave functions contains the negative of the maximum of the lower bounds and the minimum of the upper bounds.
Property (S) applies to that wedge on a Choquet simplex, and Theorem 4 permits equality of the bounds.
Its interpolant is continuous and both concave and convex.
Thus each group has interpolation and the constant order unit required by GH86, Theorem 4.5, p. 652.
I checked the theorem and its reduction to Propositions 4.2 and 4.4 for arbitrary index sets.
For a single factor the assertion is immediate.

### Convex subsets and both directions of the face correspondence

The product equations involve only finitely many coordinates at a time.
Their common zero set is closed, and multiadditivity, positivity and unit compatibility give the required states in the direct limit.
By Theorem 4.5 this set contains the closure of the extreme points.
At a midpoint the defect in the product equation is exactly the product of the two marginal differences divided by four.
If the endpoints differed in two coordinates, one could choose a separating test in each, making this defect nonzero.
Once a pair differs at \(i\), a third point differing from their common marginal at \(j\ne i\) would have to agree with both at \(i\), which is impossible.
The projection and insertion maps are continuous and affine since the elementary tensors generate the group and only one coordinate varies.

Extreme points of a face are extreme in the ambient set.
Density therefore puts the whole face in the closure just considered, and any extreme point supplies the extremality of the fixed marginals.
Lifting decompositions by insertion proves faciality of the compact projection.
Conversely the intersection fixing all other extreme marginals is a closed face.
The compact convex image of the remaining factor lies in it and contains all its extreme points, so Krein–Milman gives equality.
Faces of faces are faces, and the affine homeomorphism preserves extreme points and their density.
A singleton face has every marginal extreme, so the description applies with any index.
For a nonsingleton face a differing pair forces the choice of index.

### Rank examples and weight

I checked [C988](../../claims/Yin_C_A0988_v1.md#argument) through the density argument.
A finite list uses only a finite set \(J_0\) of letters.
The restriction to \(kF_{J_0}\) is normalized, and the remaining nonempty set freely adjoins units over \(k\).
In C983 the one-vertex graph has scalar loops with equal endpoint ranks.
The flag matrix construction gives a greatest extension by C982, since the flattened ranks divided by the flag count agree on the diagonal and corner recovery preserves comparison.
For infinitely many loops the finite calculations agree by padding unused loops with zero widths after linearization.
In C982 I checked the projected dimension and image formulas, invariance under the assignment and scalar consequence rules, and the rank axioms and maximality, including the finite word argument from C820.

The extra rational function ranks in C988 agree on the scalars and give a competitor for the unrestricted maximum.
For a matrix \(X\) with \(n\) columns, the test stacks \(h\) new rows under \(l\) diagonal copies of \(X\), with \(d:=ln\) columns.
On a scalar trial subspace of dimension \(r>0\), a nonzero minor of size \(\min(h,r)\) survives substitution in every characteristic because distinct squarefree monomials have distinct binary exponent sums.
The new block therefore has rank \(\min(h,r)\) on the trial, also for \(r=0\).
Completing the scalar basis bounds the old block below by \(l\rho(X)-(d-r)\), giving the asserted nullity bound.
Each inequality saturated at the maximum stays saturated in every convex component.
The thresholds \(h/l\) above and below \(n-\rho(X)\) thus force each component to have that same nullity, including the zero endpoint by nonnegativity.
Greatestness then forces equality on every matrix.
This yields extreme points with exact finite agreement without a countability assumption.

I checked LZ26 v1, Theorem C, against the normalization and pointwise topology on pp. 2 and 6–8.
The rank cone orders the span in that theorem, whereas the greatest extensions compare individual matrix values.
The valuation argument on pp. 9–13 takes positive parts compatibly with the two coordinate intervals and recovers ranks on image formulas.
Evaluation at the unit is continuous and strictly positive on nonzero ranks, and augmentation makes the compact base nonempty, as required in Proposition 2.7.
I accept the external theorems at these uses, without a full audit of their proofs or earlier references.
The source checks concern the printed question and the cited inputs only, with no conclusion about priority.

Finite words, finite sums and finite matrix sizes give at most \(\max(|k|,|J|)\) coordinates, and finite cylinders with rational endpoints give the same upper bound for weight.
The unipotent substitutions are invertible even in characteristic two.
Flattening matrices and dividing rank by two gives normalized ranks isolated within the family by the test value \(>1/4\) on the chosen letter minus one.
For an infinite field the scalar evaluations are isolated within their family by the test value \(<1/2\) on the fixed letter minus the chosen scalar.
Each discrete family requires distinct basis elements.
Weight cannot increase on passing to a subspace.
Finite covers by balls of radius \(1/n\), taken together over all positive integers \(n\), give a countable basis in a compact metric space, as in [Mun00, Section 30, Exercise 4](../../literature/pdf/Mun00.pdf#page=203).
Thus neither example of uncountable weight can occur as such a face, regardless of the number of metrizable factors.
This obstruction concerns the tensor representation alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2411_v1.md#statement) | All three assertions, both examples and the negative answer. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2411_v1.md#argument) | Entire proof, including both face implications and both weight bounds. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Scope of the flexible rank spectrum question only. |
| [Finding](#finding) | [C988](../../claims/Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | Parts 1 and 2 through extremality and density for infinite sets of free units over any field. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#argument) | Greatest extension for scalar loops and passage to infinite families. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#argument) | Greatest coproduct ranks, stack formula and projected dimensions used in C983 and C988. |
| [Finding](#finding) | [C820](../../claims/Yin_C_A0820_v1.md#argument) | Elementary rank inequalities and finite scalar consequences. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Normalized Sylvester axioms used in the earlier Claims. |
| [Finding](#finding) | [GH86](../../literature/pdf/GH86.pdf#page=20) | Theorem 4.5 and tensor conventions on pp. 638, 640–641 and 646–647. |
| [Finding](#finding) | [GH86 question](../../literature/pdf/GH86.pdf#page=25) | Affine function notation on p. 656 and exact question on pp. 657–658. |
| [Finding](#finding) | [Edw67](../../literature/pdf/Edw67.pdf#page=6) | Wedge conventions, property (S) and Theorem 4 for continuous bounds. |
| [Finding](#finding) | [LZ26](../../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C for the full normalized rank space, with Proposition 2.7 and the rank conventions of Section 4. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Theorems 26.5, 26.6 and 37.3 on compactness and homeomorphisms, and Section 30, Exercise 4 on countable bases. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Theorems IV.3.9 and V.7.4 on strict separation and Krein–Milman. |
