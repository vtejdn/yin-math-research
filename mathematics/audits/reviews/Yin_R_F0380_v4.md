---
author: Yin
---

# Review of the large-entry comparison and the original negative-index bound

<a id="raw-restoration-depth-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T18:40 UTC a separately assigned agent acting for Yin checked the [fixed fourth version](../../claims/Yin_C_F0373_v4.md#statement) and its necessary fixed dependencies.
The reviewer developed a different polynomial problem and had no substantive context from this version's development.
The review used its written proof and direct inputs without the working draft, development dialogue, author explanations or prior findings on this version.
The proof establishes the stated one-sided truncation comparison, negative-index estimate and localization of the ordinary deficit.

The raw symmetric magnitude law has second moment \(\zeta(2)/\zeta(4)\), so the normalization \(\pi/\sqrt{15}\) has the claimed variance-one effect.
The zero-diagonal first input and the complete symmetric sign inputs in \(Y,Z\) match the exact algebraic exclusion.
The proof of that exclusion permits any deterministic zero replacements in the first array: with its common scale put equal to zero the matrix is \(2ZYZ\), real symmetric, and the polynomial determinant at \(i\) is nonzero.
The true transcendental scale cannot be a root of this nonzero algebraic-coefficient polynomial.
All intermediate ordinary logarithms in the restoration are therefore finite.

For one signed flagged entry \(t\), the reflected direction \(H\) has rank two.
The changed columns of \(AB-i\) lie in \(\operatorname{ran}H+\operatorname{ran}(A_0H)+\operatorname{ran}(A_0YH)\), even in the term of degree two.
The row-reduction argument bounds the scalar degree by twelve without using the norms of the other entries.
When the normalized ratio before taking logarithms is less than \(N^{-48}\), one root must have relative distance below \(N^{-4}\); a constant polynomial gives no failure.
For \(T\ge1\) the exceedance probability is comparable to \(T^{-3}\), including nonintegral thresholds.
In an occupied relative disk of radius \(\delta |z|\), the possible integers satisfy \(|z|\ge T/(1+\delta)\), their number is at most \(2\delta|z|+2\), and their conditional atom sizes are at most \(CT^3 |z|^{-4}\).
The resulting bound is uniform over all roots of the history-dependent polynomial.
The lexicographic flagged-edge order depends on the masks, and leaves each unobserved signed magnitude under its original conditional tail law.
Charge the at most twelve roots per step and take expectation of the conditional union bound; \(\mathbb EJ_T\le CN^2T^{-3}\) gives (1).
This controls downward increments and makes no reverse comparison.

At \(T=b\sqrt N\) the contribution of the \(T^{-1}\) term to the exceptional probability is \(O(b^{-4})\), while \(\mathbb EJ_T\log N/N=O(N^{-1/2}b^{-3}\log N)\).
With \(b=\log^2(N+2)\) these Markov and exceptional probabilities sum along all dyadics, including \(\sum_j(\log(2^j+2))^{-8}<\infty\).
In the dyadic norm claim, a row of normalized magnitudes below one has squared sum at most \(C\log N\) outside a row-union failure of order \(N^{-2}\) with a large enough constant.
The signed matrix moment bound conditional on magnitudes has variance parameter equal to the largest such row sum, giving the logarithmic operator-norm bound with a polynomially small failure by the order-\(\log N\) trace moment.
Among normalized magnitudes above one, a star of three edges costs \(O(N^{-1/2})\) after summing over vertices and triples.
Their maximum retained magnitude is \(O(b)\); outside that star event the maximum absolute row sum is \(O(b)\).
These probabilities are summable on the dyadics under every coupling.
The full integer model and its triangular truncated comparison have distinct one-size laws.

