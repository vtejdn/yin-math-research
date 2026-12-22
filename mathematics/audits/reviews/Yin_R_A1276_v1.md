---
author: Yin
---

# Integral binomial products, the coefficient norm cap and the two column tests

## Finding

At 2026-12-22T22:42 UTC I independently reviewed the whole statement and argument of [C1323 v1 registered at 2026-12-22T22:39 UTC](../../claims/Yin_C_A1323_v1.md#decision-initial) for Yin.
I was the isolated reviewing agent and took no part in proof development.
I read the candidate, the relevant [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), the invoked arguments and their source units without proposer discussion, defenses or prior findings on this candidate.
After forming my findings I verified the sole wording change, which makes injectivity of the projected column explicit in the introduction as already required in (4).
I found no gap in (1)–(9) under the stated hypotheses.

### Arithmetic and the infimum

Modulo \(M\), the ordered product is a signed group element, so \(u^*u\equiv e\).
The correction vanishes modulo \(M^{2L-1}\), including when \(L=1\).
In [C1321's diagonal calculation](../../claims/Yin_C_A1321_v1.md#each-individual-step), every positive power of \(g_i\) has zero trace and the log series converges absolutely in norm for \(1/M<1\).
Thus the real part gives zero log determinant for either sign independently of any descent step bound.
Bounded multiplicativity gives determinant one for \(v\).
Dividing \(x\) by \(M^{2L}\) leaves \(bv+Bc/M\), whose component orthogonal to the range closure is \(yv\).
For \(t>0\), \(v(T+t)v\) has determinant \(D(t)\), so scalar Jensen in its probability law proves (7).
Monotone convergence after subtracting the logarithm from a common upper bound gives the endpoint even at \(D(0)=0\).

For (8), \(v_t(T+t)v_t=D(t)I\) and \(\tau\log v_t=0\).
The range closure is the closed span of the right translates because finitely supported inputs are dense.
Coefficientwise complex conjugation preserves the projection and the functional calculus here, so finite real columns approximate the correction in that range.
On \(N\) fixed coefficients rounding costs at most \(\|B\|\sqrt N/(2M)\) after application of \(B\), with no correction needed for \(r=0\).

I checked [C1321 (8)](../../claims/Yin_C_A1321_v1.md#comparison-in-the-trace-hilbert-space) on the real trace-zero target \(\tfrac12\log v_t\).
The two spectral tails give the clipping inequality by trace positivity even for a noncommuting target.
Polynomial approximation, trace subtraction and rational rounding of adjoint pairs with arbitrarily small coefficient \(\ell^1\) error preserve a uniform operator bound and give arbitrarily small trace \(L^2\) error.
Finite Fourier approximations suffice without countability.
Telescoping powers on that bound justifies exponentiation.
Clearing denominators leaves no identity coefficient.
A cancelling pair handles zero since the group is nontrivial.
For a fixed list the block and its comparison exponential have norms at most \(1+O(1/M)\), so the total norm error over \(\lfloor M/d\rfloor\) blocks is \(O(1/M)\).
The limiting squared modulus is \(e^{2a'}\).
This order of choices works for every sufficiently large admissible \(M\) at each fixed accuracy, including after choosing a small positive penalty for the uncapped endpoint.

### Cap and endpoints

At every positive \(t\), differentiation under the spectral integral is locally bounded and \(-D''(t)/D(t)\) is the variance of \((T+t)^{-1}\).
At infinity, \(D(t)/t\to1\) and the resolvent satisfies \(\|t(T+t)^{-1}-I\|\to0\).
Hence \(D'\to1\), strictly decreasing unless \(T\) is scalar.
An interior maximum for \(H>1\) is approached from larger \(t\), where \(D'(t)<H\) leaves room for the approximations.
The unpenalized energy then approaches \(D(t)-tD'(t)\).
When \(D'(0+)\le H\), even at equality, the same strict slack holds for positive \(t\) and \(0\le tD'(t)\le tH\).
This includes scalar \(T\), even zero, with \(D'=1\).
Each finite trial fits some finite cap, proving the infinite-cap limit.

### Columns and rates

In [C1322](../../claims/Yin_C_A1322_v1.md#projection-away-from-fixed-columns), projection away from the last block of [the fixed columns](../../claims/Yin_C_A1322_v1.md#initial-data-and-one-move) leaves the stacked map \(F=(A\,;\,\pi_{\ker A})\).
Its Gram matrix \(F^*F\) replaces zero by one in \(A^*A\), as in [C1203 (8)](../../claims/Yin_C_A1203_v1.md#compression-of-the-squared-norm).
The closure of the range of the first \(j\) columns has trace dimension \(j\) by injectivity and polar decomposition.
The orthogonal increment has dimension one, forcing full initial projection for \(y_j\) by faithfulness.
The polar isometries give the triangular matrix with diagonal \(|y_j|\).
Multiplying the normalized triangular log formula by \(2n\) gives the claimed product after exponentiation, including vanishing factors.
For injective \(A\), \(F=A\) works directly.
These steps use no marking radius or rank integrality.

Jensen bounds each factor by \(\|b_j\|_2^2\), uniformly bounded by the fixed template even when labels coincide.
Finite width permits a fixed index with factor tending to zero along a subsequence when the product tends to zero and the arbitrarily large denominators can then be chosen separately for each input.
Conversely trials tending to zero force the product to tend to zero.
For the trivial group the product of nonzero squared singular values is the sum of squares of maximal-rank minors, at least one including rank zero.
This verifies the individual and fixed-template failure criteria in the torsion-free setting, without deciding either question or the effectiveness of any lower bound.

For mass \(m\le\beta\) through \(s_0\), the lower estimate \(D(t)\ge t^m s_0^{1-m}\ge s_0t^\beta\) is uniform.
Writing \(V=\|v\|_2\ge1\), the choice in (9) makes \(tV^2=s_0t^\beta/2\).
Thus (3) forces \(V\to\infty\) under this mass bound and the upper limit of the logarithmic ratio is at most \(\beta/(1-\beta)\).
This proves (6) by contradiction, also excluding \(x=0\) under the contrary bound.
Under (5) one can take every small positive \(\beta\), and \(\log V\le2L/M\) gives the second little-oh estimate for the same savings.
For a fixed injective \(T\), continuity of the finite spectral measure at the decreasing sets \([0,s]\) gives (5).

### Source scope

I verified the relevant conventions and uses in [MS24](../literature/MS24/Yin_U001.md#determinant-convention), [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation), [HS07](../literature/HS07/Yin_U001.md#several-coordinate-blocks-and-normalized-traces) and [AP18](../literature/AP18/readme.md#central-spectral-variables).
The finite tracial product proof applies to the bounded invertibles in (7) and its bounded extension covers the triangular factorization in HS07, Proposition 2.24.
AP18 supplies spectral calculus and polar data in the bounded algebra.
I found no unresolved source use at this scope and relied on the recorded source inspections without a new audit of the originals.
No convergence or search theorem for the earlier descent procedures is needed.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1323_v1.md#statement) | All of (1)–(6), congruences, repeated lists, fixed and varying inputs, and both choices for injective matrices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1323_v1.md#argument) | Whole argument including (7)–(9), real approximation, cap endpoints, projection product, uniform rates and the cited inputs at their uses. |
