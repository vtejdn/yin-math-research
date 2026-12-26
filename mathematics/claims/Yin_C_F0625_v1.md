---
author: Yin
---

# A fixed number of projected inverse logarithms on singular samples

<a id="constant"></a>
<a id="statement"></a>
## From logarithmically many terms to a fixed number

Use the [logarithmic cutoff](Yin_C_F0623_v1.md#statement) for the nonconstant strict numerator.
Thus the input arrays satisfy (L-off), (D-trunc) with arbitrary cross-size coupling, and the denominator is injective at the free tuple.
Retain equations (1)–(22) of that result with the same numbering and notation.
In particular use the [projection equations](Yin_C_F0623_v1.md#certificates), [lifted observations](Yin_C_F0623_v1.md#active), [uniform visibility estimates](Yin_C_F0623_v1.md#spread) and [Gaussian source comparison](Yin_C_F0623_v1.md#deletion).
The present result concerns [the singular evaluations of a rational realization](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Put \(d_*=2D_0+1\).
After enlarging the two level-independent spaces by \(o(n)\) dimensions, almost surely outside area tending to zero on every regular compact set,
\[
     \log^+s_{d_*}^\downarrow(\pi_{X_{\rm new}^\perp}
                           G_z|_{Y_{\rm new}^\perp})
                      \le n/(\log n)^4 .                              \tag{23}
\]
Thus (2) leaves only the first \(2D_0\) terms, with \(D_0=p+2q+2p q^2\).
The spaces may depend on the sample and auxiliary Gaussian variables but are independent of the level.
For definiteness the almost sure assertion is on the extension by these independent variables.
We also establish the marked observation implication with one specified component and the equivalence with the centered sum below.
The argument below uses the [ordered marked grids](Yin_C_F0497_v1.md#statement) for an observation of the original columns.
The equations (7) of different members can be paired directly, and an observation can have unbounded coefficients in the auxiliary coordinates.
In particular the labels on the grid need no common choice of nullity.

<a id="argument"></a>
<a id="direction"></a>
## Marked observations normalized by a specified component

Use the [marked differences implication](Yin_C_F0501_v1.md#statement) at any fixed dimension \(d_1\).
Its conclusion continues to hold if both the input direction and the final direction are normalized by \(x_1=1\), in place of unit norm, and the functions \(Y_l\) have arbitrary finite suprema on the enlarged disk.
Use \(g_0=n/(\log n)^6\) for the logarithmic allowance in that statement.
A bounded increase of its final loss from \(20g_0\) to \(30g_0\) is harmless here.
The probability is simultaneous in the same choices.
Here are the changes in the proof.

* One can assume \(\sup_{2D}\|Y_l\|\le e^{g_0}\) by dividing all the functions by \(e^b\) for a sufficiently large \(b\ge0\), increasing the logarithmic threshold from \(t\) to \(t+b\).
  The conclusion after undoing this scaling has the original threshold.
  The direction sampling test uses arbitrary real thresholds.
* At [the first grid](Yin_C_F0501_v1.md#regular), append \(e^{-t} e_1^{\mathsf T}\) and \(\varepsilon e^{-t} I\) in place of \(e^{-t}I\) to the matrix of packet differences.
  Require a witnessing direction of norm at most \(1/\varepsilon\) at the point, in addition to first component one.
  For each fixed sample and disk the points lost to this requirement have area tending to zero as \(\varepsilon\downarrow0\).
  Indeed there are finitely many groups and the union of the increasing success sets is the desired set.
  Take one sufficiently small \(\varepsilon\) for the allowed area loss before applying the oscillation argument, which is uniform in the coefficients.
  In the largest determinant basis \(H\), the estimate \(\|Hx\|\le\sqrt{d_1} e^{-t}\) now gives a column of \(H^{-1}\) with first component of modulus at least \(e^t/d_1\), by the first row of the inverse.
  Normalize the corresponding \(P\) by that component of \(P\) at the chosen point.
  In the regularity test use \(P_1\) and \(ZP\), where \(Z\) is the augmented packet matrix.
  Consequently the bound on \(\|Za_*\|\) stays in force, and \(|(a_*)_1|\ge e^{-g_0/\log n}\) at the other regular points there.
  These are the only controls needed on \(a_*\), since the [direction sampling assertion](Yin_C_F0499_v1.md#statement) requires no bound on its norm.
  The fallback basis columns in that assertion stay unchanged.
* In the [disjoint packet test](Yin_C_F0498_v1.md#statement) require \(x_1=1\) and seek \(y_1=1\).
  In [the count for tuples](Yin_C_F0498_v1.md#samples) replace the trace of the adjugate by its first diagonal entry.
  For positive definite \(Z\), the minimum of \(x^* Z x\) for \(x_1=1\) is \(1/(Z^{-1})_{11}\), by Cauchy–Schwarz with equality on a multiple of \(Z^{-1}e_1\).
  Thus the two polynomial comparisons still give the stated strong and weak implications, with the dimension factor in the weak estimate optional.
  In [the inverse row choice](Yin_C_F0498_v1.md#direction), select a column with first component of modulus at least \(1/(d_1 C'_{d_1} R)\) and divide by it.
  The unused position count and common vector conclusion are unchanged.
* On [passing to the common observation](Yin_C_F0501_v1.md#leaves), divide the successful direction by its first component.
  All excluded leaves are still excluded since such a vector has norm at least one.
  In [the last finite collection of inverse formulas](Yin_C_F0500_v1.md#formulas) select the column \(w\) with \(|w_1|\ge e^{-g_0}/d_1\) and replace every normalizing \(\|P\|\) by \(|P_1|\), including in the oscillation family.
  Then \(y=P/P_1\) gives the same bound on \(H_l^{-1}y\).
  The [space obtained by grouping the leaves](Yin_C_F0500_v1.md#space) uses only this bound and the given scalar residuals.

The number and degrees of the functions in the two applications of local oscillation have the same fixed bounds up to constants.
These changes prove the stated variant by the same two probability estimates.
One may prescribe instead a particular nonzero linear functional over \(F\), regular and nonzero throughout the chart, by an invertible field change of coordinates on the directions and the dual change on the data, avoiding finitely many further levels.
In particular the distinguished component can be any one of a fixed finite list, chosen once on a subcollection of the successful groups by pigeonholing, taking the union of the resulting families.
The observation fraction can be fixed in advance by the dimension, packet counts and count thresholds alone.

<a id="oblique"></a>
## Sources for the comparison of different members

For this part include the axes of \(A_{\rm res}\) in both \(X,Y\), and write \(O_1=O\setminus A_{\rm res}\).
Use (7) with \(S_0=T_0\) the coordinate injection on all of \(O_1\) in \(p\) channels.
The restricted domains are \(Y^\perp,X^\perp\) there.
For the right sides that will be varied, use two projections \(P_Y,P_X\) onto \(Y^\perp,X^\perp\) respectively, generally oblique.
They are zero on the omitted coordinates and equal to the identity on those complementary subspaces.
For example on \(O_1\), take
\[
            P_Y=I-F_0(\pi_{Y_1}F_0)^\dagger \pi_{Y_1},
                     \qquad Y_1=Y\cap(\mathbb C^{O_1})^p ,
\]
where \(F_0\) consists of \(s_n\) independent Gaussian columns of variance \(1/n\) per coordinate on \(O_1\), independent of the arrays.
Take a second such matrix for \(P_X\).
The projected Gaussian matrix is onto \(Y_1\) almost surely for \(\dim Y_1\le pq k<s_n\).
The net estimate of (6) on these \(o(s_n)\) rows shows, with summably small failure on the dimension event \(pq k\le c_1 s_n\), that \(\|P_Y\|+\|P_X\|\le n^2\) for large \(n\).
Require the dimension and norm bounds whenever using a member.
Each source column \(P_Y e_j\) is a coordinate plus Gaussian columns, and the same holds for \(P_X\).
All Gaussian data are fixed in the mark experiment.

Let
\[
                   \mathcal B_z=P_X^* G_z P_Y .
\]
This matrix dominates the orthogonal compression in singular values, since \(\pi_{X^\perp}\mathcal B_z|_{Y^\perp}=\pi_{X^\perp}G_z|_{Y^\perp}\).
Conversely its singular values are at most \(n^4\) times those of that compression by factoring through it.
Thus for \(h_1=\lceil C_0\log n\rceil+1\), (22) gives
\[
              \log^+ s_{h_1+1}^\downarrow(\mathcal B_z)
                                 =O((\log n)^2)                         \tag{24}
\]
outside vanishing area, using \(C'_n=O(\log n)\) as in the ordinary schedule and the extension of (22) to this cutoff.
The Gaussian matrices for the projections may be taken fresh after the conclusion of (22).

Take \(\mathbf x\) in (7) for a column of \(P_Y\) and choose \(w\) to minimize \(\|(c+\mathcal D w)_{O_1}\|\).
This norm is bounded by the norm of the corresponding column of \(\mathcal B_z\), because the orthogonal projection of \(P_X^* c\) onto \(X^\perp\) equals \(\pi_{X^\perp}c\).
Do the same for the adjoint equations with columns of \(P_X\), conjugating to obtain transpose columns holomorphic in \(z\) away from the poles.
Use fixed linear least norm maps whenever there is a choice.
After multiplication by \(\Delta(z)=\det(R-z)\) all these columns are polynomial in \(z\) of degree \(O(n)\).
Indeed the middle block is affine in the resolvent with fixed matrix multipliers by eliminating \(Pc\) in (1), and the other coordinates require only multiplication by level-independent maps and boundedly many affine factors.
All minors of \(\mathcal B_z\) multiplied by just one \(\Delta(z)\) are polynomials of degree \(O(n)\) too, by [the inverse minor identity in the middle channels](Yin_C_F0621_v1.md#border) and Cauchy–Binet with fixed multipliers.
Their heights through order \(h_1+1\) are finite since \(G_z\) has rank \(pn-k\) almost everywhere by the two missing subspaces in (1), and the projections lose only \(o(n)\) ranks.

Use [the simultaneous height comparison](Yin_C_F0504_v1.md#heights) with the same disks \(D\) of radius \(n^{-1/200}\), \(w_0=n^{1-1/1000}\) and \(g_0=n/(\log n)^6\), writing
\[
     F_j(z)=\log\max_{|I|=|J|=j}|\Delta(z)\det(\mathcal B_z)_{I,J}|,
     \qquad v_j=\sup_{8D} F_j,\qquad t=v_1-v_0.
\]
Use the empty minor for \(j=0\).
The stated degree bound and the same exterior norm comparison suffice for all conclusions of that height estimate.
Ignore disks without a regular comparison point up to area \(o(1)\).
Where \(t<n/(2(\log n)^4)\), (23) follows directly at points of height comparison.
For every other disk multiply all the right columns above and their sources by \(e^{-v_1}\Delta\), and likewise all the transpose columns and sources.
Write \(\mathbf X,\mathbf U\) for these two lists respectively.
Their right sides in (7) have operator norm at most \(n^C e^{-t}\) on \(8D\), including the copied sources, and the norms of the minimized combinations on \(O_1\) are at most \(n^C\).
All claims follow from the two heights and fixed dimension polynomial factors, using conjugated source coordinates for the transpose.

The transpose column used at a center may depend on the level.
For its positive label use the *vector* of all observations
\[
                   f_i(z)=\mathbf U_i(z)^{\mathsf T}\mathcal H_{j_*}v .
\]
There is no uniform upper bound for these vectors from the two heights.
Instead apply [local oscillation (4)](Yin_C_F0500_v1.md#oscillation) on the original fixed chart to each nonzero vector before its common disk normalization.
It has degree \(O(n)\), and a constant disk multiplier does not change the oscillation.
At all but \(o(1)\) area on the chart the deficit from the corresponding \(8D\) supremum is at most \(w_0\) at all but \(o(n)\) sites, by the integrated upper bound \(O(n^{1-1/400})\), Markov and averaging over sites.
Outside disks of total area \(o(1)\), at all but \(o(n)\) sites the area of failure of that comparison in \(D\) is \(o(|D|)\), by bounded overlap and Markov.

At a point in \(D\) of height comparison take a normalized transpose column corresponding to a largest entry of \(e^{-v_1}\Delta\mathcal B_z\).
Let \(c'\) be the middle component of its complex conjugate, so it solves the adjoint equations.
Then \(\|\pi_{Y^\perp}c'\|\ge n^{-C}e^{-w_0}\), since \(P_Y^* c'\) has an entry of modulus at least \(e^{-w_0}\) and \(P_Y^*\) kills \(Y\).
Use the argument of (13) for this single column after normalizing by that norm, with transpose pairing (12), observation fraction chosen to leave fewer than \(n/100\) exceptions and with \(t=4w_0\) in that test.
In applying the proof of (13), the role of the isometries is limited to the lower bound (16).
For clarity, the following are the needed changes.

* In (16) use the orthogonal projection onto the complement of the enlarged space in the appropriate orientation.
  Its norm is one and it still kills the physical kernel components.
* The source coordinate is in \(O_1\).
  In the first range of (15) the estimated rows are in \(A_{\rm res}\), missing the coordinate and masked Gaussian sources.
  In the second range include the one coordinate site among the test sites in the exterior estimate if necessary.
  It permits up to \(4l\) such sites.
  The Gaussian columns now have their entries on \(A_{\rm res}\) zero.
  For the second range one can restrict the Gaussian lower test to the at least \(n/2-o(n)\) available rows after masking.
  In the proof with \(P_I\), restriction of the domain by these missing coordinates costs at most \(|A_{\rm res}|=o(n)\) directions in the fixed-fraction singular count, so the same projection estimate applies.
* For (18) include \(A_{\rm res}\) and that one source site among the omitted sites.
  The first \(s_n\) sites are already omitted and the remaining Gaussian columns come from the corresponding independent arrays.
  Losing these \(o(n)\) sites in the upper count changes only fixed fractions there.
  Use an observed subset of fixed fraction smaller than \(1/100\) to obtain the asserted stronger visibility.
  The recurrence with \(d'=1\) starts at \(l_0=0\), and \(O((\log n)^2)=o(w_0)\) suffices for its loss.

Thus at all but \(n/100\) sites the supremum of \(\|f_i\|\) exceeds \(e^{-3w_0}\).
Combining this with the preceding deficit estimate gives at all but \(n/50\) sites
\[
       \|f_i(z)\|\ge e^{-4w_0}
                  \quad\text{outside relative area }o(1)\text{ in }D.   \tag{25}
\]
For a precise deterministic schedule one may allow relative area \(n^{-1/5000}\) and discard disks on which fewer than \(n-n/50\) such labels hold.
Indeed the mean fraction of site and area failures from oscillation is \(O(n^{-1/400+1/1000})\), and another Markov bound suffices.
Use this fixed area allowance in defining positive labels.

<a id="cube"></a>
## A common functional from the ordered grid

Use the [candidate marks](Yin_C_F0441_v1.md#statement) on the single color \(j_*\).
Take the [ordinary conditional graph](Yin_C_F0504_v1.md#application), with the Gaussian data fixed as well.
At a given disk require the dimension and norm bounds for the projections, the nonzero minors needed for the heights, the lower threshold on \(t\), and (25) at all but \(n/50\) sites.
On this event give each center its positive or negative label from (25), and take score \(t\).
The data for each member use its own \(G_z,\Delta,P_X,P_Y\) and its own lifts, while \(T,O_1\) and the original source coordinate space agree across changes.
In particular no choice of a moving kernel is frozen.
There are at least \(n/5\) positive centers among the admissible ones.

Apply the [ordered grid result](Yin_C_F0497_v1.md#statement) with failure \(n^{-20}\), pool exponent \(1/100\), and a number of parts greater than the deletion count in the proof of (5).
Choose the packet lengths and counts successively for that result and the [specified component version](#direction) of the marked differences implication with \(\lambda=\xi=1/100\) in its notation.
Here and below the vectorized observation dimension is at most \(D_0 d_*\).
Use fixed count thresholds sufficiently small, for instance \(10^{-5}/d_*\) for each final coordinate choice, and the same menus of signed ratios as in [the reflected test](Yin_C_F0503_v1.md#grids).
As there, the number of positive complete groups is at least \(c n b_n/a\) except with exponentially small failure, where \(a\) is the group size.
At each such group the number of alternatives is bounded independently of \(n\).
Every alternative has score at least \(t\) and its own positive label at that center.
By (25), a union over alternatives within one group and averaging the fraction of bad groups over \(D\) leave, outside relative area \(O(n^{-1/10000})\), at least \(10^{-4} n b_n/a\) complete groups where the full pointwise lower bound holds for every alternative.

At this point select any \(d_*\) columns of the original \(\mathbf X\), calling the resulting matrix \(\mathbf Z\).
At the center \(i\) of such a group let \(R_0\) be an isometry of width \(D_0+1\) into \(\ker\mathbf Z_i\), possible since \(d_*=2D_0+1\).
For a given alternative let \(u\) be a column of its transpose list \(\mathbf U'\) realizing
\[
                        |u_i^{\mathsf T}\mathcal H_{j_*}v|
                                      \ge e^{-4w_0}/\sqrt{pn}.
\]
Test \(u^{\mathsf T}(\mathcal H'-\mathcal H)\mathbf Z R_0\).
The reflected column terms vanish because \(\mathbf Z_i R_0=0\).
The identity (7) for the two members, with no deletion, bounds this expression in norm by \(n^C e^{-t}\).
Indeed the first product pairs the alternative transpose source with the original \(c+\mathcal D w\) on \(O_1\), and the second pairs the original source with the alternative transpose version of \(c'+\mathcal D\widetilde w\).
The source matrices have norm at most \(n^C e^{-t}\) by score ordering and both paired matrices have polynomial norm on \(O_1\).
Those bounds do not involve the norm of the auxiliary lifts.

Write \(\delta_l\) for the changes of the marking indicators from the original base, and \(d_{il}\) for their nonzero candidate weights.
Thus for the linear map on rows
\[
       B(\delta)\rho
            =\rho\mathcal H_{j_*}\sum_l\delta_l d_{il}\mathbf Z_l R_0
\]
every alternative gives
\[
                \exists\rho:\quad \rho\mathcal H_{j_*}v=1,\qquad
                          \|B(\delta)\rho\|\le e^{-t+5w_0}.              \tag{26}
\]
Use the largest nuisance rank and maximizing volume choice in [the proof of (5)](Yin_C_F0623_v1.md#row), now over the product of all allowed choices in each part of the group.
It gives a base \(\delta^0\) within this product and a single row \(\rho^0\) with \(\rho^0\mathcal H_{j_*}v=1\).
Put \(F_0'=\operatorname{ran} B(\delta^0)\).
There is a part such that for every single alternative of that part, leaving all other parts at \(\delta^0\),
\[
        \|\pi_{(F_0')^\perp}(B(\delta)-B(\delta^0))\rho^0\|
                                     \le C e^{-t+5w_0}.                \tag{27}
\]
If every part had a violating choice, form the Boolean cube of just those choices versus \(\delta^0\).
The maximizing determinant at the base is still maximal, the row \(\rho^0\) is fixed by that base alone and all corners satisfy (26).
The derivative argument giving (5) contradicts the choice of the cube.

The output of \(B(\delta)\) has \(D_0+1\) coordinates.
Take a unit column \(b_1\) annihilating the rows in \(F_0'\), which has dimension at most \(D_0\).
Set \(h_1'=R_0 b_1\).
Subtract the two alternatives of each packet of the successful part in (27), and divide by the nonzero distinguished edge weight as in [the reflected test](Yin_C_F0503_v1.md#rank).
The resulting scalar functional on a site matrix \(Z\) is
\[
                        Z\longmapsto\rho^0\mathcal H_{j_*} Z h_1' .
\]
On each of the prescribed leaf differences its modulus is at most \(e^{-t+6w_0}\).
Write an arbitrary such functional as \(Z\mapsto\sum_{l=1}^{d_*} a_l Z_{:,l}\) with row coefficients.
For the functional just obtained the vector \((a_l v)_l\) is \(h_1'\), hence has norm one.
Divide by a largest component and group the successes by that index.
For at least one of the \(d_*\) choices the [specified component estimate](#direction) applies with logarithmic threshold \(t-7w_0\).
Before selecting the successful part, both ordered alternatives in every packet fix the distinguished leaf and menu coefficients on the entire disk as in the original test.
No coefficient bound on \(\rho^0\), on the leaf matrices, or on the final functional is needed.

Consequently, up to \(O(n^{-\gamma})\) relative area per disk for some \(\gamma>0\), there are \(O(n^{4/100})\) families, each with fixed \(J_0\) of at least \(\eta n\) leaves and a fixed space \(V\subset\mathbb C^{J_0}\) of dimension at most \(n^{2/100}\).
At each point of a family, for a choice of \(a_l\) with some \(a_l v=1\),
\[
    \operatorname{dist}\left(
             \left(\sum_{l=1}^{d_*} a_l(\mathbf Z_i)_{:,l}\right)_{i\in J_0},
                         V\right)\le e^{-t+32g_0}.                     \tag{28}
\]
Here \(\eta\) is fixed before the choice of the finite exclusions in the recovery step.
The sampling events are uniform over these data, since the functions before applying the fixed field change are polynomial of degree \(O(n)\).
All choices are for the original mark law, without conditioning on a successful member.
The [measurability and probability argument](Yin_C_F0504_v1.md#application) applies with (28) in place of its observation.
For example one may restrict the coefficients at a point to arbitrarily large finite balls, paying arbitrarily small extra area at each fixed \(n\) by increasing the radius.
Approximating \(V\) by rational columns then costs arbitrarily little on the compact disk and one may use \(33g_0\) instead.
This avoids a measurable selection issue for unbounded witnesses.

<a id="last"></a>
## A single small projection and the remaining barrier

Use the [common selection of inverse columns](Yin_C_F0507_v1.md#scale) at order \(h_1\) in \(\mathcal B\) on each retained grid disk.
Thus choose rows \(I\) and columns \(J'\) of a minor of that order with
\[
           |\Delta\det\mathcal B_{I,J'}|\ge e^{v_{h_1}-g_0}
\]
outside relative area \(O(w_0/g_0)\), by submean from one height comparison point.
Apply (28) to all \(\binom{h_1}{d_*}\) subsets of those selected columns.
This costs vanishing total area by bounded overlap and \(h_1=O(\log n)\).

For each such subset use the \(D_0\) copies of the input system in (10), inserting in copy \(i\) the combination of the selected columns with coefficients \((a_l)_i\).
The trace is exactly the observation in (28).
For [partial recovery](Yin_C_F0622_v1.md#reconstruct) omit \(T\cup A_{\rm res}\) and all the selected column source sites over the disks.
This is one set of size \(o(n)\), since there are \(O(n^{1/100}\log n)\) selected column sites in total.
Remove them also from the observation sets, at negligible cost to their sizes.
The Gaussian terms needed for the projected sources are supplied by the extra independent colors with columns on the first \(s_n\) sites, as for (18).
All the equations of the trace system therefore have zero residual modulo the omitted ranges, irrespective of how large the coefficients \(a_l\) are.
Apply [the recovery estimate with additional spaces](Yin_C_F0495_v1.md#statement) in its [minimal row form](Yin_C_F0622_v1.md#reconstruct) at dimension exponent \(1/10\).
In particular (10) needs only fixed channel images of the recovered rows on the final quotient.
The common exceptional sites can have arbitrarily small fixed fraction.
Each additional space costs \(O(n^{1/10}\dim V)\), with loss \(e^{O((\log n)^2)}\) in precision.

Use (10) and the fixed matrix \(P_X^*\) on the resulting middle coordinates.
This kills every \(E_r r\) because \(r\in L\), at operator norm cost at most \(n^2\).
Use all constant channel matrix units before the projection to cover the level dependence of (10), and include the omitted axes in the exceptional sites.
The total cost beyond the common site images is
\[
                 O\big(n^{1/100+4/100+2/100+1/10}
                                      (1+\log n)^{d_*}\big)=o(n).
\]
Thus one space \(V_*\) of arbitrarily small fixed dimension fraction suffices, independent of \(z\).
At each retained point each \(d_*\)-subset of the columns of \(e^{-v_1}\Delta\mathcal B_{:,J'}\) has a unit combination at distance at most \(e^{-t+34g_0}\) from \(V_*\), since the coefficient vector \((a_l v)_l\) has norm at least one.
By the [coordinate choice from leading singular vectors](Yin_C_F0507_v1.md#observation), the projected \(d_*\)-th singular value of the whole list is bounded by \(\binom{h_1}{d_*}^{1/2}\) times this threshold.
At points of height comparison undoing the normalization costs at most \(e^{t+w_0}\).
Finally apply the [extension from the selected columns](Yin_C_F0507_v1.md#columns) to \(\mathcal B\), using (24) for the next singular value.
The coefficient matrix in that extension has norm at most \(pn e^{g_0}\), and the remainder norm is at most \(pn\exp(v_{h_1+1}-v_{h_1}+g_0)\).
Choose the original height comparison point also where (24) holds, discarding disks of total area tending to zero by bounded overlap.
The last height difference is at most \(O((\log n)^2)+w_0/4\) by (24).
This proves (23) by taking \(X_{\rm new}=X+V_*\), \(Y_{\rm new}=Y\), since further orthogonal compression gives the desired block of \(G_z\).
Let the dimension allowance decrease to zero by the [compact exhaustion](Yin_C_F0507_v1.md#columns).
The additional Gaussian data only choose the spaces, since the ultimate oscillation of the characteristic potential does not use these data.

Consequently weak convergence is equivalent on these paths to vanishing local oscillation of \(J_{2D_0}/n\) of this final compression, with \(J\) as in [the middle criterion](Yin_C_F0621_v1.md#statement).
Indeed (23) makes the sum from \(2D_0+1\) to \(h_1\) negligible and (2) treats the rest.
The projection in the criterion can contain both \(P^*K\) and \(JL\) on the indicated sides by one more enlargement as in [the initial choice](Yin_C_F0623_v1.md#statement).
Here vanishing means convergence to zero in local \(L^1\) after subtracting the mean on the unit disk, as in the middle criterion.
The argument above does not bound the first \(2D_0\) terms.
For example the restricted-column test (26) spends up to \(D_0\) directions on removing the reflected contribution and (27) spends up to \(D_0\) more on the image at a maximizing corner.
A small singular value bound on the auxiliary inverses would not recover these directions.

A separate limitation is the pairing (12).
For a reducible numerator the leading right and left columns can a priori be detected on different strict factors.
Already for a direct sum of two inequivalent active pencils the two lifts confined to different direct summands give zero in (12) for every coefficient.
For an actual direct sum of realizations one can instead separate the two outputs.
The unresolved issue is the coupling between factors introduced by projecting a common singular denominator.
Thus this argument supplies neither a counterexample nor a proof of the unrestricted Moore–Penrose assertion.

## Current assessment

[Selected decision](#decision-fixed-reviewed)

## Assessment history

### Decision fixed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:11 |
| status | open |
| reason | A projected inverse estimate using specified components, a bounded number of columns and common observation spaces awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed cutoff](#statement) | Equivalence, estimate (23) and the component-normalized marked implication. |
| argument | [Specified component](#argument) | Whole argument starting with the marked tests. |
| support | [Projection probes](#oblique) | Inverse column heights, masked sources and the transpose observations. |
| support | [Ordered changes](#cube) | Selection of one row functional and its transfer to observed leaves. |
| support | [Recovery](#last) | Projection dimension, loss, last terms and limitations. |
| dependency | [the initial choice](Yin_C_F0623_v1.md#statement) | Setup, original channel sets and tail estimate after logarithmically many terms. |
| dependency | [projection equations](Yin_C_F0623_v1.md#certificates) | Fixed number of channels with actual source constraints. |
| dependency | [lifted observations](Yin_C_F0623_v1.md#active) | The two observations and the matching noise coefficient. |
| dependency | [uniform visibility estimates](Yin_C_F0623_v1.md#spread) | Testing the column after changing the masks on the sources. |
| dependency | [Gaussian source comparison](Yin_C_F0623_v1.md#deletion) | High index bound (22). |
| support | [the singular evaluations of a rational realization](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational domain question. |
| dependency | [ordered grid result](Yin_C_F0497_v1.md#statement) | Ordered alternatives with a common pool. |
| dependency | [marked differences implication](Yin_C_F0501_v1.md#statement) | Marked implication at an arbitrary real threshold. |
| dependency | [the first grid](Yin_C_F0501_v1.md#regular) | Sampling the first grid and normalization of the inverse column. |
| dependency | [direction sampling assertion](Yin_C_F0499_v1.md#statement) | Uniform estimates for sampled directions. |
| dependency | [disjoint packet test](Yin_C_F0498_v1.md#statement) | Disjoint packet count and common vector. |
| dependency | [the count for tuples](Yin_C_F0498_v1.md#samples) | Polynomial test after specifying the first component. |
| dependency | [the inverse row choice](Yin_C_F0498_v1.md#direction) | Choice of a nonzero inverse entry. |
| dependency | [passing to the common observation](Yin_C_F0501_v1.md#leaves) | Passage from groups to a common family of leaves. |
| dependency | [the last finite collection of inverse formulas](Yin_C_F0500_v1.md#formulas) | Second selection of a vector with the specified component. |
| dependency | [space obtained by grouping the leaves](Yin_C_F0500_v1.md#space) | Spaces for the observation on each group of leaves. |
| dependency | [the inverse minor identity in the middle channels](Yin_C_F0621_v1.md#border) | Degree after multiplication by one determinant. |
| dependency | [the simultaneous height comparison](Yin_C_F0504_v1.md#heights) | Local determinant and exterior heights. |
| dependency | [local oscillation (4)](Yin_C_F0500_v1.md#oscillation) | Uniform area bound for polynomial vectors. |
| dependency | [candidate marks](Yin_C_F0441_v1.md#statement) | Product representation and cut estimates. |
| dependency | [measurability and probability argument](Yin_C_F0504_v1.md#application) | Conditioning the ordinary graph, extension to unbounded witnesses and summability. |
| dependency | [the reflected test](Yin_C_F0503_v1.md#grids) | Menus, labels and counts. |
| dependency | [the proof of (5)](Yin_C_F0623_v1.md#row) | Finite columns and derivative in a surviving coordinate. |
| dependency | [the reflected test](Yin_C_F0503_v1.md#rank) | Using the distinguished leaf and pool coefficients. |
| dependency | [common selection of inverse columns](Yin_C_F0507_v1.md#scale) | One choice of columns on a disk. |
| dependency | [minimal row form](Yin_C_F0622_v1.md#reconstruct) | Recovery after taking the smallest row pair and quotient. |
| dependency | [the recovery estimate with additional spaces](Yin_C_F0495_v1.md#statement) | Estimated cost and number of dimensions in the common recovery method. |
| dependency | [coordinate choice from leading singular vectors](Yin_C_F0507_v1.md#observation) | Lower estimate on a subset of columns. |
| dependency | [compact exhaustion](Yin_C_F0507_v1.md#columns) | Cramer extension to all columns and compact exhaustion. |
| dependency | [the middle criterion](Yin_C_F0621_v1.md#statement) | Equivalence at sublinear cutoffs and powers. |

### Decision fixed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:21 |
| status | proved |
| reason | The independent review verifies the specified-component selection, oblique Gaussian probes, common projection and change of cutoff after including the required two kernel axes. The remaining fixed number of terms is independent of the sublinear nullity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed cutoff](#statement) | Equivalence, estimate (23) and the component-normalized marked implication. |
| argument | [Specified component](#argument) | Whole argument starting with the marked tests. |
| support | [Projection probes](#oblique) | Inverse column heights, masked sources and the transpose observations. |
| support | [Ordered changes](#cube) | Selection of one row functional and its transfer to observed leaves. |
| support | [Recovery](#last) | Projection dimension, loss, last terms and limitations. |
| dependency | [the initial choice](Yin_C_F0623_v1.md#statement) | Setup, original channel sets and tail estimate after logarithmically many terms. |
| dependency | [projection equations](Yin_C_F0623_v1.md#certificates) | Fixed number of channels with actual source constraints. |
| dependency | [lifted observations](Yin_C_F0623_v1.md#active) | The two observations and the matching noise coefficient. |
| dependency | [uniform visibility estimates](Yin_C_F0623_v1.md#spread) | Testing the column after changing the masks on the sources. |
| dependency | [Gaussian source comparison](Yin_C_F0623_v1.md#deletion) | High index bound (22). |
| support | [the singular evaluations of a rational realization](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational domain question. |
| dependency | [ordered grid result](Yin_C_F0497_v1.md#statement) | Ordered alternatives with a common pool. |
| dependency | [marked differences implication](Yin_C_F0501_v1.md#statement) | Marked implication at an arbitrary real threshold. |
| dependency | [the first grid](Yin_C_F0501_v1.md#regular) | Sampling the first grid and normalization of the inverse column. |
| dependency | [direction sampling assertion](Yin_C_F0499_v1.md#statement) | Uniform estimates for sampled directions. |
| dependency | [disjoint packet test](Yin_C_F0498_v1.md#statement) | Disjoint packet count and common vector. |
| dependency | [the count for tuples](Yin_C_F0498_v1.md#samples) | Polynomial test after specifying the first component. |
| dependency | [the inverse row choice](Yin_C_F0498_v1.md#direction) | Choice of a nonzero inverse entry. |
| dependency | [passing to the common observation](Yin_C_F0501_v1.md#leaves) | Passage from groups to a common family of leaves. |
| dependency | [the last finite collection of inverse formulas](Yin_C_F0500_v1.md#formulas) | Second selection of a vector with the specified component. |
| dependency | [space obtained by grouping the leaves](Yin_C_F0500_v1.md#space) | Spaces for the observation on each group of leaves. |
| dependency | [the inverse minor identity in the middle channels](Yin_C_F0621_v1.md#border) | Degree after multiplication by one determinant. |
| dependency | [the simultaneous height comparison](Yin_C_F0504_v1.md#heights) | Local determinant and exterior heights. |
| dependency | [local oscillation (4)](Yin_C_F0500_v1.md#oscillation) | Uniform area bound for polynomial vectors. |
| dependency | [candidate marks](Yin_C_F0441_v1.md#statement) | Product representation and cut estimates. |
| dependency | [measurability and probability argument](Yin_C_F0504_v1.md#application) | Conditioning the ordinary graph, extension to unbounded witnesses and summability. |
| dependency | [the reflected test](Yin_C_F0503_v1.md#grids) | Menus, labels and counts. |
| dependency | [the proof of (5)](Yin_C_F0623_v1.md#row) | Finite columns and derivative in a surviving coordinate. |
| dependency | [the reflected test](Yin_C_F0503_v1.md#rank) | Using the distinguished leaf and pool coefficients. |
| dependency | [common selection of inverse columns](Yin_C_F0507_v1.md#scale) | One choice of columns on a disk. |
| dependency | [minimal row form](Yin_C_F0622_v1.md#reconstruct) | Recovery after taking the smallest row pair and quotient. |
| dependency | [the recovery estimate with additional spaces](Yin_C_F0495_v1.md#statement) | Estimated cost and number of dimensions in the common recovery method. |
| dependency | [coordinate choice from leading singular vectors](Yin_C_F0507_v1.md#observation) | Lower estimate on a subset of columns. |
| dependency | [compact exhaustion](Yin_C_F0507_v1.md#columns) | Cramer extension to all columns and compact exhaustion. |
| dependency | [the middle criterion](Yin_C_F0621_v1.md#statement) | Equivalence at sublinear cutoffs and powers. |
| review | [Independent review](../audits/reviews/Yin_R_F0629_v1.md#finding) | Independent review of the fixed cutoff for the strict nonconstant numerator with a moving singular denominator. |
