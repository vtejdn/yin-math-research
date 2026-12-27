---
author: Yin
---

# A growing channel estimate with different maps on the two triangles

<a id="statement"></a>
<a id="ordered"></a>
## An ordered estimate with a specified set of observing rows

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the conditional records and rates](Yin_C_F0738_v1.md#statement), here with symmetric real site matrices, zero diagonals, and
\[
          \|\xi_{il}\|\le\sqrt n\,\ell^{C_0}\qquad(i<l)
\]
for a fixed \(C_0\ge1\).
In particular use \(\ell=\log n,\ v=\log\ell,\ 0<s\le\ell,\ (v+a_n)\ell/s^2\to0,\ \varepsilon=e^{-s/10}\), with \(a_n\ge0\), and choose \(\rho\ge\sqrt{(v+a_n)/\ell}\) with \(\rho\ell/s\to0\).
The centered real raw vectors have uniformly bounded second moments and an offset representation
\[
           \xi=b+Z',\quad b=\mathbb E(\xi\mid\mathcal D),\qquad
       \mathbb E Z'(Z')^{\mathsf T}\succeq c e^{-2a_n}I,\qquad
                       \|Z'\|\le C\sqrt n\,e^{-s/2}.
\]
The \(g\) entries above the diagonal at a given unordered pair form one random vector divided by \(\sqrt n\), with \(g\) fixed and independent records at distinct pairs.
Put \([i,l]=+\) for \(i<l\) and \([i,l]=-\) for \(i>l\).
On \(I\subseteq[n]\) let \(Y\) have rows \(y_i^{\mathsf T}\), and define the rows of \(L_I(Y)\) by transposing
\[
              D y_i+\sum_{j=1}^g\sum_{l\in I\setminus\{i\}}X_{j,il}B_j^{[i,l]}y_l .
\]
All channels are real, with input and output dimension \(p\le C\ell/s\) and operator norms at most \(\ell^C\).
Take any observation set \(J\subseteq I\), any common input subspace \(E_0\) containing all rows of \(Y\), and any orthogonal projection \(\pi\) in the output.
Write \(\pi_i=I_p\) on \(J\), \(\pi_i=\pi\) elsewhere and \(\Pi\) for the corresponding operation on rows.
For every real subspace \(0\ne E\subseteq E_0\) of dimension \(k\), take an isometry \(U_E\) onto \(E\) and assume
\[
 \begin{split}
 M_E&=[DU_E,\ (B_j^\sigma U_E)_{j,\sigma}],\\
            s_{k+1}(M_E)&\ge\ell^{-C},\qquad
               s_k(\pi M_E)\ge\ell^{-C}.                              \tag{1}
 \end{split}
\]
Only the corresponding inequality is needed on a nonempty class of rows.
Thus the second inequality can be dropped if \(J=I\).

Partition \([n]\) into \(m=\lceil\ell^8\rceil\) successive intervals of nearly equal size.
Write \(I_t\) for the intersection of interval \(t\) with \(I\), and \(t(i)\) for the interval containing \(i\).
Put
\[
 \begin{split}
 H_t^\sigma&=\sum_{l\in I_t,j}B_j^\sigma y_l y_l^{\mathsf T}(B_j^\sigma)^{\mathsf T},\\
 R_t^-&=\sum_{u<t}H_u^-,\qquad
 R_t^+=\sum_{u>t}H_u^+,\qquad R_t=R_t^-+R_t^+ .
 \end{split}
\]
Fix positive constants \(C,\eta\).
Assume
\[
 \|Y\|_{\rm F}=1,\qquad
 \max_i\|y_i\|\le e^{s/5}\ell^C/\sqrt n,\qquad
 \#\{i\in J:\operatorname{Tr} R_{t(i)}\ge e^{-s/10}\}\ge\eta n.         \tag{2}
\]
For each fixed \(I\) allow \(e^{Cn}\) prescribed real subspaces \(Z\subseteq\mathbb R^I\) of dimension \(z\le C\rho n\) given data independent of the pairs inside \(I\).
Use \(Z^p\) for matrices with all columns in \(Z\).
Then almost surely eventually, under arbitrary coupling, simultaneously in all the data above,
\[
                 \operatorname{dist}_{\rm F}(\Pi L_I(Y),Z^p)
                                                >\varepsilon .       \tag{3}
\]
In particular the numerical channel data, the projection and the set of observing rows can depend on the sample.

