---
author: Yin
---

# Independent review of the common eigenspace for a rational grid

## Finding

At 2026-12-30T00:39 UTC I checked the [initial proposal of C2494 v1](../../claims/Yin_C_A2494_v1.md#decision-initial) for Yin as an isolated agent with no part in developing the proof.
I received the fixed proposal and read its necessary mathematical inputs without development discussions, author defenses or prior review findings.
The whole argument establishes (1)–(4) with the stated quantifiers, with (4) conditional on failure of complex strong Atiyah for torsion-free groups.

The prime count in C608 allows any of the specified sets once \(\kappa<1/3\), and \(\log Q\asymp N\) follows even at the lower end of the interval.
The presentation in C782 (3) uses all field labels.
Only the later arrays there restrict the indices.
For each fixed pair of field labels the line sum vanishes in characteristic \(p\) by the degree bound, and the factor \(-1\) on the left changes the surviving diagonal correction to \(1-\zeta_p\) after right cancellation.
There are at most \(p^2+1\) product labels even before collecting coefficients, since the grid contributes at most one nonzero exceptional position per output entry.

The rank and augmentation of the tensor in C480 hold for the chosen fixed \(d\).
Both cyclic subgroups at every HNN step are infinite, and the finite construction remains finitely presented and torsion-free, as required for C413.
Since \(n_p\asymp N^4\) throughout the prime interval, only boundedly many copies are needed per summand.
Matching row and column truncations preserve the identity factor, and conjugation on the two outer sides gives (6) with width \(O(N^3)\) and \(O(N^2)\) product labels per entry.

The initial lift has mean zero and the recursion preserves centering by conditional expectation.
The digits before the last are pairwise orthogonal in second moment.
Separating the bounded last digit by the squared triangle inequality costs the factor two in (7).
The telescoping weighted sum and the separate lifts of \(2^i V_p\) give (8) in both cases.
For fixed \(r\) and output position, distinct middle indices use independent right entries even when their labels coincide.
Each contributes variance \(O(l_p)\) at one label, so Cauchy–Schwarz over the possible labels costs \(O(N\sqrt{w_p l_p})\) per \(r\).
Summing the slice norms before choosing the digits bounds every numerator in (9) by the same random variable.
The separate independent lifts in (10) instead give total variance at most \(b_p\) after division by \(p\).
These choices coexist and summation over \(O(N/\log N)\) primes gives the two exponents of \(\log N\) in (1), with \(D^2N^{5/2}N\asymp N^{23/2}\).
The remaining blocks fit the smaller budget.
The fixed affine term, \(a\), the \(O(N)\) residue parameters and the separate \(B_1\) suffice for the rational span.

Squarefreeness and (8) give integral \(Z_a\), also for \(p\mid a\).
The positive lower bound for each \(F_a\) and polynomial support growth on \(K^l\) suffice for the absolutely summable Neumann series in C480, with no uniform inverse estimate.
Schur elimination thus applies even at \(a=Q\), where \(F_Q=d^4 I_d\).
The full trace deficit of the common kernel is at most \(t+4b\le 3\epsilon D/16\), including the discarded first block.
Each upper right block vanishes on the intersection of the kernels of all \(R_p,T_{p,1}\), and \(L^*\) gives the adjoint condition.
The resulting scalar on the reducing space and the polynomial norm bound on its complement give the lower loss estimate in (2).
Bounded multiplicativity with the summed trace gives the other side since the shears have logarithmic determinant zero and \(t\,\mathcal P_U(F_a)\ge-D\log(Q/a)\).

At \(a=1\) the logarithmic error is negligible compared with \(\log Q\).
Dyadic rounding loses at most a factor two and \(\log N\sim(2/23)\log x\), giving (3).
Under failure of complex strong Atiyah, C500 (1) applies with positive mass fraction at least \(3/4\) before its subtraction of \(1/32\).
Its additive norm cost \(O((1+\log k)^2)\) fits the smaller budget.
As \(H(k)\asymp H(N)\), the positive singular mass at or below the exponentially small threshold contributes loss \(\gg N/H(N)\), dominating the positive logarithmic part in fixed size.
The countably many support groups admit the single two-generator embedding used in C500.
Right cosets preserve the spectral measures, and \(H(N)\le H(x)\) for large \(x\), proving (4) and the stated power consequence.

I found no missing source for the steps used here.
I checked the cited project inputs at their stated interfaces, including the failure hypothesis and the countable embedding in C500.
I did not re-audit the underlying proofs or original literature.
This finding covers no Task completion and gives no unconditional fixed-size conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2494 initial decision](../../claims/Yin_C_A2494_v1.md#decision-initial) | Proposal dated 2026-12-30T00:37 and its specified inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2494_v1.md#statement) | All quantifiers, (1)–(4), inverse, span and conditional consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2494_v1.md#argument) | Whole argument from (5) through (11), logarithms, both coefficient budgets and fixed-size transfer. |
| [Finding](#finding) | [C782](../../claims/Yin_C_A0782_v1.md#decision-reviewed-logarithmic-loss) | Full presentation, central infinite cyclic subgroup, torsion-freeness and line sums. |
| [Finding](#finding) | [C608](../../claims/Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Prime count and interval. |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Tensor, cyclic identifications, inverse and bounded elimination. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality for the resulting finitely presented torsion-free groups. |
| [Finding](#finding) | [C500](../../claims/Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss) | Conditional positive singular mass comparison (1) with its norm cost and the common two-generator group. |
