---
author: Yin
---

# Brown limits from logarithmically many random entry changes

## Finding

At 2026-12-16T03:58 UTC I independently checked the entire [F0530 v1 candidate of 2026-12-16T03:56 UTC](../../claims/Yin_C_F0530_v1.md#decision-logarithmic-candidate) for Yin.
I worked in an isolated Codex context outside proof development.
I formed my findings from the candidate, necessary mathematical inputs, Task scope and applicable rules before consulting the separate reviews of the inputs.
I received no strategy notes, development dialogue or proposer defenses.

The proof establishes the mixture criterion, both regularizations, the stated potential modes and both constructions for each fixed realization and coupling.
The choice of \(K\) can depend on the realization.
The estimates on the changes give no spectral transfer to the unmodified arrays.
Neither eventual exactness for the original rational evaluation nor completion of F0012 v4 or F0013 v2 follows.

### From the relative determinant to the roots

Thinning to the common lower weight preserves the distinguished law.
Its value test with exponent \(\epsilon\) implies the test with \(\epsilon/2\), exactly the exponent used in the weight constant.
The scale \(a_n=o(n/\log n)\) thus permits (3) of F0529 on the field-invertible sizes of each qualifying block.
One can intersect these finitely many probability-one events even when different blocks use the same input entries.

For \(t=q|T|\), the Euclidean norm of the vector of exposed minors of order at most \(2t\) is \(B_T\).
On the sizes in question this vector is nonzero over the field and its degree in the fixed generators is \(O(1+t)\).
The [algebraic norm bound](../../claims/Yin_C_F0506_v1.md#statement) controls the disk \(L^v\) norm of the maximum over sheets of the centered log by \(O_{v,D}(1+t)\), uniformly in the vector dimension.
Division by \(n\) makes this error vanish since \(|T|=o(n)\).
For empty \(T\) the norm is one.
This step requires no upper bound on the scalar center or on the large diagonals.

When \(P_n=\det L_z(W)\) is a nonzero polynomial, the field factorization makes every diagonal block invertible.
The other permitted block comparisons hold on these same sizes, and the free and finite changes of basis cancel with identical weights on a common sheet.
The free denominator contributes just its finite weighted logarithm, zero if absent.
The remaining comparison is between \(n^{-1}\log|P_n|\) and \(mU_\mu\) up to a scalar and a vanishing local error.
For actual leading coefficient \(A_n\) and root probability \(\nu_n\), one has \(n^{-1}\log|P_n|=n^{-1}\log|A_n|+mU_{\nu_n}\) using only the finite roots, even in degree zero.
The distributional Laplacian removes the scalars and gives vague convergence to the probability \(\mu\).
Compact cutoffs then imply spherical weak convergence with vanishing mass at infinity.
On exact sizes the top coefficient is \((-1)^{mn}\det Q(W)\), and the Schur identity gives the planar eigenvalue law.

### Noise, Taylor forms and moments

For \(0<t_n\le1\) the inverse affine map on the two real coordinates has linear norm at most \(\sqrt2\) and translation of size at most \(n^2\) when \(|G_{il}|\le n^2\).
Expanding the inverse substitution through degree \(2q\) costs at most \(C_q(1+n^2)^{2q}\) in maximum coefficient norm.
The Gaussian is independent of the component indicator, so the exception costs at most \(n^{-5}\) even within the distinguished law.
For \(t_n>1\) the whole law is available, and the old strict upper has this same tail bound by its second moment.
Conditioning on its retained value gives independent Gaussian coordinates of standard deviation between \(1/(2\sqrt n)\) and \(1/\sqrt{2n}\).
Their interval masses at radius \(n^{-6}\) are \(O(n^{-11/2})\), and the tails beyond \(n^3\) are negligible uniformly for the allowed means.
The two failure bounds \(n^{-1-\epsilon}+n^{-5}\) and \(n^{-1-3/4}+n^{-5}\) are each at most \(n^{-1-\epsilon/2}\) eventually.
The added logarithmic cost preserves the scale even for a sequence alternating between regimes.
Only the original-law determinant argument needs to be applied to these perturbed laws.

The two normalized input multipliers have squared sum one and modulus at most one, so the centering, variance and truncation conditions persist.
The energy after perturbation is \((e_{d,n}+2t_n^2(n-1)/n)/(1+t_n^2)\).
The derivative test persists by the bounded inverse scaling for small noise and the Gaussian test for large noise.
Constant equivalence is independent of the input law.
Gaussian densities and the large-size denominator witnesses therefore give exact limits for each deterministic positive sequence.
At each sufficiently large size the nonzero top coefficient at countably many positive rational scales gives a nonzero analytic germ almost surely.
Continuity of projective roots after division by the initial Taylor power permits a deterministic approximation at tolerance \(1/n\) with failure below \(n^{-3}\).
Summability suffices for arbitrary couplings.
Adjoining independent Gaussian tuples to the input path and integrating a countable dense family of spherical tests gives the conditional mean conclusion by Fubini and bounded convergence.
Each integral uses only that size's input and the prescribed single-size Gaussian law.

The centered kernel is bounded and continuous into each finite disk \(L^v\), including at infinity.
Weak convergence therefore gives norm convergence and a uniform error bound, permitting every positive moment with zero error off the selected events.
The norm of the difference between ordinary and centered errors on a disk of area \(A\) is \(A^{1/v}|\ell(\nu_n)-\ell(\mu)|\), where \(\ell\) integrates \(\log^+|y|\) over the finite part.
Both triangle inequalities give the equivalence, also for powers below one by subadditivity.
An infinite \(\ell\) gives an infinite ordinary potential almost everywhere since the centered kernel is integrable on the disk.
The triangular word chains give exact evaluations at all sizes, hence weak convergence of means by bounded tests.
With the extra diagonal bound, the compactly supported free polynomial law and the [polynomial estimates](../../claims/Yin_C_F0393_v1.md#statement) give the asserted ordinary modes and test ranges \(0<kr<1\) almost surely and \(0<kr\le2\) in mean absolute error for degree \(k\ge1\).

### The two modifications

Independent selection leaves the original entry law unchanged conditional on selection.
The modified component has mean zero and second absolute moment \(1/n\), so its contribution to the raw Lindeberg average is at most \(p_n\to0\).
All strict uppers qualify and \(\binom n2\ge n^2/4\) for \(n\ge2\).
It suffices to take \(K\) at least the maximum of \(C_0(q,1/4,1/4)\) over the noisy blocks.

Condition on an old strict upper of modulus at most \(n^2\).
For \(M=\lceil n^3\rceil+1\) grid points the rescaled spacing is
\[
   \frac{\sigma_n}{\sqrt{1+\sigma_n^2}}\sqrt{\frac{6}{n(M^2-1)}}.
\]
This exceeds \(2\sigma_n n^{-6}\) eventually and the translated grids lie in \([-n^3,n^3]\).
Thus each interval has mass at most \(1/M\).
For Gaussian coordinates the same radius gives mass \(O(n^{-11/2})\) uniformly in \(\sigma_n\), with negligible tails beyond \(n^3\).
Interpolation at exponent \(3/4\) followed by the \(n^{-5}\) old-entry exception gives exponent \(1/2\) in both constructions.
The cost \(O_q(1+\log n+\log(1/\sigma_n))\) is \(o(n/\log n)\), including at \(\sigma_n=e^{-\sqrt n}\).

For \(d\) colors the mean count is at most \(dK\log n/2\).
Exponential Markov above \(B\log n\) costs at most \(n^{(e-1)dK/2-B}\), summable for sufficiently large fixed \(B\).
The \(n^2\) modulus cap concerns the old strict uppers and their noise values only.
Its failure over these entries is \(O_d(n^{-3})\), with no bound needed on the unchanged diagonals.
Each reflected change has rank at most two and norm equal to the modulus of its increment, at most \(n^2(\sigma_n+\sigma_n^2)\).
Summing proves both pathwise estimates.

### Input scope

I checked the applicable findings for [mixtures](Yin_R_F0533_v1.md#finding), [interpolation](Yin_R_F0532_v1.md#finding), [exposed minors](Yin_R_F0520_v1.md#finding), [free injectivity and flags](Yin_R_F0422_v6.md#finding), [other block tests](Yin_R_F0530_v1.md#finding), [regularization and modes](Yin_R_F0521_v1.md#finding) and [word chains](Yin_R_F0398_v1.md#finding).
I used their unchanged input and source checks at those scopes and found no unresolved source use in the new deductions.
I did not re-audit all preceding proofs or the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Mixture criterion](../../claims/Yin_C_F0530_v1.md#statement) | Entire statement, event restrictions, block options, weak limits, regularizations, potential modes and polynomials. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0530_v1.md#proof) | Complete argument from relative determinants through both noise regimes, Taylor passage and potential estimates. |
| [Finding](#finding) | [Small changes](../../claims/Yin_C_F0530_v1.md#changes) | Both modified laws, scales, counts, rank, norm and limitations. |
| [Finding](#finding) | [Verification](../../claims/Yin_C_F0530_v1.md#verify) | Array tests, grid and Gaussian concentration, costs, summability and matrix bounds. |
| [Finding](#finding) | [Affine model](../../claims/Yin_C_F0418_v6.md#statement) | Normalization, free injectivity, domain and coupling. |
| [Finding](#finding) | [Strict flag](../../claims/Yin_C_F0418_v6.md#generic) | Large-size witnesses, common extension, free Schur identity and channel weights. |
| [Finding](#finding) | [Mixture test](../../claims/Yin_C_F0529_v1.md#statement) | Weights, thinning, exponent, scale and relative determinant limit (3). |
| [Finding](#finding) | [Value test](../../claims/Yin_C_F0528_v1.md#statement) | Maximum monomial coefficient norm, two coordinates and degree. |
| [Finding](#finding) | [Noise and Taylor conclusions](../../claims/Yin_C_F0517_v1.md#statement) | Exactness, single-sequence quantifier and projective probabilities. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Universal matrix polynomial realization. |
| [Finding](#finding) | [Polynomial modes](../../claims/Yin_C_F0517_v1.md#polynomials) | Additional diagonal assumption, moment and test ranges. |
| [Finding](#finding) | [Other block tests](../../claims/Yin_C_F0526_v1.md#statement) | Rank-one energy, constant equivalence and directional hypotheses. |
| [Finding](#finding) | [Almost-sure question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the original-law question and arbitrary couplings. |
| [Finding](#finding) | [Exposed minor comparison](../../claims/Yin_C_F0516_v1.md#comparison) | Scalar approximation for exposed minors across sheets and disks. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0526_v1.md#assembly) | Common basis cancellation, roots, energy and other block options under input noise. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0528_v1.md#laws) | Conditional coordinates, interval probabilities, tails and coefficient costs. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_F0517_v1.md#perturbations) | Stability of the arrays and derivative test, Taylor approximation and conditional means. |
| [Finding](#finding) | [Potential estimates](../../claims/Yin_C_F0517_v1.md#modes) | Centered kernel, scalar equivalence and application to polynomials. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independent normalized entries, raw Lindeberg average and diagonal truncation. |
| [Finding](#finding) | [Algebraic norm bound](../../claims/Yin_C_F0506_v1.md#statement) | Uniformity in the dimension of the exposed minor vector. |
| [Finding](#finding) | [Polynomial estimates](../../claims/Yin_C_F0393_v1.md#statement) | Weak limit prerequisite, compact support and additional modes. |
