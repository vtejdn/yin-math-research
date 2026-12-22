---
author: Yin
---
# An intrinsic spectrum for noncommutative algebra, probability, analysis and geometry

## Contract

### Original question

Can one give a simple intrinsic definition of the spectrum of a noncommutative algebra that explains the common structure of algebraic rank, probabilistic law, analytic spectral resolution and geometry?
Seek a construction natural under substitutions, independent of generators and compatible with matrix amplification.
The definition should say what a point is, which observations it makes and how to compare two points.
It should supply a reconstruction or representation theorem with a converse, so that one can recognize admissible data without first being given the realization.

### Scope and exclusions

The algebraic question includes unital complex algebras with no involution and all normalized Sylvester matrix ranks, including the integer points.
The probabilistic and analytic question includes arbitrary unital complex \(*\)-algebras represented by bounded operators with a tracial state, allowing a null ideal.
Recover joint laws and the spectral measures of positive matrix observables, with the classical joint spectrum on the faithful commutative \(C^*\)-algebra of observables.
Determine and justify the scope of any further hypotheses for other states or unbounded observables.
Explain the geometric meaning of the same observations on spaces of solutions of finite systems, including singular systems, and how the geometry transforms under a change of coordinates.
Recover the common tracial rank where these descriptions overlap and specify which information is lost in the passage to rank.

