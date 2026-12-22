---
author: Yin
---
# Stable classes from deformations of finite Laurent matrices

## Finding

At 2026-12-22T00:30 UTC I independently inspected the [statement](../../claims/Yin_C_A1188_v1.md#statement) and [argument](../../claims/Yin_C_A1188_v1.md#argument) of C1188 v1 for Yin at Git blob `3abdd869c337481097c05e7383339fccaa0a1698`.
During synchronization the main researcher assigned C1187 to the input on trace polynomials and C1188 to the inspected claim to avoid a simultaneous allocation.
With these locator changes alone the inspected version has Git blob `b2fafb015fe58f297597497d46fe3ae1d8d091c7`.
The original blob is recovered by replacing the C1187 label and its file references in that version by the former C1186 label and file references.
I worked in a separate agent context and took no part in development or repair.
I received the candidate and the scope of the review without development dialogue or author defenses.
I formed my findings from the mathematics and necessary inputs before reading assessments and prior findings.
All three parts and the stated consequences follow.
This finding concerns the Claim alone.

### Change of lattice

In the descending ordered basis of monomials, multiplication uses only the factors obtained by commuting basis powers past one another.
The rephasing of each monomial is continuous in the phases, including for negative powers by unitarity.
Restriction of the commutator to the columns of \(M\) gives \(M^{\mathsf T}\Theta M\).
On each right coset, right multiplication by its representative identifies the subgroup action with the regular one.
The embedding therefore preserves the trace, the gap and the support projection.
On a box with interior the trace identity gives the asserted polynomial substitution by C1187.
The substitution detects constants because every alternating form on the column space extends to the ambient vector space.
The zero lattice gives ordinary matrix rank.

At finite index \(l\), a nonidentity monomial either permutes cosets without fixed points or has nonidentity subgroup labels on the diagonal.
Only the identity has nonzero summed trace, now \(l\).
Each block depends continuously on the parameter and still has finite Laurent support.
The parameter map is invertible, so the trace identity on a full box gives \(Q(M^{\mathsf T}\Theta M)=lP(\Theta)\) as polynomials.
Thus constancy transfers back to the full lattice.
Clearing a rational basis denominator amounts to this finite index comparison on each side.
Restricting to multiples by a common denominator of a rational perturbation makes its commutator trivial there.
These checks give both directions of the invariances.

### The cut and the class

Independence of the directions identifies the small closed parameter ball with its compact convex image.
Continuous coefficients on a common finite support give a section there.
At a positive cut \(a\), lift the inverse of \(Y^*Y-a^2\) at the center of the ball.
After shrinking the ball, both product errors have norm less than \(1/2\).
The resulting uniform inverse bound separates the spectrum from \(a^2\) throughout the ball.
Continuous calculus gives the upper projection over the ball.
Its trace is the restriction of the polynomial of its class at the center by C1187.
The full support trace remains \(r\) by hypothesis, even if support projections fail to vary continuously.
The difference counts exactly the spectral interval \((0,a)\) for \(|Y|\).
By faithfulness an open interval of zero mass misses the spectrum.
This includes \(Y=0\) at the center and gives the local minimum and zero derivative.

A multiple of the unit gives a constant polynomial in the full parameter space.
For the converse, at a nearby rational \(x\) of zero mass the upper projection is the full support.
Since \(\Theta(x)-B\) is rational, part 1 gives its class \(r[1]\).
Injectivity of evaluation there forces the upper section to have class \(r[1]\), hence so does the support at the center.
This step suffices even when the affine family has smaller dimension than the full parameter space.
The polynomial identity on an open set and density of rational points give the other equivalences.

### Rank and simultaneous deformation

For the trivial subgroup in C1175 (5), the window kernel extended by zero is contained in the full kernel.
The window range is supported on \(T+F\) and lies in the closure of the global range.
Right translations give constant diagonal traces of the global projections.
These two comparisons give the lower and upper bounds on ordinary window rank, respectively.
For fixed finite \(T\) the ratio \(|T+F|/|F|\) tends to one on growing boxes.
The bound \(b(|T+F|/|F|-1)\) on the normalized error is strictly less than one for the chosen box, uniformly in the coefficients and phases.
In C1183 the division ring reduction gives integral rank before imposing either a gap or a commuting rank bound.
Thus rounding down recovers the rank also at nearby parameters.

The window entries involve integer powers of the variable phases because the directions and all lattice indices are integral.
They require no adjoints of the input coefficients.
Evaluation at \(t\) recovers the chosen transcendence basis, so a nonzero polynomial in it has invertible image as a germ.
At each algebraic extension a small circle around the simple root stays free of zeros on its boundary.
The logarithmic derivative integral counts one root there, and its first moment gives the holomorphic lift.
Evaluation recovers the original field elements, so every nonzero denominator stays a unit in the germ ring.
Vanishing minors map to zero germs and all other minors remain nonzero locally.
There are finitely many minors of this one window, giving a common neighborhood.
Restriction to real parameters restores unitary phases and gives the claimed rank preservation.

### Vanishing tests and the inverse closure

The coefficients of the restricted polynomial lie in the field generated by the entries of \(B\) over \(\mathbb Q\).
Independence of the coordinates over that field rules out a nonzero polynomial vanishing at \(t\).
In a basis of rank two directions the center value is the average of the vertex values of each small centered box.
Nonnegativity forces all those values to vanish, and separate affinity gives the polynomial identity.
For rational \(B\) and a single direction of rank \(2h\), every coefficient of degree above \(h\) vanishes because it involves an exterior power of the direction above \(h\).
At an algebraic \(t\) the zero and derivative force the square of the minimal polynomial to divide any nonzero difference, impossible for degree of \(t\) greater than \(h/2\).
For transcendental \(t\) the first test applies.
When \(q_1\) is transcendental, it remains so over the field of rational base phases, and \(t\) is irrational.
This suffices through \(h=3\).

The parameters where either independence test fails form a countable union of zero sets because both coefficient fields are countable.
Outside the zero set of one nonzero coefficient polynomial, the remaining variable has only finitely many roots or countably many exponential lifts.
Induction and Fubini give null sets independent of the input matrix, countable in one variable.
The neighborhoods may depend on the matrix.
Rational bases have full central rank and satisfy C1185.
In the indicated block example, irrationality makes commutation equivalent to vanishing of the integral symplectic pairing.
The first vectors of the blocks span an isotropic lattice of maximal rank \(m\), and nondegeneracy gives a trivial central lattice.
Thus both bounds in C1185 can exceed two.

The Laurent ring is generated by the basis unitaries and their adjoints.
Under (1), complements and polar decomposition put all its gapped kernel classes in \(\mathbb Z[1]\), and the zero pencil realizes the unit.
C1178 identifies this subgroup with the image of the algebraic \(K_0\) of the inverse closure.
For a gapped matrix \(X\) over that ring the projections \(X^\dagger X\), \(XX^\dagger\) and \(1-X^\dagger X\) have entries in the ring, so their classes belong to the subgroup.
The summed trace recovers the integer coefficient of the unit.
The extension here concerns classes only.

### Evidence and sources

I checked these uses against [R1138](Yin_R_A1138_v1.md#finding), [R1134](Yin_R_A1134_v1.md#finding), [R1126](Yin_R_A1126_v1.md#finding), [R1136](Yin_R_A1136_v1.md#finding) and [R1129](Yin_R_A1129_v1.md#finding).
Removing later decisions and restoring the initial selectors in memory reproduced the reviewed inputs of C1187, C1183, C1185 and C1178, including `dc7a645b0697ceed388d9041c36175f60fd4701a` for C1187.
I checked the current C1175 window estimate directly, using the original bounded matrix as specified in its decision.
I relied on the earlier findings for the underlying results and their recorded source checks without a fresh audit of external proofs.
I found no unresolved source issue affecting these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1188_v1.md#statement) | All three parts, the simultaneous assertions, the single parameter bound and the class assertion over the inverse closure. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1188_v1.md#argument) | Whole proof including both lattice maps, the spectral cut, rational evaluation, analytic deformation, vanishing tests and example. |
| [Finding](#finding) | [C1187](../../claims/Yin_C_A1187_v1.md#statement) | Norm continuity, evaluation and restriction on compact convex sets, polynomial coordinates, coset trace and affinity on rank two lines. |
| [Finding](#finding) | [C1183](../../claims/Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) | Integer rank of finite twisted Laurent matrices by fractions, with no gap or commuting lattice restriction. |
| [Finding](#finding) | [C1175](../../claims/Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer) | Both bounds of (5) for a trivial subgroup and the full output window. |
| [Finding](#finding) | [C1185](../../claims/Yin_C_A1185_v1.md#decision-reviewed-five-dimensions) | Rational bases and the comparison of both commuting lattice bounds with the block example. |
| [Finding](#finding) | [C1178](../../claims/Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Part 1 for the image of the algebraic projection classes and the gap and inverse conventions in all matrix sizes. |
