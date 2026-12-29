---
author: Yin
---
# Independent review of the common semicircular parent and finite-order capacity estimates

## Finding

At 2026-12-29T14:56 UTC I found that [E8](../../claims/Yin_C_E0008_v1.md#statement) and [E9](../../claims/Yin_C_E0009_v1.md#statement) together satisfy **criterion 1(b)** of the [E0004 contract](../../tasks/Yin_T_E0004_v1.md#contract).
The parent gives both exact reductions required by [F0018 v2](../../tasks/Yin_T_F0018_v2.md#contract) on the full selfadjoint coefficient domain.
Its minimizing matrix gives quantitative control of a genuinely finite-order perturbation, including a strictly better lower logarithmic bound at inverse-square regularization.
I found the full statements and arguments supported, with the positive-scale and comparison-side restrictions below.
This finding makes no lifecycle decision for either Task.

I worked as an isolated review agent for Yin and took no part in developing either proof.
I read the contracts, statements, arguments and requisite mathematics before forming my initial findings, without development dialogue, drafts, strategy records or author defenses.
I then inspected the selected decisions, prior findings and their bindings, checked the source passages and compared the applicable scopes.
The following are the working file identities checked by Git.

| Input | Blob |
| --- | --- |
| Yin_T_E0004_v1 | 706f724dd08118a952e605a0976b6739ed43fd89 |
| Yin_T_F0018_v2 | 2c21fde21c7c17e34a2f70a051ae29098c7177d8 |
| Yin_C_E0008_v1 | 865ab86bfdcc06229bc6bac8ee43af6c988e4371 |
| Yin_C_E0009_v1 | 7ddcb1665efef46faf75f2ea5a9761323114ac68 |
| Kar26, Yin_U001 | f862ca0e03926cb57c81e16d4c6c2fb02ec465fe |
| Yin_C_A2264_v1 | e5fefbb2db8d6f7b3e0ff9b842bd39ecc05fc42c |
| Yin_C_A2261_v1 | 530140cd68417fb6bf3a2f9d2487c6f1e206df5c |
| Yin_C_A2270_v1 | 41d56f4d36bba7f3a827c1128becfa82226b74c6 |

### Admissibility and the two optimizations

I checked [the full calculation in E8](../../claims/Yin_C_E0008_v1.md#argument) also for absent noise, noncommuting coefficients and negative Hilbert–Schmidt eigenvalues of the covariance.
For fixed \(b\), congruence by \(b^{1/2}\) prescribes the square of \(b^{1/2}cb^{1/2}\), hence a unique positive \(c\).
With \(L_c Z=c^{1/2}Zc^{1/2}\), one has \(C_c\pm\eta=L_c(I\pm\Psi)L_c\).
The identity \(P-\Psi(P)=c^{-1}\) makes the conjugated positive map a strict contraction on Hermitian matrices in operator norm.
Every eigenvalue occurs on this real space by selfadjointness and preservation of adjoints.
Conversely \(I-\Psi\succ0\) controls negative eigenvalues as well by the comparison with \(|H|\), since the weights are squared moduli.
Thus the Neumann inverse applied to \(c^{-1}\) has strictly positive first term and positive semidefinite remaining terms.
This gives the whole strict \(c\) domain and the positive metric \(Q\).

The real quadratic operator satisfies \(T_b=L_c M L_c\).
The adjoint map is selfadjoint over the reals and commutes with \(\Psi\).
Cycling the factors in the bounds on \(\operatorname{Re}\operatorname{Tr}D_j^2\) leaves the strictly positive lower bound \(\|c^{-1/2}XP^{-1/2}\|_2^2\) for \(X\ne0\).
The similarity in \(D(X)\) preserves \(\operatorname{Tr} X^2\), and the two \(\Psi\) terms have opposite signs on the Hermitian parts.
This verifies E8 (6) and coercivity in (7).

Neither sign selects a prescribed objective value.
Both signs give the same maximum when announced first because the maximizing \(Y\) can then track \(X_\sigma\).
For a common \(Y\), the minimum is bounded by the arithmetic mean and equality is attained at \(Y=h\) for each \(X\).
The remaining imaginary-part penalty vanishes for exactly one Hermitian \(k\) at each \(h\) because the Sylvester denominators are sums of strictly positive eigenvalues.
This proves the reversed order without any commutation restriction on the trials.
The two response values follow from \((d,h)=(a,Z)\) and \(L_c^{-1}h_0=(C_c+\eta)^{-1}a\), respectively.
Taking determinants of \(cbc=H_b\) accounts for the shared constant, and \(b=b_c\) gives the same regularization on each pair.
In particular neither the determinant being sought nor equality of optimized values enters the construction.

The maximizing \(Y\) at mean sign \(p\) leaves the extra penalty \((1-p^2)Q(k)\) in (7).
Uniform positivity at the endpoints gives continuity, and testing the preceding maximizing \(k\ne0\) gives strict increase in \(|p|\) whenever \(P\) and \(h_0\) fail to commute.
In the commuting case \(Mh_0=d\) makes the penalty irrelevant.
The exchange matrix at \(b=\operatorname{diag}(1,4)\) gives the ordinary-trace responses \(5\) and \(4\), so the distinction between orders is genuine.

For positive \(\varepsilon\), each scalar lower-bound term \(-\log x+\varepsilon^2 x\) is bounded below and diverges at both ends.
Continuity therefore gives a minimizer, and the open \(c\) domain admits all Hermitian variations.
The two inverse derivatives give \(ucu\) and \(\varepsilon^2 b_c c b_c\) in the stationarity equation after division by two.
Hence \(\varepsilon P\) is the positive square root of \(I-h_0^2\) at **every** such minimizer.
This forces commutation there and attains the common lower bound for all the orders.
At zero, testing each fixed pair before taking the infimum justifies the decreasing limit even at \(-\infty\), without passing to a limit of minimizers.

### Spectral normalization and the full matrix response

In the retained Kar26 v1 HTML I checked (1), Proposition 7.1 (62), Proposition 7.3 (66) and Theorem 7.5 (68) against [Kar26 U001](../literature/Kar26/Yin_U001.md#kar26-u001).
I accept the physical equation and positive-parameter theorem at that source unit's faithful tracial scope.
The matrices are Hermitian and the comparison noises are free with variance one.
An empty noise list is also covered by one zero coefficient.
At source scale \(c\), shift zero and \(\varepsilon=\sqrt{s}\), the two normalized half-quadratics give \(W_\varepsilon/m=2F_{0,\varepsilon}-1\).
Thus the common normalized minimum equals \(\varphi\log(S^2+sI)\), counting any atom at zero in the decreasing limit.
Testing a fixed minimizing pair on both sides of \(s\) identifies its slope by differentiation of the bounded spectral integrand.
Taking the normalized trace of E8 (8) gives \(s\operatorname{tr}_m(P^2)\le1\), where \(\operatorname{tr}_m P^2=\operatorname{tr}_m(b+b\eta(b))\).
Under E8 (5) this gives \(sF'(s)\le\sqrt{s/\gamma}\), with the indicated sufficient coefficient test following from the trace inequality for Hermitian squares.

For [E9 (6)](../../claims/Yin_C_E0009_v1.md#the-capacity-test-and-nonnormal-shifts) the scalar derivative alone would give only a trace.
At every minimizing pair, commutation and E8 (8) give unitarity of \(c^{1/2}(u+i\varepsilon b)c^{1/2}\).
The resulting inverse equation has precisely the opposite resolvent convention from Kar26 (1), with positive imaginary part for both candidate and physical solution.
For each solution \(H\), multiplying the imaginary-part equation on both possible sides gives the two expressions for \(V_H\) in E9.
The row and column Gram operators in the difference equation are each \(I\) minus the congruence of \(\varepsilon HH^*\) or \(\varepsilon H^*H\) by \(V_H^{-1/2}\).
The subtracted matrices are strictly positive in finite dimension.
The block norm bound thus forces zero difference, and division of the physical imaginary part by \(\varepsilon\) proves equality of the matrices.
This uses no uniform stability hypothesis as \(\varepsilon\) tends to zero.

### Comparison at positive regularization

I checked [E9's argument](../../claims/Yin_C_E0009_v1.md#argument) first at the level of conditional expectations.
The centered expansion reduces every term except the alternating centered word to fewer letters after absorbing the base.
This gives equality through \(2L\), including in matrix entries.
The counts are \(2kj\le2L\) for the Gram power and \(j\le2L\) for a positive affine sum.
Thus \(j<n\) includes exactly the required polynomial degrees, in particular \(n=L+1\) for an affine square and \(n=2L+1\) for a positive affine sum.

At \(-s\) the Chebyshev argument is \(\cosh(2x_s/n)\), so the division is exact.
The residual bound \(1/\cosh(2x_s)\) gives both order inequalities through the same expected polynomial, with quotient \(\coth^2 x_s\).
Only the order on the base is needed.
The expected log difference vanishes at infinity after canceling \(\log s\).
Integrating the negative resolvent difference therefore puts the \(\sinh^{-2}\) weight on the lower side and the \(\cosh^{-2}\) weight on the upper side.
The \(1/v\) norm bound and decay of the weights justify integration at infinity.

For \(x\ge1\), \(dv/\delta\le 2x e^{2x/n}dx\) follows from \(\sinh t\le te^t\) and \(\sinh(1/n)\ge1/n\).
With \(n\ge2\) either weight gives a tail bounded by \(C(1+x)e^{-x}\) after this substitution.
Below \(\delta\), monotonicity of \(v/(t+v)\) controls both responses times \(v\) by \(\coth^2(1)\Lambda\).
Integrating \(dv/v\) gives the claimed logarithm without a small-scale assumption on the perturbation.
For the stronger estimate the transformed measure is bounded by \(2RD_0\cosh(x/n)dx/n\).
The positive integral is at most \(\pi RD_0/n\) because \(\int_0^\infty\operatorname{sech}x\,dx=\pi/2\).
Above resolution both weights now give exponent \(2-1/n\), and \(\Lambda\le D_0R\sinh(1)/n\) suffices below it.
Thus one free optimization at \(\delta\) gives (4) at all positive shifts, including when a uniform \(D_0\) is unavailable.

For a positive two-term sum, [C2264 (2)](../../claims/Yin_C_A2264_v1.md#two-measurements) concerns the shift-dependent centered product there.
Its error in normalized trace is \(O(1/\lfloor L/2\rfloor)\) for \(L\ge2\).
Adding this to (5) at \(x_\delta=1\) gives precisely the stated near-unit integral estimate.
In particular its radius index \(\lfloor L/2\rfloor\) and the polynomial order \(2L+1\) play different roles.

### Complex shifts

The squared Hermitian dilation has two diagonal blocks with equal scalar laws by trace cyclicity and compact support.
The normalized log in size \(2m\) is twice the regularized potential, and the two diagonal blocks \(x,y\) of the physical response have equal normalized traces.
For each noise pair the off-diagonal covariance terms cancel.
The normalized contribution after testing by \(b_s\) is \(2\operatorname{tr}_m(xD_j yD_j^*)\) by cycling the second diagonal term.
Summing gives at least \(\gamma(\operatorname{tr}_{2m}b_s)^2\) by (7), with the other noises giving nonnegative traces of squares.
This suffices at the minimizing pair for every shift and positive scale.
It does not assume coercivity on all positive block matrices.

Integration of \(1/\sqrt{\gamma v}\) from zero costs \(2\sqrt{s/\gamma}\) on the free log and ensures finiteness of the limiting potential.
With the factor \(1/2\), (5) gives (8) uniformly for the chosen compact set.
The Brown test uses the distributional Laplacian with factor \(1/(2\pi)\), as in [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) for a bounded operator in a faithful finite tracial algebra.
I checked the scalar circular example by \(y^2+\varepsilon y=1\), so its regularization error is asymptotic to \(\sqrt s\).
This witnesses the order of the comparison with the limiting potential.
For the matrix units, summation in (7) gives \(\operatorname{tr}_m(y)I\) exactly.

### Sharpness, the quantitative gain and the exclusions

For the two symmetries every centered letter is a multiple of that symmetry.
Odd alternating products are off-diagonal and even products through length \(2L\) test the first \(n-1\) nonconstant circle moments.
On the two sets of roots the residual signs are opposite, giving the ratio \((1+\rho)/(1-\rho)=\coth^2(x_s)\) between perturbations of the same comparison.
The Haar comparison itself need not attain either constant.
Factoring the shifted square on the circle and taking the product over the \(n\) roots yields \(2\log|1-\xi e^{-2x_s}|/n\).
Differentiating the free logarithm gives \(1/\sqrt{s(R^2+s)}\).
This checks the sign, the zero mass \(1/n\) in the plus model, and the three error regimes.
The equal-weight direct sum over \(\mathbb C^2\) preserves the scalar joint law and both base-valued single-color laws upon interchange but reverses the two distinct conditional responses.
Thus the conditional result distinguishes data lost by scalar moment compression and by retaining only individual color laws.

I also checked the example with genuine semicircular marginals.
Within a reduced color block the old letters between consecutive new reflections cannot repeat adjacently.
Across blocks consecutive new reflections of the same type span an odd number of alternating color blocks, at most \(2n-1\) even in the alternating test of length \(2n\).
The intervening old string is nonempty and shorter than the dihedral relation.
Different new types already belong to distinct free factors.
Thus no new letter can disappear.
Among strictly alternating color tests, words using only the old reflections have zero trace through \(2n-1\) and give precisely two surviving words in degree \(2n\).
The Haar product \(u_iv_i\) gives the continuous arcsine law on taking its real part, and all its powers paired with \(u_i\) have trace zero.
Consequently the sign is balanced conditionally on that real part, giving the stated semicircular law by the quantile map.
Separate normality extends the group calculation, including its coefficient functional at \(u_i\).
Every nonalternating term in the expansion of \((X_1+X_2)^{2n}\) combines adjacent letters of one color and agrees with the free comparison by the shorter tests.
The excess \(2b^{2n}>0\) therefore occurs in the first unmatched even moment, hence in the convergent large-shift logarithm series.
The conclusion applies also to the subalgebras generated by the \(X_i\), with polynomial generators.

For two colors each standard semicircular input is \(U+U^*\) with \(U\) as in E9, using faithfulness for the norm bound.
In [C2264 (3)](../../claims/Yin_C_A2264_v1.md#unitary-letters) this gives \(k=1\), fixed \(K\) at fixed format and the same coefficient norm bound.
For input dimension \(d\) its summed-trace difference is multiplied by \(2/d\) to obtain the normalized log difference.
At \(s\asymp L^{-2}\) with fixed \(R>0\), the logarithm in that lower error has argument of order \(L^5\).
E9 (5) instead gives \(O(1/L)\) with bounded \(D_0\), since \(\delta/s\) stays bounded.
At \(s=L^{-1}\) the error is \(O(e^{-c\sqrt L}/L)\) with fixed positive \(R\).
The gain pertains to a concrete class where the free response bound is proved from the parent, including positive definite noise and the paired nonnormal case.
No assumption of bounded density or injectivity enters on the perturbed side.
The older one-sided scalar comparison in C1736 requires control on both laws for its two-sided conclusion.
C2240 (1) compares different regularizations, while E9 (2)–(5) compare at the same shift.
The quantitative comparison here is with the stated C2264 bound, without a priority claim.

I checked the following boundaries of the contract.

* For \(k\) comparable to \(L\) the matched degree can stay bounded or vanish.
  C2261's recovery words for two independent commuting marks cannot commute in the free group, since the free action on the common translation axis would give a cyclic image.
  Their commutator is therefore of infinite order before evaluation, making its difference from the identity injective, whereas the evaluated difference vanishes.
  The integer jump and the general \(1/L\) rank window both remain possible.
* With \(p=1/2\), C2270 gives \(\beta\asymp 2^{-L/2}\) on \(D_L\), zero in the free comparison and a logarithmic separation at least \(\log 2\) despite injectivity.
  The comparison in E9 allows order-one loss already at an exponential shift, and the lower bound deteriorates further at the doubly exponential scale.
  This check uses the unconditional measurable construction only.
* A free-side derivative bounded by \(D_0/\sqrt v\) integrates at zero.
  The divergent logarithms in C1114, C2179 and C2209 cannot themselves have this bound.
  There is no conclusion about unregularized loss for those perturbations.
  Spectral calculus selects the full kernel \(I-T^\dagger T\) in the strong limit of \(s(T^*T+sI)^{-1}\).
  A proper central cut in L168 changes its trace and cannot replace it.
* The construction passes through two distinct partial optimizations and conditional moment matching.
  It avoids free scalar \(S\)-transforms, a subordination reduction to a single input as in L169, and class-\(\mathcal X\) quotients.
  Resolving the common-parent problem and improving the positive-scale estimate do not entail any of the stronger algebraic conclusions that would trigger the strict torsion-free and finite-support discrimination requirement.
  No \(o(1/L)\) rank bound, improvement in fractional rank complexity or uniform perturbed omitted-zero estimate is asserted.

Thus the two required parts of 1(b) hold together.
The rational-tier alternative, arithmetic lower bounds and impossibility alternatives are outside this conclusion.

### Scope of reused evidence

I checked the two new arguments directly.
[The earlier E8 review](Yin_R_E0008_v1.md#finding) used blob 83216497c6a98d1883504c42396edc2bfa82bb16.
Git comparison with the E8 blob above shows only a changed decision selection and an appended decision.
I reuse its source comparisons, including the attribution to Kar26 v2 Appendix C and Yin26, at their recorded scope.
It did not check the perturbation result.
For C2264 I checked the centered product, Brown localization and letter comparison against [R2231](Yin_R_A2231_v1.md#finding).
For the two countermodel interfaces I checked the recovery section against [R2228](Yin_R_A2228_v1.md#finding) and the direct-bit construction against [R2239](Yin_R_A2239_v1.md#finding).
Their independent findings bind the same fixed statements and arguments selected in those three proved decisions.
I reuse the underlying proofs at those scopes without extending any old verdict to E9.
The Chebyshev and integration passages in C2087 and C1736 identify methods rederived in E9.
I found the source identifications sufficient for the uses here.
I did not re-audit the entire external papers or the upstream group constructions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [E0004 contract](../../tasks/Yin_T_E0004_v1.md#contract) | Entire contract, completion by 1(b), sharpness, countermodels, exclusions and limits of the alternatives. |
| [Finding](#finding) | [F0018 contract](../../tasks/Yin_T_F0018_v2.md#contract) | Entire positive alternative, admissibility, full selfadjoint domain, both orders, global proof and limits. |
| [Finding](#finding) | [E9 proposal](../../claims/Yin_C_E0009_v1.md#decision-initial) | Fixed proposal and all five declared inputs. |
| [Finding](#finding) | [E9 statement](../../claims/Yin_C_E0009_v1.md#statement) | All of (1)–(8), conditional and scalar comparisons, sharpness, examples, comparison with previous bounds and restrictions. |
| [Finding](#finding) | [E9 argument](../../claims/Yin_C_E0009_v1.md#argument) | Whole proof including the polynomial degree, integration, matrix contraction, nonnormal dilation and finite-order semicircular construction. |
| [Finding](#finding) | [E8 decision](../../claims/Yin_C_E0008_v1.md#decision-reviewed-adjoint-choice) | Selected parent, every minimizing pair, stationarity, value and response as used in E9. |
| [Finding](#finding) | [E8 statement](../../claims/Yin_C_E0008_v1.md#statement) | Full action and trial domains, both orders, mixed signs, common minima, spectral identity, derivative and estimate. |
| [Finding](#finding) | [E8 argument](../../claims/Yin_C_E0008_v1.md#argument) | Entire finite-dimensional proof, regularization limits and application of the positive-parameter source formula. |
| [Finding](#finding) | [Kar26 U001](../literature/Kar26/Yin_U001.md#kar26-u001) | Accepted v1 Theorem 7.5 at positive parameter, with the strict cone, normalization and first variation of Propositions 7.1 and 7.3. |
| [Finding](#finding) | [Kar26 physical equation](../literature/Kar26/Yin_U001.md#faithful-setting) | Accepted v1 (1) for the comparison resolvent with sign reversed and arbitrary Hermitian noise. |
| [Finding](#finding) | [C2264](../../claims/Yin_C_A2264_v1.md#decision-reviewed-local-logarithms) | Normalized two-measurement Brown localization (2) and the unitary-letter estimate (3) at both tested scales. |
| [Finding](#finding) | [C2261](../../claims/Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Short power tests, word recovery (2) and preservation of the subgroup law for the commutator test. |
| [Finding](#finding) | [C2270](../../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales) | Unconditional measurable bit with both kernels trivial, logarithmic gap and depth of the obstruction. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and distributional normalization for the bounded free comparison. |
| [Finding](#finding) | [C2263](../../claims/Yin_C_A2263_v1.md#statement) | Finite-order assumptions and the general rank comparison as a boundary. |
| [Finding](#finding) | [C2087](../../claims/Yin_C_A2087_v1.md#argument) | Chebyshev quotient after (13) as method attribution. |
| [Finding](#finding) | [C1736](../../claims/Yin_C_A1736_v1.md#polynomial-estimates-for-the-resolvent) | Resolvent integration and scope of the earlier scalar estimate. |
| [Finding](#finding) | [C2240](../../claims/Yin_C_A2240_v1.md#shifts) | Earlier comparison at different shifts as context for the same-shift estimate. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Divergent logarithm in the exponent-two family as an exclusion. |
| [Finding](#finding) | [C2179](../../claims/Yin_C_A2179_v1.md#statement) | Divergent logarithms for arbitrary primes as an exclusion. |
| [Finding](#finding) | [C2209](../../claims/Yin_C_A2209_v1.md#statement) | Divergence for the difference from an infinite-order unitary. |
| [Finding](#finding) | [L168](../../ledger/Yin_L_A0168_v1.md#subprojection-inheritance) | Proper central cut in Proposition 3 versus the actual kernel. |
| [Finding](#finding) | [C2260](../../claims/Yin_C_A2260_v1.md#statement) | Scalar compression mechanism in the exclusion. |
| [Finding](#finding) | [L169](../../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) | Subordination mechanism in the exclusion. |
| [Finding](#finding) | [C1359](../../claims/Yin_C_A1359_v2.md#statement) | Class of target groups in the quotient exclusion. |
| [Finding](#finding) | [Kar26 v2](../literature/Kar26/Yin_U001.md#v2-edition-comparison) | Provenance of the Sylvester trial and positivity calculation, with R8. |
| [Finding](#finding) | [Yin26](../literature/Kar26/Yin_U001.md#yin26-comparison) | Provenance and normalized objective comparisons, with R8. |
| [Finding](#finding) | [R8](Yin_R_E0008_v1.md#finding) | Independent earlier E8 coverage and source comparisons, excluding E9. |
| [Finding](#finding) | [R2231](Yin_R_A2231_v1.md#finding) | Independent coverage of the C2264 estimates and their input interfaces. |
| [Finding](#finding) | [R2228](Yin_R_A2228_v1.md#finding) | Independent coverage of the C2261 construction and recovery used here. |
| [Finding](#finding) | [R2239](Yin_R_A2239_v1.md#finding) | Independent coverage of the bounded measurable C2270 example and scales. |
