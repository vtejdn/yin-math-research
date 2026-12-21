---
author: Yin
---
# An infinite-support sign example with exact finite products and a Laplacian bound

The half-rank sign obstruction of [C1092](Yin_C_A1092_v1.md#consequences-of-least-support) includes a statement about the **algebraic** span of pointwise products.
Even this statement on finite vectors, together with the comparison to a finite Laplacian, can hold on a group whose complex group algebra is a domain.
One parity of the example below has finite support.
The other can have any prescribed finite number of absolutely summable moments.

I developed this project deduction as a delegated researcher for Yin on 21 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) along [S10](../strategies/Yin_S_A0010.md#current-allocation).
The construction isolates a limitation of applying the [optimal rank law](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) and diagonal products without retaining finite support on **both** parities.

## Statement

### A sign pair in a group with no algebraic zero divisors

There exist an infinite finitely generated torsion-free virtually abelian group \(H\) with finite abelianization, a sign character \(\chi:H\rightarrow\{1,-1\}\) and a selfadjoint unitary \(u\in\mathcal N(H)\) such that
\[
             u^\chi=-u,\qquad
             \pi=(1+u)/2,\qquad \pi^\chi=1-\pi,\qquad \tau(\pi)=1/2.
\]
Use left convolution, the group trace \(\tau\) at the identity \(e\), \(a_g=(a\delta_e)(g)\) and \(a^\chi_g=\chi(g)a_g\).
Write \(|g|\) for word length in any fixed finite symmetric generating set.
The support of \(u\) generates \(H\), is not covered by finitely many cyclic cosets, and satisfies
\[
               \sum_g (1+|g|)^\alpha |u_g|^2<\infty
                                      \qquad(0\le\alpha<2).         \tag{1}
\]

The ring \(R=\mathbb C[H]\) is a domain.
Neither \(\pi\ell^2(H)\) nor its orthogonal complement contains a nonzero finitely supported vector.
In fact no nonzero \(a\in R\) satisfies \(u a\in R\).

For every integer \(J\ge1\) one may take
\[
         x=p+q,\qquad p\in R,\qquad q=u p,\qquad
                      \sum_g(1+|g|)^J |x_g|<\infty,                 \tag{2}
\]
where \(p\) is even, positive, central and injective, and \(q\) is odd, selfadjoint, injective and of infinite support.
Then \(x\) is positive, its range closure has projection \(\pi\), and \((x^\chi)^* x=0\).
Both \(p^*p+q^*q\) and \(pp^*+qq^*\) are injective with zero in their spectra.

### Pointwise products and the positive convolutions

For spaces of vectors write \(\odot\) for the complex linear span of their pointwise products, with no closure.
For individual vectors it means just the pointwise product, and a bar denotes coefficientwise conjugation.
With \(A_0=xR\subset\ell^2(H)\),
\[
 \begin{split}
   (A_0\odot\overline{A_0})\cap R
       &=\{f\in R:\textstyle\sum_g\chi(g) f_g=0\}=:I_\chi,\\
      A_0\odot B_0&=R,\qquad
      A_0\odot\overline{A_0}\odot B_0=R
                           \quad(0\ne B_0\subseteq R
                                             \text{ a right ideal}).        \tag{3}
 \end{split}
\]
The first equality already holds using only the products of right translates of \(x,\bar x\) by group elements of opposite parity.
Each such product has finite support.

For any finite symmetric generating set \(F\) of \(H\), put
\[
          \Lambda_\chi=\sum_{s\in F}(s-\chi(s))(s-\chi(s))^* .
\]
For constants \(0<c\le C<\infty\) depending on the example and \(F\),
\[
          c\Lambda_\chi\le (xx^*)\odot\overline{(xx^*)}
                             \le C\Lambda_\chi .                    \tag{4}
\]
These are operator inequalities on \(\ell^2(H)\).
In particular both sides have zero spectral infimum.

For \(m\ge1\) let \(\Phi_m:\mathcal N(H)\rightarrow\mathcal N(H^{2m})\) be the diagonal inclusion \(g\mapsto g^{\otimes 2m}\) with trace adjoint \(T_m\) for the group traces.
Use the projection \(P_m=\pi^{\otimes m}\otimes\bar\pi^{\otimes m}\) and the optimal operator \(Z_m\) of [C1106](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) for \(\Phi_m,P_m\).
For \(\theta=\sup_g|u_g|<1\) one has
\[
 \begin{split}
           4^m T_m(P_m)&=1+\sum_{g\ne e}|u_g|^{2m} g,\\
          \max\{\|4^m T_m(P_m)-1\|,\ \|4^m Z_m-1\|\}
                             &\le\theta^{2m-2}.                     \tag{5}
 \end{split}
\]
At \(m=1\) the first operator \(T_1(P_1)\) has zero spectral infimum.
For \(m\ge2\) both operators are bounded below by \(4^{-m}(1-\theta^{2m-2})\).

## Argument

### A phase with two singular points

Use the group \(P\) of [C776 (6)–(7)](Yin_C_A0776_v1.md#the-fourteen-labels), with generators \(b,c\), sign \(\chi(b)=1,\ \chi(c)=-1\), and translations
\[
                       z=b^2,\qquad w=c^2,\qquad l=(bc)^2 .
\]
They generate the abelian normal subgroup \(T\cong\mathbb Z^3\) of index four.
In the coordinates there, \(l,z,w\) translate by two along axes \(1,2,3\) respectively.
The nontrivial Klein classes \(1,2,3\) fix their own axis and negate the other two.
In particular \(c\) inverts \(z\) and fixes \(w\).
Conjugation on \(z\) in all of \(P\) is raising to the power \(\chi\).

Identify the abelian von Neumann algebra of \(z,w\) with functions on the two-torus using normalized Haar measure.
Write \(z,w\) also for the coordinate functions.
Consider
\[
 \begin{split}
       a&=c(1+\mathrm i z)+(1+\mathrm i z)^*c^{-1}=c\,D(z,w),\\
       D(z,w)&=1+\mathrm i z+w^{-1}(1-\mathrm i z),\qquad
       v=D/|D|.
 \end{split}
\]
The zero set consists of \((1,\mathrm i)\) and \((-1,-\mathrm i)\).
Indeed equality of the two moduli forces \(z=\pm1\), and then \(w\) is determined.
The zeros are simple in the two real variables.
Varying the argument of \(w\) moves the second summand tangentially to its circle, while the difference of the squared moduli of the two summands is \(-4\operatorname{Im} z\), with nonzero derivative in the argument of \(z\).
Thus the polar factor \(u_0=c v\) of the injective selfadjoint \(a\) is a selfadjoint unitary, odd under \(\chi\).

We record its Fourier regularity.
Off the two points the phase is smooth, and its derivatives of order \(j\ge1\) are bounded by \(C_j\rho^{-j}\) near them, with \(\rho\) the distance to the nearer point.
Indeed the real derivative of \(D\) is invertible there, so \(|D|\) is comparable to \(\rho\), and the derivatives of the phase map on the plane are homogeneous of degree \(-j\).
For translation by a distance \(0<h<1/4\) in either angle, the squared \(L^2\) difference of \(v\) is \(O(h^2(1+|\log h|))\).
Use the bound \(2\) for the difference within distance \(2h\), and \(C h/\rho\) outside these disks.
For \(0<\alpha<2\), integrate against \(h^{-1-\alpha}\,dh\).
On frequency \(n\ne0\) in the chosen angle the resulting multiplier on the squared coefficient is
\[
                \int_0^{1/4}|e^{\mathrm i n h}-1|^2
                                    h^{-1-\alpha}\,dh
                   \ \ge\ c_\alpha |n|^\alpha,
\]
by changing variables and keeping \(0<|n|h<1/4\).
The orthonormal Fourier basis and nonnegative summation give (1) for \(u_0\) in \(P\), since a word for \(c z^j w^k\) has length at most \(1+2|j|+2|k|\).
The case \(\alpha=0\) follows from unitarity.

There are distinct integers \(j_1,j_2\) with nonzero coefficients of \(u_0\) at \(c z^{j_1},c z^{j_2}\).
In fact the mean of \(v(z,w)\) over \(w\) is continuous in \(z\) by dominated convergence, since each exceptional fiber has at most one singular point.
It equals zero at \(z=\mathrm i\), where \(v=w^{-1}\), and one at \(z=-\mathrm i\), where \(v=1\).
Thus it cannot be a single Fourier monomial.

### Generating all three translation directions

For real \(\epsilon\) let
\[
               V=\exp(\mathrm i\epsilon(b+b^{-1})),\qquad
               u=V u_0 V^* .
\]
This preserves oddness and selfadjoint unitarity.
For sufficiently small nonzero \(\epsilon\) the two indicated coefficients persist and the component in the Klein class of \(bc\) is nonzero.
For the latter assertion the derivative at zero is \(\mathrm i[b+b^{-1},u_0]\) in that class.
The products \((b+b^{-1})u_0\) and \(u_0(b+b^{-1})\) have first translation coordinate \(1\) and \(-1\), respectively, by [C776 (6)](Yin_C_A0776_v1.md#the-fourteen-labels), and both are nonzero.

Fix such an \(\epsilon\) and let \(H=\langle\operatorname{supp}u\rangle\le P\).
Then \(H\) contains elements \(t,d\) satisfying
\[
                 t=c z^{j_1},\qquad d=z^{j_2-j_1},\qquad
                               u_t u_{td}\ne0 .                     \tag{6}
\]
The two distinct nonidentity Klein classes present in the support generate the full quotient.
A lift in \(H\) of each nonidentity class squares to a nonzero translation on its axis, again by C776.
Hence \(H\cap T\) has finite index in \(T\), so \(H\) has finite index in \(P\).
It is torsion-free and virtually abelian.
Any real homomorphism vanishes on the three translations just found since each is inverted by a lift of another class.
It therefore vanishes on all of \(H\).
Finite generation gives finite abelianization.
As \(u\) has no coefficients off \(H\), it belongs to its von Neumann algebra by the subgroup expectation, as in [C935](Yin_C_A0935_v1.md#coordinate-blocks).

The coefficients of \(V,V^*\) are absolutely summable with every polynomial weight by the exponential series, since the \(k\)-th power has length at most \(k\) and sum of absolute coefficients at most \(2^k\).
This preserves (1) by the triangle inequality for the weighted \(\ell^2\)-norm and \(1+|gh|\le(1+|g|)(1+|h|)\).
The lengths on \(H\) and \(P\) are comparable on \(H\).
Indeed following a word in \(P\) through the finitely many right cosets of \(H\) and inserting representatives expresses an element of \(H\) by at most that many letters from a fixed finite subset of \(H\).

The support of \(u\) has no finite cover by cyclic cosets.
In the four left cosets of \(T\) represent its components by Fourier functions on the three-torus.
Each is bounded and continuous off a finite union of coordinate circles.
Indeed \(u_0\) has this property by construction and the components of \(V,V^*\) are smooth.
Multiplication in these coordinates uses finite sums of products, translation monomials and the sign changes of coordinates.
A cyclic coset in \(P\) splits in these coordinates into finitely many points or affine cyclic subsets of \(\mathbb Z^3\), by intersection with the cosets of \(T\).
The Fourier restriction to an affine cyclic subset gives a continuous function here.
After a monomial shift, average over the annihilator of the cyclic subgroup.
For a nonzero frequency direction this is a finite union of two-dimensional tori, as is seen by completing the primitive direction to an integer basis.
Every translate meets the exceptional circles in a set of zero averaging measure, so continuity follows by dominated convergence.
For a point, the restricted Fourier series is a monomial.
By inclusion and exclusion the same continuity holds for a finite union, since intersections are again of the indicated kinds or empty.
A cover would consequently put \(u\) in \(C_r^*(P)\), by uniform approximation of these continuous functions by trigonometric polynomials.
This contradicts [the scalar projection consequence in C1098](Yin_C_A1098_v1.md#recovering-a-projection-on-cyclic-cosets) applied to \((1+u)/2\) of trace \(1/2\) in the torsion-free amenable group \(P\).

### Smoothing one parity

The sign twist sends \(\pi\) to \(1-\pi\).
The group \(H\) is torsion-free elementary amenable, so its complex group ring is a domain by [KLM88, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001) at the statement scope verified there.
A nonzero \(a\in R\) in either half would have its twist in the opposite half.
Orthogonality to every right translate then gives \((a^\chi)^* a=0\), impossible.
If \(u a\) were finite, then \(a+ua\) and \(a-ua\) would give finite vectors in the two halves, so \(a=0\).

Choose \(k=J+5\) and set
\[
           p=(2-d^2-d^{-2})^k,\qquad q=up,\qquad x=p+q .
\]
Conjugation preserves or inverts \(d\), so \(p\) is central even in \(P\).
It is positive and injective, and its spectrum contains zero by the circle variable \(d\) of infinite order.
The claimed operator properties follow from \(x=2\pi p\) and \(q^*q=qq^*=p^2\).
In particular \(p\) has dense range, and \(q\) cannot be finite.

To verify (2), commute \(p\) through \(V^*\).
The function \(p v\) on the two-torus is \(C^{2k-1}\).
Near each singular point, derivatives of \(p\) of orders \(j<2k\) are \(O(\rho^{2k-j})\) since \(d\) is a nonzero power of \(z\).
The derivative bounds for \(v\) give the same estimate for \(p v\) and its derivatives, extending them by zero at the two points by successive differentiation.
Integration by parts in a coordinate of largest frequency gives Fourier decay \(O((1+|n|)^{1-2k})\) for the two-dimensional frequency \(n\).
This suffices for absolute summability with weight \(J\), preserved by the two factors \(V,V^*\) and the length comparison above.

### Recovering finite products on two cyclic cosets

All products of a vector in \(A_0\) with the conjugate of one in \(A_0\) are absolutely summable and have signed sum zero, since the sign twist exchanges the two orthogonal halves.
Let \(W\) be the span using only right translates of opposite parity.
Each such product is finite.
On each parity one of the two factors uses only the finite part \(p\).

It suffices to show that any function \(f:H\rightarrow\mathbb C\) satisfying
\[
                        \sum_g \chi(g) f(g) a_g=0\qquad (a\in W)     \tag{7}
\]
is constant, since all algebraic functionals on \(R\) have this form.
There is no growth condition on \(f\).
We eliminate it along two cyclic cosets using the pair (6).

Write \(p=\sum_l p_l d^l\) with real \(p_l=p_{-l}\).
For odd \(t\) put \(U_n=u_{t d^n},\ Q_n=q_{t d^n}=\sum_l p_l U_{n-l}\).
For each \(y\in H\) set
\[
                 f_j=f(d^j y),\qquad g_i=f(t d^i y).
\]
Use the translates \(x d^j y,\ x t d^{j+r}y\), conjugating the second vector coefficientwise in the product.
On \(d^{j+l}y\) the product is \(p_l Q_{r-l}\), since \(q\) is selfadjoint.
On \(t d^{j+r-l}y\) it is the same, using \(p_l=p_{-l}\) and conjugation of \(d\) by \(t\).
These lists account for the whole support, and their signs are opposite.
Writing \(E\) for the shift \((Ef)_j=f_{j+1}\), (7) gives
\[
 \begin{split}
       A_r(E)f_\bullet&=B_r(E)g_\bullet\quad(r\in\mathbb Z),\\
       A_r(X)&=\sum_l p_l Q_{r-l}X^l,\qquad
       B_r(X)=\sum_l p_l Q_{r-l}X^{r-l}.                             \tag{8}
 \end{split}
\]

First take the particular \(t\) in (6), so \(U_0,U_1\ne0\).
We claim the two-column minors
\[
                     A_r B_s-A_s B_r,\qquad r,s\in\mathbb Z,
\]
generate the ideal \((X-1)\) of \(\mathbb C[X,X^{-1}]\).
Here the moment
\(\sum_n (1+|n|)|U_n|^2<\infty\) follows from (1), since the translation coordinate of \(t d^n\) grows linearly and each letter changes its size by at most a fixed constant.

For a nonzero complex \(\lambda\), write \(p^\lambda_l=\lambda^l p_l\) and use \(*\) for convolution of sequences in the next display.
Direct expansion gives, for any \(a,b\in\mathbb C\),
\[
 \big(a A_r(\lambda)-b B_r(\lambda)\big)_r
     =p^\lambda * p *\big((a-b\lambda^n)U_n\big)_n.                \tag{9}
\]
If \(|\lambda|=1\), vanishing forces the last sequence to be zero by the Fourier transform on \(\ell^2(\mathbb Z)\), since the nonzero Laurent multiplier has only finitely many circle zeros.
This conclusion still holds for \(|\lambda|\ne1\).
Indeed the kernel of convolution by \(p^\lambda*p\) on arbitrary two-sided sequences consists of sums of polynomials in \(n\) times \(\mu^n\) with \(\mu\in\{1,-1,\lambda,-\lambda\}\).
To see this, the symbol is a Laurent monomial times products of powers of \(X\pm1,\ X\pm\lambda^{-1}\), evaluated at the backward shift.
Split the coprime factors by the polynomial Bézout identity.
For each factor division of the sequence by the corresponding exponential leaves a vanishing finite difference of fixed order, giving a polynomial by successive summation.
If \(|\lambda|>1\), the sequence \((a-b\lambda^n)U_n\) tends to zero at \(-\infty\) and after division by \(\lambda^n\) tends to zero at \(+\infty\).
The first limit kills both polynomials for \(1,-1\) by looking at even and odd indices, and the second kills those for \(\lambda,-\lambda\).
Reverse the two ends when \(|\lambda|<1\).
Thus a nontrivial relation at \(\lambda\) requires \(a=b=b\lambda\) by (6), so is possible only at \(1\).

At \(1\) the two columns agree and are nonzero since their value is convolution of \(U\) with \(p*p\).
If all minors vanished to order at least two there, then
\(A_r'(1)-B_r'(1)=c A_r(1)\) for every \(r\) and some constant \(c\), by differentiating the minor with one fixed nonzero row.
Differentiate (9) at \(a=b=1\) to obtain
\[
                         p*p*\big((n+c)U_n\big)_n=0 .
\]
Thus \((n+c)U_n\) is polynomial on each parity by the same recurrence argument.
Any nonzero such polynomial would contradict the finite first moment, since even a nonzero constant gives a divergent harmonic sum.
Hence \((n+c)U_n=0\) for all \(n\), impossible at \(0,1\).
The minors have only the common root \(1\) in \(\mathbb C^\times\), with minimum order one.
Their ideal is therefore \((X-1)\), since the Laurent polynomial ring is a principal ideal domain.

Elimination in (8) now gives \((E-1) f_\bullet=0\) for every \(y\).
In particular \(f\) is invariant by left multiplication by \(d\).
Return to (8) with **any** \(t\in\operatorname{supp}u\).
Both sequences are constant since \(t\) inverts \(d\), and some \(A_r(1)=B_r(1)\ne0\) by \(U_0\ne0\) and injectivity of convolution by \(p*p\) on square summable sequences.
Consequently \(f(t y)=f(y)\).
The support generates \(H\), proving (7) forces a constant.
This establishes the first equality of (3) and \(W=I_\chi\).

The restrictions of \(A_0\) to every finite set are surjective.
Indeed its closure is \(\pi\ell^2(H)\) and a missing direction on a finite set would give a nonzero finite vector in the other half.
Multiplying by a nonzero \(b\in B_0\) pointwise can therefore give a single site, and joint translations give all of \(R\).
For the triple product use \(W=I_\chi\), whose restrictions are also surjective to finite sets by appending one new site to correct the signed sum.
This completes (3).

### The finite Laplacian

For \(t\in H\) put \(w_t(g)=x_g\overline{x_{gt}}\).
As in [C1092 (9)](Yin_C_A1092_v1.md#from-finite-identities-to-lower-bounds),
\[
             L=(xx^*)\odot\overline{(xx^*)}=\sum_t w_t w_t^* .
\]
The coefficient identity follows by summing \(x_{g h}\overline{x_{g h t}}\overline{x_h} x_{ht}\) over \(h,t\).
All sums converge absolutely, even with
\[
               \sum_t C_t=\sum_{g,t}|g|\, |x_g|\, |x_{gt}|<\infty,
               \qquad C_t=\sum_g |g|\,|w_t(g)| ,
\]
where length now uses \(F\).
The signed sum of each \(w_t\) is zero.
By expanding words into letters and telescoping, for any \(\xi\in\ell^2(H)\),
\[
           \|w_t^*\xi\|\le C_t\langle \xi,\Lambda_\chi\xi\rangle^{1/2}.
\]
Indeed each adjoint word minus its sign is a sum of at most its length many adjoint letter differences multiplied on the left by unitaries and signs.
Squaring and summing proves the upper bound.

For odd \(t\) the vectors \(w_t\) generate \(W\) as a right ideal, since simultaneous right translation reduces any ordered pair of translates to one with first multiplier \(e\).
Thus each \(s-\chi(s)\) for \(s\in F\) is a finite sum of \(w_t\) times elements of \(R\).
Taking adjoints and applying Cauchy–Schwarz bounds the sum of the resulting squared norms by a fixed multiple of \(\sum_t\|w_t^*\xi\|^2\).
This gives (4).
The normalized signed indicators of Følner sets give zero spectral infimum, as in [C1092](Yin_C_A1092_v1.md#from-finite-identities-to-lower-bounds).

### Repeated diagonal products and optimal rank laws

The group trace is preserved by the normal diagonal inclusion, by restriction of the regular representation to the diagonal subgroup on its right cosets.
Its trace adjoint keeps just the diagonal Fourier coefficients and identifies them with coefficients on \(H\).
Thus \(T_m(P_m)\) has coefficients \(|\pi_g|^{2m}\).
Since \(u\) is odd, \(\pi_e=1/2\), and (5) follows for this operator from
\[
                   \sum_{g\ne e}|u_g|^{2m}\le
                         \theta^{2m-2}\sum_{g\ne e}|u_g|^2
                         =\theta^{2m-2}.
\]
The strict bound \(\theta<1\) follows already from (6) and square summability with norm one.
At \(m=1\) the signed sum vanishes since the weights total one and are supported on odd elements.
Absolute summability and signed Følner vectors therefore give zero spectral infimum.

For the optimal law the two normalized group traces have scaling factor one, and the projection has trace \(4^{-m}\).
In [C1106 (2)](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) compare with the identity rescaling and take as convex function the distance from the interval
\[
                  4^{-m}[1-\theta^{2m-2},1+\theta^{2m-2}] .
\]
Its trace at the identity rescaling is zero, so by faithfulness the spectrum of \(Z_m\) lies in the same interval.
This proves (5).

## Scope for the zero-divisor question

The example has a finite even term and an infinite odd term in (2).
It preserves the finite-vector assertion in (3) even before taking the closure of any product space.
The full product space \(A_0\odot\overline{A_0}\) also contains infinite vectors, for example \(|x_g|^2\).
Here \(A_0\) is a right \(R\)-module in \(\ell^2(H)\), and \(A_0\cap R=0\).
In particular (3)–(5) and the qualitative moment condition (1) cannot on their own force a nonzero finite solution.
The result supplies no finite denominator for \(u\), no least-support witness and no counterexample to A0002.
It does not exclude using the finite supports in the [deletion test of C1133](Yin_C_A1133_v1.md#real-weights-after-deleting-a-product).

## Current assessment

[Selected decision](#decision-reviewed-sign-model)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:25 |
| status | open |
| reason | The phase construction, exact product elimination, moment and operator bounds, and the limitation they exhibit await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Group and unitary, moments, finite products and Laplacian, diagonal powers and optimal laws. |
| argument | [Argument](#argument) | Phase zeros and support, conjugation, smoothing, two cyclic cosets, Laurent minors, positivity and rescaling. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | Exact scope of the obstruction to an argument without finite support. |
| dependency | [C776](Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | Promislow group, coordinates, three translations, conjugations and finite index. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Subgroup expectation and its Fourier support action. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Absence of nontrivial scalar projections in the reduced algebra of a torsion-free countable amenable group. |
| dependency | [KLM88, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | The complex group algebra of a torsion-free elementary amenable group is a domain. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Convex trace minimum for the diagonal inclusion with normalized group traces. |
| support | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Critical sign alternative, comparison to finite products, sum of squares and signed Følner vectors. |

### Decision reviewed-sign-model

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:33 |
| status | proved |
| reason | The two parities give the finite products and the spectral bounds even when just one has finite support. The group algebra is a domain and the construction supplies no finite denominator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Group and unitary, moments, finite products and Laplacian, diagonal powers and optimal laws. |
| argument | [Argument](#argument) | Phase zeros and support, conjugation, smoothing, two cyclic cosets, Laurent minors, positivity and rescaling. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | Exact scope of the obstruction to an argument without finite support. |
| dependency | [C776](Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | Promislow group, coordinates, three translations, conjugations and finite index. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Subgroup expectation and its Fourier support action. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Absence of nontrivial scalar projections in the reduced algebra of a torsion-free countable amenable group. |
| dependency | [KLM88, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | The complex group algebra of a torsion-free elementary amenable group is a domain. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Convex trace minimum for the diagonal inclusion with normalized group traces. |
| support | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Critical sign alternative, comparison to finite products, sum of squares and signed Følner vectors. |
| review | [R1088](../audits/reviews/Yin_R_A1088_v1.md#finding) | The construction and estimates, algebraic span on finite vectors, absence of finite denominators and scope. |
