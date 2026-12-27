---
author: Yin
---

# Quantitative gains for polynomial row spaces

## Scope

The [initial attempt](../claims/Yin_C_F0693_v1.md#boundary) asked for two separate bounds on the dimensional gains.
The [joint argument](../claims/Yin_C_F0693_v2.md#boundary) instead targets the weighted inequality directly.
This draft considers the stronger bounds with polynomial evaluation, as a possible additional route for varying channel data.

<a id="objective"></a>
## Separate gain and loss estimates

This is an exploratory proof of the two bounds in [equation (5) of the initial argument](../claims/Yin_C_F0693_v1.md#boundary) for a new finite system.
The [counterexample to the second optimization](../audits/reviews/Yin_R_F0697_v1.md#finding) leaves these bounds open for that particular minimizer.
Here two families of determinants act on the same polynomial spaces.
They give different estimates according to the dimension of the observed image.

Fix integers \(l,g\ge1\) and a real \(c>0\) with \(c(l-1)<1\).
For every \(\epsilon>0\) we seek a single finite system of complex linear maps
\[
             D_j:V\longrightarrow H\quad(0\le j\le g),\qquad
             T:V\longrightarrow L
\]
depending only on \(l,g,c,\epsilon\).
Write \(d(J)=\dim\sum_{j=0}^g D_jJ-\dim J\) for \(J\subseteq V\).
The proposed bounds are
\[
 \begin{aligned}
           d(J)&\ge c\dim J &&(J\subseteq\ker T),\\
           d(J)&\ge-\epsilon\dim J &&(J\subseteq V).
 \end{aligned}                                                    \tag{1}
\]
The same system must realize the [intertwining identities](../claims/Yin_C_F0693_v1.md#statement) for all the indicated tuples.
More precisely, put \(E=F=\mathbb C^l,\ S=\mathbb C\), and write \(x=(A_0,\ldots,A_g,b)\) with \(A_j:E\to F,\ b:E\to S\).
For \(X\subseteq E\) abbreviate
\[
            a=\dim X,\qquad m=\dim\sum_j A_jX,\qquad
            \gamma=\dim bX .
\]
Call a tuple admissible if \(m\ge a\) for every \(X\), with strict inequality whenever \(a>0\) and \(\gamma=0\).
The invertible substitution in the original hypotheses gives \(m\ge a\) by restriction to \(X\) tensored with the auxiliary space.
The other condition is exactly cyclicity.

For every admissible \(x\) we seek polynomial maps of \(x\) giving a nonzero triple
\[
       Y:E\to V,\quad Z:F\to H,\quad u:S\to L,\qquad
       D_jY=ZA_j,\quad TY=u b .                                    \tag{2}
\]
For \(\epsilon<1/l\), (1) will force every nonzero solution of (2) to consist of injections.
Joint normalization then gives the prescribed norm in the original statement.
If \(l>1\), no universal gain constant larger than \(1/(l-1)\) is possible with these injections.
Indeed every admissible tuple has \(b\ne0\) by taking \(X=E\).
For \(J=Y\ker b\subseteq\ker T\) the image sum lies in \({\rm ran}\,Z\), so \(\dim J=l-1\) and \(d(J)\le1\).
The argument below approaches this upper bound without deciding attainment.

<a id="determinants"></a>
## Two families of square matrices

Choose positive rational numbers \(\delta_+,\delta_-\) such that
\[
     \delta_+>c,\qquad \delta_\pm(l-1)<1,\qquad
                    (l-1)\delta_-<\epsilon/2 .
\]
For each \(i\in\{+,-\}\) choose positive integers \(s_i,t_i,u_i\) with
\[
                 s_i=(1+\delta_i)t_i,\qquad
                 u_i=l(s_i-t_i).
\]
The sign of \(t_i m+u_i\gamma-s_i a\) is the sign of
\[
                      m-a+\delta_i(l\gamma-a).                      \tag{3}
\]
At an admissible tuple (3) is positive for \(0<a<l\).
For \(\gamma=0\) it is at least \(1-\delta_i a\), and for \(\gamma=1\) it is at least \(\delta_i(l-a)\).
It vanishes at \(a=l\).
Conversely, if \(0<a\) and \(m<a\), then (3) is at most \(-1+\delta_i(l-1)<0\).
If \(m=a>0\) and \(\gamma=0\), it is also negative.
Thus one offending \(X\) gives a negative value for both signs.
Scale each integer triple by a common multiple large enough that every strictly positive \(t_i m+u_i\gamma-s_i a\) exceeds \(a(l-a)\).
Only finitely many dimension triples occur.

For independent scalar parameters \(z_i\) filling matrices \(U_{ij}\) of size \(t_i\times s_i\) and \(W_i\) of size \(u_i\times s_i\), set
\[
   P_i(x,z_i)=
     \begin{bmatrix}\sum_{j=0}^g U_{ij}\otimes A_j\\ W_i\otimes b\end{bmatrix}
     :E^{s_i}\longrightarrow F^{t_i}\oplus S^{u_i},
      \qquad  p_i(x,z_i)=\det P_i(x,z_i).
\]
These matrices are square since \(ls_i=lt_i+u_i\).
A negative value of (3) forces singularity for every \(z_i\) by restricting to \(X^{s_i}\).

Conversely fix an admissible \(x\).
A nonzero tuple of \(s_i\) vectors in \(E\), considered up to common scalar, with component span \(X\) of dimension \(a\), has charts using at most
\[
                         a(l-a)+s_i a-1
\]
parameters.
Indeed choose coordinate projections identifying \(X\) with \(\mathbb C^a\), use the graph matrix to specify \(X\), and normalize one nonzero entry among the projected vectors.
For fixed such \(v\), the equations \(P_i(x,z_i)v=0\) impose \(t_i m+u_i\gamma\) independent linear conditions on \(z_i\).
Each of the first \(t_i\) output vectors ranges independently over \(\sum A_jX\) and each of the last \(u_i\) over \(bX\).
The number of conditions exceeds the parameter count for \(v\), also when \(a=l\) by the projective normalization.

To see explicitly why some \(z_i\) avoids all kernels, stratify these charts by \(a,m,\gamma\) and the choice of a full rank minor in the linear conditions.
Solve for the corresponding parameters by that minor.
If there are \(p\) parameters in \(z_i\), the bad values in each chart lie in the image of \(p\) rational functions of strictly fewer than \(p\) variables.
They satisfy a nontrivial polynomial relation.
Indeed the monomials of degree at most \(k\) in the \(p\) functions, after clearing the \(k\)-th power of a fixed common denominator, have degree \(O(k)\) in fewer variables and hence lie in a space of dimension \(O(k^{p-1})\).
There are \(\binom{k+p}{p}\) monomials.
The product of one nonzero relation per chart is nonzero, proving the assertion.
Consequently \(p_i(x,\cdot)\) is nonzero exactly for admissible \(x\).

Let \(\mathcal H\) denote the complex span of the polynomials
\[
              h(x)=p_+(x,z_+)p_-(x,z_-)                             \tag{4}
\]
for all independent choices of the parameters.
Their common zero set consists precisely of the inadmissible tuples.
Admissible tuples exist, for example \(A_0=I\), \(A_1\) the upper shift, the other \(A_j\) zero and \(b\) the first coordinate.
Equality \(m=a\) then forces invariance under the shift, and the rows \(bA_1^k\) for \(0\le k<l\) exclude a nonzero invariant space in \(\ker b\).

<a id="modules"></a>
## Polynomial rows generated by the determinant products

Write \(\mathcal P\) for the polynomial ring in the entries of \(x\).
Let \(G=GL(E)\times GL(F)\times GL(S)\) act by
\[
       \sigma x=((Q A_j P^{-1})_{j=0}^g,r b P^{-1})
                        \quad\text{for }\sigma=(P,Q,r).
\]
Define characters
\[
       \chi_i(\sigma)=\det(Q)^{t_i}r^{u_i}\det(P)^{-s_i},
                    \qquad \chi=\chi_+\chi_- .
\]
Then \(p_i(\sigma x,z_i)=\chi_i(\sigma)p_i(x,z_i)\) by the row and column transformations of \(P_i\).
For each \(n\ge0\), take scalar polynomials \(f\) and polynomial rows \(q:E\to S,\ w:F\to S\) in the spaces specified by
\[
 \begin{array}{ll}
 B_n:& f(\sigma x)=\chi(\sigma)^n f(x),\\
 M_n:& q(\sigma x)=\chi(\sigma)^n r q(x)P^{-1},\\
 N_n:& w(\sigma x)=\chi(\sigma)^n r w(x)Q^{-1}.
 \end{array}                                                       \tag{5}
\]
Put \(D=l(s_++s_-)\).
Taking \(P=I,\ Q=rI\) shows that the ordinary degrees are \(Dn,Dn+1,Dn\), respectively.
In particular these spaces are finite dimensional, \(\mathcal H\subseteq B_1\), \(b\in M_0\), and \(B=\bigoplus_n B_n\) is an algebra acting on \(M=\bigoplus_n M_n\).
Products of spaces below denote complex spans of products.
We will prove that for some fixed \(n_0\) and all \(n>n_0\),
\[
                     M_n=\mathcal H M_{n-1}
                         =\mathcal H^{n-n_0}M_{n_0}.                 \tag{6}
\]

### Taking coefficients of the prescribed character

Suppose a scalar polynomial in \(B_n\) is expressed with homogeneous polynomial coefficients in a finite list \(f_j\in B_{e_j}\).
The same discussion applies to expressing a row of \(M_n\) in a list \(q_j\in M_{e_j}\).
In either case we may take the coefficients in \(B_{n-e_j}\).
First keep only terms of the required ordinary degree, dropping all \(e_j>n\).

For details, on scalar polynomials use the action \(a(x)\mapsto a(\sigma^{-1}x)\), and on rows use \(q(x)\mapsto r q(\sigma^{-1}x)P^{-1}\).
In these actions the generators transform by \(\chi^{-e_j}\) and the desired element by \(\chi^{-n}\).
Use the full spaces of ordinary homogeneous polynomials of degree \(D(n-e_j)\) for the coefficients and the full homogeneous scalar or row space of the required degree for the target.
The map from the direct sum of the coefficient spaces to the target, given by summing products with the generators, is equivariant when the action on the \(j\)-th coefficient space is \(a(x)\mapsto\chi(\sigma)^{-e_j}a(\sigma^{-1}x)\).
For the product of the three unitary groups these actions preserve inner products.
Indeed the entries of \(x\) carry the usual Hilbert space norm on each matrix space, homogeneous polynomials are symmetric tensors of the dual space, and the character twists have modulus one.
The kernel of the map and its orthogonal complement are invariant under the unitary groups.
The unique preimage in that orthogonal complement therefore transforms by \(\chi^{-n}\) there.
This gives \(a_j(\sigma x)=\chi(\sigma)^{n-e_j}a_j(x)\) for its components.
The identity extends to all of \(G\) by polar decomposition.
Write \(\sigma=k\exp R\) with \(k\) unitary and \(R\) Hermitian in each factor.
For \(k\exp(zR)\) both sides are entire in \(z\) and agree on the imaginary axis, hence agree at \(z=1\).
This proves the coefficient assertion.

### Passing from finite generation to (6)

The polynomial ring \(\mathcal P\) is Noetherian by the [Hilbert basis theorem for finite type algebras over a field](../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs).
Choose finitely many \(f_j\in B_{e_j}\) with \(e_j>0\) generating in \(\mathcal P\) the ideal generated by all positive weights.
The coefficient assertion and induction on \(n\) show that the \(f_j\) generate \(B\) as an algebra, since \(B_0=\mathbb C\).
Likewise the \(\mathcal P\)-submodule generated by all the rows in the \(M_n\) has a finite list of generators among these rows.
Indeed submodules of a finite free module are finitely generated by induction on its rank, projecting to the first coordinate ideal and then using the kernel.
In either finite generation assertion one may expand any chosen generators in the original generating set and retain the finitely many terms used.
The coefficient assertion for rows thus makes \(M\) a finite graded \(B\)-module.

At a common zero \(x\) of \(\mathcal H\) choose a subspace \(X\) giving a negative value in (3) for both signs.
Let \(\sigma(\lambda)\) scale \(X,\sum A_jX,bX\) by \(\lambda\) in the three respective spaces and act as the identity on fixed complements.
Then \(\sigma(\lambda)x\) has a finite limit at zero, since all images of \(X\) are in the indicated scaled spaces.
But \(\chi_i(\sigma(\lambda))=\lambda^{t_i m+u_i\gamma-s_i a}\) has strictly negative exponent.
Equation (5) and boundedness of the polynomials along this curve force \(f_j(x)=0\) for each \(j\).

Thus some positive power \(f_j^{k_j}\) belongs to the ideal generated by \(\mathcal H\) in \(\mathcal P\).
In fact adjoining a scalar variable \(y\) and the equation \(yf_j=1\) to a basis of \(\mathcal H\) gives no complex solution.
By the [weak Nullstellensatz for finite type algebras](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras), a proper ideal would lie in a maximal ideal with residue field finite over \(\mathbb C\), necessarily \(\mathbb C\).
In the resulting identity for the unit, substitute \(y=1/f_j\) and clear denominators, omitting any zero generator.
Applying the coefficient assertion to a basis of \(\mathcal H\) now gives
\[
                     f_j^{k_j}\in\mathcal H B_{k_j e_j-1}.
\]
Every monomial in the generators of weight greater than \(\sum_j (k_j-1)e_j\) contains such a power.
It follows that \(B_n=\mathcal H B_{n-1}\) for all sufficiently large \(n\).
Applying this to the coefficients of the finite homogeneous generators of \(M\) gives (6).

<a id="generic-rank"></a>
## Multiplication on an arbitrary subspace of the dual

A single product (4) must act with large rank on a given subspace.
Identity (6) only guarantees that the images for all products together span \(M_n\).
The following argument gives a uniform estimate for one product, allowed to depend on the subspace.

Replace the successive entries of \(z_+,z_-\) by \(t,t^p,t^{p^2},\ldots\), choosing an integer base \(p\ge2\) larger than every parameter exponent occurring in (4).
Distinct parameter monomials become distinct powers of \(t\).
Denote the product on this curve by \(h(t)\) and its degree in \(t\) by \(d_*\).
Its coefficients span \(\mathcal H\).
Indeed they are exactly the original parameter coefficients up to inserted zeros, so their span contains every product (4).
Conversely interpolation at \(d_*+1\) distinct values expresses every coefficient as a linear combination of products on the curve.
In particular the values \(h(t)\) span \(\mathcal H\).

Fix \(n>n_0\), put \(k=n-n_0\), and take any \(J\subseteq M_n^*\), with complex linear duals throughout.
Let \(h(t)^*:M_n^*\to M_{n-1}^*\) denote the dual of multiplication by \(h(t)\).
Write \(r_J=\max_t\dim h(t)^*J\).
We claim
\[
                        r_J\ge\frac{k}{k+d_*}\dim J .                \tag{7}
\]

Suppose \(w(t)\) is a polynomial with coefficients in \(J\) and degree \(<k\), and \(h(t)^*w(t)=0\) identically.
For each \(q\in M_{n_0}\) consider the scalar polynomial
\[
           w(t)\big(h(y_1)\cdots h(y_k)q\big)
\]
in \(t,y_1,\ldots,y_k\).
Setting any \(y_j=t\) makes it zero, since the remaining product with \(q\) belongs to \(M_{n-1}\).
As a polynomial in \(t\) over \(\mathbb C(y_1,\ldots,y_k)\) it has \(k\) distinct roots and degree \(<k\), hence is zero.
By (6) and the span of the values of \(h\), the vectors inside the parentheses span \(M_n\).
Thus \(w=0\).

It follows that \(w(t)\mapsto h(t)^*w(t)\) is injective on the \(k\dim J\)-dimensional space of these polynomials.
Its image has degree \(<k+d_*\) and can be evaluated injectively at \(k+d_*\) distinct points.
At each point its values have dimension at most \(r_J\), proving (7).
The constant \(d_*\) is independent of \(J\) and \(n\).

<a id="dual"></a>
## Using both determinants on the same spaces

Set \(V=M_n^*,\ H=N_n^*,\ L=B_n^*\), and define the maps by
\[
                 D_j^* w=w A_j,\qquad T^*f=f b .
\]
The right sides belong to \(M_n\) by (5).
For either sign \(i\), let \(i'\) denote the other sign.
For each fixed pair of parameters, multiplication by \(h=p_i p_{i'}\) on \(s_i\) copies of \(M_{n-1}\) factors as
\[
 M_{n-1}^{s_i}
 \xrightarrow{\ \cdot\, p_{i'}{\rm adj}(P_i)\ }
 N_n^{t_i}\oplus B_n^{u_i}
 \xrightarrow{\ \cdot\,P_i\ } M_n^{s_i}.                           \tag{8}
\]
Here tuples of rows are concatenated before right multiplication.
To verify the first arrow, write \(C=I_{s_i}\otimes P\) and \(R=(I_{t_i}\otimes Q)\oplus(r I_{u_i})\) for the action of \(\sigma\) in (5).
Then \(P_i(\sigma x)=R P_i(x)C^{-1}\), with the parameters suppressed, and
\[
       {\rm adj}(P_i(\sigma x))
              =\chi_i(\sigma) C\,{\rm adj}(P_i(x))R^{-1}.
\]
The adjugate identity holds for all matrices by polynomial continuation from invertible matrices.
The input row contributes \(\chi^{n-1}r\) on the left and \(C^{-1}\) on the right, while the other determinant contributes \(\chi_{i'}\).
The resulting row transforms by \(\chi^n r\) on the left and \(R^{-1}\) on the right, which gives the stated two spaces.
The second arrow uses linear combinations of \(D_j^*\) and \(T^*\).
Their composition in (8) is multiplication by \(h\) by the adjugate identity.

For \(J\subseteq V\), write \(e=\dim J,\ a_J=\dim\sum_jD_jJ,\ \tau=\dim TJ\).
The dual of the second arrow maps \(J^{s_i}\) into \((\sum_jD_jJ)^{t_i}\oplus(TJ)^{u_i}\).
The dual of the composition maps it onto \((h^*J)^{s_i}\).
Choose the parameters on the curve attaining \(r_J\) in (7).
Thus
\[
                 s_i r_J\le t_i a_J+u_i\tau .
\]
With \(\zeta=d_* /(k+d_*)\) we obtain simultaneously
\[
          d(J)=a_J-e\ \ge
              \delta_i(e-l\tau)-(1+\delta_i)\zeta e
                             \qquad(i=+,-).                        \tag{9}
\]
Only the rank comparison uses the parameters chosen for \(J\).
All maps \(D_j,T\) are independent of that choice.

Take \(n\) sufficiently large that
\[
            (1+\delta_+)\zeta<\delta_+-c,\qquad
            (l-1)\delta_-+(1+\delta_-)\zeta<\epsilon .
\]
The plus estimate with \(\tau=0\) and the minus estimate with \(\tau\le e\) give (1).

<a id="evaluation"></a>
## Evaluation and the two types of sites

For any admissible tuple define
\[
                (Yy)(q)=q(x)y,\qquad (Zz)(w)=w(x)z,\qquad
                (u\alpha)(f)=f(x)\alpha .
\]
Here \(y\in E,\ z\in F,\ \alpha\in S\).
These maps are polynomial in \(x\) and satisfy (2) by the definitions of the dual maps.
Some product \(h\) in (4) is nonzero at \(x\), and \(h^n\in B_n\), so \(u\ne0\).

For completeness take any nonzero solution of (2) with \(\epsilon<1/l\).
By admissibility applied to \(\ker Y\) and \(A_j\ker Y\subseteq\ker Z\), we have \({\rm rank}\,Z\le{\rm rank}\,Y\).
Applying (1) to \({\rm ran}\,Y\) gives
\[
            {\rm rank}\,Z\ge (1-\epsilon){\rm rank}\,Y
                                     >{\rm rank}\,Y-1 .
\]
Thus the ranks are equal.
If \(u=0\) then \({\rm ran}\,Y\subseteq\ker T\) and the first bound of (1) forces both ranks to vanish.
This contradicts the choice of solution, so \(u\) is injective and \(\ker Y\subseteq\ker b\).
The images of \(\ker Y\) lie in \(\ker Z\) of the same dimension, forcing \(\ker Y=0\) by cyclicity.
Thus both \(Y,Z\) are injective.
With \(K=\bigcap_{j>0}\ker D_j\), equation (2) gives \(Y^{-1}K=\bigcap_{j>0}\ker A_j\).
On every compact family of admissible tuples, the solutions normalized to maximum norm one form a compact set over the family.
The positive least singular values therefore have a positive joint lower bound, including that of \(\pi_{K^\perp}Y\) when the original noise kernel is zero throughout.

To deduce the [projected dimension test](../claims/Yin_C_F0693_v1.md#dual), take \(0<\rho<1/2\) and choose
\[
       0<\epsilon<\min\left(\frac1l,\frac{\rho c}{g(g+2)(1+c)}\right).
\]
A line in \(K\cap\ker D_0\) would have gain \(-1\), and a line in \(K\cap\ker T\) would have gain at most zero.
Thus (1) shows \(D_0\) is injective on \(K\) and \(K\cap\ker T=0\).
For \(E_0\subseteq K^\perp,\ E_1\subseteq\ker T\) let
\[
 \begin{split}
        P_0&=\pi_{(D_0 K)^\perp},\qquad P_1=I,\\
        G_s&=P_s\left(D_0 E_s+\sum_{j>0}D_j(E_0+E_1)\right),\qquad
        d_s=\dim G_s-\dim E_s .
 \end{split}
\]
Put \(W=\sum_{j=0}^gD_j E_0\) and \(K'=(D_0|_K)^{-1}(W\cap D_0K)\).
Then \(\dim K'\le(g+1)\dim E_0\), and adding \(K'\) to \(E_0\) leaves the image sum \(W\) unchanged.
Since \(\dim P_0W=\dim W-\dim K'\) and \(K'\cap E_0=0\), we have
\[
        d_0\ge d(E_0+K')\ge-\epsilon(g+2)\dim E_0 .
\]
The stacked noises are injective on \(E_0\), so their image sum has dimension at least \(\dim E_0/g\).
Together with (1) this gives
\[
   d_1\ge\max\{c\dim E_1,\ \dim E_0/g-\dim E_1\}
           \ge\frac{c}{g(1+c)}\dim E_0 .
\]
It follows that \((1-v)d_0+v d_1>0\) for \(\rho\le v\le1-\rho\) if \(E_0\ne0\).
For \(E_0=0,\ E_1\ne0\), use \(d_0\ge0\) and the first term in the maximum.

<a id="status"></a>
## Scope of verification

This proof draft has had a local self-check only.
The [review of the original proof](../audits/reviews/Yin_R_F0697_v1.md#finding) checks the consequences of the two bounds conditionally.
It does not review the determinant construction, the generation of polynomial rows, the rank estimate (7), or their use together in (8) and (9).
These steps and the resulting finite system need independent review before reliance on this route.

The two algebraic inputs used above have existing source inspections for the indicated scopes, namely Noetherianity of a polynomial ring over a field and the finite residue field extension assertion in the weak Nullstellensatz.
The reduction to one additional variable supplies the power containment used here.
The incidence count and passage to coefficients of the prescribed character were derived above using elementary linear algebra, polynomial dimension counts and the one-variable identity theorem.
No separate theorem on generators of quiver invariants or moduli spaces is assumed.
No new source inspection or priority search for this construction was performed.
The [simultaneous array application](../claims/Yin_C_F0693_v1.md#array) lies beyond this draft, as does the full [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
