---
author: Yin
---

# Almost-sure planar comparison for a transpose defect of sublinear rank

<a id="statement"></a>
## One active coefficient of rank one

Use a strictly expanding block
\[
           M=I_n\otimes A_0+\sum_{j=1}^g W_j\otimes A_j,\qquad
                                 A_d=e_1e_1^{\mathsf T}
\]
over the fixed algebraic extension of \(\mathbb C(z)\), with \(q\) channels and the [independent Hermitian triangular arrays](Yin_C_F0502_v1.md#statement) there, under (L-off) and (D-trunc).
One may use a deterministic diagonal unitary conjugation of the arrays at each size as part of this specification.
The transformed arrays still have precisely the required independence, second moments and absolute tail controls.
Write \(l(M(s))\) for the free log determinant with normalized channel trace.

With any coupling across sizes, almost surely on **every** subsequence on which \(M\) is invertible over the field and
\[
                         \operatorname{rank}(M+M^{\mathsf T})=o(n)      \tag{1}
\]
over the field, there are real \(c_n\) common to the disks and sheets such that
\[
                n^{-1}\log|\det M|-c_n\ \longrightarrow\ q\,l(M(s)) .  \tag{2}
\]
The convergence is in all finite local \(L^v,\ v\ge1\), in planar area with maximum absolute error over the sheets.
The subsequence can depend on the sample.
The defect can have arbitrary magnitude, and its range need not be prescribed.
For example (1) holds if the only violations of transpose skewness are supported on the rows or columns of \(o(n)\) sites, including arbitrary diagonal changes confined to those sites.

Thus such blocks make no contribution modulo scalars to the [almost-sure Brown criterion](Yin_C_F0510_v1.md#statement) along these sizes.
If all noisy blocks satisfy the stated assumptions there, weak convergence follows on the nonzero projective sizes in question and, in the plane, on the exact sizes.
There is no eventual invertibility assertion and no fixed-level determinant conclusion.
In particular approaching the signed lines does not guarantee (1).

<a id="quantitative"></a>
## A bound without a rank assumption

For any prescribed \(r_n=o(n)\) as in the [numerical preparation](Yin_C_F0545_v1.md#statement), use its coefficient error \(\epsilon\), sites \(T,O\) and enlarged space \(\mathcal D\).
Write \(\mathcal B=(M^{-1})_{O,O}\).
Almost surely on all field-invertible sizes there are level-independent ordinary subspaces of dimension \(o(n)\) whose complementary projections \(P\) satisfy
\[
 \log K_*(P\mathcal B P^{\mathsf T})
          \ \le\ \log^+(\epsilon\|\mathcal B\|)+o(n)                    \tag{3}
\]
in area on every compact regular region on all sheets.
Here \(K_*\) is the [rank-two test](Yin_C_F0544_v1.md#statement) and \(\log^+0=0\).
An inequality with \(o(n)\) in area means the normalized positive excess tends to zero in area.
Enlarging the removed spaces preserves the bound, since both tests in that maximum decrease under such compressions.
In particular (2) holds if the right-hand logarithm in (3) is \(o(n)\) in area.
This leaves the [general planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) open.

<a id="argument"></a>
## A common grid and the initial projections

Use [the principal change](Yin_C_F0509_v1.md#ordinary), writing
\[
    H=M_{T,T}+\delta_n I,\qquad L=M_{O,O}-M_{O,T}H^{-1}M_{T,O},
                         \qquad B=L^{-1},\quad N=q|O|.
\]
For the moment work with any prescribed deterministic changes on sizes where both inverses exist over the field.
In addition to the stated symmetric defect bound on \(M_{O,O}\) we have
\[
               \|\Pi(L+L^{\mathsf T})\|\le C n\epsilon,\qquad
                         \Pi=\pi_{\mathcal D^\perp}\otimes I_q,        \tag{4}
\]
since both correction ranges lie in the enlarged space.
All original tail estimates, star comparisons and recovery of ordinary columns continue to use the original ranges \(\mathcal J,\bar{\mathcal J}\) in the two orientations.
In particular they keep the same exposure order by the [site preparation](Yin_C_F0545_v1.md#sites).
Use a compact regular region with the finitely many necessary exclusions and work on one of finitely many regular charts.

Use the [grid and bordered heights](Yin_C_F0524_v1.md#heights) there, with \(b=\log n,\ g_0=n/b^6,\ w=n^{1-1/1000}\), disks \(D\) of radius \(n^{-1/200}\), \(D_1=n^{1/2500}D,\ D^+=n^{1/2500}D_1\).
Write \(v_j\) for the log supremum on \(D^+\) of the largest absolute minor of \(L\) of order \(N-j\) times \(|\det H|\).
The original good points have these heights within \(w\) for \(0\le j\le h=\lceil400 q^2 b\rceil\).
Write
\[
       t=v_1-v_0,\qquad u=(v_2-v_1)^+,\qquad
       \ell_j=\log^-s_j(L)
\]
using increasing singular order for \(L\).
All errors denoted by \(o(n)\) in the local estimates below can be taken uniform over the tested configurations on each fixed chart at fixed tolerances.
We write \(X\lesssim_* Y\) for \(X\le e^{o(n)}Y\) on nonnegative quantities and \(\asymp_*\) for both inequalities.

Fix a small \(\alpha>0\).
Only disks with
\[
                              t\ge 2u+100\alpha n                      \tag{5}
\]
need new estimates.
Indeed take the sum of the two removed spaces of the [initial projection estimate](Yin_C_F0524_v1.md#statement) and call its complementary projection \(P_0\).
On good points \(|\ell_1-t^+|,|\ell_2-u|\le3w\).
Without (5), (3) of that estimate gives \(\log^+\|P_0 B P_0^{\mathsf T}\|\le100\alpha n+o(n)\) off vanishing area, sufficient up to \(200\alpha n+o(n)\) in (3) here.
Use the estimate at any fixed small dimension allowance for now.
One can take \(P_0\) Borel in the array.
For example fix Borel paired singular bases, and minimize the area of failure of (2) there for these bases, with \(2n/b^2\) instead of \(n/b^2\) in the exponent, to within \(1/n\) over rational complex subspaces of the allowed dimensions.
Use the first such choice in an enumeration.
The original witnesses are approximable for this relaxed test by pointwise continuity in the projection and bounded convergence of the upper failure bounds.
This gives the same conclusions with \(o(n)\) logarithmic errors by the proof there.
Include the ordinary tail bound \(\ell_{h+1}=O(b^2)\).
The subsequently used coordinate and projection allowances may always be split into finitely many smaller fixed allowances on the finite charts.

<a id="pivots"></a>
## Measuring the two parts of the rank-two test

On (5) let \(y,\tilde y\) be the leading paired right singular vectors of \(L,L^{\mathsf T}\) at a good point.
A pivot \(j\) means the first channel at a site \(j\in V_0\) of the [ordinary tests](Yin_C_F0523_v1.md#statement).
It is regular at the specified point when
\[
                         |y_{j1}|,|\tilde y_{j1}|\ge e^{-b^4}.
\]
In coordinate formulas write \(e_j\) for the corresponding coordinate vector and \(x_j\) for that coordinate of \(x\).
Put
\[
   D_0=e^{-v_1}\det H,\quad Z=D_0\operatorname{adj}L,\quad
      \beta_j=Z_{jj},\quad
      d_*=\max(0,t+\log\|Z-Z^{\mathsf T}\|_{D^+}),\quad
      a_*=\log^+(\epsilon e^t),
\]
where a subscript on a function norm denotes the supremum there and a zero norm in a logarithm means \(-\infty\).
At a regular pivot define
\[
  \lambda=B_{jj},\quad x=B e_j/\lambda,\quad
  y'=B^{\mathsf T}e_j/\lambda,\quad R=B-\lambda x(y')^{\mathsf T}.       \tag{6}
\]
The symbols depend on \(j\).
In particular \(x_j=y'_j=1\) and \(R\) has zero row and column at \(j\).
It is the inverse with this coordinate deleted, padded by zeros, by Schur complementation.
The expressions \(\beta_j x,\beta_j y',\beta_j R\) are polynomial expressions of degree \(O(n)\) in the generators, by bordered cofactors of orders \(N-1,N-2\).

At the specified good point the singular gap is at least \(e^{t-u-6w}\) as a ratio.
Consequently
\[
 \begin{split}
   &e^{-3w}\le|\beta_j|\le1,\qquad |\lambda|\asymp_* e^t,\qquad
         \|x\|+\|y'\|\lesssim_*1,\qquad \|R\|\lesssim_* e^u,\\
   &\|x-y'\|\lesssim_* e^{-t+d_*},\qquad
         \|P_0R\|+\|P_0 R^{\mathsf T}\|\lesssim_*1 .                   \tag{7}
 \end{split}
\]
For the first line expand \(B=\lambda_0 y\tilde y^{\mathsf T}+B_2\), \(\lambda_0=e^{t+O(w)},\ \|B_2\|\le e^{u+3w}\).
Regularity bounds the denominator from below and the leading cofactor gives the \(\beta_j\) bound by the height at this point.
It follows that \(x,y'\) differ from the leading columns normalized at \(j\) by at most \(e^{-t+u+o(n)}\).
The difference \(x-y'\) is also the \(j\)-th column of \((Z-Z^{\mathsf T})/\beta_j\).
For the last bound, \(\|P_0 B_2\|+\|P_0 B_2^{\mathsf T}\|\lesssim_*1\) by summing the first \(h\) terms after the first and using the tail.
Also \(\|P_0 y\|+\|P_0\tilde y\|\lesssim_* e^{-u}\) by index two.
In \(P_0 R=P_0 B(I-e_j(y')^{\mathsf T})\) the leading row is reduced by the factor \(e^{-t+u+o(n)}\).
The same reasoning applies to \(P_0 R^{\mathsf T}\).
This proves (7).

Set
\[
             \Gamma_j=\|\beta_j(R+R^{\mathsf T})P_0^{\mathsf T}\|_{D^+},
                     \qquad s_*=\min(t,t+\log\Gamma_j).                 \tag{8}
\]
For \(s_*=-\infty\) use the zero convention for its exponential.
We require the following additional regularity at a specified \(z_*\in D\).
The norm of \(Z-Z^{\mathsf T}\) is within a factor \(e^w\) of its supremum on \(D^+\).
For at least \(0.9n\) regular pivots the same holds for the norm defining \(\Gamma_j\) and for the two norms of \(\beta_j P_0R,\beta_j P_0R^{\mathsf T}\).
Ignore identically zero tests.
These extra norm conditions lose only vanishing area, using the [integrated oscillation estimate](Yin_C_F0500_v1.md#oscillation) exactly as for the original grid.
Indeed for each \(j\) use the unscaled polynomial bordered minors, since the common disk scalar cancels.
These formulas are defined even for identically zero pivot cofactor by taking the deleted cofactors directly.
Average the area losses over \(j\) and use Markov.
Regularity itself holds for all but any sufficiently small fixed fraction by the original visibility in both orientations on (5).
Thus at a pivot passing the additional tests the three suprema involving \(P_0\) are \(\lesssim_*1\) by (7), in particular
\[
           \Gamma_j\le e^{s_*-t+o(n)} .
\]
On \(D\) we have \(|\beta_j|\ge e^{-g_0/20}\) off relative area \(O(w/g_0)\), by submean at \(z_*\) with triple radius.
On this part at good points (7) holds for this pivot with the lower bound on \(|\beta_j|\) relaxed to \(e^{-g_0/20}\) and the same exponential precision elsewhere.
In fact the lower cofactor bound and the gap give the needed lower bounds \(e^{-o(n)}\) on the leading coordinates, and the proof of (7) uses only these weaker bounds.
The same reasoning applies to any regular pivot at \(z_*\) for the estimates not involving the additional suprema.
Here and below use the original initial projection and tail estimates at points where they hold.

For \(P\) projecting off at least the initial spaces, suppose
\[
                    \|Px\|+\|P y'\|\le e^{-m+o(n)} .
\]
Then the skew part of \(P B P^{\mathsf T}\) has norm at most \(e^{o(n)}(1+e^{d_*-m})\).
The absolute directional determinants of order two in (2) of the rank-two test are bounded by
\[
                      e^{o(n)}(1+e^{d_*-m}+e^{s_*-2m}).                \tag{9}
\]
Indeed \(P R P^{\mathsf T}\) has norm at most \(e^{o(n)}\) and its symmetric part has norm at most \(e^{s_*-t+o(n)}\).
Expand the determinant of its two by two restriction plus the restricted rank-one term.
The determinant of the latter is zero.
In the mixed term, replacing \(y'\) by \(x\) costs at most \(e^{d_*-m+o(n)}\).
The remaining quadratic form sees only the symmetric part of the adjugate, which in order two is the adjugate of the symmetric part.
This proves (9).
If \(m\ge t/2\), the norm bound alone suffices.
All these estimates tolerate factors \(e^{C\alpha n}\) on the projected columns by paying at most their square in the conclusion.

<a id="plan"></a>
## Two required improvements

We will obtain complementary projections \(P\) by enlarging the removed spaces on the chart.
The first target, on disks satisfying (5) with
\[
                  d_*\ge\max(u,a_*)+10\alpha n,\qquad
                  m_1=\min(t/2,d_*),                                  \tag{10}
\]
is accuracy \(e^{-m_1+2\alpha n}\) for the projections of both leading unit singular vectors.
When (10) fails set \(m_1=u\), for which the initial projections suffice.
If \(m_1=t/2\), (9) is no longer needed.
Otherwise put \(h_*=\max(d_*,a_*)\), so that
\[
                         h_*\le m_1+a_*+10\alpha n .
\]
For one pivot passing all the extra tests at \(z_*\) the second target, when
\[
             s_*>2m_1+a_*+40\alpha n,\qquad m_2=(s_*-a_*)/2,            \tag{11}
\]
is accuracy \(e^{-m_2+2\alpha n}\) for both leading unit singular vectors.
In this case
\[
    s_*-h_*>m_2+10\alpha n,\qquad t-h_*>m_2+10\alpha n,\qquad
                        t>2u+a_*+40\alpha n .                           \tag{12}
\]
Both targets transfer between such singular lines and the columns in (6) at the good points in question, with \(o(n)\) logarithmic cost, since \(m_i\le t/2\) and \(t-u\ge t/2+50\alpha n\).
If (11) fails, \(s_*-2m_1\le a_*+40\alpha n\).
If (11) holds, \(s_*-2m_2=a_*\).
Thus in all cases (9) or the norm bound gives
\[
      \log K_*(P B P^{\mathsf T})\le a_*+50\alpha n+o(n)
\]
on (5) once the two targets are proved.
At good points \(a_*=\log^+(\epsilon\|B\|)+O(w)\).

Use a disk requirement for each improvement of having one space of at most \(n^{1/5}\) additional dimensions, beyond fixed recovery axes and the initial spaces, on a subset of relative area at least \(1-1/b\) of \(D\), with a further fixed lost fraction for the second test as specified below.
The disk tests of both improvements use only the original height condition at the integration variable.
The initial projection and tail tests are used at \(z_*\) and at the final comparison points for (9).
We impose the original height fraction \(1-b^{-60}\).

For precision, take the following Borel formulation.
For the first test require the distance bound for both leading unit vectors on original good points of the indicated relative area, using a common additional space spanned by rational complex columns.
For the second test, with \(m_1<t/2\), require that **some** pivot passing the extra tests at \(z_*\) either fails (11) or gives the stated distance conclusion on original good points, with the same dimension rule.
Use the union of the two resulting spaces.
The strict slack in the proofs permits rational approximation.
All quantities can be tested using Borel singular bases, polynomial supremum norms, countable subspace choices and area integrals.

<a id="selection"></a>
## Which tests are needed in the conditional experiment

Fix a deterministic \(z_*\in D\).
We prove that either required improvement fails together with its hypotheses, the specified regularity at \(z_*\) and the array tests below with probability at most \(n^{-6}\) for all large \(n\), uniformly on this chart.
For the first improvement the failure test includes (10).
For the second it requires \(m_1<t/2\) and failure at all pivots passing the extra tests.
In particular those pivots then all satisfy (11).

Use the [ordinary tests and two-column recovery](Yin_C_F0523_v1.md#statement) for the normalized color \(d\).
Use [ordered pairs of alternatives](Yin_C_F0523_v1.md#selection) with center fraction \(1/2\), once at exponent \(20\) and once at exponent \(B_*+3\), where
\[
           m=100,\quad B_0=10,\quad B_*=(B_0+4)2^m.
\]
Use the [central cube](Yin_C_F0442_v1.md#statement) with \(m\) positive axes and a fixed integer \(k>4\cdot 2^m(B_0+4)\).
Take the union of the recovery axes for the selected tests in both orientations, with sufficiently small fixed allowances.
Include the original array tests of force, visibility and recovery for sources up to \(1+2mk\) and the resulting fixed fractions.
Take the fraction for regular pivot counts below \(10^{-3}\).
Include at \(z_*\) the [enlarged polynomial estimate](Yin_C_F0545_v1.md#visibility) for degrees one and two, widths through four, the indicated source counts and a fraction below \(10^{-3}/m\) as well as below the visibility fractions needed for recovery.
Use (2) of the numerical preparation, the deterministic lower threshold \(u_{\rm det}\le\epsilon\) from its proof, and all indicated site size tests.
These are tests of the original data.
Even the polynomial test is imposed before conditioning, using its almost-sure exceptional-area conclusion only at the end.

For the conditional argument use the retained candidates of the [center construction](Yin_C_F0545_v1.md#centers).
If the claimed bound failed on a subsequence, intersect with the eligible and marked graph estimates at all indicated fixed cuts, including \(1/200\) and \(1/1000\), retaining probability at least \(n^{-7}\).
Expose the diagonals and edges meeting \(A\cup T\) in the given order, the other colors, the candidate data of the remaining pairs and the marks not retained within \(V_0\).
Choose exposed data leaving probability at least \(n^{-B_0}\) on the remaining product.
This freezes the correction through \(H\), the graph, \(V_0\) and the row and column increments.
In particular at retained edges
\[
       |d_{il}|^{-1}\le3n,\quad |d_{il}|\le2n^2,\quad
                                    |d_{il}+d_{li}|\le C u_{\rm det}.   \tag{13}
\]
No further tests, including any selection of \(P_0\), have been used to change the product law.
They merely restrict the event.
All polynomially rare assertions just made concern failure **together** with the tests.
We do not subtract a polynomial probability for lack of ordinary estimates or for \(u_{\rm det}>\epsilon\).

In the second improvement we will also use this consequence of the [two-column argument](Yin_C_F0523_v1.md#wedge).
The two scaled columns there may have small residual off the sources modulo the enlarged space, provided the first column to be recovered still has its original small full residual.
For this use impose the enlarged linear visibility at the variable points of \(D\) on relative area at least \(1-\delta\) with any sufficiently small \(\delta>0\) fixed in advance.
Use relative area \(1-1/b-\delta\) in the second disk requirement throughout.
Almost surely the disks not meeting the enlarged visibility fraction \(1-\delta\) have vanishing total area by bounded overlap.
Indeed after orthonormalization the distance off the sources to the enlarged range is small enough for its fixed-width test, giving the same lower bounds on the observed linear combinations.
The [selection of all observable coordinates](Yin_C_F0522_v1.md#statement) then works at all these points with its own relative area error.
In the last step use (2) of the original ordinary tests only on the first column.
This proves the stated extension, including the dimension bound \(n^{3/20}\), with the additional lost fraction \(\delta\).
No recovery estimate for general enlarged output errors is used.

<a id="first"></a>
## The skew pairing and the first improvement

Assume first a failure as in (10).
Designate all ordered marks within \(V_0\) starting at a regular pivot at \(z_*\).
There are at least \(c n b_n\) by the marked cut bound.
Select the central cube, retaining exterior probability at least \(n^{-B_*}\).
Choose a corner minimizing \(t\), restricting to a common choice with only the fixed factor \(2^{-m}\) lost, and reverse axes to put it at zero.
Thus throughout this exterior event all corners satisfy the tests and the central site \(j\) is regular at all corners.
In what follows take \(t,u,d_*,a_*,m_1\) at the base of each exterior member.

Delete the first channel at \(j\) as in the [scalar deletion](Yin_C_F0525_v1.md#cube), retaining the other channels there.
Use superscripts \(0,p\) for the constant and positive-axis coefficients of the normalized pivot columns \(x,y'\) of (6), which are affine on this cube.
The inverse \(R\) of the deleted matrix is common over its corners.
If \(c^p,(b^p)^{\mathsf T}\) are the changes in the column and transposed row then
\[
           x^p=-R c^p,\qquad (y')^p=-R^{\mathsf T}(b^p)^{\mathsf T},
                  \qquad x_j^p=(y')_j^p=0 .
\]
The support of both forces is in the changed leaves of the axis.
At \(z_*\) all the columns have norms \(\lesssim_*1\) by (7) at the corners.
Moreover \(\|x^p\|\ge 1/(3n^5)\) by the source force test applied to \(Lx^p\), supported on \(j\) and those leaves, and (13).
The inverse height gap and the extra norm test give, at this same point,
\[
                     \Delta=\|x^0-(y')^0\|\asymp_* e^{-t+d_*}.          \tag{14}
\]
Indeed \(\|B-B^{\mathsf T}\|\asymp_* e^{d_*}\) by the definition and the two heights.
The contribution of \(R-R^{\mathsf T}\) is \(\lesssim_* e^u\).
Use the rank-one term in (6) for the lower bound and (7) for the upper.

For each positive axis the quadratic in a row functional \(v\)
\[
                 (v x^0)(v (y')^p)-(v(y')^0)(v x^p)                    \tag{15}
\]
has coefficient norm at least \(e^{-o(n)}\Delta\), measured by the operator norm of its symmetric matrix.
To see this put \(w^p=(y')^p-x^p\).
Twice the polarized form on the central coordinate and a free row is the functional given by \(w^p\).
Subtract \((v x^0)(v w^p)\) and use the lower bound on \(\|x^p\|\).
Here the norm of the product of two linear forms on the unit ball bounds the product of their norms up to an absolute factor, by working on their span of dimension at most two and compactness.
These steps give the asserted bound.

The small scale in (14) requires a simultaneous observation of all four columns in (15).
Take the singular decomposition of their four-column matrix at \(z_*\) and discard values below \(\Delta e^{-b^5}\).
At the point itself regularity gives \(\|x\|+\|y'\|\le C e^{2b^4}\) at every corner, since the ratio of the two leading singular terms is exponentially small and both leading pivot entries have modulus at least \(e^{-b^4}\).
Thus the actual change is at most \(\Delta e^{-b^5+O(b^4)}\), while the preceding polarization lower bound is at least \(\Delta e^{-O(b^4)}\).
Let \(Z_1\) be the retained left singular isometry.
For the original orientation the two \(x\) columns have zero residual off the sources, and the two \(y'\) columns have residual there modulo the enlarged space bounded by \(C n\epsilon e^{O(b^4)}\) by (4).
Hence the residual of \(Z_1\) off the sources modulo that space is at most
\[
                   C n\epsilon e^{b^5+O(b^4)}/\Delta\le e^{-b^4}
\]
by (10) and (14).
In the isometry coordinates the retained quadratic keeps its norm, since the row projection onto the isometry maps the unit ball onto the smaller unit ball.
Apply the degree-two test at \(z_*\) to the first channel, then restore the discarded terms.
Thus except at fewer than \(10^{-3}n\) sites in total, simultaneously for all positive axes,
\[
                |x_i^0(y')_i^p-(y')_i^0 x_i^p|
                                                \ge e^{-t+d_*-o(n)} .  \tag{16}
\]
All sources used are outside the reserved interval and in \(V_0\).

<a id="matching"></a>
## Matching at the required scale

We detail the change in the [ordered scalar response tests](Yin_C_F0473_v1.md#statement).
On a regular exterior fiber at \(i\ne j\) order members by their base score \(t\).
Use the common scale of the [cofactor normalization](Yin_C_F0525_v1.md#scale).
Indeed the central cofactor is unchanged on each cube and a cofactor at \(i\) is unchanged across the regular bases of this fiber.
Their relative bounds at \(z_*\) give a loss \(e^{O(w)}\) in changing the base scale.
Thus (5) there applies, with \(h_2=u\) and gap (5) here.
In the notation of the ordered scalar tests the characteristic scalar is denoted by \(s\), the common-scale pivot cofactor by \(d_0\), the deleted inverse diagonal by \(D_i=R_{ii}\) and the response forms at \(i\) by \(f_i,g_i\).
They are the coordinates of \(x,y'\) at \(i\).
The scaled cofactor \(d_0D_i\) is common in the fiber.

Use the same random matching labels at the [sampled annulus point](Yin_C_F0523_v1.md#labels), matching the two normalized forms to the pair for a maximal-score member.
All scores compared to the base are at least \(t\), with no ordering required of \(m_1\).
We claim the two wedge bounds (3) of the ordered tests hold with right side
\[
                              e^{-m_1+\alpha n/2}                     \tag{17}
\]
on \(D_1\) from a regular base satisfying (16) at this \(i\), still off at most twelve positive axes.
To verify the random label condition consider an ordered pair and its reference at the sampled point.
The [product matching estimate (4)](Yin_C_F0473_v1.md#proof) gives errors \(\lesssim_*\sqrt{e^{-t}D_*}\) for the two normalized forms at equal labels after at most eight deletions, with \(D_*=|d_0D_i|\).
The argument uses only pointwise lower bounds on the scaled pivot and normalized base entries for these three members, available except with probability \(o(1)\).
Also by [annulus sampling](Yin_C_F0492_v1.md#statement) applied to (16) after multiplication by the square of the pivot cofactor, the normalized forms at the base differ on each positive axis by at least \(e^{-t+m_1-o(n)}\) outside another such exceptional set.

If \(D_*\ge e^{-t+2m_1-\alpha n/2}\), the first line of the [response identities (5)](Yin_C_F0473_v1.md#responses) gives a bound
\[
                     e^{-t/2}/\sqrt{D_*}\le e^{-m_1+\alpha n/4}
\]
up to \(e^{o(n)}\) on the restricted linear forms in those identities.
Otherwise the matching error is at most \(e^{-t+m_1-\alpha n/4+o(n)}\).
The opposite normalized forms after restriction to the respective kernels therefore have coefficient norm at least \(e^{-t+m_1-o(n)}\), even after four further deletions.
The last line of the response identities has corner error \(\lesssim_* e^{-t}\).
The same four deletions bound all coefficients by this error up to a constant, since the quadratic factors through four forms.
After the two restrictions the linear product bound yields \(e^{-m_1+o(n)}\) for both tests.
As in the [transfer with fixed deletions](Yin_C_F0473_v1.md#transfer), on any equal-label event of fixed positive probability we can fix one set of exceptions on a subset of fixed positive probability.
The polynomial annulus bound costs \(e^{o(n)}\) and yields (17).
Hence a forbidden comparison has matching probability \(o(1)\) uniformly.
Give irregular members a separate label and require the comparisons only from the stated regular bases, with regular alternatives.

Apply the ordered selection in the exterior event with exponent \(B_*+3\), which suffices after the fixed corner choice.
By (16) there are more than half the sites available as centers, and we get one member with the indicated alternatives.
The [unforced column argument](Yin_C_F0525_v1.md#recovery) now gives the first improvement.
Explicitly, subtract the two bounds for each ordered mark, divide by the distinguished weight, and retain an axis on which at least half the supplied marks remain, since the two alternatives lose at most 24 axes out of 100.
For the two-column tests use \(\beta_j(x^0,x^p)\) and \(\beta_j((y')^0,(y')^p)\) separately with threshold \(m_1-\alpha n\).
Their disk norms are at most \(e^{O(w)}\) by the scaled adjugates at the corners.
Where \(|\beta_j|\ge e^{-g_0/20}\), the central coordinate and force bound imply minimum stretch at least \(e^{-g_0/4}\) by the same calculation as there.
The first columns have residual at most \(e^{-t}\) by the scaled determinant, and the other residuals vanish off the specified sources.
The wedge test uses the unchanged row and column weights separately.
It recovers both first columns to error \(e^{-m_1+\alpha n+12g_0}\) off relative area \(O(n^{-\rho}+w/g_0)\) for some \(\rho>0\).
Dividing by the pivot cofactor and passing to the leading lines costs \(e^{o(n)}\) and additive error \(e^{-t+u+o(n)}\) on original good points.
These area and dimension costs fit the required test with slack, a contradiction.

<a id="second"></a>
## The symmetric inverse after a pivot change

Suppose now that the second disk requirement fails in the event of the conditional argument.
For this event apply ordered alternatives directly on \(V_0\) at exponent 20 with score \(t-d_*\).
Distinguish by deterministic labels only whether the center \(i\) is regular at \(z_*\), requiring equal labels.
There is one member with at least \(2\theta n b_n\) ordered marks with alternatives at regular centers, using the constant \(\theta>0\) of this selection.
Fix any pivot \(j\) in this member passing the additional tests, hence satisfying (11).
There is no need to change this pivot for different alternatives or to have it regular in those alternatives.
Use the base notation (6) at \(j\).
In particular \(\Gamma_j>0\).
Choose a coordinate vector \(e\) such that, with \(a=P_0^{\mathsf T}e\),
\[
             \|\beta_j(R+R^{\mathsf T})a\|(z_*)
                                       \ge e^{-w}\Gamma_j/\sqrt N .     \tag{18}
\]
This choice remains fixed over the disk.

For an ordered mark at \(i\) let \(w_i^{\mathsf T},v_i\) be the actual row and column differences between its two alternatives, as vectors in all channels.
They have polynomial norm, zero at the changing coordinate, and
\[
                            \|w_i+v_i\|\le C'\epsilon                    \tag{19}
\]
by (13) and the bounded packet size.
Write \(R_i=B-B e_i e_i^{\mathsf T}B/B_{ii}\) with zero padding as in (6).
It is the same at the base and the two alternatives, since deleting the first channel at \(i\) removes all changed entries.
Denote by \(x^{(i)},y^{(i)}\) the normalized pivot columns using \(i\).
The differences of these columns between the two alternatives are
\(-R_i v_i,-R_i^{\mathsf T}w_i\), respectively.
This follows directly by solving the deleted equations with central coordinate one.

We will use estimates at a point sampled on the [outer annuli](Yin_C_F0492_v1.md#statement) for \(D_1,D^+\), separately for each pair of alternatives.
With probability \(1-o(1)\) the following polynomial quantities have modulus at least \(e^{-o(n)}\) at that point.
Use the base \(\beta_j,\beta_i\), the two base entries \((\beta_j x_i),(\beta_j y'_i)\), and \(\beta_i\) on each alternative at its own scale.
Indeed these lower bounds hold at \(z_*\) by regularity, and the sampled-point estimate (2) there applies.
Here and in this argument ignore singular evaluations of meromorphic formulas on null sets.
We only need uniform estimates for one triple at a time.
At the sampled point the upper bounds in (7) hold for the base because of the supremum bounds, including the two extra suprema and the cofactors of order \(N-2\), with the sampled lower bound on the pivot cofactor.
For \(\lambda=B_{jj}\) and \(B_{ii}\) only the lower bound \(e^{t-o(n)}\) is needed and used at these sampled points.
Each normalized alternative pair has norms \(\lesssim_*1\) and difference \(\lesssim_* e^{-t+d_*}\), using the ordering and the alternative's own supremum for the skew adjugate.
Thus
\[
 \begin{split}
      &\|R_i v_i\|+\|R_i^{\mathsf T} w_i\|\lesssim_*1,\qquad
                  \|R_i v_i-R_i^{\mathsf T} w_i\|\lesssim_* e^{-t+d_*},\\
      &\|R_i w_i\|\lesssim_*1 .                                         \tag{20}
 \end{split}
\]
For the last bound use \(\|R_i\|\lesssim_* e^u\) by its scaled cofactors, (19), and \(u+a_*<t\) by (12).

The transport identity below avoids any positive power of \(e^u\) in the final error.
Suppress the index on \(w_i,v_i\) by writing \(w',v'\), and set
\[
     X=I-x e_i^{\mathsf T}/x_i,\qquad
     Y=I-y'e_i^{\mathsf T}/y'_i,\qquad
                            a'=a-e_j x^{\mathsf T}a .
\]
Then \(\|X\|+\|Y\|+\|a'\|\lesssim_*1\), \(\|Y-X\|\lesssim_*e^{-t+d_*}\).
We have
\[
 \begin{split}
       R_i&=X R Y^{\mathsf T}
              -(X R e_i)(e_i^{\mathsf T}R Y^{\mathsf T})/B_{ii},\\
       R_i e_j&=-\lambda x_i X R e_i/B_{ii},\qquad
       R_i^{\mathsf T}e_j=-\lambda y'_i Y R^{\mathsf T}e_i/B_{ii}.     \tag{21}
 \end{split}
\]
For the first line use \(X R_i Y^{\mathsf T}=R_i\), by the zero pivot row and column, and \(X B=X R,\ B Y^{\mathsf T}=R Y^{\mathsf T}\).
The second follows by substituting the \(j\)-th column or row in the defining formula for \(R_i\).
In particular
\[
     |(w')^{\mathsf T}X R e_i|+
     |(w')^{\mathsf T}Y R^{\mathsf T} e_i|\lesssim_* 1
\]
by (20), since \(B_{ii}/\lambda=\beta_i/\beta_j\) is bounded up to \(e^{o(n)}\).

We have \(X^{\mathsf T}a'=a'\), \(Y^{\mathsf T}a'=a'+O_*(e^{-t+d_*})e_i\), and \(R a',R^{\mathsf T}a'\) equal \(R a,R^{\mathsf T}a\) with norms \(\lesssim_*1\).
Here \(O_*(v)\) means norm \(\lesssim_*v\).
Since \(u+d_*<t\) by (12), (21) gives \(\|R_i a'\|+\|R_i^{\mathsf T}a'\|\lesssim_*1\).
Consequently (19) and (20) yield
\[
             |(w')^{\mathsf T}(R_i+R_i^{\mathsf T})a'|
                                           \lesssim_* e^{-t+h_*}.
\]
Indeed pair \(a'\) with \(R_i(w'+v')-(R_i v'-R_i^{\mathsf T}w')\), using the transpose bound for the first term.
In (21) and its transpose, after contraction on the left by \((w')^{\mathsf T}\) and on the right by \(a'\), each product correction is \(\lesssim_* e^{-t}\) by the scalar bounds just proved.
The change from \(Y^{\mathsf T}a'\) to \(a'\) in the first main term costs at most \(e^{-t+d_*+o(n)}\) by the bound on \((w')^{\mathsf T}X R e_i\).
Changing the left \(Y\) to \(X\) in the transposed main term costs the same by the bound on \(R^{\mathsf T}a'\).
Thus
\[
             |(w')^{\mathsf T} X(R+R^{\mathsf T})a|
                                           \lesssim_* e^{-t+h_*}.       \tag{22}
\]

<a id="second-recovery"></a>
## Recovering from a small symmetric column

Consider the two columns
\[
          Z_2=\left(\beta_j x,\quad
                       \frac{\beta_j(R+R^{\mathsf T})a}{\Gamma_j}\right).
\]
They are polynomial expressions of degree \(O(n)\) bounded by \(e^{O(w)}\) on \(D^+\).
Multiply (22) by \(\beta_j^2 x_i/\Gamma_j\).
This gives, up to sign, the wedge between the first-channel row of \(Z_2\) at \(i\) and the linear combination of its rows with weights \(w'\).
Its modulus is at most \(e^{-s_*+h_*+o(n)}\), since \(\Gamma_j\ge e^{s_*-t}\).
The estimate holds on a set of annulus probability at least \(1/2\) for each mark.
The wedge itself is polynomial in the generators, so the [transfer to the disk](Yin_C_F0492_v1.md#statement) gives this bound, with another \(o(n)\) in the exponent, on all of \(D_1\) separately for each mark.
Divide by the distinguished weight, of reciprocal modulus at most \(3n\).
By (12) we obtain (4) of the [two-column test](Yin_C_F0523_v1.md#recovery) with \(\sigma=m_2-\alpha n\).

The second column vanishes at \(j\), and its norm is at least \(e^{-g_0/20}\) off relative area \(O((w+\log N)/g_0)\), by (18) and the same submean estimate.
The first column has the indicated lower bound at \(j\) outside the previous small exceptional area.
Using the product of the column stretches in their exterior product, the minimum stretch of \(Z_2\) is at least \(e^{-g_0/4}\) there.
For the first column \(L\beta_j x=(D_0\det L)e_j\) gives the original full residual bound \(e^{-t}\).
For the second, \(L R a\) and \(L^{\mathsf T} R^{\mathsf T}a\) both equal \(a\) off \(j\) by deletion.
On subtracting these equalities, the residual of \((R+R^{\mathsf T})a\) under \(L\) off \(j\) is that of \((L+L^{\mathsf T})R^{\mathsf T}a\).
Modulo the restricted enlarged output space and with the scaling restored, this has norm at most
\[
               C n\epsilon\,\|\beta_j R^{\mathsf T}a\|/\Gamma_j
                                      \lesssim_*e^{-s_*+a_*}
                                      \le e^{-\sigma}
\]
for large \(n\), by (4), the extra supremum and (12).
Thus the enlarged linear visibility and the original recovery of just the first column apply as specified above.

The first column is recovered within \(e^{-m_2+\alpha n+12g_0}\) outside relative area at most \(\delta+O(n^{-\rho}+w/g_0)\).
Divide by the pivot cofactor and use
\[
                         \|x-y'\|\lesssim_*e^{-t+d_*}
\]
where the cofactor passes the lower bound.
This follows directly from the skew adjugate and does not require the initial projection at the variable point.
By (12) the same recovery applies to the second orientation of the leading line, with the original height test and the gap.
The distance, area and dimension bounds fit the second requirement with slack, contradicting its failure.
This proves both conditional probability conclusions.

<a id="finish"></a>
## Area, subsequences and the original inverse

Integrate the two \(n^{-6}\) bounds over the specified point \(z_*\) in each disk.
By Markov at relative area \(1/4\) and summation over \(O(n^{1/100})\) disks and all sizes, almost surely eventually their failures together with the tests occupy at most half of each disk.
This uses only the single-size laws.
The original site, graph-independent force, recovery and threshold tests hold eventually almost surely by their stated bounds.
At variable points in the charts the original and additional norm tests have the area bounds already proved, and the initial projections, tails and enlarged polynomial tests lose vanishing area.
Discard disks of vanishing total area so that the original height fraction holds and the other tests at \(z_*\) occupy more than three quarters of each disk, including the fraction \(1-\delta\) for the enlarged linear visibility.
For the original height fraction use the rate in the [grid proof](Yin_C_F0524_v1.md#heights).
The other assertions use fixed area tolerances and bounded overlap.
There is therefore a choice of \(z_*\) on each retained disk giving both required improvements whenever needed.
A pivot in the second test fixes the value of \(s_*\) on the disk.
The comparison (9) uses this pivot also when no improvement was required there.

Sum the additional spaces over disks at cost \(O(n^{1/100+1/5})=o(n)\) per chart and include each common set of recovery axes and initial spaces just once.
Use the two distance estimates on the intersection of their good sets, also retaining the pivot lower bound and initial projection and tail estimates at the final comparison points.
The resulting area loss is \(O(\delta)+o(1)\) on the fixed region.
Combining (5) and its complement proves the estimate with \(B\) in (3) up to \(200\alpha n+o(n)\).
Use countably many stages exhausting the plane on regular charts and sending \(\alpha,\delta\), coordinate and dimension allowances and excluded areas to zero.
At each stage the finitely many necessary exclusions can be put in sets of arbitrarily small area.
Advancing sufficiently slowly on each path gives (3) for \(B\).

To return to \(\mathcal B\), choose the [auxiliary change](Yin_C_F0509_v1.md#ordinary) with the stronger requirement that, in addition to
\(\|B-\mathcal B\|\le1\), we have
\[
                        \|\wedge^2 B-\wedge^2\mathcal B\|\le1
\]
on the same good area.
One may also require \(\|B-\mathcal B\|\le1/\max(1,\epsilon)\).
Indeed at each fixed \(n\) the inverses and exterior squares converge pointwise at almost all regular evaluations on the invertible event as the change tends to zero.
The sample-dependent tolerance is positive and finite.
Apply bounded convergence to the failing area in \(|z|\le n\), choose the change so the probability of area above \(1/n\) is at most \(n^{-3}\), and use the same full-measure choice for field invertibility as in that proof.
Summation gives the required area conclusion.
Projection on both sides preserves the two error bounds.
The skew norm changes by at most two and every tested determinant in \(K_*\) by at most one by the exterior square bound.
Also \(\epsilon\|B\|\le1+\epsilon\|\mathcal B\|\) on this area.
This proves (3).

If the logarithm on the right of (3) is \(o(n)\) in area, enlarge the removed space, including omitted sites, by the required marks of the [skew determinant comparison](Yin_C_F0544_v1.md#brown) with no left change.
Even a different choice of its initial ordinary sites causes no problem, since the union of both marked spaces still has dimension \(o(n)\).
The test in orthonormal complementary coordinates agrees with its zero-padded version up to the absolute constants in the comparison.
Indeed the column isometry and its transpose give exactly the compression, and the two directional tests use contractions with equality available on the image.
The normalized log test therefore vanishes in area.
Subtract the scalar in (3) of that comparison from the normalized log determinant.
It converges in area to \(q\,l(M(s))\) and has the centered exponential bounds of the [algebraic norm estimate](Yin_C_F0506_v1.md#statement).
The [fixed exponent criterion](Yin_C_F0506_v1.md#limit) gives (2) in the stated norms.
For (1) with a prescribed deterministic rank bound \(h_n=o(n)\) this applies with \(r_n=a h_n\), where \(a\) is the number of coefficient basis functions, by the preparation.

Finally the constants in (2) can always be taken to be the area means of
\(n^{-1}\log|\det M|-q\,l(M(s))\) on the unit disk on one measurable sheet.
The target is locally integrable in the strict comparison.
If (2) with this choice failed with positive probability on some sample subsequences satisfying (1), fix one integer disk, an integer norm order and a rational positive tolerance witnessing such failure with positive probability.
For every \(j\) there would be arbitrarily late failures with rank at most \(n/j\) on that event.
Take successive disjoint deterministic finite intervals such that the probability on that event of missing such a failure in interval \(j\) is at most \(2^{-j}\), by continuity of probability.
This would contradict the prescribed-rank conclusion with bound \(\lfloor n/j\rfloor\) on those intervals and zero elsewhere.
This argument uses no independence across sizes.
The [affine comparison](Yin_C_F0510_v1.md#statement) now gives the asserted consequences by adding over the fixed list of blocks and taking differences modulo constants.

## Current assessment

[Selected decision](#decision-defect-reviewed)

## Assessment history

### Decision defect-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:16 |
| status | open |
| reason | The two pivot tests are intended to give the sample-scale estimate and the sublinear field-rank result. The proof and all its transfer steps await isolated independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Transpose defects](#statement) | All sample subsequences, arbitrary coupling, parity, growth and weak convergence. |
| argument | [Grid](#argument) | Preparation, heights and measurable initial projections. |
| support | [Quantitative bound](#quantitative) | Error after any prescribed sublinear rank and the original inverse. |
| support | [Pivots](#pivots) | Two determinant contributions, one-sided bounds and disk data. |
| support | [Targets](#plan) | Threshold inequalities and spatial costs. |
| support | [Conditional experiment](#selection) | Event order, extra linear visibility and original recovery. |
| support | [Skew part](#first) | Truncated common isometry and relative quadratic visibility. |
| support | [Ordered matching](#matching) | Threshold change, exceptional axes and projection of the two lines. |
| support | [Pivot transport](#second) | Symmetric column estimate without the second inverse height cost. |
| support | [Second recovery](#second-recovery) | Enlarged residual, annulus and unforced column. |
| support | [Conclusion](#finish) | Area, singular principal blocks, constants and random subsequences. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array hypotheses and planar scope. |
| dependency | [Ordinary estimates](Yin_C_F0502_v1.md#statement) | Strict algebraic tuples, visibility and singular tail. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Exact and nonzero projective sizes and centered comparison. |
| dependency | [Numerical preparation](Yin_C_F0545_v1.md#statement) | Coefficient scale, original arrays, exposed data and field ranks. |
| dependency | [Centers](Yin_C_F0545_v1.md#centers) | Deterministic threshold and retained marks. |
| dependency | [Sites](Yin_C_F0545_v1.md#sites) | Both correction ranges and unchanged conditioning. |
| dependency | [Enlarged visibility](Yin_C_F0545_v1.md#visibility) | Common-direction residual tests off sources and the area quantifiers. |
| dependency | [Rank-two test](Yin_C_F0544_v1.md#statement) | Skew norm and principal directional determinant. |
| dependency | [Skew comparison](Yin_C_F0544_v1.md#brown) | Projection, enlarged marks and additive constants. |
| dependency | [Principal change](Yin_C_F0509_v1.md#ordinary) | Deterministic approximation of ordinary inverse restrictions. |
| dependency | [Initial projections](Yin_C_F0524_v1.md#statement) | Full estimates from index two, in both orientations. |
| dependency | [Grid and heights](Yin_C_F0524_v1.md#heights) | Good fraction, singular approximation and degree bounds. |
| dependency | [Oscillation](Yin_C_F0500_v1.md#oscillation) | Integrated suprema of additional tests. |
| dependency | [Ordinary tests](Yin_C_F0523_v1.md#statement) | Source force, visibility and recovery axes. |
| dependency | [Alternatives](Yin_C_F0523_v1.md#selection) | Conditional event, label and packet quantifiers. |
| dependency | [Recovery](Yin_C_F0523_v1.md#recovery) | Two-column observations and dimension bounds. |
| dependency | [Wedge proof](Yin_C_F0523_v1.md#wedge) | Modified residual hypothesis for the second column. |
| dependency | [All coordinates](Yin_C_F0522_v1.md#statement) | Uniform conclusion on post-selected points with visible directions. |
| dependency | [Central cube](Yin_C_F0442_v1.md#statement) | Mark designations and exterior probability. |
| dependency | [Scalar deletion](Yin_C_F0525_v1.md#cube) | One changing channel and affine responses. |
| dependency | [Cofactor normalization](Yin_C_F0525_v1.md#scale) | Common scale on regular fibers and axes. |
| dependency | [Unforced column](Yin_C_F0525_v1.md#recovery) | Wedge extraction and normalization. |
| dependency | [Matching](Yin_C_F0473_v1.md#proof) | Comparison to a maximal member, product roots and eight deletions. |
| dependency | [Response identities](Yin_C_F0473_v1.md#responses) | Fixed-point linear and quadratic restrictions. |
| dependency | [Transfer](Yin_C_F0473_v1.md#transfer) | Uniformity across the fiber with fixed deletions. |
| dependency | [Sheet version](Yin_C_F0523_v1.md#labels) | Algebraic expressions and matching labels. |
| dependency | [Annulus](Yin_C_F0492_v1.md#statement) | Lower sampling and uniform transfer of scaled wedges. |
| dependency | [Area norms](Yin_C_F0506_v1.md#statement) | Exponential bounds after centering. |
| dependency | [Limit](Yin_C_F0506_v1.md#limit) | Passage from area convergence to every finite local norm. |

### Decision defect-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:25 |
| status | proved |
| reason | The independent review verifies the full quantitative estimate, the random-subsequence implication and the stated weak convergence consequences. The informal comparison to unspecified average discrepancy is omitted. As the review examples show, no bound on the full sample mean squared defect is implied or used. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Transpose defects](#statement) | All sample subsequences, arbitrary coupling, parity, growth and weak convergence. |
| argument | [Grid](#argument) | Preparation, heights and measurable initial projections. |
| support | [Quantitative bound](#quantitative) | Error after any prescribed sublinear rank and the original inverse. |
| support | [Pivots](#pivots) | Two determinant contributions, one-sided bounds and disk data. |
| support | [Targets](#plan) | Threshold inequalities and spatial costs. |
| support | [Conditional experiment](#selection) | Event order, extra linear visibility and original recovery. |
| support | [Skew part](#first) | Truncated common isometry and relative quadratic visibility. |
| support | [Ordered matching](#matching) | Threshold change, exceptional axes and projection of the two lines. |
| support | [Pivot transport](#second) | Symmetric column estimate without the second inverse height cost. |
| support | [Second recovery](#second-recovery) | Enlarged residual, annulus and unforced column. |
| support | [Conclusion](#finish) | Area, singular principal blocks, constants and random subsequences. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array hypotheses and planar scope. |
| dependency | [Ordinary estimates](Yin_C_F0502_v1.md#statement) | Strict algebraic tuples, visibility and singular tail. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Exact and nonzero projective sizes and centered comparison. |
| dependency | [Numerical preparation](Yin_C_F0545_v1.md#statement) | Coefficient scale, original arrays, exposed data and field ranks. |
| dependency | [Centers](Yin_C_F0545_v1.md#centers) | Deterministic threshold and retained marks. |
| dependency | [Sites](Yin_C_F0545_v1.md#sites) | Both correction ranges and unchanged conditioning. |
| dependency | [Enlarged visibility](Yin_C_F0545_v1.md#visibility) | Common-direction residual tests off sources and the area quantifiers. |
| dependency | [Rank-two test](Yin_C_F0544_v1.md#statement) | Skew norm and principal directional determinant. |
| dependency | [Skew comparison](Yin_C_F0544_v1.md#brown) | Projection, enlarged marks and additive constants. |
| dependency | [Principal change](Yin_C_F0509_v1.md#ordinary) | Deterministic approximation of ordinary inverse restrictions. |
| dependency | [Initial projections](Yin_C_F0524_v1.md#statement) | Full estimates from index two, in both orientations. |
| dependency | [Grid and heights](Yin_C_F0524_v1.md#heights) | Good fraction, singular approximation and degree bounds. |
| dependency | [Oscillation](Yin_C_F0500_v1.md#oscillation) | Integrated suprema of additional tests. |
| dependency | [Ordinary tests](Yin_C_F0523_v1.md#statement) | Source force, visibility and recovery axes. |
| dependency | [Alternatives](Yin_C_F0523_v1.md#selection) | Conditional event, label and packet quantifiers. |
| dependency | [Recovery](Yin_C_F0523_v1.md#recovery) | Two-column observations and dimension bounds. |
| dependency | [Wedge proof](Yin_C_F0523_v1.md#wedge) | Modified residual hypothesis for the second column. |
| dependency | [All coordinates](Yin_C_F0522_v1.md#statement) | Uniform conclusion on post-selected points with visible directions. |
| dependency | [Central cube](Yin_C_F0442_v1.md#statement) | Mark designations and exterior probability. |
| dependency | [Scalar deletion](Yin_C_F0525_v1.md#cube) | One changing channel and affine responses. |
| dependency | [Cofactor normalization](Yin_C_F0525_v1.md#scale) | Common scale on regular fibers and axes. |
| dependency | [Unforced column](Yin_C_F0525_v1.md#recovery) | Wedge extraction and normalization. |
| dependency | [Matching](Yin_C_F0473_v1.md#proof) | Comparison to a maximal member, product roots and eight deletions. |
| dependency | [Response identities](Yin_C_F0473_v1.md#responses) | Fixed-point linear and quadratic restrictions. |
| dependency | [Transfer](Yin_C_F0473_v1.md#transfer) | Uniformity across the fiber with fixed deletions. |
| dependency | [Sheet version](Yin_C_F0523_v1.md#labels) | Algebraic expressions and matching labels. |
| dependency | [Annulus](Yin_C_F0492_v1.md#statement) | Lower sampling and uniform transfer of scaled wedges. |
| dependency | [Area norms](Yin_C_F0506_v1.md#statement) | Exponential bounds after centering. |
| dependency | [Limit](Yin_C_F0506_v1.md#limit) | Passage from area convergence to every finite local norm. |
| review | [Independent review](../audits/reviews/Yin_R_F0549_v1.md#finding) | Independent review of the sublinear transpose rank theorem and the numerical skew determinant bound. |
