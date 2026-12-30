---
author: Yin
---

# Independent review of the diffuse hyperbolic example obstructing linear soficity

## Finding

At 2026-12-30T00:10 UTC I independently checked the entire statement and argument of [C2487 v1, initial decision](../../claims/Yin_C_A2487_v1.md#decision-initial) and the uses of its inputs.
I was an isolated reviewing agent with no role in the development.
I received the fixed proposal and the review scope, then inspected the cited mathematics and sources without proposer discussion, defenses or prior review findings.

**The proof passes at the stated scope.**
The two negative logarithms and the two obstructions to linear soficity concern \(J,H\).
The set of indices in (2) is obtained for each fixed field before any assignment or matrix size is chosen.

### Geometry

The common parameter leaves \(200+200-1=399\) coordinates.
The coefficient of degree \(j\le50\) around a simple projected cycle is a nonzero outer product times nonzero steps and consecutive color differences, including in characteristic two.
The right multipliers have square-zero increments, so each color pair gives one line at a point and each such line has just one point at each \(t\).
This last fact gives injectivity on neighbors at a line vertex of a tip link, and distinct colors give it at a point vertex.
Deleting faces preserves both properties.
The simple bipartite apex links and the tip links thus satisfy the angular condition with the given leg lengths.
Embedded closed faces, finitely many shapes and local finiteness allow the curvature and deck action argument for both complexes.

The star exclusion and block reduction in C755 apply because a hypotenuse belongs to at most one face of a given apex, and returns can be shortened on the lifted geodesic edge within the same midpoint interval.
The reduced essential loop has at least one transition.
Distinct hypotenuses within a block give distinct link edges, so the single-passage bound \(79/1000\) suffices to make each projected incidence walk shorter than the girth.
The connected image in each projection is a tree with an edge.
At each line the two neighboring points have different \(t\), excluding line leaves even after projection.
A first-projection point leaf forces equal \(u\) and unequal \(v\) in its passage, since equal pairs at that point would give the same hypotenuse.
A second-projection point leaf forces the reverse.
Thus two leaves in each tree supply four distinct passages, without assuming that the combined graph is a tree.

Folding is consistent on shared edges and does not increase lengths.
The shorter arc therefore bounds every difference of signed crossing parameters by a number strictly below one.
Changing \(v\) requires a visit to a \(V\)-leg, since outside those legs and the tips each remaining piece has a fixed \(W\)-index.
Distance to the folded supporting geodesic gives the positive-sign terms, with the opposite signs for a change of \(u\).
The displayed second derivative is nonnegative, so each opposite-sign pair costs at least \(2f(A/2-1/2)\).
There are four pairs and \(f(2)>1/4\) by the stated sine and hyperbolic sine bounds.
This contradicts length below two and gives a uniform displacement bound above \(\operatorname{arcosh}3\) for the free action.

### Group and ring arguments

The increments of the two projections give the same left multiplier for \(L,R\), since the extra quadratic terms contain \(N_u^2\) or \(N_v^2\).
The congruence quotients are finite \(p\)-groups by their additive filtration and separate polynomial matrices.
For an assigned middle letter the leading term of the changed index has degree one higher at every other occurrence.
In the remaining graph two rows with two neighbors each would force the leading matrix to vanish on both summands \(w_u\otimes k^2\) spanning \(k^4\).
The forest order followed by the middle letters therefore permits the recursive inverse maps of C754, including a separate free symbol for every omission even along one line.

Forgetting indices respects translation and splits the edge map.
The tree paths cancel on all retained faces, so the based section restricts the label kernel to a subgroup of a free group.
Writing \(w=\lambda\xi\rho^{-1}\), one has \(h=\rho^{-1}w^{-1}\rho\).
The section and these conjugations translate only the first index on the omitted classes in the abelianization.
Their distinct position indices survive, giving distinct infinite-order elements.
The subgroup of differences of omitted classes is invariant, and the sum of coefficients on their free summand detects the common infinite-order class after identification.
Its negative gives a central image of \(\zeta\).
The presentation then gives precisely the cyclic kernel over \(Q\), with surjectivity from \(J\) since the grid is nonempty.

Extremal points lift through projection and then through right translates of the kernel, with both points chosen in one fiber for singleton image.
This gives diffuseness also for \(H\) and all products.
Two different first factors in representations of an extremal product would give two opposite nontrivial translates inside the product.
Thus each extremal position has a nonzero coefficient over a field.
There are at least two such positions whenever either nonempty support has more than one element, proving both the domain and unit assertions.
For arbitrary stably finite coefficients the finite quotient argument uses right modules and the free or cyclic kernel argument uses separated augmentation powers.
Normality gives the same powers after extension to the group ring, so the reverse-product idempotent defect vanishes.
The coefficient ring for each successive direct factor remains stably finite.

### Matrices and ranks

Lifts of distinct residues have unit differences in the local coefficient ring.
The interpolation and complementary-monomial pairing of C2484 apply at all \(m\ge1\), with line degree at most \(2D(sm-1)\le qm-2\).
At fixed grid coordinate \(t\), the lower \(T\)-coefficients vanish as polynomials by induction before displacement by the varying slopes.
Thus the next coefficient is tested on the full remaining grid with multiplicities.
The separate degree bounds give injectivity over \(k\) and the equal ranks \((sm)^D=s^D m^D\) give a unit determinant over \(R\).
Subtracting a constant group label costs zero on each complete line, leaving the full stack of omitted blocks in (7).
Left multiplication in the stated order cancels \(\xi_i J_t\) and reverses the sign without moving \(h_i\) through another group label.

At each point the two displacement vectors depend separately on the row and column.
Each component belongs to an ideal generated by three elements whose \(m\)-th powers vanish, so its \(3m\)-th power vanishes.
Consequently the two coefficient arrays give \((3m)^{398}\) pairs, each using \(m\) coordinates.
Concatenation and restriction of scalars give width \(e q^D m(3m)^{398}=b n_m\) against size \(a n_m\), with only the stated inverse line and leg labels on the left and leg labels on the right.
The grid bound gives \(\beta\le3^{D-1}(8D)^D/q\).
Integral lifting gives the Schur complement \(-Y/p^m\).
Infinite order supplies the uniform circle measure and zero logarithm for each difference in either group.
The shears are invertible, and both diagonal maps are injective with dense range, as required by the [determinant rules used in C753](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
The summed trace gives \(m(b-a)n_m\log p<0\).

For (8) the finite list allows restriction and specialization preserving all normalized ranks together.
Killing the common defect image costs at most \(d\Delta\) per block.
The fixed integral projected matrix has a rank minor independent of \(m\) when the rank is positive.
The adjugate count cancels \(n_m\) and gives rank at most \(bd\), also immediate for rank zero or by the field argument in characteristic \(p\).
No denominator needs to be a unit modulo \(p\).

Padding halves both distance and defects.
For \(0<x<1/8\) the fixed-summand bound gives \(lx(1-2x)^{l-1}\ge1/8\) and telescoping gives \(lx\le3/8\) as an upper bound on the new distance.
In every witness the fixed space therefore occupies between \(1/2\) and \(7/8\) of the dimension, so each other eigenspace occupies at most \(1/2\).
Triangularizing the other invertible tensor factor and summing diagonal nullities gives the bound \(7/8\) for every normalized eigenspace dimension of the tensor product, including for nonsemisimple matrices.
One tensor assignment consequently tests every bad index at once, with total defect below \(k_0/(16a)\) for \(k_0>0\).
Equation (8) yields \(k_0\le16a\beta\).
For \(H\) the repeated single target and \(\beta\le1/16\) meet the constant-six argument of C2485 directly.
Taking ultralimits of finitely many defects annihilates the specified elements, excluding injective complex rank models.

### Sources and limits

I checked [Mghirbi and Douglas v1, pp. 12–15](../../literature/pdf/MD26b.pdf#page=12) for the triangle identities, link argument, numerical margins, passage estimate and midpoint criterion.
I checked [Arzhantseva and Păunescu, pp. 4–5](../../literature/pdf/AP17.pdf#page=4) and [Definition 4.1](../../literature/pdf/AP17.pdf#page=7) for normalized rank, the metric quotient and the countable group embedding condition.
The cited sources and project arguments cover the uses inspected.
I accepted the general geometric, free subgroup and determinant theorems at the cited interfaces without re-auditing their original proofs.
This review covers neither a Task completion chain nor a priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2487_v1.md#statement) | All group, coefficient, size, support, logarithm and fixed-field rank quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2487_v1.md#argument) | Whole proof including both projected trees, free elimination, central identification, varying slopes and simultaneous tensor witnesses. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A2487_v1.md#scope-of-the-source-checks) | Geometric estimates and the group definition of linear soficity. |
| [Finding](#finding) | [C755 incidence](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Single-copy coordinates, lines and girth. |
| [Finding](#finding) | [C755 metric](../../claims/Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Links, deck action, reduction and cost of one passage. |
| [Finding](#finding) | [MD26b](../../literature/pdf/MD26b.pdf#page=12) | Section 5 through the single-passage calculation, including Lemmas 5.1 and 5.4 at their used scope. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Ordered elimination, index action, free kernel and based section. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Identification of the omitted classes, central kernel and fiber argument. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Finite quotient argument over stably finite coefficients. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers) | Augmentation powers for free and cyclic kernels. |
| [Finding](#finding) | [C743](../../claims/Yin_C_A0743_v1.md#the-base-matrix) | Extremal products, domains and trivial units. |
| [Finding](#finding) | [C2484](../../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Lift, interpolation, extraction pairing and separation at a point. |
| [Finding](#finding) | [C753 logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Integral elimination, cyclic spectral measure and summed trace. |
| [Finding](#finding) | [C2485](../../claims/Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Rank preservation, projection, counting, amplification and ultraproduct interpretation. |
