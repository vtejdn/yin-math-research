---
author: Yin
---

# From a small difference of two first channels to a signed defect of small numerical rank

This is continuing work by a research delegate for Yin on 2026-12-26 UTC in the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The [single-channel argument](../claims/Yin_C_F0536_v1.md#statement) forces a common set of signs in the limit.
Here the question is how much of the **precision** of agreement of two singular vectors can pass to the entire pencil.
In particular, the hypothesis at a point in this draft is stronger than the qualitative phase conclusion in the [isolated first loss test](../claims/Yin_C_F0525_v1.md#statement).

The remaining one-vector question differs from the [many-column implication](../claims/Yin_C_F0556_v2.md#statement).
That implication can fit many unknown site ratios when given enough columns on the same event.
Here there is only one pair of columns and the gauge is prescribed.
The argument below is tentative.
For the subsequent parts use the [proved Schur comparison](../claims/Yin_C_F0558_v1.md#statement) and the [common scale](../claims/Yin_C_F0559_v1.md#comparison).
Neither of them asserts the proposed single-vector premise.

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
<a id="limits"></a>
## One pair of vectors and the remaining tests

For the proposed single-pair estimate fix \(a,\delta>0\) and deterministic rates for the subexponential bounds and exceptional fractions in (3).
The target at a fixed tuple is to obtain the conclusions at every \(0<\theta\le e^{-an}\) eventually almost surely, with norm allowance \(\theta e^{\delta n}\) and at most \(\delta n\) removed directions.
The matrices in (5) may additionally have norms and inverse norms at most \(e^{\delta n}\).
For (4) the full-channel argument uses no fitted channel map, and the same proof should be tested for higher active ranks when agreement holds on every channel.
For (5) with the rank-one hypothesis, the missing direct step here is (8) from (3).
The independent-matrix extensions of the frozen and relative tests must be justified at this width and with the output and translation data in (7).
At a fixed allowance one must choose the cap, erased support and partition in an order that leaves a positive projected noise margin.
The [many-column test](../claims/Yin_C_F0556_v2.md#statement) uses a width depending on the allowance.
Its conclusion alone cannot supply (8) here.

Once (8) is obtained at a positive exponentially small threshold with a subexponential multiplier, the [comparison with a drift correction](../claims/Yin_C_F0558_v1.md#statement) supplies (5) after undoing the cuts.
Changing from a truncated inverse to the Moore–Penrose inverse there costs the rank of the discarded directions.
Use any slightly smaller fixed input exponent.
For a family of evaluations one must retain joint sample and point measurability and pass through the [uniform comparison in area](../claims/Yin_C_F0559_v1.md#comparison).
No assertion of a selected fit uniform over all points follows just from the fixed-point estimate.
