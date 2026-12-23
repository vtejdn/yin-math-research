---
author: Yin
---
# Projection traces for actions on hyperbolic graphs and for central twists

## Task associations

| Task | Scope |
| --- | --- |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | Obtain integral complex ranks from a free action on the vertices of a hyperbolic graph, and test which extensions and limits preserve them. |
| [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Test the central variation of rank which obstructs rationality of the kernel projection. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Track finite presentations in geometric approximations and in central extensions of hyperbolic groups. |
| [A0005](../tasks/Yin_T_A0005_v1.md#contract) | Bound the denominator at finite stabilizers and decide which nonintegral twisted traces occur as finite group-ring ranks. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused as an independent root route (with no subroutes) after C1162 and C1163 proved complex rank integrality on torsion-free groups in $\mathcal P_0$ (alongside BMM26-U001 on all torsion-free subgroups of word-hyperbolic groups), C1167 proved sharp rank denominators on CAT(0) square-complex actions settling the Kropholler–Vankov branching prime two, C1177 settled all multipliers on virtually compact special groups, and C1178–C1188 proved constant stable kernel classes on twisted $\mathbb Z^d$ ($d\le 5$) and off null sets on rational multiplier spaces; the surviving finite-support realization test for nonconstant affine central-arc branches (C1166 and C1173) is consolidated in active roots Yin_S_A0036 and Yin_S_A0048, and this route reopens only for higher-dimensional CAT(0) cube-complex actions with unfilled link simplices escaping C1167. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S100](Yin_S_A0100.md#route) | Compare exact support rank with finite-scale tests in a fixed tracial representation. |
| feedback | [S36](Yin_S_A0036.md#route) | An individual nonintegral twisted rank at a rational character would disprove the sharp denominator by central compression. |
| feedback | [S102](Yin_S_A0102.md#route) | Changes of rank with the central character can give obstructions to rationality. |
| feedback | [S92](Yin_S_A0092.md#route) | Marked limits permit transfer of integral tests with a fixed denominator even when the complex coefficients must move. |

## Breakthrough Target and Mechanism

Represent the rank of an input matrix by the trace of a spectral projection separated by a uniform gap.
The construction can forget the support and width of the input.
Summing geodesic estimates over the center orbits in [C1162](../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) removes cocompactness in this step.
[C1163](../claims/Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) supplies a metric for assembly without that assumption.
Together they prove integrality for torsion-free groups in \(\mathcal P_0\).
For torsion, compare the image of the real assembly map with the more restrictive problem of realizing ranks by finite group-ring matrices.

In a central extension over a torsion-free hyperbolic group, the rank at every parameter on a box comes from a finite list of integer-valued polynomials at any fixed rank bound.
The proof of [C1166](../claims/Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) uses the cup product formula along integral directions.
It turns a rational denominator estimate at grid points into a degree bound.
For a two-dimensional base the alternatives are affine.
For a nonconstant affine alternative on an interval, every sufficiently large prime \(p\) admits an interior point \(m/p\) with nonintegral value.
The matrix compressed to that character in the cyclic quotient would have rank outside \(p^{-1}\mathbb Z\).

## Central Obstruction and Key Open Points

A gapped projection on a central arc itself has exponentially decaying coefficients.
Thus a proof of integrality for all finite support inputs has to distinguish them from such local projections whenever the trace polynomial is nonconstant.
The comparison of the rank with its rounded projection trace is pointwise.
Lower semicontinuity permits both a switch of branches and exceptional sets of positive measure.
In particular, local polynomiality on a dense open set alone does not bound essential oscillation everywhere.

For a general hyperbolic graph action there may be infinitely many vertex orbits and no common finite list on the whole group.
In dimension at most three [C1173](../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) gives an integral criterion on the cyclic fixed sets.
If \(q\) is the least common multiple of the open two-cell stabilizer orders and \(d=\ell(G)\), the assembly trace denominator is \(dt\) with \(t\mid\operatorname{lcm}(\gcd(2,d),q)\mid d\).
For \(q=1\) the [determinant character criterion](../claims/Yin_C_A1171_v1.md#decision-reviewed-character-test) decides the extra two under surjectivity.
The [skew pairing of C1169](../claims/Yin_C_A1169_v1.md#decision-reviewed-skew-pairing) realizes the obstruction.
For general \(q\) even the full factor \(d\) can occur, with finite-support ranks still having denominator \(d\).
In a cyclic central quotient even the whole two-skeleton can have nontrivial stabilizers.
The [Fuchsian trace calculation](../claims/Yin_C_A1170_v1.md#decision-reviewed-orbifold-traces) gives the entire trace group \(d^{-1}\mathbb Z+(t+\chi/2)\mathbb Z\), where \(t\) here denotes the normalized relation parameter and \(\chi\) the orbifold Euler characteristic.
All finite-support ranks still lie in \(d^{-1}\mathbb Z\) at **every** parameter by [C1172](../claims/Yin_C_A1172_v1.md#decision-reviewed-interval-twists).
For general virtually compact special groups [C1177](../claims/Yin_C_A1177_v1.md#decision-reviewed-special-twists) gives the possibly smaller denominator using the actual projective representations of finite subgroups.
Equation (2) there recovers all ranks on a fixed support over a central torus by one finite window.
A rank varying on an arc can therefore occur in the larger coefficient class even when every matrix of finite support has constant rank off a proper algebraic set.

## Next Discriminating Step and Decision Conditions

[C1168](../claims/Yin_C_A1168_v1.md#decision-reviewed-hardy-dimensions) carries the degree bound to the range by factoring the matrix on a Hardy space.
When the section cocycle takes only zero and one, the ordered projections there give constant dimension under the invariant probability or countable partition tests.
For a diffuse measure with ergodic diagonal action the required kernel cannot have the specified Hilbert space factorization.
Use finite support to test whether a diffuse part can remain after splitting off all the induced pieces.
Uniform approximation on group elements alone fails even for two different multiplicities of the free group's regular representation.
A positive result must still address residual sets missed by the open arcs.
The exponential coefficient obstruction is realized in [C1173](../claims/Yin_C_A1173_v1.md#all-divisors-occur).
In every dimension \(n\), [C1403](../claims/Yin_C_A1403_v1.md#decision-reviewed-assembly-bound) bounds the assembly denominator by \(d^{m+1}\prod_{p\mid d}p^{v_p(m!)}\) with \(m=\lfloor n/2\rfloor\).
[C1404](../claims/Yin_C_A1404_v1.md#decision-reviewed-optimal-denominator) attains this denominator for exponential decay even when the finite-support denominator is \(d\).
If all nonfree orbits lie on the one-skeleton, [C1406](../claims/Yin_C_A1406_v1.md#decision-reviewed-permutation-bound) reduces the assembly denominator bound to \(d\prod_{p\mid d}p^{\lfloor m/(p-1)\rfloor}\).
Even a single nonfree vertex can realize this formula by [C1408](../claims/Yin_C_A1408_v1.md#decision-reviewed-single-vertex).
The remaining finite-support test continues in [S48](Yin_S_A0048.md#next-discriminating-step-and-decision-conditions).
By [C1176](../claims/Yin_C_A1176_v1.md#decision-reviewed-stable-pencils) all ordinary \(K_0\) classes can be tested using invertible Hermitian pencils in the original generating space.
For the same space [C1178](../claims/Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) identifies the kernel subgroup with the image of algebraic \(K_0\) after adjoining just the relative inverses with closed range.
In the surface extensions this image misses the whole extra cyclic quotient detected by the trace.
[C1179](../claims/Yin_C_A1179_v1.md#decision-reviewed-gap-classification) shows that the negative and kernel classes are independent coordinates of the stable group when zero is admitted in a spectral gap.
In particular, moving a sign projection to an exact kernel cannot in general be achieved by stabilization and linearization.
Even on the same commutative \(C^*\)-algebra with a fixed faithful trace the exact ranks can leave the entire choice of a unital subring closed under exterior powers undetermined.
[C1180](../claims/Yin_C_A1180_v1.md#decision-reviewed-kernel-bundles) computes the kernel classes under a polynomial density condition.
[C1181](../claims/Yin_C_A1181_v1.md#decision-reviewed-measured-kernels) realizes all these subrings for connected compact Euclidean subsets with finitely generated \(K^0\) and a nonatomic probability of full support.
The examples can also impose finitely many regular moment tests and Haar marginals on every subset of up to a prescribed number of coordinates.
The sphere examples retain an algebraic relation after that change, so the passage to the full regular law is essential here.
For twisted free abelian groups in their regular representations one can ask whether even the stable kernel class is always the class of a constant projection.
[C1182](../claims/Yin_C_A1182_v1.md#decision-reviewed-formal-splitting) tests exactness of a resolution after passage to the completion, allowing central Laurent variables.
[C1183](../claims/Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) resolves the image after adjoining fractions and intersecting again with the finite support columns.
It gives constant stable classes when the largest commuting rank exceeds the rank of the central lattice by at most two.
[C1184](../claims/Yin_C_A1184_v1.md#decision-reviewed-smooth-flatness) bounds the flat dimension of the smooth algebra instead from the codimension of the commuting lattice.
The [combined result](../claims/Yin_C_A1185_v1.md#decision-reviewed-five-dimensions) gives constant stable classes for every twist on a free abelian group of rank at most five, also allowing arbitrarily many additional central directions.
[C1187](../claims/Yin_C_A1187_v1.md#decision-reviewed-trace-polynomials) identifies the stable class at each multiplier by continuing the trace on the whole space of skew matrices.
Rank two directions give affine dependence by testing the second difference on a rational grid.
[C1188](../claims/Yin_C_A1188_v1.md#decision-reviewed-rank-deformations) computes the difference between the rank and the trace above a fixed cut for a deformation of constant rank.
It gives constant stable classes simultaneously for all finite Laurent matrices off a null set on each rational affine space of multipliers, with at most countably many exceptions on a rational line.
The same result holds in families starting at any multiplier where the stable class assertion holds.
For the remaining parameters distinguish an obstruction to deforming the rank from a nonzero polynomial for the mass below the cut.
In the second case [C1189](../claims/Yin_C_A1189_v1.md#decision-reviewed-central-displacement) forces all the small positive singular values of the analytic deformation into an exponentially small interval.
Compare the class instead on the family obtained by rotating the generators at one fixed multiplier.
For groups beyond the known denominator results, test whether the trace of the projection of C1162 belongs to that subgroup of traces and whether the subgroup is generated by the finite tests.
A proof of the first inclusion alone would only reduce the problem to kernels separated from the rest of the spectrum.
Continue toward a counterexample to the group-ring statement only if the construction preserves finite support or gives an exact finite presentation by auxiliary equations.
[C1167](../claims/Yin_C_A1167_v1.md#decision-reviewed-square-actions) gives sharp denominators on products for actions on CAT(0) square complexes with finite vertex stabilizers when no plane lies in finitely many cube orbits.
This settles the even branching prime for the group-ring ranks in the branched covers of Kropholler and Vankov.
The construction passes to groups of lifts of finite portions and uses virtual specialness on each approximation.
Check the obstruction to the same procedure in higher dimensions at links with unfilled simplices.
Keep this geometric projection-trace route paused with no subroutes after `C1162`, `C1163`, `C1167`, `C1177`, and `C1178`–`C1188` closed hyperbolic-graph, CAT(0) square-complex, virtually compact special, and rank-$\le 5$ twisted-abelian classes, consolidating all surviving finite-support realization tests for nonconstant affine central-arc branches (`C1166` and `C1173`) on Property-(T) central extensions into active roots [Yin_S_A0036](Yin_S_A0036.md#route) and [Yin_S_A0048](Yin_S_A0048.md#route).
Reopen only when a higher-dimensional CAT(0) cube-complex action with unfilled link simplices requires lifting finite portions beyond `C1167`.

## Evidence Pointers

[BMM26](../audits/literature/BMM26/Yin_U001.md#bmm26-u001) gives the projection construction for subgroups of a hyperbolic group.
[R1114](../audits/reviews/Yin_R_A1114_v1.md#finding) inspects the two graph arguments and [R1116](../audits/reviews/Yin_R_A1116_v1.md#finding) the rank and assembly applications.
[R1117](../audits/reviews/Yin_R_A1117_v1.md#finding) checks the finite list, the cyclic bound and the local converse.
The [examples of C1164](../claims/Yin_C_A1164_v1.md#one-group-for-all-primes) show that integrality can persist at marked limits where the normalized logarithms on integral matrices are unbounded below.
[R1121](../audits/reviews/Yin_R_A1121_v1.md#finding) checks the flux normalization and the untwisted comparison in the [MM99b source note](../audits/literature/MM99b/Yin_U001.md#mm99b-u001).
[R1125](../audits/reviews/Yin_R_A1125_v1.md#finding) checks the fixed-set criterion and the realizations.
[R1128](../audits/reviews/Yin_R_A1128_v1.md#finding) checks the projective denominator and algebraic exceptional sets, including the use of [descent](../claims/Yin_C_A1174_v1.md#decision-reviewed-extension-descent) and [twisted transfer](../claims/Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer).
[R1131](../audits/reviews/Yin_R_A1131_v1.md#finding) and [R1132](../audits/reviews/Yin_R_A1132_v1.md#finding) check the exterior power formula and the common measured rank construction.
[R1133](../audits/reviews/Yin_R_A1133_v1.md#finding), [R1134](../audits/reviews/Yin_R_A1134_v1.md#finding), [R1135](../audits/reviews/Yin_R_A1135_v1.md#finding) and [R1136](../audits/reviews/Yin_R_A1136_v1.md#finding) check the split resolutions, smooth flatness and class computation on quantum tori.
[R1138](../audits/reviews/Yin_R_A1138_v1.md#finding) and [R1139](../audits/reviews/Yin_R_A1139_v1.md#finding) check the integral coordinates, the finite window deformation and the class tests.
