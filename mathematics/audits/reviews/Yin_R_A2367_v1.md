---
author: Yin
---

# Transport multiplicities and repeated words in C2397

## Finding

On 2026-12-29T17:45 UTC an isolated agent for Yin independently checked the full statement and argument of [C2397 v1 through its initial decision](../../claims/Yin_C_A2397_v1.md#decision-initial), Git blob `e56905fbcd5be5bc5387ff6fda6648730d07a851`.
The reviewer took no part in development and received the proposal and its fixed inputs without proposer discussion, defenses or prior review findings.
The proof establishes (2), its stated sharpness and all the circuit consequences at the stated scopes.

### Path estimate

The root choice in C1735 works because the two branches meet at a maximal weight and, after switching there, the sum exceeds one near zero when all weights are below half.
At a solution \(c=1-\sum_i q_i^2\le 1-q_b^2\) for every \(b\), giving \(q_b/w_b\le 2\).
In (1) the squared multiplier \(q_i^2 w_b/(h(v)^2 w_i)\) equals the product of the two transition probabilities and \(h_b/h(v)\).
With concentration at \(i\), nonzero even words have \(h(v)=1\) and their squared mass at level \(j\) is \(((1-w_i)/w_i)^j\), including the one-color case for \(j>0\).
Thus the sum in (6) is bounded by \(2\sum_v|\alpha_v|^2/h(v)\le 2\) over nonzero coefficients.

Pulling back along the final edge in \(vi\) cancels that edge in its own term and introduces the inverse edge of color \(b\) into the path for every other term.
This yields the stated recurrence even for parallel edges, and the negative sign in (1) gives \(z_j-z_{j+1}\).
For a fixed ordered pair, distinct transports are orthonormal in the group trace space.
Each Fourier coefficient occurs at most \(B\) times across the entire counted range.
Two different reduced lifts with the same start and end would produce a nonempty reduced closed walk of length at most \(4r\) by canceling their common terminal segment.
Thus \(B=1\) works whenever \(4r<g\).
Cauchy–Schwarz over readings costs \(N_v\), absorbed on the even side and bounded by \(n\) on the odd side.
For \(p>0\) the projection normalization gives \(\mathrm t P^2=1/p\) and \(\mathrm t Z^*Z\le s^2/p\).
Summing (6) over the first \(j\) levels therefore costs \(2j\) in the squared estimate for \(1-z_j\).
If \(M_j=0\) then \(z_j=0\), which alone gives the required bound.
Otherwise the weighted estimate for the \(z_j\) gives (2) also when the common lower bound vanishes.
In the sharpness example the directed segments from a given lift are distinct through length \(2an-2\).
The connected cycle has one kernel dimension in the ordinary trace, hence \(1/a=n/(r+1)\) in the group trace.

### Circuit consequences

For the prescribed circuits and fixed \(K,\theta\), C2006 gives logarithmic divergence under exact divisibility and injectivity along an unbounded sequence.
With at most two terms the integral is nonnegative by integrality and the Haar law of the infinite-order ratio in the two-term case, including equal magnitudes by the integrable log-sine formula.
With at least three colors each allowed transition in (5) has probability below one, or each concentrated pair has squared factor below one.
Choosing weights for the finitely many absolute coefficient lists gives a common \(\rho<1\) and also a uniform strict decay rate in the dominant case.

The residual used here is the summed Hilbert norm of \(A_cV_c\) **before** (15) in C2006, valid for each simultaneous partition (14) in the original representatives.
Normalization divides by at least one.
The \(d_0\) separate rows give a lower bound by \(|(a-1)I_{d_0}|\) on input norms.
For \(s=e^{-\theta L/8}\) the two cutoff losses are at most \(2d_0\arcsin(s/2)/\pi\) and \(\exp(-\theta L/2+o(L))\).
The trace of the intersection loses at most their sum even for noncommuting projections.
The lower bound \(s\) for \(V_c\) gives a closed image of the same dimension, on which the normalized matrix has norm at most \(s\).
Intersecting this image with the kernel of the deleted coordinates costs at most \(u\) by polar decomposition, regardless of which coordinates were chosen.
Projection onto the remaining spectral space through \(s\) is injective there, giving (8) by trace comparison.

Since \(1\le d\le n\le n_0\) and \(n_0\) is polynomially bounded, the error in (9) is uniformly smaller than \(1/(2nd)\) for \(r\le n\) at large \(L\).
The integer gap \((\lfloor n/d\rfloor+1)d-n\ge1\) proves (3).
It also places every eligible \(j\) in range for (9).
Retaining \(1/n\) gives \(M_j-d\ge d^2/(2n)\), whereas each word with more than \(d\) readings can supply at most \(n\rho^j\) of this excess.
This proves (4), and the dominant total mass bound forces \(j=O_K(\log(n/d))\) whenever such a \(j\) exists.
In the undeleted component a singleton output would contradict survival modulo the left ideal, since its scalar times translation is invertible.
Thus every input admits arbitrarily long paths.
The uniform growth from C2006 allows length \(\lfloor(\log n)/(2\log K)\rfloor\) by pigeonholing, while (4) supplies length at least \(g/2-2\) for large \(g\).
The larger available length meets both requirements for every fixed \(0<\xi<1/2\).

### Sources and limits

The declared sources cover the nontrivial inputs used here.
C2394 supplies the endpoint comparison only.
This review checks applicability of the fixed C2006 estimates, including the distinction between the component residual and the global estimate (5).
It does not re-audit the underlying circuit construction or decide existence of a realization or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2397_v1.md#statement) | Transport multiplicities, spectral estimate and sharpness, uniform circuit consequences with and without deletions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2397_v1.md#argument) | Full proof including zero masses, Fourier estimates, trace dimensions, girth, multiplicities and diverging lengths. |
| [Finding](#finding) | [C1735](../../claims/Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Weight existence and ratio bound, endpoint recurrence and its use for the counted paths. |
| [Finding](#finding) | [C2006](../../claims/Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Exact divisibility hypotheses and logarithmic consequence, simultaneous splittings (14), residual before (15), retained coordinates, polynomial size and component growth. |
| [Finding](#finding) | [C2394](../../claims/Yin_C_A2394_v1.md#decision-reviewed-matrix-paths) | Comparison with counting paths by ordered endpoints at one stage. |
