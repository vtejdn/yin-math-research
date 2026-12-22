---
author: Yin
---
# From logarithmic lower bounds to complex coefficients in the strong Atiyah conjecture

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Determine the common scalar subfield $F=\bigcup_{J\in\mathcal G}(D_{\mathbb Q}(J)\cap\mathbb C)$ across discrete and torsion-free group classes under individual determinant class, and establish fixed-word complex rank convergence under restricted linear-pencil determinant bounds. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer closed rank lattices from algebraic to complex coefficients on torsion-free groups under individual determinant class and identify the remaining algebraic rank obligation. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Compare algebraic and complex matrix ranks on the universal finitely presented torsion-free group while keeping the group fixed in each integral determinant test. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Transfer the bounded-torsion rank lattice $\frac{1}{\ell(G)}\mathbb Z$ from algebraic to complex coefficients via central-product reduction (C793) and specialization criteria (C783). |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Coordinate single-group minimal rank-field recovery (S90 and S92) comparing actual and rank-completed regular closures across scalar field extensions. |
| [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#coordinate-free-common-core) | Coordinate single-group minimal rank-field recovery (S90–S93) and test Touchstone `T1` ($F(G)\subseteq\overline{\mathbb Q}$ via $\Delta_{\operatorname{rk}_{\tau_G}}(X,X;\partial X)\stackrel{?}{=}0$ and C1055) with Yin_S_A0099. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused (with child Yin_S_A0027 remaining paused and children Yin_S_A0090, Yin_S_A0092, and Yin_S_A0093 completed) after C1108 and C1114 refuted general-group determinant class and C1222 refuted the `-C'k` lower bound on boundedly invertible row/column-sum-$\le 3$ linear pencils over $V_*$ (C773); active single-group Touchstone `T1` ($F(G)\subseteq\overline{\mathbb Q}$ without determinant class) is consolidated in Yin_S_A0099 while restricted fixed-path-list or number-field specialization pencil continuity proceeds in Yin_S_A0003 and Yin_S_A0049. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0020](Yin_S_A0020.md#route) | Replacing the single-group sign $D(G)$ of C476 by individual determinant-class or linear-pencil bounds isolates the universal scalar intersection field $F$ and restricted pencil convergence criteria. |
| feedback | [Yin_S_A0099](Yin_S_A0099.md#route) | Couples first-order scalar-derivation defects $\Delta_{\operatorname{rk}_{\tau_G}}(X,X;\partial X)$ (L160 and L163) and finite-rank cycle differentials (L162) with C840 comultiplication balance on Touchstone `T1`. |

<a id="current-question"></a>
## Breakthrough Target and Mechanism

This main strategy (with torsion-corner child [Yin_S_A0027](Yin_S_A0027.md#route) paused) transfers matrix-rank lattices from $\mathbb Q$ and $\overline{\mathbb Q}$ to $\mathbb C$ without assuming single-group $D(G)$.
Under individual determinant class across all discrete groups $\mathcal G$, companion-pencil induction ([C488](../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter), [C489](../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction)) and scalar recovery ([C497](../claims/Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery), [C725](../claims/Yin_C_A0725_v1.md#decision-reviewed-changes-of-field)) identify $F=\bigcup_{J\in\mathcal G}(D_{\mathbb Q}(J)\cap\mathbb C)$ as the exact minimal common field of definition of regular ranks, while within the torsion-free class $\mathcal G_{\mathrm{tf}}$ alone, [C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) uses the half-trace projection available whenever `A0001` fails to equate `A0001` and `A0004` over $\mathbb C$ with their $\overline{\mathbb Q}$ restrictions.
For central cyclic extensions of torsion-free quotients, [C793](../claims/Yin_C_A0793_v1.md#decision-reviewed-central-integral) gives integral tests on central products preserving the finite subgroup order.
At a finite denominator over an algebraically closed conjugation-stable subfield, [S66](Yin_S_A0066.md#route) reduces the maximal specialization formula of C783 to [the central unit test alone](../claims/Yin_C_A0900_v1.md#algebraically-closed-coefficients).
[S67](Yin_S_A0067.md#route) compares the [growth of the denominators](../claims/Yin_C_A0905_v1.md#decision-reviewed-power-growth) on powers of a fixed group over every coefficient field.
[C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) with the path bound of [C736](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound) proves complex polynomial rank convergence along joint moment limits under the indicated linear bound on the logarithm of degree-one integral pencils.

[C1093](../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) bounds the positive small singular values of a rational regular expression by those of one integral system, with the original scale.
If complex integrality fails on the finitely presented torsion-free class, then determinant class on that class is equivalent to finiteness of the negative logarithmic integral for one specified Gram matrix on the universal group \(U\).
Under that failure and determinant class, [C1095](../claims/Yin_C_A1095_v1.md#decision-reviewed-marked-control) bounds the negative logarithmic integral by \(O(n\log^2(2n)(1+\log\log(3n))^4)\) on each of the following marked families for signed translation circuits of size \(n\), counting the inputs.
The families are marked closures of tuples in powers of uniformly word-problem decidable torsion-free groups, with a constant allowed to depend on the sequence.
It also gives continuity of complex ranks and convergence of solution projections there.

[C1099](../claims/Yin_C_A1099_v1.md#decision-reviewed-program-weights) obtains a summable bound weighted by the length of a program for the matrix and presentation under the same two hypotheses, without a word algorithm.
For every subgroup of \(U\), the algebraic closure of [the rank field](../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) is then linearly disjoint over \(\overline{\mathbb Q}\) from the algebraically closed field \(K\) of [the list construction](../claims/Yin_C_A1099_v1.md#scalar-fields-and-ranks), which includes all computable complex numbers.
Determinant class on \(U\) alone suffices for equivalence of integrality over \(K\) and over \(\overline{\mathbb Q}\) on each such subgroup.
A finite neighborhood of the presentation marking of \(U\) contains no group with decidable word problem, so the passage to limits in C1095 cannot by itself cover \(U\).

[C1103 (6)](../claims/Yin_C_A1103_v1.md#decision-reviewed-short-factors) gives the same order of bound for any certified lower estimates on a computably enumerable list under the two finitely presented hypotheses.
The certificates need only supply correct rational lower bounds.
The grouped prime construction there costs less than its logarithmic loss by a power of the scale for both factors and the scalar diagonal.
The remaining cost is the [integral quotient in S49](Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).

## Central Obstruction and Key Open Points

Uniform logarithmic bounds $-C_G k\log(2+\|A\|_{\ell^1})$ fail polynomially in $\|A\|_{\ell^1}$ ([C478](../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss), [C480](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss), [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests)), individual determinant class fails unconditionally on finitely generated discrete groups with torsion ([C1108](../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence), [C1114](../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail)), and linear-pencil `-Ck` bounds fail both for unrestricted integer coefficients on $U$ at rate $-K^{1+10^{-11}}$ ([C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss)) and for boundedly invertible row/column-sum-$\le 3$ monomial-determinant pencils with two fixed labels on $V_*$ ([C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths), refuting the general [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) bound).
Meanwhile, Clifford and sparse-permutation compressions hit exact rank-to-trace equality without producing a transcendental scalar in $D_{\mathbb Q}(J)\cap\mathbb C$ ([C499](../claims/Yin_C_A0499_v1.md#decision-reviewed-fourier-compression), [C504](../claims/Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling), [C522](../claims/Yin_C_A0522_v1.md#decision-reviewed-clifford-actions)), and central-product reduction (`C793`) does not identify Galois-conjugate matrix ranks on a single group without determinant class.

## Next Discriminating Step and Decision Conditions

Keep this route paused (with child [Yin_S_A0027](Yin_S_A0027.md#route) remaining paused and children [S90](Yin_S_A0090.md#route), [S92](Yin_S_A0092.md#route), and [S93](Yin_S_A0093.md#route) completed via [L155](../ledger/Yin_L_A0155_v1.md)–[L157](../ledger/Yin_L_A0157_v1.md)):
1. **Handoff of single-group rank-field algebraicity (`Touchstone T1`):**
   Because `C1108` and `C1114` already settled general-group determinant-class divergence unconditionally in [Yin_S_A0025](Yin_S_A0025.md#route), do not pursue general-group `C497` divergence witnesses here; all active determinant-free tests of $F(G)\subseteq\overline{\mathbb Q}$ on a single group via first-order scalar-derivation vanishing $\Delta_{\operatorname{rk}_{\tau_G}}(X,X;\partial X)=0$ ([L160](../ledger/Yin_L_A0160_v1.md), [L162](../ledger/Yin_L_A0162_v1.md), [L163](../ledger/Yin_L_A0163_v1.md#refined-axioms-milestones-and-touchstones)) proceed in [Yin_S_A0099](Yin_S_A0099.md#route).
2. **Handoff of restricted pencil continuity and reopening condition:**
   Because `C1222` refutes `-C'k` on general boundedly invertible row/column-sum-$\le 3$ linear pencils (`C773`), restricted fixed-path-list (`C736`) and single-matrix number-field specialization tests for [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) proceed in [Yin_S_A0003](Yin_S_A0003.md#route) and [Yin_S_A0049](Yin_S_A0049.md#route).
   Reopen this route only if individual determinant class is established on Chiodo's universal group $U$ or a torsion-free subclass where `C1093`, `C1099`, or `C491` requires separate $\overline{\mathbb Q}$-to-$\mathbb C$ lattice assembly beyond `Yin_S_A0099`.

## Evidence Pointers

- Scalar-field recovery, $\overline{\mathbb Q}$-to-$\mathbb C$ reductions, and central-product reduction: [C478](../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss), [C480](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss), [C488](../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter), [C489](../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction), [C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit), [C496](../claims/Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields)–[C499](../claims/Yin_C_A0499_v1.md#decision-reviewed-fourier-compression), [C504](../claims/Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling), [C516](../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms), [C522](../claims/Yin_C_A0522_v1.md#decision-reviewed-clifford-actions), [C725](../claims/Yin_C_A0725_v1.md#decision-reviewed-changes-of-field) ([R676](../audits/reviews/Yin_R_A0676_v1.md#finding)), [C783](../claims/Yin_C_A0783_v1.md#decision-reviewed-scalar-extension) ([R735](../audits/reviews/Yin_R_A0735_v1.md#finding)), and [C793](../claims/Yin_C_A0793_v1.md#decision-reviewed-central-integral) ([R745](../audits/reviews/Yin_R_A0745_v1.md#finding)).
- Tracial-limit linear-pencil convergence, universal torsion-free Gram reduction, and general-group / sparse-pencil refutations: [C641](../claims/Yin_C_A0641_v1.md#singular-limits), [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) ([R677](../audits/reviews/Yin_R_A0677_v1.md#finding)), [C736](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound), [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit), [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) ([R739](../audits/reviews/Yin_R_A0739_v1.md#finding)), [C1093](../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails), [C1095](../claims/Yin_C_A1095_v1.md#decision-reviewed-marked-control), [C1099](../claims/Yin_C_A1099_v1.md#decision-reviewed-program-weights), [C1103](../claims/Yin_C_A1103_v1.md#decision-reviewed-short-factors), [C1108](../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence), [C1114](../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail), and [C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths).
