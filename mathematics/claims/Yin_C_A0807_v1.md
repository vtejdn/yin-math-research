---
author: Yin
---

# Interpolating kernel vectors and detecting one moving character on a subgroup

For [A0003](../tasks/Yin_T_A0003_v3.md#contract), a way to descend from a larger group is to move the characters of the subgroup with a parameter.
The [divided differences of C419](Yin_C_A0419_v1.md#families-of-representations) use a prescribed scalar twist on the whole subgroup representation.
Here it suffices to follow one joint eigenspace of positive trace.
The projection onto it may vary with the parameter, and the coefficient functions may be algebraic rather than rational.

In an investigation for Yin on 15 December 2026 UTC a delegated researcher proposed using a simultaneous eigencharacter of a finite-dimensional deformation and supplied the trace argument for scalar translates below.
The main researcher proposed the preliminary test on scalar projections.
On 16 December I used interpolation of kernel vectors to read the moving component directly, also for representations in arbitrary finite tracial algebras.

## Statement

For a discrete group \(J\), use left convolution, the group von Neumann algebra \(M_J\) with its group trace, and the affiliated algebra \(U_J\).
Write \(R_J\) for the actual \(*\)-regular closure of \(\mathbb CJ\) in \(U_J\), and \(E_J\) for its rank closure.
We use ranks of range projections, with unnormalized sums of the traces on matrix diagonals.
A finite regular expression uses sums, products, adjoints and relative inverses, the inverses on the supports extended by zero.

Let \(A\le G\) be free abelian of finite rank \(r\) with basis \(h_1,\ldots,h_r\).
For each \(j\) suppose there are a nonempty open arc \(I\subset\mathbb T\), a finite von Neumann algebra \(N\) with faithful normal tracial state, and unitary representations
\[
                           v_z:G\longrightarrow\mathcal U(N)
                                   \qquad (z\in I)
\]
with the following two properties.

* Each \(v_z(g)\) is given by a fixed finite regular expression in fixed elements of \(N\) and scalar functions holomorphic near the arc and algebraic over \(\mathbb C(z)\).
  The expression and the scalar functions may depend on \(g\).
* For constants \(\lambda_i\in\mathbb T\), \(i\ne j\), the joint eigenspace
  \[
        v_z(h_j)\xi=z\xi,\qquad v_z(h_i)\xi=\lambda_i\xi\quad(i\ne j)             \tag{1}
  \]
  on \(L^2(N)\) has nonzero projection \(e_z\) for every \(z\in I\).

The data may differ between coordinates.
Then for every group \(J\) containing \(A\) and admitting a homomorphism to \(G\) identical on \(A\), the [filtrations of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) agree for \(A\le J\).
In particular
\[
             E_J\cap U_A=R_J\cap U_A=\operatorname{Frac}(\mathbb C A).          \tag{2}
\]
The same filtration assertion holds at \(B\le J\) with \(A\le B\) of finite index.
In that case \(E_J\cap U_B=R_B=E_B\).

Consequently for a connected graph of groups, suppose at each incidence that the edge subgroup has such a free abelian subgroup of finite index, using the representation test in the incident vertex.
Write \(J\) for the fundamental group and \(J_v\) for the vertices.
With \(\Lambda\) the additive group of matrix ranks over the complex group ring and \(D\) its division closure, one has
\[
            \Lambda(J)=\sum_v\Lambda(J_v),\qquad
       \big(\forall v,\ D_{J_v}=R_{J_v}\big)\ \Longrightarrow\ D_J=R_J .         \tag{3}
\]
Thus integer ranks transfer from the vertices in [A0001](../tasks/Yin_T_A0001_v1.md#contract), also covering the finitely presented case of [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The closure equality transfers complete deletion in A0003.
No determinant hypothesis or common rank denominator is needed.

We also prove the following interpolation assertion.
For a finite matrix whose entries are finite sums of fixed elements of a finite tracial von Neumann algebra times scalar functions holomorphic near an open arc, kernel vectors polynomial in those functions are dense in the Hilbert kernel at almost every parameter.
Only polynomials solving the equations identically are used.
In this assertion alone, the scalar functions need not be algebraic.

## Argument

### Interpolating the kernel

Work in the standard trace Hilbert space \(L^2(M)\) of a finite von Neumann algebra \(M\) with faithful normal tracial state.
Use the left action of \(M\).
Write \(D(z)\) for the matrix in the interpolation assertion, with \(a\) columns.
All parameters are on a common connected neighborhood of the arc, shrinking it as needed.
By [C128](Yin_C_A0128_v1.md#statement) its nullity equals a fixed \(\nu\) off a countable set.
Indeed the ranks at or below a threshold strictly below the supremum lie over a proper algebraic condition on the scalar functions along the arc.
At least one defining polynomial is not identically zero there, so its zeros are countable.
Use countably many thresholds.
The same observation applies to any matrix polynomial in a finite list of such functions with fixed bounded operator coefficients.

Let \(L_n\) be the complex linear span of the monomials of degree at most \(n\) in the scalar functions occurring in \(D\), including 1, and \(d_n=\dim L_n\).
The dimensions are nondecreasing and at most polynomial in \(n\), so \(d_{n+1}/d_n\to1\) along a subsequence.
Give these spaces arbitrary bases.
Let \(K_n\) consist of all coefficient lists of
\[
            \xi(z)\in L_n\otimes_{\mathbb C}L^2(M)^a,\qquad
                                D(z)\xi(z)=0
\]
identically on the arc.
It is the kernel of a fixed matrix over \(M\) by expanding in \(L_{n+1}\).
Write \(\dim_M\) for the trace dimension of a closed right module, and take closures in computing dimensions of images.

A space of \(d\) linearly independent holomorphic functions admits \(d\) evaluation points with invertible evaluation matrix, even after excluding a countable set.
Otherwise the evaluation vectors would not span and a nonzero combination would vanish identically.
Use \(d_{n+1}\) such points for \(L_{n+1}\) where \(D\) has nullity \(\nu\).
Testing at those points suffices for the identical equation and costs at most \(a-\nu\) in dimension per point.
Hence
\[
                    \dim_M K_n\ge a d_n-(a-\nu)d_{n+1}.                        \tag{4}
\]
This uses only subadditivity of ranks for stacked operators and injectivity of scalar interpolation, also for vector coefficients.

The dimension of the evaluation of \(K_n\) at \(z\) is constant, say \(\rho_n\), off a countable set.
Apply C128 to the evaluation row times the fixed projection onto \(K_n\).
Evaluating at \(d_n\) such points that interpolate \(L_n\) is injective on \(K_n\).
The dimension of the image is at most the sum of the \(d_n\) individual dimensions, so
\[
                a-(a-\nu)d_{n+1}/d_n\le\rho_n\le\nu .
\]
In these calculations rank equals the dimension lost from the kernel by polar decomposition.
Outside one countable set, the closed images increase with \(n\) and their dimensions tend to the full kernel dimension by (4).
Normality and faithfulness of the trace prove the interpolation assertion.
More precisely, it suffices to use the finitely many columns of the projection onto each \(K_n\), viewed as polynomial vectors, and to take closed right spans of their evaluations.

### The field on the subgroup

Identify \(U_A\) with measurable functions finite almost everywhere on the Haar torus \(\mathbb T^r\).
For the Fourier convention and the affiliated multiplication operators see Anantharaman and Popa, [Example 1.3.8](../literature/pdf/AP18.pdf#page=15) and [Theorem 7.2.8 and Example 7.2.9](../literature/pdf/AP18.pdf#page=111).
For each of the arcs, write \(\chi_z\) for the character in (1), using its values in the chosen basis.
Use the given homomorphism to view the representations on \(J\), and also on any amalgam of copies of \(J\) over \(A\) by folding.
For such a group \(L\) the assignment
\[
                  g\longmapsto g\otimes v_z(g)
\]
extends to a normal trace-preserving embedding \(\Theta_z:M_L\to M_L\bar\otimes N\).
Indeed this is conjugation of the amplified regular representation by multiplication by \(v_z(g)\) on each fiber over \(g\).
This is Fell absorption as in [Bekka, de la Harpe and Valette, Proposition E.2.5 and Corollary E.2.6(ii)](../literature/pdf/BHV08--draft-2007.pdf#page=419).
The product trace agrees on the group ring and hence on the von Neumann algebra.
The embedding preserves affiliated operations and ranks by spectral calculus.
For \(f\in U_A\) we have
\[
        \Theta_z(f)(1\otimes e_z)=f_z\otimes e_z,\qquad
              f_z(w)=f(w\chi_z).                                                \tag{5}
\]
This follows on \(A\) and then by measurable functional calculus.
The projection \(e_z\) is given by regular operations as the kernel projection of the column of equations (1).
On the arc the conjugates of the scalar coefficient functions also have holomorphic algebraic extensions, by \(u(z)\mapsto\overline{u(1/\bar z)}\).

Take a projection \(p\in E_L\cap U_A\) and fix \(z_0\in I\).
The rank of
\[
                          (p_z-p_{z_0})\otimes e_z                              \tag{6}
\]
is constant off a countable subset.
In fact approximate \(p\) in rank by regular expressions in \(\mathbb CL\) before applying \(\Theta_z\) in (5).
For the fixed term use \(p_{z_0}\) itself as a bounded coefficient.
The errors in rank are uniform in \(z\).
For each approximant the rank is constant off a countable set, by the [graph equations of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) and C128.
The graph construction uses only the affiliated regular operations, so it works in the product von Neumann algebra.
In detail, impose output zero, then also input zero, and subtract the two nullities to obtain the kernel dimension of the expression.
The auxiliary matrices have bounded entries polynomial in the scalar functions and their indicated conjugates.
A countable union of exceptions suffices to pass to (6).

Likewise \(\tau_N(e_z)\) is a positive constant off a countable set.
Thus \(\operatorname{rk}(p_z-p_{z_0})\) is constant there.
It is also the squared \(L^2\) distance between the two commuting projections, continuous by translation continuity, which follows by approximating with finite Fourier sums.
At \(z_0\) it is zero.
This gives invariance under a neighborhood of the identity in coordinate \(j\), hence the entire circle.
Doing this for every coordinate makes \(p\) constant.
Consequently
\[
                         E_L\cap U_A\text{ is a field}.                           \tag{7}
\]
Indeed the intersection is closed under relative inversion by [C417](Yin_C_A0417_v1.md#operations-and-limits), and the support of every nonzero element is one.
Matrix projections over this field have integer trace, by choosing field bases of image and kernel.

### Reading just the eigenspace in (1)

Let \(f\in E_J\cap U_A\).
By (7) for the amalgam of countably many copies over \(A\), the trace gap in [C699](Yin_C_A0699_v1.md#statement) is one.
Its formula (3) places \(f\) in \(R_\Gamma\), where \(\Gamma\) is the amalgam of three copies of \(J\) over \(A\).
Fix an expression there and one of the arcs.
By (5) a finite system with auxiliary coordinates gives the graph on the trace Hilbert space of \(M=M_\Gamma\bar\otimes N\) defined by
\[
                 x=(1\otimes e_z)x,\qquad y=\Theta_z(f)x .
                                                                            \tag{8}
\]
Here and below the graph in Hilbert space is closed.
In detail, impose the eigenspace equations on \(x\) and the graph equations of C516 for \(\Theta_z(f)\).
The expression uses only finitely many group labels, each with a finite regular expression for its twisting unitary.
Take the scalar functions needed in all these expressions, the eigenspace equations, and their reflected conjugates.
On a connected neighborhood of the arc they generate a finite extension \(L/\mathbb C(z)\) in meromorphic functions, after shrinking the arc if necessary.
The bounded system has coefficients polynomial in these functions.
The coordinate image on affiliated columns is exactly (8).
On Hilbert vectors the closure of the coordinate image is the same graph, since both projections are the left support of the coordinate map on the kernel, as in [C516, (3)–(4)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
In particular the closed input image is the whole subspace \(1\otimes e_z\), since \(f_z\) is finite almost everywhere.

Apply interpolation to this bounded system.
Take the countable list of input and output vectors obtained from the columns in that argument.
For every \(z\), the corresponding outputs are given by \(y=(f_z\otimes1)x\), by (5).
For all but countably many \(z\) their inputs generate the full indicated input space under closed right span.
Decompose the trace Hilbert space by right cosets \(A g\) of the first group.
On each, Fourier transformation on \(A\) gives \(L^2(\mathbb T^r;L^2(N))\), and the multiplier \(f_z\) acts in the torus variable.

After taking the scalar components in these spaces, the inputs and outputs are pairs of functions \(X_\ell(z,w),Y_\ell(z,w)\), polynomial in the chosen scalar functions of \(z\) with measurable coefficients in \(w\).
Only countably many components are needed.
In fact the countably many coefficient vectors are supported on countably many cosets and take values almost everywhere in a common separable subspace of \(L^2(N)\), by approximation by simple tensors.
For almost every \((z,w)\) one has
\[
                 Y_\ell(z,w)=f(w\chi_z)X_\ell(z,w)
                                     \quad\text{for every }\ell.              \tag{9}
\]
This follows first for each \(z\) at almost every \(w\), then by Fubini.
For each \(z\) outside the exceptional set the inputs cannot all vanish on a positive-measure set \(B_z\) of \(w\)'s.
The left projection \(1_{B_z}\otimes1\) would annihilate the closed right span, although \(1_{B_z}\otimes e_z\ne0\).

It follows that for almost every \(w\) some \(X_\ell(\cdot,w)\) is not identically zero.
The quotient of the corresponding components in (9) gives
\[
             z\longmapsto f(w\chi_z)\ \text{agrees almost everywhere
                             on } I\text{ with an element of }L.              \tag{10}
\]
The extension \(L\) does not depend on \(w\).
No regularity of a choice of eigenvectors in (1) was used.

### Scalar translates on an arc

Suppose a measurable function \(F\) on \(\mathbb T\), finite almost everywhere, satisfies the condition in (10) for translates \(F(wz)\), with almost every \(w\in\mathbb T\).
We show that \(F\) is rational almost everywhere on the circle.

For each good \(w\), a polynomial equation over \(\mathbb C(z)\) for its representative gives, on replacing \(z\) by \(x/w\) and clearing denominators, a nonzero polynomial equation for \(F(x)\) almost everywhere on \(w I\).
The good translates cover the circle, since for any point the set of rotations admitting it has positive measure.
Multiply the equations of a finite subcover to get
\[
            \sum_{j=0}^m p_j(x)F(x)^j=0,\qquad
            p_j\in\mathbb C[x],\quad p_m\ne0,\quad m\ge1 .
\]
Then \(B(x)=p_m(x)F(x)\) satisfies the monic equation
\[
                B^m+\sum_{j<m}p_j p_m^{m-1-j}B^j=0.                          \tag{11}
\]
In particular \(B\) is essentially bounded by the monic root bound.
For every good \(w\), the representative \(b_w\in L\) for \(B(wz)\) satisfies (11) with \(x=wz\) identically by meromorphic continuation from the arc.
The degrees of its monic coefficients are bounded independently of \(w\).

Here is the finite-dimensional consequence of this bound.
Take a basis \(u_1,\ldots,u_d\) of \(L/\mathbb C(z)\) consisting of integral elements over \(\mathbb C[z]\), by clearing leading coefficients as in (11).
For each \(i\),
\[
                              \operatorname{Tr}_{L/\mathbb C(z)}(u_i b_w)
\]
is a polynomial.
Indeed it is a sum of conjugates of an integral product, and a rational function integral over the polynomial ring has constant reduced denominator by divisibility.
Sums and products preserve integrality since the conjugates together generate a finite module algebra, on which multiplication satisfies a monic equation by the determinant argument.

These polynomials have bounded degree independently of \(w\).
Take \(D\) bounding coefficient degrees in (11) and in monic equations for all the \(u_i\).
For each \(w\), away from finitely many exceptional points the conjugates can be evaluated together by specializing the distinct roots of a primitive equation and the rational coordinates of these elements in its power basis.
All the conjugates of both factors are bounded by \(O_w((1+|z|)^D)\) at infinity, since a root of a monic polynomial has absolute value at most one plus the maximum absolute coefficient.
Thus the traces have degree at most \(2D\).
The primitive element exists by [the Stacks Project, Lemma 9.19.1](https://stacks.math.columbia.edu/tag/030N).
The map given by these \(d\) traces is injective by the nondegenerate trace pairing in a finite separable extension.
Indeed in a power basis its Gram matrix is the transpose of the Vandermonde matrix on the distinct conjugates times that matrix.
Therefore the \(b_w\) lie in a finite-dimensional complex vector space.

The restrictions \(B(wz)\) for good \(w\) span a finite-dimensional subspace of \(L^2(I)\).
For each integer \(n\), testing against its orthogonal complement and using Fubini puts
\[
                 \int_{\mathbb T} w^{-n} B(wz)\,dw
                                       =\widehat B(n) z^n
\]
in this subspace, with probability Haar measure.
The distinct powers of \(z\) are linearly independent on any nonempty arc.
Thus only finitely many Fourier coefficients of \(B\) are nonzero.
Division of the resulting Laurent polynomial by \(p_m\) proves the scalar assertion.

### Recovering the intersection and the graph conclusion

Fixing almost every choice of the other torus coordinates in (10) gives the scalar translate hypothesis in coordinate \(j\), since the remaining constants in (1) act by fixed rotations.
Thus \(f\) is separately rational almost everywhere.
The [second scalar assertion of C419](Yin_C_A0419_v1.md#random-rows-and-rational-functions) gives joint rationality, with no prescribed degree bound on the slices.
Conversely the fraction field lies in \(R_A\), since a nonzero Laurent polynomial vanishes on a Haar null set by induction on the number of variables.
This proves (2), including the trivial subgroup when \(r=0\).
It also gives \(E_A=R_A\), as distinct rational functions differ by rank one.

Apply (2) again to the countable amalgam of copies of \(J\) over \(A\), with its fold map.
Now [C417, (2)](Yin_C_A0417_v1.md#conclusions) gives equality of filtrations.
The [finite-index calculation in C419](Yin_C_A0419_v1.md#enlarging-the-smaller-group-by-finite-index) gives the assertion for \(B\), including rank closedness of \(R_B\).
Hence [C417, (5)](Yin_C_A0417_v1.md#conclusions) applies at every incidence to give (3).
For torsion-free vertices the graph group is torsion-free by the same tree argument as in C419.
The A0003 interpretation uses [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected) for the unrestricted equation.
When the vertex closures agree, the graph conclusion removes the entire local commutation test, with no new test on the input \(u\).
The hypotheses on the edge representations have not been established for arbitrary torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-character-arc)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:34 |
| status | open |
| reason | The interpolation argument, extraction on a moving eigenspace and transfer to edge groups await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The interpolation result, finite tracial representation criterion, subgroup filtrations and graph applications. |
| argument | [Argument](#argument) | Generic dimension comparisons, the field test, the scalar component of the graph, arc translates and subgroup descent. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraic rank sublevels for bounded matrix coefficients in an arbitrary finite tracial von Neumann algebra. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph equations over a regular ring of affiliated operators and closure of the projected Hilbert kernel. |
| dependency | [C699](Yin_C_A0699_v1.md#decision-reviewed-three-copies) | Formula (3) under the trace gap on the countable amalgam over the subgroup. |
| dependency | [C419](Yin_C_A0419_v1.md#decision-reviewed-divided-differences) | Joint rationality from separately rational measurable slices, the finite-index argument and torsion-freeness for graphs. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Regular operations after rank closure, the countable-copy criterion and the graph theorem with rank-closed edge rings. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted criterion detects the actual regular closure. |

### Decision reviewed-character-arc

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:44 |
| status | proved |
| reason | The two dimension estimates give full input support, and a single finite extension controls all scalar translates on the arc. The independent review verifies both steps, the subgroup field argument and graph applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The interpolation result, finite tracial representation criterion, subgroup filtrations and graph applications. |
| argument | [Argument](#argument) | Generic dimension comparisons, the field test, the scalar component of the graph, arc translates and subgroup descent. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraic rank sublevels for bounded matrix coefficients in an arbitrary finite tracial von Neumann algebra. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph equations over a regular ring of affiliated operators and closure of the projected Hilbert kernel. |
| dependency | [C699](Yin_C_A0699_v1.md#decision-reviewed-three-copies) | Formula (3) under the trace gap on the countable amalgam over the subgroup. |
| dependency | [C419](Yin_C_A0419_v1.md#decision-reviewed-divided-differences) | Joint rationality from separately rational measurable slices, the finite-index argument and torsion-freeness for graphs. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Regular operations after rank closure, the countable-copy criterion and the graph theorem with rank-closed edge rings. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted criterion detects the actual regular closure. |
| review | [R759](../audits/reviews/Yin_R_A0759_v1.md#finding) | Independent examination of the full proof, including the associated finite systems, scalar rationality, arbitrary receiving groups and all six dependencies. |
