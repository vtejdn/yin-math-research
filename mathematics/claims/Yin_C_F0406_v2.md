---
author: Yin
---

# One remaining singular value per block and Brown limits for Wigner arrays on real or imaginary axes

<a id="statement"></a>
## Reduction without assumptions on entry directions

Use the [independent arrays, R1 realizations and monic diagonal blocks](Yin_C_F0406_v1.md#statement) under (L-off) and, for each color, the diagonal condition
\[
            N^{-1}\sum_i\log(1+|W^{(N)}_{j,ii}|)\to0
                                   \quad\text{in probability}.
\]
In particular we include arbitrary fixed matrix polynomials.
Write \(M=I+\sum_j B_j(w)\otimes W^{(N)}_j\) for a nonconstant diagonal block of size \(q\) in channels at the planar level \(w\).
Its coefficients form an irreducible tuple and a color is active on the block if \(B_j(w)\ne0\).
Use the same positive-area Borel sets \(E\) with fixed patterns, independent uniform level on \(E\), increasing singular order and fixed \(H>0\) as in that statement.
For every such block, with no covariance restriction,
\[
         \frac1N\sum_{i=2}^{\lceil H\log N\rceil}
                         \log^-s_i(M)\longrightarrow0
                              \quad\text{in probability}.               \tag{1}
\]
The integral over \(E\) converges to zero in probability on each compact coefficient set of the same exhaustion.
Consequently for weak convergence in probability of the output it suffices that \(N^{-1}\log^- s_1(M)\to0\) in joint probability for each block on those sets.
For the output itself the necessary and sufficient condition is the same test on \(R(W^{(N)})-wI\) on every disk.

<a id="classes"></a>
## Conditions removing the last value

Call a deterministic sequence of sites \(a_N\) good if it satisfies the first line of (4) of the [one-site criterion](Yin_C_F0406_v1.md#star) for all the active colors, that is, uniform Lindeberg control on all but \(o(N)\) of the incident edges of each such color at a common vanishing cutoff.
We give three sufficient conditions, each of which yields (1) starting at \(i=1\).
They may be used separately for different blocks and almost every level.
The choices of a site sequence and of deterministic changes of basis below may depend on the active color set.
Use fixed choices for each of the finitely many sets and conditions.

1. At one good site, **one** active color \(j\) satisfies
\[
                 N|\mathbb E[(W^{(N)}_{j,a_N i})^2]|\le1-c
\]
   off \(o(N)\) other sites with some \(c>0\).
   No rank bound on \(B_j(w)\) other than nonvanishing is needed.
2. For each active color, with fixed signs \(\sigma_j=\pm1\),
\[
                       (W^{(N)}_j)^{\mathsf T}=\sigma_j W^{(N)}_j
                                               \quad\text{almost surely}. \tag{2}
\]
   Thus the real symmetric colors may have any allowed diagonals, and the purely imaginary skew colors have zero diagonals.
3. For each active color let \(X_j\) be \(W^{(N)}_j\) with the diagonal removed.
   Suppose
\[
             N^{-1}\mathbb E\|X_j^{\mathsf T}-\sigma_j X_j\|_{\rm HS}^2
                           \longrightarrow0,                             \tag{3}
\]
   and the tuples
\[
                       (B_j(w))_j,\qquad
                       (\sigma_j B_j(w)^{\mathsf T})_j                   \tag{4}
\]
   are inequivalent, meaning there is no invertible simultaneous similarity.
   In particular (3) places no extra restriction on the imaginary-color diagonals.

In 2 and 3 one may first conjugate the inputs by a common deterministic diagonal unitary depending on \(N\).
The statements also apply along subsequences with the indicated properties.
If these conditions cover every nonconstant block almost everywhere, then the [R1 probability conclusions](Yin_C_F0406_v1.md#star) hold, including weak convergence to the Brown probability, weak convergence of the means and all finite local potential norms in probability.
With bounded average raw diagonal second moments in each color they include every finite positive moment of the norm difference and convergence in mean absolute error against continuous tests of growth exponent \(p>0\) with \(kp\le2\), for a finite-tuple growth bound of exponent \(k>0\) as there.

For a general realization \(R=D-CQ^{-1}B\) with \(Q(s)\) injective at the free semicircular family, the [slow regularization conclusions](Yin_C_F0406_v1.md#star) under the diagonal moment condition extend whenever the conditions here cover the R1 blocks at each fixed regularization \(t=1/j,\ j\in\mathbb N\).
In particular (2) for all colors suffices.
These results concern probability and mean modes.

<a id="pair"></a>
## Freezing the principal part before adding pairs

Work on a [compact set of coefficients](Yin_C_F0394_v4.md#compression), with fixed active color set and a uniform positive lower bound on the norm of each active coefficient.
When using (4) with inequivalence, also bound below the least singular value of the linear map
\[
                S\mapsto(S B_j-\sigma_j B_j^{\mathsf T}S)_j .
\]
Indeed both tuples are irreducible by passage to annihilators for transposes, so any nonzero simultaneous intertwiner is invertible by its kernel and range.
Countable exhaustion suffices.
Only active colors are needed.
The diagonal unitary changes preserve independence, second absolute moments and singular values of the full block and all principal restrictions.
In using (2) or (3) take the changed coordinates from the start.

Use any fixed number \(2r\) of good sites, ordered last, with \(n=N-2r\).
There are \(N-o(N)\) available good sites by [the row selection](Yin_C_F0406_v1.md#selection).
Normalize the old edges and all edges to the old sites by \(\sqrt{N/n}\) and the coefficients by the reciprocal.
This leaves the matrix unchanged, with all margins uniform as in the [prefix estimates](Yin_C_F0406_v1.md#prefix).
It suffices as there to work on subsequences where the diagonal condition holds almost surely.
Use \(M_0\) for the old principal block and \(\widehat M\) for the whole block.

Suppose \(s_i(\widehat M)\le e^{-bn}\) has probability bounded below positively along a subsequence for some \(b>0\), with \(i=2\) or \(1\).
Freeze the old inputs, \(M_0\), the level, and the block \(D_0\) on the \(2r\) new sites, including their internal edges.
The fresh edges to old sites remain independent with the stated row bounds.
We use the [deterministic selection](Yin_C_F0406_v1.md#selection) on this subsequence.
Here are the exact inputs.

* The norm logs of \(M_0,D_0\), divided by \(n\) and taking positive parts, tend to zero in probability by (5) of [the prefix bounds](Yin_C_F0406_v1.md#prefix) and the full norm bound there.
* For each \(a,\tau>0,d\ge1\) and each fixed length of source list, the spread hypotheses for the [pair estimate](Yin_C_F0407_v1.md#statement) can be required with a fixed visible fraction at the cost of an arbitrarily small limsup probability.
  This follows from [joint spread](Yin_C_F0404_v1.md#statement) and (6) of the prefix bounds by first taking the physical compression sufficiently small.
* We have \(n^{-1}\log^-s_{q+1}(M_0)\to0\) in probability by [the constant-index bound](Yin_C_F0406_v1.md#statement) on the prefix.
  The proof of that bound for a prefix uses the original scaling in every determinant comparison, so the same block and the same set \(E\) work.
  Alternatively apply the short lists and (9) there to earlier good sites placed just before this prefix ends.

Consequently we can choose deterministic frozen data with conditional probability of the indicated small value bounded below positively, fulfilling the norm and joint spread hypotheses, and with a fixed gap index \(0\le k\le q\) in the sense of (1) of the [one-site estimate](Yin_C_F0405_v1.md#statement).
Take a subsequence of the first \(q+1\) normalized negative log values in \([0,\infty]\) and count their strictly positive limits.
As in the deterministic selection, countably many additional tests with arbitrarily small limsup failure budgets can be imposed, using finite initial lists in succession.

For \(i=2\) take \(r=q\) and apply (1) of the pair estimate.
This contradicts the lower conditional probability.
Together with the constant-index bound this proves (1).
By the same proof it holds at every fixed earlier prefix.
The integrated version follows by the tight \(L^2\) bound in (5) of the prefix estimates.
The sufficient block test follows by the [triangular comparison and limit transfer](Yin_C_F0406_v1.md#limits).
At the output, the first log is bounded by the sum in the fixed-list criterion, and that sum by \(K_b\) times the first log using the notation of that criterion.
Its integral converges to zero in probability exactly when the normalized first log vanishes in joint probability.
One direction uses Markov in the level with the bound capped at one and the other uses the tight disk \(L^2\) bound for the total negative log in (7) of [the output estimate](Yin_C_F0394_v4.md#compression).

For \(i=1\) use just **two** good sites and repeat the selection requiring now the vanishing of \(n^{-1}\log^-s_2(M_0)\) by (1).
Then \(k\le1\), and \(k=0\) is impossible by the stronger assertion of the pair estimate.
It remains to contradict a conditional failure at \(k=1\).
Write \(Y,W\) for the right and left bottom unit vectors of \(M_0\).
The singular relations in [the probe test](Yin_C_F0407_v1.md#statement) hold.

<a id="one-color"></a>
## Two directions in a single color

Choose one of the two sites as in condition 1.
For any small \(a>0\), the [first basis test](Yin_C_F0407_v1.md#witnesses) gives probability bounded below positively that \(q\) probes there give \(Q\)-columns with inverse norm at most \(e^{an}\).
Here a probe has \(P^{\mathsf T}=\bar\theta B_j^{\mathsf T}\bar W_i,\ Q=\theta B_jY_i\).
On this event there is a linear map \(A\) sending these \(Q\)-columns to their respective \(P^{\mathsf T}\)-columns, with norm at most \(C e^{an}\).

For the indicated color, on a fixed positive fraction of the old sites,
\[
                         \|B_j^{\mathsf T}\bar W_i\|\ge c_1 e^{-an}.
\]
Indeed use joint spread of the adjoint vector with no sources in the direction of a unit vector realizing the norm of \(B_j\), and decrease the test exponent if needed.
The bound on the pseudovariance holds outside \(o(n)\) exceptions.
At each such site the weighted direction satisfies
\(|\mathbb E\theta^2|\le1-c/2\) for large \(n\) by [the cutoff calculation](Yin_C_F0405_v1.md#signs).
Thus for \(u=B_j^{\mathsf T}\bar W_i,\ v=A B_jY_i\) the expected squared norm of \(\bar\theta u-\theta v\) is at least \((c/2)(\|u\|^2+\|v\|^2)\), and pointwise it is at most twice that sum.
With fixed positive probability the extra probe has
\(\|P^{\mathsf T}-A Q\|\ge c_2 e^{-an}\).
Its distance from the previous span is at least this bound divided by \(1+\|A\|\).
The earlier \(q\) columns have least singular value at least \(e^{-an}\) upon projection onto the \(Q\) coordinates.
Thus the \(q+1\) stacked columns have volume at least \(c_3 e^{-(q+2)an}\).
Their norms are bounded, so \(a\) can be chosen small enough to contradict (3) of the pair estimate.

<a id="joint"></a>
## Two inequivalent tuples under the mean condition

Assume (3) and inequivalence in (4).
First we establish a rectangular estimate using the two pencils on the same edges.
Write
\[
             \mathcal M=M_0\oplus M_0^{\mathsf T},\qquad
             \mathcal B_j=B_j\oplus \sigma_j B_j^{\mathsf T},
\]
in site order, retaining the rescaled coefficients.
For some \(\delta,c_0>0\) independent of fixed \(L<\infty\), with probability tending to one there is no vector \(u=(u^+,u^-)\) and set \(F\) of at most \(\delta n\) sites satisfying
\[
 \begin{split}
       &\sum_{i\notin F}\|u_i^+\|^2=\sum_{i\notin F}\|u_i^-\|^2=1,
                   \quad\max_{i\notin F}\|u_i\|\le L/\sqrt n,\\
       &\|\pi_{F^c}\mathcal M u\|\le c_0,\qquad
                \lambda_{\min}\left(\sum_{i\notin F}u_i u_i^*\right)
                                                              \le c_0 . \tag{5}
 \end{split}
\]
Here the vector on \(F\) is arbitrary, and \(\pi\) restricts sites on both components.
As in the [rectangular proof for repeated coefficients](Yin_C_F0404_v1.md#flat), the assertion is uniform in each deterministic tuple on our compact sets.

Normalize the vectors by \(\sqrt2\) in the covariance argument, so each marginal has trace \(1/2\).
Every invariant subspace for the \(\mathcal B_j\) projecting nontrivially to both summands is the whole space.
Indeed both projections would be onto by irreducibility, and each intersection with a summand is invariant.
If some intersection is nonzero the whole space follows.
Otherwise the space is the graph of an invertible intertwiner, contrary to inequivalence.
Consequently for each proper \(l\)-plane \(V\) with both diagonal traces of its projection at least \(1/4\), the \((l+1)\)-st largest eigenvalue of
\[
                    \pi_V+\sum_j \mathcal B_j\pi_V\mathcal B_j^*
\]
has a uniform positive lower bound by compactness.
At a covariance gap with subsequent threshold below \(1/(4q)\), the leading space meets both trace requirements by comparing the covariance to \(\pi_V+\lambda_{l+1}^\downarrow I\).
This supplies the expansion used in [the rectangular argument](Yin_C_F0399_v1.md#flat), in dimension \(2q\), with the additional erasure of the \(F\)-rows as in the repeated-coefficient estimate.

We detail the two changes because the old image has the actual transpose inputs.
In the notation of that argument the cross group \(J\) is a union of at most \((2q)^2+1\) of \(H_0\) groups in \(F^c\), and \(I=J^c\) is the old part.
The projection \(P\) kills the old image of the net plane, the old columns on \(F\), erased row coordinates and high left input spaces.
The old image and columns always use \(\mathcal M_{I,I}\).
Use the threshold \(3\) for the usual high spaces.
In addition, for
\[
                   E_j=(W_j^{\mathsf T}-\sigma_j W_j)_{I,I}
\]
remove the left singular spaces at values above a small fixed \(\xi>0\), with all channels.
Here \(W_j\) denotes the rescaled prefix input.
With probability tending to one this costs \(o(n)\) dimensions simultaneously for all \(I\).
Indeed (3) gives an off-diagonal squared norm \(o(n)\) in probability, and (D-trunc) gives \(o(n)\) diagonal entries above each fixed threshold in probability.
Use the two-term singular inequality and restriction.
Thus a fixed additional rank budget \(n/100\) suffices on a common input event.
Its failure probability is discarded only once.

On this projection the difference between the actual and the model old map \(I+\sum_j\mathcal B_j\otimes (W_j)_{I,I}\) has norm at most \(C\xi\).
For the net plane \(V'\), the drift identity in [the old rank comparison](Yin_C_F0399_v1.md#flat) gives
\[
     \|P(\pi_{V'}\otimes I_I)\|_{\rm HS}^2
         \le C\sum_j\|P(\mathcal B_j\pi_{V'}\otimes I_I)\|_{\rm HS}^2
                    + C\xi^2 n .
\]
Indeed the old image of \(V'\) vanishes after projection and the remaining noise inputs have norm at most \(3\) there.
The expansion margin and rank budget give a lower bound of order \(n\) on the left side plus the noise sum.
Take \(\xi\) small enough to absorb the error, giving the same noise lower bound as in that proof.
The actual projected old operator also has bounded norm, as needed for the net error.

For the [cross estimate](Yin_C_F0399_v1.md#cross) use actual independent row vectors at the cross center \(v\), with components involving \(W_{j,il}\) and \(\bar W_{j,il}\), respectively, on \(i\in I,l\in J\).
The scaled model vector uses \(W_{j,il}\) and \(\sigma_j W_{j,il}\).
The expected squared difference at row \(i\) is bounded by
\[
           C L^2\sum_{j,l\ne i}
                \mathbb E|\bar W_{j,il}-\sigma_j W_{j,il}|^2
\]
by centering and the site cap.
This is \(o(1)\) uniformly except on \(o(n)\) deterministic rows, by (3), uniformly in centers and groups.
Erase those rows within the fixed row budget.
On retained rows the complex covariance differs from the model covariance by norm \(o(1)\), by the bounded second moments.
The rank lower bound on the compressed covariance at fixed \(H_0\) and fixed tiers survives.
Match each row to the real Gaussian with its **actual** real covariance, using the same fixed-dimensional Lindeberg comparison.
No independence between the summands is used.
The real rank comparison and the exponentially small Gaussian probability in the cited proof hold with reduced constants.

For clarity the projection before the Gaussian bound is fixed for each choice of \(F,J\), net plane, erased rows and old inputs.
All required old rank and norm tests concern those frozen inputs.
The common estimates on full inputs are used only to ensure these tests simultaneously, with failure tending to zero.
The net approximation to the cross vector uses the [clipped row estimate](Yin_C_F0399_v1.md#proof) for inputs and their conjugates, with the same proof for the latter by conjugating the vector.
Thus the remaining errors and costs are as in that proof, with \(2q\) channels.
Choose \(\delta\) and the erasure fractions small, the gap and mesh constants small, then \(H_0\) large for entropy \(O(n\log H_0/H_0)+O_{H_0}(1)\).
Choose \(c_0\) below the last covariance threshold and the residual tolerance.
Only the size needed for row approximation and the comparison in (3) at fixed cap depends on \(L\).
This proves (5).

<a id="normalize"></a>
## Normalizing the two bottom vectors separately

We can choose both new sites good and satisfying, off \(o(n)\) old sites in each active color,
\[
             n\mathbb E|\bar w_{aji}-\sigma_j w_{aji}|^2=o(1)
\]
uniformly in the rescaled fresh entries by (3) and the two Markov bounds over pairs and rows.
Use the deterministic selection above, imposing the following additional tests for each small rational \(a>0\).
Use (1) of [joint spread](Yin_C_F0404_v1.md#statement) at exponent \(a\) and a sufficiently small \(\theta>0\), and impose the common exceptional set inequality of [the input estimates](Yin_C_F0399_v1.md#proof) at this fraction.
As in the proof of (7) in [the source estimate](Yin_C_F0404_v1.md#forcing) with no sources, for every unit \(y\) with \(\|M_0 y\|\le e^{-2an}\),
\[
           \|\pi_{F^c}y\|\ge e^{-an/3},
 \qquad F=S_\theta\cup H,\quad
             |H|=\lfloor\lfloor\theta n\rfloor/2\rfloor,\quad
             H\cap S_\theta=\varnothing .                              \tag{6}
\]
The same holds for \(M_0^*\) with the same \(S_\theta\).
We also impose the exclusion in (5) at the fixed cap determined below.
All extra failures have arbitrarily small limsup cost as required.
In imposing these tests freeze the old inputs as well as the old matrix.

Choose \(a\) below one third of the old gap exponent.
Among these sets \(F\) minimize
\[
                          r_1^2 r_2^2,\qquad
       r_1=\|\pi_{F^c}Y\|,\qquad r_2=\|\pi_{F^c} W\| .
\]
Both norms obey (6).
Set \(u=(Y/r_1,\bar W/r_2)\), so that \(\|\mathcal M u\|\le\sqrt2 e^{-2an+an/3}\).
The [erasure argument](Yin_C_F0404_v1.md#choice) applied to the stacked inputs \(B_jY_i/r_1,B_j^* W_i/r_2\) gives some \(l\in H\) with
\(\|u_l\|^2\le C/|H|\).
Indeed the exterior squared norms of the stacked inputs and their summed images on \(F^c\) are bounded by using the two normalized masses and the two residuals.
The joint kernel bounds control each vector by its stacks.
Swapping \(l\) with any \(i\notin F\) gives
\[
        1\le\prod_{\pm}(1+\|u_l^\pm\|^2-\|u_i^\pm\|^2)
                   \le\exp(\|u_l\|^2-\|u_i\|^2)
\]
by minimality and (6).
This is the fixed cap \(L=C'/\sqrt\theta\) for (5).
Since \(\theta\) is small enough, (5) now forces the full covariance off \(F\) to be bounded below by \(c_0 I_{2q}\).

In the paired probe of (2) of [the pair estimate](Yin_C_F0407_v1.md#statement), rescale the first half by \(1/r_2\) and the second by \(1/r_1\).
On \(F^c\) these columns have norm at most \(C_L/\sqrt n\).
Their weighted directions satisfy \(\mathbb E|\bar\theta-\sigma_j\theta|^2=o(1)\) uniformly outside the \(o(n)\) exceptions, by the bound on fresh entries, taking differences and dividing by the retained second moment \((2+o(1))/n\).
Up to the unit scalar \(\theta\), the columns therefore agree in mean square to \(o(1/n)\) there with
\[
                           \binom{\sigma_j B_j^{\mathsf T}u_i^-}
                                 {B_j u_i^+}.
\]
Keeping only the good positions outside \(F\), the second moment matrix of a normalized probe with the indicator of this restriction is bounded below by \(c_1 I_{2q}/n\).
Indeed use the covariance lower bound, sum over the active colors using both joint kernel margins, and remove the \(o(n)\) exceptions at cost \(o(1)\) in the covariance sum by the cap.
Consequently for every unit test vector a probe has pairing at least \(c_2/\sqrt n\) in modulus on this set with probability bounded below positively.
Take \(2q\) probes successively using unit directions perpendicular to earlier choices.
The normalized columns have least singular value at least \(c_3/\sqrt n\) with probability bounded below, by the product of distances and their upper norm bounds.
Their first \(q+1\) columns retain the lower bound, so the original columns give at least \(c_3 e^{-an/3}/\sqrt n\) by (6).
Taking \(a\) small contradicts (3) of the pair estimate.

<a id="exact"></a>
## The two exact transpose forms

Assume (2).
Inequivalent tuples have just been handled.
Otherwise take an invertible \(S\) with \(S B_j=\sigma_j B_j^{\mathsf T}S\).
Its transpose is another intertwiner.
Any two differ by a scalar, since an endomorphism commuting with an irreducible complex tuple has an invariant nonzero eigenspace and thus is scalar.
So \(S^{\mathsf T}=\lambda S\) with \(\lambda=\pm1\), the two [signed transpose forms](Yin_C_F0385_v14.md#forms) for a monic pencil.
Choose it of Hilbert--Schmidt norm one.
These choices can be made Borel by normalizing the first nonzero projection of a standard basis vector onto the kernel of the intertwiner equations.
Exhaust further to keep \(\|S^{-1}\|\) bounded and the sign fixed.

Left multiply every site by \(S\), writing \(M'_0\) for the transformed principal matrix.
It satisfies \((M'_0)^{\mathsf T}=\lambda M'_0\), and the same holds for the full matrix by (2).
All singular values change by factors bounded above and below, so a single old exceptional singular value persists with the same exponential gap up to a decrease of its exponent.
When \(\lambda=-1\), the size \(q\) is even because \(S\) is invertible and skew.
A complex skew matrix of even size has paired singular values including zeros.
This is the classical pairing in [Youla, p. 694, equations (2)–(3)](../audits/literature/You61/Yin_U001.md#skew-congruence).
For instance, for such a matrix \(A\) the antilinear map \(v\mapsto\overline{Av}\) squares to \(-A^*A\).
It preserves each positive eigenspace of \(A^*A\), where its square is a negative scalar.
In a complex basis its square there has determinant of the form \(|\det T|^2>0\), so each such eigenspace has even dimension.
The remaining dimension is even as well.
Thus \(k=1\) is impossible.

Suppose \(\lambda=1\).
Apply the [paired-site proof](Yin_C_F0407_v1.md#experiment) with the transformed coefficients \(S B_j\).
Its two kernel margins remain positive.
The spread hypotheses transfer from \(M_0\) to \(M'_0\), using the original tests at half the requested exponent to absorb constants.
For the adjoint use the image of the tested frame under \(S^*\) at every site and then its polar isometry.
The Gram square root and its inverse have bounded norms, and the tested linear functionals change by invertible maps with uniformly bounded norms and inverses.
This proves the transfer, also with the allowed finite source sets.
No monic drift is required by that proof.

At the old gap index one, a symmetric \(M'_0\) has a right bottom vector \(Y'\) and a left one \(W'\) that is a unit scalar multiple of \(\bar Y'\), using conjugation of the two singular equations and simplicity of the gap direction.
If the value is zero choose \(W'=\bar Y'\).
Its complementary inverse \(G'\) is symmetric.
For example, for a singular decomposition \(A=U\Sigma V^*\), the transpose has decomposition \(\bar V\Sigma U^{\mathsf T}\), so the cut inverse commutes with transposition at a strict gap.
Every actual probe has \(C(u)=R(u)^{\mathsf T}\), since \(\bar\theta=\sigma_j\theta\) and \((S B_j)^{\mathsf T}=\sigma_j S B_j\).
Thus the observations and ordered products in (6) of [the pair argument](Yin_C_F0407_v1.md#witnesses) satisfy
\[
                Q_a=\omega P_a^{\mathsf T},\qquad
                K_{ba}(v,u)=K_{ab}(u,v)^{\mathsf T}
\]
with one common unit scalar \(\omega\) for the two sites.
These identities survive the [field construction](Yin_C_F0407_v1.md#field), adjoining the unit scalar and its inverse before taking the diagonal subsequence.
Both projections in each separate span remain onto.
But at \(k=1\), (8) there with \(t=1\) forces (10) of [the rank argument](Yin_C_F0407_v1.md#rank) with \(x=y=1\).
Hence (11) there has \(C_a=C_b=\omega I\), requiring
\(U_{ba}=-U_{ab}^{\mathsf T}\) for every joint return.
The true plus sign and surjectivity exclude this over a field of characteristic zero.
This proves the claim in the last case.

<a id="limits"></a>
## From the blocks to the laws

The exclusions show \(\log^-s_1(\widehat M)/N\to0\) in joint probability on each specified compact set.
By (1), the entire initial logarithmic list in each block now has negligible normalized loss.
Apply the [output and expectation argument](Yin_C_F0406_v1.md#limits), including the triangular path comparison, the disk bound outside the compact sets and the integer selection for the regularizations.
All its uses of the earlier covariance condition were to obtain precisely this negligible block loss or the resulting R1 convergence at a fixed regularization.
The remaining moment hypotheses are unchanged.

## Current assessment

[Selected decision](#decision-axis-reviewed)

## Assessment history

### Decision axis-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:16 |
| status | open |
| reason | A single old exceptional direction would force a relation between the two ordered returns. Joint rectangular estimates or the exact transpose identities rule it out in the stated regimes. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One value](#statement) | General block reduction in probability and the level test for the output. |
| statement | [Three conditions](#classes) | A single active color, exact axes, approximate axes under inequivalence, and convergence modes. |
| argument | [Pairs](#pair) | Full proof from conditioning and selection through the operator consequences. |
| support | [One color](#one-color) | An additional independent probe with a lower bound transverse to the previous span. |
| support | [Joint rectangular estimate](#joint) | Expansion, old projections and real comparisons with only average control of the transpose error. |
| support | [Normalization](#normalize) | Simultaneous erasure with two masses and the contradiction to the probe test. |
| support | [Exact forms](#exact) | Bounded left transformation, parity and incompatibility of the two return signs. |
| support | [Consequences](#limits) | Application of the block criterion and transfer of expectation and regularization statements. |
| dependency | [R1 blocks](Yin_C_F0406_v1.md#statement) | Model, preceding block bound and constant-list criterion. |
| dependency | [Earlier sufficient condition](Yin_C_F0406_v1.md#star) | Row hypothesis, potential norms, mean tests and regularization schedules. |
| dependency | [Prefix estimates](Yin_C_F0406_v1.md#prefix) | Diagonal selection, compression loss and square integral. |
| dependency | [Selection](Yin_C_F0406_v1.md#selection) | Choosing good sites and deterministic principal data with countably many joint tests. |
| dependency | [Output transfer](Yin_C_F0406_v1.md#limits) | R1 path and probability comparisons, moment bounds and slow integer scales. |
| dependency | [Disk estimate](Yin_C_F0394_v4.md#compression) | Composition flags, measurable exhaustion and total squared integral after normalization. |
| dependency | [Common input bounds](Yin_C_F0399_v1.md#proof) | Exceptional sets, clipping and high singular counts. |
| dependency | [Rectangular comparison](Yin_C_F0399_v1.md#flat) | Net planes, drift estimate and old rank budget. |
| dependency | [Cross rows](Yin_C_F0399_v1.md#cross) | Real Gaussian comparison and order of constants. |
| dependency | [Joint spread](Yin_C_F0404_v1.md#statement) | Deterministic tests for both old pencils under the compressed lower bound. |
| dependency | [Amplification](Yin_C_F0404_v1.md#flat) | Modification of the rectangular proof and row erasure. |
| dependency | [Mass after erasure](Yin_C_F0404_v1.md#forcing) | Empty source case of the retained mass estimate on both sides. |
| dependency | [Site cap](Yin_C_F0404_v1.md#choice) | Stacked input test and swap comparison. |
| dependency | [Old gap](Yin_C_F0405_v1.md#statement) | Singular gap and deterministic joint spread interface. |
| dependency | [Directions](Yin_C_F0405_v1.md#signs) | Retained second moments and weighted directions. |
| dependency | [Pair restoration](Yin_C_F0407_v1.md#statement) | Second singular value, zero old exceptions and necessary condition at one exception. |
| dependency | [Pair experiment](Yin_C_F0407_v1.md#experiment) | Use with the left transformed system and a fixed positive conditional failure probability. |
| dependency | [Witnesses](Yin_C_F0407_v1.md#witnesses) | Separate bases, observation conventions and ordered returns. |
| dependency | [Field](Yin_C_F0407_v1.md#field) | Preservation of signed identities and separate surjectivity after restrictions. |
| dependency | [Polarization](Yin_C_F0407_v1.md#polarization) | Forced determinant identity on a single matched pair. |
| dependency | [Rank test](Yin_C_F0407_v1.md#rank) | Two graph maps, inverse order and forced minus sign. |
| dependency | [Transpose forms](Yin_C_F0385_v14.md#forms) | Exact transpose classification specialized to monic blocks. |
| support | [Skew pairing](../audits/literature/You61/Yin_U001.md#skew-congruence) | Attribution to Youla, p. 694, equations (2)–(3), with a direct argument here for the required multiplicities. |

### Decision axis-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:23 |
| status | proved |
| reason | Independent review verifies the reduction to one singular value, the different uses of exact and approximate transpose relations and the rank test from a single nonzero color. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One value](#statement) | General block reduction in probability and the level test for the output. |
| statement | [Three conditions](#classes) | A single active color, exact axes, approximate axes under inequivalence, and convergence modes. |
| argument | [Pairs](#pair) | Full proof from conditioning and selection through the operator consequences. |
| support | [One color](#one-color) | An additional independent probe with a lower bound transverse to the previous span. |
| support | [Joint rectangular estimate](#joint) | Expansion, old projections and real comparisons with only average control of the transpose error. |
| support | [Normalization](#normalize) | Simultaneous erasure with two masses and the contradiction to the probe test. |
| support | [Exact forms](#exact) | Bounded left transformation, parity and incompatibility of the two return signs. |
| support | [Consequences](#limits) | Application of the block criterion and transfer of expectation and regularization statements. |
| dependency | [R1 blocks](Yin_C_F0406_v1.md#statement) | Model, preceding block bound and constant-list criterion. |
| dependency | [Earlier sufficient condition](Yin_C_F0406_v1.md#star) | Row hypothesis, potential norms, mean tests and regularization schedules. |
| dependency | [Prefix estimates](Yin_C_F0406_v1.md#prefix) | Diagonal selection, compression loss and square integral. |
| dependency | [Selection](Yin_C_F0406_v1.md#selection) | Choosing good sites and deterministic principal data with countably many joint tests. |
| dependency | [Output transfer](Yin_C_F0406_v1.md#limits) | R1 path and probability comparisons, moment bounds and slow integer scales. |
| dependency | [Disk estimate](Yin_C_F0394_v4.md#compression) | Composition flags, measurable exhaustion and total squared integral after normalization. |
| dependency | [Common input bounds](Yin_C_F0399_v1.md#proof) | Exceptional sets, clipping and high singular counts. |
| dependency | [Rectangular comparison](Yin_C_F0399_v1.md#flat) | Net planes, drift estimate and old rank budget. |
| dependency | [Cross rows](Yin_C_F0399_v1.md#cross) | Real Gaussian comparison and order of constants. |
| dependency | [Joint spread](Yin_C_F0404_v1.md#statement) | Deterministic tests for both old pencils under the compressed lower bound. |
| dependency | [Amplification](Yin_C_F0404_v1.md#flat) | Modification of the rectangular proof and row erasure. |
| dependency | [Mass after erasure](Yin_C_F0404_v1.md#forcing) | Empty source case of the retained mass estimate on both sides. |
| dependency | [Site cap](Yin_C_F0404_v1.md#choice) | Stacked input test and swap comparison. |
| dependency | [Old gap](Yin_C_F0405_v1.md#statement) | Singular gap and deterministic joint spread interface. |
| dependency | [Directions](Yin_C_F0405_v1.md#signs) | Retained second moments and weighted directions. |
| dependency | [Pair restoration](Yin_C_F0407_v1.md#statement) | Second singular value, zero old exceptions and necessary condition at one exception. |
| dependency | [Pair experiment](Yin_C_F0407_v1.md#experiment) | Use with the left transformed system and a fixed positive conditional failure probability. |
| dependency | [Witnesses](Yin_C_F0407_v1.md#witnesses) | Separate bases, observation conventions and ordered returns. |
| dependency | [Field](Yin_C_F0407_v1.md#field) | Preservation of signed identities and separate surjectivity after restrictions. |
| dependency | [Polarization](Yin_C_F0407_v1.md#polarization) | Forced determinant identity on a single matched pair. |
| dependency | [Rank test](Yin_C_F0407_v1.md#rank) | Two graph maps, inverse order and forced minus sign. |
| dependency | [Transpose forms](Yin_C_F0385_v14.md#forms) | Exact transpose classification specialized to monic blocks. |
| support | [Skew pairing](../audits/literature/You61/Yin_U001.md#skew-congruence) | Attribution to Youla, p. 694, equations (2)–(3), with a direct argument here for the required multiplicities. |
| review | [Independent review](../audits/reviews/Yin_R_F0410_v2.md#finding) | Entire probability proof and consequences, including old arrays, projections, Gaussian comparison, skew pairing and deterministic regularization scales. |
