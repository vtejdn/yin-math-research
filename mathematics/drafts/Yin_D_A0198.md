---
author: Yin
---

# DoS on reversing the split injection at a central difference

I am testing the modular route to [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
[C2484](../claims/Yin_C_A2484_v1.md#statement) achieves an arbitrarily large saving of width at all precisions, with fixed supports.
[C2488](../claims/Yin_C_A2488_v1.md#fixed-supports-and-increasing-widths) charges the factors, but leaves open whether the opposite product can discard the cost.
This product, divided by the central difference, is an idempotent over the localized residue ring.
A cheap description of its complement would give a different way of investigating the transfer to fixed size.
A two-sided inverse outright is impossible since one can lift both inverses compatibly at all higher precisions by the geometric series and then take the cyclic trace on the central subgroup.

## Reverse coefficient products

Write \(U=\sum U_i g_i,\ V=\sum V_j h_j\) modulo \(d=p^m\) with \(UV=(1-\zeta)I_n\) through \(b\le(1-\delta)n\) columns.
Allow repeated labels.
Place all \(V_j U_i\) in one scalar block matrix \(M\).
For \(a\in ST\) let \(C_a\) sum the pairs \(g_i h_j=a\) by the corresponding scalar identity blocks, with \(C=C_1\).
Then \(M C_a M=(1-\zeta)_a M\) and \(M\) has a unit minor of order \(n\) modulo \(p\).
An integral lift of small logarithmic volume \(o(n\log d)\) gives relations over the complex numbers with errors of rank \(o(n)\), since the errors are multiples of \(d\).
The relation \(MCM=M\) supplies a large exact identity corner.
Sandwich the other relations with the same two maps.
This should force an approximate factorization at width \(b\) in the actual group and hence a contradiction by regular rank.
The ratios, support counts and \(\delta>0\) are fixed throughout.

## Reading the central example

For the specific construction of C2484 use the intermediate point blocks \(z,w\).
In \((VU)_{z,w}\) the labels of possibly nonzero products are
\[
                 \rho_{z,u}\xi_{i,u,u}^{-1}\lambda_{w,u}^{-1}
\]
where \(i\) is a diagonal line of color \(u\).
Test the labels when one of the points is marked and the other is unmarked.
In the universal cover from [C787](../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations), a coincidence with a different color gives a hexagon with angles at least \(\pi\) at both ends.
Unless a point is on an indicated diagonal line, the angle at that tip is at least \(3\pi/4\).
The angle sum forces two incidences.
If both belong to the same path, shorten it and test the resulting pentagon.
If there is one on each path, shorten both.
For different tip types a mixed line must contain both points and the central factors separate the products again.
If this proves separation, use one identity decomposition through the marked sites and another through their complement.
They recover every missing product as sums of products of two already visible blocks.
The recovery must use the normalization in (9) of C2484, including every inverse line label and the single intermediate site of each coefficient.
It does not yet test the opposite product after arbitrary changes of the middle basis, or the divided residual on the outer space.
