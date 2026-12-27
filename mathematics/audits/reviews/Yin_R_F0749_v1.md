---
author: Yin
---

# Both ordered terminal signs and failure of a uniform column bound

## Finding

On 2026-12-27T12:10 UTC an isolated agent independent of proof development reviewed the complete candidate [Yin_C_F0745_v1](../../claims/Yin_C_F0745_v1.md#decision-both-profiles-candidate) of 2026-12-27T12:06 for Yin.
The reviewer received the fixed candidate, its indicated mathematical inputs and the review instructions, with no development discussion, author defense or prior review conclusions.
I checked the statement, proof and example, taking the cited earlier results at the interfaces below.
I found **both (8) and the stated obstruction valid**, with no outstanding gap at that scope.

The probability assertion concerns one prescribed regular level on the conditional subsequences.
For each fixed missed fraction the observation must be sufficiently full, and the second test has no prediction space.
The exceptional sites may depend on the solution.
For each such test one can take the union of the exceptions for its finite list of coordinates.
This supplies no common omission for all solutions and no spectral conclusion for Axis B.

### Changes of scale and recovery of the signs

For an earlier map \(M\) and a later map \(M'\), rebasing at a common regular site \(t_*\) preserves a lower moment bound by a bounded triangular change with bounded inverse.
On deleting the later irregular sites the earlier variation vectors \(w_i=\alpha_i M(t_i-t_*)\) still satisfy \(\sum w_iw_i^{\mathsf T}\succeq c_1 n I\), since the individual outer products are bounded.
On the remaining sites \(\|M'M^{-1}w_i\|\le 2\).
Summing squares bounds \(\|M'M^{-1}\|_{\mathrm{HS}}^2\) by \(4/c_1\).
In particular the original center stays within bounded transformed distance of the later center, even if it is outside the later regular set.
This proves precisely the direction of comparison needed to express earlier markers in later ones.
For \(r=0\) the variation comparison is empty.

Among a fixed positive fraction of bad cuts one could choose \(r+2\) separated cuts with positive boundary gaps.
On each gap the weights \(\alpha_i\) for \(M_1\) are bounded below on a positive fraction of all sites by the choice of its irregular allowance.
Differences of consecutive gap values of the unweighted combination of steps recover twice each coefficient.
Thus their least singular value is at least a constant times \(\sqrt n\), incompatible with all \(r+2\) columns having sufficiently small distance to an \((r+1)\)-dimensional space.
The mask moment then gives (9), and deleting a short interval costs at most a constant times its length in the Gram matrix.
The two signs must each occur on a positive fraction of the remaining rows, by testing the sum and difference of the first and last columns.

In (10) the two copies of \(R\) cancel through \(F_{uv}\), leaving the ordinary noise \(N(\tau_h)\).
Expanding it and using the half-sum of the normalized terminal noises bounds the difference by \(C\|\tau_h\|\) times the seminorm on the whole same-color span.
This is uniform even at \(b_j=0\).
Thus the averaged marked terms and the two unmarked coefficients are separated by (9) with an error tending to zero on the unit seminorm sphere.
The trace-one tests include each diagonal block and recover off-diagonal blocks by subtraction.
The last two systems see their own signed coordinates directly.
Uniform upper bounds on these tested components turn a lower mean square into a fixed positive count of rows.
The small difference in (10) is used only for this estimate.

### Enlarged equations and interpolation

At \(M_2\) every additional ordinary equation has bounded coefficients on the same inputs by the marker comparison, including the terms in (3) before passage to limits.
Let \(\pi\) retain the original outputs at \(M_2\) and \(\mathcal G_i\) be the full limiting covariance range.
Failure of the margin would imply
\[
 \int\dim\pi\mathcal G_i
 \le \int\dim\mathcal G_i
 \le \int\dim E_i-\mu(I)
 \le \int\dim E_i^0 .
\]
The projected ranges retain the noise images and the drift on \(E_i^0\).
The pure first component argument in the source proof therefore eliminates \(P_i\), and the last two substitutions give the reverse pointwise bound \(\dim\pi\mathcal G_i\ge\dim E_i^0\).
All dimensions in the display agree after integration and the extra input projects onto its scalar at almost every source.
The remaining source proof uses the incoming noise images, the separated signs on the regular observations and the full mask moment on the retained observations, including irregular ones.
It kills the ordinary part of every source input, independently of \(\pi u_i\).
Thus \(E_i^0=0\) there, and equality forces even the full range to vanish there, contradicting the full unit column.
This covers \(\pi u_i=0\).

One side of the column interval contains at least half the signal count.
The intervening groups on that side retain positive observed regular mass by choosing the \(M_2\) allowance and then the observation loss small enough.
The separated gap can then be subdivided after fixing the \(M_2\) moment bound.
The source count and rank margin precede the choice of fresh column fraction and translation costs.
The full normalized directions use a common finite-dimensional parameter, so the profile net and old projection estimates still apply.
The tested components bound the cost of scalar correction even when the remaining components are large.
The interpolation uses the original linear maps and one common lift, so the extra outputs add no free parameter per source.
The finite choices of intervals and colors allow the remaining loss to fit inside \(\delta n\).

Expanding the selector in positive ordinary words gives a prefix for the unmarked tests.
Two markers cancel their orientation signs, as do a marker and a phase difference.
With one marker left, a positive ordinary suffix gives the third list and a terminal marker uses the independent blocks from (3).
These operations retain the ordered terminal noise and allow the specified auxiliary contractions in (6)–(7).
Beginning with the repeated-color observation costs at most a further \(\sqrt n\) in passing to the observation norm, absorbed by the exponential.
The physical row can change while the second test keeps the original center.

### Physical example

The unipotent denominator block is invertible, and the fourth semicircular input has no atom at zero.
Its finite skew-symmetric realization is singular at odd orders.
The deterministic shifts tend uniformly to zero and the bounded rescaled upper entries satisfy the required truncation conditions.
Only the factor \(W_1-z\) depends nontrivially on the spectral parameter.
Triangularity restricts the calculation to the middle, where \(-z F N_1\) selects \(a\) and the row factor \(-z\) cancels \(F_{aa}\).

The \(b\)-entries have sum \(1/2\) and difference \(1/(2b_2)\).
The \(d\)-entries have sum zero and difference \(1/\tau\).
The negative reference sign reverses the minus sign of the edge from \(c_-\) to \(a\) after transposition, and the marker restores the opposite signs.
This gives \((1,0)\) and \((1,1)\) in (11).
A surviving path to \(c_\pm\) has equal coefficients on the two orientations, so its remaining noise gives only \(O(|b_2|/\tau)\).
A marker before the selector cannot return to \(a\), and a marker with a positive suffix ends at \(d_\pm\) or vanishes.
The only nonzero phase difference ends at \(b_\pm\) or \(d_\pm\), which have no outgoing noise.
Thus the large input entries introduce no additional large tested profile.

For \(l/n\to1/2\) the average squared energy is bounded by a constant times
\[
 \frac{|l-\lfloor n/2\rfloor|+1}{n}
 +\left(\frac{n e^{-n^2}}{\tau}\right)^2
 +\left(\frac{|b_2|}{\tau}\right)^2 ,
\]
which tends to zero while (11) keeps the stack away from zero.
Deleting \(o(n)\) sites still leaves such a sequence.
I also checked compatibility with the minimizing normalization at fixed \(0<\epsilon<1/10\).
In each half there must be a site with \(|M(t_i-c_0)|\le 1/2\), since otherwise that half alone contributes at least \(1/10-o(1)\) to the variation moment.
Their separation and the moment identity give \(|M|\tau\le 1\) and \(|M|(\tau+n e^{-n^2})\ge\sqrt\epsilon\).
Thus \(t_n\) is regular, the marked coordinate changes by the bounded factor \(M^{-1}/\tau\), and its product with the new \(\beta_i\) is \(\alpha_i v_i\).
This preserves the loss of energy.
This failure concerns the incoming column map alone.
The example imposes no prescribed-force solution and leaves estimates using the drift open.

The local computations and the specified earlier arguments supply the mathematical inputs used here.
I identified no additional substantive external assertion requiring a source check in this candidate.
This review does not independently reprove the earlier probabilistic theorems or assess Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0745_v1.md#statement) | Fixed center, list closure, both signs and the exterior obstruction. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_F0745_v1.md#all-signs) | Quantifiers, probabilities, translations and exceptions in (8). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0745_v1.md#argument) | Full proof from scale comparison through conversion to (7). |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0745_v1.md#bad-profile) | Physical flag, both terminal pairs and vanishing normalized energy. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational evaluations as the setting only. |
| [Finding](#finding) | [Ordered equations](../../claims/Yin_C_F0744_v1.md#statement) | Conditional model, masks, observations and simultaneous scope. |
| [Finding](#finding) | [Three lists](../../claims/Yin_C_F0744_v1.md#lists) | Finite quotient coordinates, signs and exact trace-one equations. |
| [Finding](#finding) | [Selector](../../claims/Yin_C_F0694_v1.md#selectors) | Positive bounded idempotent on the two orientations. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0723_v1.md#normalization) | Moment, irregular fraction and vanishing directions. |
| [Finding](#finding) | [Cut](../../claims/Yin_C_F0744_v1.md#rectangle) | Step separation, fixed-dimensional profile net and matrix transfer. |
| [Finding](#finding) | [Source proof](../../claims/Yin_C_F0744_v1.md#rank) | Projected plane comparison and source vanishing. |
| [Finding](#finding) | [First transfer](../../claims/Yin_C_F0744_v1.md#first) | Fresh lists, interpolation and the repeated prefix. |
| [Finding](#finding) | [Repeated color](../../claims/Yin_C_F0726_v1.md#most) | Phase switching, old parameters and missed fractions. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0726_v1.md#statement) | Fixed affine convention and silent factors only. |
| [Finding](#finding) | [Doubled coefficients](../../claims/Yin_C_F0722_v1.md#coefficients) | Sign, transpose and orientation conventions only. |
