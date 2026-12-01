---
author: Yin
---

# Independent review of the sub-fourth-moment alternating determinant

<a id="subfourth-alternating"></a>
## Finding on the original-law logarithm

Review performed on 2026-12-01T19:33 UTC for Yin.
The reviewer worked outside development of this version and has independently inspected its fourth-moment alternating predecessor and the necessary fixed physical and norm comparisons.
The review of v6 used its fixed argument and necessary fixed dependencies, with no working draft, development correspondence or prior finding on this revision.
The complete statement holds for fixed real rank-three axial coefficients and arbitrary fixed alternating drift, with a common finite upper moment \(s>4-1/48\) and only the stated second diagonal moments.
At zero the ordinary logarithm with physical normalization \(1/(3N)\) converges to the stated finite free logarithm in even marginal probability and almost surely along the dyadics under every coupling.
Odd dimensions have determinant zero and the all-size almost-sure limsup equals the finite free value.

### Local estimates and large weights

The strictly positive imaginary part and isolation of the whitened physical root are verified in the fixed v5 calculation.
The actual sub-fourth local theorem permits all original off-diagonal weights without censoring; its independent conditional base and sparse-site restoration use the strict imaginary resolvent margin on the sampled corner.
The continuously varying native prefix drift differs by \(o(1)\), which enters the base's inverse Schur residual directly, preserving the fixed-height initialization, annulus and positive margin at all its grid heights.
The restored-weight corner inverse is bounded by the same margin regardless of the weights.
Native normalization and the factor-two reserve allow the event of any offending original diagonal in the full array to be paid once, with \(o(1)\) marginal probability and a finite dyadic sum.
Arbitrary polynomial local costs before that restoration admit the required prefix union.

For \(\gamma_0=(4-s)/2<\gamma<1/96\), the mean number of marked edges is \(O(N^{\gamma_0}\log^{3s}N)\).
The independent flag tails give \(O(N^\gamma)\) touched sites and a bounded maximum incident count for every specified polynomial confidence.
The full-array probability of an entry exceeding the raw cap \(N^{1/2+1/128}\) is \(O(N^{\gamma_0-s/128})\), with strictly negative exponent.
The marked alternating operator has both of its physical supports in the touched set and norm \(O(N^{1/128})\) by block row and column sums.
The actual low-vector site mass therefore gives an applied tail bound \(O(N^{1/128+(\gamma-31/32)/2})=o(1)\), simultaneously even on low vectors determined by those same entries.

### Transversality after a fixed cutoff

Take the fixed cutoff \(R\) after fixing the uniform free stacked gap for the whitened covariance and drift.
The finitely many fixed-core standard deviations converge to one, so bounded free semicircular operators preserve that gap with a fixed slack for sufficiently large \(R\).
The independent zero-diagonal centered cores then satisfy Anderson's spectral-inclusion hypotheses after division by their positive standard deviations.
The variational Efron–Stein estimates and finite channel net give \(O_R(1/M)\) failure for the gap and norms at each prefix.
The uncentered marked tail's mean correction has norm \(O(\sqrt N T^{1-s})=o(1)\), and the actual diagonal is uniformly small on the common cutoff event.

For the centered middle matrix \(H\), convexity of \(A\mapsto\operatorname{Tr}|A|^{2\ell}\) and conditional Jensen compare its trace moment to that of \(H-H'\) for an independent copy \(H'\).
The latter has independent symmetric entries above the zero diagonal, even for an asymmetric original law.
After dividing by \(\sqrt{2v_R}\) its independent entry variances are at most \(1/N\) and its entries have bounds \(u_R=O_R(\log^{-3}N)\).
For \(v_R=0\) the middle vanishes.
In the other case one can choose this bound with \(Nu_R^2\ge1\).
For fixed \(R\), \(\ell=\lceil\log^2(N+3)\rceil\) gives \(u_R\sqrt\ell\to0\).
The even-walk shape comparison dominates the normalized moment by \(u_R^{2\ell}\mathbb E\|G_{\lceil u_R^{-2}\rceil+\ell}\|^{2\ell}\) for unnormalized GOE, whose \(2\ell\)-th root is at most \(2+o_R(1)\) after the \(u_R\) factor.
The factor \(N\) when Markov is applied to an unnormalized trace is absorbed by \(((2+o_R(1))/3)^{2\ell}\).
Thus the full middle norm is at most \(3\sqrt{2v_R}\) with arbitrary polynomial confidence, simultaneously for principal restrictions.
The applied marked estimate, this arbitrarily small fixed middle bound, the mean and the diagonal give a sufficiently small fixed-core residual for every unit true low vector.
The bounded fixed-core norm and uniform pure-channel gap now exclude every pure axial direction by a fixed distance.

