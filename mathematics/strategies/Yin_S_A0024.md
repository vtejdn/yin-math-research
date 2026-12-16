---
author: Yin
---

# From logarithmic lower bounds to complex coefficients in the strong Atiyah conjecture

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Determine the common scalar subfield $F=\bigcup_{J\in\mathcal G}(D_{\mathbb Q}(J)\cap\mathbb C)$ across discrete and torsion-free group classes under individual determinant class, and establish fixed-word complex rank convergence under $-Ck$ linear-pencil determinant bounds. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer closed rank lattices from algebraic to complex coefficients on torsion-free groups under individual determinant class and identify the remaining algebraic rank obligation. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Compare algebraic and complex matrix ranks on the universal finitely presented torsion-free group while keeping the group fixed in each integral determinant test. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Transfer the bounded-torsion rank lattice $\frac{1}{\ell(G)}\mathbb Z$ from algebraic to complex coefficients under determinant-class bounds, interfacing with Artinian and $K_0$-induction tests in Yin_S_A0036. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Determine whether transcendental real scalars can occur inside $F=\bigcup_{J\in\mathcal G}(D_{\mathbb Q}(J)\cap\mathbb C)$ and extend $-Ck$ tracial-limit rank convergence beyond path-bounded models (C725, C726, and C736), with corner-transfer child Yin_S_A0027 paused. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0020](Yin_S_A0020.md#route) | Replacing the single-group sign $D(G)$ of C476 by complexity-dependent or individual determinant-class bounds isolates the common scalar intersection field and linear-pencil tracial-limit conditions. |

## Current question

For any discrete group \(J\), write \(U_J=L^0(\mathcal N(J))\) for its affiliated \(*\)-regular algebra and \(D_{\mathbb Q}(J),R_{\mathbb Q}(J),E_{\mathbb Q}(J)\subseteq U_J\) for the rational division closure, \(*\)-regular closure, and rank-metric closure of \(\mathbb QJ\).
An initial proposal asked whether a uniform inequality \(\mathcal P_G(A)\ge -C_G k\log(2+\|A\|_{\ell^1})\) transfers closed rank lattices from \(\overline{\mathbb Q}\) to \(\mathbb C\), but polynomial-in-\(\|A\|_{\ell^1}\) losses already refute that uniform bound on scalars with torsion ([C478](../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss)), on growing-size torsion-free matrices over the universal group of `A0004` ([C480](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss), where [C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination) rules out stable integral reduction to fixed size), and on single stably finite finitely presented groups ([C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests)).
Consequently, the live open target of this strategy has two parts:

1. **The universal scalar intersection field under individual determinant class ([C497](../claims/Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery), [C725](../claims/Yin_C_A0725_v1.md#decision-reviewed-changes-of-field)).**
   For the class \(\mathcal G\) of all discrete groups (or the torsion-free subclass \(\mathcal G_{\mathrm{tf}}\)), consider the smallest common scalar field of definition:
   \[
      F=\bigcup_{J\in\mathcal G}\bigl(D_{\mathbb Q}(J)\cap\mathbb C\bigr)\subseteq\mathbb C.
   \]
   Determine whether \(F\) is contained in \(\overline{\mathbb Q}\) (so that complex scalar parameters cannot create new rank drops beyond \(\overline{\mathbb Q}\) without forcing \(\mathcal P=-\infty\) on some finitely generated group in the class), or whether some rational division closure \(D_{\mathbb Q}(J)\) contains a transcendental complex scalar.
2. **Linear-in-size \(-Ck\) tracial and marked-limit rank convergence ([C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits), [C736](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound)).**
   Determine which families of marked-group or tracial models satisfy a uniform bound \(\mathcal P(A)\ge -Ck\) on degree-one integral linear pencils of size \(k\) in a fixed generator tuple, which suffices without \(D(G)\) to force convergence of all fixed complex polynomial ranks along moment limits.

Downstream applications of CM-field \(S\)-unitary microstate lower bounds ([C636](../claims/Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds)) and single-group \(D(G)\) abelian-subgroup lattice permanence to `A0007 v4` and `A0008 v2` proceed in [Yin_S_A0034](Yin_S_A0034.md#route) and [Yin_S_A0045](Yin_S_A0045.md#route), while the torsion-to-torsion-free rational corner-transfer substrategy [Yin_S_A0027](Yin_S_A0027.md#route) is `paused` (with no subroutes) at the property-FW / [C540](../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) cover barrier.

## Inputs and algebraic-to-complex reductions

Under the stronger single-group sign \(D(G)\), [C475](../claims/Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) and [C472](../claims/Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) yield full \(\operatorname{Aut}(\mathbb C)\)-invariance of complex ranks in [C476](../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) (extending [C352](../claims/Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings); see completed [Yin_S_A0020](Yin_S_A0020.md#route)), and virtually bi-orderable groups have algebraic-integral eigenvalues independently via [C517](../claims/Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction).
Without \(D(G)\), the companion-pencil recursion of [C488](../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter), multi-parameter induction of [C489](../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction), and circuit bound of [C482](../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) prove under individual determinant class on all discrete groups that complex group-ring matrices achieve generic maximal rank over the \(\overline{\mathbb Q}\)-variety of their coefficients.
Within the torsion-free class \(\mathcal G_{\mathrm{tf}}\) alone, [C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) uses the rational half-trace projection available whenever `A0001` fails to prove that under torsion-free individual determinant class, both `A0001` and `A0004` are equivalent to their restrictions to \(\overline{\mathbb Q}\) coefficients (whereas full field-automorphism invariance in [C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) still assumes the half-trace projection, and [C496](../claims/Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) identifies the field of definition when direct-power ranks are integral).

Without rank-integrality assumptions, [C497](../claims/Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) identifies \(F=\bigcup_{J\in\mathcal G}(D_{\mathbb Q}(J)\cap\mathbb C)\) as the exact minimal common field of definition (so any transcendental scalar in \(D_{\mathbb Q}(J)\cap\mathbb C\) forces an integral determinant-class divergence in \(\mathcal G\), and under failure of `A0001` also in \(\mathcal G_{\mathrm{tf}}\)), while [C516](../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) passes individual determinant class on a single group \(G\) to coefficients algebraic over \(R_{\mathbb Q}(G)\cap\mathbb C\) (contrast the Baire-comeager transcendental size-two divergence on \((C_2^3)\wr\mathbb Z\) in [C634](../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) and [C635](../claims/Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation)).
On fixed word lists, [C498](../claims/Yin_C_A0498_v1.md#decision-reviewed-uniform-complex-radii) converts infinitely many distinct complex parameters with a fixed positive rank drop into an integral divergence (and bounds algebraic height and degree under determinant class), but Fourier, Clifford-resampling, and finite-rank-perturbed split-action compressions ([C499](../claims/Yin_C_A0499_v1.md#decision-reviewed-fourier-compression), [C504](../claims/Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling), [C522](../claims/Yin_C_A0522_v1.md#decision-reviewed-clifford-actions)) hit exact rank-to-trace equality rather than the strict deficit required for divergence (while [C502](../claims/Yin_C_A0502_v1.md#decision-reviewed-integral-list) feeds `A0003` overgroup recovery in [Yin_S_A0013](Yin_S_A0013.md#route), and [C570 v2](../claims/Yin_C_A0570_v2.md#scalar-tests-in-the-torsion-free-class) and [C573](../claims/Yin_C_A0573_v1.md#consequences-for-determinant-class) separate two-address nonintegral nullity forcing from individual divergence).
Separately, under individual determinant class on \(\mathcal G\) (or conditionally on \(\mathcal G_{\mathrm{tf}}\)), [C733](../claims/Yin_C_A0733_v1.md#decision-reviewed-descent) and [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent) prove \(E_{\mathbb C}(G)\cap U_A=\operatorname{Frac}(\mathbb CA)\) on torsion-free abelian subgroups \(A\le G\) without settling scalar subfields generated by nonabelian rational inverses.

## A distance estimate for a fixed scalar field

For any conjugation-stable subfield \(K\subseteq\mathbb C\) and subgroup \(H\le G\), [C725 (7)](../claims/Yin_C_A0725_v1.md#an-estimate-for-a-finite-system) ([R676](../audits/reviews/Yin_R_A0676_v1.md#finding)) bounds the rank distance of any measurable projection from \(R_K(H)\)-subspaces by its maximal distance across \(\operatorname{Aut}(\mathbb C/K)\)-transports of a finite system, using rational translates of one transcendence basis with no group-ring rank hypothesis.
Consequently, whenever \(\operatorname{Aut}(\mathbb C/K)\) preserves all complex group-ring ranks on \(G\)—which holds for \(K=F\) under determinant class by [C497](../claims/Yin_C_A0497_v1.md#statement) and for \(K=\mathbb Q\) under \(D(G)\) by [C476](../claims/Yin_C_A0476_v1.md#statement)—the \(\operatorname{Aut}(\mathbb C/K)\)-fixed subring of \(E_{\mathbb C}(G)\) is \(E_K(G)\), and complex filtration equality for \(H\le G\) descends to \(K\) ([C725](../claims/Yin_C_A0725_v1.md#decision-reviewed-changes-of-field)).

## Limits with varying coefficient algebras

On 16 December 2026, [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) ([R677](../audits/reviews/Yin_R_A0677_v1.md#finding)) proved that a uniform linear lower bound \(\mathcal P(A)\ge -Ck\) on size-\(k\) integral degree-one matrices in a generator tuple and its adjoint suffices—across arbitrary tracial states and varying model coefficient groups—for convergence of all fixed complex polynomial ranks, coordinate images, and projection intersections at any joint-moment limit.
The [path bound C736](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound) verifies this \(-Ck\) hypothesis uniformly on prescribed finite path lists and their models even when scalar coefficients grow, enabling rank-limit comparisons on groups where \(D(G)\ge 0\) is unknown.

The hypothesis cannot hold uniformly along any marked sequence converging to a finite generating tuple of the universal torsion-free group \(U\) of [C413](../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
In fact [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) and [R739](../audits/reviews/Yin_R_A0739_v1.md#finding) give infinite rate on every such tuple.
For every proposed constant a single pencil violating the bound at the limit also violates it eventually along the sequence, by [upper semicontinuity in C641](../claims/Yin_C_A0641_v1.md#singular-limits).
This leaves open complex rank convergence under bounds on a smaller set of pencils.

## Specializing from a finite denominator

Take an algebraically closed conjugation-stable subfield \(k\) of \(\mathbb C\) and suppose the ranks of matrices over \(kG\) have a finite denominator.
By [C783](../claims/Yin_C_A0783_v1.md#decision-reviewed-scalar-extension) and [R735](../audits/reviews/Yin_R_A0735_v1.md#finding), the maximum specialization formula (3) there is equivalent to two tests.
In each block of the regular closure \(R_k\), every nonzero formal complex linear combination of \(k\)-linearly independent central elements must be a unit on that block in the affiliated algebra.
In the complex regular closure the nilpotence indices of scalar elements must be bounded.
The first test for an infinite conjugacy class group reduces to \(R_k\cap\mathbb C=k\).
With the first test in hand it suffices to exclude the orthogonal projections of C783 (4) over each finitely generated coefficient extension separately.
The rank formula gives exactly the original denominator, with no assumption on the denominator over \(\mathbb C\).
For the closure equality see [S13](Yin_S_A0013.md#extension-from-algebraic-coefficients).

## Keeping the central order during coefficient reduction

For a finite central subgroup \(C\) with torsion-free quotient, [C793](../claims/Yin_C_A0793_v1.md#decision-reviewed-central-integral) and [R745](../audits/reviews/Yin_R_A0745_v1.md#finding) replace the direct power of C779 by a central product.
For a fixed matrix with smaller dimension \(r\) and coefficient span of rational dimension \(s+1\), the integral test on \(2h\binom{sr+1}{s}\) sites with \(4^h>|C|\) gives integral normalized rank in every character.
The least common multiple stays \(|C|\).
The step uses positivity of the sum of the character traces of a projection times its independent complement.
It does not identify the ranks of Galois conjugate matrices on the original group.

## Next discriminating steps

1. **Algebraicity versus transcendence of \(F=\bigcup_{J\in\mathcal G}(D_{\mathbb Q}(J)\cap\mathbb C)\) ([C497](../claims/Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery), [C725](../claims/Yin_C_A0725_v1.md#decision-reviewed-changes-of-field)).**
   Test whether nonabelian rational expressions outside the Clifford and finite-rank-perturbed permutation classes of [C504](../claims/Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling) and [C522](../claims/Yin_C_A0522_v1.md#decision-reviewed-clifford-actions) can produce a scalar \(z\in D_{\mathbb Q}(J)\cap\mathbb C\) outside \(\overline{\mathbb Q}\) (which would yield an unconditional `A0006 v2` divergence witness in \(\mathcal G\) via [C497](../claims/Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery)), or whether rational-tree complexity bounds restrict \(D_{\mathbb Q}(J)\cap\mathbb C\) to \(\overline{\mathbb Q}\) under determinant class.
2. **Restricted pencils after C787.**
   In [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits), isolate the scalar matrices that arise from a fixed number field and a single sequence of coefficient approximations.
   Test whether the necessary lower bounds on those matrices follow from the [path estimates](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound) or from an individual determinant assumption on their coefficient group.
