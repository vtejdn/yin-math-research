---
author: Yin
---

# Review of a semidefinite diagonal increment seen by the reference spectral window

<a id="visible-singular-increment-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:09 UTC a separately assigned agent acting for Yin checked the [fixed ninth version](../../claims/Yin_C_F0356_v9.md#statement) and its necessary fixed mathematical inputs.
The reviewer developed a different polynomial problem and had no substantive development context for this proof or its example.
The statement and proof were inspected before their fixed dependencies without consulting a working draft, development dialogue, author explanations or prior findings on this revision.
The theorem and stated two-channel example are valid with the specified energy and coupling qualifications.

The two positive-mass diagonal atoms admit equal active masses without changing the original distribution; a zero residual mass requires no inactive draw.
The remaining Bernoulli selectors are independent of the diagonal-free matrix \(H_*\).
The deterministic increment on an active flip is bounded above by \(C D_i/\sqrt N\) and below by \(c_1(O\otimes e_i e_i^*)/\sqrt N\).
In particular monotonicity on the full physical space survives a kernel in \(B\).
The original bounded-entry local theorem and its diagonal-noise-free counterpart apply at the fixed isolated physical root, with arbitrary polynomial failure because the growing raw cutoffs eventually leave these bounded laws intact.
The estimate on the \(b=N^{-1/3}\) projection gives \(P D_iP\) of norm \(O(b)\); one may compute the nonzero singular values on the site compression \(D_i P D_i\) using the imaginary part of the resolvent at height \(b\).

On the reference subspace, \(F_i=P(O\otimes e_ie_i^*)P\) need not be a projection or commute with other \(F_j\).
The positive bound \(F_i^2\le CbF_i\) and \(\sum_i F_i\le I\) nonetheless give the required matrix variance bound for the centered Bernoulli selector sum.
Conditional symmetrization and the signed Hermitian moment estimate apply with tolerance \(\alpha c_0/2\), independently of the success of \(P(O\otimes I)P\ge c_0P\).
Only the arbitrary-polynomial centered sampling and local estimates must survive division by the central active-count and binomial probabilities.
The reference projection exception is a property of the unchanged upper matrix and can be discarded once for the whole path at cost \(e_N\).
On the remaining event, one obtains the stated positive observed mass in the still-lower sites at each central state.

For any vector in the \(2a\)-window of \(H_q-E\), the difference from \(H_*-E\) is \(O(N^{-1/2})\) in norm, since the raw support is bounded at every site and the physical noise is block diagonal.
The resulting leakage from \(\operatorname{ran}P\) is \(o(1)\), preserving a fixed positive observed mass by contraction of the site/channel projection.
The \(a=N^{-31/32}\) local bound gives \(O(a)\) upper weight per site and \(O(Na)\) near-space dimension.
The next \(\ell=\lceil N^{1/8}\rceil\) sites are uniform in the remaining eligible pool conditional on the prefix, not on any future successes.
The fixed-vector sampling exponent \(\ell/(Na)\asymp N^{3/32}\) dominates the complex-sphere net cost \(O(N^{1/32}\log N)\) and the polynomial union over central counts and positions.
This proves the projected batch bound simultaneously on the actual random near space.

