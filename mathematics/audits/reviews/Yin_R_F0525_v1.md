---
author: Yin
---

# Independent review of diagonal tests for ordinary logarithmic potentials

## Finding

At 2026-12-16T03:17 UTC I independently checked the complete [F0521 v1 candidate of 2026-12-16T03:14 UTC](../../claims/Yin_C_F0521_v1.md#decision-ordinary-candidate) for Yin.
I worked in an isolated Codex context outside proof development, with the candidate, its mathematical inputs, the relevant Task contracts and applicable rules.
I received no development dialogue, strategy notes or proposer defenses.
I formed my findings before consulting earlier reviews of the inputs.
The proof establishes (1) and the stated convergence criteria, including the polynomial moment test and the relaxation (5).

### Two determinants and the sign of the offset

The coefficient of \(z^{mn}\) uses the \(mn\) output diagonal positions and leaves precisely \((-1)^{mn}\det Q\), even at a singular input.
Interpolation at \(mn+1\) distinct levels therefore includes each denominator test in the numerator span.
Although the number of levels depends on size, only a fixed finite basis of denominator tests is needed to bound their maximum by a constant times the corresponding numerator maximum, with one included in each maximum.
The two growth comparisons give (6).
Both functions vanish on a common ball because the finitely many tested linear maps have norm at most one there.
For any fixed positive radius the expected fraction outside the ball tends to zero by (D-trunc).
The fourth moment of the centered fraction is \(O(n^{-2})\) by independence and boundedness, as only repeated indices contribute.
Thus replacing the signed difference by its positive part costs \(o(1)\) almost surely in the normalized sum under any coupling.

Free injectivity excludes a shrunk subspace by the trace dimension inequality and gives a finite free denominator log.
The strict flags use fixed coefficients, with a common sheet for the numerator and finitely many exceptional levels of zero area.
Each noisy block requires both joint ranks for the column witnesses, truncated variance in every column of each witness color, and the degree-\(2q_\alpha\) direction tests in an active color.
The latter color can vary with block and size and need not be a witness color.
The required mixture weight satisfies \(np_n/(\log n)^2\to\infty\), and \(a_n=o(n/\log n)\) suffices for both the full comparison and the weaker directional input for weak convergence.
Intersecting the finitely many block events requires no independence between blocks that share entries.

For a denominator of size \(h>0\), multiplying the numerical formula by \(h\) gives eventual exactness and the correction \(n^{-1}\sum_i F_Q(y_i)\) to \(h\,l(Q(s))\).
One can take orthonormal bases adapted to its numerical flag.
Other adapted bases act by fixed invertible left and right factors on each diagonal block, preserving both ranks and activity.
The corresponding one-site functions differ by a bounded amount by F0520 and vanish near zero, so this choice has the same normalized limit correction.
For an absent denominator or a word-chain pivot the finite and weighted free logarithms both vanish, by the unit triangular structure in the latter case.
The ordered chains give exactly the matrix polynomial, even for constant or nilpotent outputs.

In the numerator, the basis factors per site and all noiseless terms agree in the finite and free formulas.
The finite Schur formula gives \(mU_{\nu_n}+n^{-1}\log|\det Q(W)|\) for the numerator log divided by \(n\).
The free counterpart is \(mU_\mu+h\,l(Q(s))\) with zero denominator term when absent.
The block estimates control the errors on every sheet in every stated local norm.
Subtraction therefore gives the sign in (1) and the divisor \(mn\), independently of the auxiliary size.

### Modes and positive moments

Eventual exactness puts the weak theorem on the whole tail of the sequence.
The point mass on failures has bounded centered kernel norm, as does every probability, so bounded convergence gives all the centered moments and weak convergence of the means.
Integer disks and integer exponents suffice for simultaneity by restriction and Hölder's inequality.
The free positive log moment is finite.
Subtracting the centered error from the ordinary one leaves the scalar log moment error, whose norm on a disk of area \(A>0\) is \(A^{1/v}\) times its modulus.
The two triangle inequalities transfer convergence both ways, also in moments by \((a+b)^p\le\max(1,2^{p-1})(a^p+b^p)\) for \(a,b\ge0\).

Summable violations at rational positive tolerances suffice under every coupling.
If a series diverges, independent sizes give infinitely many violations almost surely.
Within each size the nonnegative site terms are independent, so the Laplace transform of the sum at one is the product of the site transforms.
It tends to one exactly when the sum of their deficits vanishes, giving (2) since \(1-e^{-u}\) is comparable to \(\min(u,1)\).
Under (2) the sum of the terms at most one tends to zero in every positive moment by the exponential bound in F0465.
For the large terms the count of other exceedances has bounded exponential moment and is independent of the selected term.
Subadditivity for \(p\le1\) and the count bound for \(p>1\) therefore give \(\mathbb E S_n^p\to0\) under (2) and (3).

For polynomials a single compact disk in a regular chart suffices for the upper estimate.
The norm given by the finite evaluations controls all exterior entries uniformly on that sheet, including the empty minor.
The largest exterior norm is \(e^{J(A_i)}\), so the cost of the row divisors in each block is at most its tested diagonal term plus a fixed constant per site.
After division the diagonal noise has norm at most one and the drift is bounded.
The off-site squared row norm is at most a fixed multiple of \(T_i=\sum_j\sum_{l\ne i}|W_{j,il}|^2\).
Hadamard's inequality and bounded inverse basis factors give the asserted upper estimate with coefficient one on \(S_n\).
Since \(\mathbb E T_i=g(n-1)/n\) for \(g\) colors, Jensen's inequality and \(\log^r(1+x)\le C_r(1+x)\) for \(r\ge1\) bound every fixed positive moment of the averaged log.
No independence of these rows is used.
The disk average of the centered potential is bounded in absolute value uniformly in the probability.
This gives \(0\le\ell(\nu_n)\le S_n+Z_n\) with \(Z_n\) bounded in every fixed positive moment.
Vanishing of \(\mathbb E S_n^p\) and a uniform bound on a moment of \(Z_n\) above \(p\) imply asymptotic uniform integrability of the \(p\)-th powers, completing sufficiency by convergence in probability.

Conversely mean convergence gives (2).
Failure of the uniform replacement estimate would specify a subsequence of deterministic site and vector choices with error probabilities bounded away from zero.
Extending these choices to a full array preserves independence and the upper-entry tests and costs at most \(1/n\) in each truncated diagonal average.
Formula (1) with the recomputed offset contradicts those probabilities.
The product law on the other entries then gives the same bound \(\delta_n\) conditionally on \(y_i\).
The conditional probability of another exceedance is bounded by \(\sum_j\mathbb P(u_j>1)=o(1)\).
On \(u_i>1\) the good event with no other exceedance thus has conditional probability at least \(1/2\) eventually, and there the absolute scalar error is at least \(u_i/2\).
The events so selected are disjoint across \(i\), yielding the factor \(2^{-p-1}\) in the lower bound even for infinite expectations by truncation.

### Projected truncation and the product example

For \(r(a)=\min(1,\|a\|^2)\), the bound \(r(a-b)\le2r(a)+2r(b)\) gives the factor four because replacing one coordinate preserves the joint law.
If \(d_j=\|\pi e_j\|>0\), then \(r(d_j t)\ge d_j^2r(t)\).
Averaging over the independent copy therefore permits a deterministic center at cost at most \(8d_j^{-2}\mathbb E r(\pi y_i)\), with zero cost attainable when the expectation vanishes.
Discarding coordinates with \(d_j=0\) preserves the projection.
Summing the bounds and using \(r(\pi c_i)\le2r(\pi y_i)+2r(y_i^0-c_i)\) gives (D-trunc) after averaging for \(y_i^0-c_i+\pi c_i\).
Every coordinate is constant or translated by a deterministic amount, so the full entry independence survives.
The changes lie in the common invariant space at each site.
Taking the site projections successively as Hermitian increments preserves both determinants, including their zeros, hence the exact domain and characteristic polynomial, as well as both diagonal functions.
The numerical transfer likewise leaves the actual \(u_i\) unchanged, which preserves the exponential root criterion.

For polynomials the numerator evaluation maps separate the linear coefficient span, so their maximum operator norm defines a norm on the quotient by the invariant space.
Its comparison with \(\|\pi y\|\) gives the lower bound from the largest singular value and the upper bound by counting all noisy channels.
If there are no noisy blocks the projection and both sums vanish.
For scalar polynomials the free identity follows from F0520 in the nonconstant case and holds in every direction for constants.
The error from comparing the two sums is bounded, after allowing fixed multiplicative constants in both directions, by a constant times the fraction outside a fixed projected ball.
This fraction vanishes almost surely by (5) and the same fourth moment estimate, and in all positive moments by boundedness.
Thus (4) works for vanishing of the sum in each mode, in particular for the joint test (2) and (3) at each \(p\).
This comparison does not equate the separate large-term cutoffs or give the coefficient in (1).

In the product example varying one parameter with the other fixed changes the product by rank at most one, giving separate degree at most one.
At size one the test is \((a+y_1)(b+y_2)-z\).
Varying \(z\) supplies constants and varying \(a,b\) supplies both linear monomials, leaving \(y_1y_2\) at \(a=b=z=0\).
The log of the maximum of the four absolute monomials equals the sum of the two positive logs.
The invariant space is zero since these tests detect each coordinate.
The bounded comparison error vanishes near zero, so its normalized sum is \(o(1)\) by (5).

### Sources and limits

After the initial inspection I checked the earlier findings on [weak convergence](Yin_R_F0521_v1.md#finding), [strict determinants](Yin_R_F0522_v1.md#finding), [numerical tests](Yin_R_F0523_v1.md#finding) and [one-site growth](Yin_R_F0524_v1.md#finding).
I also checked the relevant coverage for [block identities](Yin_R_F0514_v1.md#finding), [word chains and the Brown representation](Yin_R_F0398_v1.md#finding), [independent sums](Yin_R_F0469_v1.md#finding) and [the centered kernel](Yin_R_F0397_v1.md#power-tests).
I used the [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the recorded check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, for the normalized finite matrix amplification.
For the row estimate I reused the source checks of Meckes, [Theorem 2.1, p. 7](Yin_R_F0512_v1.md#finding) and [the inequality before Theorem 6.14, p. 58](Yin_R_A0530_v1.md#finding), applying the latter to the transpose.
I found no unresolved source issue and did not repeat the complete earlier proof chains or original source audits.
The polynomial moment argument uses the determinant-one pivot and supplies no inverse denominator moment bound.
The finding covers the indicated restricted array class and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rational potentials](../../claims/Yin_C_F0521_v1.md#statement) | All entry and block hypotheses, eventual exactness, (1), weak and centered limits, couplings and (2). |
| [Finding](#finding) | [Two determinants](../../claims/Yin_C_F0521_v1.md#ratio) | Complete argument starting with interpolation, (6), both flag formulas, normalized subtraction and the first convergence tests. |
| [Finding](#finding) | [Matrix polynomials](../../claims/Yin_C_F0521_v1.md#polynomial) | Universal pivot, every finite positive power, joint test (2) and (3), substitution (4) and product example. |
| [Finding](#finding) | [Projected hypothesis](../../claims/Yin_C_F0521_v1.md#projection) | Condition (5) for rational, polynomial and numerical assertions with the stated restrictions. |
| [Finding](#finding) | [Disk norms](../../claims/Yin_C_F0521_v1.md#moments) | Compact sheet, upper bound, integrability, scalar equivalence, uniform replacement and disjoint events. |
| [Finding](#finding) | [Invariant coordinates](../../claims/Yin_C_F0521_v1.md#remove) | Independent recentering, determinant identities, comparison of vanishing sums and separate-degree calculation. |
| [Finding](#finding) | [Affine realization](../../claims/Yin_C_F0517_v1.md#statement) | Injectivity, exact events, directional scale, weak limits and centered norms. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, (L-off), uncentered (D-trunc) and arbitrary coupling. |
| [Finding](#finding) | [Strict determinants](../../claims/Yin_C_F0518_v1.md#strict) | Numerical and algebraic blocks, separating evaluations, rank and normalization of (5). |
| [Finding](#finding) | [One-site functions](../../claims/Yin_C_F0520_v1.md#statement) | Finite polynomial spans and uniform growth comparison for the two flags and the example. |
| [Finding](#finding) | [Planar scope](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Finite local powers, disk moments and mean measures on the restricted class. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Ordered matrix polynomial realization and unit triangular pivot. |
| [Finding](#finding) | [Invariant directions](../../claims/Yin_C_F0520_v1.md#invisible) | All Hermitian increments, every size and level, scalar free identity. |
| [Finding](#finding) | [Numerical tests](../../claims/Yin_C_F0519_v1.md#column) | Denominator log, eventual positivity, numerical criteria and exact exponential root test. |
| [Finding](#finding) | [Block identities](../../claims/Yin_C_F0510_v1.md#comparison) | Common sheet, channel weights, free and finite Schur identities and leading coefficient. |
| [Finding](#finding) | [Independent sums](../../claims/Yin_C_F0465_v1.md#modes) | Probability, summability, small terms and large-term moments for independent nonnegative summands. |
| [Finding](#finding) | [Row scaling](../../claims/Yin_C_F0519_v1.md#upper) | Singular bases, row divisors and deterministic norm bounds at each regular level. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform disk bounds and norm continuity for finite powers. |
| [Finding](#finding) | [One-site replacement](../../claims/Yin_C_F0519_v1.md#lower) | Uniform deterministic choices and conditional probability transfer. |
| [Finding](#finding) | [Column condition](../../claims/Yin_C_F0518_v1.md#statement) | Joint kernels and truncated differences in every column. |
| [Finding](#finding) | [Direction tests](../../claims/Yin_C_F0515_v1.md#statement) | Active color, weight, degree and derivative scale on the normalized upper entries. |
| [Finding](#finding) | [Algebraic flag](../../claims/Yin_C_F0418_v6.md#generic) | Injective denominator, regular sheets and two basis changes. |
| [Finding](#finding) | [Affiliated identity](../../claims/Yin_C_F0394_v1.md#proof) | Matrix traces, positive logarithmic moments and the free factorization. |
| [Finding](#finding) | [Affiliated rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Inverses and multiplicativity in the logarithmic class. |
| [Finding](#finding) | [Brown source check](Yin_R_F0398_v1.md#finding) | Haagerup and Schultz, Theorem 2.7, in normalized amplifications. |
| [Finding](#finding) | [Numerical scope](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Prescribed affine determinants and their roots in the nonshrunk case. |
| [Finding](#finding) | [Scalar scope](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Prescribed scalar polynomial shifts under the retained off-diagonal tests. |
