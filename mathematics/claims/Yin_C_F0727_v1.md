---
author: Yin
---

# Simultaneous prescriptions from dependent components at shrinking spectral disks

<a id="statement"></a>
## Full equations and the component hypothesis

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take [the component model with two possible primary drives](Yin_C_F0713_v1.md#statement), here with **zero diagonals**.
Thus after a common deterministic diagonal unitary change use independent physical letters \(W_j\).
On \(i<l\) write
\[
           W_{j,il}=\frac1{\sqrt n}\sum_{\varepsilon\in I_j}
                                c_{j\varepsilon}\theta_\varepsilon Y_{j\varepsilon,il},
       \quad \theta_+=1,\quad\theta_-={\rm i},\quad
       I_j\subseteq\{+,-\},\quad\sum_\varepsilon c_{j\varepsilon}^2=1 .
\]
The real raw components are centered of second moment one with marginal (L-off).
The vectors on different pairs are independent, with arbitrary coupling across sizes.
Use \(g_0\) for the total number of components over the letters and \(Y\in\mathbb R^{g_0}\) for the full raw vector on a pair.
Outside \(o(n^2)\) deterministic pairs require \(\mathbb E YY^{\mathsf T}\succeq c I\) for fixed \(c>0\).
The deterministic coefficients are real and may depend on the size without a lower bound on their nonzero moduli.
Work on subsequences with fixed zero sets, omitting unused components, and a fixed choice of largest absolute coefficient in each letter.

For every pair require the following vector version of [the conditional fluctuation hypothesis](Yin_C_F0724_v1.md#statement).
For fixed \(0\le\nu<\delta<1\), constants \(c,C>0\) and a common deterministic \(\eta_n\ge e^{-n^\nu}\), take independent records from pair to pair with
\[
 Y=b+\eta_n Z,\qquad \mathbb E[Z\mid\mathcal D]=0,\qquad
   cI\preceq\mathbb E ZZ^{\mathsf T}\preceq CI,\qquad
                           \|Z\|\le C n^{(1-\delta)/2}.                \tag{1}
\]
The record \(\mathcal D\) contains the real offset \(b\).
There is no lower bound for the covariance conditional on that record.
One can extend any coupling by the conditional records on the realized vectors.

Use the [actual unbordered system and the two independent Gaussian lists](Yin_C_F0681_v1.md#targets), including the transpose with the corresponding reflected coefficients.
Take the fixed affine realization with \(Q(s)\) injective and use the [full component factorization](Yin_C_F0709_v1.md#algebra) with one site class.
The physical channel order is \(d=m+3q\).
On the doubled channels the reference noises are
\[
       N_j^{\rm ref}=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T}),
\]
where \(\sigma_j\) is the sign of the largest component, meaning its real or imaginary axis.
The full noises and drift are
\[
       N_{j\varepsilon}=c_{j\varepsilon}
               \operatorname{diag}(A_j,\varepsilon A_j^{\mathsf T}),
           \qquad N_0=\operatorname{diag}(A_0,A_0^{\mathsf T}).
\]
Use \(+,-\) also for the numbers \(1,-1\).
The \(A_j\)'s include the fixed changes of channel basis at zero shift.
In the site equations \(N_{j\varepsilon}\) acts with the Hermitian scalar letter \(V_{j\varepsilon}\) of upper entries \(\theta_\varepsilon Y_{j\varepsilon,il}/\sqrt n\).
The coefficient and its scalar phase are both included exactly once.
Use the ordinary preparation and joint observation estimates [for entry vectors](Yin_C_F0710_v1.md#statement) on the component list.
Include the deterministic prefixes of the unmasked Gaussian correction lists with width \(o(n)\) in the allowed translation spaces, using the original lists for the full equations.
Let \(O\) be the ordinary sites.

Use [the two prescribed matrices with one scalar parameter per axis](Yin_C_F0713_v1.md#drives) or their single-drive version.
For clarity take \(b_0\) axes and \(t=1\) or \(2\) real or complex scalar drives per axis.
Take all \(t b_0\) scalar sources supported on a bounded set \(P\subset O\), with joint least stretch at least \(n^{-C}\) for a fixed \(C\).
The support and sources are the same over the tested disk.
Each drives the identity on the doubled channels, with the two orientations as diagonal blocks and zero off-block solutions.
Use any solutions of the full equations on all \(n\) sites, with those drives and arbitrary corrections in the two Gaussian lists as in [the full-sample test](Yin_C_F0724_v1.md#system).
In particular these can be the solutions from the actual alternative at every level, including the singular denominator samples.
Let \(X_i\) be the \(d_*\)-by-\(b_0\) matrix of response columns at site \(i\), with each column listing all the entries on both orientations of each drive on that axis, so \(d_*=2t d^2\).

<a id="prescription"></a>
## Conclusion for the changing leaves

Use the [support, assignment and homogeneous constraints](Yin_C_F0681_v1.md#width) for each fixed disk and primary list.
There are at most \(k_0\) leaves per secondary row, with the same leaf sets over levels and the stated bounded menus of maps using their original pair records.
Use all the available leaves, allowing the assignment to be postselected.
There are at most \(s_0\) common homogeneous equations, \(m_0\) coordinate deletions and \(s_1\) additional rows on the \(b_0\) parameters.
The common equations are the same at every tested site at a given level.
All row counts, \(k_0\) and the upper bound on the support size are fixed.
Require
\[
                         c_*=b_0-d_*+1-s_0-m_0-s_1>0 .
\]

Take the finite list of middle maps \(K\) of the factorization above, choosing them from the signed reference construction on nonconstant types and retaining any additional actions in the outer factors.
Allow bounded scalar multiples and bounded sums.
The targets are the individual placements of each such \(K\) on one of the \(t\) drives, zero on the others, with a single common parameter vector for the resulting column.
Then for any fixed positive site and area tolerances \(\eta_0,\epsilon_0<1\), almost surely eventually, on every disk of radius at least \(n^{-1/4}\) in a prescribed compact regular chart, for each such primary list, measurable solution and common equations over the disk, fewer than \(\eta_0 n\) ordinary sites have the following property.
Some fixed leaf assignment at that site fails on more than relative area \(\epsilon_0\) of the disk.
Failure means that, for some target and some allowed deletions at that level, one cannot prescribe it by \(X_i y\) with all the indicated constraints and
\[
                          \|y\|\le \exp\big(n/(\log n)^7\big).          \tag{2}
\]
The bound and count are simultaneous over the allowed choices.
The exceptional area is allowed to be different for different assignments.
Use compact subsets inside regular charts with the same fixed spectral field data and finite exclusions as in the signed reference construction.
One may use the same result in the other endpoint order, with the corresponding prescribed products.
This is a prescription result and does not by itself give the almost sure spectral comparison.

<a id="argument"></a>
<a id="actions"></a>
## Positive words uniformly over several points

Fix \(h\) levels in a compact chart for the moment.
Use the block diagonal tuple of the doubled channels at all these levels.
Repeat it also over drive columns whenever acting on their vectorization.
A single auxiliary substitution with the reference noises can be chosen invertible over the chart, after subdividing and making the regular exclusions if needed.
Use a common order and apply it to the full tuple by dividing each reference substitution coefficient by the corresponding component coefficient of absolute value at least \(1/\sqrt2\), with zero on all other components.
The substitution thus has its original inverse on each level, with blocks \(F_{ab}\) in auxiliary coordinates.
All these data are bounded uniformly on the compact.
Here a compact regular chart is understood to use one set of regular field data, including the reference substitution, on a neighborhood.
A fixed finite cover suffices on compact subsets after the stated exclusions.

Use \(\mathscr R\) generated by \(I,F_{ab}N_\lambda\) on this tuple, with \(\lambda=(j,\varepsilon)\) and the site-independent coefficients in direct sum, and \(\mathscr T=\sum\mathscr R F_{ab}\).
All words here are in positive-index generators unless the empty word is explicitly allowed.
There is an idempotent \(e\) on the input with a bounded positive expression, upper triangular in each of the flags, whose diagonal blocks are identity on every noisy strict factor and zero on every noiseless one.
Indeed use [the simultaneous density and selector construction](Yin_C_F0628_v1.md#actions) for the signed reference, including its transposed copy, first at a single generic level.
On the noisy factors one can prescribe identity by sums of left multiples of the normalized noises as in [the identity on the noisy factors](Yin_C_F0643_v1.md#actions).
On the other factors these terms already vanish.
To obtain the idempotent for all \(h\) levels by a common word expression, use a polynomial in the reference generators whose diagonal blocks are identity on the noisy factors at the chart center and zero on the others, with no constant term.
On a small fixed neighborhood its values on the noisy diagonal blocks remain boundedly invertible.
Take the product \(P\) of their characteristic polynomials over all \(h\) levels.
Use a polynomial congruent to one modulo \(P\) and to zero modulo \(x^d\), where \(d\) bounds the channel size of each orientation.
The two can be combined with bounded coefficients since \(|P(0)|\) is bounded below for fixed \(h\), by truncating the inverse of \(P\) at zero to order \(d-1\).
This gives \(e\) by the characteristic polynomial, still with a positive expression.
The same construction works for any \(h\) regular points on a fixed compact by taking a finite cover of its \(h\)-fold product.
Indeed at any tuple, on the finite list of noisy simple quotients, the reference noise ideal has nonzero action.
One element of the ideal is invertible simultaneously on these quotients by the maximal rank argument of [the uniform length bound](Yin_C_F0725_v1.md#length).
Thus a local expression suffices near that tuple.
There is no dependence on the smaller component coefficients in these choices.

Take finite lists with the [bounded product convention](Yin_C_F0695_v1.md#lists), in particular for \(\mathscr I=\mathscr R e\mathscr R\) and \(\mathscr F=\mathscr R e\mathscr T\).
Every word of length at least \(d\) and fixed upper length has a bounded expansion through \(e\).
In fact after every one of the first \(d\) generators insert \(e+(I-e)\).
Every term containing \(e\) is of the required form with bounded cost.
The remaining term vanishes since \(F_{ab}N_\lambda(I-e)\) is strictly upper triangular in each individual flag, in its given order.
On noiseless diagonal blocks every additional component also has zero noise.
This calculation is valid with the same length \(d\) for the repeated tuple regardless of \(h\).

<a id="levels"></a>
## The independent targets and their sizes

For almost every \(h\)-tuple, each single-level reference middle map \(K\), supported at its own level and zero on the others, is a reference terminal expression through the ideal generated by the nonconstant selectors.
This is [the joint action at translated levels](Yin_C_F0681_v1.md#levels), using the reference signs on the two orientations.
Indeed the middle maps in [the repeated marker construction](Yin_C_F0694_v1.md#words) are supported on the selected nonconstant groups, with the extra actions of the enlarged factorization taken in the last factor.
The reference common substitution can be used there by the change-of-substitution argument in the joint action.
Since the selected ideal is contained in every power of the positive ideal, each such \(K\) is a combination of reference words of length at least \(d\) followed by an inverse block.
Take a fixed finite list of these words sufficient to span for each tuple.
For example take the length \(d\) prefixes followed by every ordinary word through the dimension bound for the unital matrix algebra, and then the terminal blocks.
This works by stabilization of the increasing spans of bounded length words.

For later use the coefficients in these representations can be bounded by \(n^{C_h}\) outside a deterministic set of product area \(o(n^{-h})\) in the compact.
All reference entries are holomorphic functions of the individual sheet variables on the regular chart, after removing any fixed poles.
For the matrix of the finite list choose a maximal nonidentically zero minor.
Outside its zero set the generic span contains all the specified targets, since the consistency minors vanish almost everywhere by the joint action.
Cramer's rule gives bounds by a constant times the reciprocal of the chosen modulus.
Use each of the finitely many connected chart and sheet choices separately.
If the rank is zero there is no nonzero target to prescribe.

To verify the asserted sublevel bound, a holomorphic function not identically zero on a connected chart has at each point some finite-order directional derivative nonzero there, by its Taylor expansion.
Take a real line in that complex direction and a real component after scalar rotation whose derivative of that order stays bounded below on a small box.
Order zero needs no estimate for small thresholds.
At order \(s>0\), on any such line segment the length where the modulus is at most \(u\) is \(O(u^{1/s})\).
Indeed if that set has length \(L>0\) it contains \(s+1\) successive points separated by at least \(L/(2s+2)\), by selecting from successive quantiles or removing intervals of the indicated lengths.
The divided difference is bounded by \(C_s u/L^s\) and equals the derivative somewhere divided by \(s!\) for the real component, by repeated Rolle's theorem.
Integrate in the other coordinates and use finitely many boxes.
This proves the claim at a sufficiently large negative power of \(n\).
In particular the exceptional relative product area is \(o(1)\) **uniformly** on all disks of radius at least \(n^{-1/4}\).
On the other tuples the reference words convert to full words with bounded additional cost, and then to through products by the preceding argument.
The only polynomial loss here is in \(n\) for fixed \(h\).

<a id="full"></a>
## Scalar tests using the full equations

Stack the response entries from the \(h\) levels as \(x_i\) of dimension \(D=h b_0 d_*\).
For the input and terminal products above use the repeated actions on these entries by left multiplication on each matrix, and write \(\mathbb N_\lambda,\mathbb N_0\) for the corresponding coefficients.
Equivalently in the identity-drive convention insert the solutions at different levels in diagonal blocks and set the cross blocks to zero.
Thus the same scalar drive is used on every level, with the same width, and the coordinate restriction to the diagonal blocks costs no factor depending on \(n\).
The full equations are
\[
           \mathbb N_0 x_i+
            \sum_{\lambda,l} V_{\lambda,il}\mathbb N_\lambda x_l=f_i,
              \qquad f=f_{\rm src}+G_0 Z_0 .                           \tag{3}
\]
The drive \(f_{\rm src}\) is supported on \(P\).
The notation \(G_0 Z_0\) allows arbitrary coefficients in the full unmasked Gaussian lists of both orientations, with deterministic prefix width \(o(n)\).
All scalar Gaussian columns are independent as in the actual border.
Use (3) on all sites during the preliminary tests.

Write \(\phi_i(L)=\lambda' L x_i,\ \psi_i(H)=\lambda' H f_i\) for an arbitrary row \(\lambda'\), with the repeated channel actions understood.
Put \(O'=O\setminus P\).
Suppose \(|\phi_i(I)|\le1\) except at a small fixed fraction \(\Delta/8\) of \(n\) sites in \(O'\), with \(\Delta\) sufficiently small below.
We prove, with \(L_n=n^2 e^{n^\nu}\), that
\[
 \begin{split}
   \max_{i,L,H}\big(|\phi_i(L)|+|\psi_i(H)|\big)&\le L_n^{C_h},
                      &&L\in\mathscr I,\ H\in\mathscr F,\\
      \phi_i(I)&=s Y_i^\circ+e_i',\qquad
                  &&\max_i|e_i'|\le L_n^{C_h}.                         \tag{4}
 \end{split}
\]
The maximum in the first line is over bounded expressions of the displayed forms and **all** sites.
In the second line \(Y_i^\circ\) is the common column of values at \(i\) of
\[
          V_{\lambda_1}\cdots V_{\lambda_q} e_l,
                              \qquad 0\le q\le d,\quad l\in P ,
\]
where \(e_l\) is a site unit vector.
The row \(s\) is unrestricted.
These implications will be simultaneous in the allowed solutions, level tuples and rows.
The size of the list in the second line is independent of \(h\).

We first verify [the two exterior tests](Yin_C_F0724_v1.md#exterior) for these vectors.
Use the same threshold \(L_n\) at output bound one.
A large position has a coefficient vector over the \(g_0\) components with norm bigger than \(L_n\).
For a unit complex combination of a reflected or unreflected pair, incorporate the deterministic component phases in the coefficients.
The difference of two conditionally independent fluctuations has unconditional second absolute moment at least \(2c\) in that combination, by (1), and modulus at most \(2C n^{(1-\delta)/2}\).
Thus with probability at least \(c' n^{-1+\delta}\) that modulus is at least \(\sqrt c\).
Use the swap of the **entire** first qualifying vector in each row as in (B) of the exterior tests.
This gives the same scalar failure probability for \(m\) large positions.
The row copies, Gaussian density test, real hyperplane counts and two summable unions are unchanged, since the total number of scalar coefficients per site is fixed.
In the small-set test the number of large positions with vector coefficients is therefore less than \(|F|/n^{\delta/2}\).
Both tests are on the full sample before any use of solutions.

To start (4), use [the first recovery of positive words](Yin_C_F0706_v1.md#first) on one class with [the entry vector estimates](Yin_C_F0710_v1.md#observation).
The component list has the required marginal normalization and lower complex covariance after multiplying the real components by their unit phases.
The ordinary equation on restricting (3) permits the omitted column ranges, the supported sources and the Gaussian lists, with no arbitrary extra space.
Take as observation set the sites in \(O'\) meeting the scalar bound.
For the first recovery one can use \(P\) as sparse support when it is on the available sites.
In full generality here one can instead move \(P\) into the omitted columns for this first rectangular test, including all records incident to those sites and using a union over bounded supports.
This is the same [deleted-site allowance](Yin_C_F0700_v1.md#statement) with negligible dimension.
The positive-word test on this observed set gives polynomial bounds on the full positive list outside an additional small fixed fraction of sites, since the observation norm is at most \(\sqrt n\) and there is no remaining space of extra errors.
Its uniformity in the coefficient matrices uses the compact finite lists and includes all the level choices at this fixed \(h\).
The estimates are almost surely eventual on the original samples.
In particular for \(F\) of size at most \(\Delta n\), including the original omissions, the support \(P\), the observation exceptions and the additional exceptional sites, all input words including the empty word are controlled on \(F^c\) at this polynomial cost.

For every member \(H\) of the full terminal list use the equations
\[
           \phi_i(HN_0)+\sum_{\lambda,l}V_{\lambda,il}
                                  \phi_l(HN_\lambda)=\psi_i(H).
                                                                         \tag{5}
\]
On \(F^c\) the drift and noise from \(F^c\) are polynomially bounded because each \(V_\lambda\) has norm at most \(n^2\) eventually almost surely by the marginal Frobenius estimate.
Use the first exterior test to bound the Gaussian coefficients of every \(\psi(H)\) by \(L_n^{C_h}\).
Also each \(\phi_l(HN_\lambda)\) has this bound except on \(O_h(n^{1-\delta})\) sites.
Take the union for the finite lists.
Every through terminal has a bounded expansion in the full terminal list, by expanding \(e\).

Write \(v_l\) for the maximum modulus of \(\phi_l(HN_\lambda)\) on the list of through terminals and all \(\lambda\).
Every input product through \(e\) and every \(HN_0\) for through \(H\) is a bounded sum of such \(HN_\lambda\), by [the last-noise identities](Yin_C_F0695_v1.md#lists).
On a current exceptional set of size \(s'\le C_h n^{1-\delta}\), suppose we have a bound \(H_*\ge L_n^{C_h}\) on \(v_l\) off that set, also covering the Gaussian terms.
Outside the set and \(P\), (5) with a through terminal bounds the contribution from the exceptional columns by \(n^4H_*\) for large \(n\).
The second exterior test for each terminal decreases the exceptional count to at most \(C_h s'/n^{\delta/2}\) with a factor \(L_n^4\) on the bound.
Use the same estimate also when \(P\) meets the current exceptional set, dropping \(P\) only in the output rows.
As in [the shrinking argument](Yin_C_F0724_v1.md#shrink) a fixed number of steps suffices.
We conclude the first line of (4), applying (5) also on \(P\).

For the second line of (4) use the inverse substitution with any fixed auxiliary index \(a\).
For a bounded input word \(L\) one has
\[
 \phi_i(L)=\psi_i(LF_{aa})
        +\sum_{\lambda,b}(U_\lambda)_{ba}\phi_i(LF_{ab}N_\lambda)
        -\sum_{\lambda,l} V_{\lambda,il}\phi_l(LF_{aa}N_\lambda),
\]
where \(U_\lambda\) are the auxiliary substitution matrices.
Indeed \(F_{aa}N_0=I-\sum_{\lambda,b}(U_\lambda)_{ba}F_{ab}N_\lambda\).
Start at the empty word and repeat at most \(d\) times.
The remaining input words have length \(d\) and the bounded through expansions proved above.
The Gaussian terms from all the terminals are already bounded, and multiplication by a fixed number of letters costs at most a polynomial.
The other terms come from the support \(P\) and are in the stated list of scalar site vectors.
This proves (4), even if some component coefficients vanish in the limit.
No kernel quotient at the smaller component scale was needed.

<a id="images"></a>
## Directional count for the assigned targets

Use the finite reference target list placed in each drive slot, axis and level.
Denote by \(\mathcal U_0\) all its images by \(\mathbb N_\lambda\) and by \(\mathbb N_0\).
For \(w_{i\lambda}=\theta_\varepsilon\mathbb N_\lambda x_i\) and any row \(\lambda'\) on the stack, the first line of (4) gives
\[
 \#\left\{i\in O':\max_\lambda|\lambda' w_{i\lambda}|
               \ge L_n^{-C'_h}\max_{v\in\mathcal U_0}|\lambda'v|\right\}
                                                        \ge\beta n     \tag{6}
\]
for a sufficiently large fixed \(C'_h\) and fixed \(\beta>0\), on all the regular tuples outside the deterministic small set of the level argument.
Indeed each drift image of a target is a bounded sum of noise images of reference targets if we use all the reference ideal terminal generators through the nonconstant selectors.
Use those larger single-level lists for (6).
They are fixed in the signed reference coordinates, with [the first-noise inclusion](Yin_C_F0695_v1.md#lists) using only reference noises.
A reference noise image can be replaced by its largest component image with bounded reciprocal cost.
Every added target has the same joint action and polynomial cost at the distinct levels.
Thus one actual noise gives a lower bound by a fixed multiple of the maximum on the right before the small factor.
Compose the row with that noise on all the axes.
On assuming the maximum positive and too few large sites, normalize by the positive threshold so that the premise of (4) holds, with \(\beta<\Delta/8\).
The full terminal source estimates then bound the composed row on every single-axis, single-drive, single-level target by \(n^{C_h} L_n^{C_h}\) in that normalization.
In fact the first line in (4) and the Gaussian bound control the supported source contribution in (5).
The scalar drives have joint least stretch \(n^{-C}\), so first recover each of their coefficients.
Use the individual supported terminal action at the chosen level, with the polynomial loss proved above.
This is the [identity test on both drives](Yin_C_F0713_v1.md#drives), with the same axis parameter later used for the two prescribed matrices.
Choose \(C'_h\) larger than the resulting fixed exponents.
This proves (6).

The use of the actual finite list in (6) is essential.
The span can be ill-conditioned in the level or in a small component coefficient.
For interpolation the errors need control only on the listed images, and the differential calculation needs only the algebraic span.
For a nonzero reference target, the span of \(\mathcal U_0\) has dimension at least \(h b_0\) by the separate axis and level slots, the drift inclusion and the invertible substitution.
The response question is empty for zero targets.

<a id="columns"></a>
## Projecting the columns at fixed levels

We specify the changes to [the simultaneous site and level count](Yin_C_F0725_v1.md#incidences).
Take \(\theta=\eta_0\epsilon_0/2\), the selection fraction \(\tau<\theta/(16(2k_0+1))\), and
\[
           K_0=g_0 |P|_{\max}\sum_{s=0}^d g_0^s,\qquad
             \kappa'=(\delta+\nu)/2,\qquad a=(\delta-\kappa')/10 .
\]
Use that argument's choice (3) of \(h\) with \(K_0\) in place of \(K\).
In particular \(h b_0>K_0\).
At a fixed \(h\)-tuple outside the deterministic exceptional set, test for at least \(\theta n/2\) ordinary centers each with one assignment failing at at least \(\theta h/2\) of the levels.
Use the same bounded primary support over the levels.
The choices of failing levels and all individual constraints at a failure can vary with its center.

Apply [the choice of columns before selecting the failed centers](Yin_C_F0725_v1.md#columns) to \(w_{i\lambda}\).
In this step replace the target space norm test by (6) on the list \(\mathcal U_0\).
Indeed the annihilator test after deleting a sufficiently small fixed fraction still puts \(\mathcal U_0\) in the surviving span \(B\).
The quantile basis \(A_0\) has \(\max_{v\in\mathcal U_0}\|A_0 v\|\le L_n^{C_h}\), by the same count.
The second line of (4) still applies to every row of \(A_0 w_{i\lambda}\), extending the row arbitrarily to the full ambient space.
Thus projecting off the ranges of the coefficient matrices of the site vectors in (4) loses at most \(K_0\) dimensions.
Use the same Gram determinant deletion, possible since \(\log L_n=O(\log n+n^\nu)\) and \(\nu<\kappa'\).
Take the same small fixed fraction \(\lambda_0\) of sites for \(J_1\) and select the corrected set \(S\) of \(\lfloor\tau n\rfloor\) centers afterwards, keeping those centers and all their assigned leaves outside \(J_1\).
Removing the Gram exceptions restricts only the choice of cross columns.
It does not remove any center from consideration.

This gives a map \(A:B\to\mathbb C^r\) onto \(r\ge1\) coordinates with kernel dimension at most \(K_0\), such that
\[
 \frac1n\sum_{l\in J_1,\lambda} v_{l\lambda} v_{l\lambda}^*=I_r,\quad
          v_{l\lambda}=A w_{l\lambda},\qquad
       \max_{l,\lambda}\|v_{l\lambda}\|/\sqrt n\le C n^{-(1-\kappa')/2},
            \quad\max_{v\in\mathcal U_0}\|A v\|\le L_n^{C_h}.          \tag{7}
\]
As in [the correction on the assigned matrices](Yin_C_F0715_v1.md#levels), the failure at one pair of center and level implies a separating row normalized on a single listed target with residual of norm at most a fixed multiple of \(e^{-n/(\log n)^7}\).
For a bounded sum of targets it suffices to test each member at a correspondingly smaller bound on the same allowed parameter space.
In this assertion at a given level use the same common and extra conditions for each of those members and the same allowed deletion.
The fixed target lists have bounded lengths.
The two matrices for \(t=2\) are vectorized as one response column on each axis, exactly as in the two-drive prescription, so the count uses \(b_0\) scalar parameters, without adding constraints to identify two sets of variables.
Apply the correction only at the failed pairs \(\mathcal F\) on \(S\).
No leaf changes.
Every resulting old equation error is a combination of the listed images in (7) with coefficients at most \(n^{O_h(1)}e^{-n/(\log n)^7}\), by the norm bounds on the letters and the fixed number of axes.
Consequently after \(A/\eta_n\) each error is \(o(n^{-C})\) for any fixed \(C\).
This is why the list bound suffices at changes of rank.

<a id="table"></a>
## Whole vectors in the independent rectangle

For fixed choices expose all records outside the cross pairs between \(I=O\setminus J_1\) and \(J_1\), and the independent auxiliary data.
Expose just the records \(\mathcal D\) in (1) on those pairs.
The candidate or mark data on fresh pairs need not be included in this last exposure.
Given the original entries one can sample those data and the conditional fluctuation representations by separate conditional laws at each pair, preserving all the required marginals.
All old coefficients including the leaf records are available in this order.
The choices and input tests used to find the witness are not imposed on the conditional law.

Use the [nominal real decomposition (K)](Yin_C_F0719_v1.md#table) of \(v_{l\lambda}/\sqrt n\) in (7).
Write its columns for a site as matrices
\[
                  [v_{l\lambda}/\sqrt n]_\lambda=L A_l+C_l ,
\]
where \(A_l\) has real entries, \(R\) rows with \(r\le R\le2r\), and \(L\) has a bounded complex right inverse.
Then
\[
   \sum_l A_l A_l^{\mathsf T}=I_R,\qquad
   \sum_l\|C_l\|_{\rm HS}^2\le2r n^{-4a},\qquad
    \max_l(\|A_l\|+n^{2a}\|C_l\|)\le C n^{-(1-\kappa')/2+2a}.
\]
Absorb the diagonal matrix of transpose signs in the real offsets and fluctuations for a reflected pair.
Write \(S_{il}=\mathbb E[Z_{il}Z_{il}^{\mathsf T}\mid\mathcal D]\) in the resulting orientation.
Use [the conditional sampling test](Yin_C_F0724_v1.md#table) with the independent matrices \(S_{il}\) in place of the scalar conditional variances.
For a fixed unit vector \(v\) the sum of \(v^{\mathsf T} A_l S_{il} A_l^{\mathsf T} v\) has expectation bounded above and below by (1).
The sum of \(n^{4a}\operatorname{Tr}(C_l S_{il} C_l^*)\) has bounded expectation.
Each independent summand is bounded by \(C n^{-6a}\), directly from the last display and the fluctuation bound.
Thus the same scalar exponential test, sphere net and \(n^{-4}\)-mesh on all the lists give the conditional covariance bounds outside a small fixed fraction of rows.
This does not require independence of components within a site.

For a fixed list and good row the independent terms are now \(A_l Z_{il}\) and \(n^{2a}C_l Z_{il}\), each sum taken over sites \(l\).
They have norm at most \(C n^{-3a}\) per term.
The conditional characteristic function proof there uses the difference of two independent copies of each **whole vector**, and the Taylor bound uses the real coordinates of one centered term at a time.
The total covariance of the kept sum \(z_i=\sum_l A_l Z_{il}\) is bounded above and below, and the scaled discarded sum has bounded second moment.
Hence the same small boxes, tails, occupancy and simultaneous table estimate apply with \(d_n'\) the largest odd integer at most \(n^a\) and \((d_n')^R\) copies per row.
The column count in the net changes only by the fixed factor \(g_0\).
The failure probability of the tables is smaller than \(e^{-B_1 n\log n}\) for any fixed \(B_1>0\) eventually, given the old data.

<a id="count"></a>
## Cost of a failed pair and uniformity on the disks

Now use [the projected complex equations and differential count](Yin_C_F0725_v1.md#count) with the offsets in (1), the kernel of (7), and \(z_i\) from the vector table.
Before correction the old equation side belongs to \(B\), with image by \(A/\eta_n\) equal to the kept term \(L z_i\) plus the discarded sum.
The errors after correction still belong to \(B\).
Use the right inverse of \(L\) to absorb their images and the discarded term in a change to the complex \(R\)-column \(u_i\) of norm \(O(n^{-2a}\log n)\) from \(z_i\).
Use arbitrary additional variables for the missing part in \(\ker A\).
As there all parameters describing \(A\)'s right inverse and the kernel basis in those equations can be free fixed-size matrices.
No norms or interpolation estimates are needed on the coordinates in the kernel.

The old rank estimate follows as in that count on the actual unbordered square and transpose.
The scalar combinations of the components give precisely the physical \(W\) in (3).
They have the independent Hermitian array hypotheses by [the physical array calculation](Yin_C_F0711_v1.md#record), so [the uniform nullity estimate](Yin_C_F0626_v1.md#variables) and triangularity give the sublinear schedules for all the ordinary rank tests on a compact.
The two matrices of solutions if \(t=2\) only repeat these coefficients.
When the inputs at the failed pairs vary separately along their respective targets, the changes are all in \(\operatorname{span}\mathcal U_0\subseteq B\).
Thus the same two groups of variables absorb them.
This gives \(b_0|\mathcal F|\) additional independent differentials at the cost of \((d_*-1+s_0+m_0+s_1)|\mathcal F|\) extra variables.
The kept real list entries still number \(R g_0 |J_1|\), viewed as complex variables in the evaluation rank test.
Their linear combinations with the sampled whole vectors give the interpolation centers.
Consequently the word fraction bound (7) of the projected count holds with \(K_0 n\) as the cost of the missing coordinates.
Every term in its logarithmic rank argument has the same degree bound since the sampled coefficients of a whole vector are constants of the table.

Choose the exceptional row and cross-column fractions as there.
All set counts and the at most \(n^{k_0|S|}\exp(O_h(n))\) choices for the leaves and assignments are absorbed since the sets of levels enter only the fixed exponential factor.
For each fixed good \(h\)-tuple, the unconditional probability of the indicated event **with the simultaneous input tests imposed** is at most \(\exp(-c_h n\log n)\) eventually.
To see the uniformity of this bound one may impose only the needed ranks, the existence of the corrected equations with the parameter count and the normalized table requirements in the relaxed experiment.
The constants there use the width and orders, the record bounds and the fixed fractions, and the column and correction estimates above.
All are uniform outside the deterministic sublevel set.
The rank count on the old variables uses only a lower rank at the witness, without a lower bound for any nonzero pivot.
All simultaneous preliminary tests have probability one eventually on the original samples, including those for the maps of the full variable tuple by the first recovery.
They need no per-level conditioning.

For measurability use the same finite-dimensional existence tests as in [the product area argument](Yin_C_F0681_v1.md#area) with the common primary support, the permitted lists of failing levels and the full equations.
One can use the relaxed witnesses on the good tuples as an upper bound on the preliminary good samples.
For fixed sets the equations, rank, positive singular thresholds, approximate corrections, net or list conditions and finite choices are measurable there by the same real polynomial tests, treating all assigned numerical data at the levels as coefficients.
No selection across a varying system of level fields is required.
Integrate the last exponential bound on the product of the original compact chart, then use Markov's inequality and Borel–Cantelli.
Almost surely eventually, on the simultaneous tests the product area admitting failures as above is at most \(n^{-h}\) plus the deterministic exceptional area \(o(n^{-h})\).
Every disk in the assertion has product area at least \(\pi^h n^{-h/2}\).
Thus the failing fraction tends to zero uniformly in these disks.
If at least \(\eta_0 n\) sites each failed on relative area above \(\epsilon_0\) for one assignment, the count of failed pairs would force that fraction to be at least \(\theta\), as in the simultaneous site and level count.
This proves (2) with the claimed quantifiers.
Taking countably many tolerances, fixed widths, compact charts and finite choices of signs and endpoints gives the asserted almost sure use.

## Current assessment

[Selected decision](#decision-shrinking-disks-reviewed)

## Assessment history

### Decision shrinking-disks-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:47 |
| status | open |
| reason | The proposed simultaneous prescription treats the full dependent vector on each pair at a disk radius bounded below by a power of the size. Its uniformity in the changing coefficients and the lifted rank argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Dependent component system](#statement) | Give the [simultaneous response estimate](#prescription) on disks down to the stated radius with the original full sources and arbitrary assigned leaves. |
| argument | [Positive words](#actions) | Insert one uniformly bounded idempotent on all the noisy factors. |
| argument | [Level dependence](#levels) | Separate nonconstant targets with polynomial losses in the size outside a small deterministic product area. |
| argument | [Full scalar tests](#full) | Recover through products with two exterior tests and allow uncontrolled contributions from a bounded number of word vectors. |
| argument | [Images](#images) | Use the actual target images without assuming that their numerical span is well conditioned. |
| argument | [Columns](#columns) | Order the choice of the cross columns and the failed pairs. |
| argument | [Independent vectors](#table) | Pass the conditional table estimate to whole entry vectors. |
| argument | [Probability and area](#count) | Integrate the uniform exponential rank estimate before comparing the shrinking disk areas. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular convention. |
| dependency | [the component model with two possible primary drives](Yin_C_F0713_v1.md#statement) | Use the component model at zero diagonals. |
| dependency | [the conditional fluctuation hypothesis](Yin_C_F0724_v1.md#statement) | Use its fluctuation scale with vector covariance. |
| dependency | [actual unbordered system and the two independent Gaussian lists](Yin_C_F0681_v1.md#targets) | Use the two orientations and the actual Gaussian correction lists. |
| dependency | [full component factorization](Yin_C_F0709_v1.md#algebra) | Fix the single-class enlarged algebra and its reference middle maps. |
| dependency | [for entry vectors](Yin_C_F0710_v1.md#statement) | Use the joint ordinary estimates with signs on scalar components. |
| dependency | [identity test on both drives](Yin_C_F0713_v1.md#drives) | Vectorize both prescribed responses with one set of axis parameters. |
| dependency | [the full-sample test](Yin_C_F0724_v1.md#system) | Keep the equations at omitted sites before relaxation. |
| dependency | [support, assignment and homogeneous constraints](Yin_C_F0681_v1.md#width) | Fix the menu, common equations, coordinate deletions and supports on a disk. |
| dependency | [the simultaneous density and selector construction](Yin_C_F0628_v1.md#actions) | Choose the noisy factors in the normalized representation. |
| dependency | [the identity on the noisy factors](Yin_C_F0643_v1.md#actions) | Obtain identity on noisy diagonal factors. |
| dependency | [the uniform length bound](Yin_C_F0725_v1.md#length) | Choose an element invertible on every noisy quotient of a finite tuple. |
| dependency | [the first-noise inclusion](Yin_C_F0695_v1.md#lists) | Use the bounded generating lists, first and last noise conversions. |
| dependency | [the joint action at translated levels](Yin_C_F0681_v1.md#levels) | Prescribe targets independently on the nonconstant slots. |
| dependency | [the repeated marker construction](Yin_C_F0694_v1.md#words) | Use only reference words in the middle matrix. |
| dependency | [the two exterior tests](Yin_C_F0724_v1.md#exterior) | Test vector coefficients and Gaussian corrections on the whole square. |
| dependency | [the first recovery of positive words](Yin_C_F0706_v1.md#first) | Bound positive words outside a small fixed fraction. |
| dependency | [the entry vector estimates](Yin_C_F0710_v1.md#observation) | Use this recovery for dependent components of one pair. |
| dependency | [deleted-site allowance](Yin_C_F0700_v1.md#statement) | Include the original source sites among the temporary deletions if necessary. |
| dependency | [the shrinking argument](Yin_C_F0724_v1.md#shrink) | Shrink the number of large through coordinates. |
| dependency | [the simultaneous site and level count](Yin_C_F0725_v1.md#incidences) | Keep a fixed positive fraction of failed pairs independently of the level count. |
| dependency | [the choice of columns before selecting the failed centers](Yin_C_F0725_v1.md#columns) | Remove the uncontrolled site directions before sampling the cross columns. |
| dependency | [the correction on the assigned matrices](Yin_C_F0715_v1.md#levels) | Correct each failed response within the given finite directions. |
| dependency | [nominal real decomposition (K)](Yin_C_F0719_v1.md#table) | Use the kept and discarded real coordinates. |
| dependency | [the conditional sampling test](Yin_C_F0724_v1.md#table) | Resample the entire centered conditional vector. |
| dependency | [the projected complex equations and differential count](Yin_C_F0725_v1.md#count) | Count both the interpolation and kernel variables in the lifted equations. |
| dependency | [the physical array calculation](Yin_C_F0711_v1.md#record) | Verify the ordinary physical array assumptions. |
| dependency | [the uniform nullity estimate](Yin_C_F0626_v1.md#variables) | Use the uniform nullity tests on the physical triple. |
| dependency | [the product area argument](Yin_C_F0681_v1.md#area) | Test existence on the product of levels before integrating. |

### Decision shrinking-disks-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:56 |
| status | proved |
| reason | The independent review verifies the common idempotent on the noisy layers, the control on listed images at a change of rank and the dimension cost of the missing coordinates. The area estimate permits the stated shrinking disks for full solutions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Dependent component system](#statement) | Give the [simultaneous response estimate](#prescription) on disks down to the stated radius with the original full sources and arbitrary assigned leaves. |
| argument | [Positive words](#actions) | Insert one uniformly bounded idempotent on all the noisy factors. |
| argument | [Level dependence](#levels) | Separate nonconstant targets with polynomial losses in the size outside a small deterministic product area. |
| argument | [Full scalar tests](#full) | Recover through products with two exterior tests and allow uncontrolled contributions from a bounded number of word vectors. |
| argument | [Images](#images) | Use the actual target images without assuming that their numerical span is well conditioned. |
| argument | [Columns](#columns) | Order the choice of the cross columns and the failed pairs. |
| argument | [Independent vectors](#table) | Pass the conditional table estimate to whole entry vectors. |
| argument | [Probability and area](#count) | Integrate the uniform exponential rank estimate before comparing the shrinking disk areas. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular convention. |
| dependency | [the component model with two possible primary drives](Yin_C_F0713_v1.md#statement) | Use the component model at zero diagonals. |
| dependency | [the conditional fluctuation hypothesis](Yin_C_F0724_v1.md#statement) | Use its fluctuation scale with vector covariance. |
| dependency | [actual unbordered system and the two independent Gaussian lists](Yin_C_F0681_v1.md#targets) | Use the two orientations and the actual Gaussian correction lists. |
| dependency | [full component factorization](Yin_C_F0709_v1.md#algebra) | Fix the single-class enlarged algebra and its reference middle maps. |
| dependency | [for entry vectors](Yin_C_F0710_v1.md#statement) | Use the joint ordinary estimates with signs on scalar components. |
| dependency | [identity test on both drives](Yin_C_F0713_v1.md#drives) | Vectorize both prescribed responses with one set of axis parameters. |
| dependency | [the full-sample test](Yin_C_F0724_v1.md#system) | Keep the equations at omitted sites before relaxation. |
| dependency | [support, assignment and homogeneous constraints](Yin_C_F0681_v1.md#width) | Fix the menu, common equations, coordinate deletions and supports on a disk. |
| dependency | [the simultaneous density and selector construction](Yin_C_F0628_v1.md#actions) | Choose the noisy factors in the normalized representation. |
| dependency | [the identity on the noisy factors](Yin_C_F0643_v1.md#actions) | Obtain identity on noisy diagonal factors. |
| dependency | [the uniform length bound](Yin_C_F0725_v1.md#length) | Choose an element invertible on every noisy quotient of a finite tuple. |
| dependency | [the first-noise inclusion](Yin_C_F0695_v1.md#lists) | Use the bounded generating lists, first and last noise conversions. |
| dependency | [the joint action at translated levels](Yin_C_F0681_v1.md#levels) | Prescribe targets independently on the nonconstant slots. |
| dependency | [the repeated marker construction](Yin_C_F0694_v1.md#words) | Use only reference words in the middle matrix. |
| dependency | [the two exterior tests](Yin_C_F0724_v1.md#exterior) | Test vector coefficients and Gaussian corrections on the whole square. |
| dependency | [the first recovery of positive words](Yin_C_F0706_v1.md#first) | Bound positive words outside a small fixed fraction. |
| dependency | [the entry vector estimates](Yin_C_F0710_v1.md#observation) | Use this recovery for dependent components of one pair. |
| dependency | [deleted-site allowance](Yin_C_F0700_v1.md#statement) | Include the original source sites among the temporary deletions if necessary. |
| dependency | [the shrinking argument](Yin_C_F0724_v1.md#shrink) | Shrink the number of large through coordinates. |
| dependency | [the simultaneous site and level count](Yin_C_F0725_v1.md#incidences) | Keep a fixed positive fraction of failed pairs independently of the level count. |
| dependency | [the choice of columns before selecting the failed centers](Yin_C_F0725_v1.md#columns) | Remove the uncontrolled site directions before sampling the cross columns. |
| dependency | [the correction on the assigned matrices](Yin_C_F0715_v1.md#levels) | Correct each failed response within the given finite directions. |
| dependency | [nominal real decomposition (K)](Yin_C_F0719_v1.md#table) | Use the kept and discarded real coordinates. |
| dependency | [the conditional sampling test](Yin_C_F0724_v1.md#table) | Resample the entire centered conditional vector. |
| dependency | [the projected complex equations and differential count](Yin_C_F0725_v1.md#count) | Count both the interpolation and kernel variables in the lifted equations. |
| dependency | [the physical array calculation](Yin_C_F0711_v1.md#record) | Verify the ordinary physical array assumptions. |
| dependency | [the uniform nullity estimate](Yin_C_F0626_v1.md#variables) | Use the uniform nullity tests on the physical triple. |
| dependency | [the product area argument](Yin_C_F0681_v1.md#area) | Test existence on the product of levels before integrating. |
| review | [Independent review](../audits/reviews/Yin_R_F0731_v1.md#finding) | Independent review of the simultaneous prescription for dependent components on shrinking disks. |
