---
author: Yin
---
# Independent review of the two extremum orders for the semicircular parent

## Finding

At 2026-12-29T14:43 UTC an isolated agent reviewing for Yin found the full [statement](../../claims/Yin_C_E0008_v1.md#statement) supported by the [argument](../../claims/Yin_C_E0008_v1.md#argument).
It supplies a positive solution of the mathematical problem in [F0018](../../tasks/Yin_T_F0018_v2.md#contract), including its exclusion of tautological constructions.
It supplies the common-parent component of [E0004, option 1(b)](../../tasks/Yin_T_E0004_v1.md#contract).
The strictly sharper quantitative bound for \(2L\)-free perturbations and its applicable checks remain outside this result.
This finding makes no Task decision.

I took no part in developing the proof.
I read the two contracts and the fixed statement and proof first, checked the reductions and global argument, and then compared the source evidence with the required identities.
I received no development discussion, author defense or earlier verdict on this candidate.
I checked the following working files by Git blob identity before recording the review.

| Input | Git blob |
| --- | --- |
| Yin_C_E0008_v1 | 83216497c6a98d1883504c42396edc2bfa82bb16 |
| Yin_T_F0018_v2 | 2c21fde21c7c17e34a2f70a051ae29098c7177d8 |
| Yin_T_E0004_v1 | 706f724dd08118a952e605a0976b6739ed43fd89 |
| Kar26, Yin_U001 | f862ca0e03926cb57c81e16d4c6c2fb02ec465fe |

### Domains and positivity

For fixed \(b\), the equation for \(b^{1/2}cb^{1/2}\) prescribes its square as \(b^{1/2}H_b b^{1/2}>0\), hence determines exactly one positive \(c\).
Writing \(L(Z)=c^{1/2}Zc^{1/2}\), I obtain \(C_c\pm\eta=L(I\pm\Psi)L\) and \(P-\Psi(P)=c^{-1}\).
The positive map obtained by conjugating \(\Psi\) by the change of order unit from \(P\) to \(I\) has norm at most \(\|P^{-1/2}\Psi(P)P^{-1/2}\|<1\) on the Hermitian space in operator norm.
Every eigenvalue of the Hilbert–Schmidt selfadjoint \(\Psi\) occurs on that space because \(\Psi\) preserves the adjoint.
Conversely \(I-\Psi\succ0\) bounds the largest eigenvalue strictly below one, and the absolute-value comparison in the proof bounds the modulus of every negative eigenvalue by that largest eigenvalue.
The weights in this comparison are squares of moduli even for complex Hermitian coefficients.
The Neumann series therefore converges with first term \(c^{-1}>0\) and subsequent positive semidefinite terms.
This verifies surjectivity, uniqueness and strict positivity of both \(I\pm\Psi\) without imposing Hilbert–Schmidt positivity on \(\eta\).

On the real space, \(T_b=LML\) since \(H_b=cbc\).
Left multiplication by \(P\) and right multiplication by \(P^{-1}\) are commuting selfadjoint operators, and \(\Psi\) commutes with the adjoint operation, which is selfadjoint over the reals.
I checked the bound on \(M\) by cycling the factors in \(\sum_j\operatorname{Tr}(D_j^*D_j)\), obtaining \(\operatorname{Tr}(X^*\Psi(P)XP^{-1})\).
The residual lower bound is \(\|c^{-1/2}XP^{-1/2}\|_2^2\), strictly positive for \(X\ne0\).
Thus the inverses and maximizations are legitimate even for singular or absent noise.

### Exact orders and non-tautology

Expanding the Hermitian and skew-Hermitian parts in (6) gives opposite signs on their two \(\Psi\) terms.
The remaining difference is exactly \(2\|\operatorname{Im}(P^{1/2}XP^{-1/2})\|_2^2\), since similarity preserves \(\operatorname{Tr}X^2\).
Consequently the part of (2) depending on the responses can also be read as
\[
  2(d,h)-(X,MX)-Q(Y-X_\sigma).
\]
Both signs use the same unoptimized quadratic problem and differ only in which of two adjoint responses \(Y\) must approximate.
There is no choice between two input values \(V,W\), no use of the target determinant and no assumed equality of infima.
In particular, the second value must be derived from the cost of choosing one \(Y\) for both signs.

For a prescribed sign the last cost can be zero, and maximizing in \(X=LZ\) gives \((a,T_b^{-1}a)\) because \((d,h)=(a,Z)\).
Minimizing over the two identical maxima leaves this value unchanged.
For a prescribed \(X\), the larger of the two costs is bounded below by their average \(Q(Y-h)+Q(k)\).
The choice \(Y=h\) attains this bound at its minimum \(Q(k)\).
Thus the reversed order subtracts exactly \(Q(k)\) from the signed response before maximizing in \(X\).
Equation (6) leaves only \(2(d,h)-Q(h)-2\|D(X)\|_2^2\).
The equation \(Pk+kP=i(Ph-hP)\) has Hermitian right side and a unique Hermitian solution for every \(h\), including at repeated eigenvalues of \(P\).
This eliminates the last penalty over the unrestricted responses.
The remaining optimum is \(h_0\), with \(L^{-1}h_0=(C_c+\eta)^{-1}a\).
Taking determinants in (1) and using \(b=b_c\) matches the constants and regularizers exactly.

At mean sign \(p\) the optimal \(Y=h+ipk\) leaves cost \((1-p^2)Q(k)\).
The positive quadratic cost in (7) remains coercive up to \(|p|=1\), so its matrix has an inverse continuous in \(p\).
The maximum \(J_p\) is even and smallest at zero because the cost decreases as \(p^2\) increases.
If \(Ph_0\ne h_0P\), the maximizing \(k\) at zero is nonzero and testing it proves strict improvement at every positive \(|p|\).
A zero \(k\) could never give this improvement, so the same test from each new optimum proves strict increase.
When \(Ph_0=h_0P\), \(Mh_0=d\) and all penalties vanish at the signed optimum.
I also checked the no-noise exchange example directly from \(T_b^{-1}a=ab\) and \((C_c+\eta)^{-1}a=c^{-1}ac^{-1}\), giving ordinary-trace responses \(5\) and \(4\).
The orders cannot in general be exchanged on a fixed pair.

### Common global value and limits

For positive \(\varepsilon\), each eigenvalue of \(b\) contributes a function bounded below and divergent at both ends to the stated coercive lower bound.
A sublevel set therefore bounds all eigenvalues uniformly above and away from zero.
Continuity through the positive square roots and strict inverses gives existence.
The \(c\) domain is open, so every Hermitian variation is available.
Differentiation of each inverse contributes \(-2\operatorname{Tr}(w c w D)\) with \(w=u\) or \(w=\varepsilon b_c\), including both factors of \(\varepsilon\) in the latter term.
Congruence of the resulting equation by \(c^{1/2}\) gives (8).
The positive square root of \(I-h_0^2\) must be \(\varepsilon P\), forcing commutation at every minimizer of \(W_\varepsilon\).
The pointwise inequalities \(J_p\ge W_\varepsilon\) and equality there prove simultaneous global minimality.

For each order the regularization is the same positive additive term at a fixed pair.
Monotonicity gives the lower bound by the infimum at zero, and each individual pair gives an upper bound on the limit by its unregularized value.
Taking the infimum last is valid also at \(-\infty\), as occurs for \(a=\eta=0\) by taking \(b\) to infinity through scalar matrices.
No limiting optimizer is required.

### Source use, normalization and scope

I checked [Kar26 v1, Proposition 7.1](https://arxiv.org/html/2610.15180v1#S7.Thmtheo1), [Proposition 7.3](https://arxiv.org/html/2610.15180v1#S7.Thmtheo3) and [Theorem 7.5](https://arxiv.org/html/2610.15180v1#S7.Thmtheo5) in the original HTML against [the source unit](../literature/Kar26/Yin_U001.md#kar26-u001).
I accept the regularized identity (68) for the application (4), having checked its hypotheses, the displayed proof and its use here, without repeating the source audit of its underlying Dyson and convexity results.
The source applies to free standard semicirculars and Hermitian coefficients at \(z=0\), \(\varepsilon=\sqrt{s}>0\), with source scale \(c\).
The empty sum also has the law of a pencil with one zero noise coefficient.
Equation (62) has normalized trace and a factor \(1/2\) on each inverse term, hence \(W_{\sqrt{s}}/m=2F_{0,\sqrt{s}}-1\).
The minimum is \(2\log\Delta(S-i\sqrt{s}I)=\varphi\log(S^2+sI)\).
The limit uses the scalar spectral law with the full mass at zero, by monotone convergence after subtraction from a finite upper bound.
No atom criterion or real-axis optimizer from that source is needed.

I checked [Kar26 v2, Lemma 8.4 and Appendix C](../../literature/pdf/Kar26--arxiv-v2.pdf#page=55) on pp. 36 and 55–57 for the transformed quadratic form, positivity bound and Sylvester trial \(v=ik\).
The [Yin26 comparison](../literature/Kar26/Yin_U001.md#yin26-comparison) and the earlier signed action, coordinates and strict example cited in the statement match their attributed roles.
These comparisons supply provenance, with the finite-dimensional deductions checked here directly.
I relied on no prior review for the two orders of this parent.

Finally the affine trial bound in \(s'\) gives opposite inequalities on the two one-sided difference quotients at \(s\).
Differentiation of the spectral expression is valid since the integrand's derivative is bounded by \(2/s\) for \(s'>s/2\).
This identifies the common slope for every minimizing pair.
Cyclicity gives \(\operatorname{tr}_m P^2=\operatorname{tr}_m b+\operatorname{tr}_m(b\eta(b))\), so (5) and (8) yield the stated \(sF'(s)\) bound.
For the sufficient coefficient condition, each noise term is the trace of a Hermitian square, and the indicated term dominates \(\gamma(\operatorname{tr}_m x)^2\) by normalized trace Cauchy–Schwarz.
This last estimate concerns the exact semicircular model and alone gives no error bound against a finite-order approximation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [E0008 statement](../../claims/Yin_C_E0008_v1.md#statement) | All selfadjoint data, both orders, mixed signs, common minima, limits, spectral identity and estimate. |
| [Finding](#finding) | [E0008 argument](../../claims/Yin_C_E0008_v1.md#argument) | Entire proof from the coordinate bijection and positive quadratics through the last sufficient coefficient condition. |
| [Finding](#finding) | [Kar26 U001](../literature/Kar26/Yin_U001.md#kar26-u001) | Accepted v1 Theorem 7.5 for (4), with the domain and normalization of Proposition 7.1 and variation of Proposition 7.3 checked. |
| [Finding](#finding) | [Kar26 v2 comparison](../literature/Kar26/Yin_U001.md#v2-edition-comparison) | Attribution of Lemma 8.4 and Appendix C for the quadratic and Sylvester arguments. |
| [Finding](#finding) | [Yin26 comparison](../literature/Kar26/Yin_U001.md#yin26-comparison) | Prior coordinates, comparison and regularization conventions at the recorded scope. |
| [Finding](#finding) | [Signed action](../../claims/Yin_C_F0126_v1.md#the-signed-schur-action-and-its-extremum-order) | Prior action and order as context only. |
| [Finding](#finding) | [Positive coordinates](../../claims/Yin_C_F0164_v1.md#statement) | Prior strict coordinate formulas as context only. |
| [Finding](#finding) | [Strict example](../../claims/Yin_C_F0182_v1.md#strict-example-and-coincidence-cases) | No-noise example and trace convention. |
| [Finding](#finding) | [F0018 contract](../../tasks/Yin_T_F0018_v2.md#contract) | Full positive alternative, including non-tautology, both exact partial optimizations, domains, global proof and zero limit. |
| [Finding](#finding) | [E0004 contract](../../tasks/Yin_T_E0004_v1.md#contract) | Option 1(b) common-parent component only, excluding the quantitative perturbation bound and completion. |
