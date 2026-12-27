---
author: Yin
---

# A common phase with arbitrary noiseless factors and one diagonal shift

<a id="statement"></a>
## Singular samples with a common upper phase

Use the [single upper direction theorem](Yin_C_F0722_v1.md#statement), including its fixed affine realization, independent Hermitian arrays under (L-off) and (D-trunc), arbitrary cross-size coupling and injective free denominator.
Remove its requirement of noise on every strict factor.
Allow arbitrary flags, including repeated factors and noiseless strict layers.
Assume that for each letter the fraction of diagonal entries outside its most frequent value tends to zero in probability, taking the maximum frequency over all real values on the sample.
In particular the diagonal can be zero.
There is no rate or separation condition on the deterministic common phase of the strict upper entries in a letter, which may depend on size.

Then the same conclusion holds through all sizes.
The eigenvalue probabilities of \(R_n=D_{\rm out}(W)-C(W)Q(W)^\dagger B(W)\) converge weakly in probability to the Brown probability of \(D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)\) for standard free semicirculars and the affiliated inverse.
Use masses \(1/(mn)\) with algebraic multiplicity, output order \(m\), normalized free channel trace and the actual Moore–Penrose convention even on the singular samples.
The mean probabilities converge weakly and the potentials centered by their respective unit disk averages converge in probability in every local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of the norm of the error on each disk.

<a id="argument"></a>
<a id="scope"></a>
## Ordered observation on the active products

