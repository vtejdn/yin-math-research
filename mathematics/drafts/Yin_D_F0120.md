---
author: Yin
---

# Ordered rows and recovery with a growing number of levels

<a id="scope"></a>
## Question

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider whether the [rectangular estimate](../claims/Yin_C_F0733_v1.md#statement) extends to the two orders of an entry with possibly different channel maps.
This is a working calculation for Yin of 2026-12-27.

The [ordered estimate](#ordered) requires sufficiently many rows to receive large noise images.
Its fixed order nullity conclusion needs no such assumption.
For rotating phases the main application is [the estimate (27) for arbitrary strict flags](#flags) with scalar observation on any fixed positive fraction of sites, as needed for [the two ends of the sample](../claims/Yin_C_F0731_v1.md#columns).
It uses the [estimate in squared norm](#squares) and [successive intervals](#iteration) to find useful restrictions without a bound on the inputs.
For noiseless factors we allow additional short products on the primary sites, which the [quotient in (31)](#quotient) removes at fixed cost in the count.
The [separate criterion (8)](#recovery) is useful for general ordered systems when the support is unrestricted in position and the two directions admit direct comparisons.

<a id="ordered"></a>
## An ordered estimate with a specified set of observing rows

Use the arrays and rates of [the rectangular estimate](../claims/Yin_C_F0733_v1.md#statement), taking each real \(X_j\) symmetric.
Thus \(\ell=\log n,\ v=\log\ell,\ 0<s\le\ell,\ s^2/(\ell v)\rightarrow\infty,\ \varepsilon=e^{-s/10}\) and \(\rho=\sqrt{v/\ell}\).
The \(g\) entries above the diagonal at a given unordered pair form one random vector, with \(g\) fixed.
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
 \max_i\|y_i\|\le\ell^C/\sqrt n,\qquad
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
In particular the real auxiliary substitution criterion from [the fixed order kernel bound](../claims/Yin_C_F0733_v1.md#nullity) suffices using both signs as separate numerical generators.

<a id="fourier"></a>
## The fixed input estimate

Use \(\|X_{j,\sigma}\|\le\ell^2\) for the two strict triangles, almost surely eventually.
The [trace moment proof](../claims/Yin_C_F0733_v1.md#fourier) works unchanged for each triangle since inserting deterministic zeros removes terms and every absolute expectation used there is bounded in the same way.
For fixed numerical data with the row cap, a fixed center \(T_0\) and
\[
                \mathcal J(S)=\sum_a\log^+(s_a(S)/\varepsilon)
\]
with zero contribution at zero, we have
\[
 \Pr\{\|\Pi L_I(Y)-T_0\|_{\rm F}\le4\varepsilon\}
 \le\exp\left(-\sum_{i\in I}\mathcal J(\pi_i R_{t(i)}^{1/2})
                       +O(np+mp^2s)\right).                          \tag{4}
\]
Indeed use the smoothing function and frequency box of [the fixed input calculation](../claims/Yin_C_F0733_v1.md#fourier).
For the pair \(i<l\) the coefficients at frequencies \(t_i,t_l\in[-4,4]^p\) are
\[
        \varepsilon^{-1}\big(t_i^{\mathsf T}\pi_i B_j^+ y_l
                          +t_l^{\mathsf T}\pi_l B_j^- y_i\big).
\]
Their norm times the raw vector bound is \(O(\ell^{C'}e^{-s/2}/\varepsilon)=o(1)\).
The same cosine argument bounds the modulus by \(\exp(-c\mathcal Q/\varepsilon^2)\), where \(\mathcal Q\) sums the squared bracketed expressions over pairs and coordinates.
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
       \le C'\ell^2\big(\|R_t^{1/2}\pi_Aw\|+\varepsilon\|w\|\big).       \tag{5}
\]
In fact the columns to the left contribute at most
\(\ell^2\sqrt g\,\|(R_t^-)^{1/2}\pi_Aw\|\), by Cauchy–Schwarz in the component index and the triangle norm bound.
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
                    \ge c'\ell^{-C-2}s_k(Y_A^\circ)
\]
with \(a=1\) on \(J\) and \(a=0\) elsewhere.
Use \(a=0\) everywhere in the second version.
As in [the comparison of logarithms](../claims/Yin_C_F0733_v1.md#comparison), this proves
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
The equation with \(Z=0\) and the norm test bound that extra term by \(C'\ell^4\) times the original sum plus \(2\varepsilon^2\).
One sign accounts for at least half the lower bound.
If it is plus, every row of the first \(b\) sites except possibly the last partly intersecting interval sees all its mass, by the zero condition.
Use the last \(b\) sites for minus.
Thus on at least \(b-\lceil n/m\rceil\) end rows we may use \(g_A=s/30\) in (7), prior to discarding irregular intervals, since the input on these rows vanishes.

<a id="nets"></a>
## Uniformity of the bounds

For fixed \(T_0\) cover \(Y\) at Frobenius mesh \(\varepsilon\ell^{-C''}\) by binning the singular values of each \(Y_A^\circ\) as in [the input net](../claims/Yin_C_F0733_v1.md#nets).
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
       O\big(npv+zps+mp^2s+\lceil n/m\rceil p^2s^2\big),
\]
where \(r=\eta n\) in the first version and \(r=b-\lceil n/m\rceil\) in the second.
The error is \(o(rs)\) by \(pv=o(s)\), \(p\rho=o(1)\), and, in the second version, \(p=O(1)\), \(z=0\), \(v=o(\rho s)\).
The probabilities sum, proving (3).
If the kernel dimension exceeds \((2p+1)b\), setting the two end blocks to zero leaves more than \(b\) dimensions.
The [Gaussian choice in a subspace](../claims/Yin_C_F0733_v1.md#nullity) gives a normalized input there with row bound \(\ell/\sqrt n\), contradicting the second version after increasing \(C\).

<a id="recovery"></a>
## A criterion for recovering unbounded inputs

Use [the padded spaces and norms](../claims/Yin_C_F0734_v1.md#statement) for the \(2g\) complex matrices \(N_j^\sigma\) and drift \(N_0\), with the fixed real auxiliary size and real auxiliary matrices there.
The physical ordered system retains only \(g\) site arrays.
The \(g\) components on a given pair may be dependent.
Write \(h=\lceil\ell/s\rceil\) and require \(\dim_{\mathbb C} V=\dim_{\mathbb C} H\le C h\).
Use \(T_{abj}^\sigma=F_{ab}N_j^\sigma\), denoting products by \(T_w\).
In particular both signs occur in the weighted norm.
The following sufficient hypothesis concerns the physical products before passing to the dual.

For each \(T_{abj}^\sigma\) and either prescribed final sign \(\tau\), suppose there is an exact expansion
\[
            T_{abj}^\sigma=\sum_u c_u T_u,\qquad
       2\le |u|\le C h,\qquad
       \text{last sign of }u=\tau,\qquad \sum_u|c_u|\le e^{C h}.        \tag{8}
\]
The cost allows exponential loss in \(h\) since \(h=o(s)\).
The lower length two will be used to control the input on the last exceptional sites.

For the Gaussian lists \(G\) and source support \(P\) of [full square recovery](../claims/Yin_C_F0735_v1.md#statement), use the equations
\[
 \begin{split}
         D y_i+\sum_{j=1}^g\sum_{l\ne i}X_{j,il}B_j^{[i,l]}y_l
            &=\psi_i,\qquad
         \psi_i=f_i+\sum_a G_{ia} z_a,\qquad f_i=0\quad(i\notin P).
 \end{split}                                                         \tag{9}
\]
Fix \(\eta>0\) and suppose \(|b_0 y_i|\le1\) on some \(J\subseteq[n]\setminus P\) of size at least \(\eta n\).
No bounds on the other inputs or the right hand side are assumed.
Almost surely eventually under any coupling, uniformly over all the choices above,
\[
 \begin{split}
       \Big(\sum_a\|z_a\|_H^2\Big)^{1/2}&\le n^{10},\\
   \omega^{|w|}\big(|y_i(T_w)|+|\psi_i(T_w F_{ab})|\big)
                             &\le e^{C_1\ell^2}\quad(|w|\ge 1,\ i\in[n]),\\
                    |y_i(I)|&\le e^{C_1\ell^2}\quad(i\notin P).         \tag{10}
 \end{split}
\]
In particular only site units on \(P\) are needed for the unbounded coefficients in the representation of the empty word.

Let \(e_0\in V\) be evaluation on the padded scalar.
It is a unit vector orthogonal to \(V_0=\ker b_0\), killed by every \(B_j^\sigma\).
Put \(x_i=y_i-(b_0y_i)e_0\).
On \(V_0\), each sign separately satisfies
\[
                    \|x\|_V\le e^{C_2 h}
                  \Big(\sum_j\|B_j^\tau x\|_H^2\Big)^{1/2}.           \tag{11}
\]
Indeed expand the last letter in \(\omega^{|w|+1}x(T_w T_{abj}^\sigma)\) by (8).
For a fixed replacement word \(u\) ending in \(\tau\), write \(u=u'(a',b',j',\tau)\).
The squared sum of the resulting evaluations before the coefficient, over all \(w\), is at most \(\omega^{-2|u'|}\|B_{j'}^\tau x\|_H^2\) by injectivity of \(w\mapsto wu'\).
Use the triangle inequality and then the finitely many original last letters in the norm of \(V_0\).

<a id="projected"></a>
### The projection away from the empty coordinate

This step uses only the padded system and also applies without (8).
On rows outside \(J\) we will project off \(\mathbb C D e_0\) in \(H\).
Let \(\pi\) be this orthogonal projection onto \((\mathbb C D e_0)^\perp\), using realification throughout (1).
The first inequality of (1) on the real space underlying \(V_0\) follows from [the real dimension gain](../claims/Yin_C_F0734_v1.md#statement).
For the second, the auxiliary substitution \(\mathcal D\) in that result maps \((\mathbb C e_0)^r\) onto \((\mathbb C D e_0)^r\), where \(r\) is the auxiliary order.
Thus \(\pi^{\oplus r}\mathcal D\) has least stretch bounded below on \(V_0^r\) by taking distance from these two subspaces and using the inverse bound.
Project the columns of \(\pi M_E\) to \(k-1\) dimensions with error \(s_k(\pi M_E)\).
The projected auxiliary map has a kernel on \(E^r\) by real dimension since the auxiliary matrices are real.
On a unit kernel vector the unprojected auxiliary map with output in \((\pi H)^r\) has norm at most a constant times \(s_k(\pi M_E)\).
This proves (1).

<a id="exterior"></a>
## Bounds for terms coming from a small set

Here are two scalar tests as in [the exterior argument for full square recovery](../claims/Yin_C_F0735_v1.md#exterior).
Let \(A\) be a set of size \(a\le5n/\ell^2\).
On any \(J'\subseteq[n]\setminus A\) with \(|J'|\ge\eta n/2\) project off both triangular columns from \(A\) for each \(j\).
The restricted, projected \(G\) has least stretch bounded below by \(c_\eta>0\) when the list is nonempty, and \(\|G\|\) is bounded above.
For fixed sets condition on the arrays.
The projection has rank at least \(\eta n/3\).
For a fixed complex unit vector of coefficients the squared norm after projection is the sum of that many independent exponentials of mean \(1/n\).
The lower tail at a sufficiently small positive constant costs at most \(e^{-3n}\) by the exponential moment at a negative argument.
Use the bounded upper norm and fixed fine net as in that argument, with \(e^{o(n)}\) points since the width is \(O(\rho n)\).
The set choices cost at most \(4^n\) and the upper norm test is made only once.

For the second test take \(a>0\), \(d_n=e^s\), and assume
\[
     \left|\sum_{j=1}^g\sum_{l\in A} X_{j,il}u_{jl}^{[i,l]}\right|
                             \le H_*\qquad(i\in J'),                 \tag{12}
\]
with \(H_*>0\) and arbitrary complex scalars \(u_{jl}^\sigma\).
For a fixed \(\tau\), call a site \(l\in A\) large if
\[
                     \|(u_{jl}^\tau)_j\|>n^2 H_* .                    \tag{13}
\]
We need the following two conclusions simultaneously, almost surely eventually.

* For the first use \(a\) is between \(n/\ell^2\) and \(5n/\ell^2\).
  Fewer than \(a/\sqrt{d_n}\) sites are large with at least \(\eta n/8\) rows of \(J'\) satisfying \([i,l]=\tau\).
* For the second use take \(J'=[n]\setminus(A\cup P)\) and require the bound (12) on **all** those rows.
  Fewer than \(a/\sqrt{d_n}\) sites in the first half are large with \(\tau=-\), and likewise in the second half with \(\tau=+\).

For the first conclusion normalize \(H_*=1\).
If \(b_*=\lceil a/\sqrt{d_n}\rceil\) qualifying sites exist, there is a cut such that all of them send in the indicated direction to a prefix or suffix \(R\) of \([n]\) with \(A\) deleted, and at least \(\eta n/8\) rows of \(R\) pass (12).
For example for plus take the prefix strictly preceding the smallest qualifying site.
Fix \(A,R,\tau\), but leave the passing rows unspecified.

For each fixed list with \(b_*\) such large sites, the probability of passing the relaxed bounds that both real and imaginary parts have modulus less than two tends to zero uniformly on every row of \(R\).
Indeed the [independent vector difference test](../claims/Yin_C_F0735_v1.md#exterior) gives at each such site a change of modulus at least \(n^2\sqrt{c/n}\) with probability at least \(c'd_n/n\) on taking two independent copies.
Thus with probability tending to one at least \(c'' b_*d_n/n\) sites have this property by the variance bound by the mean, since \(b_*d_n/n\ge\sqrt{d_n}/\ell^2\).
Use the same real or imaginary coordinate on at least half of them with absolute change above four.
Conditional on the pairs of copies, independently swap the two members with fair coins.
On that coordinate order each pair of possible contributions increasingly.
Holding the other choices fixed, the subsets of larger choices that give a pass form an antichain since a single increase exceeds four.
For \(q\) coins the proportion of this antichain is at most \(2^{-q}\binom q{\lfloor q/2\rfloor}=O(q^{-1/2})\).
Indeed the initial segments of a uniform permutation meet the antichain at most once, and any fixed subset of size \(j\) has probability \(1/\binom qj\) of being such a segment.
The swap preserves the original law, proving the uniform assertion.

By continuity a witness to the claimed failure gives a rational list for the strict relaxed passes with the same large sites.
Choose the first such list from a fixed enumeration.
On an independent copy of the tested rows this list has fewer than \(\eta n/16\) passes with probability at least half for large \(n\), by the uniform estimate and Markov's inequality.
Now exchange the two copies independently row by row.
For each fixed pattern of passes on the two copies, their count difference after these exchanges is a sum of independent symmetric signs on the rows with unequal outcomes.
The probability of a difference at least \(\eta n/16\) is at most \(e^{-c_\eta n}\) by the exponential moment bound \(\cosh t\le e^{t^2/2}\).
The number of possible patterns is at most \(\exp(O(a\log(en/a)))\) by [the hyperplane count](../claims/Yin_C_F0735_v1.md#exterior), using at most \(8n\) hyperplanes on \(4ga\) real variables for the two lists of signs.
As there, any equality at the pass boundary can be moved to a strict failure by increasing the list slightly while keeping all strict passes.
The logarithmic count including \(A,R,\tau\) is \(o(n)\).
This proves the first assertion by summation, without taking a union over all possible sets of passing rows.

For the second assertion take all rows of the opposite half excluding \(A\cup P\).
Each large site sends the prescribed sign to every such row.
The [copied-row argument](../claims/Yin_C_F0735_v1.md#exterior) now applies directly.
The failure probability on the independent copy of each row for a fixed relaxed list is at least \(c'\min(1,b_*d_n/n)\) by swapping the first qualifying difference.
With probability at least half there are at least \(c''\min(n,a\sqrt{d_n})\) failures there.
The requirement that the first copy pass on every tested row therefore gives an exchange cost at most \(2^{-c''\min(n,a\sqrt{d_n})}\) for each pattern.
The same hyperplane count and the choices of \(A,P\) have logarithmic cost \(O(a\log(en/a)+\ell)\), absorbed with summable remainder.
This uses no restriction on the magnitudes of any coefficient.

<a id="restriction"></a>
## Selecting the restriction

Order the \(\|x_i\|_V\) on \(P^c\) nonincreasingly as \(b_1,b_2,\ldots\), and put \(k_0=\lceil n/\ell^2\rceil\).
We claim
\[
                            b_{k_0}\le n^{10}(1+b_{2k_0}).             \tag{14}
\]
Let \(A\) consist of \(P\) and the first \(2k_0\) sites in this order, and put \(H_*=1+b_{2k_0}\).
On \(J'=J\setminus A\), the drift and noise from outside \(A\) have Frobenius norm at most \(C'\sqrt n(1+\ell^2)H_*\).
For the drift use \(|b_0 y_i|\le1\) on \(J'\), and for the noises use \(B_j^\sigma y_l=B_j^\sigma x_l\) everywhere.
Project (9) off the two triangular column lists from \(A\).
The Gaussian test bounds the coefficient norm and the Gaussian output norm by \(n^2 H_*\) for large \(n\).
Returning to (9), the sum from \(A\) satisfies (12) in each orthonormal coordinate of \(H\) with bound \(n^3 H_*\).
Every \(l\in A\) has at least \(\eta n/8\) rows of \(J'\) on at least one side.
The first conclusion following (13), applied to both signs and \(O(h)\) coordinates, thus gives at all but \(O(h a/\sqrt{d_n})=o(k_0)\) sites of \(A\) a sign \(\tau\) with
\[
                    \Big(\sum_j\|B_j^\tau x_l\|_H^2\Big)^{1/2}
                                      \le C'\sqrt h\,n^5 H_* .
\]
By (11) and \(h=o(\ell)\) these inputs are bounded by \(n^{10}H_*\).
This proves (14).

Suppose \(b_{2k_0}>n^5\).
As in [the order statistic restriction](../claims/Yin_C_F0735_v1.md#regular), (14) gives a consecutive segment among positions \(k_0,\ldots,2k_0\) with norms between \(B\) and \(2B\), where \(B> n^5/2\), of length at least \(c' k_0/\ell\).
Indeed those positions lie in \(O(\ell)\) dyadic intervals.
Drop \(P\) and all sites preceding this segment, leaving \(I\).
Use \(Y\) with rows the realifications of \(x_i/\mathcal N\) on \(I\), where \(\mathcal N^2=\sum_{i\in I}\|x_i\|_V^2\).
Then \(\mathcal N\ge c''\sqrt{k_0/\ell}\,B\), so the row cap in (2) holds for a fixed sufficiently large \(C\).
Use the observing rows \(I\cap J\) and projection \(\pi\) off \(\mathbb C D e_0\) elsewhere as above.

For fixed \(I,J\) take as \(Z\) the real span of all triangular columns from \(I^c\) to \(I\) and the real and imaginary parts of the Gaussian columns on \(I\), each restricted separately to the two classes \(I\cap J,I\setminus J\) and extended by zero to the other class.
It is independent of the interior pairs at fixed sets, of dimension \(O(\rho n)\), with at most \(2^n\) choices for each \(I\).
The right side and the terms from \(I^c\) therefore disappear modulo \(Z^p\), also after the row projections.
The omitted \(D e_0\) terms vanish on \(I\setminus J\), and on \(I\cap J\) their total normalized norm is at most \(C'\sqrt n/\mathcal N<\varepsilon\).

For every interval \(t\), (11) gives
\[
 \operatorname{Tr} R_t\ge e^{-2C_2 h}
                    \Big(1-\sum_{i\in I_t}\|y_i^{\rm norm}\|^2\Big),
                  \qquad y_i^{\rm norm}=x_i/\mathcal N .
\]
Here the lost sum is at most \(C''\ell^3\lceil n/m\rceil/n=o(1)\) by the actual bound on the segment.
Since \(h=o(s)\), (2) holds with \(\eta/2\) in place of \(\eta\).
This contradicts (3), proving \(b_{2k_0}\le n^5\).
The Gaussian estimate above now proves the first bound of (10), and \(\|x_i\|_V\le n^5\) off \(A\).

<a id="shrink"></a>
## Recovery on every site

Define
\[
                    M_i=\sup_{|w|\ge 2}\omega^{|w|}|y_i(T_w)|.
\]
It is at most \(n^5\) off \(A\).
For every word of positive length, (8) on its last letter implies
\[
 \omega^{|w|}|y_i(T_w)|\le e^{C_3 h} M_i,\qquad
 \omega^{|w|}|y_i(T_w F_{ab}N_0)|\le e^{C_4 h} M_i .                  \tag{15}
\]
For the latter use [the inverse block identity](../claims/Yin_C_F0734_v1.md#actions).
For every product of length at least two we can in addition prescribe its last sign \(\tau\) in a weighted expansion by such products with sum of absolute coefficients at most \(e^{C_3 h}\), by the same replacement.
All constants include the change of weights.

For each sign take a maximum absolute determinant basis of the weighted products of length at least two ending in that sign, in their own span, using any orthonormal coordinates on it.
Each basis has length at most \(\dim_{\mathbb C} V\).
As in [the positive word estimate](../claims/Yin_C_F0735_v1.md#length), the set becomes compact after adjoining zero since \(\omega^{|w|}T_w\) tends uniformly to zero with length.
Replacement of a single column bounds every coefficient of a weighted product in that basis by one.
If either span is zero the prescribed sign expansion implies that all the products of length at least two vanish.

Suppose \(M_i\le H_*\) off a set \(A'\) of size \(a\le5n/\ell^2\), where \(H_*\ge n^{12}\).
For a basis term \(\omega^{|w|+1}T_w F_{bc}N_j^\tau\), use (9) evaluated at \(T_w F_{bc}\) and multiplied by \(\omega^{|w|+1}\) outside \(A'\cup P\).
The drift is bounded by (15) since \(|w|\ge1\).
The Gaussian term is bounded by the first estimate in (10), the norm bound on \(G\) and the weighted norm of the terminal.
The terms from outside \(A'\) cost at most \(C'\sqrt n\,\ell^2 H_*\) by the triangle norm bounds and the definition of \(M_i\).
Thus the terms from \(A'\) satisfy (12) with bound \(n^{C_5}H_*\) and
\[
             u_{jl}^\sigma=\omega^{|w|+1} y_l(T_w F_{bc}N_j^\sigma)
\]
for all component indices \(j\).
Use the second conclusion following (13) for the minus basis in the first half, and for the plus basis in the second half.
After a union over these \(O(h)\) basis terms, (15) and the prescribed sign expansions give \(M_i\le n^{C_6}H_*\) off fewer than \(C' h a/\sqrt{d_n}\) sites.
The basis choices and all sets may depend on the whole sample by the uniformity of (12).
This step includes sites of \(P\) as transmitting sites.

Starting with \(A\), the count decreases at least by half when nonzero, so \(O(\ell)\) iterations bound every \(M_i\) by \(\exp(C_7\ell^2)\).
Use (15) and (9) on positive words to get the second line of (10), including the sites of \(P\).
Finally, on \(P^c\) evaluate (9) on a diagonal inverse block \(F_{aa}\).
Its drift is \(y_i(I)\) plus a bounded combination of positive evaluations by the inverse block identity.
The noises involve positive evaluations only, and the Gaussian contributions are bounded as before.
This proves the last line of (10).

<a id="products"></a>
## Obtaining the prescribed final sign for rotating phases

Consider [the two ordered matrices for a physical component](../claims/Yin_C_F0731_v1.md#statement) with phase \(\zeta_j\), allowing the real amplitude to vanish.
All factors including the inverse blocks preserve the split into direct and transpose orientations.
Switching a sign at a letter multiplies a product on these orientations by a commuting matrix \(\operatorname{diag}(d,\bar d)\) with \(d=\zeta_j^2\) or \(\bar\zeta_j^2\).
The padded coordinate of every nonempty product vanishes.
Write \(\delta_j=|\Im\zeta_j^2|\).

Here is a sufficient condition for (8).
For each \(j\) there is a positive polynomial \(E_j\) in the generators, of degree at most \(C h\) and coefficient sum in modulus at most \(e^{C h}\), with
\[
           E_j T_{abj}^\sigma=T_{abj}^\sigma
                          \quad\text{for all }a,b,\sigma .
\]
If \(\delta_j>0\), require that every word of \(E_j\) contain a component \(k\) with \(\delta_k\ge c\delta_j\) for a fixed \(c>0\).
For \(\delta_j=0\) there is no further condition.
Expand \(E_j T_{abj}^\sigma\).
For \(\tau=\sigma\) we are done, and a switch at a letter with \(\delta_j=0\) only introduces a scalar sign.
Otherwise choose an earlier occurrence of \(k\) in each term.
Write \(d_j,d_k\) for the multipliers of the two switches on the direct orientation.
Then
\[
     d_j^{-1}=\alpha+\beta d_k,\qquad
     \beta=\Im(d_j^{-1})/\Im d_k,\qquad
     \alpha=\Re(d_j^{-1})-\beta\Re d_k .
\]
The two real coefficients have moduli bounded by \(1+1/c\).
Thus the old product is \(\alpha\) times the product switched at the end plus \(\beta\) times the product switched at both positions, simultaneously on both orientations.
This extends [the repeated color identity](../claims/Yin_C_F0726_v1.md#most) with no inverse cost from small absolute phase differences.
It proves (8).

For example take \(O(h)\) diagonal summands of bounded orders apart from identical repetitions, with upper triangular flags as in [the positive product construction](../claims/Yin_C_F0735_v1.md#length).
Suppose a common polynomial \(L\) of bounded degree and coefficients has uniformly invertible action on every diagonal factor except the padding.
Suppose also that every word of \(L\) contains a component \(k\) satisfying \(\delta_k\ge c\max_j\delta_j\).
Let \(q\) be the product of the characteristic polynomials of \(L\) on the unpadded summands, ignoring identical repetitions.
Its degree is \(O(h)\), its coefficient sum is at most \(e^{C h}\), and \(|q(0)|\ge e^{-C h}\) by the norm and determinant bounds on the factors.
Then \(E_j=I-q(L)/q(0)\) works for every \(j\).
It is the identity on the unpadded summands by Cayley–Hamilton, and has zero constant term.
Expanding the powers of \(L\) gives the required bounds.

One way to meet this criterion on a neighborhood of a fixed tuple is to have the unital algebra of the generators on each unpadded diagonal factor equal to its full matrix algebra, and some component with \(\delta_k\ge c\max_j\delta_j\) acting nontrivially there.
Use a fixed qualifying set of components throughout the neighborhood.
Indeed the ideal generated by those components contains the identity on each such factor separately.
For a nonzero matrix \(T\) on the factor with \(T_{ij}\ne0\), the sum \(\sum_a E_{ai} T E_{ja}\) in matrix units is \(T_{ij}I\).
Thus on each factor some polynomial supported on words containing a qualifying component is invertible.
Take the finite union of these word lists at the center.
Each determinant on the space of coefficients is a nonzero polynomial, so the product of the finitely many determinants is nonzero somewhere.
The resulting common \(L\) has the desired bounds on a smaller neighborhood by continuity, also for stacks of arbitrarily many levels within it.
In the two-component model the two phases of each physical letter have the same \(\delta_j\), so the larger real amplitude can be used when checking this criterion.

There is also a separate sufficient condition on direct sums without off-diagonal extensions.
For a particular \(j\), one may construct \(L_j\) using only a qualifying component of the same physical letter in the ideal, on those summands where this letter acts nontrivially.
Other letters may still occur in the words.
When all other summands have \(T_{abj}^\sigma=0\) identically, the product \(q_j\) need only include the former summands.
This gives \(E_j T_{abj}^\sigma=T_{abj}^\sigma\) without requiring any relation between the phases of different physical letters.
The local uniform bounds require the chosen nonzero actions and inverse bounds to persist throughout the neighborhood.

<a id="rotation"></a>
## Recovery with no comparison between the phases

There is a different way to treat a direction which can be seen only near one end of the square.
It uses a lower bound for sums of squares from a small set of columns.
The estimate can be iterated \(O(h)\) times because each step costs at most a fixed power of \(\ell\).

Use (9) with the rotating matrices above and all the array, observation, dimension and Gaussian assumptions there, **without** (8).
Assume the fixed real auxiliary substitution contains a diagonal summand with only minus noises and one with only plus noises, both invertible with the prescribed bounds.
One can take their direct sum with a further reference substitution.
Use a bounded number of auxiliary coordinates in total.
Assume the physical products act on a direct sum of \(O(h)\) blocks of bounded order apart from identical repetitions and the scalar padding.
For now suppose one common positive polynomial \(L\) of bounded degree and coefficients has uniformly invertible action on every unpadded block.
There is no requirement on which letters occur in a word of \(L\).
Assume \(P\subseteq[n/4,3n/4]\).
Then for large \(n\), almost surely and simultaneously as in (10),
\[
 \left(\sum_i\|x_i\|_V^2\right)^{1/2}
                  \le e^{s/5}\sqrt n,\qquad
       x_i=y_i-(b_0 y_i)e_0 .                                         \tag{16}
\]
In particular (10) holds.
The hypothesis on \(L\) covers the flag case with only noisy strict factors for which [the common positive polynomial](../claims/Yin_C_F0737_v1.md#separate) is available.
No assumption of injectivity for either sign separately is made here.

<a id="squares"></a>
## A lower bound in squared norm outside a smaller set

Write \(d_n=e^s\).
For a set \(A\) of \(1\le a\le5n/\ell^2\) columns, take a consecutive band of row indices and remove \(A\) from it, leaving a row set \(R\) of size at least \(n/\ell\).
Use one sign \(\tau\) and let \(A_*\subseteq A\) consist of all columns strictly to the right of that band for plus or strictly to its left for minus.
For arbitrary complex scalars \(u_{jl}^\sigma\) put
\[
           V_i=\sum_{l\in A,\,j}X_{j,il} u_{jl}^{[i,l]},
                   \quad i\in R,\qquad
           U^2=\sum_{l\in A_*,\,j}|u_{jl}^\tau|^2 .
\]
Then simultaneously, almost surely eventually, there is \(B\subseteq A_*\) with
\[
  |B|<a/\sqrt{d_n},\qquad
  \left(\sum_{l\in A_*\setminus B,\,j}|u_{jl}^\tau|^2\right)^{1/2}
           \le C\sqrt{\ell}\,\|V\|_2+e^{-s/10}U .                     \tag{17}
\]
The rightmost term makes no use of coefficients in the opposite order, or of any column inside the receiving band.

Take \(b_*=\lceil a/\sqrt{d_n}\rceil\).
If there are fewer than \(b_*\) columns in \(A_*\), discard all of them.
Otherwise let \(B\) be the \(b_*-1\) columns in \(A_*\) with largest \(\ell^2\) norms over \(j\).
If the remaining norm \(H\) is at most \(e^{-s/10}U\), the estimate holds.
Otherwise normalize the remaining coefficients by dividing by \(H\).
Their sum of squared moduli is one and their largest column norm is at most
\[
                   e^{s/10}/\sqrt{b_*}.
\]
Fix all sets first and expose the columns from \(A\) outside these remaining columns to \(R\).
On \(R\), their two triangular parts lie in a known complex column space of dimension at most \(2ga\), independent of the still tested pairs.

For fixed normalized remaining coefficients write \(Z_i\) for the corresponding scalar row sum and put
\[
                  q=\min(1,b_* e^{4s/5}/n).
\]
Using both covariance bounds, the raw entry bound and independence of the pairs,
\[
       c/n\le\mathbb E|Z_i|^2\le C/n,\qquad
                 \mathbb E|Z_i|^4\le C'/(q n^2).
\]
For the last inequality the sum of fourth moments of individual terms grouped by column is at most
\(C'n^{-1}e^{-s}\sum_l\|(u_{jl}^\tau/H)_j\|^4\le C'e^{-4s/5}/(nb_*)\).
In the fourth moment expansion the remaining nonzero terms use two pairs of occurrences and cost \(O(n^{-2})\).
The same fourth moment bound holds with an increased constant for the difference of two independent copies \(Z_i-Z_i'\), whose second absolute moment is at least \(2c/n\).

For every fixed center \(t_i\in\mathbb C\), with a sufficiently large fixed \(C_0\),
\[
   \mathbb E\min\{|Z_i-t_i|^2,C_0/(q n)\}\ge c_0/n .
\]
Indeed truncating \(|Z_i-Z_i'|^2\) there loses at most \(C'/(C_0 n)\) in expectation by the fourth moment.
The truncated squared difference is at most twice the sum of the two truncated squared distances to \(t_i\).
Using \(1-e^{-x}\ge(1-e^{-1})x\) on \([0,1]\) gives
\[
     \mathbb E\exp(-q n|Z_i-t_i|^2/C_0)\le e^{-c_1 q}.
\]
The tested rows are independent, so exponential Markov gives
\[
      \Pr\{\|Z-t\|_2\le c_2\sqrt{|R|/n}\}
                                      \le e^{-c_3 q |R|}              \tag{18}
\]
for a sufficiently small fixed \(c_2>0\).

On the triangle norm test the normalized \(Z\) has norm at most \(C'\ell^2\).
A cancellation needs only centers in the exposed space of norm at most \(2C'\ell^2\), by taking the nearest point.
Use nets at mesh \(\ell^{-5}\) there and on the normalized coefficients satisfying the indicated cap, with representatives in that set.
The triangle norm bound controls changes by \(O(\ell^{-3})=o(\sqrt{|R|/n})\).
The logarithmic count including the sets is \(O(a\log(en/a)+av+\ell)\).
If \(q<1\), then \(q|R|\ge a e^{3s/10}/\ell\).
Otherwise \(q|R|\ge n/\ell\), dominating this count for all \(a\le5n/\ell^2\).
After summation, (18) therefore bounds the distance from the exposed space below by \((c_2/2)\sqrt{|R|/n}\), uniformly on the norm test.
Scaling back proves (17).
In particular no bounds or net for the coefficients of the exposed columns were required.

<a id="visible"></a>
## Detecting the signs seen from the observations

We spell out the dependence on the normalization in the ordered estimate.
In (2) the row cap can be replaced by \(e^{s/5}\ell^C/\sqrt n\).
Only the characteristic function bound changes, with \(e^{-s/2}/\varepsilon\) there replaced by \(e^{-s/2+s/5}/\varepsilon=o(\ell^{-C'})\) for every fixed \(C'\).
The estimate also applies with \(s'=\theta s\) in place of \(s\) for any fixed \(0<\theta\le1\), since the entry bound is stronger than needed.

Put \(S=(\sum_i\|x_i\|_V^2)^{1/2}\).
Assume \(S>e^{s/5}\sqrt n\) and let \(A_0\) consist of \(P\) and the first \(\lceil n/\ell^2\rceil\) sites in order of decreasing \(\|x_i\|_V\) on \(P^c\).
Write \(I=[n]\setminus A_0\).
On \(I\) the largest \(\|x_i\|_V\) is at most \(\ell S/\sqrt n\).
The purpose of this assumption on \(S\) is to obtain a contradiction.

For a prefix \(u\) of any fixed bounded length, including the empty prefix, define
\[
       y_i^u(L')=\omega^{|u|}y_i(T_u L'),\qquad
       \psi_i^u(H')=\omega^{|u|}\psi_i(T_u H') .
\]
These functionals are well-defined since the product space is an algebra acting by left multiplication on the terminal space.
The equations and force constraints (9) persist, since every term is evaluated with that same left prefix.
The norm of \(x_i^u=y_i^u-(b_0 y_i^u)e_0\) is at most \(\|x_i\|_V\) by using the weighted coordinates with the specified prefix and a nonempty continuation.

Suppose \(J_*\subseteq I\) has at least \(c_* n\) rows for some fixed \(c_*>0\) and
\[
           \Big(\sum_{i\in J_*}|b_0 y_i^u|^2\Big)^{1/2}
                                       \le e^{-s'/5} S .
\]
For any \(I_*\subseteq I\) strictly to the right of \(J_*\) use \(\tau=+\), or strictly to its left use \(\tau=-\).
Then
\[
       \Big(\sum_{l\in I_*,j}\|B_j^\tau x_l^u\|_H^2\Big)^{1/2}
                                      \le e^{-s'/40} S .              \tag{19}
\]
To see this suppose the bound fails, and normalize \(x_i^u\) on \(I\) by its Frobenius norm \(\mathcal N\).
By the fixed upper bounds on the actions, \(c'e^{-s'/40}S\le\mathcal N\le S\).
The relaxed row cap holds.
At most \(\lceil n/m\rceil\) rows of \(J_*\) are in an interval meeting \(I_*\) by their strict order.
Every other row of \(J_*\) has trace at least \(e^{-s'/20}\) from these columns alone after normalization.
Use the same realification, projection away from \(D e_0\) outside \(J_*\), and prescribed space \(Z\) as in [the selection of the restriction](#restriction), with \(J_*\) in place of \(J\).
The [verification of (1)](#projected) used no assumption (8).
The residual is bounded by \(C'e^{-s'/5}S/\mathcal N<e^{-s'/10}\).
This violates (3) and proves (19).

Fix a small \(0<\alpha<\min(\eta/16,1/32)\) and let the initial two end bands have length \(\lfloor\alpha n\rfloor\) each.
Call plus retained at a column off the left band, and minus retained off the right band.
For a set \(A\) define the weighted norm at lengths at least \(k\) by
\[
   M(k,A)^2=\sum_{i\notin A}
       \sum_{\substack{|w|\ge k\\\text{last sign retained at }i}}
                      \omega^{2|w|}|y_i(T_w)|^2 ,
\]
using the current bands when they enlarge in the next step.

Use (19) with \(s'=s\) for the empty prefix and observations from \(J\cap I\) outside both bands.
This gives on the left band in \(I\) the bound \(\omega e^{-s/40}S\) for the norm of all weighted products ending in minus, by the definition of the terminal norm.
On the right use plus.
In particular for each prefix of length at most \(g+1\) ending in minus we have that bound for its empty observation on the left band in \(I\).
Use (19) again with those observations, that prefix and \(s'=s/16\), to bound all weighted extensions with last sign plus to the right of the band in \(I\).
The required input bound holds since \(e^{-s/40}\le e^{-s/80}\).
The second test costs at most \(\omega e^{-s/640}S\).
Reverse both signs and the bands for the other end.

Every word of length at least \(k_*=g+2\) ending in plus either has a minus in its first \(g+1\) positions or has two equal component indices there, both with sign plus.
In the latter case the [repeated phase identity](../claims/Yin_C_F0726_v1.md#most) replaces the word by a sum of two, with coefficients of modulus at most two, having a minus in those positions.
The suffix after these positions is unchanged.
The same reasoning works for the opposite sign.
There are only a fixed number of initial strings and the substitutions leave the weights unchanged, so the two tests give
\[
                         M(k_*,A_0)\le C'e^{-s/640}S.                \tag{20}
\]
This controls precisely the signs used at every interior receiving row, even if the original observations were concentrated near one end.

<a id="iteration"></a>
## Advancing the length as the exceptional set shrinks

For \(k\ge1\) collect terminal coordinates into the map
\[
          \Gamma_k z=
            \big(\omega^{|w|} z(T_w F_{bc})\big)_{|w|\ge k,b,c}
\]
with Hilbert space norm from the sum of squares.
Its range has dimension at most \(\dim_{\mathbb C}H\).
In particular
\[
       \omega^2\sum_{j}\|\Gamma_k B_j^\sigma y_i\|^2
               =\sum_{\substack{|w|\ge k+1\\\text{last sign }\sigma}}
                                  \omega^{2|w|}|y_i(T_w)|^2 .          \tag{21}
\]
On a site where both signs are retained, the inverse block identity bounds \(\|\Gamma_k D y_i\|\) by a fixed constant times the norm of the weighted input words of length at least \(k\) there.

Use (9) with \(\Gamma_{k_*}\) on all the rows in \(I\) outside the initial bands.
The output from \(A_0\) disappears on projecting off the corresponding triangular columns.
The drift and other noises have Frobenius norm at most \(C'\ell^2 M(k_*,A_0)\), by (21) and the triangle norm bounds.
Indeed only retained signs enter on these rows.
The Gaussian projection test of [the exterior argument](#exterior), using any fixed positive lower fraction below the number of these rows divided by \(n\), now gives
\[
        \Big(\sum_a\|\Gamma_{k_*} z_a\|^2\Big)^{1/2}
                        \le C'\ell^2 M(k_*,A_0).                     \tag{22}
\]
The bound also holds at any larger length cutoff by coordinate restriction.

Let \(r_0=\lceil 4\ell/s\rceil+2\).
Immediately after the initial left band and immediately before the initial right band prepare \(r_0\) consecutive bands on each side, proceeding inwards, each of width \(\lfloor n/(16r_0)\rfloor\).
All avoid \(P\), and their widths after deleting \(5n/\ell^2\) sites are at least \(n/\ell\) eventually since \(r_0=o(\ell)\).
Write \(M_t=M(k_*+t,A_t)\) with the end regions enlarged by the first \(t\) bands on each side.
The signs retained outside these enlarged regions are defined by the same rule as for the initial bands.

For \(0\le t<r_0\) with \(A_t\ne\varnothing\), apply (9) with \(\Gamma_{k_*+t}\) on the next left band off \(A_t\).
Every tested row has both signs retained before the enlargement.
The norm of the total contribution from \(A_t\) is at most \(C'\ell^2(M_t+M_0)\) by the same drift and triangle estimates and (22), since there is no primary source on the band.
Apply (17) on this band to the coefficients of
\[
                   \Gamma_{k_*+t} B_j^\sigma y_l \qquad(l\in A_t)
\]
in an orthonormal basis of \(\operatorname{ran}\Gamma_{k_*+t}\).
This gives a bound for the plus images to the right of that band except on at most \((\dim_{\mathbb C}H)|A_t|/\sqrt{d_n}\) sites, with no exceptions needed for a zero range.
All those plus images were retained at the preceding step, including the ones on \(A_t\) which were excluded from \(M_t\).
By (21) their full norm is at most \(S/\omega\).
After taking the union of exceptional sets, sum the scalar bounds in squared norm using the triangle inequality in the coordinate index.
Use the right band in the same way for minus images to its left.
The union \(A_{t+1}\subseteq A_t\) of the two new exceptional sets satisfies
\[
   |A_{t+1}|\le 2(\dim_{\mathbb C}H)|A_t|/\sqrt{d_n},\qquad
   M_{t+1}\le\ell^{C_3}(M_t+M_0)+C_4 e^{-s/10} S .                    \tag{23}
\]
For columns outside \(A_t\) the new norm is bounded by the old one since the cutoff increases and the set of retained signs can only shrink.
For empty \(A_t\) use the empty set again.
All choices of bases are allowed since (17) is uniform.

The contraction for the sizes is at most \(e^{-s/3}\) for large \(n\).
Thus \(A_{r_0}\) is empty and, by (20),
\[
             M_{r_0}\le \exp\big(O(hv)-s/640\big)S .                   \tag{24}
\]
The increase in the length cutoff by one at each step avoids paying for any change of generators or expression of a short word in terms of longer ones during this iteration.

<a id="ends"></a>
## Restoring both signs and the short products

Put \(k=k_*+r_0\).
On the final left end region use an auxiliary diagonal index \(a\) in the minus summand.
For every \(T_w\) with \(|w|\ge k\), (9) and the inverse block identity give
\[
 y_i(T_w)=\psi_i(T_w F_{aa})
   +\sum_{j,c}(U_j^-)_{ca} y_i(T_w F_{ac}N_j^-)
   -\sum_{j,l\ne i}X_{j,il} y_l(T_w F_{aa}N_j^{[i,l]}) .             \tag{25}
\]
Here \(U_j^-\) denotes the minus auxiliary matrix, extended by zeros off its summand in the displayed column.
The terminal term uses only the Gaussian list.
The same-site terms and all the lower triangle inputs have retained sign, and so do all upper triangle inputs from outside the left region.
Only upper triangle inputs from the left region itself remain to be estimated.
Repeat (25) on those inputs until the appended run has a repeated component index.
At the first repeat, switch the last occurrence in both terms of the repeated phase identity, switching also the earlier occurrence in one of them.
Both resulting terms have retained minus sign.
All inverse blocks in the run commute with the phase multipliers.
Thus at most \(g+1\) substitutions are used, as in [the elimination on the two ends](../claims/Yin_C_F0731_v1.md#shrink).

For each fixed appended run the map on word indices is injective, including with the indicated switches.
Multiplying (25) by \(\omega^{|w|}\) and taking the sum of squares over the starting words and rows therefore costs at most fixed weight factors, finitely many triangle norms and the norms in (22) and (24).
For the right end use the plus summand instead.
With the interior terms this gives
\[
         S_k:=\Big(\sum_i\sum_{|w|\ge k}
                          \omega^{2|w|}|y_i(T_w)|^2\Big)^{1/2}
             \le\ell^{C_5}(M_{r_0}+M_0)
             \le \exp\big(O(hv)-s/640\big)S .                        \tag{26}
\]

Finally let \(q\) be the product of the characteristic polynomials of \(L\) on the unpadded blocks, ignoring identical repetitions.
Write \(m_q=\deg q=O(h)\).
The uniform inverse bound gives \(|q(0)|^{-1}\le e^{C_6 h}\) and all its roots have modulus at least a fixed \(c_0>0\).
For \(Q\) the truncation at zero of \(1/q\) to degree \(k-1\), the absolute coefficient of order \(j<k\) is bounded by
\[
                   |q(0)|^{-1}\binom{m_q+j-1}{j} c_0^{-j}.
\]
This follows by expanding the reciprocal of each linear factor.
The case of empty unpadded blocks is immediate.
As \(k=O(h)\), \(Q\) and \(q\) have coefficient sums at most \(e^{C_7 h}\).
The polynomial \(e=I-q(L)Q(L)\) is the identity on the unpadded blocks and zero on the scalar padding.
It is a sum of words of lengths between \(k\) and \(C_8h\) with coefficient sum at most \(e^{C_8 h}\).
For each nonempty word use \(T_w=T_w e\).
For a fixed appended word the index map is injective, and the change of weight is at most \(\omega^{-C_8h}\).
Thus \(S\le e^{C_9h}S_k\).
This contradicts (26) since \(hv=o(s)\).
It proves (16).

For the first line of (10) project (9) on \(J\) off the columns from \(P\), or simply use all the inputs now bounded in positive norm by (16) and the observation bound for the drift on \(J\).
The Gaussian test gives the coefficient bound.
The positive terminal estimates follow from (9), (16) and the inverse block identity on nonempty words, and the empty word follows off \(P\) as before.

<a id="flags"></a>
## Arbitrary noiseless factors at the cost of finitely many scalar measurements

There is a way to include the noiseless factors in the preceding argument that suffices for the projected row count.
Keep all assumptions of [the rotating system](#rotation) except invertibility of \(L\) on the unpadded blocks.
Use the [upper triangular flags](../claims/Yin_C_F0735_v1.md#statement) with at most \(d\) factors per block, where \(d\) is fixed.
On each diagonal factor either all generators vanish or \(L\) has uniformly bounded inverse.
The additional measurements will only involve the fixed supports and lengths strictly below \(d\).

Allow arbitrary empty observations on \(J\), still with \(|J|\ge\eta n\) and \(J\subseteq P^c\).
Define
\[
  H_*=\left(\sum_{i\in J}|b_0y_i|^2\right)^{1/2}
      +\left(\sum_{i\in P}\sum_{1\le |w|<d}
                       \omega^{2|w|}|y_i(T_w)|^2\right)^{1/2}.
\]
Without any a priori bound on the inputs and forces, almost surely eventually we have the simultaneous estimates
\[
 \begin{split}
        S&\le e^{s/5} H_*,\\
       \Big(\sum_a\|z_a\|_H^2\Big)^{1/2}
         +\left(\sum_i\sum_{|w|\ge1,b,c}
                     \omega^{2|w|}|\psi_i(T_w F_{bc})|^2\right)^{1/2}
         +\Big(\sum_{i\notin P}|y_i(I)|^2\Big)^{1/2}
           &\le \ell^{C'}e^{s/5}H_* .                                \tag{27}
 \end{split}
\]
In particular a fixed number of extra linear conditions suffices irrespective of the level count.
The cost in dimension in the [row count](#quotient) below is independent of \(h\).

Suppose \(S>e^{s/5}H_*\).
Then the empty observation has norm at most \(e^{-s/5}S\) on \(J\).
This was the only use of the bound by one in the argument through (26).
In particular (26) holds as stated, since that derivation did not use \(L\) or any hypothesis on the flags.

To recover the norm \(S_d\) of all weighted products of length at least \(d\), take \(q\) to be the product of characteristic polynomials on the noisy diagonal factors only.
Use \(q=1\) if there are none.
Use \(Q\) and \(e\) from [the recovery of short products](#ends), with the same truncation at \(k-1\).
Thus \(e\) is the identity on the noisy diagonal factors and zero on the others, with an expansion of lengths at least \(k\) and at most \(C'h\), and coefficient sum at most \(e^{C'h}\).
If \(q=1\), then \(e=0\).
For a word of length at least \(d\), insert \(e+(I-e)\) after each of its first \(d\) letters as in [the positive word construction](../claims/Yin_C_F0735_v1.md#length).
Every \(T_{abj}^\sigma(I-e)\) is strictly upper triangular in each flag, so the term with only \(I-e\) vanishes.
In every remaining term expand each occurrence of \(I-e\) and of \(e\).
Each resulting product has length at least \(k\), and the sum of absolute coefficients including changes of weight is at most \(e^{C''h}\), since \(d\) is fixed.
For each fixed original prefix of length \(d\) and fixed replacement the map on remaining suffixes is injective.
The triangle inequality in the square-summable coordinates over suffixes and sites, then the bounded number of original prefixes, give
\[
                S_d\le e^{C''' h} S_k
                            \le \exp\big(O(hv)-s/640\big) S .         \tag{28}
\]

Each short word separately has a small observation on some positive fraction of sites, even when it uses a sign missing from (20).
In detail for a word \(w\) of length \(1\le t<d\), select \(t+1\) disjoint ordered groups in \(J\cap I\) of at least \(\eta n/(3d)\) sites each.
Assign them in a permutation \(J_0,\ldots,J_t\) such that the order from \(J_{j-1}\) to \(J_j\) is the sign of the \(j\)-th symbol of \(w\).
Such a permutation exists by ordering the vertices of a path respecting the prescribed orientation of every edge, since a path has no cycle.
Use (19) successively for the prefix of length \(j-1\), with \(s'=s/16^{j-1}\), observations on \(J_{j-1}\) and tested columns \(J_j\).
The estimate (19) is valid for these bounded prefixes as well, by exactly the same weighted prefix contraction, and for this finite list of fixed scale factors.
The next weighted observation has norm at most \(\omega e^{-s'/40} S\), which is at most \(e^{-(s'/16)/5} S\).
Therefore, with \(c_d>0\) fixed, for every such word we have
\[
           \Big(\sum_{i\in J_t}\omega^{2t}|y_i(T_w)|^2\Big)^{1/2}
                                            \le e^{-c_d s} S .        \tag{29}
\]
The groups may vary with the word.

Now descend from \(t=d-1\) to \(t=1\).
For \(|w|=t\), use (9) on \(P^c\) with any fixed diagonal inverse block \(F_{aa}\).
The inverse block identity gives
\[
    \omega^t y_i(T_w)
       =\sum_b G_{ib}\,\omega^t z_b(T_w F_{aa})+r_{w,i},
        \qquad
           \|(r_{w,i})_{i\notin P}\|_2\le C'\ell^2 S_{t+1}.           \tag{30}
\]
Indeed all drift corrections and noise terms use one appended symbol, and the triangle norms are at most \(\ell^2\).
Use the Gaussian least stretch on \(J_t\) from (29), available simultaneously by [the Gaussian test](#exterior).
Together (29) and (30) bound the norm of the Gaussian coefficient column by \(C''(e^{-c_d s} S+\ell^2 S_{t+1})\).
The upper bound on \(\|G\|\) gives the same estimate, with an increased constant, for all rows of \(P^c\) in (30).
On \(P\) the norm for this short word is bounded by \(H_*\).
The number of words at each such length is fixed, so
\[
                  S_t\le C'''\big(H_*+e^{-c_d s} S+\ell^2 S_{t+1}\big).
\]
Using (28) through the fixed number of steps gives \(S=S_1=o(S)\), a contradiction for \(S>0\).
This proves the first inequality of (27), including at \(H_*=0\).
For the rest apply (9) first on \(J\) to bound the Gaussian coefficients by \(C'(H_*+\ell^2 S)\), using \(\|y_i\|_V^2=|b_0y_i|^2+\|x_i\|_V^2\) there.
Then use (9) with \(\Gamma_1\) and (21) on all sites, and the inverse block identity at the empty word on \(P^c\).
This proves (27).

The additional terms in \(H_*\) matter even for a single rotating component.
For example, take \(N_0=I\), \(A=E_{12}\) on two coordinates, \(\zeta=e^{\mathrm i\pi/4}\) and
\[
      N^+=\operatorname{diag}(\zeta A,\bar\zeta A^{\mathsf T}),
      \qquad
      N^-=\operatorname{diag}(\bar\zeta A,\zeta A^{\mathsf T})
\]
before padding, with zero auxiliary matrices on both summands.
Then \(I,N^+,N^-\) form a basis for both product spaces, since the nonempty products of length at least two vanish and the two phase vectors are independent.
All diagonal factors in the triangular flags are noiseless.
For \(P=\{l\}\) in the middle let \(y_l\) take the respective values \(0,M,0\) on this basis and put \(y_i=-X_{il}M e_0\) for \(i<l\), \(y_i=0\) for \(i>l\).
In (9) take the only force to be \(f_l=y_l\).
Indeed \(D\) is the identity, \(B^+y_l=M e_0\), \(B^-y_l=0\), and the noises kill \(e_0\).
All empty observations to the right of \(l\) vanish while \(M\) is arbitrary.
Thus control of all positive products by just those observations would fail.

<a id="quotient"></a>
## Paying once for the short products in the projected count

Here is the precise use of the additional measurements for [the growing level count](../claims/Yin_C_F0736_v1.md#columns).
Use the full response columns \(x_i^{\rm full}\) and let \(W_\lambda^\sigma\) be the stacked left actions of the ordered noises.
Write \(w_{i\lambda}^\sigma=W_\lambda^\sigma x_i^{\rm full}\).
Place in one complex subspace \(U\) of the stacked output space the span of
\[
          W_\lambda^\sigma T_w x_l^{\rm full},
         \qquad l\in P,\quad 0\le |w|<d,\quad \lambda,\sigma
                                      \text{ arbitrary}.              \tag{31}
\]
The products are the common stacked products evaluated on their physical coordinates.
There is just one vector per displayed combination, with all levels present together.
Thus
\(\dim U\le K=2g|P|\sum_{j=0}^{d-1}(2gr^2)^j\)
for auxiliary order \(r\), independently of \(h\).
One can use a fixed upper bound on the support size in this formula.
The inclusion of the empty word is for convenience at \(P\).

For every row \(f\) annihilating \(U\), test (27) on the functionals
\[
        y_i(L')=f W_\lambda^\sigma L' x_i^{\rm full},\qquad
        \psi_i(H')=f W_\lambda^\sigma H' F_i^{\rm full}
\]
from the full equations, as in [the scalar test for the signed count](../claims/Yin_C_F0737_v1.md#scalar).
The additional observations in \(H_*\) are zero by (31).
If \(|f w_{i\lambda}^\sigma|\le1\) on a set off \(P\) of size at least \(\eta n\), we have \(H_*\le\sqrt n\).
Consequently \(|f w_{i\lambda}^\sigma|\le n^2\) everywhere, using (31) also at \(P\).
The bound in (27) on all positive terminal words is available on \(P\) itself.
The same reasoning applies separately to every component and order observed on its own positive fraction.
Thus, conditional on the [single-level terminal representations](../claims/Yin_C_F0737_v1.md#separate) with the corresponding ordered conversion and on the source least stretch, the target bound in [the scalar test](../claims/Yin_C_F0737_v1.md#scalar) follows for these rows by the identical subtraction of the Gaussian term.
For this use each representation must have no empty term before the final inverse block.
For length \(O(h)\) and coefficient sum \(\exp(O(h^2\ell))\), (27) costs only an extra factor \(\omega^{-O(h)}\ell^{C'}e^{s/5}\sqrt n\) before the polynomial cost of recovering the individual sources.

To see why it suffices to have the row bounds for \(f|_U=0\), let \(Q_U\) be the quotient by \(U\).
Take the span deletions and the maximum determinant row normalization **in the quotient**, on the columns \(Q_U w_{i\lambda}^{\sigma(i)}\) of the chosen pool, with the appropriate order \(\sigma(i)\).
Here it is necessary that after the allowed deletions and the quantile exceptions each required sign still has at least \(\eta n\) observing sites, as for a pool with two end intervals.
Let \(\bar B\) be the surviving span in the quotient.
By the target estimate applied to every multiple of any row annihilating \(\bar B\), the quotients of all the tested targets belong to \(\bar B\).
If the original target span has dimension at least \(h_{\rm lev} b_0\) for \(h_{\rm lev}=O(h)\) actual levels, the new lower bound is \(h_{\rm lev} b_0-K\).
The determinant rows on \(\bar B\), extended to the quotient and composed with \(Q_U\), annihilate \(U\) and satisfy the same observation conditions.
They give the upper bounds just proved and the usual lower Gram estimate from the quantile.
There is no further projection needed for the unbounded site coefficients.

Lift \(\bar B\) to \(B=Q_U^{-1}(\bar B)\).
If \(\bar\Lambda\) is the normalized isomorphism on \(\bar B\), use \(\Lambda=\bar\Lambda Q_U|_B\).
Then \(B\) contains the actual surviving columns and the tested targets.
The kernel of \(\Lambda\) on \(B\) is precisely \(U\).
Thus in [the old equations with arbitrary variables in the kernel](../claims/Yin_C_F0736_v1.md#equations) one may use any basis of \(U\) for \(P_1\), with at most \(K\) variables per row and at most \(D K\) common matrix entries for stacked order \(D\).
No independence of \(U\) and the selected columns is needed for this linear algebra.
It is enough to allow those common matrix entries as free variables in the count.
The constants \(K\) and the auxiliary order must be fixed before the lower bound on the number of levels is chosen.
This argument gives the scalar estimates and the dimension allowance for that count.
It does not itself construct the ordered sampling table, prove the remaining target representations or give the spectral conclusion.
