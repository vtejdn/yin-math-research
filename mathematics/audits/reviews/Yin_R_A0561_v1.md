---
author: Yin
---

# Independent review of the rank obstruction for individual lamp coefficients

## Finding

At 2026-12-14T13:45 UTC I independently reviewed for Yin the entire [C611 v1 candidate](../../claims/Yin_C_A0611_v1.md#decision-initial) of 2026-12-14T13:41 UTC at unfiltered Git blob `60fd74df96eefbb94b8f4753e0024f8105eb3a5e`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the locator, hash and scope without the proposer's dialogue, defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and source evidence before consulting the supporting project reviews and R508 as a format example.
The project dependencies below agree with their versions at commit `89d694827a77c685d003ca882e7cd9a7e352bb6e`.

The proof establishes the individual exclusions in (2) and both bounds in (3), including the finite selections.
For the modified coefficients the dimensional restriction concerns the target lamps, and the original and reversed constructions retain the stabilizer hypothesis.
The obstruction concerns finite expressions in the actual complex regular closure.
Rank and coefficient norm approximation both remain possible.
The result leaves arbitrary overgroups and the integral determinant questions of A0006 open.

### Perturbing both pencil entries

I checked that the statement and argument of C596 agree with the input of [R544](Yin_R_A0544_v1.md#finding) by recovering its candidate hash in memory after omitting the later decision and restoring the initial selector.
I used that finding for the unchanged power blocks and checked the changes to the pencil and their effects on all three conclusions of C596.
The maximizing subspace construction in C511 includes the constant coefficient.
The two rectangular tuples have no shrunk subspace in the required orientations, and completing by independent columns preserves that property.
This permits full row and column substitutions after choosing an invertible homogenizing matrix.
The realification in C596 handles both adjoints at once, and the rational expansion of the two kernel bases gives the dimension bound there independently of \(n\).
Since \(v,w\in E^\perp\), both \(T=vw^{\mathsf T}\) and \(T^{\mathsf T}\) annihilate the relevant columns for both changed letters.
Thus each summand of the change to \(Y^*\) and \(Z\) vanishes on the respective old kernel, and the change to the upper right block vanishes on \(\ker Z\).
The surviving minors prevent any increase in nullity near zero.
Consequently the rank of the top image modulo \(\operatorname{ran}Y\) on \(\ker Z\) stays fixed along with the two diagonal ranks.
Both signs and the zero padding then give the common cost bound before the choice of selector.

The change to the unpadded pencil is \(u(1-z)T\), so multilinearity in the rank-one update gives (4), including the forced zero at \(z=1\).
After fixing the selector, the finitely supported rational \(f_\beta\) has finite coefficient norm.
The uniform disk bound and both norm bounds allow arbitrarily small positive rational \(\eta_\beta\).
For either matrix the difference in (5) has quadratic coefficient \(-3\|T\|_{\rm HS}^2\), so avoiding both exceptional sets remains possible.
Doubling makes the trace on the block matrix sites zero for either value of \(f_\beta\).
The disjoint group labels thus preserve rationality, the coefficient norm estimates still sum, and orthogonality of the selectors bounds the rank of the tails.
The fixed finite sums of two-sided translates extracting the pencil entries preserve both convergences.

For each fixed algebraic test, all but finitely many blocks avoid its group letters on the new sites and on the block matrix sites.
Possible overlap with the selector is harmless because its conditional tracial state is dominated on positive elements by the ordinary trace of the finite regular representation.
The two split weights sum to \(\theta_\beta\), so the bound \(\theta_\beta C_\beta\) works both for these tests eventually and for the rectangular row on every pencil block.
The square matrix with this row in the reserved positions still has square zero, preserving the angle bounds and kernel exhaustion.
The unchanged power blocks supply the divergent normalized power losses and the quantitative bound when \(F(2)>0\).
The two graph comparisons of C516 apply to the bounded base algebra, since relative inversion has finite graph equations and both coordinate compressions preserve the respective supports.
Stacking each coordinate map under those equations keeps the full stacked kernel on restriction, allowing the zero masses to be subtracted.
This gives both logarithmic bounds on the actual regular closure.

The doubled determinant has modulus \(256^{2n}|u(1-z)p_\beta(z)|^2\) after extraction.
For transcendental \(z\) it never vanishes, and the two weighted contributions together cost at least one for each \(h\ge |z|\).
This identifies the common support on the unpadded corners and gives divergence there.
At algebraic \(z\) the finite base test forces eventual singularity on those corners and hence strict rank loss.
The positive singular values give nonnegative measurable omitted-zero costs on the circle, where almost every parameter is transcendental.
Integration gives divergence and the kernel \(I-Q\), so adding \(I-Q\) gives the asserted injective example.
For \(F(2)=0\) the cyclic construction of C596 has the same passage counts and the same angle estimate \(d^{-1}F'(\lceil N/d\rceil)\le F(N)\).
The return identity \(dF_{11}UF_{d1}=F_{11}U'\) makes extraction a fixed nonzero scaling on one position of trace \(d^{-2}\).
This preserves the rank dichotomy, divergence and the finite integer combinations after clearing denominators.

### Independent swaps and the two support bounds

The diagonal group map is injective even when \(\rho\) has a kernel, and right cosets give identical copies of the smaller regular representation.
This preserves the trace, spectral supports and relative inverses.
On the enlarged lamp algebra each marked swap is an involution on a central projection fixed by the swap.
Finite products suffice on group labels, and equivariance gives a trace-preserving involution on the crossed product fixing \(\Gamma\).
The trace Hilbert space implementation transports the affiliated operations as well.
The lamp difference vanishes off the union of the relevant marks before multiplication by the group shift.
The union bound, the two-term product difference and the three terms of C417 (8) therefore give (6) by induction on the expression, including singular inverse inputs.

For commuting elements of \(H\), their lamp images commute coordinate by coordinate.
At swapped coordinates the two copies commute regardless of their entries.
Thus joint sign and mark projections reduce both images of \(X_l\), even when those projections are not central in the crossed product.
On any nonzero such cut supporting a block, its \(4D_\beta d\) diagonal matrix units remain equivalent and sum to the identity of the cut.
Each has normalized trace \(1/(4D_\beta d)\).
If the new block is inactive, conjugating by the old sign change on the two halves negates the old entry and fixes all other new blocks by commutation.
Subtracting the conjugate isolates twice the old entry, of matrix rank at least \(2(n-2)\).
This yields the lower bound \((n-2)/(4D_\beta d)\) for the normalized rank of the difference.
If both blocks are active with different values of \(f_\beta\), (5) gives distinct singular lists after the common doubling, padding and scaling.
Some upper spectral counts then differ by at least one matrix unit.
The larger subspace intersects the complement of the smaller in at least this trace, and strict norm separation on the intersection makes the difference injective there.

Conditionally on the finitely many marks involved, every nonempty product of distinct old signs has a nonidentity first coordinate, while every increment has identity first coordinate.
Trace orthogonality proves independence of the whole finite old sign vector from the increments without assuming independence among increments.
When the marks hit a support union of size \(s\), at least one increment is a nonidentity involution, giving a negative sign with probability one half.
For a nonzero increment on \(J_\beta\), the change of the binary dot product is a nonconstant affine function on the uniform old vector, hence balanced even after conditioning on old activation.
For the original coefficient a changed terminal sign alone suffices.
Multiplying the activation probability \(2^{-b_\beta}/(4D_\beta d)\) by the minimum rank fraction gives \(\theta_\beta/d^2\).
The remaining probability factors are bounded below by \((1-(1-\epsilon)^s)/4\) and \((1-(1-\epsilon)^s)/2\), respectively.
Disjoint old activations allow addition over any finite selection, also when the evaluated coefficient itself is truncated.
After division by \(\epsilon\) each finite term tends to the corresponding support size times its weight, so taking the supremum gives (3) without interchanging an infinite sum and a derivative.
Under central injectivity and the bound \(r\) on the elementary abelian dimensions, every modified summand on the left of (3) is at least \(2/r\).
This excludes each pencil entry separately and therefore also \(U\).

### Conditional swaps

For each selected terminal site and any \(i\) in its orbit, the group elements sending that site to \(i\) form a coset of the stabilizer at \(i\).
The finite orbit assumption makes every required set \(N_i\) finite, and the same assumption bounds incoming neighbors for each of the finitely many outgoing edge types.
The original conditions are compatible by the invariant separation of site types.
After reversal all prescribed signs away from \(i\) are negative, which removes that separation requirement.
The common swap probability \(q\) is positive and the decision omits both signs at \(i\).
If another decision reads the first sign at \(i\), that decision requires \(i\) to be unmarked.
Hence the conditional swap fixes every other decision projection and all the swaps commute.
Their products stabilize on finite supports, giving the equivariant trace-preserving involution used in the proof.

The event with the prescribed old terminal sign and opposite second sign has probability \(q/4\) and forces old activation and new inactivity.
These events are disjoint by orthogonality of the selectors before the swap, for either sign convention.
Since \(D_\beta<4n\) and \(n\ge3\), the first comparison gives at least \(1/(48d)\) on each event.
Comparison with \(q c_O(P)\) and cancellation of \(q>0\) give the constant \(192d\), independently of the size of the conditioning set.
Summing the occurrence counts over distinct orbits counts each lamp in each occurrence at most once.
The uniform bound on every finite selection contradicts the infinitely many pencil blocks.

### Source coverage

I found no remaining mathematical gap or unresolved source or attribution issue for these uses.
I accepted the source statements at the scopes below using the existing inspections and compared the project interfaces with their supporting findings.
I did not re-audit the external proofs.
The sparse abelian construction in C504 supplies a comparison only.
If both coefficients had rational realizations, inclusion into the product with the independent cyclic group would preserve divergence, and the output comparison in C516 would give a divergent integral matrix after clearing denominators and padding.
The exclusions proved here do not produce such a realization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate decision](../../claims/Yin_C_A0611_v1.md#decision-initial) | The open decision of 2026-12-14T13:41 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0611_v1.md#statement) | All inherited properties, individual exclusions, both bounds for full and partial coefficients and the two original selector conventions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0611_v1.md#argument) | Whole proof including (1)–(8), simultaneous perturbations, joint cuts, sign probabilities, both swap constructions and the orbit sum. |
| [Finding](#finding) | [C596](../../claims/Yin_C_A0596_v1.md#decision-reviewed-central-variable) | Parts 1–3, tests, pencil, trace weights, powers and cyclic enlargement as in [R544](Yin_R_A0544_v1.md#finding), with the changes checked above. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank inequalities and the three-term identity for relative inversion as in [R359](Yin_R_A0359_v1.md#rank-filtrations), including its attribution to Li, Lemma 13. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, traces, supports and inverses as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), with no division-ring hypothesis. |
| [Finding](#finding) | [C504](../../claims/Yin_C_A0504_v1.md#a-cocycle-on-the-ambient-group) | Comparison with its finite-expression estimate for abelian lamps. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph comparisons for both tails through C596 and the hypothetical integral consequence as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C511](../../claims/Yin_C_A0511_v1.md#preserving-a-finite-list-of-base-ranks) | Algebraic subspaces and full-rank substitutions through C596. |
| [Finding](#finding) | [C593](../../claims/Yin_C_A0593_v1.md#putting-all-the-shifts-in-one-group-algebra-with-summable-coefficients) | Rational matrix units, central signs and trace normalization through C596. |
| [Finding](#finding) | [GGOW20](../literature/GGOW20/Yin_U001.md#ggow20-u001) | Theorem 1.4 for square complex homogeneous completions without shrunk subspaces. |
| [Finding](#finding) | [Weak Nullstellensatz](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Theorem 10.34.1(1) over the algebraically closed coefficient field for the basis equations. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Propositions 3.2 and 3.4 on relative inverses and generation by finite expressions. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 of the inspected draft for affiliated operations in finite tracial algebras. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Definition 14.14 with corrected singular distribution and zero omitted. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#group-fourier-convention) | Section 2 for cyclic coordinates with Haar probability, invariant under the change from right to left convolution. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 for the circle and weighted countable indices, as inspected in [R544](Yin_R_A0544_v1.md#source-coverage). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Limits of the obstruction for the integral group-ring problem. |
