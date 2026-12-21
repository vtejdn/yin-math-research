---
author: Yin
---

# Alternating chains of linear forms under a unitary action

For the polynomial approach to [A0001](../tasks/Yin_T_A0001_v1.md#contract), a delegated researcher for Yin on 21 December 2026 UTC studied the first degree where both factors in a scalar zero product could occur.
A zero product of two linear forms puts a whole right column into the alternating tensors.
The trace of a compressed exchange of tensor positions and the trace of its square constrain the two support projections of the first factor.
Testing these supports on smaller projections shortens the possible chains by at least a factor of two.

## Statement

Let \(Q\) be a discrete group with group von Neumann algebra \(M=\mathcal N(Q)\), group trace \(\tau\) and affiliated algebra \(L^0(M)\).
Assume the division closure \(D\) of \(\mathbb C Q\) in \(L^0(M)\) is a division ring, equivalently in the torsion-free case assume [complex strong Atiyah](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
No soficity is assumed.
For a unitary representation \(\rho\) on a complex space \(V\) of positive finite dimension \(r\), use the [twisted polynomial algebra](Yin_C_A0426_v1.md#the-polynomial-ring)
\[
      S_D(V)=\operatorname{Sym}(V)\otimes_{\mathbb C}D,
       \qquad  g v=\rho(g)(v)g \quad(g\in Q,\,v\in V).
\]
The right coefficients move across homogeneous polynomials by the extension of \(g\mapsto\operatorname{Sym}^n\rho(g)\otimes g\) in degree \(n\).
The construction over this \(D\) is justified below.
A linear form will mean a homogeneous element of degree one.

Put \(\Phi=\Phi_V\) for the twist by \(V\).
For a nonzero linear form \(F\), regard its right coefficients as one column.
For a projection \(p\) put \(u_F(p)=\operatorname{rk}(\Phi(p)F)\), using the trace of the range projection summed over matrix coordinates.
Use \(M\) and its finite iterated tracial ultrapowers, with the original \(F\) and coordinatewise twists, and take
\[
 c_F=\inf_{p\ne0}\frac{u_F(p)}{\tau(p)},\qquad
 \delta_F=\sup_p\big(\tau(p)-u_F(p)\big).
\]
Here and below the same free ultrafilter on the positive integers can be used at every step.
The first compares ranks by ratios and the second measures the largest absolute rank loss.

* Suppose \(k\ge 1\) and \(F_1,\ldots,F_k\) are nonzero linear forms and \(F_i F_{i+1}=0\) for all successive pairs.
  Then \(k\le r\) and
  \[
               c_{F_1}\ge\frac{k}{r+1-k}.
  \]
  For \(k\ge2\) one has the stronger restrictions
  \[
    1+\frac4{r-1}\le
       1+\min\big\{(r-1)(1-c_{F_1}),\ (r-c_{F_1})\delta_{F_1}\big\},
    \qquad
    k\le\lfloor r/2\rfloor .                                      \tag{1}
  \]
  In particular there is no pair in dimension at most four, and **there is no triple in dimension five**.
  In dimension five any pair \(FG=0\) of nonzero linear forms satisfies
  \[
       \tfrac12\le c_F\le\tfrac34,\qquad \delta_F\ge\tfrac29 .
  \]
  Moreover, let \(p_n\) be any sequence of nonzero projections in the indicated algebras with \(u_F(p_n)/\tau(p_n)\rightarrow c_F\).
  For \(q_n\) the initial projection of \(\Phi(p_n)F\), one has
  \[
       \limsup_{n\rightarrow\infty}\frac{u_G(q_n)}{\tau(q_n)}
          \le\frac{5c_F-1}{7+c_F}\le\frac{11}{31}.
  \]
  The space of linear right annihilators of \(F\) is exactly \(GD\).
  The linear left annihilators of \(G\) are exactly \(DF\).
  The same numerical bounds hold for the reversed pair \(G^\# F^\#=0\) for the conjugate representation, with reversal defined in (2).

* The bound on chain length extends to a representation with an invariant filtration whose successive quotients act by unitary representations times characters \(\chi:Q\rightarrow\mathbb C^\times\).
  Use the dimension of one successive quotient containing the highest nonzero components of all the forms, as specified below.
  For this extension over \(D\), assume that the requisite twists of \(D\) by the scalar characters are automorphisms and that the action extends to the indicated polynomial algebra.
  For coefficients in \(\mathbb C Q\) neither extension hypothesis is needed.
  Consequently let \(N\lhd L\), \(L/N=Q\) and suppose \(\mathbb C\otimes_{\mathbb Z}N_{\rm ab}\) has such a finite filtration with maximum quotient dimension \(d\).
  For \(I=\ker(\mathbb C L\rightarrow\mathbb C Q)\), any \(x_1,\ldots,x_k\in I\setminus I^2\) with \(k\ge2\) and \(x_i x_{i+1}=0\) satisfy \(k\le\lfloor d/2\rfloor\), and no such pair exists for \(d\le4\).
  This applies also to nonsplit extensions.

The argument leaves open the existence of an isolated linear pair in dimension five, as well as products involving higher degrees and the general domain and generic rank questions of [C430](Yin_C_A0430_v1.md#statement).

## Argument

### Twists and the two supports of a column

Use the summed trace \(\mathrm t=\operatorname{Tr}\otimes\tau\) on matrices and write \(\operatorname{rk}\) for the trace of the range projection.
For a unitary representation \(W\) write \(\Phi_W\) for the twist by \(W\).
Conjugating \(1_W\otimes x\) by the unitary on \(W\bar\otimes\ell^2(Q)\) acting by \(\rho_W(h)\) at \(h\) gives
\[
                        \Phi_W(g)=\rho_W(g)\otimes g.
\]
It gives a normal \(*\)-homomorphism into matrices over \(M\), multiplying traces by \(\dim W\).
Use the same notation on affiliated operators.
Indeed this conjugation preserves spectral projections, polar decompositions and closed sums and products, so it takes affiliated operators to affiliated matrices by their polar and spectral data.
We use the [finite tracial conventions of AP18](../audits/literature/AP18/readme.md#central-spectral-variables).

On \(D\) the entries of \(\Phi_W\) belong to \(D\).
In forming a rational expression, the inverse of each nonzero denominator in \(D\) twists to the inverse of a square matrix over \(D\).
A nontrivial kernel over \(D\) would persist in \(L^0(M)\), so elimination over \(D\) gives that inverse.
The ring \(D\) is closed under the involution since the starting ring is and taking the adjoint preserves invertibility.
Twists of tensor products compose entrywise, with the original positions first.
They commute with the intertwiners of the representations, in particular with symmetrization and antisymmetrization.
These identities on the group pass to the bounded algebra by normality, then to the affiliated algebra by taking a bounded fraction.
For the latter step one can write \(x=(x(1+|x|)^{-1})(1+|x|)\).
The composition and intertwining identities give associativity of the displayed polynomial rule by multiplying three homogeneous factors.

Write \(\Phi=\Phi_V\) and express a linear form \(F\) as its column of \(r\) right coefficients in an orthonormal basis \((e_i)\).
For a second column \(G\) write
\[
         F\otimes_D G=\Phi(F)G\in V^{\otimes 2}\otimes_{\mathbb C}D ,
\]
using entrywise application on the column.
Their polynomial product is its symmetrization.
A chain \(F_1,\ldots,F_k\) of nonzero linear forms with \(F_i F_{i+1}=0\) has a nonzero balanced tensor belonging to \(\bigwedge^k V\otimes_{\mathbb C}D\).
Indeed each column in the iterated product, twisted by the subsequent tensor factors, has a left inverse since a nonzero coefficient is a unit.
Each adjacent exchange acts by minus one, by the pair identity and intertwining.
This is the alternating tensor argument of [C425](Yin_C_A0425_v1.md#alternation-along-an-actual-zero-product).

To reverse sides use the conjugate representation \(\bar V\) with basis \(\bar e_i\).
The conjugate-linear anti-isomorphism \(S_D(V)\rightarrow S_D(\bar V)\) sends \(e_i\) to \(\bar e_i\) and restricts to the involution on \(D\).
Indeed the group relations are respected by applying the inverse group element to the conjugate linear relation.
The relations for arbitrary \(D\) follow by moving a coefficient across the basis, first for sums and products and then for inverses by inverting the same change of basis.
Equivalently, on the linear part use
\[
        F^\#=\Phi_{\bar V}(F)^*v,\qquad
        v=\sum_i e_i\otimes\bar e_i,\qquad
        (\Phi(x)F y)^\#=\Phi_{\bar V}(y^*)F^\# x^*.                  \tag{2}
\]
The last formula follows from \(\Phi_{\bar V}(\Phi(x))v=vx\).
On a basis vector the operation gives its conjugate, so applying it twice gives the identity by (2).
It reverses tensor products by balancing and respects the commutation of the basis vectors, proving the assertion.
Formula (2) also applies to affiliated columns.

For a nonzero linear \(F\) and a projection \(p\in M\), let \(q\) be the initial projection of \(\Phi(p)F\), and set
\[
                    u_F(p)=\tau(q)=\operatorname{rk}(\Phi(p)F).
\]
The rank at \(1\) is one.
Since \(\Phi(p)F=\Phi(p)Fq\), (2) gives \(F^\# p=\Phi_{\bar V}(q)F^\# p\).
The column \(F^\#\) has a left inverse, so \(\tau(p)\le r\tau(q)\).
The same inequality for \(F^\#\) at \(1-q\), with initial projection at most \(1-p\) by (2), gives
\[
       u_F(p)\ge \tau(p)/r,\qquad
       u_F(p)\ge 1-r(1-\tau(p)).                                    \tag{3}
\]

The same reasoning applies in the indicated iterated ultrapowers by the [tracial quotient construction in AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts).
Each twist passes to the tracial quotient because the squared trace Hilbert norms scale by a fixed dimension.
The resulting homomorphisms are normal since traces scale and the trace is faithful.
The constant embedding is normal for the same reason.
Such maps preserve polar and spectral calculus and act on affiliated operators by bounded fractions, preserving ranks up to the trace scaling.
In particular one can keep the earlier affiliated elements under these embeddings.
For clarity, multiplication and addition of bounded fractions are preserved by clearing a common right denominator in the affiliated algebra.
For any finite column of affiliated elements \(x_i\) one may take \(b=(1+\sum_i x_i^*x_i)^{-1/2}\), since \(b\) has full support and each \(x_i b\) is bounded.
For a product \(xy\), first clear \(y,xy\) simultaneously, then write \(x=a c^{-1}\) and further clear \(c^{-1}yb\) on the right, reducing the identity to bounded ones.
The identities with intertwiners continue to hold by the same calculus.

### The exchange of the two positions

For \(P\in M_r(M)\) define the unnormalized partial trace
\[
            T(P)=v^*\Phi_{\bar V}(P)v,\qquad
            \tau(x T(P))=\mathrm t(\Phi(x)P).
\]
In fact if \(P_g\) denotes the matrix of Fourier coefficients at \(g\), then
\[
                        T(P)_g=\operatorname{Tr}(P_g\rho(g)^*).
\]
This follows from the definition of \(v\), first on the group algebra and then by trace Hilbert norm continuity.
It also proves the pairing identity.
The formula using \(v\) is positive and \(T(I_r)=r\).
The pairing and bounds pass to all the ultrapowers.

Take an \(r\)-rowed partial isometry column \(f\) with initial projection \(q\) and range projection \(P\).
For \(J\) exchanging the two copies of \(V\), form the selfadjoint contraction
\[
           A=\Phi(f)^* J \Phi(f)
\]
on the corner of \(\Phi(q)\), of trace \(r\tau(q)\).
Then
\[
           \mathrm t A=\tau(q),\qquad
           \mathrm t(A^2)=\tau(T(P)^2).                             \tag{4}
\]
Indeed the two traces are those of \(J\Phi(P)\) and its square.
The identity coefficient gives the first one since \(\operatorname{Tr}(J(B\otimes I))=\operatorname{Tr}B\).
For the second, the contribution of \(g,g^{-1}\) is
\[
       \operatorname{Tr}\big(J(P_g\otimes\rho(g))
                       J(P_g^*\otimes\rho(g)^*)\big)
           =|\operatorname{Tr}(P_g\rho(g)^*)|^2 .
\]
Summing uses the trace Hilbert inner product.
The two trace identities involve only bounded operations, so they also hold in the ultrapowers.

Suppose now that \(FG=0\) for nonzero linear forms.
Given a nonzero projection \(p\), take \(q\) as in (3) and put \(w=\tau(q)>0\).
Choose any invertible \(a\in pMp\), using the appropriate ambient algebra for \(p\).
Let \(f\) be the polar part of \(\Phi(a)F\), with initial projection \(q\).
Then \(A\) in (4) has eigenvalue \(-1\) on a subspace of dimension at least
\[
                       m=u_G(q).
\]
Indeed \(\Phi(\Phi(a)F)G=\Phi_{V\otimes V}(a)(F\otimes_D G)\) is alternating.
Its image is under the projection \(\Phi(P)\), and its rank is \(m\) because the initial projection of \(\Phi(\Phi(a)F)\) is \(\Phi(q)\).
Here use the affiliated image or the closure of the Hilbert space image.
The isometry \(\Phi(f)^*\) on this range transfers it to the indicated eigenspace.
Since \(\mathrm t A=w>0\), one has \(m<rw\).
Cauchy–Schwarz on the remaining corner, or the same bound using the full eigenspace and monotonicity in its dimension, gives
\[
 \begin{split}
        \frac{\tau(T(P)^2)}{w}
       &\ge\frac1w\left(m+\frac{(w+m)^2}{rw-m}\right)\\
       &=\frac{1+(r+2)m/w}{r-m/w}
          \ \ge\ \frac{1+(r+2)c_G}{r-c_G}                         \tag{5}
 \end{split}
\]
for \(r\ge2\).
In particular with \(p=1\) this lower bound, using \(m=1\), is \(1+4/(r-1)\) after substituting the actual ratio \(m/w=1\).

### Varying the left multiplier

The following two upper estimates match the settings needed in (5).
Keep \(F,p,q,w\) as above, put \(h=\tau(p)\) and let \(P(a)\) be the range projection of \(\Phi(a)F\), for invertible \(a\in pMp\).
These estimates do not require a partner \(G\).
With \(c=c_F\) and \(\delta=\delta_F\), we have
\[
 \begin{split}
   \inf_a \tau(T(P(a))^2)
      &\le c w+r(w-ch),                                             \tag{6}\\
   \inf_a \tau(T(P(a))^2)
      &\le 1+\min\{(r-1)(1-c),(r-c)\delta\}\qquad (p=1).           \tag{7}
 \end{split}
\]

Let \(f_0\) be the polar part of \(\Phi(p)F\).
Then \(P(a)\) is also the range projection of \(\Phi(a)f_0\).
For \(E\le p\) a projection one has \(\operatorname{rk}(\Phi(E)f_0)=u_F(E)\), since the absolute value in the polar decomposition is invertible on its support \(q\) in the affiliated algebra.
For (6) use \(l(t)=ct\), and for (7) use
\[
            l(t)=\max\{ct,\ t-\delta,\ 1-r(1-t)\}.
\]
In each case \(u_F(E)\ge l(\tau E)\) by the definitions and (3).

For every \(\eta>0\) there is a number \(\epsilon\in(0,1)\) such that simultaneously for all these \(E\),
\[
     \tau\mathbf1_{[\epsilon,1]}(f_0^*\Phi(E)f_0)\ \ge\ l(\tau E)-\eta.    \tag{8}
\]
Otherwise use \(\epsilon=1/n\) for \(n\ge2\) and the offending \(E_n\) in one further tracial ultrapower.
The image \(E\) of this sequence is under \(p\).
Every continuous test valued in \([0,1]\) on \([0,1]\) and vanishing near zero has trace on \(f_0^*\Phi(E)f_0\) at most \(l(\tau E)-\eta\) by continuous functional calculus and the ultralimit.
Increasing such tests to the support indicator contradicts the preceding rank bound.
This step is the reason for taking the infimum and supremum over iterated ultrapowers.

Put
\[
      B(a)=\tfrac12\tau\log\big(f_0^*\Phi(a^*a)f_0\big),
       \qquad H=\tfrac12\log(a^*a),
\]
taking logarithms in the \(q\) and \(p\) corners, respectively.
The first argument is bounded below there by \(\|a^{-1}\|^{-2}q\).
Write \(R=\|H\|\), \(C=-\tfrac12\log\epsilon\) and \(x_t=\tau(\mathbf1_{[t,\infty)}(H))\) in the \(p\) corner.
For \(E=\mathbf1_{[t,\infty)}(H)\),
\[
             f_0^*\Phi(a^*a)f_0\ge e^{2t} f_0^*\Phi(E)f_0 .
\]
Thus half the logarithm on the left has spectral mass at least \(l(x_t)-\eta\) at and above \(t-C\).
Indeed the subspace given by the spectral cut in (8) meets the strictly lower spectral space for the left side trivially, so its projection onto the upper space is injective.
Integrating the tail formula for the trace from \(-R-C\) to \(R-C\), with the spectrum bounded below by \(-R\), gives
\[
        B(a)\ge -(R+C)w+\int_{-R}^R l(x_t)\,dt-2\eta R.              \tag{9}
\]
For \(l(t)=ct\) this becomes
\[
        B(a)\ge c\,\tau H-(w-ch+2\eta) R-Cw .                       \tag{10}
\]

For \(p=1\) and the other \(l\), let \(z\) be its right derivative on \((0,1)\).
Then \(c\le z\le r\), \(\int_0^1 z=1\) and
\[
       B_*=\int_0^1 z^2\le
               1+\min\{(r-1)(1-c),(r-c)\delta\}.
\]
Indeed \(z^2\le(r+c)z-rc\).
Also the positive and negative parts of \(z-1\) have equal integrals at most \(\delta\), since \(z\) is nondecreasing and \(t-l(t)\le\delta\).
Integrating \((z-1)^2\) gives the other bound.
Let \(y:(0,1)\rightarrow[-R,R]\) be a decreasing quantile function for the spectral law of \(H\).
For example take \(y(s)=\sup\{t\in[-R,R]: x_t\ge s\}\).
The set where \(y\ge t\) has length \(x_t\) by continuity of \(x_t\) from the left.
Consequently
\[
       -R+\int_{-R}^R l(x_t)\,dt
           =\int_0^1 y(s)z(s)\,ds\ \ge\ -\sqrt{B_*}\,\|H\|_2 ,
\]
using \(\|H\|_2=(\tau H^2)^{1/2}\).
Here (9) yields
\[
        B(a)\ge -\sqrt{B_*}\,\|H\|_2-2\eta R-C .                    \tag{11}
\]

For the upper bounds on \(B\), start at \(a_0=p\) and iterate with fixed step \(\lambda>0\) by
\[
          T_i=T(P(a_i)),\qquad a_{i+1}=e^{-\lambda T_i}a_i .
\]
Each \(T_i\) is supported on \(p\) by the pairing since \(P(a_i)\le\Phi(p)\), satisfies \(0\le T_i\le rp\), and has trace \(w\).
Write \(H_i=\tfrac12\log(a_i^*a_i)\).
We will use
\[
 \begin{split}
       B(a_n)&\le -\lambda\sum_{i<n}\tau(T_i^2)+ n\lambda^2 r^2 w,\\
       \tau H_n&=-n\lambda w,\qquad
       \|H_n\|\le n\lambda r,\qquad
       \|H_n\|_2\le\lambda\sum_{i<n}\|T_i\|_2 .                       \tag{12}
 \end{split}
\]

Here are the trace differentiations.
Along \(a(t)=e^{t Z}a\) with \(Z\) selfadjoint in \(pMp\), put \(X(t)=\Phi(a(t))f_0\).
The range projection is \(P(t)=X(t)(X(t)^*X(t))^{-1}X(t)^*\) with inverse on \(q\).
Since \(X'(t)=\Phi(Z)X(t)\),
\[
 \begin{split}
       B'(a(t))&=\mathrm t(\Phi(Z)P(t)),\\
       \frac{d^2}{dt^2}B(a(t))
           &=2\mathrm t\big(P(t)\Phi(Z)(1-P(t))\Phi(Z)P(t)\big)
                   \le 2\|Z\|^2 w ,
 \end{split}
\]
where the first line denotes the derivative in \(t\).
Indeed for a bounded positive invertible path \(Y(t)\) with norm derivative, the trace derivative of \(\log Y\) is \(\tau(Y^{-1}Y')\), and that of \((\log Y)^2\) is \(2\tau((\log Y)Y^{-1}Y')\).
These formulas follow by expanding around a positive scalar multiple of the corner identity so that the rescaled difference has norm strictly below one locally, differentiating the convergent series, and using cyclicity.
Differentiating \(P(t)\) gives \((1-P(t))\Phi(Z)P(t)+P(t)\Phi(Z)(1-P(t))\).
Use \(Z=-T_i\) and the trace pairing in the first derivative for the first bound of (12).

For \(H(t)=\tfrac12\log(a(t)^*a(t))\) the same formulas give
\[
     \frac{d}{dt}\tau H(t)=\tau Z,\qquad
     \frac{d}{dt}\tau(H(t)^2)=2\tau\big(ZU(t)H(t)U(t)^*\big)
\]
with \(U(t)\) the unitary polar factor of \(a(t)\) in the corner.
Thus \(\|H(t)\|_2\) increases by at most \(t\|Z\|_2\) over an interval of length \(t\ge0\), by Cauchy–Schwarz applied first to the derivative of \((\tau(H(t)^2)+\alpha)^{1/2}\) with \(\alpha>0\).
The operator norm bound follows from the products for \(a_n\) and \(a_n^{-1}\), each of norm at most \(\exp(n\lambda r)\).
This proves (12).

Let \(X_n=n^{-1}\sum_{i<n}\tau(T_i^2)\).
Combining (10) with (12) gives
\[
      X_n\le c w + r(w-ch+2\eta)+\lambda r^2 w+\frac{Cw}{n\lambda}.
\]
Take \(n\rightarrow\infty\) first, then let \(\lambda,\eta\downarrow0\).
The infimum is at most every average, so this gives (6).
In (11), \(\|H_n\|_2\le n\lambda\sqrt{X_n}\) instead gives
\[
      X_n\le \sqrt{B_* X_n}+2r\eta+\lambda r^2+\frac{C}{n\lambda}.
\]
All \(X_n\) are bounded by \(r^2\).
A limit point as \(n\rightarrow\infty\) followed by \(\lambda,\eta\downarrow0\) therefore satisfies \(X\le\sqrt{B_*X}\), whence \(X\le B_*\).
This proves (7).

### Iterating the comparison

For a pair \(FG=0\) choose projections in the definition of \(c_F\) with \(w/h\rightarrow c_F\).
The positive lower bound \(c_F\ge1/r\) of (3) gives \((w-c_F h)/w\rightarrow0\), even if \(w\) tends to zero.
Thus (5) and (6) give the implication
\[
           FG=0\quad\Longrightarrow\quad
           c_F\ \ge\ \frac{1+(r+2)c_G}{r-c_G}.                     \tag{13}
\]
On the full projection, (5) and (7) prove the first inequality of (1).
In particular \(c_F<1\).

Alternation gives \(k\le r\), settling dimension one.
For \(r\ge2\) the function of \(c_G\) in (13) is increasing on \([0,1]\).
Starting from \(1/r\) for the last form, insertion of \(j/(r+1-j)\) gives \((j+1)/(r-j)\).
This proves the claimed lower bound by induction along the chain, with an immediate contradiction if a required lower bound exceeds one.
For \(k\ge2\) the strict inequality \(c_{F_1}<1\) gives \(2k<r+1\).

For a pair, \(c_F\ge 2/(r-1)\) would give \(1+4/(r-1)\le r-2\) by (1), impossible for \(2\le r\le4\).
At \(r=5\), (1) gives \(2\le 1+4(1-c_F)\) and \(1\le(5-c_F)\delta_F\), proving the assertions for \(c_F\) and \(\delta_F\).
For the stated sequence \(p_n\), keeping the actual \(m/w\) in (5) and dividing (6) by \(w\) gives \((1+7s)/(5-s)\le c_F\) for each limit point \(s\) of \(u_G(q_n)/\tau(q_n)\).
Solving for \(s\) and using \(c_F\le3/4\) gives the bound on the upper limit.
If two independent right partners existed, their columns together would have rank two over \(D\) and admit a left inverse.
In the comparison for \(p=1\) their balanced products with \(F\) have joint rank two as well, by injectivity of \(\Phi(F)\).
Consequently one can take \(m=2,w=1\) in the Cauchy–Schwarz step, giving \(\tau(T(P)^2)\ge 2+9/3=5\) for every invertible multiplier.
But (7) bounds the infimum by \(1+4(1-\tfrac12)=3\).
Thus the right partner space has dimension one.
Apply the result to \(G^\# F^\#=0\) for the other side and the reversed numerical tests.

### Filtered actions and group-ring coefficients

Choose a basis adapted to the filtration and identify each diagonal action with \(\chi_i\rho_i\), where \(\rho_i\) is unitary.
The matrices for the action on the degree-one generators are block upper triangular with these diagonal blocks.
The same is true when twisting a coefficient in \(D\) under the stated extension hypotheses.
Indeed on block \(i\) the twist is \(\Phi_{V_i}(\sigma_i(a))\), where \(\sigma_i(g)=\chi_i(g)g\) and \(\Phi_{V_i}\) uses the unitary part.
The formula holds on group coefficients and is preserved by adding, multiplying and inverting because every nonzero \(a\) has invertible diagonal blocks.

If two linear forms have last occupied blocks \(i,j\), the component with a letter in each of these blocks is computed from these two top parts.
When \(i\ne j\), the reversed order cannot occur because the first letter stays in its own block and the twist can only lower the second.
The component is nonzero since a nonzero coefficient on the first input gives an invertible diagonal matrix on the second.
Thus in a chain every form has the same last occupied block.
Write \(B_l\) for the top column of the \(l\)-th form and \(\sigma\) for this block's scalar twist.
For adjacent forms one gets the linear product \(\sigma(B_l) B_{l+1}=0\) in the unitary polynomial algebra on that block.
The scalar twist commutes entrywise with the unitary twist since this is true on group elements, hence also for the rational operations.
Therefore the sequence \(\sigma^{k-l}(B_l)\), \(1\le l\le k\), is a chain for the unitary action, proving the bound.
On \(\mathbb C Q\) these calculations involve only the original group coefficients and the scalar character twists there.

Finally the first-order identification of [C425](Yin_C_A0425_v1.md#alternation-along-an-actual-zero-product) gives precisely this product test on the nonzero classes of the \(x_i\) in \(I/I^2\).
A change of section in the group contributes its constant term to a product of two first-order classes.
This proves the quotient assertion without an assumption of splitting.

## Current assessment

[Selected decision](#decision-reviewed-alternating-chains)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T14:55 |
| status | open |
| reason | The two exchange moments, uniform spectral comparison in iterated ultrapowers and deductions for chains await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers for chains, isolated partners in dimension five and applications to filtered actions and first moments. |
| argument | [Argument](#argument) | Whole proof, including the two trace estimates, scaling over corners, uniform cuts, iteration and the filtered action. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of the division ring criterion to complex strong Atiyah for a torsion-free group. |
| dependency | [AP18, §7.2](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated algebra and bounded spectral and polar data in a finite tracial algebra. |
| dependency | [AP18, §5.4](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Tracial quotient as a finite von Neumann algebra with ultralimit trace. |
| dependency | [C425](Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) | The first-order identification in a nonsplit extension and the alternating tensor test. |
| support | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Twisted polynomial convention, with the unitary action handled directly here. |
| support | [C430](Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Scope and remaining higher-degree rank problem. |

### Decision reviewed-alternating-chains

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:01 |
| status | proved |
| reason | The weighted exchange estimate and logarithmic variation prove the chain bound, including the restrictions on both partners in dimension five. The independent finding supports all cases, including filtered actions and the first-order application. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers for chains, isolated partners in dimension five and applications to filtered actions and first moments. |
| argument | [Argument](#argument) | Whole proof, including the two trace estimates, scaling over corners, uniform cuts, iteration and the filtered action. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of the division ring criterion to complex strong Atiyah for a torsion-free group. |
| dependency | [AP18, §7.2](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated algebra and bounded spectral and polar data in a finite tracial algebra. |
| dependency | [AP18, §5.4](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Tracial quotient as a finite von Neumann algebra with ultralimit trace. |
| dependency | [C425](Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) | The first-order identification in a nonsplit extension and the alternating tensor test. |
| support | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Twisted polynomial convention, with the unitary action handled directly here. |
| support | [C430](Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Scope and remaining higher-degree rank problem. |
| review | [R1060](../audits/reviews/Yin_R_A1060_v1.md#finding) | Entire statement, all arguments, the tracial extensions, both scaling bounds and the uses of every recorded input. |
