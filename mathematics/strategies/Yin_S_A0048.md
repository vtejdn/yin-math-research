---
author: Yin
---
# The omitted triangle words in central quotients and unitary representations

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Produce a hyperlinear image retaining an omitted triangle word, or show that arbitrary unbounded-dimension approximate unitary representations must collapse it. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Test split omitted-word quotient pairs for direct-product permanence in Branch 1 and decide $\mathrm{EF}^\infty$ versus $D^\infty$ on un-enlarged negative-determinant base and central-extension groups in Branch 2. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Compare omitted-zero logarithms across central characters, coefficient norms, and pre-shear hyperbolic base groups (D96 and D100) while keeping matrix template complexity fixed. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | The test at individual finite-order characters is on hold under the [retirement decision](../tasks/Yin_T_A0005_v1.md#decision-temporary-retirement). |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Test complex rank integrality on the torsion-free infinite cyclic central extension via the character distribution of twisted matrix ranks. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test complex rank integrality on the finitely presented torsion-free Property-(T) central extension (C756 and C765) whose rational and finite-quotient tests miss free-kernel homology classes. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Test whether a rational projection over the central extension can have nonconstant fiber trace along the infinite-order central generator. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test \(\mathrm{EF}_p\), C1094 localization and C766 vanishing on C755 and C765 with S40, and compare the unbounded-dimensional tests with the spread in C1088(4) for A0007 v4. For A0008 v2 test the split quotient pairs with S37. For torsion-free A0006 and A0001 test the loss of closed range at decreasing slopes in C1957 and the common failure of orbit frames in C1958. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0046](Yin_S_A0046.md#route) | Promoted to an independent root route carrying un-sheared punctured-triangle and central-extension base groups where $\mathcal P < 0$ and $\mathrm{SF}_+^\infty$ already hold prior to the deficient-inverse retraction, together with pre-shear logarithm-to-complexity scaling tests (D96 and D100). |
| feedback | [Yin_S_A0040](Yin_S_A0040.md#route) | Supplies the decisive un-enlarged base-group $\mathrm{EF}^\infty$-versus-$D^\infty$ separation test for Branch 2 after C753-C755 separated $\mathrm{SF}_+^\infty$. |
| feedback | [Yin_S_A0033](Yin_S_A0033.md#route) | Consolidates unbounded-dimension non-projective Hilbert-Schmidt unitary perturbation tests violating C1088(4) spectral spread onto a single central omitted-triangle word $z$ after Yin_S_A0033 paused. |
| feedback | [Yin_S_A0103](Yin_S_A0103.md#route) | Consolidates counterexample-side testing of whether finite group-ring matrices on C756 and C765 can follow a nonconstant affine central-arc rank branch (C1166) after Yin_S_A0103 and Yin_S_A0102 paused. |
| feedback | [Yin_S_A0037](Yin_S_A0037.md#route) | Every $D$-positive quotient kills the single universal center $z$ of C757, requiring split omitted-word quotients before central identification to test direct-product permanence. |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Nonconstant fiber trace of a rational projection along the infinite-order central generator $z$ would yield a single divergent torsion-free Gram matrix via C694. |

<a id="the-free-kernel-and-the-labels"></a>
<a id="the-hyperbolic-input"></a>
<a id="the-central-quotients"></a>
## Breakthrough Target and Mechanism

This main strategy (promoted from completed predecessor [Yin_S_A0046](Yin_S_A0046.md#route)) studies the un-sheared punctured four-dimensional polynomial-label triangle complexes and their central extensions where $\mathcal P<0$ and $\mathrm{SF}_+^\infty$ hold simultaneously prior to any wreath or HNN shear:
- **Property-(T) diffuse hyperbolic and central-extension benchmark (`C753`–`C757`, `C765`, `BMM26`):** Separating tip-link components by determinant in the girth-$>100$ truncated matrix complex produces a finitely presented torsion-free diffuse hyperbolic Property-(T) group $H_p$ and its Property-(T) infinite-cyclic central extension $H$ (identifying marked omitted triangle boundaries with central $z$ satisfying $(1-z)I_n=UV$ mod $p$, $m<n$, over a bounded Neumann--Reeves section cocycle), both satisfying $\mathrm{SF}_+^\infty$ over all stably finite coefficient rings while attaining $\mathcal P<0$ ([C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), [C756](../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation), [C765](../claims/Yin_C_A0765_v1.md#decision-reviewed-determinant-levels)); audited [BMM26-U001](../audits/literature/BMM26/Yin_U001.md#bmm26-section-8) (`arXiv:2612.29630v1`) resolves complex strong Atiyah on the torsion-free word-hyperbolic base $H_p$ under its §8.1 reduced-assembly inputs, isolating complex rank-integrality and denominator questions strictly onto the non-hyperbolic central extensions $H$ and $H/\langle z^l\rangle$.
- **Trivial-character vanishing versus $p$-adic completion (`C761`, `C766`):** Cutting inputs at the trivial central character $\theta=0$ and outputs at varying $\theta$ yields a graded polynomial injection without $D(H)$ and equates zero in the mod-$p$ matrix-inversion completion $\mathcal E_p$ with vanishing to all orders in measure near $\theta=0$ under quotient $\mathrm{EF}_p(Q)$ and localization-kernel idempotence ([C766](../claims/Yin_C_A0766_v1.md#decision-reviewed-central-coefficients)).
- **Quantitative unitary trace stability (`C760`):** Across the Property-(T) omitted-word systems where every marked word dies in all sofic quotients, unmarked relator error $\eta$ and normalized Hilbert--Schmidt distance $h$ bound marked trace variation by $C_q(\eta+h^2)$ ([C760](../claims/Yin_C_A0760_v1.md#decision-reviewed-unitary-comparison)).

For the ordinary complex calculation over the central quotients of [C756](../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation), [C1166](../claims/Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) leaves finitely many affine alternatives with integer slopes and intercepts at a fixed rank bound.
The central average at order \(l\) gives a denominator dividing \(l^2\).
A nonintegral individual rank at any such character already violates [A0005](../tasks/Yin_T_A0005_v1.md#contract) by multiplying the matrix by that central character projection.
Test for this loss of integrality within individual characters before taking the average.
[C1358](../claims/Yin_C_A1358_v1.md#the-estimate-on-the-legs) gives a sufficient bound on the leg coefficients line by line, uniform even for arbitrary unitary multipliers.
On the full complex [C1360](../claims/Yin_C_A1360_v1.md#genericity-with-prescribed-columns) allows fixed marks and varies the remaining integral lifts to settle the indicated scalar shifts.
On individual levels [C1363](../claims/Yin_C_A1363_v1.md#points-marks-and-zero-columns) counts common zero columns for the original interpolation arrays.
For its [integral lifts](../claims/Yin_C_A1358_v1.md#integral-lifts-and-their-ranks) the intermediate width \(am\) is the complex rank at every character.
Separate the test on the entrywise lifts of the original coefficients from the test on the integral correction after subtracting \((1-\zeta)I\) and dividing by \(p\).
For the infinite center, [C1168](../claims/Yin_C_A1168_v1.md#decision-reviewed-hardy-dimensions) keeps the degrees of the translations bounded after taking the closed range on the circle.
Its ordered projection argument requires a section cocycle with values in \(\{0,1\}\).
The bounded integral section of C756 alone gives no such normalization.
For comparison, [C1177](../claims/Yin_C_A1177_v1.md#decision-reviewed-special-twists) gives integrality at every character of a torsion-free virtually compact special base.
There a quotient preserving the integral cocycle has elementary amenable image and the kernel has an ordinary approximation by groups satisfying the determinant bound.
A base with no nontrivial elementary amenable quotient cannot use this step for a nonzero extension class.

For a finite central \(p\)-subgroup, [C1089](../claims/Yin_C_A1089_v1.md#decision-reviewed-central-modular) tests a modular factorization at each character with the full multiplicity in its reduced cyclotomic polynomial.
It gives a single integral pivot congruent to the identity modulo \(p\), with simultaneous lower bounds on the kernel dimensions at those characters.
[C1090](../claims/Yin_C_A1090_v1.md#decision-reviewed-prescribed-kernels) and [C1091](../claims/Yin_C_A1091_v1.md#decision-reviewed-line-precision) cover every nontrivial finite order of the central generator of the original examples at the construction prime, including order two in characteristic two.
The grid for that prime works modulo four.
The inverse requirement fails and there is a rationally invertible integral matrix with negative logarithm.
With smaller grids C1091 works at arbitrary precision and produces a single finitely presented group \(P\) for every modulus.
For that construction even one prime with the inverse requirement forces the image of the center generator to have order one or infinity.
[C1094](../claims/Yin_C_A1094_v1.md#decision-reviewed-valued-specializations) distinguishes the rationalized completion of the restricted product \(L_0\), stably finite on all powers, from its completed specializations at unit values \(\lambda\ne1\) of the common center.
Even faithful such specializations into complete valued algebras lose all exact points after taking the norm closure of the localization at \(1-z\).

## Central Obstruction and Key Open Points

1. **For `A0008 v2` Branch 2 ($\mathrm{EF}^\infty\stackrel{?}{\Longrightarrow}D^\infty$):** Saturated mod-$p$ minors are excluded ([C761](../claims/Yin_C_A0761_v1.md#a-saturated-minor-is-impossible)) and full polynomial-translate localization destroys scalar direct finiteness ([C758](../claims/Yin_C_A0758_v1.md#decision-reviewed-properly-infinite-localization)), while closing $\mathrm{EF}_p(H)$ via `C766` requires excluding nonzero expressions in $\mathcal E_p(H)$ that vanish to all orders in measure at $\theta=0$ and accounting for free-kernel abelianization classes invisible to rational augmentation truncations but detected in residue characteristic $p$ (`C765`).
2. **For `A0007 v4` (`hyperlinear => D(G)`):** Eight-variable finite-$p$-group coordinate representations detect each free-product family separately while killing explicit adjacent-copy and missing-direction infinite-order elements on the full `C765` level ([C767 v2](../claims/Yin_C_A0767_v2.md#decision-reviewed-coordinate-module)), and upgrading `C760`'s quadratic stability and `C765`'s $1/\sqrt 8$ link gap to exclude unbounded-dimension non-exact unitary models remains open.
3. **For `A0008 v2` Branch 1 ($D(Q_1)\wedge D(Q_2)\stackrel{?}{\Longrightarrow}D(Q_1\times Q_2)$):** The single universal center $z$ of [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center) is killed by *every* $D$-positive image (via `C752`'s two-term bound), so diagonal product tests cannot use `C757` unchanged.

## Next Discriminating Step and Decision Conditions

1. **Test $\mathrm{EF}_p$ and algebraic tensor filling on the un-enlarged `C755`/`C765` bases (`A0008 v2` Branch 2).**
   Test the algebraic tensor-filling comparison [C766 (17)](../claims/Yin_C_A0766_v1.md#the-coefficient-of-the-central-difference-from-a-filling) and all-order vanishing-in-measure exclusion at $\theta=0$: proving $\mathrm{EF}^\infty$ on any of these $\mathcal P<0$ groups refutes $\mathrm{EF}^\infty\Longrightarrow D^\infty$, whereas exhibiting a nonzero $\ker\mathrm{ev}_p$ witness advances $\mathrm{EF}^\infty\Longrightarrow D^\infty$ with [Yin_S_A0040](Yin_S_A0040.md#route).
   The finite quotients of unbounded \(p\)-power order cannot supply a sequence of positive evaluation tests for the infinite center.
   Test whether an exact point survives on the algebraic localization at \(1-z\) before the norm closure in C1094, or whether the finite modular factorizations already obstruct every such point.
2. **Hyperlinear image versus all-dimension unitary collapse (`A0007 v4`, consolidating paused [Yin_S_A0033](Yin_S_A0033.md#route)).**
   Test finite-quotient maps detecting the adjacent-copy power missed by `C767 v2` or unbounded-dimension non-projective unitary approximations violating `C1088(4)` spectral spread while keeping $z$ nontrivial (necessarily carrying uniform diagonal-intertwining defect $\varepsilon(U_s)>0$ by [L167 Proposition 1](../ledger/Yin_L_A0167_v1.md#structural-blind-spots-of-bare-noncommutative-spaces-on-discrete-group-rings-and-quantitative-diagonal-intertwining-separation-of-soficity), which would refute `hyperlinear => D(G)`), against an all-dimension normalized Hilbert--Schmidt collapse bound extending `C760` and `C765`.
3. **Finite-support central-arc realization (`A0004`), split omitted-word quotient pairs (`A0008 v2` Branch 1, with [Yin_S_A0037](Yin_S_A0037.md#route)), and pre-shear logarithm scaling (`A0006 v2`).**
   Test on `C756` and `C765` whether a finite group-ring matrix can realize a nonconstant affine central-arc branch of `C1166`, quotient out complementary subsets of omitted triangle words prior to central identification to test $D(Q_1)\wedge D(Q_2)$ while $Q_1\times Q_2$ retains the combined deficit, and compare the pre-shear regular logarithm on punctured hyperbolic base groups against [C479](../claims/Yin_C_A0479_v1.md#factorization-over-the-group-algebra) via two-copy graph folds and Vandermonde conjugate retractions ([D96](../drafts/Yin_D_A0096.md#the-regular-tree-comparison), [D100](../drafts/Yin_D_A0100.md#retractions-with-a-free-kernel)).
   For A0005, [C1403](../claims/Yin_C_A1403_v1.md#decision-reviewed-assembly-bound) bounds the denominator uniformly for each dimension and torsion bound.
   [C1404](../claims/Yin_C_A1404_v1.md#decision-reviewed-optimal-denominator) attains it on cyclic central extensions with finite-support denominator exactly the central order.
   Thus even arbitrarily large prime exponents in projection traces can disappear at finite support.
   For the torsion-free extension, on 26 December 2026 [C1955](../claims/Yin_C_A1955_v1.md#decision-reviewed-local-positive-spectrum) reduced variation under \(\liminf b(s)/s<\infty\) to a continuous piecewise polynomial profile with finitely many alternatives after capping the rank.
   Changing the derivative of order \(j\) forces positive singular mass in windows around the change, with positive upper limit after division by \(s^{j+1}\).
   In the affine case [C1957](../claims/Yin_C_A1957_v1.md#decision-reviewed-single-quotient) forces a nonclosed range at a rational point where the slope decreases.
   Closed range on one quotient of the center, with the order fixed at a given column bound, suffices for integral group rank under that same linear bound.
   The linear bound itself can fail for a power of a central difference.
   Test whether one can preserve the ranks almost everywhere while replacing the matrix by one with this bound, or obtain the sign restriction for families with slower decay.
   Without a gap assumption [C1958](../claims/Yin_C_A1958_v1.md#decision-reviewed-orbit-frames) requires a single character where every admissible list fails the lower frame bound if the rank varies essentially.
   Test this simultaneous failure using the finite group supports of the original columns.
   Curtail continuation of the displayed outer inverse alone and of single diagonal coefficients, since the finite two-by-two example obstructs both arguments even with constant total rank.
   The individual finite-order denominator question stays with paused [S36](Yin_S_A0036.md#route).

## Evidence Pointers

- Free-kernel hyperbolic complexes, central extensions, `BMM26` hyperbolic-base rank integrality, pre-shear scaling drafts, and Property-(T) determinant levels: [BMM26-U001](../audits/literature/BMM26/Yin_U001.md#bmm26-section-8), [C479](../claims/Yin_C_A0479_v1.md#factorization-over-the-group-algebra), [C753](../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels)–[C758](../claims/Yin_C_A0758_v1.md#decision-reviewed-properly-infinite-localization), [C765](../claims/Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) ([R717](../audits/reviews/Yin_R_A0717_v1.md#finding)), [C1166](../claims/Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials), [D96](../drafts/Yin_D_A0096.md#the-regular-tree-comparison), [D100](../drafts/Yin_D_A0100.md#retractions-with-a-free-kernel), and [NR97](../audits/literature/NR97/readme.md#yin).
- Unitary stability, compact-model spectral spread, diagonal-intertwining separation, central-character vanishing order, and eight-variable finite-quotient kernels: [C759](../claims/Yin_C_A0759_v1.md#decision-reviewed-single-triangle), [C760](../claims/Yin_C_A0760_v1.md#decision-reviewed-unitary-comparison) ([R712](../audits/reviews/Yin_R_A0712_v1.md#finding)), [C761](../claims/Yin_C_A0761_v1.md#a-bounded-central-cocycle-and-the-cost-of-a-vertical-boundary) ([R713](../audits/reviews/Yin_R_A0713_v1.md#central-layers-and-the-adjoint-requirement)), [C766](../claims/Yin_C_A0766_v1.md#decision-reviewed-central-coefficients) ([R718](../audits/reviews/Yin_R_A0718_v1.md#finding)), [C767 v2](../claims/Yin_C_A0767_v2.md#decision-reviewed-coordinate-module) ([R719](../audits/reviews/Yin_R_A0719_v1.md#the-failure-in-degree-four), [R720](../audits/reviews/Yin_R_A0720_v1.md#finding)), [C1088](../claims/Yin_C_A1088_v1.md#a-spectral-test-in-arbitrary-rank), [L167](../ledger/Yin_L_A0167_v1.md#structural-blind-spots-of-bare-noncommutative-spaces-on-discrete-group-rings-and-quantitative-diagonal-intertwining-separation-of-soficity), and [CLL14-U001](../audits/literature/CLL14/Yin_U001.md#directions-and-fourier-coefficients).
- [Character comparisons, higher congruences, and valued specializations](../claims/Yin_C_A1089_v1.md#statement) ([R1046](../audits/reviews/Yin_R_A1046_v1.md#finding)) through [C1094](../claims/Yin_C_A1094_v1.md#decision-reviewed-valued-specializations).
