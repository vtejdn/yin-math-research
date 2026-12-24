---
author: Yin
---

# Independent review of the power estimate and cyclic approximation for central markings

## Finding

On 2026-12-24T19:09 UTC an isolated agent outside proof development reviewed the complete [C1747 proposal](../../claims/Yin_C_A1747_v1.md#decision-initial) for Yin.
The reviewer received the fixed proposal, its required mathematical inputs and the applicable rules, with no development discussion, author defenses or prior findings on the proposal.
The argument passes subject to separate acceptance of the [C1746 input](../../claims/Yin_C_A1746_v1.md#decision-initial) at the scope below.
This review checks the use of the prerequisites and makes no independent finding on their full proofs or on Task completion.

### Coupling and logarithms

Each factor of the smoothing density has coefficient \(1-|j|/(L+1)\) for \(|j|\le L\) and vanishes in all other frequencies.
Thus the common density follows from exactly the tested relations.
Integrating out either conditional draw leaves the joint measure \(k_L(y/z)\,dy\,d\omega_g(z)\) for the other draw and the center, with the corresponding marking and normalized Haar measure \(dy\).
The set where the common density is zero has zero mass for this measure.
The first coefficient gives mean squared distance \(2p/(L+1)\) to the center for either draw, proving (2) even for point masses.

C1746 gives almost sure domain and rank agreement for these marginals and identifies the summed-trace logarithm with the fiber average by absolute integrability on the positive spectrum.
The polynomial tests there determine domain and rank, so the closed sign conditions in the weight argument of C1745 apply to precisely that list.
Integrating the tail in C1746 (4) gives \(\mathbb E|\log h|^2\le 2k^2 C'_a\).
Consequently one may take \(C_1=2(\log C)^2+4N^2 k^2\) after increasing \(C'_a\) to at least one.
The exceptional set contributes at most \(2\sqrt{2C_1}\,C'_a s^{1/(2k)}\) by the two marginal bounds and Cauchy–Schwarz.
On the complement, concavity of \(x^{\alpha/2}\) applied to squared distance gives the claimed estimate.
The chosen \(s\) yields decay powers \(\alpha/(8Nk)\) and \(\alpha/4\), of which the former suffices since \(N,k\ge1\).
The constants thus retain the algebraic effectivity and Gaussian integer growth of \(C'_a\).

### Range and algorithm

The kernel of the marking determines its generated group with the ordered tuple.
Finite generation of subgroups of \(\mathbb Z^p\) gives countability, and each failure of the subgroup or saturation conditions has a finite witness.
The diagonal limit therefore gives a marking, with domain preserved by the finite test and value preserved in the limit by (1).
For a finite pattern, a negative vector in the rational span of the affirmative ones contradicts saturation.
Otherwise each negative vector cuts out a proper hyperplane in the rational annihilator, so the proposed integer functional exists.
The zero functional works for the all-affirmative case.
This gives a defined cyclic representative of each defined pattern at every sufficiently large radius, hence both approximations to extrema and the finite covering of the range.

If the cyclic exponents have greatest common divisor \(b>0\), the map \(x\mapsto x^b\) preserves Haar probability, so integration on the full circle still gives the phase law of the generated subgroup.
All-zero exponents give a constant phase.
Negative powers restrict to powers of the conjugate, so C1744 supplies an effective semialgebraic graph, including after the null-set extension by one.
Isolating intervals and polynomial equations for the algebraic data reduce the tests to rational real elimination.
For base-two logarithms the clipping error is bounded by \(C_1 C'_a/(J(\log 2)^2)\).
The rounded function has only finitely many boundary points between level sets, each meeting at most two arcs per subdivision.
Thus the gap of the computable integral bounds tends to zero even with isolated exceptional values.
This proves termination, and the two errors from cyclic approximation and numerical evaluation sum to less than the requested tolerance.
The empty domain is detected by the absence of a defined pattern.

### Source scope

The Coste record supports the effective elimination used here.
The Deninger record identifies Theorems 14 and 17 as context for scalar specialization and full determinants, respectively.
Neither theorem supplies the power estimate for omitted-zero logarithms of matrix expressions.
The review found no missing substantive source at the inspected scope and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1747 statement](../../claims/Yin_C_A1747_v1.md#statement) | All markings and scalar regimes, power estimate, compact countable range, cyclic approximation and effective extrema. |
| [Finding](#finding) | [C1747 argument](../../claims/Yin_C_A1747_v1.md#argument) | Whole proof from the common convolution through the numerical precision and finite list of cyclic examples. |
| [Finding](#finding) | [C1746](../../claims/Yin_C_A1746_v1.md#decision-initial) | Conditional use of relation tests, generic ranks, phase laws, weight bound (4), fiber integration and logarithmic integrability. |
| [Finding](#finding) | [C1745](../../claims/Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Applicability of the weight and both determinant bounds in (1) at equal rank. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Effective graph of the omitted-zero determinant after circle substitution. |
| [Finding](#finding) | [Coste](../../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Exact tests for algebraic coefficients, thresholds and arcs. |
| [Finding](#finding) | [Deninger](../../audits/literature/Den09/Yin_U002.md#marked-groups) | Marked convergence and full determinant comparison as context. |
| [Finding](#finding) | [Scalar specialization](../../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 as context for cyclic approximation. |
