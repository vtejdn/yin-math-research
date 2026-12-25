---
author: Yin
---

# Independent review of the Fourier bound for five rotating vectors

## Finding

At 2026-12-25T04:00 UTC I found the full argument for [C1856, initial decision](../../claims/Yin_C_A1856_v1.md#decision-initial) valid, including the supremum taken separately at each frequency.
I reviewed the proposal dated 2026-12-25T03:59 UTC in an isolated agent context with no role in its development.
I read the statement and proof first, then checked the cited four-phase estimate in C1855 directly.
I received no proposer discussion, defense or earlier review of this proposal.
The finding concerns (1) at the stated lengths and speeds and makes no assessment of Task completion.

### Probability and frequency counts

The common speed shift disappears by radiality, and the substitution by the power map moves each coefficient to its multiple by the positive common divisor, with zero coefficients elsewhere.
The resulting range \(H\) is at least two even with repeated speeds.
Fixing \(z_0=1\) preserves the relevant probabilities since the four quotients by \(z_0\) are independent uniform phases.

In [C1855 (4)](../../claims/Yin_C_A1855_v1.md#four-independent-phases) I checked the radius enlargement, pair density and angular restriction.
The two endpoint factors in the density give the asserted bound since \(B\max(B-r,r-A)\ge ab\), also when \(A=0\).
Squaring the interval mass estimate and dividing by \(1+k\) gives \(Cs^3/(ab(d_k+s))\), whose sum costs one logarithm.
The chord bound at radius at least \(ks\) gives the weight \(C/(1+k)\), and only boundedly many offsets between the two interval indices occur.
For two independent copies of one pair, negating the second copy preserves independence and the four radii are \(a,b,a,b\).
Two points in one square differ by at most \(2s\), so C1855 (4) bounds the sum of squared cell masses by \(Cs^2L/\kappa^2\), including \(s\) larger than either radius.
With the fifth vector fixed, the relation between partner squares has bounded degree on both sides, so Cauchy–Schwarz gives (2) uniformly in that vector.

For (3) the admissible residue moduli are \(g_{i+1}/g_i\) since \(\gcd(d_i,g_{i+1})=g_i\).
Their product is \(H\), even if some are one.
The cubic term of the product bound is \(W^3/H\) and every lower term is \(O(W^2)\).
For a finite block, squaring after taking the absolute sum within each fiber costs at most its maximal cardinality, and the fibers partition the block.
This proves the bound for all choices of maximizing phases before summing in \(m\).

At \(M\le H\), including \(s=1\), the shell bounds for \(\mathcal E\) sum as \(C\sqrt L\sum_D D^{-6+3/2}\) over dyadic \(D\).
For (4) the narrow radius satisfies \(eM\ge H\), so the count after subdivision is at most \(C e^{-2}(DeM)^3/H\).
Directional Fourier multipliers in the adapted orthonormal basis control the exterior of the preceding box by the sixth derivatives, including for a rotated box.
The resulting shell sum converges with the same exponent.
The total four-dimensional lattice count is \(O((DM)^4)\), so the shell norms also give absolute convergence for fixed parameters and justify specialization.

### Estimates on circles and angular volume

For \(M>H\) the large derivative region has measure \(O(s/\delta)=O(1/H)\) on each circle.
Indeed, on a monotone interval each real component traverses at most \(4s\) inside the strip, and one of the two components has derivative at least \(H\delta/\sqrt2\) in modulus at each relevant point.
Constant components contribute no such points.
For \(\delta<1/H\), the two clusters modulo sign must contain a pair of different speeds in a common cluster because there are at least three speeds.
The finite union of these pair events has measure \(O(1/H)\) by uniformity of each nonconstant relative phase.
The squared moduli and the sines have degree at most \(H\), giving variation \(O(H)\) for the products by monotonicity of the radial cutoff.
In both cases the squared coefficients through \(|m|\le H^2\) therefore sum to \(O(1)\), and the remaining sum is \(O(H^2\sum_{m>H^2}m^{-2})=O(1)\).

For (5) the fixed projection onto \(z_j\) eliminates the two indicated entries of the last row, giving the product of the two sines times \(a_0a_1a_j\) in absolute value.
The absolute sines have minimum at least \(e\) and maximum at least \(h/2\), so one coordinate determinant has size at least \(c_\kappa e h\).
This argument includes \(t_j=0,1\).
With \(Y=B-Z_j\) and \(u=b-t_j\operatorname{Re}Z_j\), the equation for \(\operatorname{Im} Z_1\) has numerator \(|Y|^2+a_1^2-a_0^2-2u\operatorname{Re}Y\) and denominator \(2\operatorname{Im}Y\).
Their degrees are at most two and one, respectively.
Clearing the denominator in the circle equation gives degree at most four, hence at most eight roots unless it vanishes identically.
In that case the reconstructed solutions vary smoothly with \(Z_j\) off the exceptional set and have a nonzero tangent in the kernel.
The exceptional set contributes at most four solutions since \(a_j>0\).
Thus each coordinate map has bounded nonsingular multiplicity.
Change of variables bounds the triple measure by \(Cs^2\delta/(eh)\).
The two other phases lie within \(O(h)\) of one another modulo sign, giving the compensating factor \(O(h)\).
Since \(A\ge e\ge H/M\), summing the possible dyadic ranges costs \(O(L)\).

### Widths and final sum

The initial part uses (2) at \(e=\delta\) when \(\delta\ge1/H\), including equality.
Every remaining difference is supported on \(e\le E\le4e\) and uses (5).
On each piece the assignments to signed centers are fixed, so the two signed coefficient vectors in the four free coordinates are constant.
Replacing the phases by the assigned centers in the first derivative cancels its principal terms in perpendicular directions, leaving \(O(e)\).
The inequalities \(e\ge H/M\) and \(e\ge1/H\) give \(e^2M\ge1\) and \(eM\ge\max(H,1/\delta,1/e)\).
Hence a derivative of \(P/s\) of order \(k\ge2\) costs \(O(M)\le O((eM)^k)\), and the other cutoffs obey the narrow bounds in all directions.
Formula (4) now gives \(C s^2(\delta/e)L\, e M^3/H=C L\) for the squared contribution of each piece.
There are boundedly many assignments per scale and \(O(L)\) scales, so subadditivity gives \(O(L^{3/2})\) before squaring.

The cited C1855 estimate supplies the only substantive prior result used here.
I treated elementary Fourier analysis, calculus and measure theory as background and found no unresolved source issue.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1856_v1.md#statement) | All lengths in the stated interval, all allowed integer speeds, all resolutions and separate phase maxima in (1). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1856_v1.md#argument) | Whole proof, including (2)–(5), both circle estimates, multiplicity, all scale boundaries and summation. |
| [Finding](#finding) | [C1855 decision](../../claims/Yin_C_A1855_v1.md#decision-reviewed-four-per-level) | Selected input restricted to the four-phase probability estimate (4). |
| [Finding](#finding) | [Four independent phases](../../claims/Yin_C_A1855_v1.md#four-independent-phases) | Direct check of (4) and its use for two independent copies of a pair in (2). |
