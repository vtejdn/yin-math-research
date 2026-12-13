---
author: Yin
---
# Simultaneous algebraic approximation measured over all embeddings

This project deduction for [A0007](../tasks/Yin_T_A0007_v1.md#contract) concerns the arithmetic step in the [coefficient question](../strategies/Yin_S_A0020.md#route).
The application charges a height once over the whole field of definition and adds the logarithmic gains over its embeddings.
This permits a proof using zero-dimensional cycles without extracting a single exceptionally close conjugate.

## Statement

Let \(n\ge1\) and let the coordinates of \(\alpha\in\mathbb C^n\) be algebraically independent over \(\mathbb Q\).
Write \(\|\,\cdot\,\|_\infty\) for the maximum norm and \(\log^+ t=\log\max(1,t)\) for \(t\ge0\).
For every \(K>0\) and every nonzero \(q\in\mathbb Z[x_1,\ldots,x_n]\) there exists \(\beta\in\overline{\mathbb Q}^{\,n}\) with \(q(\beta)\ne0\) such that, writing
\[
 L=\mathbb Q(\beta_1,\ldots,\beta_n),\qquad d=[L:\mathbb Q],\qquad
 I=\{a\in\mathcal O_L:a\beta_i\in\mathcal O_L\text{ for every }i\},
\]
we have
\[
 \sum_{\sigma:L\hookrightarrow\mathbb C}
      \log^+\frac{1}{\|\sigma\beta-\alpha\|_\infty}
 >
 K\left(d+\log[\mathcal O_L:I]
             +\sum_{\sigma:L\hookrightarrow\mathbb C}
                      \log^+\|\sigma\beta\|_\infty\right).
 \tag{1}
\]
Each embedding occurs once, including both members of a nonreal pair.
All logarithms are natural.

## Argument

The proof uses the auxiliary varieties and the descent in [Massold II, arXiv v2, §§4.1–4.2](../literature/pdf/Mas07b.pdf#page=14) and [Massold III, arXiv v1, §4.1](../literature/pdf/Mas07.pdf#page=12) as guides.
We prove the needed arithmetic and distance estimates below with the ordinary coefficient norm and primitive integral Chow forms.
The [source comparison](#source-comparison) specifies what is used from the literature.

Write \(\theta=[1:\alpha]\) and take a unit vector \(v\) representing it.
For projective points \(x,y\) with unit representatives \(u,w\), put
\[
 \Delta(x,y)=\|u\wedge w\|_2,\qquad
 \ell(y)=-\log\Delta(\theta,y).
\]
Here \(\Delta^2=1-|\langle u,w\rangle|^2\), and \(\ell(\theta)=+\infty\).
Except when indicated, constants in \(O(\cdot),\ll,\gg\) depend only on \(n\).
The varieties in the argument are reduced, projective and irreducible over \(\mathbb Q\), with all geometric components retained.
We will minimize a weighted combination of degree and height over varieties with large proximity to \(\theta\).
If a minimizer has positive dimension, an auxiliary form will give either a smaller section of it or a smaller variety containing it, in the chosen ordering.

### Chow forms and norms

Let \(Y\subseteq\mathbb P^n\) have dimension \(m\) and degree \(d_Y\).
Use \(m+1\) rows of \(n+1\) coefficients as linear forms on the homogeneous coordinates.
Let \(F_Y\) be the primitive integral polynomial, unique up to sign, for the condition that the rows have a common zero on \(Y\).
We recall why this works, including when \(Y\) splits over \(\mathbb C\).

The incidence variety of a point on \(Y\) and rows vanishing there is a vector bundle over \(Y\), hence irreducible over \(\mathbb Q\).
Its image in the row space is closed by projectivity of the projection, by [The26b, Tag 01WC](https://stacks.math.columbia.edu/tag/01WC).
Intersecting a positive-dimensional projective variety with a hypersurface of positive degree containing no component gives a nonempty section of pure dimension one less.
Indeed [The26b, Tag 0B2N, Lemmas 33.34.2–3](https://stacks.math.columbia.edu/tag/0B2N) give nonemptiness and the dimension lower bound, using affine charts for the bound on each component.
The upper bound follows from proper containment.
For a rational form, nonvanishing on a \(\mathbb Q\)-irreducible variety excludes vanishing on any of its geometric components, since they are conjugate.
In particular \(m\) general rows \(H=(H_1,\ldots,H_m)\) cut out \(d_Y\) distinct points.
This uses degree in the sense of a general complementary linear section.
Such a section avoids the singular locus by dimension, and on the smooth locus successive general hyperplanes give smooth sections by [The26b, Tag 0FD6](https://stacks.math.columbia.edu/tag/0FD6), since the ambient linear forms generate the line bundle and give an immersion.
Equivalently one can take the general fiber of a general linear projection to \(\mathbb P^m\), as in [Cha89, author version, §I.b, p. 3](../literature/pdf/Cha89.pdf#page=3).

For general \(H\), the fiber of the incidence image in the remaining row \(M\) is therefore a union of hyperplanes.
The image is an irreducible hypersurface over \(\mathbb Q\), giving \(F_Y\).
It is homogeneous in each row by invariance of its zero set under independent scalings.
Over the rational function field in \(H\), its equation in \(M\) is irreducible by primitivity over \(\mathbb Q[H]\) and remains square-free over the algebraic closure in characteristic zero.
Consequently, for the geometric points \(y_j\) of the generic section and any nonzero representatives \(u_j\),
\[
 F_Y(M,H)=a\prod_{j=1}^{d_Y} M(u_j).
 \tag{2}
\]
In particular the degree in each row is \(d_Y\), by symmetry.
The formula also holds for general complex \(H\), by specialization on the open set where the section has \(d_Y\) distinct points.
For \(m=0\) the tuple \(H\) is empty.
The incidence equation determines \(Y\), since a point outside \(Y\) admits \(m+1\) hyperplanes through it with no common zero on \(Y\).
To see this, cut successively through the point avoiding each remaining component until the section is empty.

For a polynomial \(F\) in rows write \(\rho(F)\) for the supremum of its absolute value on the product of Euclidean unit balls and \(\rho_\theta(F)\) for the same supremum with every row annihilating \(v\).
Define
\[
 h_Y=\log\max|\operatorname{coeff}F_Y|,\qquad
 T_Y=d_Y+h_Y,\qquad
 P_Y=\log\rho(F_Y)-\log\rho_\theta(F_Y).
 \tag{3}
\]
We have \(h_Y\ge0\) by integrality.
There are only finitely many \(Y\) with \(T_Y\) bounded, by the coefficient bound and uniqueness of the incidence variety.
Algebraic independence gives \(\theta\notin Y\) for every proper \(Y\), so \(P_Y\) is then finite.
For \(\mathbb P^n\) the Chow form is the determinant, \(T_{\mathbb P^n}=1\) and \(P_{\mathbb P^n}=+\infty\).

We use the following uniform norm comparisons for products of nonzero polynomials \(F_i\) in a bounded number of variables with total degree sum \(b\).
The quantity \(\log\rho(\prod_i F_i)\) differs from \(\sum_i\log\rho(F_i)\) by \(O(b)\).
The same holds for \(\rho_\theta\) when the restrictions are nonzero, using orthonormal coordinates in the row subspace annihilating \(v\).
Also \(\log\rho(F)\) differs from the logarithm of the largest coefficient by \(O(\deg F)\).
For the last comparison use the polydisc of radius \(1/\sqrt{n+1}\) in each row ball, the coefficient bound from the Cauchy integral, and the sum of absolute coefficients for the reverse bound.

For the product comparison, the mean of \(\log|F|\) on the unit coordinate torus is additive on products.
In one variable the mean of \(\log|z-a|\) there is \(\log^+|a|\), by expanding the logarithm for \(|a|<1\) or \(|a|>1\) and taking the limit at \(|a|=1\) using the integrable logarithmic singularity.
Thus each coefficient of a polynomial of degree \(b'\) is bounded by \(2^{b'}\) times the exponential of its mean logarithm, by expanding the product of its linear factors.
Iterate this bound one variable at a time to obtain the corresponding estimate with \(2^{\sum_j\deg_j F}\).
The integrals are finite by the same induction, since a nonzero coefficient polynomial supplies an integrable lower bound for the mean in the last variable and the positive part is bounded.
The reverse bound follows from the sum of the coefficient moduli.
This proves the comparisons, with errors linear in the degree even for long products.

One consequence of incidence that we will use is
\[
 P_Y\ \ge\ \ell(y)-O(d_Y)\qquad(y\in Y(\mathbb C)).
 \tag{4}
\]
Indeed a unit row annihilating \(v\) can be projected to a row annihilating a unit representative of \(y\) with change at most \(\Delta(\theta,y)\).
The projected rows give zero in \(F_Y\).
On the row balls, the derivatives of \(F_Y\) have modulus at most \(\exp(h_Y+O(d_Y))\) by differentiating its monomials.
Applying the norm comparison in (3) gives (4).

### Cutting a variety by an integral form

Suppose \(m\ge1\) and \(g\) is an integral homogeneous form of degree \(e\ge1\) nonzero on \(Y\).
Assume a possibly different complex form \(b\) of that degree agrees with \(g\) on \(Y\) and has Euclidean coefficient norm at most \(\exp B\), where \(B\ge0\).
There are positive integer multiplicities \(a_Z\) on all the \(\mathbb Q\)-irreducible components \(Z\) of \(Y\cap V(g)\) such that
\[
 \sum_Z a_Z d_Z=e d_Y,\qquad
 \sum_Z a_Z T_Z \ll e T_Y+d_Y B.
 \tag{5}
\]
If also \(|b(v)|\le \exp(-U)\), \(U>0\), then
\[
 \sum_Z a_Z P_Z
 \ \ge\ \min(P_Y,U)-O(e T_Y+d_Y B).
 \tag{6}
\]
If \(\ell(y)\le U\) for every \(y\in Y(\mathbb C)\), the minimum in (6) can be replaced by \(P_Y\).

To prove these assertions, use (2) to form
\[
 G(H)=a^e\prod_{j=1}^{d_Y} g(u_j).
 \tag{7}
\]
This expression is independent of the scaling and ordering of the \(u_j\), so it lies in \(\mathbb Q(H)\) by Galois invariance.
It is nonzero, since \(m\) general rows avoid the \((m-1)\)-dimensional section \(Y\cap V(g)\).
For each irreducible element of \(\mathbb Z[H]\), localize at its prime ideal and dominate this discrete valuation ring by a valuation ring in a finite splitting field for (2), using [The26b, Tag 00IA](https://stacks.math.columbia.edu/tag/00IA).
Scale each \(u_j\) to have integral coordinates there with one coordinate a unit.
The product of the linear forms in (2) still has a unit coefficient, since its reduction is a product of nonzero polynomials over a field.
Thus \(a\) is integral there and so is (7).
The dominating valuation ring intersects \(\mathbb Q(H)\) in the original discrete valuation ring, because the inverse of any element outside that ring lies in its maximal ideal.
Unique factorization now gives \(G\in\mathbb Z[H]\).
It has degree \(e d_Y\) in each row by homogeneity in (2).

For any complex \(H\), approach it by general rows, using unit representatives in (2).
The product comparison gives a uniform positive lower bound \(\exp(-O(d_Y))\) for the supremum of \(\prod_j M(u_j)\) over the unit ball in \(M\).
Hence the scalars \(a\) remain bounded along the sequence.
Pass to a convergent subsequence of the scalars and all unit representatives.
Equations (2) and (7) hold in the limit with \(y_j\in Y\cap V(H)\), where \(V(H)\) denotes the common zero set of the rows.
If \(a=0\), every last hyperplane meets \(Y\cap V(H)\), so that intersection has positive dimension and meets \(V(g)\).
If \(a\ne0\), every point of \(Y\cap V(H)\) occurs among the \(y_j\), since the hyperplane of rows through that point is contained in the union of the hyperplanes in (2).
It follows in both cases that \(G(H)=0\) exactly when \(V(H)\) meets \(Y\cap V(g)\).
By the irreducible hypersurface descriptions and primitivity,
\[
 G=\lambda\prod_Z F_Z^{a_Z},\qquad
 0\ne\lambda\in\mathbb Z,\qquad a_Z\ge1 .
 \tag{8}
\]
Comparing degrees gives the first identity in (5).

For unit balls in the rows of \(H\), equation (2) gives
\(\log|a|\le\log\rho(F_Y)+O(d_Y)\).
On unit vectors \(\log|b|\le B+O(e)\).
Using \(g=b\) on the points of the section in (7) and applying the product comparison to (8) gives
\[
 \sum_Z a_Z h_Z\le\log\rho(G)+O(e d_Y)
 \le e h_Y+d_Y B+O(e d_Y).
\]
This proves (5) without a bound on the coefficients of the integral lift \(g\).

Now restrict the rows of \(H\) to annihilate \(v\).
We need only consider \(G(H)\ne0\).
The norm of \(M\mapsto M(u_j)\) on that row subspace is exactly \(\Delta(\theta,y_j)\).
By the product comparison applied to (2), we can take a constant \(C\) such that
\[
 A=\log\rho(F_Y)+C d_Y-\log|a|\ge0,\qquad
 A+\sum_j\ell(y_j)\ge P_Y .
\]
If a factor restricts to zero, the latter sum is infinite and the inequality still holds.
By choosing the phase of \(u_j\) its distance from \(v\) can be made at most \(\sqrt2\,\Delta(\theta,y_j)\).
The derivative bound for \(b\) on the unit ball is \(\exp(B+O(e))\), so
\[
 \log|g(u_j)|=\log|b(u_j)|
 \le B+O(e)-\min(U,\ell(y_j)).
\]
Since \(eA+\sum_j\min(U,\ell(y_j))\ge\min(U,P_Y)\), equation (7) gives
\[
 \log\rho_\theta(G)
 \le e h_Y+d_Y B+O(e d_Y)-\min(U,P_Y).
\]
When every \(\ell(y)\le U\) the same reasoning retains \(P_Y\) in full.
Finally \(\log\rho(G)\ge-O(e d_Y)\) by integrality and the norm comparison.
Subtract the restricted logarithm and use (8) with both product comparisons to obtain (6).

### The number of independent restrictions

Let \(I_Y(t)\) be the rational space of homogeneous degree \(t\) forms vanishing on \(Y\), and \(H_Y(t)\) its codimension in all such forms.
Thus we count restrictions of ambient polynomials.
For a proper \(Y\), let \(\delta_Y\) be the least positive integer for which \(Y\) is an irreducible component of the common zero set of rational forms of degrees at most \(\delta_Y\).
Put \(\delta_{\mathbb P^n}=1\).
We use
\[
 H_Y(t)\le d_Y\binom{t+m}{m},\qquad
 H_Y(t)\gg d_Y t^m\quad(t\ge 2n\delta_Y).
 \tag{9}
\]
The first is the [main theorem of Cha89, author version, p. 2](../literature/pdf/Cha89.pdf#page=2) for the homogeneous prime ideal of \(Y\) over the perfect field \(\mathbb Q\).
It is equidimensional and geometrically reduced, and the dimension in that formula is projective dimension.

The second bound is the isolated-component estimate of [CP99, author version, Corollaire 3, p. 7](../literature/pdf/CP99.pdf#page=7) in the range we need.
For clarity we give a proof that also treats nonreduced intersections of the defining forms.
The case \(Y=\mathbb P^n\) follows by counting monomials.
Otherwise put \(r=n-m>0\), \(\delta=\delta_Y\).
Take \(m\) general complex hyperplanes as above, so that the \(d_Y\) section points in the remaining \(\mathbb P^r\) avoid the other components of the defining equations.
Indeed their intersections with \(Y\) have dimension less than \(m\).
Each section point is therefore isolated among the common zeros of the restricted defining equations.
We can take all the defining equations homogeneous of degree \(\delta\) by using all monomial multiples in that degree.
Take \(r\) linear combinations \(f_1,\ldots,f_r\) of the restricted equations keeping every specified point isolated.
At each step choose a combination nonzero on each positive-dimensional component through a specified point, which is possible by isolation and avoidance of finitely many proper linear subspaces.
Pass to an affine chart containing all these points and dehomogenize.

For these \(r\) equations in \(r\) variables write
\[
 f(X)-f(Z)=B(X,Z)(X-Z),\qquad \deg B_{ij}\le\delta-1 ,
\]
by telescoping the variables one at a time.
Fix a specified point \(p\) and work in the local algebra \(\mathbb C[Z]_{(Z-p)}/(f(Z))\).
It has finite length by isolation.
At any other specified point \(x\), we have \(B(x,Z)(x-Z)=0\) in this algebra.
Multiplying by the adjugate gives \(\det B(x,Z)(x-Z)=0\), so the determinant vanishes because one coordinate of \(x-Z\) is a unit.
At \(p\) the determinant is nonzero in the same algebra, as follows.

Write \(z=Z-p\) in the local polynomial ring, so \(f(Z)=B(p,Z)z\).
Choose \(N\ge1\) and a matrix \(C\) over this ring such that \(C f(Z)=(z_i^N)_i\).
Then
\[
 \det(C B(p,Z))\equiv\prod_i z_i^{N-1}\pmod{(z_i^N)_i}.
 \tag{10}
\]
Indeed both \(C B(p,Z)\) and \(\operatorname{diag}(z_i^{N-1})\) send \(z\) to \((z_i^N)_i\).
Replace their rows one at a time.
Each row difference is a relation on the coordinates \(z_i\), hence a linear combination of \(z_i e_j-z_j e_i\) for the coordinate rows \(e_i\).
For this last fact, clear unit denominators and collect terms contributing to each monomial in the relation, whose coefficients sum to zero.
Let \(R\) consist of the unchanged rows and \(w\) be the cofactor row for the replaced row.
Up to sign \(z_i w_j-z_j w_i\) is the determinant with first column \(Rz\) and remaining columns those of \(R\) other than \(i,j\), by expansion in the first column.
It belongs to \((z_i^N)_i\) because each entry of \(Rz\) does.
This proves (10), including the one-variable case where there is no nonzero relation.
If \(\det B(p,Z)\) belonged to \((f(Z))\), multiplication by \(\det C\) would put its product in \((z_i^N)_i\) by the adjugate identity for \(C\), contradicting (10).

Apply a complex linear functional on the local algebra nonzero on \(\det B(p,Z)\) to the coefficients of \(\det B(X,Z)\) in \(X\).
The result separates \(p\) from all the other specified points and has degree at most \(r(\delta-1)\).
Homogenizing, we obtain independent evaluations at all \(d_Y\) points in every degree at least \(r(\delta-1)\).
For each preceding reduced section \(W\) and its next general hyperplane \(J\), multiplication by the equation of \(J\) is injective on the homogeneous coordinate ring of \(W\).
The quotient maps onto the coordinate ring of \((W\cap J)_{\mathrm{red}}\).
Thus \(H_W(t)-H_W(t-1)\ge H_{(W\cap J)_{\mathrm{red}}}(t)\), with the functions here taken over \(\mathbb C\).
Summing back through the \(m\) sections gives
\[
 H_Y(t)\ge d_Y\binom{t-r(\delta-1)+m}{m}\qquad(t\ge r(\delta-1)),
\]
since extension of scalars preserves the original ranks.
This proves (9).

### A lower bound on the covolume of the equations

Use the Euclidean coefficient space with monomials orthonormal.
Write \(\Lambda_Y(t)\) for the integral forms in \(I_Y(t)\), and let
\[
 A_Y(t)=\log\operatorname{covol}\Lambda_Y(t).
\]
The covolume is measured in the real span and is one in rank zero.
It is at least one since the exterior product of an integral basis has integral coordinates and is nonzero.
The orthogonal projection of all integral forms onto the orthogonal complement of \(I_Y(t)_{\mathbb R}\) is a lattice of rank \(H_Y(t)\) and covolume \(\exp(-A_Y(t))\).
Indeed \(\Lambda_Y(t)\) is primitive in the full integral lattice, so its basis extends to an integral basis, and the volume factors into the volume in the subspace and the projected volume.
Likewise for \(Y\subset Z\) the projection of \(\Lambda_Y(t)\) orthogonally off \(I_Z(t)_{\mathbb R}\) has covolume \(\exp(A_Y(t)-A_Z(t))\) in its span.

We also have \(A_Y(t)\ge A_Y(u)\) for \(0\le u\le t\).
Choose a coordinate \(x_i\) nonzero on \(Y\).
Among the integral equations in degree \(t\), those supported on the monomials divisible by \(x_i^{t-u}\) form exactly the isometric copy \(x_i^{t-u}\Lambda_Y(u)\), by primality.
Extend a basis of this primitive sublattice to a basis of \(\Lambda_Y(t)\).
Project the additional vectors to the complementary monomial coordinates.
Their images are independent and integral, hence have volume at least one.
The volume after projecting orthogonally off the smaller sublattice is at least as large, proving the claim.

We will use the lattice box principle from [VauND, Theorems 3.8–3.9, p. 4](../literature/pdf/VauND.pdf#page=4).
In orthonormal coordinates in the real span of a rank \(s\) lattice of covolume \(V\), a symmetric box with half-lengths \(b_i>0\) contains a nonzero lattice vector when \(\prod_i b_i>V\).
Indeed its half-sized copy has volume greater than \(V\), so two different points are congruent modulo the lattice and their difference works.
In particular there is a nonzero vector of norm at most \(2\sqrt s\,V^{1/s}\) when \(s>0\).

We claim that there are constants \(C_0,C_1,c_1>0\), depending only on \(n\), for which
\[
 A_Y(t)\ \ge\ (c_1 h_Y-C_1 d_Y)t^{m+1}
 \qquad(t\ge C_0\delta_Y).
 \tag{11}
\]
Take \(C_0=8(n+1)\).
We induct on codimension, with \(\mathbb P^n\) immediate since its height is zero.
For proper \(Y\), put \(\delta=\delta_Y\).
We first prove the estimate up to constants at \(t=2\delta\).

**A larger variety with the same equations in one degree.**
We find a \(\mathbb Q\)-irreducible \(W\supsetneq Y\) of dimension \(k>m\) and a nonnegative integer \(u<\delta\) such that
\[
 I_W(u)=I_Y(u),\qquad
 H_W(u)\gg d_W\delta^k,\qquad d_W\delta^{k-m}\ll d_Y ,
 \tag{12}
\]
with \(u\ge C_0\delta_W\) and \(u\gg\delta\) when \(W\ne\mathbb P^n\).
To construct them, take an integer \(R\ge C_0\) fixed in terms of \(n\), and test in order the degrees
\[
 u_j=\left\lfloor \delta/R^{\,n-j}\right\rfloor,\qquad
 0\le j<n-m .
\]
Start with \(\mathbb P^n\).
At step \(j\) keep all irreducible components of the preceding equations containing \(Y\), each of dimension \(n-j\).
If any one of them has the same degree-\(u_j\) equations as \(Y\), take it as \(W\) and put \(u=u_j\).
Otherwise choose one rational form from \(I_Y(u_j)\) nonzero on all of them, again by finite subspace avoidance.
After cutting, the components containing \(Y\) have dimension \(n-j-1\).
Components discarded earlier cannot acquire a subset containing \(Y\).
If we never stopped, \(Y\) would be a component cut out in degrees strictly less than \(\delta\), a contradiction.

For a proper \(W\) obtained at step \(j\ge1\), we have \(u_{j-1}\ge1\), \(\delta_W\le u_{j-1}\) and \(u_j\ge R u_{j-1}\).
Thus (9) gives the second assertion of (12), since \(u_j\gg\delta\).
If \(W=\mathbb P^n\), use \(H_W(u)=\binom{u+n}{n}\) and \(u+1\gg\delta\), allowing \(u=0\).
In all cases \(H_W(u)=H_Y(u)\ll d_Y\delta^m\), proving (12).
By the induction hypothesis for a proper \(W\), equality of the integral lattices in degree \(u\), and monotonicity,
\[
 h_W\ll d_W+\frac{A_Y(2\delta)}{\delta^{k+1}} .
 \tag{13}
\]
This also holds for \(\mathbb P^n\).

**Cutting from \(W\) down to \(Y\).**
For every \(\mathbb Q\)-irreducible \(Z\) with \(Y\subsetneq Z\subseteq W\), some degree-\(\delta\) equation \(f\) of \(Y\) is nonzero on \(Z\), by the defining property of \(\delta\).
Choose a coordinate \(x_i\) nonzero on \(Z\).
Multiplication by \(x_i^{\delta-u}f\) sends degree-\(u\) forms into \(I_Y(2\delta)\) and is injective on the coordinate ring of \(Z\).
Since \(I_W(u)\subseteq I_Z(u)\subseteq I_Y(u)\) with equality at the ends, we obtain
\[
 s=\dim\big(I_Y(2\delta)/I_Z(2\delta)\big)\ \ge\ H_Z(u)=H_W(u)\gg d_W\delta^k .
 \tag{14}
\]
Apply the box principle to the projection of \(\Lambda_Y(2\delta)\) orthogonally off \(I_Z(2\delta)_{\mathbb R}\).
Its logarithmic covolume is at most \(A_Y(2\delta)\).
We get an integral equation \(g\) of \(Y\), nonzero on \(Z\), whose projection \(b\) satisfies
\[
 \log^+\|b\|_2\ll \delta+\frac{A_Y(2\delta)}{d_W\delta^k}.
\]
Here \(s\le\binom{2\delta+n}{n}\) gives \(\log(2\sqrt s)=O(\delta)\).
The forms \(g,b\) agree on \(Z\).

Start at \(Z_0=W\), and at each step take a component \(Z_{i+1}\) of the resulting section of \(Z_i\) containing \(Y\).
Equation (5) with \(e=2\delta\) gives
\[
 d_{Z_i}\le(2\delta)^i d_W,\qquad
 T_{Z_{i+1}}\ll
 \delta T_{Z_i}+d_{Z_i}\frac{A_Y(2\delta)}{d_W\delta^k}.
\]
After \(k-m\) steps \(Z_{k-m}=Y\).
Each additive error has size at most a constant times \(A_Y(2\delta)\delta^{i-k}\) before the \(k-m-i-1\) remaining steps.
Hence (13) and (12) yield
\[
 T_Y\ll \delta^{k-m}T_W+\frac{A_Y(2\delta)}{\delta^{m+1}}
      \ll d_Y+\frac{A_Y(2\delta)}{\delta^{m+1}} .
 \tag{15}
\]
This argument never requires the intermediate \(Z_i\) to be isolated components of the combined equations defining the earlier sections.

**Passing to larger degrees.**
Use the box principle on the projection of all integral forms in degree \(2\delta\) orthogonally off \(I_Y(2\delta)_{\mathbb R}\).
By (15), the upper bound in (9) and the projected covolume, there is a nonzero projected form \(b\) with
\[
 \log\|b\|_2
 \le \log(2\sqrt{H_Y(2\delta)})-\frac{A_Y(2\delta)}{H_Y(2\delta)}
 \le -c\,\delta h_Y/d_Y+C\delta
 \tag{16}
\]
for some \(c,C>0\).
When \(h_Y/d_Y\) is bounded the last inequality follows by enlarging \(C\) and using \(A_Y\ge0\).
For \(t\ge C_0\delta\), put \(l=\lfloor t/(4\delta)\rfloor\) and \(p=t-2\delta l\).
Then \(l\delta\ge t/8\) and \(p\ge t/2\).
Take \(H_Y(p)\) monomials independent modulo \(I_Y(p)\) and multiply them by the \(l\)-th power of an integral lift of \(b\).
The resulting classes are independent by primality and belong to the projected integral lattice in degree \(t\).
Their projections can be computed equally using \(b^l\), since the difference vanishes on \(Y\).
Their norms are at most \(\|b\|_1^l\), by the coefficient \(\ell^1\) product bound.
By (16) and \(\|b\|_1\le\binom{2\delta+n}{n}^{1/2}\|b\|_2\), the logarithms of these norms are at most \(-c' t h_Y/d_Y+C't\) for constants \(c',C'>0\).

Complete these vectors to a real basis with projections of monomials, which have norm at most one.
The volume of this basis is at least the covolume of the projected lattice and at most the product of the norms.
It follows that
\[
 A_Y(t)\ge H_Y(p)(c' t h_Y/d_Y-C't).
\]
Use both bounds of (9) at \(p\) on the positive and negative terms respectively.
This proves (11), with constants uniform over the finitely many codimensions.

### A small value with a nonzero restriction

For any \(X\) of dimension \(k\ge1\) and any sufficiently large \(e\ge C_0\delta_X\), there is an integral form \(g\) of degree \(e\) nonzero on \(X\) whose orthogonal projection \(b\) off \(I_X(e)_{\mathbb R}\) satisfies
\[
 \log\|b\|_2\le C e,\qquad
 |b(v)|\le \exp(-c T_X e^{k+1}).
 \tag{17}
\]
The constants and the lower threshold on \(e\) are uniform.
In fact, write \(s=H_X(e)\), \(N_e=\binom{e+n}{n}\).
The lattice of projections has logarithmic covolume \(-A_X(e)\).
Evaluation at \(v\) is real linear into \(\mathbb C\), with operator norm at most \(\sqrt{N_e}\).
Since \(s\gg d_X e^k\) by (9), we may assume \(s\ge4\).
In orthonormal coordinates in the projected space take the first two axes to span a plane containing the orthogonal complement of the kernel of evaluation.
Use half-lengths
\[
 \frac{\exp(-c T_X e^{k+1})}{2\sqrt{N_e}}
 \quad\text{on those two axes},\qquad
 \exp(M e)\quad\text{on the remaining axes}.
\]
The logarithm of their product plus \(A_X(e)\) is at least
\[
 (s-2)M e - 2c T_X e^{k+1} - 2\log(2\sqrt{N_e})
       +(c_1 h_X-C_1 d_X)e^{k+1}.
\]
Choose \(2c<c_1\) and then \(M\) sufficiently large using \(s-2\gg d_X e^k\).
This makes the expression positive for all sufficiently large \(e\).
The box principle gives a nonzero vector \(b\) with an integral lift \(g\).
The two short axes bound its evaluation, and \(\sqrt s\exp(M e)\) bounds its norm, proving (17).

### Descent to a closed point

Fix a large integer \(D\).
We first describe an auxiliary construction for any proper \(Y\) of dimension \(m\ge1\).
It will give a finite list of varieties \(X_i\supseteq Y\) of the same dimension \(k\ge m\), a degree \(e\ll D\), an integral form \(g\) nonzero on \(Y\), and a form \(b\) agreeing with \(g\) on \(Y\), with
\[
 \log^+\|b\|_2\le C D,\qquad
 |b(v)|\le\exp(-U),\qquad
 U=c_* T_X D^{k+1},
 \tag{18}
\]
where \(X\) is a member of the list minimizing \(T_{X_i}\) and \(c_*>0\) is independent of \(D,Y\).
For \(k=m\) the list consists of \(Y\) alone.

Begin with the list \(\mathbb P^n\).
At step \(j\), starting with \(j=0\), use \(e_j=C_0^j D\) and all the \(\mathbb Q\)-irreducible components of the common zeros of the preceding forms that contain \(Y\).
These components have dimension \(k=n-j\) and, for \(j>0\), satisfy \(\delta_{X_i}\le e_{j-1}\).
Their degree sum is at most \(\prod_{a<j}e_a\) by (5), since at every earlier step we cut each retained component properly.
Thus the number \(s\) of components is polynomially bounded in \(D\), uniformly in \(Y\).
Apply (17) on each component to get pairs \(g_i,b_i\) in the same degree \(e_j\).
Choose integers \(a_i\in\{0,\ldots,s\}\) so that \(g=\sum_i a_i g_i\) is nonzero on every \(X_i\).
Indeed vanishing on a given \(X_i\) is a proper linear condition, because \(g_i\) is nonzero there.
It excludes at most \((s+1)^{s-1}\) tuples in the grid, and there are only \(s\) such conditions.
The form \(b=\sum_i a_i b_i\) agrees with \(g\) on \(Y\), since \(Y\subseteq X_i\) for every \(i\).
The factors at most \(s^2\) in the bounds on the sum cost \(O(\log D)\) in logarithms, which is absorbed in (18), for instance by taking \(c_*=c/2\) in terms of (17).

If \(g\) is nonzero on \(Y\), stop with this list and these two forms.
Otherwise add \(g\) to the equations.
It cuts every retained component properly, so the next list has the asserted dimension and degree bound.
No previously discarded component contains \(Y\).
This process must stop by \(k=m\), proving (18).

We now choose constants for the minimization.
For a proper \(Y\) of positive dimension and the section in (18), equations (5) and (6) give a constant \(C_2\ge1\) with
\[
 \sum_Z a_Z T_Z\le C_2 D T_Y,\qquad
 \sum_Z a_Z P_Z\ge \min(P_Y,U)-C_2 D T_Y .
 \tag{19}
\]
Again the minimum can be replaced by \(P_Y\) if every point on \(Y\) has \(\ell(y)\le U\).
There exists a proper irreducible \(Y\) of dimension \(n-1\) with
\[
 P_Y\ge c_2 T_Y D^n,\qquad T_Y\le C_3 D
 \tag{20}
\]
for some fixed \(c_2,C_3>0\) and all sufficiently large \(D\), with \(Y\) allowed to depend on \(D\).
Indeed use (17) on \(\mathbb P^n\) in degree \(D\), where \(b=g\), and use (5) and (6) with \(P_{\mathbb P^n}=+\infty\).
The proximity sum is at least \(cD^{n+1}-O(D)\) and the total size is \(O(D)\).
Taking a component with at least the weighted average of \(P_Y/T_Y\) gives (20).

For \(0\le m<n\) put \(w_m=(4C_2)^m\), \(b_m=\varepsilon w_m\), with a fixed \(\varepsilon>0\) small enough that
\[
 b_{n-1}<c_2,\qquad b_{n-1}<c_*/2,\qquad b_{n-1} C_3<c_* .
\]
Among all proper \(\mathbb Q\)-irreducible varieties of any dimension \(m\) satisfying
\[
 P_Y\ge b_m T_Y D^{m+1},
 \tag{21}
\]
choose one minimizing \(w_m T_Y D^m\).
Existence follows from (20) and finiteness at bounded \(T_Y\).
We claim \(m=0\).
Otherwise apply (18) and set \(V=b_m T_Y D^{m+1}\).

If \(U\ge V\), or if every point of \(Y\) has \(\ell(y)\le U\), (19) gives
\(\sum a_Z P_Z\ge V-C_2 D T_Y\ge V/2\) for all sufficiently large \(D\), since \(m\ge1\).
The threshold is uniform over \(Y\).
Some component \(Z\) then has
\[
 \frac{P_Z}{T_Z}\ge\frac{b_m D^m}{2C_2}\ge b_{m-1}D^m,\qquad
 w_{m-1} T_Z D^{m-1}\le w_{m-1} C_2 T_Y D^m<w_m T_Y D^m .
\]
This contradicts minimality.

In the remaining case \(U<V\) and there is a point \(y\in Y\) with \(\ell(y)>U\).
We have \(k>m\), since \(X=Y\) if \(k=m\) and \(c_*>b_m\).
To exclude \(X=\mathbb P^n\), compare the minimizer with the hypersurface produced in (20).
Minimality gives
\[
 w_m T_Y D^m\le w_{n-1} C_3 D^n .
\]
Thus \(V\le b_{n-1} C_3 D^{n+1}<c_* D^{n+1}\), whereas (18) for \(X=\mathbb P^n\) would give \(U=c_* D^{n+1}\).
For the proper \(X\), equation (4) and \(Y\subset X\) give
\[
 P_X\ge U-O(d_X)\ge (c_*/2)T_X D^{k+1}\ge b_k T_X D^{k+1}.
\]
But \(U<V\) yields
\[
 w_k T_X D^k<\frac{w_k b_m}{c_*}T_Y D^m
             =\frac{b_k}{c_*}w_m T_Y D^m<w_m T_Y D^m.
\]
This contradicts minimality again.
We have proved the existence for every sufficiently large \(D\) of a closed point \(Y\) over \(\mathbb Q\) with \(P_Y\ge b_0 D T_Y\).

### The affine chart and the denominator ideal

For a closed point with geometric points \(y_j\), equation (2) and the product comparisons give
\[
 P_Y=\sum_{j=1}^{d_Y}\ell(y_j)+O(d_Y).
 \tag{22}
\]
Indeed each factor for a unit representative has full norm one and restricted norm \(\Delta(\theta,y_j)\).
Consequently at least one of the \(y_j\) has \(\ell(y_j)\ge b_0 D-O(1)\).
Since \(q(\alpha)\ne0\), a fixed neighborhood of \(\theta\) is in the chart \(x_0\ne0\) and avoids the zero set of the homogenization of \(q\).
For \(D\) large this applies to that \(y_j=[1:\beta]\).
All points of \(Y\) are its conjugates, so \(d_Y=d=[L:\mathbb Q]\) and their affine coordinates are precisely the \(\sigma\beta\) in (1).

With the notation of (1), the primitive Chow form of \(Y\) is, up to sign,
\[
 [\mathcal O_L:I]\prod_{\sigma:L\hookrightarrow\mathbb C}
      \left(M_0+\sum_{i=1}^n M_i\sigma\beta_i\right).
 \tag{23}
\]
To see this, put \(\beta_0=1\) and \(J=\sum_{i=0}^n\mathcal O_L\beta_i\).
The ring of integers is finite over \(\mathbb Z\) by [The26b, Tag 032L](https://stacks.math.columbia.edu/tag/032L), since \(L/\mathbb Q\) is finite separable.
It is a Noetherian normal domain of dimension one, as every nonzero prime lies over a rational prime and has finite residue field.
Thus its localizations at nonzero primes are discrete valuation rings by [The26b, Tag 034X](https://stacks.math.columbia.edu/tag/034X).
The ideal \(I=\{a\in L:aJ\subseteq\mathcal O_L\}\) satisfies \(I J=\mathcal O_L\), since this holds in each such localization, where \(J\) is principal, and the defining finitely many conditions on \(I\) commute with localization.

In integral bases of \(I\) and \(\mathcal O_L\), multiplication by \(\sum_i M_i\beta_i\) gives a square matrix of integral linear forms from \(I\) to \(\mathcal O_L\).
Its determinant is (23) by factoring out the change of basis for the inclusion and diagonalizing multiplication over \(\mathbb C\) by the embeddings of \(L\).
To see that the determinant is primitive, reduce modulo any prime \(p\) and extend scalars to \(\overline{\mathbb F}_p\).
The images of the individual multiplication maps now generate the target algebra \(\mathcal O_L\otimes_{\mathbb Z}\overline{\mathbb F}_p\) as an ideal, by \(IJ=\mathcal O_L\).
For each maximal ideal the combinations with image contained in it form a proper linear subspace of coefficient tuples.
There are only finitely many such ideals since the algebra is finite dimensional.
Some tuple therefore has image contained in none of them.
This image is an ideal, hence the whole target, and the determinant is nonzero for that tuple since both spaces have dimension \(d\).
This proves primitivity at every \(p\) and establishes (23).

By the norm comparisons applied to (23),
\[
 h_Y=\log[\mathcal O_L:I]
       +\sum_\sigma\log^+\|\sigma\beta\|_\infty+O(d).
 \tag{24}
\]
In particular the expression in parentheses in (1) is at most \(C_4 T_Y\) for some uniform \(C_4\).
For \(z\ne\alpha\) we also have
\[
 \ell([1:z])=\log^+\frac1{\|z-\alpha\|_\infty}+O_{\alpha,n}(1).
\]
In the wedge of \((1,\alpha)\) and \((1,z)\), the minors using the first coordinate give \(z_i-\alpha_i\), and all other minors are bounded by a constant depending on \(\alpha\) times \(\|z-\alpha\|_\infty\).
The product of the two vector norms is comparable to \(1+\|z-\alpha\|_\infty\) with constants depending on \(\alpha,n\).
Combining (22)–(24), the left side of (1) is at least \(b_0 D T_Y-O_{\alpha,n}(d)\).
Taking \(D\) sufficiently large in terms of \(K,\alpha,q,n\) proves (1).

## Source comparison

The bounded search for simultaneous approximation over a common number field led to the projective construction in [Mas07, arXiv:0711.3645v1, Theorem 1.2, p. 2 and Theorem 4.9, p. 21](../literature/pdf/Mas07.pdf#page=2).
The second theorem aims at approximation cycles, which suffice for a sum over embeddings.
In particular [§4.1, pp. 15–24](../literature/pdf/Mas07.pdf#page=15) motivates the use of auxiliary components through a fixed variety and the comparison of sizes in different dimensions.
For the lattice estimate, [Mas07b, arXiv:0711.1667v2, §§4.1–4.2, pp. 14–21](../literature/pdf/Mas07b.pdf#page=14) motivates comparison with a larger variety sharing equations and the use of powers of short restrictions.
The arguments here for (5)–(8), (11), (17) and the minimization use the explicit norms in this proof.
No theorem from either preprint is assumed.

In taking [Mas07, p. 2](../literature/pdf/Mas07.pdf#page=2) literally there is also a metric issue.
The introduction permits any metric inducing the usual topology.
Even on \(\mathbb P^1\) the proposed rate cannot be uniform in that sense, including when its positive constant is allowed to depend on the metric.
Fix a transcendental \(\theta\) and for \(j\ge1\) take \(\eta_j\) to be the minimum chordal distance from \(\theta\) to points of degree and total logarithmic height at most \(j\), using \(1\) for an empty set.
These minima are positive by (23)–(24) and the finiteness of primitive polynomials with bounded degree and coefficients.
The same is true with the usual Euclidean norm on homogeneous coordinates at infinity since replacing the maximum norm by it changes total height by \(O(d)\).
The function \(f(t)=\sum_{j\ge1}j^{-2}\min(1,t/\eta_j)\) is continuous, nondecreasing and subadditive, and vanishes precisely at zero.
Thus \(f\circ\Delta\) is a compatible metric.
At the points counted for \(j\) it gives negative logarithmic distance at most \(2\log j\).
For fixed height parameter and \(j\) proportional to \(D\) in dimension one, this contradicts the asserted quadratic gain for that metric.
This objection does not apply to the chordal metric used above.

One issue with a direct appeal to [Mas07, Lemma 4.3, pp. 13–14](../literature/pdf/Mas07.pdf#page=13) is that the volume computation counts one short real direction for evaluation.
Already for univariate forms at \([1:z]\) with \(z\) nonreal and transcendental, evaluation of real forms has real rank two in every positive degree, by considering the two monomials \(x_0^e,x_0^{e-1}x_1\).
The box in (17) has two short axes to account for both directions.
Only the selected arguments of those preprints were examined, and no conclusion about single-conjugate approximation is needed here.

We accept the cited results of The26b, Cha89 and VauND at the indicated statements and with the hypotheses checked in their applications.
Their proofs have not been independently reviewed here.
The isolated-component estimate is proved directly in (9)–(10), so the proof does not depend on the proof or any correction of CP99.

## Current assessment

[Selected decision](#decision-reviewed-summed-proximity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:46 |
| status | open |
| reason | The argument for the summed proximity inequality awaits independent mathematical review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation for an algebraically independent tuple with a prescribed nonvanishing polynomial and the full denominator ideal. |
| argument | [Argument](#argument) | Chow forms, restrictions and their covolumes, the descent in dimension and size, and conversion to the affine height. |
| dependency | [Cha89](../literature/pdf/Cha89.pdf#page=2) | Upper Hilbert estimate for an equidimensional geometrically reduced homogeneous ideal over the rationals. |
| dependency | [VauND](../literature/pdf/VauND.pdf#page=4) | Theorems 3.8–3.9 for full lattices in their Euclidean spans. |
| dependency | [Projective sections](#chow-forms-and-norms) | The26b, Tags 01WC, 0B2N and 0FD6, on the incidence projection and general linear sections. |
| dependency | [Valuation extension](#cutting-a-variety-by-an-integral-form) | The26b, Tag 00IA, for a valuation ring dominating the indicated localization in a splitting field. |
| dependency | [Ring of integers](#the-affine-chart-and-the-denominator-ideal) | The26b, Tags 032L and 034X, for the number field and local principality of fractional ideals. |
| support | [CP99](../literature/pdf/CP99.pdf#page=7) | Isolated-component Hilbert bound, with a direct proof here. |
| support | [Mas07b](../literature/pdf/Mas07b.pdf#page=14) | Auxiliary varieties and restriction lattices in the second preprint. |
| support | [Mas07](../literature/pdf/Mas07.pdf#page=12) | Projective approximation cycles and the two possible changes of dimension in the third preprint. |

### Decision reviewed-summed-proximity

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:08 |
| status | proved |
| reason | The direct cut estimates, weighted minimum and affine height comparison prove the stated total proximity with two real constraints at a complex evaluation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation for an algebraically independent tuple with a prescribed nonvanishing polynomial and the full denominator ideal. |
| argument | [Argument](#argument) | Chow forms, restrictions and their covolumes, the descent in dimension and size, and conversion to the affine height. |
| dependency | [Cha89](../literature/pdf/Cha89.pdf#page=2) | Upper Hilbert estimate for an equidimensional geometrically reduced homogeneous ideal over the rationals. |
| dependency | [VauND](../literature/pdf/VauND.pdf#page=4) | Theorems 3.8–3.9 for full lattices in their Euclidean spans. |
| dependency | [Projective sections](#chow-forms-and-norms) | The26b, Tags 01WC, 0B2N and 0FD6, on the incidence projection and general linear sections. |
| dependency | [Valuation extension](#cutting-a-variety-by-an-integral-form) | The26b, Tag 00IA, for a valuation ring dominating the indicated localization in a splitting field. |
| dependency | [Ring of integers](#the-affine-chart-and-the-denominator-ideal) | The26b, Tags 032L and 034X, for the number field and local principality of fractional ideals. |
| support | [CP99](../literature/pdf/CP99.pdf#page=7) | Isolated-component Hilbert bound, with a direct proof here. |
| support | [Mas07b](../literature/pdf/Mas07b.pdf#page=14) | Auxiliary varieties and restriction lattices in the second preprint. |
| support | [Mas07](../literature/pdf/Mas07.pdf#page=12) | Projective approximation cycles and the two possible changes of dimension in the third preprint. |
| review | [Independent finding R413](../audits/reviews/Yin_R_A0413_v1.md#finding) | Full argument including the denominator ideal, all embeddings, the external inputs and the metric limitation of the source comparison. |
