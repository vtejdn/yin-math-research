---
author: Yin
---

# Common matrix values with a controlled error in the transpose relation

<a id="statement"></a>
## Separate site tests on a truncated span

We extend the [common prescribed values and polynomial row](Yin_C_F0576_v1.md#statement) for the [planar array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The conclusion is a deterministic implication for site tests.
It permits unused columns at the central site and a transpose error at a smaller scale than the observation precision.
In particular the difference between the two frame lists may have arbitrary rank.

Work in sequences with \(n\to\infty\), \(b=\log n\), fixed positive \(\xi\), and \(0<\epsilon=\epsilon_n\le1\) without any lower bound.
Use \(A\lesssim B\) for \(A\le e^{o(n)}B\), with uniform factors when a collection is tested.
All list dimensions are fixed or bounded by fixed constants except the ambient dimension, the number of sites and the number of spectral evaluations.
Numerical choices at a point can be made Borel.
Use affine maps \(X(x),Y(x)\) with \(R\) columns in one ambient space on a Boolean cube of \(p_1\ge2\) axes.
Form \(\mathcal C\) from all their constant and linear coefficient columns, with \(\|\mathcal C\|\lesssim1\).
Designate \(r\le R\) active columns, numbered first in each list.
Let \(Z\) be an isometry onto a subspace of the span of \(\mathcal C\), of bounded width.
Assume
\[
           \|(1-ZZ^*)\mathcal C\|\le e^{-\xi n}\epsilon .               \tag{1}
\]
Suppose for every prescribed linear row \(h(x)\), supported in the active columns and with no constant term, of coefficient norm at most one, there is an ambient functional \(w\) with
\[
       \|w\|\lesssim1,\qquad
       \|wX-h\|_c+\|wY-h\|_c\le e^{-\xi n}\epsilon .                    \tag{2}
\]
The norm here uses the constant and linear coefficients.
We observe \(r\) rows at site \(i\) by a coordinate restriction \(\pi_i\).
For a fixed \(0<\kappa<1\) assume the [homogeneous site test](Yin_C_F0539_v1.md#statement) for \(Z\), in the sense that at the required fixed positive degrees every homogeneous polynomial \(P\) of coefficient norm one in the entries of \(\pi_i Z\) satisfies \(|P(\pi_i Z)|> e^{-b^3}\) except at fewer than \(\kappa n\) sites.
The exceptional sites may vary with the polynomial.

We have the following two conclusions, using separate lists when appropriate.

* For the auxiliary axes use only the positive differences of the active columns.
  One may take the constant columns to be zero.
  Write \(F_i,G_i\) for the linear maps of the auxiliary argument obtained by observing those differences of \(X,Y\), respectively, vectorizing the two \(r\)-square outputs in the same order.
  On any prescribed common subspace of auxiliary arguments of dimension at least \(2r^2\), for all but fewer than \(\kappa n\) sites, every unit vector \(v\in\mathbb C^{r^2}\) admits an argument \(y\) in the subspace with
\[
                F_i y=v,\qquad \|G_i y-v\|\lesssim\epsilon,\qquad
                                         \|y\|\lesssim1 .             \tag{3}
\]
  Use all degrees from \(r^2\) to \(2r^2\).
  The conclusion holds for any fixed finite list of subspaces by summing the exceptional fractions.

* For the observed axes use the full lists.
  Take \(D\ge0,\ s=2rR,\ p_1\ge D+(s+1)(D+1)\), and a matrix \(A(x)\) of order \(R\) and Boolean degree at most \(D\), with norm \(\lesssim1\).
  For \(0\le\eta\le1\) require, at all corners and all columns \(v,v'\),
\[
 \|X A v+Y A^{\mathsf T}v'\|
       \lesssim \|\pi_{\rm act}(A v+A^{\mathsf T}v')\|
                                +\eta(\|v\|+\|v'\|),                   \tag{4}
\]
  where \(\pi_{\rm act}\) takes the first \(r\) coordinates.
  Use \(T(w),\widehat T(w),L(w),\Gamma\) of the common observation estimate with these **original** lists and regularizing block \(\epsilon I_s\).
  In its [row formula](Yin_C_F0576_v1.md#row) use as tags two positive differences of the first component of \(w_1 X\) on different axes.
  Denote the resulting polynomial column at the actual rows of \(\pi_i\) by \(\mathfrak a_i\).
  Then
\[
 \begin{split}
       \|\mathfrak a_i\|&\lesssim\Gamma,\\
       |\mathfrak a_i^{\mathsf T}(T(\pi_i)c+e)|&\lesssim\epsilon\Gamma
                    \qquad(\|c\|\lesssim1,\ \|e\|\lesssim\epsilon).
 \end{split}                                                          \tag{5}
\]
  For every unit coefficient vector \(P\in V_{D+1}\) the site test at the degree of the row gives
\[
       |\mathfrak a_i^{\mathsf T}P|
                    \gtrsim\frac{\epsilon}{\epsilon+\eta}\Gamma         \tag{6}
\]
  off fewer than \(\kappa n\) sites, with losses uniform in \(P\).
  The actual row uses no truncated columns and no maximizing functional.

Here \(V_{D+1}\) is the space of Boolean functions of the observed axes of degree at most \(D+1\), in the square-free coefficient basis.
The last sections give the source conditions yielding (1)–(2) and the application to a rectangular cofactor change.

<a id="argument"></a>
## Prescribing a common matrix using a regularized difference

Use orthonormal coordinates in the prescribed subspace of dimension \(m\ge2c\), where \(c=r^2\).
Use the truncated columns \(ZZ^*\mathcal C\), and take \(w\) to be a list of \(r\) row functionals in the coordinates of \(Z\), of norm the maximum row norm.
Denote by \(F(w),G(w)\) the two resulting \(c\)-by-\(m\) formal matrices.
Their entries are linear in \(w\).
By (1)–(2) any prescribed \(c\)-by-\(m\) matrix of norm at most one can be realized in both to error \(\lesssim e^{-\xi n}\epsilon\) with \(\|w\|\lesssim1\).
Extend the prescription by zero on the orthogonal complement of the prescribed subspace, and restrict the realizing rows to \(Z\).
Fixed dimension constants are absorbed in \(\lesssim\).

Put \(D(w)=G(w)-F(w)\), and let
\[
           \Lambda=\max_{\|w\|\le1,\ I,J}
                      \epsilon^{c-|I|}|\det D(w)_{I,J}|,
                            \qquad |I|=|J|\le c .
\]
This includes the value \(\epsilon^c\).
The volume of the \(c\) rows of \([D(w),\epsilon I_c]\) is at most \(\lesssim\Lambda\) for any \(\|w\|\lesssim1\) by scaling each minor.
At a maximizing \(w_*,I,J\), choose \(c\) other columns \(J'\) disjoint from \(J\).
Consider the homogeneous polynomial
\[
 Q(w)=\epsilon^{c-|I|}
             \det\begin{pmatrix}
                 D(w)_{I,(J,J')}\\ F(w)_{:,(J,J')}
                 \end{pmatrix}.
\]
It is up to sign a \(2c\)-minor of
\[
                     \begin{pmatrix}D(w)&\epsilon I_c\\F(w)&0\end{pmatrix}.
\]
Choose \(w_0\) realizing zero on \(J\) and identity on \(J'\) for both matrices, up to the stated error.
If \(D(w_0)=0\) and \(F(w_0)\) were exactly prescribed, the coefficient of \(z^c\) in \(Q(w_*+zw_0)\) would have modulus \(\Lambda\).
The actual change to this coefficient is \(\lesssim e^{-\xi n}\Lambda\).
Indeed expand in the rows of the two increments.
Using \(v\ge1\) rows from \(D(w_0)\) costs \(\lesssim(e^{-\xi n}\epsilon)^v\), and each remaining minor from \(D(w_*)\) has order \(|I|-v\), with norm at most \(\Lambda\epsilon^{-(c-|I|+v)}\).
Expand along those rows and bound all entries in the lower block by \(\lesssim1\).
When \(v=0\) the error from \(F(w_0)\) costs \(\lesssim e^{-\xi n}\epsilon\) on top of the original upper-block bound.
Thus \(\|Q\|_c\gtrsim\Lambda\), with degree between \(c\) and \(2c\).

At \(w=\pi_i Z\) the site test therefore gives \(|Q(w)|\gtrsim\Lambda\) with the stated exception count.
Divide the joint row volume by that of \([D(w),\epsilon I_c]\).
This gives minimum row stretch \(\gtrsim1\) for \([F(w),0]\) restricted to the kernel of the first rows, since the norm of the last rows is \(\lesssim1\).
Consequently there is a linear choice of \(y,z\) with bounded cost in the convention here such that
\[
                  F(w)y=v,\qquad D(w)y+\epsilon z=0 .
\]
Returning to the raw rows changes both matrix values by at most \(\lesssim e^{-\xi n}\epsilon\).
The resulting map of \(v\) to the first value has distance \(o(1)\) from identity.
Precompose by its inverse to obtain (3).
For a Borel test one can take a polynomial with maximal coefficient norm among the displayed finite family of \(Q\)'s.
All such determinants are valid joint minors and the maximum has the proved lower bound.

<a id="relative"></a>
## Relative stability of the row in every direction

Use primes for \(X'=ZZ^* X,\ Y'=ZZ^*Y\) and for the corresponding constructions with the same \(A,\epsilon\).
Use coordinates on \(Z\) when taking norms of polynomials in the truncated rows.
Restriction from the ambient functional balls onto these balls is onto.
For any ambient \(w\) with \(\|w\|\lesssim1\),
\[
  \widehat T(w)=B_w\widehat T'(w),\qquad
  B_w=\begin{pmatrix} I&(T(w)-T'(w))/\epsilon\\0&I_s\end{pmatrix},
                \qquad \|B_w-I\|\lesssim e^{-\xi n} .                 \tag{7}
\]
This triangular operator fixes \((P,0)\).
Consequently \(\Gamma\) and \(\Gamma'\) agree up to a factor \(1+o(1)\).
For a unit \(P\) put
\[
             \Gamma'_P=\sup_{\|w\|\le1}\|L'(w)\wedge(P,0)\|,
                      \qquad \delta=\Gamma'_P/\Gamma'.
\]
For \(\|w\|\lesssim1\) the difference between the two augmented exterior products with \((P,0)\) has norm at most \(\lesssim e^{-\xi n}\Gamma'_P\), by (7), expansion of the exterior power of \(B_w\), and fixed-degree polynomial interpolation.
It is important here to use \(\Gamma'_P\) even when it is exponentially smaller than \(\Gamma'\).

We prove \(\delta\gtrsim\epsilon/(\epsilon+\eta)\).
Apply the [exterior derivative argument](Yin_C_F0576_v1.md#volume) to the primed product through its equation (6).
That step requires only linearity of the top block and the regularizer.
When \(\delta<1/2\) it gives rows \(w_*\) of norm at most one and coefficients \(c=(v_i,v'_i)_{i=1}^r\) with
\[
       \|c\|\le\delta/\epsilon,\quad \|T'(w_*)c\|\ge1/2,\qquad
       \operatorname{dist}\big((T'(w)c,0),\operatorname{ran}\widehat T'(w_*)\big)
                                          \lesssim\delta
                                        \quad(\|w\|\lesssim1).
\]
Use
\[
       \beta=\max_i\|\pi_{\rm act}(A v_i+A^{\mathsf T}v'_i)\|_\square .
\]
Projection of (4) onto \(Z\) gives \(1\lesssim\beta+\eta\delta/\epsilon\).
For a scalar active component \(b_0(x)\) attaining the maximum up to a fixed factor, the disjoint-coordinate argument there produces \(s+1\) functions \(x_{a_j} b_0(x)\) of joint minimum stretch \(\gtrsim\beta\).
Each uses a **positive** axis and an active slot.
Thus by (1)–(2) each differs from some \(T'(w)c\) by norm \(\lesssim e^{-\xi n}\epsilon\|c\|\lesssim e^{-\xi n}\delta\) with \(\|w\|\lesssim1\).
Extend the functions by zero in the last slots and take a unit combination perpendicular to the indicated \(s\)-dimensional range.
We get \(\beta\lesssim\delta\), proving the claim, also immediate for \(\delta\ge1/2\).

The two tags for the primed product have a common coordinate map onto \(\mathbb C^2\) of right inverse cost \(\lesssim1\) by (1)–(2), using the two approximate lifts and inverting a perturbation of identity.
The polynomial row proof with disjoint powers therefore gives
\[
                         \|(\mathfrak a')^{\mathsf T}P\|_c
                                                     \gtrsim\Gamma'_P .
\]
The two tags change by \(\lesssim e^{-\xi n}\epsilon\) on returning to the original rows.
By (7) the resulting scalar pairing difference is \(\lesssim e^{-\xi n}\Gamma'_P\) including the change of products.
At every site passing the polynomial test for this \(P\), the primed scalar has modulus \(\gtrsim\Gamma'_P\).
Subtracting the pairing error preserves the lower bound since every loss apart from \(e^{-\xi n}\) is subexponential.
Together with the estimate for \(\delta\) this gives (6).
The two upper bounds in (5) follow directly on the original rows by wedging with \((P,0)\) or \((e,-\epsilon c)\), as in the row proof.
All constants are uniform on the stated bounds.

<a id="forces"></a>
## Sufficient conditions on the source equations

Here is a sufficient condition for (1)–(2) in either use.
Write \(M_0\) for an operator on the ambient space of norm \(\lesssim1\), \(\mathcal E\) for an output space, and \(S_0\) for a fixed union of boundedly many source coordinate blocks.
Require \(\|\pi_{\mathcal E}|_{S_0}\|\le1/2\), writing \(S_0\) also for the coordinate space.
For both lists assume that \(M_0\) sends their coefficient columns, modulo \(\mathcal E\), into the following prescribed sources up to operator error at most \(e^{-4\xi n}\epsilon\).

* An arbitrary central residual on fixed blocks of \(S_0\) is allowed in every column.
* Away from those blocks the two constant lists and the inactive positive columns have zero prescribed source.
  For each positive axis the two active groups have the **same** prescribed matrix of forces, supported on its own other blocks of \(S_0\), with minimum stretch \(\gtrsim1\) and supports disjoint over the axes.

On the combined coefficient matrix \(\mathcal C\), take \(Z\) to consist of the left singular columns of singular values above \(e^{-2\xi n}\epsilon\).
This gives (1).
The image \(M_0 Z\) off the sources has distance at most \(e^{-2\xi n}\) to the restriction of \(\mathcal E\), by the inverse of \(\mathcal C\) on the retained singular subspaces.
In particular its residual meets the \(e^{-b^4}\) requirement of the polynomial site test for large sizes when the output space and source conditions there apply.
The projection onto \(\mathcal E^\perp\) restricted to \(S_0\) has minimum stretch at least \(1/2\).
Follow \(M_0\) by this projection and a bounded left inverse on \(S_0\), then read off the prescribed forces by their left inverses on the disjoint supports.
This gives functionals realizing the two positive coefficient lists identically up to \(\lesssim e^{-4\xi n}\epsilon\), with the same bound on the unwanted constant and inactive slots.
Their linear combinations give (2).
No lower bound on singular values below the retained cutoff is needed.

For example, write \(L=M_0-K\) with both \(\operatorname{ran} K,\operatorname{ran} K^{\mathsf T}\subseteq\mathcal E\).
Let \(\sigma=\pm1\), and assume
\[
           \|\pi_{\mathcal E^\perp}(M_0-\sigma M_0^{\mathsf T})\|
                                                     \le e^{-5\xi n}\epsilon .
\]
Consider a central deletion with \(R\) rows and \(R\) columns, the first \(r\) of each at a common site and the rest possibly at different fixed auxiliary sites.
For
\[
        L=\begin{pmatrix}A_*&b_*\\c_*&D_*\end{pmatrix},
      \qquad f=-D_*^{-1}c_*,\quad g=-b_*D_*^{-1},
\]
pad the two lists \(f,g^{\mathsf T}\) with the central identity on their respective deleted coordinates, using zero central rows for positive differences.
Return each list to the original ambient order.
Take the residuals with \(L\) and \(L^{\mathsf T}\) at the base.
Off all central sites the positive forces are minus the changes of \(c_*\) and \(b_*^{\mathsf T}\) respectively.
The constant groups have zero sources there.
Suppose the changes use only the common active slots, meet the disjoint force bounds, and the two forms of each change agree up to the factor \(\sigma\) and error at most \(e^{-5\xi n}\epsilon\).
The positive columns in the inactive slots are then zero.
Multiplying the transpose equations by \(\sigma\) supplies exactly the preceding hypotheses for the common equation with \(M_0\), since the list norms are \(\lesssim1\).
This example also permits multiplying both lists by a common scalar with modulus and reciprocal \(\lesssim1\), using the corresponding scaled forces.

<a id="application"></a>
## Cofactors with inactive central slots

Use the [change calculation](Yin_C_F0576_v1.md#change), allowing the two different orderings in the last example.
Keep the preceding requirement that changes of the auxiliary axes use only the common active slots, with all inactive positive columns zero.
Take \(s\) as base member and \(t'\) as alternative, with a star change \(D_{t'}-D_s=\iota u_0+v_0\pi\) at one noncentral site.
Here \(\iota,\pi\) refer to the same \(r\) exterior coordinates in the two orderings, and the changing weights and forces avoid the central sites.
Require \(\|v_0-\sigma u_0^{\mathsf T}\|\lesssim\epsilon\) in the ambient order.
Use unscaled \(X,Y\) for the padded lists of the base on the observed axes.
Use a polynomial \(P_x\) at each observed corner with the bound and trace derivative of equation (8) of that calculation at precision \(\epsilon\), with gradient \(A(x)\), satisfying the norm and degree bounds here.
Use (3) at the alternative on the subspaces of the [Boolean derivative estimate](Yin_C_F0570_v1.md#response), taking at least \(2r^2\) dimensions on each such subspace.
The number of auxiliary coordinates needed is fixed.
Indeed the rectangular derivative uses at most \((p_1+2a_0)R^2\) excluded forms for degree \(a_0\) on the central matrix and a deletion count depending only on \(R,r,p_1,a_0\).
The upper bounds on all affine responses in both members and the exterior weights are \(\lesssim1\).

At the changing site write \(\pi\) for its ambient restriction.
Then for each **active** column \(j\) and every row index \(l\) the Boolean coefficients of
\[
                     \left[u_0 (X A+\sigma Y A^{\mathsf T})\right]_{lj}
\]
have the form \(T(\pi)c+e\) of (5), using the actual rows, with
\(\|c\|\lesssim1,\ \|e\|\lesssim\epsilon\).
Indeed the argument using the two resolvent identities is unchanged for the two orderings, since it is an identity of maps between the two complementary spaces.
Use (3) for the unit in position \(l,j\) of the active part.
The remaining auxiliary outputs in inactive columns vanish.
The error from the second prescribed value or from the sign approximation in the changed column costs \(\lesssim\epsilon\) by the norm bounds.
The two terms using the base observations are still linear combinations of the entries of \(\pi X A,\pi Y A^{\mathsf T}\), with independent coefficient lists of bounded cost.
This proves the assertion.
It persists after multiplying both padded lists and the gradient by common scalars for the lists and for the gradient respectively, of moduli \(\lesssim1\), since the selected entry and both lists of approximating functions scale by the same product.

For the [rank-one cofactor choice](Yin_C_F0576_v1.md#columns) choose both unpivoted indices among the active coordinates.
When they are different the proof of (4) there uses only these two coordinates on its right, so (4) here holds with \(\eta=0\) under the same factor bounds.
For identical indices use the condition
\[
                     \|u-v\|\lesssim
                           \|\pi_{\rm act}(h-h')\|+\eta
\]
on the normalized lifts and central vectors of (12) there.
This implies (4) by that proof since the common normalizing coordinate is active.
These implications retain their costs when the common scaling factors are bounded above and away from zero up to subexponential factors.
This proves the stated uses of the two tests.

## Current assessment

[Selected decision](#decision-regularized-reviewed)

## Assessment history

### Decision regularized-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:24 |
| status | open |
| reason | The proposed regularized difference uses a relative wedge bound for each observation direction and allows inactive central slots. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two tests](#statement) | Common prescription, quantitative observation, source hypotheses and rectangular cofactor consequences, including inactive central coordinates. |
| argument | [Regularized difference](#argument) | Whole proof starting with (3), including all uniform costs and choices. |
| support | [Relative stability](#relative) | Uniform lower bound for each functional on the actual polynomial row. |
| support | [Source equations](#forces) | Sufficient conditions for approximation and joint lifting on the active slots. |
| support | [Cofactor response](#application) | Two orders of the resolvent identity with separate auxiliary coordinates and controlled sign errors. |
| dependency | [common prescribed values and polynomial row](Yin_C_F0576_v1.md#statement) | Norm and polynomial conventions and common observation bounds. |
| support | [planar array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [homogeneous site test](Yin_C_F0539_v1.md#statement) | Homogeneous test, conditional here on its availability. |
| dependency | [row formula](Yin_C_F0576_v1.md#row) | Analytic row on the original lists. |
| dependency | [exterior derivative argument](Yin_C_F0576_v1.md#volume) | Relative volume derivative with fixed regularization. |
| dependency | [change calculation](Yin_C_F0576_v1.md#change) | Two error coefficient lists at one change. |
| dependency | [Boolean derivative estimate](Yin_C_F0570_v1.md#response) | Derivative and uniform deletion bound with the indicated sizes. |
| dependency | [rank-one cofactor choice](Yin_C_F0576_v1.md#columns) | Active-coordinate and common-coordinate specializations. |

### Decision regularized-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:42 |
| status | proved |
| reason | The regularized determinant controls the common image without estimating the inverse of the difference, while the shear comparison is relative to each test direction separately. Independent review confirms both transfers, the sufficient force conditions and the active-only changes in the cofactor use. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two tests](#statement) | Common prescription, quantitative observation, source hypotheses and rectangular cofactor consequences, including inactive central coordinates. |
| argument | [Regularized difference](#argument) | Whole proof starting with (3), including all uniform costs and choices. |
| support | [Relative stability](#relative) | Uniform lower bound for each functional on the actual polynomial row. |
| support | [Source equations](#forces) | Sufficient conditions for approximation and joint lifting on the active slots. |
| support | [Cofactor response](#application) | Two orders of the resolvent identity with separate auxiliary coordinates and controlled sign errors. |
| dependency | [common prescribed values and polynomial row](Yin_C_F0576_v1.md#statement) | Norm and polynomial conventions and common observation bounds. |
| support | [planar array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [homogeneous site test](Yin_C_F0539_v1.md#statement) | Homogeneous test, conditional here on its availability. |
| dependency | [row formula](Yin_C_F0576_v1.md#row) | Analytic row on the original lists. |
| dependency | [exterior derivative argument](Yin_C_F0576_v1.md#volume) | Relative volume derivative with fixed regularization. |
| dependency | [change calculation](Yin_C_F0576_v1.md#change) | Two error coefficient lists at one change. |
| dependency | [Boolean derivative estimate](Yin_C_F0570_v1.md#response) | Derivative and uniform deletion bound with the indicated sizes. |
| dependency | [rank-one cofactor choice](Yin_C_F0576_v1.md#columns) | Active-coordinate and common-coordinate specializations. |
| review | [Independent review](../audits/reviews/Yin_R_F0583_v1.md#finding) | Independent review of regularized common prescriptions on a truncated span, including the inactive-slot conditions. |
