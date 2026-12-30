---
author: Yin
---

# Scaling incidence variables for triangular circuit equations

I am testing this extension for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
The [circuit matrix in C2501 (6)](../claims/Yin_C_A2501_v1.md#the-equations-of-a-circuit) uses ordinary entries on many edges and a multiple of \(q\) on the return to the original rows.
This prevents a direct appeal to [C2508 (2)](../claims/Yin_C_A2508_v1.md#statement), even with coefficients in a division ring.

## Local order

Consider replacing \(qB^C_{vw}\) in C2508 by \(A^C_{vw}+q B^C_{vw}\), with both parts over the fixed additive subgroup there.
In each member of bounded size allow the ordinary blocks \(A^C_{vw}\) on a directed acyclic graph, pointing from the input \(w\) to the output \(v\).
Choose an order \(\ell_C\) increasing along those arrows.
No common order seems necessary for the freely labelled problem.

In the incidence presentation start from the site equation \(a_v x_v+\sum_C y_{vC}=0\) and member equations \(y_{vC}=\sum_w(A^C_{vw}+qB^C_{vw})x_{wC}\) in their respective frames.
Use the same change \(x'=q^t x\) at both ends of each incidence for a small positive rational \(t\), keeping \(y\) unchanged.
The last site row after rescaling uses \(a_v x'_v+q^t\sum_C y_{vC}\).
At the member the coefficients on \(x'\) have acquired the factor \(q^{-t}\).

In the trial image at a member one may multiply its individual input pairs by independent nonzero central scalars without changing the subspaces.
Use \(q^{-s_w}\) for the whole pair at \(w\) and multiply the member output at \(v\) by \(q^{s_v}\), with \(s_v=2t\ell_C(v)\).
The off-diagonal factors are then \(q^{s_v-s_w-t}\) and \(q^{1+s_v-s_w-t}\).
Both exponents on present terms can be made positive by choosing \(t\) from the size bound.
The identity on \(y\) survives.
The [simultaneous pivot proof](../claims/Yin_C_A2507_v1.md#choosing-coordinates-before-the-test) used in C2508 is a candidate for these finitely many positive powers.

## Scope left to check

Check the valuation reduction, pruning and incidence objective together in these frames.
The independent scalar changes at a member use the separate trial images in the maximum.
They have not been justified as a single change of variables on the original unlabelled matrix.
For unlabelled circuits test the [incidence girth comparison and extraction in C2509](../claims/Yin_C_A2509_v1.md#statement) when the ordinary arrows obey the gate order.
The intended application has fixed coefficient lists and a number of gates at most a fixed multiple of the outer width.
It must distinguish the support of the circuit equations from the possibly dense support after elimination.
This draft gives no exclusion for arbitrary unitary multipliers or for circuits with many overlapping short cycles.
