---
author: Yin
---
# Cyclic power fits give the greatest point over the empty observations

What can one reconstruct before fitting any variables?
For two actions generated linearly by isometries, the empty measurements belong to closed convex hulls of vector measurements.
Every compatible pair of these measurements has a greatest extension to a bilateral valuation.
It comes from the two cyclic modules built directly from the data.

For each \(0<p<\infty\), \(p\ne2\), the algebra of the cyclic group of order four shows that even exposed empty measurements can have several extensions.
This phenomenon already occurs for finite-dimensional commutative algebras with all coefficients available.
I developed this result for Yin's [Banach calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration) on 22 December 2026 UTC.

## Statement

### Two actions and their empty measurements

Fix \(0<p<\infty\), \(r=\min(1,p)\).
Let \(R\) be a unital complex algebra.
Use unital complex linear actions \(\pi\) of \(R\) on \(X\) and \(\rho\) of \(R^{\mathrm{op}}\) on \(Y\) by bounded operators.
The nonzero complex spaces \(X,Y\) have definite absolutely homogeneous gauges whose \(r\)-th powers are subadditive.
Use \(\ell^p\) sums of these gauges on tuples, denoted by \(\|\cdot\|\).
Write \(A_X\) for the action of a matrix \(A\) by \(\pi\) on tuples.
Set \(e=1\) and use
\[
 A\preceq_{\mathrm c} C\quad\Longleftrightarrow\quad
           \|A_X u\|\le\|C_X u\|\quad\text{for all }u
\]
on equal widths.
Define \(B\preceq_{\mathrm r}D\) on equal heights by this same test on the formal transposes over the opposite algebra acting on \(Y\).
Use [C1258 v2, Definitions 1–2](Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations).
For central matrices \(U\) of size \(k\times l\) require
\[
           U\preceq_{\mathrm r} I_k
               \quad\Longleftrightarrow\quad U^{\mathsf T}\preceq_{\mathrm c} I_k .       \tag{1}
\]
Here the entries of the transpose are read in the common center.
This holds for a commutative algebra using the same action on the two sides.
Assume further that the units \(a\in R\) for which \(\pi(a)\) preserves the gauge span \(R\) over \(\mathbb C\), and likewise for \(\rho\) on the opposite side.

Let \(K_X\) be the pointwise closed convex hull of the functions
\[
            a\longmapsto\|\pi(a)\xi\|^p,\qquad \|\xi\|=1 ,
\]
and similarly define \(K_Y\).
Then the following assertions hold.

1. The preorders are compatible.
   All empty measurements of a bilateral point are given by
   \[
        V_{\mathrm L}(\varnothing,B)=\sum_{i,j}f(B_{ij}),\qquad
        V_{\mathrm R}(\varnothing,B)=\sum_{i,j}g(B_{ij}).                \tag{2}
   \]
   The possible pairs \((f,g)\) are exactly \(K_X\times K_Y\) subject to
   \[
                 f(1+a)-f(a)=g(1+a)-g(a)\qquad(a\in R).                \tag{3}
   \]
2. Over each such pair there is a greatest point for pointwise comparison.
   Its left value on a single marked column \(b\in R^m\) against \(A\in M_{m,n}(R)\) is
   \[
            \inf_{z\in R^n}
             \left(\sum_{i=1}^n f(z_i)+
                          \sum_{j=1}^m f((Az+b)_j)\right).            \tag{4}
   \]
   Sum over marked columns, and use transposition and \(g\) for the right side.
   The completion of \(R\) for \(f^{1/p}\) after quotient by its null space is a cyclic module with distinguished vector the image of \(1\).
   Formula (4) is unchanged on passing to this completion.
   The cyclic module is unique up to isometric intertwining preserving that vector among complete cyclic realizations of the same \(f\).
   The same statements hold on the right.
3. For the separation example take \(R=\mathbb C[C_4]\) with generator \(u\) acting by the cyclic shift \(S e_j=e_{j+1}\) on \(X=Y=\ell^p(\mathbb Z/4)\).
   Use indices \(0,1,2,3\) modulo four and
   \[
             \xi=2^{-1/p}(e_0-e_1),\qquad f(a)=\|\pi(a)\xi\|^p.
   \]
   For \(p\ne2\), the pair \((f,f)\) is exposed among all possible empty data, meaning it is the unique minimizer of a continuous affine functional.
   Yet its fiber contains at least four extreme points of the full bilateral spectrum.
   In particular the image of one left observation and one right observation on this fiber contains a rectangle with positive side lengths.
   For \(p=2\) the same pair has a unique extension.

