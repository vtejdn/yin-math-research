---
author: Yin
---

# Stable finiteness of the triangle groups and the determinant bound

This calculation concerns the original base.
The [new examples of C755](../claims/Yin_C_A0755_v1.md#statement) resolve the stable finiteness separation for different groups.
The original comparison remains unreviewed.

For [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), I am testing the bases of [MD26b](../audits/literature/MD26b/Yin_U001.md#md26b-u001) on 15 December 2026 UTC.
The triangle group occurs before the extra shear or permutation groups.
The line matrices have full regular rank over the complex numbers by their normalization to a free basis and the shear argument in an overgroup.
The regular logarithm per row is at most \((\log r)/2\) by the sum of the squared singular values.
The modular factorization through at most a quarter of the total width should contradict [C598](../claims/Yin_C_A0598_v1.md#statement) for large \(p\) with \(r\) fixed.
The same reasoning applies to the Euclidean base of C607.
For a group extension by a free or free abelian normal subgroup, the augmentation ideal along that subgroup has separated powers over every field.
Thus all-power stable finiteness passes from the quotient to the extension.
This would reduce the question for the retractive examples to the diffuse base itself.
It is unclear whether the base satisfies stable finiteness in every degree, and the rank comparison alone does not give a decision about evaluation faithfulness.

## The regular tree comparison

For the proposed diagonal normalization of an \(r\)-regular line graph the comparison value per input is
\[
           h(r)=\tfrac12\big((r-1)\log(r-1)-(r-2)\log r\big).
\]
On 16 December 2026 UTC I checked the value for the identity plus \(r-1\) independent free generators in [Ben Aribi, Theorem 2.3, printed p. 13](../literature/pdf/Ben22.pdf#page=12) for \(r\ge3\).
For \(Y\) the unscaled sum of line matrices the proposed application needs the same return moments of the positive square after dividing the trace by the number of inputs.
The test is to identify the bipartite graph of the normalized operators with copies of the regular tree using the actual free basis in [the base calculation](../claims/Yin_C_A0743_v1.md#the-base-matrix).
The scalar recursion at positive \(t\) for the branch resolvent is \(q(t)=(t+(r-1)q(t))^{-1}\), with full diagonal value \(1/(t+r q(t))\).
The proposed Schur calculation for a target of size \(d\) through \(b\) columns would then give \((b-d)\log p+d h(r)\).
The identification for the original arrays and the scope at small primes remain to be checked before using this value.
