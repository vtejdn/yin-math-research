---
author: Yin
---

# Independent review of all dyadic dimensions at a nonresonant critical point

<a id="all-dyadic-nonresonant"></a>
## Finding on the original sequence

Review performed on 2026-12-01T21:34 UTC for Yin.
I previously reviewed the fixed-cap, all-dimension convergence-in-probability argument but did not develop this increasing-accuracy word estimate or the growing-cap restoration.
The inspection used the fixed v6 and its directly needed fixed inputs without development drafts or an existing finding about this revision.
For each fixed nonreal point meeting the pulse condition in the stated real bounded-or-critical model, the original ordinary normalized logarithm converges almost surely along every dyadic size under each coupling.
The polynomial exceptional curve and the sign-odd class enter through their previously established sufficient pulse conditions.
The full-size conclusions remain convergence in probability and an almost-sure limsup.

### True variance-only diagonal and the inverse guards

For \(Z=|\zeta|^2\) the sum \(\sum_j 2^j\Pr(Z>\epsilon^2 2^j)\) is bounded by \(2\epsilon^{-2}\int_0^\infty\Pr(Z>u)\,du\), up to a harmless beginning interval.
The union bound over the \(N\) original diagonal sites and countably many fixed \(\epsilon>0\) gives the almost-sure dyadic \(o(1)\) diagonal norm under arbitrary coupling.
Its normalized squared Hilbert--Schmidt expectation is \(O(N^{-1})\) when the diagonal is removed.
For a bounded possibly nonsymmetric upper law the real off-diagonal Wigner norm has median at most \(2+\epsilon/2\) eventually by the fixed marginal confinement.
The norm is convex and \(\sqrt{2/N}\)-Lipschitz in all unscaled independent bounded real coordinates, so the upper tail above \(2+\epsilon\) is exponentially small by the bounded-product convex estimate.
For a symmetric unbounded color the conditional-small core can be rescaled by a variance upper factor \(1+O_K(N^{-3/2})\) in the even-walk norm comparison.
Its triple middle-edge loss \(O_K(N^{-1/2}\log^{27}N)\) and the large flag-count loss are dyadically summable.
Rank changes are bounded by the number of flags times a fixed word constant.
The original pathwise weak polynomial comparison therefore passes to the conditional-small base on the dyadics, the free negative fraction tends to zero, and the original uniform sign-block inverse argument gives the ordinary base log.
All these norm and inverse guards can be imposed on the complete base separately from the flagged values.

### Rooted words of increasing length

On the finite and free singular-square intervals common to the guards the geometric inverse expansion has uniform ratio bounded away from one.
At tolerance \(\log^{-H}N\) this gives a polynomial of degree \(d=O_H(1+\log\log N)\) in the color entries and coefficient \(\ell^1\) norm at most \(C^d\), including all choices of finite channel paths.
At raw height \(N^{1/8}\) symmetry preserves centering for the further clipped conditional-small variables.
Their raw omitted second moment is \(O(N^{-1/8})\) by integrating the cubic tail and dividing by the bounded conditional denominator.
For fixed bounded laws the further clip is eventually inactive.
Telescoping on both norm guards costs at most \(d C^d\) times the sum of normalized Hilbert--Schmidt differences.
Squaring and averaging over an independent uniform site therefore costs \(N^{-1/8+o(1)}\), allowing for the full inverse-polynomial coefficient sum and the original two-moment diagonal.
No global guard probability has been multiplied by a number of sampled endpoints.

For a fixed-root connected shape with \(v\) vertices, \(e\) distinct colored edges and total length \(l\le2d\), there are at most \(N^{v-1}\) labelings.
Every surviving multiplicity \(k\ge2\) costs at most \(C^kN^{-k/2+(k-2)/8}\).
The resulting exponent is \(-(e-v+1)-(3/8)(l-2e)\); both deficits are nonnegative integers.
Nonleading contributions thus lose at least \(N^{-3/8}\).
There are at most \((2d+2)^{O(d)}=N^{o(1)}\) single-walk or paired-walk shapes.
The doubled-tree expectations match the free colored pairings with errors \(O(d^2/N+dN^{-1/8})C^d\), by the normalized falling-factorial count and conditional variance comparison.
For the variance two fixed-root closed walks with disjoint colored edge sets cancel against the product of means.
If they share a colored edge, a doubled tree is impossible because each closed walk using it traverses that tree edge at least twice.
The product expectation on a shared edge obeys the same absolute bound by the moment inequality for the two multiplicities.
The squared fluctuations and squared mean errors keep a power rate up to \(N^{o(1)}\).
Cauchy--Schwarz and the total coefficient sum give the same conclusion for the full polynomial without any independence between different trace words.
Markov at a fixed negative logarithmic tolerance preserves a positive power, with the separate global guard failures charged once.

