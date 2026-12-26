---
author: Yin
---

# Review of the Lindeberg converse for selfadjoint quadratics

## Finding

At 2026-12-26T02:42 an isolated Codex reviewer who took no part in developing the proof checked the whole statement and argument of [Yin_C_F0537_v1](../../claims/Yin_C_F0537_v1.md#statement) for Yin.
The reviewer received the fixed candidate, the task and model locators and the scope of the cited mathematical inputs before forming a judgment, without prior findings or discussion of the proof.
The proof establishes all the stated conclusions under (1), including the exact first degree of failure in two variables.
The review leaves necessity of the coefficient test and the wider task open.

### From entries to spectral mass

Deleting the diagonals requires only truncated negligibility.
For each fixed norm cutoff on the off-diagonal inputs, the expected fraction of discarded singular directions is bounded by the inverse square of that cutoff.
Taking the cutoff large before making the remaining diagonal norm small justifies the polynomial comparison for bounded continuous tests in mean.

In (3) the selected rows have independent band indicators within each row.
The total overshoot in forming the fixed number \(m\) of groups is at most \(m/(n\eta^2)\), so a fixed positive fraction of rows in expectation have at least \(m\) successes.
The subsequent upper cutoff on squared row norms uses their first moments only.
For the random compression the off-diagonal sum is bounded by the unrestricted sum before expectation, avoiding any conditional independence claim about the selected sites.
Distinct intermediate sites in a two-step path between different endpoints give zero cross expectation.
Thus \(\mathbb E D\ge 9L^4(\mathbb E|S|)^2/((R_1^2+1)n)\), which gives (4) by interlacing.

For \(\beta_j\ne0\), conditioning on that color gives a conditional expected count of at least \(d/4\) beyond the fixed gap from the target support, by compression of the other squares and the signed variational bound.
Averaging and applying (4) gives positive lower mean mass there.
This excludes every fixed band.
The \(1/R^2\) probability bound beyond the band then permits a common decreasing cutoff for the finitely many square terms.
The deleted count gives the rank estimate and the squared removed means are bounded by the deletion probabilities divided by \(n\).
These changes preserve the weak limit even before controlling the deleted variance.

### Second moments and the coefficient test

The free centered words of lengths one and two have identity Gram matrix, with reversal in the adjoint.
In (5) opposite orders of two distinct colors give \(|b_{jk}|^2\overline{v_jv_k}\) per ordered pair.
Equal orders require at most two site labels and contribute \(O(1/n)\), even for maximal pseudovariances.
For a square term the two returns with different edges sum after normalization to \(2\overline{v_j^2}+O(1/n)\), while the four traversals of a single edge cost at most \(4\eta_n^2\).
Subtracting \(D_j\) leaves one copy of \(\overline{v_j^2}\) up to vanishing error.
The deterministic mean contributes the squared deficit, and singleton colors and triangles contribute zero.
An untruncated color occurs at most twice in any term.

Bounded second moments give convergence of first moments, while lower semicontinuity gives the upper bound on the averaged \(F\).
The coefficient of \(d_j^2\) in \(F\) is \(-2\beta_j^2\), so independent Bernoulli rounding gives exactly (6).
Since the same \(\lambda\) works for every subset, the averaged linear term is \(\lambda\sum_j\beta_j\overline{d_j}\), which tends to zero by the first moment.
This forces equality of limiting second moments and vanishing average \(v_j(1-v_j)\) for every square term.
Symmetry of \(t\) then forces each limiting average variance to be zero or one.
At a limiting loss set the first moment cancels its total \(\beta\), so even one lost square would make \(F\) strictly positive.
The loss includes the full discarded second moment, proving (2) for these colors.

### Linear and mixed terms

The expected normalized traces of \(Z^2\) and its bounded truncation have the same limit, giving (7) uniformly in \(Q\).
Conditioning gives (8) with \(c_*=a_j^2/2\) when the linear coefficient is nonzero.
Otherwise the difference of the two nested conditional expectations is an orthogonal projection, and \(Q\) passes through both expectations because it depends only on \(X\).
The surviving \(B\) has bounded expected square in operator order.
Indeed the two distinct-edge contributions to \((\mathbb E Y^4)_{ii}\) are bounded by \(v_{ki}^2\) and \(\sum_l\mathbb E|Y_{il}|^2 v_{kl}\), each at most one, and surviving walks have matching endpoints.
This fourth moment is used only when \(\beta_k\ne0\).

For the \(YXQ\) square the deficit is bounded using \(XQX\preceq X^2\) and \(\operatorname{tr}_n(I-D_k)\to0\).
Each normalized cross trace before its coefficient is bounded after conditional expectation by \(\|X\|_{\rm HS}^2/n^2\), since the diagonal of \(X\) vanishes and \(|\mathbb E Y_{il}^2|\le1/n\).
This gives \(c_*=|b_{jk}|^2/2\) even for a purely imaginary coefficient.
For the spectral projection in (8), \(\operatorname{tr}_n Q\le L^{-2}\operatorname{tr}_n QX^2\) permits absorption at fixed large \(L\).
The resulting vanishing tail excludes fixed bands by (4) and bounds the entry variance above \(2L\) by the stated row estimate, exhausting (2).

### Modes, sharpness and sources

The normalized tail in (2) equals \((n-1)/n\) times (L-off).
The cited selfadjoint comparison applies to the active tuple in every coupling.
Almost-sure convergence in one coupling already gives convergence of bounded test means.
The same implications hold on deterministic subsequences, since omitted sizes can be filled with independent symmetric signs scaled by \(n^{-1/2}\) and zero diagonals for sufficiency.
An invertible complex affine output map transports weak convergence in both directions and transforms ordinary potentials by a change of variable and an additive constant.

The distributional Laplacian recovers the measure from either potential, and boundedness of the resulting smooth test integrals permits passage to their means.
The target has mass one, so vague convergence suffices.
The centered kernel is bounded and continuous into every finite disk \(L^q\), giving all positive moments of the norm errors by bounded convergence.
Adding back \(\int\log^+|y|\,d\mu_n(y)\) gives precisely the scalar condition in each mode, including powers below one by subadditivity.
The cited ordinary potential theorem applies with the additional raw diagonal bound and the compact free target.

For opposite signs in two variables, the sum of the diagonal squares dominates the square of every subset sum.
For a common sign take \(\lambda=-\sum_j\beta_j\).
The cubic has second moment \(19/32\), changing to one or zero upon suppressing one of its two letters, and both tail limits are positive even with zero diagonals.
This proves the degree comparison.
The fixed project inputs below supply the required statements with matching hypotheses.
I found no missing source for the deductions in this proof and used the cited results at their indicated scopes without repeating their full proof chains or auditing external originals.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0537_v1.md#statement) | All hypotheses, subset test, equivalences, potential modes and degree comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0537_v1.md#argument) | Whole proof, including diagonal removal and the passage from band variance to spectral mass. |
| [Finding](#finding) | [Square terms](../../claims/Yin_C_F0537_v1.md#squares) | Signed compression, band exclusion, cutoff and centering. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_F0537_v1.md#moments) | Free and matrix second moments, rounding and exclusion of variance loss. |
| [Finding](#finding) | [Mixed terms](../../claims/Yin_C_F0537_v1.md#mixed) | Projection estimates, complex cross terms and recovery of entry tails. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0537_v1.md#modes) | Weak laws, couplings, subsequences, potentials and sharpness. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_F0012_v4.md#contract) | Scope of the intermediate result and distinction from task completion. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Polynomial-specific necessity for active colors. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, pseudovariances and both negligibility conditions. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_F0397_v2.md#weak) | Mean weak comparison before imposing Lindeberg. |
| [Finding](#finding) | [Selfadjoint comparison](../../claims/Yin_C_F0397_v1.md#weak) | Rank and norm perturbations and almost-sure sufficiency in arbitrary couplings. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Local norm continuity, boundedness and scalar correction. |
| [Finding](#finding) | [Ordinary potential theorem](../../claims/Yin_C_F0393_v1.md#statement) | Almost-sure and moment conclusions under bounded average raw diagonal second moments. |
| [Finding](#finding) | [Cubic theorem](../../claims/Yin_C_F0535_v1.md#statement) | Two failing tail conditions with weak and ordinary potential convergence. |
| [Finding](#finding) | [Cubic example](../../claims/Yin_C_F0535_v1.md#examples) | Activity of both letters and the zero-diagonal variant. |