A definition that lists the outputs as independent inputs or distinguishes branches by naming the answers does not settle the question.
Compare the proposed primitives by what can be recovered and what fails when structure is removed.
Simplicity here concerns the number and nature of independent mathematical choices.
No claim of a unique shortest formal encoding is required.
The [first contract](Yin_T_A0009_v1.md#contract) and [its completion](Yin_T_A0009_v1.md#decision-reviewed-spectral-separation) retain their original scope.

### Completion criteria

Resolve this question by a common definition with proofs of recognition, recovery, compatibility and limits in the indicated regimes, or by a sharp obstruction or classification for a precisely specified substantial class of intrinsic constructions.
Give a nontrivial test in which the common structure yields a deduction across regimes or distinguishes data that a proposed simplification identifies.
An impossibility for one trial invariant alone does not suffice.
Require an independent review of the full chain against this contract.
Applications to the first eight A-series Tasks retain their own criteria.

## Working directions

[C844](../claims/Yin_C_A0844_v1.md#statement) reconstructs the marked tracial law from a formal germ with prescribed coefficients.
[L163](../ledger/Yin_L_A0163_v1.md#definition-submodular-matrix-functionals) suggests comparing conditional increments on finite systems.
[S100](../strategies/Yin_S_A0100.md#route) leads to the [intrinsic definition](../claims/Yin_C_A1078_v1.md#definition) and the [characterization of its points](../claims/Yin_C_A1078_v1.md#what-the-points-are).
The [earlier tests](Yin_T_A0009_v1.md#coordinate-free-common-core) are available for applications as soon as the construction supplies a mechanism for a remaining obstruction.

### Flexible milestones for calibration

Yin specified these five tests on 22 December 2026 UTC.
They guide further investigation and leave the reviewed v2 contract and verdict unchanged.
For each test, identify the observations that determine a point, prove a converse where possible, and give a separating example wherever a proposed identification fails.
Track the [working tests in S100](../strategies/Yin_S_A0100.md#calibration-on-further-classes).

1. **Infinite measure and weights.** Test local finite observations and extended values on infinite measures, semifinite traces including type \(\mathrm{II}_\infty\), and general weights including the type \(\mathrm{III}\) case.
   Determine which normality, domain and compatibility data replace unit mass.
2. **Real algebras and orderings.** Test the real sums of squares preorders, recovery of the two actions and trace detection without complex polarization.
   Distinguish the information about skew-adjoint elements from the signs and orderings needed for the real spectrum.
3. **Non-Archimedean geometry.** Seek direct matrix comparisons and splitting rules for multiplicative seminorms, Berkovich points and \(p\)-adic valuations.
   Test whether one point retains all scales and the topology, including at a nonzero kernel.
4. **Banach and operator space geometry.** Test \(L^p\) for \(p\ne2\) and general matrix norms.
   Determine which substitutions and decompositions survive, and locate any requirement of Hilbert geometry in the axioms.
5. **Differential and homological data.** Test whether one valuation can record derivations, gradings and higher differentials compatibly with products and coordinate changes.
   Compare universal one-forms and Fox derivatives with spectral triples and their Dirac operators, including what can be recovered beyond commutators.

## Current decision

[Selected decision](#decision-reviewed-intrinsic-spectrum)

## Lifecycle and completion

### Decision intrinsic-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-21T09:56 |
| status | active |
| authority | Yin assigned the main researcher to develop A0009 toward a simple general definition unifying noncommutative algebra, probability, analysis and geometry and authorized taking up A0001 through A0008 when suitable concepts or tools emerge. |
| reason | Reopen the family for intrinsic recognition and comparison across these settings. The previous realization and separation theorem settles its own narrower contract. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | The common definition, representation or obstruction, comparison, geometric meaning and recovery requirements above. |

### Decision reviewed-intrinsic-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:50 |
| status | completed |
| authority | Yin assigned the main researcher to develop A0009. The active v2 contract and the independent full-chain assessment govern this decision. |
| reason | A point measures the contribution of rows by comparison and splitting. The same rules recover all normalized Sylvester ranks and, with quadratic cost, arbitrary tracial laws of affiliated operators. The proof covers other states with marks, singular geometry, comparison and precise losses of information. Applications to the earlier Tasks have their own criteria. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | All regimes, compatibility, recognition, converse, separation and independent full-chain assessment. |
| support | [C1078 statement](../claims/Yin_C_A1078_v1.md#statement) | Common point definition and all answers within the specified scope. |
| support | [C1078 argument](../claims/Yin_C_A1078_v1.md#argument) | Whole proof, scope of generation and metrics, recovery of the marks and the separation tests. |
| dependency | [C1072](../claims/Yin_C_A1072_v1.md#decision-reviewed-shares) | The common definition, exact ranks, forced linear measurements and the zero condition including its necessity. |
| dependency | [C1073](../claims/Yin_C_A1073_v1.md#decision-reviewed-relative-extension) | Extension to Gram inverses and finite estimates. |
| dependency | [C1074](../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Affiliated recognition in both directions, recovery of the generated law, spectra and topology. |
| dependency | [C1075](../claims/Yin_C_A1075_v1.md#decision-reviewed-affine-pencils) | The reduction to ordinary matrices and affine tests, matrix levels and comparisons. |
| dependency | [C1076](../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Ranks and relative geometry of all singular systems, both errors and metric transport. |
| dependency | [C1068](../claims/Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Marked points, all bounded states, the scope for other states and exchange at the empty background under boundedness. |
| dependency | [C1071](../claims/Yin_C_A1071_v1.md#decision-reviewed-unbounded-exchange) | Equivalence of exchange at every background with the tracial formula for all moments and uniqueness from the integrals. |
| dependency | [C1066](../claims/Yin_C_A1066_v1.md#decision-reviewed-general-representation) | Identification and topology of the finite continuous logarithmic observations. |
| dependency | [C844](../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Compactness of rank space, integer ranks and division rings, and commutative recovery for a finite generating tuple. |
| dependency | [C814](../claims/Yin_C_A0814_v1.md#finite-tests) | The finite intersection property and product compactness with Keh25 as used there. |
| dependency | [Tao11](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, printed pp. 200–201, for products of sigma-finite measures and nonnegative integrands, as checked in R1032. |
| review | [R1035](../audits/reviews/Yin_R_A1035_v1.md#finding) | Independent end-to-end assessment of this contract, both parts of the synthesis and every listed mathematical input. |
