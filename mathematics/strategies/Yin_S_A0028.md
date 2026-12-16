---
author: Yin
---

# Lower bounds on nonsofic torsion-free groups via finite coloring models

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Produce torsion-free nonsofic groups with a uniform lower bound of zero on all integral logarithms, including on all their finite direct powers. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | none (completed; two-generator torsion-free nonsofic groups satisfying $D^\infty$ constructed via C555) |

## Mechanism

The [effective radical separation in C495](../claims/Yin_C_A0495_v1.md#statement) for [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) relied on an involution killed by every finite quotient, which cannot survive in a virtually torsion-free quotient.
To establish the sharp lower bound \(\mathcal P\ge 0\) on nonsofic torsion-free groups for [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract), this route replaces that involution by an infinite-order central element whose square lies in a smaller nested Kazhdan subgroup, adjoins a letter centralizing the smaller Kazhdan subgroup, and detects its commutator with the outer central element.

In the converse sofic direction, repaired centralizer actions on expanding components for the two nested Kazhdan subgroups preserve positive-density even-order loci up to small shift errors rather than extracting an odd root of the square.
In the exact halting model, keeping the middle diagonal block over a free algebra while restricting finite permutation matrices to the off-diagonal modules produces a sofic extension containing a torsion-free subgroup of uniformly bounded index independent of model size, preserving effective \(\Pi^0_1\) closedness.

## The torsion-free separation

The [odd-root comparison C553](../claims/Yin_C_A0553_v1.md#decision-reviewed-odd-comparison) operates uniformly across component orders so that commutator detection in any sofic approximation supplies the positive-density even-order locus needed to extract a valid coloring, while [C554](../claims/Yin_C_A0554_v1.md#decision-reviewed-bounded-index) realizes the halting models in virtually torsion-free sofic quotients of uniformly bounded index.
Combining these inputs, the [two-generator reduction C555](../claims/Yin_C_A0555_v1.md#decision-reviewed-torsion-free-separation) ([R498](../audits/reviews/Yin_R_A0498_v1.md#finding), [R499](../audits/reviews/Yin_R_A0499_v1.md#finding)) proves that the torsion-free sofic word radical is not computably enumerable and constructs two-generator torsion-free nonsofic groups (of low word-problem degree or any prescribed degree \(\ge 0'\)) satisfying Lück's determinant bound \(D\) on all finite direct powers.
Subsequent routes upgrade this existential two-generator separation first to simultaneous all-power integral complex ranks in [Yin_S_A0029](Yin_S_A0029.md#route), then to explicit finite presentations with polynomial-time word algorithms in [Yin_S_A0032](Yin_S_A0032.md#route) ([C590](../claims/Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation)), and finally to finitely presented torsion-free hyperlinear nonsofic groups with simultaneous all-power determinant bounds and integral complex ranks in [Yin_S_A0043](Yin_S_A0043.md#route) ([C700](../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family), [C702](../claims/Yin_C_A0702_v1.md#decision-reviewed-integral-ranks)).
