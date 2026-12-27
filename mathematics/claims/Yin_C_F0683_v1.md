---
author: Yin
---

# Common prescriptions for the nearly signed three-group system

<a id="statement"></a>
<a id="scope"></a>
## The two targets and their costs

In [the singular Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the affine numerator
\[
             M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix}
\]
and the [unbordered physical pencil](Yin_C_F0621_v1.md#border) in the order \(Q^*,M_z,Q^*\).
The channel orders of the output, denominator, numerator and physical pencil are \(m,q,p=m+q,d=m+3q\).
Assume the following.

* Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and arbitrary coupling across sizes, allowing a deterministic subsequence.
  The free input is a standard semicircular family and \(Q\) is injective there.
* The numerator is generically strictly expanding, has active noise and is inequivalent over \(\mathbb C(z)\) to a constant tuple.
  Every strict diagonal factor of \(Q\) has at least one nonzero noise coefficient.
  Different factors may use different letters.
* Use [the compatible signs and vanishing phase distance](Yin_C_F0671_v1.md#statement) for the active letters of \(M_z\).
  Thus the two deterministic site gauges there give arrays \(W_j\) with
  \(\sum_j\mathbb E\|W_j^\circ-\sigma_j(W_j^\circ)^{\mathsf T}\|_{\rm HS}^2=o(n)\),
  where the circle removes the diagonal and \(\sigma_j=\pm1\).
  For \(\sigma_0=1,\ \tau=\pm1\), the numerator coefficients can be written \(K_j=S(z)M_j(z)\) with \(K_j^{\mathsf T}=\tau\sigma_j K_j\), including drift \(j=0\).
  Mark one active letter \(*\) and use it in the second gauge.
  If needed include the fixed congruence of [the scale comparison](Yin_C_F0671_v1.md#scale) in the initial middle coordinates, replacing \(K_j\) by \(C_0 K_j C_0^{\mathsf T}\) to put the mark in the required invertible block form.
  We use these congruence coordinates from now on except where we explicitly return to the sample test.

No additional sign condition is imposed on the denominator coefficients or their kernels.
Finite nullities may grow and the kernel spaces may move with the entries.
Use regular compact sets after the finite level exclusions in the arguments below, with the same countable exhaustion convention as for the scale comparison.
On the original ordinary set \(O_0=T_0^c\) use the [ordinary preparation with Gaussian columns](Yin_C_F0631_v1.md#gaussian).
Use independent full Gaussian pools for the transverse border in the two orientations, with centered circular entries of second absolute moment \(1/n\), independent of the arrays.
Take their prefixes up to deterministic upper widths \(s_n=o(n)\) as in [the Gaussian schedule](Yin_C_F0623_v1.md#certificates), dominating the actual border widths by a factor tending to infinity almost surely.
The first \(s_n\) sites are omitted and the ordinary stages are chosen sufficiently late for these widths, as there.
Write
\[
       \mathcal J_+=\sum_{j>0}\operatorname{ran} W_{j,O_0,T_0}
                          +\text{the first Gaussian span},\qquad
       \mathcal J_-=\sum_{j>0}\operatorname{ran}\bar W_{j,O_0,T_0}
                          +\text{the second Gaussian span}.
\]
The spans use the individual scalar columns on \(O_0\) in the corresponding equations, including conjugation when taking the transpose of the border.

There is a choice of the [level-independent fit](Yin_C_F0586_v1.md#field) with real shifts \(d_j\), fitted channel matrix \(G\) and numerical scale
\(\varepsilon=e_*+h_*,\ \zeta=\min(1,\varepsilon)\).
It gives \(G^{-1}K_j\) as middle noise matrices with their exact transpose signs.
Further [triangular channel changes](#units) have identity diagonal groups.
All changes and inverses are uniformly bounded on the compact sets for large sizes and have bounded expression degree over the level field.
They depend on deterministic quantities and the diagonal data.
There is an [available set](#sites) in \(O_0\) missing \(o(n)\) of the \(n\) sites almost surely.
It can be chosen before the retained marks of the exterior trial.
The value of \(\varepsilon\) itself may use the entire sample.

Write \(\widetilde A_j\) for the resulting physical coefficients, with \(\widetilde A_0\) the drift, and \(\widetilde B_j=\sigma_j\widetilde A_j^{\mathsf T}\).
The second letters \(Z_j=\sigma_j W_j^{\mathsf T}\) give the actual transpose.
For each of \(b\) axes take two lists of \(d\) columns, with site matrices \(x_i^{\pm,r}\) of order \(d\), \(1\le r\le b\).
For a site set \(S_{\rm exc}\) of bounded cardinality in the available set and scalar lists \(a_r^\pm\) require
\[
\begin{split}
 \widetilde A(W)_{O_0,O_0}x^{+,r}
       &\in a_r^+\otimes I_d+(\mathcal J_++\mathbb C^{S_{\rm exc}})^{d\times d},\\
 \widetilde B(Z)_{O_0,O_0}x^{-,r}
       &\in a_r^-\otimes I_d+(\mathcal J_-+\mathbb C^{S_{\rm exc}})^{d\times d}.
\end{split}
\]
These are entrywise site-space conditions on the right.
The \(a_r^\pm\) are supported on a bounded number of available sites disjoint from \(S_{\rm exc}\), have least stretch at least \(n^{-C}\) as two separate \(b\)-column matrices and satisfy
\(\|a_r^+-a_r^-\|\le n^C\varepsilon\).
The counts and \(C\) are fixed.
The extra terms and solutions have no size bounds.

Put \(X_i^\pm y=\sum_r y_r x_i^{\pm,r}\), using the same complex scalars on both sides.
For a \(p\)-square matrix \(L\) write \(K(L)\) for its extension by zero in both other groups in the new coordinates.
Take \(s_0\) common homogeneous linear conditions on \(y\), at most \(m_0\) deletions of axes, and \(s_1\) additional rows under [the support convention (20)](Yin_C_F0631_v1.md#changes).
Thus the additional rows at \(i\) are fixed channel combinations of \(X_l^\pm\) on bounded supports away from \(i\).
Use a prescribed menu of assignments of cardinality at most \(e^{C' n}\) for fixed \(C'\), with the indicated old-data and bounded-degree requirements.
Use
\[
                           b\ge 2d^2+s_0+m_0+s_1 .
\]

For each fixed \(\eta>0\), almost surely outside base area tending to zero, at all but fewer than \(\eta n\) sites the map
\(y\mapsto(X_i^+ y,X_i^- y)\)
on the surviving subspace attains each of
\[
           (K(L),\tau K(L))
       \quad\text{and, separately,}\quad
           \zeta(K(L),0),\quad \zeta(0,K(L)) .                         \tag{1}
\]
The cost is \(\|y\|\le e^{o(n)}\|L\|\) with a deterministic subexponential factor, including arbitrarily small positive weights and weight zero.
The exceptional sites may depend on the lists, level, member, assignment and common conditions.
The estimates are simultaneous over those choices, all \(L\) and bounded deletions, with no union over arbitrary postselected additional rows.
Equivalently one can take linear solutions separately for the three displayed maps by using a fixed basis.
Any prescribed countable list of fixed tests can be included in the schedules.

For the actual [second directions](Yin_C_F0664_v1.md#axes), use disjoint nonempty groups of boundedly many retained edge changes from a primary site \(h\) to leaves \(l\), using each edge at most once.
A directed weight \(d_{hl}\) contributes \(\bar d_{hl}\) and \(\sigma_* d_{hl}\) to the scalar drives.
Use the same real signs for adding or subtracting changes in a group.
At a nonsingular level of the bordered inverse take the two identity responses at the member under test, including the two additional leaf equations (4) there.
For these data (1) holds in the [averaged sense of the reverse exchanges](Yin_C_F0664_v1.md#exchange).
That is, the sum of the fractions of failed exchanges over the stated eligible centers divided by \(n\) tends to zero with the same uniformity, almost surely off vanishing area.
For a single prescribed assignment the conditional interpolation bound on relaxed witnesses still permits any fixed exponential rate.
The [consequence for a common base member](#base) gives the signed and weighted leaf observations when the positive return comparison is used with the weight as score.
Under the return and primary cube hypotheses there, a single replacement leaf suffices for a positive fraction of base members and the three observations have a common prediction space of dimension at most two on each selected set.
These statements concern prescriptions and observations, leaving the recovery of the final projected inverse as a separate step.

<a id="argument"></a>
## Why the weights suffice

A change of the letters on a large constant component can have unbounded norm even when the middle transpose defect is small.
We use [the two transfers](Yin_C_F0671_v1.md#transport) twice.
On the whole input algebra the transfers put both lists into one actual equation up to a small residual after removal of a sublinear-dimensional output space.
On the ideal of the nonconstant type they bound the defect times all measured actions of that ideal.
This permits moving the middle selector between two arguments without any bound on the other components.
The final interpolation cancels the low-rank part of the error exactly.

<a id="thin"></a>
## One small output space for a finite-dimensional family

Here is a preparation used for the second transfer.
Let \(F(u)\) be a matrix on the sites with blocks of fixed order, linear in \(u\in\mathbb C^l\) with \(l\) fixed.
The off-diagonal blocks on a pair and its reversal use just that pair's data and deterministic coefficients.
Pairs are independent and arbitrary dependence between the two blocks is allowed.
Diagonal blocks may use the independent diagonal data.
In this application the entries are sums of the actual gauged letters and their transposes multiplied on either side by one of a fixed number of deterministic diagonal matrices.
The matrix units in the channel variables are included in the parameter space, so numerical channel coefficients of any size are allowed.

Fix a deterministic \(r_n=o(n)\).
There are a deterministic set \(I_*\) of \(o(n)\) sites, edge tests off \(I_*\) with sum of failure probabilities \(o(n)\), and a subspace \(\mathcal L\) of the site space of dimension \(o(n)\) determined by the diagonals and deterministic quantities.
Let \(P_*\) be the endpoints of failed edges off \(I_*\).
Almost surely eventually \(|P_*|=o(n)\).
Uniformly in \(u\) and \(c>0\), if
\[
                        s_{r_n+1}^\downarrow(F(u))\le c ,
\]
then on deleting \(I_*\) and allowing translations on \(P_*\), the matrix has norm at most \(n^{C}c\) after removing \(\mathcal L\) from its output.
Precisely, restrict both rows and columns away from \(I_*\) and then project the output off the restricted \(\mathcal L+\mathbb C^{P_*}\) in every channel.
The input coordinates on \(P_*\) are retained.

By scaling take \(c=1\).
Introduce an independent copy of the off-diagonal data, keeping the diagonal.
Off an event of summable probability, simultaneously for every \(u\) satisfying the singular value bound, the edges on which some scalar entry of the difference has modulus above \(n^3\) have a matching number \(o(n)\), with a deterministic rate.
Here are details addressing the dependence of \(u\) on the data.
Generate the two samples by independent fair swaps of each unordered pair of copies.
Conditional on the unswapped pairs the possible graphs and selections of a first qualifying scalar entry on each edge cost \(n^{O(1)}\) by the fixed-dimensional sign count.
Indeed the tests are quadratic inequalities in the real parameters, so use [the polynomial sign count](Yin_C_F0409_v2.md#signs).
For zeros, replace each real polynomial \(p\) by \(p\pm a\) in one additional real variable \(a>0\).
Taking \(a\) below all nonzero moduli at a given point realizes its three-valued signs as a strict pattern in the larger space.
The same convention applies to all sign counts below.
The graphs do not depend on the swaps.
For a fixed such choice take a matching of size \(k\) by a prescribed rule if one exists.
In the square submatrix of the selected row and column coordinates the matched entries are on the diagonal and no reflected entry occurs.
Reveal all other swaps.
For \(k\ge \delta n\) at any fixed \(\delta>0\), the rank approximation implies that some \(r_n\) rows span all remaining rows up to Euclidean error \(1+r_n\) each.
Indeed use maximum volume rows on an isometry spanning the range of a rank-\(r_n\) approximation, enlarged to that dimension when necessary.
Each row of the approximant is a combination of the selected rows with coefficients bounded by one, and every error row has norm at most one.

Choose the rows and their bits, at cost \(\binom{k}{r_n}2^{r_n}\).
Both alternatives in any other row are now known functions of \(u\).
If both are within \(1+r_n\) of the selected span, the corresponding coordinate vector is within \(2(1+r_n)n^{-3}\) of it.
There are at most \(2r_n\) such coordinates by trace.
The pattern of which alternatives pass is described by polynomially many real sign tests of polynomial degree in the fixed \(2l\) variables.
For example use the orthogonal projection onto the selected row span by the leading coefficient formula for the regularized inverse on its rank strata, as in [the source projection](Yin_C_F0631_v1.md#transport).
Thus only \(n^{O(1)}\) patterns occur.
For each successful pattern, all but \(2r_n\) of the remaining bits are prescribed.
This gives an exponentially small bound at each fixed \(\delta\), hence the stated conclusion at some sufficiently slow deterministic rate by diagonal selection.

For each edge let \(p_e(u)\) be the probability that the scalar maximum difference between two copies exceeds \(2n^3\).
For a deterministic \(c_n=o(n)\) large enough, almost surely eventually every \(u\) under consideration satisfies
\[
             \min_I\left(|I|+\sum_{e\ \mathrm{off}\ I}p_e(u)\right)
                               \le c_n .                              \tag{2}
\]
Otherwise at a fixed positive fractional threshold take a violating \(u\) using only the first sample.
Given that sample each independent second value differs from the first by more than \(n^3\) with probability at least \(p_e(u)/2\) by the triangle inequality.
The [vertex cover argument](Yin_C_F0545_v1.md#argument) gives a positive fractional matching except with exponentially small probability.
Indeed for each sufficiently small \(\gamma>0\) a fixed cover of size \(2\gamma n\) costs \(\exp(-c n)\) and the number of such covers is at most \(\exp(O(\gamma\log(1/\gamma))n+o(n))\).
Use the preceding bound at that matching fraction and then a slow schedule.
For measurable selection in this argument the probabilities of the strict difference tests are lower semicontinuous in \(u\).
Strict violation of (2) is open and admits an exhaustion by compact sets.
On each such compact set one can test intersection with the closed singular value constraint and select a witness by nested closed balls and minima of continuous functions.
All schedules here can have summable exceptional probabilities.

Take the deterministic set of all parameters satisfying (2).
For each bounded truncation take a maximum-volume basis of its span from its elements, or one within a factor two of the supremum.
Every element in the truncation has coefficients bounded by two and there are at most \(l\) basis vectors.
Consequently (2) holds with \(l c_n\) in place of \(c_n\) for the probabilities of the **supremum** of the difference test on that truncation exceeding \(4l n^3\).
Use the union of the covers for the basis.
Taking increasing truncations preserves the bound by monotonicity and finiteness of the set of covers.
These suprema are measurable using countable dense subsets.
This gives \(I_*\).
Choose one deterministic replacement outcome per remaining edge by averaging against a second copy, so failure of this simultaneous test against that outcome has probability at most twice the corresponding supremum probability.
The independent indicators have sum of means \(o(n)\), giving the asserted endpoint bound by exponential Markov estimates.

Write \(F^0(u)\) for the matrix of replacement outcomes with the original diagonals, zeroed on rows and columns meeting \(I_*\).
On the retained square its discrepancy from \(F(u)\) has operator norm \(O(n^4)\) up to a matrix supported on \(P_*\times P_*\).
Thus every successful \(u\) satisfies \(s_{r'_n+1}^\downarrow(F^0(u))\le C n^4\) for a deterministic \(r'_n=o(n)\) using an eventual deterministic upper bound on the endpoint count.
For the set of **all** parameters satisfying this last condition take a bounded truncation and the same volume argument.
The first \(r'_n\) left singular vectors of the at most \(l\) basis matrices, split into channel coordinates, give a common site subspace of dimension \(O(r'_n)\) off which all the matrices of the truncation have norm \(O(n^4)\).
A convergent subsequence of the corresponding orthogonal projections as the truncation increases gives this for the entire set.
A measurable choice uses the compact space of projections of the indicated dimension bound and the closed inequalities for all \(u\) satisfying the last singular test.
In this application the constraints are semialgebraic with the diagonal data as parameters, so the [finite real tests](Yin_C_F0583_v1.md#convention) and successive coordinate minima suffice.
This proves the claim without any numerical bound on the parameters.
One can add the conjugate of \(\mathcal L\) at the same order of dimension.

<a id="regular"></a>
## Left multiplication and the dual of right multiplication

For the observation and interpolation arguments use fixed coordinates before the changes depending on \(d_j,G\).
They include the initial form of the middle factor, the optional fixed congruence and the triangular changes of [the pure selector construction](Yin_C_F0653_v1.md#signed) at zero shifts.
Write \(A_j\) in these coordinates and \(B_j=\sigma_j A_j^{\mathsf T}\).
The plus and minus pencils are \(A(W)\) and \(B(Z)\), respectively.
For \(\widetilde A_j=U_{\rm out} A_j U_{\rm in}\), a site matrix in the new coordinates pulls back as
\[
        x^+\mapsto U_{\rm in} x^+ U_{\rm out},\qquad
        x^-\mapsto U_{\rm out}^{\mathsf T} x^- U_{\rm in}^{\mathsf T}.
\]
Indeed multiplication by the old coefficient on the left cancels the output change on an identity force against the matrix on the right, and leaves each permitted supplementary span invariant.
Apply the same pullback to all targets.
The norm of the **axis parameter** is unchanged.
A common condition on the axes stays the same and any entrywise additional rows use the inverse bounded-degree changes on their matrices.
In what follows \(x^\pm\) denote the pulled-back lists.

For each of \(A,B\) take the [normalized algebras and substitution](Yin_C_F0653_v1.md#flip).
Use \(\mathscr R,\mathscr L\) for the input and output algebras of \(A\), and \(\mathscr T,\mathscr Q\) for spaces of maps in the two directions.
At the common amplification these last two spaces are
\[
           \mathscr T_l=\mathscr R_l U^{-1},\qquad
           \mathscr Q_l=U\mathscr R_l,\qquad
              U=\sum_{j\ge0} A_j\otimes U_j,\quad U_0=I .
\]
Use the unamplified blocks unless an auxiliary index is shown.
Use primes for \(B\).
All four spaces are closed under products of compatible kinds in this notation, as follows by inserting \(U,U^{-1}\).
The full input algebra is the stable noise ideal on each side.
Indeed each diagonal type is noisy, including the signed transposes and adjoints.
The [left multiples argument](Yin_C_F0643_v1.md#actions) lifts identity modulo the strictly triangular ideal and then inverts by a finite geometric sum.
Consequently
\[
       \sum_{j>0} A_j\mathscr R=\mathscr Q,\qquad
       \sum_{j>0} \mathscr T A_j=\mathscr R .                         \tag{3}
\]
For the first identity see also [the noise span calculation](Yin_C_F0670_v1.md#module), and for the second use [the stable power identity](Yin_C_F0657_v1.md#forcing).
Both identities hold on the corresponding spaces of any two-sided ideal by multiplying on the appropriate side.
For example \(U\mathscr I_l\) has all of its blocks in \(\sum A_j\mathscr I\) since \(\mathscr R_l\mathscr I_l=\mathscr I_l\).

Let \(\mathscr I\subset\mathscr R\) be the ideal generated by the nonconstant selector and put \(\mathscr Q_{\mathscr I},\mathscr T_{\mathscr I}\) equal to the corresponding spaces.
In the [pure coordinates](Yin_C_F0653_v1.md#signed) the selector is the projection onto the middle group.
This ideal is the full span of products through that selector.
For example \(\mathscr T_{\mathscr I}\) is the space (3) of [the restricted pair calculation](Yin_C_F0626_v1.md#algebra) with identity drive, with its input-column and force-row factors chosen independently via matrix units in the middle.
These spaces are intrinsic to the chosen type.
Indeed the kernel of the quotient by the strictly triangular matrices is nilpotent.
An idempotent equal to identity on this type and zero on the other diagonal factors belongs to the ideal of any other such idempotent, since it is both idempotent and nilpotent in the quotient by that ideal.
The same definitions apply to the opposite orientation.

We need the two tuples
\[
\begin{split}
   P_j:\mathscr R\longrightarrow\mathscr Q,\qquad &P_j(C)=A_j C,\\
   V_j:(\mathscr R')^*\longrightarrow(\mathscr T')^*,\qquad
               &(V_j v)(T)=v(T B_j),\qquad t v=v(I).
\end{split}                                                         \tag{4}
\]
Stars on finite vector spaces in (4) denote complex linear duals.
Use \(V^+\) for the second construction on \(A\).
For \(V\), observation by \(t\) is minimal.
In fact this is the [minimal trace system](Yin_C_F0672_v1.md#residual) in its orbit coordinates.
The trace multiplied by an input matrix gives that matrix's entry list as a row functional on the copies, so these rows are linearly independent for a matrix basis.
Their products by the substitution inverse are exactly the rows for the basis of \(\mathscr T'\).
The defining equations in these coordinates are (4).
In particular both tuples admit invertible substitutions, the noise images of \(P\) span by (3), and the noises of \(V\) have jointly trivial kernel by (3).
Use fixed bases, restricting regular compact sets as in [the observation and transport argument](Yin_C_F0670_v1.md#transport).
All these properties hold at limiting regular points.

The tuple \(P\) modulo \((\mathscr I,\mathscr Q_{\mathscr I})\) has only constant simple factors.
Indeed the normalized algebra on \(P\) acts by left multiplication, and its nonconstant idempotent kills that quotient.
The quotient \(V_{\mathscr I'}\) of \(V\) obtained by restricting functionals to \(\mathscr I'\) and \(\mathscr T_{\mathscr I'}'\) has **only nonconstant simple subobjects**.
The quotient maps are onto by extension of linear functionals, and are compatible with (4) because \(T B_j\in\mathscr I'\) for \(T\in\mathscr T_{\mathscr I'}'\).
For an explicit verification write \(U'\) for the substitution on \(B\).
On the row side of the amplified \(V_{\mathscr I'}\), the substitution takes a block row of matrices \(T_k\in\mathscr T_{\mathscr I'}'\) to the block row \((T_k)_k U'\) with entries in \(\mathscr I'\).
Thus the normalized input generators on such input rows act on the right by
\((U')^{-1}(B_j\otimes E)\) for auxiliary units \(E\).
This row module is the right ideal \(\mathscr I'_l\) with the auxiliary rows taken separately.
More precisely, stacking \(l\) copies gives the right ideal, which is generated as a right module by elements ending in the amplified nonconstant selector.
Every simple quotient therefore sees that selector, also for the single block row.
The dual action on the input of \(V_{\mathscr I'}\) has only simple submodules of that type, by dualizing the inclusions and using [the identification of simple types](Yin_C_F0631_v1.md#notation).
In particular the noise maps of \(V_{\mathscr I'}\) are jointly injective by the ideal version of (3).
This last construction permits arbitrarily large measurements on the constant layers.

<a id="transport"></a>
## Transporting the actual scalar observations

Write \(h=(\log n)^3\).
For rows \(\rho,\upsilon\) on the two stacks, let
\[
 s_i(C)=\rho C x_i^+,\qquad y_i(T)=\upsilon T x_i^-,
       \qquad C\in\mathscr R,\ T\in\mathscr R'.
\]
Here and below matrix multiplication on a stack means the same left action in all its columns.
These lists satisfy \(V^+(W)s=f^+\) and \(V(Z)y=f^-\) on \(O_0\), using \(f^\pm\) in this section for the measured right sides.
For example \(f_i^+(T)=\rho T(A(W)x^+)_i\) for \(T\in\mathscr T\), with the ordinary restriction on the pencil.
Suppose along a sequence
\[
             |s_i(I)+p_i y_i(I)|\le \theta
                  \qquad\text{off }o(n)\text{ ordinary sites},        \tag{5}
\]
where \(\theta>0\) and \(p_i\) are unit phases from [the allowed lists](Yin_C_F0631_v1.md#row), fixed or using one incident site.
In particular the phases need not be constant.
We work with the uniform eventual tests in the cited proofs, with fixed fractions decreased countably.
We specify [the order of the choices](#order) below.
Write \(L\doteq L'\) for equality up to rank \(o(n)\) and norm error \(\theta e^{C h}\) for some fixed \(C\).
Multiplication by fixed numbers of matrices bounded by \(e^{C h}\) preserves this notation.
No unbounded observation row will multiply such an error.

We first specify the individual estimates in this use of Gaussian spans.
For each fixed small \(\gamma>0\) and fixed basis of \(\mathscr R\), if a row \(\ell\) on the first stack satisfies \(|\ell x_i^+|\le L\) on at least \(\gamma n\) sites, then
\[
        \max_{i\in O_0,\,D\ \mathrm{in\ the\ basis}}
                         |\ell D x_i^+|\le e^{C(\log n)^2}L .
\]
The same holds for the second stack.
Use [the stable scalar estimate (3)](Yin_C_F0668_v1.md#scalar) with zero residual, since the basis belongs to the stable ideal.
Its proof uses two estimates with the forces present.
For the first, drop the bounded sparse supports and keep half the observed fraction.
In [the finite vector test (18)](Yin_C_F0623_v1.md#spread) the Gaussian columns are allowed as additional free columns from the omitted sites.
For the second, the same Gaussian proof preceding (15) there gives both exterior ranges after adding these columns, by a net on the full upper width.
The first range tests reserved rows disjoint from the sparse supports, and the second adds these supports to the erased set.
This yields the same recurrence with the \(e^{C(\log n)^2}\) loss, uniformly in the chosen prefixes.
The tests are simultaneous in the coefficients of the supplementary forces and in \(\ell\).
In particular no bound on a solution is derived by inverting the Gaussian border.

Take the space \(S_x=\operatorname{span}\{s_i:i\in O_0\}\) and use as its basis \(s^{(a)}\) a sublist of maximum volume.
Write \(|\cdot|_x\) for the maximum absolute coordinate in this basis, so \(|s_i|_x\le1\).
For \(D\in\mathscr R\) write \((D\cdot s)(C)=s(CD)\).
For a fixed field basis of \(D\)'s we have
\[
         D\cdot S_x\subseteq S_x,\qquad |D\cdot s|_x\le e^{C h}|s|_x . \tag{6}
\]
Indeed applying the individual estimate to the row \(\rho C\) gives
\(\max_i|s_i(CD)|\le e^{C(\log n)^2}\max_i|s_i(C)|\)
for **all** \(C\in\mathscr R\).
For \(C\) annihilating the span this proves invariance, and for \(C\) realizing the individual dual coordinates on \(S_x\) it proves the bound.
Use the same argument for any fixed finite list of multipliers, including the ones appearing below.

For each basis element \(s^{(a)}=s_{l_a}\) there are site-diagonal maps \(R^a:\mathscr R\to(\mathscr R')^*\), \(D^a:\mathscr Q\to(\mathscr T')^*\), satisfying
\[
       V(Z)R^a\doteq D^a P(W),\qquad
                 \mathsf p\,tR^a\doteq s^{(a)},\qquad
                    \mathsf p=\operatorname{diag}(p_i).               \tag{7}
\]
The rightmost row acts identically at every site.
The first matrices in (7) use the full arrays.
We detail the precision here since the maps need not be bounded.

Normalize (5) by \(M_a=\|s^{(a)}\|\) in the fixed coordinates of \(\mathscr R^*\).
For \(M_a\le\theta e^{4096 h}\) use zero maps.
Otherwise use the [embedding of the actual column (3)](Yin_C_F0670_v1.md#module) with \(J_x(C)=C x^+_{l_a}\), \(K_x(L)=L x^+_{l_a}\).
For every row \(\ell\), off fewer than \(\gamma n\) sites the preceding individual estimate gives
\[
      |\ell x_l^+|\ge e^{-h}\max_{C\ \mathrm{in\ the\ basis}}|\ell J_x(C)|.
\]
For each output row \(\ell'\), apply it to \(\ell=\ell' A_j\) for a maximizing noise in this last bound.
By (3) the maximum on the right, now over all noises, controls \(|\ell' K_x(L)|\) on a basis of \(\mathscr Q\) up to a fixed factor.
Here \(A_j J_x(C)=K_x(P_j C)\) holds exactly on the stacked copies.
Thus both counts in [the interpolation argument for transport](Yin_C_F0670_v1.md#count) hold on the full regular tuple \(P\), choosing \(\gamma\) sufficiently small compared with the fixed lower fraction for the source supports tested there.
The actual first equations are retained with their Gaussian, sparse and omitted variables as in [the transport proof](Yin_C_F0670_v1.md#transport).
The corresponding projected observation space on the second side may be enlarged to **all** solutions of \(V(Z)\) subject to the same omitted and sparse source convention outside the test set.
It contains the measured second list by (4), uses the fixed minimal observation \(t\), and admits [the localized inverse estimate (3)](Yin_C_F0631_v1.md#observability).
The replacement of \(B_j\) by \(\sigma_j B_j\) when the letters are \(\bar W_j\) is just a sign change in these proofs.

Specifically take \(u_0=(\theta/M_a)e^{1024h}\) in [the two quantitative transfers](Yin_C_F0671_v1.md#transport).
A positive fraction of singular directions exceeding \(u_0\) would give the corrected projected equations in the abstract source coordinates at cost \(n^{O(1)}e^{-1024h}\).
The abstract correction is restricted to the kernel of the repair error, with its input zero at the omitted and fresh columns as in [the quantitative source calculation](Yin_C_F0675_v1.md#transfer).
The correction to the actual right sides is a combination of the \(K_x\)-images of the fixed basis, with just those small coefficients.
The [weighted interpolation count](Yin_C_F0670_v1.md#interpolation) only uses those coefficients.
Consequently the first transfer holds at precision \(u_0 n^{O(1)}\) modulo rank \(o(n)\).
The filter with parameter \(u_0\) and the disjoint cuts in the second transfer cost at most another \(e^{8h} n^{O(1)}\) in norm error.
Both steps concern the abstract coefficients \(P,V\) and the bounded observation \(s^{(a)}/M_a\).
In particular the power of the threshold in [the later comparison of different strict types](Yin_C_F0675_v1.md#statement) has not entered (7).
That comparison takes place after the transfer to the site maps.
Restoring \(M_a\) gives the asserted absolute precision.
Sparse sites, Gaussian columns and the single incident phase site have the same sublinear rank costs as in the two transfers.
If \(S_x=0\) all the maps out of this space below are zero.

For \(s\in S_x\), write \(R_i(s,C)\) and \(D_i(s,L)\) for the site maps extended linearly in the basis index \(a\).
For a fixed \(D_*\in\mathscr R\), the maps obey
\[
\begin{split}
      R(D_*\cdot s,C)&\doteq R(s,C D_*),\\
      D(D_*\cdot s,L)&\doteq D(s,L D_*).                             \tag{8}
\end{split}
\]
Here the display is for fixed basis arguments \(s,C,L\), in site-diagonal form.
Indeed right multiplication intertwines all \(P_j\).
Taking the difference of (7) for the two choices, using (6), gives maps \(\Delta R,\Delta D\) satisfying the first relation of (7) with \(t\Delta R\doteq0\).
For clarity, these two relations force \(\Delta R,\Delta D\doteq0\) without any size restriction.
Use the inverse repairs of \(P(W),V(Z)\) at \(1/n\).
Multiplication by them costs only \(n\), and any repair error times an arbitrary matrix still has rank \(o(n)\).
This gives
\[
        \Delta R\,G_P \doteq G_V\,\Delta D,\qquad
                              tG_V\,\Delta D\doteq0 ,
\]
where \(G_P,G_V\) are the repaired inverses.
On each of finitely many disjoint cells covering the sites and of sizes below the localized bound for \(tG_V\), restrict input columns to that cell.
Since \(\Delta D\) is diagonal in the site index, the localized inverse at \(1/n\) gives \(\Delta D\doteq0\).
Then \(V(Z)\Delta R\doteq0\), using polynomially bounded letters up to rank \(o(n)\), gives \(\Delta R\doteq0\).
This proves (8).
The same reasoning applies to a finite number of (8) identities simultaneously.

<a id="templates"></a>
## Dependence on the site in the transferred maps

Apply [the validation estimate (6)](Yin_C_F0671_v1.md#validation) to (7), in the final deterministic site gauge.
Its proof applies in any such gauge with mean signed distance tending to zero.
Use \(a_{il,j}\) for the corresponding weighted median of \(\sigma_j\bar\Delta/\Delta\).
We obtain for each basis map, suppressing \(a\),
\[
             D_i P_j=a_{il,j} V_jR_l + O(\theta e^{C h})
                                         \quad(j>0)                   \tag{9}
\]
off \(o(n^2)\) ordered pairs.
The sign in (9) is already included in the letters \(Z\).
To use the small-parameter version of validation when \(\theta\) is arbitrary, one may divide the entire equation by any sufficiently large scalar before applying the uniform test.
All bounds in (9) are homogeneous.
The medians satisfy \(a_{li,j}=\overline{a_{il,j}}\), and \(a_{il,j}=1+o(1)\) outside \(o(n^2)\) pairs.
Discard \(o(n)\) sites to leave sites each with all but \(o(n)\) neighbors passing these tests in both orders.

For each color take the deterministic phases \(\eta_{ij}\) obtained by [the quantile and median procedure](Yin_C_F0584_v1.md#phase) on that color in the current gauge.
Divide by the unit projection of the two coordinate medians of this list over sites, taking one for a zero median vector.
The resulting phases tend to one off \(o(n)\) sites.
On the retained sites, up to \(O(\theta e^{Ch})\),
\[
              D_i P_j=\eta_{ij} B_j^0,\qquad
                   V_jR_i=\eta_{ij} B_j^0                            \tag{10}
\]
with a single matrix \(B_j^0\) per color and basis map.
To see this put \(U_i=D_iP_j,\ L_i=V_jR_i\).
Along a good triangle \(i,l,k\), (9) gives
\(U_i=a_{il,j}a_{lk,j}a_{ki,j}L_i+O(\theta e^{Ch})\).
The opposite triangle gives the conjugate product.
Both products tend uniformly to one.
Thus \(\|U_i-L_i\|\le C\theta e^{Ch}\) by subtracting and using \(|b-1|\le C|b-\bar b|\) on the unit circle close to one.
Each \(U_i\) is within the same order of error of a phase times one reference \(U_*\) by comparison through a common good neighbor.
If \(\|U_*\|\) is within a sufficiently large constant times the error one can use zero.
Otherwise the phase estimates just obtained solve the good edge relations to accuracy \(C\theta e^{Ch}/\|U_*\|\).
The quantile procedure recovers these phases on every retained site up to a common factor at that accuracy.
Indeed the minimizing \(0.99\) quantile is at most that order by the trial phases.
Comparison along a single good row aligns at least \(0.97n\) minimizing phases with the trials, and the coordinate medians of their translates give the stated accuracy for each retained site.
Multiplying back proves (10).

By the two noise margins in (3) and (4), replace \(R_i,D_i\) by **exact** linear combinations of the fixed deterministic \(\eta_{ij}\), using a left inverse of the vertical stack of the \(V_j\) and a right inverse of the horizontal stack of the \(P_j\).
This preserves (7) and (8) since the replacements cost \(O(\theta e^{Ch})\) off \(o(n)\) sites.
Use bounded inverses respecting the indicated quotient \(V_{\mathscr I'}\) and restriction \(P|_{\mathscr I}\).
For the vertical inverse this means first reconstructing the projection to the quotient from the projected noise data, choosing a linear section and then reconstructing its missing kernel component from the remaining data.
For the horizontal inverse first choose preimages in \(\mathscr I\) for the output basis of \(\mathscr Q_{\mathscr I}\), then complete to an output basis.
The required surjections and injections hold by (3), with bounded choices on the compact charts.
Keep these replacements even at the exceptional sites.
Each entry now lies in the span of a fixed number of deterministic diagonal multipliers.
This uses no empirical choice of their site profiles.

<a id="sites"></a>
## Enlarging the output and retaining the sparse forces

Use [the finite-dimensional preparation](#thin) for all scalar site blocks of
\[
                        V(Z)R^a-D^aP(W) .                            \tag{11}
\]
All such expressions lie in one fixed-dimensional linear family by (10), treating every channel coefficient as a scalar parameter.
Use also the full family of diagonal matrices with diagonal in the span of the \(\eta_{\cdot j}\) for (8) and the version of (8) in which \(P_j\) or an auxiliary block occurs in a multiplier.
The errors in the first relation of (7) and both relations of (8) are in the scope of the preparation after using \(c=\theta e^{Ch}\) with a large enough fixed \(C\).
The second relation of (7) will only be used off its exceptional sites, so the one-site phases \(p_i\) do not enter this preparation.
Equivalently one can include these families simultaneously by a direct sum of parameter spaces.
The rank allowances can be chosen to tend to zero in fraction sufficiently slowly [as specified below](#order).

Use the [second ordinary preparation](Yin_C_F0586_v1.md#sites), on top of \(O_0,T_0\).
Take the union of the deterministic initial sets required for (11), (8) and the fitted defect.
Use the union of their endpoint sets and the span of their independent subspaces and conjugates.
Include also all the unmasked Gaussian columns and their products by these deterministic diagonal multipliers, and their conjugates, in the independent subspace.
They are independent of off-diagonal entries and have sublinear total dimension.
In the notation of [the enlarged exterior tests (1)](Yin_C_F0419_v1.md#statement), use all the multipliers \(1,\eta_{\cdot j}\) and their conjugates for the original and transposed omitted columns.
Denote the new initial interval, omitted and ordinary sets by \(A_{\rm res},T,O=T^c\).
Use the resulting enlarged space \(\mathcal E\) on \(O\), independently of the level, in each channel.
In particular it contains the restrictions to \(O\) of all the original omitted spaces multiplied by any of these diagonal matrices.
Its dimension is \(o(n)\).
For (11) and the diagonal errors the projected operator bound still holds with output restricted to \(O\) and **inputs on \(O_0\)** after one minor adjustment.
The proof of the preparation initially deleted the columns on \(I_*\).
For (11) the omitted columns on \(I_*\cap O_0\) contribute just ordinary and transposed columns multiplied by the indicated phases, since \(I_*\subseteq T\).
For a diagonal error their contribution on \(O\) is zero.
Thus the same bound holds on those input lists without controlling the large entries of \(R,D\).

We record the linear estimate used with this enlargement.
For a list \(z'\) in the coordinates of \(V\) on \(O\), suppose \(V(Z)_{O,O}z'\) has Euclidean norm at most \(E\) modulo \(\mathcal E\) in each channel and a bounded set of source sites outside \(A_{\rm res}\).
If \(|tz_i'|\le L\) on a fixed positive fraction of sites, then
\[
                           \|z'\|\le e^{C h}(E+L).                    \tag{12}
\]
The bound is simultaneous for the lists, levels and nonnegative \(E,L\).
In this application half the sites suffice for the observed fraction.

Use the [finite row construction](Yin_C_F0622_v1.md#argument) for the fixed minimal pair \(V,t\).
Its joint noise kernel is zero by (3), so in [the quotient step](Yin_C_F0622_v1.md#reconstruct) the evaluated finite noise coordinates determine the whole vector \(z_i'\) by bounded maps off the finite level exclusions.
Apply the [two-type vector test (2)](Yin_C_F0494_v1.md#statement) with the free omitted columns of [the omitted-site calculation](Yin_C_F0495_v1.md#omissions).
At the vector-test step also omit the coordinate translations and the sparse sites, adding the corresponding input columns to the ordinary omitted terms.
Here and in the following estimates use fixed small fractions and the ordinary high singular count tests.
The test extends to the present \(\mathcal E\) for the following reasons.

* In [the cap reduction](Yin_C_F0494_v1.md#cap), fix the omitted sets, the largest remaining sites \(F_0\) and a disjoint test set of rows.
  The terms from omitted sites with all their diagonal multipliers use an independent rectangle from the tested columns on \(F_0\), since the three site sets are disjoint.
  Freeze these terms as a linear space, including the independent subspace described above.
  The [copied-row proof](Yin_C_F0428_v1.md#rows) applies to the rectangle on \(F_0\) with arbitrary translations in this space.
  For each fixed parameter the single-row probability bound is uniform in the center of the test disk.
  The real dimension in the hyperplane count increases by only \(o(n)\) since the translation coefficients are common linear parameters.
  Use the count on \(F_0\) only.
  The fixed exponential margin pays for all site choices, as in the omitted-site calculation.
* For [the projection of the old rows](Yin_C_F0494_v1.md#ranks), include the omitted, coordinate and sparse sites in the initial erasure with \(F_0\).
  Project off their old columns and the additional independent directions before the new rectangle is used.
  The old rows of the omitted columns and their transposes, even with the deterministic multipliers, are known from the old submatrix.
  The resulting dimension loss is \(o(n)\) and fits in the fixed rank margin before (7) of that proof.
  The number of choices of the sublinear part of the erasure and of its omitted sets is \(\exp(o(n))\).
  As in [the enlarged comparison](Yin_C_F0545_v1.md#visibility), there is no conditioning on how these sets were obtained.
  The projected covariance and Gaussian estimates are unchanged, since the drift identity still follows by annihilating the same old image.

The resulting vector test on the evaluated finite system has residual at most \(C E\) and observed norm at most \(C\sqrt n L\).
For every sufficiently small fixed \(\xi>0\), fewer than \(\xi n\) sites can therefore have \(\|z_i'\|>C_\xi(E+\sqrt n L)/\sqrt n\) after enlarging the constant.
Here the omitted sites at the vector step have been counted among the exceptions and the zero case follows by taking arbitrarily small positive upper bounds.

For the passage to all sites use the [two exterior estimates (7)](Yin_C_F0419_v1.md#exterior) on the original \(O\) of this second preparation, retaining all input coordinates there, including the sparse and translated sites.
The estimates apply to arbitrary stacked inputs and allow precisely these deterministic diagonal multipliers and translations, also after interchanging \(W\) and \(\bar W\) and absorbing letter signs.
Use the [almost sure scheduling argument](Yin_C_F0545_v1.md#sites) for the fixed list of multipliers.
At fixed fractions the copied-row and exterior bounds have exponentially small failures.
The initial \(T_0\) can be included because the first estimate tests all small initial sets simultaneously by its support union, and \(T_0\) uses only the diagonals and edges meeting the smaller original reserved interval.
Take the new interval to contain that one.
Only the translated endpoints on the new interval are used when choosing \(T\).
The full endpoint count is \(o(n)\) with deterministic bounds outside summable failures.
In the first exterior range the sparse output sites miss the reserved rows, and in the second add them to the top sites in the erased set.

In detail let \(u_l\) be the decreasing site norms of \(z'\) and \(F(l)=\sum_{i>l}u_i^2+E^2\).
Use the noise images of \(z'\) as stacked inputs and subtract the translated terms.
On the tested rows the output is bounded by the residual and the ordinary drift and diagonal terms there.
By the joint noise lower bound and [the recurrence with residual](Yin_C_F0668_v1.md#scalar),
\[
             F(l-1)\le \big(1+C(1+c_l^{-1})/l\big)F(l)
                       \qquad(1\le l\le\lfloor\xi n\rfloor).
\]
Choose \(\xi\) below the upper range endpoint.
The two exterior constants \(c_l\) can be taken with \(1+c_l^{-1}\le C\log n\) by the same scheduling.
The vector bound at the upper endpoint and iteration give (12).

For the available sites outside \(A_{\rm res}\cup T\), require projection norm at most \(1/2\) onto \(\mathcal E\) on the union of any fixed bounded number of their axes and the original projection tests onto \(\mathcal J_\pm\) as well.
Remove sites whose squared projection length exceeds the reciprocal of four times the count for any of the spaces.
This loses \(o(n)\) sites by trace.
The count can tend to infinity sufficiently slowly after the dimension schedules have been fixed.
Also discard the new failed-edge endpoints and the deterministic exceptions in (21) below.

For the exterior trial, draw [candidate pairs](Yin_C_F0441_v1.md#statement) for the marked letter, exposing the other colors first.
Retain eligible edges only if both candidates pass the deterministic center tests for the fitted defect and the finite-dimensional preparation, with the other colors as exposed.
The probability of removing an eligible edge by one of these tests is at most \(n/b_n\) times its usual failure probability, since each candidate has conditional mass at least \(b_n/n\).
Thus the expected loss is \(o(n^2)\).
The tests are independent between unordered edges before choosing the site sets, so [the cut and count argument](Yin_C_F0545_v1.md#centers) applies.
The nonretained marks may be exposed, as may the marks on edges meeting \(A_{\rm res}\) and subsequently \(T\).
All actual failed-edge endpoints are then known since both candidates on every remaining edge pass.
The enlarged omitted and available sets and the common channel changes are fixed at this exposure.
The interior retained marks still have their independent laws.
The original array is used for every mathematical test, including (11) and (12).

<a id="common-equation"></a>
## The second equation with a transformed first list

We keep the site maps of (7) in the coordinates from (10).
Define
\[
 \mathcal R_i(s)=R_i(s,I),\qquad
 \mathcal D_i(f)=\sum_k D_i(f^{[T_k]},Q_k),\qquad
                   f^{[T]}(C)= f(C T) ,                             \tag{13}
\]
where \(Q_k\in\mathscr Q,\ T_k\in\mathscr T\) are fixed with \(\sum_k Q_k T_k=I\).
One can use a diagonal block of \(UU^{-1}\).
Use (13) on \(S_x\) and on those \(f\in\mathscr T^*\) with \(f^{[T_k]}\in S_x\).
For example \((V_j^+ s)^{[T_k]}=(T_k A_j)\cdot s\), where \(T_k A_j\in\mathscr R\).
Thus the latter domain contains all \(V_j^+S_x\), and (8) gives, on each basis vector in \(S_x\),
\[
                  \mathcal D(V_j^+s)\doteq D(s,A_j).                  \tag{14}
\]
In fact use (8) with multiplier \(T_k A_j\) on \(Q_k\), then sum
\(\sum_k D_i(s,Q_k T_k A_j)=D_i(s,A_j)\).
The difference is a finite sum of the diagonal errors in (8).
Moreover each \(f_i^+\) belongs to this domain with \(|(f_i^+)^{[T_k]}|_x\le e^{C h}\) by (6), the equations and the polynomial norm on \(O_0\).
The same is true separately for its sparse and omitted components.
Indeed each of those components is obtained on the site index by a linear projection of bounded norm on their sum, using the original force projection test.
In particular we do not multiply a small error by an unrestricted forcing size.

On \(O\) put \(w_i=y_i+\mathcal R_i(s_i)\).
The observation \(t w_i\) has modulus at most \(\theta e^{C h}\) off \(o(n)\) sites by (5), (7) and the bounded coordinates of each \(s_i\).
Indeed \(p_i t w_i=p_i y_i(I)+s_i(I)+O(\theta e^{Ch})\) there.
Here a diagonal error bounded in rank plus norm has entries of the asserted size off \(o(n)\) sites, by the singular values of a diagonal matrix.
In the actual second equation,
\[
           V(Z)_{O,O} w
              = f^-|_O + \big(\mathcal D_i(f_i^+)\big)_{i\in O}
                     + O(\theta e^{C h})\pmod{\mathcal E}.             \tag{15}
\]
To see this write \(s_l=\sum_a c_{la}s^{(a)}\) with \(|c_{la}|\le1\).
Apply (11) to the inputs \(c_{la}I\) on \(O_0\), sum in \(a\) and use (14) on these basis vectors.
For (14) the scalar coefficients at site \(i\) are sums of the \(c_{la}\) times ordinary letter entries and are polynomially bounded.
The preparation applies to the diagonal errors as operators on those scalar coefficient columns.
All lost columns from restricting the second equation to \(O\) lie in the omitted ranges, with arbitrary coefficients.
The omitted parts of the forces on the right of (15) are also in \(\mathcal E\).
To see this extend (13) to the whole fixed output space by any one linear projection onto its domain, identical at every site.
The entries of \(\mathcal D_i\) are then sums of the deterministic \(\eta_{ij}\) multiplied by coefficients constant across the sites, by the exact replacement after (10).
Thus each transformed omitted column is an allowed translated column, irrespective of how large those coefficients are.
The errors in (15) are measured in Euclidean norm.
Apply (12), then the polynomial bound for \(V(Z)_{O,O}\) and the sparse projection test.
If \(f^\pm_{\rm sp}\) denote the two sparse components, this gives
\[
  \max_{i\in O}\|w_i\|
   +\max_{i\in O}\|f^-_{{\rm sp},i}
                      +\mathcal D_i(f^+_{{\rm sp},i})\|
                    \le \theta e^{Ch}.                              \tag{16}
\]
This controls the transformed sum while leaving the individual summands unrestricted.

<a id="weights"></a>
## Which pieces of the transport see the defect

Put
\[
 H_0'=\max_{i\in O_0}
       \max\big(\|s_i|_{\mathscr I}\|,\|y_i|_{\mathscr I'}\|\big).
\]
In this expression and below all norms on fixed algebra spaces use the fixed bases.
For each fixed \(0<\alpha<1\), if the fraction of failures in (5) is sufficiently small, the argument for [the defect estimate (3)](Yin_C_F0671_v1.md#statement) gives
\[
             d_{n,\alpha}(z) H_0'\le e^{4097 h}\theta .               \tag{17}
\]
For clarity, \(d_{n,\alpha}(z)\) is the infimum clipped at one of
\[
        s^\downarrow_{\lfloor\alpha n\rfloor+1}
             \big(F\widehat M-\tau(F\widehat M)^{\mathsf T}\big)
\]
for \(F\) within \(1/2\) of identity satisfying \(F K_j=K_j F^{\mathsf T}\) on the noises, in the sample-test coordinates of [the strict factor](Yin_C_F0671_v1.md#statement).
Here \(\widehat M=I_n\otimes K_0+\sum_j W_j\otimes K_j\) uses the **full** array.
If the optional fixed congruence is used, take this sample test before that congruence and use the exact comparison in [the scale calculation](Yin_C_F0671_v1.md#scale).
All changes between the two middle representatives are bounded on the chosen charts.
We explain the precision in (17).
Use [the evaluation on an actual column](Yin_C_F0670_v1.md#module), now on the ideal \(\mathscr I\) only, or interchange orientations for the other maximum.
The case \(H_0'=0\) is automatic.
Otherwise normalize by the attaining fixed-basis norm and use the proof of (7) for that abstract system if the normalized error is below \(e^{-4096 h}\).
Keep the normalized precision \((\theta/H_0') e^{1032h} n^{O(1)}\) from the two transfers, before the replacements used to prove (8)–(11).
The restricted tuple is a direct sum of copies of the input-column restriction in [the strict numerator calculation](Yin_C_F0671_v1.md#layers).
Indeed a block of the ideal is a sum of products through arbitrary matrix units of the unique middle copy, so it is the full tensor product of its column and row spans.
Left multiplication acts on the column span alone, and that span is the span generated by the middle selector.
In particular its only simple quotient is the designated type and its diagonal is constant layers followed by a direct sum of that type.
The second tuple may use the minimal trace system in (4), a fixed quotient of copies of the full opposite system.
For the [two deterministic gauges](Yin_C_F0671_v1.md#statement), use the site relation (7) in the coordinates **before** the second gauge when starting that argument.
Explicitly, if the final letters are \(W=\Lambda X\Lambda^{-1}\) for the second gauge \(\Lambda\), their transposes are \(\Lambda^{-1}\bar X\Lambda\).
For first orientation \(W\) this replaces \(R^a,D^a\) by \(\Lambda R^a\Lambda,\Lambda D^a\Lambda\) in the equation with first letters \(X\) and second letters \(\bar X\), absorbing the signs in the coefficients.
In the reverse order use \(\Lambda^{-1}\) twice.
The phases in the scalar relation change by the inverse squares and the lower bound on the site maps is unchanged.
The [elimination of the constant layers](Yin_C_F0671_v1.md#layers) now applies to these flags.
Precisely, it first eliminates the last constant layers of the opposite tuple against the entire restriction, using its nonconstant simple quotients, then eliminates the first constant layers of the restriction against the opposite middle.
Every elimination uses (8) of that argument at the same precision.
One pair of middle copies must still have a positive fraction above \(e^{-h}\) in the normalized transfer, since otherwise the remaining constant layers can all be eliminated at that weaker precision, contradicting the nonzero normalized row.
Thus the [site gauge calculation](Yin_C_F0671_v1.md#channel) with this pair uses the very second gauge defining \(d_{n,\alpha}\), and gives the bound \((\theta/H_0')e^{2048h}\) on \(d_{n,\alpha}\), up to a fixed basis cost.
The other range follows from \(d_{n,\alpha}\le1\).
The positive observation fraction for this implication can be chosen at each fixed \(\alpha\) before the one-site phase menus, by the same selection of violations with decreasing fractions.
By [the comparison of scales](Yin_C_F0671_v1.md#scale), at the stages of that comparison this gives
\[
                     \zeta H_0'\le \theta e^{o(n)}                    \tag{18}
\]
off vanishing area, for every test satisfying the required count.
At zero weight this bound is automatic.

For actual sparse forces, the analogous norms on \(\mathscr T_{\mathscr I}\) and \(\mathscr T_{\mathscr I'}'\) are bounded by \(n^{C}H_0'\).
Indeed \(T A_j\in\mathscr I\) for \(T\in\mathscr T_{\mathscr I}\), so applying the actual equations on \(O_0\) gives this bound before separating the sparse and omitted components.
The original projection test separates those components with bounded cost.
The least stretch of the drives therefore gives, for the stacked measurement rows,
\[
 \|\rho|_{(\mathscr T_{\mathscr I})^b}\|+
       \|\upsilon|_{(\mathscr T_{\mathscr I'}')^b}\|
                                   \le n^C H_0'.                     \tag{19}
\]
The bounded extra sparse sites are disjoint from the primary drives.
These estimates apply also if the two individual force lists have very different norms.

Write the two sorts of bilinear forms in (7) as
\[
     u_i^a(C,E)=(R_i^a C)(E),\qquad
     v_i^a(L,T)=(D_i^a L)(T).
\]
We will use the parts with \(C\in\mathscr I\) **or** \(E\in\mathscr I'\), and respectively with \(L\in\mathscr Q_{\mathscr I}\) or \(T\in\mathscr T_{\mathscr I'}'\).
All these restrictions have norm
\[
                         O(H_0'+\theta e^{C h})                       \tag{20}
\]
on the retained sites in (9).
Here is a compactness proof.
First restrict the domain to \(\mathscr I\).
If the maximum of these restricted maps at the retained sites divided by the proposed bound tends to infinity, divide both maps by that maximum and remove the other sites at sublinear rank cost.
The errors tend to zero.
Since \(a_{il,j}=1+o(1)\), comparison at a common good neighbor in (9) makes each list uniformly within \(o(1)\) of one constant matrix by the two noise margins.
Use limits of these matrices and of the regular level, obtaining norms of maximum one.
The noise equations hold in the limit.
The drift equation follows from (7) as in [the constant-layer elimination](Yin_C_F0671_v1.md#layers).
Indeed the letters are tight in singular values, and \(Z_j-W_j\) tends to zero in singular measure.
After replacing the maps by their constant limits, the remaining drift difference is repeated \(n\) times and must vanish.
The image pair of the limiting morphism of tuples is an equal pair, by applying the two invertible substitutions, with input annihilated by \(t\) by (7).
This contradicts minimality of \(V,t\).

Next restrict the values to the quotient \(V_{\mathscr I'}\), allowing the entire \(P\) in the domain.
If (20) fails there, divide by the new maximum and repeat the common-neighbor and limit argument for these two tuples.
The first bound implies zero on \(\mathscr I\) in this limit.
Thus the resulting morphism factors through the constant quotient of \(P\) into \(V_{\mathscr I'}\).
Any nonzero image contains a simple subobject, impossible by [the description after (4)](#regular).
This proves (20), with fixed constants on the compact regions by the subsequence argument.
The coefficients of the deterministic phase expansions in (10) satisfy (20) on precisely these restrictions too.
In fact each \(B_j^0\) was taken from one of the retained maps, times a unit scalar or zero, and the two inverses used for (10) respect both projections.

We now take those \(p_i\) for which \(|p_i-1|\le n^C\varepsilon\) off \(o(n)\) sites.
We will only need the case \(H_0'\ge e^{-o(n)}\), \(\theta\le e^{-a n}\) for fixed \(a>0\).
By (18) this forces \(\varepsilon=\zeta<1\) eventually, including zero.
The phases \(\eta_{ij}\) with the normalization after (9) satisfy
\[
              |\eta_{ij}-1|\le n^C\varepsilon                         \tag{21}
\]
off a common set of \(o(n)\) sites determined by the laws.
For precision one may replace \(\varepsilon\) in (21) by the deterministic lower \(n^{-4}\)-quantile \(u_n\) of \(e_*\) from [the thinning proof](Yin_C_F0586_v1.md#field), with \(u_n\le e_*\) eventually almost surely.
Use that proof for each active color separately, keeping all other colors fixed when resampling the chosen one.
Here are the changes when using the very same quantile for every color.
For independent copies of one entry on an edge, a difference \(\Delta\) with \(|\Delta-\sigma_j\bar\Delta|>C u_n\) changes some numerical coefficient block of the fitted defect by more than \(2u_n\).
Indeed its change at one fixed regular evaluation is \((\Delta-\sigma_j\bar\Delta)K_j\) with \(K_j\ne0\).
Choose \(C\) larger than twice the sum of the moduli of the field basis values there divided by \(\|K_j\|\).
If these probabilities could not be covered as in (2) with \(c_n=o(n)\), the [matching argument](Yin_C_F0545_v1.md#argument) would give a positive fractional matching except with exponentially small probability on a subsequence.
Given the two copies, all other entries and all bits off that matching, use independent fair bits on it.
Two successful choices \(e_*\le u_n\) can differ at only \(o(n)\) matching positions, since on the rectangle of distinct matched row and column endpoints all fitted constant terms vanish.
For each numerical coefficient the diagonal array of block differences there has rank at most twice the fitted rank up to norm \(2u_n\).
Summing the singular counts over the fixed coefficient list gives the assertion.
The resulting Hamming ball has exponentially small probability, contradicting the quantile.
Thus, off a deterministic erasure of \(o(n)\) sites, the sum of those probabilities is \(o(n)\).
By averaging against a second copy, choose one deterministic center on each remaining edge so that a single value fails this difference test against that center with total probability \(o(n)\).
Two passing candidates have difference bounded in this test by \(2C u_n\).
On all but \(o(n^2)\) pairs the probability of failure is \(o(1/n)\).
On the squared-difference cutoff in [the direction median definition](Yin_C_F0584_v1.md#switch) the tilted probability is then \(o(1)\), by the order \(1/n\) lower bound for the normalizing mass and bounded cutoff.
Division by \(|\Delta|\ge1/n\) there shows
\(|a_{il,j}-1|\le C n u_n\)
on the remaining pairs.
The quantile procedure with constant trial phases gives (21) by one common high-density row and the coordinate medians, including when \(u_n=0\).
Exclude the exceptional sites in (21) from the available sparse supports.

In particular, on the restrictions from (20), the exact phase expansions differ from constant forms \(u^a,v^a\) by \(O(\theta e^{o(n)})\) off the deterministic exception in (21), including at every available source site.
This uses (18) and the fixed number of coefficients in (10).
Take \(u^a,v^a\) by replacing all normalized phases in the exact expansions by one.
From (7), on \(C\in\mathscr I\), the additional factor \(p_i-1\) costs at most \(n^C\varepsilon(H_0'+\theta e^{Ch})\|C\|\) outside the exceptional sites.
We obtain
\[
                       u^a(C,I)=s^{(a)}(C)+O(\theta e^{o(n)})\|C\| .  \tag{22}
\]
For \(j>0\), (9)–(10) give
\[
               u^a(C,T B_j)=v^a(A_j C,T)+O(\theta e^{o(n)})           \tag{23}
\]
for unit arguments whenever \(C\in\mathscr I\) or \(T\in\mathscr T_{\mathscr I'}'\).
Here and henceforth the \(o(n)\) in logarithmic bounds is uniform on the tested regions after the indicated area removals.

Use the shifted drifts
\[
             A_0'=A_0+\sum_j d_j A_j,\qquad
             B_0'=B_0+\sum_j\sigma_j d_j B_j=(A_0')^{\mathsf T}.
\]
Then (23) holds for these drifts too.
Indeed the first relation of (7) on these restrictions can be evaluated with the constant forms up to rank \(o(n)\) and norm \(\theta e^{o(n)}\).
All products use only the restricted forms since the ideals are invariant.
The letters have polynomial norm after a sublinear rank change.
By (23) the unshifted noise terms differ by the matrix with coefficients \(v^a(A_j C,T)\) multiplying \(Z_j-W_j\).
After subtracting \((\sigma_j-1)d_j\) from those differences, this last expression is zero up to the same rank and norm accuracy.
To see the size bound, each entry of the physical noise tuple is a fixed linear combination of entries of \(K_j\) and their complex conjugates at the evaluation, with coefficients independent of \(j\) and bounded uniformly.
This holds before channel changes since \(Q^*\) uses the adjoint of the denominator corner of the original numerator and the off-diagonal links are drift terms.
It persists under bounded changes on both sides.
For the conjugated entries use the **adjoint in site space** of the bound on each scalar site matrix of the fitted defect, since \(W_j-Z_j-(1-\sigma_j)d_j\) is Hermitian.
For the rank version this needs no enlargement.
When \(C\in\mathscr I\) the linear functional \(L\mapsto v^a(L,T)\) on \(\mathscr Q_{\mathscr I}\) can be extended to all matrices with its bounded norm (20), and for \(T\in\mathscr T_{\mathscr I'}'\) do the same on \(\mathscr Q\).
More explicitly, with \(E_j=W_j-Z_j-(1-\sigma_j)d_j I_n\), write \(K_j=\sum_\nu b_\nu k_{\nu j}\) as in [the fitted shift calculation (7)](Yin_C_F0586_v1.md#field).
There \(\sum_j E_j\otimes k_{\nu j}\) has rank at most \(r_n=o(n)\) up to norm \(C n e_*\) on **all** sites by the definition of \(e_*\) and the inequality \(\|H_\nu+\Phi(d)_\nu\|\le C n e_*\).
Use these bounds on the individual site matrices and the fixed number of channel entries to get the same conclusion with rank \(O(r_n)\) and norm \(C' n e_*\) for \(\sum_j E_j\otimes A_j\).
It also holds for \(\sum_j E_j\otimes B_j\), which is the negative transpose of this matrix because \(E_j^{\mathsf T}=-\sigma_j E_j\).
The norm loss is at most \(n^C e_*(H_0'+\theta e^{C h})\), as needed by (18).
Substituting (23) for the terms with shifts leaves the repeated discrepancy for the two shifted drifts.
Its multiplicity \(n\) gives the claimed bound on that channel discrepancy.

<a id="units"></a>
## Moving the middle matrix units between the two arguments

Consider the combined tuple \(N\) with diagonal summands \(A,B\) and the shifted drifts just defined.
Take a simultaneous substitution \(\mathcal U\) with fixed auxiliary matrices, invertible before the small shifts.
The individual normalized algebras and four spaces above are unchanged by the drift shifts.
This follows directly by substituting the linear combinations in the generators and using [independence of substitution](Yin_C_F0653_v1.md#flip).
Their individual middle ideals are unchanged too.

Here are explicit choices of simultaneous maps, with bounded coefficients in fixed-length words.
In the fixed coordinates first multiply the plus middle output by \(G^{-1}\) and make the transposed change on the minus middle input.
The combined tuple still has the flip identity of [the transpose on the normalized algebras](Yin_C_F0653_v1.md#flip), including on the drift.
Put \(D_1=K_0+\sum_j d_j K_j,\ D_2=K_0+\sum_j \sigma_j d_j K_j\).
The plus and minus middle drifts are \(G^{-1}D_1,\ \tau D_2 G^{-\mathsf T}\), respectively, since \(D_1^{\mathsf T}=\tau D_2\).
By [the fitted equations (8)](Yin_C_F0586_v1.md#field), \(D_1G^{\mathsf T}-GD_2=O(h_*)\) and \(K_jG^{\mathsf T}=GK_j\) exactly on the noises.
The minus middle tuple therefore equals \(\tau\) times the plus middle tuple up to \(O(h_*)\) on the shifted drift and exactly on the noises.
The unshifted drift on the actual arrays need not have this error bound.
One can perform the following algebra calculation in these coordinates and express the resulting maps back in the fixed ones by (S7) of the flip calculation.

At zero shifts, \(G=I\), take a bounded word expression in the combined normalized input algebra for the pure middle selector in both orientations as in [the construction (S4)](Yin_C_F0653_v1.md#signed).
Use one unamplified block to represent it, allowing intermediate auxiliary blocks.
Evaluate the expression on the current combined tuple.
Its two middle diagonals are close to identity and its constant diagonal blocks close to zero uniformly on compact sets.
Replace this matrix by its spectral idempotent on the cluster near one.
More explicitly, use the product of the characteristic polynomials of the middle diagonal blocks and that of the other diagonal blocks.
The two are coprime with resultant bounded away from zero since they tend to powers of \(t-1,t\).
A polynomial of bounded degree equal to one modulo the first and zero modulo the second has bounded rational coefficients by the linear Bézout equations.
Its value \(e\) is idempotent by the characteristic polynomial, with the exact two diagonal prescriptions.
In each summand it belongs to its individual middle ideal.
Choose the new input basis by applying \(e\) on the old middle basis vectors and \(I-e\) on all the other ones.
The resulting changes are upper triangular with identity diagonal in the corresponding orders, uniformly bounded with their inverses.
Use the flipped transpose changes on output as in (S7).
Then \(e\) and the flipped output idempotent \(e_{\rm out}\) are pure selectors in the new coordinates.
This also gives the claimed bounded degree of the changes, since the drift shifts are scalar parameters and the matrix orders and word lengths are fixed.

For each plus middle output-to-input matrix unit take an expression in the combined space \(\mathscr R(N)\mathcal U^{-1}\) for its signed pair at zero shifts.
These exist by (S4).
Use the same bounded expression at the shifted tuple and sandwich by the new \(e,e_{\rm out}\).
After the described basis change this has exactly pure middle support in both components.
Its two entries there obey the factor \(\tau\) up to \(O(h_*)\), since the normalized input words on the two middle blocks agree to this precision and the inverse substitution contributes the factor \(\tau\).
The plus middle matrices form a basis with uniformly bounded inverse change since they tend to the original units.
By taking linear combinations obtain maps \(T=(T^+,T^-)\) that in the new coordinates satisfy
\[
              T^+=K(L),\qquad
              T^-=\tau K(L)+O(h_*)\|L\|                              \tag{24}
\]
with the error supported on the middle in the minus summand.
In particular this error belongs to the individual ideal space \(\mathscr T_{\mathscr I'}'\), after returning to the fixed coordinates.
Indeed the minus blocks of the same words also form a basis for all pure middle maps, since they tend to \(\tau\) times the original units.
Each has the minus input selector as a left factor.
Thus the exact targets on each side lie in the two individual ideal spaces with bounded coordinate changes, even when \(h_*\) is positive.
No estimate on the extension entries of either physical inverse has been used.

We also need a finite list of maps \(T\) that work for the drift in (24).
For the current combined tuple a map in (24) has \(eT=T\).
Its shifted drift image \(N_0 T\) is a bounded sum of noise images \(N_j T_j\), \(j>0\), where each \(T_j\) has a bounded word expression **through** the middle selector.
Here is a construction that does not require bounded inverses of a changing word basis on the full extension.
The selector \(e\) admits an expression in normalized words containing a noise with uniformly bounded coefficients.
Indeed at zero shifts the expression can use only such words by (S4).
The spectral idempotent polynomial can be taken to have zero constant coefficient by including an extra factor \(t\) in the second modulus.
Replace all normalized drift generators by
\[
             I\otimes E-\sum_{j>0}\mathcal U^{-1}
                                        (N_j\otimes U_j E).
\]
At amplification, left multiplication of the resulting words by \(\mathcal U\) cancels the inverse of the first noise generator after auxiliary units have been accounted for.
To spell out the auxiliary issue, an initial \(I\otimes E\) need not commute with \(\mathcal U\).
Instead represent the selected **channel block** of each word using its entries.
In the identity
\(\mathcal U(e\otimes I)=\sum_{j\ge0} N_j e\otimes U_j\),
one needs the range of the leftmost normalized noise generators before this multiplication.
Equivalently, on the amplified input use the following row calculation.
For a row \(\lambda\) on the combined output and any auxiliary row \(w\),
\((\lambda\otimes w)\mathcal U\)
multiplied by a normalized noise generator is a row of \(\lambda N_j\) in auxiliary coordinates.
When the first factor is \(I\otimes E\), replace
\((\lambda\otimes w)\mathcal U(I\otimes E)\)
by \((\lambda\otimes wE)\mathcal U\) plus the sum of \(\lambda N_j\otimes w(U_jE-EU_j)\) over the noises.
The drift contributes zero to that difference.
All the remaining factors are normalized algebra words.
Thus \(\mathcal U(e\otimes I)\) is a bounded sum of \(N_j\) times blocks of normalized words, now interpreted as an identity of matrices.
Subtract the noise terms to express \(N_0 e\) in that form.
Multiplying on the right by \(eT=T\) gives the asserted list, with the selector retained even if it is absent from the first part of a word.

<a id="move"></a>
### Consequences of the two restricted estimates

For a fixed basis \(s^{(a)}\) omit \(a\) from \(u,v\) in (22)–(23).
For every map \(T\) just constructed, including the maps needed for the drift, we claim
\[
             v(Q,T^-)=u(T^+ Q,I)+O(\theta e^{o(n)})\|Q\|
                         \qquad(Q\in\mathscr Q).                      \tag{25}
\]
All maps are written in the fixed coordinates and we use bounded targets.
Here are details on the restrictions in moving the factors.

Equations (23) include the drift of \(N\).
They say that an output-to-input composition on the right argument can be moved to the left argument, exchanging \(u,v\) at each step.
For a coefficient this is precisely
\(u(C,S B_j)=v(A_j C,S)+O(\theta e^{o(n)})\)
on unit inputs.
For the inverse substitution it follows by amplification and inversion.
In detail, for column indices \(b\) and row indices \(r\), use the pairing
\(\sum_b u(C_b,E_b)\)
on an auxiliary column and row of matrices and the analogous sum for \(v\).
Then (23) gives
\[
                 \sum_b u(C_b,(S\mathcal U_-)_{b})
                =\sum_r v((\mathcal U_+ C)_r,S_r)
                             +O(\theta e^{o(n)}).
\]
Here \(\mathcal U_\pm\) are the two parts of \(\mathcal U\), with channel entries acting on the indicated side.
Substitute \(C=\mathcal U_+^{-1}Q,\ S=E\mathcal U_-^{-1}\) and take single components.
This gives the required identity for a corresponding pair of inverse-substitution blocks.
Every operation in these identities respects the individual ideals on the two sides.
Auxiliary units only change the component indices.
Consequently a bounded expression for a compatible word may be moved at this cost provided the other part on the left always belongs to the plus ideal or the part remaining on the right always belongs to the minus ideal.
The flipped projector is also such a bounded expression, since transposed words use the substitution \(\sum N_j\otimes \sigma_j U_j^{\mathsf T}\), invertible by the flip, and the same inverse calculation applies.

For a word through \(e\), keep the factor \(e^2=e\) in the word.
Starting at its rightmost factor, first move the suffix through the right-hand copy of \(e\).
The remaining prefix still contains the other \(e\), so the second argument is always in the appropriate minus ideal.
Sum the expansion of the moved copy before expanding the remaining one.
Moving the first copy and the prefix now uses the plus ideal already on the left.
Iteration and linear combination prove (25).
In particular no bound was applied to either form with both arguments outside the tested ideals.

For a sparse right side \(f=f_{{\rm sp},i}^+\), (13), (20)–(22) and (25) give
\[
 \begin{split}
        (\mathcal D_i f)(T^-)
            &=\sum_k f^{[T_k]}(T^+ Q_k)+O(\theta e^{o(n)})\\
            &=f(T^+)+O(\theta e^{o(n)}).                              \tag{26}
 \end{split}
\]
Indeed the inputs \(f^{[T_k]}\) cost \(e^{Ch}\) in the chosen coordinates, and \(T^+Q_k\in\mathscr I\).
Replacing the site forms by the constant ones uses \(T^-\in\mathscr T'_{\mathscr I'}\) and (21) on the available sources.
The last equality uses \(\sum Q_k T_k=I\).
Apply (16) to (26), recalling the convention that \(f^-\) is the measured force including \(\upsilon\).
This gives for every available primary source site
\[
         |f_{{\rm sp},i}^+(T^+)+f_{{\rm sp},i}^-(T^-)|
                                      \le \theta e^{o(n)} .           \tag{27}
\]
The same conclusion holds on replacing the second matrix in (24) by exactly \(\tau K(L)\) in the new coordinates, by (18)–(19) and \(h_*\le\varepsilon\) in the current small-weight range.

On the primary supports the left side in (27) is
\[
        \left|\sum_r a_{r,i}^+ \rho_r T^+
                   +\sum_r a_{r,i}^- \upsilon_r T^-\right|,
\]
where \(a_{r,i}^\pm\) is the value of the scalar drive at \(i\).
These two scalar lists agree up to \(n^C\varepsilon\).
The discrepancy in (27) on replacing them by the first scalar list is at most \(n^C\varepsilon H_0'\) by (19).
A polynomially bounded left inverse of that list yields, for each axis \(r\),
\[
             |\rho_r T^+ +\upsilon_r T^-|\le \theta e^{o(n)} .         \tag{28}
\]
Here \(\rho_r T^+\) means the functional on the entries of the whole site matrix in axis \(r\), and similarly on the other side.
We have proved (28) for the indicated words and for the exact pair in (1), with the pullback convention above.
For the separate scaled targets it follows from (18)–(19).
If the tested quantity in (28) has been normalized to one, (19) ensures \(H_0'\ge n^{-C}\) up to a fixed factor.
Thus the restrictions on \(H_0'\) used after (20) cause no loss in that normalization.

<a id="fresh"></a>
## The lower bound on the actual fresh directions

Use the [internal candidates of the two-list interpolation](Yin_C_F0631_v1.md#fresh) in all active colors on the original sets.
These are different from the marks used for the exterior primary and secondary trials.
At row \(i\), column \(l\) and color \(j\) write \(d_{il,j}\) for the candidate difference in the current gauge.
The actual fresh vector in the two stacked equations is
\[
     b_{il,j}=\big(d_{il,j} A_j x_l^+,\,
                      \sigma_j\bar d_{il,j} B_j x_l^-\big).
\]
Except on \(o(n^2)\) ordered pairs we have \(|d_{il,j}|\ge1/(2n)\) and
\[
                   |\sigma_j\bar d_{il,j}/d_{il,j}-1|
                                               \le n^C\varepsilon .   \tag{29}
\]
Indeed the fixed centers in the one-color proof of (21) also cover these two candidates.
The first candidate law is dominated by a fixed multiple of the entry law and the second by \(C n u_{\rm cut}^2\) times that law, with \(u_{\rm cut}\to0\) the cutoff of the [internal sampling](Yin_C_F0631_v1.md#fresh).
Thus the expected loss off the deterministic erasures is \(o(n^2)\), and independent bounded concentration gives the same order almost surely.
The internal phases are permissible one-site data.
This estimate uses their actual marginal law before the interpolation, without conditioning the fresh selectors on (29).

Use as the derivative directions \(\mathcal U_0\) the following finite list, padded on each individual axis.

* Take the two coefficient images \((A_j T^+,B_j T^-)\) together for \(j>0\) for each pair in (24) and each map constructed for its drift.
  Include also the shifted drift images of the pairs in (24).
  The pure target in (24) may use the exact sign in place of its \(O(h_*)\) error by adding separate directions of the next kind.
* Include \(\zeta\) times the two separate fixed bases of the output ideals \(\mathscr L_{\mathscr I},\mathscr L'_{\mathscr I'}\), in the respective summands.
  At zero omit these directions.

We claim that for every fixed \(a>0\) one has, in the stage convention below, for all but \(o(n)\) rows and every output functional \(\lambda=(\lambda_+,\lambda_-)\),
\[
   \#\left\{l:\max_j |\lambda b_{il,j}|\ge
                  e^{-a n}\max_{U\in\mathcal U_0}|\lambda U|\right\}
                                               \ge \beta_{j(n)} n .   \tag{30}
\]
Here \(\beta_j>0\) is fixed at each stage and can decrease sufficiently slowly, and the columns in the count belong to \(O_0\).
To verify this it suffices to test the noise images.
For the drift use the bounded expressions from the preceding construction and the bounded separate expansion for its discrepancy at (24).
The separate bases can be tested using noise images of \(\mathscr T_{\mathscr I}\) and \(\mathscr T_{\mathscr I'}'\).
Indeed the input for an identity drive is \(\mathscr T_{\mathscr I}\), and (3) gives its output
\[
   \mathscr L_{\mathscr I}=\sum_{j>0} A_j\mathscr T_{\mathscr I}
                      \quad\text{with}\quad
   (\mathscr L_{\mathscr I})_l=U\mathscr I_l U^{-1}.
\]
The auxiliary \(\mathscr Q\) has the different role (4) in the transfer.

If (30) fails, one noise image among these tests has pairing bounded below by a fixed positive multiple of the right-hand maximum before its exponential factor, by the bounded expansions.
Normalize that pairing to have modulus one.
Use \(\rho=\lambda_+ A_j,\ \upsilon=\lambda_- B_j\) on the entire indicated stacks for this noise, with the normalization included on both rows.
For each remaining column \(l\) with the lower magnitude bound on the candidate and the strict upper bound in the failed test, division by \(d_{il,j}\) gives (5) at \(\theta=e^{-a n/2}\) with \(p_l=\sigma_j\bar d_{il,j}/d_{il,j}\).
Take \(p_l=1\) if the candidate is missing or zero.
The lost columns meet the count allowances [below](#order).
For a separate image the contradiction follows from (18)–(19).
For a common image it follows from (28).
This proves (30).
As usual all statements with a zero maximum on the right hold trivially.

<a id="rank"></a>
## The correction at many failed sites

We explain how (30) suffices even though the entries of \(W-Z\) on the old rectangle need not be small.
Take exact target corrections as in [equation (14)](Yin_C_F0631_v1.md#fresh), first for one common pair in (1).
For the separate directions use [the scaled interpolation](Yin_C_F0671_v1.md#prescription) and the passage to \(\zeta\) there.
Indeed the separate pullbacks of \(K(L)\) belong to the two target spaces of [the identity-drive restriction](Yin_C_F0626_v1.md#algebra), with bounded norms.
For \(\zeta>0\) their costs after multiplication by \(\zeta\) are at most \(e^{o(n)}\) by the scale comparison.
For \(\zeta=0\) they are zero targets.
For the common correction suppose there is a fixed \(\epsilon>0\) with prescribed norm cost \(e^{\epsilon n}\) failing on \(\eta n\) sites for the same fixed target matrix unit \(L\), common conditions and permitted additional rows.
Write \(v\) for the pullback of that pair, \(X_i=(X_i^+,X_i^-)\), and let \(W_i\) be the subspace of admissible axes.
Testing the single target gives a row \(\ell_i\) with \(\ell_i v=1\) and \(\|\ell_i X_i\pi_{W_i}\|\le e^{-\epsilon n}\).
Indeed if \(v\) is outside the range, take a row annihilating the range.
Otherwise for the minimum norm preimage \(y_i\in W_i\), the rule \(X_i y\mapsto y_i^*y/\|y_i\|^2\) on \(X_iW_i\) is well defined by orthogonality to the kernel and can be extended to the full space.
Adding \(v c_i\) at that site with \(c_i=-\ell_i X_i\pi_{W_i}\) gives the exact equation
\[
       \ell_i (X_i+v c_i)=t_i C_{\rm com}+t_i'Y_i ,
\]
where \(C_{\rm com}\) contains the common equations and deletions and \(Y_i\) denotes the additional rows.
First pass to a fixed deletion set by the finite union.
There is no bound on the norms of the multipliers \(t_i,t_i'\) or of \(\ell_i\).

We need \(\lfloor\tau_0 n\rfloor\) such sites for a fixed sufficiently small \(\tau_0>0\), independently of the stage count \(\beta=\beta_{j(n)}\) in (30).
Delete the bounded force supports from the failing sites.
By [the independent set argument for additional rows (20)](Yin_C_F0631_v1.md#changes), keep a set \(S_0\) of at least \(c n\) of them with no site used as an additional leaf by another site in \(S_0\).
Here \(c>0\) depends only on the failed fraction and the fixed support bound \(k_1\) for the additional rows.
For \(i\in S_0\) let \(F_i\) contain \(i\) and all its additional leaves.
The union of the \(F_i\) over the ultimately chosen sites must also be avoided by the fresh column set \(J_1\).
We explain why this is possible even for very small \(\beta\).

At the given stage fix all the data temporarily.
The sets of qualifying columns in (30) as the row and functional vary number \(n^{O(1)}\), by the [polynomial sign estimate](Yin_C_F0409_v2.md#signs) in fixed dimension.
Each has at least \(\beta n/2\) columns off the bounded supports and off the columns belonging to more than \(K=\lceil 4(k_1+1)/\beta\rceil\) of the \(F_i\), for large \(n\), since \(\sum_i |F_i|\le(k_1+1)n\).
For each such set choose a sublist of at least \(\beta n/(2(1+K(k_1+1)))\) columns with pairwise disjoint lists of incident \(i\)'s.
Indeed choosing a column removes at most \(1+K(k_1+1)\) columns by this rule.
Pick each \(i\in S_0\) independently with probability \(1/2\).
The events that the columns of one sublist avoid every chosen \(F_i\) are independent with probabilities at least \(2^{-K}\).
The exponential lower tail for their sum, followed by a union over all the qualifying sets, leaves at least \(\gamma_\beta n\) columns in each, for some \(\gamma_\beta>0\).
For instance apply exponential Markov to the negative sum and take half the lower bound on its expectation.
At the same time at least \(cn/4\) sites are picked, for some outcome at each large enough size in this fixed-stage argument.

Retain \(S_1\) of cardinality \(\lfloor\tau_0 n\rfloor\) among those sites, with \(0<\tau_0<c/4\).
Sample \(J_1\) at the later fixed fraction \(\lambda_1\), avoiding all \(\bigcup_{i\in S_1}F_i\) and the bounded supports.
The usual [fresh column selection](Yin_C_F0631_v1.md#fresh) keeps a positive fraction of qualifying columns in every test, for \(\lambda_1<\gamma_\beta/2\).
Again this is existence on the frozen witness by hyperplane sampling with a relaxed threshold.
The probability estimate will take a union over the possible sets instead of conditioning on their selection.

Use [the common sample of columns and graph maps](Yin_C_F0631_v1.md#pilot).
The spans at retained rows contain \(\mathcal U_0\) by (30), with the corresponding lower count after sampling.
In detail take the stabilized pair of decreasing support fractions there.
At each retained row a small deletion leaves a span \(\mathcal B_i\) whose every nonzero functional is nonzero at a fixed positive fraction of the columns.
The deletion fraction is chosen below the surviving qualifying count, giving the containment by annihilators.
The common sample of \(K_0\) columns then spans \(\mathcal B_i\) at all but the tolerated fraction of rows.
Write \(r_i=\dim\mathcal B_i\), take a coordinate extraction \(\pi_i\) isomorphic on \(\mathcal B_i\), and let \(N_i\) be the graph annihilator of rank \(D_*-r_i\) from that proof, where \(D_*=2b d^2\).
These spans have positive dimension, since the mark has a nonzero middle coefficient and the target list includes a basis of paired units.
The [adaptive table estimate](Yin_C_F0631_v1.md#tables) uses only the two counts, the small deletion and these spans.
Take the fresh derivative exponent \(a\) sufficiently small compared with \(\kappa=\epsilon/16\), for instance \(a=\epsilon/2^{12}\).
The directions are in a fixed-dimensional list with arbitrary common coefficients, including the scalar \(\zeta\).
Their coordinates are permitted as extra fixed-count parameters in the adaptive comparison, frozen at their values for each witness before testing the other tables.
The argument of [the scaled interpolation](Yin_C_F0671_v1.md#prescription) does not condition on this parameter.
For the graph maps and the common channel changes take bounded-degree formulas or extra fixed-count parameters.
The true fresh variables remain in the original coordinates.

For fixed index sets expose the old data of [the table argument](Yin_C_F0631_v1.md#rank).
In particular the unforced selectors on \(I\) to \(J_1\) are independent at the selected intensity, with \(I=O_0\setminus J_1\).
Write \(\mathbb H\) for the actual stacked pencil of the two orientations and \(\mathbb H^0_{I,J_1}\) for its cross coefficients using the first candidates except for forced marks.
The witness has old expressions
\[
        z_i^0=\big(F_*-\mathbb H_{I,I}x_I
                         -\mathbb H^0_{I,J_1}x_{J_1}\big)_i
              =\sum_{(l,j)\ {\rm unforced}}\chi_{il,j}b_{il,j}
\]
on the retained rows, with \(\chi_{il,j}\) the internal selectors.
Here \(F_*\) allows arbitrary coefficients on the original omitted and Gaussian columns and arbitrary entries on the bounded supports, using \(o(n)\) variables.
No columns of the second preparation are needed.
The table estimate uses \(M_i=\binom{L_0+r_i}{r_i}\) independent copies per row at fixed interpolation degree \(L_0\).
On each good interpolation row every selected fresh term is in \(\mathcal B_i\), so \(N_i z_i^0=0\) and \(\pi_i z_i^0\) is exactly the corresponding node in the table.
The determinant derivative bounds there use directions \(\pi_i\mathcal U_0\).

For the old equation on \(I=O_0\setminus J_1\), insert arbitrary common corrections at \(S_1\) in all \(b\) axes.
The image under the two old pencils is the sum of three linear maps of the scalar correction entries.

1. Use the actual centered letters \(W_j-d_j\) on both sides, with the shifted drifts.
   Every row is a combination of the paired directions of \(\mathcal U_0\) and the separate scaled directions correcting the \(O(h_*)\) term of (24).
   The coefficients are at most a polynomial times the maximum correction entry by the ordinary norm bound and \(h_*/\zeta\le C\) at positive weight.
   At weight zero the exact pairs already agree.
2. On the second side replace those centered letters by \(Z_j-\sigma_j d_j\).
   The difference has rank \(o(n)\) up to norm \(n^C\varepsilon\) on the entire site space, by the same fitted defect calculation as for (23).
   More precisely the defect of this **pencil** has that rank and norm decomposition, with no assertion for a single letter.
   Indeed the difference is the restriction of \(-\sum_j E_j\otimes B_j\) from the shifted drift calculation.
   Applying this to a fixed target in every axis and its \(d\) columns multiplies the rank loss by at most \(bd\).
   Separate a small-norm part whose outputs belong to the separate output ideal.
   Indeed the entire difference has its rows in that ideal, so one can project the rank approximation and the norm error onto this ideal without increasing either bound.
   These rows are sums of the separate directions with coefficients at most a polynomial times the maximum correction entry, including when \(\varepsilon=0\) by taking the norm part zero.
   If \(\varepsilon>1\) use the ordinary polynomial norm instead and \(\zeta=1\).
3. The remaining map has rank \(r'=o(n)\).
   It may have unrestricted norm.
   The same decomposition applies after all row and column restrictions.

The first two maps are killed in the \(N_i\) equations, and in the projected node coordinates their coefficients along the listed directions have just the bounds obtained above.
To annihilate the third map **exactly**, choose independent columns of it of maximum volume, at most \(r'\) columns in total.
Leave out of the scalar equations involving \(\ell_i\) every site of \(S_1\) containing a chosen column.
On the other sites of \(S_1\) use the entries of \(c_i\) above.
Use the chosen columns to cancel their full third image, and keep every other unassigned entry zero.
The maximum absolute coefficient needed is at most \(b n e^{-\epsilon n}\) by the volume choice.
The corrections never change any \(Y_i\) for \(i\in S_1\) since all additional leaves avoid \(S_1\).
They also leave \(x_{J_1}\) unchanged.
Thus (18) of the rank comparison holds exactly in the complementary equations and with errors smaller than \(e^{-4\kappa n}\) in the listed derivative directions in the node equations.
No norm of a graph inverse or of a rank approximant multiplies an error.
This argument applies at \(\varepsilon=0\) even if the fresh spans omit all separate directions.

For the elimination of old variables use the coefficient matrix of the \(N_i\) equations on the original variables \(x_I\).
By the rank bound preceding (19) in [the two-orientation count](Yin_C_F0631_v1.md#rank) its rank is at least
\[
           \sum_{i\in I_0} (D_*-r_i)
                      -D_*(|T_0|+|J_1|)-o(n),
\]
where \(I_0\) denotes the good interpolation rows there.
Indeed the full pencil has nullity \(o(n)\) on the regular sets by [the uniform rank bound](Yin_C_F0626_v1.md#variables) and transposition.
The displayed estimate deletes the other columns and projects the remaining rows by the surjections \(N_i\).
Its restriction to all changing coordinates along the target at \(S_1\) has rank at most \(r'\).
Retain only linear combinations of its rows annihilating all those columns, losing at most another \(r'\) in the rank bound.
To obtain them choose a pivot minor of that restricted matrix and subtract the pivot rows from the other rows in the amounts given by the minor.
There is no need to specify the actual rank decomposition of the third map in any elimination formula.
The new row combinations have rational coefficients of polynomial degree in the fixed graph and target parameters, including the common sample of \(K_0\) columns and their conjugates.
All the equations remain linear in the old variables, and none of the pivot expressions uses a changing coordinate.
This proves exactly the independence needed to solve the \(b\) scalar row equations per remaining changed site, including the additional leaves.
Use a basis containing \(v\) on every axis at the changing sites.
The entries of \(\ell_i\) other than \(\ell_i v=1\) cost \(2d^2-1\) variables there and the right multipliers of the common and additional equations cost at most \(s_0+m_0+s_1\).
Substitute the corrected matrices as the old variables, using these equations to eliminate the designated entries directly.
The errors \(c_i\) themselves are not variables in these formulas.

Consequently the saving in the old variable count preceding (19) there is at least
\[
       (b-2d^2+1-s_0-m_0-s_1)(|S_1|-r')-r' .
\]
This is at least \(\tau_0 n-o(n)\).
All pivot choices just described are subsets of lists of length \(O(n)\), costing \(e^{O(n)}\) independently of the table degree.
For the conditional argument the ranks of the exposed complementary equations and their restriction to the target columns are imposed as old-data tests with fixed sufficiently small rank fractions in place of \(o(n)\).
In the relaxed event retain the original fresh column variables, list and span tests, the unmodified node equations on the selected rows, and existence of a correction obeying the exact scalar equations on at least \(|S_1|-r'\) sites.
Require that the correction preserve the complementary equations and give the indicated directional errors, and impose the two ranks for all required good-row subsets.
One may express the correction requirement before drawing any other table by requiring its old image on every retained row to be a small combination of \(\mathcal U_0\).
This was proved above even on rows which will fail the interpolation test.
The event needs no computation of the fitted defect or of the low-rank map on a resampled member.

For clarity suppose the conditional probability of relaxed witnesses is at least \(e^{-A n}\) for a prescribed large constant \(A\).
The word count and uniform table test of [the rank comparison](Yin_C_F0631_v1.md#rank) give a table with at least \(e^{-(A+1)n}\prod_i M_i\) successful words and at most \(\delta n\) further rows lost per witness.
Keep common discrete pivots, corrected site subset and good rows \(I_0\), then pass to words separated on \(\delta n\) good rows.
The logarithm of the evaluation rank of the products of [the weighted cardinal polynomials](Yin_C_F0626_v1.md#weights) is at least
\[
             \left(\sum_{i\in I_0}r_i-2D_*\delta n\right)\log L_0-C_1 n.
\]
Indeed the prescribed node errors after correction give the off-diagonal ratios at most \(e^{-4\kappa\delta n^2}\) in that argument, using only coefficients in the derivative directions.
By the saving above, after taking the fractions of omitted and lost rows and of fresh columns small enough there are at most
\(\sum_{i\in I_0}r_i-\tau_0 n/2\)
old complex variables.
No conjugates of these variables occur.
The elimination is linear until the scalar substitutions and has bounded degree in the old variables after them, independently of \(L_0\).
Thus their total degree in the cardinal products is \(O(L_0 n)\), as in (19) of the rank comparison.
The extra row elimination only affects degrees in fixed-count parameters, which stay polynomial in \(n\) and contribute \(O_{K_0,L_0}(\log n)\) in logarithmic dimension.
The \(O(D_*\lambda_1 n)\) fresh column variables and their conjugates have total degree \(C_{L_0}n\) independent of the later \(K_0\), since the common sample is counted separately.
Their logarithmic count is below \(n\) for sufficiently small \(\lambda_1\).
The log rank is therefore at most
\[
          \left(\sum_{i\in I_0}r_i-\tfrac12\tau_0 n\right)\log L_0
                                +C_2 n+O_{K_0,L_0}(\log n).
\]
The constants \(C_1,C_2\) are independent of \(L_0\).
Take \(4D_*\delta<\tau_0/16\), then \(L_0\) sufficiently large and finally \(\lambda_1\) sufficiently small.
The bounds contradict each other.
This proves the desired conditional rate, which pays for the exponential set and assignment counts when \(A\) is taken large enough in advance.
Testing a fixed basis and summing the solutions gives (1) with the claimed cost.
For deletions varying by site use the finite union over deletion sets.
For [the reverse exchange averaging](Yin_C_F0664_v1.md#exchange) use the same conditional bound for a prescribed assignment of exchanges on the selected sites.
The choice of \(J_1\) avoids all of their leaves.
The full records of these pairs, including the exterior marks, are therefore exposed outside the fresh rectangle and are independent of its data for each fixed choice of index sets.
For clarity, in a secondary cut the eligible rows have at least \(n/20\) neighbors and between \(b_n/50\) and \(2b_n\) present marks.
Choose one present mark uniformly to remove, then a neighbor uniformly among positions free after removal, as in [the average test (1)](Yin_C_F0630_v1.md#exchange).
The conditional weight of a specified nonidentity exchange is at most \(C/(n b_n)\) times its required present mark indicator.
If the average of failures exceeds a fixed tolerance for a single witness, drawing exchanges independently given that witness gives a fixed positive fraction of failed rows with probability bounded below.
In the union over those rows and the ordered pairs, each selected row costs at most
\[
                       n^2\frac{C}{n b_n}\frac{b_n}{n}=C .
\]
Indeed the required marks are on distinct edges and the relaxed interpolation bound remains valid conditional on their records.
Drop other constraints on the exterior graph and the actual sample after this weight bound.
The exponential rate of the conditional bound pays for these factors and all selected sets.
This proves the asserted average with the same order of the choices as for (1).

<a id="order"></a>
## Order of the choices

We specify the schedules, since the rank estimate for (11) has to precede the selection of the enlarged output space.
All original scalar counts, observed inverse comparisons and interpolation tests up to (10) and (17) use only \(O_0,T_0\) and their allowed forcing spaces.
In particular their conclusions can be imposed on all solutions meeting the original requirements, without needing to know which solutions will pass the later restrictions.

1. Choose fixed counts, chart exhaustion and the original ordinary and Gaussian preparations first.
   At stage \(j\) use \(\delta_j=(j+1)^{-3}\) in [the rank schedule](Yin_C_F0586_v1.md#schedule).
   Take the positive count allowances for (17) at \(\alpha=\delta_j\) on the first \(j\) chart and width tests.
   At the same stage require all rank errors of (7), (8), (11) to be at most \(\delta_j n\), and all exceptional fractions of the transfer and validation to be at most \(1/j\), reducing the input fraction in (5) if necessary.
   These conclusions at fixed output tolerances follow by the [selection of violations](Yin_C_F0671_v1.md#transport).
   Indeed a failure for every smaller input fraction would give a sequence with \(o(n)\) exceptional sites in (5) satisfying growing lists of the eventual tests at rational tolerances, contradicting (7)–(11) or (17).
   The precisions are \(\theta e^{C h}\) with a fixed sufficiently large \(C\) per test, since the norm losses after the two transfers are polynomial through (11) apart from (6) and the threshold for setting a map to zero.
   Increase \(C\) to absorb any fixed factors.
   These choices precede the particular laws of the additional one-site records, by the conditional estimates after deleting the incident site.
   The compactness argument for (20) applies along every sequence with these errors tending to zero in fraction.
   All finite rank strata, constraints and witness choices use the [real quantifier convention](Yin_C_F0583_v1.md#convention).
2. Choose \(\beta_j\) in (30) below half that input fraction and tending to zero.
   For each fixed stage, arrange the table estimates at the first \(j\) fixed target exponents and site tolerances.
   Choose \(\tau_0,\delta\) for the sampling and rank deficit at each such test independently of \(\beta_j\), using the disjoint incidence lists in [the selection of \(S_1\)](#rank).
   Then take the desired probability exponent, table degree, fresh column fraction and the finite support thresholds and intensities in [the interpolation order](Yin_C_F0631_v1.md#rank).
   In particular the fresh column fraction can be below \(\gamma_{\beta_j}/2\) no matter how small this number is at that stage.
   The allowed upper fraction on the ranks in the interpolation depends on the fixed \(\tau_0\) and dimensions.
   Every \(o(n)\) rank error will eventually meet it for that test.
   At each stage use only a fixed number of one-site phase lists per site.
   On all but \(n/j\) rows require the **magnitude** cutoff \(|d_{il,k}|\ge1/(2n)\) in every color \(k\) to fail at fewer than the remaining half of the permitted fraction.
   This is available at the selected fixed choices by the original sampling before thinning.
3. Choose deterministic starts sufficiently late for the preceding tests, with summable stage exceptions.
   More explicitly, for each fixed stage the almost sure eventual statements on any of the chosen couplings give tail failure probability below \(2^{-j}\) in total when that stage starts sufficiently late.
   One may couple the additional sampling by drawing the internal and exterior records conditionally independently given the actual entry, independently over unordered pairs and colors within a size.
   This just realizes the required marginal experiments together.
   For the conditional interpolation bounds use their original experiments at the selected fixed choices, taking the starts late enough also for the finite choices and the polynomial factors \(n^{K_0}\) at that stage.
   No input tests for the actual sample are imposed by conditioning the resampled tables on them.
   This fixes the rank rates for [the finite-dimensional preparation](#thin) and for \(e_*\) **before** constructing the extra output spaces.
   Use \(\lceil\delta_{j(n)} n\rceil\) for each scalar block of (11) and the diagonal errors of (8) after replacement.
   For \(e_*\) use \(p_0\lfloor\delta_{j(n)} n\rfloor\) from the cited schedule, where \(p_0\) is the complex dimension of the span of the noise coefficient entries.
4. Now perform the finite-dimensional preparation and [the level-independent fit](Yin_C_F0586_v1.md#field) at these rates.
   The directions \(\eta_{\cdot k}\) were fixed by the laws alone.
   The enlarged ordinary estimates use a fixed number of such directions and the fixed system \(V\), independently of the stages.
   The [exclusion of fits](Yin_C_F0586_v1.md#independent) permits \(e^{o(n)}\) losses in (18) by taking each fixed positive area exponent after these choices.
   The phase estimate (29) is needed with a different count from the magnitude test.
   Apply (5), (7) and (17) with the actual candidate phases at every nonzero candidate, retaining any phase at a missing one.
   In obtaining (5) from a failure of (30), the losses are just the count \(\beta_{j(n)}n\) and the magnitude exceptions specified in step 2.
   Only at (22) do we use closeness of \(p_i\) to one, and there \(o(n)\) further exceptions are harmless.
   The one-color fixed centers give (29) off \(o(n^2)\) pairs with no rate by their probability bound and the uniform candidate domination.
   Discard the \(o(n)\) rows with more than the square root of that fractional loss.
   No rate relative to \(\beta_{j(n)}\) is needed for the phase errors.
5. The preceding argument excludes failure of (1) at \(e^{\epsilon n}\) for each fixed \(\epsilon>0\) and site or reverse tolerance, almost surely off area tending to zero.
   The common exceptional levels may be taken to be the discarded levels of (18) plus the finite exclusions on each patch, since all subsequent implications are simultaneous on its retained levels.
   Equivalently one can take a deterministic diagonal choice of the subexponential cost and vanishing site and reverse tolerances, taking summable tail probabilities for fixed rational area tolerances on successive compact patches.
   This last choice does not change any experiment or rank schedule.

<a id="base"></a>
## Applying the prescription on the alternative member

Write \(G_s\) for the bordered inverse in the new coordinates at the base member \(s\) and \(G_{t'}\) for that at an alternative \(t'\) as in [the two cuts](Yin_C_F0664_v1.md#axes).
These inverse subscripts distinguish them from the channel matrix \(G\).
Take the same border width at the two members.
Put \(A=\widetilde A_*,\ \sigma=\sigma_*\) here, and write \(K_+=K(L),\ K_-=\tau K(L)\) for a fixed matrix unit \(L\) on the middle factor.
For a grouped primary direction \(y\) at \(h\) use
\[
       \alpha(y)=\sum_{r,l} y_r d_{hl}^{(r)} A\pi_l,\qquad
       \beta(y)=\sum_{r,l} y_r\overline{d_{hl}^{(r)}} I_l A
\]
with disjoint nonempty supports in the available leaves, signed changes within each group, and \(I_l,\pi_l\) the physical inclusion and extraction.
Take the identity-drive lists on the alternative
\[
       x_i^{+,r}=\pi_i G_{t'}\sum_l\overline{d_{hl}^{(r)}}I_l,\qquad
       x_i^{-,r}=\pi_i G_{t'}^{\mathsf T}\sum_l\sigma d_{hl}^{(r)} I_l .
\]
Their equations have the asserted supplementary spans by [the border calculation](Yin_C_F0631_v1.md#gaussian).
The least stretches are at least \(1/(3n)\) by disjointness and the candidate magnitudes.
The force discrepancy bound holds by [the retained edge bound (3)](Yin_C_F0586_v1.md#statement) whenever \(u_n\le \varepsilon(t')\), imposed before selecting the positive-probability event.
We use this test on each member involved.
In particular a very small value at the base does not impose a lower bound at an unrelated sample.

In these coordinates
\[
        \pi_i G_{t'}\beta(y)=(X_i^+ y) A,\qquad
       (\alpha(y)G_{t'} I_i)^{\mathsf T}=\sigma(X_i^- y) A^{\mathsf T}.
\]
Thus (1) gives the two outputs \(K_+ A,\sigma A K_-^{\mathsf T}\) in the orders of [equation (6)](Yin_C_F0664_v1.md#axes) and also their separately weighted versions.
The additional conditions \(\alpha(y)G_{t'}v_0=u G_{t'}\beta(y)=0\) are the same fixed channel operations on the responses at the two secondary leaves.
They use at most \(2d^2\) rows in the averaged assertion.

### Signed and separately weighted observations

Use [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) at a secondary product of positive mass bounded below, with the same eligible degrees, positive fraction, equal-width labels and reverse tolerances as in [the common member argument](Yin_C_F0664_v1.md#leaves).
Take the score at every center of a member to be its \(\zeta\).
This is a level-independent function of the unordered configuration.
Use [the primary cube bound (8)](Yin_C_F0664_v1.md#derivative) on that event, with the common equations from the alternative there and with the required bounded deletions, for a fixed finite list of primary sites \(h\).
For a disk \(D\) suppose \(M_1+|p(N)|M_0\le e^{t+5g_0}\) on the base outside its allowed exceptional set, with \(g_0=n/(\log n)^6\) and \(t\) constant on the disk, as in that argument.
The reverse test asks for the three prescriptions at the alternative simultaneously on those lists outside relative area \(\lambda_0\) per exchange.
This is the same averaged test with the exceptional level area charged as a failure.
When using a disk cover of bounded overlap one may omit disks of total area tending to zero by [the integrated reverse comparison](Yin_C_F0671_v1.md#limit).
At a fixed disk the implication below only needs the stated positive mass and the reverse tolerance on the event.

In fact there is one replacement leaf \(l'\) such that a fixed positive fraction of the base members \(s\) in the event each have at least \(c n b_n\) distinct marked pairs \(i,l\) admitting the required exchange to \(l'\), with \(\zeta(t')\ge\zeta(s)\).
The fractions are measured by the conditional product law given the event.
To see this take a fixed lower bound \(r_0>0\) on the return mass from (3) of the positive return estimate and reverse tolerance at most \(r_0/8\).
Reversibility and the score order leave average passing nonidentity mass at least \(r_0/4\) for large \(n\), as in that proof, with weight \(1/n\) per center.
Each specified replacement at a specified marked pair costs at most \(C/(n^2 b_n)\) in this average over centers and exchanges, by the degree and neighbor bounds.
For each \(s\) let \(N_s(v)\) count passing marked pairs with replacement \(v\), including the score and membership tests.
Thus
\[
          \mathbb E_s\sum_{v=1}^n N_s(v)
                          \ge r_0 n^2 b_n/(4C)
\]
under this conditional law.
Some \(l'\) has expectation at least \(r_0 n b_n/(4C)\), and \(N_s(l')\le 2n b_n\) by the upper degree condition on eligible centers.
Taking \(c=r_0/(8C)\) proves the assertion.
Fix any such base and these exchanges across \(D\).
Write \(d,d'\) for the two directed increments from \(s\) to \(t'\) at \(i,l\) and \(i,l'\), using \(d\) just for the first weight in this paragraph.
Put \(r=-d'/d\).
In the notation \(x_{\nu,l}=\pi_l G_s f_\nu,\ y_{\nu,l}=b_\nu G_s I_l\) of the cube bound, define
\[
 \begin{split}
        U_{h,l}&=\sigma\sum_\nu p_\nu y_{\nu,h} A K_-^{\mathsf T} A x_{\nu,l},\\
        V_{h,l}&=\sum_\nu p_\nu y_{\nu,l} A K_+ A x_{\nu,h},\\
        Y_{h,l}&=U_{h,l}+\sigma V_{h,l}.
 \end{split}
\]
Thus \(Y\) is precisely [the signed observation (10)](Yin_C_F0664_v1.md#derivative) with the current physical maps.
Use both orders of the resolvent identity in that calculation, once for each of the three targets.
The common equations kill the two direct terms on \(t'\).
Writing \(G_{t'}^{-1}-G_s^{-1}=I_i u+v_0\pi_i\), the additional rows kill the terms with \(\alpha(y)G_{t'}v_0\) and \(uG_{t'}\beta(y)\).
This leaves
\[
 \alpha(y)G_s f_\nu=\alpha(y)G_{t'}I_i uG_s f_\nu,\qquad
 b_\nu G_s\beta(y)=b_\nu G_s v_0\pi_i G_{t'}\beta(y).
\]
The row \(u\) uses \(d,d'\) on its two leaves and the column \(v_0\) uses \(\bar d,\bar d'\).
For the two separate targets scale just one of these identities by the weight and set the other response to zero, using \(\tau L\) in the second orientation when needed.
After division by \(d\), on the simultaneous passing points,
\[
\begin{split}
    |U_{h,l}-rU_{h,l'}+
             (\bar d/d)(V_{h,l}-\bar r V_{h,l'})|&\le e^{t+o(n)},\\
    \zeta(t')\max\{|U_{h,l}-rU_{h,l'}|,
                            |V_{h,l}-\bar r V_{h,l'}|\}&\le e^{t+o(n)} .
\end{split}
\]
These bounds absorb the polynomial inverse increment and the subexponential prescription cost.
Since \(|\bar d/d-\sigma|\le n^C\zeta(t')\) on each retained increment by \(u_n\le\varepsilon(t')\) and the trivial bound two at weight one, subtraction gives
\[
 \begin{split}
       |Y_{h,l}-rU_{h,l'}-\sigma\bar r V_{h,l'}|&\le e^{t+o(n)},\\
        \zeta(s)\max\{|U_{h,l}-rU_{h,l'}|,
                            |V_{h,l}-\bar r V_{h,l'}|\}&\le e^{t+o(n)} .
 \end{split}                                                         \tag{31}
\]
At weight zero on the alternative the phase difference vanishes and the base weight is zero.
In particular (31) uses no division by a positive lower bound for either weight.
The two ratios \(r,\bar r\) need not coincide.

### One set of leaves for the three observations

Here is a version of [the disk selection](Yin_C_F0635_v1.md#directions) for the two different coefficients of the prediction in (31).
Outside the base exceptions and further relative area \(2\lambda_0\), at least half the marked pairs satisfy (31) simultaneously for all the indicated \(h\), by Markov's inequality.
Each pair's list of residuals in (31) has a common denominator \(q_D\) independent of the pair and primary site, with numerator and denominator of expression degree \(O(n)\).
Indeed the inverse entries are cofactors divided by the determinant, the list uses bounded products, the channel changes have bounded expression degree, and \(r,\bar r,\zeta(s)\) are level-independent.
Use only nonsingular levels and clear any fixed poles.
For the vector of all these numerators on one pair apply [the local oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) on \(D\) with \(2D\) inside the regular chart, radius fraction \(3 n^{-1/100}\) and threshold \(g_0\).
The relative area where the supremum on that neighborhood exceeds \(e^{g_0}\) times the value in norm is \(O(n^{-1/200}(\log n)^6)\) per pair.
An identically zero vector satisfies the bound everywhere.
Use the same test for \(q_D\).
By averaging over the fixed pairs, outside a further relative area \(o(1)\) at least one quarter of them pass both (31) and the numerator test, and the denominator test holds.

Cover the disk by \(O(n^{2/100})\) disks of relative radius \(n^{-1/100}\).
In each meeting the retained set choose one point and the successful pairs there.
On the [small leaf set incidence event](Yin_C_F0635_v1.md#count) these pairs have at least \(\eta' n\) distinct leaves for a fixed \(\eta'>0\).
This event uses independent retained marks before conditioning on the positive event and is imposed on its members.
For each such leaf retain one of its pairs.
At every retained point in that small disk, (31) still holds on these chosen pairs with a further factor \(e^{2g_0}\).
Use the numerator test at the chosen point and the denominator test at the point under consideration.
In particular on the resulting fixed leaf set \(J\), the vectors
\[
        (Y_{h,l})_{l\in J},\qquad
        \zeta(s)(U_{h,l})_{l\in J},\qquad
        \zeta(s)(V_{h,l})_{l\in J}
\]
all have distance at most \(e^{t+o(n)}\) to the same subspace of dimension at most two.
Take the span of \((r_l)_{l\in J}\) and \((\bar r_l)_{l\in J}\), with the fixed chosen ratios.
By (31) their scalar coefficients for \(Y\) are the two fixed replacement values \(U_{h,l'}\) and \(\sigma V_{h,l'}\).
The \(\sqrt n\) norm loss is absorbed in the exponent.
The list of possible individual pairs of a leaf set and a space has cardinality \(\exp(O(n\log n))\) independently of the probe values, since each leaf can be omitted or assigned a center and a replacement leaf with the ratios determined by the exterior candidates.
This supplies the derivative observations at a common base under the specified return and cube hypotheses.

<a id="limits"></a>
<a id="example"></a>
## An atomic example with a positive weight below every exponential

Take [the three-channel alternating realization](Yin_C_F0642_v1.md#example) with \(Q=W_4\), retaining its sparse fourth letter, zero diagonals, independence and Hermitian reflection.
Use independent fair signs divided by \(\sqrt n\) in the strict upper entries of the first three colors, multiplying those in the first by \(\exp(\mathrm i\theta_n)\), where \(\theta_n=e^{-n^2}\).
The normalization and (L-off), (D-trunc) persist.
The coefficient arguments there still give strict expansion and inequivalence to constant tuples, with \(\tau=-1,\ \sigma_1=\sigma_2=\sigma_3=1,\ \sigma_4=-1\).
The phase distance tends to zero by the identity trial.
The fourth letter is singular at every odd size and has at least \((1-o(1))\sqrt n\) zero columns in probability by the same variance estimate.
Its only strict factor is noisy.
No exact signing is possible at large sizes.
Indeed on the complete graph the second color must retain positive sign by considering a triangle, so the squares of all gauge entries must be identical.
This keeps the first color oblique.

Mark color two.
If \(\lambda_i\) are the entries of the first site gauge, the median ratios in color two are exactly \(\lambda_i^{-2}\lambda_l^2\), since every nonzero difference has that ratio of conjugate to original.
The quantile minimum in [the second gauge](Yin_C_F0584_v1.md#phase) is zero.
One row with at least \(0.99n\) exact neighbors forces at least that many of the minimizing phases to be a common scalar times \(\lambda_l^{-2}\).
The coordinate medians therefore give precisely this formula at every site.
The total gauge has constant square and only changes the independent signs.

Use the real constant form in the cited example and a real permutation congruence for the marked block.
The noise coefficient span in the scale construction has basis \(1\).
The single numerical defect matrix before fitting a constant is
\[
                    (W_1-W_1^{\mathsf T})\otimes K_1 .
\]
On the rectangle of the first \(\lfloor n/2\rfloor\) rows and the last \(\lfloor n/2\rfloor\) columns, its block on one nonzero entry of \(K_1\) is \(2\mathrm i\sin(\theta_n)\) times a rectangle of independent signs divided by \(\sqrt n\), up to a sign.
The rectangle is unchanged by any fitted constant.
Its normalized sign matrix has squared Hilbert–Schmidt norm \(\lfloor n/2\rfloor^2/n\) and eventually bounded operator norm almost surely by [the sign matrix norm estimate](Yin_C_F0662_v1.md#frame) applied before rotation.
Hence a positive fraction of its singular values exceed \(1/3\), by summing their squares.
This proves \(e_*\ge c\theta_n\) for the sublinear rank allowance.
The full Hilbert–Schmidt bound gives \(e_*\le C\sqrt n\,\theta_n\).
At a minimizing constant \(H\), the same upper bound up to a fixed factor holds for \(\|H\|\), by multiplicity \(n\) of each singular value of the repeated constant.
Since only the fourth sign is negative, \(\Phi(d)=2d_4 K_4\) with \(K_4\ne0\).
The fitted shift bound therefore gives \(|d_4|\le C n^{3/2}\theta_n\).
The cleared coefficient errors defining \(h_*\) are polynomials in this shift vanishing at zero.
Thus almost surely eventually
\[
                     c e^{-n^2}\le\zeta\le C n^{3/2} e^{-n^2}.
\]

## Limit of the argument

The proof above uses (6) on the **whole** individual algebra.
If a strict denominator layer is noiseless, the stable estimate applies directly only to its stable ideal.
The identity and right multipliers in (13) can then fall outside this control.
A proof for those extensions would have to handle the transient terms in the measured lists.
No completion of the full Moore–Penrose comparison on arbitrary arrays is asserted here.

## Current assessment

[Selected decision](#decision-near-signs-reviewed)

## Assessment history

### Decision near-signs-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:11 |
| status | open |
| reason | The prescription uses the actual weighted lists and transports the middle selector on its individual ideals. The two transfers, deterministic schedule and return comparison await independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common and separate targets](#statement) | Both identity response lists, simultaneous data, the average test on exchanges, the observations at a common base and the scope and example below. |
| argument | [Combination and correction](#argument) | Whole argument through the output spaces, the two transfers, moving the matrix units, the rank test, schedule and application. |
| support | [Uniform output](#thin) | Finite dimensional family with thin errors. |
| support | [Individual representations](#regular) | Ideals, faithful actions and observed quotients. |
| support | [Comparison](#weights) | Scope of the two defect estimates. |
| support | [Selectors](#units) | Bounded words and prescribed middle targets. |
| support | [Rank](#rank) | Correction and simultaneous interpolation bounds. |
| support | [Schedule](#order) | Order of ranks, tests, exposure and areas. |
| support | [Actual observations](#base) | Reverse exchanges with the weight as score and the predicted values on the small disks. |
| support | [Example](#example) | Near signs and the numerical size of a positive defect. |
| support | [the singular Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Place of the two prescriptions in Axis B. |
| dependency | [unbordered physical pencil](Yin_C_F0621_v1.md#border) | Unbordered coefficient groups and the transverse border. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, coupling and qualitative hypotheses. |
| dependency | [two deterministic gauges](Yin_C_F0671_v1.md#statement) | Strict middle pencil, signs and gauges. |
| dependency | [the comparison of scales](Yin_C_F0671_v1.md#scale) | Marked block congruence and numerical comparison. |
| dependency | [the border calculation](Yin_C_F0631_v1.md#gaussian) | Pools and the original ordinary and transpose equations. |
| dependency | [the Gaussian schedule](Yin_C_F0623_v1.md#certificates) | Rate for the widths before omitting sites. |
| dependency | [the level-independent fit](Yin_C_F0586_v1.md#field) | Numerical weight, drift shifts and exact noise identities. |
| dependency | [the independent set argument for additional rows (20)](Yin_C_F0631_v1.md#changes) | Allowed assignments of extra rows and their sites. |
| dependency | [equation (6)](Yin_C_F0664_v1.md#axes) | Two ordered responses at the changed member. |
| dependency | [the reverse exchange averaging](Yin_C_F0664_v1.md#exchange) | Distribution and uniformity for the averaged assertion. |
| dependency | [selection of violations](Yin_C_F0671_v1.md#transport) | Two transfers of an approximate observation. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Counting possible choices of a low rank witness. |
| dependency | [the source projection](Yin_C_F0631_v1.md#transport) | Rank on an independent set of inputs. |
| dependency | [matching argument](Yin_C_F0545_v1.md#argument) | Selection of independent changes on a matching. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurability of finite dimensional choices. |
| dependency | [the construction (S4)](Yin_C_F0653_v1.md#signed) | Fixed pure simultaneous units at zero shifts. |
| dependency | [the transpose on the normalized algebras](Yin_C_F0653_v1.md#flip) | Flip on the normalized algebras and transformation of actions. |
| dependency | [left multiples argument](Yin_C_F0643_v1.md#actions) | Stable power when all diagonal factors carry noise. |
| dependency | [the evaluation on an actual column](Yin_C_F0670_v1.md#module) | Noise images for the left multiplication tuple. |
| dependency | [the stable power identity](Yin_C_F0657_v1.md#forcing) | Dual noise span through the right action. |
| dependency | [the identity-drive restriction](Yin_C_F0626_v1.md#algebra) | Ideal of the middle selector and the identity drive. |
| dependency | [minimal trace system](Yin_C_F0672_v1.md#residual) | Orbit coordinates of the minimal trace pair. |
| dependency | [the transport proof](Yin_C_F0670_v1.md#transport) | Transport on fixed physical tuples and regular sets. |
| dependency | [the identification of simple types](Yin_C_F0631_v1.md#notation) | Simple quotients of the column and row representations. |
| dependency | [the allowed lists](Yin_C_F0631_v1.md#row) | Permitted phases on the observed lists. |
| dependency | [the recurrence with residual](Yin_C_F0668_v1.md#scalar) | Control on every ordinary site. |
| dependency | [the finite vector test (18)](Yin_C_F0623_v1.md#spread) | Vector version of the ordinary test. |
| dependency | [the interpolation argument for transport](Yin_C_F0670_v1.md#count) | Transport interpolation of actual observations. |
| dependency | [the localized inverse estimate (3)](Yin_C_F0631_v1.md#observability) | Localized inverse for each orientation. |
| dependency | [the quantitative source calculation](Yin_C_F0675_v1.md#transfer) | Quantitative source test with bounded coefficients. |
| dependency | [weighted interpolation count](Yin_C_F0670_v1.md#interpolation) | Sampling real variables for the weighted interpolation. |
| dependency | [the later comparison of different strict types](Yin_C_F0675_v1.md#statement) | Joint estimates and dependence on the two strict types. |
| dependency | [the validation estimate (6)](Yin_C_F0671_v1.md#validation) | Rectangular validation of a sitewise relation. |
| dependency | [the second gauge](Yin_C_F0584_v1.md#phase) | Deterministic choice of phases. |
| dependency | [second ordinary preparation](Yin_C_F0586_v1.md#sites) | Further erasure containing the original omissions. |
| dependency | [the enlarged exterior tests (1)](Yin_C_F0419_v1.md#statement) | Translated output, with phases on omitted columns. |
| dependency | [finite row construction](Yin_C_F0622_v1.md#argument) | Fixed equations on the finite dual row spaces. |
| dependency | [the quotient step](Yin_C_F0622_v1.md#reconstruct) | Quotient and recovery with jointly injective noises. |
| dependency | [two-type vector test (2)](Yin_C_F0494_v1.md#statement) | Vector estimate on two site types. |
| dependency | [the omitted-site calculation](Yin_C_F0495_v1.md#omissions) | Free variables for the omitted sites. |
| dependency | [the cap reduction](Yin_C_F0494_v1.md#cap) | Reduction to bounded maxima before the second rectangle. |
| dependency | [copied-row proof](Yin_C_F0428_v1.md#rows) | Translations and the hyperplane count. |
| dependency | [the projection of the old rows](Yin_C_F0494_v1.md#ranks) | Projected old images and rank margin. |
| dependency | [the enlarged comparison](Yin_C_F0545_v1.md#visibility) | Dimension cost of the old translations. |
| dependency | [two exterior estimates (7)](Yin_C_F0419_v1.md#exterior) | Exterior estimates with both column orientations. |
| dependency | [almost sure scheduling argument](Yin_C_F0545_v1.md#sites) | Summable stage schedule and exposure. |
| dependency | [candidate pairs](Yin_C_F0441_v1.md#statement) | Marginal laws and mark counts. |
| dependency | [the cut and count argument](Yin_C_F0545_v1.md#centers) | Thinning at the fixed centers. |
| dependency | [the constant-layer elimination](Yin_C_F0671_v1.md#layers) | Transport and passage to the middle type. |
| dependency | [site gauge calculation](Yin_C_F0671_v1.md#channel) | Agreement of phases and extraction of one channel relation. |
| dependency | [the direction median definition](Yin_C_F0584_v1.md#switch) | Median comparisons for edge phases. |
| dependency | [fresh column selection](Yin_C_F0631_v1.md#fresh) | Choosing fresh directions with a common distribution. |
| dependency | [the scaled interpolation](Yin_C_F0671_v1.md#prescription) | Precision after scaling by the defect. |
| dependency | [the common sample of columns and graph maps](Yin_C_F0631_v1.md#pilot) | Sample of independent columns and the support of the graph maps. |
| dependency | [adaptive table estimate](Yin_C_F0631_v1.md#tables) | Adaptive tables and the number of variables. |
| dependency | [the interpolation order](Yin_C_F0631_v1.md#rank) | Order of the interpolation rank test. |
| dependency | [the uniform rank bound](Yin_C_F0626_v1.md#variables) | Losses in the auxiliary variables. |
| dependency | [the weighted cardinal polynomials](Yin_C_F0626_v1.md#weights) | Cardinal polynomial coefficient estimates. |
| dependency | [the average test (1)](Yin_C_F0630_v1.md#exchange) | Average over reversed exchanges. |
| dependency | [the rank schedule](Yin_C_F0586_v1.md#schedule) | Ordering the fixed ranks and shrinking fractions. |
| dependency | [exclusion of fits](Yin_C_F0586_v1.md#independent) | Area lost to more accurate fits. |
| dependency | [the retained edge bound (3)](Yin_C_F0586_v1.md#statement) | Phase bound on the retained increments. |
| dependency | [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) | Choosing a common base by an ordered score. |
| dependency | [the common member argument](Yin_C_F0664_v1.md#leaves) | Common member, labels and positive exterior mass. |
| dependency | [the signed observation (10)](Yin_C_F0664_v1.md#derivative) | Mixed derivative on the two cuts and the signed observation. |
| dependency | [the integrated reverse comparison](Yin_C_F0671_v1.md#limit) | Passing from area to a reverse test on disks. |
| dependency | [the disk selection](Yin_C_F0635_v1.md#directions) | One selection over a smaller disk. |
| dependency | [the local oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Oscillation of the numerator and denominator. |
| dependency | [small leaf set incidence event](Yin_C_F0635_v1.md#count) | Distinct leaves among the selected pairs. |
| dependency | [the three-channel alternating realization](Yin_C_F0642_v1.md#example) | Example with alternating denominator. |
| dependency | [the sign matrix norm estimate](Yin_C_F0662_v1.md#frame) | Operator norm bound for the sign rectangle. |

### Decision near-signs-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:23 |
| status | proved |
| reason | The independent review verifies the two ideal restrictions, the exact correction on the low rank part and the interpolation count at every weight. It also checks the scope of the reverse conditioning, the two ratios on the common leaf and the atomic example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common and separate targets](#statement) | Both identity response lists, simultaneous data, the average test on exchanges, the observations at a common base and the scope and example below. |
| argument | [Combination and correction](#argument) | Whole argument through the output spaces, the two transfers, moving the matrix units, the rank test, schedule and application. |
| support | [Uniform output](#thin) | Finite dimensional family with thin errors. |
| support | [Individual representations](#regular) | Ideals, faithful actions and observed quotients. |
| support | [Comparison](#weights) | Scope of the two defect estimates. |
| support | [Selectors](#units) | Bounded words and prescribed middle targets. |
| support | [Rank](#rank) | Correction and simultaneous interpolation bounds. |
| support | [Schedule](#order) | Order of ranks, tests, exposure and areas. |
| support | [Actual observations](#base) | Reverse exchanges with the weight as score and the predicted values on the small disks. |
| support | [Example](#example) | Near signs and the numerical size of a positive defect. |
| support | [the singular Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Place of the two prescriptions in Axis B. |
| dependency | [unbordered physical pencil](Yin_C_F0621_v1.md#border) | Unbordered coefficient groups and the transverse border. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, coupling and qualitative hypotheses. |
| dependency | [two deterministic gauges](Yin_C_F0671_v1.md#statement) | Strict middle pencil, signs and gauges. |
| dependency | [the comparison of scales](Yin_C_F0671_v1.md#scale) | Marked block congruence and numerical comparison. |
| dependency | [the border calculation](Yin_C_F0631_v1.md#gaussian) | Pools and the original ordinary and transpose equations. |
| dependency | [the Gaussian schedule](Yin_C_F0623_v1.md#certificates) | Rate for the widths before omitting sites. |
| dependency | [the level-independent fit](Yin_C_F0586_v1.md#field) | Numerical weight, drift shifts and exact noise identities. |
| dependency | [the independent set argument for additional rows (20)](Yin_C_F0631_v1.md#changes) | Allowed assignments of extra rows and their sites. |
| dependency | [equation (6)](Yin_C_F0664_v1.md#axes) | Two ordered responses at the changed member. |
| dependency | [the reverse exchange averaging](Yin_C_F0664_v1.md#exchange) | Distribution and uniformity for the averaged assertion. |
| dependency | [selection of violations](Yin_C_F0671_v1.md#transport) | Two transfers of an approximate observation. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Counting possible choices of a low rank witness. |
| dependency | [the source projection](Yin_C_F0631_v1.md#transport) | Rank on an independent set of inputs. |
| dependency | [matching argument](Yin_C_F0545_v1.md#argument) | Selection of independent changes on a matching. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurability of finite dimensional choices. |
| dependency | [the construction (S4)](Yin_C_F0653_v1.md#signed) | Fixed pure simultaneous units at zero shifts. |
| dependency | [the transpose on the normalized algebras](Yin_C_F0653_v1.md#flip) | Flip on the normalized algebras and transformation of actions. |
| dependency | [left multiples argument](Yin_C_F0643_v1.md#actions) | Stable power when all diagonal factors carry noise. |
| dependency | [the evaluation on an actual column](Yin_C_F0670_v1.md#module) | Noise images for the left multiplication tuple. |
| dependency | [the stable power identity](Yin_C_F0657_v1.md#forcing) | Dual noise span through the right action. |
| dependency | [the identity-drive restriction](Yin_C_F0626_v1.md#algebra) | Ideal of the middle selector and the identity drive. |
| dependency | [minimal trace system](Yin_C_F0672_v1.md#residual) | Orbit coordinates of the minimal trace pair. |
| dependency | [the transport proof](Yin_C_F0670_v1.md#transport) | Transport on fixed physical tuples and regular sets. |
| dependency | [the identification of simple types](Yin_C_F0631_v1.md#notation) | Simple quotients of the column and row representations. |
| dependency | [the allowed lists](Yin_C_F0631_v1.md#row) | Permitted phases on the observed lists. |
| dependency | [the recurrence with residual](Yin_C_F0668_v1.md#scalar) | Control on every ordinary site. |
| dependency | [the finite vector test (18)](Yin_C_F0623_v1.md#spread) | Vector version of the ordinary test. |
| dependency | [the interpolation argument for transport](Yin_C_F0670_v1.md#count) | Transport interpolation of actual observations. |
| dependency | [the localized inverse estimate (3)](Yin_C_F0631_v1.md#observability) | Localized inverse for each orientation. |
| dependency | [the quantitative source calculation](Yin_C_F0675_v1.md#transfer) | Quantitative source test with bounded coefficients. |
| dependency | [weighted interpolation count](Yin_C_F0670_v1.md#interpolation) | Sampling real variables for the weighted interpolation. |
| dependency | [the later comparison of different strict types](Yin_C_F0675_v1.md#statement) | Joint estimates and dependence on the two strict types. |
| dependency | [the validation estimate (6)](Yin_C_F0671_v1.md#validation) | Rectangular validation of a sitewise relation. |
| dependency | [the second gauge](Yin_C_F0584_v1.md#phase) | Deterministic choice of phases. |
| dependency | [second ordinary preparation](Yin_C_F0586_v1.md#sites) | Further erasure containing the original omissions. |
| dependency | [the enlarged exterior tests (1)](Yin_C_F0419_v1.md#statement) | Translated output, with phases on omitted columns. |
| dependency | [finite row construction](Yin_C_F0622_v1.md#argument) | Fixed equations on the finite dual row spaces. |
| dependency | [the quotient step](Yin_C_F0622_v1.md#reconstruct) | Quotient and recovery with jointly injective noises. |
| dependency | [two-type vector test (2)](Yin_C_F0494_v1.md#statement) | Vector estimate on two site types. |
| dependency | [the omitted-site calculation](Yin_C_F0495_v1.md#omissions) | Free variables for the omitted sites. |
| dependency | [the cap reduction](Yin_C_F0494_v1.md#cap) | Reduction to bounded maxima before the second rectangle. |
| dependency | [copied-row proof](Yin_C_F0428_v1.md#rows) | Translations and the hyperplane count. |
| dependency | [the projection of the old rows](Yin_C_F0494_v1.md#ranks) | Projected old images and rank margin. |
| dependency | [the enlarged comparison](Yin_C_F0545_v1.md#visibility) | Dimension cost of the old translations. |
| dependency | [two exterior estimates (7)](Yin_C_F0419_v1.md#exterior) | Exterior estimates with both column orientations. |
| dependency | [almost sure scheduling argument](Yin_C_F0545_v1.md#sites) | Summable stage schedule and exposure. |
| dependency | [candidate pairs](Yin_C_F0441_v1.md#statement) | Marginal laws and mark counts. |
| dependency | [the cut and count argument](Yin_C_F0545_v1.md#centers) | Thinning at the fixed centers. |
| dependency | [the constant-layer elimination](Yin_C_F0671_v1.md#layers) | Transport and passage to the middle type. |
| dependency | [site gauge calculation](Yin_C_F0671_v1.md#channel) | Agreement of phases and extraction of one channel relation. |
| dependency | [the direction median definition](Yin_C_F0584_v1.md#switch) | Median comparisons for edge phases. |
| dependency | [fresh column selection](Yin_C_F0631_v1.md#fresh) | Choosing fresh directions with a common distribution. |
| dependency | [the scaled interpolation](Yin_C_F0671_v1.md#prescription) | Precision after scaling by the defect. |
| dependency | [the common sample of columns and graph maps](Yin_C_F0631_v1.md#pilot) | Sample of independent columns and the support of the graph maps. |
| dependency | [adaptive table estimate](Yin_C_F0631_v1.md#tables) | Adaptive tables and the number of variables. |
| dependency | [the interpolation order](Yin_C_F0631_v1.md#rank) | Order of the interpolation rank test. |
| dependency | [the uniform rank bound](Yin_C_F0626_v1.md#variables) | Losses in the auxiliary variables. |
| dependency | [the weighted cardinal polynomials](Yin_C_F0626_v1.md#weights) | Cardinal polynomial coefficient estimates. |
| dependency | [the average test (1)](Yin_C_F0630_v1.md#exchange) | Average over reversed exchanges. |
| dependency | [the rank schedule](Yin_C_F0586_v1.md#schedule) | Ordering the fixed ranks and shrinking fractions. |
| dependency | [exclusion of fits](Yin_C_F0586_v1.md#independent) | Area lost to more accurate fits. |
| dependency | [the retained edge bound (3)](Yin_C_F0586_v1.md#statement) | Phase bound on the retained increments. |
| dependency | [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) | Choosing a common base by an ordered score. |
| dependency | [the common member argument](Yin_C_F0664_v1.md#leaves) | Common member, labels and positive exterior mass. |
| dependency | [the signed observation (10)](Yin_C_F0664_v1.md#derivative) | Mixed derivative on the two cuts and the signed observation. |
| dependency | [the integrated reverse comparison](Yin_C_F0671_v1.md#limit) | Passing from area to a reverse test on disks. |
| dependency | [the disk selection](Yin_C_F0635_v1.md#directions) | One selection over a smaller disk. |
| dependency | [the local oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Oscillation of the numerator and denominator. |
| dependency | [small leaf set incidence event](Yin_C_F0635_v1.md#count) | Distinct leaves among the selected pairs. |
| dependency | [the three-channel alternating realization](Yin_C_F0642_v1.md#example) | Example with alternating denominator. |
| dependency | [the sign matrix norm estimate](Yin_C_F0662_v1.md#frame) | Operator norm bound for the sign rectangle. |
| review | [Independent review](../audits/reviews/Yin_R_F0687_v1.md#finding) | Independent review of the joint and weighted prescriptions and return observations at a nearly signed strict numerator. |
