---
author: Yin
---
# A common parent extremum principle for affine semicircular determinants

This version replaces the one-sided construction-only completion criterion of [Yin_T_F0018_v1](Yin_T_F0018_v1.md#contract) with a symmetric existence-or-impossibility contract while preserving [Yin_T_F0018_v1](Yin_T_F0018_v1.md#contract) intact in fixed history.

## Contract

### Question

Let \(S=a+\sum_j a_j s_j\), where \(a\) and all \(a_j\) are finite complex selfadjoint \(m\times m\) matrices and the \(s_j\) form a standard free semicircular family.
Write \(\eta(X)=\sum_j a_j X a_j\) and \(C_c(X)=cXc\).
For \(b>0\) set \(H_b=I+\eta(b)\), \(T_b(Z)=H_b Z b^{-1}+\eta(Z^*)\), and
\[
 V(b)=\log\det H_b-\log\det b-m+\operatorname{Re}\operatorname{Tr}\bigl(a T_b^{-1}(a)\bigr).
\]
For \(c>0\) with \(C_c-\eta\) strictly positive on Hilbert--Schmidt space, set \(b_c=(C_c-\eta)^{-1}(I)\) and
\[
 W(c)=2\log\det c-m+\operatorname{Tr}\bigl(a(C_c+\eta)^{-1}(a)\bigr).
\]
Determine whether there exists a non-tautological finite-dimensional parent functional, with explicit trial domains and rigorously justified extremum orders, whose two exact partial-optimization reductions give \(V(b)\) and \(W(c)\) across all selfadjoint matrix coefficients.
A common regularized parent yielding \(V(b)+\varepsilon^2\operatorname{Tr}b\) and \(W(c)+\varepsilon^2\operatorname{Tr}b_c\) for \(\varepsilon>0\), with justified zero-regularization limits, is one admissible positive realization rather than a separate requirement.

### Scope and exclusions

The common selfadjoint coefficient range is the target; extending the Hilbert--Schmidt formula to arbitrary nonselfadjoint coefficients is not required.
Any admissible positive parent functional must not be defined using the target logarithmic determinant, the known equality of the two infima, or a tautological combination of \(V(b)\) and \(W(c)\).
A common stationary equation, an unproved minimax exchange, or a symmetry restriction without an actual elimination theorem does not establish positive existence.
Conversely, a negative resolution must state a precise, substantively broad non-tautological finite-dimensional parent admissibility class (specifying auxiliary variables, feasible cones, algebraic or analytic functional structure, and allowed partial-optimization orders) rather than merely refuting a single trial ansatz.
This is a follow-up question in the free-probability line and does not reopen the completed affine-capacity Task [Yin_T_F0008](Yin_T_F0008_v1.md#contract).
Continuation beyond the paused 2026-12-06 exploration round requires its actual applicable human authorization.

### Completion criteria

Completion of this exploratory Task requires a definitive resolution of the common-parent question, supported by an independent full-chain review covering the exact contract:
- Either supply an explicit non-tautological finite-dimensional parent functional, establish both exact partial-optimization reductions to \(V(b)\) and \(W(c)\) with all trial domains, extremum orders and any zero-regularization limits across the full selfadjoint coefficient range, and give a complete global proof;
- Or prove a rigorous impossibility (no-go) theorem showing that no parent functional within a precisely defined, substantively broad non-tautological finite-dimensional admissibility class can simultaneously reduce to \(V(b)\) and \(W(c)\) across all selfadjoint matrix coefficients, identifying any sharp restricted subregime (such as scalar, commuting or strictly positive pencils) where such a parent functional does exist.
An obstruction to a single trial ansatz or a partial one-sided elimination remains substantive progress without completing the Task unless promoted to a class-wide impossibility theorem or paired with a working parent construction.

## Current decision

[Selected decision](#decision-reviewed-common-parent)

## Lifecycle and completion

### Decision symmetric-completion-criteria

| Field | Value |
| --- | --- |
| date | 2026-12-16T11:06 |
| status | active |
| authority | Yin authorized revising Yin_T_F0018 during the repository-wide audit of open-ended exploratory Tasks so that completion is not tied solely to a conjectured positive construction. |
| reason | Preserving Yin_T_F0018_v1 intact in fixed history, this version frames completion symmetrically between explicit non-tautological finite-dimensional parent construction and a class-wide impossibility theorem, without authorizing a new autonomous execution round beyond the paused 2026-12-06 boundary. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Symmetric existence-or-impossibility common-parent question, selfadjoint coefficient range, non-tautological admissibility boundaries and completion criteria. |
| support | [Preserved v1 construction contract](Yin_T_F0018_v1.md#contract) | Initial one-sided construction contract preserved intact in fixed history. |
| support | [Pauli-fiber HS elimination](../claims/Yin_C_F0389_v1.md#statement) | Independently reviewed unregularized stable HS-side asymmetric-variable elimination ([Yin_R_F0393_v1](../audits/reviews/Yin_R_F0393_v1.md#pauli-fiber-finding)). |
| support | [Positive-reference fiber gap](../claims/Yin_C_F0390_v1.md#statement) | Independently reviewed exact 16/45 gap excluding the tested positive-reference auxiliary-metric fiber at c = I ([Yin_R_F0393_v1](../audits/reviews/Yin_R_F0393_v1.md#metric-fiber-finding)). |

### Decision reviewed-common-parent

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:48 |
| status | completed |
| authority | Yin explicitly requested completion of F0018 and synchronization of the related materials on 29 December 2026 UTC. |
| reason | The positive alternative holds for every selfadjoint coefficient list. A single quadratic action gives both objectives by exact partial optimization. At positive regularization they share a global minimum, and their infima agree in the limit at zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Full positive alternative for the common parent on the entire selfadjoint coefficient domain. |
| support | [E8 statement](../claims/Yin_C_E0008_v1.md#statement) | Equations (1)–(3) specify the trial domains, the action and the two orders yielding the signed-Schur and Hilbert–Schmidt objectives. |
| support | [E8 argument](../claims/Yin_C_E0008_v1.md#argument) | Positive coordinates, both exact eliminations, simultaneous global minimization for positive regularization and limiting infima at zero. |
| review | [R8](../audits/reviews/Yin_R_E0008_v1.md#finding) | Independent full-chain review of the positive alternative, including non-tautology, domains, both orders, the global proof and the limit. |
| review | [R9](../audits/reviews/Yin_R_E0009_v1.md#finding) | Independent verification of the same contract and proof in the review of E0004, restricted here to the common-parent result. |

## Inputs

- [Initial contract Yin_T_F0018_v1](Yin_T_F0018_v1.md#contract) retains the original construction-only formulation referenced for scope in [Yin_R_F0393_v1](../audits/reviews/Yin_R_F0393_v1.md).
- [Comparison and parent-action draft](../drafts/Yin_D_F0001.md#8-a-parent-action-attempt-2026-12-06) supplies the tested actions, regularized HS envelope, pointwise energy gap, failed extremum exchanges and local domain/gauge obstructions as exploratory evidence rather than accepted fixed support.
- [General signed-Schur formula](../claims/Yin_C_F0126_v1.md) and [strict-HS certificate coordinates](../claims/Yin_C_F0164_v1.md) supply the established finite-matrix objective interfaces.

## Current mathematical position

The [parent action](../claims/Yin_C_E0008_v1.md#a-single-action) uses pairs \(b,c>0\) satisfying \(cbc=I+\eta(b)\) and two unrestricted complex matrix variables \(X,Y\).
A sign \(\sigma\) selects \(X\) or \(X^*\) in a single cross term.
The [two exact orders](../claims/Yin_C_E0008_v1.md#two-orders-and-the-global-assertion) give
\[
  \min_\sigma\max_{X,Y}\mathcal A_\varepsilon=V(b)+\varepsilon^2\operatorname{Tr}b,\qquad
  \max_{X,Y}\min_\sigma\mathcal A_\varepsilon=W(c)+\varepsilon^2\operatorname{Tr}b_c.
\]
At a fixed pair these values can differ.
For \(\varepsilon>0\), stationarity at any minimizer of the second objective forces the commutation that makes the two values equal there.
The [global argument](../claims/Yin_C_E0008_v1.md#global-order-and-the-limit-at-zero) then gives equal infima at zero, including \(-\infty\), without assuming attainment or using a determinant formula.

[The adjoint choice](../strategies/Yin_S_E0006.md#route) resolves the question left by the [earlier geometric approach](../strategies/Yin_S_F0038.md#route).
The [Pauli-fiber elimination](../claims/Yin_C_F0389_v1.md#statement) applies to the stable Hilbert–Schmidt envelope alone, and the [gap of \(16/45\)](../claims/Yin_C_F0390_v1.md#statement) excludes the tested positive-reference construction at \(c=I\).
