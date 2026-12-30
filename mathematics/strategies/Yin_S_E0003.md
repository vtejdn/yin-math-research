---
author: Yin
---
# Dyadic unitary squaring flows, block-Toeplitz Verblunsky window doubling, and amortized trajectory heights

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_E0002_v1](../tasks/Yin_T_E0002_v1.md#contract) | E0002 was completed by the comparison on S4. Its obstruction leaves exact dyadic recursions at unbounded word length open. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Compare exact inversion of the coefficients in C2207 with the cost of trajectories on the boundary of the graph in C2210. Both tests are deferred after the odd prime comparison and C2515. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with information on long products beyond the absence of involutions, or a bound on selected projected trajectories that avoids the loss in C2515. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Synthesizes C2207, C2210, C2230, and C2290–C2296 beyond C2209's basis-blind unitary-subring barrier and C2294/C2296's pre-assumed $D(G)\ge 0$ subspace-height hypothesis. |
| feedback | [Yin_S_A0041](Yin_S_A0041.md#route) | Extends C406 bounded-rank Hankel boundary crossings and C676/C769 amortized pencil heights from single-cut realizations to dyadic window-doubling compressions $P^{[2^j]}$. |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Connects dyadic spectral recursion $U(X\oplus X)U^*=X^2\oplus e/2$ (C2292 and C2296) and local unitary Brown-disk repulsion (C2264) to quantitative finite-expression complexity barriers without $D(G)$. |

## Breakthrough Target and Mechanism

Use the untwisted group basis on the A0006 inputs.
For the unitary \(U=R_4 R_4'\) of [C2207](../claims/Yin_C_A2207_v1.md#four-conjugations), write \(U^{2^j}=\sum_b A_j(b)b\), \(R_4=\sum_{s\in S}\Phi(s)s\) with coefficients over the four circle variables.
Inversion and \((U^l)^*=R_4 U^l R_4\) give
\[
  T_{2^{j+1}}=\sum_b\mathrm t_{\mathbb Z^4}(A_j(b)A_j(b^{-1})),\qquad
  A_j(b^{-1})^*=\sum_{s,t\in S}\Phi(s) A_j(s^{-1} b t^{-1})\Phi(t).
\]
Here \(\mathrm t\) is summed on the matrix diagonal.
The sum of squared coefficient norms is \(128k\) by unitarity, and \(4096^{2^j}A_j(b)\) is integral.
For a sparse input \(A\), [C2207 (2)](../claims/Yin_C_A2207_v1.md#a-single-sequence) compares \(\sum_j (T_{2^j}-32\nu(A))\) with \(k-\mathcal P(A/4)\).
For a twisted basis the displayed products would require their phases.

For the other test take the graph in [C2210](../claims/Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix) with \(T_0=(I-A^*A)(I+A^*A)^{-1}\).
On the positive support \(Q\) of \(|A|\), write \(\Lambda_j=-\mathrm t_Q\log(I-T_0^{2^{j+1}})\).
By the scalar identity for \(1-x^{2n}\), for each finite \(r\)
\[
 \Lambda_0=\Lambda_r+\sum_{j=0}^{r-1}\mathrm t_Q\log(I+T_0^{2^{j+1}}).
\]
The nonnegative sum tends to \(\Lambda_0\) by scalar telescoping and monotone convergence, allowing infinity.
Only for finite \(\Lambda_0\) does domination give \(\Lambda_r\to0\).
If \(\Lambda_0=\infty\), every \(\Lambda_r\) is infinite since the summands are bounded, even for an injective input.

## Central Obstruction and Key Open Points

On 30 December 2026 UTC the two tests gave distinct obstructions.
In [C2179](../claims/Yin_C_A2179_v1.md#statement) take an odd prime, so inversion on the group has only the identity fixed.
Apply the [finite sparse construction](../claims/Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs) to its one Gram template before evaluating.
It preserves injectivity and divergence on the approximating groups and finiteness at the torsion-free limit.
The formulas above hold in both cases.
Even a prescribed finite initial segment of the coefficient calculations agrees for sufficiently large \(p,N\), since all labels, inverses and products in it have bounded word length.
The sums in C2207 therefore cannot be controlled by such a segment and the absence of nonidentity fixed points of inversion.

On the group of [C755](../claims/Yin_C_A0755_v1.md#statement), [C2515](../claims/Yin_C_A2515_v1.md#decision-reviewed-boundary-trajectories) gives a bounded logarithmic loss on the compressed graph projection, with boundary rank \(2k\) at all widths.
The same forward boundary requires a total error at least \(n\gamma\) for the integral equations and the binomial observation at \(n\) transitions.
The charge doubles with \(n\) because the same diagonal occurs once per transition.
It gives no positive excess over two already charged copies.

## Next Discriminating Step and Decision Conditions

[The tests of E6](../claims/Yin_C_E0006_v1.md#definition-of-the-class-of-tests) allow arbitrary fixed marked balls and positive tolerances on signed products of the indicated resolvents.
The dyadic trajectories use arbitrarily long words with exact relations.

Resume the inversion test only with a proposed signed estimate using longer words and a torsion-free property that fails on the odd prime examples.
For the trajectory test, [C2515 (4)–(5)](../claims/Yin_C_A2515_v1.md#what-linear-estimate-would-control-the-dyadic-recursion) requires first taking long trajectories at a fixed number of atoms and then controlling the loss uniformly in that number.
Requiring the bound for all integral presentations would already imply A0006 by adjoining independent equations.
Resume with a way of measuring the projected trajectories alone or with a specific family of presentations for which a uniform estimate can be tested.
The auxiliary contraction of [C2292](../claims/Yin_C_A2292_v1.md#group-inputs) need not come with a finite graph presentation.

## Evidence Pointers

- Positive dyadic unitary power traces, basis-blind unitary-subring congruences, local unitary logarithms, and Hankel/contraction delay equivalences: [L175](../ledger/Yin_L_A0175_v1.md#two-quantities-on-the-same-contraction), [C2087](../claims/Yin_C_A2087_v1.md#decision-reviewed-hankel-cost), [C2207](../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers), [C2209](../claims/Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions), [C2212](../claims/Yin_C_A2212_v1.md#decision-reviewed-loss-entropy), [C2264](../claims/Yin_C_A2264_v1.md#decision-reviewed-local-logarithms), and [C2290](../claims/Yin_C_A2290_v1.md#decision-reviewed-projection-delays).
- Bounded-rank Hankel crossings, logarithmic height compressions, dyadic right-translation displacements, diffuse-factor chains, and trajectory subspace heights: [C406 v1](../claims/Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings), [C406 v2](../claims/Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction), [C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights), [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), [C769](../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height), [C2210](../claims/Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing), [C2230](../claims/Yin_C_A2230_v1.md#decision-reviewed-height-displacements), [C2292](../claims/Yin_C_A2292_v1.md#decision-reviewed-finite-chains), [C2294](../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights), and [C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion).
