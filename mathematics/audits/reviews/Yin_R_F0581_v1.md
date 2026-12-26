---
author: Yin
---

# Independent review of the logarithmic envelope criteria

## Finding

At 2026-12-26T09:16 UTC an isolated Codex reviewer for Yin checked the full statement and argument of the [candidate dated 2026-12-26T09:13](../../claims/Yin_C_F0578_v1.md#decision-envelope-candidate).
The reviewer had no part in development and received the fixed candidate, its indicated inputs and the review instructions, without development discussion or prior review conclusions.

**Verdict.** The stated equivalences hold under (L-off) and (1), with the stated almost-sure weak premise where required.
There is a false additional assertion in the [last construction](../../claims/Yin_C_F0578_v1.md#mean).
The first diagonal variable at the center is symmetric and has undefined mean.
The claim that all entries there are centered must be withdrawn before accepting the argument without qualification.
The construction as given meets every hypothesis of the individual-test table.

### The exceptional diagonal and the mean measures

At each fixed large size, write \(X\) for the normalized first center in the countable mixture.
The assigned probabilities give
\[
   \mathbb E X^+=\mathbb E X^-=
       \sum_{j\ge1}2^{-j-2}T_j^{-p}e^{6T_j}=\infty .
\]
Indeed \(T_j\ge n+j\) and \(e^{6T}T^{-p}\ge e^{5T}\) for all large \(T\).
The logarithmic moment satisfies \(\mathbb E[(\log^+|X|)^p]=6^p\sum_{j\ge1}2^{-j-1}<\infty\).
The model requires centering of strict upper entries and allows this diagonal law.
To close the objection, identify the exceptional variable's undefined mean and limit the centering assertion in this construction to the other entries.
The centered radial examples in the first two bullets use finite diagonal laws at each size and are unaffected.

The distinction matters even for \(P=x_1x_2\) and \(f(z)=\operatorname{Im}z\).
Here \(F=0\) while the growth condition on \(\lvert f\rvert\) fails for every \(p\).
If all diagonals had finite absolute first moments, independence of the colors would give
\[
    \mathbb E\int |f|\,d\nu_n
       \le \mathbb E\|W_1\|\,\mathbb E\|W_2\|<\infty
\]
at each size by the finite sums of absolute entry values.
Conjugation invariance would then give zero signed means identically.
The table therefore cannot be transferred as stated to a model requiring centered diagonals.

For the actual law, only two sites contribute to (1), with bounded expected logarithmic cost.
Each internal strict upper entry has symmetric prescribed atoms of total second moment at most \(n^{-20}\) and sufficient unused mass to attain \(1/n\).
The exceptional pairs have density \(O(1/n)\), and the probability that any link to the complement is nonzero is \(O(n^{-5})\).
Thus (L-off) holds and the two sites eventually separate almost surely.
The disjoint matching events at a fixed size require at most nine labels, only one carrying the factor \(T_j^{-p}\).
The contribution to \(\mathbb E\int |f|\,d\nu_n\) is at least
\[
                \frac{c_n}{n}\sum_{j\ge1}2^{-9j}T_j^{-p}|f(w_j)|
                  \ge \frac{c_n}{n}\sum_{j\ge1}2^{21j}=\infty .
\]
The positive constant may depend on the size.
No cancellation of conjugate roots can change this absolute integral.

In the other direction the growth bound on \(\lvert f\rvert\) ensures integrability against the mean measures by the finite entry log moments at every sufficiently large size.
For the two products all used colors are visible, and the upper second moments control every fixed positive power of their positive logarithms.
Hence one may take expectations of the identity of the integrals of \(f\) and \(F\).
The probability condition supplies absolute mean convergence for \(F\) at \(r=1\).
For \(p<1\) and unbounded \(F\) within this growth bound, the prescribed growing block contributes a deterministic signed quantity of diverging modulus with probability tending to one.
The complementary Gaussian norm estimate integrates to uniformly bounded log moments.
Independence of that complement from the corrections bounds the expected absolute contribution on correction events by \(O(n^{-4}(1+(nL)^p))=o(1)\).
This excludes cancellation in the signed means even if the prescribed sign varies with \(n\).

### The integral and the common event

Monotonicity gives the two dyadic bounds for (2) on adjacent intervals and allows flat portions of the envelope.
The expected number of \(Y_i\) in \([2^j,2^{j+1})\) is at most \(Cn2^{-jp}\) eventually.
This yields the summable bound for any exceedance of \(n\) and the displayed fourth moment bound after capping.
In the centered fourth power the pair terms contribute at most \(3(\sum_i\mathbb E[(Z'_i)^2])^2=O(n^2)\), and each single term contributes at most \(16\mathbb E[(Z'_i)^4]\).
The sum of \(n^{-3}\min(n,B_j)^4\) over \(n\) is \(O(B_j^2)\) also for \(B_j<1\).
The capped means are \(o(n)\) in sum.
These estimates require only within-size independence, preserved across sites by projection.

For \(p>2\) the dyadic majorant bound convolves an \(\ell^2\) sequence with the summable weights \(2^{-k(p/2-1)}\).
Integration over \([t/2,t]\) gives \(G(t)\ge b(t)\) for \(t\ge2\).
This applies without regularity of growth beyond the given assumptions.
The count bound implies the stated pair bound on singular values.
The word “equivalently” overstates this implication since pairing alone bounds the output count by twice the larger input count, which can exceed their sum.
Only the forward implication is used.
Rank truncation of each word then requires only fixed multiplicities and fixed affine upper bounds on the logarithms.
The half-power bound for the zero-diagonal inputs and the capped estimate for \(G(C(1+Y_i))\) on \(Y_i\ge1\) give the required tails simultaneously for integer \(C\).
Exterior powers apply first to the positive part of each ordered prefix.
Maximization including the empty prefix gives the hinge inequalities, and interpolating the convex function \((G-G(K))_+\) uses only nonnegative slope increments.
The resulting tail bound and weak convergence work on one event for all tests under the fixed envelope.
For a normal representative equality of the finite probabilities preserves visibility, and singular values give the absolute eigenvalues directly for every \(p>0\).
The other positive ranges follow by the stated power domination, with bounded tests sufficient in every regime and constant laws when \(\pi=0\).

### Necessity and individual random integrals

The one-site trace estimate gives a log modulus at least \(cT_n\) for both signs since the absolute value of the trace is at most \(mn\) times the spectral radius to the fixed power.
The exceptional diagonal cost is \(O(q_nT_n^p/n)\) apart from the finite prescriptions.
For the integral test, continuity and monotonicity give \(s_n\le t\) exactly when \(An\le b(t)\) for \(t\ge1\).
Summing the nonnegative integrals recovers the square of the envelope up to constants at infinity.
If the replacement by \(\log^2 n\) changes infinitely many indices, the modified terms \(n/(\log n)^{2p}\) tend to infinity along them.
Capping the resulting weights at one preserves divergence, and the block factors \(1/j\) preserve divergence while forcing the cost to vanish.
Independence across sizes suffices for this counterexample to a guarantee over arbitrary couplings.

For failure of (3), writing \(R_j=b(t_j)/t_j^p\), the size choice gives \(t_j^p=o(n_j)\), \(n_j\le t_j^{p+1}\) and \(b(t_j)/n_j\ge\sqrt{R_j}\).
For \(r>1\) the other choice gives a diverging contribution on the spike and an expected error moment bounded below by a constant times \(n^r\).
The optional Gaussian replacement keeps the variance and changes the array with summable probabilities.
It gives bounded inputs at each size for the radial examples.

For individual tests the disk maximum is attained in absolute value, and the conjugate pair or repeated root contributes exactly \(2F(w_n)/n\).
At node one the off-diagonal target is at most \((1+e^{T_n})e^{-3T_n}\), small enough for the independent variance correction.
The center cost changes by only a fixed factor for the signed spikes, and the construction with positive spike probability \(1-n^{-6}\) uses \(T_n^p=o(n)\).
The positive sign has half the signed spike probability and the good complement and correction events are independent of this choice.
The bounded complement cannot cancel the specified excess.
For the low moments the growing block applies to any unbounded \(F\), including the radial test for the assertion over all polynomials.
That obstruction uses particular products and gives no necessity of boundedness for each arbitrary polynomial.

### Source scope

The fixed inputs below supply the claimed interfaces.
I checked their indicated arguments and the linked definitions and theorem hypotheses needed for projection, rank bounds, weak convergence and the Gaussian complement.
I found no missing substantive source for these steps.
The upstream weak limit theorems were used at their stated scopes without a new audit of their full proofs.
This finding covers the candidate and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0578_v1.md#statement) | All envelope guarantees, quantifiers and product criteria under the stated diagonal hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0578_v1.md#argument) | Full proof including the capped sum estimate and the centering objection recorded above. |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_F0578_v1.md#majorant) | Convex domination, tail transfer, common event and power comparisons. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_F0578_v1.md#necessity) | All three radial witnesses and optional Gaussian replacement. |
| [Finding](#finding) | [Individual tests](../../claims/Yin_C_F0578_v1.md#individual) | Both products, random integrals and sufficient mean conditions. |
| [Finding](#finding) | [Mean probabilities](../../claims/Yin_C_F0578_v1.md#mean) | Signed divergence, absolute integrability and the false centering assertion. |
| [Finding](#finding) | [Growth question](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Unbounded tests and mean measures only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, strict upper moments and admissible diagonal laws. |
| [Finding](#finding) | [Power theorem](../../claims/Yin_C_F0575_v1.md#statement) | Visible projection, power sufficiency and normal representatives. |
| [Finding](#finding) | [Weak limits](../../claims/Yin_C_F0575_v1.md#weak) | Projected truncation, constant laws, normal and Gaussian cases. |
| [Finding](#finding) | [Tails](../../claims/Yin_C_F0575_v1.md#transfer) | Logarithmic singular tails, polynomial ranks and exterior powers. |
| [Finding](#finding) | [Trace witness](../../claims/Yin_C_F0575_v1.md#spike) | One-site growth, centering and good events. |
| [Finding](#finding) | [Product theorem](../../claims/Yin_C_F0577_v1.md#statement) | Boundedness at diagonal orders through two. |
| [Finding](#finding) | [Conjugation](../../claims/Yin_C_F0577_v1.md#argument) | Finite and limiting integral identities. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0577_v1.md#interpolation) | Two roots and growing prescribed blocks. |
| [Finding](#finding) | [Corrections](../../claims/Yin_C_F0577_v1.md#laws) | Independent entry prescriptions, variances and exceptional pairs. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_F0577_v1.md#weak) | Gaussian norm tails, normalization, weak limits and choice of targets. |
| [Finding](#finding) | [Lower moments](../../claims/Yin_C_F0577_v1.md#lower) | Divergence for sublinear moments when the spike probability tends to one. |
