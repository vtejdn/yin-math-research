---
author: Yin
---

# Random sums in measure and projections at several scales

## Finding

At 2026-12-20T06:15 UTC I completed an independent review for Yin as a Codex agent covering the full [statement](../../claims/Yin_C_A0876_v1.md#statement) and [argument](../../claims/Yin_C_A0876_v1.md#argument) of C876 v1 as registered at [2026-12-20T06:11 UTC](../../claims/Yin_C_A0876_v1.md#decision-initial).
I took no part in development, read the fixed candidate and its necessary inputs in isolation and received no development discussion, author defense or prior verdict on this candidate.
The [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) served only to delimit scope.

**Mathematical finding.**
The argument establishes the six equivalent tests, the three equal-weight reductions, both similarity consequences and the summed estimate (4) for any maximizer of (3).
The variance-one convention applies to the centered laws in 2 through 5.
In 6 the normalization is unit second moment, since an orthonormal system can contain a constant.
The proof covers this full range without centering.

### Tails and integration

At \(t=s^{-2}\) the defect integrand exceeds \(1/2\) above \(s\), and below \(s\) it is at most \(ts^2\) for any \(t>0\).
Thus the two tail estimates give uniformity in both directions, including over varying second algebras.
Products of truncated Hilbert factors converge in the tensor Hilbert space and in measure to the same affiliated tensor.
Orthogonality eliminates every cross term after weighting, even for repeated entries.
The [rank splitting in C868](../../claims/Yin_C_A0868_v1.md#common-cutoffs-and-weights) then applies twice with common bounds because \(w^{-1}\otimes I\) has fixed singular law.
All four specified systems are orthonormal.

Conditioning the real Gaussian sum on its moduli gives weights \(\lambda_i r_i^2/R^2\) on \(R>0\).
The zero event contributes no tail, and \(\mathbb P(R>K)\le K^{-2}\) uniformly.
Letting \(s\) grow at fixed \(K\) and then increasing \(K\) proves the real test.
The [tail bound for sums](../../claims/Yin_C_A0875_v1.md#truncation-and-weights) applies to the two real copies with the indicated \(1/\sqrt2\) normalization.

For simple scalar coefficients the trace identity holds on each cell.
Truncation and simple approximation give measure convergence both on almost every fiber and in the product.
Bounded continuous tests therefore give measurable fiber integrals and pass to the limit by domination.
Uniqueness of the resulting probability measures gives Borel tails even at atoms.
For the bounded list the two resolvents also converge in measure under this approximation and stay contractions.
Products with the fixed \(a_i,a_i^*\) are uniformly bounded, hence converge in trace, so the Gaussian \(b_{it}\) integrates the product on each fiber.

### Derivatives and the common maximizer

In [C874 v2](../../claims/Yin_C_A0874_v2.md#the-two-resolvents) the alternating pairings give the same conditional recursions for the two free laws.
The [minimum](../../claims/Yin_C_A0874_v2.md#the-unique-minimum) uses the two conditional resolvents in the stated order.
For total weight \(m>0\) the substitution \((\lambda/m,mt)\) leaves both the resolvents and the objective unchanged.
At \(m=0\) the minimum is attained at \((I,I)\).
Norm continuity in the square roots of the weights makes the affine slopes at the two minimizing pairs converge to \(t b_{it}\), including for new coordinates at zero.

For a Gaussian fiber \(I+tD^*D\ge I\) permits the [traced derivative of C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) in both real directions.
Differentiating \(Y\) in \(\bar z\) gives \(-tYB^*DY\), so the second derivative uses \(I-tDYD^*=X\) and equals \(t\|X^{1/2}BY^{1/2}\|_2^2\) on the fiber.
The variance derivative and the mixed spatial derivative of the density both multiply it by \(|z|^2/u^2-1/u\).
On compact positive variance intervals Gaussian decay dominates the polynomial factors for differentiation and both integrations by parts.
The mixed derivative bound \(t\|B\|^2\) is independent of every other coefficient.
Using the same standard Gaussians as the weights vary gives joint continuity of the averaged partials by domination.
The quadratic bound on the logarithm gives continuity of the values, so integrating down to zero verifies the right derivatives even when several weights vanish.

In both settings the radial derivative at one is the defect, since the scalar derivative at a radial factor \(r\) is bounded by \(1/r\) near one.
Successive coordinate increments on the nonnegative orthant give the feasible slopes.
At any maximum, the slope to vertex \(i\) is \(\sum_j\beta_j(t_j b_{i t_j}-\delta_{t_j})\le0\) for that same mixture at all scales.
Each small spectral projection costs at most \(2\delta_{t_j}\) in trace.
Positivity in each factor gives \(4b_{i t_j}\ge\|p_j a_i p_j\|_2^2\) without commutation.
The estimate is on the weighted sum and allows a different projection at each scale.

### Affiliated families and equal weights

The meet of finitely many right cutoffs bounds all compressed entries.
Compression decreases every singular tail, hence every defect, uniformly in the mixture.
Intersecting the one-scale projection with the initial cutoff loses less than \(\epsilon/2+\epsilon/2\) in trace and keeps the bound \(2/\sqrt t\) because \(\delta_t\le1\).
The scale \(t\) is independent of the finite list.
The same Gaussian sequence works for every finite list, so [C875](../../claims/Yin_C_A0875_v1.md#decision-reviewed-weight-descent) applies at \(q=2\) in one fixed algebra.
Its finite-subset ultralimit allows arbitrary index sets, with truncation errors controlled at each fixed moment cutoff.
In its descent estimate \(4\gamma=1/32\) is half the coefficient \(4^{-2}\), allowing absorption before the moment cutoff is removed.
The constant inclusion is normal, unital and trace preserving.
This returns one weight to the original algebra without selecting a common Gaussian sample.
The [two criteria of C868](../../claims/Yin_C_A0868_v1.md#decision-reviewed-common-compression) permit the same weight on the left and right for an arbitrary subgroup or the image of the dense subalgebra's unit ball.

For rational weights omit zero blocks.
Normalization of each remaining disjoint block preserves the Gaussian law or the free pair covariances and vanishing higher cumulants.
Truncation extends equality of singular laws to affiliated entries.
At fixed \(t\) the common equal-weight bound passes to each real vector by bounded continuous testing on its fixed list, hence to their supremum.

### Source scope

The named inputs cover their uses.
I checked [BHL21, Proposition 5.7(1), (4) and (5)](../../literature/pdf/BHL21--arxiv-v2.pdf#page=37) with its [sequential separability reduction](../literature/BHL21/Yin_U001.md#separability-in-the-applications), [AP18, Theorem 9.1.2](../../literature/pdf/AP18.pdf#page=146) for the trace-preserving conditional expectation in C875, and the [circular](../literature/NS06/Yin_U003.md#inspected-passages) and [semicircular](../literature/NS06/Yin_U004.md#inspected-mathematical-input) normalizations against NS06, printed pp. 187 and 228.
I used [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) at its recorded finite-trace scope.
These checks accept the established inputs without a full review of their original proofs.
No unresolved source or mathematical dependency was found for this argument.
This finding covers C876 v1 alone and supplies no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0876_v1.md#statement) | All six tests for arbitrary affiliated families, equal weights in 2 through 4, both similarities and the bounded-list estimates at finitely many scales. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0876_v1.md#argument) | Whole proof including variable tracial extensions, Gaussian integration, derivatives on the closed orthant, one maximizing vector, projection constants, finite tests and descent. |
