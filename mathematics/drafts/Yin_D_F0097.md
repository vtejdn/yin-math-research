---
author: Yin
---

# Common prescriptions for the nearly signed three-group system

<a id="scope"></a>
## A proposed prescription when all strict denominator factors have noise

This is working mathematics for [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators), developed on 2026-12-26.
This proposed prescription was developed by a separate agent for Yin.
It has not received independent review, and the passage to the derivative observations on the base member is still open.
Consider [the two identity drives](../claims/Yin_C_F0664_v1.md#axes) on the physical pencil \(H\) of order \(d=m+3q\) in the order \(Q^*,M_z,Q^*\).
Assume the [strict numerator and nearly signed regime](../claims/Yin_C_F0671_v1.md#statement), including free injectivity of \(Q\), (L-off), (D-trunc) and arbitrary coupling, with one additional hypothesis for the argument below.
**Every strict diagonal factor of \(Q\) has at least one nonzero noise coefficient.**
The letters need not be the same on these factors.
There is no lower bound on the defect of any of them, no requirement that the denominator be signed, and no restriction on the support or movement of its kernels.
The purpose of the additional hypothesis is to make the individual stable noise ideals unital.
It is used on the two individual tuples before constructing a common response.

Use the two deterministic gauges, compatible signs \(\sigma_j\), common sign \(\tau\), marked active letter \(*\), fitted channel matrix \(G\), shifts \(d_j\) and numerical scale
\(\varepsilon=e_*+h_*,\ \zeta=\min(1,\varepsilon)\)
from [the strict factor preparation](../claims/Yin_C_F0586_v1.md#field) and [the comparison with the sample test](../claims/Yin_C_F0671_v1.md#scale).
Use \(W\) for the twice gauged letters.
Thus on the middle block we first change outputs by \(G^{-1} S\), using the form \(S\) of the strict numerator.
The new noise matrices \(G^{-1}K_j\) satisfy the same transpose signs exactly.
We give [the other channel changes](#units) below.
They are upper triangular with identity diagonal in the indicated order, are uniformly bounded with their inverses on regular compact sets, and have bounded expression degree.
They and the available sites can be selected before the retained marks of the exterior trial.
As in the preparation, \(\varepsilon\) itself is evaluated on the sample.

Write \(A_j\) for the physical coefficients, with \(A_0\) the drift, and \(B_j=\sigma_j A_j^{\mathsf T}\), using \(\sigma_0=1\).
The letters of the second equation are \(Z_j=\sigma_j W_j^{\mathsf T}\), so it is the actual transpose.
An input entry \(d_{hl}\) on a marked edge gives scalar drives \(\bar d_{hl}\) and \(\sigma_* d_{hl}\) on that leaf in the two orientations.
Use complex linear combinations in the axis parameters.
Write \(x_i^\pm\) for the two stacked lists of site matrices, \(b\) axes with \(d\) identity columns on each.
For generality allow all the solutions on the original ordinary set \(O_0=T_0^c\) with the following forces.

* The sparse parts are \(f_t^\pm\otimes I_d\) on a bounded number of available sites, \(1\le t\le b\).
  The two scalar lists have least stretch at least \(n^{-C}\) separately and
  \(\|f_t^+-f_t^-\|\le n^C\varepsilon\).
  One may add arbitrary forces on a disjoint bounded set of available sites.
* The other parts are arbitrary combinations in the channels of the original omitted columns of each orientation and the respective full independent Gaussian pools for the transverse border, as in [the Gaussian version](../claims/Yin_C_F0631_v1.md#gaussian).
  Their widths are bounded by deterministic \(o(n)\) schedules dominating the used widths eventually almost surely.
  The sparse sites together obey the projection tests specified [below](#sites).

For a \(p\)-square matrix \(L\) on the strict numerator let \(K(L)\) denote its extension by zero to the other two groups in the new coordinates.
The proposed estimate is a common solution in the axes for
\[
           (K(L),\tau K(L))
       \quad\text{and, separately,}\quad
           \zeta(K(L),0),\quad \zeta(0,K(L)).                  \tag{1}
\]
The cost is at most \(e^{o(n)}\|L\|\) outside an arbitrarily small fixed fraction of sites, almost surely off vanishing area on regular compact sets.
The exceptional sites can depend on the lists, level, member and common conditions.
Use \(b\ge 2d^2+s_0+m_0+s_1\) for \(s_0\) common homogeneous conditions, \(m_0\) deletions and \(s_1\) additional rows under [the support convention (20)](../claims/Yin_C_F0631_v1.md#changes).
The same estimates are intended in the averaged sense of [reverse exchanges](../claims/Yin_C_F0664_v1.md#exchange), with the same width allowance and fixed exponential probabilities for the conditional interpolation step.
Taking \(L\) a matrix unit gives the two maps in (6) of the [second direction test](../claims/Yin_C_F0664_v1.md#axes) since the transpose list here includes the scalar \(\sigma_*\).
Multiplication by the actual marked coefficient and imposing the two additional leaf equations then give (4) and (6) there.
These prescriptions concern the second directions at the alternative.
Further comparison of the observations in the derivative argument at the base is a separate question.

The proof below uses the [two transfers](../claims/Yin_C_F0671_v1.md#transport) twice.
The first use bounds the defect times all the measured actions of the ideal of the nonconstant type.
For the second use we transport the entire input algebra in the coordinates of the actual measured columns.
A change of the letters on a large constant component can have unbounded norm even after the first bound.
Instead of making this change, we put both lists into **one of the actual equations**, with a small residual after removal of a sublinear-dimensional output space.
An intertwining identity is only needed on the two parts of the algebra that involve the nonconstant type.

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
Indeed the tests are quadratic inequalities in the real parameters and one can use the polynomial sign count of [the uniform interpolation argument](../claims/Yin_C_F0631_v1.md#tables), with weak and strict tests on the same variables.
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
For example use the orthogonal projection onto the selected row span by the leading coefficient formula for the regularized inverse on its rank strata, as in [the source projection](../claims/Yin_C_F0631_v1.md#transport).
Thus only \(n^{O(1)}\) patterns occur.
For each successful pattern, all but \(2r_n\) of the remaining bits are prescribed.
This gives an exponentially small bound at each fixed \(\delta\), hence the stated conclusion at some sufficiently slow deterministic rate by diagonal selection.

For each edge let \(p_e(u)\) be the probability that the scalar maximum difference between two copies exceeds \(2n^3\).
For a deterministic \(s_n=o(n)\) large enough, almost surely eventually every \(u\) under consideration satisfies
\[
             \min_I\left(|I|+\sum_{e\ \mathrm{off}\ I}p_e(u)\right)
                               \le s_n .                              \tag{2}
\]
Otherwise at a fixed positive fractional threshold take a violating \(u\) using only the first sample.
Given that sample each independent second value differs from the first by more than \(n^3\) with probability at least \(p_e(u)/2\) by the triangle inequality.
The [vertex cover argument](../claims/Yin_C_F0545_v1.md#argument) gives a positive fractional matching except with exponentially small probability.
Indeed for each sufficiently small \(\gamma>0\) a fixed cover of size \(2\gamma n\) costs \(\exp(-c n)\) and the number of such covers is at most \(\exp(O(\gamma\log(1/\gamma))n+o(n))\).
Use the preceding bound at that matching fraction and then a slow schedule.
For measurable selection in this argument the probabilities of the strict difference tests are lower semicontinuous in \(u\).
Strict violation of (2) is open and admits an exhaustion by compact sets.
On each such compact set one can test intersection with the closed singular value constraint and select a witness by nested closed balls and minima of continuous functions.
All schedules here can have summable exceptional probabilities.

Take the deterministic set of all parameters satisfying (2).
For each bounded truncation take a maximum-volume basis of its span from its elements, or one within a factor two of the supremum.
Every element in the truncation has coefficients bounded by two and there are at most \(l\) basis vectors.
Consequently (2) holds with \(l s_n\) in place of \(s_n\) for the probabilities of the **supremum** of the difference test on that truncation exceeding \(4l n^3\).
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
In this application the constraints are semialgebraic with the diagonal data as parameters, so the [finite real tests](../claims/Yin_C_F0583_v1.md#convention) and successive coordinate minima suffice.
This proves the claim without any numerical bound on the parameters.
One can add the conjugate of \(\mathcal L\) at the same order of dimension.

<a id="regular"></a>
## Left multiplication and the dual of right multiplication

For this argument work with the fixed physical pencil in the first signed coordinates before the changes depending on \(d_j,G\).
Changing the input and output coordinates later on acts by bounded linear maps on the solutions and forces.
In an identity drive the inverse change on the force is undone by combining its \(d\) columns.
We use the letter \(A\) in these fixed coordinates and \(B_j=\sigma_j A_j^{\mathsf T}\).
The plus and minus equations are \(A(W)\) and \(B(Z)\), respectively.

For each of \(A,B\) take the [normalized algebras and substitution](../claims/Yin_C_F0653_v1.md#flip).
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
The [left multiples argument](../claims/Yin_C_F0643_v1.md#actions) lifts identity modulo the strictly triangular ideal and then inverts by a finite geometric sum.
Consequently
\[
       \sum_{j>0} A_j\mathscr R=\mathscr Q,\qquad
       \sum_{j>0} \mathscr T A_j=\mathscr R .                         \tag{3}
\]
For the first identity see also [the noise span calculation](../claims/Yin_C_F0670_v1.md#module), and for the second use [the stable power identity](../claims/Yin_C_F0657_v1.md#forcing).
Both identities hold on the corresponding spaces of any two-sided ideal by multiplying on the appropriate side.
For example \(U\mathscr I_l\) has all of its blocks in \(\sum A_j\mathscr I\) since \(\mathscr R_l\mathscr I_l=\mathscr I_l\).

Let \(\mathscr I\subset\mathscr R\) be the ideal generated by the nonconstant selector and put \(\mathscr Q_{\mathscr I},\mathscr T_{\mathscr I}\) equal to the corresponding spaces.
In the [pure coordinates](../claims/Yin_C_F0653_v1.md#signed) the selector is the projection onto the middle group.
This ideal is the full span of products through that selector.
For example \(\mathscr T_{\mathscr I}\) is the space (3) of [the restricted pair calculation](../claims/Yin_C_F0626_v1.md#algebra) with identity drive, with its input-column and force-row factors chosen independently via matrix units in the middle.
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
In fact this is the [minimal trace system](../claims/Yin_C_F0672_v1.md#residual) in its orbit coordinates.
The trace multiplied by an input matrix gives that matrix's entry list as a row functional on the copies, so these rows are linearly independent for a matrix basis.
Their products by the substitution inverse are exactly the rows for the basis of \(\mathscr T'\).
The defining equations in these coordinates are (4).
In particular both tuples admit invertible substitutions, the noise images of \(P\) span by (3), and the noises of \(V\) have jointly trivial kernel by (3).
Use fixed bases, restricting regular compact sets as in [the observation and transport argument](../claims/Yin_C_F0670_v1.md#transport).
All these properties hold at limiting regular points.

The tuple \(P\) modulo \((\mathscr I,\mathscr Q_{\mathscr I})\) has only constant simple factors.
Indeed the normalized algebra on \(P\) acts by left multiplication, and its nonconstant idempotent kills that quotient.
The quotient \(V_{\mathscr I'}\) of \(V\) obtained by restricting functionals to \(\mathscr I'\) and \(\mathscr T_{\mathscr I'}'\) has **only nonconstant simple subobjects**.
To check this, transpose its coefficient maps before amplification.
They act by right multiplication \(T\mapsto T B_j\) on the indicated ideal spaces.
Their equal pairs are invariant under the normalized right actions, which are the full right algebra by multiplication by the inverse substitution and auxiliary matrix units.
For example on input rows of the original physical system the normalized right actions act by blocks of \(U^{-1}(B_j\otimes E)\) for the substitution on \(B\).
Every nonzero simple quotient of the right ideal sees the nonconstant selector, since as a right module it is generated by elements ending in that selector.
Dualizing proves the assertion, using [the identification of simple types](../claims/Yin_C_F0631_v1.md#notation).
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
where \(\theta>0\) and \(p_i\) are unit phases from [the allowed lists](../claims/Yin_C_F0631_v1.md#row), fixed or using one incident site.
In particular the phases need not be constant.
We work with the uniform eventual tests in the cited proofs, with fixed fractions decreased countably.
We specify [the order of the choices](#order) below.
Write \(L\doteq L'\) for equality up to rank \(o(n)\) and norm error \(\theta e^{C h}\) for some fixed \(C\).
Multiplication by fixed numbers of matrices bounded by \(e^{C h}\) preserves this notation.
No unbounded observation row will multiply such an error.

Take the space \(S_x=\operatorname{span}\{s_i:i\in O_0\}\) and use as its basis \(s^{(a)}\) a sublist of maximum volume.
Write \(|\cdot|_x\) for the maximum absolute coordinate in this basis, so \(|s_i|_x\le1\).
For \(D\in\mathscr R\) write \((D\cdot s)(C)=s(CD)\).
For a fixed field basis of \(D\)'s we have
\[
         D\cdot S_x\subseteq S_x,\qquad |D\cdot s|_x\le e^{C h}|s|_x . \tag{6}
\]
Indeed [the stable scalar estimate (3)](../claims/Yin_C_F0668_v1.md#scalar) applied to the row \(\rho C\) gives
\(\max_i|s_i(CD)|\le e^{C(\log n)^2}\max_i|s_i(C)|\)
for **all** \(C\in\mathscr R\).
Use [the Gaussian extension](../claims/Yin_C_F0631_v1.md#gaussian) there.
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
Otherwise use the [embedding of the actual column (3)](../claims/Yin_C_F0670_v1.md#module) with \(J(C)=C x^+_{l_a}\), \(K(L)=L x^+_{l_a}\).
Its proof of the two counts uses just that the algebra tested lies in the stable ideal and that the noise images span.
These hold by the extra hypothesis and (3).
All of [the interpolation argument for transport](../claims/Yin_C_F0670_v1.md#transport) through (5) there applies with the full regular tuple \(P\).
The corresponding projected observation space on the second side may be enlarged to **all** solutions of \(V(Z)\) subject to the same omitted and sparse source convention outside the test set.
It contains the measured second list by (4), uses the fixed minimal observation \(t\), and admits [the localized inverse estimate (3)](../claims/Yin_C_F0631_v1.md#observability).
The replacement of \(B_j\) by \(\sigma_j B_j\) when the letters are \(\bar W_j\) is just a sign change in these proofs.

Specifically take \(u_0=(\theta/M_a)e^{1024h}\) in [the two quantitative transfers](../claims/Yin_C_F0671_v1.md#transport).
A positive fraction of singular directions exceeding \(u_0\) would give the corrected projected equations in the abstract source coordinates at cost \(n^{O(1)}e^{-1024h}\).
The correction in actual coordinates is a combination of the \(K\)-images of the fixed basis, with just those small coefficients.
The [weighted interpolation count](../claims/Yin_C_F0670_v1.md#interpolation) only uses those coefficients.
Consequently the first transfer holds at precision \(u_0 n^{O(1)}\) modulo rank \(o(n)\).
The filter with parameter \(u_0\) and the disjoint cuts in the second transfer cost at most another \(e^{8h} n^{O(1)}\) in norm error.
Both steps concern the abstract coefficients \(P,V\) and the bounded observation \(s^{(a)}/M_a\).
The simple quotient test used for separation occurs **after** these steps and is unnecessary for (7).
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

Apply [the validation estimate (6)](../claims/Yin_C_F0671_v1.md#validation) to (7), in the final deterministic site gauge.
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

For each color take the deterministic phases \(\eta_{ij}\) obtained by [the quantile and median procedure](../claims/Yin_C_F0584_v1.md#phase) on that color in the current gauge.
After division by one common scalar per color they tend to one off \(o(n)\) sites.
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
The rank and norm errors in (7) and (8) are in the scope of the preparation after using \(c=\theta e^{Ch}\) with a large enough fixed \(C\).
Equivalently one can include these families simultaneously by a direct sum of parameter spaces.
The rank allowances can be chosen to tend to zero in fraction sufficiently slowly [as specified below](#order).

Use the [second ordinary preparation](../claims/Yin_C_F0586_v1.md#sites), on top of \(O_0,T_0\).
Take the union of the deterministic initial sets required for (11), (8) and the fitted defect.
Use the union of their endpoint sets and the span of their independent subspaces and conjugates.
Include also all the unmasked Gaussian columns and their products by these deterministic diagonal multipliers, and their conjugates, in the independent subspace.
They are independent of off-diagonal entries and have sublinear total dimension.
In the notation of [the enlarged exterior tests (1)](../claims/Yin_C_F0419_v1.md#statement), use all the multipliers \(1,\eta_{\cdot j}\) and their conjugates for the original and transposed omitted columns.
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
For a list \(z\) in the coordinates of \(V\) on \(O\), suppose \(V(Z)z\) has norm at most \(E\) modulo \(\mathcal E\) and a bounded set of source sites outside \(A_{\rm res}\).
If \(|tz_i|\le L\) on a fixed positive fraction of sites, then
\[
                           \|z\|\le e^{C h}(E+L).                    \tag{12}
\]
Indeed use the [two-type vector test](../claims/Yin_C_F0494_v1.md#statement) in [the proof of the scalar estimate](../claims/Yin_C_F0668_v1.md#scalar) for the fixed minimal trace system \(V\).
Its joint noise kernel is zero and there is no loss from removing a kernel layer.
The translated version of the vector test uses the same proof with the following projections.
At the first large-site bound allow the known translations as arbitrary linear combinations of their generators.
For each fixed choice of erased and omitted sets the columns from the omitted sites, including their transposes and phases, are independent of the rectangle on the large ordinary sites.
The additional independent spaces have dimension \(o(n)\) and the coordinate translations can be erased.
In the bounded-input rank estimate, include the omitted and coordinate sets and the extra sparse supports in the initial erasure.
For the chosen cut project the output off the added independent directions and the known columns from the omitted sites.
These are known on the old rows after exposing the old submatrix.
The loss in dimension is \(o(n)\), absorbed by the fixed positive dimension margin.
All erased sets and the smaller omitted sets inside them cost \(\exp(o(n))\) for the sublinear part.
This is the same enlargement as in [the projected comparison](../claims/Yin_C_F0545_v1.md#visibility).
For the first large-site bound with translations, one can also apply directly the [copied-row test](../claims/Yin_C_F0419_v1.md#direction), with the coefficients on the large ordinary sites using just the tested orientation and with all other terms allowed as translations.
The large-site coefficients then have the required uniform directional energy since their magnitudes are unchanged by reflection.
The independent subspace and the translated omitted columns cost \(o(n)\) parameters.
The two exterior estimates themselves are for arbitrary fitted inputs, with exactly these deterministic multipliers.
Apply them as in [the enlarged ordinary construction](../claims/Yin_C_F0545_v1.md#sites), first on the reserved rows, then off the largest sites with the sparse supports added to the erased set.
The [ordinary recurrence with residual](../claims/Yin_C_F0668_v1.md#scalar) upgrades the vector bound off a small fraction to (12), also for arbitrarily large translated vectors.
The enlarged construction uses no conditioning on success of any of the translated estimates.
It allows summable exceptional probabilities by the same fixed-fraction bounds and slow schedules.

On a set of \(n-o(n)\) available sites outside \(A_{\rm res}\cup T\), all unions of at most the prescribed fixed number of source sites have projection norm at most \(1/2\) onto the enlarged space, and the original projection tests hold too.
Indeed remove sites of squared projection length above the reciprocal of four times the fixed count for each space.
If the count is allowed to grow after successive stages the [coloring of the leaves](../claims/Yin_C_F0586_v1.md#sites) gives the same conclusion for the chosen unions.
When necessary remove all the new failed-edge endpoints from the available sites.
In experiments with marks on one color, test both candidates on each edge against the deterministic centers of all the relevant simultaneous tests.
A failure for either candidate costs at most \(n/b_n\) times the ordinary edge failure probability for the [marks of intensity \(b_n/n\)](../claims/Yin_C_F0441_v1.md#statement).
Thus the expected number of removed edges is \(o(n^2)\).
The retained marks remain independent and the cut bounds follow by the [same thinning](../claims/Yin_C_F0545_v1.md#centers).
Use the actual endpoint set only on nonretained edges, whose marks can be exposed.
All endpoints needed on the reserved rows were already determined by edges meeting those rows.
This preserves the stated order of the exterior choices.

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
In fact the difference is a finite sum of the diagonal errors in (8).
Moreover each \(f_i^+\) belongs to this domain with \(|(f_i^+)^{[T_k]}|_x\le e^{C h}\) by (6), the equations and the polynomial norm on \(O_0\).
The same is true separately for its sparse and omitted components.
Indeed each of those components is obtained on the site index by a linear projection of bounded norm on their sum, using the original force projection test.
In particular we do not multiply a small error by an unrestricted forcing size.

On \(O\) put \(z_i=y_i+\mathcal R_i(s_i)\).
The observation \(t z_i\) has modulus at most \(\theta e^{C h}\) off \(o(n)\) sites by (5), (7) and the bounded coordinates of each \(s_i\).
Here a diagonal error bounded in rank plus norm has entries of the asserted size off \(o(n)\) sites, by the singular values of a diagonal matrix.
In the actual second equation,
\[
           V(Z)_{O,O} z
              = f^-|_O + \big(\mathcal D_i(f_i^+)\big)_{i\in O}
                     + O(\theta e^{C h})\pmod{\mathcal E}.             \tag{15}
\]
To see this write \(s_l=\sum_a c_{la}s^{(a)}\) with \(|c_{la}|\le1\).
Apply (11) to the inputs \(c_{la}I\) on \(O_0\), sum in \(a\) and use (14) on these basis vectors.
For (14) the scalar coefficients at site \(i\) are sums of the \(c_{la}\) times ordinary letter entries and are polynomially bounded.
The preparation applies to the diagonal errors as operators on those scalar coefficient columns.
All lost columns from restricting the second equation to \(O\) lie in the omitted ranges, with arbitrary coefficients.
The omitted parts of the forces on the right of (15) are also in \(\mathcal E\), by their exact site profiles in (10), (13).
The errors in (15) are measured in Euclidean norm.
Apply (12), then the polynomial bound for \(V(Z)_{O,O}\) and the sparse projection test.
If \(f^\pm_{\rm sp}\) denote the two sparse components, this gives
\[
  \max_{i\in O}\|z_i\|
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
For each fixed \(\alpha>0\), if the fraction of failures in (5) is sufficiently small, [the defect estimate (3)](../claims/Yin_C_F0671_v1.md#statement) gives
\[
             d_{n,\alpha}(z) H_0'\le e^{4097 h}\theta .               \tag{17}
\]
Here is why the estimate applies at the indicated scale.
Use [the evaluation on an actual column](../claims/Yin_C_F0670_v1.md#module), now on the ideal \(\mathscr I\) only, or interchange orientations for the other maximum.
Normalize by the corresponding nonzero fixed-basis norm and apply (7) for this abstract system if the normalized error is below \(e^{-4096 h}\).
The restricted tuple is a direct sum of copies of the restriction in [the strict numerator calculation](../claims/Yin_C_F0671_v1.md#layers), since the ideal is the full product of the input-column and force-row factors there.
In particular its only simple quotient is the designated type and its diagonal is constant layers followed by a direct sum of that type.
The second tuple may use the minimal trace system in (4), a fixed quotient of copies of the full opposite system.
The proof of (3) after the two transfers thus applies, including the elimination of both sorts of constant layers, the [site gauge](../claims/Yin_C_F0671_v1.md#channel) and the upper bound \((\theta/H_0')e^{2048h}\) on \(d_{n,\alpha}\), up to a fixed basis cost.
The other range follows from \(d_{n,\alpha}\le1\).
The positive observation fraction for this implication can be chosen at each fixed \(\alpha\) before the one-site phase menus, by the same selection of violations with decreasing fractions.
One can also take phases equal to one throughout.
By [the comparison of scales](../claims/Yin_C_F0671_v1.md#scale), at the stages of that comparison this gives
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
The drift equation follows from (7) as in [the constant-layer elimination](../claims/Yin_C_F0671_v1.md#layers).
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
The phases \(\eta_{ij}\), up to one constant per color, satisfy
\[
              |\eta_{ij}-1|\le n^C\varepsilon                         \tag{21}
\]
off a common set of \(o(n)\) sites determined by the laws.
For precision one may use the deterministic threshold \(u_n\le e_*\) eventually almost surely from [the thinning proof](../claims/Yin_C_F0586_v1.md#field) in (21).
On each active color the proof there bounds \(|\Delta-\sigma_j\bar\Delta|\) by \(C u_n\) for the differences of two copies on all edges passing its fixed-center tests.
For this use of the tests only one color is resampled at a time.
Indeed in the independent switches proof one may keep all other colors fixed and refresh just this one.
The matching lower bound then uses any regular evaluation of \(K_j\ne0\) and gives the same covered probability \(o(n)\) for that color.
The deterministic upper threshold is a fixed multiple of \(u_n\).
On all but \(o(n^2)\) pairs the probability of failure is \(o(1/n)\).
On the squared-difference cutoff in [the direction median definition](../claims/Yin_C_F0584_v1.md#switch) the tilted probability is then \(o(1)\), by the order \(1/n\) lower bound for the normalizing mass and bounded cutoff.
Division by \(|\Delta|\ge1/n\) there shows
\(|a_{il,j}-1|\le C n u_n\)
on the remaining pairs.
The quantile procedure with constant trial phases gives (21) by one common high-density row and the coordinate medians.
Exclude the exceptional sites in (21) from the available sparse supports.

In particular, on the restrictions from (20), the exact phase expansions differ from constant forms \(u^a,v^a\) by \(O(\theta e^{o(n)})\) off the deterministic exception in (21), including at every available source site.
This uses (18) and the fixed number of coefficients in (10).
From (7), on \(C\in\mathscr I\),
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
Use [the full rank approximation (7)](../claims/Yin_C_F0586_v1.md#field) from the definition of \(e_*\) and the fitted shifts.
The norm loss is at most \(n^C e_*(H_0'+\theta e^{C h})\), as needed by (18).
Substituting (23) for the terms with shifts leaves the repeated discrepancy for the two shifted drifts.
Its multiplicity \(n\) gives the claimed bound on that channel discrepancy.

<a id="units"></a>
## Moving the middle matrix units between the two arguments

Consider the combined tuple \(N\) with diagonal summands \(A,B\) and the shifted drifts just defined.
Take a simultaneous substitution \(\mathcal U\) with fixed auxiliary matrices, invertible before the small shifts.
The individual normalized algebras and four spaces above are unchanged by the drift shifts.
This follows directly by substituting the linear combinations in the generators and using [independence of substitution](../claims/Yin_C_F0653_v1.md#flip).
Their individual middle ideals are unchanged too.

Here are explicit choices of simultaneous maps, with bounded coefficients in fixed-length words.
On the plus middle first apply the output change from \(S\) to \(G^{-1}S\) and on the minus middle the transposed input change.
The combined tuple still has the flip identity of [the transpose on the normalized algebras](../claims/Yin_C_F0653_v1.md#flip), including on the drift.
The minus middle tuple equals \(\tau\) times the plus middle tuple up to \(O(h_*)\) on the drift and exactly on the noises, by the [fitted equations (8)](../claims/Yin_C_F0586_v1.md#field).
One can perform the following algebra calculation in these coordinates and express the resulting maps back in the fixed ones by (S7) of the flip calculation.

At zero shifts, \(G=I\), take a bounded word expression in the combined normalized input algebra for the pure middle selector in both orientations as in [the construction (S4)](../claims/Yin_C_F0653_v1.md#signed).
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
In particular it belongs to the individual ideal space \(\mathscr T_{\mathscr I'}'\), after returning to the fixed coordinates.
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
The same conclusion holds for the exact pair in (24), by (18)–(19) and \(h_*\le\varepsilon\) in the current small-weight range.

On the primary supports, the scalar drives agree up to \(n^C\varepsilon\).
The discrepancy in (27) on replacing them by the first scalar list is at most \(n^C\varepsilon H_0'\) by (19).
A polynomially bounded left inverse of that list yields, for each axis \(r\),
\[
             |\rho_r T^+ +\upsilon_r T^-|\le \theta e^{o(n)} .         \tag{28}
\]
Here \(\rho_r T^+\) means the functional on the entries of the whole site matrix in axis \(r\), and similarly on the other side.
We have proved (28) for all the indicated words and for the exact pair in (24).
For the separate scaled targets it follows from (18)–(19).
If the tested quantity in (28) has been normalized to one, (19) ensures \(H_0'\ge n^{-C}\) up to a fixed factor.
Thus the restrictions on \(H_0'\) used after (20) cause no loss in that normalization.

<a id="fresh"></a>
## The lower bound on the actual fresh directions

Use the [internal candidates of the two-list interpolation](../claims/Yin_C_F0631_v1.md#fresh) in all active colors on the original sets.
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
The first candidate law is dominated by a fixed multiple of the entry law and the second by \(C n u_{\rm cut}^2\) times that law, with \(u_{\rm cut}\to0\) the cutoff of the [internal sampling](../claims/Yin_C_F0631_v1.md#fresh).
Thus the expected loss off the deterministic erasures is \(o(n^2)\), and independent bounded concentration gives the same order almost surely.
The internal phases are permissible one-site data.
This estimate uses their actual marginal law before the interpolation, without conditioning the fresh selectors on (29).

Use as the derivative directions \(\mathcal U\) the following finite list, padded on each individual axis.

* Take the two coefficient images \((A_j T^+,B_j T^-)\) together for \(j>0\) for each pair in (24) and each map constructed for its drift.
  Include also the shifted drift images of the pairs in (24).
  The pure target in (24) may use the exact sign in place of its \(O(h_*)\) error by adding separate directions of the next kind.
* Include \(\zeta\) times the two separate fixed bases of the output ideals \(\mathscr L_{\mathscr I},\mathscr L'_{\mathscr I'}\), in the respective summands.
  At zero omit these directions.

We claim that for every fixed \(a>0\) one has, in the stage convention below, for all but \(o(n)\) rows and every output functional \(\lambda=(\lambda_+,\lambda_-)\),
\[
   \#\left\{l:\max_j |\lambda b_{il,j}|\ge
                  e^{-a n}\max_{U\in\mathcal U}|\lambda U|\right\}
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

If (30) fails at a noise image, normalize that pairing to have modulus one.
For \(\rho=\lambda_+ A_j,\ \upsilon=\lambda_- B_j\) on the indicated stacks, (5) holds at \(\theta=e^{-a n/2}\) with the phases of (29).
One uses the fixed noise maximizing the corresponding tested value, losing bounded factors and the polynomial edge cost.
For a separate image the contradiction follows from (18)–(19), for a common image from (28).
This proves (30).
As usual all statements with a zero maximum on the right hold trivially.

<a id="rank"></a>
## The correction at many failed sites

We explain how (30) suffices even though the entries of \(W-Z\) on the old rectangle need not be small.
Take exact target corrections as in [equation (14)](../claims/Yin_C_F0631_v1.md#fresh), first for one common pair in (1).
The same argument for the separate directions follows directly by [the scaled interpolation](../claims/Yin_C_F0671_v1.md#prescription) and the passage to \(\zeta\) there.
For the common correction suppose there is a fixed \(\epsilon>0\) with prescribed norm cost \(e^{\epsilon n}\) failing on \(\eta n\) sites for the same fixed target matrix unit \(L\), common conditions and permitted additional rows.
Testing the single target gives a row taking value one on it and norm at most \(e^{-\epsilon n}\) on the site response restricted to the admissible axes.
Equivalently the row can be made an exact linear combination of the common, deleted and additional functionals by changing that site on each axis along the prescribed pair by coefficients of this size.
This uses orthogonal projection on the admissible axis subspace, without a bound on the row elsewhere.

Choose a set \(S_1\) of \(\lfloor\tau_0 n\rfloor\) such sites for a fixed sufficiently small \(\tau_0>0\), off the sparse supports and the additional leaves of sites in \(S_1\).
First use the bounded-degree independent set argument in [the additional rows (20)](../claims/Yin_C_F0631_v1.md#changes).
To retain a fixed \(\tau_0\) even if \(\beta_{j(n)}\) decreases, take a small fixed fraction of this independent set uniformly without replacement.
With positive probability at most half of each qualifying set in (30) is deleted for every relevant row and functional.
Indeed the tests with the data frozen concern signs of bounded-degree real polynomials in the fixed-dimensional functional, so there are \(n^{O(1)}\) sets per row.
The hypergeometric tails are exponentially small at each fixed stage, or one can use independent selection with a small fixed probability and condition on the count.
Sample \(J_1\) from the remaining sites as in [the fresh column selection](../claims/Yin_C_F0631_v1.md#fresh) at the later fixed fraction \(\lambda_1\).
It need not avoid the union of all additional leaves.
Freeze the prescribed edge records for the bounded list at each row, removing just these selector positions from that row.
When such a leaf belongs to \(J_1\), its value is one of the separately counted fresh column variables.
Its equation was already dropped and the frozen edge is included in the old matrix in (17) of the interpolation.
This costs only boundedly many qualifying entries per row.
There is never an additional leaf in the set of changing sites.
Consequently the leaves do not depend on the target coordinates to be solved at \(S_1\).
This order is useful also for the reverse exchanges.

Use [the common sample of columns and graph maps](../claims/Yin_C_F0631_v1.md#pilot).
The spans at retained rows contain \(\mathcal U\) by (30), with the corresponding lower count after sampling.
The table estimates there use only the count and these spans.
Take the fresh derivative exponent \(a\) sufficiently small compared with \(\kappa=\epsilon/16\), for instance \(a=\epsilon/2^{12}\).
The directions are in a fixed-dimensional list with arbitrary common coefficients, including the scalar \(\zeta\).
Their coordinates are permitted as extra fixed-count parameters in the adaptive comparison, frozen at their values for each witness before testing the other tables.
The argument of [the scaled interpolation](../claims/Yin_C_F0671_v1.md#prescription) does not condition on this parameter.
For the graph maps and the common channel changes take bounded-degree formulas or extra fixed-count parameters.
The true fresh variables remain in the original coordinates.

For the old equation on \(I=O_0\setminus J_1\), insert arbitrary common corrections at \(S_1\) in all \(b\) axes.
The image under the two old pencils is the sum of three linear maps of the scalar correction entries.

1. Use the actual centered letters \(W_j-d_j\) on both sides, with the shifted drifts.
   Every row is a combination of the common directions of \(\mathcal U\) with coefficients at most a polynomial times the maximum correction entry.
2. On the second side replace those centered letters by \(Z_j-\sigma_j d_j\).
   The difference has rank \(o(n)\) up to norm \(n^C\varepsilon\) on the entire site space, by the same fitted defect calculation as for (23).
   More precisely the defect of this **pencil** has that rank and norm decomposition, with no assertion for a single letter.
   After multiplying by the fixed target in each axis, separate a small-norm part whose outputs belong to the separate output ideal.
   Indeed the entire difference has its rows in that ideal, so one can project the rank approximation and the norm error onto this ideal without increasing either bound.
   These rows are sums of the separate directions with coefficients at most a polynomial times the maximum correction entry, including when \(\varepsilon=0\) by taking the norm part zero.
   If \(\varepsilon>1\) use the ordinary polynomial norm instead and \(\zeta=1\).
3. The remaining map has rank \(r'=o(n)\).
   It may have unrestricted norm.
   The same decomposition applies after all row and column restrictions.

Let \(N_i\) be the graph annihilator of the fresh span in [the rank comparison](../claims/Yin_C_F0631_v1.md#rank).
The first two maps are killed in the \(N_i\) equations, and in the projected node coordinates their coefficients along the listed directions have just the bounds obtained above.
To annihilate the third map **exactly**, choose independent columns of it of maximum volume, at most \(r'\) columns in total.
Leave out of the correction equations every site containing a chosen column.
On all other sites prescribe the small entries of the corrections as above.
Use the chosen columns to cancel their full third image, and keep every other unassigned entry zero.
The maximum absolute coefficient needed is at most \(b n e^{-\epsilon n}\) by the volume choice.
Thus (18) of the rank comparison holds exactly in the complementary equations and with errors smaller than \(e^{-4\kappa n}\) in the listed derivative directions in the node equations.
No norm of a graph inverse or of a rank approximant multiplies an error.
This argument applies at \(\varepsilon=0\) even if the fresh spans omit all separate directions.

For the elimination of old variables use the coefficient matrix of the \(N_i\) equations on the original variables \(x_I\).
By the rank bound preceding (19) in [the two-orientation count](../claims/Yin_C_F0631_v1.md#rank) its rank is at least
\[
           \sum_{i\in I_0} (D_*-r_i)
                      -D_*(|T_0|+|J_1|)-o(n),
\]
where \(D_*=2b d^2\) and \(I_0\) denotes the good interpolation rows there.
Its restriction to all changing coordinates along the target at \(S_1\) has rank at most \(r'\).
Retain only linear combinations of its rows annihilating all those columns, losing at most another \(r'\) in the rank bound.
To obtain them choose a pivot minor of that restricted matrix and subtract the pivot rows from the other rows in the amounts given by the minor.
There is no need to specify the actual rank decomposition of the third map in any elimination formula.
The new row combinations have rational coefficients of polynomial degree in the fixed graph and target parameters, including the sample of columns and their conjugates.
All the equations remain linear in the old variables, and none of the pivot expressions uses a changing coordinate.
This proves exactly the independence needed to solve the \(b\) scalar row equations per remaining changed site, including the additional leaves.

Consequently the saving in the old variable count preceding (19) there is at least
\[
       (b-2d^2+1-s_0-m_0-s_1)(|S_1|-r')-r' .
\]
This is at least \(\tau_0 n-o(n)\).
All pivot choices just described are subsets of lists of length \(O(n)\), costing \(e^{O(n)}\) independently of the table degree.
For the conditional argument the ranks of the exposed complementary equations and their restriction to the target columns are imposed as old-data tests with fixed sufficiently small rank fractions in place of \(o(n)\).
For the witnesses only impose existence of the corrected equations with the stated directional errors, retaining \(x_{J_1}\) and all original table parameters.
In particular no smallness or fitted defect on a table other than the original witness is presumed in the interpolation step.
The log lower and upper rank bounds after (19) now apply, with \(\tau_0/2\) in the old variable deficit after taking the omitted, lost interpolation row and fresh column fractions small enough.
The further row elimination only affects the degree in fixed-count parameters, and costs \(O(\log n)\) in logarithmic dimension at each fixed stage.
This proves the contradiction, with arbitrary fixed exponential rate in the conditional experiment.
Testing a fixed basis and summing the solutions gives (1) with the claimed cost.
For deletions varying by site use the finite union over deletion sets.
The [reverse exchange averaging](../claims/Yin_C_F0664_v1.md#exchange) uses only the same conditional bound for assignments with two frozen records and its cancellation of the assignment count by the sampling weights.
The changed treatment of leaves freezes those records before the corresponding internal selectors and preserves that argument.

<a id="order"></a>
## Order of the choices and remaining questions

Here are details on the simultaneous estimates and the order in which the different rank fractions enter.

1. Choose the fixed counts, chart exhaustion and the original ordinary and Gaussian preparations first.
   At stage \(j\) use \(\delta_j=(j+1)^{-3}\) in [the rank schedule](../claims/Yin_C_F0586_v1.md#schedule).
   Take the positive count allowances for (17) at \(\alpha=\delta_j\), also for each of the finitely many chart and width tests included so far.
   For (7)–(10), (20) one can require any further small fixed allowances on the ranks and exceptional fractions by reducing the permitted fraction in (5).
   This follows by the same selection of violations as in [the quantitative transfer](../claims/Yin_C_F0671_v1.md#transport).
   If a fixed allowance failed at every smaller input fraction, a sequence with errors in (5) on \(o(n)\) sites satisfying growing lists of the eventual tests would contradict the estimates proved above.
   For (20) one may instead use the compactness argument along any violating sequence with the chosen ranks tending to zero in fraction.
   The constants in the precision \(e^{Ch}\) can be kept fixed on each chart, by taking the starts late enough to absorb any fixed factors.
   These choices precede the particular internal candidate laws.
2. Take \(\beta_j\) in (30) below half the permitted fraction in (5).
   With this choice at a fixed stage, arrange the table estimates at the first \(j\) fixed target exponents and site tolerances.
   Choose \(\tau_0,\delta\) for the sampling and rank deficit at each such test independently of \(\beta_j\), using the small random sublist of failures and the freezing of individual edge records as above.
   Then take the desired probability exponent, table degree, fresh column fraction and the finite support thresholds and intensities in [the interpolation order](../claims/Yin_C_F0631_v1.md#rank).
   These can be taken separately at each fixed stage before the starts are specified.
   In particular \(\beta_j\) need not dominate the rank fraction of the fitted defect.
   One uses only a fixed number of one-site phase lists per site at each stage.
   On all but a small fixed fraction of rows require the **magnitude** cutoff \(|d_{il,j}|\ge1/(2n)\) to fail at fewer than the remaining half of the permitted fraction.
3. The phase tolerance in (29) is used with a different count.
   In the violating-sequence argument for (30), choose a failing row among a fixed positive fraction of rows, also requiring that (29) hold off \(o(n)\) columns.
   Apply (5), (7) and (17) with the **actual** phases at every nonzero candidate.
   None of those tests requires (29), and (17) needs only the fraction where the candidate test itself is large or the candidate difference is below \(1/(2n)\).
   The latter loss comes from the original independent sampling and is \(o(n^2)\) independently of the defect rank allowance.
   Make it small enough stage by stage before thinning.
   The estimate (29) is used only after (20), at the step (22), where losing \(o(n)\) sites is sufficient.
   More explicitly, on the whole sequence the thinning proof gives (29) outside \(o(n^2)\) pairs with no rate.
   Discard all rows having more than its square-root fractional loss, an \(o(n)\) count.
   At every fixed target tolerance this leaves enough rows in the rank experiment.
   Thus the half-allowance requirement concerns only the magnitude cutoff, and **no** rate relative to \(\beta_j\) is imposed on the phase discrepancy.
4. Choose deterministic starts sufficiently late for the tests just specified at the selected fixed choices, with summable stage exceptions.
   The interpolation and transfer experiments may be implemented by separate augmentations of the original entries with the prescribed data, using conditional laws on each unordered pair.
   Their estimates are used on one common event for the actual array and selected records.
   The exponential comparisons for the tables concern the relaxed witnesses conditional on old data, so no additional input test from the construction has to hold on the resampled tables.
   This fixes the rank rates for the thin preparation, (7)–(8), and for \(e_*\) **before** constructing the extra output spaces.
   Next make the finite-dimensional preparation and [the level-independent fit](../claims/Yin_C_F0586_v1.md#field) at these rates.
   The directions \(\eta_{\cdot j}\) used in (10) were fixed by the laws alone.
   The enlarged ordinary estimates use fixed dimensions at this step, independent of the number of stages.
   The [exclusion of fits](../claims/Yin_C_F0586_v1.md#independent) permits \(e^{o(n)}\) losses by taking each fixed positive area exponent after these choices.
   Shrink the final rate in (1) only after testing every fixed \(\epsilon>0\).

For every fixed primary count and fixed supports one may take the available sites and the sparse tests jointly at those counts.
For disjoint axis sums of retained changes the least stretches are polynomial and the force discrepancies use (3) of the strict factor preparation.
Both full Gaussian pools for the transverse border are allowed with arbitrary coefficients.
The theorem for separated or exactly signed arrays in [the earlier comparison](../claims/Yin_C_F0664_v1.md#statement) does not by itself give (1) in this range.
For example one may take [the three-channel alternating realization](../claims/Yin_C_F0642_v1.md#example) with \(Q=W_4\), alternating with zero diagonal, and rotate the real line of a single positive color through the angles \(\pm e^{-n^2}\) at selected positions.
The denominator has a noisy strict factor and is singular at every odd size.
One can use centered two-point laws on the prescribed lines with the required variance.
The positive color now uses two different lines across positions, for example assigning its two rotations deterministically on two disjoint dense cuts and using unrotated entries on the other positions.
The other two positive colors can be real on every pair.
Since these force the square of a signing gauge to be constant on the complete graph, the oblique color cannot have exact positive sign.
There is no required absolutely continuous conditional component on these lines.

The proof above uses (6) on the **whole** individual algebra.
If a strict denominator layer is noiseless, the stable estimate applies directly only to its stable ideal.
The identity and right multipliers in (13) can then fall outside this control.
A proof for those extensions would have to handle the transient terms in the measured lists.
No completion of the full Moore–Penrose comparison on arbitrary arrays is asserted here.
