---
author: Yin
---
# Lower logarithmic tails from rational eigenspaces and random lamp fields

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide whether a fixed finite matrix can combine the negative logarithms of modular examples at indefinitely many scales, with separate tests for torsion-free groups and bounded coefficient norm. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Focus cyclic-extension determinant-class tests on growing-width height truncations \(Y_n=B_n\pi_{\ker D_n}\) as \(n\rightarrow\infty\) and multi-scale projection-angle summability rather than fixed rational-closure projection pairs, while testing infinite-component singular specializations in the counterexample direction. |

## Current question and mechanism

Seek integral matrices with arbitrarily negative omitted-zero logarithms while the size and coefficient norm stay bounded.
For a single injective matrix one must have an infinite negative logarithmic integral.
The [marked nullity result](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) specifies when a persistent loss of rank in a limit supplies an injective witness, including the additional hypotheses on the torsion-free construction.
The other test combines the small determinants with the random shifts studied in [L98](../ledger/Yin_L_A0098_v1.md#period-comparison).
Track the measure of the selected part and the total logarithmic loss on it, using the original group trace.

## Inputs and obstruction

The [size-three family on a fixed torsion-free group](../claims/Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) has determinant \(3^{-m}\) with coefficient norm at least \(3^m\).
The associated size-two example on an overgroup has eigenvalue \(1/3\) of dimension one.
This gives no fractional dimension.
The [tests in L100](../ledger/Yin_L_A0100_v1.md#keeping-the-same-projection) obstruct recoding on a fixed projection.
The [finite component calculation](../ledger/Yin_L_A0100_v1.md#finite-components-in-a-symbolic-system) also pays for rational denominators in proportion to component size.
These two calculations are exploratory.
For the [stopping time in L98](../ledger/Yin_L_A0098_v1.md#what-a-random-exponent-realizes), [C507](../claims/Yin_C_A0507_v1.md#decision-reviewed-sampled-powers) gives the exact rank distance even with arbitrary affiliated coefficients on the other direct factor.
It is half the rank of the spectral part on which the positive contraction is strictly below one.
The distance remains the same for every integer truncation at two or above.
Thus replacing a fixed formula by a rank limit cannot implement this use of the random exponent.
This argument leaves products along the shift and the reversed extension with an abelian kernel to investigate.

The [interval comparison of C509](../claims/Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) treats an infinite cyclic quotient.
A common denominator for the ranks of the integral coefficient matrices suffices to pass determinant class, including for singular inputs, up a finite series of torsion-free abelian extensions.
This applies to a quotient equal to Chen's group.
Without the denominator, test the negative logarithm of the last output after imposing zero on all previous outputs.
The [faithful trace example of C511](../claims/Yin_C_A0511_v1.md#decision-reviewed-noncanonical-transfer) shows why an argument using only the axioms of a faithful trace cannot give the transfer in general.
It differs from the group trace on a generator.
The [limiting projections in C534](../claims/Yin_C_A0534_v1.md#decision-reviewed-cyclic-flags) separate two possible sources of loss in a cyclic pencil.
For an injective pencil, an infinite negative logarithm for the first product of projections suffices for divergence.
The second product can have infinite loss even for a determinant-class pencil with a faithful noncanonical trace.
For a central variable the distinction is measured by a point mass and a punctured logarithmic integral; on the canonical group trace of \(H=(C_2^3)\wr\mathbb Z\), [C634](../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) and [C635](../claims/Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation) prove that transcendental specializations diverge on comeager dense \(G_\delta\) sets while staying finite Haar-almost everywhere on \(\mathbb T\) and Lebesgue-almost everywhere on \(\mathbb R\) and \(\mathbb C\).
Moreover, by [C516](../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) and [C534](../claims/Yin_C_A0534_v1.md#transfer-and-a-central-parameter), any fixed pair of projections \(P,Q\in M_k(R_{\mathbb Q}(K))\) already satisfies \(\mathcal P_K(P-Q)>-\infty\) whenever \(\mathrm{DC}_{\mathbb Z}(K)\) holds, so cyclic-extension divergence under \(\mathrm{DC}_{\mathbb Z}(K)\) requires non-stabilization \(r_n<r\) for all \(n\) with \(\mathcal P_K(Y_n)\rightarrow-\infty\) across growing interval widths \(kn\rightarrow\infty\) in [C509](../claims/Yin_C_A0509_v1.md#statement) display (4).

In the other orientation [C508](../claims/Yin_C_A0508_v1.md#decision-reviewed-conditional-lamp-rates) bounds the excess kernel trace by the lamp degree times the expected largest conditional atom.
For relations divisible by \(q\), regularization at \(\exp(-q)\) detects divergence even on a sequence of singular reductions.
The [matching estimate of C512](../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) gives a positive result using the alternating sums on the quotient graph.
In particular the integral lower bound of one survives for some lamp matrices whose specialization at one vanishes.
Test which configurations of cycles with zero alternating sum survive the phase comparison.

For a normal subgroup satisfying the integral bound of one, [C519](../claims/Yin_C_A0519_v1.md#decision-reviewed-stationary-sections) passes it to the indicated ring of matrices when the graph of the central supports admits stationary partitions into finite sets with vanishing crossing probability.
The moment limit result excludes a realization of C511 along these partitions.
Even when such a partition is impossible, [C520](../claims/Yin_C_A0520_v1.md#decision-reviewed-projection-loss) allows noncentral projections on the finite sets.
For denominator \(d\) and norm bound \(M\ge1\), one estimate uses the internal crossing rank times \(\log(d^4M)\).
Seek examples where the full crossing rank tends to zero but the averaged cost stays bounded away from zero or tends to infinity.

## Locally indicable groups

For an extension with locally indicable quotient the [induction of C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) applies when the coefficient division closure is a division ring and injective square matrices over the coefficient group satisfy determinant class.
For locally indicable groups themselves, [C514](../claims/Yin_C_A0514_v1.md#decision-reviewed-uniform-indicable) gives a uniform lower bound for each fixed complex template, and a computable lower bound depending on size, coefficient norm and a bounded index for integral inputs.
This treats the two parts of the A0006 contract in that class.
The search proves termination without controlling its running time.
For bi-ordered groups [C517](../claims/Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) gives an arithmetic lower bound for the leading coefficient of the Dieudonné determinant.
Its comparison with the analytic determinant in C517 requires two support conditions.
The [orbit argument in S26](Yin_S_A0026.md#mechanism) now replaces these conditions by finite tests on the ordered quotients of convex jumps.
The [full comparison in C551](../claims/Yin_C_A0551_v1.md#decision-reviewed-all-biorders) finishes that route without further conditions on the bi-order.
The [lamp estimate](../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) gives positive ordinary determinant whenever a single indicated quotient has positive ordinary determinant.

## Next step and decision conditions

First examine a crossed product in which every available specialization has a kernel.
Use the regularized estimate together with the rate of disappearance of the kernel terms.
A bounded error in this passage gives a criterion for individual finiteness.
In the opposite direction test operators on infinite components or configurations with varying kernel projections.
The [shifts in C539](../claims/Yin_C_A0539_v1.md#decision-reviewed-shift-power) have a lower bound with optimal power \(1/12000\) of the norm on the indicated scalar ring.
The first angle logarithm in C534 tends to zero at every fixed stage in the example there, yet the limiting logarithms tend to negative infinity across the family.
The individual matrices still have finite logarithms and their norms grow.
The limiting projections lie outside the actual rational regular closure of the coefficient group.
Test whether one fixed integral expression can realize this loss.

For finite stabilizers and the sofic actions in [C542](../claims/Yin_C_A0542_v1.md#decision-reviewed-mask-entropy), entropy controls the effect of measurable finite choices of the Laurent coefficients, uniformly in their values and exponents.
For an infinite stabilizer [C543](../claims/Yin_C_A0543_v1.md#decision-reviewed-common-coordinate) gives a single injective matrix with infinite negative logarithm using measurable coefficients in a torsion-free solvable group von Neumann algebra.
The necessary projections there lie outside the rank closure.
The [conditional realization in C546](../claims/Yin_C_A0546_v1.md#decision-reviewed-integral-masks) puts the same kind of example in a rational rank closure on another group, still without the finite expression needed for the integral question.
A construction must still give an integral matrix with finite support and prove injectivity for the ordinary determinant or remove the kernel for the omitted-zero logarithm.
If a rank jump appears, first check its torsion requirements and its relevance to [Yin_S_A0013](Yin_S_A0013.md#route).
The [direct-power and single-group modular permanence route](Yin_S_A0037.md#route) supplies additional tests on the modular input, while [L109](../ledger/Yin_L_A0109_v1.md#two-mesh-dyadic-projection-product-diagnostics-for-small-singular-value-cascades) isolates the two-mesh dyadic spectral-projection leakage identity required of any finitely supported divergence witness.
From the random-matrix side, interpret the growing-width height truncations \(Y_n=B_n\pi_{\ker D_n}\) of [C509](../claims/Yin_C_A0509_v1.md#statement) display (4) over \(K\wr\mathbb Z\) or \(K\rtimes_\alpha\mathbb Z\) as operator-valued block-bidiagonal cyclic pencils and test whether the principal-trim and unequal-border Schur restoration estimates of [Yin_S_F0035](Yin_S_F0035.md#route) ([C_F0366](../claims/Yin_C_F0366_v1.md#statement), [C_F0367](../claims/Yin_C_F0367_v1.md#statement)) bound \(\frac{1}{n}\mathcal P_{K^n}(Y_n)\) below uniformly in \(n\), while using the subharmonic Brown-potential polar-set framework ([Yin_S_F0032](Yin_S_F0032.md#route)) to test whether an integral matrix \(B\in M_k(\mathbb ZG)\) can place \(z=0\) inside the polar divergence locus \(\{z:(\operatorname{Tr}_k\otimes\tau_G)\log|\lambda_G(B)-z|=-\infty\}\).

## Fixed powers and finite sections

The [sampling theorem of C563](../claims/Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) converts superlinear negative logarithmic integrals of powers of one matrix into an individual failure on the same group or on one product.
The same is true of lower triangular sections of one finite list.
For torsion-free groups it is enough to extract a nontrivial projection in the rational regular closure when the increments of the section ranks fail to stabilize.
If the increments stabilize and all the initial logarithms are finite, the section bounds are linear.
This gives a test for both group classes without assuming a counterexample to the strong Atiyah conjecture.
Determine how much of a section logarithm can be lost on the positive singular values in the shrinking trace interval left by the kernel projections.

The [trimmed integral of C565](../claims/Yin_C_A0565_v1.md#decision-reviewed-exponential-sections) has an exact limit for every fixed omitted trace.
For a central monic pencil this recovers the Brown disk masses at continuity radii below one from the exponential thresholds of finite sections.
The remaining cost can be superlinear despite finite angle logarithms under a faithful noncanonical trace.
For a possible group-trace example, test a fixed \(U\) on the increasing union of its power kernels.
When the induced operator on the quotient has finite logarithm, only the restriction to the closure of this union can produce a superlinear loss.

The [variational equalities of C574](../claims/Yin_C_A0574_v1.md#decision-reviewed-variational-fourier) test the logarithmic integral of a positive Gram matrix by the last coefficient block of a partial isometry in its graph equations.
For the scalar trace of that block the original group suffices.
With one independent cyclic unitary the entire matrix coefficient can be tested, and the same solution works at every radius.
An actual failure still requires a lower bound diverging along a family of projections for one finite integral system.

## Successive projections in a fixed group trace

The [sum in C593](../claims/Yin_C_A0593_v1.md#decision-reviewed-power-angles) gives the full power loss up to a linear term for a contraction with finite negative logarithm.
For the simpler costs of a single split, summability of the upper bounds divided by the dyadic lengths suffices.
The divergent examples can even pass [every algebraic matrix test on the enlarged base algebra in C596](../claims/Yin_C_A0596_v1.md#decision-reviewed-central-variable).
The obstruction uses one infinitely supported coefficient on a fixed locally finite group.
To get an integral example it would suffice to realize both pencil coefficients there in the actual rational regular closure of an overgroup.
Indeed the inclusion into the direct product with an infinite cyclic group preserves each base expression, and [C516](../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) then applies to the divergent pencil.
The rank approximation alone gives no such realization.

The [rank change estimate of C611](../claims/Yin_C_A0611_v1.md#decision-reviewed-lamp-rank-changes) excludes even one coefficient of a modified example in any overgroup admitting the specified map to a permutational product with bounded elementary abelian ranks in its factors.
The original coefficients also satisfy a support restriction, and the additional exclusion for them uses finite suborbits and a condition separating the roles of the sites.
A realization would have to evade the estimates for every such homomorphism, or use a different way of producing the small singular values.
