---
author: Yin
---

# Uniform approximation of formulas and recovery from ranked stalks

## Finding

On 2026-12-29T18:45 UTC an isolated agent outside proof development independently reviewed the entire statement and argument of C2413 v1 for Yin.
The review used the fixed Claim, the A0009 v6 contract and the mathematical inputs below, without development discussion or prior findings on the Claim.
The reviewed working copy of the Claim had Git blob ID f1abc2b939f3ca4f8ef56297fde7cf72c666560c with HEAD at dfcb0f4b1eb5416984a052cd8c25060ddd88a1a5.

**Verdict.**
The proof establishes all the conclusions under the stated hypotheses.
It gives forward reconstruction and the arrow correspondence for the indicated class of regular rings.
The review covers this part of the base ring question only, leaving maximality, intrinsic recognition and the other requirements of A0009 v6 outside its scope.

**The median and the uniform metric.**
In C982 the dimensions of images and kernels add on every positive primitive formula, including the product to which addition is applied.
The kernel of addition on \(E\times F\) projects bijectively to \(E\cap F\), giving modularity.
The sum of \(E\cap F\) and \(F\cap G\) lies in \(F\), and their intersection lies in \(E\cap G\).
This proves the triangle bound by modularity.
Adding \(H\) cannot increase a dimension increment above \(E\cap F\) since the dimension of the intersection with \(H\) is monotone.
Duality gives contraction for intersections, so both operations pass to the metric quotient and completion.

For any target \(T\), the inclusion \((E\cap T)+(F\cap T)\subseteq(E+F)\cap T\) gives supermodularity of \(d_x(E\cap T)\), hence submodularity of the distance.
The inequality persists for completed targets by continuity.
Each pass of the comparators puts the join of the current prefix at its end and leaves every earlier entry below it.
Induction sorts the list without distributivity, with a choice independent of \(x,T\).
For each of the first \(m+1\) terms the first loss is at least \(d_x(T)-d_x(E\cap T)\) at the median \(E\).
For each of the last \(m+1\) terms the second loss is at least \(d_x(E+T)-d_x(T)\).
The shared median contributes each loss exactly once, also for \(m=0\).
This verifies (2) with the stated constant.

The finite cover produces a compact convex image disjoint from \([\epsilon,\infty)^k\) for the \(k\) selected formulas.
A separating functional bounded below on this orthant has nonnegative coefficients.
After normalization its infimum there is \(\epsilon\), strictly above its maximum on the image.
The bound \(0\le\Delta_x\le n\) allows rounding the weights to a common odd denominator with total absolute error smaller than this gap divided by \(n\).
The median then has distance at most \((2m+1)\epsilon/(m+1)\) uniformly.
In reverse, the triangle bound gives uniform convergence of each distance test and C982 makes each approximating test continuous affine.
This also gives closedness inside the complete product with supremum distance and identifies the completion after quotienting by zero distance.

**Graphs and continuity.**
The localization calculation in C844 applies to arbitrary unital rings by the full-matrix argument of C814.
An invertible pivot solves the witness equation uniquely on every left stalk module.
C982 preserves dimensions on restriction of ranks, so the resulting graph is independent of its presentation in the metric quotient.
The graphs of \(A_x\) and \(B_x\) each have dimension \(l\), and their intersection has dimension \(l-x(A_x-B_x)\) by projection to the kernel.
This gives precisely the factor two in (5).

For \(w\succeq y\), the pivot defect vanishes at \(y\) if it vanishes at \(w\).
The border rank minus the rank of the pivot is nonnegative everywhere by the submatrix bound, so C2409 also carries zero relations to \(y\).
Thus compatibility transports the actual graph expression, without assuming that \(p_{wy}\) preserves ranks.
A proper two-point mixture dominates both points, giving affinity by using one formula.
For a nonempty countable set, normalized positive weights give a barycenter by pointwise convergence of finite mixtures with the remaining mass at the first point.
Every nonnegative continuous affine test vanishing there vanishes on the closure of the set.
One graph expression therefore works throughout that closure.
Countable tightness applied to a set of points whose values differ from the value at a discontinuity by at least a fixed positive amount gives a contradiction.

**Regular rings.**
The principal summand added inside \((1-e)R\) intersects \(eR\) trivially, and its projection restricts to that complement.
For several coordinates the split first projection leaves a finitely generated kernel, as it is a summand of the original finitely generated module.
The indicated shear makes the two summands lie in separate coordinates.
This yields the rectangular inner inverse \(L\) of \(M\).
For square \(M\) of full rank, \(MLM=M\) forces both \(ML\) and \(LM\) to have full rank, so \(I-ML\) and \(I-LM\) have rank zero by modularity.
An entry has rank at most that of its matrix, and summing the ranks of the entries bounds the matrix rank above.
Thus rank descends faithfully to the scalar quotient, where all required pivots are already invertible.
The quotient maps injectively to the stalk by faithfulness and onto it by the fraction description.