### Cross blocks, terminal products and probability

For a balanced split, a positive-probability bounded box of original edge coordinates has axial norm bounded below.
Independent edges and the union over splits give squared Hilbert–Schmidt norm \(\ge cM\) on the uncentered unmarked block, whose operator norm is bounded by the preceding core, middle and mean estimates.
It has \(cM\) singular values bounded below by \(c\); a perturbation supported on \(O(N^\gamma)\) sites costs only \(O(N^\gamma)\) in this count.
Transferring the true commutator to its inverse costs at most the square of the true \(O(N^{1/128})\) norm.
The odd pseudoinverse needs only the bounded-rank kernel adjustment, and deletion of \(O(\sqrt M)\) sites leaves a macroscopic singular count at scale \(cN^{-2/128}\).
This still contradicts both the rank-54 approximation with error \(O(M^{-3/2})\) in the cubic argument and the \(O(M^{-1})\) upper bound in the quadratic argument.
Consequently their original distinct-site coefficient thresholds, the lift to the \(g\) raw colors and the two-copy interval probabilities are retained.

In the initial gap reconstruction the determinant comparison uses a top inverse only once and a projected volume \(N^{-Ch}\).
Upper border norms now cost at most \(N^{C'h}\), and \(t_r(1+t_{r+1}^{-1})\le N^{-Ah}(1+CN^{1/128})\).
Increasing the fixed gap exponent leaves the same negligible relative restoration, including the actual odd prefix when a two-channel minor is used.
The fixed upper norm from v5 was also used for variation of a clipped logarithm; the polynomial upper bound now costs \(O_d(k\log N/N)\) at the padded-prefix rank comparison.
The retained low count still removes a further \(O(d)\) at clip \(d\), followed by \(d\downarrow0\).
The full product loss is \(O(h^3\log N+k\log N)=o(N)\).
The extra probabilities \(O_R(k/n)\), \(O(hn^{-1/8})\), \(kn^{-1/4+o(1)}\), and \(O(N^{\gamma_0-s/128})\), the smaller polynomial events and the common diagonal exception all tend to zero and have finite dyadic sum.
Fresh observations use their original conditional law before charging any future guard.
The pathwise positive-log input supplies the unrestricted upper limsup even at exceptional sizes; the dyadic lower bound supplies equality.
The fixed congruence gives the same free logarithm as in v5.
The result gives neither an individual least-value floor nor almost-sure ordinary convergence along every even size for arbitrary couplings.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Sub-fourth alternating determinant](#subfourth-alternating) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Exact v6 theorem](../../claims/Yin_C_F0376_v6.md#statement) | Moment, coefficient, drift, parity, normalization and cross-size limits. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Whole proof](../../claims/Yin_C_F0376_v6.md#argument) | Genuine local law, moving prefixes, shared original diagonal event and ordinary product. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Large entries](../../claims/Yin_C_F0376_v6.md#tail-space) | Incidence probabilities, true polynomial norm and action on the actual low subspaces. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Fixed and middle parts](../../claims/Yin_C_F0376_v6.md#core-gap) | Free gap perturbation, Jensen symmetrization, GOE comparison and transverse vectors. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Macroscopic cross blocks](../../claims/Yin_C_F0376_v6.md#cross) | Unmarked mass, rank loss, inverse normalization and both coefficient contradictions. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Terminal comparison](../../claims/Yin_C_F0376_v6.md#return) | Gap perturbation, all three remainders, conditional costs and fixed clipping. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Sub-fourth physical inputs](../../claims/Yin_C_F0374_v3.md#statement) | Genuine upper entries and censored diagonal, physical block counts and the positive root. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Flagged-site restoration](../../claims/Yin_C_F0374_v3.md#restore) | Strict imaginary margin controlling unbounded weight restorations. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Overlapping original colors](../../claims/Yin_C_F0376_v5.md#statement) | Free formula, congruence, original raw sample and allowed deterministic drift. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Original multilinear coefficients](../../claims/Yin_C_F0376_v5.md#mixing) | Same-site axial dependence, predictable projected areas and independent raw matching. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Even GOE comparison](../../claims/Yin_C_F0373_v5.md#core-norm) | Normalized even trace, closed-walk shape counts, GOE dimension and tail. |
| [Sub-fourth alternating determinant](#subfourth-alternating) | [Physical endpoint comparisons](../../claims/Yin_C_F0376_v2.md#cubic) | Inverse commutator, cubic and quadratic recovery at the polynomial true norm. |
