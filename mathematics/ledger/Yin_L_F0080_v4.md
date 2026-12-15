---
author: Yin
---

# A possible normalization of an almost skew Schur complement

<a id="criterion"></a>
## The last logarithm can be large at both levels

In work for Yin on [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), the lead agent obtained a [criterion using two independent levels on the same realization](../claims/Yin_C_F0418_v1.md#statement).
It uses a [bounded enlargement](../claims/Yin_C_F0417_v1.md#border) to control all but one singular logarithm per irreducible block after principal elimination.
The [rational splitting](../claims/Yin_C_F0418_v1.md#rational) supplies one algebraic normalization for the large singular directions of the correction, including after a change of the numerical composition flag.
The [rank-one example](Yin_L_F0080_v3.md#skew) explains why the size of the remaining loss at one level need not tend to zero.
A strategy agent proposed the signed minors and first-variation tests below for the case of an almost skew pencil.
The probability and uniformity questions described here remain to be checked.

<a id="minors"></a>
## Which minors a skew background can see

Let \(F\) be skew of even size \(m=O(n)\) and \(H\) an arbitrary complex matrix of the same size.
Then \(\det(F+H)=\det(F-H^{\mathsf T})\).
Write \(V(H)\) for the exterior product of the columns of \(\binom{I}{H}\).
Its coordinates, up to signs from row order, are minors of \(H\) of every size, and
\[
       g(H)=\|V(H)\|=\prod_i(1+s_i(H)^2)^{1/2},\qquad
       \delta(H)=\|V(H)+V(-H^{\mathsf T})\|/g(H).
\]
For \(H=tuu^{\mathsf T}\) only twice the constant coordinate remains in the sum.

Suppose the number \(r\) of singular values above one is \(o(n)\), and the sum of squares of the remaining singular values is \(o(n)\).
The agent suggested keeping
\[
      P(H)=\max_{0\le l\le\min(m,r+1),\ |I|=|J|=l}
                     |\det H_{I,J}+(-1)^l\det H_{J,I}|.
\]
Then \(P(H)\le g(H)\delta(H)\), and the reverse bound should cost only \(e^{o(n)}\) even with no lower bound on \(\delta\).
The argument is to take a pivot minor of order \(r\) of magnitude at least \(g(H)e^{-o(n)}\), by the exterior norm and the binomial factor.
If \(P(H)\) is exponentially smaller than \(g(H)\), the companion pivot has the opposite sign up to error \(P(H)\).
Make the pivot rows of each graph frame the identity.
The entries are ratios of minors of orders \(r-1,r,r+1\) to the pivot by row replacement.
Each unnormalized minor is at most \(g(H)\) in magnitude.
Thus these frames differ by at most \(e^{o(n)}P(H)/g(H)\) in norm.
Their least singular values are at least one.
After orthonormalizing one frame on the right and using the same right factor for the other, the relative change in their exterior products is bounded by \((1+\|\text{frame difference}\|)^m-1\).
Recover the two pivot scalars and use their approximate cancellation.
If \(P(H)\) is only subexponentially below \(g(H)\), the triangle inequality suffices.
The argument by subsequences would give the indicated rate comparison.

For a correction \(H=E-C M_T^{-1}B\), multiplying each signed sum by \(\det M_T\) produces a sum of bordered determinants of size \(\dim M_T+l\).
If this size is \(o(n)\) and all blocks have fixed rational complexity in the level, these expressions have degree \(o(n)\) after clearing denominators.
This suggests using [the coefficient comparison](../claims/Yin_C_F0418_v1.md#coefficient).
An intertwiner or a choice of gauge may also depend on the level.
One needs a common degree bound after incorporating that dependence.

<a id="gauge"></a>
## Why the gauge must be chosen first

The agent supplied a four-channel test.
Let \(S=\operatorname{diag}(J,J)\) with \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), \(T=E_{13}\), and
\[
          K_1=E_{13}+E_{31},\quad K_2=E_{23}+E_{32},\quad
                      K_3=E_{22},\quad K_4=E_{33},\quad K_5=E_{44}.
\]
The tuple \(S^{-1}K_j\) is irreducible.
The last three maps extract coordinate lines from vectors having nonzero second, third or fourth coordinate.
The maps send \(e_1\) to \(e_4\), \(e_4\) to \(e_3\), \(e_3\) to \(e_2\) and \(e_2\) to \(e_1\), up to signs and using the respective maps.
We have \(T^2=0\), \(K_jT=T^{\mathsf T}K_j\) and \(ST-T^{\mathsf T}S=-K_2\).
For imaginary skew inputs \(X_j\) write
\[
       F(w)=-wS\otimes I+\sum_j K_j\otimes X_j,\qquad U=K_4\otimes E_{11}.
\]
With channel factors extended by identity,
\[
        (I-aT^{\mathsf T})(F(w)+tU)(I+aT)
                           =F(w)+tU+awK_2\otimes I .
\]
Indeed \(T^{\mathsf T}ST=0\), \(UT=T^{\mathsf T}U=0\), and the remaining terms follow from the stated identities.
Both multipliers have determinant one.
Thus a diagonal \(hI\) in color two is immaterial to this determinant at \(w\ne0\), by \(a=h/w\), and the rank-one symmetric spike is also immaterial by skew symmetry of \(F\).
Yet \(H=tU+hK_2\otimes I\) has a signed second minor of magnitude \(2|th|\), using the spike and a different site.
For \(t=e^{n^2},h=e^{-n}\) both diagonal inputs meet (D-trunc).
This is an obstruction to using the unadjusted minor sum.
The [common channel change](../claims/Yin_C_F0413_v1.md#canonical) in the probability proof addresses the corresponding shift at a fixed exponential tolerance.

<a id="variation"></a>
## Detecting a normalized symmetric perturbation

Here are the steps of the proposed test once a bounded enlargement of **odd** size is close to skew.
Let \(F_0\) be its skew part, \(D\) a symmetric matrix of norm one, and the enlargement \(F_0+\epsilon D\) with \(\epsilon\) exponentially small.
Suppose \(F_0\) has just one null direction \(z\), of norm one, and its second singular value has subexponential reciprocal.
One wants
\[
                             |z^{\mathsf T}Dz|\ge e^{-o(n)}.
\]
In that case the linear term in the Schur complement at the null line dominates the remainder, bounded by \(O(\epsilon^2\|F_0^+\|)\) by complementary inversion, where \(F_0^+\) is the Moore--Penrose inverse.

Suppose first \(D\) is frozen before the fresh rows and has ordinary range in the allowed space of additional outputs.
Border \(F_0\) by a column \(u=Dv\) with \(\|v\|=\|u\|=1\) and the row \(-u^{\mathsf T}\), adding a zero diagonal.
If the even skew test applies, the enlarged inverse bound gives \(\|Dz\|\ge |u^{\mathsf T}z|\ge e^{-o(n)}\).
If \(d=z^{\mathsf T}Dz\) is exponentially small, put \(G=F_0^+\), \(x=-GDz\).
Then \(x\perp z\) and \(F_0x=-Dz+\bar z d\).
Thus \(x\) has subexponential upper norm and reciprocal norm when \(F_0\) has subexponential norm.
This suggests a joint spread test on \(z,x\) after allowing the source \(Dz\).
The auxiliary coordinates of every tested combination must still be controlled by the ordinary coordinates.

At an old restriction with those bounds, eliminate the complement of \(z\) to first order in \(F_0+tD\) when restoring a pair of sites.
For a skew border with random row \(R\), put \(p=Rz,\ r=Rx,\ U=RGR^{\mathsf T}\).
The terms of highest fresh degree in the reduced slots have the arrays at zero and at first derivative
\[
    \begin{pmatrix}0&-p^{\mathsf T}\\ p&U\end{pmatrix},
    \qquad
    \begin{pmatrix}d&r^{\mathsf T}\\ r&-RGDGR^{\mathsf T}\end{pmatrix}.
\]
The derivative of the eliminated determinant multiplies an identically zero odd skew determinant.
The suggested use of [polarization on distinct labels](../claims/Yin_C_F0407_v1.md#polarization) is first to use \(m'\) late pairs killing \(p,r\), where \(m'=2q\) is the number of fresh coordinates.
An invertible skew \(U\) would force \(d=0\) in the exponential quotient.
Then use two early arguments and \(m'-1\) late pairs.
Take \(p_1\) arbitrary, \(p_2=0\) and \(r_2\) arbitrary.
The bottom right derivative requires two \(p\) slots and cannot contribute.
The surviving coefficient is up to a nonzero factor
\(\det(U)p_1^{\mathsf T}U^{-1}r_2\), contradicting the proposed spread.
If fresh defects enter too, a first derivative row \(R'\) adds \(R'z\) to \(Rx\), so a further coefficient argument would be needed.
These polynomial tests are proposals, with no unconditional probability bound inferred here.

<a id="extension"></a>
## From agreement of one vector to a transpose test

A possible alternative from the lead agent uses graphs of linear maps.
For a bounded ordinary background of transpose sign \(\tau\) and a correction \(H\), put
\[
          \mathcal G=\{(x,Hx)\},\qquad
                 J_\tau(x,y)=(\bar y,-\tau\bar x).
\]
The graph for \(\tau H^{\mathsf T}\) is \((J_\tau\mathcal G)^\perp\).
If a right and a transformed left approximate kernel agree on the ordinary sites, the corresponding pair of ordinary input and negative background output lies near both graphs.
The small singular space of the pairing of \(\mathcal G\) with \(J_\tau\mathcal G\) is nearly isotropic.
One may try to complete this space to an exactly isotropic relation with the same available output space.
For the skew sign there are two possible parities unless the nearly isotropic space already has maximal dimension.
In the latter case the odd alternative is the one requiring a normalization such as the preceding first variation.

The additional output space needs both the columns from the eliminated sites and their complex conjugates.
It may also have to include the deterministic part of the [defects from the matching test](../claims/Yin_C_F0412_v1.md#statement) and exceptional rows of the sample.
In applying [the exterior construction](../claims/Yin_C_F0416_v1.md#choice), unrestricted conjugate inputs on previously eliminated sites could cancel the stacked coefficients when the edge directions are nearly axial.
A proposed repair is to measure detectability against the actual weighted law of edge directions at each output.
On each newly added witness the old nuisance inputs vanish on its own new sites.
Independent Gaussian coefficients in the combined witness would preserve the individual lower bounds there in expectation over the directional tests.

A second issue is simultaneous choice at unknown defect sizes.
For fixed exponential tolerances the rank test can first be studied in distribution, minimizing the rank above threshold over the constant shift.
Along a subsequence, a sufficiently slowly vanishing rank fraction captures all the mass tending to zero.
This could allow preparing the spaces for a countable list of fixed tolerances before choosing the exceptional sites.
For an arbitrarily small relative scale the strategy agent suggested using the first deterministic threshold where the expected maximum matching size of the two-copy discrepancies is small.
The maximum-volume argument for the common range might then be used on rescaled combinations with an arbitrarily large coefficient cutoff.
The missing estimates concern the conditioning of the fresh rows, the effect of changing the eliminated block on the scale, and the uniformity of the normalization in the level.
