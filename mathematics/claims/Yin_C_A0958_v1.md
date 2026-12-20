---
author: Yin
---

# Uniform tracial comparison from the slope of an affine pencil

The [logarithmic germ](Yin_C_A0844_v1.md#statement) determines each marked bounded tracial law.
For sequences one can compare a bounded derivative uniformly over all coefficients of a fixed size.
The derivative still makes sense for arbitrary affiliated inputs.
We identify exactly the joint metric data of linear systems this comparison retains, even when the coefficients move and the corresponding limits of individual solution spaces are unknown.

## Statement

### A uniform test

Let \(X_j,Y_j\) be tuples with the same finite number of entries, each in the affiliated algebra of a von Neumann algebra with a faithful normal tracial state.
The algebras can vary across the two lists and with \(j\).
Use the respective summed traces \({\rm t}\) on matrix diagonals.
Let
\[
             r(A)={\rm t}\big((I+A^*A)^{-1}\big)
\]
for a rectangular affiliated matrix.
For bounded input this is the derivative with respect to \(\log\epsilon\) of \(\tfrac12{\rm t}\log(A^*A+\epsilon^2 I)\) at \(\epsilon=1\).
Use an **affine** matrix \(L(x)=D_0+\sum_i D_i x_i\) with constant complex matrices of a common shape and no automatically adjoined letters.
Consider
\[
             \sup_L |r(L(X_j))-r(L(Y_j))|\to0                      \tag{1}
\]
for each fixed square size, with **no** bounds on the coefficients, the same \(L\) on both sides.
Using rectangular sizes gives the same condition.

For fixed matrix shapes take the submodule of right affiliated columns
\[
                    W(X)=\{v:\exists w,\ B(X)v+C(X)w=0\},          \tag{2}
\]
using matrix polynomials in the listed letters, with a fixed degree bound.
Write \(P_W\) for its orthogonal range projection.
For example \(W\) can be the graph, kernel or image of a polynomial matrix, or the image of another system under coordinate projection.
Condition (1) is equivalent to each of the following comparisons.

- For each form (2), normalized scalar traces of the individual entries of \(P_W\) differ by \(o(1)\), uniformly over all coefficients.
- For every fixed finite list of such forms and every fixed word in the entries of their projections and adjoints, the two scalar traces of that word differ by \(o(1)\) uniformly over all coefficients in the forms.

In either comparison the sizes and degree bounds are arbitrary but fixed before the limit.
If the list of letters contains the adjoint of each generator as an additional input with the prescribed values, (1) is also equivalent to
\[
    \sup_F |r(F(X_j))-r(F(Y_j))|\to0                               \tag{3}
\]
for every fixed template using scalar coefficients, blocks, arithmetic, adjoints and relative inverses.
Here the supremum is over the coefficients of that template.
The analogous differences of tracial ranks of these expressions tend to zero uniformly as well.
There is no uniform bound required on the norms of the expressions, on inverses on their supports or on the number of sites in a finite model.

### A necessary condition for comparison by similarities

In the special case of two tuples of matrices of the same size \(n_j\) with normalized matrix traces, suppose there are invertibles \(S_j\) and unitaries \(U_j\) such that
\[
       \|S_j-U_j\|\to0,\qquad
           \max_i\operatorname{rank}(X_{j,i} S_j-S_jY_{j,i})/n_j\to0 .
                                                                     \tag{4}
\]
Then (1) holds for the indicated list.
No norm bounds on the matrices are necessary.
For the comparison including adjoints in the list, (4) is required for those added coordinates too.

## Argument

### Passing to an exact equation at fixed index

Adding zero rows and columns to a rectangle changes \(r\) only by the number of added columns.
Every polynomial system is equivalently the projection of an affine kernel by introducing a variable for each intermediate product, as in [C837](Yin_C_A0837_v1.md#limits).
The number of variables and equations can be bounded and padded uniformly at fixed degree and shape.
Write the resulting affine kernel matrix as \(A\) with \(m\) input columns, and write \(P=\pi_{\ker A}\).
Range, kernel and projected solution submodules are summands over the affiliated ring by the [support inverse identities](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
These statements require no boundedness of \(A\).

For a positive definite constant matrix \(G\ge I\), the quantity
\[
             {\rm t}\big((G+t A^*A)^{-1}\big)
\]
is the test in (1) at the affine matrix stacking \(\sqrt t A\) above \((G-I)^{1/2}\).
As \(t\to\infty\), it tends to
\[
                         {\rm t}_P((PGP|_P)^{-1}) .                \tag{5}
\]
For the calculation put \(B=AG^{-1/2}\) and factor the inverse as
\(G^{-1/2}(I+tB^*B)^{-1}G^{-1/2}\).
The middle factor tends strongly to the kernel projection of \(B\) by bounded spectral calculus, with convergence of the trace after the indicated bounded multiplications by normality.
The kernel is the image of \(G^{1/2}P\).
Its projection is \(G^{1/2}P(PGP|_P)^{-1}PG^{1/2}\) by multiplication, where the corner inverse is extended by zero.
This proves (5) with the original trace restricted to that corner.

At each index, the absolute difference in (5) on the two lists is bounded by the supremum in (1) at a fixed enlarged size.
One takes the **same** \(t\) before the two limits at that index.
There is no assertion of a uniform speed of strong convergence in (5).

For any constant \(0\le D\le I\) use \(G=I+sD,\ 0\le s<1\).
Expansion of (5) gives the constant term \({\rm t}(P)\) and coefficients
\[
                   (-1)^a{\rm t}((P D)^a),\qquad a\ge1 ,
\]
using cyclicity.
Their absolute values are at most \(m\).
Thus the differences of each coefficient tend to zero uniformly over the forms and these \(D\).
For instance induct on \(a\).
Subtract the lower powers, divide by \(s^a\) at fixed positive \(s<1\) and take the upper limit of the differences.
The unremoved tail after the term of order \(a\) costs at most \(2ms/(1-s)\).
Now decrease \(s\) to zero.

### Removing the auxiliary variables

The kernel projection just treated may include the auxiliary coordinates.
Write the entire affine equation as \(Bv+Cw=0\), with \(v\) the retained output coordinates, and \(W\) as in (2).
For \(\delta>0\) replace \(w\) in the equation by \(\delta^{-1}w\).
The resulting kernel is the orthogonal sum on columns of
\[
                 \{(v,-\delta C^\dagger Bv):v\in W\},\qquad
                         \{0\}\oplus\ker C .
\]
Indeed \(Bv\) lies in the range of \(C\) for \(v\in W\), and the chosen preimage belongs to the initial summand of \(C\).
This is an affine equation after the scaling.
As \(\delta\downarrow0\) its projection tends in measure and in trace Hilbert space norm to \(P_W\oplus\pi_{\ker C}\).
For example put \(J=-C^\dagger B P_W\).
In the retained domain the graph projection is the product of \(\binom{P_W}{\delta J}\), the corner inverse of \(P_W+\delta^2 J^*J\) and the adjoint row, as in [C837](Yin_C_A0837_v1.md#graph-coordinates).
The middle term tends in measure to \(P_W\), and the two outside factors converge in measure by scalar scaling.
Use [continuity of multiplication](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) and the bound of one on the projections to get the asserted Hilbert space convergence.

Choose \(D\) supported on the retained coordinates.
The uniform comparisons for \({\rm t}((PD)^a)\) therefore hold for the projections in (2), since the comparison for each fixed index includes **all** positive rescalings of the auxiliary coordinates.
More explicitly, take the supremum of the coefficient differences over all affine inputs of the padded size at that index before passing to the two \(\delta\) limits.
The comparison of the limit values has that same bound.

### Recovering all entries together

As in [C832](Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators), take direct sums of the forms and repeat them if needed.
For fixed order \(a\) the trace coefficient without its sign is a complex homogeneous polynomial in the entries of \(D\).
The supremum norm on positive definite contractions is a norm on this finite-dimensional polynomial space.
Indeed the Hermitian matrices form a real form of all complex matrices, and a polynomial vanishing on a nonempty open subset of this real form vanishes identically.
Norm equivalence gives the same vanishing differences uniformly on all constant matrices in the unit ball at this size.
Placing matrix units on the directed cycle through \(a\) copies of the direct sum selects \(a\) times the trace of any prescribed word of length \(a\) in the projection entries, by [the cycle multiplication](Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators).
Adjoints exchange entry indices.
This proves the joint assertion, which includes the individual one.

Conversely, for the graph \((x,Lx)\) the input diagonal block of its projection is \((I+L^*L)^{-1}\) by the same graph formula.
The individual entries already give (1).
The slope interpretation on bounded inputs follows from scalar spectral differentiation.

For an alphabet closed under adjoints use the [graph induction of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) for each fixed template.
In particular \(y=T^\dagger v\) means \(y=T^*w\) for some \(w\) and \(T^*(Ty-v)=0\), on affiliated columns.
The induction introduces only a bounded number of coordinates for a given template.
It works on the affiliated inputs themselves since all these identities use only ring operations and the two supports there.
Thus the graph input block gives (3).
The image form gives the rank by the trace of its projection.
Conversely (3) includes the affine pencils.
These comparisons put no adjoints into a shorter alphabet by inference from pointwise tracial laws.

### An almost unitary comparison

In (4) write \(n=n_j,\ S=S_j,\ U=U_j\) and let \(L\) have size \(m\)-by-\(l\).
Write \(S_s=I_s\otimes S,\ U_s=I_s\otimes U\).
For \(A=L(X_j), B=L(Y_j)\), the rank of \(A S_l-S_m B\) is at most
\(\sum_i\operatorname{rank}D_i\operatorname{rank}(X_{j,i} S-SY_{j,i})\).
The two subspaces
\[
                 \operatorname{graph}A,\qquad
                  (S_l\oplus S_m)\operatorname{graph}B
\]
therefore intersect in codimension \(o(n)\) in both, uniformly by the common input vectors in the kernel of that difference.
The two orthogonal projections differ by rank \(o(n)\), since the difference vanishes both on the intersection and on the orthogonal complement of the sum.
Their norm is bounded.

For any subspace, its images under \(S_l\oplus S_m\) and \(U_l\oplus U_m\) have projections at operator norm distance tending uniformly to zero.
Indeed the distance of each unit vector in the first image to the second is at most \(\|S-U\|\|S^{-1}\|\), and in the opposite direction it is at most \(\|S-U\|\).
These bounds control the sum of the norms of the two cross products of a projection and a complementary projection, bounding the difference by subtraction.
Input block traces divided by \(n\) thus have vanishing differences between the three projections, and the unitary change keeps the input trace exactly.
The graph formula proves (1).

## Current assessment

[Selected decision](#decision-reviewed-uniform-slopes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:04 |
| status | open |
| reason | Identify the exact uniform content of the regularized affine comparison when the coefficients may vary with the two realizations. Require a necessary test for approximate simultaneous similarity in relative rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The bounded derivative test, individual and joint projection comparisons, projected affine equations over arbitrary affiliated inputs, regular expressions for the enlarged alphabet and near-unitary necessity. |
| argument | [Argument](#argument) | The two projection limits at fixed index, coefficient extraction uniform at fixed shape, direct sums and matrix cycles, graph induction, intersections and the norm estimate for transported subspaces. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Systems on affiliated columns, relative inverses, graph projection formula and conversion to affine equations. |
| dependency | [C832](Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators) | Matrix cycles recovering words of projection entries. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial continuity in measure and bounded projection limits. |
| support | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | The logarithmic germ and its original markings. |

### Decision reviewed-uniform-slopes

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:10 |
| status | proved |
| reason | Both projection limits retain the coefficient supremum at fixed size, including after auxiliary coordinates are removed. The graph comparison proves necessity with exactly the listed letters. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The bounded derivative test, individual and joint projection comparisons, projected affine equations over arbitrary affiliated inputs, regular expressions for the enlarged alphabet and near-unitary necessity. |
| argument | [Argument](#argument) | The two projection limits at fixed index, coefficient extraction uniform at fixed shape, direct sums and matrix cycles, graph induction, intersections and the norm estimate for transported subspaces. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Systems on affiliated columns, relative inverses, graph projection formula and conversion to affine equations. |
| dependency | [C832](Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators) | Matrix cycles recovering words of projection entries. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial continuity in measure and bounded projection limits. |
| support | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | The logarithmic germ and its original markings. |
| review | [R916](../audits/reviews/Yin_R_A0916_v1.md#finding) | Full comparison on affiliated inputs, coefficient uniformity, alphabet restriction, relative inverses and near-unitary necessity. |
