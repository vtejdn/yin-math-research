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
| priority | With growing-complexity spectral accuracy settled on single stably finite finitely presented groups (C761 and C762) and fixed-right-factor cyclic residual compression excluded (C764), focus on the fixed-size torsion-free Mahler-measure barrier versus scalar fields and on circuit-complexity overhead beyond C616, C617, C735, and Yin_S_A0039. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0013](Yin_S_A0013.md#route) | Promoted from Yin_S_A0013 to an independent root route for multi-prime simultaneous compression and linear-circuit complexity, while single-prime $p$-adic completion and direct-power radical tests proceed in Yin_S_A0037. |
| feedback | [Yin_S_A0024](Yin_S_A0024.md#current-question) | Refuting the uniform $-C_G k\log(2+\|A\|_{\ell^1})$ bound led to combining rank-deficient factorizations across distinct primes. |
| feedback | [Yin_S_A0023](Yin_S_A0023.md#current-question-and-mechanism) | Spectral mass near rational values of large denominator lowers $\mathcal P_G$ only when multi-scale realization overhead stays sublinear in the accumulated negative logarithm. |

## Current question

Suppose a common target on \(t\) coordinates factors modulo \(p\) through \(d_p<t\) coordinates across many distinct primes \(p\) with product \(q=\prod_p p\).
Using diagonal pivots \(pI_{d_p}\) at each prime divides the Schur complement by \(q\) at positive pivot cost \(\sum_p d_p\log p\), as realized via the [common involution and integral lift of C478](../claims/Yin_C_A0478_v1.md#combining-the-congruences).
The central question for `A0006 v2` is whether multi-prime or prime-power modular compression can survive fixed-size torsion-free embedding without matrix-size growth, or compress its linear-circuit gate overhead below the threshold for a single \(\mathcal P_G(A)=-\infty\) witness.

## Inputs and obstruction

With torsion allowed, [C477](../claims/Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression) and [C478](../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) produce rational-group-ring units of size \(1\) on one finitely presented group with negative logarithm polynomial in \(\|A\|_{\ell^1}\).
On torsion-free groups, [C479](../claims/Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) and [C480](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) attain polynomial loss per coordinate only in growing matrix sizes.
The [augmentation elimination bound C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination) proves that even stable integral changes of basis with an arbitrary lower-right block cannot reduce the [L102](../ledger/Yin_L_A0102_v1.md#a-triangular-choice-of-the-desired-output) or [C480](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) matrices to fixed size, since mod-\(2\) augmentation already forces retaining the full target dimension.
This closes integral-basis pivot reduction on those families, complementing the exploratory minor and link limits of [L102](../ledger/Yin_L_A0102_v1.md#a-limitation-of-triangular-submatrices) and the free-path and cyclic-pivot bounds of [C501](../claims/Yin_C_A0501_v1.md#decision-reviewed-path-ranks) and [C510](../claims/Yin_C_A0510_v1.md#decision-reviewed-cyclic-pivots).
Under failure of complex strong Atiyah (`A0001`), by contrast, the half-trace projection compresses dense torsion-free matrices to fixed size at polylogarithmic trace cost ([C500](../claims/Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss)).

For a single divergent matrix (\(\mathcal P_G=-\infty\)), [C482](../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) (allowing torsion) reduces existence of a fixed-template divergence witness to a linear circuit of complexity \(n=2k+3s\) whose negative logarithmic integral exceeds \(n\log^2(2+n)\log\log(4+n)\) in order.
Under failure of `A0001`, [C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) establishes the corresponding torsion-free circuit threshold at \(n\log^2(2+n)(1+\log\log(4+n))^4\).
Direct line-group implementations face independent-degree obstructions ([L103](../ledger/Yin_L_A0103_v1.md#independent-degrees-in-the-support)), off-line cancellation counts ([C485](../claims/Yin_C_A0485_v1.md#decision-reviewed-necessary-cancellations)), fixed-projection support bounds ([L104](../ledger/Yin_L_A0104_v1.md#gate-costs-and-support)), row-sparsity lower bounds of order \(tN^{3/2}\) ([C524](../claims/Yin_C_A0524_v1.md#decision-reviewed-initial-logarithms)), and prime-erasure bounds on sparse direct-product gates ([C530](../claims/Yin_C_A0530_v1.md#decision-reviewed-jet-and-shift)).

## Modular factorizations with many rows

When a rectangular modular product has a fixed right-hand column count while both row counts grow, [C564](../claims/Yin_C_A0564_v1.md#decision-reviewed-modular-products) yields a fixed-size square Gram matrix.
However, its four-cycle and eight-cycle link counts rule out positive rank gains through bounded intermediate dimension at polynomial support cost and exponential modulus.
Avoiding this Kesten–McKay-type girth barrier requires intermediate dimension and shared product labels to grow together while keeping top archimedean singular values bounded.

## Fourier coefficients of a specified output

Even a single controlled-bit gate of [C482](../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) has small individual Fourier coefficients.
Realizing such an operation by a fixed linear system on a positive-trace input projection is constrained by the active-label table bounds of [C570 v2](../claims/Yin_C_A0570_v2.md#decision-reviewed-active-labels) (with the zero-address hypothesis corrected per [R515](../audits/reviews/Yin_R_A0515_v1.md#the-scalar-test-and-its-missing-hypothesis)).
The weighted Fourier-support decay criterion of [C573](../claims/Yin_C_A0573_v1.md#decision-reviewed-fourier-loss) and the double-coset support restriction of [C574](../claims/Yin_C_A0574_v1.md#decision-reviewed-variational-fourier) impose further lower bounds on approximate outputs.

<a id="powers-of-the-error-in-a-modular-inverse"></a>
<a id="relations-over-the-completion-at-a-prime"></a>
## Comparing the two evaluations

On a single group without direct-power hypotheses, this route retains the multi-prime coset-crossing lower bound [C584](../claims/Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets) on efficient linear circuits and the simultaneous coprime singular-lift rank-loss additivity theorem [C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts).
Placewise Gaussian-integer and dyadic Hadamard-butterfly cross-term diagnostics for low-\(\ell^1\) lifts remain recorded in [L109](../ledger/Yin_L_A0109_v1.md#fixed-base-placewise-splittings-and-dyadic-hadamard-butterfly-cross-terms).
All single-prime modular-inverse error-power filtrations, \(p\)-adic-to-affiliated rational evaluation homomorphisms, direct-power forest selections, and locally finite or sofic-radical character bounds ([C581](../claims/Yin_C_A0581_v1.md#reduction-modulo-an-integer)–[C584](../claims/Yin_C_A0584_v1.md#one-sided-inverses-at-increasing-precision), [C587](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations), [C591 v2](../claims/Yin_C_A0591_v2.md#statement), [C592](../claims/Yin_C_A0592_v1.md#decision-reviewed-finite-orbits), [C594](../claims/Yin_C_A0594_v1.md#decision-reviewed-arbitrary-action), [C595](../claims/Yin_C_A0595_v1.md#decision-reviewed-finite-lattices), [C597](../claims/Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier), [C600](../claims/Yin_C_A0600_v1.md#decision-reviewed-diagonal-products)–[C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations), [C604](../claims/Yin_C_A0604_v1.md#decision-reviewed-higher-precision), and [C614](../claims/Yin_C_A0614_v1.md#the-two-projections-for-an-involution)) are consolidated in [Yin_S_A0037](Yin_S_A0037.md#route).

## Trace loss for layered matrices

For three-term-per-row layered matrices, two cyclic coordinates in [C599](../claims/Yin_C_A0599_v1.md#decision-reviewed-cyclic-coordinates) remove the \(\log\log n\) factor of [C482](../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template), reaching \(O(n\log^2(2+n))\) in general and \(O(n\log(2+n))\) at bounded layer depth.
Grouped binary-switch selection in [C616](../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations) lowers the general torsion-allowed circuit threshold further to \(O(n\log^2 n/\log\log n)\).
Conversely, [C617](../claims/Yin_C_A0617_v1.md#decision-reviewed-three-permutations) proves a matching \(\Omega(n\log^2 n/\log\log n)\) lower bound for direct representations preserving the three permutation matchings up to small rank and \(L^2\) errors, leaving only non-position-preserving intertwiners ([L109](../ledger/Yin_L_A0109_v1.md#four-corner-rectangle-tensor-prices-for-nonabelian-fourier-intertwiners)).

### First returns with a torsion-free coefficient group

On the torsion-free class under failure of `A0001`, first-return shift operators in [C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) ([R686](../audits/reviews/Yin_R_A0686_v1.md#finding)) lower the torsion-free circuit threshold from [C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) to \(O(n\log^2(2+n))\).
In addition, the two-independent-clock prefix carry of [C737](../claims/Yin_C_A0737_v1.md#keeping-one-term-in-the-row-of-powers) eliminates starting-position selection overhead for rows of powers ([Yin_S_A0044](Yin_S_A0044.md#torsion-free-descent-by-keeping-a-single-iterate)).

## A common row at several moduli

Sharing one group-polynomial pair across distinct moduli in [C605](../claims/Yin_C_A0605_v1.md#decision-reviewed-common-row) is restricted by finite-quotient left-multiple tests and alphabet-frequency bounds.
Similarly, [C609](../claims/Yin_C_A0609_v1.md#decision-reviewed-weighted-lines) rules out gaining a second modular digit by reweighting full projective line lists, and [C610](../claims/Yin_C_A0610_v1.md#decision-reviewed-balanced-composite) caps balanced-composite moduli at \((1+o(1))\sqrt m\) for alphabet size \(m\).

## A shorter lift using distinct products

Using three-dimensional line geometry of output size \(O(p^7)\), intermediate size \(O(p^6)\), and at most \(O(p^6)\) distinct product labels per entry ([C607](../claims/Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines), subject to the one-sided integer-vector lower bound \(\Omega(X^7/\log X)\) of [C613](../claims/Yin_C_A0613_v1.md#decision-reviewed-integer-vector-counts)), [C608](../claims/Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) controls coefficient norms across primes by binary expansion and independent lifts.
On one finitely presented torsion-free group this yields unconditional per-coordinate loss \(\Omega\bigl((x\sqrt{\log x})^{1/22}\bigr)\) at \(\ell^1\)-budget \(x\) in growing matrix sizes, while on one finitely presented group with torsion it yields scalar loss \(\Omega\bigl((x\sqrt{\log x})^{1/29}\bigr)\).
Crucially, [C608 (4)](../claims/Yin_C_A0608_v1.md#consequence-for-fixed-size-on-torsion-free-groups) proves a sub-polynomial fixed-size implication in the reverse direction: any uniform fixed-size lower bound of order \(-\|Y\|_{\ell^1}^{\alpha}\) with one fixed \(0\le\alpha<1/22\) across two-generator torsion-free groups implies complex strong Atiyah (`A0001`).

## One target at all powers of a prime

For central \(c=1-s\), [C642](../claims/Yin_C_A0642_v1.md#decision-reviewed-all-precisions) ([R593](../audits/reviews/Yin_R_A0593_v1.md#support-and-signed-cancellations)) lifts \(cI_t=UV+pD\) via binomial expansion and one HNN extension to all prime-power precisions \(p^a\).
Its kernel calculation places at least \(t-b\) of positive singular mass in \((0,2p^{-a}]\) on a fixed-row integral residual, while proving linear gate-count lower bounds whenever the fixed right factor has exponential-path separation or a square-summable right inverse of tail exponent greater than two.
Moreover, [C764](../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) ([R716](../audits/reviews/Yin_R_A0716_v1.md#finding)) closes the fixed-right-factor cyclic-function compression alternative altogether.
For any fixed nonzero affiliated subgroup matrix \(P\) and infinite-order \(b\), any relation \(TP=q^{-1}(1-b)P\) (even up to small rank error) built from a bounded number of translated functions in a fixed finite list on moving cyclic subgroups forces \(q\) to stay bounded.
Rare-character two-group projections avoiding this residual proceed separately in [Yin_S_A0039](Yin_S_A0039.md#current-question).

## Sharp spectral cost with growing complexity

Using the common central generator of [Yin_S_A0048](Yin_S_A0048.md#a-common-word-and-the-product-question), [C761](../claims/Yin_C_A0761_v1.md#decision-reviewed-congruences-and-cuts) and [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests) ([R714](../audits/reviews/Yin_R_A0714_v1.md#finding)) construct positive integral matrices \(K\equiv I_t\pmod r\) on single finitely presented groups satisfying \(\mathrm{SF}_+^\infty\) with prescribed Mahler-measure accuracy:
\[
   \log\delta\le\mathcal P(K)/t\le\log\delta+O_m(N^{-m})
   \qquad\bigl(e^{-N/2}\le\delta\le 1,\ 1\le r\le e^{N/10}\bigr).
\]
This bound holds for each fixed \(m\ge 1\) and all sufficiently large even \(N\) at coefficient cost polynomial in \(N\) and \(r\).
A scalar (\(t=1\)) already suffices on a two-generator finitely presented group with exponent-\(4\) class-\(2\) finite subgroups of unbounded order, whereas the torsion-free finitely presented example still requires growing matrix size \(t\).

## Next step and decision conditions

1. **Fixed-size torsion-free Mahler-measure barrier versus scalar fields ([C608 (4)](../claims/Yin_C_A0608_v1.md#consequence-for-fixed-size-on-torsion-free-groups), [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests)).**
   Suspend accuracy-only refinements to [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests) and test whether a fixed-size torsion-free matrix (\(t=1\) or \(t=2\) over a single finitely presented torsion-free group) can absorb growing-width modular pivots without torsion projectors ([C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination)).
   In the opposite direction, establishing a sub-polynomial fixed-size lower bound \(-\|Y\|_{\ell^1}^\alpha\) (\(\alpha<1/22\)) across two-generator torsion-free groups would settle `A0001` via [C608 (4)](../claims/Yin_C_A0608_v1.md#consequence-for-fixed-size-on-torsion-free-groups).
2. **Circuit-complexity overhead beyond fixed-right-factor cyclic sums ([C616](../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations), [C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns), [C764](../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions), [Yin_S_A0039](Yin_S_A0039.md#route)).**
   Test whether simultaneously varying both factors in [C642](../claims/Yin_C_A0642_v1.md#decision-reviewed-all-precisions) or multiplying cyclic functions across noncommuting directions escapes the bounded-denominator obstruction of [C764](../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) with gate overhead strictly below \(O(n\log^2 n/\log\log n)\) ([C616](../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations)) and torsion-free \(O(n\log^2(2+n))\) ([C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns)).
   Redirect toward positive operator-analytic lower bounds ([Yin_S_A0035](Yin_S_A0035.md#route)) if two-factor variation still incurs linear gate count per precision digit.
