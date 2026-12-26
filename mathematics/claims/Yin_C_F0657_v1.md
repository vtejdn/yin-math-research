---
author: Yin
---

# Reproducing marked solution columns in the presence of noiseless triangular factors

<a id="statement"></a>
## A test on the actual solutions

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the [independent Hermitian arrays](Yin_C_F0628_v1.md#statement) with (L-off), (D-trunc) and arbitrary coupling across sizes.
We may also work with the transposed letters.
Use any fixed square tuple \(N\) admitting an invertible substitution over the finite level extension \(F\), with coefficients \(N_j\) on the letters and \(N_0\) on the drift.
It may for example be a direct sum for two orientations after deterministic simultaneous diagonal unitary conjugation producing exact signed off-diagonal entries.
In that case include the signs on the transposed coefficients and use the original letters in both summands.
Take the fixed regular compact sets and sheet convention of the array comparison.

Choose an invertible substitution
\[
                    U=\sum_{j\ge0} N_j\otimes U_j,\qquad U_0=I_b ,
\]
as in [the construction of the channel actions](Yin_C_F0643_v1.md#actions).
Write \(\mathscr A\) for the input algebra of normalized generators \(L_{j,D}=U^{-1}(N_j\otimes D)\) for all auxiliary matrix units \(D\), including the drift.
Let \(\mathscr I\) be its two-sided noise ideal and \(\mathscr I_\infty\) the stable power.
The output algebra and its ideals are obtained by conjugation by \(U\).
Both algebras contain every \(I\otimes D\), so their elements and ideals split into full auxiliary matrix spaces over channel spaces, as in [the auxiliary block calculation](Yin_C_F0643_v1.md#prescription).
All finite bases and maps below are over \(F\), with bounded evaluations on regular compact sets after finitely many exclusions.

Write \(\mathcal V\) for the channel space of \(\mathscr I_\infty\), and \(\mathcal T\) for that of \(\mathscr I_\infty U^{-1}\).
Fix a marked coefficient \(N_*\) with \(N_*\mathcal V\ne0\).
Use \(g_1=n/(\log n)^6\).
Suppose there are deterministic \(v_n\ge1,\ \alpha_n>0\) with
\[
          (v_n+\log n)\log n=o(g_1),\qquad
               \liminf_n\alpha_n n/\log n>2
\]
such that, for each active color and every strict upper pair,
\[
      \sup_{u\in\mathbb C}\mathbb P\{|(W_j)_{il}-u|\le e^{-v_n}\}
               \le 1-\alpha_n,\qquad
      \log\big(1+\max_{j,i}|(W_j)_{ii}|\big)=o(g_1)
                          \quad\text{almost surely}.                  \tag{1}
\]
The probability bound concerns the normalized entries and is required for all sufficiently large sizes.
There are [weaker conditions](#partial) allowing some entries to be uncontrolled, including an aggregate version of the strict threshold.

Let \(P^{\rm out}\) be any fixed channel idempotent in the stable output ideal.
Consider a fixed number of solution columns of \(N(W)\) with right sides lying sitewise in its image.
Stack their values in one column \(S_i\) at each site \(i\), repeating the channel matrices in all the equations below.
Require the forcings to be linear combinations of a fixed number of independent full circular Gaussian columns of variance \(1/n\), with one common site mask of zeros and ones.
The columns are independent of the arrays.
Coefficients of these combinations are common over sites but may depend on all data, including the level.
The mask can also depend on all data but is fixed over levels.
Allow \(O(1+(\log n)^{22})\) lists of those bounded counts at a size, with repetitions between lists.
In addition assume that after multiplication by a common nonzero scalar \(\Delta\) the entries of the solution stacks have polynomial expression degree \(O(n)\) in the fixed field generators on the charts.
We consider levels with the denominator and all required fixed pivots nonzero.
An ordinary site here has every diagonal bounded by one and is outside the indicated sign exceptions.
The equations and degree bounds may apply just on a specified event at a size.

There is a fixed \(\xi>0\) for which the following holds on the disk grids of [the primary site selection](Yin_C_F0643_v1.md#sites), using \(w=n^{1-1/1000}\) and \(g_1\) as above.
Use any pool of primary centers missing fewer than \(\xi n/4\) sites.
On the selection tests specified [below](#visibility), there are at least \(c n^{d_0}\) choices of \(d_0=\dim S_i\) distinct sites \(h_\nu\) in the pool, with \(c>0\) fixed, that allow
\[
             N_* S_i=\sum_{\nu,j>0}N_* K_{i\nu j} N_j S_{h_\nu},
                       \qquad K_{i\nu j}\in\mathcal T,\qquad
                       \|K_{i\nu j}\|\le e^{g_1/60}                    \tag{T}
\]
for every ordinary site \(i\), outside relative area \(O(w/g_1)\) of the disk.
The matrices can depend on the target site and level and use the same actions for all the solutions.
For each of the prescribed lists the selection tests have vanishing total area of failure almost surely under the specified hypotheses, including the stack hypotheses when required.
Use the same conclusion for all the lists simultaneously for the integrated minor deficits.
The pointwise minor deficits in the tests apply before the choice of pool.
If the solution conditions are imposed by a size indicator, every conclusion is restricted by that indicator.
The estimates apply along deterministic subsequences too.
The part independent of the level degree condition is the [simultaneous spread bound](#sparse) leading to (8) below.
The threshold \(2\) in the assumption on \(\alpha_n\) is used for summability over sites and sizes.

<a id="argument"></a>
<a id="forcing"></a>
## Iterating to the stable ideal on actual solutions

Let \(\mathcal B\) denote a fixed basis of the channel space of \(\mathscr I_\infty\), and \(\mathcal T\) the channel space of \(\mathscr I_\infty U^{-1}\).
We have
\[
         \operatorname{span}\mathcal B
                       =\sum_{j>0}\mathcal T N_j .                     \tag{2}
\]
For one inclusion use multiplication by a normalized noise generator.
For the other use \(\mathscr I_\infty\mathscr I=\mathscr I_\infty\), replacing the normalized drift with
\[
           L_{0,D}=I\otimes D-\sum_{j>0}L_{j,U_jD}.
\]
Thus every term uses an element of the stable ideal followed by at least one normalized noise generator and possibly more noise generators or auxiliary units.
In each term the last noise generator can absorb the final auxiliary matrix units, and its left multiplier is in the stable ideal.
Taking channel blocks proves (2).

<a id="partial"></a>
### Which entries need the additional bounds

For the chosen letter \(*\) write \(\mathcal V=\operatorname{span}\mathcal B\).
For separate applications to two orientations impose the tests separately.
For an application to the combined signed tuple use it as a whole.
Use the first bound of (1) only on colors from a fixed set \(\mathcal J\) satisfying
\[
                N_* \mathcal V=\sum_{j\in\mathcal J} N_* \mathcal T N_j .
                                                                         \tag{2a}
\]
This always holds with all the colors by (2).
One may also omit the second condition of (1) if for every \(j>0\) and every auxiliary matrix unit \(D\),
\[
          (N_*\otimes I_b)L_{j,D}\in (N_*\otimes I_b)\mathscr I_\infty .
                                                                         \tag{2b}
\]
The two relaxations may be used together.
Both (2a) and (2b) are tested over \(F\).
In the common signed regime under (2b) one may also allow nonzero diagonals in negative-sign letters on \(o(n)\) exceptional sites almost surely, as in [the signed comparison](Yin_C_F0645_v1.md#statement).
Include these sites among the initial omissions.
Under (2b) we may require the equations only outside the sites with a diagonal larger than one in modulus or a specified diagonal sign failure, keeping the input on all sites.
In this case use only the marked version of (3) below on these rows.

One may choose a deterministic set \(\mathcal J_h\) satisfying (2a) separately at each site \(h\) and size, testing the concentration bound in column \(h\) just on these colors.
There is a stronger version allowing the probabilities from several colors to add.
With \(v_n\) as in the statement, for fixed \(C_0'>0\) put
\[
     p_{ihj}=\min\left(\frac{C_0'\log n}{n},\,
           1-\sup_{u\in\mathbb C}\mathbb P\{|(W_j)_{ih}-u|\le e^{-v_n}\}\right)
                               \qquad(i\ne h).
\]
Let \(\mathfrak R\) consist of all sets \(R'\) of active colors such that **removing** \(R'\) leaves a list failing (2a).
In place of the first bound of (1) it suffices to have for some \(C_0'<\infty\)
\[
             \liminf_n\ \min_{h,\ R'\in\mathfrak R}
                      \frac1{\log n}\sum_{j\in R',\,i\ne h}p_{ihj}>2 . \tag{2c}
\]
For example a positive fixed fraction of partners per site can suffice, with no concentration control on the rest.
The original bound just on \(\mathcal J_h\) implies (2c) with any \(C_0'>2\), since each \(R'\in\mathfrak R\) meets every set satisfying (2a).
The assumption \(N_*\mathcal V\ne0\) ensures that \(\mathfrak R\) is nonempty.

### Expansion of an actual solution

Use any fixed number of solution columns of \(N(W)\) with right sides \(b_i'\) in the image of \(P^{\rm out}\) sitewise.
Use the corresponding letters for the orientation being tested.
For now use exact signs on all sites in the combined case.
Under (2b) allow the equations to hold only outside the sites where a diagonal exceeds one in modulus or where a specified diagonal sign fails, retaining all input sites there.
Write \(S_i\) for the column stacking the solutions at site \(i\), with the channel matrices repeated on every copy.
The number of copies is bounded independently of the size.
When the equations hold on all sites there are exact formulas
\[
       S_i=\sum_{l\in[n],\,D'\in\mathcal B} c_{ilD'}D' S_l,\qquad
       |c_{ilD'}|\le C\big(n(1+\max_j\|W_j\|)\big)^C .                \tag{3}
\]
This estimate is uniform on the regular compact set.
In particular no norm of a solution or an inverse enters the bound.

To prove (3), amplify by an auxiliary coordinate \(e\).
Suppressing repetitions, write the equation as
\[
\begin{split}
 S_i\otimes e={}&U^{-1}(b_i'\otimes e)
       +\sum_{j>0}L_{j,U_j}(S_i\otimes e)
       -\sum_{j>0,l} (W_j)_{il} L_{j,I}(S_l\otimes e) .
\end{split}                                                           \tag{4}
\]
The first term is fixed by \(U^{-1}(P^{\rm out}\otimes I)U\) in the stable input ideal.
Insert this idempotent and substitute \(b_i'=\sum_{j,l}(W_j)_{il}N_j S_l\) with \(W_0=I_n\).
Every resulting multiplier belongs to the stable ideal, including the term from the drift.
In the two remaining sums in (4), apply (4) again to each solution on the right.
The terms that never used the forcing belong after \(d\) iterations to \(\mathscr I^d\), where \(d\) can be the fixed stabilization index.
The other terms stay in \(\mathscr I_\infty\) throughout.
Taking the original auxiliary coordinate and expanding in the finite basis gives (3), since the iteration uses boundedly many factors and at most polynomially many terms.

We need (3) only after multiplying by \(N_*\) on the left and only at an ordinary site \(i\), where all diagonal entries are bounded by one.
Under (2b) multiply (4) by \(N_*\otimes I_b\) and perform the same substitution for the forcing.
The last two sums already have all their multipliers in the required space by (2b).
Thus we get the multiplied identity (3) using only row \(i\) of the letters.
Its coefficient bound can then use just the largest off-diagonal entry in place of the maximum operator norm.
In particular the combined equations are required only on the ordinary rows for this step, since the signs there hold also on all crossing rectangles.

<a id="sparse"></a>
## Detecting a vector concentrated on a small set

We need estimates on all \(n\) sites in (3), even those omitted when selecting the primary and secondary marks.
Here is the use of (1).
Take a fixed number of full independent circular Gaussian columns of variance \(1/n\), independent of the arrays, and write \(G_i\) for their row at site \(i\).
We may run the following test for \(O(1+(\log n)^{22})\) lists of a fixed maximum width, allowing repetitions between lists.
In each use keep only distinct columns.
The same test applies to the conjugated letters in the transposed orientation.

There are fixed \(\epsilon,\xi\in(0,1/4)\) and \(K_0>0\) such that almost surely eventually the following holds simultaneously.
For \(E'\subset[n]\) of size \(l'=\lfloor(1+\epsilon)l\rfloor\) with \(1\le l\le l'\le\xi n\), take arbitrary complex rows \(a_{hj}\) of fixed bounded length.
At each of at least \(l\) sites \(h\in E'\) require some \(R_h'\in\mathfrak R\) with \(\|a_{hj}\|_\infty\ge1\) for **every** \(j\in R_h'\).
For every matrix \(C'\) of compatible size, some \(i\notin E'\) with diagonal entries bounded by one and outside any stated diagonal sign exceptions satisfies both
\[
        \|Z_i\|> e^{-v_n} n^{-K_0},\qquad
        \|Z_i+G_i C'\|> e^{-v_n} n^{-K_0},\qquad
        Z_i=\sum_{h\in E',j>0}(W_j)_{ih}a_{hj}.                       \tag{5}
\]
Thus the Gaussian term may have an arbitrary common site mask, even one chosen after seeing all the entries.

Choose a fixed \(c>2\) less than the liminf in (2c) and put \(r=e^{-v_n}\).
At every edge in each active color write \(p'=p_{ihj}=p_{hij}\) for its own number.
Represent the law using a fair choice between two values separated by more than \(r/2\) with probability \(2p'\), and a residual draw otherwise.
All representations are independent by unordered pairs and colors.
At \(p'=0\) only the residual draw is used.
For \(p'>0\), if a closed ball of radius \(r/2\) carries at least half the mass, take submeasures of mass \(p'\) there and outside the concentric closed ball of radius \(r\), and pair their normalized draws.
The concentration bound supplies the second submeasure.
Otherwise take independent copies conditioned on distance greater than \(r/2\).
This event has probability at least \(1/2\), so the average endpoint law is dominated by twice the initial law.
The stated mixture is possible in either case for large \(n\).
Only this proof of (5) uses these auxiliary draws.

Expose the indicators and candidate pairs before the fair choices, independently of the Gaussian lists.
Write \(d_{ihj}\) for the oriented difference of the two candidates, where present.
For a list of width \(d\), almost surely eventually the following holds for every fixed \(h,j\), every \(u\in\mathbb C^d\), and arbitrary signs on the rows.
On at most \(d\) distinct rows with candidate pairs can one have
\[
                |G_i u\pm d_{ihj}|\le 4r n^{-K_0}.
\]
Indeed for any \(d+1\) specified rows and signs the corresponding fixed vector has norm at least \(r/2\).
Its distance to the column space of the Gaussian restriction is the modulus of its projection onto a uniform complex unit direction.
For a fixed unit vector the probability of projection modulus at most \(s\) is at most \(d s^2\) for \(0<s<1\) and \(d\ge1\).
This follows by normalizing \(d+1\) independent standard complex Gaussians, since the ratio of the first squared modulus to the sum has lower tail \(1-(1-s^2)^d\).
At width zero the assertion is immediate.
The union over \(O(n^{d+2})\) choices and the allowed lists is summable for \(K_0\) larger than the maximum width plus eight.

Fix \(E'\), a set of \(l\) indicated sites \(h\), a qualifying set \(R_h'\) per such site and one entry index \(\nu_{hj}\) witnessing the bound per \(j\in R_h'\).
Write \(g'\) for the fixed number of active colors.
Condition also on the diagonals.
For every fixed small \(\eta>0\), almost surely eventually at least \((1-\eta)n\) rows have every diagonal bounded by one and satisfy any required signs, by (D-trunc), the independent Bernoulli upper tail and the assumed sign exception count.
Let \(I'\) be the set of such rows outside \(E'\), with \(|I'|\ge(1-\eta-\xi)n\).
Among the selected entries \((h,j)\) with \(j\in R_h'\) in each of these rows, if any has a candidate pair, retain one fair choice, taking the first such pair.
Freeze every other variable.
Before exposing the indicators, the number \(m'\) of retained choices on these exterior rows is a sum of independent indicators with parameters
\[
           q_i=1-\prod_{h\ {\rm selected},\,j\in R_h'}(1-2p_{ihj})
               \ \ge\ 1-e^{-2s_i},\qquad
           s_i=\sum_{h\ {\rm selected},\,j\in R_h'}p_{ihj}\qquad(i\in I').
\]
Here the row set uses only the diagonals and \(E'\).
By (2c) and its cap, with \(C_2'=g' C_0'\),
\[
      \sum_{i\in I'}s_i\ge(c-C_2'(\eta+\xi))l\log n,\qquad
                      s_i\le C_2'l\log n/n .
\]

Call a choice bad if for at least one mask bit all real and imaginary parts of the corresponding sum in (5) have modulus at most \(r n^{-K_0}\).
At a retained row for \(h,j\), the two candidate choices cannot both be bad with the same mask bit, by separation and \(|(a_{hj})_{\nu_{hj}}|\ge1\).
If both are bad with opposite bits, subtract in coordinate \(\nu_{hj}\) and divide by \((a_{hj})_{\nu_{hj}}\).
This gives the preceding Gaussian inequality for \(h,j\) with \(u\) the corresponding column of \(C'\) divided by that same coefficient, up to sign.
Consequently, on the stated Gaussian event at most \(d g' l\) of the retained rows can have both choices bad.

The patterns of bad choices on these rows are determined by \(O(m')\) affine real hyperplanes in \(O(l)\) real variables, namely the coefficients and \(C'\).
At equality a sufficiently small common contraction preserves the pattern and avoids all the hyperplanes, since the thresholds are strictly positive.
For counting the patterns one may ignore the lower bounds on the coefficients after contraction.
By the [hyperplane region count](Yin_C_F0398_v1.md#spread) the number is at most \(\exp(C l\log(2+m'/l))\).
For each fixed \(\lambda>0\) this is at most \(\exp(C_\lambda l+\lambda m')\).
Only count patterns arising from admissible coefficients before contraction.
Their individual conditional probabilities of giving all bad choices are at most \(2^{d g' l-m'}\) by the independent fair draws.
Failure of (5) requires such a pattern.
Thus, after averaging in \(m'\), the failure probability on the good Gaussian and diagonal events for these fixed indices is at most
\[
       \exp\left(C'_\lambda l-
            (1-e^\lambda/2)\sum_{i\in I'} q_i\right).
\]
The Gaussian event uses the indicators but the bound is obtained by dropping its indicator after the fair-choice estimate.

There are at most \(\exp(l'\log(e n/l')+C l)\) choices of the fixed indices.
Take \(\lambda,\eta,\epsilon,\delta>0\) sufficiently small and then \(\xi>0\) sufficiently small so that
\[
            (c-C_2'(\eta+\xi))(2-e^\lambda)(1-2\delta)>2+2\epsilon .
\]
For \(C_2'l\log n/n\le\delta\) use \(q_i\ge 2s_i(1-2\delta)\).
The combined bound is at most \(\exp(-(1+\epsilon)l\log n+O(l))\).
For \(b'=C_2'l\log n/n>\delta\), concavity gives \(q_i\ge (1-e^{-2\delta})s_i/b'\), so \(\sum_{i\in I'} q_i\) is at least a fixed positive multiple of \(n\).
Decrease \(\xi\) to absorb \(\xi\log(e/\xi)\) and the other terms of order \(O(\xi)\) in the exponent per site.
This leaves an exponentially small bound.
Both ranges are summable over \(l,n\) and the allowed lists, proving (5).

To apply (5), take bases \((A_\nu)_\nu\) of \(N_*\mathcal V\) and \((C_\mu')_\mu\) of \(N_* \mathcal T\).
In the first basis one can use a sublist of \(N_*\mathcal B\).
For any scalar row \(\rho\) acting on the solution stack with all channel matrices repeated on the copies, put
\[
          Y_i=(\rho A_\nu S_i)_\nu,\qquad
               C_\mu' N_j=\sum_\nu (D_j)_{\mu\nu} A_\nu .
\]
These expansions exist for the drift too by stability under \(L_{0,D}\).
For each \(\mathcal J\) satisfying (2a) the stack of \(D_j\) over \(j\in\mathcal J\) is injective, with a uniform lower bound on the regular compact set since only finitely many color sets occur.
Apply each \(C'_\mu\) and then \(\rho\) to the original equations.
Whenever the solutions use common masked Gaussian probes, the resulting exact equations have the form
\[
          D_0Y_i+\sum_{j>0,h}(W_j)_{ih}D_jY_h
                                  =\chi_i\,G_i C',                    \tag{6}
\]
identifying the row on the right with its transpose, where \(\chi_i\in\{0,1\}\) and \(C'\) is arbitrary.
We use (6) only outside any diagonal sign exceptions and sites with large diagonal, but keep the input on **all** sites in its sum.
Let \(r_1\ge\cdots\ge r_n\) be the decreasing site norms.
For \(l\le\xi n/2\) take the largest \(l'=\lfloor(1+\epsilon)l\rfloor\) sites for \(E'\).
If \(r_l>0\), on each of the first \(l\) sites \(h\) take all colors with \(\|D_jY_h\|_\infty\ge c' r_l\) as \(R_h'\).
For sufficiently small \(c'>0\) depending on the compact set, the remaining colors cannot satisfy (2a) by joint injectivity.
Thus \(R_h'\in\mathfrak R\) at each such site.
Apply (5) with the transpose rows of the \(D_jY_h\) after dividing by \(c' r_l\) and including the negative of the Gaussian forcing at the same scale.
The remaining off-diagonal entries have polynomial norm almost surely eventually by the second moment and Markov's inequality at \(n^3\).
The diagonal terms at the row provided by (5) are bounded by one.
Thus the exterior row equation gives
\[
              r_l\le \exp\big(C(v_n+\log n)\big)\, r_{l'+1}.
\]
Indeed outside \(E'\) the drift and every remaining input multiply vectors of norm at most \(r_{l'+1}\).
This argument includes \(r_{l'+1}=0\) and rules out a positive \(r_l\) in that case.
Since \(l'+1>(1+\epsilon)l\), iterating \(O(\log n)\) times yields
\[
   \max_i\|Y_i\|\le e^{C(v_n+\log n)\log n}\,
                               r_{\lfloor\xi n/2\rfloor}.              \tag{7}
\]
The zero space requires no estimate.
All constants are for fixed channel orders.

<a id="visibility"></a>
## Selecting primary sites that suffice on the omitted set too

Use the [ordinary sites](Yin_C_F0502_v1.md#ordinary), with all sites of diagonal magnitude above one and all designated sign exceptions omitted.
In the version under (2b) only the exterior rows in (5) and the target ordinary rows need to satisfy the equations, with all input sites still present.
Apply (7) for every row \(\rho\) acting on the stack.
Using the fixed basis and equivalence of norms on its coordinate space gives at least \(\lfloor\xi n/2\rfloor\) sites satisfying
\[
      \max_{D'\in\mathcal B} |\rho N_* D' S_i|
          \ \ge\ e^{-\ell_n}\max_{h\in[n],\,D'\in\mathcal B}
                                    |\rho N_* D' S_h|,\qquad
       \ell_n=C(v_n+\log n)\log n=o(g_1).                              \tag{8}
\]
The large sites can vary with the row and level.
For the two separate tuples apply this argument to each one separately.
One does not need (8) for the untransformed columns \(S_i\).

Apply the [primary selection by minors](Yin_C_F0643_v1.md#sites) with this improvement.
On each grid disk choose \(d_0\) distinct sites \(h_\nu\) and matrices \(D_\nu\in\mathcal B\), with \(d_0\) equal to the fixed stack size.
On the good part of the disk they can now be required to give
\[
             N_* D' S_i=\sum_{\nu=1}^{d_0} c_{iD'\nu} N_* D_\nu S_{h_\nu},
             \qquad |c_{iD'\nu}|\le e^{g_1/100}
                  \quad(i\in[n],\ D'\in\mathcal B).                   \tag{9}
\]
For clarity, at the test point \(z'\) take the full matrix with columns \(\Delta N_*D' S_i\) on **all** sites and let \(l\) be its rank, equal there to the generic rank.
Normalize on the row space to have orthonormal rows.
For each new column choose a unit direction orthogonal to the previously selected columns until \(l\) have been taken.
The scalar values of that direction before selecting are a row test of (8), with maximum at least \((n|\mathcal B|)^{-1/2}\).
Use a pool of allowed primary sites missing fewer than \(\xi n/4\) sites from \([n]\).
Thus at least \(\xi n/5\) unused allowed sites give some column at distance at least \(b'=e^{-\ell_n}/\sqrt{n|\mathcal B|}\) to the preceding span.
Padding as needed, at least \(c n^{d_0}\) lists give a volume ratio at least \((b')^l\) to the full matrix in the order-\(l\) exterior norm.
The ratio is unchanged on undoing the normalization by factoring out the fixed rank-\(l\) column space isomorphism.

Use the [height deficit argument for lists of minors](Yin_C_F0641_v1.md#disk) with \(w=n^{1-1/1000}\), applied to the full list and all but fewer than \(c n^{d_0}/2\) choices of the restricted list.
All degrees are \(O(n)\) after clearing fixed field denominators.
The integrated rate still permits a union over \(O(1+(\log n)^{22})\) lists of probes.
Submean from the test point gives log loss at most \(g_1/1000\) for the selected exterior norm compared with its upper height except on relative area \(O(w/g_1)\).
A largest nonzero pivot minor at each such level bounds every replacement coefficient by the ratio of the full to the selected exterior norm times a fixed factor.
The preceding volume comparison and full deficit therefore give (9), since \(w,\ell_n=o(g_1)\).
The zero rank uses the zero representation.
One can select distinct lists in the two separate orientations by the same argument, making the finite tolerances smaller.

<a id="representation"></a>
## Using the selected sites

For each ordinary \(i\) apply (3) with \(N_*\) on the left, or its one-step version under (2b).
Insert (9) in every term.
The coefficients grow by at most a polynomial in \(n\) times a fixed power of \(1+\max_j\|W_j\|\) in addition to the loss \(e^{g_1/100}\).
The logarithm of this additional factor is \(o(g_1)\) by (1) and the almost sure off-diagonal bound, and only the latter bound is required under (2b).
Finally write each \(D_\nu\) as \(\sum_{j>0}K_{\nu j}N_j\) with \(K_{\nu j}\in\mathcal T\) by (2), using fixed coefficients over the field.
Multiplying these \(K_{\nu j}\) by the collected scalar coefficients gives (T).
There is no need to continue the selected \(K_{i\nu j}\) as functions of the level.
The selection uses the full set of site columns in the normalization of the minors, and only the sites in the primary pool for the representation.

## Current assessment

[Selected decision](#decision-spread-reviewed)

## Assessment history

### Decision spread-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:50 |
| status | open |
| reason | A sparse vector test on all sites and the iteration through the normalized noise ideal propose (T) with no requirement that each diagonal factor carry noise. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Reproduction on solution columns](#statement) | Formula (T), simultaneous site estimates and tests under the stated assumptions on the tuple, forcing and column lists. |
| argument | [Stable actions](#argument) | Whole proof for ordinary rows and all input sites, including the weaker concentration and diagonal hypotheses. |
| support | [Weaker hypotheses](#partial) | Conditions (2a)–(2c) and the precise use of the diagonal growth restriction. |
| support | [Sparse estimate](#sparse) | Test (5) with arbitrary Gaussian mask, summability over sites and sizes and recurrence. |
| support | [Site selection](#visibility) | Combined visibility and the minor comparisons at a point and on disks. |
| support | [Representation](#representation) | Recovery by a fixed number of sites from any permitted pool. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from moving denominator kernels in the singular evaluation. |
| dependency | [independent Hermitian arrays](Yin_C_F0628_v1.md#statement) | Original independent arrays and sheet convention. |
| dependency | [the construction of the channel actions](Yin_C_F0643_v1.md#actions) | Normalized channel algebra and stable powers for a full tuple. |
| dependency | [the auxiliary block calculation](Yin_C_F0643_v1.md#prescription) | Auxiliary matrix units and the stable output-to-input actions. |
| dependency | [primary selection by minors](Yin_C_F0643_v1.md#sites) | Primary site selection using volume and fixed grid estimates. |
| dependency | [the signed comparison](Yin_C_F0645_v1.md#statement) | Common signed array setting with exceptional diagonals. |
| dependency | [hyperplane region count](Yin_C_F0398_v1.md#spread) | Counting patterns of a bounded number of affine inequalities per selected row. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Test sites with the diagonal exemptions omitted. |
| dependency | [height deficit argument for lists of minors](Yin_C_F0641_v1.md#disk) | Minor norms, integrated height deficits and passage to a disk. |

### Decision spread-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:59 |
| status | proved |
| reason | The independent review verifies the capped concentration sum, the uniform sparse estimate with a shared mask, and the passage from stable actions to (T). Each of the selected tuples has its own area exception common to all ordinary target sites and stacked columns. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Reproduction on solution columns](#statement) | Formula (T), simultaneous site estimates and tests under the stated assumptions on the tuple, forcing and column lists. |
| argument | [Stable actions](#argument) | Whole proof for ordinary rows and all input sites, including the weaker concentration and diagonal hypotheses. |
| support | [Weaker hypotheses](#partial) | Conditions (2a)–(2c) and the precise use of the diagonal growth restriction. |
| support | [Sparse estimate](#sparse) | Test (5) with arbitrary Gaussian mask, summability over sites and sizes and recurrence. |
| support | [Site selection](#visibility) | Combined visibility and the minor comparisons at a point and on disks. |
| support | [Representation](#representation) | Recovery by a fixed number of sites from any permitted pool. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from moving denominator kernels in the singular evaluation. |
| dependency | [independent Hermitian arrays](Yin_C_F0628_v1.md#statement) | Original independent arrays and sheet convention. |
| dependency | [the construction of the channel actions](Yin_C_F0643_v1.md#actions) | Normalized channel algebra and stable powers for a full tuple. |
| dependency | [the auxiliary block calculation](Yin_C_F0643_v1.md#prescription) | Auxiliary matrix units and the stable output-to-input actions. |
| dependency | [primary selection by minors](Yin_C_F0643_v1.md#sites) | Primary site selection using volume and fixed grid estimates. |
| dependency | [the signed comparison](Yin_C_F0645_v1.md#statement) | Common signed array setting with exceptional diagonals. |
| dependency | [hyperplane region count](Yin_C_F0398_v1.md#spread) | Counting patterns of a bounded number of affine inequalities per selected row. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Test sites with the diagonal exemptions omitted. |
| dependency | [height deficit argument for lists of minors](Yin_C_F0641_v1.md#disk) | Minor norms, integrated height deficits and passage to a disk. |
| review | [Independent review](../audits/reviews/Yin_R_F0661_v1.md#finding) | Independent review of marked column reproduction, the aggregate concentration condition and the sparse estimates on all sites. |
