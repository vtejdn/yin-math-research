---
author: Yin
---
# Functions of a cyclic group element in an ambient rank closure

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Compare regular expressions and rank limits supported on abelian and locally virtually abelian subgroups in the original group versus multi-copy amalgams, extending the C733 and C737 determinant-class descent toward sign-free hypotheses. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Establish single-matrix determinant-class divergence from any failure of abelian-subgroup rational-function descent across all groups (C733) and torsion-free groups (C737). |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Determine whether complex rank integrality forces the rational subgroup intersection proved for finite-rank subgroups with transcendental eigenvalues in C808. |

## Route

| Field | Value |
| --- | --- |
| parent | [Finite-rank commutators, kernel projections, and division-closure regularity](Yin_S_A0013.md#route) |
| disposition | paused |
| priority | Paused under parent Yin_S_A0013 (with no subroutes) after C733 and C737 settled conditional determinant-class abelian descent and C807, C808, C1082, C1084, C1087, C1101, and C1147 settled bounded-dimension unitary, finite-disagreement, and independent-coordinate central descent while isolating representation-trivial vacuity on $V(Q)$ and the unscaled infinite-rank convergent-sum barrier (C1084 and C1101); reopen only when active Yin_S_A0014 isolates a concrete infinite-rank abelian edge in a finitely presented tower where character-projection rotation escapes C1101. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0013](Yin_S_A0013.md#route) | Carries cyclic and abelian subgroup intersection descent inside $E_{\mathbb C}(G)$ for operators whose nonconstant projection Fourier coefficients vanish. |
| feedback | [Yin_S_A0039](Yin_S_A0039.md#route) | Rectangular monomials on cyclic orbits must pair with sparse binary-character (C732 v2) or two-tree carry (C737) selectors without losing their small-singular-value mass. |
| feedback | [Yin_S_A0025](Yin_S_A0025.md#route) | Both copy count and corner trace overhead enter the linear-circuit cost of evaluating polynomial powers on cyclic orbits. |

<a id="question-and-criterion"></a>
<a id="descent-without-the-extra-interval-hypothesis"></a>
## Breakthrough Target and Mechanism

This substrategy of [Yin_S_A0013](Yin_S_A0013.md#route) determines when the complex rank closure $E_{\mathbb C}(G)\subseteq U_G=L^0(\mathcal N(G))$ intersects the affiliated algebra $U_A$ of a torsion-free abelian subgroup $A\le G$ in the rational function field $\operatorname{Frac}(\mathbb CA)$ (feeding infinite-edge Bass--Serre permanence in [Yin_S_A0002](Yin_S_A0002.md#route)).
Three methods apply under different hypotheses.
- **Conditional determinant-class descent (`C698`–`C709`, `C733`, `C734`, `C737`):** Combining three-copy amalgam exact projection recovery ([C699](../claims/Yin_C_A0699_v1.md#decision-reviewed-three-copies)), rectangular-monomial singular-value concentration ([C706](../claims/Yin_C_A0706_v1.md#decision-reviewed-rectangular-monomials)), and sparse selectors ([C732 v2](../claims/Yin_C_A0732_v2.md#decision-reviewed-sparse-sets) in general; two-tree clock carries in [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent) on torsion-free groups under $\neg\mathsf A$), individual determinant class across all groups (`C733`, `C734`)—or across torsion-free groups alone for torsion-free graph deletion (`C737`)—proves $E_{\mathbb C}(G)\cap U_A=\operatorname{Frac}(\mathbb CA)$ and locally virtually abelian edge filtration agreement.
- **Unconditional spectral-arc and unitary-eigenvalue descent (`C807`, `C808`):** With *no* determinant hypothesis, if $G$ is finitely generated and every $1\ne a\in A$ has a transcendental eigenvalue in some finite-dimensional unitary representation of $G$ (or a moving positive-trace eigenspace along an algebraic arc in a finite tracial model in [C807](../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc)), then $E_{\mathbb C}(G)\cap U_A$ is a field, and equals $\operatorname{Frac}(\mathbb CA)$ whenever $A$ has finite rational rank or the representations have uniformly bounded dimension ([C808](../claims/Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues)).

### Reading the supporting subgroup

On 21 December 2026 UTC [C1082](../claims/Yin_C_A1082_v1.md#decision-reviewed-support-measurement) measured the entire smallest supporting subgroup by the disagreement of two representations.
Under failure of the relative property on each nontrivial cyclic subgroup, an approximation of rank error \(\delta<1/2\) by one finite system bounds that disagreement with loss \(1-2\delta\).
In particular, maps to permuted direct sums bound the number of active sites.
This reduces descent at arbitrary rank to the finite rational rank case when those tests detect every infinite rational rank subgroup.
It also covers maps injective on the abelian subgroup into the base of a product with free group lamps and basis-preserving site isomorphisms up to signs.
See [R1038](../audits/reviews/Yin_R_A1038_v1.md#finding).

[C1084](../claims/Yin_C_A1084_v1.md#decision-reviewed-character-congruences) shows that the uniform bound can hold at infinite rational rank even with a moving eigenvalue on each nonidentity element.
Comparing congruent integer characters in Laurent families with a common rank cost still gives descent in groups mapping back identically on the subgroup.
For the independent sign changes with subgroup generated by \(v,m_iw_i\), [C1087](../claims/Yin_C_A1087_v1.md#decision-reviewed-minimum-width) computes the least possible common kernel of the differences.
The finite rational rank condition can hold for arbitrarily large moduli exactly when \(m_i\rightarrow\infty\).
The original example is residually finite, so the remaining question here concerns other groups mapping to it.

[Simultaneous rotations in C1101](../claims/Yin_C_A1101_v1.md#decision-reviewed-mixed-differences) give a bound on the number of irreducible factors, independent of how many coordinates one rotates.
They also imply that all translates of the intersection generate a field.
For a nonzero member of the intersection, join two active coordinates when the mixed multiplicative difference in [C1101 (2)](../claims/Yin_C_A1101_v1.md#mixed-differences) is nontrivial.
The function is rational precisely when there is no infinite complete subgraph.
This excludes products over disjoint finite blocks with infinitely many active coordinates.
At unit weights a convergent sum of single-coordinate functions can pass both the width estimate and the field test while having every pair joined.

## Central Obstruction and Key Open Points

On representation-trivial finitely generated torsion-free groups (such as $V(Q)$ in [C561](../claims/Yin_C_A0561_v1.md#statement)), finite-dimensional unitary eigenvalues are all $1$ so `C808` is vacuous unless replaced by an infinite-dimensional finite-tracial model in `C807`, while universal individual determinant class (`A0006 v2`) remains unproved.
Even under `C808`'s hypothesis when $A$ has infinite rational rank and representation dimensions are unbounded, confining the support of an affiliated element of $E_{\mathbb C}(G)\cap U_A$ to a finitely generated subgroup of $A$ (proved under determinant class in [C705](../claims/Yin_C_A0705_v1.md#decision-reviewed-short-words)) remains open, and even complete abelian-subgroup rationality does not by itself recover nonabelian kernel projections in `A0003`.

## Next Discriminating Step and Decision Conditions

1. **Infinite-rank finite-support confinement in `C808` and integral-rank sufficiency ([D132](../drafts/Yin_D_A0132.md#the-coefficient-comparison-at-a-fixed-subgroup)).**
   [C1142 (3)](../claims/Yin_C_A1142_v1.md#oscillation-and-specialization) gives a separate way to use excess central functions.
   Test whether two fields of such functions can satisfy a polynomial relation on a set of positive measure which fails on the whole group of characters, even though their actual generated algebra is a domain.
   In a domain the zero prime belongs to the support of the measure since every finite product of nonzero elements has positive support.
   A nonzero element of proper support then supplies a strictly larger prime in the support.
   For centers that are fields, tripling the list gives the containment needed in (3).
   [C1147](../claims/Yin_C_A1147_v1.md#decision-reviewed-central-commutations) excludes such a relation for independent coordinates and gives a sufficient test on almost all slices when part of the center is shared.
   In particular the proposed obstruction needs more than a common field and separate fields in the remaining independent coordinates.
   Test the unscaled case by comparing the joint spectral projections of several nearby characters, allowing the joint eigenspaces to vary.
   A method based solely on a common bound for the cost in C1084 (4) and finite rank in (6) cannot resolve the case of a bounded subsequence of the multipliers.
   Test the [absolutely convergent sum in C1101](../claims/Yin_C_A1101_v1.md#scope) first.
   Determine which consequences of a finite system for its graph can exclude that sum even when all individual rotation responses are quadratic in the inverse parameters.
   In parallel, retain the question in D132 whether complex rank integrality alone forces rational descent.
2. **Decision gates.**
   Keep this substrategy paused under [Yin_S_A0013](Yin_S_A0013.md#route) with no subroutes because removing determinant-class hypotheses beyond `C807`, `C808`, and `C1082` reduces to the unscaled infinite-rank convergent-sum barrier (`C1084` and `C1101`) and the global rank-closure-to-exact-membership problem tracked directly in `Yin_S_A0013` and [Yin_S_A0049](Yin_S_A0049.md#route).
   Reopen when [Yin_S_A0014](Yin_S_A0014.md#route) or [Yin_S_A0002](Yin_S_A0002.md#route) isolates a concrete infinite-rank abelian edge in a finitely presented tower whose ambient finite systems exclude the convergent single-coordinate sum of `C1101`.

## Evidence Pointers

- Conditional determinant-class descent and locally virtually abelian permanence: [C698](../claims/Yin_C_A0698_v1.md#decision-reviewed-cyclic-algebraic-functions)–[C700](../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family), [C703](../claims/Yin_C_A0703_v1.md#decision-reviewed-abelian-algebraic-functions), [C705](../claims/Yin_C_A0705_v1.md#decision-reviewed-short-words), [C706](../claims/Yin_C_A0706_v1.md#decision-reviewed-rectangular-monomials), [C709](../claims/Yin_C_A0709_v1.md#decision-reviewed-recovery-from-relations), [C710](../claims/Yin_C_A0710_v1.md#decision-reviewed-abelian-functions), [C720](../claims/Yin_C_A0720_v1.md#decision-reviewed-sparse-intervals), [C732 v2](../claims/Yin_C_A0732_v2.md#decision-reviewed-sparse-sets), [C733](../claims/Yin_C_A0733_v1.md#decision-reviewed-descent) ([R684](../audits/reviews/Yin_R_A0684_v1.md#finding)), [C734](../claims/Yin_C_A0734_v1.md#decision-reviewed-directed-unions), and [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent) ([R688](../audits/reviews/Yin_R_A0688_v1.md#finding)).
- Sign-free character-arc and transcendental-eigenvalue descent: [C807](../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc) ([R759](../audits/reviews/Yin_R_A0759_v1.md#finding)), [C808](../claims/Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues) ([R760](../audits/reviews/Yin_R_A0760_v1.md#finding)), [D132](../drafts/Yin_D_A0132.md#the-coefficient-comparison-at-a-fixed-subgroup), and [D133](../drafts/Yin_D_A0133.md#the-simultaneous-system).
- [Uniform bound and descent](../claims/Yin_C_A1084_v1.md#statement) with [R1041](../audits/reviews/Yin_R_A1041_v1.md#finding) and [the sharp congruence test](../claims/Yin_C_A1087_v1.md#statement) with [R1043](../audits/reviews/Yin_R_A1043_v1.md#finding).
