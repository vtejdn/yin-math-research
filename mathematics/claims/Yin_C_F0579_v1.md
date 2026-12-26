---
author: Yin
---

# Full exterior heights with one common marked site and auxiliary coordinates

The following deletion estimates for the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) allow a frozen correction of arbitrary size.
We use the [partial border](Yin_C_F0563_v1.md#border) before the [paired derivative](Yin_C_F0572_v1.md#isotropic).
The deletion size is either the active rank or one larger.
A second construction below gives an order twice the active rank with distinct auxiliary row and column sites.
Neither construction requires equality of the ordinary inverse and its transpose.
The second construction works without signed relations or joint observation hypotheses.

<a id="statement"></a>
## Principal and nonprincipal choices

The [nonprincipal conclusion](#different) uses two different auxiliary sites and the original ordinary assumptions.
The principal conclusion uses an extra common test on both orientations, with a choice between adjacent orders.
Both retain one full active block of changing coordinates in a [subsequent trial](#trial).

Use the [ordinary sites and array hypotheses](Yin_C_F0502_v1.md#statement), including (L-off), (D-trunc) and arbitrary coupling across sizes.
At a regular evaluation put \(M_0=M_{O,O}\) and \(L=M_0-K\) of order \(N=q|O|\), for a strictly expanding pencil of channel order \(q\).
As in the [ordinary exposure](Yin_C_F0563_v1.md#argument), require \(K\) to be measurable in the evaluation and the data frozen before the remaining product of marks.
In the principal assertion the [usual range conditions](Yin_C_F0502_v1.md#statement) can be replaced by the common output tests below.
The marked coefficient in fixed channel coordinates is supported in the first \(r\) rows and columns, with an invertible block there.
Use the block and its inverse bounded on the compact regular regions under consideration.
For the principal assertion, on a member of the experiment require
\[
             \det L\ne 0,\qquad M_0^{\mathsf T}=\tau M_0,\qquad
                                      \tau\in\{1,-1\}
\]
with a fixed sign.
In particular no sign is imposed on \(K\).
The principal argument also applies if the equality on \(M_0\) is weakened to
\[
             \operatorname{ran}(M_0-\tau M_0^{\mathsf T})
                                      \subseteq \mathcal E
\]
for the output space below, provided all retained trial changes obey
\(\Delta M_0=\tau(\Delta M_0)^{\mathsf T}\).
The mark graph may be restricted before the remaining independent draws if it retains the same cut, weight and probability bounds.
The conclusion under the weakened equality only needs the signed difference and the common equation modulo the indicated space.

We use an output space \(\mathcal E\) containing both \(\operatorname{ran} K\) and \(\operatorname{ran} K^{\mathsf T}\), the [single-frame polynomial test modulo this space](Yin_C_F0545_v1.md#visibility) for the stated fixed widths, degrees and bounded sets of sources, and \(\|M_0\|\le n^3\).
Require \(n-o(n)\) [available sites](Yin_C_F0523_v1.md#proof) fixed before revealing the remaining product to miss the initial interval and to have projection norm onto \(\mathcal E\) at most \(1/2\) on the union of any required bounded number of their coordinate blocks.
Use measurable tests on the members, with the stated almost-sure and vanishing-area qualifications for their availability.
For the usual frozen ranges one can take
\(\mathcal E=(\mathcal J+\overline{\mathcal J})\otimes\mathbb C^q\).
Indeed choose the sites from the [enlarged site preparation](Yin_C_F0545_v1.md#statement) with \(r_n=0\).
Its polynomial estimate allows the larger space there, hence also the displayed smaller one.
This use needs neither small numerical error in that result nor its scalar mark conclusion.
For the source projection remove \(o(n)\) sites by the trace bound on the smaller frozen space as in the available site construction.

Let \(b=\log n\), let \(\nu_1\le\cdots\le\nu_N\) be the singular values of \(L\) and put
\[
       a_j=\max(1,\nu_j^{-1}),\qquad H_j=|\det L|\prod_{i\le j}a_i .
\]
Choose
\[
 h=\max\big(\{i\in[1,r]:a_i>e^{2b^4}a_{i+1}\}\cup\{0\}\big).
\]
Take \(R=r\) if \(r-h\) is even and \(R=r+1\) otherwise.
For \(R=r\) let \(I\) be the first \(r\) coordinates at one target site.
For \(R=r+1\) add the first coordinate of a different target site.
If \(q>r\), using the first \(r+1\) coordinates of a single site is another option.
Let \(d\) be the number of target sites, with ordered distinct tuples.
For each fixed \(\eta>0\) the bound is
\[
 \#\left\{I:\ |\det L_{\widehat I,\widehat I}|
      \le e^{-C_r b^4}H_R\right\}<\eta n^d,\qquad C_r=10(r+2)^2 .       \tag{1}
\]
Under the stated tests this holds almost surely eventually on the specified event, at a fixed regular evaluation or simultaneously on the retained sheets off vanishing base area as in the [full exterior estimate](Yin_C_F0563_v2.md#statement).
For \(r=1\) the two-site option consists of two complete marked blocks.
For the positive sign, the [odd-order calculation](#odd) below permits \(R=r\) also when \(a_r\le e^{b^4}\).
In general (1) leaves open the single prescribed order \(r\) in the remaining cases where the rule chooses \(r+1\).

<a id="argument"></a>
<a id="designation"></a>
## Two trial sites away from the target

We use the [two-center cube](Yin_C_F0572_v1.md#cube).
The trial sites \(j_1,j_2\) have a total of \(t=2r\) marked coordinates.
Designations are imposed separately on every member of the event before finding the cube.
Use \(H\) for the first \(h\) coordinates at \(j_1\), \(P\) for the other \(t-h\) trial coordinates and \(E=L_{\widehat H,\widehat H}\).
The notation \(H\) for this set is distinct from the numerical heights \(H_j\).
Write
\[
             p=R-h=2s,\qquad \Lambda=\prod_{j=h+1}^R a_j .
\]
The following conditions can be imposed on all but \(10^{-3}n^2\) ordered distinct available trial pairs.

First require
\[
                         |\det E|\ge e^{-3b^3}H_h .                     \tag{2}
\]
This is immediate for \(h=0\).
For \(h>0\) both leading \(h\)-frames have residual below \(e^{-b^4}\).
The determinant of their restrictions to \(H\) has modulus above \(e^{-b^3}\) for each frame except on an arbitrarily small fixed fraction by the [polynomial site test](Yin_C_F0539_v1.md#statement).
In the order-\(h\) exterior power of \(L^{-1}\), the leading term at this principal coordinate therefore has modulus at least \(e^{-2b^3}\prod_{i\le h}a_i\), and the rest has norm at most \(e^{-2b^4}\prod_{i\le h}a_i\).
Jacobi's complementary minor identity gives (2).
For \(p=0\) this argument applied directly at the target proves (1).

Suppose \(p>0\), and let \(e\) insert the \(P\) coordinates into the space of \(E\).
Choose \(p\) coordinates in \(P\) by an insertion \(J_0:\mathbb C^p\rightarrow\mathbb C^{t-h}\).
For \(h>0\) one has \(p\le r\), so use just the first \(p\) coordinates of \(j_2\).
For \(h=0\) use the first \(p\) trial coordinates in site order.
With both matrices below padded by zero on \(H\), put
\[
                   U=-E^{-1}e,\qquad \widetilde U=-E^{-\mathsf T}e .
\]
Require
\[
             s_{\min}(UJ_0),\ s_{\min}(\widetilde UJ_0)
                                         \ge e^{-2b^4}a_R .            \tag{3}
\]
For \(a_R\le e^{b^4}\), use the force bound on the padded columns.
The residual under \(L\), respectively \(L^{\mathsf T}\), is supported on the trial sites and equals the negative inserted vector on \(P\).
The complementary projection off \(\mathcal E\) gives minimum stretch at least \(1/(2n^3)\).

For \(a_R>e^{b^4}\) the \(p\)-th decreasing singular value of \(E^{-1}\) is at least \(\nu_R^{-1}\).
In fact the padded inverse differs from \(L^{-1}\) by rank at most \(h\) by the inverse block formula.
Intersect the leading \(R\) right singular space of \(L^{-1}\) with the kernel of this difference.
The dimension is at least \(p\) and the minimum stretch of the padded inverse there is at least \(\nu_R^{-1}\).
The first \(p\) paired singular vectors of \(E,E^{\mathsf T}\) in increasing order, padded by zeros, have residual at most \(e^{-b^4}\) off the first trial site for the respective equations.
For each fixed passing first site, test their restrictions to the indicated \(p\) coordinates at the second site, with an arbitrarily small fixed exceptional fraction.
For \(h=0\) the frames are independent of the trial choice, so use the [one- or two-site test](Yin_C_F0572_v1.md#tests) directly.
The restriction determinants exceed \(e^{-3b^3}\) in modulus and the operator norms are at most one, so the minimum stretches exceed \(e^{-3b^3}\).
Projecting the two inverse expansions onto the corresponding \(p\) left singular directions proves (3).
All choices of singular frames can use Borel bases in ties.
Finally the definition of \(h\) gives
\[
               \Lambda\le e^{p(p-1)b^4} a_R^p                          \tag{4}
\]
by multiplying \(a_j\le e^{2(R-j)b^4}a_R\) for \(h<j\le R\).
This includes \(R=r+1\), since the comparison at \(r\) is then available.

<a id="cube"></a>
## A common table on a fixed stratum

Fix \(h\) and a regular evaluation.
We prove a probability bound \(n^{-6}\) for failure of (1) on this stratum together with the member tests, for large \(n\).
The case \(p=0\) was already settled, so assume \(p>0\).
Use the following fixed choices from the [common list argument](Yin_C_F0572_v1.md#elimination).
Put
\[
 l=\sum_{v=1}^R\binom Rv^2,\qquad
 m=(2t+1)(l+1),\qquad m'=m L_0,\qquad
 m\,2^{-L_0}<\tfrac12(\eta/2)^{2^m}.
\]
Use \(0<\eta<1\), packet length \(k>4\cdot 2^{m'}(8+4)\), source bounds through \(2+4km'\), widths through \(2t(m+2)\) and degrees through \(2R(l+1)\), with sufficiently small fixed fractions.
The size tests include at least \(0.99n\) available sites.

If the probability bound failed, impose the [mark cuts](Yin_C_F0441_v1.md#statement) for the marked letter at fraction \(1/1000\) and the upper count there, with exponentially small loss.
Freeze the data in the [ordinary order](Yin_C_F0563_v1.md#argument), keeping probability at least \(n^{-8}\) on the remaining product.
This freezes \(K\), without conditioning the product law on any transpose identity.
Apply the two-center cube with (2) and (3), take a successful exterior member and use the grouping in the common list argument.
At each corner at least \(\eta n^d/2\) bad lists avoid the centers and all changed leaves.
The box inequality on the \(m\) groups gives a choice of two distinct strings per group with at least
\(\alpha n^d,\ \alpha=(\eta/2)^{2^m}/2\), common bad lists.
On each resulting axis both trial sites have disjoint nonempty changes and minimum column stretch at least \(c/n\), with the supports disjoint also across axes.

Choose a corner maximizing \(H_R(L)\) as base, and reverse axes to put it at zero.
All quantities in (2)–(4) now refer to this base.
Writing \(L(x)\) for the matrix at a corner, for every common bad \(I\) we have
\[
       \left|\frac{\det L(x)_{\widehat I,\widehat I}}{\det E}\right|
                \le e^{-C_r b^4+3b^3}\Lambda .                         \tag{5}
\]
In trial coordinates followed by their complement write
\[
 L(x)=\begin{pmatrix}A_*&b_*(x)\\c_*(x)&D_*\end{pmatrix}.
\]
Only the two borders vary and their differences are transposes with sign \(\tau\).
Let \(J:\mathbb C^{t-h}\rightarrow\mathbb C^t\) insert the \(P\) coordinates.
In the space of \(E\) define
\[
 B(x)=[\,A_*J\ \ b_*(x)\,],\quad C(x)=\binom{J^{\mathsf T} A_*}{c_*(x)},
 \quad D=e^{\mathsf T}E^{-1}e .
\]
For a target restriction \(\pi\) in that space the [border identity](Yin_C_F0563_v1.md#border) gives the quotient in (5) up to sign as
\[
 \det\begin{pmatrix}
 A_*-B E^{-1}C&-B E^{-1}e&Y(x)\\
 -e^{\mathsf T}E^{-1}C&-D&T\\
 F(x)&Q&R_I
 \end{pmatrix},\qquad
 \begin{array}{ll}
 F=-\pi E^{-1}C,&Y=-B E^{-1}\pi^{\mathsf T},\\
 Q=-\pi E^{-1}e,&T=-e^{\mathsf T}E^{-1}\pi^{\mathsf T},\\
 R_I=-\pi E^{-1}\pi^{\mathsf T}.
 \end{array}                                                         \tag{6}
\]
The three block sizes are \(t,t-h,R\).
The identity follows by the same expansion in the trial and target slots, which does not require the two slot counts to agree.

<a id="forces"></a>
## Equal variations of the fresh observations

Write \(F(x)=F^0+\sum x_j F^j\) and \(Y(x)=Y^0+\sum x_j Y^j\).
Use the two [padded lists](Yin_C_F0563_v1.md#frames) with the constant term and individual differences.
Specifically use \(U,\widetilde U\) above and
\[
 V(x)=\binom{[\,I_h\ \ 0\,]}{-E^{-1}C(x)+eJ^{\mathsf T}},
 \qquad
 \widetilde V(x)=\binom{[\,I_h\ \ 0\,]}{-E^{-\mathsf T}B(x)^{\mathsf T}+eJ^{\mathsf T}} .
\]
The observed rows give \(Q,T^{\mathsf T},F(x),Y(x)^{\mathsf T}\), respectively.
The bottom blocks of \(V^0,\widetilde V^0\) vanish on their last \(t-h\) columns, since \(C(0)J=Ee\) and \(J^{\mathsf T}B(0)=e^{\mathsf T} E\).

Let \(Z\) be an isometry onto the combined span.
For a combination \(v\) with coefficients \(u,\tilde u\) on \(U,\widetilde U\) and \(b_j,\tilde b_j\) on the positive differences \(V^j,\widetilde V^j\), with arbitrary coefficients on the two constant lists, there is a vector \(w_H\) supported on \(H\) such that, modulo \(\mathcal E\),
\[
  M_0(0)v=
  w_H-e(u+\tau\tilde u)-\sum_j C^j(b_j+\tilde b_j).                     \tag{7}
\]
Here \(C^j=C(e_j)-C(0)\), and terms on the space of \(E\) use zero padding.
Indeed on these rows the residuals under \(L(0)\) are \(-e,0,-C^j\) for the first list, and those under \(L(0)^{\mathsf T}\) are \(-e,0,-\tau C^j\) for the second.
Multiply the second equation by \(\tau\) when passing to \(M_0(0)\).
This proves (7) for every representation and gives zero residual modulo \(\mathcal E\) for \(Z\) off the sources.

The source projection bound, disjoint supports and \(\|M_0(0)\|\le n^3\) show that the map \(v\mapsto b_j+\tilde b_j\) is well defined and has norm at most \(C n^4\).
It vanishes on the constant lists, \(U,\widetilde U\) and all other differences.
In the formal \(R\) rows of \(Z\) one may therefore translate \(F^j\) and \((Y^j)^{\mathsf T}\) by the same arbitrary matrix \(G\), fixing the other observations, at cost at most \(C n^4\|G\|\).
Compose each row of \(G\) with this coefficient map and with \(Z\) to obtain the translating row.
No lower bound on the nonzero singular values of the combined list is needed.

<a id="derivative"></a>
## A derivative with two different orders

Expand (6) in minors of an unrestricted formal \(R_I\) on the corners of weight at most \(2t+1\).
Use the [maximum minor argument](Yin_C_F0563_v1.md#elimination).
Choose a largest absolute minor \(\Delta\) of the actual rank of the \(l\) nonempty columns at the target, with the empty convention.
Append the empty column and a row \(x\) supported on a group of \(2t+1\) fresh axes, disjoint from the at most \((2t+1)l\) positive axes used in the chosen rows.
Denote the appended determinant by \(\mathcal H_x\).
For a polynomial \(P\) let \(P^\circ\) be substitution of the formal rows of \(Z\) for the observations, and use Euclidean coefficient norm.
At any common bad list using that choice, (5) and maximality give
\[
      |\mathcal H_x(\text{list})|\le C e^{-C_r b^4+3b^3}\Lambda
                                                   |\Delta^\circ|_c . \tag{8}
\]
Indeed the last column may be replaced at the list by the full determinant values, and all its cofactors there are bounded by \(|\Delta(\text{list})|\).
The degree count in the [two-site elimination](Yin_C_F0572_v1.md#elimination) applies separately to the site blocks.
A minor using \(u,v\) rows and columns of a block of size \(j\) has coefficient of degree \(2j-u-v\) in that block.

In the appended row only, translate \(F,Y^{\mathsf T}\) by the same \(G=[G_H,G_P]\).
Here the columns are indexed by \(H,P\).
At \(x=0\) and before setting the translation equal to zero extract the coefficient of \(\zeta^{2h} z^p\), using
\[
                  G_H=\zeta\binom{I_h}{0},\qquad
                  G_P=z\binom{0}{P_0 W^{\mathsf T}},
\]
where \(P_0\) inserts the last \(s\) coordinates in \(\mathbb C^p\) and \(W\) is an isometry of size \((t-h)\)-by-\(s\) chosen below.
The exponent \(2h\) uses the \(H\) trial rows and columns in the two opposite corner blocks and the first \(h\) target columns and rows.
There is just one such selection, up to its determinant sign.
Delete those rows and columns.
The remaining trial corner at \(x=0\) is
\[
       \begin{pmatrix}0&-I\\-I&-D\end{pmatrix},
       \qquad
       \begin{pmatrix}0&-I\\-I&-D\end{pmatrix}^{-1}
                           =\begin{pmatrix}D&-I\\-I&0\end{pmatrix}.
\]
This follows from \(C(0)J=Ee\), \(J^{\mathsf T}B(0)=e^{\mathsf T}E\) and \(e^{\mathsf T}Ee=J^{\mathsf T} A_*J\).
The constant observations on these remaining trial coordinates are zero in \(F,Y^{\mathsf T}\).
Thus, writing \(Q_1,T_1,R_1\) for the restrictions to the last \(p\) target indices, the residual determinant up to sign is
\[
       \det\big(R_1+z Q_1 W P_0^{\mathsf T}+z P_0 W^{\mathsf T} T_1
                        -z^2 P_0 W^{\mathsf T}D W P_0^{\mathsf T}\big). \tag{9}
\]

We can choose \(W=J_0 W_0\) with \(W^{\mathsf T}D W=0\).
For completeness every complex \(2s\)-square matrix \(B_0\) vanishes as a bilinear form on an \(s\)-plane.
Induct from size zero.
It suffices by density and compactness of the orthonormal frames to treat \(B_0\) and \(B_0-B_0^{\mathsf T}\) both invertible.
The exceptional conditions are zeros of nonzero determinant polynomials, as an invertible alternating matrix shows.
Choose an eigenvector \(v\) of \((B_0^{\mathsf T})^{-1}B_0\), with eigenvalue \(\lambda\ne1\).
Then \(v^{\mathsf T}B_0 v=0\), and the two linear orthogonality conditions against \(v\) coincide because \(B_0 v=\lambda B_0^{\mathsf T}v\) and \(\lambda\ne0\).
The form descends on the common hyperplane modulo the line of \(v\).
Lift the \((s-1)\)-plane given by induction and take its full preimage in the hyperplane.
Apply this construction to \(J_0^{\mathsf T}D J_0\) and take an orthonormal basis \(W_0\).

Now the coefficient of \(z^p\) in (9) is, up to sign,
\[
                 \det[Q_1 W,P_0]\det[T_1^{\mathsf T} W,P_0] .          \tag{10}
\]
Indeed the linear matrix factors through the two displayed matrices and the permutation exchanging their two column blocks.
The result is independent of every entry of formal \(R_I\).
Consequently this coefficient extraction kills all nonempty minor columns, by linear independence of the unrestricted minors.
On the appended determinant at zero it gives (10) times \(\pm\Delta\).

The two factors in (10) need not be equal and the same formal rows are used for both.
Their individual coefficient norms after substitution are bounded below by \(c\|\wedge^s(UW)\|\) and \(c\|\wedge^s(\widetilde U W)\|\), respectively.
For each factor separately take the first \(s\) of the remaining formal rows to be the adjoint of an orthonormal basis of the corresponding range composed with \(Z\).
These entries have modulus at most one.
The coefficient norm of a product is bounded below by a fixed positive multiple of the product of the norms, by compactness in fixed dimensions and degrees and absence of zero divisors.
By (3) and (4) the resulting lower bound for the extracted polynomial is
\[
              c e^{-(p(p-1)+2p)b^4}\Lambda|\Delta^\circ|_c .          \tag{11}
\]

On any nonzero fresh corner, perform precisely the same extraction before specializing the translations to zero.
By (7) we can implement it in one active fresh difference through the formal rows of \(Z\), leaving the old rows of the table fixed.
Its coefficient norm is at most \(C n^{4(2h+p)}|\mathcal H_x^\circ|_c\).
The extracted polynomial varies with the fresh binary variables with degree at most \(2t\), counting one for each first block row and column of (6), and two at their intersections.
Its alternating difference on the \(2t+1\) axes vanishes.
Therefore (11) gives the same lower bound up to a fixed polynomial loss for some nonempty \(\mathcal H_x^\circ\).

There are boundedly many choices of minors, groups and appended rows.
For the nonzero appended polynomials use the one- or two-site test on \(Z\), with fractions summing to less than \(\alpha/2\).
At a remaining common bad list the chosen \(|\Delta^\circ|_c\) is positive and the observed value of the indicated appended polynomial exceeds \(e^{-3b^3}\) times its norm.
This contradicts (8).
The resulting probability bound on each of the finitely many strata gives (1) by summation and the [area argument](Yin_C_F0563_v1.md#area).
Only the tests already imposed on members use their own eventual or vanishing-area guarantees.

<a id="odd"></a>
## Positive sign with a bounded last inverse scale

When \(\tau=1\) and \(a_r\le e^{b^4}\), take \(R=r\) even if \(p=r-h=2s+1\) is odd.
Stratify the event also by this last-scale test.
Now (4) gives \(\Lambda\le e^{p^2 b^4}\).
It suffices to obtain a polynomial lower bound in place of the factor multiplying \(|\Delta^\circ|_c\) in (11).

Keep (2), (5)–(8) and the extraction of \(\zeta^{2h}\).
Take a \((t-h)\)-by-\(s\) isometry \(W\) with \(W^{\mathsf T}DW=0\), using any \(2s\) coordinates as above.
Choose a unit vector \(w\) satisfying
\[
             W^*w=0,\qquad W^{\mathsf T}Dw=0,\qquad W^{\mathsf T}D^{\mathsf T}w=0 .
\]
This imposes at most \(3s\) complex linear conditions in \(t-h=r+p\ge 2p\) coordinates.
On the remaining \(p\) target rows use the translation
\[
              zP_0W^{\mathsf T}+y e_{s+1}w^{\mathsf T}
\]
with \(P_0\) the last \(s\) slots, extracting \(z^{2s}y\).
The quadratic term of (9) in these variables contains only \(y^2\), so this coefficient uses exactly the \(p\) linear factors and kills every nonempty minor column.
In (7) the map to \(u+\tilde u\) has norm at most \(2n^3\).
Consequently at cost \(O(n^3)\) we may prescribe the same \(p\)-by-\((t-h)\) formal value for \(Q_1\) and \(T_1^{\mathsf T}\), having first \(s\) rows \(W^*\), next row \(w^*\) and remaining rows zero.
Then the linear matrix in (9) has the two off-diagonal \(s\)-blocks \(zI_s\) between the first and last slots and the scalar \(2y\) on the middle slot.
The coefficient has modulus two.
This also covers \(s=0\).
The fixed degree gives the required polynomial lower bound, and the same product estimate, fresh interpolation and site test prove (1) at order \(r\).

<a id="different"></a>
## One common marked block and two different auxiliary sites

There is a second way to retain the entire exterior height.
It allows the original two ordinary range conditions with the correction frozen, arbitrary ordinary transpose behavior and the same marked block.
Use invertible evaluations of \(L\) throughout this assertion.
No combined-frame hypothesis is needed.
In this assertion take the [ordinary force tests](Yin_C_F0523_v1.md#statement) and the separate polynomial tests in each orientation under the original hypotheses.
The correction uses the two original ordinary ranges, with the conjugated range for the transposed system.
Write \(I_i\) for the first \(r\) coordinates at site \(i\).
For \(R=2r\), delete \(I_i,I_j\) on the row side and \(I_i,I_k\) on the column side.
Then (1) holds for this determinant, counting ordered distinct triples with \(d=3\).
This only claims a nonprincipal minor.

Indeed take \(t=2r,\ h=0,\ E=L(0)\), and let \(U=-E^{-1}e,\ \widetilde U=-E^{-\mathsf T}e\) for insertion of both trial blocks.
Use the [center designation](Yin_C_F0572_v1.md#tests) in both orientations, with each decreasing singular value of the two matrices at least \(e^{-b^4-4b}a_i\) at its respective index \(1\le i\le 2r\).
That proof uses the separate leading tests and force bounds and works in each orientation without a transpose identity.
Apply the [cube and grouping](#cube) with triples as the target lists, requiring the two separate designations with total loss less than \(10^{-3}n^2\).
Use the same fixed source and polynomial degree bounds there, including tests in each orientation on the corresponding lists and isometries of smaller widths.
In this argument use no stratum restriction and take \(h=0\) irrespective of the numerical gaps.
Excluding boundedly many sites now costs \(O(n^2)\) triples.
At the maximizing base the common bad triples would still satisfy (5), with \(\Lambda=\prod_{i\le 2r}a_i\).

In (6) use restriction to \((I_i,I_k)\) on the left of \(E^{-1}\), and insertion of \((I_i,I_j)\) on its right.
This is the same border expansion with the two sets of target slots indicated separately.
Let \(W\) be an isometry of the first \(r\) right singular columns of \(U\) in decreasing order, and \(W'\) an isometry of width \(r\) into \(\ker((DW)^{\mathsf T})\).
Then
\[
      (W')^{\mathsf T}DW=0,\qquad
      \|\wedge^r(UW)\|\,\|\wedge^r(\widetilde U W')\|
                              \ge e^{-2r(b^4+4b)}\Lambda .              \tag{12}
\]
The second volume is at least the product of the last \(r\) singular values of \(\widetilde U\), by restriction of its \(r\)-th exterior power to a unit simple vector.

For \(\pi_i\) restricting to \(I_i\), the two determinants
\[
                  \det(\pi_i U W),\qquad \det(\pi_i \widetilde U W')
\]
have modulus above \(e^{-b^3}\) times their respective full volumes except on separate arbitrarily small fixed fractions.
Use the [single-frame polynomial test](Yin_C_F0539_v1.md#statement) after orthonormalizing each range, allowing the two trial sites as sources.
Thus one can fix an \(i\) passing both tests with at least \(\alpha n^2/2\) common bad pairs \((j,k)\), by taking the total loss in \(i\) below \(\alpha n/2\).

Now keep all observations at \(i\) fixed.
Use the [two separate padded lists](Yin_C_F0563_v1.md#frames) for the individual differences, taking their observed rows at \(k\) for \(F,Q\) and at \(j\) for \(Y^{\mathsf T},T^{\mathsf T}\).
The two transformations each have inverse cost \(O(n^5)\) by the disjoint forces in their respective equations.
Each table column has a fixed homogeneous degree in each of the two variable site blocks, counting the unused target rows at \(k\) and columns at \(j\).
The two-site bound in the [polynomial test argument](Yin_C_F0572_v1.md#tests) applies even with different frames at the two sites, by applying the individual tests successively.

In the fresh row translate \(F\) by \(zP_0(W')^{\mathsf T}\) and \(Y^{\mathsf T}\) by \(zP_0 W^{\mathsf T}\), where \(P_0\) inserts the last \(r\) of the \(2r\) slots.
These translations only use the two distinct variable site blocks.
At zero the quadratic term vanishes by (12) and the coefficient of \(z^{2r}\) equals
\[
              \pm\det(\pi_i U W)\det(\pi_i\widetilde U W').
\]
Indeed the linear matrix \(QWP_0^{\mathsf T}+P_0(W')^{\mathsf T}T\) factors through \([QW,P_0]\) and \([T^{\mathsf T}W',P_0]\) as in (10).
This gives a lower bound \(e^{-2b^3-2r(b^4+4b)}\Lambda|\Delta^\circ|_c\) for the extracted polynomial, since the two scalar factors are already fixed.
The same fresh interpolation, maximal minor and one-site tests in succession give the contradiction to (8), using the smaller common fraction \(\alpha/2\).
A polynomial of degree zero in either site needs no test there.
Summation and the area argument are unchanged.

<a id="trial"></a>
## Passing to another cube

Use (1) at a specified point with a fixed stratum in a subsequent trial.
The main site contributes all \(r\) changing coordinates.
At \(R=r+1\) the extra coordinate can be held fixed by fixing the entire additional star, as in the [smaller trial in the paired argument](Yin_C_F0572_v1.md#primary).
For \(r=1,\ R=2\) with two distinct sites in the principal variant one can vary both stars instead.
For the nonprincipal variant, fix the two additional stars and vary the common star alone.
In each case fix all marks incident to these sites across the exterior event.
In the one-changing-star construction with two auxiliary sites, choose three disjoint sets of size \(\lfloor n/5\rfloor\) for the centers and a fourth for the leaves.
The tuple choice costs at most \(n^3\) and fixing the auxiliary stars costs no further power by averaging.
The [one-row cube](Yin_C_F0572_v1.md#cube) uses the same packet estimates with exponent \(B_0+4\).
Indeed after fixing the three sites with degree and designation tests the retained mass is at least \(n^{-B_0-3}\).
The packet collision bound is \(m n^{-k/2}\), smaller than half the box probability lower bound \(n^{-(B_0+3)2^m}\) with the same packet length, for all large sizes.
The degree cut and the product of the three sets permit the tuple choice when the total lost fraction is below \(10^{-3}\).
The [ordered comparison after deleting the stars](Yin_C_F0572_v1.md#primary) works unchanged for three fixed sites, since the remaining set still has size at least \(0.9n\) and inherits the required cuts.

Order the row and column coordinates of the deletion first in their respective spaces.
The lower right matrix \(D_*\) is independent of the trial axes, and both borders are common over the exterior event.
By Cramer's rule both response matrices \(f=-D_*^{-1}c_*,\ g=-b_*D_*^{-1}\) have entries bounded by \(e^{C_r b^4}\) at the point.
For \(S=A_*+b_* f\), \(S^{-1}\) is the corresponding submatrix of \(L^{-1}\) with row and column choices interchanged.
Thus the [intermediate exterior height proof](Yin_C_F0572_v1.md#heights) applies to both constructions, since restriction and insertion are contractions.
For \(a\le r\) the order-\((R-a)\) minor of \(S\) complementary to its first \(a\) common coordinates, multiplied by \(\det D_*\), gives up to sign the principal deletion of those \(a\) coordinates.
In particular at a large gap at \(a\), the same leading frame designation gives the [principal pivot bound](Yin_C_F0571_v1.md#primary).
All displayed bounds at the trial point have the same polynomial logarithmic loss as there.
The [bordered determinant formula](Yin_C_F0504_v1.md#heights) allows different row and column sets.
Its degree bounds require the indicated algebraic realization of the correction, in addition to the measurable frozen data sufficient for the pointwise estimate.

## Current assessment

[Selected decision](#decision-auxiliary-reviewed)

## Assessment history

### Decision auxiliary-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:16 |
| status | open |
| reason | Separate observations at two different auxiliary sites are proposed to preserve the full inverse volume without a joint site test. The additional principal alternative uses a common output estimate and a choice of deletion order. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Full exterior estimates](#statement) | Both choices of principal order, the positive-sign improvement, the original nonprincipal setting and the subsequent trial. |
| argument | [Trial sites](#argument) | Whole argument starting with the principal designation. |
| support | [Common bad lists](#cube) | Exposure and common target determinant. |
| support | [Shared forces](#forces) | Equal variations in the combined span. |
| support | [Two orders](#derivative) | Fresh derivative and preservation of both volumes. |
| support | [Odd remainder](#odd) | Positive sign at bounded last scale. |
| support | [Two auxiliary sites](#different) | Unconditional nonprincipal version with no sign constraint. |
| support | [Subsequent trial](#trial) | Compatibility with a new cube and the intermediate heights. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [border identity](Yin_C_F0563_v1.md#border) | Partially deleted determinant identity. |
| dependency | [paired derivative](Yin_C_F0572_v1.md#isotropic) | Isotropic differentiation of the trial determinant. |
| dependency | [usual range conditions](Yin_C_F0502_v1.md#statement) | Array, pencil and ordinary range tests. |
| dependency | [ordinary order](Yin_C_F0563_v1.md#argument) | Frozen data and original product. |
| dependency | [single-frame polynomial test modulo this space](Yin_C_F0545_v1.md#visibility) | Conditional visibility with an enlarged output space. |
| dependency | [available sites](Yin_C_F0523_v1.md#proof) | Selection of sources and their projection bound. |
| dependency | [enlarged site preparation](Yin_C_F0545_v1.md#statement) | Enlarged preparation for the two original ranges. |
| dependency | [full exterior estimate](Yin_C_F0563_v2.md#statement) | Pointwise and area quantifiers. |
| dependency | [one-row cube](Yin_C_F0572_v1.md#cube) | Trial cube on one or two stars. |
| dependency | [single-frame polynomial test](Yin_C_F0539_v1.md#statement) | Leading and full polynomial tests. |
| dependency | [polynomial test argument](Yin_C_F0572_v1.md#tests) | Bihomogeneous paired observations. |
| dependency | [two-site elimination](Yin_C_F0572_v1.md#elimination) | Common lists, sizes and degrees. |
| dependency | [mark cuts](Yin_C_F0441_v1.md#statement) | Counts, independent candidates and cut requirements. |
| dependency | [two separate padded lists](Yin_C_F0563_v1.md#frames) | Padded inverse columns in each orientation. |
| dependency | [maximum minor argument](Yin_C_F0563_v1.md#elimination) | Linear table and maximal minors. |
| dependency | [area argument](Yin_C_F0563_v1.md#area) | Passing to all sheets off vanishing area. |
| dependency | [ordinary force tests](Yin_C_F0523_v1.md#statement) | Residual bound for the nonprincipal construction. |
| dependency | [ordered comparison after deleting the stars](Yin_C_F0572_v1.md#primary) | Selection with auxiliary sites frozen. |
| dependency | [intermediate exterior height proof](Yin_C_F0572_v1.md#heights) | Comparison by compression of the ordinary inverse. |
| dependency | [principal pivot bound](Yin_C_F0571_v1.md#primary) | Principal coordinate on a gap disk. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Fixed field degrees. |

### Decision auxiliary-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:26 |
| status | proved |
| reason | The nonprincipal determinant retains the common active block and both inverse volumes by varying the other two site slots separately. The principal calculation uses the last large gap to select its order. Independent review confirms both uses at invertible evaluations, with the additional algebraic realization needed for polynomial heights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Full exterior estimates](#statement) | Both choices of principal order, the positive-sign improvement, the original nonprincipal setting and the subsequent trial. |
| argument | [Trial sites](#argument) | Whole argument starting with the principal designation. |
| support | [Common bad lists](#cube) | Exposure and common target determinant. |
| support | [Shared forces](#forces) | Equal variations in the combined span. |
| support | [Two orders](#derivative) | Fresh derivative and preservation of both volumes. |
| support | [Odd remainder](#odd) | Positive sign at bounded last scale. |
| support | [Two auxiliary sites](#different) | Unconditional nonprincipal version with no sign constraint. |
| support | [Subsequent trial](#trial) | Compatibility with a new cube and the intermediate heights. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [border identity](Yin_C_F0563_v1.md#border) | Partially deleted determinant identity. |
| dependency | [paired derivative](Yin_C_F0572_v1.md#isotropic) | Isotropic differentiation of the trial determinant. |
| dependency | [usual range conditions](Yin_C_F0502_v1.md#statement) | Array, pencil and ordinary range tests. |
| dependency | [ordinary order](Yin_C_F0563_v1.md#argument) | Frozen data and original product. |
| dependency | [single-frame polynomial test modulo this space](Yin_C_F0545_v1.md#visibility) | Conditional visibility with an enlarged output space. |
| dependency | [available sites](Yin_C_F0523_v1.md#proof) | Selection of sources and their projection bound. |
| dependency | [enlarged site preparation](Yin_C_F0545_v1.md#statement) | Enlarged preparation for the two original ranges. |
| dependency | [full exterior estimate](Yin_C_F0563_v2.md#statement) | Pointwise and area quantifiers. |
| dependency | [one-row cube](Yin_C_F0572_v1.md#cube) | Trial cube on one or two stars. |
| dependency | [single-frame polynomial test](Yin_C_F0539_v1.md#statement) | Leading and full polynomial tests. |
| dependency | [polynomial test argument](Yin_C_F0572_v1.md#tests) | Bihomogeneous paired observations. |
| dependency | [two-site elimination](Yin_C_F0572_v1.md#elimination) | Common lists, sizes and degrees. |
| dependency | [mark cuts](Yin_C_F0441_v1.md#statement) | Counts, independent candidates and cut requirements. |
| dependency | [two separate padded lists](Yin_C_F0563_v1.md#frames) | Padded inverse columns in each orientation. |
| dependency | [maximum minor argument](Yin_C_F0563_v1.md#elimination) | Linear table and maximal minors. |
| dependency | [area argument](Yin_C_F0563_v1.md#area) | Passing to all sheets off vanishing area. |
| dependency | [ordinary force tests](Yin_C_F0523_v1.md#statement) | Residual bound for the nonprincipal construction. |
| dependency | [ordered comparison after deleting the stars](Yin_C_F0572_v1.md#primary) | Selection with auxiliary sites frozen. |
| dependency | [intermediate exterior height proof](Yin_C_F0572_v1.md#heights) | Comparison by compression of the ordinary inverse. |
| dependency | [principal pivot bound](Yin_C_F0571_v1.md#primary) | Principal coordinate on a gap disk. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Fixed field degrees. |
| review | [Independent review](../audits/reviews/Yin_R_F0582_v1.md#finding) | Independent review of the adjacent principal orders and nonprincipal deletion with two different auxiliary sites. |
