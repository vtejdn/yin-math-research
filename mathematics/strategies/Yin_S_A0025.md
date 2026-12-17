---
author: Yin
---
# Combining prime factorizations while controlling the size and coefficients of a single operator

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide how far simultaneous modular factorizations can lower the omitted-zero logarithmic determinant at fixed size, at bounded coefficient norm, and on a single integral matrix, separately for general and torsion-free groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Curtail accuracy-only refinements to C762; focus on the fixed-size torsion-free Mahler-measure barrier versus scalar fields (C506, C608(4), and C762) and on two-factor circuit-complexity overhead below $O(n\log^2 n/\log\log n)$ beyond C616, C617, C735, and C764. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0013](Yin_S_A0013.md#route) | Promoted from Yin_S_A0013 to an independent root route for multi-prime simultaneous compression and linear-circuit complexity, while single-prime $p$-adic completions proceed in Yin_S_A0037. |
| feedback | [Yin_S_A0024](Yin_S_A0024.md#route) | Refuting the uniform $-C_G k\log(2+\|A\|_{\ell^1})$ bound led to combining rank-deficient factorizations across distinct primes. |
| feedback | [Yin_S_A0023](Yin_S_A0023.md#route) | Spectral mass near rational values of large denominator lowers $\mathcal P_G$ only when multi-scale realization overhead stays sublinear in the accumulated negative logarithm. |

<a id="current-question"></a>
<a id="comparing-the-two-evaluations"></a>
<a id="powers-of-the-error-in-a-modular-inverse"></a>
<a id="relations-over-the-completion-at-a-prime"></a>
<a id="a-shorter-lift-using-distinct-products"></a>
## Breakthrough Target and Mechanism

This main strategy combines rank-deficient factorizations across distinct primes $p$ (or all prime powers $p^a$ via HNN binomial lifts in [C642](../claims/Yin_C_A0642_v1.md#decision-reviewed-all-precisions)) into a single integral matrix to test fixed-size complexity scaling and single-matrix divergence ($\mathcal P_G(A)=-\infty$) for `A0006 v2`.
Three benchmarks define the current frontier:
- **Growing-complexity spectral accuracy (`C761`, `C762`):** On single finitely presented groups satisfying all-power modular stable finiteness $\mathrm{SF}_+^\infty$, positive integral matrices $K\equiv I_t\pmod r$ achieve prescribed Mahler-measure loss $\log\delta\le\mathcal P(K)/t\le\log\delta+O_m(N^{-m})$ ($e^{-N/2}\le\delta\le 1$) at polynomial coefficient cost—already at scalar size $t=1$ when torsion is allowed, and in growing matrix size $t$ on torsion-free groups ([C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests), sharpening the three-dimensional line lifts of [C607](../claims/Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) and [C608](../claims/Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts)).
- **Reverse fixed-size implication to `A0001` (`C608(4)`):** Any uniform fixed-size lower bound of order $-\|Y\|_{\ell^1}^\alpha$ with fixed $0\le\alpha<1/22$ across two-generator torsion-free groups implies complex strong Atiyah (`A0001`), because failure of `A0001` supplies a half-trace projection compressing growing torsion-free losses to fixed size ([C500](../claims/Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss)).
- **Linear-circuit divergence thresholds (`C482`, `C616`, `C735`):** Existence of a single $\mathcal P_G=-\infty$ witness reduces to a linear circuit of complexity $n$ whose negative logarithm exceeds $O(n\log^2 n/\log\log n)$ with torsion allowed ([C616](../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations)) or $O(n\log^2(2+n))$ in the torsion-free class under $\neg\mathsf A$ via first-return shift operators ([C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns)).

<a id="modular-factorizations-with-many-rows"></a>
<a id="fourier-coefficients-of-a-specified-output"></a>
<a id="trace-loss-for-layered-matrices"></a>
<a id="a-common-row-at-several-moduli"></a>
<a id="one-target-at-all-powers-of-a-prime"></a>
## Central Obstruction and Key Open Points

On torsion-free groups without assuming $\neg\mathsf A$, mod-$2$ augmentation rules out reducing the growing-size matrices of [C480](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) or [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests) to fixed size by stable integral basis changes ([C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination)), four- and eight-cycle girth bounds block bounded-intermediate-width rectangular modular compression ([C564](../claims/Yin_C_A0564_v1.md#decision-reviewed-modular-products)), and common-row multi-modulus sharing is capped at $(1+o(1))\sqrt m$ ([C605](../claims/Yin_C_A0605_v1.md#decision-reviewed-common-row), [C609](../claims/Yin_C_A0609_v1.md#decision-reviewed-weighted-lines), [C610](../claims/Yin_C_A0610_v1.md#decision-reviewed-balanced-composite)).
For single-matrix divergence, [C617](../claims/Yin_C_A0617_v1.md#decision-reviewed-three-permutations) proves a matching $\Omega(n\log^2 n/\log\log n)$ lower bound on position-preserving three-permutation circuit implementations, Fourier/coset-crossing bounds constrain sparse gates ([C570 v2](../claims/Yin_C_A0570_v2.md#decision-reviewed-active-labels), [C573](../claims/Yin_C_A0573_v1.md#decision-reviewed-fourier-loss), [C584](../claims/Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets)), and [C764](../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) rules out unbounded denominator $q$ in $TP=q^{-1}(1-b)P$ across bounded translates of fixed cyclic functions with a fixed affiliated right factor $P$.

## Next Discriminating Step and Decision Conditions

1. **Fixed-size torsion-free compression versus sub-polynomial lower bound ([C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination), [C608(4)](../claims/Yin_C_A0608_v1.md#consequence-for-fixed-size-on-torsion-free-groups), [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests)).**
   Test whether a size-$1$ or size-$2$ unimodular-augmentation torsion-free matrix can absorb growing-width modular pivots without torsion idempotents, or whether fixed-size torsion-free determinants obey a sub-polynomial bound $-\|Y\|_{\ell^1}^\alpha$ ($\alpha<1/22$, which would settle `A0001`).
2. **Non-position-preserving two-factor variation beyond `C617` and `C764`.**
   Test whether varying both factors simultaneously in [C642](../claims/Yin_C_A0642_v1.md#decision-reviewed-all-precisions) across noncommuting cyclic directions lowers circuit gate count below $O(n\log^2 n/\log\log n)$ (`C616`); pause circuit-compression improvements if two-factor variation still incurs linear gate overhead per precision digit.

## Evidence Pointers

- Multi-prime polynomial losses, fixed-size barriers, and sharp spectral cost: [C477](../claims/Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression)–[C480](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss), [C500](../claims/Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss), [C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination), [C564](../claims/Yin_C_A0564_v1.md#decision-reviewed-modular-products), [C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts), [C605](../claims/Yin_C_A0605_v1.md#decision-reviewed-common-row), [C607](../claims/Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines)–[C610](../claims/Yin_C_A0610_v1.md#decision-reviewed-balanced-composite), [C613](../claims/Yin_C_A0613_v1.md#decision-reviewed-integer-vector-counts), [C761](../claims/Yin_C_A0761_v1.md#decision-reviewed-congruences-and-cuts), [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests) ([R714](../audits/reviews/Yin_R_A0714_v1.md#finding)), and [L102](../ledger/Yin_L_A0102_v1.md).
- Linear-circuit thresholds, all-precision HNN lifts, and cyclic-function bounds: [C482](../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template), [C485](../claims/Yin_C_A0485_v1.md#decision-reviewed-necessary-cancellations), [C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit), [C524](../claims/Yin_C_A0524_v1.md#decision-reviewed-initial-logarithms), [C530](../claims/Yin_C_A0530_v1.md#decision-reviewed-jet-and-shift), [C570 v2](../claims/Yin_C_A0570_v2.md#decision-reviewed-active-labels), [C573](../claims/Yin_C_A0573_v1.md#decision-reviewed-fourier-loss), [C574](../claims/Yin_C_A0574_v1.md#decision-reviewed-variational-fourier), [C584](../claims/Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets), [C599](../claims/Yin_C_A0599_v1.md#decision-reviewed-cyclic-coordinates), [C616](../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations), [C617](../claims/Yin_C_A0617_v1.md#decision-reviewed-three-permutations), [C642](../claims/Yin_C_A0642_v1.md#decision-reviewed-all-precisions), [C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) ([R686](../audits/reviews/Yin_R_A0686_v1.md#finding)), [C764](../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) ([R716](../audits/reviews/Yin_R_A0716_v1.md#finding)), [L103](../ledger/Yin_L_A0103_v1.md), [L104](../ledger/Yin_L_A0104_v1.md), and [L109](../ledger/Yin_L_A0109_v1.md).