### Logarithmic cap and stopped original return

Each ideal pair determinant is a fixed polynomial of real amplitude with no real zero.
A nonconstant one grows in modulus at both real ends and a constant one equals one.
Thus its positive absolute minimum and the norm upper bound \(C(1+|t|)\) in dimension \(2m\) yield \(s_{\min}\ge c(1+|t|)^{-(2m-1)}\).
On \(|t|\le\log(N+3)+K\) the on-site error \(O(\log^{-(2m+1)}N)\) and off-site error \(O(\log N\,N^{-1/32})\) preserve this floor.
The determinant of the complete retained block loses at most \(O_K(\sqrt N\log\log N)\) in its log.
Collision losses \(O_K(1)\), expected geometric removals \(O_K(N^{1/4})\), and the power-probability bad diagonal sites yield expected suppressed count \(O_K(N^{1/2-c'})\) on the base/count guards.
The local failures can be counted before the geometry-dependent deletions since the original isolated matching is independent of the base given its size.
Additional fourth-trace failure has its own summable probability.

Suppressed amplitudes keep the full conditional law above \(T=K\sqrt N\) because the growing upper categories are only exposed on retained sites.
The stopped cost for each suppressed draw is \(O_m(N^{-2}+T^{-1})\), yielding \(O(N^{-c'})\) overall.
Retained amplitudes beyond \(L_N\sqrt N\) have unconditional expected count \(O(N^{1/2}L_N^{-3})\) and final per-draw cost \(O_m(N^{-2}+(L_N\sqrt N)^{-1})\).
Thus their failure is \(O(L_N^{-4})\) up to a smaller polynomial term.
With \(L_{2^j}=\log(2^j+3)\) these failures sum over all dyadic sizes.
The restored moderate log loss per physical dimension is \(O_K(\log N/\sqrt N)\), and every true entry is ultimately used.
The first Borel--Cantelli lemma and the original regularized upper bound now give the ordinary fixed-point comparison under each coupling.

## Review relationships

| Review | Relationship |
| --- | --- |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [Exact v6 theorem](../../claims/Yin_C_F0380_v6.md#statement) | Whole dyadic sequence, fixed nonresonant center, permitted original critical and bounded laws and arbitrary coupling. |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [True background](../../claims/Yin_C_F0380_v6.md#argument) | Variance-only diagonals, nonsymmetric bounded upper laws, norm guards and logarithmic-logarithmic approximation degree. |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [Rooted increasing words](../../claims/Yin_C_F0380_v6.md#moments) | Extra symmetric clip, fixed-anchor labels, two deficits, variance, growing shape count and polynomial coefficient sum. |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [Entire original return](../../claims/Yin_C_F0380_v6.md#return) | Ideal compact and infinite amplitude floors, geometry, two conditional tails and summable dyadic costs. |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [Original two-stage experiment](../../claims/Yin_C_F0380_v3.md#return) | Exposure order, degree at most twice the affine dimension and stopped root test. |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [Fixed cap and base](../../claims/Yin_C_F0380_v3.md#base) | Scalar free target, sign-space inverse, conditional-small backgrounds and ordinary base log. |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [Core norm](../../claims/Yin_C_F0373_v5.md#core-norm) | Upper variance rescaling and conditional symmetric clip. |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [Bounded-product concentration](../../claims/Yin_C_F0187_v2.md#argument) | Median-centered convex concentration on independent bounded real coordinates. |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [Sampled geometry](../../claims/Yin_C_F0373_v11.md#geometry) | Uniform endpoint restrictions, fourth trace, polynomial failures and expected geometric removals. |
| [All-dyadic nonresonance](#all-dyadic-nonresonant) | [Exceptional centers](../../claims/Yin_C_F0380_v5.md#statement) | Algebraic exceptional curve as sufficient test for the claimed corollary. |
