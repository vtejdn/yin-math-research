---
author: Yin
---

# Minimum rank cuts and leading logarithms of free products

## Finding

At 2026-12-29T22:45 UTC I independently checked the entire statement and argument of [C2472 v1](../../claims/Yin_C_A2472_v1.md#decision-initial) as a reviewing agent for Yin.
I had no role in developing the proof and received the fixed proposal and its cited inputs in isolation, without prior findings on the proposal, development discussion or author defenses.
The argument establishes (1)–(3), optimality of the two-factor coefficient for every base size \(k\) and an infinite dimensional abelian example with \(M_r<\infty\) and \(\mathcal P(T)=-\infty\).

For (1), the output support of \(Ae^x\) is fixed, so the trial \(x=tP\) gives the upper estimate on \(c\) with error at most \(r(AP)\log 2/2\).
The threshold infimum at full rank includes the case of divergent negative logarithm by monotone convergence of the truncated negative part.
Above rank it is \(-\infty\), and at zero a contraction already realizes it at \(t=0\).
After shifting the lowest level to zero, the negative part on the positive rank can only decrease.
On the \(j\)-th interval the counts for \(e^{t_j}AP_j\) integrate to \(L_+(e^{\ell_j}AP_j)\), since no singular value of \(AP_j\) exceeds one.
The disjoint intervals therefore cost at most \((k(\mathcal E)-1)M\) in all.
The identity projection controls the original loss, including the case of a single level.

In the absence of an intermediate tight projection the proper nonzero projections form a compact union of rank strata.
The functional is constant on each stratum, so a strict rank excess gives a locally uniform positive threshold by norm perturbation.
At a tight split, projecting the closed image of \(AQ\) off \(L\) subtracts exactly \(\alpha(P)\) in rank for \(Q\ge P\).
The rank perturbation estimate controls the entire remaining positive rank by the corresponding tail for \(AQ\).
This preserves logarithmic finiteness on both induced maximal chains.
The two corners have smaller \(k\), and a zero output block contributes zero.
The triangular factorization preserves the linear cost by the weighted matrix traces defining \(\alpha\), including zero weights.
In the regularized output Gram matrix the Schur correction is positive because
\[
 I-D_2^*(D_2D_2^*+\epsilon I)^{-1}D_2
 =\epsilon(D_2^*D_2+\epsilon I)^{-1}.
\]
The eliminating shear has determinant one by conjugacy to its inverse.
All diagonal ranges are dense in the chosen outputs, so the decreasing regularizations recover precisely the logarithms omitting zero.
The resulting lower bound by the two corner infima holds for every metric, as required for sufficiency.

For the product, the row operator has full output rank \(nd\) and positive singular values in \([1/\sqrt2,1]\).
The scalar shifts of the internal logarithmic metrics realize the separate thresholds with terminal value \(\sum_i t_i\).
Conversely one can put the whole terminal shift into \(t_n\) and realize the internal coordinates by the \(H_j\).
The total error replacing \(g\) by \(L_+\) is in \([0,nd\log 2/2]\), giving (6) with the stated signs.
For endpoints \(0,1\), the shear in (5) leaves \(l\) unit singular values and the cut before normalization, and \(l+s\le nd\).
The scale and shear together cost at most \(3nd\log 2/2\).
For the other endpoints the first columns suffice.
In (1) this error occurs \(N\) times and the original row loss once, with the additional entropy term from C2471.
The outer norms in the cut expansion are each at most \(\sqrt n\), giving \(\mu_T\le n\mu_{K(e)}\).
At \(s=r>0\), extending the prescribed chain among tight projections adds only automatically finite cases, since any additional cut with endpoints \(0,1\) would contradict maximality.
Each strict step among the cuts increases the total internal matrix rank, giving at most \(N\) members.
At rank zero all minimum cuts have zero logarithm.
The formulas also cover \(n=1\), and scalar rescaling shifts the leading integrals by \(s\) times the log scale for cuts and \(ns\) times it for products.

In the even example assigning the tied pair to \(C\) puts \(S_{q-1}\) in direction \(v_q^*\) despite the vanishing last diagonal row, preserving the lower bound of \(q\) occupied directions.
In both examples the \(q-1\) entries from the \(S_i\) give distinct directions across the two blocks, which gives (7) with normalized trace.
Summing the logarithms of the displayed metric norms before division by \(m\) gives \(-2qu-\log 2\) for odd \(k\) and \(-(2q-1)u-3\log 2/2\) for even \(k\).
These give slope \(k+1\) against the cut bound for every \(k\), including \(k=1\).
In the direct product the centered word condition holds coordinatewise.
Using a common threshold gives an infimum at least the weighted sum of the individual infima at \(q/m\), uniformly finite from below by (7).
Each weighted product loss is at least \(2q/(2q-1)\) by (8), and the losses add by positivity at full rank.

The cited inputs suffice at the interfaces below.
In particular, bounded multiplicativity applies to invertibles in the regularized output corner after normalizing any nonzero finite trace, and the tied diagonal subalgebra has the same restricted trace in both copies.
I found no missing source at these uses.
This review accepts the cited results at their stated scopes and does not re-audit their full proofs, reopen primary literature or assess completion of a group-ring Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2472 initial decision](../../claims/Yin_C_A2472_v1.md#decision-initial) | Fixed proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2472_v1.md#statement) | All hypotheses, bounds, chain criteria and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2472_v1.md#argument) | Whole argument through the infinite direct product. |
| [Finding](#finding) | [C2471](../../claims/Yin_C_A2471_v1.md#decision-reviewed-free-products) | Metric comparison (1) and attained cut minimum (3) for the stated tracial freeness. |
| [Finding](#finding) | [C565](../../claims/Yin_C_A0565_v1.md#singular-values-and-brown-projections) | Compression, spectral comparison and perturbation in norm and rank. |
| [Finding](#finding) | [C2459 v2](../../claims/Yin_C_A2459_v2.md#prefix-integrals-and-ranks) | Threshold infimum including rank endpoints. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible determinant identities in the row and Schur calculations. |
| [Finding](#finding) | [C1299](../../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Compatible tracial inclusions and amalgamated freeness for both finite examples. |
| [Finding](#finding) | [C1570](../../claims/Yin_C_A1570_v1.md#statement) | Comparison with (4) on block metrics only. |
