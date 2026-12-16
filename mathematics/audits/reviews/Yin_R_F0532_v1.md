---
author: Yin
---

# A logarithmic number of random pairs and the small singular values

## Finding

At 2026-12-16T03:53 UTC I independently checked the full [F0528 v1 candidate of 2026-12-16T03:52 UTC](../../claims/Yin_C_F0528_v1.md#decision-few-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, its mathematical inputs and the relevant Task scopes before consulting the [independent review of the directed changes](Yin_R_F0518_v1.md#finding).
I received no development dialogue, strategy notes or proposer defenses.

The implication in (2) and the examples of (1) hold.
The probability bound controls failure of the implication jointly over positions and values.
It gives no lower bound on the probability of the size cutoff, and conditioning on that cutoff could change the laws.
The result assumes visibility and the singular tail bound before replacement.
It settles neither the full affine determinant problem nor the planar convergence problem.

### Selection and polynomial evaluation

In F0514 the \(h+1\) disjoint gap intervals start above \(b^4\), so at most \(h\) finite values of \(-\log s_i\) can meet them.
The resulting \(k\) includes all zeros, and the bounds \(s_i\le t e^{-b^5}\) for \(i\le k\) and \(s_i>t e^{b^5}\) otherwise hold simultaneously.
The first \(k\) right singular vectors and the conjugate left frame satisfy the two residual hypotheses.
The coefficient \(B\) has the required norm bounds even if singular.
I checked the sequential argument and the scope of its earlier review.
At each stage the normalized cofactor functional is fixed before choosing the next pair.
The two visibility tests discard at most \(2\eta n^2\) pairs, and removing unavailable endpoints, loops and sites outside \(O\) costs \(o(n^2)\).
The phase choice preserves the next exterior norm bound, giving \(\log^+\|S_k^{-1}\|=O(b^4)\) for \(k>0\).
This absorbs the \(O((1+k^2)e^{-b^5})\) error in the scaled Schur complement, while the complementary determinant loses a factor tending to one since \(Nk e^{-b^5}\to0\).

Expose the uniformly sampled positions in random order, counting a miss only while the list is incomplete.
At every history the miss probability is at most \(3\eta n^2/(c n^2-m)<1/10\) eventually.
For any prescribed set of \(m-h\) misses the successive conditional bounds multiply.
The union bound gives \(2^m10^{-(m-h)}\le n^{-40}\) since \(h/m\le 1/20\) eventually.
For \(k=0\) the unmodified determinant suffices.

For each pair the forms \(x+\mathrm i y\) and \(x-\mathrm i y\) multiply the two directed blocks.
There are at most \(2q\) affected rows, even if other pairs share endpoints.
At the proposed complex increment these forms change by \(t\lambda_a\) and zero, respectively.
Thus the witness is a value of the same polynomial whose real evaluations give the random determinant.
Passing from this value to the largest coefficient costs at most
\[
 m\log\binom{2q+2}{2}+2qm\log(n^2+1)=O(b^2)
\]
in logarithm, and \(k\log(1/t)\le h(4h+3)b^5=O(b^7)\).
This proves (4) with positive coefficient norm.

Given all positions and the earlier values, the chosen coefficient in the remaining variables is a polynomial in the current pair with exactly the current maximum coefficient norm.
A fixed ordering resolves ties measurably.
Conditional independence preserves (1) for this choice, and success leaves a coefficient at least \(e^{-a_n}\) times the previous norm.
Induction through the scalar final value costs \(ma_n\) with total exceptional probability at most \(m n^{-1-\epsilon}\) in addition to the sampling error.
This yields (5) without imposing a size truncation on the conditional laws.

### Clipping and examples

The first \(k\) terms of \(H_u(L)\) are nonpositive.
Among the others only indices through \(h\) can incur a clipping cost, each at most \((4h+3)b^5\).
On the size event the perturbation has rank at most \(2qm\) and norm \(O(m n^3)\le n^4\) eventually.
For any threshold, intersecting the span of right singular vectors above it with the perturbation kernel loses at most the rank in dimension and preserves the strict lower norm bound on that intersection.
Reversing the matrices gives the two-sided count estimate, hence the integrated error at most \(2qm(6b+b^4)\).
The triangle inequality on each such span also bounds the displacement of each ordered singular value by the perturbation norm.
The logarithm above \(n^6\) therefore contributes at most \(N/n^2\) additional error, uniformly in \(\|L\|\).
For each positive \(s\), \(\log^-s\le b^4+\log\max(s,u)-\log s\), and the excess over \(\log s\) in the clipped sum is nonnegative at every index.
This proves (2) and gives \(o(n)\) when \(a_n=o(n/b)\).

The conditional interval bound implies the marginal bound by averaging.
For a univariate polynomial of degree at most \(d=2q\), deleting \(d\) intervals of radius \(\rho_n\) cannot exhaust a bounded sublevel set of probability greater than \(d n^{-1-\epsilon_0}\).
At \(d+1\) separated points the interpolation denominators have modulus at least \(\rho_n^d\) and the numerator coefficient sums are at most \((1+n^3)^d\).
Taking the threshold strictly below the reciprocal interpolation factor times the coefficient norm thus bounds the sublevel probability.
Apply this first to a maximal coefficient polynomial in the second coordinate and then condition on that coordinate to test the first.
The two factors cost \(O_q(1+b+\log(1/\rho_n))\) in logarithm and the exceptional probability is \(O_q(n^{-1-\epsilon_0})\), absorbed by the strict exponent slack.
The zero polynomial has an empty strict sublevel event.
For independent unbounded coordinates one may discard the tails in each interpolation step and add their probabilities.
With \(0<\sigma_n\le1\) the Gaussian density gives interval mass \(O(n^{-4})\) at the stated radius and the prescribed means give exponentially small tails.
The separated uniform grids give interval mass at most \(n^{-3}\).
These examples verify the polynomial test, with the modulus cutoff in (2) still imposed separately.

### Sources and scope

The directed determinant estimate is the substantive project input.
Its deterministic hypotheses are explicit here, so I did not re-audit their probabilistic derivation.
The comparison to F0515 concerns its directional derivative test only.
The new estimates use elementary dimension, polynomial and probability calculations, and I found no outstanding source issue.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Replacement](../../claims/Yin_C_F0528_v1.md#statement) | All deterministic and conditional hypotheses, probability, cutoff implication and sublinear loss. |
| [Finding](#finding) | [Directed evaluation](../../claims/Yin_C_F0528_v1.md#proof) | Full argument from adaptive sampling through (3)–(5), including the empty list and conditional substitutions. |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0528_v1.md#clip) | Both clipping bounds, singular value displacement and final log loss without an upper norm assumption. |
| [Finding](#finding) | [Laws](../../claims/Yin_C_F0528_v1.md#laws) | Conditional and independent coordinate tests, tails, Gaussian and grid examples. |
| [Finding](#finding) | [Deterministic hypotheses](../../claims/Yin_C_F0514_v1.md#statement) | The two frames, tail cutoff, coefficient and sequential determinant assertion. |
| [Finding](#finding) | [Bilinear test](../../claims/Yin_C_F0514_v1.md#tensor) | Use of the cofactor functional and exceptional pair count. |
| [Finding](#finding) | [Successive changes](../../claims/Yin_C_F0514_v1.md#changes) | Gap, sequential choices, phases and determinant bound uniform in the upper tail. |
| [Finding](#finding) | [Earlier review](Yin_R_F0518_v1.md#finding) | Applicability of the unchanged deterministic list estimate. |
| [Finding](#finding) | [Derivative test](../../claims/Yin_C_F0515_v1.md#statement) | Comparison of hypotheses on the distinguished laws only. |
| [Finding](#finding) | [Affine determinants](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Intended use for the bottom singular values at one level. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Boundary between the conditional replacement result and the triangular-array question. |
