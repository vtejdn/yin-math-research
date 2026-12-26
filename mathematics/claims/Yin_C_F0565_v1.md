---
author: Yin
---

# A product estimate for two by two Schur matrices with varying kernel directions

<a id="statement"></a>
## Two errors on a cube

Use \(m\) positive axes and a coordinate \(x_0\).
The corners have \(x_0=1,\ x_j\in\{0,1\}\) for \(j>0\).
Restriction to a set \(T\) of positive axes sets the other positive variables to zero and keeps the base corner \(e_0\).
Write \(V_d\) for the functions of degree at most \(d\) on such a cube as in the [corner comparison](Yin_C_F0564_v1.md#argument), \(\|\cdot\|_\square\) for the maximum norm on the corners and \(\|\cdot\|_c\) for Euclidean coefficient norm before Boolean reduction of an ordinary polynomial.
For matrices take operator norms at evaluations.
For an order-two matrix \(F\) of homogeneous linear forms put
\[
                       \mathcal W(F)=\sum_{u,v=1}^2 F_{uv}V_2
                                                 \ \subseteq V_3 .
\]
Use independent choices per matrix entry for distance to this subspace.
All coefficients are complex.
Write \(A\lesssim B\) for \(A\le C_m K^{C_m} B\), where \(K\ge1\) bounds the test costs below.
Write \(O_*(B)\) for a quantity of norm \(\lesssim B\).
There is no dependence in the constants on the reciprocal of any singular or angular scale.

Use an order-two matrix \(S\) of degree at most two on the cube, with
\[
    \|S(e_0)\|=a>0,\quad 0<\epsilon\le a,\quad
          \|S\|_\square\le K a,\quad \|\det S\|_\square\le K a\epsilon ,
                         \quad |\det S(e_0)|\le a\epsilon .              \tag{1}
\]
There are absolute integers \(M,L_*\) and a choice using only this base and its scales with the following properties.
Discard at most \(M\) positive axes.
Specify a linear map \(\Lambda\) of rank at most \(L_*\) on the remaining positive variables.
For every subset \(T\) of those remaining axes specify positive bounds
\[
               B_R(T), B_L(T)\lesssim a,\qquad
                              B_R(T)B_L(T)\lesssim a\epsilon .          \tag{2}
\]
The choices can be taken Borel.

For a second matrix and linear homogeneous matrix functions \(F,Y,U,V\) suppose on the original cube
\[
            S'-S=\Delta=YU+VF,\qquad
                        \|\det S'\|_\square\le K a\epsilon .           \tag{3}
\]
Require
\[
                \|\ell(S')\|_\square\le K\|\ell(S)\|_\square            \tag{4}
\]
for every complex linear functional on the four entries, on the whole cube and also on each restriction \(T\) used in the conclusion.
Let \(\|F\|_c+\|Y\|_c\le K\).
Discard at most \(M\) further positive axes for this comparison.
On every \(T\) avoiding both deletions use the next two tests as hypotheses.

* On the positive variables of \(T\) with \(x_0=0,\ \Lambda x_+=0\), the map \((F,Y)\) has a right inverse of norm at most \(K\).
* After removal of any one positive axis of \(T\), there are two disjoint subsets of the others on each of which \((F,Y)\) has a right inverse of norm at most \(K\), using positive variables alone.

Then on this restriction
\[
           \operatorname{dist}_\square(U\operatorname{adj} S,\mathcal W(F))
                                                  \lesssim a B_R(T).    \tag{5}
\]
For a comparison with base \(S^{\mathsf T}\), and its own four linear forms meeting the same conditions, use \(a B_L(T)\) instead, with the **same first deletion, map and pair of bounds**.
The second deletion can depend on the comparison and orientation.
Further restriction on the left of (5) keeps the numerical bound from \(T\), since restriction takes \(\mathcal W(F)\) into the corresponding smaller product space.

In the [two-star identity](Yin_C_F0564_v1.md#ordered) one can use \(F=F_{s,i},Y=G_{t,i},U=u f_s\).
For the transposed change one uses the identity in the opposite order and transposes, with \(F=G_{s,i}^{\mathsf T},Y=F_{t,i}^{\mathsf T},U=v^{\mathsf T}g_s^{\mathsf T}\) up to sign.
The estimate uses the original adjugate on the actual corners even when the proof interpolates other matrices away from the corners.
This is a deterministic statement for the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## One quadratic with few linear arguments

Use the symmetric bilinear pairing \([B,C]=\operatorname{Tr}((\operatorname{adj}B)C)\) on two by two matrices.
It is nondegenerate, with \([B,B]=2\det B\).
By unitary changes on both sides put \(S(e_0)=\operatorname{diag}(a,\nu)\), \(|\nu|\le\epsilon\).
Apply these changes to \(S'\) as well, absorbing the left change in \(Y,V\) and the right change in \(U,F\).
This preserves the right inverse tests and \(\mathcal W(F)\), and transforms \(U\operatorname{adj} S\) by a unit scalar and a unitary on the right, by the formula for adjugates of products.
For the transpose use the interchanged transposed changes.

We construct, after bounded deletions, a homogeneous quadratic \(L_0(x)\) in \(x_0\) and a bounded number of linear forms \(\Lambda x_+\).
It keeps \(L_0(e_0)=S(e_0)\).
Each ordinary coefficient is a bounded linear combination of the initial multilinear coefficient matrices of \(S\).
With \(R=S-L_0\) on retained corners we require
\[
                    |[R(x),Z]|\lesssim a\epsilon
       \quad\text{for every original coefficient matrix }Z.            \tag{6}
\]
All counts of discarded axes and forms in this construction are bounded independently of \(m\).

In the multilinear representative of \(S\) write \(Z_0,Z_i,Z_{ij}=Z_{ji}\) for the constant, single and mixed coefficients.
We approximate scalar tables on distinct remaining indices \(c,d\) by bounded numbers of products \(v_c w_d\).
When choosing a basis of a finite list use maximum volume among the bases of its actual span.
Every list member has coordinates of modulus at most one by replacing one column at a time.
The empty basis poses no restriction.

First choose such a basis of the mixed matrices and discard its at most eight axes.
For each selected pair \(i,j\), fourth differences of the determinant bound at the origin give
\[
       [Z_{ij},Z_{cd}]=-[Z_{ic},Z_{jd}]-[Z_{id},Z_{jc}]
                                                +O_*(a\epsilon).       \tag{7}
\]
The right side before the error is a sum of products by expanding the fixed pairing.
This gives such tables for every original mixed matrix by bounded linear combinations with common factors in \(c,d\).
Choose a basis of the single matrices, discarding at most four further axes.
For any selected \(i\), third differences similarly give
\[
 [Z_i,Z_{cd}]=-[Z_c,Z_{id}]-[Z_d,Z_{ic}]-[Z_{ic},Z_{id}]
                   -[Z_{cd},Z_{ic}+Z_{id}]+O_*(a\epsilon).
\]
Use (7) for the last pairing, with coordinates of \(Z_{ic},Z_{id}\) on the mixed basis depending only on \(c\) and on \(d\), respectively.
This supplies tables for every original single matrix.
It remains to treat
\[
        [Z_0,Z_{cd}]=-[Z_c,Z_d]-[Z_c+Z_d,Z_{cd}]
                       -\det Z_{cd}+O_*(a\epsilon).                   \tag{8}
\]

Here is the interpolation used twice.
Collect all the single-index factors of a bounded collection of tables into one vector \(v_c\).
Choose two disjoint maximum-volume bases of its values successively, on the remaining indices after each removal.
After removing their index sets \(I,J\), represent each remaining \(v_c\) on the first basis and \(v_d\) on the second, with coefficients \(\lambda_{ci},\mu_{dj}\) of modulus at most one.
Every such product table at \(c,d\) is reproduced exactly by summing its entries at \(i,j\) with coefficients \(\lambda_{ci}\mu_{dj}\).
The basis pairs use distinct indices.
Apply this first to the tables in (7) and form
\[
                     H_{cd}=\sum_{i\in I,j\in J}
                                   \lambda_{ci}\mu_{dj}Z_{ij}.
\]
It follows that \([Z,Z_{cd}-H_{cd}]=O_*(a\epsilon)\) for every original mixed coefficient \(Z\), hence also for \(Z=H_{cd}\).
Taking \(Z=Z_{cd}+H_{cd}\) gives \(\det Z_{cd}=\det H_{cd}+O_*(a\epsilon)\).
The latter determinant is a sum of products.
The middle term on the right of (8) uses the single basis coordinates and the third-difference tables.
Thus (8) also has such an approximation.

Apply the same interpolation again to the collective tables for the mixed and single bases and \(Z_0\).
Use the resulting bounded combinations of \(Z_{ij}\), symmetrizing the order, as mixed coefficients \(H'_{cd}\) and extend the same product formulas also to \(c=d\).
The homogeneous quadratic
\[
 L_0=x_0^2 Z_0+\sum_c x_0x_c (Z_c-H'_{cc}/2)
                        +\tfrac12\sum_{c,d} x_c x_d H'_{cd}
\]
has the asserted bounded number of linear arguments by the product representations and the four scalar linear forms in its middle term.
On corners its constant and single differences are unchanged.
The final interpolation gives (6) by summing the mixed coefficient errors.
All coefficient choices use finite rank tests and maximum volumes with fixed tie rules.
Transposing this same completion and using the same arguments gives (6) for the transpose.

<a id="extension"></a>
## Two determinant bounds on a linear space

Every \(R(x)\) is a bounded combination of original coefficient matrices.
Consequently
\[
      [R(x),R(y)],\quad [R(x),S(y)],\quad
                    [R(x),L_0(z)]=O_*(a\epsilon)                       \tag{9}
\]
for retained corners \(x,y\), and in coefficient norm in the free variables \(z\) in the last expression.
For fixed \(R(x)\), (6) bounds \([R(x),S(y)]\) also on the original cube, so (4) there gives
\[
                          [R(x),S'(y)]=O_*(a\epsilon).
\]
Thus on the retained corners
\[
                      \det L_0,\quad\det(L_0+\Delta)=O_*(a\epsilon) .    \tag{10}
\]
Only the same base completion has been used, by subtracting \(R(x)\) from both matrices.

For a homogeneous polynomial \(P\) of fixed degree \(D\) in \(x_0\) and \(l\) linear forms on the positive coordinates, a bound \(\zeta\) on all corners gives a coefficient bound \(C_m\zeta\) after at most \(l D(D+1)/2\) more positive axes are set to zero.
Indeed use \(D\) successive disjoint maximum-volume column bases of the linear forms.
Distinct differences of order \(D\) bound the top polar form on one column from each basis, up to fixed factors.
Every repeated argument from surviving columns can be expanded on these separate bases with bounded coefficients.
If a basis is empty the corresponding remaining top part vanishes.
This bounds the top positive degree.
Subtract it on the surviving coordinates and divide by \(x_0\), preserving the corner bound up to a fixed factor.
Induct on \(D\), including the constant case.

Use this assertion on \(\det L_0\) in the first deletion.
In the second deletion apply it to \(\det(L_0+\Delta)\), which introduces only the sixteen further scalar forms in \(Y,U,V,F\), with their constant directions absorbed by \(x_0\).
It follows that (10) holds in coefficient norms on every further restriction.
The stated absolute bounds \(L_*,M\) can be taken as the upper counts from these finitely many constructions.

<a id="scales"></a>
## Separate scales and the remainder

On a restriction \(T\) avoiding the first deletion let
\[
  p=\|(L_0)_{12}\|_c,\qquad q=\|(L_0)_{21}\|_c,\qquad
  b=\max(\epsilon,p,\|R_{12}\|_\square),\qquad
  c=\max(\epsilon,q,\|R_{21}\|_\square).
\]
Here \(b,c\lesssim a\) by bounded combinations and the finite multilinear differences.
We claim
\[
 \begin{split}
        &\|(L_0)_{22}\|_c\lesssim\epsilon+pq/a,\qquad
                     \|R_{22}\|_\square\lesssim\epsilon,\\
        &bc\lesssim a\epsilon+pq .                                    \tag{11}
 \end{split}
\]
For the first inequality use the coefficient bound on \(\det L_0\), the \(x_0^2\) coefficient \(a\) of \((L_0)_{11}\), and the fact that the coefficient norm of a polynomial product bounds below a constant times the product of those norms in fixed dimensions and degrees.
The latter follows by compactness on the two unit spheres and absence of zero divisors.
For the second use (6) at \(Z_0\), with \(|\nu|\le\epsilon\).

Write \(r,s\) for the off-diagonal entries of one remainder value.
We have \(|rs|\lesssim a\epsilon\) by (9) with this same value and the bound on entry 22.
For another value \(r',s'\) we have \(|rs'+r's|\lesssim a\epsilon\).
The product of the two terms is \(O_*((a\epsilon)^2)\), so each separately is \(O_*(a\epsilon)\), by the quadratic formula or the triangle inequality.
Likewise the last test in (9) gives
\[
            \|r(L_0)_{21}+s(L_0)_{12}\|_c\lesssim a\epsilon+pq .
\]
The product of the two individual norms is \(\lesssim a\epsilon\,pq\), hence each is \(\lesssim a\epsilon+pq\) by the reverse triangle inequality.
This proves the last assertion of (11) by expanding the maxima.

For each \(T\) the following is a choice in (2), whether or not a comparison is in use,
\[
   \rho=\min\left(1,\sqrt{\frac{a\epsilon}{bc}}\right),\qquad
                      B_R=b\rho,\qquad B_L=c\rho .                    \tag{12}
\]
These choices already satisfy (2).
It remains to show (5).
Assume henceforth both deletions have been avoided and the two linear tests hold on \(T\).

<a id="control"></a>
## Controlling differences before using determinants

We will use the following observation on the remaining homogeneous variables.
For any scalar entry \(H\) of \(\Delta\), also after any fixed scalar multiplications of its rows and columns, one has
\[
                              \|H\|_c\lesssim\|H\|_\square .           \tag{13}
\]
Indeed the mixed positive coefficients are bounded by four times the corner norm by second differences.
For a positive axis \(e_j\), use the two disjoint sections in the second test to find \(v,w\) of disjoint supports away from \(j\) with \((F,Y)\) values equal to those of \(e_j\), of norms at most \(K^2\) up to a fixed factor.
The polarization of \(H\) on \(e_j-v,e_j-w\) is zero, since the quadratic vanishes on the common linear kernel.
In this expansion the only diagonal contribution is the \(j\)-th diagonal, so that coefficient is controlled too.
First differences then give the \(x_0 x_j\) bounds, and the base value gives the coefficient at \(x_0^2\).

Let \(Q\) be the orthogonal projection onto \(\ker F\) in the variable space.
When \(\|\Delta e_i\|_c\lesssim A_i\) for \(i=1,2\), we have
\[
                       \|U(Qx)e_i\|\lesssim A_i\qquad(\|x\|\le1).
\]
In fact choose \(w\) mapping to \((0,I_2)\) under the first test.
Evaluate \(\Delta\) there to obtain \(U(w)\), and polarize against \(Qx\).
The only other term besides \(U(Qx)e_i\) is \(Y(Qx)U(w)e_i\), and all argument costs are bounded by powers of \(K\).
On corners we can replace \(U(x)\) by \(U(Qx)\) in (5), since \(U(x)-U(Qx)\) factors through \(F(x)\) and the entries of \(\operatorname{adj} S\) have Boolean degree at most two.

By (4), (11), (13) and \(b,c\lesssim a\), we may take \(A_1=a,\ A_2=b\).
The first row of the adjugate on the corners has norm \(\lesssim b\) and its second row has norm \(\lesssim a\).
This gives a bound \(\lesssim ab\) in (5).
It suffices whenever \(\rho^{-1}\) is bounded by an indicated fixed power of \(K\) times a fixed constant.
The transpose has \(b,c\) interchanged.

<a id="normalization"></a>
## Three tests on a linear space

Put \(\lambda=a\epsilon/(bc)\).
In what follows take \(\lambda\) sufficiently small compared with a fixed reciprocal power of \(K\), with constants depending on \(m\).
Every smallness request below has this form, so the preceding estimate covers the complementary case.
By (11) we have \(p\gtrsim b,\ q\gtrsim c\), where \(\gtrsim\) reverses \(\lesssim\).
Use the scaling
\[
   D=\operatorname{diag}(1,a/c),\qquad E=\operatorname{diag}(1,a/b),
       \qquad L=D L_0 E/a,\qquad R'=D R E/a,\qquad
               H=D\Delta E/a,\qquad U'=U E/a .                       \tag{14}
\]
By (11), \(L\) is bounded in coefficient norm by \(O_*(1)\), and both of its off-diagonal entries have coefficient norms \(\gtrsim1\).
The normalized original \(D S E/a\) is bounded on corners by (11), and so is \(D S'E/a\) by (4).
Thus \(\|H\|_c\lesssim1\) by (13).
Equations (9) and (10) imply
\[
 \begin{split}
      &\|\det L\|_c+\|\det(L+H)\|_c\lesssim\lambda,\\
      &|\det R'(x)|+\|[R'(x), L(\cdot)]\|_c\lesssim\lambda
                                          \quad (x\text{ a corner}).    \tag{15}
 \end{split}
\]
The multiplier for both the determinant and its polarization is \(1/(bc)\).

There are three arguments in the unit ball at which the values of \(L\) have upper left entries of modulus \(\gtrsim1\) and the matrix of their determinant pairings has inverse norm \(\lesssim1\).
Use \(e_0\) as one of them.
Write \(A,B,C\) for the entries \(11,12,21\) of \(L\).
The following polynomials in two arguments \(v,w\) all have coefficient norm \(\gtrsim1\),
\[
 \begin{gathered}
     A(v),B(v),C(v),A(w),B(w),C(w),\\
     A(v)B(w)-A(w)B(v),\qquad A(v)C(w)-A(w)C(v).
 \end{gathered}
\]
For the last two set \(v=e_0\), using \(A(e_0)=1\) and \(B(e_0)=C(e_0)=0\).
The product norm lower bound and finite-dimensional norm equivalence give \(v,w\) with all eight evaluations of modulus \(\gtrsim1\), since each has an upper bound \(\lesssim1\).
At these points and at \(e_0\) replace the lower right entry by \(BC/A\).
The error is \(O_*(\lambda)\) by (15).
For the resulting rank-one matrices the determinant pairing at two arguments is the product of the two differences in the second line of the display divided by the product of the two upper left entries.
For a pair involving \(e_0\) the differences reduce to \(B,C\) at the other point.
Hence every off-diagonal pairing is bounded below in modulus by a reciprocal polynomial in \(K\).
The three by three Gram determinant is twice their product, since its diagonal is zero.
Restoring the errors proves the assertion by making \(\lambda\) sufficiently small.
This step would not be justified by requiring the three arguments to be Boolean corners.

The orthogonal line for the determinant pairing to these three matrices has a unit generator \(R_*\) with
\[
                               |\det R_*|\gtrsim1 .
\]
Indeed projection onto the span along its orthogonal complement costs \(\lesssim1\) by the Gram inverse.
The complementary projection is \(Z\mapsto R_*[R_*,Z]/[R_*,R_*]\).
The numerator has norm bounded below because the pairing is fixed and nondegenerate.
This proves the asserted lower bound.
Now (15) gives
\[
                            \|R'\|_\square\lesssim\sqrt\lambda .        \tag{16}
\]
In fact for each value the component in the tested span is \(O_*(\lambda)\).
For the orthogonal component use the determinant bound, the zero pairing between the components and the lower bound on \(|\det R_*|\).

<a id="polarization"></a>
## Using the same completion on both members

Choose the section of \((F,Y)\) in the first test.
Write \(J W\) for its value on \((0,W)\).
On the kernel of \(F\) the identity in (3) for the actual expression \(\Delta\) gives
\[
           H(x)=D Y(x) U'(x),\qquad \|U'|_{\ker F}\|\lesssim1 .
\]
The bound follows by the two column bounds before (14).
For \(z\in\ker(F,Y)\) set \(x=z+J W,\ \mathcal T(W)=U'(J W)\).
Because \(J W\) has zero initial coordinate and vanishing \(\Lambda\) coordinates, \(L(x)=L(z)\).
For \(\|z\|\lesssim1\), subtracting the two determinant estimates of (15) gives in polynomial coefficients in \(W\)
\[
        [L(z),D W(U'(z)+\mathcal T(W))]
                 +\det D\,\det W\,\det(U'(z)+\mathcal T(W))=O_*(\lambda).        \tag{17}
\]
The coefficient comparison is valid because (10) holds on the linear space and the substitution has cost \(\lesssim1\).
The linear part yields
\[
              U'(z)\operatorname{adj} L(z)D=O_*(\lambda)               \tag{18}
\]
by testing all four matrix units.
This also gives the bound without \(D\) since \(\|D^{-1}\|\lesssim1\).

Move each of the three arguments of the preceding test to \(\ker(F,Y)\) by subtracting the section applied to its \((F,Y)\) value.
The costs are \(\lesssim1\), and the corresponding \(L\) values do not change.
At these three arguments
\[
              \|\operatorname{adj} L(z)D\|\gtrsim a/c=|\det D|
\]
by the lower bound on the upper left entry of \(L(z)\).
Multiply (18) on the left by \(\operatorname{adj}U'(z)\), bounded by the kernel norm.
This gives \(|\det D\,\det U'(z)|\lesssim\lambda\), absorbing the large scaling factor even when \(a/c\) is arbitrarily large.
The quadratic part of (17) now gives
\[
                     [L(z),D W \mathcal T(W)]=O_*(\lambda)
\]
for the three tests, while the fourth-degree part gives \(\det(D W \mathcal T(W))=O_*(\lambda)\) on bounded sets.
The same orthogonal line argument as for (16) gives \(D W \mathcal T(W)=O_*(\sqrt\lambda)\).
Evaluate at a fixed basis of four invertible matrices of bounded inverse and use \(\|D^{-1}\|\lesssim1\) to obtain \(\|\mathcal T\|\lesssim\sqrt\lambda\).
For arbitrary unit \(x\in\ker F\) apply (18) to \(z=x-JY(x)\) and use the linear bound just proved.
It follows that
\[
               \|U'(x)\operatorname{adj} L(x)\|\lesssim\sqrt\lambda
                                          \qquad(x\in\ker F,\ \|x\|\le1).
                                                                         \tag{19}
\]

<a id="quotient"></a>
## Returning to the original values

For a homogeneous cubic \(P\), \(P(x)-P(Qx)\) is a sum of the four entries of \(F\) times quadratics, since \(I-Q\) factors through \(F\).
Use this for \(U'\operatorname{adj}L\) and apply (19) at \(Qx\), whose norm on the corners is bounded in terms of \(m\).
For the remaining term \(U'\operatorname{adj} R'\) on the corners, change just \(U'(x)\) to \(U'(Qx)\) modulo \(\mathcal W(F)\), and use (16).
The adjugate on order two is linear, so these two estimates give
\[
            \operatorname{dist}_\square\big(U'\operatorname{adj}(D S E/a),
                                      \mathcal W(F)\big)
                                                  \lesssim\sqrt\lambda .
\]
By the adjugate product rule the matrix in this display is
\((bc)^{-1}U\operatorname{adj} S\,D^{-1}\).
Multiply back and use \(bc\|D\|\lesssim ab\).
This gives (5) with \(B_R=b\sqrt\lambda\), and for the transposed construction the roles of \(b,c\) interchange.
Together with the larger \(\lambda\) case this proves (2)–(5) with the common choices advertised in (12).
The only analytic objects required of a subsequent observation are the original cubic corner functions and the linear forms generating the quotient.

## Current assessment

[Selected decision](#decision-product-reviewed)

## Assessment history

### Decision product-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:28 |
| status | open |
| reason | The common completion and estimate for the original cubic quotient with separate angular scales await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two errors](#statement) | All scales, allowed restrictions, common choices and the two orientations. |
| argument | [Quadratic completion](#argument) | Whole proof starting with the pairing tables and two successive interpolations. |
| support | [Determinants](#extension) | The same completion for both members and extrapolation from corners. |
| support | [Separate entries](#scales) | Remainder bounds and the product of the two error scales. |
| support | [Differences](#control) | Two disjoint sections and the small product range. |
| support | [Normalized tests](#normalization) | Existence of three arguments in the full linear space and the orthogonal line. |
| support | [Polarization](#polarization) | Normalized determinant identities and large diagonal factors. |
| support | [Quotient](#quotient) | Recovery of the actual cubic function modulo Boolean products. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar sufficiency question. |
| support | [Corner functions](Yin_C_F0564_v1.md#argument) | Boolean polynomial and coordinate conventions. |
| support | [Application](Yin_C_F0564_v1.md#ordered) | Substitution in the two-star identity in both orientations. |

### Decision product-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:33 |
| status | proved |
| reason | The independent review verifies the common interpolation, the two angular scales and the return to the original cubic quotient. The comparison on the full cube and the comparisons on its retained restrictions are both needed along with the two right inverse tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two errors](#statement) | All scales, allowed restrictions, common choices and the two orientations. |
| argument | [Quadratic completion](#argument) | Whole proof starting with the pairing tables and two successive interpolations. |
| support | [Determinants](#extension) | The same completion for both members and extrapolation from corners. |
| support | [Separate entries](#scales) | Remainder bounds and the product of the two error scales. |
| support | [Differences](#control) | Two disjoint sections and the small product range. |
| support | [Normalized tests](#normalization) | Existence of three arguments in the full linear space and the orthogonal line. |
| support | [Polarization](#polarization) | Normalized determinant identities and large diagonal factors. |
| support | [Quotient](#quotient) | Recovery of the actual cubic function modulo Boolean products. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar sufficiency question. |
| support | [Corner functions](Yin_C_F0564_v1.md#argument) | Boolean polynomial and coordinate conventions. |
| support | [Application](Yin_C_F0564_v1.md#ordered) | Substitution in the two-star identity in both orientations. |
| review | [Independent review](../audits/reviews/Yin_R_F0568_v1.md#finding) | Independent review of the product estimate for two by two Schur matrices with varying kernel directions. |
