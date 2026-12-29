---
author: Yin
---

# Independent review of truncated logarithms for independent random rows

## Finding

At 2026-12-29T20:44 UTC I independently reviewed the whole [initial proposal of C2449 v1](../../claims/Yin_C_A2449_v1.md#decision-initial) for Yin.
I was a separate agent outside proof development and received the fixed proposal, its required inputs and the review instructions without prior findings or development dialogue.
I find the proof of (1)–(4) complete, including the uniform assertions.
The trace for random operators is the expected root trace, so the conclusions for general laws concern that trace.
I checked the cited dependencies at their uses and did not review the rest of their arguments or the full Task.

### Optimization and replacement

In the [stationary trace calculation](../../claims/Yin_C_A1625_v1.md#removing-the-propagation-bound), Cauchy–Schwarz bounds the sum of absolute products of paired entries by the corresponding row and column norms.
Translation to the opposite endpoint therefore gives cyclicity also for the rectangular factors in (5)–(9).
The common positive lower bound permits the differentiated polynomial approximation for the trace logarithm.
For the derivative in (7), the row sum of squared block norms is the block trace of \(K^2\), bounded by that of \(K\).
Pairing opposite endpoints proves positivity of the Hessian, and omitting frozen columns from the nonnegative derivative of the update before projection can only lower its row sums.
The contraction factor \(1-\alpha\epsilon\) thus works on every free set.
The projected fixed point satisfies the constrained first order inequalities, including at the endpoints of the box.

At fixed \(N,\epsilon\) the geometric error bound is independent of the field and the free set.
Each fixed iterate converges coordinatewise under the stated pointwise limits because the bounded diagonal operators and the uniformly bounded inverses converge strongly.
This justifies both the covariant choice and the passage to the optimizer in the two limits in (9)–(10).
For fixed \(\eta\) the uniform change estimate allows the old and new optimizers to bound the difference quotient by partial derivatives with a common limit.
After the substitution at the root, the integrand is bounded by \(d_i(M^2+1)\|B_i\|^2\psi'(w)/h\).
Countability excludes ties almost surely and no uniform separation of the marks is needed.
At \(y=0\) the reference and the frozen weights are independent of \(Z_a\).
The relative minimum starts at zero by the same constrained inequalities.
The derivative bound without \(\psi'(w)\) is uniform in the finite set, so exhaustion passes the expectation of the integral to the fully optimized limit.

### Cost and constants

Removing the site leaves a positive invertible background.
Isotropy gives the affine expected determinant \(a_0(1+s l)\), where \(l=\sum_j\lambda_j\).
For the trial point in (11), \(1+s'l/d=(1+s l)/(1+(1-1/d)s l)\), giving the claimed exponent \(d-1\) after division by \(s'\).
The derivative bound \(s'l-1\le0\) up to the lower cutoff validates clipping, including vanishing eigenvalues.
For \(d=1\) the two deterministic polynomials coincide.
Only one quadratic penalty changes in this comparison.

Conditionally, the finite span of the transformed adjoint rows can be fixed independently of \(Z_a\).
The positive background and the remaining weighted rows give the stated Gram expansion, with at most one row involving \(Z_a\) in each minor.
For a nonzero linear form \(Z_a w\) the mean square is \(\|w\|^2\), so the conditional expectation of \(\log(|Z_a w|^2/\|w\|^2)\) is at least \(-\kappa_i\).
Constant terms obey this bound too, since isotropy and Jensen's inequality imply \(\kappa_i\ge0\).
The minor probabilities evaluated at \(x^*\) are fixed before sampling \(Z_a\).
The linear term in the simultaneous lower bound for all \(x\) combines with the penalty difference to give a nonnegative contribution even at a boundary minimum.
Thus the loss is at most \(\kappa_i\) for the entire reoptimization.
Summing (12) and this loss leaves just \(k\epsilon N^2/2\) beyond \(C\), which vanishes at fixed admissible \(N\).
For the reverse inequality the final diagonal block of \(K\) has rank at most one, and the tangent term at the deterministic expectation averages to zero.

I checked Gurvits, arXiv:0711.3496v2, [Lemma 3.2, p. 14](../../literature/pdf/Gur08--arxiv-v2.pdf#page=14) and [Theorem 4.10, p. 19](../../literature/pdf/Gur08--arxiv-v2.pdf#page=19).
The first gives the reciprocal factor \(1/c_d\) for degree \(d\ge2\) with nonnegative coefficients and real nonpositive roots, and the second concerns capacity under differentiation of a stable homogeneous polynomial.
These are accurate comparisons.
The constrained estimate retaining the constant term is established locally, and I did not audit the source proofs.

### Spectral counts and projections

In (13), the strict upper spectral cut for \(H\) matches the weak upper endpoint in \(b_{R_S}\).
The translated interval for each distinct \(S\) lies in \([0,u]\), even with ties, so a single chain suffices for each choice of weights.
All chain losses are uniformly \(o(u)\) for the fixed system because there are finitely many subsets and the counts omit zero.
For each positive singular value \(s\), the difference between \(\tfrac12\log(1+e^{2u}s^2)\) and \([u+\log s]_+\) lies in \([0,\tfrac12\log 2]\).
The slope comparison and the factorization upper bound give equality of ranks and then the upper bound in (2).
The converse intersection has codimension at most \(r+e_S-b_{R_S}(s)\), giving the stated positive part after subtracting the kernel contribution.
Shifting \(v\) by \(\log M\) costs at most \(r\log M\), also for \(u<\log M\).
Monotone convergence gives the infinite endpoint.
Only zero excess can cause divergence for a fixed system, while (2) retains all excesses for families with the stated bounds on sizes, norms and costs.

The [Fourier coordinates](../../claims/Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons) send the origin lamp to the character indexed by \(g^{-1}\) and preserve the identity trace.
Distinct lamp coordinates supply the independent phases.
The common auxiliary phase and the circle mean at a largest coefficient give \(\mathbb E\log |Zw|^2\ge\log |w_j|^2\ge-\log d\) for a unit vector, hence cost \(2\log 2\) for a pair.
For (4) the derivative of the scalar objective has sign given by \((r_0-1)ts-1<0\).
The trace of the shear generator vanishes, and the Schur subtraction has coefficient \(t^2/(1+t)\) on \(q u^*(1-p)u q\), giving the displayed complement.
On the \(q\) corner the upper comparison has scalar factors \((2+t\lambda)/(1+t)\) decreasing to \(\lambda\in[0,1]\).
Monotone convergence after subtracting their logarithms from \(\log 2\) excludes a kernel there and gives \(\mathrm t_q\log(q u^*p u q)\ge-2\log 2\), hence \(\mathcal P(pu q)\ge-\log 2\).
The empty corners contribute zero, taking adjoints covers the other trace order, and countable Fourier support with coset decomposition justifies the extension to arbitrary discrete groups.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2449 statement](../../claims/Yin_C_A2449_v1.md#statement) | All hypotheses and conclusions (1)–(4), Haar rows and uniform bounds. |
| [Finding](#finding) | [C2449 argument](../../claims/Yin_C_A2449_v1.md#argument) | Whole proof including both optimization limits, conditional cost, spectral integration and elimination. |
| [Finding](#finding) | [C1625](../../claims/Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | Stationary root trace and rectangular cyclicity only. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier realization of independent lamp coordinates and the regular trace only. |
| [Finding](#finding) | [Gur08, Lemma 3.2](../../literature/pdf/Gur08--arxiv-v2.pdf#page=14) | Attribution of the one-variable factor only. |
| [Finding](#finding) | [Gur08, Theorem 4.10](../../literature/pdf/Gur08--arxiv-v2.pdf#page=19) | Comparison with the capacity inequality only. |
