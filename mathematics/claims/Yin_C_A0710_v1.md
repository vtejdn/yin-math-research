---
author: Yin
---

# Rational functions on a torsion-free abelian subgroup from one determinant bound

On 15 December 2026 UTC I investigated [the abelian descent question](../strategies/Yin_S_A0044.md#route) for [A0003](../tasks/Yin_T_A0003_v3.md#contract), [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The question arose in the work on the weaker individual determinant class assumption in [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The new argument uses the sign of the logarithm on one group.
The [height of a graph](Yin_C_A0676_v1.md#statement) bounds the loss in testing a polynomial on that graph in terms of just the degree in the function.
The frequencies of its coefficients on the subgroup cost nothing in this bound.
After a delegated researcher proposed lattice points for weighted scalar polynomials, I applied the volume argument to the rectangles of monomials in [C706](Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph).
We can choose the polynomial over an order in a number field, without realizing a projection onto a long interval in a group algebra.

## Statement

Let \(G\) be any discrete group satisfying \(D(G)\), the nonnegativity of the logarithmic Fuglede–Kadison determinant \(\mathcal P\) for every square integral group-ring matrix, with zero singular values omitted, as in [A0008](../tasks/Yin_T_A0008_v2.md#contract).
Use left convolution, the group von Neumann algebra \(M_G\) with canonical trace, its affiliated algebra \(U_G\) and unnormalized trace on matrices.
Let \(A\le G\) be any torsion-free abelian subgroup.
For every conjugation-stable subfield \(K\subseteq\overline{\mathbb Q}\) let \(R_K(G)\) and \(D_K(G)\) be the actual regular and division closures of \(KG\) in \(U_G\).
Then
\[
           R_K(G)\cap U_A=D_K(G)\cap U_A
                         =\operatorname{Frac}(KA).                   \tag{1}
\]
There is no finiteness or separability hypothesis on \(A\), no requirement that it be normal and no hypothesis on powers of \(G\).
In particular a scalar projection in \(R_K(G)\) supported on \(A\) is zero or one.
We give a separate implication for complex coefficients and rank closure below, with an additional hypothesis.

Write \(E_K(G)\) for the rank closure of \(R_K(G)\) in \(U_G\).
If \(D(G*_{A}G)\) holds, then
\[
           R_{\mathbb C}(G)\cap U_A=\operatorname{Frac}(\mathbb C A).
                                                                    \tag{2a}
\]
Suppose \(D(\Gamma_\infty)\) holds for the amalgam \(\Gamma_\infty=*_{A,\,i\ge1}G_i\) of countably many copies of \(G\).
If \(E_{\mathbb C}(\Gamma_\infty)\cap U_A\) has no nontrivial scalar projection, then
\[
       E_{\mathbb C}(G)\cap U_A=\operatorname{Frac}(\mathbb CA),
       \qquad
       E_K(G)\cap U_A=\operatorname{Frac}(KA),                      \tag{2}
\]
and the [complex filtrations of C417](Yin_C_A0417_v1.md#conclusions) agree for \(A\le G\).
The last implication separates the issue of projections in a rank closure from that of transcendental functions.
The determinant bound on the amalgam passes to all its subgroups.
We do not infer its bound from \(D(G)\) in general.
For sofic \(G\), [C454](Yin_C_A0454_v1.md#statement) already proves the complex filtration comparison for every amenable subgroup.

## A lower bound independent of the coefficient frequencies

It suffices first to work over \(k=\overline{\mathbb Q}\).
Take a fixed subspace \(W\) in \(l\) coordinates with projection over \(R_k(G)\).
By [the graph construction of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) its affiliated module is the coordinate image of the kernel of a finite matrix over \(LG\) for some number field \(L\subset\mathbb C\).
Include \(i=\sqrt{-1}\) in \(L\), so there are no real embeddings.
Use one embedding per complex conjugate pair, including the given one, and call this set \(\Sigma\), of size \(s\).
Write \(W_\sigma\) for the subspace given by the same kernel and coordinate image after applying \(\sigma\) to the matrix entries.
We always use the equations, even for an embedding that does not preserve the adjoint.
Take the order \(O=\mathbb Z[\theta]\) for a primitive integral element \(\theta\) of \(L\) as in [C352](Yin_C_A0352_v1.md#one-lower-bound-for-all-scalar-multiples).

There is a constant \(C_W\ge0\), depending on the fixed presentation and the order, such that for any \(d\ge1\) and any matrix \(T\) over \(OG\) with \(ld\) columns and at most \(ld\) rows,
\[
           \sum_{\sigma\in\Sigma}\mathcal P\big(
                        T^\sigma P_{W_\sigma^{\oplus d}}\big)
                              \ \ge - C_W d .                      \tag{3}
\]
Indeed replace the coefficients of the presenting matrix by their multiplication matrices on the power basis and clear rational denominators.
The resulting subspace \(\widetilde W\) is over the actual regular closure of \(\mathbb QG\), since a coordinate image uses a kernel projection and left support.
The same multiplication matrices for \(T\) are integral.
The [height inequality of C676 (1)](Yin_C_A0676_v1.md#statement) on \(d\) copies of \(\widetilde W\) gives the lower bound \(-d h(\widetilde W)\) because the two output heights are nonnegative.
The fixed evaluation matrix on the power basis transforms the presenting system, the coordinate image and the matrix of \(T\) simultaneously into the direct sum over **all** embeddings.
Conjugate embeddings give equal logarithms by conjugation in the group basis.
The change of metric costs at most a constant times \(d\).
Indeed the isomorphism on the restricted domain and that on the output have norms and inverse norms bounded by a fixed constant \(M\ge1\).
Each changes the logarithm by at most the rank times \(\log M\), by the [left and right multiplication formulas of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric), applied between subspaces by polar decomposition, or directly by comparison of singular values.
For the latter comparison, multiplying on the left changes the squared Gram operator by factors between \(M^{-2}\) and \(M^2\) in the order of positive operators.
Comparing spectral subspaces by the dimension inequality gives the corresponding bounds on positive singular values in decreasing order, with the same rank.
Use the adjoint for right multiplication.
The rank is at most \(2sld\), proving (3).

Use Fourier analysis on \(A\) with Haar probability \(\mu\) on \(X=\widehat A\).
Each nonzero group-ring polynomial on \(A\) has full support, by restriction to the finite-rank free abelian subgroup generated by its labels and the null-set calculation for Laurent polynomials in [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups).
For any polynomial
\[
                 P(Y)=\sum_{b=0}^d p_b Y^b\quad(p_b\in OA)
\]
suppose that at every \(\sigma\in\Sigma\) other than the given embedding the sum of absolute values of all coefficients of \(P^\sigma\) is at most one.

* For \(W=1_S\) a scalar projection over \(R_k(G)\) supported on \(A\), use \(d=1\) and the one-entry matrix \(T=p_0\) with \(p_0\ne0\).
  The other summands in (3) are nonpositive since they use contractions.
  Hence
  \[
                          \int_S\log|p_0|\,d\mu\ge-C_W .             \tag{4}
  \]
* For a bounded \(f\in R_k(G)\cap U_A\) let \(W\) be its graph in two coordinates.
  Use \(d\) copies with variables \(x_b,y_b\) for \(0\le b<d\), where \(y_b=f x_b\) at the given embedding.
  For \(T\) take the outputs
  \[
       (y_b-x_{b+1})_{0\le b<d-1},\qquad
           \sum_{b=0}^{d-1}p_b x_b+p_d y_{d-1}.
  \]
  At every other embedding the norm of the matrix is at most two, before restricting the domain, since the first block has norm at most \(\sqrt 2\) and the last row has norm at most one.
  Thus those summands are at most \(2d\log2\) each.
  At the given embedding the domain has isometric column \((1,f)^{\mathsf T}/\sqrt{1+|f|^2}\) in each pair.
  By elimination the ordinary determinant on these columns is up to sign \(P(f)/(1+|f|^2)^{d/2}\).
  Indeed with \(x_0\) free, vanishing of the first rows gives \(x_b=f^b x_0\) by pivots \(-1\), before the column normalization.
  If \(P(f)\ne0\) almost everywhere, integration of the logarithm of this determinant gives the indicated summand in (3), by the fiber singular values and the trace on \(M_A\).
  We obtain
  \[
                      \int_X\log|P(f)|\,d\mu\ge-C_f d               \tag{5}
  \]
  with a constant depending only on the chosen graph data.
  In particular the supports and degrees of the \(p_b\) on \(A\) do not occur in the bound.

## The volume estimate

Keep the fixed \(L,O,\Sigma\) above.
Let \(t\) run over positive integers tending to infinity.
Use a list of \(N=N_t\ge1\) distinct monomials \(aY^b\) for \(a\in A\), with \(\log N=o(t)\).
Take a measurable set \(S\subseteq X\), a measurable function \(f\) with \(|f|\le1\) and a weight \(w_t\) on \(S\) between \(e^{-Bt}\) and one for a constant \(B>0\).
For a complex coefficient vector \(v\) define
\[
             L_t v = w_t\,P_v(f)|_S \in L^2(S,\mu)
\]
where \(P_v\) uses the displayed list.
The norm of \(L_t\) is at most \(\sqrt N\) by the pointwise Cauchy–Schwarz inequality.
Suppose that on some complex linear subspace of dimension at least \(\eta N\) one has
\[
                   \|L_t v\|_2\le e^{-a t}\|v\|_2,\qquad
                   a>0,\quad 0<\eta\le1 .                           \tag{6}
\]
Here \(a\) as a positive constant is independent of the subgroup labels.
Set \(\delta=\eta a/(2s)\).
For all sufficiently large \(t\) there is a nonzero \(v\in O^N\) such that
\[
       \|L_t v\|_2\le e^{-\delta t},\qquad
       \|\sigma v\|_2\le e^{-\delta t}\quad
                            (\sigma\in\Sigma\ \text{other than the given one}).
                                                                         \tag{7}
\]

Indeed the image of \(O\) is a full lattice in \(\mathbb C^s\) by [C352](Yin_C_A0352_v1.md#varying-the-archimedean-sizes), so the lattice in \(\mathbb C^{sN}\) has covolume \(c^N\) for fixed \(c>0\).
In the distinguished copy of \(\mathbb C^N\) use an orthonormal basis adapted to the subspace in (6).
Take a product of complex disks in all \(sN\) coordinates, of radius
\[
                 \frac{e^{-\delta t}}{8N}
\]
except that on the basis of the subspace the radii are multiplied by \(e^{a t}\).
Two points of the product have difference satisfying (7), by applying (6) on the subspace and the norm bound on its orthogonal complement.
The logarithm of the volume is at least
\[
         2\eta N a t-2sN\delta t - O\big(sN\log(2N)\big),
\]
which exceeds \(N\log c\) eventually.
Two distinct points differ by a lattice element, by integrating the number of translates over a fundamental domain as in C352.
Their difference proves (7).
At the other embeddings the sum of absolute coefficients is at most \(\sqrt N e^{-\delta t}\le1\).

If the weight is \(e^{-Bt}\) on \(E\subseteq S\) and one elsewhere, and \(\mu(S)>0\), (7) gives
\[
       \int_S\log|P_v(f)|\,d\mu
        \le -\delta t\,\mu(S)-\tfrac12\mu(S)\log\mu(S)+B t\,\mu(E).    \tag{8}
\]
Here use concavity of the logarithm on the squared modulus with the normalized measure on \(S\), or \(\log x\le x-1\) after dividing by the mean squared modulus.
A positive measure of zeros gives the extended upper bound directly.
In each application below the polynomial will be nonzero almost everywhere on \(S\).
One can choose \(E\) small after fixing \(\eta,a,B\).
The number of frequencies and their sizes may depend on that choice.

### Localization on compact sets

All the functions in the argument can be taken on the dual of a countable subgroup of \(A\).
For example the bounded entries of a graph projection have countable Fourier support by square summability, and the same is true of any finite further list of bounded functions.
Equivalently keep \(X\) and lift the sets and polynomials from such a quotient.
Only finitely many characters occur in any one polynomial.

Take pairwise disjoint compact sets \(K_j\) of positive measures \(b_j\), finitely many, and disjoint open neighborhoods \(O_j\supset K_j\) with total excess measure as small as desired.
There are trigonometric polynomials \(H_j\) with
\[
        |H_j|\le1,\qquad |H_j|\ge3/4\text{ on }K_j,\qquad
                           |H_j|\le1/4\text{ outside }O_j .           \tag{9}
\]
For detail, characters separate points.
For each pair \(K_j,X\setminus O_j\), finitely many characters suffice to distinguish their images, by a finite subcover of the product of those two compact sets by the open distinguishing conditions.
Use a basis of the finitely generated free abelian subgroup containing all those characters, also adding any prescribed finite list of frequencies.
This projects onto an ordinary finite torus with Haar image measure by [the subgroup Fourier convention of C552](Yin_C_A0552_v1.md#intersections-and-countable-groups).
For surjectivity, a character on a subgroup extends to the ambient abelian group by adjoining generators, choosing a root when a least positive multiple is prescribed, and taking a maximal extension.
On the torus convolve indicators of intermediate neighborhoods of the compact images with products of Fejér kernels as in [C706](Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph).
Their mass is one, and their mass outside any fixed neighborhood of zero tends to zero by the one-variable geometric sum bound in each coordinate.
This proves (9).
For the compact approximations one may use inner regularity of Haar probability, choosing all sets on the countable quotient.
There the cylinder sets of finitely many coordinates give a countable base, and approximation by compact subsets and open supersets follows first for open sets by compact exhaustion and then for all Borel sets by complements and countable unions.
Take Borel representatives modulo null sets.

Write \(r\) for the rank of the resulting finitely generated subgroup of frequencies, with \(r=0\) allowed.
In its basis take a box \(F_t=[-t^2,t^2]^r\cap\mathbb Z^r\) of exponents.
For a fixed \(D>0\) let \(F'_t\) be the box formed by deleting a margin \(\lceil Dt\rceil\) on each side.
The ratio of their cardinalities tends to one, since \(r,D\) are fixed before \(t\to\infty\).
Choose \(D\) sufficiently large for all multipliers of degree \(O(t)\) below in each variable, including negative exponents.
One may also use \(r=0\), with both boxes singletons.

Use coefficient norm, the Haar \(L^2\)-norm of polynomials in the torus variables, with a further independent circle for \(Y\) if it is used.
For coefficients supported on the smaller box and any finite list of consecutive powers of \(Y\), there is a subspace of dimension at least \(b_j/2\) times the number of these monomials on which
\[
                \|v\|_{K_j\times\mathbb T}^2\ge(b_j/2)\|v\|_2^2.
\]
Indeed the form on the left has trace \(b_j\) times the number of monomials and is a positive contraction.
Take its spectral space at and above \(b_j/2\).
The same argument works without \(Y\).
For \(w=H_j^{p}v\) with \(p\) a positive integer proportional to \(t\), it follows that
\[
  \|w\|_2\ge(3/4)^p\sqrt{b_j/2}\,\|v\|_2,\qquad
  |w(x,y)|\le \sqrt{2N/b_j}\,3^{-p}\|w\|_2
                   \quad(x\notin O_j,\ |y|\le1).                    \tag{10}
\]
Here \(N\) is an upper bound on the number of monomials used in \(v\), and the second estimate follows by the coefficient bound and (9).
In particular these multiplications are injective on the chosen subspaces.

## Exclusion of projections and nonrational functions

### Scalar projections

Suppose \(1_S\in R_k(G)\) with \(0<\mu(S)<1\).
Take one compact \(K_1\) of measure \(b>0\) in \(X\setminus S\).
In (6) use only the \(N=|F_t|\) subgroup monomials, and take as trial polynomials \(w\) in (10) with \(p=3t\).
On \(S\setminus O_1\) their pointwise bound is at most \(e^{-2t}\|w\|_2\) eventually, since \(\log N=o(t)\).
Take \(E=S\cap O_1\) with weight \(e^{-2t}\), retaining weight one elsewhere on \(S\).
On \(E\) the unweighted \(L^2\)-norm is at most \(\|w\|_2\).
Thus (6) holds with \(a=1,\ \eta=b/4\) for large \(t\), and \(B=2\).
These constants do not depend on the excess measure of \(O_1\).
Choose that excess small enough that \(2\mu(E)<\delta\mu(S)/2\).
Equations (7)–(8) contradict (4).
The nonzero polynomial in (7) has full support since its monomials are distinct in \(A\).

The intersection \(R_k(G)\cap U_A\) is therefore a field.
Indeed the support of any element belongs to the intersection by relative inversion and is one for a nonzero element.
Its relative inverse is then an actual inverse there.

### A transcendental function

Suppose a bounded \(f\) with \(|f|\le1\) belongs to that field and is transcendental over \(\operatorname{Frac}(kA)\).
Fix \(L,O,s,C_f\) from its graph in (5).
Take any \(a\ge1\).
Use \(d=t\) in (5) and the monomial list \(F_t\) times \(1,Y,\ldots,Y^t\) in the volume estimate.
We will have (6) with this \(a\), with \(\eta=1/16\) independent of \(a\), \(S=X\), \(B=3a\) and \(\mu(E)\) as small as desired.

Partition the closed unit disk into finitely many Borel sets of diameter at most \(e^{-20a}\).
Use disjoint compact subsets \(K_j\) of the preimages with total measure at least \(3/4\), discarding those of measure zero.
Take points \(c_j\) of the respective disk pieces, so that
\[
                        |f-c_j|\le e^{-20a}\text{ on }K_j .
\]
Choose the neighborhoods, filters and boxes in (9)–(10) with
\[
            E=\bigcup_j(O_j\setminus K_j),\qquad
            p=\lceil 10a t\rceil,\qquad l_0=\lfloor t/2\rfloor .
\]
For each \(j\) use the subspace in (10) with the smaller box and \(Y\)-degrees from zero through \(t-l_0\).
Put
\[
                   u_j=(Y-c_j)^{l_0} w_j,\qquad u=\sum_j u_j .
\]
In coefficient norm,
\[
                             \|w_j\|_2\le 2^{2t}\|u_j\|_2 .
\]
To see this, reverse the coefficients in \(Y\) in degrees \(t\) and \(t-l_0\), respectively.
The multiplier becomes \((1-c_jY)^{l_0}\).
Truncating its inverse through degree \(t-l_0\) recovers the reversed \(w_j\) and the sum of absolute coefficients is at most \(\binom{t}{l_0}\) by the binomial series.
Multiplication by a monomial followed by truncation is contractive.
This argument includes \(c_j=0\).

For \(x\notin O_j\) and \(|y|\le1\), inequality (10) and the factor \(2^{l_0}\) give
\[
                       |u_j(x,y)|\le e^{-3a t}\|u_j\|_2
\]
for all sufficiently large \(t\).
Indeed the bound is \(\sqrt{2N/b_j}\,2^{3t}3^{-p}\) times the norm, and \(N=|F_t|(t+1)\) has logarithm \(o(t)\).
For \(x\in K_j\) use instead
\[
               |u_j(x,f(x))|
                 \le \sqrt N\, e^{-20a l_0} 2^{2t}\|u_j\|_2
                 \le e^{-3a t}\|u_j\|_2 .
\]
On \(X\times\mathbb T\) the restrictions of the \(u_j\) to \(O_j\times\mathbb T\) are mutually orthogonal and the discarded parts have norms at most \(e^{-3a t}\|u_j\|_2\).
The finite list is fixed.
Thus \(\|u\|_2\ge\tfrac12(\sum_j\|u_j\|_2^2)^{1/2}\) eventually.
The map to \(u\) is injective, and the sum of the subspace dimensions is at least
\[
                    \frac38|F'_t|(t-l_0+1)\ge N/16
\]
eventually.
Outside \(E\), for each \(j\) one of the two small estimates applies.
On \(E\), weight by \(e^{-3a t}\) and use \(|u(x,f(x))|\le\sqrt N\|u\|_2\).
This proves (6) with the specified constants.

Choose \(a\) so large that \(\delta/2>C_f\), then take \(\mu(E)<\delta/(6a)\).
The polynomial in (7) is nonzero at \(f\) in our field by transcendence, hence nonzero almost everywhere.
Now (8) gives a logarithm at most \(-\delta t/2\), contradicting (5) at \(d=t\).
This excludes transcendence.
It is important that the choices of compact sets, frequencies in the filters, and rank of the finite torus precede the limit in \(t\).
Even a very inefficient approximation of \(f\) at the one accuracy \(e^{-20a}\) is sufficient.

### An algebraic function

Let \(f\) still be bounded by one and suppose it is algebraic but not in \(\operatorname{Frac}(kA)\).
Then every nonzero linear polynomial over \(kA\) is nonzero almost everywhere at \(f\).
We check that on some compact set \(K_1\) of positive measure \(b\) there are polynomials \(B_t\) in a fixed finite set of characters with degrees \(O(t)\) and, for a constant \(C\ge1\),
\[
                |f-B_t|\le e^{-3t}\text{ on }K_1,\qquad
                        |B_t|\le e^{Ct}\text{ everywhere}.          \tag{11}
\]

Indeed clear denominators in a separable minimal equation and use a basis of the finitely generated subgroup supporting its coefficients.
The leading coefficient and discriminant are nonzero Laurent polynomials.
Off their null sets the roots on the finite torus are simple.
Around each base point take small disjoint circles enclosing the roots individually.
For the polynomial \(P(z,Y)\) in this equation, the integral of
\(Y\partial_Y P(z,Y)/P(z,Y)\) around one such circle divided by \(2\pi i\) gives the enclosed root on a neighborhood.
This follows as in [C698](Yin_C_A0698_v1.md#functions-permitting-the-approximation) by factoring in \(Y\) and using the geometric series on the circle, first counting the roots with the same integral without \(Y\).
That integer is continuous as long as the circle has no zero on it.
The reciprocal denominator admits a uniformly convergent geometric expansion on a smaller neighborhood, using
\[
      P(z,Y)=P(z_0,Y)
                 \left(1+\frac{P(z,Y)-P(z_0,Y)}{P(z_0,Y)}\right)
\]
with absolute value of the fraction at most \(1/2\) on the contour.
Truncating after a fixed large multiple of \(t\) terms gives (11) on that neighborhood for the chosen root.
The integrated expressions are Laurent polynomials of degrees \(O(t)\) in all coordinates.
On the whole torus their absolute values are at most \(e^{Ct}\) for large \(t\), since the ratio is uniformly bounded there on the fixed contour.
A countable cover by these neighborhoods and a measurable choice of the matching root give one such agreement on a set of positive measure, in which we take \(K_1\).
The selection can depend on coordinates outside the finite torus.
For a constant equation the same conclusion follows from its finite set of roots.

Use \(S=X,\ d=1,\ B=3\) and the list \(F_t\) times \(1,Y\).
Take \(w\) from (10) without \(Y\), for \(p=\lceil (C+5)t\rceil\), allowing for the degrees in (11) in the margin.
Let
\[
                              u=(Y-B_t)w .
\]
We have \(\|u\|_2\ge\|w\|_2\) by the coefficient of \(Y\).
On \(K_1\) use (11) and the pointwise bound \(\sqrt N\|w\|_2\) for \(w\).
Off \(O_1\) use (10) and \(1+e^{Ct}\) for the other factor.
On \(E=O_1\setminus K_1\) use \(\sqrt N\|u\|_2\) and the weight \(e^{-3t}\).
These estimates give (6) with \(a=1,\eta=b/8\) eventually, since \(N=2|F_t|\).
Choose the excess measure below \(\delta/6\).
The upper bound in (8) now tends to \(-\infty\), contradicting (5) with \(d=1\).
Thus every bounded \(f\) of modulus at most one in our field is rational over \(kA\).

For arbitrary \(f\) in the intersection, both \((1+f^*f)^{-1}\) and \(f(1+f^*f)^{-1}\) are in the intersection and bounded by one.
Their quotient gives \(f\).
This proves (1) over \(k\), including the division closure since every nonzero denominator in \(kA\) is invertible in \(U_G\).

## Changing the coefficient field

For \(K\) as in (1), a graph over \(K\) is presented by equations over \(KG\).
If \(f\) represented by this graph is a quotient \(P/Q\) over \(kA\), choose the numerator and denominator relatively prime on a fixed basis of a finitely generated subgroup of \(A\), as ordinary polynomials after clearing negative exponents.
Normalize the leading coefficient of \(Q\) to one in a fixed monomial order.
The equation \(Qy-Px=0\) holds throughout the graph.
It is a rank equality over the group, by comparing the kernel dimensions with and without that equation.
Every automorphism of \(k\) fixing \(K\) preserves the equality by [C352](Yin_C_A0352_v1.md#statement).
Thus the same quotient is represented by the transformed pair.
The embedding of the Laurent polynomial ring is faithful, so uniqueness by [polynomial factorization](../literature/pdf/Hun74.pdf#page=190) fixes the pair.
Its coefficients belong to \(K\), since a distinct conjugate over \(K\) could be realized by an automorphism of its algebraic closure, by [the splitting field extension theorem](../literature/pdf/Hun74.pdf#page=286).
This proves (1).

### The complex case on a double

Suppose \(D(G*_{A}G)\).
Use the [transport of a graph in C705](Yin_C_A0705_v1.md#transport-of-a-graph), starting directly with \(f\in R_{\mathbb C}(G)\cap U_A\) and its equations on \(G\).
Here no three-copy step is needed.
The rank invariance used in that argument holds for \(G\) and its double by [C476, part 2](Yin_C_A0476_v1.md#statement).
Indeed subgroup restriction preserves the integral determinant by the right coset decomposition.
To detail the application, take the field generated over \(k\) by the coefficients of the graph equations.
Transport the equations by any embedding of this field into \(\mathbb C\) fixing \(k\).
The coordinate images on the input and on the pair have dimensions one, by taking differences of kernel dimensions.
The transported system still gives a graph.
Its outputs in the two copies of \(G\) agree on a common input, by the rank equality in the double.
The common graph projection has Fourier support in the intersection of the copies, namely \(A\).
So each transported function is still in \(U_A\).
If any were in \(\operatorname{Frac}(\mathbb CA)\), the rank equality for its rational equation would transport back to the original graph, extending the inverse embedding to the finitely many coefficients of this equation as in C705.

Now use [the independent circle variables of C705](Yin_C_A0705_v1.md#independent-circle-variables-for-the-scalar-coefficients).
With \(r\) a transcendence degree, restriction of scalars on a power basis over \(k(t_1,\ldots,t_r)\) gives a graph of a matrix over \(R_k(G\times\mathbb Z^r)\).
At almost every torus point the scalar evaluation matrix identifies this graph with the direct sum of the transported graphs, so all entries of the represented operator lie in \(U_{A\times\mathbb Z^r}\).
The direct product satisfies the integral determinant bound by [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions), since the extra factor is sofic.
Equation (1) therefore puts each entry in \(\operatorname{Frac}(k[A\times\mathbb Z^r])\).
Specializing at almost every torus point keeps every denominator nonzero on \(A\).
The scalar change of basis at such a point gives rational functions over \(\mathbb CA\) for the corresponding transported graphs.
The preceding paragraph now proves (2a).

### Passing to the rank closure

Under the assumptions for (2) put \(J=\Gamma_\infty\).
The absence of nontrivial scalar projections in \(E_{\mathbb C}(J)\cap U_A\) makes that intersection a field, by the support argument above.
Matrix projections over this field have integer trace, since bases of image and kernel over the field give the same rank almost everywhere on \(X\), as in [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup).
The countable amalgam of copies of \(J\) over \(A\) is again \(J\) up to renumbering the copies of \(G\), and the same is true of its double and triple.
Thus the gap hypothesis of [C699, (3)](Yin_C_A0699_v1.md#statement) holds with gap one.
It puts each element over the subgroup in the actual regular closure of the triple, with the original coefficient field.
Apply (1) or (2a) there.
This proves (2) on \(J\) itself and hence on \(G\).
The intersection identity on \(J\) is exactly the criterion for equality of the complex filtrations at \(A\le G\) by [C417, (2)](Yin_C_A0417_v1.md#conclusions).

## Scope

The volume step uses the elementary lattice argument of C352, also called the Blichfeldt principle, on products of disks after an orthogonal change of coordinates.
The local filters and the contour calculation use [the inputs identified in R649](../audits/reviews/Yin_R_A0649_v1.md#source-coverage).
Only their elementary estimates are needed here.
The argument on rectangles adapts the concentration calculation of C706, with the change of weight on an exceptional set and the use of algebraic integer coefficients in place of orbit columns.
It does not require the interval hypothesis there.
A comparison on 15 December 2026 UTC with the earlier subgroup and height results and a bounded search on integral determinants, abelian subgroup intersections and lattice bounds for polynomials did not give the present deduction.
No priority claim is intended.

The integral determinant sign is used in (3) for matrices with an unrestricted last row.
Individual determinant class alone gives no such estimate in the argument.
We do not deduce equality of the filtrations solely from (1), or the division closure criterion on arbitrary torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-abelian-functions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:48 |
| status | open |
| reason | Check the lower estimate uniform in all coefficient frequencies, the lattice cost in growing dimension, the exceptional weight, transfer to the double and the separate gap hypothesis on rank closure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Actual intersections for algebraic coefficients under one bound, complex coefficients under the double bound, and the separate conclusion (2) with the projection hypothesis. |
| argument | [Height](#a-lower-bound-independent-of-the-coefficient-frequencies) | Restriction of scalars on a subspace, recurrence on copies of a graph and bounds (3)–(5). |
| argument | [Volume](#the-volume-estimate) | Lattice with one entry per complex conjugate pair, spectral subspaces, filters and estimates (6)–(10). |
| argument | [Functions](#exclusion-of-projections-and-nonrational-functions) | Projection argument, rectangles, normalized powers, localization in the algebraic case and unbounded functions. |
| argument | [Fields](#changing-the-coefficient-field) | Descent to the original field, (2a), the gap argument and equality of filtrations. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite systems over the given coefficient field and coordinate images. |
| dependency | [C352](Yin_C_A0352_v1.md#statement) | Restriction of scalars and [the lattice argument](Yin_C_A0352_v1.md#varying-the-archimedean-sizes), rank invariance at algebraic embeddings. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Existence, additivity and nonnegativity of the height and inequality (1) on an arbitrary rational regular subspace. |
| support | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of metric, with the direct comparison also given in the proof. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Fourier restriction to a finite torus, the Laurent polynomial null set and the intrinsic rational function field. |
| support | [C706](Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph) | Concentration technique for many independent directions on a measurable graph, used with weights and variable coefficient lists. |
| support | [C698](Yin_C_A0698_v1.md#functions-permitting-the-approximation) | Selecting analytic branches, [source coverage in R649](../audits/reviews/Yin_R_A0649_v1.md#source-coverage) for the contour integral and Fejér kernels. |
| dependency | [Hungerford on factorization](../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14, for uniqueness of normalized rational quotients. |
| dependency | [Hungerford on embeddings](../literature/pdf/Hun74.pdf#page=286) | Theorem V.3.8, applied to splitting fields and restricted as needed. |
| dependency | [C705](Yin_C_A0705_v1.md#transport-of-a-graph) | Transport on the double and independent circle variables, with rank invariance here from C476. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Part 2, for complex rank invariance on both groups in (2a). |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Direct product with a finite-rank free abelian group. |
| dependency | [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Trace of a matrix projection over a field of measurable functions. |
| dependency | [C699](Yin_C_A0699_v1.md#statement) | Passage to the actual regular closure with a gap in the common field. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 1 for the complex filtrations. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Earlier comparison for all amenable subgroups of a sofic group. |

### Decision reviewed-abelian-functions

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:59 |
| status | proved |
| reason | The uniform height bound costs only the degree in the function and absorbs the metric change on coefficient embeddings. The exceptional set permits the volume gain for any measurable graph. On the reviewed text only the two C698 locators and the description of the algebraic integer coefficients were clarified. The complex and rank-closure conclusions retain the extra hypotheses in (2a) and (2). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Actual intersections for algebraic coefficients under one bound, complex coefficients under the double bound, and the separate conclusion (2) with the projection hypothesis. |
| argument | [Height](#a-lower-bound-independent-of-the-coefficient-frequencies) | Restriction of scalars on a subspace, recurrence on copies of a graph and bounds (3)–(5). |
| argument | [Volume](#the-volume-estimate) | Lattice with one entry per complex conjugate pair, spectral subspaces, filters and estimates (6)–(10). |
| argument | [Functions](#exclusion-of-projections-and-nonrational-functions) | Projection argument, rectangles, normalized powers, localization in the algebraic case and unbounded functions. |
| argument | [Fields](#changing-the-coefficient-field) | Descent to the original field, (2a), the gap argument and equality of filtrations. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite systems over the given coefficient field and coordinate images. |
| dependency | [C352](Yin_C_A0352_v1.md#statement) | Restriction of scalars and [the lattice argument](Yin_C_A0352_v1.md#varying-the-archimedean-sizes), rank invariance at algebraic embeddings. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Existence, additivity and nonnegativity of the height and inequality (1) on an arbitrary rational regular subspace. |
| support | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of metric, with the direct comparison also given in the proof. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Fourier restriction to a finite torus, the Laurent polynomial null set and the intrinsic rational function field. |
| support | [C706](Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph) | Concentration technique for many independent directions on a measurable graph, used with weights and variable coefficient lists. |
| support | [C698](Yin_C_A0698_v1.md#functions-permitting-the-approximation) | Selecting analytic branches, [source coverage in R649](../audits/reviews/Yin_R_A0649_v1.md#source-coverage) for the contour integral and Fejér kernels. |
| dependency | [Hungerford on factorization](../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14, for uniqueness of normalized rational quotients. |
| dependency | [Hungerford on embeddings](../literature/pdf/Hun74.pdf#page=286) | Theorem V.3.8, applied to splitting fields and restricted as needed. |
| dependency | [C705](Yin_C_A0705_v1.md#transport-of-a-graph) | Transport on the double and independent circle variables, with rank invariance here from C476. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Part 2, for complex rank invariance on both groups in (2a). |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Direct product with a finite-rank free abelian group. |
| dependency | [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Trace of a matrix projection over a field of measurable functions. |
| dependency | [C699](Yin_C_A0699_v1.md#statement) | Passage to the actual regular closure with a gap in the common field. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 1 for the complex filtrations. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Earlier comparison for all amenable subgroups of a sofic group. |
| support | [Vaughan](../literature/pdf/VauND.pdf#page=4) | Theorem 3.8, Blichfeldt's principle, for the lattice difference argument. |
| review | [R661](../audits/reviews/Yin_R_A0661_v1.md#finding) | Independent review of all three assertions and the filtration comparison, including the actual C698 passage and the coefficient order. |
