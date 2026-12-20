---
author: Yin
---

# Which finite-rank relations survive a change of scalar field?

On 20 December 2026 UTC the main research agent for Yin pursued [S98](../strategies/Yin_S_A0098.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) and the corresponding finite-rank obstruction for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
[C131](../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) already detects the actual regular closure by a balanced tensor.
[C157](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) relates a nonzero rank-one boundary to failure of the division property.
Here we keep the group, the marking and the ordinary operator ranks and ask which field is needed for simultaneous coefficient relations.

## The two scalar actions

[C1054](../claims/Yin_C_A1054_v1.md#decision-reviewed-cycle-differentials) and [R1013](../audits/reviews/Yin_R_A1013_v1.md#finding) lift the equation \(\sum_s[\rho_s,T_s]=0\) through the first neighborhood of the scalar diagonal.
Use \(I=\ker(\mathbb C\otimes_{\mathbb Q}\mathbb C\to\mathbb C)\) and work modulo \(I^2\).
The obstruction lives in the tensor product of the scalar differentials with \(U\otimes_{\mathbb CG}U\), for \(U=L^0(\mathcal N(G))\).
After multiplication and trace on the finite-rank inputs the image is **exactly** the span of \(dF(G)\) from [L160](Yin_L_A0160_v1.md#what-the-two-kernels-see).
Thus all the cycles admit first-order lifts with affiliated factors exactly when the minimal rank field is algebraic over the rationals.
One individual trace pairing need not compute the full lifting obstruction.

[C1056](../claims/Yin_C_A1056_v1.md#decision-reviewed-orbit-cycles) and [R1015](../audits/reviews/Yin_R_A1015_v1.md#finding) show that all trace-class cycles on a finite marking are limits in Hilbert–Schmidt norm of finite complex linear combinations of closed paths on pairs of group sites.
These paths lift even before the first-order quotient.
A nonzero scalar test must therefore be discontinuous in this topology.
Uniformly bounded trace-class multipliers supported on finitely many translation orbits and tending pointwise to one give trace norm approximation as well.
The closure test in trace norm on the finite-rank cycles is equivalent to pointwise weak operator approximation of every bounded-operator-valued derivation by inner derivations.
It is also equivalent to vanishing of the compression between both kernels for this target.
The comparison uses the [bilinear annihilator method](../audits/literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction).
No general trace norm equality is concluded from the orbitwise estimates.

## Finite lists in the regular representation

[C1055](../claims/Yin_C_A1055_v1.md#decision-reviewed-vector-incidence) and [R1014](../audits/reviews/Yin_R_A1014_v1.md#finding) give a test without the language of derivations.
For an algebraically closed conjugation-stable subfield \(k\) of the complex numbers, \(F(G)\subseteq k\) exactly when each finite list of Hilbert vectors admits arbitrarily close lists retaining the relations over \(k\) and equalities under marked translations, and making each dependent pair dependent over \(k\).
One auxiliary vector and its sums with the original vectors force a common multiplier in every occurrence of a parameter.
Equivalently each vector in the kernel of a pencil can be approximated by actual solutions at nearby parameters in \(k\).
A failure is witnessed by a single coordinate separated by a positive distance from all nearby solutions over \(k\).
The proof uses the smallest column number with a rank sublevel not defined over \(k\), which controls the remaining matrix after deleting the tested coordinate.

The [field computation](Yin_L_A0155_v1.md) and this approximation concern the original group.
Taking \(k=\overline{\mathbb Q}\) would transfer a known rank lattice from algebraic coefficients if the test held.
The two outstanding questions are whether the vector test always holds for that field and what rank restrictions follow on the smaller field itself.

## Exact boundary equations

[C1057](../claims/Yin_C_A1057_v1.md#decision-reviewed-boundary-approximation) and [R1016](../audits/reviews/Yin_R_A1016_v1.md#finding) apply the simultaneous approximation to a finite family of tensors, with prescribed affiliated linear equations on each of the two lists of factors.
If \(k\) contains \(F(G)\) and is algebraically closed and stable under conjugation, the factors can be approximated in Hilbert norm by bounded elements of the actual star-regular closure of \(kG\).
On one finite marking take a tuple with
\[
                        \sum_s[\rho_s,T_s]=F .
\]
The same approximation gives trace norm convergence and preserves the exact equation and all the ordinary ranks of the \(T_s\) and \(F\).
The resulting equation holds in the vector space tensor product of the bounded parts over \(k\).
In particular for a rank-one boundary the new two nonzero output factors have product zero.
Prescribed separation by a projection in that regular closure can be retained.
The output vectors themselves need not stay fixed.

For finitely generated \(G\) the algebraic closure of \(F(G)\) in \(\mathbb C\) is countable.
This gives a countable class of witnesses dense in each attainable ordinary rank pattern.
No exclusion follows from countability, and these exact approximations do not supply a reason why torsion-freeness would prevent a boundary.
The literature and project comparison for this route concerned the balanced tensor, the group algebra cycle space and scalar rank extensions.
No historical priority is asserted.
