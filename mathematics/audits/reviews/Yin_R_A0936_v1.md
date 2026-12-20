---
author: Yin
---

# Simultaneous maximal ranks with the generated C*-algebra fixed

## Finding

At 2026-12-20T15:54 UTC I independently reviewed for Yin the entire statement and argument of [C978 v1 registered at 2026-12-20T15:50 UTC](../../claims/Yin_C_A0978_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my initial findings from the claim and its dependencies before reading the relevant reviews of those dependencies.
I received no previous verdict on C978, proposer discussion or author defense.

I found no mathematical gap in (1), the preservation of generation or the factorial conclusions.
The representations and their coefficient lists are fixed before the choice of tuple.
The result allows arbitrary subsequent choices of coefficients in the respective rank closures.
This review makes no claim of independence in the tracial law and does not assess completion of A0009.

### Small supports and norm estimates

For a fixed representation, the absence of minimal projections gives arbitrarily small nonzero subprojections of each nonzero remainder by splitting and retaining a part of smaller trace.
Faithfulness makes a maximal orthogonal family of these projections countable, and normality allows a tail of trace less than \(\delta/4\) to be grouped into one projection.
The resulting integer-valued \(H_0\) is bounded.
[AP18, Theorem 2.3.1](../literature/AP18/Yin_U001.md#ap18-u001) applies after scaling to the selfadjoint unit ball of the weakly dense image.
Bounded strong approximation there gives \(L^2\) approximation by the normal trace, equivalently by acting on the trace vector in the tracial representation.
Taking selfadjoint lifts and then norm approximating in \(C^*(J,X)\) uses no faithfulness of \(\pi\).
Only finitely many old coordinates enter each such polynomial.

For \(H_1=\pi(H(X))\), left multiplication by \(H_1\) and right multiplication by \(H_0\) commute on the trace Hilbert space.
Their difference on the trace vector is \(H_1-H_0\), so the probability of separation at least \(1/4\) is at most \(16\|H_1-H_0\|_2^2<\delta/16\).
An interval enlarged from length \(1/4\) to \(3/4\) contains at most one integer.
Its original \(H_1\)-mass is therefore less than \(\delta/4+\delta/16<\delta/2\).
The positive support of each normalized cutoff lies in its open interval, including when there are atoms at the endpoints.
The lower bound for the denominator holds on a compact spectral interval in \(\mathcal A\) throughout the chosen coordinate balls.
Thus the partition of unity holds in \(\mathcal A\) itself, while the rank bounds are needed only at the represented old tuple.

For \(\|T\|\le R\) the integrand in the formula for \(T|T|\) has norm at most \(R\) near zero and at most \(R^3/s^2\) at infinity.
The scalar integral equals \(\pi x|x|/2\), including at zero.
For \(s<1\) each difference of resolvents is bounded by \(s^{-2}\|T-S\|\), giving the asserted Lipschitz constant two after multiplication by \(s^2/2\) and addition of the linear term.
For \(s\ge1\) the constants \(3R^2/s^2+2R^4/s^4\) follow by differencing the cube and then the inverse.
Both bounds are integrable on their respective ranges.
This proves the operator norm estimate for the squared positive parts, and finite products and inversion with the common positive lower bound give it for the normalized functions.

### Recovering the old generators

The sum over \(l\) of each symmetrized coordinate equals \(D_k(X)\).
Each of its two product terms has rank at most \(\delta/2\) after representation, so the single-coordinate direction costs at most \(\delta\) in total rank.
All cutoffs and directions take values in \(C^*(J,Z)\) on the balls by continuous functional calculus.
Their finite linear combination has Lipschitz constant tending to zero with the parameters.

For selfadjoint \(T\), the identity \(\operatorname{cay}(T)=2(I-iT)^{-1}-I\) gives Lipschitz constant at most two and the transform is unitary.
Thus each inverse iteration respects the coordinate type and has Lipschitz constant less than \(1/2\) for sufficiently small parameters.
The map fixes \(X\) with the other coordinates frozen, so distance to \(X\) contracts on the closed balls even in the unitary case.
The starting point \(X'\) tends to \(X\) in norm on \(F\), and every iterate belongs to \(C^*(J,X')\), since the unchanged coordinates are already there.
The geometric estimate and norm closedness recover \(X\).
The forward formulas give the reverse inclusion.
All this takes place in the original algebra, independent of how much of it the representation detects.

### Relative density and simultaneous coefficients

I checked [C975](../../claims/Yin_C_A0975_v1.md#argument) and [R933](Yin_R_A0933_v1.md#finding) for the open conditions, the finite direction bound and both coefficient extensions.
By [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) evaluation is continuous in measure, also on finite matrix amplifications.
The [C973 support estimate](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) gives rank lower semicontinuity by intersecting the limit's positive singular-value cuts with small-error cuts.
Compactness of the parameter ball therefore provides one neighborhood of the witness at threshold \(r+\eta/2\) valid throughout that ball.
The same reasoning at threshold \(r\) gives relative openness after composition with \(\pi\).

In the unitary case one may move an arc about \(-1\) in the spectrum of \(Y_k\pi(X_k)^*\) by Borel calculus in \(\mathcal M_\pi\), with arbitrarily small norm error even at an atom.
The inverse Cayley transform then gives bounded selfadjoints.
Kaplansky approximation as above gives the required polynomial directions in measure for these selfadjoints or for the additive differences.
The resolvent identity with uniformly bounded inverses gives continuity of the Cayley transform in measure.
Right multiplication by \(\pi(X_k)\) restores the desired order of factors.
Hence the all-ones parameter meets the stronger threshold, without needing generation there.

For the adjoint unitary substitution the old adjoint is on the left of the adjoint Cayley factor.
Each equation with pivot \(I\pm iT_k\) has a unique output on affiliated columns, so elimination changes the rank by a fixed auxiliary width for every selfadjoint \(T\) and every parameter choice.
The resulting polynomial matrix in \(T\) has fixed coefficients, which may include the old represented tuple outside \(E_\pi\).
The [finite direction estimate](../../claims/Yin_C_A0975_v1.md#a-finite-family-of-small-perturbation-directions) permits these coefficients.
Its occurrence bound \(C\) counts the perturbation letters before expansion in directions, and \(p\) counts scalar slots including any extra conjugate slots.
Neither depends on the cutoffs.
In C975 the common countable field for the [algebraic sublevels](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) permits deletion of at most \(p\) directions after fixing the scalar values.
The two deletions cost at most \(2Cp\delta\), uniformly in those values.
Thus arbitrarily small real parameters give ranks greater than \(r+\eta/2-2Cp\delta>r\) on the entire ball, also for \(p=0\).
The inverse iteration applies there and any prescribed product neighborhood is met.

The product admits a complete metric by summing truncated coordinate distances with positive summable weights, since both coordinate spaces are norm closed.
Separability of \(\mathcal A\) makes the target and tolerance tests countable, even for arbitrary \(J\), because the choice of polynomial in each test gives an open union.
These tests contain \(\mathcal G\), and each relatively open dense rank condition extends to an open set dense in \(\overline{\mathcal G}\).
[BHK18, Theorem 1.2](../../literature/pdf/BHK18--arxiv-v2.pdf#page=2) applies in that complete closed subspace.
The intersection lies in \(\mathcal G\) and is dense there.
There are only countably many representations, finite coordinate sets, templates, rational thresholds and covering balls.
Any strict rank shortfall for an initial polynomial would be detected by an intermediate rational threshold.

For regular coefficients the [C837 graph systems](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) specify a unique output for every input, including for singular relative inverses.
On zero original input the remaining witness kernels are independent of the tested tuple and contribute a constant dimension.
Subtracting this and accounting for the fixed widths gives the same maximizers.
If the sum of rank errors in the coefficient approximants counted with multiplicity is \(e\), both the rank at the chosen tuple and the supremum change by at most \(e\).
The possible deficit is at most \(2e\), yielding (1) on the same intersection for all of \(E_\pi\).
Empty coordinate tests are constant.

### Factor representations and source coverage

A diffuse finite factor with the specified state is of type \(\mathrm{II}_1\).
I checked [C976](../../claims/Yin_C_A0976_v1.md#argument) and [R934](Yin_R_A0934_v1.md#finding) for the equality of internal suprema with the free semicircular and free Haar ranks on the respective pencils.
The simultaneous choice covers the successive compressed coefficient matrices since their scalar subspaces and finite image joins keep them over \(E_\pi\).
By [C977](../../claims/Yin_C_A0977_v1.md#argument) and [R935](Yin_R_A0935_v1.md#finding), the linearizations over any \(B\subseteq E_\pi\) have invertible triangular pivots, including generator pivots for inverse letters.
Subtracting the auxiliary width transfers equality of pencil ranks to all coproduct matrices.
Projected graph dimensions then transfer ranks and equality of regular expressions, giving the star isomorphism fixing \(B\).
Rank-Cauchy sequences have affiliated limits in measure by FK86, and lower semicontinuity passes their eventual rank bounds to the limits.
This extends both inverse maps to the actual rank closures.

For the positive letters the [Haar](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) and [semicircular](../../claims/Yin_C_A0844_v1.md#free-and-coupled-examples) scalar tests give full rank on every full square affine matrix.
Faithfulness and equality of support traces give affiliated invertibility.
[C966](../../claims/Yin_C_A0966_v1.md#continuity-points) and [MSY23, Theorems 3.1](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [5.6](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) apply to each bounded nonempty finite subtuple without any generation hypothesis on that subtuple.
They give \(\Delta=|F|\) and injective evaluation of the free field by rational operations.
For an old finite generating tuple the concrete unital C*-algebra is separable, its inclusion has weakly dense image and the tuple belongs to \(\mathcal G\) for empty \(J\).
Finite product neighborhoods permit arbitrarily small simultaneous norm perturbations.

I found the source identifications adequate at these uses.
I checked the statement of BHK18 on PDF page 2 directly and used the recorded source inspections for AP18, FK86 and MSY23 at the stated interfaces.
I accepted these established inputs without a new audit of the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0978_v1.md#statement) | All stated representations, generating tuples, finite tests and coefficient choices, both types of letters and the factorial consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0978_v1.md#argument) | Whole proof including the spectral estimates, Lipschitz cutoffs, inverse iteration, uniform perturbation, relative Baire argument, coefficient extensions and factor applications. |
| [Finding](#finding) | [C975](../../claims/Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) | Projection splitting, open conditions, finite direction loss, Cayley substitutions, regular and rank closures. |
| [Finding](#finding) | [AP18](../literature/AP18/Yin_U001.md#ap18-u001) | Theorem 2.3.1 for bounded selfadjoint approximation in the weakly dense image. |
| [Finding](#finding) | [BHK18](../../literature/pdf/BHK18--arxiv-v2.pdf#page=2) | Theorem 1.2 in the complete closure of the generating tuples. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Equality of internal suprema with the free values on pencils over the fixed rank closure. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Both linearizations, both actual closure isomorphisms, maximal Delta and free-field evaluation. |
