---
author: Yin
---
# Nonconstant center-valued ranks obstruct universal descent from free products

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [S13](../strategies/Yin_S_A0013.md#route).
The [single auxiliary group of C503](Yin_C_A0503_v1.md#statement) recovers the regular closure in a free product.
We give a condition on an original group under which descent must fail on a group built from it.
We also give an unconditional example with torsion in which adjoining one free cyclic generator recovers the missing projection.

## Statement

For a discrete group \(J\) use the left regular representation, group von Neumann algebra \(M_J\), trace \(\tau_J\) and affiliated algebra \(U_J=L^0(M_J)\).
Use the [division, regular and rank closures](Yin_C_A0417_v1.md#comparing-two-projection-lattices) \(D_J,R_J,E_J\) of the complex group ring, respectively, taking rank closure of the \(*\)-regular closure.
Write \(\operatorname{tr}\) for the trace summed on matrix diagonals and \(T_J\) for the trace-preserving expectation onto \(Z(M_J)\), also summed on diagonals.
Use rank equal to the trace of the range projection and \(\nu\) for the trace of the kernel projection.
All subgroup inclusions use the actual operators.

Suppose some torsion-free discrete group \(G\) has a finite matrix projection \(Q\) over \(E_G\) with
\[
                        T_G(Q)\ne\operatorname{tr}(Q)1.              \tag{1}
\]
It suffices in particular to have a nonconstant center-valued kernel dimension of one complex group-ring matrix.
Then there is a finitely generated torsion-free group \(W\) carrying a bounded selfadjoint scalar \(h\in R_W\) such that
\[
              P=\pi_{\ker h}\in R_W\setminus D_W.                   \tag{2}
\]
In fact one can take \(W\) to be the group [constructed below](#the-group-and-the-operator) with a single shift, from a finitely generated subgroup of a centralizer in \(G\) and finitely many additional letters.
Thus \(P\) satisfies the unrestricted equation of A0003, and for some two-generator torsion-free \(H\)
\[
                 P\in D_{W*H}\cap U_W,\qquad P\notin D_W .          \tag{3}
\]
One can take \(H\) as in C503 with word problem computable in the jump of that of \(W\), or in the word problem of \(W\) itself under individual determinant class throughout the torsion-free class.

Consequently, if complete deletion holds on all finitely generated torsion-free groups, all center-valued matrix dimensions over \(E_G\) are constant on every torsion-free group.
Then \(d(G)=\iota(R_G)\), allowing infinity, for the [rank denominator and index of nilpotence](Yin_C_A0417_v1.md#conclusions).
In the finite case \(D_G=R_G=E_G\) is a single matrix ring of size \(d(G)\) over a division ring.
We do not establish (1) on any torsion-free group.
A nonintegral constant rank alone does not meet the hypothesis.

Independently, let \(J\) be any finitely generated discrete group and put
\[
             W=\left(\bigoplus_{i\in\mathbb Z} C_2
                      \ \times\ \mathop{*}_{i\in\mathbb Z} J_i\right)
                      \rtimes\mathbb Z ,                            \tag{4}
\]
where \(J_i\) are copies of \(J\) and the shift translates both sets of indices.
For the [positive integral lamplighter scalar of C173](Yin_C_A0173_v1.md#statement) in the binary subgroup, the kernel projection \(P\) has trace \(1/12\) and satisfies
\[
                      P\in (D_{W*\mathbb Z}\cap U_W)\setminus D_W .
\]
This covers arbitrary noncommuting extra generators at each site with different sites of the extra group in free product.
The extra generators all commute with the bits.
The group (4) has torsion.

## Argument

### Uniform separation of two ranks by equations

We first need a uniform version of the [interpolation in C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring).
Fix the size and a degree bound \(l\) for matrix polynomials \(A(x)\) in \(s\) commuting complex variables, with coefficients in arbitrary finite von Neumann algebras with faithful normal tracial states.
Fix \(r\ge0\) and \(\epsilon>0\).
There is a degree \(D\) depending only on these data such that the common zeros of the polynomials of degree at most \(D\) vanishing on
\[
                      Y_A=\{x:\operatorname{rk} A(x)\le r\}
\]
all satisfy \(\operatorname{rk} A(x)\le r+\epsilon\).
The algebra, the coefficients and their norms need not be fixed.

Suppose this fails, with examples \(A_i\) and points \(z_i\) in the indicated common zeros for degree \(i\) of rank greater than \(r+\epsilon\).
Use the [algebraic ultraproduct as in C413](Yin_C_A0413_v1.md#a-dominating-integer-rank) for a nonprincipal ultrafilter on the positive integers.
Write \(F=\prod_\omega\mathbb C\), \(z=[z_i]\) and take \(Y\subseteq F^s\) to consist of the classes \([y_i]\) with \(y_i\in Y_{A_i}\) on a set in the ultrafilter.
This is a field construction only for the scalar coefficients.
A polynomial over \(F\) of fixed degree vanishing on \(Y\) has representative polynomials vanishing on \(Y_{A_i}\) on a set in the ultrafilter.
Otherwise choose one violating point in each of the offending sets.
Thus the polynomial vanishes at \(z\), since \(i\) eventually exceeds its degree.

Let \(V\) be an irreducible component through \(z\) in the Zariski closure of \(Y\) in \(F^s\).
There are finitely many components by [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs), and \(Y\cap V\) is dense in \(V\) since the part of \(V\) outside the other components is dense and relatively open in the union.
For the space \(L_n\) of restrictions of polynomials of degree at most \(n\) to \(V\) write \(a_n=\dim_F L_n\).
Choose \(n\) with
\[
                   a_n(r+\epsilon)>a_{n+l}r.                       \tag{5}
\]
Otherwise for \(r>0,\ l>0\) the dimensions would grow exponentially along multiples of \(l\), whereas \(1\le a_n\le\binom{n+s}{s}\).
For \(r=0\) or \(l=0\) the choice is immediate.

Use the filtration on \(L_{n+l}\) by vanishing order at \(z\), given by intersection with powers of the maximal ideal in the local ring of \(V\) at \(z\).
The coordinate ring is a domain, so it injects into this Noetherian local ring.
The filtration has zero intersection by [The Stacks Project, Commutative Algebra, Lemma 51.4, Tag 00IP, p. 121](../literature/pdf/The26b--algebra-20261002.pdf#page=121).
Here we use the local ring as the finite module over itself.
I checked the statement and its proof by Artin–Rees and Nakayama in version ed88ff78, compiled 14 July 2026, and accept this input without a further audit of its foundations.
On the finite-dimensional space the filtration therefore terminates.
Take a basis adapted to this filtration and to \(L_n\), first choosing a basis on each graded part of \(L_n\) and extending it on the corresponding graded part of \(L_{n+l}\).
For every monomial \(x^\alpha\) of degree at most \(l\), multiplication \(L_n\to L_{n+l}\) sends a chosen basis member \(u\) of \(L_n\) to \(z^\alpha u\) plus terms of strictly higher order.
Indeed \(x^\alpha-z^\alpha\) belongs to the maximal ideal.

Choose \(a_{n+l}\) points of \(Y\cap V\) giving an invertible evaluation matrix on \(L_{n+l}\), using density.
All the preceding multiplication matrices, the evaluations of basis polynomials at these points and at \(z\), their evaluation identities and the indicated triangular form use finitely many scalar entries, equalities and nonvanishings.
Take representatives so these facts hold over \(\mathbb C\) on a common set in the ultrafilter, with the points in \(Y_{A_i}\).
More explicitly, evaluation of each monomial multiplication matrix equals the evaluation matrix on \(L_n\) multiplied on the left by the diagonal of the monomial values.
Combine the multiplication matrices at index \(i\) with the respective operator coefficients of \(A_i\), taking the sum of tensor products.
Its rank is at most \(a_{n+l}r\) by this evaluation formula and invertibility of the output evaluation.
Keeping just the output coordinates of the chosen \(L_n\) basis gives a triangular block matrix with \(a_n\) diagonal blocks \(A_i(z_i)\).
Its rank is at least \(a_n\operatorname{rk}A_i(z_i)\).
Indeed in a lower triangular system the first input in a kernel column lies in the first diagonal kernel, and the kernel with that input zero is the kernel of the remaining triangular system.
Iteration bounds nullity by the sum of diagonal nullities, also for rectangular blocks.
This contradicts (5) and proves uniform separation.

### A finite-dimensional test for free intersections

Fix \(d\) and \(\eta>0\).
Consider projections \(X_i\) and \(Y_j\) in size \(d\) over tracial von Neumann algebras, with positive integer indices.
For each pair \(i,j\), suppose the two algebras are represented freely with their traces in a common finite tracial algebra, which may depend on the pair.
Only the respective marginal data of \(X_i,Y_j\) have to be fixed in their own indices.
Then it is impossible to have
\[
       \operatorname{tr}(X_i\wedge Y_i)=0,\qquad
       \operatorname{tr}(X_i\wedge Y_j)\ge\eta\quad(i\ne j).          \tag{6}
\]

In fact the [free two-row identity of C7](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) applied to \(1-X_i,1-Y_j\) gives the meet trace as
\[
   \max_{L\subseteq\mathbb C^d}
          \big(\dim L-\operatorname{rk}((1-X_i)L)
                         -\operatorname{rk}((1-Y_j)L)\big).        \tag{7}
\]
Here \(L\) ranges over linear subspaces and can be entered in either rank by any scalar matrix with that image.
The formula applies by matrix amplification of scalar freeness, using the [projection calculation there](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) in finite tracial algebras.

For \(1\le k\le d\), describe a \(k\)-plane by a nonzero vector \(v\in\bigwedge^k\mathbb C^d\), up to scalar.
The map \(C_v:(\bigwedge^{k-1}\mathbb C^d)^*\to\mathbb C^d\) by contraction has entries linear in \(v\).
Impose the vanishing of its \((k+1)\)-minors.
Indeed if \(L=\operatorname{im} C_v\), then \(v\in\bigwedge^k L\), by extending a basis of \(L\) and contracting against all coordinate \((k-1)\)-forms to see that coefficients involving any outside basis vector vanish.
Thus the minors and \(v\ne0\) force \(\dim L=k\), and the wedge of a basis realizes every such \(L\).

Choose a finite grid of nonnegative thresholds with step at most \(\eta/8\), starting at zero and extending at least to \(d\).
For each \(k\) keep the pairs \(a,b\) of thresholds with \(a+b\le k-\eta/2\).
Use uniform separation for \((1-X_i)C_v\) at \(a\) and \((1-Y_j)C_v\) at \(b\), with \(\epsilon=\eta/8\).
These sets of small rank are cones, so one may use homogeneous equations, by separating homogeneous parts under scalar multiplication.
Taking bases and padding with zero equations bounds the list lengths and fixes the degrees separately for all \(i,j\).
Use also the stated minors.
For \(i\ne j\), (6) and (7) give a nonzero common solution for at least one of these finitely many lists, by rounding the two ranks upwards.
For \(i=j\), any such solution would give a value at least \(\eta/4\) in (7), a contradiction.

For fixed degrees the coefficient tuples of homogeneous equations admitting a nonzero common solution form a Zariski closed set.
Indeed absence of such a solution means that the ideal contains a power of each coordinate.
To see this, invert that coordinate by one extra equation and use the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras), then clear denominators.
Equivalently, all monomials of some degree belong to the ideal.
At a given degree this is ordinary full row rank of the coefficient columns of all monomial multiples in that degree, an open condition.
This proves closedness by taking the union of the open conditions for absence.
The finite union over lists for existence is therefore closed in the joint space of the first and second coefficient tuples.
Take finitely many defining polynomials by Noetherianity.
Each polynomial evaluated on these tuples gives a scalar array in \(i,j\) of bounded rank on all finite rectangles, by expanding into products of a function of \(i\) and a function of \(j\).
Every array vanishes off the diagonal and some array is nonzero at infinitely many diagonal entries.
This is impossible, proving the test.

### The group and the operator

Let \(K\) be finitely generated with a central cyclic subgroup \(Z\), finite or infinite.
Use the Fourier representation over its character group \(\widehat Z\) with Haar probability measure.
Assume a projection \(p\in R_K\) has value zero on a set \(B_0\) of positive measure and the identity on another set \(B_1\) of positive measure, in the respective fibers.
No restriction beyond being a projection is imposed elsewhere.

Take copies \(K_i,Z_i\) at positions \(i\in\mathbb Z\).
Put \(C=\bigoplus_i Z_i\), and amalgamate the groups \(K_i\times\bigoplus_{j\ne i}Z_j\) freely along their common central subgroup \(C\).
Write \(N\) for the resulting group and take
\[
            W=N\rtimes\langle S\rangle,\qquad
                   S^{-1}K_i S=K_{i+1}
\]
by translation of the labels, with \(S\) of infinite order.
The indicated inclusions are embeddings by [amalgam normal form](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), first on each finite subamalgam.
Modulo \(C\) the group \(N\) is the free product of the \(K_i/Z_i\).
If \(K\) is torsion-free then so is \(W\).
Indeed an element of finite order must lie in \(N\), and its image in this free product is conjugate into a factor since a cyclically reduced word of length at least two has nontrivial powers.
The inverse image of each factor is the corresponding torsion-free vertex group.
The shift and a finite generating set of \(K_0\) generate \(W\).

Use \(p_i=S^{-i}p_0S^i\), with \(p_0\) the copy of \(p\) in \(K_0\), and set
\[
       e=p_0(1-p_{-1})p_0,\qquad g=(S^{-1}-1)(1-e),\qquad
       h=e+g^*(2p_0-1)g,\qquad P=\pi_{\ker h}.                     \tag{8}
\]
These bounded operators belong to \(R_W\) by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
The two projections entering \(e\) need not commute.
We prove \(P\notin D_W\).

### The representation and the prescribed intervals

Write each group element uniquely as \(S^j u\) with \(u\in N\).
Thus the regular action on height \(j\) of \(k\in K_0\) is by left multiplication by \(S^{-j}k S^j\) on \(\ell^2(N)\), while \((S\xi)_j=\xi_{j-1}\).
Fourier transform the \(C\) coordinate of \(\ell^2(N)\) in this model.
For completeness, as in [C354](Yin_C_A0354_v1.md#the-regular-trace-at-a-central-character), take a section \(s\) of \(N/C\) sending the identity to the identity and using reduced products of sections of the factors.
If \(s(x)s(y)=c(x,y)s(xy)\), then in the fiber at \(\omega=(\omega_i)\in\widehat C=\widehat Z^{\mathbb Z}\) the section elements act on \(\ell^2(N/C)\) by
\[
                s(x)\delta_y=\omega(c(x,y))\delta_{xy}.
\]
The coordinates \(\omega_i\) have independent Haar laws.
The generated algebra \(M_\omega\) has the faithful normal tracial state at \(\delta_1\).
Indeed this vector gives a trace on the twisted group polynomials by the cocycle identity at inverse pairs, and is separating by the commuting right regular action with the same multiplication law.
Integration recovers the group trace on \(N\).
Algebras of disjoint sets of sites are free in each fiber, since centered alternating group monomials from these sets give nonempty reduced words in the quotient.
Separate normality extends this vanishing to the von Neumann algebras.
Restrictions to any specified sites have the same tracial representation as the corresponding free product with their own characters alone, by the section multiplication and the vector trace.
In particular the law at a site depends only on its own character.
Kernel and range projections of bounded matrices computed in the site algebras are preserved in \(M_\omega\), by spectral calculus.

This is a decomposition of the regular representation using the \(N\) coordinate at every height.
The whole group need not have \(C\) central.
All bounded operators formed here by group polynomials and their kernel or range projections act fiberwise, by the strong limit of \((1+j A^*A)^{-1}\) for the kernel of \(A\), and the corresponding formula on \(A^*\) for the range.
Subgroup projections such as \(p_i\) use the ordinary Fourier representation at their own site, also for regular expressions, by taking the spectral supports and inverses on those supports as in C354.
At height \(j\) the operator \(p_0\) therefore equals the prescribed scalar on \(\{\omega_j\in B_0\cup B_1\}\) almost everywhere, and \(p_{-1}\) reads site \(j-1\).
All finite interval matrices in these fibers, unlike the entire height representation, use the finite trace of \(M_\omega\) summed over their height and matrix coordinates.

Fix \(b\ge1\) and \(n,m\ge2\).
On \(I=[0,b(n+m)-1]\cap\mathbb Z\) prescribe the word
\[
                              (1^n0^m)^b                            \tag{9}
\]
by requiring \(\omega_j\in B_a\) at a letter \(a\), with an extra zero just before \(I\) and a one just after \(I\).
The event has positive measure.
At every start of a one-run and at the position just after \(I\), the operator \(e\) equals the identity.
At the other positions of \(I\) it vanishes.
Thus each interval from one start up to but excluding the next reduces \(h\).
Indeed on the edge from \(j\) to \(j+1\) the difference defining \(g\) uses \((1-e)\xi\) at both endpoints, so the entry at a start contributes zero to either neighboring edge.
The term \(e\) forces the value at a start of any kernel vector to vanish.
This decoupling does not use any letters beyond the two extra ones.

On a cell from \(u\) to \(u+n+m-1\) the [signed current calculation of C173](Yin_C_A0173_v1.md#kernel-on-two-consecutive-runs) applies with coefficients in the fiber Hilbert space.
The interior equations say that \((2p_0(j)-1)(\xi_{j+1}-\xi_j)\) has the same value \(v\) on all \(n+m\) edges.
The zero values at both starts give \((n-m)v=0\).
For \(n=m\), all \(v\) occur, with entry \(v\) at \(u+1\).
Consequently on \(I\) the projection \(P\) is zero for \(n\ne m\), whereas for \(n=m\) it is injective on the subspace supported at the \(b\) selected positions \(u+1\).
In the latter case orthogonality to all the kernel vectors on a given cell forces the selected entry there to vanish.

### A finite system with a fixed number of boundary coordinates

Suppose \(P\in D_W\).
The [affine realization of C131](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) gives \(P=\alpha L^{-1}\beta\) with constant borders and a square injective affine pencil \(L\) in \(S\) and the marked generators of \(K_0\).
Even inverses of generators are implemented by the block construction, so no inverse letters are needed in \(L\).
Put
\[
             M=\begin{pmatrix}L&-\beta\\ \alpha&0\end{pmatrix},
               \qquad a=\text{size of }M .
\]
On affiliated columns the projection to the last coordinate maps \(\ker M\) onto \((1-P)U_W\), since that coordinate \(t\) requires upper coordinates \(L^{-1}\beta t\) and the remaining equation is \(Pt=0\).
The left support of the last row of the Hilbert kernel projection of \(M\) is therefore \(1-P\), by the image identity for affiliated matrices.
Passing only these bounded projections to the height representation gives, almost everywhere,
\[
  \ker L_\omega=0,\qquad
  \overline{\{\text{last coordinate of }\xi:\xi\in\ker M_\omega\}}
                                      =\operatorname{ran}(1-P_\omega).
                                                                    \tag{10}
\]
This follows from the kernel and support limits above, as in the [last-coordinate argument in C177](Yin_C_A0177_v2.md#a-square-matrix-with-a-prescribed-last-coordinate-support).
No fiberwise inverse of the infinite height pencil is required.

Take \(b>2a\) in (9).
Retain inputs \(x_j\) of size \(a\) on \(I\), zero elsewhere, with the last input coordinate set to zero except at the selected positions.
The full output equations are
\[
                     D_j x_j+B x_{j-1}=0,                           \tag{11}
\]
where \(B\) is constant and each \(D_j\) uses only site \(j\).
There is just one exterior row of blocks, \(B x_{\max I}=0\).
Let \(r_{n,m}\) be the nullity of these finite equations over \(M_\omega\).
Then almost everywhere on the prescribed event
\[
                 r_{n,n}=0,\qquad r_{n,m}\ge b-2a\quad(n\ne m).      \tag{12}
\]
In the first case extend a solution by zero.
Its last coordinate lies in the kernel of \(P_\omega\) by (10), and the injectivity on the selected positions forces it to vanish.
Injectivity of \(L_\omega\) gives the rest.
In the second case first keep all inputs on \(I\) and just the equations with both heights in \(I\).
Their kernel contains the restrictions of the global kernel.
By (10) the last coordinates of these restrictions are dense on \(I\), since \(P_\omega\) vanishes there.
Thus the finite kernel has dimension at least \(|I|\), by polar decomposition of its last-coordinate map.
Setting the unselected last entries to zero costs at most \(|I|-b\) in dimension.
Restoring the first and exterior block rows costs at most \(2a\), proving (12).

For every \(n\) choose a random array of characters on its \(b\) one-runs, using independent Haar samples conditioned on \(B_1\).
For each \(m\) do the same on its \(b\) zero-runs with \(B_0\), using independent samples for all these arrays.
For a pair \(n,m\) concatenate the respective arrays as in (9).
This gives exactly the conditional law on the interval.
The finite matrix in (11) has the same rank for all exterior choices because only the tracial algebras of these sites enter.
By countability we can fix arrays for which (12) holds for every pair.
In particular a chosen array at \(n\) is reused with all the arrays at \(m\).

Keep just the end input \(x_j\) of each run as a separate variable, giving \(d=2ba\) boundary coordinates in their fixed run order.
Define \(X_n\) as the projection representing the following submodule of the affiliated boundary columns.
Require (11) on the one-runs, allowing arbitrary interior inputs there subject to the last-entry restrictions.
Use the given end variables at the last positions and the preceding end variable for the predecessor in the first equation of each run, taking zero for the very first predecessor.
Define \(Y_m\) by the same requirements for the zero-runs, including the exterior equation.
These are images under coordinate projection of kernels of finite bounded matrices.
Their projections are the left supports of the corresponding coordinate rows of the kernel projections, hence lie in size \(d\) over the respective one-run and zero-run algebras.
These two algebras are free, and their data after relabeling depend only on \(n\) and \(m\), respectively.
The same projections describe solvability on affiliated columns in the full algebra since matrix supports and relative inverses are preserved.

The image of the whole solution module in the boundary coordinates is exactly the intersection of these submodules.
Indeed on a common boundary the two sets of interior variables can be chosen independently.
The map to this intersection is injective.
With zero boundary, a nonzero solution on just the one-runs would also be a solution at the diagonal pair \(n,n\), taking the other inputs zero.
More precisely, the kernel projection of those interior equations at zero boundary is a projection over the one-run algebra, whose trace is unchanged in the diagonal pair.
The same argument for the zero-runs uses \(m,m\).
Both traces vanish by (12).
Thus
\[
                      r_{n,m}=\operatorname{tr}(X_n\wedge Y_m).
\]
This contradicts (6) at \(\eta=b-2a>0\), proving (2) for the construction in (8).

### Producing the two sets of characters

Assume (1).
By the [rank approximation by projections over \(R_G\)](Yin_C_A0417_v1.md#operations-and-limits), some matrix projection over \(R_G\) already has nonconstant center-valued trace.
Indeed the trace norm of a difference of projections is at most its rank, so every Fourier pairing with the central expectation passes to the limit.
The [coordinate calculation in C409](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) expresses each such trace as a difference of center-valued dimensions of group-ring systems.
Choose a complex group-ring matrix \(A\) whose kernel has nonconstant center-valued dimension, and a nonidentity \(z\) with nonzero Fourier coefficient in that dimension.
Its conjugacy class is finite since the coefficients are square summable and constant along conjugacy classes.
Restrict to the subgroup generated by \(z\) and the matrix supports, also adjoining finitely many conjugating elements realizing the full original conjugacy class.
The ordinary diagonal sum of the kernel projection stays the same by subgroup inclusion.
Averaging its coefficients over the class therefore gives the same nonzero coefficient in the center-valued trace.
Here the class average is the central expectation on Fourier coefficients, by orthogonal projection onto the conjugation-invariant vectors.

In this finitely generated group take the finite-index centralizer \(L\) of \(z\).
The matrix in left coset coordinates over \(\mathbb CL\) has kernel projection given by the same restriction.
The Fourier coefficient of its diagonal sum at \(z\) is the sum over the original class, by the [finite-index calculation of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
In particular this coefficient is nonzero.
The centralizer is finitely generated by the transitions between a finite set of coset representatives under the original generators.
Denote the restricted matrix by \(A_0\).
The group \(Z=\langle z\rangle\le L\) is central infinite cyclic, since \(G\) is torsion-free.
In its character representation let \(f(\zeta)\) be the unnormalized fiber nullity of \(A_0\).
It is a bounded measurable real function and has a nonzero Fourier coefficient at \(z\), by the central representation above.
Thus we can choose \(\lambda<\mu\) with both \(\{f\le\lambda\}\) and \(\{f\ge\mu\}\) of positive Haar measure.

Choose a positive integer \(c\) and a nonnegative integer \(l\) with \(c\lambda\le l\) and \(c\mu\ge l+1\), by making \(c(\mu-\lambda)>2\).
Use the central amalgam
\[
                    K=L*_{Z}(Z\times F_{l+1}).
\]
It is finitely generated and torsion-free by the same quotient normal form used for \(N\).
In each central fiber the fresh free cyclic generators of \(F_{l+1}\) are free Haar unitaries, jointly free from the fiber algebra of \(L\).
This follows from the reduced words modulo \(Z\), as in [C354](Yin_C_A0354_v1.md#the-regular-trace-at-a-central-character).
Start with \(c\) diagonal copies of \(A_0\) of total input width \(u\).
Using \(l\) successive fresh generators \(w\), append one row \((1,w,\ldots,w^{u-1})\) for each and call the result \(T\).
Write \(V\) for the corresponding row of the last generator.
The [free row calculation of C248](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) gives fiber nullities
\[
             \nu(T_\zeta)=(cf(\zeta)-l)_+,\qquad
             \nu\binom{T_\zeta}{V_\zeta}=(cf(\zeta)-l-1)_+ .
\]
Indeed the proof uses only the free two-row identity and rank one of a Haar row on each nonzero scalar input subspace, since a nonzero scalar polynomial has only finitely many zeros on the circle.
It therefore applies to the present twisted fibers.
The actual scalar projection
\[
                       p=\operatorname{lp}(V\pi_{\ker T})\in R_K
\]
has trace in each fiber equal almost everywhere to the difference of the two nullities, by rank-nullity on \(\ker T_\zeta\).
On the low set this trace is zero, and on the high set it is one.
Faithfulness gives the exact values required for \(B_0,B_1\).
We need no rational expression for \(p\) in \(D_K\) and no assertion that the two sets exhaust the circle.

This proves (2) from (1).
The [finite-rank criterion](Yin_C_A0131_v1.md#statement) and [C503](Yin_C_A0503_v1.md#statement) applied to \(W\) now give (3) and the asserted word problem bounds.
Taking the contrapositive gives the constancy assertion under universal deletion.
The [last step of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) uses this constancy alone for the nilpotence and finite-denominator conclusions.
The determinant hypotheses used there to establish constancy are unnecessary for that implication.

### The case with torsion

In (4) take \(K=C_2\times J\), \(Z=C_2=\langle k\rangle\), \(p=(1+k)/2\).
The group with amalgamated central coordinates constructed above has base \((\bigoplus_i C_2)\times(*_i J_i)\) by its presentation.
Thus (8) gives the projection outside \(D_W\) for the signed operator in the actual binary subgroup.
Since \(e=(1-p_{-1})p_0\) now, this is the kernel projection of \((16h)^2\in\mathbb ZW\), as in C173.
In this subgroup the characters are independent fair bits and the cells cover the line almost surely, by independent trials on disjoint pairs.
Each cell of type \(1^n0^n\) contributes one dimension, including \(n=1\), and all other cells contribute zero.
For fixed \(n\), summing the expected diagonal contributions at the origin over its possible offsets in a successful cell gives the probability of such a cell starting there.
Indeed, move the start to zero by stationarity and sum the diagonal of its rank-one projection.
The two bordering bits are prescribed, so the trace is
\[
                       \sum_{n\ge1}2^{-2n-2}=1/12 .
\]
In \(W*\langle w\rangle\) take \(T\) to be twelve diagonal copies of \(h\) and \(V=(1,w,\ldots,w^{11})\).
The same free row calculation makes \(B=T^*T+V^*V\) an affiliated unit.
The [Gram identity of C124](Yin_C_A0124_v2.md#a-single-gram-inverse) gives
\[
                       I-TB^{-1}T^*=I_{12}\otimes P,
\]
since \(T\) is selfadjoint of nullity one.
This calculation uses no torsion restriction.
The entries lie in \(D_{W*\mathbb Z}\) by scalar Gram elimination, as required.

### Scope of the comparison

The [independent commutative decorations in C177](Yin_C_A0177_v2.md#assertions) admit a scalar determinant expansion at the cuts.
Here freeness of the two collections of sites supplies (7) even though each side can be noncommutative.
A bounded search on 14 December 2026 UTC for free-factor descent of division closures, matrix rank with infinite-dimensional coefficients, tensor product ranks and quiver Hom dimensions supplied no transfer theorem used here.
In the ordinary wreath product with noncommutative lamps the disjoint groups of sites commute.
The two-row calculation used to obtain (7) is then unavailable.
This leaves the general tensor product comparison open.
The [local coefficient changes of C379](Yin_C_A0379_v3.md#statement) give recovery in a different case where both symbols can be moved into the opposite symbol.
Such changes cannot move the scalar projections on \(B_0,B_1\) into their complements on those fibers.

## Current assessment

[Selected decision](#decision-reviewed-central-descent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:53 |
| status | open |
| reason | The uniform rank separation, the free intersection test, the finite interval argument and both group constructions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional failure of descent from nonconstant center-valued ranks, universal consequences and the explicit family with torsion. |
| argument | [Argument](#argument) | Whole argument including the scalar degree bound, the free intersection test, central fibers, selection of intervals, both group constructions and the auxiliary free products. |
| dependency | [C413](Yin_C_A0413_v1.md#a-dominating-integer-rank) | Algebraic ultraproduct over a nonprincipal ultrafilter and simultaneous lifting of finitely many identities, using the Cohn appendix cited there. |
| dependency | [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Finite type algebras over a field in the interpolation and incidence arguments. |
| dependency | [The26b, Lemma 51.4](../literature/pdf/The26b--algebra-20261002.pdf#page=121) | Krull intersection in the local ring of an irreducible affine variety over the scalar ultraproduct, version ed88ff78. |
| dependency | [The26b, weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Inverting one coordinate in the proof of projective closedness. |
| dependency | [C7](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Formula (4) there for two free tracial algebras with scalar base, applied to projections and to one Haar row. |
| dependency | [Normal form](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | The DW13 vertex inclusions and reduced forms for the central amalgams, applied on finite trees. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations preserve the actual operators, supports and traces. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Matrix regularity and relative inverses in the actual affiliated algebras. |
| dependency | [C354](Yin_C_A0354_v1.md#the-regular-trace-at-a-central-character) | Central Fourier representation, trace and freeness, applied also to the direct sum of cyclic central groups. |
| dependency | [C173](Yin_C_A0173_v1.md#kernel-on-two-consecutive-runs) | Signed current and the binary integral example. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Affine realization on the shift and single-site generators, with constant borders, and scalar Gram elimination. |
| dependency | [C177](Yin_C_A0177_v2.md#a-square-matrix-with-a-prescribed-last-coordinate-support) | Last-coordinate support and the repeated-word argument, adapted to finite tracial fibers and restriction of input coordinates. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Projection approximation over the regular closure in rank. |
| dependency | [C409](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Center-valued dimensions from group-ring systems. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | The finite-index coefficient calculation and the deductions from constant center-valued dimensions alone. |
| dependency | [C248](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Nullity after adjoining one free cyclic row, also for the stated tracial fibers. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#statement) | Unrestricted equation detects regular-closure membership. |
| dependency | [C503](Yin_C_A0503_v1.md#statement) | Two-generator free supplement and its word problem bounds on the constructed torsion-free group. |
| dependency | [C124](Yin_C_A0124_v2.md#a-single-gram-inverse) | The actual Gram identity for twelve copies of the signed lamplighter operator. |
| support | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Interpolation mechanism for the strengthened degree statement. |
| support | [C379](Yin_C_A0379_v3.md#statement) | Comparison with local coefficient changes between the two symbols. |

### Decision reviewed-central-descent

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:08 |
| status | proved |
| reason | The conditional rank yields two events on which the constructed projection is exactly zero and one. Free products over the center reduce the independent runs to scalar boundary parameters. Uniform separation and elimination contradict the prescribed rank changes, including in the example with torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional failure of descent from nonconstant center-valued ranks, universal consequences and the explicit family with torsion. |
| argument | [Argument](#argument) | Whole argument including the scalar degree bound, the free intersection test, central fibers, selection of intervals, both group constructions and the auxiliary free products. |
| dependency | [C413](Yin_C_A0413_v1.md#a-dominating-integer-rank) | Algebraic ultraproduct over a nonprincipal ultrafilter and simultaneous lifting of finitely many identities, using the Cohn appendix cited there. |
| dependency | [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Finite type algebras over a field in the interpolation and incidence arguments. |
| dependency | [The26b, Lemma 51.4](../literature/pdf/The26b--algebra-20261002.pdf#page=121) | Krull intersection in the local ring of an irreducible affine variety over the scalar ultraproduct, version ed88ff78. |
| dependency | [The26b, weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Inverting one coordinate in the proof of projective closedness. |
| dependency | [C7](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Formula (4) there for two free tracial algebras with scalar base, applied to projections and to one Haar row. |
| dependency | [Normal form](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | The DW13 vertex inclusions and reduced forms for the central amalgams, applied on finite trees. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations preserve the actual operators, supports and traces. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Matrix regularity and relative inverses in the actual affiliated algebras. |
| dependency | [C354](Yin_C_A0354_v1.md#the-regular-trace-at-a-central-character) | Central Fourier representation, trace and freeness, applied also to the direct sum of cyclic central groups. |
| dependency | [C173](Yin_C_A0173_v1.md#kernel-on-two-consecutive-runs) | Signed current and the binary integral example. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Affine realization on the shift and single-site generators, with constant borders, and scalar Gram elimination. |
| dependency | [C177](Yin_C_A0177_v2.md#a-square-matrix-with-a-prescribed-last-coordinate-support) | Last-coordinate support and the repeated-word argument, adapted to finite tracial fibers and restriction of input coordinates. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Projection approximation over the regular closure in rank. |
| dependency | [C409](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Center-valued dimensions from group-ring systems. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | The finite-index coefficient calculation and the deductions from constant center-valued dimensions alone. |
| dependency | [C248](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Nullity after adjoining one free cyclic row, also for the stated tracial fibers. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#statement) | Unrestricted equation detects regular-closure membership. |
| dependency | [C503](Yin_C_A0503_v1.md#statement) | Two-generator free supplement and its word problem bounds on the constructed torsion-free group. |
| dependency | [C124](Yin_C_A0124_v2.md#a-single-gram-inverse) | The actual Gram identity for twelve copies of the signed lamplighter operator. |
| support | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Interpolation mechanism for the strengthened degree statement. |
| support | [C379](Yin_C_A0379_v3.md#statement) | Comparison with local coefficient changes between the two symbols. |
| review | [Independent finding R484](../audits/reviews/Yin_R_A0484_v1.md#finding) | All claims, centralizers, interpolation, independent runs, free reduction, the example and both word problem comparisons. |
