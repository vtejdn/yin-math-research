---
author: Yin
---
# Greatest cyclic extensions and extreme points over exposed empty data

## Finding

At 2026-12-22T10:10 UTC I found that the [argument of C1270 v1](../../claims/Yin_C_A1270_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1270_v1.md#statement) at Git blob `a836036564300902a919eacf2faad1a8ce6ee60f`.
I reviewed the proof for Yin in an isolated agent context and took no part in developing it.
I formed my findings from the fixed statement and proof, the relevant mathematical inputs and the original scalar lemma before consulting the assessments and prior findings on the inputs.
This review covers the claim alone.

### Empty measurements

The tuple tests respect substitution, direct sums and partial permutations even for empty dimensions.
I checked the opposite transpose, zero costs, unit values, empty upper bounds and sign convention in C1258 v2, Item 1, also covered by [R1209 v2](Yin_R_A1209_v2.md#finding).
Insertion of zero variables leaves the cost unchanged by the two inclusion and projection comparisons.
Thus splitting at scale one really does add separate marks.

In the subtraction of the two coupling equations the first row cancels on the right, and the other rows are independent of \(a\).
On the left the first column gives exactly the difference of \(F_c\) at \(a+1\) and \(a\).
At \(-1/2\) the sign isometry forces the constant difference to vanish.
I compared this step with [C1269](../../claims/Yin_C_A1269_v1.md#additivity-down-a-single-block-column) and [R1220](Yin_R_A1220_v1.md#empty-fittings-and-the-mixed-differences).
Conjugating by multiplication by an isometric unit and its inverse gives every translation needed here, since phases preserve the gauge and finite sums of phases fill \(\mathbb C\).
This works separately for each action without assuming a common family of isometries.
It gives entrywise addition, leaving only the diagonal scalar differences in coupling.

The comparison of two proportional entries with one gives an additive monotone function of the nonnegative scaling power.
Hence absorption of the positive and negative coefficients into columns is valid.
The value at \(1\) supplies constants, so a separating affine inequality on finitely many coordinates would contradict monotonicity.
Boundedness of the actions bounds each of those coordinates, and the normalized vector sets are nonempty.

### Realization and maximality

Weighted finite sums and pointwise closure preserve the triangle inequality for the \(r\)-th power of the gauge, also when \(p<1\).
The bound on \(f(az)\) makes the null space a left ideal and gives continuous multiplication by each fixed \(a\) on the completion.
The cyclic vector has norm one, and equality of the measurements identifies distances on the dense orbits.
For each fixed coefficient tuple \(z\), the comparison on \(Az,Cz\) is a finite linear inequality in the measurements.
It passes to the closed convex hull and then by density to every tuple in the completed module.

Testing an affine substitution one mark at a time gives an admissible fit for each trial tuple on the larger side.
Centrality lets the same matrix mix the fitted variables and their residuals.
Condition (1) contracts both lists row by row, and its reverse implication supplies the test on the opposite side.
Only finite sums of independent infima occur, so attainment is unnecessary.
The zero-variable comparison with substitution column \(z\) gives the claimed upper bound for every competitor, and density identifies the cyclic cost with its infimum.

### The four-cycle

The strict power inequality excludes simultaneous support at opposite sites when (6) vanishes.
The zero-sum condition then leaves exactly two adjacent entries of opposite value and equal modulus.
Normalization fixes that modulus, and phases and shifts preserve the measurements.
The compact-sphere estimate controls each fixed coordinate by an arbitrary error plus a multiple of (6), an inequality preserved under convex combinations and pointwise limits.
Consequently the sum of the two tests exposes precisely the stated pair.

The translates span the zero-sum hyperplane \(Z\).
For \(p>1\) the three nontrivial scalar minima give the scaled coordinate sum \((2-c)/(1+c)\), zero exactly at \(p=2\).
For \(0<p\le1\) the repeated summand forces the unique minimizing coordinate in each case, giving sum \(-1\).
Coercivity on the closed finite-dimensional subspace makes the cost gap strict whenever the ambient minimizer misses \(Z\).
Independent module choices and convexity give the rectangle.

The fixed empty data exhaust the coupling between the two sides.
The fiber is a closed subset of a product of compact intervals and a face of the full spectrum by exposure.
The two observations vary independently there, so their simultaneous extrema produce four disjoint nonempty compact faces.
The intersection of a descending chain of nonempty compact faces is again such a face, and a distinguishing coordinate would cut a nonsingleton minimal face down further.
This establishes four extreme points without assuming extremality of the ambient fits.

For \(p=2\), the distinct Fourier modes give the full diagonal algebra.
Testing one mode at a time identifies the matrix orders with the two positive Gram comparisons, since conjugating the input converts the transpose test to the adjoint test.
I checked the unit-mass identification and square completion in C1253 (3), including the original coupling in [C1186 v2](../../claims/Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions), against [R1204](Yin_R_A1204_v1.md#recognition-and-the-two-couplings).
The values on positive square roots determine the common state and therefore both fitted values.

### Source attribution

I checked [Lamperti, Lemma 2.1, (2.1)](../../literature/pdf/Lam58.pdf#page=2) on printed pp. 459–460 of the 1958 journal scan.
For \(\Phi(t)=t^p\), strict convexity or concavity of \(t^{p/2}\) gives the indicated sign and equality exactly at \(ab=0\) for complex scalars when \(p\ne2\).
I checked the local proof directly, without relying on the lemma's references or any classification of isometries.

Two further source identifications apply to steps proved locally.
I checked [Hanche-Olsen, version 1.6, Proposition 20 and Theorem 21](../../literature/pdf/Han04--v1-6.pdf#page=6), printed pp. 12–13, for separation from the closed convex hull and the minimal-face proof of extreme point existence.
The real product topology is locally convex and coordinates distinguish its points.
For product compactness I used the [recorded inspection of Kehle, Proposition 1.21 and Theorem 1.22](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces), May 2025, pp. 7–8.
The factors are nonempty closed bounded intervals and the index set need not be countable.
These attributions leave no unresolved source premise for the inspected proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1270_v1.md#statement) | Both actions, attainable pairs, cyclic uniqueness and greatest fits, exposed data, rectangle, extreme extensions and the Hilbert exception. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1270_v1.md#argument) | Whole proof for all stated exponents, including the opposite action, closure, comparison transfer and compact faces. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Definitions 1–2 and Item 1 for the comparisons, splitting, coupling, sign, bounds and units. |
| [Finding](#finding) | [C1269](../../claims/Yin_C_A1269_v1.md#decision-reviewed-matrix-powers) | Translation argument for addition in one block column and its adaptation to separately spanning isometric units. |
| [Finding](#finding) | [C1253](../../claims/Yin_C_A1253_v1.md#decision-reviewed-weights) | Unit-mass quadratic recognition and both formulas in (3) on the four-mode diagonal algebra. |
| [Finding](#finding) | [Lam58](../../literature/pdf/Lam58.pdf#page=2) | Lemma 2.1 for complex scalars, the sign and equality criterion in (6). |
| [Finding](#finding) | [Han04](../../literature/pdf/Han04--v1-6.pdf#page=6) | Attribution for closed convex hull separation and the extreme point existence step of Theorem 21. |
| [Finding](#finding) | [Keh25 U001](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Attribution for the finite intersection criterion and compactness of the product of intervals. |
