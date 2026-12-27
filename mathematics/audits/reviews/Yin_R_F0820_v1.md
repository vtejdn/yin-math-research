---
author: Yin
---

# Uniform escape near integer resonances for a single drift

## Finding

At 2026-12-27T20:02 UTC an isolated agent for Yin independently checked the entire [candidate of 2026-12-27T19:58](../../claims/Yin_C_F0816_v1.md#decision-fixed-escape-candidate).
The reviewer took no part in development and received the fixed claim, its specified mathematical inputs and the review assignment without prior findings or proposer discussion.
**The argument establishes the stated uniform estimates and the computable choice of drift.**
I found no gap requiring repair.
I checked the cited project inputs at their uses and take the earlier sparse kernel and spectral results as inputs, without a new audit of their full antecedent proofs.
The new deductions use direct matrix, algebraic and probability estimates.
I found no unresolved source issue at this scope.
This review concerns one family of singular evaluations within Axis C and leaves the general Task open.

### Rank and probability events

Let \(E\) insert the two input slots in the first two output slots of \(\mathcal T(k)\).
Then \(E^*\mathcal T(k)\) is selfadjoint, so \(EK_0\) is orthogonal to the range.
On \(K_0\ominus K_1\) the second-coordinate projection is injective.
In the proposed compression the last \(r\) columns vanish at \(k\), and their derivatives in the last \(r\) rows form the positive definite Gram matrix of this projection.
Consequently the coefficient of order \(r\) is its determinant times the invertible singular block determinant.
In any coordinate minor of order \(a_*+r\), a term using fewer derivatives would use more than \(a_*\) original columns.
Expansion of the compression in coordinate minors therefore forces exact order \(r\) in at least one of them, including the ordinary rank minor when \(r=0\).

For this integer polynomial in \(t-k\) the coefficient of order \(r\) has modulus at least one and all coefficients are bounded by \(2^{2n}(2n)!(1+k)^{2n}\).
After factoring out \((t-k)^r\), the remaining higher terms are uniformly \(o(1)\) on both sides because \(L\ge h_n-O(\log n)\).
The common kernel \(K_1\) bounds the rank from above and triangular substitution in (15) transfers the nullity difference exactly.
This argument needs no arithmetic hypothesis on the perturbed point.

The whole threshold interval has length \(2e^{-h_n}/n\) in probability, so the union bound over all strict upper entries in 57 colors is summable.
At the original law \(d\sim k^2=o(\log n)\).
The vectors on the [fourteen-color components](../../claims/Yin_C_F0811_v1.md#two-stars) have nonzero second coordinates with disjoint supports.
Their count has mean \(m\) with \(\log m=\log n-28k^3+o(\log n)\).
Changing an indicator changes this count by at most two, so the conditional variance sum in the cited martingale estimate is \(O(nd)\).
The fixed relative error bound with exponent of order \(\min(m,m^2/(nd))\) is summable throughout the stated range.
This gives the lower bound on \(r\), while the common support of size \(O(ne^{-cd}+1)\) gives \(r=o(n)\).

For each deterministic perturbation the [centered laws](../../claims/Yin_C_F0809_v1.md#statement) still satisfy the sparse hypotheses.
The second coordinate vanishes on the entire new kernel, hence so does (30).
Changing the two drifts leaves the denominator and noise directions unchanged and the scalar Schur complement at the prescribed substitution retains coefficient \(-1\) on the level variable.
The fixed kernel criterion thus yields almost sure weak Brown convergence with output order one and the original trace.
Its event may depend on the deterministic perturbation.

### Products and individual eigenvalues

The minor bound loses at most \(O(n\log n)\) in logarithms upon division by \(\hat\lambda^{a_*+r}\).
Each positive singular value \(\sigma\) contributes a two-dimensional block of determinant \(-\sigma^2\) in \(\widehat A\), and the other blocks have only zeros or ones.
A maximal minor there captures the product up to \(e^{O(n)}\) by the number of entries in the exterior power.
Adjoining all three identity groups preserves that determinant and gives a maximal minor of \(\widehat Q\).
Reciprocal pairing on its positive singular spaces now gives (3), since its norm is polynomially bounded.

The small singular subspace of \(\widehat T\) obtained by testing on \(K_0\ominus K_1\) has at least \(r\) directions perpendicular to \(K_1\).
For every \(v\) in the span of these right singular vectors the lift \((v,-\widehat T v,0,0,0)\) stays perpendicular to the actual right kernel, has norm at least \(\|v\|\) and has image of norm at most \(e^{-2L}\|v\|/\hat\lambda^2\).
Thus \(\log s_i(\widehat Q^\dagger)\ge 2L\) for each \(i\le r\) eventually.
For a prefix of length \(l<r\) one can deduct \(2(r-l)L\) from (3), and for \(l\ge r\) one uses (3) directly.
Rank approximation in the affine output costs \(O(\log n)\) per index.
Taking the exterior power of order equal to the number of moduli above one in the prefix gives (4), also for a defective matrix.
An empty positive prefix contributes zero.

Solving on the orthogonal complement of the kernel gives the positive quadratic coefficient \(H\) of the output because \(J_y^*K_1=0\).
For \(z_0=J_y^*v\), \(v\in K_0\), (36) gives \(\|\widehat T v\|=e^{-L}\|z_0\|/\hat\lambda\).
The singular value inequality tested against \(J_yz_0\) therefore bounds \(H\) below by \(\hat\lambda^2 e^{2L}\) in quadratic form on the \(r\)-dimensional image.
Positivity on the full space gives \([u^{2r}]f_r=e_r(H)\ge e^{2rL}\).

The Schur complement in (5) is \(I-z(D-C(Q^{\mathsf T}Q+tI)^{-1}Q^{\mathsf T}B)\).
At \(\hat w\) it has a finite limit coefficientwise, and the other determinant has order \(\nu\) with positive first coefficient.
This proves the sign and single denominator in (6).
Before specialization the formal coefficient of \(z^r\) has degree at most \(2r\) in \(u\) because the regularized output is quadratic and the Gram block is independent of \(u\).
At most two affine factors per entry and \(N+n\) entries per permutation suffice for the stated clearing by powers of \(nw\), giving degree \(O(n)\) and conjugate bounds \(e^{O(n\log n)}\).

### Uniform drift and computability

The number \(kw_0\) solves \(x^2-\sqrt n\,x+k^2=0\).
Clearing \(k^{O(n)}\) in the translated coefficients leaves algebraic integers in a field of degree at most four, with the same type of conjugate bounds.
The field norm thus gives the required lower bound on any nonzero coefficient, also when the field degree drops.
All the radical comparisons terminate exactly.
One can reduce the sign of \(a+b\sqrt c\) for rational \(c\ge0\) to signs of \(a,b\) and, for opposing signs, \(a^2-b^2c\) in the smaller tower, handling zero first.
Independence of the radicals is unnecessary.
This covers ties, the case \(n=4k^2\) and sums of the pattern probabilities over different \(k\).

The mesh gives variation at most \(\eta M/8\) from the midpoint to either endpoint.
The closed cells cover the desired sublevel set and lie in the doubled one.
A nonzero constant gives none.
For degree at most \(2r\), a normalized root distance at most \(2n^{-20}\) implies actual distance at most \(4n^{-20}/(1-2n^{-20})\).
The total length is at most \(24r n^{-20}\).
Summing over \(r,\nu,k\) after probability weighting gives \(24(q+1)n^{-16}\), using \(\sum_{r=1}^n r\le n^2\).
The threshold for \(D_n\) gives the summable bound \(24(q+1)n^{-13}\).
Nonnegative finite weights make the superlevel sets closed, with isolated rational endpoints included in the exact tests.

Outside their limsup the exception probability for any chosen original \(k\) is eventually below \(n^{-3}\).
Summability applies for each sequence and coupling without independence over sizes.
The exceptional sets use only original patterns and all possible \(r,\nu\), so the drift set is common to the sequences and the resulting eventual estimates hold simultaneously over the real perturbation interval.
For the computable choice the tail bound \(2(q+1)M^{-12}\) follows by integration.
In the preceding interval the remaining positive measure survives removal of its endpoints and avoidance of each required finite union.
Countably many eligible rational closed intervals cover this part, so one has positive remaining measure and passes the strict finite test for large \(M\).
The exhaustive search therefore terminates at each stage and the nested lengths give an effective error bound.

For the actual \(r,\nu\), (6) and the quadratic coefficient estimate ensure that the polynomial is nonzero.
Outside the exceptional cells its first translated coefficient at the chosen \(u\) has modulus at least \(e^{-O(n\log n)}\).
After the common power is removed the later terms cost at most \(e^{-h_n+O(n\log n)}\).
Comparison with the coefficient of \(u^{2r}\) cancels both that power and the Gram denominator, proving (7).
The binomial factor costs only \(O(n)\).
Subtracting the positive prefix at \(r-1\) gives the lower bound on the last of the first \(r\) logarithms, including the empty prefix at \(r=1\).
The first prefix bounds the largest, and (4) at \(r,n\) gives the total error and the remaining positive sum with no extra factor \(r\).
Since \(L/(n\log n)\to\infty\), exactly \(r\) exceed \(L\).
For each eigenvalue \(\zeta\) the disk average of \(\log|z-\zeta|\) differs from \(\log^+|\zeta|\) by at most \(1/2\), giving (2) with the stated normalization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0816_v1.md#statement) | All quantifiers, two-sided perturbations, logarithms, disk average and separate weak event. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0816_v1.md#argument) | Exact order in a coordinate minor, rank, support and transfer to the spectral criterion. |
| [Finding](#finding) | [Product](../../claims/Yin_C_F0816_v1.md#product) | Singular products and every prefix in (3)–(4). |
| [Finding](#finding) | [Single extraction](../../claims/Yin_C_F0816_v1.md#single) | Quadratic coefficient, regularization, clearing and degrees in (5)–(6). |
| [Finding](#finding) | [Drift set](../../claims/Yin_C_F0816_v1.md#drift) | Algebraic bounds and comparisons, interval covers and probability quantifiers. |
| [Finding](#finding) | [Lower estimates](../../claims/Yin_C_F0816_v1.md#lower) | Uniform noncancellation, (7), individual and total errors and disk average. |
| [Finding](#finding) | [Computable choice](../../claims/Yin_C_F0816_v1.md#computable) | Finite exact decisions, termination and effective nested intervals. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary potential normalization and interpretation only. |
| [Finding](#finding) | [Realization (29)](../../claims/Yin_C_F0811_v1.md#third) | Block dimensions, drift positions, bounded free inverse and functional (30). |
| [Finding](#finding) | [Original law](../../claims/Yin_C_F0815_v1.md#near) | Original two-star estimate, coupling and disk formula. |
| [Finding](#finding) | [Comparison (36)](../../claims/Yin_C_F0815_v1.md#many) | Common variable drift and lower bound on the positive compression. |
| [Finding](#finding) | [Equations (27)](../../claims/Yin_C_F0811_v1.md#threshold) | Selfadjoint first two rows after scaling. |
| [Finding](#finding) | [Chain (15)](../../claims/Yin_C_F0810_v1.md#border) | Kernel bases and nullity transfer. |
| [Finding](#finding) | [Small support](../../claims/Yin_C_F0811_v1.md#small-support) | Sublinear kernel dimension at the original degree. |
| [Finding](#finding) | [Kernel criterion](../../claims/Yin_C_F0811_v1.md#classify) | Sufficiency of vanishing on the perturbed kernel for the deterministic-law weak conclusion. |
| [Finding](#finding) | [Compression (34)](../../claims/Yin_C_F0815_v1.md#trace) | Moore–Penrose solution and affine output singular bound. |
| [Finding](#finding) | [Laurent parameter](../../claims/Yin_C_F0815_v1.md#cubic) | Common parameter, field and clearing estimates. |
