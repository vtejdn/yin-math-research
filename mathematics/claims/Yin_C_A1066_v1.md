---
author: Yin
---
# The quadratic spectrum of an arbitrary unital algebra with involution

Continuity at the zero matrix is enough for representation.
There is no need to test moments or to start with a norm or inverses.
The same representation answers the extension question for a singular matrix.
One can adjoin its inverse on its support exactly when its small nonzero singular values have integrable logarithm.

## Statement

### The points and their comparison

On a unital complex \(*\)-algebra \(A\) use the [quadratic comparison of finite systems](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems).
Take the pointwise topology.
Let \(A_\infty\) be obtained by successively adjoining inverses of \(I+Y^*Y\) as in [C1064](Yin_C_A1064_v1.md#definition-of-the-extensions-and-continuity-at-scale-zero).
Use \(B\subseteq A_\infty\) for the subalgebra of elements \(b\) with \(b^*b\le cI\) for some \(c>0\) in the order of sums of hermitian squares.

Every point is uniquely of the form
\[
 V(X)=V_0(X)+w(X),\qquad
 V_0(X)=\frac{\mathrm t_n\log(I+\pi(X)^*\pi(X))}{\log 2},
 \qquad w(X)=\lim_{a\downarrow0} V(aX) .                              \tag{1}
\]
Here \(X\) has \(n\) columns, \(\pi:A\rightarrow L^0(\mathcal M)\) is a unital \(*\)-homomorphism into the affiliated algebra of a von Neumann algebra with a faithful normal tracial state \(\tau\),
\(\mathrm t_n=\operatorname{Tr}_n\otimes\tau\), and \(\tau\log^+|\pi(x)|<\infty\) for every \(x\in A\).
Uniqueness for \(\pi\) means up to a normal trace preserving isomorphism of the generated von Neumann algebras respecting the indicated images.
The second term \(w\) satisfies exactly the same comparison and direct sum rule with normalization zero and is invariant under positive changes of scale.
Every such pair gives a point.
The split is affine at the level of observations and commutes with pullback.
In particular, points continuous at zero correspond exactly to the indicated tracial laws.
Continuity at zero need only be tested on a set generating \(A\) as an algebra.

For each \(X\), the values on the ray \(aX\) give its whole positive spectral measure, meaning the measure of \(\pi(X)^*\pi(X)\) with total mass \(n\).
The limit \(r(X)=\lim_{a\rightarrow\infty}V(aX)/V(a)\) is a normalized Sylvester rank on \(A\).

**Definition.**
In addition to comparing values pointwise, compare all conditional gains.
Write \(V\le_{\rm g} W\) if \(V(C\mid S)\le W(C\mid S)\) for every pair of matrices of common width.
Then
\[
       V\le_{\rm g} W
       \quad\Longleftrightarrow\quad
       V_0=W_0\quad\text{and}\quad w_V\le_{\rm g} w_W .                \tag{2}
\]
In particular distinct laws with no scale invariant term are incomparable in this order.
For the exact comparison of C1059, gain domination of two normalized points always implies equality.

### Topology and matrix levels

On the points continuous at zero, a net converges to a specified point if and only if both of the following hold.

1. The extended traces on \(B\) converge pointwise to its extended trace.
2. For every generator \(x\) in any one generating set as an algebra, \(V(x)\) converges to its specified value.

One may replace 2 by
\[
                  \lim_{a\downarrow0}\limsup_i V_i(ax)=0             \tag{3}
\]
for each such \(x\).
Here and below inverses adjoined in \(A_\infty\) are evaluated in the affiliated algebra.
For fixed \(m\ge1\) expansion of blocks and division by \(m\) identify the points of \(A\) with the points of \(M_m(A)\) by an affine homeomorphism.
This applies to both backgrounds of C1059, respects both orders and preserves the split in (1).

### Extension across singular inverses

Let \(\mathcal X\) be any set of finite rectangular matrices over \(A\).
Form the universal unital complex \(*\)-algebra over \(A\) with a new matrix \(Z_X\) of transposed size for each \(X\in\mathcal X\), subject to
\[
       XZ_X X=X,\quad Z_X XZ_X=Z_X,\quad
       (XZ_X)^*=XZ_X,\quad (Z_X X)^*=Z_X X .                         \tag{4}
\]
For a point \(V=V_0\) continuous at zero, the following are equivalent.

* It has some quadratic extension to this algebra.
* It has a unique extension among points continuous at zero.
* For every \(X\in\mathcal X\) the omitted-zero logarithm
  \(\mathcal P(X)=\int_{(0,\infty)}\log t\,d\nu_X(t)\)
  is finite, where \(\nu_X\) is the measure of \(|\pi(X)|\) with the summed trace.

Equivalently, for each such \(X\) the function
\[
                  h_X(a)=(\log 2)V(aX)-2r(X)\log a
                    \qquad(a\ge1)                                  \tag{5}
\]
is bounded below.
Its infimum is \(2\mathcal P(X)\), possibly \(-\infty\).
In the unique continuous extension \(\widetilde V\), whenever it exists,
\[
                 2\mathcal P(X)=(\log 2)\big(V(X)-\widetilde V(Z_X)\big).
                                                                         \tag{6}
\]
If one requires actual inverses for square \(X\) instead of (4), add the condition \(r(X)=n\) in size \(n\).
These criteria concern the specified set of matrices over \(A\).
Further inversions of expressions in the new variables require their own tests.

## Argument

### Representation without an inverse hypothesis

[C1062](Yin_C_A1062_v1.md#the-limit-at-zero) gives the unique split and the test on generators before adjoining any inverses.
By [C1064](Yin_C_A1064_v1.md#the-extension-theorem), its continuous part extends uniquely to \(A_\infty\), even if the localization map has a kernel.
There \(I+Y^*Y\) is invertible for every finite \(Y\).
Apply [C1062 with those inverses](Yin_C_A1062_v1.md#recognition-with-inverses-of-positive-forms) and restrict the representation to \(A\).
Conversely an affiliated realization of \(A\) with the stated logarithmic condition extends uniquely to \(A_\infty\) by evaluating the positive inverses.
At each step the new entries are bounded, so the [ring property in HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) preserves the logarithmic condition.
The generated algebra does not change, since spectral operations and affiliated sums and products keep all the new images affiliated with it.
This proves uniqueness on \(A\).
The converse, affineness, pullback and the spectral assertions except for the rank axioms follow by [C1062](Yin_C_A1062_v1.md#recovery-and-examples).

The support trace of an affiliated matrix is the dimension of its image on affiliated columns, as in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
In detail the range projection from the polar decomposition generates this image, by the inverse on the support.
A product can only decrease the range on its left and can only increase the kernel on its right.
Right and left supports have equal summed traces.
For a block upper triangular matrix the range contains the first diagonal image in the first coordinates and projects onto the second diagonal image in the last coordinates.
The polar decomposition of this coordinate projection restricted to the range summand accounts for the second rank, with its kernel accounting for at least the first.
Together with direct sums and the value on \(1\), this proves all the Sylvester axioms.
These are statements about algebraic images over \(L^0(\mathcal M)\), so no claim of closed Hilbert space range enters.

### What comparison of gains detects

For \(a,b>0\) the value \(V(aC\mid bC)\) is
\[
            V_0(\sqrt{a^2+b^2}\,C)-V_0(bC).
\]
Indeed the scale invariant terms cancel by equality of the Gram matrices after stacking.
Letting \(b\downarrow0\) gives \(V_0(aC)\).
On the other hand [C1059 (7)](Yin_C_A1059_v1.md#slopes-in-a-quadratic-background) gives
\[
    V(aI_n\mid C)-V(aI_n)
            =V(C/\sqrt{1+a^2})-V(C)\ \longrightarrow\ -V_0(C)
                   \quad (a\rightarrow\infty).
\]
The two tests under gain domination force equality of the continuous parts.
Subtracting the common gains proves (2) in one direction, and addition gives the converse.
In the exact case empty backgrounds give the pointwise inequality and the gains of \(I_n\) over \(C\) give the reverse one since they equal \(n-r(C)\).

### Topology

Pointwise convergence of continuous points implies the same convergence after extension by C1064.
On \(B\) we have prescribed bounds for every element by [the bounded subalgebra calculation](Yin_C_A1062_v1.md#the-bounded-subalgebra-and-the-graph).
Hence [C1059](Yin_C_A1059_v1.md#recognition) gives pointwise convergence of the extended traces.
Condition 2 and (3) follow immediately.

Conversely, 1 gives convergence of the measures of \((I+\pi_i(X)^*\pi_i(X))^{-1}\) against continuous functions on \([0,1]\) for every fixed \(X\).
Indeed the entries of this inverse come from \(B\), so use polynomial approximation and the mass \(n\).
For \(0<a\le1\) this gives convergence of
\[
 V_i(X)-V_i(aX)=
   -\frac{1}{\log 2}\int_{[0,1]}
               \log(\lambda+a^2(1-\lambda))\,d\mu_{i,X}(\lambda),
\]
where \(\mu_{i,X}\) denotes that inverse measure.
If 2 holds for \(X\), this proves (3) there.
For the reverse use of (3), the displayed integrand is bounded at each fixed \(a\), so one needs small values at scale \(a\) only after taking the upper limit in \(i\).

To propagate (3), direct sum and comparison give
\[
 \begin{split}
      V_i(a(X+Y))&\le V_i(\sqrt2\,aX)+V_i(\sqrt2\,aY),\\
      V_i(aXY)&\le V_i(\sqrt a\,X)+V_i(\sqrt a\,Y).
 \end{split}
\]
The first follows by bounding the square by twice each square and using decreasing gains.
The second follows by first adding \(\sqrt a\,Y\) to the background and using this same matrix as the change of input.
The estimates also hold for the limit point.
Constants have fixed values, and coordinate inclusions and projections reduce a matrix to a finite sum of products with its entries.
Thus (3) holds for every matrix.
The convergent difference above and continuity of the specified point at zero prove convergence on every matrix.

### Matrix levels

Let \(E_{ij}\) denote the constant matrix units of size \(m\), and \(\operatorname{ex}(X)\) the matrix over \(A\) obtained by expanding all \(m\)-by-\(m\) blocks.
If \(V\) is a point over \(A\), put \(V_m(X)=V(\operatorname{ex}(X))/m\).
Expansion respects the two comparisons, including the identity blocks, and gives normalization and direct sums.

Conversely, for a point \(W\) over \(M_m(A)\) put
\(V(Y)=m W((Y_{ij}E_{11})_{ij})\),
using the entrywise corner embedding.
Both kinds of points are invariant under permutations of individual expanded coordinates in the domain or codomain.
These are implemented by invertibles over the block algebra, unitary in the quadratic comparison, so comparison with empty backgrounds works in both directions.
Likewise zero padding changes no value by direct sum with a matrix of empty width or height.
Thus \(m\) copies of \(E_{11}\) have the value of \(I_m\) after permutations and padding.
This proves normalization of \(V\).
The corner preserves direct sums and products.
For exact comparison it preserves the factorizations.
For quadratic comparison it preserves the observation inequality, and the background inequality gains the positive complementary projection on the input side of the upper bound.
This proves comparison for \(V\).
Expanding a corner, or taking the corner entrywise after expanding, gives the original matrix up to permutations and zero padding, proving the two inverses.
The formulas preserve both orders, are continuous and affine, and commute with (1) by scaling.

### Adding an inverse on the support

The algebra for (4) is the free unital \(*\)-extension by the entries modulo the indicated relations and their adjoints.
Suppose there is any extension of the point.
Taking its continuous part preserves the restriction by (1).
By uniqueness of the generated realization, the original \(X\)'s still have their original laws in this representation.
The new \(Z_X\) must act as the affiliated inverse on the support, the Moore–Penrose inverse \(\pi(X)^\dagger\).
In fact the first and third equations make \(XZ_X\) the orthogonal projection onto the image on affiliated columns, and the second and fourth give the corresponding initial projection \(Z_X X\) with kernel equal to \(\ker X\).
To see uniqueness, selfadjoint projections with the same image coincide by multiplication and taking adjoints, and equality of kernels gives equality of the complementary projections.
For two solutions \(Z,Z'\) we then have \(Z=ZXZ=ZXZ'=Z'\).
Existence in \(L^0(\mathcal M)\) follows by polar decomposition and scalar inversion off zero, taking zero on the kernel.

By polar decomposition the measure of the nonzero singular values of this inverse is the pushforward of \(\nu_X|_{(0,\infty)}\) under \(t\mapsto1/t\).
Thus its positive logarithm is integrable exactly when the negative logarithm of \(X\) off zero is integrable.
This proves necessity.
Conversely all such inverses can be used simultaneously in the original affiliated algebra if the indicated integrals are finite.
The ring and matrix entry properties in [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) give (1) for the enlarged algebra with \(w=0\).
The solution for each inverse is determined inside the original generated von Neumann algebra, which proves uniqueness among continuous points.
This reasoning also applies when square matrices are required to be invertible, precisely with trivial kernel and full range support by equality of the two support traces and faithfulness.

Finally (5) equals the integral of \(\log(t^2+a^{-2})\) on \(t>0\).
The integrable bound at \(a=1\) and monotone convergence of the difference from it give the stated infimum.
When finite, subtract the logarithms for the inverse using
\(\log(1+t^2)-\log(1+t^{-2})=2\log t\)
off zero.
The kernel contributes zero to each regularized logarithm.
This proves (6), including the zero matrix.

## Current assessment

[Selected decision](#decision-reviewed-general-representation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:46 |
| status | open |
| reason | The two representation results combine on the original algebra, with additional tests for comparison, convergence and singular inverses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All unital complex algebras with involution, comparison, affine topology, matrix levels and the extension test for a family of singular or actual inverses. |
| argument | [Argument](#argument) | Restriction of the realization, rank axioms, complementary gains, topology through bounded forms, corner equivalence and the logarithmic tests. |
| dependency | [C1059](Yin_C_A1059_v1.md#decision-reviewed-comparison) | Both background comparisons, scalar dilation and topology at fixed bounds. |
| dependency | [C1062](Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | The split, bounded subalgebra, tracial realization with inverses, uniqueness and spectral recovery. |
| dependency | [C1064](Yin_C_A1064_v1.md#decision-reviewed-extension) | Unique continuous extension and the pointwise topology after iterating inversions. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support summands and inverses on them for affiliated columns. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and matrix entry properties for the finite positive logarithm. |

### Decision reviewed-general-representation

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:52 |
| status | proved |
| reason | Localization preserves the continuous part and determines its generated law. The inverse on the support has finite positive logarithm exactly under the stated condition. In (4) the first relation also gives \(X(I-Z_X X)=0\), the kernel inclusion used with the other relations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All unital complex algebras with involution, comparison, affine topology, matrix levels and the extension test for a family of singular or actual inverses. |
| argument | [Argument](#argument) | Restriction of the realization, rank axioms, complementary gains, topology through bounded forms, corner equivalence and the logarithmic tests. |
| dependency | [C1059](Yin_C_A1059_v1.md#decision-reviewed-comparison) | Both background comparisons, scalar dilation and topology at fixed bounds. |
| dependency | [C1062](Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | The split, bounded subalgebra, tracial realization with inverses, uniqueness and spectral recovery. |
| dependency | [C1064](Yin_C_A1064_v1.md#decision-reviewed-extension) | Unique continuous extension and the pointwise topology after iterating inversions. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support summands and inverses on them for affiliated columns. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and matrix entry properties for the finite positive logarithm. |
| review | [R1023](../audits/reviews/Yin_R_A1023_v1.md#finding) | The complete statement, both representation directions, topology, matrix levels, gains, inverse criterion and all cited inputs. |
