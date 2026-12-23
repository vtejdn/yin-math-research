---
author: Yin
---
# Semisimple Artinian regular closures, finite-subgroup K0-induction, and virtual-torsion splitting tests

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Decide complex strong Atiyah on discrete groups with bounded finite-subgroup orders ($\ell(G)<\infty$) by testing semisimple Artinian structure of $R_G$, finite-subgroup $K_0$-induction surjectivity across finite and graph-of-groups extensions, and virtual-torsion splitting counterexample constructions. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Compare the bounded-torsion rank lattice with individual determinant-class finiteness and central-torus logarithmic slopes (C770) without assuming $D(G)\ge 0$. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary active root for A0005 bounded-torsion denominator sharpness $d(G)\stackrel{?}{=}\ell(G)$ (consolidating positive finite-support central-arc constancy tests from paused Yin_S_A0103 and Yin_S_A0102 after C1167 and C1177 settled CAT(0) square-complex and virtually compact special cases, while curtailing witness-independent C780, C781, C784, and C796): focus inside $\mathcal S_{\mathrm{fa}}(G)$ (C821 v2) on whether finite group-ring matrices over finite-order central-character quotients of Property-(T) extensions (C756, C757, C765, and C770, coordinated with Yin_S_A0048) stay constant across C1166 affine rank branches or realize a denominator exceeding $\ell(G)$ (C1173), alongside non-CAT(0) three-projection cancellation tests (C800, C804, and C806) and factor-of-three cyclic three-tree permutation lifting (C689 and D88). |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0002](Yin_S_A0002.md#route) | Carries bounded-torsion graph-of-groups permanence, finite-extension $K_0$-induction surjectivity, and virtual-torsion splitting obligations separated from torsion-free Bass–Serre localization. |
| predecessor | [Yin_S_A0013](Yin_S_A0013.md#route) | Carries semisimple Artinian regular-closure structure and finite-subgroup denominator sharpness $d(G)=\ell(G)$ separated from torsion-free right-commutator analysis. |
| feedback | [Yin_S_A0103](Yin_S_A0103.md#route) | Consolidates the surviving finite-support versus $\mathcal E(G)$-cut realization test for nonconstant affine central-twist branches (C1166 and C1173) after Yin_S_A0103 and Yin_S_A0102 paused following completion of hyperbolic-graph (C1162–C1163), CAT(0) square-complex (C1167), and virtually compact special (C1177) denominator bounds. |
| feedback | [Yin_S_A0001](Yin_S_A0001.md#route) | Carries the residual factor-of-three cyclic three-tree permutation denominator test (D88) while finite-extension multi-tree intersection subbranches remain paused. |

## Breakthrough Target and Mechanism

This main strategy decides whether the complex matrix-rank denominator $d(G)$ equals the least common multiple $\ell(G)$ of finite-subgroup orders across all groups with $\ell(G)<\infty$ (`A0005`).
Four reductions sharpen the problem to concrete algebraic and analytic tests:
- **Subgroup reduction to $\mathcal S_{\mathrm{fa}}(G)$ and cyclic central kernels:** By greatest coproduct Sylvester ranks ([C820](../claims/Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks)) and free-factor corner cutting, [C821 v2](../claims/Yin_C_A0821_v2.md#decision-reviewed-common-denominator) proves $d(G)=\operatorname{lcm}_{P\in\mathcal S_{\mathrm{fa}}(G)}d(P)$ unconditionally across all groups (and $\Lambda(G)=\bigcup_{P\in\mathcal S_{\mathrm{fa}}(G)}\Lambda(P)$ under $\iota(R_G)<\infty$ in [C822](../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent)), so any violation occurs on a finitely generated group with finite abelianization retaining $\ell(P)=\ell(G)$.
  Across finite normal subgroups $K\triangleleft G$, any failure transfers to a central cyclic extension of a finite-index subgroup of $G/K$ keeping $\ell(G)$ ([C794](../claims/Yin_C_A0794_v1.md#decision-reviewed-normal-kernel)), where fixed-matrix complex rank integrality reduces to integral tests on central products ([C793](../claims/Yin_C_A0793_v1.md#decision-reviewed-central-integral)) or cyclic corners $eD_{\mathbb Q}(G)e$ of representation-trivial two-generator groups ([C779](../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer)).
- **Tree and graph $K_0$-induction:** Sharp denominators $d(G)=\ell(G)$ hold on two-tree and bounded-pair three-tree extensions ([C639](../claims/Yin_C_A0639_v1.md#homogeneous-units), [C640](../claims/Yin_C_A0640_v1.md#finite-subgroup-induction), [C657](../claims/Yin_C_A0657_v1.md#rings-and-rank-denominators)), commensurability-stabilized tree chains up to class-stabilizer index $\gcd m_{\mathcal F}$ ([C689](../claims/Yin_C_A0689_v1.md#combining-different-chains)), and graphs of $D$-positive vertices over virtually abelian or sofic-radical-amenable edges ([C716](../claims/Yin_C_A0716_v1.md#decision-reviewed-virtually-abelian-edges), [C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion), [C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel)).
- **Central-derivative and three-projection counterexample gates:** On central extensions $H$ by $\mathbb Z^r$ with bounded section cocycle over $G=H/\langle z_i^{l_i}\rangle$, $\left.\frac{d}{ds}\right|_{0+}\mathcal P_H(A+s^2I)$ recovers $\dim_G\ker B$ exactly ([C770](../claims/Yin_C_A0770_v1.md#decision-reviewed-central-derivative)).
  On finite-subgroup character projections $P,Q,R$ ($|F|=f=\ell(G)$), realizing $PQ,QR\ne 0$ with $PQR=0$ yields $0<\dim_{\mathcal N(G)}\ker(QPQ+1-Q)<1/f$ refuting `A0005` ([C800](../claims/Yin_C_A0800_v1.md#decision-reviewed-three-projections)).

<a id="the-complex-calculation-on-one-determinant-level"></a>
## Central Obstruction and Key Open Points

For groups in \(\mathcal P_0\), [S103](Yin_S_A0103.md#route) separates the realization of ranks by reduced algebra projections from the trace calculation.
[C1165](../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) confines denominators to primes dividing \(\ell(G)\) and bounds the excess by two under the low-dimensional stabilizer conditions there.
The [square complex construction of C1167](../claims/Yin_C_A1167_v1.md#decision-reviewed-square-actions) gives the sharp denominator even for the branching prime two in the groups of Kropholler and Vankov.
It preserves the finite-subgroup bound by lifting just the required finite relations.
This argument applies to finite group-ring matrices on all finite powers.
[C1177](../claims/Yin_C_A1177_v1.md#decision-reviewed-special-twists) gives the exact answer for every multiplier on a virtually compact special group.
It also covers a good normal subgroup of finite index of finite classifying type with the specified elementary amenable kernel and outer action over a compact special group.
One must preserve projective dimensions on finite \(p\)-subgroups when passing to elementary amenable quotients.
[C1174](../claims/Yin_C_A1174_v1.md#decision-reviewed-extension-descent) keeps the entire coefficient kernel in that passage, and [C1175](../claims/Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer) recovers the twisted regular ranks.
The [examples in C1173](../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) give every divisor of \(d\) as the ratio of the two sharp denominators for spectral cuts and finite support, already in dimension two.
Thus even a sharp bound on the assembly trace can leave all the excess to eliminate.
For the cyclic quotients of [C756](../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation), [C1166](../claims/Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) bounds the denominator at each character by its order.
A nonconstant affine alternative realized on an open interval would give a counterexample at every sufficiently large prime order by taking a character projection and a parameter strictly inside that interval.
The remaining issue is realization by a finite group-ring matrix.

[C1358](../claims/Yin_C_A1358_v1.md#integral-lifts-and-their-ranks) rules out this realization by the indicated integral products obtained by changing the interpolation basis before lifting.
Both rectangular factors have full intermediate rank and a uniform gap above zero over all central characters.
[C1360](../claims/Yin_C_A1360_v1.md#the-coefficient-condition-and-the-ranks) gives full rank for the shifted correction at all nontrivial central characters for generic lifts on the full complex.
[C1363](../claims/Yin_C_A1363_v1.md#consequences-at-the-central-characters) detects a different loss, from missing columns on individual levels in the original arrays.
Test the shifted correction on the surviving coordinates with the original representatives fixed.
[C1356](../claims/Yin_C_A1356_v1.md#conclusions-for-all-subgroups) transfers the denominator question to subgroups of hyperbolic groups in the indicated graphs of groups.
[C1368](../claims/Yin_C_A1368_v1.md#statement) settles sharpness for arbitrary virtually cyclic edges with the indicated vertices, even for subgroups and without acylindricity.
[C1369](../claims/Yin_C_A1369_v1.md#graphs-with-abelian-directions) allows torsion-free abelian vertices and arbitrary abelian directions.
For further virtually abelian vertices it gives a bound by the common divisor of the indices of torsion-free abelian subgroups of finite index.
[C1359 v2](../claims/Yin_C_A1359_v2.md#consequences) preserves and amplifies any excess denominator on quotients with no nontrivial homomorphisms to the indicated target class.

On the Property-(T) central cyclic quotients of [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center) and [C765](../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression), positive-characteristic $K_0$ projectives represent negative multiples of the unit class and trivial-character conical leading ranks ([C766](../claims/Yin_C_A0766_v1.md#setting-and-conclusions)) give no upper bound at a nontrivial finite-order central character; moreover, nontrivial twists admit no finite-dimensional projective representations and any affiliated intertwiner $T$ between distinct central-character representations $\pi_1,\pi_2$ satisfies $\max_{s\in F}\operatorname{rk}(\pi_1(s)T-T\pi_2(s))\ge(\kappa^2/4)\operatorname{rk}T$ by [C777](../claims/Yin_C_A0777_v1.md#decision-reviewed-common-traces) and [C797 (2)](../claims/Yin_C_A0797_v1.md#a-bound-from-a-spectral-gap), preventing rank transfer from joint traces alone.
On the three-projection counterexample route (`C800`), prime $f$ and $f=4$ are impossible, CAT(0) nonpositively curved triangle metrics on the $(H,F,K)$-coset complex are ruled out by angle-sum contradiction ([C804](../claims/Yin_C_A0804_v1.md#decision-reviewed-angle-obstruction)), and $f=8$ is excluded when all finite subgroups are elementary abelian $2$-groups ([C806](../claims/Yin_C_A0806_v1.md#decision-reviewed-affine-covers)).
Meanwhile, witness-independent single-measure, factorial-group, and periodic-cycle reformulations ([C780](../claims/Yin_C_A0780_v1.md#one-fixed-matrix-on-two-generators), [C781](../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse), [C784](../claims/Yin_C_A0784_v1.md#decision-reviewed-single-measure), [C796](../claims/Yin_C_A0796_v1.md#decision-reviewed-periodic)) add no leverage at fixed $\ell(G)$ and are curtailed.

## Next Discriminating Step and Decision Conditions

1. **Nontrivial character ranks and affine-branch realization on Property-(T) central cyclic quotients ([C756](../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation), [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center), [C765](../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression), [C1166](../claims/Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials)).**
   Test integral matrices on central products ([C793](../claims/Yin_C_A0793_v1.md#decision-reviewed-central-integral)) and individual nontrivial central-character twists of the `C756`/`C765` quotients to decide whether a finite group-ring matrix can realize a nonconstant affine rank branch of `C1166` (yielding a fractional nullity denominator exceeding $\ell(G)=l$) or whether `C766` minors stay integral at every finite-order character.
2. **Non-CAT(0) three-projection realizations and $f=8$ nonabelian/cyclic-$4$ torsion ([C800](../claims/Yin_C_A0800_v1.md#decision-reviewed-three-projections), [C804](../claims/Yin_C_A0804_v1.md#decision-reviewed-angle-obstruction), [C806](../claims/Yin_C_A0806_v1.md#decision-reviewed-affine-covers)).**
   Test whether signed affine covers exclude `C800` cancellation for general elementary abelian $2$-groups ($f\ge 16$) and noncommuting order-$8$ subgroups, or whether an algebraic small-cancellation presentation outside CAT(0) triangle complexes keeps $\ell(G)=f$ while realizing $PQ,QR\ne 0$, $PQR=0$.
3. **Three-tree cyclic-permutation lifting ([C689](../claims/Yin_C_A0689_v1.md#combining-different-chains), [D88](../drafts/Yin_D_A0088.md#a-prime-cyclic-permutation-and-compatible-matrices)).**
   Decide the residual factor-of-$3$ denominator question on transitive cyclic permutations of three locally finite trees when $\ell(G_{\mathcal F})$ and $\ell(G)$ share equal $3$-parts.

## Evidence Pointers

- $\mathcal S_{\mathrm{fa}}(G)$ denominator localization, normal-kernel reduction, and tree/graph $K_0$-induction: [C399 v4](../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index), [C639](../claims/Yin_C_A0639_v1.md#homogeneous-units), [C640](../claims/Yin_C_A0640_v1.md#finite-subgroup-induction), [C657](../claims/Yin_C_A0657_v1.md#rings-and-rank-denominators), [C689](../claims/Yin_C_A0689_v1.md#combining-different-chains), [C716](../claims/Yin_C_A0716_v1.md#decision-reviewed-virtually-abelian-edges), [C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion), [C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel), [C749](../claims/Yin_C_A0749_v1.md#a-finite-product-suffices-at-finite-denominator), [C779](../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer), [C793](../claims/Yin_C_A0793_v1.md#decision-reviewed-central-integral), [C794](../claims/Yin_C_A0794_v1.md#decision-reviewed-normal-kernel) ([R746](../audits/reviews/Yin_R_A0746_v1.md#finding)), [C820](../claims/Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks), [C821 v2](../claims/Yin_C_A0821_v2.md#decision-reviewed-common-denominator) ([R775](../audits/reviews/Yin_R_A0775_v1.md#finding)), [C822](../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent), [D88](../drafts/Yin_D_A0088.md#a-prime-cyclic-permutation-and-compatible-matrices), and [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis).
- Property-(T) central cyclic quotients, logarithmic derivative formula, and three-projection cancellation tests (with curtailed `C780`/`C781`/`C784`/`C796`): [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center), [C765](../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) ([R717](../audits/reviews/Yin_R_A0717_v1.md#finding)), [C766](../claims/Yin_C_A0766_v1.md#setting-and-conclusions), [C770](../claims/Yin_C_A0770_v1.md#decision-reviewed-central-derivative) ([R722](../audits/reviews/Yin_R_A0722_v1.md#finding)), [C777](../claims/Yin_C_A0777_v1.md#decision-reviewed-common-traces) ([R730](../audits/reviews/Yin_R_A0730_v1.md#finding)), [C797](../claims/Yin_C_A0797_v1.md#a-bound-from-a-spectral-gap), [C800](../claims/Yin_C_A0800_v1.md#decision-reviewed-three-projections) ([R752](../audits/reviews/Yin_R_A0752_v1.md#finding)), [C804](../claims/Yin_C_A0804_v1.md#decision-reviewed-angle-obstruction) ([R756](../audits/reviews/Yin_R_A0756_v1.md#finding)), and [C806](../claims/Yin_C_A0806_v1.md#decision-reviewed-affine-covers) ([R758](../audits/reviews/Yin_R_A0758_v1.md#finding)).
- Hyperbolic-graph, CAT(0) square-complex, and virtually compact special rank denominators versus finite-support central-twist branches: [C756](../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation), [C1165](../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks)–[C1167](../claims/Yin_C_A1167_v1.md#decision-reviewed-square-actions), [C1173](../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests)–[C1175](../claims/Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer), and [C1177](../claims/Yin_C_A1177_v1.md#decision-reviewed-special-twists).