The trace condition in (2) cannot simply be dropped.
For instance take \(p=2\), \(D=I_2\), \(B^+=E_{21}\), \(B^-=0\), \(E_0=\mathbb R e_1\) and \(J=I=[n]\), so (1) holds.
Set \(k=\lceil n/\ell^2\rceil\), let \(Z\) be the coordinate space on the first \(k\) sites and put \(y_i=e_1/\sqrt k\) there, zero elsewhere.
The row cap holds with \(C\ge1\), yet every output is supported on those same sites, as only the earlier rows receive a nonzero noise image.

A second version uses \(I=[n]\), \(Z=0\), fixed bounded \(p\), \(\pi=I_p\) and only the lower bound \(s_k(M_E)\ge\ell^{-C}\) on all real planes.
Instead of (2) require the same normalization and row cap, and that \(Y\) vanish on both the first and the last \(b=\lceil\rho n\rceil\) sites.
Then (3) still holds.
Consequently the full kernel in this second version without any row or zero constraint has dimension at most \((2p+1)b\).
In particular the real auxiliary substitution criterion from [the fixed order kernel bound](Yin_C_F0733_v1.md#nullity) suffices using both signs as separate numerical generators.

<a id="argument"></a>
<a id="fourier"></a>
## The fixed input estimate

A development agent prepared the ordered estimate for Yin on 2026-12-27.
Use \(\|X_{j,\sigma}\|\le\ell^{C_0+2}\) for the two strict triangles, almost surely eventually.
The [trace moment proof](Yin_C_F0733_v1.md#fourier) works unchanged for each triangle after scaling the matrices by \(\ell^{-C_0}\), since inserting deterministic zeros removes terms and every absolute expectation used there is bounded in the same way.
For fixed numerical data with the row cap, a fixed center \(T_0\) and
\[
                \mathcal J(S)=\sum_a\log^+(s_a(S)/\varepsilon)
\]
with zero contribution at zero, we have
\[
 \Pr\{\|\Pi L_I(Y)-T_0\|_{\rm F}\le4\varepsilon\}
 \le\exp\left(-\sum_{i\in I}\mathcal J(\pi_i R_{t(i)}^{1/2})
                       +O(np(1+a_n)+mp^2s)\right).                          \tag{4}
\]
Indeed use the smoothing function and frequency box of [the fixed input calculation](Yin_C_F0733_v1.md#fourier).
For the pair \(i<l\) the coefficients at frequencies \(t_i,t_l\in[-4,4]^p\) are
\[
        \varepsilon^{-1}\big(t_i^{\mathsf T}\pi_i B_j^+ y_l
                          +t_l^{\mathsf T}\pi_l B_j^- y_i\big).
\]
Their norm times the bound on the centered fluctuation is \(O(\ell^{C'}e^{-s/2+s/5}/\varepsilon)=o(1)\).
Use [the conditional difference calculation](Yin_C_F0738_v1.md#clip), with no clipping, to bound the modulus by \(\exp(-c e^{-2a_n}\mathcal Q/\varepsilon^2)\), where \(\mathcal Q\) sums the squared bracketed expressions over pairs and coordinates.
Discard all pairs inside individual intervals from this nonnegative form.
On the frequency subspace defined by
\[
                   \sum_{i\in I_t} y_i t_i^{\mathsf T}\pi_i=0
                         \qquad(1\le t\le m)
\]
the cross terms between two distinct intervals sum to zero.
Indeed the sum for a fixed \(j\) and intervals \(t<u\) before the factor two is
\[
 \operatorname{Tr}\left[
       \Big(\sum_{i\in I_t}y_i t_i^{\mathsf T}\pi_i\Big) B_j^+
       \Big(\sum_{l\in I_u}y_l t_l^{\mathsf T}\pi_l\Big) B_j^-
                  \right].
\]
The remaining terms give exactly \(\sum_i\|R_{t(i)}^{1/2}\pi_i t_i\|^2\).
Use the Gaussian integral after inserting the factor \(\exp(-\sum_i\|t_i\|^2)\) as in the same calculation.
The subspace has codimension at most \(mp^2\), and the logarithms of the eigenvalues lost by restriction in the determinant bound are \(O(s)\) since \(\|R_t\|\le 2g\ell^{2C}\).
Scaling each covariance square root by \(e^{-a_n}\) loses at most \(p a_n\) in the sum of positive logarithms per row.
This proves (4).

<a id="comparison"></a>
## Counting inputs on the intervals

Call an interval regular when
\[
                      H_t^\sigma\preceq R_t^\sigma+\varepsilon^2 I_p
                                    \quad(\sigma=+,-).
\]
At most \(O(ps)\) intervals are irregular.
Indeed in the increasing scan for the minus sign the positive matrix \(R_t^-+\varepsilon^2 I_p\) is incremented by \(H_t^-\).
If the inequality fails, conjugating the increment by the inverse square root of the current matrix gives an eigenvalue above one, so the determinant increases by a factor above two.
The total logarithmic increase is \(O(ps)\) by the norm and dimension bounds.
Scan in reverse for the plus sign.

Fix \(I,J,Z\), conditioning only on the independent data specifying the menu.
At a violation of (3) on the triangle norm test, the nearest point of \(Z^p\) has norm at most \(\ell^{C'}\).
Take a single Frobenius net in that ball of \(Z^p\) at mesh \(\varepsilon\ell^{-C''}\) with \(C''\) sufficiently large.
The logarithmic count is \(O(zps)\).
Fix its chosen point \(T_0\).
For a class \(A=I_t\cap J\) or \(I_t\setminus J\) let \(P_A\) be the orthogonal projection off the column space of \(T_0|_A\) in the site coordinates of \(A\).
Put \(Y_A^\circ=P_A Y|_A\) and \(\pi_A=\pi_i\) for \(i\in A\), omitting empty classes.
The removed site dimension is at most \(p\) per class.
This avoids paying for restrictions of \(Z\) separately in every interval.

For a regular interval, projecting the equation on \(A\) and using the norm test gives, for \(w\in\mathbb R^p\),
\[
 \|Y_A^\circ D^{\mathsf T}\pi_A w\|
       \le C'\ell^{C_0+2}\big(\|R_t^{1/2}\pi_Aw\|+\varepsilon\|w\|\big).       \tag{5}
\]
In fact the columns to the left contribute at most
\(\ell^{C_0+2}\sqrt g\,\|(R_t^-)^{1/2}\pi_Aw\|\), by Cauchy–Schwarz in the component index and the triangle norm bound.
Use the plus sum on the right, and \(H_t^\pm\) in the same way for both triangular parts within the interval.
The latter are bounded by regularity, and the projected error is at most \(2\varepsilon\|w\|\).
Also
\[
 \sum_{j,\sigma}\|Y_A^\circ(B_j^\sigma)^{\mathsf T}\pi_Aw\|^2
       \le\|R_t^{1/2}\pi_Aw\|^2+2\varepsilon^2\|w\|^2 .              \tag{6}
\]
Take \(E\) spanned by the first \(k\) right singular vectors of \(Y_A^\circ\) with \(s_k(Y_A^\circ)>0\).
These belong to \(E_0\).
The sum of the squares on the left of (5) and (6) dominates \(s_k(Y_A^\circ)^2\|M_E^{\mathsf T}\pi_A w\|^2\).
By (1) and the min-max principle,
\[
   s_{k+a}(\pi_A R_t^{1/2})+\varepsilon
                    \ge c'\ell^{-C-C_0-2}s_k(Y_A^\circ)
\]
with \(a=1\) on \(J\) and \(a=0\) elsewhere.
Use \(a=0\) everywhere in the second version.
As in [the comparison of logarithms](Yin_C_F0733_v1.md#comparison), this proves
\[
       \mathcal J(\pi_A R_t^{1/2})
                  \ge \mathcal J(Y_A^\circ)-O(pv)+g_A,               \tag{7}
\]
where \(g_A=s/30\) on observed classes meeting the trace threshold of (2) in the first version and zero otherwise.
Indeed the first singular value there is at least \(e^{-s/20}/\sqrt p\), and the rest cover the singular values of the input up to the stated logarithmic loss.
This gain holds also at \(Y_A^\circ=0\).

In the second version partition each interval instead by membership in the two end sets together and their complement.
A violation on the norm test implies
\[
                \sum_{t,\sigma}\operatorname{Tr}H_t^\sigma
                                                  \ge\ell^{-C_1}.
\]
Indeed the line bound \(s_1(M_E)\ge\ell^{-C}\) on individual nonzero rows and the normalization give this lower bound for the sum with \(\|YD^{\mathsf T}\|_{\rm F}^2\) added.
The equation with \(Z=0\) and the norm test bound that extra term by \(C'\ell^{2C_0+4}\) times the original sum plus \(2\varepsilon^2\).
One sign accounts for at least half the lower bound.
If it is plus, every row of the first \(b\) sites except possibly the last partly intersecting interval sees all its mass, by the zero condition.
Use the last \(b\) sites for minus.
Thus on at least \(b-\lceil n/m\rceil\) end rows we may use \(g_A=s/30\) in (7), prior to discarding irregular intervals, since the input on these rows vanishes.

<a id="nets"></a>
## Uniformity of the bounds

For fixed \(T_0\) cover \(Y\) at Frobenius mesh \(\varepsilon\ell^{-C''}\) by binning the singular values of each \(Y_A^\circ\) as in [the input net](Yin_C_F0733_v1.md#nets).
Take one bin up to \(\varepsilon\), then successive dyadic bins, with upper endpoints \(u_{A,i}\), and put \(J_A^*=\sum_i\log(u_{A,i}/\varepsilon)\).
It differs from \(\mathcal J(Y_A^\circ)\) by at most \(p\log 2\).
For fixed bins the logarithmic count for \(Y\), the numerical maps and the output projection is at most
\[
                   \sum_A |A|J_A^*+O(npv+mp^2s).
\]
Indeed cover each right orthogonal matrix and the components removed by the site projections at cost \(O(p^2s)\) per class, and the columns in that basis by Euclidean balls of radii \(\varepsilon\ell^{-C_2}\) in balls of radii \(u_{A,i}\).
A sufficiently large fixed \(C_2\) absorbs all factors from \(m,p\), diameters and change of basis since these are at most powers of \(\ell\).
The numerical maps and \(\pi\) cost \(O(p^2s)\).
The logarithmic bin count is \(O(mp\log s)\).

Choose representatives within the cells using only deterministic restrictions, including (7) with the required total gain on regular intervals, the bin conditions, row bounds, and the bound on the number of irregular intervals.
These restrictions are available on every violation on the norm test.
They need no conditioning on that event.
All the restrictions and the existence tests can be taken measurable by finite-dimensional real coordinates, with the log sums equivalently expressed as products of clipped singular values.
On the norm test the representative has residual at most \(4\varepsilon\) against \(T_0\) whenever a violation is in its cell, by the triangle inequality and sufficiently fine meshes.
Apply (4) to it.

An irregular interval costs at most \(O(\lceil n/m\rceil p s)\) in uncancelled entropy and lost gain.
The logarithmic union bound after summing the bins, sets, dimensions and menus is at most
\[
       -\frac{s}{30} r+
       O\big(np(v+a_n)+zps+mp^2s+\lceil n/m\rceil p^2s^2\big),
\]
where \(r=\eta n\) in the first version and \(r=b-\lceil n/m\rceil\) in the second.
The error is \(o(rs)\) by \(p(v+a_n)=o(s)\), \(p\rho=o(1)\), and, in the second version, \(p=O(1)\), \(z=0\), \(v+a_n=o(\rho s)\).
The probabilities sum, proving (3).
If the kernel dimension exceeds \((2p+1)b\), setting the two end blocks to zero leaves more than \(b\) dimensions.
The [Gaussian choice in a subspace](Yin_C_F0733_v1.md#nullity) gives a normalized input there with row bound \(\ell/\sqrt n\), contradicting the second version after increasing \(C\).

## Current assessment

[Selected decision](#decision-ordered-rectangles-reviewed)

## Assessment history

### Decision ordered-rectangles-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:44 |
| status | open |
| reason | The proposed estimate counts the two directions by successive intervals, projects away a single center in the translation space and allows conditional fluctuations with decreasing covariance. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered estimate](#statement) | Projected equations with positive observation density and a lower visibility bound, and the separate fixed-order kernel estimate. |
| argument | [Fixed-input calculation](#argument) | Removing the quadratic cross terms between intervals before Fourier integration. |
| support | [Regular intervals](#comparison) | Determinant growth for the cumulative forms and drift comparison for a single global center. |
| support | [Uniform estimates](#nets) | Singular value bins, projection costs and summable bounds. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [the conditional records and rates](Yin_C_F0738_v1.md#statement) | Independent records and the rates for the loss in conditional variance. |
| dependency | [Gaussian choice in a subspace](Yin_C_F0733_v1.md#nullity) | Reduction of a large kernel to small rows and the amplified test at fixed order. |
| dependency | [the fixed input calculation](Yin_C_F0733_v1.md#fourier) | Triangle norm, smoothing and Gaussian integration. |
| dependency | [the conditional difference calculation](Yin_C_F0738_v1.md#clip) | Characteristic function estimate with the conditional residual. |
| dependency | [the comparison of logarithms](Yin_C_F0733_v1.md#comparison) | Singular values of drift and noise images and the gain under observation. |
| dependency | [the input net](Yin_C_F0733_v1.md#nets) | Nets for projected inputs and deterministic representatives. |

### Decision ordered-rectangles-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:49 |
| status | proved |
| reason | The independent review verifies the two-order Fourier bound, projected drift inequality, separate use of a global translation center on the intervals and the fixed-order kernel argument. In the first case the visibility threshold is required on a positive fraction of observing rows, and the menu must be independent of the interior pairs at fixed sites. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered estimate](#statement) | Projected equations with positive observation density and a lower visibility bound, and the separate fixed-order kernel estimate. |
| argument | [Fixed-input calculation](#argument) | Removing the quadratic cross terms between intervals before Fourier integration. |
| support | [Regular intervals](#comparison) | Determinant growth for the cumulative forms and drift comparison for a single global center. |
| support | [Uniform estimates](#nets) | Singular value bins, projection costs and summable bounds. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [the conditional records and rates](Yin_C_F0738_v1.md#statement) | Independent records and the rates for the loss in conditional variance. |
| dependency | [Gaussian choice in a subspace](Yin_C_F0733_v1.md#nullity) | Reduction of a large kernel to small rows and the amplified test at fixed order. |
| dependency | [the fixed input calculation](Yin_C_F0733_v1.md#fourier) | Triangle norm, smoothing and Gaussian integration. |
| dependency | [the conditional difference calculation](Yin_C_F0738_v1.md#clip) | Characteristic function estimate with the conditional residual. |
| dependency | [the comparison of logarithms](Yin_C_F0733_v1.md#comparison) | Singular values of drift and noise images and the gain under observation. |
| dependency | [the input net](Yin_C_F0733_v1.md#nets) | Nets for projected inputs and deterministic representatives. |
| review | [Independent review](../audits/reviews/Yin_R_F0745_v1.md#finding) | Independent review of the ordered rectangular estimate and kernel dimension with two different triangular channel maps. |
