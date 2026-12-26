---
author: Yin
---

# From a small difference of two first channels to a signed defect of small numerical rank

This is continuing work by a research delegate for Yin on 2026-12-26 UTC in the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The [single-channel argument](../claims/Yin_C_F0536_v1.md#statement) forces a common set of signs in the limit.
Here the question is how much of the **precision** of agreement of two singular vectors can pass to the entire pencil.
In particular, the hypothesis at a point in this draft is stronger than the qualitative phase conclusion in the [isolated first loss test](../claims/Yin_C_F0525_v1.md#statement).

The short argument for agreement in all channels uses frozen rows and the comparison of two row systems.
For agreement only in the first channel, the proposed argument eliminates the other channels, resamples the entries incident to a set of sites and uses three independent choices to compare the row spaces of two rectangular matrices.
The latter argument requires new probability estimates.
The [remaining checks](#limits) concern this derivation and the missing passage from the original failure event to its hypotheses.
No independent review or adoption of this argument is claimed.

<a id="target"></a>
## The precision to be tested

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with normalized strict upper entries of mean zero and second absolute moment \(1/n\), under (L-off) and (D-trunc).
Allow arbitrary coupling across sizes.
Work at one regular evaluation of a [strictly expanding tuple](../claims/Yin_C_F0424_v1.md#statement) in the compatible case of the single-channel argument.
In a fixed channel basis and a deterministic diagonal unitary gauge on sites write
\[
 P=I_n\otimes K_0+\sum_{j=1}^g W_j\otimes K_j,\qquad
 P'=-P^{\mathsf T}
    =I_n\otimes K_0+\sum_{j=1}^g \sigma_j W_j^{\mathsf T}\otimes K_j .
\]
Here \(K_0^{\mathsf T}=-K_0,\ K_j^{\mathsf T}=-\sigma_j K_j,\ \sigma_j\in\{1,-1\}\).
Use just the active letters and take \(K_d=e_1e_1^{\mathsf T}\), so \(\sigma_d=-1\).
A rank-one symmetric coefficient can be put in this form by congruence and a scalar multiplication of the whole signed pencil.
The channel dimension \(q\) and number \(g\) of letters are fixed.
The common gauge may vary with \(n\), with the following condition on the zero-diagonal parts \(X_j\) in these coordinates,
\[
                 \sum_j\mathbb E\|X_j-\sigma_j X_j^{\mathsf T}\|_{\rm HS}^2=o(n).
                                                               \tag{1}
\]
Determining the gauge from the observed singular vectors would require a separate argument.
On a deterministic subsequence where the common phase errors of the [simultaneous test](../claims/Yin_C_F0536_v1.md#statement) tend to zero in this gauge, (1) follows by expanding the squares and using Cauchy–Schwarz.

Let \(T\) be the [omitted sites](../claims/Yin_C_F0502_v1.md#statement), \(O=T^c\) and \(\mathcal J=\sum_j\operatorname{ran}W_{j,O,T}\).
Use
\[
 L=P_{O,O}-K,\qquad L'=-L^{\mathsf T},\qquad
       \operatorname{ran}K,\operatorname{ran}K^*
                         \subseteq\mathcal J\otimes\mathbb C^q .
\]
In particular the correction in \(L'\) has range in \(\overline{\mathcal J}\otimes\mathbb C^q\).
For a matrix \(A\), let \(\nu_u(A)\) count its singular values strictly above \(u\).
Use \(a>0\) fixed, \(0<\theta\le e^{-an}\) with no lower bound, and write \(A\simeq B\) when
\[
            A-B=E+F,\qquad \operatorname{rank}E=o(n),\qquad
                                  \|F\|\le\theta e^{o(n)} .              \tag{2}
\]
The intended assertion at fixed error allowances replaces these two bounds by \(\delta n,\theta e^{\delta n}\) for each fixed \(\delta>0\) eventually.
A finite number of additions and left and right multiplications by matrices of norm \(e^{o(n)}\) preserve (2).
For an individual site or a fixed-size coefficient matrix, use the norm bound alone when the text says so.
The notation \(e^{o(n)}\) in an upper bound always permits a smaller quantity.
A lower bound \(e^{-o(n)}\) has the reciprocal convention.

Suppose that on \(O\) there are \(x,y\) with
\[
 \|x\|=1,\quad \|y\|\le e^{o(n)},\quad
 \|Lx\|+\|L'y\|\le\theta e^{o(n)},\quad
     \|(x_{i1}-y_{i1})_{i\in O\setminus F}\|
                           \le\theta e^{o(n)},\qquad |F|=o(n).          \tag{3}
\]
Thus any scalar used to match the two vectors has already been put into \(y\).
Use deterministic subexponential upper bounds and deterministic vanishing dimension fractions when applying probability tests.
The first target, if the last estimate holds on **all channels**, is
\[
                              P-P'\simeq0 .                             \tag{4}
\]
For just (3), the candidate conclusion allows a change of the drift.
It asks for \(q\)-square invertible \(R,G_1\) with subexponential norms and inverse norms such that
\[
 \begin{split}
       \max_{j\ge1}\|K_jR-G_1K_j\|&\le\theta e^{o(n)},\\
       I_n\otimes(G_1^{-1}K_0 R-K_0)
            +\sum_{j\ge1}(W_j-\sigma_j W_j^{\mathsf T})\otimes K_j
                                                        &\simeq0 .
 \end{split}                                                           \tag{5}
\]
The variable \(G_1\) in (5) denotes one common matrix.
It need not be the identity.
The [four-channel example](../ledger/Yin_L_F0080_v4.md#gauge) shows why changes of drift matter.

For a first inverse height \(t\), two normalized columns whose difference off negligible sites is bounded by \(e^{-t+b+o(n)}\) permit \(\theta=e^{-t+b}\) when \(b\ge0\), \(t-b\ge an\) and the residuals are at most \(e^{-t+o(n)}\).
For example, if \(B=L^{-1}\), \(|B_{jj}|\ge e^{t-o(n)}\) at a scalar coordinate \(j\) and \(\|B\|\le e^{t+o(n)}\), take the column and transposed row at \(j\) divided by \(B_{jj}\).
Normalize both by the norm of the first column after this division.
Their difference is at most \(e^{-t+o(n)}\|B-B^{\mathsf T}\|\).
In this case (4) would test the scale \(b=\log^+\|B-B^{\mathsf T}\|\).
The same bound with a larger \(b\) applies if the columns were first approximated with an error on that larger scale.
The issue in using (5) is to reach that precision from a test of the first channels alone.
The intended almost-sure and area quantifiers are specified in [the final section](#limits).

<a id="probability"></a>
## Probability estimates needed for the two row tests

Two earlier arguments have conclusions in probability.
The following are proposed uses with summable exceptions at each fixed tolerance.
The distinction is important when intersecting a test with an event of only polynomially small probability.

1. In the [frozen row test](../claims/Yin_C_F0409_v1.md#statement), use an equation with fixed drift as in [the drift extension](../claims/Yin_C_F0417_v2.md#frozen).
   One can also project off an output space of dimension \(o(n)\) known under the freezing.
   In [the projection onto the remaining rows](../claims/Yin_C_F0409_v1.md#test) remove this space in addition to the stated images.
   For a fixed excess fraction \(\delta\) in the singular count, this still leaves at least \(\delta n/2\) output dimensions by decreasing the cross and erasure fractions.
   The [Gaussian and net estimate](../claims/Yin_C_F0409_v1.md#comparison) allows any fixed exponential size of the list and gives exponentially small failure for the fixed test.
   The high singular counts and leakage are needed only on the original sample, outside this union.
   The [ordinary array tests](../claims/Yin_C_F0536_v1.md#rectangle) and [width-one argument](../claims/Yin_C_F0539_v1.md#whitening) explain the almost-sure inputs.
   A fixed number of real parameters, with the matrix polynomial in them and with no bound on its coefficients, can be included by [the relative filter](../claims/Yin_C_F0409_v2.md#filter) at the same exponential list cost.
   In particular the threshold may be much smaller than the reciprocal norm bound allowed on the tested vector.
2. In [the relative comparison of two row systems](../claims/Yin_C_F0414_v2.md#statement), the [rectangle estimate](../claims/Yin_C_F0414_v1.md#rectangle) has a factor \(e^{-|J|/32}\) times at most \(\sum_{k\le2g|I|}\binom{8|J|}{k}\).
   Take the cells sufficiently small and use \(|J|\ge n/20\).
   This gives exponential failure at each fixed fractional tolerance, also on the independent difference rectangle.
   For [the largest cut](../claims/Yin_C_F0414_v2.md#cuts), resampling costs the square root of the difference-rectangle probability bound because the cut and threshold were chosen on the training data.
   For [the phase quantile](../claims/Yin_C_F0414_v2.md#validation), the failure of a matching costs at most \(2^{2n}\exp(-c\delta n/(2\eta_n^2))\) for the cutoff \(\eta_n\downarrow0\) there, and too few switched bits costs \(e^{-c'\delta n}\).
   Again take a square root.
   Norm bounds on the original inputs can be imposed once, using polynomial bounds from second moments on the zero-diagonal parts.
   The proof therefore suggests the same summability for every fixed allowance in (2).
   The [pivot comparison](../claims/Yin_C_F0414_v2.md#pivot) itself is deterministic.

For the scalar case below the two row systems will also contain arbitrary **frozen** matrices of norm at most \(e^{o(n)}\), known independently of the fresh scalar edges.
In the first test require tight singular laws for the frozen drift.
Remove its left singular directions above a large fixed cutoff in the old projection, costing less than \(\delta n/10\) dimensions.
Use restrictions to the old columns and choose all small fractions after allowing this extra cost.
The cross term from the drift on the sampled columns is deterministic at a net center.
It translates the Gaussian test and costs at most the fixed drift cutoff times the net radius for a change of center, after removing the high left directions of the entire drift.
For a real centered Gaussian in an arbitrary fixed affine translate, the exponential moment of the negative squared norm is bounded by the centered value, by completing squares in covariance coordinates.
This suffices for the projected test.
In the second test, the training rectangle of the scalar noise now has a fixed translation.
The copied-row proof applies since each column small-ball bound allows an arbitrary center and the translated tests are still real affine inequalities.
Both the largest-cut differences and the matching differences remove the fixed translations exactly.
These changes need to be made in the proofs, since the printed row comparison permits arbitrary diagonal blocks but does not state this frozen-matrix variant.

<a id="full"></a>
## Agreement in all channels

In using (3) extend the vectors by zero to \(T\) and cut all input diagonals of modulus above one to zero in \(P,P'\).
This leaves the ordinary equations unchanged.
Restoring the original matrices costs \(o(n)\) in rank and costs nothing in the small norm term.
For these equations the omitted residuals lie in the site axes on \(T\) and the ordinary ranges from \(T\) in the two orientations.

Trim a small fixed fraction of the largest ordinary site norms of \(x\).
By the [whitening argument](../claims/Yin_C_F0539_v1.md#whitening) at width one the inverse norm of its restriction off the trim costs at most \(e^{O(\log^2 n)}\).
After this scalar rescaling it is bounded by \(L_*/\sqrt n\) at every remaining site and its channel covariance there is at least \(\kappa I_q\) for fixed \(\kappa>0\).
Choose a fixed partition into almost equal cells small enough for each cell to lose at most \(\kappa/4\) in covariance and for the second row test.
The exceptional sites in (3) lose \(o(1)\) on that capped part.

For each cell \(I\) enumerate possible \(T,F\) and freeze all diagonals and edges meeting \(I\cup T\cup F\).
In the stack of rows of \(P'\) and \(P\) on \(I\), project each group off its possible residual space and off its own columns on \(T\cup F\).
The stack is now a matrix known in the frozen data, vanishing on columns \(T\cup F\).
It sends the rescaled \(x\) to a vector of norm at most \(\theta e^{o(n)}\).
Indeed the \(P'\) term may use \(y\) on the good columns, with the cost of the difference bounded by \(\theta e^{o(n)}\) since the cut \(P'\) has polynomial norm.
The full \(P\) equation has small residual modulo its frozen output space.

The first row test with the singular threshold larger than this projected error by the fixed reciprocal tolerance gives the count \(q|I|+o(n)\) at scale \(\theta e^{o(n)}\).
Undoing the projections changes the count by \(O(|T|+|F|)\).
Apply the second row test with \(U=P',V=P\) and phases \(p_{ij}=1\).
It gives \(P-\mathcal D P'\simeq0\) for a bounded site diagonal map \(\mathcal D\) satisfying \(\|D_i K_j-K_j\|\le\theta e^{o(n)}\) off \(o(n)\) sites for every \(j\ge1\).
By the [joint margins](../claims/Yin_C_F0424_v1.md#pairs) the horizontal stack has a bounded right inverse, so \(D_i-I_q\) has the same norm bound there.
This gives (4).
The proof uses no bound on the Schur correction.

<a id="scalar"></a>
## Agreement in a single channel and the scalar Schur complement

Keep the diagonal cut and the zero extensions.
Separate the first channel at every site and write
\[
       P=\begin{pmatrix}X_d+A&b\\ c&D\end{pmatrix},\qquad
       \mathscr S=X_d+A-bD^\dagger c,\qquad
       U=\binom{I_n}{-D^\dagger c}.                                  \tag{6}
\]
Here \(X_d\) has zero diagonal, so \(A,b,c,D\) are independent of \(X_d\).
Use \(D^\dagger\) for inversion of the singular values above a sufficiently slowly vanishing deterministic cutoff and zero on the others.
Use the same procedure with primes, with \(D'=-D^{\mathsf T}\), so \(\mathscr S'=-\mathscr S^{\mathsf T}\).
The [deleted pencil argument](../claims/Yin_C_F0536_v1.md#graph) and [weak singular convergence](../claims/Yin_C_F0397_v1.md#weak) make the number of discarded directions \(o(n)\).
The singular laws of the four blocks and \(D^\dagger\) are tight by the same comparisons and injectivity of the free auxiliary pencil.
Thus the frozen term \(C=A-bD^\dagger c\) has tight singular laws, by splitting each factor at a fixed large cutoff and paying for the ranks removed.
Use subexponential bounds on all displayed norms by the choice of cutoff and the diagonal cut.
There is no assertion of invertibility of any finite auxiliary matrix.

Let \(f,h\) denote the two components of \(x\) in (6), and let \(g_0,h'\) be those of \(y\).
For the full residual \(r=Px\) one has the exact identity
\[
                   \mathscr S f=r_1-bD^\dagger r_2+
                                      b(D^\dagger D-I)h .              \tag{7}
\]
Apply it also to \(P'y\).
The errors not estimated in norm in (7) lie in spaces of dimension \(o(n)\).
Those spaces are known from the auxiliary data and the edges of \(X_d\) meeting \(T\).
For the second orientation use \(\mathscr S'f\) in place of \(\mathscr S'g_0\), adding the range of its columns on \(F\) and allowing error \(\theta e^{o(n)}\).
The additional space is known after exposing the edges meeting \(F\) as well.
Hence the two equations on \(f\) have residual at most \(\theta e^{o(n)}\) modulo these spaces.
The cap and the positive lower bound on the first-channel mass follow from the same width-one estimate as in the full-channel case.

Apply the frozen scalar variants of the two row tests to \(\mathscr S',\mathscr S\), enumerating \(T,F\) in the constraint argument.
The first comparison treats these sets as extra frozen rows.
The second comparison uses the unconditioned scalar edges given the auxiliary data, after undoing the low-rank projections in each cell.
Its scalar training, differences and phase tests use (1) for \(d\) alone and give a site multiplier within \(\theta e^{o(n)}\) of the identity off \(o(n)\) sites.
This would imply
\[
                              \mathscr S-\mathscr S'\simeq0 .           \tag{8}
\]
For \(q=1\) the auxiliary blocks are empty and the full-channel argument suffices.
Below take \(q\ge2\).
The proposed use of (8) differs from eliminating the auxiliary block in a determinant comparison.
Its purpose here is to test (5), which has only the original fixed channel matrices.
No estimate on the degree of the auxiliary inverse in the planar variable is used.

<a id="phase"></a>
## A phase test at the scalar precision

In the scalar comparison the [validation argument](../claims/Yin_C_F0414_v2.md#validation) would control the directional medians in the marked color on the tested rectangles.
For a version that covers all but \(o(n^2)\) ordered pairs, one can use (8) itself and the independence of the frozen drift \(C\) from \(X_d\).
Fix a deterministic rank allowance \(r_n=o(n)\) in (8).
Let \(u_n\) be the lower \(n^{-4}\)-quantile of \(s_{r_n+1}^\downarrow(\mathscr S-\mathscr S')\).
The realized singular value is at least \(u_n\) except with probability at most \(n^{-4}\).
The following argument also allows \(u_n=0\).

Sample two independent copies on each marked-color edge and compare the differences of their contributions to \(X_d+X_d^{\mathsf T}\) against \(2u_n\).
As in the [matching switch](../claims/Yin_C_F0545_v1.md#argument), a matching of linear size would make the chance of \(s_{r_n+1}^\downarrow(\mathscr S-\mathscr S')\le u_n\) exponentially small.
Indeed, hold the frozen drift and all other bits fixed.
Two successful choices can differ on at most \(2r_n\) matching edges by the singular count of their difference.
If the minimum over vertex sets of the set size plus the sum of the two-copy violation probabilities off that set were at least a fixed positive fraction of \(n\), the vertex cover estimate there would give a linear matching except with exponentially small probability.
Consequently one may discard a deterministic \(o(n)\) sites to make that sum \(o(n)\).

At all but \(o(n^2)\) ordered pairs the violation probability is then \(o(1/n)\), with a deterministic rate.
Under the squared-difference weighting of [the directional medians](../claims/Yin_C_F0414_v1.md#directions) it is \(o(1)\) there by the upper weight \(4\eta_n^2\) and the mass lower bound \(1/n\) on good pairs.
For a retained difference \(\Delta\), one has \(|\Delta|\ge1/n\) and \(|\Delta+\overline\Delta|\le2u_n\), hence
\[
               |1-\sigma_d(\Delta/|\Delta|)^2|\le2nu_n .
\]
The median direction is therefore within \(O(nu_n)\) of one in the tested gauge.
On the event (8) with this rank allowance the cost is at most \(\theta e^{o(n)}\) outside the lower quantile exception.
The [deterministic gauge selection](../claims/Yin_C_F0412_v2.md#gauge) uses only closeness of these phase directions to the required site ratios on almost all pairs.
In applying it to the original ungauged entries, use the same successful differences rotated back before taking the medians.
The coordinate median rule need not commute with the rotation.
This recovers the squared phases up to a common scalar and error \(\theta e^{o(n)}\) off \(o(n)\) sites when the comparison starts in a deterministic gauge.
It does not allow choosing the initial gauge after observing the array.

<a id="boundary"></a>
## Resampling the entries meeting a small set

Fix \(I\) of size \(\lfloor\alpha n\rfloor\) with \(\alpha>0\) small and \(H=I^c\).
For now \(I\) is deterministic.
The entries within \(H\) will be called the old data.
Keep all diagonals fixed and take independent choices of the other entries meeting \(I\).
The intended probability statement is a bound \(O(n^{-B_*})\), for arbitrarily large fixed \(B_*\), on a failure of a specified consequence of (8) on the original sample.
It suffices in a contradiction argument to start with a failure event of probability at least \(n^{-B_*}\) on a subsequence.
The parameter \(\theta\) can be selected on that event and repeated independently along with its sample under each resampling.
The old data may include extra randomness independent of the resampled entries.

Write \(P_{H,H}\) with blocks as in (6), using subscripts \(H\) on their names.
Replace the auxiliary \(D_H\) by an invertible \(\breve D_H\) whose small singular values have been raised to a slowly vanishing cutoff.
Use \(\breve D'_H=-\breve D_H^{\mathsf T}\).
The changes have rank \(o(n)\).
All estimates on a principal set of a fixed positive fraction of the sites use the same normalized entries, with the input coefficients multiplied by the square root of that fraction when comparing to a model normalized at the smaller dimension.
This preserves the dimension comparisons and the positive noise margins.
[Lindeberg and diagonal truncation](../tasks/Yin_T_F0013_v2.md#input-model) still hold there by restriction and the fixed lower fraction bound.

For the following computations use the repaired old lifts
\[
      U_H=\binom{I_H}{-\breve D_H^{-1}c_H},\qquad
      U'_H=\binom{I_H}{-(\breve D'_H)^{-1}c'_H}.
\]
Denote by \(X,Z\) the two matrices
\[
                       X=P_{I,H}U_H,\qquad Z=P'_{I,H}U'_H .
\]
They have \(q|I|\) rows and \(|H|\) columns.
In these formulas \(X\) without a subscript denoting a color is the boundary matrix, distinct from the scalar \(X_d\) in (6).
Group their rows into the first channels and the auxiliary channels, writing \(X_1,X_\perp,Z_1,Z_\perp\).

After eliminating the old auxiliary coordinates the signed pair of matrices consists of
\[
       \begin{pmatrix} B_I&X\\ -Z^{\mathsf T}&S_H\end{pmatrix}
                 \quad\text{and its negative transpose},               \tag{9}
\]
where \(B_I=P_{I,I}-P_{I,H_\perp}\breve D_H^{-1}P_{H_\perp,I}\) and \(S_H=X_{d,H,H}+A_H-b_H\breve D_H^{-1}c_H\).
Here \(H_\perp\) denotes the auxiliary coordinates over \(H\).
Indeed the lower left block is \((I_H,-b_H\breve D_H^{-1})P_{H,I}=-Z^{\mathsf T}\).
Write \(b_I\) for the upper right subblock of \(B_I\) and \(D_I\) for its auxiliary subblock, both **after** this elimination.
Use primed symbols for the corresponding blocks of \(-B_I^{\mathsf T}\).

After another change of rank \(o(n)\), one may work with \(\breve D_I\) of subexponential inverse norm and \(\breve D'_I=-\breve D_I^{\mathsf T}\).
Indeed on the original full auxiliary pencil we can discard \(o(n)\) singular values below \(e^{-o(n)}\) by nonshrinkage.
The first repair costs \(o(n)\) in rank and the two elimination matrices and their inverses have subexponential norms.
Consequently the diagonal direct sum of \(\breve D_H,D_I\) has at most \(o(n)\) singular values below a possibly smaller \(e^{-o(n)}\).
Raising these in \(D_I\) gives the second repair.
The inverse of the resulting full auxiliary matrix differs from the truncated inverse in (6) by rank \(o(n)\).
To see this multiply their difference by the repaired full auxiliary matrix on the left and use the singular-value cutoff identity for \(D D^\dagger\).
All the terms lost in a Schur product therefore have rank \(o(n)\) as well.

Applying (8) on \(H,H\) and \(I,H\) after eliminating the rest of the auxiliary coordinates now gives
\[
 \begin{split}
   \Delta&=Z_\perp^{\mathsf T}\breve D_I^{-1}X_\perp+
                  X_\perp^{\mathsf T}\breve D_I^{-\mathsf T}Z_\perp
                              \simeq -S_H-S_H^{\mathsf T},\\
   X_1-b_I\breve D_I^{-1}X_\perp
                 &\simeq Z_1-b'_I(\breve D'_I)^{-1}Z_\perp .
 \end{split}                                                           \tag{10}
\]
The right side of the first relation is fixed under all the resamplings.
At this point the rank cost of dropping the terms in \(\Delta\) could still be of order \(|I|\), a fixed fraction of \(n\).

<a id="rectangle"></a>
## A proposed rectangular estimate for the boundary matrices

For at most three independent choices given \(H\), the estimate needed is that vertically stacking their \(Z\) matrices gives a matrix all but \(o(n)\) of whose **row** singular values are at least \(e^{-o(n)}\).
Use the same estimate separately for \(X\).
It also suffices to take different subsets of rows of the independent matrices with no repetition inside a single matrix.
A row here may consist of all \(q\) coordinates of a site.
The estimate must have failure smaller than every fixed negative power at the tests on the old data, to permit its use jointly with three rare successes.
The following argument is intended to give this strength.

First, for every unit channel row \(v\), \(vU_H\) denotes the \(|H|\)-square matrix obtained by applying \(v\) at all sites.
For every fixed small \(\epsilon>0\), there should be \(c_\epsilon>0\) such that at most \(\epsilon n\) of its singular values are below \(c_\epsilon\), uniformly in \(v\).
Consider the old pencil with its first row of channels replaced by \(v\) times the identity on sites.
This pencil has no shrunk subspace.
For a proper nonzero input space, the projection of all the original coefficient images onto the last \(q-1\) outputs already has dimension at least that of the input, by strict expansion.
For full input the noise images span the last \(q-1\) outputs and the new drift has nonzero first row.
Use the [free nonshrunk case](../claims/Yin_C_F0385_v17.md#statement) and [weak singular convergence](../claims/Yin_C_F0397_v1.md#weak) for the replaced pencil.
Take a finite covering of the sphere of \(v\)'s with the positive cutoffs guaranteed locally by the Lipschitz bound in \(v\) on this replaced pencil.
The repaired version has the same conclusion after a small rank allowance.
Applying the repaired pencil to \(U_H w\) gives \((vU_H w,0)\), and \(\|U_Hw\|\ge\|w\|\).
The variational characterization of singular values therefore gives the lower count for \(vU_H\).
This use of the replaced pencil avoids any need for a Lipschitz constant independent of \(n\) for the lift \(U_H\) itself.
The same proof works for \(U'_H\).

The preliminary fixed-fraction lower and upper counts can be imposed with exponentially small failure at fixed tolerance.
For the lower counts bound the mass near zero by a continuous piecewise linear majorant with small limiting mean.
For the upper counts use one minus a compactly supported cutoff.
The [row concentration proof](../claims/Yin_C_F0397_v1.md#weak) applies to these functions and to the fixed list of substituted pencils.
In particular the lift has at most \(\epsilon n\) singular values above some \(C_\epsilon\), by the two factors in its definition and the lower counts for the old auxiliary matrix.
Take the fixed fraction small in comparison with \(|H|/n\), and \(\alpha\) small enough that \(3q|I|\) is also a small fraction.
This order can be made uniform for sufficiently small \(\alpha\) by keeping \(|H|/n\) in a compact interval bounded away from zero.

Put \(Y=U_H\) or \(U'_H\) and write \(Y_l\) for its \(q\)-row block at \(l\in H\).
Consider the row group
\[
                    V_i=\sum_{j=1}^g\sum_{l\in H}
                                      w_{j,il} K_jY_l,                \tag{11}
\]
where \(w_{j,il}\) is the corresponding fresh normalized entry for the chosen orientation.
All fresh variables in a group are independent and the different groups are independent conditional on the old data.
Let \(Q\) be an orthogonal projection determined before taking this row.
Remove the high right singular directions of \(Y\) above \(C_\epsilon\) and the span of the adjoint rows already exposed.
One can also remove any further \(o(n)\) dimensions known before the current row.
The total codimension is at most \(\epsilon n+3q|I|+o(n)\).
Then \(\|YQ\|\le C_\epsilon\) and, for every unit row \(v\),
\[
       \mathbb E\big[\|v V_i Q\|^2\mid\text{old data},Q\big]
               =n^{-1}\sum_{j=1}^g\|(v K_j)YQ\|_{\rm HS}^2\ge c>0.    \tag{12}
\]
Indeed each nonzero \(vK_j\) can be normalized and its lower singular count used after paying for the missing directions of \(Q\).
The total of \(\|vK_j\|^2\) is bounded below by the joint noise margin.

For clarity, the following concentration argument does not require independent real and imaginary parts.
For fixed \(v\), write \(v V_i Q=w M_v\) with row vector \(w=(w_{j,il})_{j,l}\).
The stack \(M_v\) determined by the old data and \(Q\) has operator norm \(O(1)\), by \(\|YQ\|\le C_\epsilon\) and the fixed number of colors.
At all but \(o(n)\) deterministic row indices the sum over \(j,l\) of the second moments above a suitable \(\eta_n\downarrow0\) is \(o(1)\) by (L-off).
Truncating at this cutoff and centering produces a row whose expected squared distance to the original row is \(o(1)\).
For the truncated vector the variance of \(\|w M_v\|^2\) is \(O(\eta_n^2+n^{-1})\).
In the diagonal part use the fourth-moment sum \(O(\eta_n^2)\).
In the off-diagonal part only identical and reversed index pairs survive, with cost at most \(2n^{-2}\|M_v M_v^*\|_{\rm HS}^2\).
A fixed list of channel vectors for polarization gives
\[
            V_i Q V_i^* \succeq (c/2)I_q
\]
with probability \(1-o(1)\), uniformly on the old tests, over all the admissible projections and good rows in the sense of a conditional estimate for each projection fixed before its row.
This is not a simultaneous lower bound over projections chosen after seeing that row.

Consequently, for any fixed \(\delta>0\), the probability of at least \(\delta n\) failures on the good rows is at most \(2^{3n}o(1)^{\delta n}\), by successive conditioning.
Keep just the successful groups.
The Gram determinant of this stack is at least \((c/2)^{q k}\) for \(k\) retained groups, by successive orthogonal projections away from earlier rows.
An upper bound \(e^{o(n)}\) on the norm of the whole stack now shows that all but \(o(n)\) of its singular values are at least \(e^{-o(n)}\).
For example, the product of the singular values is at least \(e^{-C n}\), while \(h\) values below \(e^{-\epsilon' n}\) give an upper bound \(e^{-h\epsilon' n+o(n^2)}\) for each fixed \(\epsilon'>0\).
Restore the omitted rows at a cost of their number in the count.
The norm bound can be part of the success event for each fill.
There is no need to subtract a tail for a large input norm from the probability of several joint successes.
Fixed fractional tolerances first, followed by sufficiently slow choices of decreasing tolerances, give the desired orders of failure.

One further use is needed for the old lift itself.
Partition \(H\) into finitely many sufficiently small deterministic cells \(J\).
For \(U_H\) restricted to rows over \(J\), the top group of rows is the identity on first-channel columns \(J\) and is zero on \(H\setminus J\).
The auxiliary rows on first-channel columns \(H\setminus J\) are
\(-\breve D_J^{-1}X_{\perp,J}\) up to rank \(o(n)\), by eliminating the auxiliary block on \(H\setminus J\) as in (9).
Here \(X_{\perp,J}\) is the auxiliary part of the new boundary matrix based on that smaller old set.
The same rank comparison of repaired inverses justifies the formula even if \(U_H\) was formed with a different repair.
The boundary estimate and subexponential elimination costs give full row rank at scale \(e^{-o(n)}\) up to \(o(n)\) losses, first for this lower block and then for all the rows on \(J\) by the identity block.
This also holds for \(U'_H\).
After right multiplication by any orthogonal projection \(\Pi\) of codimension \(o(n)\), the rank loss increases by \(o(n)\).
It follows that for all but \(o(n)\) sites \(l\) the individual \(q\)-row blocks \(U_l\Pi,U'_l\Pi\) of the old lifts have least row singular value at least \(e^{-o(n)}\).
Indeed a bad block supplies a unit row combination supported at its own site.
Combinations from different sites are orthogonal as coefficient vectors and the norm of the combined map on their span is at most \(\sqrt n\) times the individual bound.
Use the whole-cell estimate with this extra factor and sum over the fixed partition.

<a id="three"></a>
## Three choices of the boundary data

Assume the rectangular estimates at the needed tolerances.
All stacked row inversions below are truncated on their \(o(n)\) exceptional directions.
Thus multiplying by a right inverse produces the identity up to rank \(o(n)\), and a left inverse is used with the same convention.
Every such inverse has norm \(e^{o(n)}\).

Take three fills \(s=0,1,2\) obeying (10).
Use the largest of their three values of \(\theta\) in (2) for this comparison and label its member \(0\).
For \(s=1,2\), the difference \(\Delta_0-\Delta_s\) is small in the sense of (2).
Project on the left off both \(\operatorname{ran} Z_{0,\perp}^{\mathsf T}\) and \(\operatorname{ran} Z_{s,\perp}^{\mathsf T}\).
The surviving terms on the two sides have right factors \(Z_{0,\perp}\) and \(Z_{s,\perp}\).
A right inverse of their vertical stack, restricted to the first block of columns, isolates the first term.
Undoing \(\breve D_{I,0}^{-\mathsf T}\) gives
\[
           X_{0,\perp}^{\mathsf T}\simeq
             Z_{0,\perp}^{\mathsf T}A_s+Z_{s,\perp}^{\mathsf T}B_s .
\]
Choose the coefficient matrices by truncated inversion of the horizontal concatenation, losing only \(o(n)\) more dimensions and with norms at most \(e^{o(n)}\).
Subtract the two representations and use a left inverse of the concatenation for all three choices.
This gives \(B_s\simeq0\).
It follows that \(X_{0,\perp}\simeq G_\perp Z_{0,\perp}\) for a square matrix \(G_\perp\) of subexponential norm.
One may arrange the inverse norm to be subexponential as well.
Indeed \(X_{0,\perp}\) has a right inverse modulo rank \(o(n)\), so multiplying the relation on that right gives a subexponentially bounded right inverse for \(G_\perp\) up to a vanishing norm error and rank \(o(n)\).
Consequently only \(o(n)\) singular values of \(G_\perp\) need be raised to achieve this conditioning.

Using the second line of (10) at fill zero, with the corresponding blocks of (9), now yields
\[
      X\simeq\mathcal G Z,\qquad
      \mathcal G=
       \begin{pmatrix}
         I_I&b_I\breve D_I^{-1}G_\perp-b'_I(\breve D'_I)^{-1}\\
         0&G_\perp
       \end{pmatrix}.                                                 \tag{13}
\]
Both \(\mathcal G\) and its inverse have norm at most \(e^{o(n)}\).
In particular \(\mathcal G\) fixes each first-channel column of the identity.

One also needs
\[
                           S_H+S_H^{\mathsf T}\simeq0 .                 \tag{13a}
\]
At the common largest threshold the argument for the lower rows applies to all three fills by relabeling.
It puts each \(\Delta_s\) in the form \(Z_{s,\perp}^{\mathsf T}C_s Z_{s,\perp}\) modulo (2), where \(C_s\) is the corresponding sum of two transposed matrices with subexponential norms.
Subtract this representation for two fills.
Use a left inverse of the concatenation of the transposed rows and a right inverse of its transpose, retaining the diagonal block corresponding to one fill.
This gives \(C_s\simeq0\) and hence (13a) by (10).

To use (13) and (13a) on an exceptional event, intersect that event with failure of either requirement at a stated fixed tolerance.
Given the old data, three independent choices are all in this intersection with conditional probability the cube of its conditional mass.
The unconditional probability is at least the cube of the mass by Jensen's inequality.
If the mass is at least \(n^{-B_*}\), the rectangular estimates at smaller tolerances should therefore allow such a triple.
Its largest-threshold member contradicts failure at its own threshold.
Any auxiliary success tests that concern the individual samples can be included in the intersection from the start.
This avoids assuming that an unquantified error of probability \(o(1)\) can be removed from a rare event.

<a id="diagonal"></a>
## Recovering a separate channel matrix at each site of the cell

The next proposed consequence is
\[
         X\simeq\operatorname{diag}_{i\in I}(G_i) Z,\qquad
         G_i e_1=e_1,\qquad
         \max_{i\in I}(\|G_i\|+\|G_i^{-1}\|)\le e^{o(n)} .             \tag{14}
\]
Select a witness \(\mathcal G\) in (13) from the sample.
At fixed norm and inverse norm bounds, choices can use a countable dense list of invertible block matrices fixing the first channels with strict slack in the norm and error tests.

Suppose that, for some fixed \(\delta,\epsilon>0\), there are disjoint site subsets \(A_0,B_0\subset I\) with
\[
                   s_{\lceil\delta n\rceil}^{\downarrow}
                           (\mathcal G_{A_0,B_0})>\theta e^{\epsilon n}.
                                                                    \tag{15}
\]
Superscript \(\downarrow\) indicates decreasing order.
A random bipartition \(A,B\) of \(I\) by independent fair coins retains at least \(c\delta n\) such singular values in \(\mathcal G_{A,B}\) at a fixed constant times the threshold, with probability bounded below by an absolute positive constant.
For the column restriction, let \(V\) be the span of \(k=\lceil\delta n\rceil\) high right singular vectors in (15).
Restrict to the columns in \(B_0\cap B\).
The trace of the coordinate projection compressed to \(V\) has expectation \(k/2\) and is at most \(k\).
With probability at least \(1/3\) it is at least \(k/4\), so a fixed fraction of its eigenvalues exceed \(1/8\).
The lower bound for the restricted matrix follows by comparison of its squared norm on input vectors with \(\theta^2 e^{2\epsilon n}\) times their squared projection onto \(V\).
Equivalently, use the positive matrix of that compression and its nonzero spectrum in the restricted coordinates.
Repeat for the resulting high left singular subspace and the rows \(A_0\cap A\).
This mask is independent of the first because the original sets were disjoint.
Enlarging both coordinate sets to the full bipartition cannot decrease these singular values.

For this random cut refresh just the edges from \(B\) to \(H\).
Keep the internal cell data and the edges from \(A\) unchanged.
As for three fills, a polynomial probability of failure with a large cut gives a polynomial probability of two such members by conditional squaring, now conditioning also on the bipartition.
Order the members by the larger threshold for (2).
Marking the refreshed member by \({\rm new}\), subtraction on the rows \(A\) gives
\[
    0\simeq(\mathcal G_{A,A}-\mathcal G^{\rm new}_{A,A})Z_A
       +\mathcal G_{A,B}Z_B-\mathcal G^{\rm new}_{A,B}Z^{\rm new}_B .
\]
Given the old data and the cut, the three groups have independent rows across sites and choices.
Use a right inverse of the stack of \(Z_A,Z_B,Z^{\rm new}_B\).
Then \(\mathcal G_{A,B}\simeq0\) for the larger-threshold member, contradicting (15) with its retained fraction.
The rank and norm tolerances in (13) and the rectangle estimate must first be taken smaller than those in this contradiction.

We are left with a bound \(\theta e^{o(n)}\) for all but \(o(n)\) singular values of every off-diagonal cut.
Use the [maximal minor with a penalty](../claims/Yin_C_F0414_v2.md#pivot).
In detail, if all these cuts have at most \(r=o(n)\) singular values above \(b=\theta e^{o(n)}\), maximize
\[
                  |\det Q|\,((q|I|+1)b)^{-k}
\]
over scalar \(k\)-rowed submatrices \(Q\) of \(\mathcal G\) with disjoint row and column site sets, including the empty determinant.
One-row deletions give \(\|Q^{-1}\|\le k/((q|I|+1)b)\) when \(k>0\), so \(k\le r\).
Subtract the rank-\(k\) completion through that pivot.
Every remaining off-diagonal entry outside the pivot sites has modulus at most \((q|I|+1)b\) by adjoining its row and column.
The discarded pivot sites cost \(O(qr)\) in rank.
The resulting site diagonal map differs from \(\mathcal G\) by (2).
Since \(\mathcal G\) is well conditioned on the subexponential scale, all but \(o(n)\) of the diagonal blocks have the same kind of conditioning by singular value comparison.
Its exact first-channel constraint in (13) also gives \(\|G_i e_1-e_1\|\le\theta e^{o(n)}\) off \(o(n)\) sites by testing the separate first columns.
Correct these columns at that norm cost and replace the exceptional blocks by the identity.
This gives (14).

<a id="validation"></a>
## Independent tests of the cell rows at the relative scale

A rank error in (14) may affect every row.
To obtain row tests, write the difference in (14) as \(E+F_0\) as in (2), and take independent scalar rows spanning \(E\) with maximal Euclidean volume.
Use the empty set if \(E=0\).
Every other row of \(E\) is a linear combination of these rows with individual coefficients of modulus at most one by replacement of one row.
Let \(I_0\) consist of all their sites.
Project the old first-channel inputs by \(\Pi\) onto the common kernel of the rows of \(X,Z\) at \(I_0\).
This loses at most \(2q|I_0|=o(n)\) dimensions.
On those pivot rows \(E\Pi=-F_0\Pi\), so every site outside \(I_0\) passes the test
\[
      \|(X_i-G_i Z_i)\Pi\|\le\theta e^{o(n)},\qquad
      G_i e_1=e_1,\qquad \|G_i\|+\|G_i^{-1}\|\le e^{o(n)}.              \tag{16}
\]
Here \(X_i,Z_i\) are the corresponding \(q\)-row blocks.
A factor polynomial in \(n\) for the pivot coefficients is absorbed in the norm bound.

Suppose the intended conclusion from these tests fails on an event of at least polynomial probability on which (14) holds.
Fix \(I_0\) by a union over at most \(\exp(o(n))\) sets.
This leaves probability at least \(\exp(-o(n))\).
Freeze the old data, the pivot rows and the internal cell entries, choosing a fiber with at least this conditional mass on the failure event.
All the old tests used below must already be imposed on this event.
Choose a median \(\theta_*\) of \(\theta\) conditional on the restricted event on that fiber.
Requiring (16) with threshold \(\theta_*\) for every nonpivot row has probability at least half the restricted mass under the original remaining law, by using the half with \(\theta\le\theta_*\).
These row tests require only the existence of the individual \(G_i\).
The rows are independent under that law.
Consequently all but \(o(n)\) rows have individual success probability \(1-o(1)\), by taking logarithms of the product.
The channel matrix to be found below is needed only for a comparison involving the old data.
It can use these row trials and then be tested on a member of the other half, with \(\theta\ge\theta_*\).
This median argument needs no continuity of the threshold law.

Fix one such typical \(i\) for which the cutoff tests and the mean phase bounds hold off \(o(n)\) old columns for each color.
Use the [weighted direction medians](../claims/Yin_C_F0414_v1.md#directions) for the oriented entry \(w=W_{j,il}\).
Let \(w'\) be an independent copy, \(\Delta=w'-w\) and
\[
        h_{il,j}=|\Delta|^2
                      \mathbf 1_{\{1/n\le|\Delta|\le2\eta_n\}},
        \qquad
        m_{il,j}=\mathbb E h_{il,j}=(2+o(1))/n                          \tag{17}
\]
on the good positions for a sufficiently slowly vanishing \(\eta_n\).
For one color choose \(l\) uniformly among its good old positions and sample that pair with weight \(h_{il,j}/m_{il,j}\), leaving all the other entries of the row independent with their original laws.
The original endpoint row and the replaced endpoint row each have law within \(o(1)\) in total variation of the original row law **after averaging in \(l\)**.
Indeed the Radon derivative on the original row is the average of independent variables
\[
              \mathbb E[h_{il,j}\mid w]/m_{il,j}
\]
of mean one and second moment at most \(4\eta_n^2/m_{il,j}=O(n\eta_n^2)\).
Its variance is \(O(\eta_n^2)\) because the set of old columns has size of order \(n\).
Symmetry under interchange of the two copies gives the other endpoint.
Both endpoint rows therefore pass (16) with probability \(1-o(1)\).
One may also impose subexponential bounds on their norms with this probability by the second moments and the old lift norm bounds.

The two fitted matrices in (16) can be compared after an additional projection.
Let \(Q\) project onto the subspace of \(\operatorname{ran}\Pi\) annihilated by \(U_l,U'_l\), where these are the two \(q\)-row blocks at the changed old site.
Also remove the high right singular directions used in (12).
Then \(X_i Q,Z_i Q\) do not depend on the changed entry.
The proof of (12) gives \(\|v Z_i Q\|\ge c'\|v\|\) for all channel rows \(v\) with probability \(1-o(1)\), uniformly for the prescribed \(l\).
This also holds for the weighted sampling law since the tested matrix is independent of both endpoints of that entry.
Use the two row tests on \(Q\), with the same first-endpoint matrix for every comparison from a given row.
Subtracting them shows \(\|G_i-G_i^{\rm new}\|\le\theta_*e^{o(n)}\).
Returning to \(\Pi\) and using the norm bound on \(Z_i^{\rm new}\), the change of just this coordinate gives
\[
       \|(\Delta K_j U_l-
                 \sigma_j\overline\Delta\,G_i K_j U'_l)\Pi\|
                                           \le\theta_* e^{o(n)} .       \tag{18}
\]
Dividing by \(\Delta\) costs at most \(n\).

There is an important dependence issue in the next inference.
The weighted law in (17) changes the original endpoint as well as the new one.
For a fixed realized row, the conditional directions of \(w'-w\) need not have the unconditional medians in the direction test.
The following simultaneous comparison of two **new** endpoints avoids taking medians conditional on the original row.

Start instead with an independent ordinary row and replace its entry at \(l\) successively by the two endpoints of a fresh weighted pair independent of that row.
The endpoint estimates just proved are unchanged.
All three versions have the same projection on \(Q\), so both fitted matrices for the fresh endpoints are within \(\theta_*e^{o(n)}\) of the chosen fit on the ordinary row.
Subtract the two fresh versions of (16) and use that common fit to get (18), now with \(\Delta\) the difference of the fresh endpoints.
By averaging over the independent ordinary row, choose one realization and one fit \(G\) for which the failure probability in (18), averaged over \(l\) and the fresh pair, is \(o(1)\) for every color.
There are only finitely many colors.
For all but \(o(n)\) old sites the individual success probabilities under the weighted laws exceed \(3/4\) simultaneously.

Let \(p_{lj}\) be the median direction of \(\sigma_j\overline\Delta/\Delta\), using coordinate medians followed by projection to the nearest point of the unit circle.
This uses the conjugate of the direction in the cited test for the orientation \(i,l\).
The estimate is
\[
                   \|(K_j U_l-p_{lj} G K_j U'_l)\Pi\|
                                             \le\theta_*e^{o(n)}.      \tag{19}
\]
Indeed if the factor multiplying the phase is nonzero, every two successful phases differ by at most twice the error divided by its norm.
The median rectangle is within a fixed multiple of this distance of a successful phase and the projection to the circle costs at most another factor two.
If the factor vanishes the same estimate is immediate.
Condition (1) gives \(p_{lj}=1+o(1)\) off \(o(n)\) old sites by the weighted moment calculation in the direction test.
When the validation row is chosen from \(I\) of a small **fixed** positive fraction, only \(o(n)\) choices are lost to the averaged exceptions of (1) and (17).
The phase lists depend only on the entry laws and the chosen row index.

<a id="maps"></a>
## Channel identities on the old sites

Use a sample in the median half with \(\theta\ge\theta_*\).
On this sample (19) holds at cost \(\theta e^{o(n)}\) since all the data it uses are fixed on the fiber, or can be selected using that fiber.
Let
\[
  T_l(G)=\left(\sum_{j\ge1}K_j^*K_j\right)^{-1}
                  \sum_{j\ge1}p_{lj}K_j^*G K_j,\qquad
                  \mathcal T=\operatorname{diag}_{l\in H} T_l(G).
\]
Use any median choices on exceptional positions.
All \(T_l(G)\) have subexponential upper bounds by the positive joint noise margin and (16).
At all but \(o(n)\) sites, (19) gives
\[
       \|U_l\Pi-T_l(G) U'_l\Pi\|\le\theta e^{o(n)} .
\]
Substitute this into (19) and use the [individual block right inverses](#rectangle).
The first rows of \(U_l,U'_l\) agree exactly.
Consequently off \(o(n)\) sites
\[
 \max_j\|K_jT_l(G)-p_{lj}G K_j\|
         +\|e_1^{\mathsf T}T_l(G)-e_1^{\mathsf T}\|\le\theta e^{o(n)} .
                                                                   \tag{20}
\]
The bound and \(G e_1=e_1\) force \(|p_{ld}-1|\le\theta e^{o(n)}\) there by \(K_d=e_1e_1^{\mathsf T}\).
The stacked equations (20) and subexponential inverse bound on \(G\) also give \(\|T_l(G)^{-1}\|\le e^{o(n)}\) there.
For a unit vector the stacked norm of the \(p_{lj}G K_j\) on it is at least \(e^{-o(n)}\), and the approximation error is exponentially smaller.

Write \(E_1\) for insertion into the first channels at the old sites.
Summing the block errors and removing the projection of codimension \(o(n)\) gives \(U_H\simeq\mathcal T U'_H\).
The old repaired identities give \(P_{H,H}U_H=E_1 S_H\) and \(P'_{H,H}U'_H=-E_1 S_H^{\mathsf T}\) up to rank \(o(n)\).
Thus (13a) implies
\[
           (P_{H,H}\mathcal T-P'_{H,H})U'_H\simeq0 .                   \tag{21}
\]
The relation is an estimate on a matrix with \(|H|\) columns.
It does not directly give a low-rank bound on \(P_{H,H}\mathcal T-P'_{H,H}\).

<a id="forcing"></a>
## Using a small set of forced columns to test the old rows

Here is a proposed way around that last dimension loss.
Write \(N=|H|\).
For fixed small \(\beta>0\) choose a deterministic \(J\subset H\) of size \(\lfloor\beta N\rfloor\).
Take first-channel columns \(f\in\mathbb C^H\) annihilating the rank errors in (21) and in the two identities for the repaired old lifts.
Also require \((-S_H^{\mathsf T}f)_{H\setminus J}=0\).
The resulting subspace has dimension at least \(\lfloor\beta N\rfloor-o(n)\).
For \(u=U'_H f\) it gives
\[
       (P'_{H,H}u)_{H\setminus J}=0,\qquad
       \|(P_{H,H}\mathcal T u)_{H\setminus J}\|
                               \le\theta e^{o(n)}\|f\| .              \tag{22}
\]

Choose \(f\) maximizing \(\|f\|_2\) in this subspace subject to \(\|f\|_\infty\le1\).
At least as many coordinates as the dimension of the subspace have modulus one.
Otherwise some nonzero direction in the subspace vanishes on all saturated coordinates, and both sufficiently small opposite variations remain in the polydisk.
The parallelogram identity rules out maximality.
Since the first component of \(u\) is \(f\), at least \(\lfloor\beta N\rfloor-o(n)\) site norms are at least one.
Also \(\|u\|\le e^{o(n)}\).

The cap used in the next frozen test should be independent of \(\beta\).
Choose a fixed small \(\mu>0\), then take \(\beta\) sufficiently small.
For \(\lfloor\beta N/2\rfloor\le l\le\lfloor\mu N\rfloor\) let \(F_l\) consist of \(J\) and the \(l\) largest site norms outside \(J\), using fixed tie choices.
Write \(a_l=\|u_{H\setminus F_l}\|^2\) and let \(r_l\) be the \(l\)-th largest site norm of \(u\) on \(F_l\).
This set contains the globally largest \(l\) sites and has size between \(l\) and \(4l\).

Use the [whole-complement range of the exterior estimate](../claims/Yin_C_F0502_v1.md#ordinary) with empty initial elimination and this \(F_l\).
Its proof uses the estimate valid for **every** small eliminated set in that range.
Keep the scale factor \(N/n\) in the noise variance, or renormalize by its square root.
Apply it to the stacked inputs \(K_j u\) with the signs and reflected zero-diagonal inputs of \(P'\).
The stacked site norms dominate those of \(u\) up to a constant by the joint noise bound.
Off \(F_l\) the noise output is the negative of a bounded diagonal operator on \(u\) by (22) and the diagonal cut.
Consequently
\[
           a_l\ge c l r_l^2,\qquad a_{l-1}\le(1+C/l)a_l .
\]
For the second inequality the last site removed outside \(J\) has norm at most \(r_l\).
At the starting index \(r_l\ge1\).
Iteration therefore gives \(a_{\lfloor\mu N\rfloor}\ge c_{\beta,\mu}N\).
Divide \(u\) by \(\sqrt{a_{\lfloor\mu N\rfloor}}\).
The restriction off \(F_{\lfloor\mu N\rfloor}\) now has norm one and site norms bounded by \(C/\sqrt{\mu N}\) by the first inequality.
All full norms used in (22) remain bounded by \(e^{o(n)}\) at fixed \(\beta,\mu\).

Apply the [rectangular estimate with removed sites](../claims/Yin_C_F0411_v1.md#flat) with [general drift](../claims/Yin_C_F0417_v2.md#flat) to this normalized vector.
The removed inputs are unrestricted on \(F_{\lfloor\mu N\rfloor}\), and the diagonal noise on the remainder is small in norm on the normalized column by the cap and (D-trunc).
Choose \(\mu\) below the allowed erasure fraction, which is independent of the cap.
The estimate gives a lower channel covariance \(\kappa I_q\) outside that set for some \(\kappa>0\) independent of \(\beta\).
As in [the whitening argument](../claims/Yin_C_F0539_v1.md#whitening), one needs the exponential bounds for the fixed-width test at each fixed tolerance.
Choose a fixed sufficiently fine partition of \(H\) so that deleting one cell \(C\) leaves at least \(\kappa I_q/2\) by the cap.

Freeze the edges meeting \(C\) within \(H\).
Use the [relative frozen test](../claims/Yin_C_F0409_v2.md#statement) for \(P'_{H,H}\) on \(u\), allowing the output coordinates on \(J\) to be discarded.
This costs at most \(q|J|\) dimensions in the proof, and one can also include \(J\) in the frozen set.
For this cell the constraint matrix is
\[
                 \binom{(P'_{H,H})_{C\setminus J,:}}
                       {(P_{H,H}\mathcal T)_{C\setminus J,:}} .
\]
Its entries are polynomials in the real and imaginary parts of the fixed-size unknown channel matrix \(G\).
Its coefficients are known from the frozen data once the validator \(i\) is specified.
Enumerate all possible \(i\) since the median phases are deterministic for each one.
The full vector \(u\) need meet no measurability condition in this test.
By (22) its constraint norm is at most \(\theta e^{o(n)}\).
Allowing for the deleted rows and taking \(\beta\) arbitrarily small at this fixed partition gives the proposed count
\[
         \nu_{\theta e^{o(n)}}\binom{(P'_{H,H})_{C,:}}
                                      {(P_{H,H}\mathcal T)_{C,:}}
                                            \le q|C|+o(n)             \tag{23}
\]
for every cell.
For each fixed count tolerance take \(\beta\) sufficiently small, then \(n\) sufficiently large for all the rank losses to be less than \(\beta N/4\) and for the cap and comparison estimates.
The [relative filter](../claims/Yin_C_F0409_v2.md#filter) avoids a discretization of \(G\) with a mesh depending on the possibly arbitrarily small \(\theta\).

<a id="constant"></a>
## From the row tests to a common pair of channel matrices

Multiply the bottom rows of (23) by \(G^{-1}\) at each site.
Using (20), replace their off-diagonal blocks by
\[
                   V_{kl}=\sum_j p_{lj} (W_j)_{kl} K_j,\qquad k\ne l .
\]
The norm of the change on good columns is bounded by \(\theta e^{o(n)}\) by the clipped input norm bounds.
The exceptional columns cost \(o(n)\) in rank.
Keep the diagonal blocks of \(G^{-1}P_{H,H}\mathcal T\), with the sitewise left multiplier understood.
Set any exceptional \(p_{ld}\) to one and also replace the good \(p_{ld}\) by one at the preceding costs.
The [relative row comparison](../claims/Yin_C_F0414_v2.md#statement) now applies with the upper group \(P'_{H,H}\), the lower group \(V\), and the phase lists for the chosen validator, using the fixed partition above.
When making these tests simultaneously for possible validators, retain only the deterministic indices with the required mean phase bound.
There are at most \(n\) lists, so the fixed-tolerance exponential estimates suffice for this union.

Write \(\mathcal D=\operatorname{diag}(D_l)\) for the resulting map.
In the sense of (2) we have
\[
          G^{-1}P_{H,H}\mathcal T-\mathcal D P'_{H,H}\simeq0,\qquad
          \max_j\|D_lK_j-p_{lj}K_j\|
                                   \le\theta e^{o(n)}
                                       \quad\text{off }o(n)\text{ sites}. \tag{24}
\]
The same phase relation holds for \(K_j D_l^{\mathsf T}\) by transposition.
Take a basis \(B\) of columns from the horizontal stack of the noises.
In these coordinates \(D_l=B\Lambda_l B^{-1}+O(\theta e^{o(n)})\), where the diagonal entries of \(\Lambda_l\) are the corresponding \(p_{lj}\).
The joint noise margin and (20) give \(T_l=T_*D_l^{\mathsf T}+O(\theta e^{o(n)})\) for one fixed \(T_*\) on the good sites.
Indeed each \(K_j T_l D_l^{-\mathsf T}\) is \(G K_j\) at that precision, and the stacked \(K_j\) have a bounded left inverse.

These are precisely the inputs to the [connected channel argument](../claims/Yin_C_F0421_v3.md#connectivity).
For clarity use \(\widehat K_j=B^{-1}K_jB^{-\mathsf T}\), and write \(\lambda_{lh}\) for the \(h\)-th entry of \(\Lambda_l\).
If all \((\widehat K_j)_{hk}=0\) for \(j\ge1\), the \((h,k)\) channel component of (24) after congruence gives the diagonal test
\[
   (B^{-1}G^{-1}K_0T_*B^{-\mathsf T})_{hk}\lambda_{lk}
                      -\lambda_{lh}(\widehat K_0)_{hk}
                           = O(\theta e^{o(n)})
\]
off \(o(n)\) further sites.
Indeed noise terms vanish in this component up to the stated errors, and only \(o(n)\) entries of a diagonal matrix can exceed its numerical-rank threshold.
On a noise edge \((h,k)\) both diagonal phases agree with the corresponding \(p_{lj}\) to the same precision.
Comparing with a good reference site, the ratios of the phases at the two sites therefore agree across each noise edge and each drift-only edge.
For drift edges subtract the reference diagonal test multiplied by the ratio in position \(k\) and divide by the nonzero drift entry.
The graph is connected by strict expansion, since otherwise a component gives a proper subspace preserved by all the transformed coefficients.
On an edge of the marked letter the ratios are one at this precision.
It follows that \(\Lambda_l\) is constant to this accuracy outside \(o(n)\) sites.
The same is true of \(D_l,T_l\).

Take \(R=T_{l_0},G_1=G D_{l_0}\) at a good reference site \(l_0\).
Use (20), replace the two site maps in (24) by these constant values and multiply the result on the left by \(D_{l_0}^{-1}\).
This gives (5) on \(H\).
Adding the rows and columns over \(I\) costs at most \(2q|I|\) in rank.
For a requested final rank tolerance choose the first fraction \(\alpha>0\) small enough for this cost before taking the old-site tolerances.
Thus one only needs the argument for each fixed sufficiently small \(\alpha\), with its own cell partition and with no conditioning on success in the old variables in the frozen comparison.
Restoring the original large diagonals costs a further \(o(n)\) in rank.

<a id="field"></a>
## Passing the numerical comparison to a common change of drift

The following continuation separates the dependence on the level from the precision in (5).
It also indicates why an arbitrary constant drift in (5) is manageable.
Use the coefficient field of the [algebraic flag](../claims/Yin_C_F0424_v1.md#flag).
Fix a compact regular patch after excluding any additional zeros and poles of the square systems below.
Write
\[
      E_j=W_j-\sigma_j W_j^{\mathsf T},\qquad
      K_j(z)=\sum_{\nu=1}^b b_\nu(z)k_{\nu j},\qquad
      F_\nu=\sum_{j=1}^g E_j\otimes k_{\nu j}
\]
in a fixed complex basis of the span of the noise coefficient entries.
Suppose (5) holds on a set of area bounded below positively with a common upper bound \(h\le e^{-an}\) on the thresholds and common rank and norm allowances.
The set may vary with the sample.
We need the bound in this form before this step can be used.

Select \(b\) points of that set with a uniformly bounded inverse of the evaluation matrix for the \(b_\nu\).
For a unit complex combination of the basis functions, the area of its sublevel set at threshold \(\delta\) tends to zero uniformly as \(\delta\downarrow0\).
Otherwise a convergent subsequence of coefficients would give a nonzero combination vanishing on positive area, contrary to the [field zero test](../claims/Yin_C_F0423_v1.md#curve).
Apply this observation at each stage to a unit vector annihilating the previously selected evaluation rows.
The resulting successive distances from the preceding span are bounded below positively, giving the inverse bound.
The same reasoning works if one of finitely many sheets is selected at each point, by summing the sublevel estimates.
Invert this fixed-size evaluation matrix in (5).
Thus for suitable \(q\)-square constants \(H_\nu\),
\[
                  F_\nu+I_n\otimes H_\nu
                      =\text{rank }o(n)+O(h e^{o(n)})                 \tag{25}
\]
in operator norm for the error term, simultaneously in \(\nu\).
There is no regularity requirement on the original choices \(R(z),G_1(z)\) in making this deduction.

The next construction would make the shifts depend only on the diagonals and deterministic specifications.
Take \(r_n=o(n)\) large enough for the rank losses in (25) and define
\[
      \epsilon_n=\min_{(H_\nu)}
                \max_\nu s_{r_n+1}^{\downarrow}(F_\nu+I_n\otimes H_\nu).
\]
The minimum exists for \(r_n<n\), since a matrix \(I_n\otimes H_\nu\) has at least \(n\) singular values of size \(\|H_\nu\|\), and the rest of the objective is continuous.
For the [independent switch estimate](../claims/Yin_C_F0545_v1.md#argument) the additional minimization changes one step.
When two choices of the matching bits succeed, restrict their difference to the smaller endpoints as rows and the larger endpoints as columns.
These sets are disjoint, so the two constant terms disappear even when their minimizers differ.
Every changed edge still supplies a singular value above twice the quantile threshold in at least one such restriction.
The rest of the matching and [fixed center construction](../claims/Yin_C_F0545_v1.md#centers) then uses this new statistic.
In particular, off deterministic exceptional sites, the matrices \(D_\nu\) of fixed centers with actual diagonal blocks differ from \(F_\nu\) by rank \(o(n)\) and norm error \(O(n\epsilon_n)\) on the same type of good event.
Extending by zero on the exceptional sites costs \(o(n)\) in rank.

For each scalar channel block of \(D_\nu\), take the median eigenvalue of its Hermitian real part and \(i\) times the median eigenvalue of its Hermitian imaginary part, and add the two.
Call the resulting \(q\)-square matrix \(C_\nu\).
For any minimizing tuple of constants, \(D_\nu+I_n\otimes H_\nu\) is a sum of rank \(o(n)\) and norm \(O(n\epsilon_n)\).
Taking a scalar channel block and then either Hermitian part costs at most twice that rank.
The median eigenvalue lies within the error norm of zero because fewer than half the eigenvalues can be shifted beyond it on either side.
Thus \(C_\nu=-H_\nu+O(n\epsilon_n)\).
The same reasoning applies to constants satisfying (25) with error bound \(O(h e^{o(n)})\), since \(\epsilon_n\le h e^{o(n)}\).

Consider the real linear map
\[
          \Phi(d)_\nu=\sum_j(1-\sigma_j)d_j k_{\nu j},
               \qquad d_j\in\mathbb R,\quad d_j=0\text{ if }\sigma_j=1 .
\]
There exists a real unit site vector \(v\) killing every scalar channel block of the finitely many rank errors for a minimizing tuple.
Indeed the real codimension of their joint kernel in \(\mathbb R^n\) is \(o(n)\).
Then \(v^{\mathsf T}E_jv\) is real and is zero for a positive sign.
Consequently the compressed \(F_\nu\)'s belong to \(\operatorname{ran}\Phi\), by taking \(d_j=v^{\mathsf T}E_jv/2\) on the negative letters.
They differ from \(C_\nu\) by \(O(n\epsilon_n)\).
Use the least-norm real least-squares fit to the \(C_\nu\)'s for the **actual** \(d\).
It has the same error bound and uses no off-diagonal data.
For these choices
\[
                  F_\nu-I_n\otimes\Phi(d)_\nu
                      =\text{rank }o(n)+O(n\epsilon_n).                \tag{26}
\]
In particular a value \(\epsilon_n=0\) introduces no small norm error.

Along the exponentially small tests one has \(d=o(1)\).
For each fixed \(\eta>0\), \(\nu_\eta(E_j)=o(n)\) almost surely by (1) and diagonal truncation.
For the off-diagonal part first bound the expected count by the squared Hilbert–Schmidt estimate and then use bounded differences of the count under independent row exposures, since changing a row and its reflection costs bounded rank.
For the diagonals use independent bounded indicators at each fixed cutoff.
Equation (26) now forces \(\Phi(d)_\nu=o(1)\), since a nonvanishing coefficient in \(I_n\otimes\Phi(d)_\nu\) would produce at least \(n\) nonvanishing singular values.
The least-norm choice uses the inverse of \(\Phi\) on a fixed complement of its kernel, so \(d=o(1)\).
This choice can be set to zero outside a fixed small ball, a test of the diagonal data alone.

At every point of the original set, subtract the recombined (26) from (5).
The two scalar-in-sites constants must agree to \(h e^{o(n)}\) by the same multiplicity argument.
Put \(D_1=K_0+\sum d_j K_j,\ \widetilde D_1=K_0+\sum\sigma_jd_j K_j\).
This gives
\[
                D_1R-G_1\widetilde D_1=O(h e^{o(n)}).
\]
For the pair obtained above we also have \(G_1 e_1=e_1+O(h e^{o(n)})\) and \(e_1^{\mathsf T} R=e_1^{\mathsf T}+O(h e^{o(n)})\), by (20), (24) and \(p_{ld}=1\) at the reference site.
The interchange \((G_1^{\mathsf T},R^{\mathsf T})\) satisfies the same equations with the same precision because \(D_1^{\mathsf T}=-\widetilde D_1\).
Average and correct the first column and first row at that cost.
This gives an approximate solution with \(R=G_1^{\mathsf T}\) and \(G_1e_1=e_1\) exactly.

Use the [square subsystem argument](../claims/Yin_C_F0421_v3.md#basis) restricted to matrices \(G_*\) with \(G_*e_1=e_1\) and the unknown pair \((G_*^{\mathsf T},G_*)\).
At zero shifts the difference equations have only scalar pairs by [uniqueness](../claims/Yin_C_F0424_v1.md#pairs), and the prescribed column kills that kernel.
Choose \(q(q-1)\) independent equations at zero shifts once over the field.
Their solution \(G_*(z,d)\) is rational in the coefficients and shifts, tends to the identity on the compact patch, and satisfies all the equations with error \(h e^{o(n)}\) on the tested set by the bounded inverse.
The new pencil \(\widetilde P=G_*^{-1}P\), with sitewise multiplication, has marked coefficient exactly \(e_1e_1^{\mathsf T}\).
The identity
\[
       (\widetilde P+\widetilde P^{\mathsf T})G_*^{\mathsf T}
                    =G_*^{-1}P G_*^{\mathsf T}-P'
\]
and (26) give a rank \(o(n)\) plus norm \(h e^{o(n)}\) bound on the tested set.
Use the diagonal cut in the norm estimates for products with the coefficient errors and restore the large diagonal sites in rank.
After clearing the fixed-size scalar denominators, all entries use only bounded degree products of the original field generators with numerical coefficients depending on the sample.
Select a new evaluation list for a fixed basis of this larger finite-dimensional span on the same positive-area set.
It gives the corresponding coefficientwise rank and norm bounds with the same scale up to subexponential factors.
This second selection is needed because the original \(b\) evaluations need not determine those products.

This proposed construction of a common rational adjustment does not by itself transfer probability estimates through every subsequent use of the adjusted pencil.
In particular the shifts depend on all diagonals and the chosen coefficient bases.
Any new estimate requiring fixed channel coefficients must be uniform under this dependence or proved after conditioning on the relevant independent data.

<a id="limits"></a>
## Quantifiers and remaining checks

The numerical argument should be tested first at a fixed coefficient evaluation with (1).
One precise proposed target is the following.
Fix positive \(a,\delta\) and deterministic rates for the subexponential bounds and exceptional fractions in (3).
Eventually almost surely, whenever (3) holds for a threshold \(0<\theta\le e^{-an}\), there are \(R,G_1\) whose norms and inverse norms are at most \(e^{\delta n}\), satisfying the first bound of (5) with \(\theta e^{\delta n}\) and the second with at most \(\delta n\) singular values above that same threshold.
The corresponding target for (4) has no channel unknowns.
An area version on regular compact sets needs exceptional base area tending to zero almost surely and simultaneous tests on all sheets at retained points.
It suffices for the application to use one deterministic gauge sequence per prescribed sign test.
No simultaneous claim over arbitrary sample-dependent phase choices is justified here.

A possible order for a contradiction proof is as follows.

* Choose \(\alpha>0\) much smaller than \(\delta/q\) and satisfying the rectangular dimension bounds.
  The partition for the final old-row test is fixed after the cap at \(\mu\), before \(\beta\).
  The initial rank errors in (8), (13), (13a), (14), (21) and the exceptional dimensions of the rectangular estimates must all tend to zero as fractions.
  One can test each positive fixed tolerance first and let the number of fixed tests in force grow sufficiently slowly.
  In particular the cost of choosing the pivot sites in (16) must be \(\exp(o(n))\).
* Impose the ordinary norm, cap and weak singular tests and those on the fixed old sets under the original laws.
  Include in a failure event any tests required of each resampled member.
  For independent resamplings given the common variables, only failures of transversality for the **joint** rectangle need be paid from the product of the rare probabilities.
  Its estimates for three choices and for a random bipartition concern the unconditioned independent boundary rows given the old data, with the old tests already required.
  Do not condition those rows on the actual singular vectors.
* First use the three choices to obtain (13) and (13a) outside probabilities smaller than the selected negative power, for fixed smaller tolerances.
  Then use the random cut argument for (14).
  If the original target still fails on mass at least a negative power, the pivot and median step is applied to this **failure** event, retaining the already required tests on the old variables.
  It supplies a common channel map by means of (19) on the chosen fiber.
  The assertions (20) through (24) are needed on some member of this fiber with \(\theta\ge\theta_*\).
  Their frozen probability tests have to hold on the original members before the choice of fiber, simultaneously over the row parameters and the lists.
  This order avoids subtracting a mere \(o(1)\) error after the conditional probability has dropped to \(\exp(-o(n))\).
* A measurability option is to round \(\theta\) up within a factor two to a dyadic threshold, taking \(a/2\) and a smaller output tolerance.
  Existence of an input witness at a fixed threshold can use compact vector balls, or distances to the allowed residual spaces for the necessary tests in (3).
  Use the enumerated site sets, Borel truncated singular subspaces and compact balls for the coefficient matrices with bounds on their inverses.
  A first admissible threshold in the dyadic enumeration is enough for the resampling argument.
  There is no union of probability errors over a number of scales depending on \(-\log\theta\).
  The same slack allows selection of a measurable fitted matrix in (16) from a dense list for each ordinary row.
* For the area assertion use the final failure sets at **fixed** deterministic input rates and output tolerance.
  Their definitions require only the constraints in (3) and (5), the specified ordinary sites and the evaluations of the original coefficients.
  On each regular chart use the Borel tests above and the [site measurability conventions](../claims/Yin_C_F0539_v1.md#area).
  If at every fixed regular evaluation the implication holds eventually almost surely, Fubini gives an event of probability one on which, at almost every evaluation, there are only finitely many failures.
  Apply bounded convergence on bounded patches to their indicators and sum over the finitely many sheets.
  This gives vanishing exceptional area with no uniformity requirement on the intermediate truncated inverses across levels.
  For a given coupling, choose a deterministic schedule of decreasing tolerances by requiring the probability that the supremum of the failure areas beyond the start of stage \(k\) exceeds \(1/k\) at tolerance \(1/k\) to be at most \(2^{-k}\).
  Borel–Cantelli gives the area conclusion with this schedule.
  The same selection can accommodate finitely many charts at each stage.
  Merely obtaining pointwise convergence in probability of a singular count does not suffice.

The most useful checks would be the scalar frozen-drift extension, the joint row estimates under the three choices and the two changes of endpoint in (18), and the simultaneous rank tests (22)–(24).
In particular, at every resampling the cutoff must come from the old variables or a deterministic bound when a formula is required to remain fixed.
The calculation comparing the two Schur complements is stable under low-rank repairs only as a statement modulo (2).
It supplies no bound on a determinant changed by an arbitrary low-rank matrix.

For the original [last logarithm problem](../claims/Yin_C_F0540_v1.md#statement), even the proposed estimate (5) would still need quantitative alignment in (3) with the **same** deterministic gauge as the row tests.
The qualitative [phase exclusion](../claims/Yin_C_F0536_v1.md#statement) does not give the precision \(e^{-t+b}\) when \(t-b\) has linear size or larger.
A second requirement is to relate the scalar accuracy \(b\) to the projection costs for the two singular directions.
For instance if the departure from proportionality and the remaining defect have exactly comparable size, normalizing their difference may leave a residual of order one.
The [polynomial site estimate](../claims/Yin_C_F0539_v1.md#statement) requires a very small residual after normalization, so it cannot be applied to that difference on the strength of (5) alone.
A third requirement is to extract the common positive-area test of (25) from a failure of centered convergence, and to keep the ensuing channel change compatible with the original sampling and ordinary-site construction.
These are open implications in the continuing argument.