In the upper spectral span of an ordered eigenvalue in the \(N^{-3}\)-window, orthogonality of the spectral split gives at least \(\lambda_j+a\|y\|^2\) before the batch.
If \(\|y\|\) is large enough, the existing surplus \(c a\ell/N\) crosses the window since the increment is positive everywhere.
Otherwise the triangle inequality and the observed mass of \(x\) give \(\|\Pi_{I_q}(x+y)\|\ge c'\sqrt{\ell/N}\), with gain at least \(c''\ell/(N\sqrt N)\).
Both gains exceed \(2N^{-3}\) for large \(N\).
Neither case needs \(B\) invertible on the orthogonal channel complement.
The variational characterization then gives at most \(\ell\) visits for each eligible index.
The fixed eligible-index proof uses positivity and the upper increment bound, while its endpoint near-counts and initial inverse-trace estimate follow from the same local inputs.
Taking the unconditional bound on the nonnegative count avoids any factor \(N e_N\).
The central binomial maximum mass \(O(N^{-1/2})\) times \(\ell\,O(Na+(\log N)^{3/2})\), plus previously charged errors, gives the claimed \(O_E(N^{-1/4})+O(e_N)\) floor failure.

The finite limiting physical resolvent bounds the free spectral mass in the \(t\)-window by \(C_Et\) for small \(t\).
This makes the negative logarithmic tail integrable even without a full-rank diagonal support difference.
The bounded free pencil controls its positive tail.
The finite-target clipped-log theorem at \(N^{-3}\) applies to the actual original centered pencil.
The stated marginal and dyadic summability assumptions on \(e_N\) thus give convergence in probability and dyadic almost-sure convergence under every allowed coupling.
In every dimension the ordinary normalized log is bounded above by the clipped one, yielding the full-size almost-sure limsup at this \(E\) with the \(1/(mN)\) normalization.

In the example any common reducing projection must commute with \(E_{11},E_{22}\), hence is diagonal, and commutation with \(E_{12}+E_{21}\) forces its diagonal entries equal.
Each diagonal-law difference belongs to the line spanned by \(E_{11}\), and the chosen one is \(2E_{11}\).
The three zero-diagonal reference Wigners have norm at most 20 except with exponential failure: the normalized sign sum at a fixed real unit vector has squared coefficient sum at most \(2/N\), and the \(1/4\)-net union at threshold 10 leaves an exponential bound.
The estimate also controls complex vectors since the matrices are real symmetric.
Invertibility of \(40I+W_2\) with smallest singular value at least 20 gives \(20\|v_2\|\le b+(20+|E|)\|v_1\|\) for every unit vector in the reference window.
It follows uniformly that the \(E_{11}\) mass there is bounded below by \(c_E>0\), with admissible \(e_N\).
The generic isolated-root theorem for fixed Hermitian coefficients has no need of a full-rank support difference in its algebraic finite-exception argument.
This verifies the example outside that finite real set; at an exceptional energy applicability requires a separately confirmed isolated invertible physical root.

The fixed local block, endpoint sampling, central-count, crossing and ordinary clipping results were checked at the interfaces used here.
The projection variance bound, rank-deficient min--max split, free mass estimate and explicit example were checked directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Visible singular increment](#visible-singular-increment-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Exact statement](../../claims/Yin_C_F0356_v9.md#statement) | Bounded original laws, two atoms, visibility on \(P\), isolated root, floor, finite value and sequence quantifiers. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Projected sampling](../../claims/Yin_C_F0356_v9.md#argument) | Endpoint labels, variance for the \(F_i\), placement of \(e_N\), window leakage, conditional batching and entropy. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Crossing and ordinary logs](../../claims/Yin_C_F0356_v9.md#crossing) | Min--max without full-channel coercivity, eligible counts, finite free log and marginal/dyadic normalization. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Two-channel example](../../claims/Yin_C_F0356_v9.md#example) | Irreducibility, rank-one support increment, reference mass and scope of generic and exceptional energy conclusions. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Physical root](../../claims/Yin_C_F0374_v1.md#statement) | Isolated finite invertible physical root at the energy. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Local block bounds](../../claims/Yin_C_F0374_v2.md#statement) | Both original bounded and diagonal-noise-free matrices with arbitrary-polynomial failure. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Endpoint model](../../claims/Yin_C_F0356_v6.md#endpoints) | Equal atom masses, random permutation, central count transfers and binomial maximum mass. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Available remaining sites](../../claims/Yin_C_F0356_v6.md#available) | Symmetrization, squared-matrix control, conditional uniform batches and near-space net. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Eligible indices](../../claims/Yin_C_F0356_v6.md#crossing) | Inertia count using the positive order and bounded upper operator increment. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Finite exceptional set](../../claims/Yin_C_F0356_v8.md#algebraic) | Algebraicity and nonzero Jacobian outside finitely many real energies for the explicit Hermitian coefficients. |
| [Visible singular increment](#visible-singular-increment-whole-proof) | [Clipped logarithm](../../claims/Yin_C_F0186_v40.md#determinant) | Finite normalized free target, original centered input and polynomial floor. |
