---
author: Yin
---

# Passing a group with torsion to a rational corner on a torsion-free group

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Transfer a divergent integral logarithm or a failure of uniformity to a torsion-free group while controlling the trace of the corner. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Determine the consequences of a rational projection of trace one half, available under failure of complex strong Atiyah. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Determine when the determinant-class assumption on torsion-free groups suffices to pass from algebraic to complex coefficients for the rank lattice. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Seek representations beyond permutation actions, and test which torsion elements still lift to finite-order elements. |
| parent | [Yin_S_A0024](Yin_S_A0024.md#route) |

## Mechanism

This substrategy of [S24](Yin_S_A0024.md#route) transfers torsion-group determinant or rank-loss constructions to rational corners on torsion-free groups, interfacing with [S36](Yin_S_A0036.md#route) on bounded-torsion rank lattices.
It is conditional on failure of complex strong Atiyah, equivalent to the [half projection hypothesis of C491](../claims/Yin_C_A0491_v1.md#statement).
The parent retains the problem of producing exceptional scalars or rank losses.

The [common corner of C529](../claims/Yin_C_A0529_v1.md#decision-reviewed-lamp-corner) implements a restricted direct sum of locally finite groups and an action permuting their sites.
Every lamp unitary becomes a rational expression over the kernel of the quotient after removing any lift of its label.
This property controls the subgroup needed for the [pullback in C531](../claims/Yin_C_A0531_v1.md#decision-reviewed-torsion-cycles).
Under the indicated torsion test the pullback is torsion-free even if the group acting on the sites has torsion.
The trace is multiplied by one fourth at each new lamp stage, and the pullback itself costs no further trace.

A single matrix with infinite negative logarithmic integral in this class suffices for the torsion-free obstruction.
For a family of matrices, keep track of the rational formulas as well as the trace.
The uniformity and rank convergence consequences use the additional assumption of individual determinant class throughout the torsion-free class.
When working with bounded torsion they pass an algebraic rank lattice to complex inputs on the same group.

## Next tests

A permutation cocycle with finite support at each group element is limited by the [property FW argument of C531](../claims/Yin_C_A0531_v1.md#property-fw-and-torsion).
Test which changes of the action preserve rational matrix units and the degree of each group element.
For a group \(G\) and a prime \(p\), examine the cocycle \(g\mapsto g-1\) into the augmentation ideal of \(\mathbb F_pG\).
Its orbit condition is useful only if the corresponding cover detects torsion and carries the required representation.
Check each of these two requirements separately.

The [finite changes of sites in C532](../claims/Yin_C_A0532_v1.md#decision-reviewed-finite-site-lift) allow isomorphisms at the other sites.
The example there acts transitively on the nonzero vectors of an infinite binary direct sum and has no detecting cocycle of the earlier kind.
For the [augmentation ideal in C533](../claims/Yin_C_A0533_v1.md#decision-reviewed-relative-rigidity), the resulting graph can be torsion-free even though no nonzero corner with the required Fourier supports exists.
An infinite subgroup with relative property (T) gives this obstruction when the lifted cocycle factors through the indicated permutation module.
Test realizations with a different factorization or with only the trace requirement.
In the latter case the argument for pulling back a quotient must be replaced.

The [orbit bound in C536](../claims/Yin_C_A0536_v1.md#decision-reviewed-finite-orbits) shows that allowing finitely many changed columns still forces virtual torsion-freeness in the presence of FW if every torsion element is detected.
The [finite-rank changes of C535](../claims/Yin_C_A0535_v1.md#decision-reviewed-row-translations) allow infinitely many changed columns.
They give the regular trace and the grading by the acting group when this group is free, and for actions having the indicated finite invariant subspace.
The [two directions of C537](../claims/Yin_C_A0537_v1.md#decision-reviewed-finite-kernels) isolate a remaining case when the acting group is torsion-free with property FW.
Full grading for the central extensions of finite-index subgroups by a group of order \(p\) suffices for the trace conclusion.
Conversely an arbitrary such extension occurs in a semidirect product with rank differences at most two.
The reverse implication preserves only the grading one actually starts with.
Test when the central coordinates can be kept homogeneous.

The [section labels in C538](../claims/Yin_C_A0538_v1.md#decision-reviewed-central-sections) now give full grading at one fourth of the actor trace for central extensions with commuting site preimages, even with arbitrarily many changes to the central coordinate.
Two steps handle an arbitrary equivariant biadditive pairing of two such abelian modules.
The example (13) has no torsion-free subgroup of finite index.
The [character comparison in C540](../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) rules out particular covers independently of any Atiyah hypothesis.
In the finite quotients there, even a common positive corner trace does not provide a bound on the number of letters for the prescribed covers.
Test other covers of the nonsplit acting group in C537 and separate restrictions imposed by the quotient from restrictions imposed by a particular choice of lifts.