The split kernel is the image of \(I-LM\) on every left module since \(MLM=M\).
The projected image splits again, so the right module splitting of \(E(R)\to D\) remains valid after tensoring, including in the stalks.
The extension \(B\) attains intersection dimension \(d_x(D)\) for every \(x\), the upper bound for any graph since its input projection is injective.
With \(d_x(E)=d_x(D)+d_x(W)\) this gives the claimed minimum \(l-d_x(D)+d_x(W)\).
The triangle bound through \(E_x\) and (5) now give (6) with constant one.
This proves the equivalence of (1) and (3) for arbitrary families.
For the reduced test, quotient surjectivity supplies exact graph matches pointwise, and (6) applies even when the median of those graphs is only a formula.
The converse follows by uniform convergence of the rank differences.
An empty row or column size leaves a unique matrix, with graphs used only for positive total arity.

**Reconstruction and arrows.**
Compatibility already gives affinity, so the continuity test alone suffices.
The error in (3) bounds the distance to the chosen family uniformly, making the approximants Cauchy in \(d_*\).
Completeness gives a limit, faithfulness identifies its value in each stalk and joint detection gives uniqueness.
For matrices the two entry bounds above give the same conclusion.
An arrow over \(f:P(R)\to P(B)\) gives compatible images of each \(b\in B\) because \(f\) preserves the testing order and the fiber maps commute with the transition maps.
The unique lifts preserve the unit and operations pointwise.
Preservation of all matrix ranks recovers \(f\), and agreement on \(B\) forces agreement on inverse entries and hence on the entire stalk.
These inverse constructions respect composition by uniqueness.
If \(P(B)\) is empty, both sets of maps are empty since \(P(R)\) is nonempty.

**Boundary examples.**
For sections with values in \(\mathbb F_2\), clopen reduction of matrices in C2406 identifies rank with integrated pointwise rank.
Clopen indicators detect support inclusion, and extension from a closed support makes the transition maps restrictions.
Point evaluations make the uniform metric discrete.
On the one-point compactification the masses away from infinity have countable support, so each measure misses a clopen singleton.
Constants plus finitely supported functions approximate continuous functions uniformly, giving precisely the product topology on those masses.
Every coordinate ever used in the diagonal selection is eventually tested at every step, and all unused coordinates stay zero.
This proves countable tightness despite the absence of a detecting point.
On \([0,\omega_1]\) inner regularity bounds the support below the last point by a countable supremum of countable ordinals.
The indicator of the last point is therefore continuous on each support and compatible, while the test with \(b=0\) jumps on the continuous family of Dirac measures.
This verifies the necessity of the continuity qualification in general.

**Source scope.**
I checked the cited Claim arguments at their uses and found the source coverage sufficient.
I used the recorded source inspections for Conway's strict separation theorem IV.3.9, Li's Theorems 2.4 and 8.4 on full square pivots, product compactness and the regular measure representation, without reauditing the external proofs.
For the classical splitting fact proved directly here, the projectivity of finitely presented modules over a regular ring in JZLA20 applies to the quotient of a finite free module by a finitely generated submodule, using the opposite ring for right modules.
Hungerford IV.3.4 then gives the same splitting.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2413 statement](../../claims/Yin_C_A2413_v1.md#statement) | All hypotheses and conclusions, including uniformity, arbitrary matrix families, recovery, arrows and examples. |
| [Finding](#finding) | [C2413 argument](../../claims/Yin_C_A2413_v1.md#argument) | Entire argument from the lattice calculation through both Stone spaces. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Forward base ring reconstruction and morphisms on the indicated class only. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rational charts, matrix border identity and faithful ranked stalks. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimension on projected equations, monotonicity, products, kernel and image identities and rank restriction. |
| [Finding](#finding) | [C2406](../../claims/Yin_C_A2406_v1.md#decision-reviewed-division-stalks) | Clopen section ranks, regular measures and sections on their supports. |
| [Finding](#finding) | [C2409](../../claims/Yin_C_A2409_v1.md#decision-reviewed-stalk-criterion) | Testing order, transition maps, induced arrows, detecting point comparison and ordinal family. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Theorem IV.3.9, p. 111, compact convex image and disjoint closed orthant in finite dimensions. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) | General unital ring scope of the localization and block calculations behind C844. |
| [Finding](#finding) | [Li21](../literature/Li21/readme.md#yin) | Theorems 2.4 and 8.4 for finite free modules and full square matrices in C814. |
| [Finding](#finding) | [Keh25](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Theorem 1.22 for products of compact matrix rank intervals. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Appendix A.3 on positive functionals on compact Hausdorff spaces, without countability. |
| [Finding](#finding) | [JZLA20 ranks](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Normalization and rectangular Sylvester axioms in §2.4. |
| [Finding](#finding) | [JZLA20 projectivity](../literature/JZLA20/Yin_U001.md#natural-extensions) | Attribution for the regular ring splitting via finitely presented quotients in §§3.1–3.2. |
| [Finding](#finding) | [Hun74](../literature/Hun74/Yin_U003.md#proof-audit) | IV.3.4 on projectivity, direct summands and splitting. |
