---
author: Yin
---
# Determinants of stacked systems with a singular two-site evaluation

## Finding

At 2026-12-15T23:57 UTC an isolated Codex reviewer for Yin checked the complete argument of [F0484 v1](../../claims/Yin_C_F0484_v1.md#statement) at its 2026-12-15T23:54 candidate, including the moment-free tests and both sets of counterexamples.
The reviewer took no part in proof development and formed initial findings from the candidate, its mathematical inputs, the Task scopes and applicable rules without prior reviews, development discussion or defenses.
Only after forming those findings did the reviewer check the cited ledger proposal for provenance.

The proof supports all the stated conclusions for each fixed \(1\le d\le6\) and each of the two evaluations, including restriction to either parity.
Under (2) the almost-sure limit at \(d=5\) remains undecided here.
This finding covers the specified family in F0013 and the particular scalar polynomial at zero in F0014.
It gives no completion verdict for either Task.

### Invertibility and conditioning

The identity pivot has determinant one, and the Schur complement is \(-D^*D\).
The free calculation uses bounded triangular factors in a finite tracial algebra.
Consequently the log determinant of the pencil is \(2/a\) times the integral of \(\log s\) for \(D\) with domain mass two, matching the finite sum with weight \(1/n\).
For \(F\) the same multiplier uses \(a=1\) and \(Q\) with domain mass one.
Each free block expands by at least six, and \(H^*H\ge I\).
At the transposed two-site tuple, vectorization gives \(DH e_1=0\), with \(H e_1\ne0\), so both determinants vanish.

For distinct colors, minimizing the scalar quadratic in \(\sqrt{x^2+(x')^2}\) gives the claimed lower bound for the two-block Gram matrix.
The squared operator norms of the two restrictions of its stacked left inverse sum to at most \(2/[64(1-\cos(\pi/6))]<1/2\).
This inverse is a measurable function of the diagonals.
At sites with all \(|x_{ij}|\le4\) each single inverse has norm at most \(1/4\).
The expected number of exceptional sites in F0483 is therefore at most \(\Lambda_n=o(n)\).
Conditioning on all diagonals preserves independence and centering of the strict uppers, and distinct site exceptions are independent before conditioning.
These facts justify the path coefficient choices, the single-edge cancellations and the exceptional-label factors in the inverse estimates.
The fourth and sixth rows of F0483 suffice in probability, including the two-color case with bounded \(\Lambda_n\).
The first and second rows give summable failure probabilities for six colors or under (4) with at least four colors.
Only these four rows of the six-row table are needed.

### Logarithms and modes of convergence

Projecting the left inverse onto its first channel gives a left inverse of \(Q\) without increasing its Hilbert–Schmidt norm.
On success the inverse square sum for either singular list is bounded by \(\|K\|_{\rm HS}^2\).
Tightness after division by \(n\) controls the negative excess via \(e^{-2t}\), while weak convergence of the square Gram laws makes every fixed clipped negative mean tend to zero.
The free laws have no mass at or below one.
In the summable regimes the additional probability of \(s_{\min}<n^{-2}\) on success is \(O(n^{-3})\) by the first moment of \(\|K\|_{\rm HS}^2\) extended by zero.
Concentration applies to the clipped statistic on the original independent row blocks, without conditioning on success.
The rank cost is bounded for each fixed polynomial, so variation \(2\log n\) gives summable deviations from its deterministic expectation.
Convergence in probability then forces that expectation to vanish and eventual removal of the clip gives almost-sure convergence.

Clipping the positive log above the free support leaves only \(o(n)\) possible excess terms almost surely.
For a top fraction \(\delta\) the difference between its sum and the entire excess, divided by \(n\), is eventually at most \(\delta\) times the clipping height.
The sum and product bounds thus transfer the required tail condition through fixed block operations.
The zero-diagonal inputs have vanishing half-power tails, and the number of diagonals above any fixed positive threshold is \(o(n)\) almost surely by truncation and bounded differences.
These facts give sufficiency of \(J_n\to0\).
For necessity, the negative part is already controlled and the positive log sums of \(D^\dagger\) vanish after normalization on success in the stated mode.
Compression of \(D\), or recovery of \(W_1\) from \(D^\dagger Q=H\) followed by recovery of each \(W_j\) from \(W_j-e^{i\theta_j}W_1\), gives the input tail condition.
Subtracting the zero-diagonal parts recovers \(J_n\) in the same mode.
For \(L\), the singular list of the stacked diagonal part repeats each site length twice.
The two sum comparisons cost at most \(\delta\log2\) plus the normalized top sum of the remainder in each direction.
Thus the error after subtracting \(4B_n/a\) tends to zero in the stated mode without a boundedness assumption on \(B_n\).

Under (2) the expected normalized diagonal log sum vanishes by splitting at a fixed large modulus and using \(\log^+u=o(u^2)\) above it.
The probability of any modulus above \(n^3\) is \(O(n^{-5})\), and clipping at \(3\log n\) again gives summable concentration.
Bound (1) additionally gives bounded \(\Lambda_n\).
The total normalized second moment in the root transfer is at most \(d\) plus the bound in (2).
For each fixed positive exponent the row estimate gives a higher moment on a sufficiently late tail, using the fixed word chain for \(F\).
Almost-sure convergence of the positive log sums gives the upper limit bound by dropping the negative part.
Summably accurate deterministic subsequences from convergence in probability supply equality separately on either parity under any coupling.

### Failure probabilities

For one color the real edge with zero diagonals is a tree witness, and both evaluations are invertible at zero.
The component construction gives summable absence probabilities and polynomial support bounds, sufficient also for all positive finite root moments in the atomic case.
For the other constructions each prescribed nonzero strict upper has probability of order \(1/n\), and isolation has probability \(1-o(1)\) because \(k=o(n)\) and the cross-set probabilities are \(n^{-5}\).
Simultaneous conjugation to diagonalize the first physical matrix transports both kernels unitarily and leaves exactly \(d-1\) nonzero off-diagonal prescriptions, since \(\sin\theta_j\ne0\) for \(j>1\).
The required diagonal signs have probability bounded away from zero, including any deterministic zeros.

With \(r\) required edges the expected count is comparable to \(k^2 n^{-r}\).
For \(r=2,3\) overlapping candidates are incompatible, and the disjoint intersection sum is \(O((k^2 n^{-r})^2)\).
The resulting lower bounds of orders \(1/\log n\) and \(1/(n\log n)\) both have divergent sums on either parity, giving infinitely many failures for independent sizes.
For \(r=1\) an entry change affects at most two isolated pairs in either configuration.
With the past fixed, independence allows comparison to the same future with that entry absent, so the conditional variance for a strict upper is bounded by four times its presence probability.
Including diagonal exposures gives budget \(O(k)\).
Taking the exponential parameter to be a sufficiently small constant times \(k/n\) gives absence probability at most \(\exp(-c k^3/n^2)\).
This controls all couplings and dominates every polynomial support bound for the exceptional contribution to root moments.

All strict upper laws are centered with second moment \(1/n\), and only \(o(n^2)\) positions can contribute to the Lindeberg tail eventually at a fixed threshold.
Only the conjugated pair construction needs nonzero bounded normalized diagonals on \(o(n)\) sites.
Independent centered smoothing and variance rescaling preserve the relevant bounds, including (1) for originally zero diagonals.
Finite support and compact noise allow a single positive deterministic scale at each size for both root bounds at any prescribed \(b_n\).
Invertibility at zero makes the two polynomial null sets negligible under the joint density.

### Source scope

The cited project arguments supply the required interfaces.
The bounded determinant product is covered by the [finite-tracial multiplicativity input](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The row argument uses the ordinary independent-block inequality identified in [F0186 v4](../../claims/Yin_C_F0186_v4.md#source-scope).
The [two-incidence moment estimate](../../claims/Yin_C_F0385_v16.md#moments) includes its own argument and attribution.
No unresolved source use was found in the new reasoning.
This inspection relies on the recorded source checks and does not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_F0484_v1.md#statement) | Both evaluations, both diagonal bounds, modes, parities, density and failure quantifiers. |
| [Finding](#finding) | [Moment-free tests](../../claims/Yin_C_F0484_v1.md#diagonals) | Both directions of (3), offset and regimes including (4). |
| [Finding](#finding) | [Stacked equations](../../claims/Yin_C_F0484_v1.md#proof) | Determinants, inverses, witness and site estimates. |
| [Finding](#finding) | [Negative tails](../../claims/Yin_C_F0484_v1.md#loss) | Weak laws, failure events, clipping and concentration. |
| [Finding](#finding) | [Positive tails](../../claims/Yin_C_F0484_v1.md#positive) | Top sums, recovery, diagonal excess, moment transfer and upper limits. |
| [Finding](#finding) | [Failures](../../claims/Yin_C_F0484_v1.md#pairs) | Tree and pair constructions, occurrence laws, model checks and smoothing. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, units, (L-off) and (D-trunc). |
| [Finding](#finding) | [Pencil scope](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Normalization and convergence modes for this affine family. |
| [Finding](#finding) | [Scalar scope](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | The fixed scalar polynomial at zero. |
| [Finding](#finding) | [Proposal](../../ledger/Yin_L_F0080_v12.md#stopped) | Provenance of the examples and stopped-path method only, checked after initial findings. |
| [Finding](#finding) | [Schur formula](../../claims/Yin_C_F0394_v1.md#proof) | Identity pivot and unnormalized channel trace. |
| [Finding](#finding) | [Left inverses](../../claims/Yin_C_F0483_v1.md#statement) | Rows one, two, four and six with the actual exceptional-site count bounded by the diagonal test. |
| [Finding](#finding) | [Conditional paths](../../claims/Yin_C_F0483_v1.md#proof) | Independence, orthogonality, exceptional labels and Hilbert–Schmidt bounds. |
| [Finding](#finding) | [Color choices](../../claims/Yin_C_F0483_v1.md#choices) | First, second and fourth failure estimates. |
| [Finding](#finding) | [First returns](../../claims/Yin_C_F0483_v1.md#cycle) | Truncation and cycle estimate used for two colors. |
| [Finding](#finding) | [Two colors](../../claims/Yin_C_F0483_v1.md#two) | Bounded expected exceptional count and tightness on success. |
| [Finding](#finding) | [Weak laws](../../claims/Yin_C_F0397_v1.md#weak) | Gram spectra under the two array tests. |
| [Finding](#finding) | [Row concentration](../../claims/Yin_C_F0186_v4.md#row-concentration) | Independent blocks and varying clipping heights. |
| [Finding](#finding) | [Top sums](../../claims/Yin_C_F0186_v37.md#argument) | Rectangular product and sum inequalities. |
| [Finding](#finding) | [Power tails](../../claims/Yin_C_F0393_v1.md#paths) | Half power for individual zero-diagonal colors. |
| [Finding](#finding) | [Root moments](../../claims/Yin_C_F0385_v19.md#modes) | Probability to every finite positive absolute mean under (2). |
| [Finding](#finding) | [Array moment bound](../../claims/Yin_C_F0385_v16.md#array) | Total normalized second moments for the pencil and scalar word chain. |
| [Finding](#finding) | [Tree witness](../../claims/Yin_C_F0464_v1.md#statement) | Joint one-color obstruction, zero diagonals and density alternative. |
| [Finding](#finding) | [Component counts](../../claims/Yin_C_F0464_v1.md#count) | Conditional variance comparison, exponential bound and exceptional event. |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_F0464_v1.md#smoothing) | Centered density, variance rescaling, deterministic noise scale and moment bounds. |
