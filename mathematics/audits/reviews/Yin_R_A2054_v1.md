---
author: Yin
---

# Independent review of the least squared norm for matching power traces

## Finding

At 2026-12-27T13:40 UTC I found that the [argument](../../claims/Yin_C_A2087_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A2087_v1.md#statement) of [C2087 v1](../../claims/Yin_C_A2087_v1.md#decision-initial), dated 2026-12-27T13:37 UTC.
The comparison constants in (5) may depend on the input.
The equivalences for torsion-free groups leave the required growth bounds open.

I reviewed this version for Yin as an isolated agent with no role in its development or repair.
I received the fixed proposal and scope without development dialogue, author defenses or previous verdicts on the proposal.
I formed my mathematical findings from the statement, argument, contracts and necessary mathematical sources before consulting the selected decisions and review coverage of the inputs.

### The signed measure and the Hankel test

Faithfulness gives \(0<r\le n\) and positive mass arbitrarily close to \(c=\|A\|^2>0\) in the positive law of \(A^*A\).
Under the product trace the independent circle factor has no kernel and its \(i\)-th moment is the constant coefficient of \(4^{-i}u^{-i}(1+u)^{2i}\).
Thus \(\nu\) has mass \(r\), moments \(p_i\) for \(i>0\), and a strictly positive density almost everywhere in \((0,c)\) by the scaled arcsine laws.
This also gives the original kernel after inclusion.
For integral entries, the original trace coefficients, the recursion and the definiteness and inverse tests all use rational operations once the indicated words are compared.

Expanding \(\log(z\Phi(z))\) at infinity gives coefficients \(p_i/(qi)\) in \(z^{-i}\), giving (1) on differentiation.
For \(0<v<1/2\), each scale \(\lambda\) contributing to \(|x-t|\le vt\) satisfies \(t/\lambda\le2\).
Consequently the arcsine mass in the rescaled interval is \(O(\sqrt v)\) uniformly, and the annuli of relative radii \(2^{-k}\) cost at most \(O((1+k)2^{-k/2})\) in (7).
For \(|z|=t\), the bound \(|z-x|\ge |t-x|\) gives the claimed majorant.
The logarithmic derivative in (8) tends to zero by dominated convergence on the positive law.
In particular \(t^\alpha B(t)\to0\), and \(t^{\alpha-1}B(t)\) is integrable near zero by taking \(\epsilon=\alpha/2\).

At the upper bank, \(1-x/z\) approaches the negative axis from above for \(x>t\).
The annulus estimate controls the logarithmic singularity and the imaginary parts are bounded.
The resulting phase and the conjugate lower value give precisely the sign and factor \(1/\pi\) in (9).
The contour contributions vanish at zero by the preceding bound, at \(c\) by local boundedness and at infinity by decay.
Hence no endpoint terms are lost and the expansion gives mass one and all the required moments.
For \(q<r\), continuity and strict increase of \(F\) give a nonempty interval of negative density.
Uniform approximation of a continuous bump there makes the quadratic form for \(t\rho_q(t)\,dt\) negative in some finite degree, and this obstruction persists.
For \(q\ge r\) the phase in the sine lies strictly between zero and \(\pi\) throughout \((0,c)\), including when \(q=r\).
Every nonzero polynomial then gives a positive quadratic form.

### The one-column infimum

The normalization makes \(W^{1/2}h\) a unit vector, so \(0\le W_h\le W\).
The resolvent difference in the order \(W_h,W\) has coefficients \(-\operatorname{Tr}(W^j-W_h^j)\) at \(z^{-j-1}\) after tracing.
Telescoping bounds their trace norms before tracing by \(jc^{j-1}\|Wh\|^2\), justifying integration near infinity.
The rank-one inverse formula therefore gives the positive sign in the exponent in (10).
Its scalar determinant is \(1+\int t^2/(z-t)\,d\mu_h=z\int t/(z-t)\,d\mu_h\).
Comparing series with constant term one and their logarithms preserves the truncation through \(2N-1\).
Thus the constraints fix the moments of \(\mu_h\) in degrees \(1,\ldots,2N\).
The shifted matrix is the Gram matrix of \(t,\ldots,t^N\) in this measure.
The restriction of \(\mu_h\) to \((0,c]\) is nonzero and nonatomic by normalization and faithfulness on the spectral projections of \(W\).
This rules out feasibility whenever definiteness fails.
The example \(I_3\) at \(N=q=1\) requires a mean \(3/2\) on \([0,1]\), confirming the short-length limitation.

For \(q\ge m\), minimizing \(\int |1-tP|^2\,d\mu_h\) gives the lower bound (12) with exactly these moments.
The algebraic maximum increases weakly by zero extension whenever both matrices are positive definite.
With the permanent failure convention this works for all \(q\), and the finite minimum stays positive and finite since \(v_N\) starts with one and \(q=n\) works.

For the converse, compression of multiplication to degrees below \(N\) gives \(0<J<cI\) and \(J^j1=t^j\) for \(0\le j<N\).
The cyclic vector gives \(N\) distinct interior nodes.
Inserting \(J\) between two copies of \(t^{N-1}\) checks the highest moment \(2N-1\), also for \(N=1\).
The variational formula for \(\langle J^{-1}1,1\rangle\) is (12), so \(t^{-1}d\sigma+\epsilon\delta_0\) has the prescribed positive moments and mass \(K_N(q)+\epsilon\).

In the cone through degree \(2N\), a supporting functional vanishing there would give a nonnegative polynomial with at least \(2N+1\) zeros counted with multiplicity.
The interior nodes give \(2N\) and the extra atom at zero supplies one more.
The closed full-dimensional cone therefore contains this vector in its interior.
The sum of coordinate laws charges every relative neighborhood, even near zero when the kernel is trivial.
Polynomial approximation of square roots of concentrating densities gives the point-mass vectors in the closure of the convex cone of finite sums.
Perturbing a surrounding simplex gives exact inclusion of the interior vector.
Each polynomial column has finite support, and translates in the cyclic factor separate the supports of all of its images under \(W^j\), \(0\le j\le2N\), from those of the other columns.
The translates commute with \(W\), so their sum realizes the vector without increasing the number of coordinates.
Letting \(\epsilon\downarrow0\) proves the infimum without asserting attainment.

### Control on the inverse square scale

At \(z=-a\), (6) gives \(E(a)=a^{\alpha-1}B(a)\).
The Chebyshev numerator vanishes at \(-a\), and \(\cosh(1/N)\le1+2/N^2\) makes the residual \(|1-(t+a)P|\le1/\cosh(1)\) on the full interval.
Replacing \(t\) by \(t+a\) in the negative quadratic term of (12) gives the stated lower bound.

For the upper bound, (7) gives two-sided control of the exponential in (9).
When \(\alpha=1\) the sine is \(\sin(\pi F(t)/q)\), so retaining \(D=F\) in (14) is essential.
The derivative bound (8) makes \(t^\alpha B(t)D(t)\) nondecreasing.
Integrating the local density with \(B(t)\le B(a)(a/t)^{\alpha/2}\) and \(D(t)\le D(a)\) gives the claimed mass bound below \(a\).
The conditional arcsine formula gives \(F(\kappa a)\ge(2/\pi)\sqrt{\kappa}\,F(a)\) for \(0<\kappa<1\).

For the trigonometric polynomial of degree \(d<N\), the maximum principle bounds its Laurent representative at radius \(s\) by \(M_P\max(s^d,s^{-d})\).
This is \(O(M_P)\) throughout the indicated annulus, so the derivative on the circle is \(O(NM_P)\).
An angular interval of length comparable to \(N^{-1}\) where the modulus is at least half the maximum maps to length at least a constant times \(N^{-2}\), even at a cosine endpoint.
The upper half of the image has length at least a fixed multiple of \(a\) and lies above \(\kappa a\) for some fixed \(\kappa>0\).
There \(t\rho_q(t)\) dominates a constant times \(a^\alpha B(a)D(a)\) by monotonicity and the preceding comparison.
Integration absorbs \(a\int_{[0,a]}|P|^2\,d\rho\) into \(\int t|P|^2\,d\rho\), with the same factor \(D(a)\) on both sides.
Weighted Cauchy–Schwarz now gives the upper estimate in (5).
Finitely many smaller \(N\) can be included by positivity and finiteness.

### Limits and quantifiers

Equation (8) gives \(\log B(c/N^2)=o(\log N)\).
The surviving exponents \(2(1-r/q)\) increase strictly with \(q\), so a finite list has the asserted eventual unique minimizer and first passing integer.
For the exact limit in (12), the pointwise upper bound is \(1/t\).
At fixed \(a>0\) uniform polynomial approximation to \(1/(t+a)\) gives limiting integrand \(1/(t+a)+a/(t+a)^2\).
Monotone convergence for the first term suffices even for an infinite inverse moment.
At \(q=r\), the logarithm in \(B(a)\) decreases to \(\log t\) under a fixed upper bound for small \(a\).
The Gram law contributes \(2\mathcal P_G(A)\) and the circle law contributes \(-r\log4\), by the double-angle integral with integrable endpoint logarithms.
This yields (3) including subpower divergence at integer rank.

For A0001 the kernel trace is \(n-r\).
For A0006 the converse from universal individual finiteness uses precisely the last implication of [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail).
Its conditional branch keeps the matrix on a torsion-free group, omits the involution construction and uses the summed trace.
The positive injective integral matrix has logarithmic loss at least a constant times \(\int^\infty t^{-1+10^{-10}}\,dt\) by integration of its spectral tail.
This contradicts universal finiteness even if the original fractional witness had complex coefficients.
I checked the conditional branch and used [R1068](Yin_R_A1068_v1.md#finding) for its reviewed construction and earlier inputs.
Restoring the initial selector and omitting the later decision reproduced its recorded proposal blob.
This implication concerns the entire class and does not infer integer rank from finiteness for one matrix.

At positive integer rank \(1\le r\le n\), monotonicity and (3) give \(K_N\le4e^{2F}\) under the stated lower bound.
Conversely bounded costs force integer rank and give \(\mathcal P_G(A)\ge-(r/2)\log(B/4)\ge-(n/2)\log(B/4)\) for \(B\ge4\).
These conversions preserve uniformity at fixed size and coefficient sum without any uniform estimate in (5).
The zero input has kernel trace \(n\) and omitted logarithm zero.

### Source coverage

I found no unresolved source issue for these uses.
[C2082](../../claims/Yin_C_A2082_v1.md#decision-reviewed-localized-index) supplies the comparison with an incorrect index and the earlier determinant computation.
Its multiplier in (3) is on the other side of the trace identity, so the corresponding factor for (4) here is \(1/q\).
The current proof derives both the rank-one formula and the signed transform directly.
I checked James's electronic reprint at (1)–(2) with parameter one, the probability \(\nu/q+(1-r/q)\delta_0\), bounded identity function and positive argument \(-1/z\) for \(z<0\).
Division by \(z\) gives (6) in the probability case only.
I checked Simon's arXiv v1 Theorem 6.1 for the compactly supported probability \(\rho\) and zero boundary parameter, which includes degree \(2N-1\).
Both citations identify classical results whose needed calculations are supplied locally.
This review does not certify the general external proofs or completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2087 v1 initial decision](../../claims/Yin_C_A2087_v1.md#decision-initial) | Fixed proposal and declared input uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2087_v1.md#statement) | All hypotheses and conclusions (1)–(5), including feasibility, scale, limits and quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2087_v1.md#argument) | Whole argument through (14), exact column realization, both endpoint bounds, both limits and the universal implications. |
| [Finding](#finding) | [C1114 v1](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free integral matrix and divergent tail only. |
| [Finding](#finding) | [R1068 v1](Yin_R_A1068_v1.md#finding) | Independent coverage of that conditional branch, its construction and inputs. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Complex rectangular inputs, torsion-free quantifier and summed kernel trace. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Torsion-free individual and complexity-controlled questions for square integral matrices with the omitted-zero convention. |
| [Finding](#finding) | [C2082 v1](../../claims/Yin_C_A2082_v1.md#decision-reviewed-localized-index) | Comparison with (3), the index discrepancy and (14)–(16), with the needed calculation rederived. |
| [Finding](#finding) | [R2049 v1](Yin_R_A2049_v1.md#finding) | Prior coverage of the comparison and rank-one construction only. |
| [Finding](#finding) | [James](../../literature/pdf/Jam05.pdf#page=2) | Electronic reprint p. 2, (1)–(2), attribution for the positive case of (6). |
| [Finding](#finding) | [Simon](../../literature/pdf/Sim08--arxiv-v1.pdf#page=10) | Theorem 6.1, attribution for Gaussian quadrature at zero boundary parameter. |