For the [Moore–Penrose evaluation in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider one real line per letter and size, with a common deterministic phase on its strict upper entries and zero diagonal.
We derive the ordered observation and prescription estimates at one prescribed regular spectral level.
The underlying ordered argument was developed for Yin on 2026-12-27.
The application will include a common real diagonal shift in the drift.

Use the [ordered equations (2)](Yin_C_F0718_v1.md#statement) with no site drift changes and with
\[
 N_0=\operatorname{diag}(A_0,A_0^{\mathsf T}),\qquad
 N_j^+=\operatorname{diag}(\chi_j A_j,\bar\chi_j A_j^{\mathsf T}),\qquad
 N_j^-=\operatorname{diag}(\bar\chi_j A_j,\chi_j A_j^{\mathsf T}).
\]
Here \(|\chi_j|=1\), with no lower bound on the absolute value of either real component.
Thus \(\Phi(N_j^+)=N_j^-\) for transpose followed by exchange.
The \(X_j\) are the [independent real symmetric arrays](Yin_C_F0717_v1.md#statement) with independent centered strict upper entries of variance \(1/n\) under qualitative (L-off), with full independent pair records as there.
The physical letters have upper entries \(\chi_j X_{j,il}\) for \(i<l\) and Hermitian reflection.
In particular the two noises on one pair use a single scalar.

Keep the bounded coefficient, auxiliary substitution, word and list conventions of the ordered equations.
Use \(\mathscr R,\mathscr T\) there and a block diagonal input idempotent \(e\) with a bounded positive word expression, where positive means at least one normalized noise in each term.
Put
\[
             \mathscr I=\mathscr R e\mathscr R,\qquad
             \mathscr F=\mathscr R e\mathscr T.
\]
Use bounded products in these spaces with a displayed occurrence of \(e\), as in the [finite lists through an idempotent](Yin_C_F0695_v1.md#lists).
Assume also boundedly invertible auxiliary substitutions using each sign alone, with bounded auxiliary matrices and bounded orders.
The [physical application below](#application) explains these assumptions.
Neither of the two identity expansions in (1) of the ordered equations is assumed.

Use that result's \(O=T^c,\ \mathcal E,\ S,\ J,\ Z\), prescribed menus and observation \(b_i=\phi_i(I)\).
Here the reserved set \(A=A_L\cup A_R\) consists of the first and last \(\lfloor a_n n\rfloor\) sites, where \(a_n\to0\) sufficiently slowly.
Use \(O_1=O\setminus A\), and use a sufficiently slow switching schedule \(m_n=o(n)\).
All initial omissions, translations independent of the pairs and any additional probe columns vanishing on \(A\) have the same specifications as in the ordered equations.
Allow in \(\mathcal E\) the columns from \(T\) on each strict triangle separately.
The choice of \(T\) will use just the independent specifications and records touching \(A\).
It is common to the channel choices and levels and can be made without the additional probes.
Take \(S\subset O_1,\ |S|\le m_n\), and \(|J|\ge\eta n\) for any prescribed \(\eta>0\).

For
\[
 \Delta=\operatorname{dist}(b|_J,Z)
          +\max_H\operatorname{dist}(\psi(H),\mathcal E+\mathbb C^S)
\]
use the full terminal list in \(\mathscr T\) for \(H\).
The bound we will prove is
\[
 \|\phi(P)|_{O_1}\|+
       \operatorname{dist}\big(\psi(H')|_{O_1},\mathcal E|_{O_1}\big)
       \le \exp\big(C(\log n)^{5/2}\big)\Delta ,
                 \qquad P\in\mathscr I,\quad H'\in\mathscr F .        \tag{1}
\]
It is simultaneous in the allowed observations, supports, rows and columns for one prescribed tuple, with failure probability tending to zero uniformly in that tuple at fixed bounds.
For any finite set of such requirements one uses common schedules.
The assertion includes [operator estimates and prescribed responses](#uses) at the same sites as needed for the two cuts inside the middle interval.
A separate estimate of the full input on the reserved rows would be stronger than (1).

The idea is to test how many independent scalar constraints a visible source imposes on the old equations.
This replaces a bound on all coordinates of an arbitrary solution in the first rectangular estimate.
For the return to individual sites, the entries on one end interval can mask a signal sent there from the interior.
Eliminating just the coordinates which send noise towards that end leads to polynomials in the strict triangle.
The identity for two occurrences of one phase bounds their degrees.

<a id="interpolation"></a>
## A use of the independent row interpolation

Here is the form of the [weighted interpolation and adaptive table test](Yin_C_F0626_v1.md#fresh) used twice below.
Put \(h=(\log n)^{3/2}\).
Work on fixed disjoint row and column sets \(I,U\), with \(|I|\ge c_0 n,\ |U|\le\lambda n\), and expose everything outside their rectangle of unordered pairs.
The fresh row vectors are
\[
           z_i=\sum_{l\in U,j} X_{j,il} a_{jl}\in W\subset\mathbb C^q
                                     \qquad (i\in I).
\]
The dimension \(q\) is fixed and \(W\) has dimension \(r>0\).
Use \(r\) coordinate rows isomorphic on \(W\), and view the lift from these coordinates as a matrix of common parameters.
The lists, the span and a direction \(u\in W\) can be selected on the sample.
Require, for some fixed \(c_1,\alpha>0\), that for every nonzero linear functional \(\ell\) on \(W\),
\[
 \#\{l:\max_j|\ell a_{jl}|>0\}\ge\alpha n,\qquad
 \#\{l:\max_j|\ell a_{jl}|\ge c_1|\ell u|\}\ge\alpha n .                \tag{2}
\]
Suppose \(z_i+t_i u\), with \(|t_i|\le e^{-40h}\), are given in the projected coordinates by formulas linear or affine in at most \(r|I|-\gamma n\) old complex parameters, with \(\gamma>0\) fixed.
Their coefficients can be rational in a fixed number of further common parameters of polynomial degree in \(n\), with nonzero common denominator of polynomial degree.
The old data are arbitrary and given before the fresh rectangle.
The formulas may include fixed exponential lists of discrete choices independent of the interpolation degree.
A simultaneous witness to these requirements has conditional probability at most \(e^{-C_* n}\) for any prescribed \(C_*>0\) and sufficiently small fixed \(\lambda>0\).
One chooses \(\lambda\) before the positive fraction \(\alpha\).

Indeed use the [two counts and weighted polynomials](Yin_C_F0626_v1.md#weights) with exponent \(8h\) in place of \(\kappa n\).
The proof of the [explicit precision](Yin_C_F0626_v1.md#precision) still applies.
At half this exponent the ratio of the small radius to the coefficient threshold is \(O(e^{-4h}/c_1)\), and \(n^{O(1)}e^{-h}\to0\).
The table tests and the rank comparison use \(e^{-c n h}\) against fixed exponentials.
For clarity, with degree \(L\) and \(M=\binom{L+r}{r}\), draw \(M\) independent copies per row.
A larger probability would give at least \(M^{|I|}e^{-C_* n}\) successful words in expectation.
By the [uniform table estimate](Yin_C_F0626_v1.md#adaptive) at exponent \(C_*+2\), fix a table with at least half that many and with fewer than \(\delta n\) failed rows for each list, apart from the deterministic \(o(n)\) exceptional rows.
Keep common good rows and discrete choices and take words separated on the good rows by \(\delta n\).
As in the [rank comparison](Yin_C_F0696_v1.md#interpolation), the logarithm of the number retained is at least
\[
                  (|I|-3\delta n)\log M-C n ,
\]
where \(C\) is independent of \(L\).
The product of the cardinal polynomials (12) in the weighted construction gives a matrix of full rank by the allowed errors, evaluating each witness with its own lists.
The old parameters occur without conjugation and to degree at most \(2Ln\).
The fresh lists and conjugates cost \(O(\lambda n)\) variables to degree \(O_L(n)\), with the fixed direction adding only constantly many.
All other common parameters cost \(O_L(\log n)\) in logarithmic rank after clearing denominators.
Thus the logarithmic rank is at most \((r|I|-\gamma n)\log L+C'n+O_L(\log n)\) by the same binomial count, taking \(\lambda\) sufficiently small after \(L\) for the fresh lists to cost at most \(n\).
Choose \(3\delta q<\gamma/2\), then large fixed \(L\), then small \(\lambda\).
This gives the contradiction, uniformly in the finitely many \(r\).

We record how to obtain (2) when at least \(\lambda' n\) sites have a vector with seminorm at least one, for any fixed \(0<\lambda'<\lambda\).
Take \(\lfloor\lambda'n\rfloor\) of those sites.
Whenever a nonzero functional on the span is nonzero on the vectors at fewer than \(\alpha n\) sites, remove these sites.
There are at most \(q\) drops of dimension.
Designate one vector of seminorm at least one per remaining site within the full lists.
For sufficiently small \(\alpha\) some such vector \(v\) has the second count for \(u=v\) with \(c_1=1/(2q+2)\).
Otherwise choose a violating functional for every site, scaled to take value one on its designated vector.
Draw a directed edge to each other site where some value has modulus at least \(c_1\).
Every induced undirected graph has average degree at most \(2\alpha n\), so successive deletion of a vertex of at most this degree and its neighbors gives \(q+1\) nonadjacent sites if \(\alpha\) is small.
The resulting matrix of values is strictly diagonally dominant, contradicting rank at most \(q\).
Dividing \(v\) by its seminorm preserves (2).
The construction uses only subsets of sites and the available lists, so all choices of \(U\) can be enumerated before exposing the individual rectangles.

A useful way to obtain the parameter count is to impose scalar linear equations in \(p\) old variables and the \(r|I|\) coordinates of the fresh vectors, to error \(e^{-60h}\) in norm.
If a subset of at least \(p+\gamma n\) equations can be corrected exactly by changes of the old variables and by adding \(t_i u\) as above, and is linearly independent on the combined variables, solve those equations by a pivot minor.
The remaining old variables in the interpolation count include all the unsolved fresh coordinates, now taken as free variables.
This gives the indicated count and degrees for matrices with bounded degree common parameters.
The row and pivot choices cost only a fixed exponential for matrices of order \(O(n)\).

In particular a matrix acting on the old variables and the scalars \(t_i\) with at least \(k\) singular values above \(c>0\) allows this correction on \(k\) coordinate rows.
Take the left singular frame of width \(k\) and a maximum modulus \(k\)-row minor.
Every row of the frame is a combination of the selected rows with coefficients bounded by one by replacement of one row.
The selected square thus has inverse norm \(O(n)\) by orthonormality of the frame.
Consequently corrections to these \(k\) rows cost at most \(O(n/c)\) times their residual, by using the corresponding singular directions.
Only the existence and indices of the rows are used in the subsequent pivot count.

<a id="transfer"></a>
## Rank gained by a source between two observed sets

Pad the physical tuple by a one-dimensional summand with drift one and zero noises as in the [separate empty word](Yin_C_F0706_v1.md#lists).
Extend the columns and rows by zero.
On the input take the direct sum of the identity line and the space of positive words with its quotient Euclidean norm from the finite polynomial generating list.
Use the corresponding full terminal list and quotient norm for \(\mathscr T\).
In the complex duals \(V=\mathscr R^*, H=\mathscr T^*\) write
\[
  (D y)(F)=y(FN_0),\qquad (B_j^\sigma y)(F)=y(FN_j^\sigma),
                           \qquad b(y)=y(I).
\]
Here \(F\) denotes a terminal product.
Use orthonormal coordinates on these spaces.
The [cyclicity and bounded inverse substitution](Yin_C_F0695_v1.md#orbit) hold throughout their compact closure at each pair of dimensions, with \(\dim V=\dim H=d\).
Indeed the identity and positive input list are uniformly generated by the normalized actions on the observation row, using right multiplication by the original inverse substitution blocks.
In particular \(G(E)=D E+\sum_{j,\sigma} B_j^\sigma E\) has dimension at least \(\dim E\), with strict inequality on nonzero \(E\subset\ker b\).
The common kernel \(K=\bigcap_{j,\sigma}\ker B_j^\sigma\) is the line of functionals killing every positive word.
Every listed positive word ends in a noise with a bounded terminal prefix, so the joint stack is uniformly bounded below on \(K^\perp\).
Also \(D\) is bounded below on \(K\) by the substitution.
These facts persist at every limit.
Positive terminal products, meaning a positive word followed by an inverse block, annihilate \(DK\) under evaluation because \(F_{ac}N_0\) is a scalar plus a sum of normalized noises.

Write \(\mathcal A\) for the full ordered equation on \(V^n\) with coefficients \(D,B_j^\sigma\).
Take any three sets \(J_l<I<J_r\) in order, each of size at least \(\delta n\) for fixed \(\delta>0\), and put \(J_*=J_l\cup J_r\).
For a unit vector \(u_0\in H\ominus DK\) consider the matrix
\[
 (y,f)\longmapsto
     \left(\mathcal A y+u_0\otimes f,\ (b y_i)_{i\in J_*}\right),
                          \qquad f\in\mathbb C^I,                    \tag{3}
\]
extending \(f\) by zero.
There are \(c,\gamma>0\) for which at least \(dn+\gamma n\) singular values of (3) exceed \(c\), with probability tending to one.
This is simultaneous over all such sets and unit vectors and uniform for the prescribed tuples.

We prove this by a change in the [ordered rectangular argument](Yin_C_F0717_v1.md#argument).
Append \(m=|I|-\lfloor 2\gamma n\rfloor\) independent Gaussian rows on the entire domain, with independent circular entries of variance \(1/n\).
Use one independent matrix of sufficient size and its restrictions.
If (3) fails the rank bound, the subspace on which its norm is at most \(c\) intersects the kernel of these rows in dimension at least \(\gamma n/2\) for large \(n\).
This gives a unit vector with mass at least \(1/2\) off some \(F\) of size at most \(\epsilon n\), with every site off \(F\) of norm at most \(M/\sqrt n\), for arbitrarily small fixed \(\epsilon>0\) and sufficiently large fixed \(M\).
In fact take a random unit vector in the intersection.
The expected sum of fourth powers of site norms is \(O_{d,\gamma}(1/n)\), by the fourth moment of a coordinate of the complex sphere and the fixed site dimension.
This moment is \(2/(k(k+1))\) in dimension \(k\), by normalizing independent complex Gaussians or integrating the first squared coordinate.
The expected mass on sites exceeding \(M/\sqrt n\) is thus \(O_{d,\gamma}(M^{-2})\) and there are at most \(n/M^2\) such sites.
Rescale on the full domain so the retained norm is one, increasing \(M\) and the residual bound by at most two.

We give the rank margin for the plane comparison before the choices of \(\epsilon,M\).
Use the consecutive intervals in (5) there, splitting each by membership in \(I,J_*\) and their complement.
The local input is \(V\) off \(I\) and \(V\oplus\mathbb C\) on \(I\).
The local drift includes the observed row on \(J_*\), padded by zero elsewhere, and adds \(u_0 f_i\) to the old output on \(I\).
The noises ignore \(f_i\).
For a plane \(E_i\) constant on each cell with projection \(\Pi_i\), use \(C_i\) in (5) there with these maps.
There exist \(\gamma,\lambda>0\), independent of \(M\), such that for every sufficiently large fixed number of intervals and then all sufficiently large \(n\),
\[
             \sum_i \#\{s(C_i)\ge\lambda\}
                     \ge \sum_i\dim E_i-|I|+8\gamma n .              \tag{4}
\]
Here \(s(C_i)\) counts eigenvalues with multiplicity.
Decrease \(\gamma\) if necessary so \(2\gamma<\delta\).

Otherwise pass to limits with interval counts and \(n\) tending to infinity and both thresholds tending to zero.
Use the empirical measures of order position \(i/n\), the four set labels and the input planes, taking convergent subsequences also of the channel maps and \(u_0\).
The first marginal in the limit is Lebesgue measure.
At each limiting point the covariance is the local drift term plus the integrals of the applicable noise images from either side.
Indeed the order cut has zero limiting mass and the within-interval deletion has vanishing size.
The integral of its rank is at most the integral of the input dimensions minus the mass of \(I\), by counting eigenvalues first above each fixed positive threshold.
Almost everywhere its range contains the local drift image and the corresponding noise images of almost every other plane on each side, by testing the kernel of the covariance.
It contains both local sets of noise images too.
For any neighborhood from a countable base of the plane and label space, almost every point there has positive mass from the neighborhood on both sides, since the restricted order distribution has no atoms.
Approximation by such planes gives the local assertion.

At any such point write \(E^0=E\cap V\).
The range dimension is at least \(\dim E^0\ge\dim E-\mathbf1_I\) by the substitution, so there is equality almost everywhere and each plane in \(I\) projects onto the extra coordinate almost everywhere.
On an observed site equality implies \(E^0\subseteq K\).
In fact intersect \(E^0\) with \(\ker b\) and use strict gain there if the intersection is nonzero, adding \(\dim b E^0\) from the last coordinate.
If the intersection is zero, a nonzero noise image also gives strict gain.
Thus at equality the entire range at an observed point intersects \(H\oplus0\) in zero, by its dimension and the injectivity of \(b\) on \(E^0\).
Both observed sides have positive mass.
It follows by the pairwise inclusions and Fubini that the \(V\) components of the entire plane at almost every point of \(I\) belong to \(K\).
Its range must equal \(D E^0\subseteq DK\) by equality.
The drift of a vector with extra coordinate one would then put \(u_0\) in \(DK\), a contradiction.
This proves (4).

For planes of total occupied mass at least \(1/(2M^2)\), set \(\mu=n^{-1}\sum_i\dim E_i\).
Adjoin the covariance \(\mu I_m\) for the extra Gaussian rows.
Equation (4) gives the margin \(6\gamma n\) of the ordered comparison at the smaller threshold \(\min(\lambda,1/(2M^2))\).
Here the margin is independent of \(M\), as needed to choose the small fraction \(\epsilon\) first.

We detail the passage to the [old projection](Yin_C_F0717_v1.md#old) and [fresh columns](Yin_C_F0717_v1.md#cross).
Use the clipped marginal and singular counts there for the two triangles, including the within-interval bound after removing large-entry sites.
The norm of the full extra Gaussian matrix is bounded by a fixed constant with probability tending to one, by taking \(1/4\)-nets of both unit spheres and using the Gaussian tail on their pairs.
These are common input events.
Apply the [cell covariance construction](Yin_C_F0717_v1.md#planes) off \(F\), using at most \(3k(d+1)\) dimensions for \(k\) intervals.
The gap, selection of a small column set \(U\), nets and (8) there are unchanged.
In particular the nonzero planes occupy the stated mass by the cap off \(F\).
Use a sufficiently fine fixed net also for \(u_0\), choosing its accuracy after the final residual tolerance.
This last approximation costs only a bounded factor in the count and an error bounded by the mesh times the rescaled input norm.

Keep the Gaussian rows when deleting the old output sites in \(U\).
Project off the old plane images including their Gaussian coordinates, the inputs and original outputs on \(F\), the exceptional output rows and the singular truncations as in that proof.
The ranks paid for these terms are the same with changed fixed dimensions.
In the cancellation of the projected drift on the planes the extra old Gaussian term has squared Hilbert–Schmidt norm after projection bounded by
\[
       C\operatorname{Tr}(\mathcal P_R \pi_{\rm Gauss})
          =(C/\mu)\operatorname{Tr}(\mathcal P_R\,\mu\pi_{\rm Gauss}),
\]
where \(\pi_{\rm Gauss}\) projects onto the added rows and \(\mathcal P_R\) is the old projection.
This follows from the old Gaussian operator norm bound.
Thus (9)–(10) there yield a positive multiple of \(n\) for the projected noise trace including the Gaussian part.
Specifically the within-interval cost is \(O(n/k)\), the cells of weight below \(\kappa\) cost \(O_k(\kappa n)\), and the rest of the projected drift trace is bounded by a fixed multiple of the projected noise trace after \(k,\kappa,M\) are fixed.
Choose \(k\) large after fixing the threshold, then \(\kappa\) small.
The projected old operator norm is still bounded.

The contributions of \(U\) to the Gaussian rows are fresh and independent of all the original pairs and the old Gaussian columns.
For a fixed net vector \(w\) on \(U\) their covariance after scaling by \(\sqrt n\) is \(\|w\|^2 I_m\), bounded below by \((\sigma\mu-C_k\epsilon')I_m\) from the traces in (8) there, with \(\epsilon'\) the net accuracy and \(\sigma\) the covariance threshold there.
The replacement error on these rows is bounded by the common norm estimate.
The original rows use precisely the independent rectangle and fixed-accuracy Gaussian coupling there.
The same exponential projection bound therefore applies, with arbitrary fixed exponential rate by choosing the final tolerance small enough.
This absorbs the sets, menus and nets in that proof, including the extra labels.
The original clipping and Gaussian norm events are only used as implications on the full sample.
The projected small residual is impossible with probability tending to one, and this proves (3) since failure of its rank bound would supply the clipped vector for every added Gaussian matrix.

<a id="most"></a>
## Recovering products outside a small fraction

For any \(J\) of size at least \(\eta n\), retain disjoint left and right groups \(J_l,J_r\subset J\) and a middle set \(I\) between them, all of size at least \(\eta n/10\).
One can divide an ordered subset of the observations into three consecutive parts.
We only need the following two choices.
To test sites above a specified cut, choose all three sets below the cut whenever at least \(\eta n\) members of \(J\) are there.
For sites below the cut use the reverse choice.
The input column sites to be tested are thus all on one side of \(I\), with direction \(\sigma\) from \(I\) to those sites.

Take \(y_i=\phi_i\) in the cyclic dual, with forces \(\psi_i\) as in the [row equations](Yin_C_F0695_v1.md#first).
We claim that outside fewer than any fixed \(\xi n\) sites on the tested side,
\[
        \max_j\|\pi_{(DK)^\perp} B_j^\sigma y_i\|
                                   \le e^{80h}\Delta .                \tag{5}
\]
Suppose otherwise and scale all data of the linear system so that at least \(\xi n\) sites exceed one and \(\Delta\le e^{-80h}\).
The conclusion when \(\Delta=0\) uses the same rescaling.
Delete \(T\) and the exposed centers for the chosen prediction, allowing all their incident column ranges.
Keep the sparse support in the domain and include its coordinate space in the force translations.
The remaining observation error on \(J_*\) and equation error have norm at most \(C\Delta\), modulo the prescribed spaces there, by duality of the finite lists.
The relevant sets lose only \(o(n)\) sites.

Apply the selection for (2) to \(a_{jl}=B_j^\sigma y_l\) on the tested side with seminorm \(\|\pi_{(DK)^\perp}\cdot\|\).
Take \(U\) of sufficiently small positive fraction.
On the old equations omit \(U\) also from input and output and give all values \(y_l,\ l\in U\), their own \(O_d(|U|)\) arbitrary parameters.
Use these in every old row outside \(I\), where all the coefficients are exposed.
On \(I\) use the projected fresh vectors lifted to \(W\) in their place.
Omit any observations at the deleted sites.
The additional translation and prediction parameters cost \(o(n)\).
All the old coefficients can be fixed before the pairs in \(I\times U\), allowing the lift matrix as common parameters.
As in the [menu exposure rule](Yin_C_F0716_v1.md#menus), fix the deleted sets and expose the records incident to them for the prediction, ignoring the success of the data-dependent choices.
The omission rule for \(T\) need not be imposed on the fresh rectangle.
The cost of the sets and menus is at most a fixed exponential.

For the direction \(u\) selected in (2), put \(u_0=\pi_{(DK)^\perp}u\), of norm one.
The old system in the remaining input variables and the scalar corrections in direction \(u_0\) contains the restriction of (3) after removing at most \(O_d(|U|)+o(n)\) rows and columns.
Its singular count at the fixed threshold loses at most this number.
The correction lemma following (2) now allows more than the entire number of old parameters plus \(\gamma n/2\) independent rows to be imposed exactly, by taking \(\lambda\) sufficiently small.
For changes \(t_i u\) in place of \(t_i u_0\), absorb the difference by a change in \(K\) of the old input on each \(i\in I\).
Indeed \(u-u_0\in DK\), the sites in \(I\) carry no observation in this system and the noises kill \(K\).
This costs nothing in the corrected scalar coefficients even when \(u-u_0\) is arbitrarily large.
The correction bound \(O(n/c)\,C\Delta\) is below \(e^{-40h}\).
The rank comparison uses the full random estimate only to produce a witness to the relaxed interpolation problem, with no conditioning on that estimate.
The pivot formulas have degree \(O(n)\) in the entries of the lift by determinants, and are linear in the remaining variables.
Thus [the interpolation count](#interpolation) excludes this event, giving (5).

Every positive terminal \(H\) of bounded expression kills \(DK\) under evaluation and has bounded norm in the terminal list.
Consequently (5) controls \(\phi_i(HN_j^\sigma)\) with an additional fixed factor.
This is available for any fixed observation fraction, with arbitrary rows in the physical tests.
It can be applied again with rows multiplied on the right by a common input word \(P\).
The resulting observation is \(\phi_i(P)\) and the new terminal forces have the same distance bound up to a fixed factor since \(PH\) has bounded terminal expansion.
The second test may use \(Z=0\).

Here the two phases give a useful bounded change of words.
At any two occurrences of color \(j\) with the same sign, switching either multiplies the product by the same commuting diagonal block scalar \(D_j\), with entries \(\chi_j^2,\bar\chi_j^2\) in one order.
All intervening factors are block diagonal.
Thus the identity
\[
                  I=(\chi_j^2+\bar\chi_j^2)D_j-D_j^2                 \tag{6}
\]
expresses the old word using the word switched at one specified occurrence and the word switched at both.
No phase difference occurs in a denominator.

For a tested product through \(e\), retain one copy of \(e\) and expand further copies from \(e=e^k\) into positive words.
The length after the retained copy can be made arbitrarily large at fixed cost.
We may arrange a sign opposite to that of the last letter somewhere after the retained copy and at least two positions before the end.
Indeed otherwise apply (6) to two equal colors in a segment of more than \(g\) such positions.
For a word ending in plus, use (5) first for the prefix through that minus, with an observation group above a short initial interval.
This controls the prefix at almost all sites in the initial interval.
Use these as observations for the changed rows in the second test, with that interval below the cut and with the remaining word ending in plus.
Both terminal prefixes have positive noise count.
The cost of passing from pointwise bounds to an observation norm is at most \(\sqrt n\).
For a word ending in minus use a short final interval first.
At a fixed stage take these intervals to be \(A_L,A_R\) of size \(\lfloor a n\rfloor\), with \(0<a<\min(\eta/8,1/8)\).
For the second observation keep at least \(a n/2\) sites in the appropriate interval, taking the first exceptional fraction sufficiently small.
Using finite lists and their bounded expansions, this proves
\[
       v_i\le e^{C h}\Delta                         \tag{7}
\]
outside fewer than any fixed positive fraction of sites, where \(v_i\) is the maximum in [equation (10)](#ends) and \(\mathcal F\) generates \(\mathscr F\) by the indicated through products.
The exponent constant can be fixed independently of the fraction by delaying the size threshold.
Both signs are recovered off the two end intervals even if \(J\) is entirely on one side of the midpoint.
On the left interval we only claim the minus bound, and on the right only the plus bound.

<a id="polynomial"></a>
## A test on an end interval

Fix for the moment \(A_L\) of size \(\lfloor a n\rfloor\) with \(0<a<1/8\) fixed, \(E=[n]\setminus A_L\).
Let \(U_j\) be the strict upper triangle of \(X_j\) on \(A_L\), and let \(U_w\) be the products for all words \(w\) of length at most \(g\), including the identity.
Use the reflected construction on \(A_R\) with strict lower triangles.

First, with probability tending to one there is a constant \(c_a>0\) such that
\[
           \#\left\{s\left(\sum_w u_w U_w\right)>c_a\right\}
                                \ge c_a n\qquad(\|u\|=1),             \tag{8}
\]
where the count now refers to singular values.
To see this truncate at a sufficiently slow \(\epsilon_n\downarrow0\) and recenter.
By (L-off) the expected sum of the discarded squares is \(o(n\epsilon_n^2)\).
The deletion changes rank by \(o(n)\) in probability, and the centering difference has squared Hilbert–Schmidt norm \(o(n)\) by Jensen.
The truncated centered entries have modulus at most \(2\epsilon_n\), variances at most \(1/n\), and their total variance loss is \(o(n)\).

For these truncated letters, \(n^{-1}\operatorname{Tr}U_w U_v^*\) tends in probability to zero for different words and to \(a^{k+1}/(k+1)!\) for equal words of length \(k\).
Indeed two increasing paths with the same endpoints can give nonzero expectation only when all their colored edges agree, since a single occurrence has mean zero.
Their lengths and words must then agree.
In summing the products of variances, replacement by \(1/n\) costs \(o(n)\) before normalization, by summing the variance loss at one edge and using at most \(n^{k-1}\) completions and the other \(k-1\) variance bounds.
The empty word gives the same formula.
The normalized traces of fourth products stay bounded by fixed constants with probability tending to one.
In detail, for any fixed trace word in the triangles and adjoints the walk is connected.
If there are \(e'\) distinct colored edges with no singleton, there are at most \(e'+1\) vertices and the expected product in absolute bound is \(O(n^{-e'})\), giving bounded expectation after normalization.
The variance is \(O(1/n)\) by the same count for two walks sharing a colored edge, since only these survive covariance subtraction and the union is connected.
The bound applies also to the product of the separate expectations.
This proves the stated concentration for both trace calculations.
Thus uniformly for unit \(u\) the normalized squared Hilbert–Schmidt norm has a positive lower bound and the normalized sum of fourth powers of singular values is bounded.
Cauchy–Schwarz gives (8) for these letters.
To pass back, each centered truncated letter can be written as a bounded norm matrix plus a matrix of arbitrarily small fixed rank fraction, by its squared norm sum.
Each deterministic centering difference is a norm \(o(1)\) matrix plus rank \(o(n)\) by the same argument with a slowly vanishing threshold.
Expanding the fixed products gives an arbitrarily small rank fraction error and an \(o(1)\) norm error after fixing the truncation of singular values.
This proves (8) with decreased \(c_a\).

For \(m=\lfloor\theta n\rfloor\) with fixed \(\theta>0\) sufficiently small depending on \(a\), consider supports \(F\) of size at most \(6m\).
Let \(D_F\) be any one prescribed space of dimension at most \(C m+o(n)\) available without exposing \(X_{A_L,F\cap E}\), allowing fixed exponential lists.
For all arrays of coefficients on \(F\cap E\) and \(d'\in D_F\), with probability tending to one we have the following implication.
If at least \(c' m\) different sites \(l\in F\cap E\) have some \(|a_{w,j,l}|\ge c'\) for fixed \(c'>0\), then
\[
        \left\|\sum_{w,j} U_w X_{j,A_L,F\cap E}\,a_{w,j}+d'\right\|
                                                     > e^{-60h}.     \tag{9}
\]
Here \(a_{w,j}\) denotes the column of those coefficients.
Use the selection for (2) with the vectors \((a_{w,j,l})_w\), first rescaling by a fixed constant if needed, or normalizing the selected vector by its Euclidean norm at least \(c'\) and decreasing \(c_1\) in (2).
Take \(U\subset F\cap E\) of sufficiently small positive fraction as in that selection.
Hold the other exterior entries fixed.
The old parameters for the other columns and the space \(D_F\) cost \(O(m)+o(n)\).
For a correction in the selected unit direction \(u\), the correction matrix on the fresh rows is exactly \(\sum_w u_w U_w\).
By (8) and the coordinate row argument after (2), one can thus impose at least \(c_a n\) independent equations with scalar errors below \(e^{-40h}\).
Choose \(\theta\) small enough to leave a gap of at least \(c_a n/2\) in the parameter count.
All matrices apart from the lift are old and the resulting pivot determinants have degree \(O(n)\).
This proves (9) by [interpolation](#interpolation) after summing over the supports and choices.
The number of fresh columns can be decreased after the interpolation degree has been chosen.
Both the rank event and the interpolation event concern the original samples.
For the right interval replace the order by its reverse.

<a id="ends"></a>
## Elimination on the two end intervals

For \(i\in O\) define the following quantities from the fixed finite through list.
\[
 v_i=\max\left\{
     \mathbf1_{i\notin A_L}\max_{H\in\mathcal F,j}|\phi_i(HN_j^+)|,\
     \mathbf1_{i\notin A_R}\max_{H\in\mathcal F,j}|\phi_i(HN_j^-)|\right\}. \tag{10}
\]
On \(A_L\) only the minus quantities are retained.
These are precisely the ones sending noise from \(A_L\) to \(E\).
On \(A_R\) only the plus quantities are retained.

We derive scalar equations of the form (9) in which each plus quantity in (10) on \(E\cap O\) occurs as a bounded linear combination of individual coefficients.
Use the substitution with minus alone and denote its inverse blocks by \(F^-_{bc}\).
There are bounded conversions of input and terminal expressions, including the displayed through expressions, between this substitution and the original one.
Indeed the ratio of the two substitutions on input is identity plus a bounded sum of normalized noises with auxiliary coefficients.
Its inverse is a bounded polynomial in that ratio by the characteristic polynomial and the two inverse bounds.
Taking blocks gives both conversions as in the [change of substitution](Yin_C_F0653_v1.md#flip).
Positive expressions stay positive since the final noise is retained.

For an input product \(P\) through \(e\), abbreviate \(y(P)=\phi(P)\), setting its values zero on \(T\).
For \(i\in A_L\) use the equation tested by \(P F^-_{bc}\).
In column form on \(A_L\) it gives
\[
 \delta_{bc} y(P)|_{A_L}+
       \sum_j U_j y(P F^-_{bc}N_j^+)|_{A_L}
       +\sum_j X_{j,A_L,E}y(P F^-_{bc}N_j^+)|_E
       = d_{P,bc}.                                                    \tag{11}
\]
The right side consists of the terminal force, a bounded combination of values \(y(PF^-_{bt}N_j^-)\) at the same sites, and the negative of the lower triangles on \(A_L\) applied to \(y(PF^-_{bc}N_j^-)\).
This is the identity for \(F^-_{bc}N_0\) from the minus substitution.
Include arbitrary corrections supported on \(T\cap A_L\) for the rows not required there.
There is no sparse force from \(S\) on this interval.
Every term involving a minus value here uses a bounded expression on the retained list of (10).

Consider first a root equation (11) in which either \(\delta_{bc}=0\) or \(P\) ends in a minus after its retained \(e\).
Then its first term is zero or one of the controlled terms on \(A_L\), with bounded expansions.
Eliminate each remaining \(y(PF^-_{bc}N_j^+)|_{A_L}\) by another equation (11) with a chosen diagonal inverse block, unless \(j\) has already occurred in the run of appended plus letters.
At such a repeat apply (6) to the last and an earlier occurrence, switching the last in both terms.
The resulting values end in minus and are controlled on \(A_L\).
The recursion therefore stops after at most \(g+1\) appended letters.
All blocks and all intervening products commute with the phase multipliers in (6).
The exterior terms at every step are kept before any further elimination.
Each is
\[
           \pm U_w X_{j,A_L,E}\,y(P' F^-_{b'c'}N_j^+)|_E ,
                                  \qquad |w|\le g,                  \tag{12}
\]
where \(w\) is the sequence of letters traversed since the root, before appending \(j\).
There is only one contribution for a given pair \(w,j\) within this equation, since at each step one diagonal block is chosen per branch.
The coefficient of this term is bounded on \(O\cap E\) by a constant times \(v_i\) at each site by finite expansion.

To see that these equations provide the required coefficients, expand each \(HN_j^+\) with \(H\in\mathcal F\) using the minus substitution.
After the retained \(e\), insert enough additional copies expanded in positive words to give more than \(g\) letters before the last.
If no minus occurs in that part before the last, apply (6) to two equal colors before the last.
Use the last minus before the final plus as a possible end of the root product.
Whenever the subsequent run before the final letter has a repeated color, switch the later repetition to minus by (6), alone or with the earlier one.
This moves the last minus strictly to the right in every term.
We obtain products
\[
          P_0 F^-_{b_1c_1}N_{j_1}^+\cdots F^-_{b_t c_t}N_{j_t}^+
\]
with \(P_0\) ending in minus after the retained \(e\) and with \(j_1,\ldots,j_{t-1}\) distinct.
If there is any off-diagonal block among these \(t\) blocks, begin (11) at the last such block, allowing the entire preceding product as its prefix since \(\delta_{bc}=0\).
Otherwise start at the first displayed block.
Choose the subsequent diagonal blocks on this branch to match the product and any one diagonal block elsewhere.
No repeat stops the branch before the desired exterior term, which occurs even if the last color is repeated.
This proves the assertion about the coefficients, including the bound on their number and expansion constants.
The mirrored argument on \(A_R\) uses the plus substitution and recovers the minus coefficients off \(A_R\).

<a id="omission"></a>
## Choosing one omitted set

We give details of the uniformity needed for (11)–(12), since a separate exceptional set chosen from the observation or the level would not give the required common restriction.
For the fixed stage \(a,\theta\) above put \(A=A_L\cup A_R\).
Take the initial omissions of size at most \(m/2\) and let \(\mathcal E_0\) be the prescribed independent translation space.
We can include an arbitrary prescribed deterministic upper bound \(o(n)\) on its dimension, or a sufficiently small fixed fraction at this stage.
Additional probe columns masked to vanish on \(A\) will make no change.

Let \(D_*\ge1\) bound the number of equations on both ends required for the fixed generating lists.
Put \(K_*=\max(4,2D_*)\) and use (9) with support allowance \((K_*+2)m\) in place of \(6m\), decreasing \(\theta\) accordingly.
For a current \(T\), a set \(B\subset T^c\) with \(l\le |B|\le K_* l,\ 1\le l\le m\), and \(F=T\cup B\), use the following space for (9).
On the left include the images of
\[
       \mathcal E_0|_{A_L},\quad
       \mathbb C^{F\cap A_L},\quad
       X_{j,A_L,A_L,\pm}\mathbb C^{F\cap A_L}
\]
under all \(U_w\) with \(|w|\le g\), including the identity.
Here the last notation means both strict triangles on the left interval.
This is a nested space \(D_F\) of dimension \(O_g(|F|+\dim\mathcal E_0)\), independent of the exterior rectangle and available on the reserved records.
In (11) terms originating in omitted columns on \(T\cap E\) are admitted as arbitrary coefficients on these sites in (12).
Only the plus triangle can contribute there.
Use the mirrored space on the right.

There exists a single \(T\) formed by adjoining fewer than \(m\) sites to the initial omissions such that for every such \(B,l\) the following test holds on either end.
Use any coefficient vectors on \(F\cap E\) and any \(d'\in D_F\).
The norm in (9) is at least \(e^{-70h}\) times the \(l\)-th largest, over \(B\cap E\), of \(\max_{w,j}|a_{w,j,i}|\), with zero used if the list is too short.
In this test \(E\) always means the complement of the end interval being used.

Indeed otherwise adjoin successive disjoint violating \(B\)'s up to the first crossing of \(m\) added sites, as in the [combination of exterior witnesses](Yin_C_F0419_v1.md#exterior).
Their final union with the initial set has size at most \((K_*+2)m\), and the sum of orders is at least \(m/K_*\).
Take one of the two ends accounting for at least \(m/(2K_*)\) in this sum.
Normalize its violations to order statistic one and add their columns with independent standard circular Gaussian scalar weights.
All coefficients can be padded to the final supports, and the spaces of the additive terms are nested.
The expected squared norm of the result is at most \((K_*+2)m e^{-140h}\).
At each of at least \(m/(2K_*)\) distinct sites a specified coefficient has variance at least one, since its own violation contributes and the other variances are nonnegative.
By expectation and the deterministic bound \((K_*+2)m\) on their count, with a fixed positive probability at least a fixed multiple of \(m\) sites have a coefficient above \(1/2\) in modulus.
Markov's inequality then contradicts (9) with a fixed \(c'>0\).
Thus the single omission exists with probability tending to one.
Use the first admissible set in deterministic order, using countable dense tests on the coefficients, or the initial set on failure.
This uses only the allowed records and is independent of every coefficient of the physical pencil.

Suppose (7) holds off a set \(R\subset O\), initially of size at most \(m\), and \(\|v|_{O\setminus R}\|\le\delta'\).
Use \(l=\lceil |R|/(2D_*)\rceil\) when the set is nonempty and take \(B=R\).
In the equations (11) after the elimination, keep only the terms (12) with inputs supported on \(F\cap E\), keeping also the arbitrary omitted-column terms.
All controlled terms on \(A_L\) coming from \(R\) lie in \(D_F\).
Indeed the final switched children there have a preceding triangle acting on the controlled value, and the same-site terms and lower triangles are included before each prefix \(U_w\).
The other translations of (11) are included by the definition of \(D_F\) and the admitted exterior coefficients.
All remaining terms have total norm at most
\[
                         n^{C}(\Delta+\delta')
\]
by the fixed degree and finite expansion bounds and \(\|X_{j,\pm}\|\le n^3\), which holds with probability tending to one by the second moments.
For each equation the test bounds the indicated order statistic by \(n^C e^{70h}(\Delta+\delta')\).

The union of exceptions over all these equations has size at most \(D_*(l-1)<|R|/2\).
At the other sites of \(R\), the expansion in (12) bounds (10) by \(C n^C e^{70h}(\Delta+\delta')\).
If the list is empty the desired estimates are immediate.
After \(O(\log n)\) steps this gives \(\|v\|\le e^{C(\log n)^{5/2}}\Delta\).

Every input expression through \(e\) and every \(H'N_0\) with \(H'\in\mathscr F\) is a bounded sum of \(HN_j^\sigma\) on the list, by the [last noise identity (5)](Yin_C_F0695_v1.md#lists).
On \(O_1\) this gives the input bound.
The output equation on \(O_1\) uses from the left interval only minus inputs, from the right only plus inputs, and from other sites both, all controlled in (10).
This gives even the norm bound on \(\psi(H')|_{O_1}\) and finishes (1).

At a fixed stage choose \(a\), then the constants in (8) and the gap and support allowances for (9).
Fix the rank margin of (3) for observation groups of sizes at least \(\min(a,\eta)n/40\).
This suffices for both applications producing (7).
Choose \(\theta\) small also for this margin, then the exceptional fraction in (7) below \(\theta/2\).
Indeed the deletion of \(T\) costs \(O(\theta n)\) ranks, the sparse force parameters cost \(O(\theta n)\), and the sparse sites remain in the test for (5).
Only the exposed centers cost further sites from \(O\), and those have size \(o(n)\).
All these rank and parameter costs precede the choice of the small exceptional fraction, which only affects the fraction of fresh columns one extracts and the size threshold.
For fixed \(a\), the rank count is uniform even as the latter positive fraction is decreased.
One can avoid any dependence of the omission on the eventual observation tolerances by proving (9) at each stage using support union size bounded by \((K_*+2)m\), and taking the schedules with \(a\) and \(\theta\) both tending to zero.
Use sufficiently late deterministic starts for a growing finite list of fixed tolerances, fixed data bounds and prescribed sublinear counts.
Then (1) holds in probability with the stated simultaneous choices.

<a id="uses"></a>
## Forces, probes and a prescribed response

For the [identity drives](Yin_C_F0695_v1.md#drives) use (1) with \(Z=0\) and supports in \(O_1\).
Take the projection condition there against \(\mathcal E|_{O_1}\), which removes \(o(n)\) sites from availability by the trace bound on coordinate projections.
The norm of the supported term of the force is at most twice its distance to these translations.
Restrict to the source support away from the missing sites and apply the polynomially bounded left inverse of the scalar drives.
This gives (8) there with exponent \(C(\log n)^{5/2}\) for all bounded expressions in \(\mathscr F\).
For the [sparse operator deduction](Yin_C_F0695_v1.md#operator), require the same output idempotent condition \(H p\in\mathscr F\) with bounded expressions for all full terminal list elements \(H\).
Choose the \(k+1\) sparse sites using projection off \(\mathcal E|_{O_1}\), with \(k+1\le\min(m_n,|O_1|-\dim\mathcal E)\).
The same maximal minor bound \(\binom n{k+1}^{-1/2}\) applies.
The first use of (1) with \(Z=0\) on the supported input gives the resulting coefficient bound using \(Hp\).
It applies to the force on all of \(O\) at the second use since the inputs are extended by zero off \(O_1\) modulo the translations.
The second use with the original predicted space \(Z\) gives the [ordered operator bound (5)](Yin_C_F0718_v1.md#operator) for every bounded input expression through \(e\), restricted to \(O_1\), with the same change of exponent.
No observation-dependent subspace is left on the output side.
For probes masked to \(O_1\) and included in \(\mathcal E\) from the start, (1) also directly bounds the transformed scalar by the distance of its original observation to \(Z\).

For prescribed responses retain the [ordered support, menu, full nullity and axis hypotheses](Yin_C_F0718_v1.md#responses), with targets the list \(\mathcal F\) through \(e\).
Use \(h_1=(\log n)^3\).
For the stacked solutions \(x_l\) write \(\mathbb N\) for the repeated left actions.
Let \(\mathcal U_0\) consist of all coefficient images, including both directions and the drift, of the targets in individual axes.
Each drift image is a bounded sum of the two kinds of noise images by the [left inclusion after (5)](Yin_C_F0695_v1.md#lists) applied to the combined alphabet.
For a row \(\lambda\) take a sign and a color attaining at least a constant times \(\max_{u\in\mathcal U_0}|\lambda u|\) on a target.
By the identity drive estimate applied to the row composed with this repeated noise, for that choice and any fixed \(\beta>0\),
\[
    |\lambda\mathbb N_j^\sigma x_l|
                  \ge e^{-2h_1}\max_{u\in\mathcal U_0}|\lambda u|      \tag{13}
\]
outside fewer than \(\beta n\) sites in \(O_1\), simultaneously in the rows.
Indeed a violating set would provide observations of norm at most \(\sqrt n\) times the right side.
The zero maximum is harmless.

The sign in (13) may depend on the row.
In the [independent rectangle of the prescription](Yin_C_F0718_v1.md#buffer), take the first and last \(\lfloor\lambda_0 n\rfloor\) sites together as the omitted rows, with fixed small \(\lambda_0<1/8\).
On these two intervals use candidate columns in \(O_1\), testing the **minus** images on the left and the **plus** images on the right.
The complement \(I_0\) in \(O\) of the two intervals lies entirely between these columns.
Choose \(\beta<\lambda_0/8\) in (13).
Starting with the joint span of the indicated images, discard sites supporting a nonzero functional on fewer than \(\lambda_0 n/(8D')\) sites, where \(D'\) is the entire stacked dimension.
At most \(\lambda_0 n/8\) sites are discarded.
For every row one of the two intervals still supplies at least \(\lambda_0 n/2\) sites satisfying (13) for the chosen noise, since \(O_1^c\) has sublinear size.
Thus the remaining joint span contains \(\mathcal U_0\) and supplies both [fresh row counts](Yin_C_F0626_v1.md#fresh) in an isomorphic coordinate projection.
On each row of \(I_0\) a column in the remaining set uses exactly the sign tested for it.

Now apply the [single target correction](Yin_C_F0696_v1.md#correction) on the selected failing middle sites.
Its coefficient errors all lie in the same joint span, so the complementary equations are exact as in the [ordered count (7)](Yin_C_F0718_v1.md#buffer).
In that count the overhead from the omitted intervals is at most \(2D'\lambda_0 n+O(1)\) in place of \(D'\lambda_0 n\).
Indeed the old inputs include all the discarded columns, the full nullity bound is unchanged, and the prescribed middle sites and extra supports are all on old rows.
Choose the same failing fraction and interpolation degree before taking \(\lambda_0\) sufficiently small.
The number of fresh list variables is at most twice the former bound, which is absorbed by the same last choice.
One can fix the smaller observation fraction in (13) after this choice and impose the corresponding rank requirements in the stages above.
The [weighted interpolation argument](Yin_C_F0696_v1.md#interpolation) gives the cost \(e^{128h_1}\) for listed targets and \(e^{129h_1}\) for bounded sums.
The [reverse average](Yin_C_F0718_v1.md#reverse) has the identical estimate in probability, since the mark at each specified pair of leaves is still in the old data and both omitted intervals avoid every marked position.
All of this keeps the full unknowns in the corrected equations, including on noiseless coordinates.

<a id="application"></a>
## Substitution in the physical comparison

Take the actual three groups \(Q^*,M_z,Q^*\) of the [physical source calculation](Yin_C_F0707_v1.md#observations) with one class and zero shifts.
Use its generic regular compact sets and the fixed signed reference coordinates, with arbitrary multiplicities and noiseless factors.
In each letter the two signed components are the real symmetric array \(X_j\) and the imaginary Hermitian array with strict upper entries \({\rm i}X_{j,il}\).
Their weights are \(\operatorname{Re}\chi_j,\operatorname{Im}\chi_j\).
The two ordered coefficients are the sum and difference, with factors \(1,{\rm i}\), of the corresponding two weighted signed coefficients in the [reference construction](Yin_C_F0709_v1.md#reference).
The inverse conversion has coefficients \(1/2,1/(2{\rm i})\).
Thus the paired word spaces agree with bounded conversions even when a weight is zero.
The choice of the larger absolute weight gives the original reference substitution and positive selector \(e\) uniformly.
The two signed arrays within a letter are functions of one scalar.
Only the deterministic comparison and marginal estimates from the signed construction are used here.

To obtain substitutions for each direction alone, at any fixed regular level each individual orientation has a nonsingular substitution of the reference order, since nonzero scalar multiples of the letters are absorbed in the auxiliary matrices.
For both blocks at once use the intersection of two nonempty determinant open sets in the same affine space of auxiliary matrices.
Continuity and compactness of the regular parameters and phases give finitely many choices and uniform bounds.
No new choice here enters a level-dependent determinant or a probe menu.
The idempotent and all the products used in (6) preserve the two physical orientations.
This verifies the special channel assumptions above.

For the repeated marker take \(\rho_j=\bar\chi_j/\chi_j\) and \(P_j=\operatorname{diag}(A_j,\rho_j^{-1}A_j^{\mathsf T})\), as in the [oblique factorization](Yin_C_F0711_v1.md#reference).
It is \(N_j^-/\bar\chi_j\).
The middle map \(K\) of that factorization belongs to \(\mathscr F\) and \(R,\Phi(L)\) belong to \(\mathscr I\) by the [active corner formulas (5)–(7)](Yin_C_F0707_v1.md#directions).
The same formulas give \(Hp\in\mathscr F\) on every listed terminal for the physical input forces.
There is no transpose error in the ordered equations.
The full nullity schedule for the response is the one for the physical pencil and its actual transpose from the [unbordered rank calculation](Yin_C_F0698_v1.md#preparation).
The common end intervals leave the four marked pools inside the middle interval.
The order of each center before its leaves gives exactly the [two scalar weights in the resolvent calculation](Yin_C_F0711_v1.md#phase).
Thus (1), the sparse operator consequence and the two-interval prescription supply the recovery inputs at the [prescribed-level derivative test](Yin_C_F0720_v1.md#derivative).
For \(k\) of order \((\log n)^9\) the binomial cost and the exponents above are \(e^{o(n/(\log n)^6)}\).
The positive sections and the common area and determinant arguments are given below.
This derivation does not establish a simultaneous estimate over an entire level disk, a general covariance theorem, or almost sure convergence.
In particular the [one-sided scalar counterexample](Yin_C_F0714_v1.md#sparse) has no repeated-letter identity of the form (6) interchanging a zero directional coefficient with a nonzero one.

<a id="orders"></a>
## Two conventions for applying the estimates

If the three auxiliary substitutions in the initial hypotheses have different orders, first take direct sums of copies at a common multiple of their orders.
The inverse blocks of each enlarged substitution are the original blocks and zeros, up to permutations of the auxiliary coordinates.
All word conversions before (11) thus have bounded cost with the same generating spaces.
In the physical comparison one can already take the original reference order.

The positive terminal requirement following (5) concerns a word representation with at least one normalized noise before the terminal inverse block.
On adjoining the scalar summand, all those words have zero added block even if their physical linear combination happens to be the identity on the original channels.
The full terminal list in the error bound may include the projections of this padded list back to the original coordinates.
These are bounded expressions in the original full list, so the distance bound changes at most by a fixed factor.
In particular the extra scalar never contributes a new physical source.

<a id="limit"></a>
## Application on every size and passage to the limit

For the statement with one diagonal shift, condition on the diagonals along subsequences as in [the conditional proof for a common phase](Yin_C_F0722_v1.md#diagonal).
The maximum multiplicity and one maximizing diagonal value are measurable by comparing the \(n\) sampled entries, breaking ties by the least index.
From any subsequence take a further deterministic one with vanishing missed fractions and vanishing averages of the truncated diagonal squares almost surely.
On a corresponding diagonal path, put the missed sites into the initial omissions.
The common shifts \(c_j\) tend uniformly to zero over the finitely many letters by the truncated averages.
Use the remaining argument on this fixed path and pass further to fixed reference signs if needed.
All strict upper laws are unchanged.

Use [the coefficient lists at the center](Yin_C_F0722_v1.md#coefficients) with \(c\) now on all letters.
There are no additional diagonal directions \(\Gamma_h\).
Before the change at \(c\) the drift is the doubled coefficient of \(A_0^f+\sum_j c_j A_j^f\), with transpose on the second summand.
Use the shifted selector and changes on both orientations, so \(A_0\) in the ordered estimate denotes the transformed physical drift including this shift.
The noises in these same coordinates still have the indicated ordered form.
Indeed the changes on the second block are the transposes in interchanged order of those on the first.
Every bounded substitution and inverse bound in the application persists by continuity at zero shifts, uniformly by the same finite cover on regular compact sets.
The [full direction and repeated marker construction](Yin_C_F0722_v1.md#algebra) needs only these substitutions and the larger component of each letter, and gives the corresponding products through the pure selector \(e=p\).
It uses no identity as a sum of left multiples of the noises for the entire tuple.
In particular the marker and its inverse are required to be invertible only **between active corners**.
If that corner is empty the empty comparison in the coefficient construction already applies.

On \(O\) from the two end tests the actual equations and their transposes are precisely the ordered equations modulo the two omitted ranges and the Gaussian translations.
Include the diagonal exceptions and the initial deterministic prefix in \(T\).
The full nullity bound still holds for the tuple with the prescribed uniform shift because it differs from the original unbordered square and transpose by rank \(o(n)\).
All physical inverses and the Gaussian borders in the comparison use the actual shifts at every site.
In particular any effect of the exceptional diagonal values on that inverse is retained.
Take \(m_n\gg(\log n)^{10}\), permitted by delaying the stages.
The availability test uses \(\mathcal E|_{O_1}\) and the probes vanish on both end intervals.
As in [the two-cut sampling and physical source calculation](Yin_C_F0722_v1.md#sites), choose the four cuts in the middle interval.
The omitted set uses only records incident to the two end intervals and the independent specifications.
Consequently exposing the omitted columns to fix availability and then the candidates, other letters and discarded pairs leaves the two independent products of marks.
Their bounds are unchanged after discarding \(o(n)\) sites.

Use [the ordered response at the alternative](Yin_C_F0722_v1.md#prescription) with the targets through \(e\) and [the two-interval implementation](#uses).
All axis and extra supports are interior.
The two weight identities there hold on all the ordered changes.
For [the positive section and single probe argument](Yin_C_F0722_v1.md#point) the primary representations only use \(\phi(R)\) on \(O_1\) for the right multiplier, with the masked probes in the translations.
The estimate there for \(\Phi(L)\) uses just the sparse operator bound on \(O_1\) without the probes, since the source coefficients are in \(p\).
Thus the two instances of (1) proved above suffice.
The prescribed menu for the first recovery after a prediction requires only the records at the identified centers.
Every other unresolved component of the equations was restored on \(O_1\) before the derivative conclusion.
The upper bounds \(e^{C(\log n)^{5/2}}\) and \(e^{129(\log n)^3}\) are absorbed in the indicated exponents.
For a fixed probability tolerance the primary selection fractions, section and leaf bounds can be fixed using the middle pool sizes before the final choice of the ordinary schedules.
Take the fixed degree and interval sizes for the response count before the smaller observation fractions needed in (13).
Then take the end schedules as specified after (12).
This proves (8) of the positive section argument on the full initial balls with the same probability conclusion at almost every point.

Finally use [the volume and area argument](Yin_C_F0722_v1.md#limit) at this single center.
In the real compression exclude the end intervals, all omitted axes including the diagonal exceptions, both denominator kernel images and the ordinary exclusions for the stack estimate on the actual letters.
These have sublinear total dimension in probability and are independent of level.
For its paired center use the drift at \(c\) on every retained position, together with the two strict triangles as there.
On the retained square there are no other diagonal terms.
The compressed pair has exactly the required transpose relation.
Each orientation of every channel direction lies in its own fixed individual corner, since scalar phase multiples and a common shift preserve the individual spaces.
The individual cutoffs and the complementary square estimate on the constant layers allow all noiseless factors by the [comparison on arbitrary strict flags](Yin_C_F0703_v2.md#limit).
The original active copies are on the actual \(W\).
Thus neither the rank reductions nor the determinant level bounds require the stronger noisy hypothesis.
Integration over regular compact sets, the common real compression and the further subsequence argument give the stated probability, mean and centered conclusions.

## Current assessment

[Selected decision](#decision-silent-ordered-reviewed)

## Assessment history

### Decision silent-ordered-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:41 |
| status | open |
| reason | The candidate uses a rank estimate for a source between observation sets, triangular elimination at both ends and a single centered drift for the actual comparison. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One shift and arbitrary strict factors](#statement) | Prove the probability, mean and centered conclusions on the actual singular samples without requiring noise on every layer. |
| argument | [Ordered tests](#scope) | Use through products and an interior set bounded in both directions. |
| argument | [Interpolation](#interpolation) | Correct a direction after the selection of a uniform table. |
| argument | [Source rank](#transfer) | Detect a uniform gain between observed parts by adjoining Gaussian rows. |
| argument | [Two tests](#most) | Recover a product with each terminal sign off a small fraction. |
| argument | [End test](#polynomial) | Count singular values of a polynomial in the ordered triangles. |
| argument | [Elimination](#ends) | Use two appearances of a phase to stop each branch. |
| argument | [Omissions](#omission) | Use the same deleted set throughout recovery and across levels. |
| argument | [Operator and response](#uses) | Verify both applications with observations and drives in the interior. |
| argument | [Application](#application) | Specify the common substitutions in the physical coordinates. |
| argument | [Limit](#limit) | Include the diagonal shift, select a positive section and compare on the final real compression. |
| dependency | [single upper direction theorem](Yin_C_F0722_v1.md#statement) | Keep the input model and the free conventions while changing the flag and diagonal assumptions. |
| support | [Moore–Penrose evaluation in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular convention. |
| dependency | [ordered equations (2)](Yin_C_F0718_v1.md#statement) | Use the ordered equations without directional identities. |
| dependency | [independent real symmetric arrays](Yin_C_F0717_v1.md#statement) | Use the product input on real pairs. |
| dependency | [left inclusion after (5)](Yin_C_F0695_v1.md#lists) | Use the two conversions for products retaining an idempotent. |
| dependency | [fresh row counts](Yin_C_F0626_v1.md#fresh) | Keep the two counts on the projected cross columns. |
| dependency | [two counts and weighted polynomials](Yin_C_F0626_v1.md#weights) | Use the weighted cardinal polynomial. |
| dependency | [explicit precision](Yin_C_F0626_v1.md#precision) | Check the changed precision scale. |
| dependency | [uniform table estimate](Yin_C_F0626_v1.md#adaptive) | Select a table permitting witness-dependent lists. |
| dependency | [weighted interpolation argument](Yin_C_F0696_v1.md#interpolation) | Use the degree and logarithmic rank comparison. |
| dependency | [separate empty word](Yin_C_F0706_v1.md#lists) | Separate the empty element in the positive list construction. |
| dependency | [cyclicity and bounded inverse substitution](Yin_C_F0695_v1.md#orbit) | Use cyclicity in the compact dual systems. |
| dependency | [ordered rectangular argument](Yin_C_F0717_v1.md#argument) | Use interval cells and covariances with both directions. |
| dependency | [old projection](Yin_C_F0717_v1.md#old) | Project away the old plane images including the extra rows. |
| dependency | [fresh columns](Yin_C_F0717_v1.md#cross) | Compare the fresh columns and their coupled Gaussian vectors. |
| dependency | [cell covariance construction](Yin_C_F0717_v1.md#planes) | Select the planes and bounded-width column groups. |
| dependency | [row equations](Yin_C_F0695_v1.md#first) | Use the full dual equations modulo the allowed translations. |
| dependency | [menu exposure rule](Yin_C_F0716_v1.md#menus) | Prescribe the menu given just the exposed centers. |
| dependency | [change of substitution](Yin_C_F0653_v1.md#flip) | Convert between inverse blocks while retaining positive words. |
| dependency | [combination of exterior witnesses](Yin_C_F0419_v1.md#exterior) | Adjoin disjoint violations up to the crossing. |
| dependency | [identity drives](Yin_C_F0695_v1.md#drives) | Read supported coefficients through the projection test. |
| dependency | [sparse operator deduction](Yin_C_F0695_v1.md#operator) | Test inputs in the high dimensional subspace. |
| dependency | [ordered operator bound (5)](Yin_C_F0718_v1.md#operator) | Transfer to all input columns without a remaining output projection. |
| dependency | [ordered support, menu, full nullity and axis hypotheses](Yin_C_F0718_v1.md#responses) | Keep the same conditions on drives, support and full nullity. |
| dependency | [ordered count (7)](Yin_C_F0718_v1.md#buffer) | Pay the loss of both omitted intervals. |
| dependency | [single target correction](Yin_C_F0696_v1.md#correction) | Normalize the dual separating row on the listed target. |
| dependency | [reverse average](Yin_C_F0718_v1.md#reverse) | Use distinct old marks in the weighted reverse count. |
| dependency | [physical source calculation](Yin_C_F0707_v1.md#observations) | Insert both physical sources on one class. |
| dependency | [reference construction](Yin_C_F0709_v1.md#reference) | Recover the reference signs from the two ordered coefficients. |
| dependency | [oblique factorization](Yin_C_F0711_v1.md#reference) | Use the designated repeated phase twice. |
| dependency | [active corner formulas (5)–(7)](Yin_C_F0707_v1.md#directions) | Retain the active products and the output selector. |
| dependency | [unbordered rank calculation](Yin_C_F0698_v1.md#preparation) | Bound the unbordered nullity by triangularity. |
| dependency | [two scalar weights in the resolvent calculation](Yin_C_F0711_v1.md#phase) | Use both orders of the resolvent calculation. |
| dependency | [prescribed-level derivative test](Yin_C_F0720_v1.md#derivative) | Test every needed contraction without changing the level. |
| dependency | [one-sided scalar counterexample](Yin_C_F0714_v1.md#sparse) | Distinguish a missing directional noise in the auxiliary system. |
| dependency | [the conditional proof for a common phase](Yin_C_F0722_v1.md#diagonal) | Condition on the diagonal arrays by subsequences. |
| dependency | [the coefficient lists at the center](Yin_C_F0722_v1.md#coefficients) | Incorporate the single shift into the drift. |
| dependency | [full direction and repeated marker construction](Yin_C_F0722_v1.md#algebra) | Retain the product list through the active positions. |
| dependency | [the two-cut sampling and physical source calculation](Yin_C_F0722_v1.md#sites) | Verify exposure and common border width. |
| dependency | [the ordered response at the alternative](Yin_C_F0722_v1.md#prescription) | Use the two zero leaf equations and common target. |
| dependency | [the positive section and single probe argument](Yin_C_F0722_v1.md#point) | Use the actual product samples and the pointwise derivative. |
| dependency | [the volume and area argument](Yin_C_F0722_v1.md#limit) | Integrate the pointwise errors before taking the final subsequence. |
| dependency | [comparison on arbitrary strict flags](Yin_C_F0703_v2.md#limit) | Use the complementary square estimate including the noiseless factors. |

### Decision silent-ordered-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:50 |
| status | proved |
| reason | The independent review verifies the augmented rank and interpolation, the two end eliminations and their common omission, the order conventions, and the final one-shift application. All flags are covered for one common upper line and one prevalent diagonal value per letter. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One shift and arbitrary strict factors](#statement) | Prove the probability, mean and centered conclusions on the actual singular samples without requiring noise on every layer. |
| argument | [Ordered tests](#scope) | Use through products and an interior set bounded in both directions. |
| argument | [Interpolation](#interpolation) | Correct a direction after the selection of a uniform table. |
| argument | [Source rank](#transfer) | Detect a uniform gain between observed parts by adjoining Gaussian rows. |
| argument | [Two tests](#most) | Recover a product with each terminal sign off a small fraction. |
| argument | [End test](#polynomial) | Count singular values of a polynomial in the ordered triangles. |
| argument | [Elimination](#ends) | Use two appearances of a phase to stop each branch. |
| argument | [Omissions](#omission) | Use the same deleted set throughout recovery and across levels. |
| argument | [Operator and response](#uses) | Verify both applications with observations and drives in the interior. |
| argument | [Application](#application) | Specify the common substitutions in the physical coordinates. |
| argument | [Order conventions](#orders) | Apply the common amplification and the separate empty word before using the physical lists. |
| argument | [Limit](#limit) | Include the diagonal shift, select a positive section and compare on the final real compression. |
| dependency | [single upper direction theorem](Yin_C_F0722_v1.md#statement) | Keep the input model and the free conventions while changing the flag and diagonal assumptions. |
| support | [Moore–Penrose evaluation in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular convention. |
| dependency | [ordered equations (2)](Yin_C_F0718_v1.md#statement) | Use the ordered equations without directional identities. |
| dependency | [independent real symmetric arrays](Yin_C_F0717_v1.md#statement) | Use the product input on real pairs. |
| dependency | [left inclusion after (5)](Yin_C_F0695_v1.md#lists) | Use the two conversions for products retaining an idempotent. |
| dependency | [fresh row counts](Yin_C_F0626_v1.md#fresh) | Keep the two counts on the projected cross columns. |
| dependency | [two counts and weighted polynomials](Yin_C_F0626_v1.md#weights) | Use the weighted cardinal polynomial. |
| dependency | [explicit precision](Yin_C_F0626_v1.md#precision) | Check the changed precision scale. |
| dependency | [uniform table estimate](Yin_C_F0626_v1.md#adaptive) | Select a table permitting witness-dependent lists. |
| dependency | [weighted interpolation argument](Yin_C_F0696_v1.md#interpolation) | Use the degree and logarithmic rank comparison. |
| dependency | [separate empty word](Yin_C_F0706_v1.md#lists) | Separate the empty element in the positive list construction. |
| dependency | [cyclicity and bounded inverse substitution](Yin_C_F0695_v1.md#orbit) | Use cyclicity in the compact dual systems. |
| dependency | [ordered rectangular argument](Yin_C_F0717_v1.md#argument) | Use interval cells and covariances with both directions. |
| dependency | [old projection](Yin_C_F0717_v1.md#old) | Project away the old plane images including the extra rows. |
| dependency | [fresh columns](Yin_C_F0717_v1.md#cross) | Compare the fresh columns and their coupled Gaussian vectors. |
| dependency | [cell covariance construction](Yin_C_F0717_v1.md#planes) | Select the planes and bounded-width column groups. |
| dependency | [row equations](Yin_C_F0695_v1.md#first) | Use the full dual equations modulo the allowed translations. |
| dependency | [menu exposure rule](Yin_C_F0716_v1.md#menus) | Prescribe the menu given just the exposed centers. |
| dependency | [change of substitution](Yin_C_F0653_v1.md#flip) | Convert between inverse blocks while retaining positive words. |
| dependency | [combination of exterior witnesses](Yin_C_F0419_v1.md#exterior) | Adjoin disjoint violations up to the crossing. |
| dependency | [identity drives](Yin_C_F0695_v1.md#drives) | Read supported coefficients through the projection test. |
| dependency | [sparse operator deduction](Yin_C_F0695_v1.md#operator) | Test inputs in the high dimensional subspace. |
| dependency | [ordered operator bound (5)](Yin_C_F0718_v1.md#operator) | Transfer to all input columns without a remaining output projection. |
| dependency | [ordered support, menu, full nullity and axis hypotheses](Yin_C_F0718_v1.md#responses) | Keep the same conditions on drives, support and full nullity. |
| dependency | [ordered count (7)](Yin_C_F0718_v1.md#buffer) | Pay the loss of both omitted intervals. |
| dependency | [single target correction](Yin_C_F0696_v1.md#correction) | Normalize the dual separating row on the listed target. |
| dependency | [reverse average](Yin_C_F0718_v1.md#reverse) | Use distinct old marks in the weighted reverse count. |
| dependency | [physical source calculation](Yin_C_F0707_v1.md#observations) | Insert both physical sources on one class. |
| dependency | [reference construction](Yin_C_F0709_v1.md#reference) | Recover the reference signs from the two ordered coefficients. |
| dependency | [oblique factorization](Yin_C_F0711_v1.md#reference) | Use the designated repeated phase twice. |
| dependency | [active corner formulas (5)–(7)](Yin_C_F0707_v1.md#directions) | Retain the active products and the output selector. |
| dependency | [unbordered rank calculation](Yin_C_F0698_v1.md#preparation) | Bound the unbordered nullity by triangularity. |
| dependency | [two scalar weights in the resolvent calculation](Yin_C_F0711_v1.md#phase) | Use both orders of the resolvent calculation. |
| dependency | [prescribed-level derivative test](Yin_C_F0720_v1.md#derivative) | Test every needed contraction without changing the level. |
| dependency | [one-sided scalar counterexample](Yin_C_F0714_v1.md#sparse) | Distinguish a missing directional noise in the auxiliary system. |
| dependency | [the conditional proof for a common phase](Yin_C_F0722_v1.md#diagonal) | Condition on the diagonal arrays by subsequences. |
| dependency | [the coefficient lists at the center](Yin_C_F0722_v1.md#coefficients) | Incorporate the single shift into the drift. |
| dependency | [full direction and repeated marker construction](Yin_C_F0722_v1.md#algebra) | Retain the product list through the active positions. |
| dependency | [the two-cut sampling and physical source calculation](Yin_C_F0722_v1.md#sites) | Verify exposure and common border width. |
| dependency | [the ordered response at the alternative](Yin_C_F0722_v1.md#prescription) | Use the two zero leaf equations and common target. |
| dependency | [the positive section and single probe argument](Yin_C_F0722_v1.md#point) | Use the actual product samples and the pointwise derivative. |
| dependency | [the volume and area argument](Yin_C_F0722_v1.md#limit) | Integrate the pointwise errors before taking the final subsequence. |
| dependency | [comparison on arbitrary strict flags](Yin_C_F0703_v2.md#limit) | Use the complementary square estimate including the noiseless factors. |
| review | [Independent review](../audits/reviews/Yin_R_F0730_v1.md#finding) | Independent review of the common phase comparison including noiseless factors and one prevalent diagonal shift. |
