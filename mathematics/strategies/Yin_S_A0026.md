---
author: Yin
---

# Comparing a regular determinant with its ordered leading coefficient

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Determine the integral lower bound on bi-ordered groups and locate the boundary for extending it beyond invariant orderings. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | none (completed; leading-coefficient inequality proved across all convex jumps on bi-ordered groups via C551) |
| parent | [Yin_S_A0023](Yin_S_A0023.md#route) |

## Mechanism

This completed substrategy establishes the leading-term determinant comparison raised in [Yin_S_A0023](Yin_S_A0023.md#locally-indicable-groups), while the paused parent route retains small-singular-value questions on random lamp fields and non-ordered cyclic extensions.
Whereas [C513](../claims/Yin_C_A0513_v1.md#statement) and [C514](../claims/Yin_C_A0514_v1.md#statement) already established determinant class and computable finite lower bounds for `A0006` on locally indicable groups, the leading-coefficient bound proved here excludes even a single negative omitted-zero logarithm across all integral matrices over bi-ordered groups and their finite extensions.

For a bi-order, [C517](../claims/Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) yields an integer leading Dieudonné determinant coefficient for each full square submatrix of an integral matrix, and [C521](../claims/Yin_C_A0521_v1.md#decision-reviewed-ordered-tables) establishes rationality of the cuts, a uniform bound on exceptional primes, and stability under ordered marked limits.
Although [C518](../claims/Yin_C_A0518_v1.md#decision-reviewed-height-sections) passes the comparison from the kernel of a nondecreasing real character back to the ambient group at growing matrix sizes, height sections alone do not close an infinite convex chain.
Instead, the [orbit formula of C525](../claims/Yin_C_A0525_v1.md#decision-reviewed-convex-orbits) isolates the finitely many convex jumps contributing to the pivots of a fixed matrix, where [C523](../claims/Yin_C_A0523_v1.md#decision-reviewed-normal-cyclic-step) supplies a normalizer-series weight in the invariant cyclic case, [C526](../claims/Yin_C_A0526_v1.md#decision-reviewed-graded-weights) handles finitely generated real quotients with dilations, and [C527](../claims/Yin_C_A0527_v1.md#decision-reviewed-real-jump-comparisons) covers local equivariant homomorphisms preserving signs on finite subsets.

## Infinite degree groups

Because quotients such as \(\mathbb Z[1/2]\) admit no nonzero homomorphism to a finite-rank free abelian group and [L107](../ledger/Yin_L_A0107_v1.md#a-module-with-no-best-representative) shows that modules over a cyclic outer variable need not attain a maximal degree modulo a submodule, Noetherian degree induction requires a replacement.
For abelian upper subgroups, the [divisor calculation C528](../claims/Yin_C_A0528_v1.md#decision-reviewed-abelian-divisors) handles infinite generation and dilations by stabilizing each valuation separately.

In complete generality, [C549](../claims/Yin_C_A0549_v1.md#decision-reviewed-cyclic-counts) tracks a simple constituent along an increasing sequence of cyclic degree groups, bounding multiplicity and orbit size by the leading scalar coefficient of a semilinear determinant in a right Noetherian localization, while [C550](../claims/Yin_C_A0550_v1.md#decision-reviewed-degree-factors) compares weights across finite degree-lattice enlargements.
Combining separate rational directions for each selected class, [C551](../claims/Yin_C_A0551_v1.md#decision-reviewed-all-biorders) ([R494](../audits/reviews/Yin_R_A0494_v1.md#finding)) proves the leading-coefficient inequality on every bi-ordered group and establishes Lück's integral determinant bound \(\mathcal P_G(A)\ge 0\) on every virtually bi-orderable group, closing the bi-ordered comparison for `A0006 v2`.
Extensions of a bi-orderable quotient by a torsion-free abelian kernel without an invariant kernel ordering—probing non-exact twisted crossed products—are tracked separately in [Yin_S_A0031](Yin_S_A0031.md#route).
