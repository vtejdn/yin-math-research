---
author: Yin
---

# Coarse positive-bulk resolvents with a moment above two

<a id="statement"></a>
## Sampling the restored edges at variable heights

Use the Hermitian [physical Wigner pencil and isolated invertible boundary root](Yin_C_F0374_v2.md#statement) for a fixed real energy \(E\).
Assume \(\Im M_0>0\) as in the [positive-bulk theorem](Yin_C_F0374_v3.md#statement).
Let the finitely many original centered strict upper colors have a common finite absolute moment of some order \(s>2\), with unit complex variance; each real diagonal has a finite second moment and is centered.
Real and imaginary parts of a single upper coordinate may be dependent.
Fix \(0<\delta<1\) with \((4-s)/2<\delta\).
There are a deterministic decreasing \(\epsilon_M\to0\) and a constant \(K\) such that, when only the raw diagonal coordinates above \(\epsilon_M\sqrt M\) are set to zero, with failure \(O_D(M^{-D})\) for each fixed \(D>0\),
\[
    \sup_{M^{-1+\delta}\le\eta\le2}\max_{i,j}
       \big\|\big((H_M-(E+i\eta)I)^{-1}\big)_{ij}\big\|\le K .
\]
This also holds for the zero-diagonal-noise model.
For the original diagonal the failure tends to zero and is dyadically summable under any cross-size coupling.
The estimate permits a deterministic physical drift differing from its fixed limit by \(o(1)\), in the same fixed channel dimension and with the hypotheses on that limit.
It is a coarse physical local bound. No determinant comparison or individual physical eigenvalue floor is asserted.

If \(s\ge4\), choose instead a fixed \(s'<4\) sufficiently close to four that \((4-s')/2<\delta\) and apply the result at \(s'\); thus it suffices to write \(2<s<4\).
The proof uses the existing bounded base and unbounded sparse restoration, with a different sampling estimate at the actual endpoint density.

<a id="argument"></a>
<a id="selectors"></a>
## Norm moments for random site restrictions

For even \(q\ge C\log M\), let \(H_i\ge0\), \(\max_i\|H_i\|\le L\), \(\|\sum H_i\|\le V\), acting in dimension \(O(M)\).
For independent Bernoulli selectors \(\epsilon_i\) of mean \(p\), \(S=\sum\epsilon_iH_i\) satisfies
\[
  \big\|\|S\|\big\|_{L^q}\le C(pV+qL).
\]
Indeed symmetrize with independent copies \(\epsilon'_i\), then insert independent fair signs on the differences.
The [matrix sign moment estimate](Yin_C_F0356_v1.md#negative-sites) gives, conditional on both selector lists, the norm moment bound \(C\sqrt q\|\sum_i(\epsilon_i-\epsilon'_i)^2H_i^2\|^{1/2}\) (the dimension factor to power \(1/q\) is bounded).
Since \(H_i^2\le L H_i\), the variance term is at most \(L\|S+S'\|\), with \(S'\) the copy.
If \(x=\|\|S\|\|_{L^q}\), Jensen and Minkowski now give \(x\le pV+C\sqrt{q L x}\), proving the estimate.
This statement also applies to scalar row squared lengths and to a site selector that keeps its whole fixed channel block.

<a id="compression"></a>
## Restriction on both sides of the actual block matrix

Consider a deterministic block matrix \(A\) of zero diagonal blocks, operator norm at most \(C/\eta\), row and column sums of squared block norms at most \(C/\eta\), and maximum block norm \(\mu\).
For a Bernoulli site projection \(P\) of density \(p\) one has
\[
 \big\|\|PAP\|\big\|_{L^q}
    \le C\big(p/\eta+\sqrt{pq/\eta}+q\mu\big).                    \tag{5}
\]
To see this take a random fair partition independent of everything into \(B,C\).
The identity \(PAP=4\mathbb E_{B,C}P_B P A P P_C\) holds since the diagonal blocks vanish.
For each fixed partition the two site projections on opposite sides have independent draws, so it suffices by Jensen to estimate their rectangular mask.
For the selected columns \(P_C P\), use the selector estimate on \(A_{.j}A_{.j}^*\) to bound the \(L^q\)-norm of \(\|AP_C P\|^2\) by \(C(p/\eta^2+q/\eta)\).
For each row, apply the scalar selector estimate to its squared block norms; the \(L^q\)-norm of the largest selected row squared length is at most \(C(p/\eta+q\mu^2)\), since the factor \(M^{1/q}\) is bounded.
Conditional on these columns, apply the selector estimate to the row-block Gram matrices, with operator bound the largest row squared length and sum bound \(\|AP_C P\|^2\).
A second expectation and the preceding two estimates give \(C(p^2/\eta^2+pq/\eta+q^2\mu^2)\) for the \(L^q\)-norm of the squared rectangular norm.
This proves (5), even for nonselfadjoint matrices.

<a id="base"></a>
## Conditioning the base before sampling the endpoint locations

Use the [independent base and flag experiment](Yin_C_F0374_v3.md#argument) now with \(T=\sqrt M/\log^5(M+3)\) and uncensored true tails.
Use the native diagonals after the slow second-moment cutoff, or keep zero diagonal noise, independently of base entries and flags.
With \(\gamma_0=(4-s)/2\), the \(s\)-moment gives \(\rho_c\le C M^{-2+\gamma_0}\log^{5s}M\).
Normalize all input entries by \(\sqrt M\).
The bounded conditional raw base has centered variance tending to one and raw mean \(O(T^{1-s})\).
In the [row and root bootstrap](Yin_C_F0374_v1.md#continuation), the normalized row mean times the deterministic centered row bound divided by \(\eta\) is \(O(M^{\gamma_0-\delta}\log^{C_s}M)=o(1)\).
The linear mean error is smaller by a power.
Thus on the polynomial mesh, for any fixed \(D\), the physical base blocks are bounded, the near-zero-height base diagonals have \(\Im G_{ii}\ge cI\), and off-diagonal blocks are bounded by
\(\mu=O_D(\sqrt{\log M/(M\eta)}+\log^{-4}M)+O(M^{-c'}\log^{C_s}M)\).
This is \(o_D(1/\log M)\) uniformly over the stated small heights; above a fixed positive height the deterministic resolvent bound suffices.
Indeed the entrywise linear row estimate has the displayed first two terms when its moment order is \(C_D\log M\); deletion bounds its minor and the uniform front diagonal factor as in the bootstrap.
The normalized mean contribution to the linear form is \(O(T^{1-s}/\eta)\) at the lowest height, with negative exponent since \(\delta>\gamma_0\).
The initial and subsequent deterministic diagonal shift by \(o(1)\), if present, only adds \(o(1)\) to the diagonal Schur residual.

<a id="sampled"></a>
## Uniform flagged endpoints and the restored physical inverse

Conditional on the full base, the number of flag endpoints is at most \(M^\gamma\) with arbitrary polynomial failure for fixed \(\gamma_0<\gamma<\delta\), by the Bernoulli factorial bound.
Their actual set, conditional on its cardinality, is uniform across vertex subsets by simultaneous permutation invariance of all fixed-color edge flags, and independent of the base; this uses identical edge laws within each color.
Take \(p=2M^{\gamma-1}\).
A Bernoulli set of this density contains at least \(M^\gamma\) sites except with exponentially small probability on that scale.
Conditional on this count, a uniformly selected subset of any smaller fixed cardinality has the desired uniform law.
Operator norms of principal compressions and the selected squared row and column lengths are nondecreasing under inclusion, so the high-probability bounds for Bernoulli sampling pass to the true set \(S\) of flags without conditioning the base on the restored matrix.
For \(A=G-\operatorname{diag}(G_{ii})\) the resolvent operator bound and Ward's identity give the hypotheses above, including both row and column square sums.
Take \(q=C_D\log M\), so \(p/\eta=O(M^{\gamma-\delta})\) and (5) tends to zero.
Markov at a fixed multiple of this moment yields \(O_D(M^{-D})\) failure, simultaneously on the mesh after increasing \(C_D\).
Thus the off-diagonal compression has norm \(o(1)\); the individual maps to and from \(S\) are bounded uniformly by the scalar row sampling estimate above with the diagonal block separately allowed.
The positive imaginary-part lower bound on the base diagonals yields \(\Im G_{SS}\ge(c/2)I\).
The [exact range inverse identity](Yin_C_F0374_v3.md#restore) now restores the true arbitrarily large edges, with no bound needed on their singular values.
This correction is taken on the same samples as the original uncensored upper coordinates.

For the uniform conclusion above the fixed small height \(\eta_0\) use the deterministic resolvent bound \(1/\eta_0\).
At smaller heights, the formula for a restored block subtracts \(G_{iS}J(V_1^{-1}+J^*G_{SS}J)^{-1}J^*G_{Sj}\) from the bounded base block.
Here \(J\) includes the range of the Hermitian perturbation and \(V_1\) is its invertible restriction, regardless of its magnitude.
The middle inverse has norm at most \(2/c\) by the strictly positive imaginary part of the denominator.
Increasing the moment order for an assigned failure power gives \(o(1)\) off-diagonal compression and bounded selected rows with the same eventual fixed deterministic bounds for each \(D\).
The \(\eta\)-grid of spacing \(M^{-4}\) extends to the whole interval by the deterministic resolvent derivative bound \(\eta^{-2}\).
Finally select the [slow raw diagonal cutoff](Yin_C_F0374_v2.md#replacement) for the finitely many diagonal laws from the second moment.
The cost of ever changing a diagonal at size \(M\) tends to zero and is summable at \(M=2^j\).
No original strict upper entries are discarded in this last step.

## Current assessment
[Selected decision](#decision-coarse-bulk-reviewed)

## Assessment history

### Decision coarse-bulk-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:37 |
| status | open |
| reason | A two-sided random site restriction at the actual density of large upper endpoints gives a candidate positive-bulk bound whenever the mesoscopic exponent exceeds the tail-count exponent. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coarse moment bound](#statement) | Fixed positive and isolated physical boundary, original \(s>2\) upper law, stated variable height, true- and zero-diagonal experiments and permitted drift. |
| argument | [Conditional site selectors](#argument) | Positive sums and rectangular restriction after decoupling. |
| support | [Zero-diagonal principal compression](#compression) | Uniform moment estimate for the actual exchangeable sparse endpoint set, despite dependent endpoint indicators. |
| support | [Triangular base](#base) | Whole complex entry law, explicit mean exponents, off-diagonal decay and fixed positive imaginary part. |
| support | [True unbounded restoration](#sampled) | Uniform actual endpoint sampling, imaginary-part resolvent inverse, mesh and original diagonal return. |
| dependency | [Matrix sign moment](Yin_C_F0356_v1.md#negative-sites) | Conditional positive summand symmetrization and a dimension factor bounded at logarithmic moment order. |
| dependency | [Bounded-column bootstrap](Yin_C_F0374_v1.md#continuation) | Fixed height initialization, deleted minors, root isolation and mesh continuation with an \(o(1)\) Schur residual. |
| dependency | [Unbounded sparse resolvent correction](Yin_C_F0374_v3.md#restore) | Exact range formula and inverse bound from the positive imaginary part, without an amplitude condition. |

### Decision coarse-bulk-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:45 |
| status | proved |
| reason | Independent sampling of both indices of the base resolvent gives a bounded compression and preserves strict imaginary part before arbitrary Hermitian tail restoration. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coarse positive-bulk resolvents](#statement) | Any finite upper moment strictly above two, second diagonal moments, isolated positive bulk root and the indicated heights. |
| argument | [Conditioned original arrays and compression](#argument) | Row and column sampling, actual shared flags, exact high-weight range inverse and the return to uncensored laws. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0381_v4.md#coarse-positive-bulk-whole-proof) | Probability uniformity across the height grid, both physical block models and the allowed marginal and dyadic failures. |
