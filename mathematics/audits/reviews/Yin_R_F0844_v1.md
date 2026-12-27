---
author: Yin
---

# Independent review of the pole argument for signed sums of squares

## Finding

At 2026-12-27T22:45 UTC an isolated Codex reviewer for Yin checked the full statement and proof of [the candidate dated 2026-12-27T22:41](../../claims/Yin_C_F0840_v1.md#decision-positive-pole-candidate).
The reviewer took no part in proof development and received the fixed candidate, its specified inputs and the review scope without development discussion or prior findings.

**Verdict.** The proof establishes the per-letter converse, the finite-profile implications (3) and (4) with their respective hypotheses, and the stated matrix neighborhood and modes of convergence.
I found no gap requiring repair.
The matrix order is fixed in the random matrix limit.
The radius in (2) is independent of that order.
This finding addresses the stated classes on Axis A.1 and leaves the general classification open.

### Reduction and formal series

For any mixed subset, the first discarded group it meets in a successful elimination sequence supplies a largest coefficient of the chosen orientation.
The opposite list can only shrink, so the subset inherits the same weak or strict bound.
Conversely one may apply the subset condition at every stage.
Both examples satisfy the strict bound by keeping the original orientation.

In either contradiction the fixed-order errors are \(o(\delta)\) with \(0<\delta\le g\).
The limiting loss ratios sum to one and their \(\beta\)-weighted sum is zero, excluding support of only one sign.
A missing edge weight has mean \(m_j\) under independent uniform vertex labels, even when labels can coincide.
All other weights are at most one, so deleting losses outside \(I\) costs \(o(\delta)\) for each fixed order.
The original \(\delta\) remains the denominator throughout.

For the two-step loops the paired path between opposite sides vanishes by parity.
Starting internally at \(j\), the first return pair contributes \(\beta_j S_jG\) before the remaining internal path, since the base series is \(zG\) and the outgoing base step carries \(\beta_j/z\).
This gives the diagonal geometric series and (5).
For full tables the solution is constant across sites and its formal inverse is (6).
As \(1/z(t)=t+O(t^2)\), each coefficient after composition and division by \(t\) uses only finitely many original coefficients.
Replacing \(J h_{\rm old}\) by \(\mathbf1\) thus costs \(o(\delta)\) coefficientwise in sup norm.
It cancels the full colors, and for each retained positive color it changes the inner denominator to \((1-\beta_jt)(1+p_j D_jh_{\rm old})\) to this accuracy.
The negative terms retain their original table action.
The table norms are at most one and every denominator in (7) has constant term one.
The nonconstant dependence of the right side of (7) on \(h\) starts at positive order, so induction transfers these errors to the unique formal solution.
This reasoning never requires analytic inversion through an intervening pole of (6).

### Uniform continuation and the two limits

On every \([0,T]\) with \(0<T<t_*\), the lower bound for \(c_t\) is positive and \(M_t\) is bounded.
The derivative estimates in logarithmic coordinates leave a contraction margin at least \(\inf_{[0,T]} c_t/M_t\).
At a real center the complex sup operator norm of the real derivative is the same maximum absolute row sum.
The bounds (8), the table norms and the finite number of pointwise operations then give common complex balls with separated denominators and uniformly bounded second derivatives.
Shrinking these balls preserves a strict contraction, and shrinking the parameter disk keeps the image inside the ball.
The holomorphic fixed points agree on overlaps by real uniqueness.
At zero they recover the formal solution.

Symmetry transfers \(S_j\) across the bilinear average in (10), giving \(S_jh=H-u_j\) there even for complex \(h\).
The bound \(E|D_jh|\le m_j\|h\|_\infty\) controls the positive terms and the replacement of \(S_lh\) by \(H\) in the negative terms.
After factoring \(H-1\), the remaining factor is at least \(c_t\) on the real interval and uniformly separated from zero on smaller common disks.
Thus \((H-1)/\delta\) is locally uniformly bounded even for vanishing losses.
Every subsequential holomorphic limit is zero by its Taylor series at zero and connectedness.
This proves \(H=1+o(\delta)\) at each fixed \(t<t_*\).

The combined positive term is \(p(1+pH)E[u_j/(1+pu_j)]\).
Monotonicity and \(u_j\ge d_j/M_t\) bound the integrand below by \(d_j/(M_t+p)\).
Even with ties \(M_t=O(1+p)\).
For (3) the selected \(m_j\) stays bounded below, so nonnegativity in (10) gives a contradiction as \(t\) approaches the pole after taking the size limit.
This also covers equality in (1).
For (4) strictness gives a uniform bound for \(\|h\|_\infty\) on the real interval up to the pole.
Replacing each negative term by its value at \(H\) costs at most \(b_l t_* m_l/\inf_{0\le t<t_*}c_t\).
Consequently the positive sum divided by \(\delta\) has bounded upper limit uniformly in the choice of fixed \(t\).
Dividing (11) by \(\delta\) gives a lower bound whose size limit diverges as \(t\uparrow t_*\), since \(m_j/\delta\) has positive limit.
No uniform convergence of the normalized errors at the pole is needed.

### Matrix and array transfer

In a product of \(k\) coefficients the operator norm change is at most \(k(1+\max_j|\beta_j|)^{k-1}\epsilon\) for \(\epsilon\le1\).
The normalized channel trace preserves this bound.
Each paired tree changes by at most its number of edges times \(\delta\) between the two profiles, including zero change for the empty word.
Summation for \(k\le K\) gives (12) without a channel dimension factor.
Taking \(\epsilon<\min_j|\beta_j|\) and \(C_K\epsilon<c/2\) suffices.

The [diagonal comparison](../../claims/Yin_C_F0397_v2.md#weak) uses off-diagonal second moments and (D-trunc) before imposing (L-off).
The [band estimate](../../claims/Yin_C_F0537_v1.md#tails) and [square compression](../../claims/Yin_C_F0537_v1.md#squares) apply after compression to a unit channel vector detecting \(B_{jj}\).
The positive expected spectral fraction loses only a fixed factor from channel normalization, so compactness of the target rules out every persistent fixed band.
The common small cutoff and centering preserve the mean weak limit by rank and normalized Hilbert–Schmidt comparison.
This part of the matrix truncation proof uses no coefficient inequality.

For any fixed word length \(h\), a repeated colored edge of multiplicity \(r\) costs at most \((2\eta_n)^{r-2}/n\).
Connectivity leaves only twice-traversed trees with opposite orientations, regardless of pseudovariances.
Dropping label distinctness costs \(O(1/n)\) for each such tree.
Higher even moments of the truncated mean probabilities are bounded, giving the needed uniform integrability.
For \(i\ne l\), the loss \(1-S_j(i,l)\) dominates \(n\) times the discarded second moment in matrix units.
The ordered off-diagonal average in (L-off) is therefore at most \(n m_j/(n-1)\) eventually for each fixed threshold.

The selfadjoint weak law gives sufficiency under every coupling, and the affine change is reversible on the spectral measures.
Bounded tests pass convergence in probability to the means.
The centered kernel is bounded and continuous into \(L^q\) on each bounded disk for \(1\le q<\infty\), so its norm errors converge in every positive finite moment as well.
The ordinary potential theorem applies with the additional raw diagonal bound and the compact free target.
Even without that bound, the distributional Laplacian and bounded smooth measure tests transfer local \(L^1\) convergence in probability to vague convergence of the means, hence weak convergence since the limit has mass one.

**Source scope.** I checked the fixed project inputs below at their stated uses, including the [polynomial weak comparison](../../claims/Yin_C_F0397_v1.md#weak) and the [disk kernel estimate](../../claims/Yin_C_F0393_v1.md#kernel).
The walk count extends to every fixed length by the multiplicity estimate above.
I found no outstanding source identification issue in these uses.
This review makes no separate assessment of the broader results in the cited materials or of priority.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0840_v1.md#statement) | Both subset tests, examples, scalar and affine outputs, uniform matrix radius, diagonal assumptions and all stated modes. |
| [Finding](#finding) | [Uniform moments](../../claims/Yin_C_F0840_v1.md#uniform) | Finite symmetric profiles, qualitative implication (3) and strict finite-order estimate (4). |
| [Finding](#finding) | [Formal equations](../../claims/Yin_C_F0840_v1.md#formal) | Equations (5)–(7), limiting ratios, deletion and coefficientwise error transfer. |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_F0840_v1.md#extension) | Positive solution, uniform holomorphic neighborhoods, (8)–(10) and normalized convergence. |
| [Finding](#finding) | [Pole](../../claims/Yin_C_F0840_v1.md#pole) | Estimate (11), equality case and strict case with arbitrarily small losses. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0840_v1.md#transfer) | Estimate (12), truncation, moment convergence, Lindeberg normalization and mode implications. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity for the specified polynomial classes only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, variances, (D-trunc), (L-off) and coupling conventions. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0537_v1.md#modes) | Affine transport, bounded tests and the Laplacian implication. |
| [Finding](#finding) | [Trees](../../claims/Yin_C_F0824_v1.md#argument) | Paired word weights, normalized trace and full semicircular moments. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_F0824_v1.md#paths) | First-pair decomposition for the two-step loops. |
| [Finding](#finding) | [Matrix truncation](../../claims/Yin_C_F0825_v1.md#argument) | Through the common cutoff, centering and preservation of mean weak convergence only. |
| [Finding](#finding) | [Walk bound](../../claims/Yin_C_F0837_v1.md#moments) | Edge multiplicity estimate, surviving trees and higher even moment control. |
| [Finding](#finding) | [Array limits](../../claims/Yin_C_F0477_v1.md#arrays) | Selfadjoint matrix polynomial spectral convergence under every coupling. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0510_v1.md#centering) | Centered disk norms under weak convergence and uniform bounds. |
| [Finding](#finding) | [Ordinary potentials](../../claims/Yin_C_F0393_v1.md#statement) | Ordinary disk norms and their moment convergence with bounded average raw diagonal second moments. |