## Argument

### From empty marks to vector measurements

Multiplication on the input side is substitution.
Summing powers and using coordinate deletions and permutations gives the other compatibility tests.
Use [C1258 v2, Item 1](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) for nonnegativity, zero costs, the two unit values and the sign convention.
At \(e=1\) inclusion and projection of unused variables in the affine comparison remove any zero fitting columns, so splitting becomes ordinary addition over the marked columns on the left and rows on the right.

We adapt the [single-column argument of C1269](Yin_C_A1269_v1.md#additivity-down-a-single-block-column).
Let \(Q\) be the left empty value of one column and \(P\) the right empty value of one row.
They are monotone in the corresponding preorder and unchanged on padding by zeros.
For a column \(c\) put \(F_c(a)=Q\binom ac-Q(a)\).
Apply coupling to the square with first column \(\binom ac\) and remaining entries zero and subtract the equality with \(c=0\).
On the left all terms except the first column cancel, giving \(F_c(a+1)-F_c(a)\).
On the right all contributions involving \(a\) cancel since the first row is unchanged when \(c\) is reset.
Thus this difference is independent of \(a\), and at \(a=-1/2\) it vanishes by a sign change on the first coordinate.
If \(v\) is any unit acting isometrically, \(F_c(va)=F_c(a)\).
By conjugating translation by one we have translation invariance by \(v\), also for every phase multiple of \(v\).
Every complex coefficient is a finite sum of unit-modulus numbers.
The span hypothesis gives invariance under all translations, hence \(F_c(a)=F_c(0)=Q(c)\).
Repeat on the opposite side.
This proves (2) with \(f(a)=Q(a),\ g(a)=P(a)\).
Only the diagonal changes in coupling, giving exactly (3).

For nonnegative \(s,t\) the column \((sa,ta)^{\mathsf T}\) has the same pointwise gauge as the single entry \((s^p+t^p)^{1/p}a\).
It follows by additivity and monotonicity on each ray, first for rational powers and then by squeezing, that \(f(ta)=|t|^p f(a)\) for every complex \(t\), and likewise for \(g\).
For \(a_i\in R,\ c_i\in\mathbb R\), suppose
\[
             \sum_i c_i\|\pi(a_i)\zeta\|^p\ge0
                      \qquad(\|\zeta\|=1).
\]
Separate positive and negative terms and absorb \(|c_i|^{1/p}\) into each entry.
By homogeneity this gives a column comparison, so \(\sum_i c_i f(a_i)\ge0\).
The entry \(a=1\) allows a constant term.
Consequently \(f\in K_X\), since a point outside the pointwise closed convex hull could be strictly separated on finitely many coordinates in real Euclidean space.
One may take the separating direction from the nearest point of the closed convex hull on those coordinates.
Similarly \(g\in K_Y\).

### The cyclic construction and the upper bound

Conversely let \(f\in K_X\).
The gauge \(f^{1/p}\) is absolutely homogeneous and its \(r\)-th power is subadditive.
For a finite convex combination this follows by placing the weighted vectors in an \(\ell^p\) sum, using the \(p\)-th roots of the coefficients.
The inequalities persist under pointwise limits.
Also
\[
                 f(az)\le\|\pi(a)\|^p f(z).
\]
Thus the null space is a left ideal and the gauge descends to the quotient by the triangle inequality for its \(r\)-th power.
Complete in the corresponding distance and denote the module by \(E\), the action by \(\pi_E\), and the class of \(1\) by \(\Omega\).
The bounded action extends and \(R\Omega\) is dense by construction.
Any other complete cyclic realization with this gauge agrees isometrically on these vectors and hence everywhere.

All column comparisons remain true on \(E\).
Indeed if \(A\preceq_{\mathrm c} C\), then \(Az\preceq_{\mathrm c} Cz\) for any column \(z\) over \(R\).
The sum of \(f\) over the first column of entries is bounded by the sum over the second, by evaluation on \(X\) and closed convexity.
This is the desired comparison on tuples from \(R\Omega\), and density suffices.
Use the corresponding construction on the opposite side for \(g\).

More generally, on any module carrying the comparisons with a specified unit vector \(\Omega\), take the left cost to be
\[
        \inf_{w\in E^n}\left(\|w\|^p+\|A_E w+b_E\Omega\|^p\right) .       \tag{5}
\]
For an affine comparison with substitution matrices \(T,L\), test at a tuple of variables and the mark vector whose only nonzero entry is \(\Omega\) in the chosen coordinate.
Substitute \(T_E w+L_E t\) on the smaller side for this mark tuple \(t\).
Taking the infimum and summing proves the affine test.
For the central mark test take a list of fitted columns \(w_j\) and replace it by the list with entries \(\sum_j\pi_E(U_{jl})w_j\).
The residuals transform by the same rule by centrality.
Both sums of powers decrease by (1) and the inherited column comparisons, applied to each fixed row of the tuples.
Independent infima give the desired comparison.
The right construction is the same on the opposite algebra.
Splitting and normalization are automatic, and (3) gives coupling whenever the two empty scalar measurements are \(f,g\).

On the cyclic module (5) equals (4) by density.
For any bilateral point over the same pair, the affine comparison with no variables on the larger side gives
\[
        V_{\mathrm L}(A,b)\le
                      V_{\mathrm L}\left(\varnothing,\binom{z}{Az+b}\right)
                      \qquad(z\in R^n).
\]
This bounds its value by (4), and the same holds on the right.
Thus the cyclic point is greatest.

### An exposed pair with several extreme extensions

On \(C_4\), the shifts are isometries spanning the algebra and (1) holds since the actions coincide.
Let \(s=1+u+u^2+u^3\).
For a candidate \(h\) in \(K_X\) and \(p\ne2\) take the functional
\[
  h(s)+\operatorname{sign}(p-2)
         \big(h(1+u^2)+h(1-u^2)-2h(1)-2h(u^2)\big).                   \tag{6}
\]
On a unit vector \(y\) the first term vanishes exactly when the coordinates sum to zero.
The second term is always nonnegative and vanishes exactly when no pair of opposite coordinates are both nonzero.
Indeed for complex \(a,b\) the sign of
\(|a+b|^p+|a-b|^p-2|a|^p-2|b|^p\) is the sign of \(p-2\) if \(ab\ne0\), and it vanishes otherwise.
Apply convexity or concavity of \(t^{p/2}\) to the two squared absolute values and then compare \((|a|^2+|b|^2)^{p/2}\) with \(|a|^p+|b|^p\), strictly for two positive arguments.
This is [Lamperti, Lemma 2.1](../audits/literature/Lam58/readme.md#unaudited-discovery-overview).

Consequently the zero vectors of the test on the unit sphere are precisely the phase multiples of shifts of \(\xi\).
They have identical measurements since the algebra commutes with the shift.
To see that only \(f\) has value zero on the closed convex hull, fix an entry \(a\in R\) and \(\epsilon>0\).
On the compact unit sphere the absolute difference of that measurement from \(f(a)\) is bounded by \(\epsilon\) plus a constant times (6).
Indeed (6) has strictly positive minimum on the compact set where the difference is at least \(\epsilon\), if that set is nonempty.
The bound persists on the closed convex hull and \(\epsilon\) is arbitrary.
Applying (6) on each side and adding exposes \((f,f)\).

Let \(Z\) be the subspace of vectors with zero coordinate sum.
The translates of \(\xi\) span \(Z\), so this is the cyclic realization.
Both \(Z\) and the ambient \(X\) can be used in (5) with \(\Omega=\xi\), independently on the two sides.
All choices have the same empty data.
For one fitting variable use
\[
                 A=\binom11,\qquad b=\binom{1}{1+u}.
\]
After scaling by \(2^{1/p}\) the two target columns at the vector are \(e_0-e_1\) and \(e_0-e_2\).
On \(X\) minimize coordinate by coordinate.
For \(p>1\) the unique minimizer in the scaled coordinates is
\[
             \frac{1}{1+c}(-c,1,1,0),\qquad c=2^{1/(p-1)} .
\]
Indeed the first coordinate minimizes \(|t|^p+2|t+1|^p\), the next two minimize \(2|t|^p+|t-1|^p\), and the last minimizes \(3|t|^p\).
Imaginary parts cannot improve the answer, and differentiation gives the displayed values.
For \(0<p\le1\) the unique minimizer is \((-1,0,0,0)\), by \(|t|^p+|t\pm1|^p\ge1\) and the repeated term.
Except at \(p=2\) the minimizer lies outside \(Z\).
The restricted cost is strictly greater by continuity, finite dimension and growth at infinity.
This proves the rectangle assertion by independent choice on the right, using the transposed pair there, and convex combinations of the four points.

For clarity, the rectangle supplies at least four extreme points even without asserting that the displayed ambient fits are extreme.
The fiber is a face by (6) and is compact for pointwise convergence.
Indeed every value lies between zero and the prescribed empty value of its mark by C1258 v2, and all defining constraints are closed within the product of those intervals.
Compactness follows by extending a family of closed sets with the finite intersection property to an ultrafilter and taking the limit in each compact interval.
There are no conditions coupling the two lists of nonempty values, so the fiber is the product of its left and right projections.
Taking separately the minimum or maximum of the two indicated observations produces four nonempty disjoint compact faces.
Each contains an extreme point by taking a minimal nonempty compact face under inclusion.
Such a face exists by compactness for chains and maximality applied in reverse order.
If two of its points differed, maximizing a distinguishing coordinate would give a strictly smaller nonempty compact face.
A face of a face is a face, so all four singleton faces give extreme points of the full spectrum.

Finally for \(p=2\) the shift representation identifies \(R\) with the algebra of all diagonal matrices on the four Fourier modes, since the four eigenvalues of \(S\) are distinct.
The two tests are the sums of squares comparisons in this commutative finite-dimensional star algebra, by testing each mode and using positive square roots there.
On the row side the norm of the transpose on each mode gives the same comparison as the adjoint after conjugating the input.
[C1253 (3)](Yin_C_A1253_v1.md#recognition-and-finite-approximations) thus gives a unique point for the given empty data, which determine the state by evaluation at positive square roots.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T10:08 |
| status | open |
| reason | I propose the cyclic extension as the greatest point for prescribed empty data. Independent review of the construction and the four-cycle separation is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two actions, attainable empty observations, greatest cyclic fit, an exposed pair and four distinct extreme extensions. |
| argument | [Argument](#argument) | Additivity, convex hull, module realization, transfer of substitutions, exposure, strict separation and compact faces. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Comparisons, splitting, the empty bound, coupling and automatic unit values. |
| dependency | [C1269](Yin_C_A1269_v1.md#decision-reviewed-matrix-powers) | Translation argument for additivity down single columns, adapted to the two actions. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Unique normalized quadratic fits in the Hilbert case of the cyclic group. |
| dependency | [Lamperti, Lemma 2.1](../literature/pdf/Lam58.pdf#page=2) | Source for the disjointness test, proved here by scalar convexity and concavity. |

### Decision reviewed-cyclic-extension

| Field | Value |
| --- | --- |
| date | 2026-12-22T10:12 |
| status | proved |
| reason | I accept R1221 on the prescribed empty data, their greatest cyclic extension and the example on the cyclic group of order four, including the [source attributions](../audits/reviews/Yin_R_A1221_v1.md#source-attribution). Even exposed data can admit distinct extreme extensions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two actions, attainable empty observations, greatest cyclic fit, an exposed pair and four distinct extreme extensions. |
| argument | [Argument](#argument) | Additivity, convex hull, module realization, transfer of substitutions, exposure, strict separation and compact faces. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Comparisons, splitting, the empty bound, coupling and automatic unit values. |
| dependency | [C1269](Yin_C_A1269_v1.md#decision-reviewed-matrix-powers) | Translation argument for additivity down single columns, adapted to the two actions. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Unique normalized quadratic fits in the Hilbert case of the cyclic group. |
| dependency | [Lamperti, Lemma 2.1](../literature/pdf/Lam58.pdf#page=2) | Source for the disjointness test, proved here by scalar convexity and concavity. |
| dependency | [Hanche-Olsen, Proposition 20 and Theorem 21](../literature/pdf/Han04--v1-6.pdf#page=6) | Attribution for separation from the closed convex hull and the proof of extreme point existence by minimal faces. |
| dependency | [Kehle, Proposition 1.21 and Theorem 1.22](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Attribution for the finite intersection criterion and compactness of the product of closed bounded intervals. |
| review | [R1221](../audits/reviews/Yin_R_A1221_v1.md#finding) | Independent inspection of both actions, convex hull and cyclic model, variable and mark comparisons, the exposed pair and all dependencies. |
