---
author: Yin
---

# Simultaneous integral ranks and determinant bounds on a nonsofic group

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Establish integral ranks for a torsion-free nonsofic group on every finite power at all complex coefficients. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Impose the lower bound of zero on all integral logarithms simultaneously with these rank conditions. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Recheck the argument if an objection concerns the finite presentation, expansion estimates, rank permanence, effectivity or external inputs. |

## Mechanism

The [torsion-free separation in S28](Yin_S_A0028.md#the-torsion-free-separation) uses a free diagonal algebra acting on off-diagonal entries through matrices of unbounded dimension.
The argument in [C428](../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) would apply more readily to a fixed action by elementary matrices of size three and an independent permutation of the copies.
On 14 December 2026 UTC the main agent for Yin proposed replacing the normalizer of the large Kazhdan subgroup by a family of central elements in smaller Kazhdan subgroups with common inclusions.
This leaves the shifts free to act between different copies.
The needed comparison concerns the exponent of two in the order of the same central element, measured in two different finite groups of repaired permutations.

Test the exact model by taking a Heisenberg group with dyadic entries, the elementary action and the finite permutations.
Use a graph of groups to implement the shifts and the letter detecting the root.
The edge subgroups should have equality of the [filtrations in C417](../claims/Yin_C_A0417_v1.md#comparing-two-projection-lattices) even with extra direct factors.
In the last step one needs an effectively closed family that retains the halting models and has both rank and determinant conditions.
A proof for this family would not imply a lower bound or an integer rank for every torsion-free group.

## Simultaneous bounds on every power

The [order comparison of C556](../claims/Yin_C_A0556_v1.md#decision-reviewed-nested-orders) passes the exponent of two between the expanding components for nested Kazhdan subgroups.
The [Heisenberg groups of C557](../claims/Yin_C_A0557_v1.md#decision-reviewed-heisenberg-models) therefore suffice for the local rules.
In the exact case the powers of a normal subgroup of uniformly bounded index have integral complex ranks.
The [single finite test of C558](../claims/Yin_C_A0558_v1.md#decision-reviewed-single-test) uses a diagonal approximation and the [size-seven constant](../audits/literature/EJZ10/Yin_U001.md#ejz10-u001) to replace the earlier sequence of presentations.

The [diagonal program in C559](../claims/Yin_C_A0559_v1.md#decision-reviewed-simultaneous-bounds) gives a finite presentation and a word killed in every sofic quotient but detected in a quotient with both bounds.
In particular a single two-generator torsion-free nonsofic group can satisfy complex strong Atiyah and the integral determinant inequality on all its positive finite powers.
The determinant assertion allows an extra sofic direct factor and the rank assertion permits factors with finite table embeddings into the specified three-adic matrix groups.
The full independent findings [R503](../audits/reviews/Yin_R_A0503_v1.md#finding) and [R504](../audits/reviews/Yin_R_A0504_v1.md#finding) give the proof and source limits.
The finite presentation is for the source of the quotient map.
Neither unrestricted Task is closed by this construction.
