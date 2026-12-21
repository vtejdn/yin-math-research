---
author: Yin
---

# Finite tests for optimal subgroup projections and a gap in Fourier support

I developed these arguments on 21 December 2026 UTC as a delegated researcher for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The rational prices in the [amalgam formula of C460](Yin_C_A0460_v1.md#realizing-the-test-at-rational-parameters) can control an entire family of projections.
For some subgroups a rank hypothesis on the ambient group alone suffices.
We also relate continuity of ranks to a gap from zero for scalar entries of graph projections.
The resulting support bounds concern arbitrary subgroups and use different hypotheses from the abelian tests of [C705](Yin_C_A0705_v1.md#statement) and [C709](Yin_C_A0709_v1.md#statement).

## Statement

Use countable discrete groups, left convolution, the group von Neumann algebra \(M_G\), the affiliated algebra \(U_G\) and the group trace \(\mathrm t\) summed on matrix diagonals.
Let \(D_G,R_G,E_G\) denote the [division, regular and rank closures](Yin_C_A0417_v1.md#comparing-two-projection-lattices) starting with \(\mathbb CG\).
A rank denominator \(d\) for \(G\) is a positive integer such that every finite complex group ring matrix has rank in \(d^{-1}\mathbb Z\).
The rank is the trace of the range projection.
Write \(\nu\) for nullity.
For a rectangular affiliated matrix \(X\) put
\[
 b_X(u)=\mathrm t\mathbf1_{(0,u]}(|X|),\qquad
 L(X)=\int_0^1 b_X(u)\,\frac{du}{u}.
\]
Thus \(L\) integrates the negative part of the logarithm with zero omitted.

### The whole family from one denominator

For \(H\le G\) and a projection \(P\in M_n(M_G)\), \(n\ge1\), put
\[
     F_s(P,q)=\mathrm t(P\wedge q)-s\,\mathrm t(q),\qquad
     m_s(P,H)=\max_{q\in\operatorname{Proj} M_n(M_H)}F_s(P,q)
                    \qquad(0\le s\le1).
\]
Call the smallest and largest maximizing projections at \(0<s<1\) the two extremes.
For fixed \(P\) and \(s\) the value is upper semicontinuous in \(H\) under pointwise convergence of membership and is continuous on decreasing sequences of subgroups.

Suppose that for some positive integer \(d\) we have
\[
              d l\,m_{j/l}(P,H)\in\mathbb Z
                  \qquad(l\ge1,\ 0\le j\le l).                    \tag{1}
\]
Then the curve is piecewise affine with slopes and intercepts in \(d^{-1}\mathbb Z\) and at most \(nd+1\) pieces.
The values at \(j/l\) for **one** \(l>4(nd)^2\) determine the entire curve among those satisfying (1).
On each open piece the maximizing projection is unique and constant.
Both extremes at every interior price are given by the adjacent pieces.
For nested subgroups with identical curves satisfying (1), the extremes are identical.
For \(H_i\downarrow H\), if (1) holds with common \(d\) on the \(H_i\), the curves and both extremes at all prices in their respective domains eventually agree with those at \(H\).

For \(P\) over \(R_G\), each of the following hypotheses suffices for (1).

* Every finite amalgam \(\Omega_l=*_{H,\,1\le i\le l}G_i\) of copies of \(G\) has rank denominator \(d\).
* \(G\) has rank denominator \(d\) and \(H\) is an intersection of finite index subgroups of \(G\).
  In this case a single finite index overgroup of \(H\) in \(G\) already gives the curve and both extremes, which are over \(R_G\cap U_H\).
* \(D_G\) is a division ring, \(d=1\), and \(M_H\) is cut out inside \(M_G\) by any collection of equations
  \[
                 \Phi_W(x)A=A\Phi_V(x)                             \tag{2}
  \]
  closed under taking the adjoint intertwiner with the twists reversed.
  Here \(V,W\) are finite dimensional unitary representations of \(G\), \(\Phi_V\) denotes the normal twist \(g\mapsto V(g)\otimes g\), and \(A\) is a rectangular matrix over \(D_G\) of the indicated size.
  Both extremes are over \(D_G\cap U_H\).
  For this \(P\) finitely many of the equations already give the same curve and extremes when imposed entrywise on \(q\) over \(M_G\).

The last hypothesis includes arbitrary intersections of stabilizers of vectors of finite dimensional unitary representations.
It also includes \(H=C_G(K)\) when every finite conjugation orbit of \(K\le G\) on \(G\) is a singleton.
These statements alone give no identification of \(D_G\cap U_H\) with \(D_H\).

### Integral tests on marked pairs

A marking is a finite list generating the group, with length fixed in each comparison.
A regular expression is built from marked letters, scalars and the ring operations, adjoint and relative inverse in the affiliated algebra.
We allow finite matrices.
For marked pairs \((G,H)\) use two tests on words in the letters and their inverses, equality to the identity and membership in \(H\).

Fix a projection \(P\) given by regular expressions over \(\mathbb Q\) and fix \(d\).
Use only evaluations where \(P\) is a projection and (1) holds.
There is one integral word matrix \(Z\) on the separate markings of \(\Omega_l\), with \(l\) a fixed power of two greater than \(4(nd)^2\), with the following property.
For every \(K\ge0\) there is a radius
\[
                       R\le \exp(C_{P,d}(1+K))                     \tag{3}
\]
such that any two pairs with \(L(Z)\le K\) agreeing on the tests through \(R\) have identical curves.
For a single ambient marking and nested subgroups they therefore have the same extremes.

There is also a test on the double \(\Omega_2\) for a bounded scalar evaluation \(f\) of any fixed regular expression over \(\mathbb Q\).
Write
\[
    \rho=\operatorname{dist}_2(f,M_H),\qquad
    T=f_1-f_2,\qquad r=\operatorname{rk}(T),
\]
where the subscripts denote the copies.
There is a fixed integral word matrix \(Y\) on the double with
\[
     b_Y(u)\ge b_T(u)\quad(u>0),\qquad
     L(Y)\ge r\log\frac{\sqrt r}{\sqrt2\,\rho}\quad(r>0).             \tag{4}
\]
Here \(r>0\) precisely when \(f\notin M_H\).
If (1) holds for the graph projection of \(f\), then \(r\in d^{-1}\mathbb Z\).
In particular, on pairs satisfying that condition for a common \(d\), positive distances tending to zero force unbounded \(L\) for a single integral matrix formula on the doubles.
This conclusion allows each individual integral to be finite.

### A criterion for continuity of ranks

On any compact family of marked groups of a fixed marking length with **each** \(D_G\) a division ring, the following are equivalent.

1. The ranks of all fixed complex word matrices are continuous.
2. For every fixed scalar regular expression \(S\) over \(\mathbb C\), the nonzero values of
   \[
                    \|S(1+S^*S)^{-1}\|_2                            \tag{5}
   \]
   are bounded below by a positive constant depending on the expression and the family.

Here marked convergence means eventual agreement on each word equality.
Condition 2 can equivalently require a gap above zero for the distance of each such bounded entry to \(\mathbb C1\).

Now suppose the division ring hypothesis and rank continuity hold throughout the torsion-free marked spaces of every finite marking length.
For every fixed complex regular formula \(P\) giving a projection at every such marking the following hold uniformly over all marked torsion-free groups and all subgroups.

* Finitely many of the two word tests determine \(m_s(P,H)\) simultaneously at all prices.
  With \(R\) a sufficiently large radius, the two extremes are supported on \(\langle H\cap B_R(G)\rangle\), where \(B_R(G)\) is the word ball.
* For each entry \(f\) of \(P\) there is a uniform positive lower bound for \(\operatorname{dist}_2(f,M_H)\) when nonzero.
  For some \(R<\infty\) and \(\epsilon>0\), the smallest subgroup supporting \(P\) is generated by those \(g\in B_R(G)\) having a Fourier coefficient of modulus at least \(\epsilon\) in some entry of \(P\).

In particular the smallest supporting subgroup of each element of \(E_G\) is finitely generated, using the graph projection for an affiliated element.
This last conclusion also holds for countable torsion-free groups under the same global hypotheses.
For every finitely generated group \(G_0\) and abelian subgroup \(A\le G_0\) satisfying the [transcendental eigenvalue hypothesis of C808](Yin_C_A0808_v1.md#statement), and every countable torsion-free \(J\) containing \(A\) and mapping to \(G_0\) identically on \(A\), it follows that
\[
                E_J\cap U_A=R_J\cap U_A=D_J\cap U_A
                                  =\operatorname{Frac}(\mathbb CA). \tag{6}
\]
The filtrations in the rank closures agree at \(A\le J\) in the sense of [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
This includes every sequence of positive integers in the [sign change example of C1084](Yin_C_A1084_v1.md#statement).

A sufficient hypothesis for **both** global assumptions is a finite uniform upper bound for \(L\) for each fixed integral word matrix separately on all torsion-free groups.
Individual determinant class throughout that class suffices for the division ring hypothesis by [C1108](Yin_C_A1108_v1.md#statement).
We do not deduce the uniform bound or rank continuity from individual determinant class.

## Argument

### Subgroup limits

We use the [complete lattice and dual tests of C460](Yin_C_A0460_v1.md#a-dual-test-using-the-full-subgroup-algebra).
The maximum exists and the maximizing projections are closed under meets and joins, since the intersection trace is supermodular and the trace is modular.
The curve is a maximum of affine functions of slopes between \(-n\) and \(0\), hence convex and \(n\)-Lipschitz.
At the endpoints the values are \(\mathrm t(P)\) and zero.

In \(\Omega_l\) let \(P_i\) be the respective copies and put \(\iota(P)=\operatorname{diag}(P_1,\ldots,P_l)\).
Take a constant projection \(f\) of size \(l\) with rank \(l-j\) and constant diagonal \(1-j/l\).
With our summed trace, [C460 (3)](Yin_C_A0460_v1.md#realizing-the-test-at-rational-parameters) gives
\[
        l m_{j/l}(P,H)=\mathrm t\big(\iota(P)\wedge(f\otimes I_n)\big).
                                                                    \tag{7}
\]
The endpoint cases also follow directly.

For \(H_i\to H\) each fixed word in the copies of elements of \(G\) has the eventual identity test of the limit amalgam.
Indeed combine consecutive factors from the same copy and move a syllable belonging to the common subgroup into a neighboring copy.
Each step uses only membership and equality in \(G\), and the [normal form argument of C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products) applies when no further reductions are possible.
For finite markings, a test of length \(a\) in the amalgam uses words of length at most \(a\) in the pair, since a transferred syllable keeps its word.

Consequently every fixed joint trace moment in the copies of \(P\) converges.
For finite Fourier sums this follows from word tests.
For bounded entries of \(P\), replace the finitely many occurrences successively by finite Fourier sums close in trace Hilbert norm.
The error at each step is bounded by that norm error times the product of the other operator norms, already fixed at that step and independent of the subgroup.
This gives arbitrarily small total error.
For projections \(C,D\), the trace of \(C\wedge D\) is the infimum of \(\mathrm t((CDC)^k)\) for integers \(k\ge1\) by spectral calculus.
Thus (7) gives upper semicontinuity at every rational price, and the common Lipschitz bound extends it to all prices.
For \(H_i\downarrow H\), monotonicity of the feasible sets gives convergence.

### Slopes and the extreme projections

At each interior point of differentiability, secant slopes from consecutive grid points enclosing that point converge to the derivative as the mesh tends to zero.
By (1) these slopes lie in \(d^{-1}\mathbb Z\).
The derivative is monotone wherever defined and takes at most \(nd+1\) values.
Absolute continuity gives the claimed affine pieces.
For each piece and every sufficiently large \(l\), some \(j/l\) lies in its interior.
Subtract the slope term in (1) to see that \(dl\) times the intercept is integral.
Taking consecutive \(l\)'s gives the intercept in \(d^{-1}\mathbb Z\).

Any maximizing line at an interior point of an affine piece has the slope of that piece.
All maximizing projections there have the same trace and therefore agree, since their join is also maximizing.
The same projection maximizes on the whole piece including the endpoints.
At an interior breakpoint, the projections from the left and right pieces have respectively largest and smallest trace among the maximizers, by the one-sided slopes.
Closure under joins and meets gives the two extremes.

The intersection of adjacent lines has reduced denominator at most \(nd\).
Two distinct reduced fractions of denominators at most \(nd\) are separated by at least \(1/(nd)^2\).
Consequently between any two successive such fractions in \([0,1]\) the grid in the statement supplies at least two interior samples.
The samples determine the affine function there and hence the whole curve.
There are only finitely many possible sample lists by (1).
For nested subgroups with equal curves any maximizing projection in the smaller subgroup remains maximizing in the larger.
Uniqueness on open pieces and the adjacent pieces rule give equality of both extremes.
For a decreasing sequence, the samples converge and are eventually constant, which proves stabilization.

### Rank hypotheses on amalgams or on the ambient group

We use [C399 v4 on dimension groups](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
A rank denominator for a group also works for its regular closure, which then equals its rank closure by discreteness of distances.
Denominator one is equivalent to \(D_G\) being a division ring.
Indeed in that case of integer ranks any nonzero scalar in \(R_G\) has rank one, hence is invertible with inverse in \(R_G\).
The division closure is then a division ring as well.
Conversely a division ring \(D_G\) is closed under adjoints by minimality and under relative inverses of scalars, so \(R_G=D_G\).
Row and column reduction over it give integer ranks.

If the denominator holds on all \(\Omega_l\), the meet in (7) is over the corresponding regular closure, giving (1).
If \(L\le G\) has finite index and \(G\) has denominator \(d\), so does \(L\).
The [finite index assertion of C399 v4](Yin_C_A0399_v4.md#the-two-operations) gives filtration agreement by reducing \(L\le G\) to \(L\le L\).
Thus the [dual test of C460 (1)](Yin_C_A0460_v1.md#a-dual-test-using-the-full-subgroup-algebra) computes the same maximum on projections over \(R_L=E_L\) for \(P\) over \(R_G\).
Both traces in that test belong to \(d^{-1}\mathbb Z\).
This gives (1) and by uniqueness on the open pieces both extremes belong to \(R_L\).
For an intersection of finite index subgroups take a decreasing sequence of finite intersections with the required intersection, possible by countability of \(G\).
Stabilization gives the assertion.

### Intertwiner equations on one group

Assume \(D_G\) is a division ring.
First impose finitely many equations (2) along with their adjoints.
On \(n\) outer coordinates write \(A\) also for \(I_n\otimes A\), let \(a=\dim V\), and denote its graph projection by \(B_A\).
It is over \(D_G\) by matrix regularity.
Define the defect at a projection \(q\) over \(M_G\) by
\[
 \begin{split}
   h_A(q)
      &=\operatorname{rk}\big((1-\Phi_W(q))A\Phi_V(q)\big)\\
      &=a\,\mathrm t(q)-
        \mathrm t\big(B_A\wedge(\Phi_V(q)\oplus\Phi_W(q))\big).
 \end{split}                                                       \tag{8}
\]
Indeed the graph intersection projects bijectively on affiliated columns onto the kernel of \((1-\Phi_W(q))A\) inside \(\Phi_V(q)\).
Also \(\mathrm t(\Phi_V(q))=a\,\mathrm t(q)\).
The simultaneous vanishing of \(h_A,h_{A^*}\) is exactly the intertwining equation for \(q\).

Choose an integer \(N>n\).
Maximize over all projections over \(M_G\) the function
\[
                        F_s(P,q)-N\sum_A h_A(q).
\]
Its two extremes belong to \(D_G\) by [C1120](Yin_C_A1120_v1.md#statement).
Indeed use the direct sum representation of one trivial summand and \(N\) copies of each \(V\oplus W\), denoting its twist by \(\Phi\) and its dimension by \(b\).
Use the matching projection \(X\) with blocks \(P\) and the \(B_A\)'s repeated accordingly.
The function is
\[
       (b-s-N\textstyle\sum_A\dim V)\,\mathrm t(q)
                              -\operatorname{rk}(\Phi(q)(1-X)),
\]
since \(\mathrm t(\Phi(q)\wedge X)=b\,\mathrm t(q)-\operatorname{rk}(\Phi(q)(1-X))\).
This is the optimization of C1120 with the source identity.

At either extreme each defect is a nonnegative integer.
Any positive defect makes the value negative since \(F_s\le n\), while zero is feasible.
Hence both extremes satisfy all equations, and the constrained maximum of \(F_s\) has exactly these extremes.
In particular its curve is the upper envelope of a subset of the finitely many lines \(i-js\) with \(0\le i,j\le n\) integral.
This reasoning applies to every finite adjoint-closed subcollection.
Among these finitely many possible curves choose a pointwise minimal one in the partial order, realized by a finite subcollection.
Adding any further equation and its adjoint can only decrease this curve, so leaves it unchanged.
Uniqueness on the open pieces and both extreme projections at the crossings also persist, by the same argument as for nested subgroups.
Thus the extremes satisfy all equations, proving the assertion for \(M_H\).

For a vector \(e\) take \(V\) trivial of dimension one and \(A=e\) in the representation \(W\).
The equation at Fourier coefficient \(g\) reads \(\widehat x(g)(W(g)e-e)=0\), which gives the stabilizer and also implies the adjoint intertwining equation by unitarity.
For a centralizer take both twists trivial and \(A=k\) for \(k\in K\).
Fourier coefficients constant on conjugation orbits vanish on infinite orbits by square summability.
Under the stated orbit hypothesis the support lies in the centralizer, and the converse is immediate.

### One integral test for all prices

Choose the dyadic size \(l\) in the statement.
For the constant projections in (7) take the spans of \(l-j\) columns of the appropriate tensor power of
\(\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\).
The projection is the sum of the column outer products divided by \(l\), hence rational with the desired diagonal.

By the [graph construction of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails), fixed finite equations over the rational group ring describe \(y=\iota(P)x\) on affiliated columns, with possible auxiliary variables.
Add the constraint \((1-f\otimes I_n)y=0\) and denote the resulting matrix by \(A_j\).
Let \(B_j\) be the matrix with the additional constraint \(y=0\).
Clear integer denominators in both.
The coordinate image in \(y\) of the first kernel is the intersection in (7) on affiliated columns.
The kernel of this coordinate map is the second kernel.
Thus
\[
                        l m_{j/l}(P,H)=\nu(A_j)-\nu(B_j).
\]
Use as \(Z\) the block sum of all the \(A_j,B_j\).

Here is the quantitative estimate for any such sum.
Let \(b\ge1\) be its number of columns, \(a\ge1\) an upper bound on the word lengths in its entries, and \(D\ge1\) a uniform upper bound for the squared operator norm, available from the coefficients.
Approximate each block nullity \(\nu(C)\) by \(\mathrm t((I-C^*C/D)^N)\).
For \(T>0\) the total error, summed over the blocks, is at most
\[
                b_Z(e^{-T})+b\exp(-N e^{-2T}/D)
                         \le K/T+b\exp(-N e^{-2T}/D).               \tag{9}
\]
Indeed each positive singular value at most \(e^{-T}\) contributes at least \(T\) to the negative logarithm, and the approximating polynomial on the larger singular values is bounded by the exponential term.
Take \(T=8d(K+1)\), \(N=\lceil D e^{2T}\log(8db)\rceil\).
The error is at most \(1/(4d)\).
By the word length observation following (7), tests through \(2aN\) determine all the approximants.
The difference of two corresponding values of \(l m_{j/l}\) is therefore at most \(1/(2d)\).
Condition (1) makes them equal.
This proves (3).

For instance if the hypotheses on denominator and loss hold uniformly for all subgroups of a fixed marked group, the subgroup generated by \(H\cap B_R(G)\) gives the same extremes as \(H\).
If one has these hypotheses only for intersections of finite index subgroups and \(H\) is such an intersection, use instead the intersection of all finite index overgroups of \(\langle H\cap B_R(G)\rangle\).
It still lies in \(H\) and gives the same membership tests through \(R\).

### Loss on the double

Orthogonality of Fourier coefficients outside \(H\) in the two copies gives
\[
                          \|f_1-f_2\|_2^2=2\rho^2 .
\]
Apply [C1093 (1)](Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix) to \(T\) to obtain the fixed integral matrix \(Y\) with \(b_Y\ge b_T\).
On the positive singular values, normalize the spectral measure to mass one by dividing by \(r>0\).
Jensen's inequality for the logarithm of their squares gives
\[
    L(Y)\ge L(T)\ge-\int_{(0,\infty)}\log u\,d\mu_{|T|}(u)
             \ge -\frac r2\log(\|T\|_2^2/r).
\]
Here \(\mu_{|T|}\) uses the original trace.
Truncation at zero gives the inequality also for infinite loss.
This proves (4).

Take \(P_f\) the graph projection of \(f\).
For \(l=2,\ j=1\) choose the constant projection in (7) onto the diagonal.
The intersection in (7) identifies the two graph vectors, and hence is the graph on the kernel of \(f_1-f_2\) repeated diagonally.
Its trace is \(1-r\), giving
\[
                         2m_{1/2}(P_f,H)=1-r .
\]
This proves the assertion about the denominator.
In particular \(r=1\) whenever it is positive and \(d=1\).

### Continuous ranks and scalar graphs

We record how fixed systems vary.
Take a matrix \(S_0\) of equations and a coordinate map \(C\).
The projection onto \(C\ker S_0\) on affiliated columns has trace \(\nu(S_0)-\nu([S_0;C])\), where brackets denote vertical stacking.
These projections converge jointly in trace moments along a marked limit if the two displayed nullities converge for each system, by [C1076](Yin_C_A1076_v1.md#varying-the-point).
Here is a direct verification for marked groups.
For \(S_0\) the decreasing polynomial approximants of its kernel projection in (9) have squared trace Hilbert error equal to the trace of the approximant with exponent \(2N\) minus the nullity.
For fixed \(N\) that error converges along the markings and its limit tends to zero as \(N\to\infty\).
Hence these kernel projections converge jointly in moments with the generators by telescoping products of contractions.
Writing \(Q\) for such a projection, \(C Q C^*\) is a positive contraction with support the desired coordinate image.
Apply the same argument to the powers of \(I-C Q C^*\), using convergence of the trace of the support by the two nullities, to obtain joint moment convergence for the image projections as well.
In particular when all ranks are continuous, fixed regular expressions have continuous ranks by the graph systems with the additional output constraint zero.
The entries of regular projection formulas then have continuous joint moments with the marked generators, using the coordinate image of the graph onto the outputs.

The lower-left entry \(u_S=S(1+S^*S)^{-1}\) of the graph projection of \(S\) is bounded by \(1/2\) in operator norm by spectral calculus.
Under rank continuity its trace Hilbert norm is continuous by the preceding paragraph.
Its nonzero locus is compact since its rank is continuous and integer valued.
This proves the gap in (5).
For distance to the scalars, if positive distances tended to zero, take a converging subsequence of markings.
At the limit \(u_S\) is a scalar \(\lambda1\) by continuity of its first and second moments.
The continuous integer rank of \(u_S-\lambda1\) must then vanish eventually, a contradiction.

Conversely, suppose a fixed complex word matrix has discontinuous rank.
Nullity is upper semicontinuous by the decreasing polynomial approximants of (9), without using the bound on \(L\).
Thus there is a marked sequence on which ranks are strictly larger than the rank \(h\) at the limit.
Choose an \(h\)-by-\(h\) submatrix \(B\) invertible over the division ring at the limit, using ordinary elimination over a division ring.
By upper semicontinuity and integrality of nullity, \(B\) is invertible eventually on the sequence as well.
Allow the empty pivot when \(h=0\).
Eliminating \(B\) leaves a zero block at the limit and a nonzero block along the sequence.
After passing to a subsequence choose one fixed entry
\[
                            S=d_0-c B^\dagger b
\]
of that block which is nonzero throughout the subsequence, with \(b,c,d_0\) the corresponding column, row and scalar blocks and \(\dagger\) the relative inverse.

The graph of \(S\) is the coordinate image on \(x,y\) of
\[
                      B z=b x,\qquad y=d_0 x-c z .
\]
The nullity is one and after appending \(x=y=0\) it is zero, throughout and at the limit.
Thus the graph projection converges in moments by the preceding system argument, with no continuity assumption on the rank of \(S\).
It follows that \(\|u_S\|_2\to0\), while \(u_S\ne0\) on the subsequence.
This contradicts (5).
It also contradicts the version with distances to scalars if infinitely many of these entries are nonscalar.
Otherwise use a fixed marked generator \(g\) nontrivial along a further subsequence and replace \(S\) by \(gS\).
Then \(u_{gS}=g u_S\) and the distance of each of these scalar multiples of \(g\) to the scalars equals its norm.
Such a generator exists since infinitely many trivial marked groups would give a constant subsequence equal to the limit.
This proves both equivalences.

### Short words and large coefficients

The space of marked torsion-free groups of a fixed marking length is compact.
Indeed any sequence admits a diagonal subsequence stabilizing the identity tests on each word.
The limiting relations give a normal subgroup of the free group, and torsion-freeness of the quotient follows by testing \(w^m\) and \(w\) for each \(m\ge1\).
Assume now integer ranks and rank continuity on all these spaces.
The amalgams of the copies of a torsion-free group over any subgroup are torsion-free, by the [tree argument in C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products).
Consequently (1) holds with \(d=1\).
At the finitely many samples use the complex versions of the systems for (7).
Each nullity on the marked space of the amalgams is determined by finitely many word tests, since it is the restriction of a continuous integer valued function on the compact space of all torsion-free groups with that marking length.
The normal form argument following (7) proves finite determination on pairs.
Replacing \(H\) by \(\langle H\cap B_R(G)\rangle\) now proves the support assertion for the extremes.

For a fixed entry \(f\) of \(P\), the rank of \(f_1-f_2\) is continuous and integer valued on that same torsion-free space with the double marking length.
For the norm we use both copies of \(P\) on the doubles.
If the distances were positive and tended to zero, take a subsequence stabilizing both word tests.
The limit pair exists because the limiting membership predicate gives a subgroup in the limiting marked group by testing equality, products and inverses.
The doubles converge to the double of the limit pair.
The copies of \(P\) have converging joint moments there by the fixed systems argument, so the difference vanishes at the limit.
Continuity of its rank gives a contradiction.
Here a projection formula may always be taken as the range projection of a regular matrix, giving projections at every marking.

Take \(\eta>0\) a common lower bound for all the positive distances of the finitely many entries.
Uniformly over the marked groups, the Fourier mass in trace Hilbert norm of each entry outside some fixed ball is less than \(\eta/2\).
Indeed at each marking choose finite Fourier sums approximating the entries within \(\eta/2\).
They remain this close in a neighborhood by joint moment continuity with the generators.
A finite subcover gives the required radius \(R\).
Let \(M\) bound the number of words through \(R\), including the identity, and put \(\epsilon=\eta/(2\sqrt M)\).
Generate a subgroup using the elements of the ball at which some entry has coefficient of modulus at least \(\epsilon\).
For each entry the squared distance to this subgroup algebra is at most the squared tail plus \(M\epsilon^2\), hence less than \(\eta^2\).
The gap forces every entry to be supported there.
Every supporting subgroup must contain the selected elements by Fourier uniqueness, proving minimality.

For \(f\in E_G=D_G\), the graph projection is over \(D_G\).
It is supported in a subgroup precisely when \(f\) is affiliated to its algebra, since the first block column has entries \((1+f^*f)^{-1}\) and \(f(1+f^*f)^{-1}\) and the first has an affiliated inverse.
This is the [support characterization of C1082](Yin_C_A1082_v1.md#the-subgroup-detected-by-the-difference).
Only finitely many labels occur in a regular expression for \(f\), and passing to their generated subgroup preserves the expression, projections and Fourier coefficients.
The assertion therefore holds for countable groups as well.

### Applications and scope of the assumptions

For (6), the smallest supporting subgroup of \(f\in E_J\cap U_A\) is a finitely generated subgroup \(B\le A\).
Apply [C808, part 2](Yin_C_A0808_v1.md#statement) to \(B\), since the eigenvalue hypothesis restricts to \(B\) and the map to \(G_0\) identifies it.
This gives \(f\in\operatorname{Frac}(\mathbb CB)\).
Conversely all nonzero elements of \(\mathbb CA\) are invertible in \(U_A\) by the Laurent polynomial test on finitely generated torsion-free abelian subgroups, and their inverses belong to \(D_J\).
Thus the fraction field is \(E_A\) as well.
The countable amalgam of copies of \(J\) over \(A\) is torsion-free and maps to \(G_0\) by folding.
The same equality on this amalgam gives filtration agreement by [C417 (2)](Yin_C_A0417_v1.md#conclusions).
For the sign change example the eigenvalue hypothesis holds for all the indicated subgroups by [C1084](Yin_C_A1084_v1.md#statement).

Finally the uniform bound on \(L\) per integral word matrix implies individual determinant class on torsion-free groups, since each matrix only uses finitely many group elements.
By [C1108](Yin_C_A1108_v1.md#statement) failure of complex strong Atiyah on this class would contradict even individual determinant class.
This supplies the division rings.
With the uniform bounds, (9) first gives continuity of every integral nullity on the marked spaces by uniform polynomial approximation in trace.
The class is closed under finite direct products and adjoining infinite cyclic direct factors, so [C449](Yin_C_A0449_v1.md#statement) gives continuity of all complex ranks.

The single-group criteria above use no global strong Atiyah hypothesis.
The global argument uses it to give integer ranks on the marked spaces including the finite amalgams and to identify the rank closures with the division rings.
It makes no assertion that unbounded losses on a sequence produce one infinite loss within the torsion-free class.

## Current assessment

[Selected decision](#decision-reviewed-subgroup-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:37 |
| status | open |
| reason | The subgroup and graph arguments give finite tests under the stated local or uniform hypotheses. The proof awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Subgroup limits, finite prices, single-group criteria, integral tests, rank continuity, uniform support and the conditional descent application. |
| argument | [Argument](#argument) | Amalgam moments, the grid, intertwiner penalties, quantitative estimates, scalar graphs and the compactness arguments. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups, inclusion, matrix regularity and finite index. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Projection lattices, rank closure and the countable amalgam criterion. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Passage from integral to complex rank continuity. |
| dependency | [C460](Yin_C_A0460_v1.md#decision-reviewed-filtration-limits) | Dual test, amalgam formula, marked normal form and torsion-freeness. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed systems for regular expressions. |
| dependency | [C808](Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues) | Descent at finite rational rank under the eigenvalue hypothesis. |
| support | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | General continuity theorem for images of solution spaces, verified directly here for marked groups. |
| support | [C1082](Yin_C_A1082_v1.md#decision-reviewed-support-measurement) | Smallest supporting subgroup of an affiliated operator. |
| dependency | [C1084](Yin_C_A1084_v1.md#decision-reviewed-character-congruences) | Eigenvalue hypothesis for the sign change examples. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Integral matrix dominating the singular counts on a double. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Individual determinant class on torsion-free groups forces integer ranks there. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Both extreme maximizing projections for the twisted penalty. |

### Decision reviewed-subgroup-tests

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:48 |
| status | proved |
| reason | The independent review verifies the finite recovery of the price curve, its three denominator hypotheses and the distinct assumptions in the quantitative and continuity statements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Subgroup limits, finite prices, single-group criteria, integral tests, rank continuity, uniform support and the conditional descent application. |
| argument | [Argument](#argument) | Amalgam moments, the grid, intertwiner penalties, quantitative estimates, scalar graphs and the compactness arguments. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups, inclusion, matrix regularity and finite index. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Projection lattices, rank closure and the countable amalgam criterion. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Passage from integral to complex rank continuity. |
| dependency | [C460](Yin_C_A0460_v1.md#decision-reviewed-filtration-limits) | Dual test, amalgam formula, marked normal form and torsion-freeness. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed systems for regular expressions. |
| dependency | [C808](Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues) | Descent at finite rational rank under the eigenvalue hypothesis. |
| support | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | General continuity theorem for images of solution spaces, verified directly here for marked groups. |
| support | [C1082](Yin_C_A1082_v1.md#decision-reviewed-support-measurement) | Smallest supporting subgroup of an affiliated operator. |
| dependency | [C1084](Yin_C_A1084_v1.md#decision-reviewed-character-congruences) | Eigenvalue hypothesis for the sign change examples. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Integral matrix dominating the singular counts on a double. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Individual determinant class on torsion-free groups forces integer ranks there. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Both extreme maximizing projections for the twisted penalty. |
| review | [R1079](../audits/reviews/Yin_R_A1079_v1.md#finding) | All statements on optimal subgroup projections, marked tests and the applications with their stated rank and continuity hypotheses. |
