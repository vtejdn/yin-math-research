---
author: Yin
---

# Independent review of the obstruction to realizing a simplex by Sylvester ranks

## Finding

At 2026-12-29T21:13 UTC I found the full statement and argument of [C2457 v1](../../claims/Yin_C_A2457_v1.md#statement) mathematically sound.
The obstruction applies to every unital associative ring, including after restriction to a closed face of invariant ranks, and excludes continuous affine retractions.
The approximation by finite flags and both least-weight assertions also hold.
This settles a comparison about the possible scalar spaces in [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract).
It gives no general reconstruction or recognition theorem for that contract.

I was the isolated reviewing agent, outside proof development.
For this initial review I received the fixed Claim, the contract and the necessary dependency references, without prior findings on the Claim, development discussion or author defenses.
I checked the arguments at the uses below directly.
The working copies of C2457, C2454 and C2455 had Git blob identifiers e04d970f41e770d174331d288c45a74aefc2ad68, af18a3d52f739696c7c921578e447c72d2c306f0 and a7dd9a644cbbb9966a94bacead190c47390046a8 respectively.

### Unary dimensions and a common test

In C982 the universal left module on the variables and witnesses modulo the equation rows gives the witness substitution for every implication of formulas.
The resulting shear and triangular rank inequality give monotonicity independently of the presentation.
In a projection the rank of the enlarged witness matrix cancels against the full rank term of the kernel.
In particular addition on \(E\times F\) has image \(E\vee F\) and kernel the graph of negation on \(E\wedge F\), proving (5).
The image formula of a matrix has dimension its rank.
Successive first-coordinate projections of the image and then of the remaining kernels therefore recover that rank from unary dimensions alone.
Empty matrices have rank zero.

For \(U\le V\), the increment in (3) equals \(d_r((E\wedge V)\vee U)-d_r(U)\).
It increases with \(E\), as does every omitted increment.
Telescoping gives the two bounds in (2), and comparison through \(E\wedge F\) gives (4).
Both \(\psi(E)(r)\) and \(d_r(E)-\psi(E)(r)\) are bounded above by their values at the top, giving uniform control at the two endpoints of \(a\).

The rank axioms and size bounds give compactness in the pointwise topology.
The fixed points and their closed faces are compact convex.
If there are no invariant ranks, there is no nonempty face to test.
The convex hull of evaluations and their negatives on this face is weak-star compact by convexity and compactness of the face.
It norms the affine functions, which gives the two-evaluation description of every continuous linear functional by separation.
In (6) the signed valuation has total variation at most \(s+t\) on unary chains.
The positive part in the rank cone is bounded by \(sr\), and subtracting \(f\) gives a positive rank bounded by \(tr'\).
Uniqueness of the lattice join preserves invariance, so each nonzero part normalizes into the face by decomposing its dominating rank there.
Evaluation at the scalar identity gives equality of the signed masses.
Moving the negative terms across now gives equal barycenters on all matrices and hence equal values on continuous affine functions.
Choosing the positive steps separately on each chain gives exactly the supremum in (6).
For \(0\le a\le1\), the positive part contributes at most \(f^+(1_R)\) and the negative part can only decrease the value.
This proves the asserted convex density by separation.
One finite convex combination chosen at the top works for every \(E\) at once.

### The simplex and the three blocks

In C2454 the successive projections are onto since the new intervals are independently nonempty over each earlier point.
Every rational interpolation problem descends to a finite stage.
Interpolation splits a positive element below a sum into two bounded parts, making the displayed supremum of two positive functionals additive and giving a lattice cone.
Rational separation on finite lists and compactness identify its normalized base with \(K_I\).
The uniform closure of the rational span is real linear, and a difference of weighted evaluations annihilating the span must vanish on constants and all coordinates, hence everywhere.
This proves the affine approximation used in (13).
The number of coordinates gives the weight upper bound and the uniformly separated original coordinates give the lower bound by the finite tagged covers of C2454.
Finite sets closed under the defining bounds have rational polytope constraints.
Rational choices dense there extend by rational midpoints, and the next-stage upper bounds \(c,2q_c-c\) force each prescribed value \(q_c\) in both components of any convex decomposition.
Subsequent upper endpoint choices then force the entire point, proving density of extreme points.

The section is injective, so unary separation and countably many sign and magnitude classes give a common \(\sigma,\delta\) on \(\aleph_2\) indices.
The supremum \(M\) concerns whole disjoint families.
Choosing a family within \(\varepsilon\) requires no attainment, and finite partitions preserve the cardinality while giving \(\sigma(u_i-v_i)>\delta-2c-\varepsilon>\delta/2\).
A matching of size \(\aleph_2\) would give disjoint unions with a choice of meet or join above \(M+\varepsilon\) on every union.
Thus removing the endpoints of a maximal matching deletes at most \(\aleph_1\) indices and bounds both new values on every remaining pair.

Under (10), conservation of the two sums in (5) cancels the linear terms in (12).
For each coordinate the change in the mean square is one fourth the change in the squared difference.
The first-variable Lipschitz bound \(1+2c\le2\) costs at most \(4\varepsilon\) from the original mean.
As \(\varepsilon/h=ch/100\le1/32000\), both original differences in (12) have magnitude below \(h/5\).
Either distance reaching \(h\) would add at least \(23ch^2/100\), more than the \(6\varepsilon\) available.
This proves (11) wherever (10) holds.

The tests for the distinguished coordinates are fixed before the pairs are assigned supports.
Recursive supports are finite, so disjointness makes each set of affected blocks finite.
For the free triple one first avoids the supports of all pairs in an \(\aleph_1\)-set, then those of the chosen outside index paired with a countable subset, then one finite set.
Using the same approximation to \(d(E_i)\) in both pairs ensures avoidance of both other blocks.
Midpoint lifts depend only on the indicated support, yielding (10) and the two further dimension comparisons with error \(2\varepsilon\) each.
The laws in (7) agree on the bit of any shared block.
Every bound of a prescribed coordinate avoids the same omitted block, so averaging preserves each linear inequality even though there is no joint law on the three bits.

The \(AB\) average gives (14) by affinity and two approximation errors.
In the \(AC\) and \(BC\) averages the distinguished bit of \(C\) is one precisely at \(x_{A\cup C}\) and \(x_C\), respectively.
Since \(q\iota\) is the identity, the same test \(\psi_k\) has endpoint error at most \(\varepsilon\) in both averages.
Adding \(2\varepsilon\) for passage to \(z\) and half of \(2\varepsilon\) for the dimension replacement gives (15).
Since \(\lvert u_i-v_j\rvert\ge\lvert u_i-v_i\rvert-\lvert v_i-v_j\rvert>\delta/2-h/10\), the absolute difference at \(z\) exceeds \(\delta/4-h/20-8\varepsilon>h+2\varepsilon\), contradicting (4).

### The two weight comparisons

For traces in C2454, positive contractions approaching the supremum of \(g\) make both \(\alpha(1-p_n)\) and \(\beta(p_n)\) tend to zero.
Cauchy–Schwarz then gives (4) of that Claim, proving uniqueness and hence invariance and traciality of the parts.
The trace inequality on positive compressions gives the required domination for the face.
The squared trace seminorm distance of two effects has the stated upper bounds by positivity of the trace of their product and by passage to complements.
Its square root satisfies the triangle inequality, so two distances squared at most \(0.12\) force the third squared distance to be at most \(0.48\), below the required \(0.79\).

For the lower bound, C2455 uses a dense rational space with strict order and cardinality at most \(\aleph_1\), obtained by finite descriptions on a base.
Moving bounds inward before affine separation leaves room for rational approximation.
The finite refinements preserve \(\sum_i n_i g_i=1\), and the opposite multiplicities \(b_j,a_i\) on a part of weight \(h_{ij}/(a_i b_j)\) kill each required relation.
Introducing every positive element and killing successive finitely generated kernels gives the prescribed ordered limit.
At successors, equality of finitely many multiplicities eventually holds in a common stage, where a permutation aligns the restrictions over all fields.
Each limit below \(\omega_1\) has countably many earlier finite stages with a cofinal sequence.
Thus the embeddings remain coherent through the union.
Primitive block weights give exactly the compatible ranks and traces, with continuity on all matrices and, by uniform norm bounds, on the complex completion.
The normalized positive maps are evaluations by finite-dimensional separation and compactness.
This includes singleton simplices.

For \(X=\{0,1\}^{\kappa}\), the unit-regular realization of \(C(X,\mathbb R)\) as an ordered group with unit gives matrix ranks by taking dimensions of split images.
Conversely isomorphic split images give mutual factorizations, and finite idempotents give continuity in the reverse direction.
Normalized states are Radon probabilities, also realized by traces on \(C(X,\mathbb C)\).
Point masses embed \(X\), of weight \(\kappa\) since basic neighborhoods at zero must collectively constrain every coordinate.
The \(\kappa\) cylinder indicators separate measures by uniform approximation, giving the reverse weight bound for infinite \(\kappa\).

### Source verification

I found the substantive source identifications and applications complete at these uses.
I checked Liu and Zhang, arXiv v1, pp. 2, 4 and 6–13, including the passage from Theorem 4.7 through Lemmas 4.9 and 4.12 and Corollary 4.11 to the proof of Theorem C.
Their pair \((C\mid -B)\) has exactly the required dimension.
The two coordinate intervals preserve all chains and increments, so the positive valuation remains additive on direct sums and evaluation on matrix images gives the positive rank.
The scalar identity has image the top unary formula.
I used their statement of Birkhoff's theorem without auditing its original source.
I checked Wehrung's Lemma 1.6 in arXiv v2 for the free triple, also proved directly in C2454.
I checked Edwards's property (S) and Theorem 4 for the convex lower and concave upper functions and Goodearl and Handelman's Theorem 5.2 for nonempty compact Hausdorff \(X\) at statement level.
Their Theorem 1.5 supplies the comparison for the countable-stage method.
I did not re-audit the original proofs of these external realization and separation results or the textbook foundations.
The review excludes the coproduct and stalk conclusions of the supporting Claims and any full-chain assessment of A0009.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2457 statement](../../claims/Yin_C_A2457_v1.md#statement) | All hypotheses and conclusions, including invariant faces, retractions, both weight thresholds and (2)–(4). |
| [Finding](#finding) | [C2457 argument](../../claims/Yin_C_A2457_v1.md#argument) | Whole argument from unary valuations and flags through block selection, the numerical contradiction and sharpness. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Comparison of scalar rank and trace spaces only. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimension calculus on all modules, including projection, kernels and images. |
| [Finding](#finding) | [C2454](../../claims/Yin_C_A2454_v1.md#decision-reviewed-large-weight-obstruction) | Affine density, construction, weight, extreme points, supports, free triple and trace obstruction. |
| [Finding](#finding) | [C2455](../../claims/Yin_C_A2455_v1.md#decision-reviewed-simultaneous-realization) | Simultaneous realizations through weight \(\aleph_1\) and probability spaces in arbitrary infinite weight. |
| [Finding](#finding) | [LZ26](../literature/LZ26/readme.md#recovering-a-summand-by-finite-chains) | Rank order and finite-chain positive part in arXiv v1, pp. 6–13. |
| [Finding](#finding) | [Weh06](../literature/Weh06/readme.md#yin) | Lemma 1.6 on p. 4 of arXiv v2 for finite sets assigned to pairs. |
| [Finding](#finding) | [C2413](../../claims/Yin_C_A2413_v1.md#replacing-a-formula-by-a-matrix-on-a-regular-ring) | Splitting of finite matrix images for the probability realization. |
| [Finding](#finding) | [Edw67](../../literature/pdf/Edw67.pdf#page=5) | Separation on Choquet simplices, pp. 125–126. |
| [Finding](#finding) | [GH86](../../literature/pdf/GH86.pdf#page=23) | Theorem 5.2 on p. 655 for the ordered group of the unit-regular algebra. |