For the original negative index the smooth test majorizes \(\mathbf 1_{(-\infty,-2)}\).
Deleting each raw edge above \(T\) costs at most two ranks and the normalized expectation cost is \(O(NT^{-3})\).
The symmetric truncated law has zero first and third moments, variance mismatch \(O(T^{-1})\) against the normalized GOE off-diagonal law, and fourth moment \(O(T)\) by summing the integer masses.
The normalized trace derivative in one rank-two Hermitian direction is \(N^{-3/2}\operatorname{Tr}(D f'_\delta)\).
Each further derivative of the Fourier-integrated unitary costs \(O(|\xi|/\sqrt N)\), and \(\|D\|_1\le2\), giving the asserted \(N^{-1-j/2}\delta^{-j}\) through \(j=4\).
Entrywise Taylor comparison about the common independent background thus produces exactly the stated orders, with the \(N\) zero diagonals compared against raw GOE variance two.
For \(T=N^{7/18},\delta=N^{-1/9}\), the exponents in \(NT^{-3}, T^{-1}\delta^{-2}\), and \((T/N)\delta^{-4}\) are all \(-1/6\); the diagonal \(N^{-1}\delta^{-2}\) and its fourth-order contribution are smaller.

The GOE transform estimate in the cited fixed second version uses the expected quadratic-equation residual \(O(1/(N\eta^2))\) and the imaginary separation at least \(\eta\) from the other semicircle root, uniformly in the real energy.
At \(\eta=N^{-1/6},R=N^{1/12}\), the integrated comparison error is \(O(N^{-5/12})\) and the far-left second-moment bound is \(O(N^{-1/6})\).
The smoothing interval includes both neighboring \(\eta\)-windows of every counted eigenvalue between \(-R\) and \(-2+\delta\).
The semicircle contribution within \(4\delta\) of its left edge is \(O(\delta^{3/2})\); beyond that interval the integral of the Lorentz kernel costs \(O(\eta/s)\) against the edge density \(O(\sqrt s)\).
This proves (2) for the unmodified matrix.

At the spectral point \(i\), cyclic factorization yields \(|\det(AB-i)|=|\det(C-iJ)|\), also for a singular finite \(2+X\).
Every singular value of \(C-iI\) is at least one, and its difference from \(C-iJ\) has rank \(r\).
Thus at most \(r\) singular values of the original \(C-iJ\) contribute to the negative logarithm below \(N^{-3}\).
Capping their contributions at the nonnegative depth \(b_N=N^{1/6-\varepsilon}\) costs at most \(b_Nr/N\), with expectation \(O(N^{-\varepsilon})\).
Markov gives convergence in probability over all dimensions and almost sure convergence along all dyadics under every coupling.
Similarly the rank discrepancy for the clipped logarithm is at most \((K+3)r\log N/N\) on the polynomial norm guard; the finite second moments give summable failures of that guard.
The comparison determinant has the required almost-sure free logarithmic limit because \(2+s_x\) is positive and injective by the semicircle law.
Reinstating the original lower tail with its negative sign in the normalized log shows that \(u(i)-U_N\) equals the remaining excess plus an error tending to zero in the two claimed senses.
The estimates supply no bound for that remaining excess and no equality of the ordinary limsup at \(i\).

The exact algebraic exclusion, GOE transform argument, variance-dependent sign moment bound and Hermitian comparison were inspected at the versions and interfaces below.
The smooth-test Taylor estimates, conditional root probabilities, probability sums and rank accounting were checked directly.
The review uses the established finite-variance spectral law within the prior Hermitian comparison and does not re-audit its external literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Exact claim](../../claims/Yin_C_F0373_v4.md#statement) | Original scale and laws, all-size probabilities, dyadic coupling conclusion, one-sided comparison and unresolved deep excess. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Whole argument](../../claims/Yin_C_F0373_v4.md#argument) | Entry restoration, original negative-index bound, loss-depth truncation and the ordinary deficit. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Restoring integer entries](../../claims/Yin_C_F0373_v4.md#raw-tail-restore) | Reflected rank, scalar degree, relative root disks, exposure order, tail masses, threshold choices and truncated norm. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Edge and loss depth](../../claims/Yin_C_F0373_v4.md#power-edge) | Smooth derivatives, normalized moment comparison, GOE smoothing exponents, original low-index mass and dyadic Markov estimates. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Ordinary deficit](../../claims/Yin_C_F0373_v4.md#ordinary-deficit) | Singular counts and rank comparison of lower-clipped logs with the Hermitian reference. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Exact finite exclusion](../../claims/Yin_C_F0373_v1.md#exact) | All intermediate integer configurations, including added zeros and the nonreal algebraic shift. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Norm and degree inputs](../../claims/Yin_C_F0373_v2.md#thin-mask) | Small-entry signed norm and maximum degree of the large entries. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Sign moment estimate](../../claims/Yin_C_F0356_v1.md#negative-sites) | Conditional trace moment for signed Hermitian coefficients with bounded sum of squares. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [GOE transform comparison](../../claims/Yin_C_F0373_v2.md#edge-count) | Uniform in the real energy under the stated GOE normalization. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Finite determinant identity](../../claims/Yin_C_F0358_v3.md#argument) | Cycling through \(S,J,C\) with the full physical determinant normalization. |
| [Raw restoration and depth](#raw-restoration-depth-whole-proof) | [Hermitian potential](../../claims/Yin_C_F0358_v3.md#comparison) | Almost-sure reference log at \(i\), using positivity and injectivity of \(2+s_x\). |
