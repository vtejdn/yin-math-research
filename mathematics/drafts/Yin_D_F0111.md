---
author: Yin
---

# Simultaneous recovery with many diagonal values

<a id="scope"></a>
## The remaining uniform question

This development argument for Yin from 2026-12-27 concerns [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The [signed comparison with arbitrary real diagonal shifts](../claims/Yin_C_F0723_v1.md#statement) now uses prescribed tests at each point.
For the [ordered packet comparison](../claims/Yin_C_F0681_v1.md#packets) one may instead need a common space of errors for all points of a disk and a predicted subspace chosen after seeing the internal records.
The proposed transfer below is an alternative for that purpose.
Its uniform assertion and subsequent use on a disk remain unreviewed.
The last sections retain the proposed disk selection for affine middle maps in the positive probability regime.
That selection does not give a rare event estimate.

Use the [normalization and pools (1)–(2)](../claims/Yin_C_F0723_v1.md#normalization) there.
For the application keep the two scales and common reference from [the order of choices](../claims/Yin_C_F0723_v1.md#limits).
Use the same numbers for formulas in the alternative to permit direct comparison of their input requirements.

<a id="finite"></a>
## A common linear recovery for coefficients depending on site data

The following replacement for [the finite transfer](../claims/Yin_C_F0704_v1.md#statement) permits continuously varying row coefficients.
It is useful also when the limiting coefficients lose rank.
All sizes of channel spaces and the number of scalar parameters are fixed.

Let \(D_i(p),B_{ij}(p):\mathbb C^l\rightarrow H_i\) be uniformly bounded, with the dimensions of \(H_i\) bounded.
The maps are polynomials of bounded degree with uniformly bounded coefficients in a bounded list of complex parameters \(p\).
The polynomial coefficients themselves may depend arbitrarily on \(i,n\) and on the data available before exposing the ordinary square.
They are fixed across \(p\).
For \(A_{i0}=D_i,\ A_{ij}=B_{ij}\) assume that for every admitted \(p\) and nonzero subspace \(E\subseteq\mathbb C^l\),
\[
 \frac1{|O|}\sum_{i\in O}
 \#\left\{\text{eigenvalues of }\sum_{j\ge0} A_{ij}(p)\pi_E A_{ij}(p)^*
                          \text{ at least }\lambda\right\}
                         \ge\dim E+\nu                              \tag{3}
\]
for fixed \(\lambda,\nu>0\).
Here and below observations have already been put in the equations, with their known values moved to the right.
The row maps for noise use the same input on every site.
In particular the array map to be tested is
\[
              x\longmapsto
  \left(D_i(p)x_i+\sum_{j>0,k\in O} V_{j,ik}B_{ij}(p)x_k\right)_{i\in O}.
                                                                        \tag{4}
\]
Use the array and omitted-square hypotheses of [the rectangular estimate](../claims/Yin_C_F0700_v1.md#statement).
Allow a fixed finite list of systems per partition, including the partition by observation and omission sets.
For translations take copies of the given auxiliary space and omitted columns, with a fixed number of prescribed site multipliers, or their images under prescribed block diagonal maps.
Include any additional deleted input columns when deleting further sites.
Their total parameter dimension before the initial recovery must be sufficiently small compared with \(n\).
The original translations are of dimension \(o(n)\) in our application.
An additional space of errors \(Z\) on the outputs, of arbitrary dimension, may be specified after seeing the array.

The conclusion needed here is the following.
For any fixed small \(\xi>0\), except with exponentially small failure, the input is recovered off at most \(\xi n\) sites to error \(n^{C}\) times the output error in Euclidean norm modulo translations and \(Z\).
The recovered coordinates are taken modulo a space of dimension \(C\dim Z\), independent of \(p\), with the exceptional set also independent of \(p\).
In other words, the distance of the input on these sites to that space has the indicated upper bound.
Both the space and exceptional set can use the realized array.
The assertion is simultaneous in \(Z\).
We detail the argument because merely approximating the varying drift by a constant can leave an error multiplied by an unbounded solution.

<a id="scaling"></a>
### A polynomial lift and a change of norms

It suffices first to recover one unit row of the input, possibly depending on \(p\).
Use finitely many balls of fixed sufficiently small radius covering the bounded parameter set.
Use a predetermined mesh of centers and retain only balls meeting the tests of (3), allowing for the fixed small displacement to the center.
Indeed on a sufficiently fine mesh (3) holds at each needed center with threshold \(\lambda/2\), by the norm bound on the changes.
At this center restrict each output to the span of eigenvectors above a small fixed threshold \(\lambda'<\lambda/4\) for \(\sum_j A_{ij}A_{ij}^*\).
The deleted part of the block row has norm at most \(\sqrt{\lambda'}\).
Thus the numerical rank counts at the center still give the same gain, by the singular value inequality for a perturbation of norm \(\sqrt{\lambda'}\).
Shrink the mesh size so the block rows onto these restricted outputs stay surjective with bounded right inverses on a slightly enlarged ball.
Zero output rows may simply be omitted.
Use the restricted maps in this paragraph and the next ones.

Translate the parameter center to zero.
Write \(A_{ij}(p)=\sum_{|\beta|\le b} A_{ij,\beta}p^\beta\) and \(h_k\) for the number of monomials of degree at most \(k\).
Take the lifted input of dimension \(l h_k\) and, for \(k>b\), row maps
\[
       (L_{ij} x)_\gamma=\sum_\beta A_{ij,\beta}x_{\gamma+\beta},
                        \qquad |\gamma|\le k-b .
\]
They intertwine the original maps by the input \(v_k(p)\otimes x\) and output \(v_{k-b}(p)\otimes y\), where \(v_k\) lists the monomials.
For a plane \(Q\) in the lifted input, order monomials by total degree, breaking ties arbitrarily.
Let \(E_\gamma\) consist of the \(\gamma\)-coordinates of vectors in \(Q\) whose strictly later coordinates vanish.
Their dimensions sum to \(\dim Q\) by successive elimination.
For \(|\gamma|\le k-b\), leading coordinates of images of such vectors contain \(\sum_j A_{ij,0}E_\gamma\) in the sum of the images, with no later coordinates.
Thus with \(0<\zeta<\nu/(2l)\),
\[
 f(Q):=\frac1{|O|}\sum_i\dim\sum_j L_{ij}Q-(1+\zeta)\dim Q
 \ \ge\ (\nu/l-\zeta)\dim Q-(1+\nu/l)l(h_k-h_{k-b}).                 \tag{5}
\]
Choose \(k\) fixed so that \(f(Q)>0\) when \(\dim Q\ge h_k\).
This is possible since \(h_{k-b}/h_k\rightarrow1\).

Take a minimizer \(Q_*\) with largest dimension.
All possible dimension lists at a fixed size are finite.
Since \(f(0)=0\), \(\dim Q_*<h_k\).
Project off \(Q_*\) on input and off \(\sum_j L_{ij}Q_*\) at output \(i\), obtaining maps \(L'_{ij}\) with quotient projections \(P,P_i\) respectively.
They satisfy \(L'_{ij}P=P_i L_{ij}\).
For every nonzero plane in the new input the objective in (5) for these maps is strictly positive by taking its preimage and subtracting \(f(Q_*)\).

On positive definite Hermitian \(G\) minimize
\[
  \frac1{|O|}\sum_i\log\det\left(I+\sum_j L'_{ij}G(L'_{ij})^*\right)
                                      -(1+\zeta)\log\det G .
\]
For existence at each fixed size, pass to converging ordered orthonormal eigenframes along a putative escaping sequence.
Write the eigenvalues as \(\exp s_a\) in decreasing order.
For each row choose independent images of the limiting frame vectors under the maps, greedily extending a basis at each successive frame vector.
The counts through index \(a\) are the ranks on the corresponding limiting initial planes.
In the determinant expansion as a sum of squared minors of the columns with factors \(\exp(s_a/2)\), keep the chosen columns through the last positive \(s_a\).
Their unweighted Gram determinant stays bounded below at this fixed size.
Summation by parts therefore bounds the objective below by a fixed constant plus
\[
     \sum_a(s_a^+-s_{a+1}^+) f'(E_a)+(1+\zeta)\sum_a s_a^- ,
\]
where \(f'\) is the strictly positive quotient objective, \(E_a\) the limiting initial plane, \(s_a^-=\max(-s_a,0)\), with zero appended to the positive parts.
This tends to infinity on an escaping sequence.
At a minimum put \(W_i=(I+\sum_j L'_{ij}G(L'_{ij})^*)^{-1/2}\) and \(C_{ij}=W_i L'_{ij} G^{1/2}\).
Differentiation in every Hermitian direction and the definition give
\[
       \sum_j C_{ij} C_{ij}^*\preceq I,\qquad
      \frac1{|O|}\sum_{i,j} C_{ij}^* C_{ij}=(1+\zeta)I .               \tag{6}
\]
The first bound in particular controls the drift separately.
No condition number of \(G\) is needed.

The input transfer is \(Y=G^{-1/2}P(v_k(p)\otimes I_l)\), and the output transfer is \(Z_i=W_i P_i(v_{k-b}(p)\otimes I_{H_i})\) on the restricted outputs.
Then \(C_{ij}Y=Z_i A_{ij}(p)\).
The input transfer is nonzero on a dense set in the ball.
Otherwise polynomial identity and the span of the evaluation vectors would put even the \(h_k\)-dimensional family for one nonzero input direction in \(Q_*\).
The uniform right inverses of the restricted block rows show \(\max_i\|Z_i\|\le C\|Y\|\) by (6).
Normalize all the transfers by \(\|Y\|\) and take limits at the other points of the ball.
The resulting stacked output maps lie in one bounded-dimensional linear space of lists of site maps, by the original monomial formula and closedness at each size.
The maps have bounded norm and the input transfer has norm one.
Unbounded coefficients in a basis of this linear space are harmless for the dimensions of translated spaces.

All the fixed numerical choices here may be made given the allowed data.
For instance (3) at a center, minimum dimension lists, quotient subspaces in orthonormal frames and the positive definite critical point in (6) use only real polynomial conditions at a fixed size with real quantifiers.
For the critical point use the rational inverse before multiplying by \(G^{1/2}\), with existence just proved.
One can select from the nonempty sets by real quantifier elimination as in [the diagonal choice](../claims/Yin_C_F0701_v1.md#choice), using compact subsets when needed by bounding the variables and bounding the nonzero minors in a fixed rank pattern away from zero in successive integer bounds.

<a id="rectangles"></a>
### The two rectangles after the change of norms

Use the proof of [the rectangular estimate](../claims/Yin_C_F0700_v1.md#statement) with a single input space, zero observation, drift \(C_{i0}\) and noises \(C_{ij}\), padding the outputs by zeros to fixed dimension.
The changes to its estimates (4) and (5) are as follows.

* In [the cap argument](../claims/Yin_C_F0700_v1.md#cap), (6) implies
  \(\sum_{i,j>0}\|C_{ij}v\|^2/|O|\ge\zeta\|v\|^2\).
  Consequently for each large input site in the top set \(F\), a fixed fraction of output rows has a noise image at least a fixed multiple of its norm.
  Double counting gives a set \(J\) of a fixed positive fraction of rows outside \(F\) seeing that lower bound on at least a fixed fraction of the columns of \(F\), for \(|F|/n\) sufficiently small.
  Use the copied-row test there with coefficients \(C_{ij}p_l\) depending on the output row \(i\).
  For each witnessing input, on each such row a color and output coordinate give the scalar concentration estimate, allowing the color and coordinate to depend on the row.
  One may fix the good rows by a subset choice before counting, or count just witnesses meeting the column threshold and the small-output test together there.
  For the latter, fix at least a third of the rows of simultaneous successes and use those rows in the copied experiment with the same column thresholds relaxed by a factor two.
  The row permutations preserve these thresholds and the output patterns are still given by the same number of linear inequalities.
  There is no parameter per output coefficient.
  The remaining terms from the complement of \(F\) use the ordinary scalar output estimates on each input coordinate followed by bounded row maps.
  Hence (9) there follows with the same normalization.
* Use [one covariance plane and the old projection](../claims/Yin_C_F0700_v1.md#planes), with input plane \(E'\) from the net and \(N_j\) acting by \(C_{ij}\) at site \(i\).
  The large singular spaces and all the dimensions discarded there have the same bounds.
  The trace of the block sum \(C^I\) there before any deletions, using the whole \(O\), is now exactly \((1+\zeta)|O|\dim E'\) by (6).
  The block norm is at most one.
  Removing the new columns and projecting away the old images of \(E'\) therefore leaves a trace at least \(c n\), after taking all additional losses small compared with \(\zeta n\).
  The drift annihilation and the Hilbert–Schmidt comparison (13) there apply literally to these block diagonal \(N_j\), giving the same order of trace from the noises.
  The [independent rows](../claims/Yin_C_F0700_v1.md#cross) have the indicated covariance lower bounds with \(C_{ij}\) in each row.
  Their Gaussian comparison, small-ball estimate and the replacement by the net centers use bounded input and output dimensions, the common bounded norms and that trace bound.
  The errors for changing the input vector use the scalar clipped output estimates before the bounded maps, just as in the cap argument.
  This proves (4) there with the same freedom to pay any fixed exponential cost in set choices in the rectangle tests.
  The [one inverse outside a small set](../claims/Yin_C_F0700_v1.md#inverse) then gives (5) there since the output dimension remains \(O(n)\).

In this application put the images of every allowed translation in the free space by taking all maps of a basis of the finite-dimensional span of the \(Z_i\) lists.
For example a prescribed family of columns in the original site space contributes at most a fixed multiple of its dimension, including after any prior prescribed site multipliers.
This is before the first rectangle.
All these data are known given the auxiliary data and the pairs incident to the deleted sites.
Use the same finite span on the additional space \(Z\) only after obtaining the inverse.
Take every coordinate projection of the resulting image under the inverse.
The common exceptional set and the sum of these spaces over the finite mesh work for every parameter.
Applying a norm-one row to the normalized \(Y\) to obtain a unit row on the original input now recovers this row.

For induction write \(x_i=v a_i+J y_i\) with \(v\) the conjugate column of the recovered row and \(J\) any isometry onto its orthogonal complement.
Delete the common exceptional sites, including the corresponding incident columns among the translations.
The restricted input maps \(A_{ij}J\) satisfy (3) by testing \(J E\), with at most a small decrease of the gain for the deleted fraction.
Include the entries of \(J\) as further bounded parameters.
The contribution of known \(a_i\)'s is an error of polynomial cost modulo a common space of dimension \(C\dim Z\).
Indeed the ordinary letter norms are at most \(n^3\) as in [the exterior recovery](../claims/Yin_C_F0680_v1.md#exterior), and applying (4) to the additional space uses only a fixed number of coefficient matrices by expanding the polynomials, with \(v\) also a parameter.
The new common space need not be known before testing the next inverse.
That test gives a simultaneous statement for all such additional spaces.
At the deleted inputs allow arbitrary columns on each letter and channel followed by each of the prescribed row multipliers.
These spaces have dimension at most a fixed multiple of the number deleted and are given upon exposing the incident entries.
Take the initial tolerances small enough for all later uses, working backwards over at most \(l\) steps with the uniform margin decreased by at most half.
One may union over all the deletion sets at each step, using the original independent rectangle tests for each fixed choice.
Thus selecting the actual sets later does not condition those tests on the previous inverses.
The induction gives the asserted common space, errors and exceptional set for (4).

<a id="join"></a>
## How the common error space would be used

Take [the product rules and observed masks (7)–(9)](../claims/Yin_C_F0723_v1.md#words).
In forming the first recovery put all site masks, products of those masks and entries of the diagonal shifts among the prescribed row multipliers.
All other bounded channel coefficients can be the parameters of (4), since they and the coefficients of their finite expansions can be entered separately.
The [rank margin](../claims/Yin_C_F0723_v1.md#gain) is the intended input to the transfer above.
For an arbitrary predicted space use the simultaneous extra space \(Z\), copying that space into the observed output slots and their indicated mask multiples.
The inverse is to be chosen before that space, unlike the prescribed use with records incident to the deleted centers.

Use [the recovery (10)–(13)](../claims/Yin_C_F0723_v1.md#exterior) and [the transport and identity drives (14)–(16)](../claims/Yin_C_F0723_v1.md#transport).
At each exterior step keep the initial extra vector and apply the [monomial count](../claims/Yin_C_F0693_v2.md#array) in the bounded number of channel coefficients, treating the site multipliers as fixed.
The intended common site space then has dimension \(C(1+\log n)^C\dim Z'\) independent of level for a predicted \(Z'\).
One has to use a single choice of exterior inverse and omitted sets throughout this procedure.
Use the same extra space in the [sparse operator argument](../claims/Yin_C_F0723_v1.md#operator) after fixing the observations, with the pointwise estimate now taken modulo the common space.
The [center calculation](../claims/Yin_C_F0723_v1.md#comparison) is unchanged.

<a id="incidence"></a>
## Using many possible middle matrices on one disk

Use the positive section and common-member argument of [the finite diagonal theorem](../claims/Yin_C_F0703_v2.md#primary) with the signed candidate and median tests there.
For the primary pools use the preliminary mask and a fixed partition into positive parts.
Subdivide the pools to reserve positive disjoint groups for primary centers, secondary centers and secondary leaves.
The unused parts of each full-dimensional tuple pool can be made arbitrarily small fixed fractions, so a fixed positive set of secondary centers regular at the preliminary scale is available.
Use also only centers regular at the comparison scale, losing at most its small exceptional fraction.
All eligibility bounds follow by testing the fixed positive cuts and removing \(o(n^2)\) failed candidates as there.
Perform one primary exchange in every tuple pool together as in [the product of primary alphabets](../claims/Yin_C_F0713_v1.md#argument).
For a fixed number of positions the total injection collision loss is still \(O(1/n)\), the rank and degree costs are per primary center, and the prescribed axes are disjoint groups of these positions.
In particular the retained secondary probability is bounded below using only fixed cut fractions and the original probability tolerance.
No lower bound on the differences of two shifts occurs.

In (4) of the finite diagonal theorem the middle matrix is now \(K(i)\) from (16) at the secondary center.
Require success simultaneously over the fixed list of its middle maps and the selected primary rows, making the reverse tolerance smaller by a fixed factor.
The same exchange compares two leaves with the **same** \(K(i)\), since the choice in (16) is independent of the leaf and the member.
The resulting scalar tests on at least \(\theta n b_n\) pairs, with \(\theta>0\) fixed, are of the form
\[
    \left|u_i^{\mathsf T}\big(Y_l-c_{ill'}Y_{l'}\big)\right|
                  \le e^{t+9g_0},\qquad u_i=(1,M(t_i-c)).
                                                                         \tag{17}
\]
Here one can use the preliminary \(M\) for writing the affine coefficients of \(Y_l\).
The \(u_i\) are bounded on the allowed centers.
Each entry of \(Y_l\) has the common denominator and degree bound \(O(n)\) by the same cofactor calculation, with (16) affine in the fixed diagonal data.
Use \(g_0=n/(\log n)^6\).
The tests for the fixed number of labels share the pairs and the replacement pool.
The following detail replaces the first, prescribed-direction condition in [the incidence estimate](../claims/Yin_C_F0635_v1.md#statement).

Run its [direction sampling and basis argument](../claims/Yin_C_F0635_v1.md#bases) through (10) separately for each label with the same small grid, taking the exceptional pair and area allowances divided by the fixed label count.
Use the one-dimensional space generated by \(u_i\) in place of its kernel, with fixed constant direction after normalization.
The proof through (10) uses the marked scalar tests alone.
It gives matrices \(H_{al}\) for labels \(a\), formed from the sampled lists as there, such that at least \(\theta n b_n/2\) pairs satisfy
\[
             \|H_{al}^{-1}u_i\|\le e^{3g_0}\quad\text{for all }a .
\]
For each leaf let \(S_l\) consist of all allowed centers satisfying these inequalities with \(e^{4g_0}\) on the right, whether marked or not.
Except on the same type of negligible marking failure, at least \(c n\) leaves have \(|S_l|\ge c n\) for a fixed sufficiently small \(c>0\).
Here is a direct count.
Apply [the constant fraction word estimate](../claims/Yin_C_F0498_v1.md#words) as in [the normalized row count](../claims/Yin_C_F0635_v1.md#count) to the polynomial
\[
                    \sum_a \|B_{al}u_i\|^2
\]
with a threshold \(e^{7g_0}\) and arbitrary matrices \(B_{al}\), permitting a leaf subset by one zero-one parameter per leaf to suppress all tests off it.
The real parameter count is \(O(n)\), the degree is bounded, and the strong tests on this subset imply the required strict ratio for large \(n\).
The weak tests are contained in the tests with threshold \(e^{4g_0}\) in norm.
Apply the count on the subset of leaves with fewer than \(c n\) weak centers, where the global weak count is at most \(c n^2\).
Thus these leaves account for fewer than \(\theta n b_n/4\) strong marks.
The bound on marks incident to small leaf sets in that same argument proves the assertion.
Double counting gives at least \(c' n\) actual center indices for each of which at least \(c' n\) leaves work simultaneously for all the labels.

Use [the last grid argument](../claims/Yin_C_F0635_v1.md#fixed) with \((\operatorname{adj}H)u_i\) in place of \((\operatorname{adj}H)e_0\).
For a fixed center the same oscillation estimate applies to all sampled basis tuples.
Average the exceptional relative areas over centers, and discard points where more than \(c'n/4\) centers fail some such bound, at the same order of area cost by Markov's inequality.
At the point chosen in a last grid disk, retain at least \(c'n/2\) centers with the indicated leaves and the numerator estimates.
The denominator estimates concern only the sampled tuples and hold at all remaining comparison points.
Thus the same centers and their respective fixed leaf sets work throughout the retained part of that last disk.
For each center, take the common leaf set for all labels and the sum of their [grouped prediction spaces](../claims/Yin_C_F0635_v1.md#fixed).
Its dimension is \(O(n^{2/100})\) with the exponents there.
The argument uses no norm bound on \(Y_l\).
The available individual menus still have logarithmic size \(O(n\log n)\), as the choices of the finitely many candidate indices per leaf and the group indices have polynomial alphabets.
No union of the spaces over all center indices is needed.

<a id="derivative"></a>
## Selection and the two exterior factors

Use the [primary full row selection](../claims/Yin_C_F0698_v1.md#primary) with the full physical rows.
On the positive fraction of sites on which the selected rows give representations, the recovery (10)–(13) with the independent masked probes included in the translations gives the norm comparison (8) there for each \(H_s A\) from (15).
Indeed the force is then in the translations, and the observation is tested with \(Z'=0\).
This gives a positive fraction of possible site indices for \(s_R\), common to every bounded \(A\in\mathscr A_c\).
Use the right factor \(H_{s_R}A\) in the represented row.
On the common leaf set for any of the successful centers from (17) the operator estimate above gives (12) of [the probe transfer](../claims/Yin_C_F0698_v1.md#transfer) for \(H_{s_L}A'\) and at least a fixed positive fraction of site indices \(s_L\).
Here \(Z'\) is the joint prediction space on that set.
Use the translations without the probes.
The extra space is fixed for the individual prediction menu before the probes, and the cost in the sparse operator test has \((r+1)(k+1)\le m_n\) and \(k\log n=o(g_0)\), since \(k\le(\log n)^9+O(n^{2/100})\).
The uniform filter, the value and singular direction estimates (10)–(13) there now apply simultaneously for the fixed lists of \(A,A'\), using \(\Phi(H_{s_L} A')\) for the left factor before contraction.
The representation costs and the exponents of the height tests are unchanged up to fixed factors in the constants.

For each marked letter use the same grids independent of the probe tuple, choosing the covering centers on a fixed lattice as in the two grid proofs.
On a retained last grid disk a successful tuple supplies at least \(c'' n^3\) triples of indices \((s_R,i,s_L)\) with the preceding representations and prediction spaces, for some fixed \(c''>0\).
The primary representations on the disk use the same selected primary pool, with all minor and height exceptions treated as in the primary argument.
One may state success here for the representations and the prediction bounds alone.
The pointwise Gaussian filter and coefficient tests hold simultaneously over the individual menus except on their separately integrated negligible sets.
As in [the probe averaging](../claims/Yin_C_F0698_v1.md#transfer), off an arbitrarily small area at the prescribed probability tolerance at least half the tuples work.
More explicitly, on each last disk use the tuples for which the disk has a witness point after its exceptional sets.
Their representations and grouped bounds persist away from those sets.
Discard disks with fewer than half such tuples by the same averaging.
At each retained disk some triple works for at least \(c''k_n/2\) tuples.
Keep just one such triple and their corresponding spaces on that disk.
For those tuples the measure lost by discarding points where fewer than half of them still work is bounded by the sum of their exceptional areas times \(4/(c'' k_n)\).
The exceptions used for this last step are the grid oscillation, base deficits and minor exceptions, of relative area tending to zero after integration.
The fixed tolerances for reverse returns and leaf errors are used to find witness points before this step.
In particular after a witness in the last disk has fixed the center and leaves, the grouped bounds there follow from the disk suprema in the incidence proof.
They no longer require a new set of successful marked pairs at each point.

Apply [the two coefficient recoveries](../claims/Yin_C_F0698_v1.md#coefficients) to this positive fraction of the tuples.
The simultaneous polynomial small-value estimate pays the same order of exponent for any fixed positive fraction, by taking a subset of that cardinality and summing over at most \(2^{k_n}\) choices.
The additional \(n^3\) possible triples at a fixed level cost \(O(\log n)\) in logarithms.
The remaining menu and net costs \(O(l_n g_0+k_n+n\log n)\) are \(o(k_n g_0)\).
The final exclusion uses the individually selected spaces only for this one triple per disk and the successful tuples.
Its dimension is \(O(k_n n^{6/100}(1+\log n)^C)=o(n)\) as in [the finite-label derivative proof](../claims/Yin_C_F0703_v2.md#derivative).
These choices can vary between letters, tests and disks.
The common exclusion is their sum, with conjugates.
Thus for each fixed polynomial derivative test the contraction estimate holds on the final support for the paired directions
\[
          \Phi(H_{s_L}A') N_j K(i) N_j H_{s_R} A,\qquad
                   A',A\in\mathscr A_c ,                             \tag{18}
\]
first on the finite lists and then for bounded expansions.
Both site endpoint orders are needed, as addressed below.
Every tested coefficient formula is fixed for a given triple and the common probe slots, so the multilinearity and omitted-group argument of the cited proof applies unchanged.

For one fixed polynomial test use the corresponding triples for all its marked letters.
Take the [invertible marked sum](../claims/Yin_C_F0694_v1.md#words) at \(c\), and in each summand \(L N_j K N_j R_0\) use (18) with \(A'=\Phi(L)\), \(A=R_0\), retaining the indicated \(K(i)\).
These exterior factors are allowed since \(L\) and \(R_0\) were ordinary actions supported on the selectors.
The resulting sum \(\widetilde D\) is supported on \(p,e\), and differs from \(D_*\) by \(o(1)\) uniformly, by (15)–(16).
Moreover \(T_*\widetilde D\in\mathscr A_c\) with a bounded expansion.
Indeed in every term each signed factor at an exterior or in the middle lies between ordinary factors once the product is formed, with bounded coefficients in the global normalized directions.
For the middle this uses that its chosen center is regular also at the comparison scale.
The remaining single sign is internal after all pairs of signs are removed, and reversal of the left expression uses the same flip calculation as for the center.
The inverse of \(T_*\widetilde D\) on \(e\) has a bounded expansion by its characteristic polynomial and uniform closeness to the unit.
Thus for any listed target \(C\) the identity
\[
                 C=\widetilde D (T_*\widetilde D)^{-1} T_* C
\]
represents it by (18), multiplying just the final \(A\) in each term by a bounded element of the algebra.
Use this also for the flipped target, which recovers the other endpoint order.
This step takes place after coefficient recovery for the same polynomial test.
It does not require the adaptive choices to agree for different derivative tests.
Consequently (5) of the finite diagonal theorem follows with cost \(e^{C g_0}\) on the retained sets, including the zero-norm convention by the same finite-menu floor argument.

The pointwise proof in the signed comparison does not certify this disk argument.
In particular the uniform transfer through later deletions, the common exclusions on each last disk and the simultaneous prescription for the postselected changes in a rare event remain separate requirements for a use in the almost sure problem.
