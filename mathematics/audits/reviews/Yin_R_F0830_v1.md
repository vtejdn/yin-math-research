---
author: Yin
---

# Inverse singular moments and polynomial growth tests in the longer centered chain

## Finding

At 2026-12-27T21:15 UTC an isolated agent for Yin independently reviewed the whole [statement](../../claims/Yin_C_F0826_v1.md#statement) and both parts of the argument in the 2026-12-27T21:12 candidate.
The reviewer had no role in proof development and received the fixed candidate, its specified inputs and the review instructions without development discussion, author defenses or prior review findings.
The review checked the arguments below and the applicability of the cited fixed results, taking their established general convergence theorems as inputs.
It did not repeat the proofs of those general theorems or audit their underlying literature.

**Verdict.** The proof establishes the stated conclusions for every coupling across sizes and each fixed positive weight, including the unscaled evaluation.
I found no mathematical gap or unresolved source input at this scope.
The case of singular finite evaluations belongs to the bounded free inverse tier of the Task.
The conclusion leaves the almost sure weak Brown limit at weight one subject to the cited scalar criterion and does not decide whether one lies in the exceptional set.

### Order statistics

Write \(h=\lfloor\alpha s\rfloor\).
The parameter choice in the small range is legitimate because the logarithmic moment estimate for the collision count holds for every fixed exponential parameter.
Choosing that parameter first and then reducing \(\zeta_\alpha\) gives a failure bound \(e^{-5s\log n}\) per set, summable even after the union over at most \(n^s\) sets of each size.
A column of \(H\) with fewer than \(\rho d/4\) nonzeros in rows meeting no other column of \(F\) accounts for more than \(\rho d/4\) of the at most \(2\Delta(F)\) colliding incidences.
Thus the number of such columns is at most \(\alpha s/2\), hence at most \(h\) even when \(h=0\).
Removing them bounds the optimal tail on \(F\) by \(2\|Hx_F\|/\sqrt{\rho da^2}\).
The factor is bounded independently of \(\alpha\) since \(da^2\) is bounded away from zero.

For the large range \(b_F^2\ge(h+1)u^2\), and \(q(h+1)\ge1\) follows by choosing \(K_\alpha\) from the lower bound on \(nq/d\).
When \(b_F=0\) the tail on \(F\) vanishes.
Otherwise the capped sum has second moment at most twice the square of its mean.
The probability of reaching half the mean is at least \(1/8\).
Given a support with this property, the original signed sum has variance at least \(a^2qb_F^2/2=b_F^2/n\), and its fourth moment is at most three times the variance squared by expansion in independent signs.
Applying the same second moment inequality to the square costs a further factor \(1/12\).

The exterior rows for a fixed \(F\) use distinct undirected edges.
The paired sample argument applies before selecting \(I\) or deleting \(L\).
After scaling to \(b_F=1\), ties at the threshold can be counted by enlarging the vector slightly in the unrestricted hyperplane arrangement, preserving every strict failure.
No bound on the largest coordinate is needed.
The support and cell counts cost \(\exp(O(s\log(en/s)))\), dominated by the exponential swap estimate for sufficiently small fixed \(\xi\).
Removing \(o(n)\) rows still leaves at least \(\omega n/16\) successes, so \(\|Hx_F\|^2\ge\omega b_F^2/32\).
This gives a constant independent of \(\alpha\) in (2) after adding \(f(s)\) and using the bounded norm of \(H\).

The terminal estimate works for this smaller fixed \(\xi\).
The two cutoffs in the intermediate interval have fixed ratio \(K_\alpha/\zeta_\alpha\), so all halvings together cost only a fixed factor depending on \(\alpha\).
After \(k\) other steps the index is at most \(\alpha^k n\).
Reaching or passing \(\lfloor j/2\rfloor\) bounds its tail by monotonicity, also when the initial index already suffices or \(j=1\).
Each application of (2) multiplies the bound on \(r+f\) by at most \(1+C\), giving the claimed exponent.
Fewer than \(j\) saturated coordinates at a cube vertex would leave a nonzero direction in the real singular subspace allowing both small displacements.
After normalization each coordinate therefore contributes at most \(1/j\) in squared norm, giving the required tail and (1).

### Returning to the original matrices

Put \(m_*=|B_*|\).
The component estimate is polylogarithmic since \(a^{-1}=O(\sqrt{\log n})\).
Every vector in the kernel of the omitted columns extends by zero to a vector in \(\ker\Gamma\).
This justifies applying their inverse bound on the orthogonal complement after controlling \(x_I\) on the rows outside \(L\).
Taking a countable sequence of exponents decreasing to zero gives the asserted subpower bound and controls every fixed inverse power on the first \(2m_*\) indices, with zeros omitted.
The principal Gram submatrix on \(I\) dominates \(H^*H\), so increasing-order interlacing gives the shift \(j-m_*\), larger than \(j/2\) for the other indices.
For \(b\epsilon<1\) the sum of \((2n/j)^{b\epsilon}/n\) up to \(\theta n\) is \(O(\theta^{1-b\epsilon})\).
The free Gram lower bound is \(2(\sqrt4-1)^2=2\).
Consequently weak convergence leaves only a vanishing fraction of singular values below any fixed positive cutoff less than \(\sqrt2\), to which the preceding tail estimate applies.
The positive singular values of \(\Gamma^\dagger\) are the reciprocals, with the extra domain zeros contributing nothing under the site normalization \(1/n\).

For the proposed \(A^\dagger\), multiplication by \(A\) in either order gives \(\operatorname{diag}(G_0\Gamma^*\Gamma,I_4)\), and its output is perpendicular to \(E\ker\Gamma\).
Solving the last equations first and applying this inverse on the residual gives \(T_0\), since the missed source lies in \(\operatorname{ran}K\) and the solution is perpendicular to that space.
For positive \(t\), the normal equation requires the missed source to lie in \(S_t^{-2}\ker Q^*=\operatorname{ran}L_t\).
The displayed right factor projects onto \(\ker L_1^*=\operatorname{ran}Q\) along \(\operatorname{ran}L_t\), since \(L_1^*L_t=I_k+tV^*V\).
Its middle inverse has norm at most one, \(V\) is bounded by the letter estimates, and for zero kernel dimension the correction vanishes.
This verifies the weighted formula and \(Q^\dagger=T_1\) without any assumption of finite invertibility.

### Limits and source scope

For a sum or product, the subspace argument loses at most \(2i-2\) dimensions when both bounds use index \(i\).
The decreasing values at indices \(2i-1,2i\) are therefore both controlled, after zero padding if necessary.
For any exponent \(b>0\), the sum estimate uses \((x+y)^b\le 2^{\max(b-1,0)}(x^b+y^b)\), and the product estimate uses Cauchy–Schwarz at order \(2b\).
The order \(b\) sum for \(G_0\) uses the reciprocal singular values of \(\Gamma\) to order \(2b\).
The formulas for \(A^\dagger\) and for the triangular solution \(T_0\) then use only finitely many sums and products with bounded channel maps and letters.
The uniformly bounded source correction can be included as a factor regardless of its dependence on the letters.
The fixed nested expressions themselves admit the cited weak limits since the centered entries have variance \(1/n\), modulus at most \(a\to0\), independent strict upper coordinates and zero diagonals.
Higher moment bounds on each path allow truncation for all positive orders and for the selfadjoint real and imaginary parts of each square word.
The channel trace remains unnormalized throughout.

In an orthonormal triangular basis, obtained recursively by choosing a unit eigenvector and compressing to its orthogonal complement, each squared diagonal modulus is bounded by the squared column norm.
Convexity for the spectral measure of \(R_t^*R_t\) on the corresponding basis vector gives the claimed even moment inequality including algebraic multiplicities.
For a growth exponent \(\beta\ge0\), any integer \(l\) with \(2l>\beta\) controls the tail beyond \(M\ge1\) by a pathwise constant times \(M^{\beta-2l}\).
This works simultaneously for the continuous tests on a weakly convergent path.
At any fixed positive weight every subsequence has an almost surely weakly convergent further subsequence by the cited convergence in probability, yielding convergence in probability for each test.
The normalized traces of powers already converge almost surely, and uniqueness of the limit in probability identifies those limits with the Brown integrals.
There is no inference of uniform integrability over samples or of simultaneous weak convergence over weights.

The substantive convergence and sparse matrix inputs are identified below.
The additional probability and finite matrix estimates follow by the elementary calculations checked above.
The scalar criterion is used only to describe what remains at weight one.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0826_v1.md#statement) | All asserted bounds and limits for the homogeneous chain at each fixed positive weight under arbitrary coupling. |
| [Finding](#finding) | [Inverse moments](../../claims/Yin_C_F0826_v1.md#argument) | Whole order statistics proof, exceptional columns and all positive inverse powers. |
| [Finding](#finding) | [Unbounded tests](../../claims/Yin_C_F0826_v1.md#tests) | Whole inverse calculation, joint moments, polynomial growth tests and modes of convergence. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of singular finite evaluations with bounded free inverse only. |
| [Finding](#finding) | [Weighted model](../../claims/Yin_C_F0821_v1.md#statement) | Identical input laws, realization and applicability of weak convergence in probability. |
| [Finding](#finding) | [Exceptional weights](../../claims/Yin_C_F0821_v1.md#exceptional) | Almost sure weak convergence at each fixed weight outside the deterministic exceptional set. |
| [Finding](#finding) | [Scalar criterion](../../claims/Yin_C_F0822_v1.md#single) | Outstanding cancellation at weight one only. |
| [Finding](#finding) | [Column deletion](../../claims/Yin_C_F0820_v1.md#columns) | Sizes, retained degrees and collision estimate with reduced threshold. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_F0820_v1.md#tail) | Terminal estimate at small fixed support fraction and intermediate halving. |
| [Finding](#finding) | [Paired rows](../../claims/Yin_C_F0820_v1.md#spread) | Uniformity over supports and vectors before row deletion. |
| [Finding](#finding) | [Components](../../claims/Yin_C_F0820_v1.md#local) | Bounded components and inverse estimate on omitted columns. |
| [Finding](#finding) | [Nested limits](../../claims/Yin_C_F0477_v1.md#arrays) | Applicability of the triangular array weak singular and selfadjoint laws, including rectangular domain normalization. |
| [Finding](#finding) | [Free Gram bound](../../claims/Yin_C_F0740_v1.md#pencil) | Four differences of free standard semicirculars and bounded invertibility of their stacked Gram matrix. |
| [Finding](#finding) | [Reference equation](../../claims/Yin_C_F0821_v1.md#reference) | Both kernel bases, compatible source projection and minimal solution. |
