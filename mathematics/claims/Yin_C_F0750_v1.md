---
author: Yin
---

# Recovery on the ordinary sites for an arbitrary small diagonal and one upper phase

<a id="statement"></a>
## Observables sufficient for singular samples

In the [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the [two-sign estimate (8)](Yin_C_F0745_v1.md#statement) permits an exceptional set depending on the solution.
For the [physical example (11)](Yin_C_F0745_v1.md#bad-profile) the energy of the incoming coefficients of a single column can vanish.
We recover the active products and the sparse drive coefficients on a common ordinary set by using additional equations at such columns.
A development agent for Yin prepared the regression, elimination and sparse tests on 2026-12-27.

Measure the actual incoming combinations separately on a fixed number of disjoint intervals.
From a central interval also measure some unweighted products with a previous phase difference.
For a source column in another interval these observations give all products with one specified final direction at a chosen shift.
In that other interval, what can still be missing from the equations is a difference of the two final directions.
Substitute the equation at the site carrying this difference.
Every further unsolved term keeps a phase difference in its prefix.
Changes of direction now stop the substitution in boundedly many steps.
The resulting operators have powers of strict triangles, with different diagonal multipliers at the first row.
A normalization on each interval permits the rank test even when the ordinary mask coordinate tends to zero on that entire interval.

<a id="inputs"></a>
## Inputs and conclusions

Use the [model and notation of the varying diagonal calculation](Yin_C_F0744_v1.md#statement) at one prescribed regular spectral level.
The real symmetric zero-diagonal \(X_j\) have independent centered entries of variance \(1/n\) in the strict upper triangle, satisfying qualitative (L-off), with independent letters.
The actual Hermitian upper entries use the deterministic unit phase \(\chi_j\) times those entries.
Use the [diagonal subsequence reduction](Yin_C_F0722_v1.md#diagonal) under (D-trunc).
There is no lower bound for either component of a phase, and the strict flags can include any noiseless factors.
Work conditional on the diagonal data, with all allowed initial exceptional sites on sublinear schedules.
Take the [two preparations in the original site order](Yin_C_F0749_v1.md#statement), the preliminary one for the identity drives and the later one for probes.
Use the same reference \(c\) and final changes of channel coordinates at both scales.
At any fixed stage choose the later irregular allowance sufficiently small for the prescribed positive observation fractions in the probe estimates.
Throughout the proof one set of masks, directions, reserved intervals and extra weights at a time will be used.
Their reassigned shifts are used just to specify the estimates.
At all other sites \(\|d_i\|+\|t_i\|\) tends uniformly to zero.
Use the global normalization of the negative-reference shifts \(t_i\) with arbitrarily small fixed irregular-fraction allowance.
The positive-reference shifts are \(d_i\).
Take regular compacts and bounded expressions as in [the one-shift application](Yin_C_F0726_v1.md#application).
All signs of edges use the original order.

In the doubled physical channels, before site compression, the equations for a fixed number of solution columns are
\[
  D_i x_i^a+\sum_{j,l\ne i}X_{j,il}N_j^{[i,l]}x_l^a=f_i^a,\qquad
  D_i=D(c)+N(d_i)+N(t_i-c)R .                                         \tag{1}
\]
As in that calculation \([i,l]=+\) if \(i<l\), and \(-\) if \(i>l\).
Write
\[
 N_j^\sigma=a_j^\sigma(N_j+\sigma P_j),\qquad
 P_j=b_j N_j R,\qquad N(v)=\sum_j v_j N_j,\qquad R=\operatorname{diag}(I,-I).
\]
Here \(N_j\) are the reference noises, \(R\) commutes with every coefficient, \(1/\sqrt 2\le |a_j^\sigma|\le1\) and \(|b_j|\le1\), as in (1) of the varying diagonal calculation.
For a row test set
\[
   \phi_i(L)=\sum_a\rho_a Lx_i^a,\qquad
   \psi_i(H)=\sum_a\rho_a H f_i^a.
\]
Use the **full columns on all sites** including omissions with their original values.
Equations need not hold on the initial exceptional sites.
Each channel of the right side is a member of a common independent space \(\mathcal E_0\) of dimension \(o(n)\), plus the following extra terms in the two applications.

* For probes allow a fixed number of independent circular Gaussian groups of variance \(1/n\), restricted by zero extension from the ordinary sites \(O\).
  The groups are independent also of \(\mathcal E_0\).
  The supports and the coefficients of their combinations can be shared arbitrarily across the physical channels.
* For identity drives allow instead a bounded sparse support \(S\) disjoint from the specified reserved rows.
  Use the actual disjoint drives described [below](#identity).
  There is no probe in this test.

In particular the transverse Gaussian lists of the [actual Gaussian borders](Yin_C_F0722_v1.md#sites) are permitted in \(\mathcal E_0\).
The usual deterministic sublinear bounds on the list lengths can be used.
The estimates also allow known row errors on sublinear initial sets outside the equations by adjoining these sets to the initial omissions.
They do not require a separate solvability bound on the columns.
No claim here allows arbitrary fresh corrections on each product evaluated on the omitted columns.

Write \(F\) for the inverse of the reference substitution \(\mathcal U=D(c)\otimes I+\sum N_j\otimes U_j\) and use
\[
  K_j=F(N_j\otimes I),\quad K_j^\sigma=F(N_j^\sigma\otimes I),\quad
  \Omega_j=F(P_j\otimes I),\quad
  \Lambda_h=F(N(\tau_h)R\otimes I),\quad B_i=F(N(t_i-c)R\otimes I).
\]
An auxiliary block is denoted by \([\,\cdot\,]_{uv}\).
The directions \(\tau_h\to0\) and bounded masks \(m_i=(\alpha_i,\beta_i)\) have \(\alpha_i(t_i-c)=\sum_h\beta_{ih}\tau_h\) and satisfy
\[
                  \alpha_i B_i=\sum_h\beta_{ih}\Lambda_h,
              \qquad 0<\alpha_i\le1,\qquad
                 n^{-1}\sum_i m_i m_i^{\mathsf T}\succeq c_* I .       \tag{2}
\]
The lower constant can depend on the fixed allowance.
The \(\alpha_i\)'s need have a uniform lower bound only on the indicated regular sites.
The choice of the reference \(c\) will be made at a regular site in a central interval.
In this notation \(c_*\) is independent of the particular such regular site.
Use the repeated final color selector \(e\) of [equation (4)](Yin_C_F0746_v1.md#selector) in the coordinates at \(c\).
Write \(\mathscr R\) for the unital input algebra generated by the blocks of \(K_j^\sigma\).
Take the following list of prefixes
\[
       \mathscr U=\mathscr R e\mathscr R+
                         \mathscr R\Lambda\mathscr R e\mathscr R .      \tag{3}
\]
In the second list take individual blocks of \(\Lambda_h\).
Use the finite generating lists and bounded expansion convention of [the product norms](Yin_C_F0695_v1.md#lists).
One may for example use all products of the indicated form with generating words in the finitely many ordinary slots.
Closure with bounded expansions under further bounded right multiplication by \(\mathscr R\) follows immediately.
Products in the ordered alphabet are called ordinary in (3), including either order of every letter.
A marked product in this list has a marker **before** a retained selector.
The discussion uses the case of nonempty active corner.
For the empty one the conclusions about its products are void.

The initial estimate needed on the full array is the following instance of the two-sign estimate (8).
Given any sufficiently small fixed \(\delta>0\), use observations of \(\phi_i(I)\) missing at most \(\xi n\) ordinary sites, with \(\xi>0\) sufficiently small depending on \(\delta\) and the preparations.
Then on all but at most \(\delta n\) sites, for all the finite tests in (3),
\[
  |\phi_l(L[K_j^\sigma]_{uv})|+
  |\phi_l(L[\Lambda_h K_j^\sigma]_{uv})|\le \Delta_0,\qquad
                                   \sigma=+,- .                       \tag{4}
\]
Here one can take \(\Delta_0=e^{C h_n}\Delta\), \(h_n=(\log n)^{3/2}\), with \(\Delta\) the norm of the observation on a sufficiently nearly full set.
A larger fixed constant in this exponent is harmless.
We also use (4) for further bounded right extensions of \(L\) in \(\mathscr R\).
If there are no variations the second list in (4) is empty and the first estimate alone is used.
For the general probe observation on at least \(\eta n\) sites with any given fixed \(\eta>0\), use [the first transfer](Yin_C_F0744_v1.md#first) first, with its [prescribed incident-record prediction menu](Yin_C_F0716_v1.md#menus), and apply (4) to the rows multiplied by each required prefix.
The initial \(\Delta\) is then the distance of the original observation to the prediction.
The extra \(\sqrt n\) and transfer factor fit the displayed size for \(\Delta_0\).
These tests can use the full equations before subsequently restricting sites, even if the forces on them use the probes restricted to \(O\).
For a proposed \(O\) these probes come from full independent lists, and the support of the removed entries costs only the removed coordinates or a discrete choice.
Use all the corresponding menus before selecting the omissions.

With probability tending to one the following conclusions are simultaneous under these conventions.
One can choose \(T\) of size \(o(n)\) on slow schedules, using \(\mathcal E_0\), fixed auxiliary data and records incident to the prescribed reserved intervals.
It includes the initial exceptional sites.
It is independent of the probes and can be the same for the probe and identity tests, across levels and across a fixed finite collection of normalizations.
Put \(O=T^c\).
The reserved rows themselves need not be excluded from this \(O\).
For observations as in (4) we obtain
\[
       |\phi_l(L e)|\le e^{C(\log n)^{5/2}}\Delta
                 \qquad (l\in O,\ L\in\mathscr U).                    \tag{5}
\]
One can also take a product ending in a repeated selector with a single marker before it and no earlier selector, by retaining a second copy of this same selector.
In the initial probe test this yields \(e_s e A'\) for the active actions \(A'\) and the site value \(s\) from the first transfer.
The full assertion in this use is specified [below](#active).
For identity drives we obtain on the \(r+1\) noncentral primary pools a bound by the same right side modulo a common space of dimension \(o(n)\) for
\[
       \psi_i\big(L[\alpha_i (I-B_i)F]_{uv}\big)
       =\alpha_i\psi_i(LF_{uv})-
                    \sum_h\beta_{ih}\psi_i(L[\Lambda_h F]_{uv}),
                     \qquad L\in\mathscr U .                          \tag{6}
\]
The additional space is known before the permitted star changes.
A projection condition on the bounded support gives the bound on the actual sparse part and hence the constant terminal row coefficients on each axis.
One extra central pool of primary leaves is used for the latter conclusion, in addition to the \(r+1\) mask pools.
The extra pool uses only the [unscaled test (30)](#identity).
Here \(r\) is the dimension in (2).
In particular the bound [on the actual identity drives required for the prescription](Yin_C_F0747_v1.md#statement) holds with a fixed sufficiently small positive \(\xi\).
This assertion uses a fixed stage of the interval preparations and a common omission of sublinear size as specified below.
All constants can be fixed before choosing how slowly the omission fraction tends to zero.
These estimates concern one prescribed level and give no spectral conclusion by themselves.

<a id="argument"></a>

<a id="coordinates"></a>
## The column information to be kept

Use the ordered substitutions with one direction \(s_0\in\{+,-\}\) alone, with bounded auxiliary matrices and bounded inverses \(F^{s_0}\) as in [the ordered substitutions](Yin_C_F0726_v1.md#application).
Fix a diagonal auxiliary position \(a=a(s_0)\) for each one.
Their blocks followed by either noise have bounded positive expansions in \(\mathscr R\), by the substitution change used there.
The notation \(s_0\) is separate from the shift \(s\) in (5).

For fixed \(j,l\) write vectors indexed by \(L\) in (3) and \(u,v\) in the reference substitution,
\[
 \begin{split}
       X_j^\sigma(l)&=\big(\phi_l(L[K_j^\sigma]_{uv})/a_j^\sigma\big),\\
       Z_{j,h}^\sigma(l)&=\big(\phi_l(L[\Lambda_h K_j^\sigma]_{uv})
                                                        /a_j^\sigma\big),\\
       Y_j(l)&=\big(\phi_l(L[\Omega_j]_{uv})\big),\\
       q_j^\sigma(i,l)&=\alpha_i X_j^\sigma(l)
                                  -\sum_h\beta_{ih} Z_{j,h}^\sigma(l).
 \end{split}                                                          \tag{7}
\]
The scalar array \(X_j\) in (1) always has two site indices, and \(X_j^\sigma(l)\) always denotes the vector in (7).
In particular \(2Y_j=X_j^+-X_j^-\).
The actual noise term for color \(j\) in (6) is the sum of \(X_{j,il}a_j^{[i,l]}q_j^{[i,l]}(i,l)\).

We will also test rows of the following kind without any mask.
Set
\[
                    S_{L,j,u,v,W}=L[\Omega_j]_{uv} W .                \tag{8}
\]
For \(W\) include the identity and all products of length at most \(g\) of the blocks
\([F^{s_0}]_{aa}N_k^\pm\) for either choice of \(s_0\), where \(g\) is the number of letters.
For every such prefix \(S'\) include as terminal tests \(S'[F^{s_0}]_{ab}\) for all needed auxiliary indices, and call
\[
                    \phi_l(S'[F^{s_0}]_{ab}N_k^\sigma)                \tag{9}
\]
its unscaled images in direction \(\sigma\).
These images are bounded combinations of \(X_k^\sigma(l)\).
The drift test by the same \(S'[F^{s_0}]_{ab}\) is bounded at a site with all \(X^\pm(l)\) controlled.
Indeed \(\phi_l(S')\) is controlled by removing the last ordinary letter or using \(2Y_j=X_j^+-X_j^-\).
For the negative-reference addition commute its \(R\) to the displayed \(\Omega_j\), obtaining an ordinary term with coefficients bounded by \(C\|t_i-c\|\).
The diagonal substitution identity handles \(D(c)\), with \(N(d_i)\) an ordinary addition.

These tests use only the list (4).
For instance when \(W\) in (8) comes from an inverse for a different substitution, expand it in \(\mathscr R\) making no change in the initial \(\Omega_j\).
An added \(F^{s_0}_{ab}N_k^\sigma\) has an expansion retaining the last \(N_k^\sigma\).
This follows by applying the inverse ratio on the left before taking the terminal inverse block.
All lists in this proof have fixed length.
Identities on vectors of values from generating lists use the fixed bounded expansions in those lists.
No numerical change to bases of well-conditioned word values is required.

<a id="geometry"></a>
## Reserved rows and their normalizations

Here are the requirements for one fixed stage.
We use [the four simultaneous properties](Yin_C_F0749_v1.md#geometry) and recall the details to fix the sets.
Use the primary pools only in the preliminary preparation.
All marked positions avoid the reserved rows of both preparations and no marked edge is internal to any preliminary \(B\) carrying a pool or to its \(G\).
All positive fractions and bounds in this construction are fixed at that stage.
They may change on a slower sequence of stages.
Make the choices independently of all off-diagonal entries.

Use one central interval \(G\) with a reserved part \(A_0\) of positive fraction.
There is an additional primary leaf pool in \(G\setminus A_0\) in the identity test.
Each of finitely many disjoint intervals \(B\) outside \(G\) has one or two reserved subintervals \(A\subset B\) of positive fraction, called its strips.
For a primary leaf pool in \(B\) use two strips, separated by the gap containing that pool.
Only one such pool is needed in any \(B\).
Leave space away from all the intervals for the other marked positions.
Sites in gaps and outside the intervals are still present in the equations.
We allow deletion of \(o(n)\) sites from a strip in forming the reserved set, putting them in the **initial** omissions and treating them as old in that strip.
In particular no nonomitted exterior column can be interspersed among its rows.

On the reserved sites take deterministic weights \(0<\omega_i\le1\).
Let \(\mathcal A\) be their union including \(A_0\).
Use the following properties, with all Gram sums divided by \(n\).

1. On the strips outside \(G\), for every \(l\in G\) the matrix with rows
   \[
                   \omega_i(\alpha_i,\beta_i,\alpha_i [i,l])         \tag{10}
   \]
   has Gram matrix bounded below by a fixed positive multiple of the identity.
   The sign is constant on each of the two sides of \(G\).
   The covariance of \(\omega_i m_i\) is bounded below also on \(\mathcal A\setminus B\) for each other interval \(B\).
2. The point \(c\) is the shift at a regular site in \(A_0\) with \(\omega_i\) bounded below.
   In particular the variation coordinates there vanish.
   The \(r+1\) primary leaf pools outside \(G\) yield an invertible matrix of masks \(m_i\) with uniformly bounded inverse on taking any one from each pool.
3. On \(A_0\) and on each strip \(A\) separately, the functions \(i\mapsto\omega_i p_i\) for \(p\) in the following deterministic space have the sup norm bounded by a constant times their normalized Euclidean norm.
   Use the span of \(1,\alpha_i,\beta_{ih}\) and their products with the entries of \(d_i,t_i\) of total extra degree at most two.
   Thus a unit sup norm has a positive fraction of values bounded below.
   The norm comparison constants are uniform for all linear combinations, even those with arbitrarily large coefficients.
   In particular a function in this space is represented by a fixed number of coordinates with norm equivalent to its sup norm, by choosing an orthonormal basis for the normalized Euclidean norm.
4. For a primary pool in the gap of \(B\), every \(p\) in the same space satisfies
   \[
        \max_{i\text{ in that pool}} |p_i|
                         \le C\max_{i\text{ in the two strips}}|\omega_i p_i|.
                                                                         \tag{11}
   \]
   The test on the left has **no** weight.
   The same inequality holds after restricting the pool to any subset.
   The local regularity used in (11) is distinct from a lower bound for \(\alpha_i\).

Here and throughout the term interval refers to the original site order.
No ordering by diagonal size is used.

<a id="probes"></a>
## Removing the probe forces before the exterior test

We need broad reserved intervals, and can keep probes on all ordinary sites.
Here is the observation about the actual forces that permits it.

Use (4) first on the full array and put the exceptions, initial omissions, \(T\) and any sparse supports in a set \(F_0\) with \(|F_0|\le\delta' n\), with \(\delta'>0\) sufficiently small.
For each of (6) and the unmasked tests by \(S'[F^{s_0}]_{ab}\), its right side on \(F_0^c\) has distance at most \(n^C\Delta_0\) to the span of the two triangular column ranges from \(F_0\), including their mask multiples.
Indeed all tested noises on \(F_0^c\) are bounded by (4).
The same holds for the unmasked tested drifts by the argument after (9).
For the other drifts use
\[
 \alpha_i(I-B_i)F(D_i\otimes I)
 = \alpha_i(I-B_i^2)
   +\alpha_i(I-B_i)F\left(N(d_i)\otimes I-\sum_jN_j\otimes U_j\right).
                                                                         \tag{12}
\]
The term \(B_i^2\) has ordinary products because the two signs cancel.
The value of \(L\) itself is bounded by an ordinary terminal value in (4), by expanding a spare copy of the selector and stripping the final noise.
Any subsequent ordinary factors can instead be used to strip that last noise.
These estimates use \(\|X_{j,\pm}\|\le n^3\) for the two scalar triangles, with probability tending to one by the second moments.

Project also off \(\mathcal E_0\) with the same mask multiples.
The remaining probe part is a sum of the independent Gaussian groups times scalar coefficients, with masks \(m_i\) in the test (6) and with constant coefficient in the other tests.
Uniformly for the sets \(F_0\) under consideration, the least stretch on the array of these scalar coefficients after this projection is bounded below by a fixed positive constant with probability tending to one.
Indeed condition on the physical sample and \(\mathcal E_0\).
Before projection each unit coefficient vector gives a Gaussian vector of trace covariance bounded below by (2), after removing \(\delta' n\) sites for small enough \(\delta'\).
Its covariance norm is \(O(1/n)\), so a projection cost \(O(\delta' n)+o(n)\) leaves a positive trace.
By the same bound on the covariance eigenvalues the probability of squared norm below half this trace is exponentially small, by applying exponential Markov to the independent exponential squares in an eigenbasis.
The upper norm has the corresponding fixed upper bound with exponentially small failure.
Use a fixed sufficiently fine net in the fixed dimension and then a union over all \(F_0\), taking \(\delta'\) small compared with the exponential rate.
The logarithmic set count divided by \(n\) tends to zero as \(\delta'\downarrow0\).
On \(F_0^c\) the original full Gaussian groups are used since \(T\subset F_0\).
No selection of a successful site set is assumed in this probability calculation.

It follows that in all the tested equations the probe part of the force has norm at most \(n^C\Delta_0\) on the whole array, including the initially exceptional sites if the probe part there is defined by the same coefficient rule.
The upper norm bound for the full masked Gaussian groups follows by the same fixed-dimensional argument.
This conclusion is simultaneous in the solution rows because all the scalar coefficients were arbitrary.
If the same Gaussian group occurs several times, collect its coefficients first.
Thus in the exterior proof we may use the forces from \(\mathcal E_0\), small errors of this size and the bounded sparse supports away from the reserved rows, with no probe in the choice of the omissions.
The choice of \(\delta'\) here and in the exterior estimates can be made before invoking the nearly full estimate (4).

<a id="known"></a>
## Readings at the central interval and at another block

Assign to each column site \(l\) a number \(v_l^*\), the maximum of a finite list of norms.
Additional entries for this maximum will be specified [after the recurrence](#additional).
All the entries are bounded by \(C\Delta_0\) on the good sites of (4).
We will control \(v_l^*\) itself on the whole ordinary set.
The following notation for a known term at \(l\) means a linear combination of readings whose size is bounded by \(C v_l^*\), with fixed finite list bounds.
It involves no inference that the values were observed in the original problem.

For each strip \(A\) and each \(l\) outside that strip include
\[
           \max_{i\in A,\,j}
             \|\omega_i q_j^{[i,l]}(i,l)\|_\infty                     \tag{13}
\]
in \(v_l^*\), with \(A_0\) used as a strip for columns outside \(G\).
Also for \(l\notin G\) include the maximum of (9) in the sign towards \(A_0\).
The sign is constant as the measuring row varies on any such strip, except for sites initially omitted from within the strip, which are always treated as old there.
For (13) use only measurements with a constant sign in the exterior tests.
On the initial exceptional sites one can keep the extra formal readings by the corresponding formula, with no assertion of a bound on them.
Whenever a nonomitted site of \(B\) is used, all strips outside \(B\) and the central readings are available.
For nonomitted sites in \(G\) all the strips outside \(G\) are available.

For \(l\in G\) the entire vectors \(X^\pm,Z^\pm\) in (7) are known.
In fact the two \(Z\)'s differ in maximum norm by at most
\[
                        C\max_h\|\tau_h\|\max_{j,\sigma}\|X_j^\sigma(l)\|_\infty ,
\]
using cancellation of two signs exactly as in [equation (10)](Yin_C_F0745_v1.md#profile-both).
Replace them in (13) by their average with this error, and use (10) to estimate the independent constant, sign and marked coefficients.
The small multiple of the unknown maximum is absorbed for large sizes.
It follows that the drift, same-block noise images and unscaled images in all the central equations are known at these sites.
Even if \(A_0\) is a proper subset of \(G\), for its exterior test we will take only the columns **outside \(G\)** as fresh.

Now fix a block \(B\) on the left of \(G\).
Use \(s_0=-\) for the sign of a column of \(B\) towards \(G\) and \(o=+\) for its opposite.
For \(B\) on the right, take \(s_0=+\), \(o=-\), reversing the order in all triangular arguments.
By evaluation at the site chosen for \(c\) in \(A_0\), \(X^{s_0}\) is known everywhere in \(B\).
So are the unscaled images (9) with this same final sign.
These conclusions hold even where \(\alpha_l\to0\) in \(B\).

<a id="regression"></a>
### Separating the unmeasured difference inside the block

Define a linear map \(T(v)\) on vectors indexed by \(L,u,v'\) of (7) by insertion of
\[
                   F(N(v)\otimes I)
\]
immediately before the last amplified block, with the auxiliary contraction.
More explicitly, for an array \(x\) on that list, the output at \(L,u,v'\) is the sum over \(b\) of the entries at \(L[F(N(v)\otimes I)]_{ub},b,v'\).
Use the fixed linear expansions on (3) there.
Then \(\|T(v)\|\le C\|v\|\).
Write \(T_i=T(t_i-c)\), reserving \(T\) without argument or index for the omitted set.
In the following equations a map on a list acts by these expansions, exactly on actual evaluations.

For fixed column \(l\in B\) and color \(j\) use the abbreviations \(X=X_j^{s_0}(l), Z_h=Z_{j,h}^{s_0}(l), Y=Y_j(l)\).
The exact direction change is
\[
     X_j^o(l)=X+2oY,\qquad
     Z_{j,h}^o(l)=Z_h+2o b_j T(\tau_h)(X-s_0Y).
\]
The second equality commutes \(R\) from \(P_j\) through the neighboring inverse block to the sign of \(\Gamma_h=N(\tau_h)R\), replacing the rest by the unweighted ordinary last noise.
Hence for either sign
\[
 \begin{split}
      q_j^\sigma(i,l)
          &= A_{ij}^\sigma X-\sum_h\beta_{ih} Z_h+C_{ij}^\sigma Y,\\
      A_{ij}^\sigma&=\alpha_i(I-{\bf1}_{\sigma=o}\,2o b_j T_i),\\
      C_{ij}^\sigma&={\bf1}_{\sigma=o}\,2o\alpha_i(I+s_0 b_j T_i).
 \end{split}                                                          \tag{14}
\]
In particular the large values of \(\beta_i/\alpha_i\) have disappeared from these maps.

On the reserved rows outside \(B\) the sign towards \(l\) is fixed by the row and this block.
Denote it by \(\sigma_i^B\).
Using precisely these rows, put
\[
   J_{Bj}=\left(\sum_i\omega_i^2\beta_i\beta_i^{\mathsf T}\right)^{-1}
                  \sum_i\omega_i^2\beta_i C_{ij}^{\sigma_i^B} .
\]
This is a column of maps indexed by \(h\) and the inverse is on the mask index alone.
It is bounded by property 1 of [the interval choice](#geometry).
For \(r=0\) omit it and the corresponding terms.
Solving (14) by this left inverse gives
\[
             Z=Z_l^{\,0}+J_{Bj}Y,\qquad
                 \|Z_l^{\,0}\|\le C v_l^* .                          \tag{15}
\]
Indeed the known terms use \(X\) and the readings weighted by \(\omega_i\).
In particular no inversion of a single small weight occurs.
On rows \(i\) of the **whole** \(B\) the remaining coefficient of \(Y\) in \(q_j^\sigma(i,l)\) is
\[
       D_{ij}^\sigma=C_{ij}^\sigma-\beta_i^{\mathsf T}J_{Bj},\qquad
       D_{ij}^o-D_{ij}^{s_0}=2o\alpha_i(I+s_0 b_jT_i).                 \tag{16}
\]
The site drift \(D_i\) of (1) is distinct from these coefficient maps with a color and sign.
At fixed \(i,j\), for **every** vector \(z\) in the finite coordinate space,
\[
                   \alpha_i\|z\|\le C\max_{\sigma}\|D_{ij}^\sigma z\| . \tag{17}
\]
This follows from the second identity and \(\sup_i\|T_i\|\to0\).
One need not divide by \(\alpha_i\).

The drift in the masked test (6) at \(i\in B\) is a known term at \(i\) plus
\[
                              \sum_j H_{ij}Y_j(i)
\]
for bounded matrices \(H_{ij}\) satisfying
\[
        \|H_{ij}z\|\le C\max_{\sigma}\|D_{ij}^\sigma z\|               \tag{18}
\]
on the same vector space.
To verify this identity use (12).
The second term there uses the arithmetic average of the two \(q\)'s in (14), by the normalized sum for \(N_j\).
Hence its \(Y_j\) coefficients after (15) have (18).
In the first term of (12) the entries \(\phi_i(L)\) are combinations of \(X_j^{s_0}(i),Y_j(i)\), by retaining a spare selector when stripping the last ordinary letter.
The same is true with two ordinary generators on the right of \(L\) in the \(B_i^2\) term.
All these terms carry the factor \(\alpha_i\), and (17) proves the bound.
Every entry of \(H_{ij},D_{ij}^\sigma\) as a function of \(i\in B\) is in the deterministic space of property 3 of the interval choice.
Indeed the other coefficients in (12) are constant, linear in \(d_i\) or quadratic in \(t_i-c\).
In (14) the variable part is a mask times a linear or constant term.

On a strip \(A\subset B\) solve these same equations on the full array and collect all the terms internal to \(A\) that have not yet been bounded by known terms.
They are exactly
\[
      \sum_j\left(H_{ij}Y_j(i)
        +\sum_{\sigma=\pm} a_j^\sigma D_{ij}^\sigma
                   (X_{j,A,A}^{\sigma}Y_j)_i\right),\qquad i\in A .     \tag{19}
\]
Here \(X_{j,A,A}^{\sigma}\) is the strict scalar triangle in order \(\sigma\), acting on site arrays.
The remaining exterior terms are the direct profiles in (13), before weighting, times the edge and \(a_j^{[i,l]}\).
In this description known terms may include arbitrary components at omitted or as yet unrecovered sites in \(A\).
Their precise old spaces will be given below.
Formula (19) also works on all of \(B\) with both triangles taken on \(B\), keeping just the columns outside \(B\) as exterior.
That use of the formula will be deterministic.

<a id="difference"></a>
## The equation at a column carrying a phase difference

We now eliminate the values \(Y_j\) in (19) without using their sizes.
Use the direction \(s_0\) for the substitution and abbreviate \(F^{s_0}_{aa}=F_*\), \(a=a(s_0)\), and \(U_k^{s_0}\) for its auxiliary noise matrices.
For a word \(w\) on the colors, take
\[
        W_w=(F_* N_{w_1}^o)\cdots(F_* N_{w_d}^o),
        \qquad Y_{j,w}(l)=
              \big(\phi_l(L[\Omega_j]_{uv} W_w)\big)_{L,u,v}.
\]
Thus \(Y_{j,\varnothing}=Y_j\).
Use the finite set of words \(\mathcal W\) with pairwise distinct letters, including the empty word.
For \(w\in\mathcal W\) write
\[
        Q_{j,w,k}^\sigma(l)
             =\big(\phi_l(L[\Omega_j]_{uv} W_w F_* N_k^\sigma)\big)_{L,u,v}.
                                                                         \tag{20}
\]
The entries for \(s_0\) are among the unscaled readings in \(B\).
The notation \(Q_{j,w,k}^\sigma\) in this proof refers to the displayed vectors, with no use of a denominator inverse.

Take \(S'=L[\Omega_j]_{uv}W_w\) in a physical equation on \(A\).
Exactly,
\[
 \begin{split}
   \phi_l(S')={}&\psi_l(S' F_*)+
    \sum_{k,b}(U_k^{s_0})_{ba}\phi_l(S'F^{s_0}_{ab}N_k^{s_0})
      -\sum_{k,p\ne l}X_{k,lp}\phi_p(S'F_*N_k^{[l,p]})\\
    &-\phi_l\big(S'F_*(N(d_l)+N(t_l-c)R)\big).                       \tag{21}
 \end{split}
\]
There are no site weights on this equation.
For its last term use the identities
\[
 \begin{split}
  \phi_l(S'F_*N_k R)
   &=\frac{b_j}{a_k^{s_0}}\phi_l(L[K_j]_{uv}W_w F_* N_k^{s_0})
                                  -s_0 b_k\phi_l(S'F_*N_k),\\
   N_k&=\tfrac12\left(N_k^o/a_k^o+N_k^{s_0}/a_k^{s_0}\right).
 \end{split}                                                          \tag{22}
\]
For the first one use \(S'=b_j L[K_j]_{uv}W_w R\) and expand the normalized \(s_0\) noise on its right.
This is the point at which the additional orientation sign in the drift is canceled.
The first term on the right in (22) is known at \(l\), since the extra factors before \(F_* N_k^{s_0}\) belong to (3) with bounded expressions.
The remaining term uses the same prefix containing \(\Omega_j\).
The only other unknown of that kind at the same site is the one from \(N(d_l)\), and both have small coefficients.
There is never a division by \(b_k\).

Inside \(A\) retain the terms of (21) with final sign \(s_0\) among the known terms, including the same-site terms with the auxiliary matrices.
For the other sign, if \(k\) has already appeared in \(w\), use the [two-occurrence identity](Yin_C_F0726_v1.md#most) to replace the last occurrence in both terms by direction \(s_0\).
One of these terms also changes the earlier occurrence.
The prefix through \(\Omega_j\) is untouched, and the changed intervening word is allowed in (8).
Thus these terms are known by (9) too.
We count repetitions only in \(w\) and the newly appended letter, irrespective of the color \(j\) of the initial difference.
For a column outside \(A\) keep the image (20) for its incoming sign without any such change.

Let \(U_k=X_{k,A,A}^o\) and let \(E_A\) consist of all sites strictly outside the interval of the strip.
The initially removed sites within the strip may be treated as arbitrary old columns in (21).
For \(w\in\mathcal W\) we have obtained
\[
 \begin{split}
    Y_{j,w}|_A={}& G_{j,w}
          -\sum_{k,\,p\in E_A}
               X_{k,A,p}\, Q_{j,w,k}^{\sigma(p)}(p)\\
       &+\sum_{k\notin w}(-U_k+\mathcal D_k)\,Y_{j,wk}|_A .           \tag{23}
 \end{split}
\]
Here \(\sigma(p)\) is the sign towards that strip, the product of a scalar column and a vector is taken row by row, and \(\mathcal D_k\) is a scalar diagonal with entries
\[
                 \frac{s_0 b_k(t_l-c)_k-d_{lk}}{2a_k^o}.
\]
In particular each is a bounded linear combination of prescribed diagonal multipliers tending uniformly to zero.
The source \(G_{j,w}\) uses only the forces in (21), the known same-site terms, scalar triangles on the known unscaled terms and the indicated old columns.
All known terms are obtained by applying the fixed expansions, including (22).
When a row need not satisfy the equation, an arbitrary error on that row can also be included.
The sign convention in (23) is the one for the physical equation (1).
The depth of the recurrence is at most \(g\) internal steps, since a further step always adds a distinct color.
The same formula applies on \(B\) with \(E_A\) replaced by \(B^c\), incorporating all its sites and arbitrary errors at omissions as appropriate.

<a id="additional"></a>
### Additional readings and the exterior maps

For every noncentral strip \(A\subset B\) and every \(p\in E_A\), complete the maximum defining \(v_p^*\) by including, for all \(j,w,k\),
\[
           \max_{i\in A,\,\sigma=\pm}
               \|\omega_i D_{ij}^\sigma Q_{j,w,k}^{\sigma(p)}(p)\|_\infty .
                                                                         \tag{24}
\]
Use no such term from the strip containing the column itself.
In particular the \(Q^o\) vectors on an extreme side need not be bounded without these coefficient maps.
Formula (18) gives the same estimate with \(H_{ij}\) in place of \(D_{ij}^\sigma\).
All entries in this maximum are uniformly bounded by (4) on its good sites, by the list expansions and the bounded coefficients.
The maximum is now fixed, using all the indicated lists.
In particular it includes the whole bank needed in (14)–(23).

In the masked equations (6) on a noncentral strip multiply the output rows by \(\omega_i\).
After substitution of (23) in (19), the exterior part for each \(p,k\) is a column of the following scalar operators applied to \(X_{k,A,p}\).
The list is written for all root equations indexed by \(L,u,v\) simultaneously, using \(\operatorname{diag}(b)\) for multiplication of a scalar input by a vector-valued row profile \(b\).
Put \(U_w=U_{w_1}\cdots U_{w_d}\), with empty product the identity.
Use
\[
 \begin{array}{ll}
   r(i)=\omega_i a_k^{\sigma(p)}q_k^{\sigma(p)}(i,p),\\
   h_{jw}(i)=(-1)^{|w|+1}\omega_i H_{ij} Q_{j,w,k}^{\sigma(p)}(p),\\
   d_{j\sigma w}(i)=(-1)^{|w|+1}\omega_i a_j^\sigma
                              D_{ij}^\sigma Q_{j,w,k}^{\sigma(p)}(p).
 \end{array}
\]
These local letters \(r,h,d\) denote only the exterior coefficient profiles.
All are in the weighted space of property 3.
By (18) they obey
\[
                  \|h_{jw}\|_\infty
                                  \le C\max_\sigma\|d_{j\sigma w}\|_\infty.
                                                                         \tag{25}
\]
The leading map is
\[
 \operatorname{diag}(r)
      +\sum_{j,w}\operatorname{diag}(h_{jw}) U_w
      +\sum_{j,\sigma,w}\operatorname{diag}(d_{j\sigma w})
                                      X_{j,A,A}^\sigma U_w .           \tag{26}
\]
For the exact map replace \(U_w\) throughout by the product of \(U_{w_t}-\mathcal D_{w_t}\) in the same order.
Indeed (23) has a single route to each exterior word \(w\), and the row factor in (19) stays at the first position.
There is no weight on the intermediate rows of a path.
The extra diagonal multipliers may be expanded in their fixed scalar lists, absorbing the remaining bounded coefficients into copies of the profile vectors.
Thus every additional profile for the error terms is bounded by a fixed multiple of the maximum of all \(r,d\).
This interpretation uses actual columns in (1), including those that will be omitted.
An independent choice of unrelated coefficients in each copy for omitted columns could break this bound.

<a id="rank"></a>
## Applying the rank estimate for weighted triangles

Use the Euclidean norms in the normalized orthonormal coordinates of the weighted profiles in property 3.
They are equivalent to the above sup norms with constants fixed at this stage.
The number of coordinates is bounded independently of the size.
Write \(v\) for the full exterior coefficient vector of (26), including the scalar copies for the exact expansion.
Use the seminorm
\[
           |v|_*^2=\|r\|^2+\sum_{j,\sigma,w}\|d_{j\sigma w}\|^2 .
\]
Keep (25) in these coordinates, allowing an enlarged fixed constant, and require the norm of the extra coefficients to be at most a fixed multiple of \(|v|_*\).
For the central test take just the direct masked profiles and unscaled images in a single vector.
Multiply **both** row equations at this last step by \(\omega_i\) and use the same weighted profile space for all coordinates.
The constant images in (9) are thereby multiplied by \(\omega_i\) alone, so their unweighted norms are still controlled using the site chosen for \(c\).
There is just the diagonal multiplier in its exterior map.
Write \(\mathcal P_A(v)\) for these exact rectangular maps from a scalar column on the strip to the stack of output columns there.
On \(A_0\) the exterior columns are only the sites outside \(G\).
In this notation \(v_l^*\) is equivalent to the maximum over available tests and colors of \(|v|_*\) for column \(l\).

Use the [weighted triangle test](Yin_C_F0748_v1.md#statement) with the fixed spaces of property 3.
All conditions on the extra terms hold by the last calculation after (26).
The scalar operators in those terms use only the independent diagonal data and the two triangles on the strip, with a uniformly vanishing prescribed diagonal in each extra term.
In particular no level-dependent coefficient is required in any of the prescribed scalar operators.
For any support \(F_0\) the expression to be measured is
\[
           \sum_{k=1}^g\sum_{p\in F_0\cap E_A}
                        \mathcal P_A(v_{kp}) X_{k,A,p}+d',
                         \qquad d'\in\mathcal D_{A,F_0}.              \tag{27}
\]

<a id="old"></a>
## One omitted set and the iteration

Here are precise choices of spaces and support sizes in (27).
As in [the common omission construction](Yin_C_F0726_v1.md#omission), first fix all the strips, normalizations and bounds at a stage.
Let \(N_*\) be the total number of strip tests including the central ones across the fixed finite number of preparations.
Take \(K_*=\max(4,2N_*)\).
Put \(m=\lfloor\theta n\rfloor\) with \(\theta>0\) sufficiently small.
Use the weighted triangle test with \(K=K_*\) and supports of size at most \((K_*+2)m\).

On \(A_0\) include in \(\mathcal D_{A_0,F_0}\) the copies of \(\mathcal E_0\), the coordinate space on \(F_0\cap A_0\), and the ranges of the two triangular matrices from \(F_0\cap G\) into \(A_0\), all restricted to those rows with the masks, weights and constant multipliers used in the test.
In fact the whole set of records between \(A_0\) and \(G\) is old for the central test.
On another strip \(A\) let \(I_A\) be the whole interval forming it, including any holes in the initial omissions.
Start with
\[
  \mathcal E_0|_A,\qquad
  \mathbb C^{F_0\cap A},\qquad
  X_{j,A,I_A\setminus A}^{\pm}\mathbb C^{I_A\setminus A}.
\]
Include their images by all products of the scalar triangles on \(A\) and the deterministic diagonal multipliers in (12)–(26) of the required bounded lengths, including the identity.
Use the finite scalar lists separately, taking both triangles, all the displayed monomials, and \(\omega_i\).
For instance length \(10(g+3)\) more than suffices on taking each displayed monomial or its weighted version as one factor.
These spaces and their coordinate copies in the stack are nested in \(F_0\).
Their dimensions are \(O(|F_0|)+o(n)\).
All operations use only the independent auxiliary data and records incident to the reserved rows.
No range for the exterior columns of \(T\) needs to be added to these spaces.
Their inputs to the strip are taken in (27) with the other exterior coefficients.

To verify these choices, consider a current set \(R_0\subset O\) of unrecovered sites, with \(F_0=T\cup R_0\) and \(T\) including the initial omissions.
Suppose \(v_l^*\le b\) on \(O\setminus R_0\).
For the central equations all known drift terms and all known interior terms from \(G\) are bounded on the good inputs by the argument after (13) and the polynomial norm bound on the triangles.
Every use of an uncontrolled term from \(F_0\cap G\) is in the indicated old space.
Exterior terms outside \(F_0\) use the weighted profiles and unscaled images in \(v_l^*\).
For the other strips the known term from (15) at a site \(l\in A\setminus F_0\) has norm at most \(Cb\).
It occurs in the internal noises with the bounded mask weights at the receiving row, and in the same-site drift.
On \(F_0\cap A\) this known term can be taken as an arbitrary input on those sites.
This is legitimate even though (15) used the readings on the other strips.
No numerical value of a reading is required to define the old space.
In (23) the known terms use only \(X^{s_0}\) and (9) in direction \(s_0\), again bounded by \(Cb\) off \(F_0\).
Their unbounded parts are arbitrary on \(F_0\cap A\).
Each application of (23) propagates these terms by one triangle or by a known diagonal multiplier.
The forces in these equations and the masked equations are covered by the old space and the small probe estimate, because the sparse sites are outside \(\mathcal A\).
The initial rows where an equation may fail are paid for by their coordinates.
This proves the assertion about all the old terms including those at the end of each substitution.

For the other exterior columns \(p\notin F_0\), the bounds on (13), (24) and (25) mean that the sum of their contributions has norm at most \(n^C b\).
For this use of (26), bound each weighted profile belonging to each such column before applying the word matrices.
This only uses maxima over \(O(n)\) columns, a fixed number of terms per column and polynomial norms of the scalar triangles.
There is no unweighted upper bound assumed for the separate factors in the profiles.
Thus in every test the exterior coefficients on \(F_0\) with an old vector in the indicated space give norm in (27) at most
\[
                              n^C(b+\Delta_0).                        \tag{28}
\]
For these actual coefficients all the relative bounds, in particular (25), hold also on previously omitted columns.
This is where using the same actual full columns matters.

<a id="small"></a>
### A sublinear omission with a fixed recovery fraction

We need the size of \(T\) to be sublinear while the initial missed fraction in (4) can be kept fixed.
Here are the quantifiers for this application of [the combined test](Yin_C_F0748_v1.md#omission).
For the fixed number of preparations and tests, first fix all the coefficient bounds, including the enlargement in the Gaussian combination.
The enlargement uses only the individual comparison constants and the dimensions.
Take \(\theta\) sufficiently small that in [the interpolation for (4) of that test](Yin_C_F0748_v1.md#interpolation) the parameters of all terms on \((K_*+2)m\) sites and of the old spaces together cost less than half the linear singular count there.
This choice does not involve the positive fraction required to have a large coefficient.
Indeed the rank bound uses one vector normalized to unit seminorm under the fixed enlarged coefficient bounds.
The interpolation degree and maximum fresh fraction can be fixed from the rank gap and the fixed support menu costs, using [the ordering of parameters for the two counts](Yin_C_F0726_v1.md#interpolation).
For any smaller **fixed** positive fraction of designated sites and any fixed positive lower threshold, choose the actual number of fresh columns below that fraction as well as below the maximum, still proportional to \(n\).
The resulting two counts can use a smaller fixed fraction.
The constant multiplying the threshold in the second count only changes how large \(n\) must be.

Given any fixed \(0<\theta'<\theta\), stop the accumulation at the first crossing of \(\lfloor\theta'n\rfloor\) added sites, still testing violations with \(1\le l\le m\), \(l\le |R_0|\le K_* l\).
Their final union including the initial omissions still has size at most \((K_*+2)m\).
The orders for one test sum to at least \(\lfloor\theta'n\rfloor/(K_*N_*)\).
Normalize to order statistic one and combine as in the cited proof.
The expected squared norm of the combined output is at most \((K_*+2)m e^{-140h_n}\) and at least a constant times \(\theta'n\) distinct columns can be kept above a fixed positive threshold with the enlarged bounds and output norm at most \(e^{-60h_n}\).
This contradicts the preceding interpolation estimate at that fixed fraction.
Thus with probability tending to one the simultaneous lower bound (3) of the weighted test, with factor \(e^{-70h_n}\), holds for some \(T\) with fewer than \(\lfloor\theta'n\rfloor\) additions.
Take the first admissible set in deterministic order and then let \(\theta'\) tend to zero on a sufficiently slow sequence, using the initial omissions alone on failure.
This gives a deterministic sublinear upper schedule for \(T\) while retaining the fixed \(m\).

All spaces used to choose \(T\) are specified by the independent data and records incident to the reserved rows.
No dependence on the probes or the level is used.
The fixed scalar lists allow the channel coefficients to change on their regular compacts, including the coefficients in the extra terms.
The omitted columns in the physical tests are covered by the same admissibility inequalities as all the others.

### Recovering all ordinary sites

Take the exceptions of (4) in \(O\) as the initial \(R_0\), with \(\delta<\theta/2\).
For nonempty \(R_0\) use \(l=\lceil |R_0|/(2N_*)\rceil\).
The support requirement holds, and (28) and the simultaneous omission property bound the relevant coefficient norms on this support except at most \(l-1\) sites per test.
The union contains fewer than \(|R_0|/2\) sites.
At each other site of \(R_0\) this bounds the whole maximum \(v_l^*\), with the site index in that notation distinct from the chosen order.
Indeed its entries come from precisely the tests where that site is exterior, and the coordinate norms used there are equivalent to the required profile sup norms.
The new bound on the good inputs is at most \(n^C e^{70h_n}(b+\Delta_0)\), with increased constant.
Iterate at most \(O(\log n)\) times.
This proves
\[
                  \max_{l\in O} v_l^*
                             \le e^{C(\log n)^{5/2}}\Delta .            \tag{29}
\]
The case of zero error follows from the same homogeneous inequalities.
There is no estimate on the omitted values.

At the fixed stage use the \(\theta\) just chosen, and take \(\delta\) in (4) below \(\theta/2\) and sufficiently small for the projection on the probes.
The fraction \(\xi\) in the hypothesis for (4) can now be fixed independently of \(\theta'\).
The tests in (4) are made on full columns.
Prescribe every possible set on which to zero the probes and include the actual restricted lists directly as independent translations for each such choice.
There are at most exponentially many choices.
The number of probe columns remains fixed.
For the nearly full observations one loses at most \(|T|\) additional sites, so it suffices to take \(\xi\) less than half the available fraction in the two-sign estimate.
For an initial observation with prediction, use the first transfer with a sufficiently small fixed missed fraction for (4).
The change of selector in the two-sign test is allowed because its list estimate reads every indicated positive prefix with bounded expression, and the transported physical equations have the same support and translation conditions.
Explicitly, (4) here uses the unmarked and phase terms in the first two systems, a single marker before a positive word in the third and the affine terminal coefficients for a marker just before the terminal block, as in [the conversion from the three systems](Yin_C_F0745_v1.md#profile-both).
Formula (4) of the selector construction is positive with the same bounded expansion property.
More directly the new \(e\) has an expression in \(\mathscr R e_0(c)\mathscr R\) with the original selector \(e_0(c)\), by that formula.
Pulling back through the fixed similarity thus puts (3) and its terminal tests in the original lists with bounded expressions.
One may insert a spare selector to provide a positive suffix.
These choices involve no shrinkage of the observation fraction as the omission schedule tends to zero.

<a id="active"></a>
## Active products from the readings

Expand a final \(e\) by [the repeated terminal construction](Yin_C_F0746_v1.md#selector).
Keep a preceding copy by idempotence.
For every resulting summand the last noise has occurred earlier in that copy, and both occurrences are after a retained selector.
At any receiving row the two-occurrence relation therefore reads the terminal product with **either** final sign using the observed sign at that row.
For opposite signs one exchanges them.
For equal signs the relation replaces the product by a bounded combination with the opposite terminal sign.
The intervening matrices commute with all the scalar phase multipliers on the two orientations.
In particular this is true also after the insertion of \(\Lambda_h\) immediately before the terminal block, with the same coefficients for the whole sum over its internal auxiliary index.
Thus the measured bank of \(q\)'s gives the **same** weighted affine combination for the prescribed terminal sign on every such row, by making the replacement before reading the bank.
Earlier changes keep a prefix in (3).
The full moment of \(\omega_i m_i\) on the other reserved blocks separates its constant and variation coefficients.
It works for \(l\in G\) by property 1, for \(l\in B\) by excluding that whole block, and elsewhere by using all the reserved blocks.
This gives (5) at all ordinary sites.

For the first probe observation, take the moving selector \(e_s\) with the repeated terminal construction also at the site value \(s\) selected in [the first transfer](Yin_C_F0744_v1.md#first).
The same construction and the two-occurrence identity give the nearly full observation directly for the rows \(\rho_a e_s\), using a sufficiently short initial source interval.
The final letter has an earlier occurrence in every term.
The remaining right factors \(e A'\) in the intended application have a bounded expression in (3) ending in \(e\), where \(A'\) is any bounded action of the active input corner with the ordered noises and the \(\Gamma_h\)'s at \(c\).
Indeed two additional signs cancel and a single remaining marker is before the final selector.
This proves the asserted recovery of \(e_s e A'\) including a common \(s\) for the finite list.
It uses only the one probe tuple on which the initial observation is made.
When the conditional multilinear test of [the derivative argument](Yin_C_F0720_v1.md#probe) is applied, this gives the estimate directly at that tuple.
The insertion lists, candidate site values \(s\), and the ordinary sites can be specified before the probes.
No assertion about a uniform sparse operator minor is needed here.

<a id="identity"></a>
## The sparse forces

For the identity test use no probes.
Take disjoint bounded supports for the scalar drives \(a_h\), one per primary axis.
They lie among the eligible primary leaves in the \(r+1\) noncentral pools and the additional central pool.
On each axis include at least one full tuple of the \(r+1\) sites and one central site, with weights of absolute value at least \(n^{-C}\) there.
All weights are polynomially bounded above.
For example one can take the [scalar weights on both orientations of the common-phase changes](Yin_C_F0722_v1.md#prescription) on groups of positions, performing one exchange per pool in each position.
With columns indexed by \(h,u\), the forces are
\[
                            f^{h,u}=e_u\otimes a_h
                                        \pmod{\mathcal E_0^{\,d'}}
\]
on the required sites, with \(d'\) the full doubled physical channel dimension.
In this section assume no arbitrary additional sparse forces on these pools.
The symbol \(e_u\) here denotes a coordinate vector.
A projection condition used below is made on the union of the bounded supports in each pool.

First control on the central pool the actual unscaled terminal forces
\[
                        \psi_i(S' [F^{s_0}]_{ab})                     \tag{30}
\]
for all tests used in (21).
For \(i\) in the central pool, every noise term coming from an ordinary column outside \(G\) has its direction to \(A_0\).
These (9) are bounded by (29).
Inside \(G\) the full \(X^\pm,Z^\pm\) are bounded on ordinary columns by (10), (13) and (29).
Thus all remaining ordinary noises and the drift of the unscaled equations are bounded with a polynomial loss.
The omitted columns contribute only the triangular ranges from \(T\).
The supported term of (30) therefore has norm at most \(e^{C(\log n)^{5/2}}\Delta\) modulo the restriction of \(\mathcal E_0\) and these ranges to the central pool in \(O\).
Exclude high projection sites so that the norm of projection on the support into this space is at most \(1/2\).
Then the supported term itself is bounded by twice that amount.
Each axis has a central site with the specified lower bound and no other drive there.
It follows for every used \(S'\) and inverse block that
\[
    \left|\sum_u\rho_{h,u} S' [F^{s_0}]_{ab} e_u\right|
                                  \le e^{C'(\log n)^{5/2}}\Delta       \tag{31}
\]
on each axis.
Consequently the sparse part of the unmasked forces in (21) is controlled on **all** the primary pools.
Here the same solutions and rows are used on all the sites.
This extra central test avoids any assumption about the size of the hidden difference on a sparse source.

### Equations on an entire block

Take one of the \(r+1\) other pools, in the gap of \(B\).
Use (19) and (23) on all of \(B\), keeping only \(p\notin B\) as exterior columns.
The regression in (15) is identical on the two strips and the gap, since it used only other blocks.
For \(l\in B\cap O\) the known terms use \(X^{s_0}(l)\), the unscaled images in this same direction and the readings on the other blocks, all bounded by (29).
The full-array unscaled equations may be used on \(B\) by (31), with the other force terms still in \(\mathcal E_0\).
Any failures on the omissions in \(B\) can be carried as arbitrary coordinate errors and arbitrary inputs on those sites.

For an ordinary exterior column \(p\notin B\), its sign to the two strips and to every site of the pool is the same.
For every row profile \(a_k^{\sigma(p)} q_k^{\sigma(p)}(i,p)\) and each
\[
             D_{ij}^\sigma Q_{j,w,k}^{\sigma(p)}(p),\qquad
             H_{ij} Q_{j,w,k}^{\sigma(p)}(p)
\]
the weighted values on the two strips are bounded by (29), (24) and (18).
These are functions in the space of (11) before applying \(\omega_i\).
Thus the **unweighted** values on the pool are bounded by the same estimate up to a constant.
In (26) and the additional terms from (23), these are exactly the profiles needed at the initial row.
No value of any profile at an intermediate vertex of a path is needed in this estimate.
The intervening scalar words on \(B\) have polynomial norm, and so do the columns to each such \(p\).
It follows by summing their contributions that the total from the ordinary exterior is bounded by \(e^{C(\log n)^{5/2}}\Delta\) on the pool.

For the other terms include in the translation space the coordinate copies of
\[
                  \mathcal E_0|_B,\qquad
                   \mathbb C^{T\cap B},\qquad
              X_{j,B,T\setminus B}^{\pm}\mathbb C^{T\setminus B}
\]
and their images by the bounded length scalar products of diagonals and triangles on \(B\) used in [the old-space calculation](#old).
Take the restriction of their sum to the eligible pool in \(O\).
This space accounts for all omitted inputs, errors at omitted rows, arbitrary independent forces and propagation of all those terms by (23).
For instance an exterior coefficient vector at \(p\in T\setminus B\) multiplying the column into \(B\) uses only scalar monomials at the initial row after propagation, so no bound on that vector is involved.
The sparse part of (21) has already been estimated, including at the support of the same axis being tested.
This proves the bound for (6) modulo the displayed enlarged space on each noncentral pool, even when the ordinary mask coordinate becomes arbitrarily small there.

The dimension of each enlarged space is \(o(n)\) on the slow schedules.
Use the projection condition also on the supports in these pools.
If \(D_S\) is the common fixed upper bound on the number of sites in the support, it suffices to discard all coordinates where the squared norm of the projection of that coordinate unit vector is above \(1/(4D_S)\).
The number discarded is \(o(n)\) by the trace identity for the projection.
Cauchy–Schwarz gives the stated \(1/2\) condition on every remaining allowed support.
The supported term of (6) is then bounded as for (30).
On a tuple of the axis divide by its scalar weights.
For fixed \(L,u,v\) in (6) the \(r+1\) resulting values have coefficient rows \(m_i\) acting on the common constant term and its \(r\) signed coefficients.
The inverse in property 2 gives
\[
         \max_h\left|\sum_b\rho_{h,b} L F_{uv}e_b\right|
                               \le e^{C(\log n)^{5/2}}\Delta ,
                              \qquad L\in\mathscr U .                 \tag{32}
\]
It also bounds the corresponding marked coefficient row values with the contraction \([\Lambda_h F]_{uv}\), using a separate index for the marker.
The proof gives (6) and (32) from the nearly full observations in (4), with no preceding change of row.
In particular it allows every such \(L\) ending in the active selector.
To use the estimates on a different observation one needs to keep the corresponding left prefix in the tested products, as in (5).

<a id="compatibility"></a>
## Which information the selection uses

For the primary pools the extra spaces for testing the projections are available before all permitted changes.
Use the [simultaneous choice of intervals](Yin_C_F0749_v1.md#compatibility), retaining the larger preliminary gaps for the projection estimates.
First expose records incident to the reserved rows and the independent information for \(\mathcal E_0\).
For a border with sample-dependent width include all columns up to its deterministic upper schedule.
Choose \(T\) before exposing any additional pairs.
The records meeting \(T\) can be exposed next, discarding changes incident to \(T\).
The full records within the larger blocks carrying the preliminary primary pools can also be exposed.
They contain no changing pair.
The spaces in the projection tests for (30) and (32) are therefore fixed without exposing any remaining mark or using the probes.
The deletion by projection trace costs \(o(n)\) sites out of each pool of fixed positive fraction.
No comparable lower bound on \(\alpha_i\) is needed on the noncentral primary pools.

Use (32) with \(L=e\) for the asserted identity-drive estimate.
The constant multiplying \((\log n)^{5/2}\) can depend on the fixed stage, including the observation fractions.
The estimate and (5) use the same common ordinary sites, with full physical columns before restriction.
One can apply the probability assertions at each fixed stage, then pass to a sufficiently slow sequence of stages.
Neither (5) nor (32) estimates the two unmasked terminal values at every column of the example above.

## Current assessment

[Selected decision](#decision-active-recovery-reviewed)

## Assessment history

### Decision active-recovery-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:35 |
| status | open |
| reason | The proposed estimate uses regression on the other intervals and a finite recursion on the hidden phase difference, with separate tests for the actual sparse forces. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Active and terminal recovery](#statement) | Both tests at one regular point with a level-independent sublinear omission, arbitrary diagonal order and all strict flags. |
| support | [Inputs and estimates](#inputs) | Equations on full columns, sparse and Gaussian forces, bounds (5) and (6). |
| argument | [Coordinates](#argument) | Directed images and the unscaled tests. |
| argument | [Probes](#probes) | Projection off sparse inputs and independent forces. |
| argument | [Regression](#regression) | The remaining intra-block difference and the two weighted coefficients. |
| argument | [Recursion](#difference) | Cancellation of the orientation signs and finite elimination before testing the exterior. |
| argument | [Exterior operators](#additional) | Weighted tests of the direct terms and the two possible initial directions. |
| argument | [Old terms](#old) | Nested spaces on the actual omitted inputs. |
| argument | [Sublinear choice](#small) | Decreasing the omission fraction at a fixed initial tolerance and recovering the remaining sites. |
| argument | [Active actions](#active) | Using a repeated terminal color to keep the desired sign. |
| argument | [Identity sources](#identity) | Central unscaled forces, whole-block equations, projection and tuple interpolation. |
| argument | [Information for the cuts](#compatibility) | Earlier choices remain fixed under every permitted change. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The fixed realization on singular samples. |
| dependency | [two-sign estimate (8)](Yin_C_F0745_v1.md#statement) | Both ordered terminal signs on almost all sites with exceptional sets depending on the solution. |
| dependency | [physical example (11)](Yin_C_F0745_v1.md#bad-profile) | Scope of the single-column obstruction. |
| dependency | [model and notation of the varying diagonal calculation](Yin_C_F0744_v1.md#statement) | Conditional arrays, diagonal changes, sign convention and full equations. |
| dependency | [diagonal subsequence reduction](Yin_C_F0722_v1.md#diagonal) | Removing the initial large shifts only for testing. |
| dependency | [two preparations in the original site order](Yin_C_F0749_v1.md#statement) | Common reference and disjoint positions at the specified two scales. |
| dependency | [the ordered substitutions](Yin_C_F0726_v1.md#application) | Invertible substitutions with either order and finite lists of blocks. |
| dependency | [actual Gaussian borders](Yin_C_F0722_v1.md#sites) | Independent border lists and the corresponding sublinear schedules. |
| dependency | [the repeated terminal construction](Yin_C_F0746_v1.md#selector) | A last repeated color in each term and transport of selectors. |
| dependency | [the product norms](Yin_C_F0695_v1.md#lists) | Finite words and uniform bounds on the coefficients in the generating lists. |
| dependency | [the first transfer](Yin_C_F0744_v1.md#first) | Observation of the ordered prefixes at the chosen shift. |
| dependency | [prescribed incident-record prediction menu](Yin_C_F0716_v1.md#menus) | Allowed predicted spaces after revealing a prescribed set of incident records. |
| dependency | [on the actual identity drives required for the prescription](Yin_C_F0747_v1.md#statement) | Exact estimate needed before applying the response argument. |
| dependency | [the four simultaneous properties](Yin_C_F0749_v1.md#geometry) | Strip weights, the central step and unweighted readings on primary gaps. |
| dependency | [the conversion from the three systems](Yin_C_F0745_v1.md#profile-both) | Conversion back to bounded products and cancellation of the two signs. |
| dependency | [two-occurrence identity](Yin_C_F0726_v1.md#most) | A prescribed final order when the same color already occurs earlier. |
| dependency | [weighted triangle test](Yin_C_F0748_v1.md#statement) | Rank and uniform interpolation for weighted operators with one possible reversal. |
| dependency | [the common omission construction](Yin_C_F0726_v1.md#omission) | Accumulation of supports and the iterative use of the order statistics. |
| dependency | [the combined test](Yin_C_F0748_v1.md#omission) | Combining violations with fixed enlarged bounds. |
| dependency | [the interpolation for (4) of that test](Yin_C_F0748_v1.md#interpolation) | Rank cost at fixed support allowance and smaller fixed designated fractions. |
| dependency | [the ordering of parameters for the two counts](Yin_C_F0726_v1.md#interpolation) | The fresh size and the uniform interpolation bound. |
| dependency | [the derivative argument](Yin_C_F0720_v1.md#probe) | Use on a single Gaussian tuple only. |
| dependency | [scalar weights on both orientations of the common-phase changes](Yin_C_F0722_v1.md#prescription) | The common scalar in the two orientations and the form of the drives. |
| dependency | [simultaneous choice of intervals](Yin_C_F0749_v1.md#compatibility) | The protected pool sizes and the common shift. |

### Decision active-recovery-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:45 |
| status | proved |
| reason | The independent review verifies the full-column regression and phase elimination, the sublinear omission at a fixed recovery fraction, the single probe tuple and the actual sparse drives. Estimate (32) at the active selector gives the required identity-drive hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Active and terminal recovery](#statement) | Both tests at one regular point with a level-independent sublinear omission, arbitrary diagonal order and all strict flags. |
| support | [Inputs and estimates](#inputs) | Equations on full columns, sparse and Gaussian forces, bounds (5) and (6). |
| argument | [Coordinates](#argument) | Directed images and the unscaled tests. |
| argument | [Probes](#probes) | Projection off sparse inputs and independent forces. |
| argument | [Regression](#regression) | The remaining intra-block difference and the two weighted coefficients. |
| argument | [Recursion](#difference) | Cancellation of the orientation signs and finite elimination before testing the exterior. |
| argument | [Exterior operators](#additional) | Weighted tests of the direct terms and the two possible initial directions. |
| argument | [Old terms](#old) | Nested spaces on the actual omitted inputs. |
| argument | [Sublinear choice](#small) | Decreasing the omission fraction at a fixed initial tolerance and recovering the remaining sites. |
| argument | [Active actions](#active) | Using a repeated terminal color to keep the desired sign. |
| argument | [Identity sources](#identity) | Central unscaled forces, whole-block equations, projection and tuple interpolation. |
| argument | [Information for the cuts](#compatibility) | Earlier choices remain fixed under every permitted change. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The fixed realization on singular samples. |
| dependency | [two-sign estimate (8)](Yin_C_F0745_v1.md#statement) | Both ordered terminal signs on almost all sites with exceptional sets depending on the solution. |
| dependency | [physical example (11)](Yin_C_F0745_v1.md#bad-profile) | Scope of the single-column obstruction. |
| dependency | [model and notation of the varying diagonal calculation](Yin_C_F0744_v1.md#statement) | Conditional arrays, diagonal changes, sign convention and full equations. |
| dependency | [diagonal subsequence reduction](Yin_C_F0722_v1.md#diagonal) | Removing the initial large shifts only for testing. |
| dependency | [two preparations in the original site order](Yin_C_F0749_v1.md#statement) | Common reference and disjoint positions at the specified two scales. |
| dependency | [the ordered substitutions](Yin_C_F0726_v1.md#application) | Invertible substitutions with either order and finite lists of blocks. |
| dependency | [actual Gaussian borders](Yin_C_F0722_v1.md#sites) | Independent border lists and the corresponding sublinear schedules. |
| dependency | [the repeated terminal construction](Yin_C_F0746_v1.md#selector) | A last repeated color in each term and transport of selectors. |
| dependency | [the product norms](Yin_C_F0695_v1.md#lists) | Finite words and uniform bounds on the coefficients in the generating lists. |
| dependency | [the first transfer](Yin_C_F0744_v1.md#first) | Observation of the ordered prefixes at the chosen shift. |
| dependency | [prescribed incident-record prediction menu](Yin_C_F0716_v1.md#menus) | Allowed predicted spaces after revealing a prescribed set of incident records. |
| dependency | [on the actual identity drives required for the prescription](Yin_C_F0747_v1.md#statement) | Exact estimate needed before applying the response argument. |
| dependency | [the four simultaneous properties](Yin_C_F0749_v1.md#geometry) | Strip weights, the central step and unweighted readings on primary gaps. |
| dependency | [the conversion from the three systems](Yin_C_F0745_v1.md#profile-both) | Conversion back to bounded products and cancellation of the two signs. |
| dependency | [two-occurrence identity](Yin_C_F0726_v1.md#most) | A prescribed final order when the same color already occurs earlier. |
| dependency | [weighted triangle test](Yin_C_F0748_v1.md#statement) | Rank and uniform interpolation for weighted operators with one possible reversal. |
| dependency | [the common omission construction](Yin_C_F0726_v1.md#omission) | Accumulation of supports and the iterative use of the order statistics. |
| dependency | [the combined test](Yin_C_F0748_v1.md#omission) | Combining violations with fixed enlarged bounds. |
| dependency | [the interpolation for (4) of that test](Yin_C_F0748_v1.md#interpolation) | Rank cost at fixed support allowance and smaller fixed designated fractions. |
| dependency | [the ordering of parameters for the two counts](Yin_C_F0726_v1.md#interpolation) | The fresh size and the uniform interpolation bound. |
| dependency | [the derivative argument](Yin_C_F0720_v1.md#probe) | Use on a single Gaussian tuple only. |
| dependency | [scalar weights on both orientations of the common-phase changes](Yin_C_F0722_v1.md#prescription) | The common scalar in the two orientations and the form of the drives. |
| dependency | [simultaneous choice of intervals](Yin_C_F0749_v1.md#compatibility) | The protected pool sizes and the common shift. |
| review | [Independent review](../audits/reviews/Yin_R_F0754_v1.md#finding) | Independent review of recovery of active products and sparse forces on the common ordinary set. |
