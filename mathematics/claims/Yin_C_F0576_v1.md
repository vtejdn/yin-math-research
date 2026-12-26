---
author: Yin
---

# Using common prescribed values for the two response frames

<a id="statement"></a>
## Directions for two lists with dependencies

We give two deterministic tests for the [planar array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The [cofactor derivative argument](Yin_C_F0570_v1.md#response) uses independent prescriptions on the two slots, or a full transpose identity.
We allow a common prescription in the two slots with arbitrary dependencies between the lists.
In particular we do not require the two weighted sums on the changed leaves to agree when using the common prescription.
The application below keeps hypotheses on the span of both lists.

All dimensions in the following estimates are fixed or bounded by fixed constants.
Use complex Euclidean norms and coefficient norms, and let \(K\ge1\).
Write \(\lesssim\) for bounds up to \(C K^C\), with \(C\) allowed to depend on the dimension and degree bounds.
All occurrences of \(\gtrsim\) reverse this convention.
For affine forms on a Boolean cube use the constant and single differences as coefficients, and use \(V_D\) for the functions of degree at most \(D\) with the square-free coefficient norm.
Corner supremum norms are equivalent.

**Prescribing auxiliary directions.**
Take positive integers \(c,m\).
Suppose \(F(w),G(w)\) are \(c\)-by-\(m\) matrices depending linearly on \(w\) in a complex Euclidean space, with norms \(\lesssim1\) on the unit ball.
Assume that for every \(T\) of the same size there is \(w\) with
\[
                        F(w)=G(w)=T,\qquad \|w\|\lesssim\|T\| .         \tag{1}
\]
If \(m\ge2c\), there is a homogeneous polynomial \(p\) of coefficient norm one and degree between \(c\) and \(2c\) such that at every \(\|w\|\lesssim1\) with \(|p(w)|\gtrsim1\), every unit vector \(v\in\mathbb C^c\) has a common preimage
\[
                         F(w)y=G(w)y=v,\qquad\|y\|\lesssim1.            \tag{2}
\]
The bound at each \(w\) uses the stated upper and lower costs there.
This holds also after restriction on the right to any prescribed subspace of dimension at least \(2c\), using orthonormal coordinates in it.
There is no lower bound on the positive singular values of \(F-G\).

**An observation on the fixed axes.**
Let \(X(x),Y(x)\) be affine maps from a Boolean \(p_1\)-cube to matrices from \(\mathbb C^R\) into a common complex Euclidean space \(\mathcal H\).
Let \(A(x)\) be \(R\)-square with entries in \(V_D\).
Assume their norms are \(\lesssim1\) and that for every affine row \(h(x)\) of length \(R\), there is a linear functional \(w\) on \(\mathcal H\) with
\[
                     wX(x)=wY(x)=h(x),\qquad \|w\|\lesssim\|h\|_c .     \tag{3}
\]
Take \(R\ge1\) and use \(r\ge1\) functional rows \(w=(w_1,\ldots,w_r)\) with the maximum of their norms.
Set \(s=2rR,\ E=V_{D+1}\) and require
\[
                            p_1\ge D+(s+1)(D+1).
\]
Use a precision \(0<\epsilon\le1\) and an allowance \(0\le\eta\le1\).
Suppose for all corners and all \(v,v'\in\mathbb C^R\) that
\[
    \|X A v+Y A^{\mathsf T}v'\|
         \lesssim \|A v+A^{\mathsf T}v'\|+\eta(\|v\|+\|v'\|).           \tag{4}
\]
For \(c=(v_i,v'_i)_{i=1}^r\) put
\[
 \begin{split}
                 T(w)c&=\sum_{i=1}^r w_i(X A v_i+Y A^{\mathsf T}v'_i)
                                    \in E,\\
        \widehat T(w)c&=(T(w)c,\epsilon c)\in E\oplus\mathbb C^s,\qquad
                   L(w)=\bigwedge_{a=1}^s\widehat T(w)e_a,\qquad
                \Gamma=\sup_{\|w\|\le1}\|L(w)\| .
 \end{split}
\]
There is a single homogeneous polynomial row \(\mathfrak a(w)^{\mathsf T}\) on \(E\), of fixed positive degree, satisfying
\[
 \begin{split}
        &\|\mathfrak a(w)\|\lesssim\Gamma\qquad(\|w\|\lesssim1),\\
        &\|\mathfrak a(\cdot)^{\mathsf T}P\|_c
                \gtrsim \frac{\epsilon}{\epsilon+\eta}\Gamma
                                         \qquad(\|P\|=1,\ P\in E),\\
        &|\mathfrak a(w)^{\mathsf T}(T(w)c+e)|
                  \lesssim\epsilon\Gamma
                    \qquad(\|w\|+\|c\|\lesssim1,\ \|e\|\lesssim\epsilon).
 \end{split}                                                          \tag{5}
\]
The second norm is the polynomial coefficient norm in the rows \(w\).
The construction uses only fixed polynomial operations on the entries of \(w_i X,w_i Y,A\) and \(\epsilon\), including their Boolean coefficients.
In particular no choice of orthonormal basis or maximizing \(w\) enters the expression.
The estimates apply in the span of all coefficient columns of \(X,Y\), of dimension at most \(2R(p_1+1)\), even if the given ambient dimension varies.
Use the coefficient norm of the second line in orthonormal coordinates on that span.
The supremum defining \(\Gamma\) is the same in the ambient space by extension of functionals.

<a id="argument"></a>
## A minor relative to the volume of the difference

For the auxiliary assertion take \(D(w)=F(w)-G(w)\) and \(b=\max_w\operatorname{rank}D(w)\le c\).
Use the empty volume one for \(b=0\).
Let \(\Lambda>0\) be the largest modulus of any \(b\)-minor over the unit ball.
Choose a maximizer \(w_*\), \(b\) rows and \(b\) columns realizing it.
Append \(c\) disjoint additional columns and below the chosen rows of \(D\) place all the rows of \(F\) in these \(b+c\) columns.
Write \(P\) for the determinant.
Use (1) to choose \(w_0\) of norm \(\lesssim1\) with \(D(w_0)=0\), \(F(w_0)\) zero in the first \(b\) selected columns and identity on the additional columns.
The coefficient of \(z^c\) in \(P(w_*+z w_0)\) has modulus \(\Lambda\).
Thus \(\|P\|_c\gtrsim\Lambda\).

Use \(p=P/\|P\|_c\).
At the indicated \(w\), the determinant has modulus \(\gtrsim\Lambda\).
The chosen difference rows now span the entire row space of \(D(w)\).
Their volume in all \(m\) coordinates is \(\lesssim\Lambda\) by the definition and homogeneity.
The joint volume with the \(c\) rows of \(F(w)\) is at least the displayed determinant modulus.
Dividing by the first volume gives a lower bound \(\gtrsim1\) for the volume of the \(F\) rows restricted to \(\ker D(w)\), by orthogonal projection of the row functionals.
The upper norm bound gives minimum row stretch \(\gtrsim1\) there, proving (2).
Restriction to a prescribed subspace preserves (1) since the target map extends by zero on the orthogonal complement.
All choices of a testing polynomial can be Borel in the two original linear maps.
For instance use a maximizing coefficient norm among the finitely many corresponding mixed minors at the maximal rank, which is itself determined by nonvanishing of polynomial minors.
The same proof uses this coefficient lower bound without the maximizer in the choice.

<a id="volume"></a>
## Differentiating an exterior product

For the second assertion work in the span specified after (5).
For a unit \(P\in E\) put \(P_0=(P,0)\), and let
\[
           \delta=\Gamma^{-1}
                  \sup_{\|w\|\le1}\|L(w)\wedge P_0\| .
\]
Here \(\Gamma\ge\epsilon^s>0\) by the bottom block.
We prove \(\delta\gtrsim\epsilon/(\epsilon+\eta)\).
Choose \(w_*\) maximizing \(\|L\|\).
Assume \(\delta<1/2\), the other case being immediate.
By orthogonal projection,
\[
              (P,0)=\widehat T(w_*)c+e,\qquad
                \|e\|\le\delta,\quad \|c\|\le\delta/\epsilon,\quad
                                    \|T(w_*)c\|\ge1/2 .
\]
For each \(\|w\|\le1\) we claim
\[
         \operatorname{dist}((T(w)c,0),\operatorname{ran}\widehat T(w_*))
                                                              \lesssim\delta .  \tag{6}
\]
Differentiate \(L(v)\wedge\widehat T(v)c=0\) at \(v=w_*\) in direction \(w\).
The derivative of \(L(v)\wedge(P,0)\) there has norm at most \(C_s\delta\Gamma\), and the derivative of \(L\) at most \(C_s\Gamma\).
Indeed the polynomials have degree at most \(s\), and a supremum bound on the unit ball bounds that on the doubled ball by a fixed factor by scalar polynomial interpolation along radii.
Apply the one-variable Cauchy bound in the indicated direction.
The error term with \(e\) is at most \(C_s\delta\Gamma\).
Dividing by \(\|L(w_*)\|=\Gamma\) gives (6), by the exterior formula for distance.

Put \(\beta=\max_i\|A v_i+A^{\mathsf T}v'_i\|_\square\).
By (4) and \(\|T(w_*)c\|\ge1/2\),
\[
                             1\lesssim\beta+\eta\delta/\epsilon .       \tag{7}
\]
If \(\beta=0\) this already gives the desired bound.
Choose one scalar component \(b(x)\) of \(A(x)v_i+A(x)^{\mathsf T}v'_i\) with supremum at least \(\beta/\sqrt R\).
There is a corner \(x_*\) supported on at most \(D\) axes where \(|b(x_*)|\gtrsim\beta\), since those evaluations recover every coefficient by differences.
Take \(s+1\) disjoint sets of \(D+1\) remaining axes each.
In each set choose a nonempty binary string \(z_j\) supported there with \(|b(x_*+z_j)|\gtrsim\beta\).
Such a string exists by the vanishing alternating difference of order \(D+1\).
Choose an active coordinate \(a_j\) in each string.
By (3) one can realize each polynomial \(x_{a_j} b(x)\) as \(T(w)c\) with \(\|w\|\lesssim1\), using only row \(i\).
The evaluations at the \(s+1\) chosen corners are diagonal with moduli \(\gtrsim\beta\).
The resulting \(s+1\) vectors in \(E\) therefore have joint minimum stretch \(\gtrsim\beta\).
Their extensions by zero in the last \(s\) slots cannot all lie within \(o(\beta)\) of a subspace of dimension \(s\).
More precisely, take a unit combination whose orthogonal projection onto that subspace vanishes, and use the minimum stretch and Cauchy–Schwarz.
With (6) this gives \(\beta\lesssim\delta\), proving the desired lower bound by (7).

<a id="row"></a>
## One polynomial row without a chosen basis

For every coordinate of \(L(w)\wedge(P,0)\) use the row acting on \(P\).
Each nonzero row is homogeneous in \(w\) of degree at most \(s\), since the choice of bottom rows in the determinant fixes its number of constant factors.
Their suprema on \(\|w\|\lesssim1\) are \(\lesssim\Gamma\) by interpolation.
For \(\|c\|\lesssim1\) and \(\|e\|\lesssim\epsilon\) we have
\[
  \|L(w)\wedge(T(w)c+e,0)\|
          =\|L(w)\wedge(e,-\epsilon c)\|\lesssim\epsilon\Gamma .
\]
For each unit \(P\) at least one of the scalar polynomials given by the rows on \(P\) has coefficient norm \(\gtrsim\delta\Gamma\), by the definition of \(\delta\) and norm equivalence.

Take two different coefficient variables of the first component of \(w_1 X\), say the constant and first difference, and denote them by \(f_1(w),f_2(w)\).
They are linearly independent with the cost bounds on the map and its right inverse by (3).
Complete them to a coordinate system with both costs \(\lesssim1\) by using orthonormal coordinates on the common kernel and extending by orthogonal projection.
Thus in these coordinates the coefficient norms have changed only by the allowed factors.
Pad every row to degree \(s\) by powers of \(f_2\), using the formal degree specified by the bottom rows even at zero determinants.
Enumerate the positions by \(0\le j\le J\).
Multiply row \(j\) by \(f_1^{(s+1)j} f_2^{(s+1)(J-j)}\) and sum.
The ranges of powers of \(f_1\) are disjoint, as in the [single direction construction](Yin_C_F0566_v1.md#directions).
The coefficient lower bound therefore survives and the two upper bounds still hold.
The row formula uses the individual Boolean coefficients and the two fixed tags directly.
The coordinate change was needed only to prove the lower bound.
This proves (5).

<a id="change"></a>
## Using two separate error terms at an exterior center

Use the [rectangular responses](Yin_C_F0574_v1.md#change), without imposing symmetry on the two full matrices.
Keep a change \(D_{t'}-D_s=\iota u_0+v_0\pi\) at an exterior center, now with \(v_0=\sigma u_0^{\mathsf T}\), \(\sigma=\pm1,\ \iota=\pi^{\mathsf T}\).
The primary block has \(R\) rows and the exterior block has \(r\).
Take the first \(p_1\) primary coordinates as the observed axes \(x\) and sufficiently many auxiliary axes \(y\).
Use \(S_s\) for the central matrix at the base member and write \(S_x=S_s(x,0)\).
Define
\[
             X(x)=\binom{I_R}{f_s(x,0)},\qquad
             Y(x)=\binom{I_R}{g_s(x,0)^{\mathsf T}} .
\]
Extend \(u_0,\pi\) by zero on the central coordinates.
Assume the relevant response coefficients and the changing weights have norms \(\lesssim1\).
The variable \(s\) in the member subscript is independent of the integer \(2rR\) in the exterior product test.

For each \(x\) take any polynomial \(P_x(W)\) of degree at most \(a_0\ge1\) in an \(R\)-square matrix with
\[
                    \max_y |P_x(S_s(x,y))|\lesssim\epsilon,\qquad
               DP_x(S_x)[Z]=\operatorname{Tr}(A(x)Z) .                 \tag{8}
\]
The maximum is over auxiliary corners.
Assume the upper bounds, degree, common prescription (3) and comparison (4) of the observation test for these data.
Take the excluded forms from \(S_{t'}\) and use the deletion bound from the rectangular response proof.
On each required restriction in the kernel of those forms suppose one can solve
\[
                  F_{t'}^+(y)=G_{t'}^+(y)^{\mathsf T}=W_0,\qquad
                    \|y\|\lesssim1                                    \tag{9}
\]
for each \(r\)-by-\(R\) matrix unit \(W_0\).
The signs or sizes of the two remaining responses \(U_{t'}^+(y), V_{t'}^+(y)\) relative to each other are unrestricted.

Set \(Z(x)=X(x)A(x)+\sigma Y(x)A(x)^{\mathsf T}\).
Then for the actual site rows \(w_i\) of \(\pi\), restricted to the common span, the row of (5) satisfies
\[
               |\mathfrak a(w)^{\mathsf T}(u_0 Z)_{ab}|
                                \lesssim\epsilon\Gamma                 \tag{10}
\]
for every entry, pairing with its Boolean coefficient column.
To prove this apply the [derivative bound](Yin_C_F0570_v1.md#statement) as in the rectangular calculation, simultaneously for all \(P_x\).
Its deletion is common since the linear lists in \(y\) are the same, using linear dependence of the borders on \(x,y\), and the bound is uniform over the polynomial.
For each direction solving (9) on the surviving coordinates, the four terms in the derivative of the difference are
\[
     G_{t'}^+(y) U_s^0 + V_{t'}^+(y)F_s^0
                 +G_s^0 U_{t'}^+(y)+ V_s^0 F_{t'}^+(y).
\]
Use the trace gradient in (8).
The first and fourth give the entry of \(u_0 Z\) selected by \(W_0\), since \(U_s^0=u_0X\) and \(V_s^0=\sigma(u_0 Y)^{\mathsf T}\).
The second gives a linear combination of entries of \(\pi X A\), and the third one of entries of \(\pi Y A^{\mathsf T}\).
Both lists of coefficients are independent of \(x\) and bounded by \(\lesssim1\).
Consequently the selected entry has the form \(T(w)c+e\) from (5), which proves (10).

Here is a sufficient test for (9).
For the member \(t'\) assume the common prescription in (3) also holds on the coefficient columns belonging to the positive auxiliary axes, using arbitrary linear rows of coefficients on these axes, with no constant required.
On the prescribed linear subspace after each deletion, require dimension at least \(2rR\).
The formal site rows applied to the two lists give linear maps \(F(w),G(w)\) after listing the \(rR\) outputs in the same order, transposing the second block first.
The auxiliary common prescription, used on each row, gives (1).
One homogeneous polynomial test per allowed deletion now suffices by (2).
It can be applied on an orthonormal basis of the combined span if that basis qualifies for the [single-frame site estimate](Yin_C_F0539_v1.md#statement) or an [enlarged version](Yin_C_F0545_v1.md#visibility).
The lower bound needed for the row in (5) has the same qualification on the observed span.
Neither use needs full joint visibility of the two original lists as independent variables.
For the auxiliary width in the rectangular proof it suffices to add \(2rR\) to the deletion count and the upper bound \((p_1+2a_0)R^2\) on the number of excluded forms.

<a id="columns"></a>
## A gradient of rank at most one

Let \(I\) be an ordered principal set of size \(k\), and take \(j,l\notin I\), allowing \(j=l\).
For \(p(S)=\det S_{I,I}\), \(q(S)=\det S_{(I,l),(I,j)}\), suppose on the full primary cube
\[
                            |p(S_s)|\le a,\qquad
                   |q(S_s)|\le a\epsilon,\qquad a>0 .
\]
Then one choice in (8) with \(a_0=k+1\) is
\[
          P_x(W)=a^{-2}\big(p(S_x)q(W)-q(S_x)p(W)\big) .
\]
It has the rank-at-most-one gradient
\[
 \begin{split}
        A(x)&=a^{-2} H_j(S_x) H_l(S_x^{\mathsf T})^{\mathsf T},\\
        H_j(S)&=p(S)e_j-\iota_I\operatorname{adj}(S_{II})S_{I,j}.     \tag{11}
 \end{split}
\]
Here \(\iota_I\) is coordinate insertion, and the second term is zero for \(k=0\).
Indeed \(q/p\) is the corresponding Schur entry, with differential
\[
   \big(e_l^{\mathsf T}-S_{l,I}S_{II}^{-1}\iota_I^{\mathsf T}\big)
       \,dS\,\big(e_j-\iota_I S_{II}^{-1} S_{I,j}\big).
\]
Multiplication by \(p^2\) gives the polynomial identity, including at a singular pivot.
Use \(D=4k\) for the degree bound since the Schur entries are quadratic.
Assume further that \(|p(S_x)|\gtrsim a\) and both factors in the numerator of (11) have norms \(\lesssim a\) at all observed corners.

For \(j\ne l\), (4) holds with \(\eta=0\) for either sign.
Indeed the two factors have only their own coordinate on \(I^c\).
Thus the \(j,l\) coordinates of \(Av+A^{\mathsf T}v'\) control the two scalar coefficients of the normalized factors.
The same scalars multiply the bounded lifts in the left side of (4).
Also
\[
            Z(x)e_l=a^{-2}p(S_x) X(x)H_j(S_x),\qquad
            Z(x)e_j=\sigma a^{-2}p(S_x) Y(x)H_l(S_x^{\mathsf T}).
\]
The two orientations are therefore observed separately at the full precision in (5).

For \(j=l\), let
\[
        h=H_j(S_x)/p(S_x),\quad h'=H_j(S_x^{\mathsf T})/p(S_x),
        \quad u=X(x)h,\quad v=Y(x)h',\qquad \theta=\|h-h'\|.
\]
A sufficient condition for (4) with \(\eta=\sqrt\epsilon\) is
\[
                         \|u-v\|\lesssim\theta+\sqrt\epsilon             \tag{12}
\]
at all corners.
If \(\theta\ge\sqrt\epsilon\) at all corners one may use \(\eta=0\) under (12).
To check this, for any two scalar coefficients \(\lambda,\mu\) the norm \(b=\|\lambda h+\mu h'\|\) dominates \(|\lambda+\mu|\) by the \(j\)-th coordinate.
It also bounds \(\theta|\mu|\) up to fixed costs by subtracting \((\lambda+\mu)h\).
It follows that \(\|\lambda u+\mu v\|\lesssim b+\sqrt\epsilon|\mu|\) by (12), proving both assertions by taking the coefficients of the two rank-one maps.
At a single corner, an orthogonal projection onto a complementary subspace \(P_0\) with \(\|P_0 Z\|\lesssim\epsilon\) gives \(\|P_0 u\|+\|P_0 v\|\lesssim\sqrt\epsilon\) when \(\theta\ge\sqrt\epsilon\).
Indeed after removing the common factor \(p(S_x)^2/a^2\), the two rows in \(Z\) are \(h'^{\mathsf T},\sigma h^{\mathsf T}\), with minimum row stretch \(\gtrsim\theta\) by their common normalized pivot coordinate before the sign.
For \(\theta\le\sqrt\epsilon\) and \(\sigma=1\), even \(\|P_0 Z\|\lesssim\sqrt\epsilon\) suffices under (12), using its \(j\)-th column and the difference estimate.
For the negative sign this last implication can fail when \(h=h'\) and \(u=v\ne0\), since \(Z=0\).

These are pointwise estimates.
An application across a disk still needs the site tests, a suitable control of (12) in the one-coordinate case and analytic normalization of the observation involving \(\Gamma\).

## Current assessment

[Selected decision](#decision-common-reviewed)

## Assessment history

### Decision common-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:00 |
| status | open |
| reason | The auxiliary prescription compares a mixed determinant to the full volume of the difference. The observation bound keeps both error coefficient lists and uses the derivative of an augmented exterior product. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Auxiliary and observed coordinates](#statement) | Common prescription and analytic polynomial row bounds under the indicated input tests. This includes the change estimate, the cofactor columns and the two final sign cases below. |
| support | [Change](#change) | Quantitative contraction on the original corner observations without a requirement of equal leaf responses. |
| support | [Cofactor columns](#columns) | Rank-one gradient identity, sufficient conditions for the two rates and last sign obstruction. |
| argument | [Relative determinant](#argument) | Whole proof starting with the simultaneous prescription. |
| support | [Volume](#volume) | Differentiation retaining a single relative loss. |
| support | [Row](#row) | Tagged homogeneous polynomial and the two upper bounds. |
| support | [planar array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [cofactor derivative argument](Yin_C_F0570_v1.md#response) | Comparison of derivative tests. |
| dependency | [single direction construction](Yin_C_F0566_v1.md#directions) | Disjoint powers in one polynomial direction. |
| dependency | [rectangular responses](Yin_C_F0574_v1.md#change) | Both orders and sizes of the two-slot identity. |
| dependency | [derivative bound](Yin_C_F0570_v1.md#statement) | Uniformity over the polynomials with the same linear lists. |
| dependency | [single-frame site estimate](Yin_C_F0539_v1.md#statement) | One-frame visibility when its assumptions are met. |
| dependency | [enlarged version](Yin_C_F0545_v1.md#visibility) | Conditional use with an enlarged output space. |

### Decision common-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:07 |
| status | proved |
| reason | The mixed determinant controls the common image relative to the difference volume. The augmented exterior product retains both independent coefficient lists in the error. Independent review confirms the pointwise estimates and the last recovery for the intended orthogonal projections, now explicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Auxiliary and observed coordinates](#statement) | Common prescription and analytic polynomial row bounds under the indicated input tests. This includes the change estimate, the cofactor columns and the two final sign cases below. |
| support | [Change](#change) | Quantitative contraction on the original corner observations without a requirement of equal leaf responses. |
| support | [Cofactor columns](#columns) | Rank-one gradient identity, sufficient conditions for the two rates and last sign obstruction. |
| argument | [Relative determinant](#argument) | Whole proof starting with the simultaneous prescription. |
| support | [Volume](#volume) | Differentiation retaining a single relative loss. |
| support | [Row](#row) | Tagged homogeneous polynomial and the two upper bounds. |
| support | [planar array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [cofactor derivative argument](Yin_C_F0570_v1.md#response) | Comparison of derivative tests. |
| dependency | [single direction construction](Yin_C_F0566_v1.md#directions) | Disjoint powers in one polynomial direction. |
| dependency | [rectangular responses](Yin_C_F0574_v1.md#change) | Both orders and sizes of the two-slot identity. |
| dependency | [derivative bound](Yin_C_F0570_v1.md#statement) | Uniformity over the polynomials with the same linear lists. |
| dependency | [single-frame site estimate](Yin_C_F0539_v1.md#statement) | One-frame visibility when its assumptions are met. |
| dependency | [enlarged version](Yin_C_F0545_v1.md#visibility) | Conditional use with an enlarged output space. |
| review | [Independent review](../audits/reviews/Yin_R_F0579_v1.md#finding) | Independent review of the common prescription and augmented observation for two dependent response frames. |
