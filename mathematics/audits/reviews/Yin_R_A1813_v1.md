---
author: Yin
---

# Independent review of the kernel and logarithm recovery formulas

## Finding

At 2026-12-25T03:26 UTC a separate agent uninvolved in proof development inspected the full [C1850 proposal](../../claims/Yin_C_A1850_v1.md#decision-initial) of 2026-12-25T03:24 UTC in isolation.
The reviewer took [C1849](../../claims/Yin_C_A1849_v1.md#decision-initial) of 2026-12-25T03:22 UTC as a fixed mathematical input and checked its use throughout C1850.
No proposer dialogue, defenses or prior findings entered this review.
The argument establishes the stated conclusions given C1849.
Acceptance still requires that input to be resolved separately.

### Mathematical checks

All Gram operators have spectrum in \([0,9]\), so the tensor moment calculation determines the entire mixture law, including its atoms.
Each parameter \(a=\lambda u\) lies in the closed range of C1849.
The logarithm has positive part bounded by \(\log 3\), hence its negative part has integral at most \(\log 3\) in each fiber by the zero mean.
Faithfulness and the absence of a kernel in every fiber give injectivity.
After multiplication by \(t^2\), the integrated remainder is \(O(n\sqrt{\log t/t})\) and the bounded profile tends pointwise to \((v/2)\mathbf1_{\{u=0\}}\) for fixed \(\lambda>0\).
This verifies the coefficient in (1).

On the positive spectrum, integration against \(2t\,dt\) gives the truncated square even with closed tail endpoints.
For the shallow comparison, the second lower spectral projection with threshold raised by the norm difference is injective on the range of the first lower spectral projection.
Polar decomposition gives the trace inequality, so reversing the roles bounds common quantiles even across atoms.
The derivative bound \(2S e^S\) gives the stated \(4\lambda S e^S\) error and the profile costs \(O(\lambda S)\).
With \(L=\log(1/\lambda)\) and \(B=2+L/2\), the first error is \(O((1+L)e^{-L/2})\).
Beyond \(B\), the absolute remainder after weighting is bounded by \(C t^{-3/2}\sqrt{\log t}\) uniformly in \(u\).
Its integral is \(O(\sqrt{\log B/B})\), so both ranges fit (2), including \(T\le B\) and \(\lambda=1/2\).

At the moving lower endpoint the substitution in \(H\) contributes \(2\Psi(0)\log(1/u)\).
The remaining integral differs from \(v(\log(1/(su)))_+\) by a bounded amount for \(s\ge1\), since \(2\Psi(w)-v=O(w^2)\) at zero and the tail decays exponentially.
This proves (3) and gives finite profile integrals at every finite scale.
For a projection input, including zero and the identity, both \(E_\lambda(A,T)\) and the profile integral in (2) vanish exactly.
In general the kernel term cancels before passing to the limit, and \(m(\lambda,\infty)\) is finite by C1849 for every positive \(\lambda\).
Thus the fixed-scale limit involves no subtraction of infinities.
The integrated profile increases to the omitted logarithmic integral times \(v\), also when infinite.
The uniform error then gives both limits in (4), and setting \(d=0\) gives the asserted equivalence for injective inputs.

### Source check

The scalar input matches C1849 (1), including zero drift and the probability normalization.
For attribution, the proposal's locally proved singular quantile bound also appears in [Fack and Kosaki, *Generalized s-numbers of τ-measurable operators*, Pacific J. Math. 123 (1986)](https://msp.org/pjm/1986/123-2/pjm-v123-n2-p03-s.pdf), p. 277, proof of Proposition 2.7.
I checked that passage and the identification in Definition 2.1 and Proposition 2.2, pp. 273–274, after assessing the local argument.
The operators are bounded in a probability trace algebra, where reversing the quantile parameter gives their decreasing singular numbers almost everywhere.
Add this attribution at the shallow comparison.
The local projection proof supplies the estimate independently.
This finding covers neither a fresh proof audit of C1849 nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1850_v1.md#statement) | Full finite-trace hypotheses, injectivity, zero logarithm, (1)–(4), fixed-scale limit and square integrability criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1850_v1.md#argument) | Entire proof from the spectral mixture through quantile perturbation, uniform error integration and both extended limits. |
| [Finding](#finding) | [C1849](../../claims/Yin_C_A1849_v1.md#decision-initial) | Interface for the scalar logarithm, injectivity, profile and uniform mass estimate in (1), taken as given. |
