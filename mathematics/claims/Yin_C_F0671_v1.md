---
author: Yin
---

# Separating unequal directions on nearly signed strict factors

The [simultaneous prescription](Yin_C_F0631_v1.md#statement) for a strict numerator uses a fixed positive distance between the off-diagonal laws and the compatible signs.
Here we allow that distance to tend to zero.
An exponentially small observation on the two lists forces an approximate transpose identity for the **sampled numerator on all sites** at the same scale up to a subexponential factor.
The auxiliary columns can have arbitrary size.
The defect in this identity gives a denominator in the estimate for prescribing two different targets.
It can be arbitrarily small and positive.

<a id="statement"></a>
## The sample test

Use the [arrays, strict numerator, physical pencil and two source equations](Yin_C_F0631_v1.md#statement), except for the phase hypothesis.
In particular \(M_z\) has order \(p\), is generically strictly expanding with active noise and is inequivalent over \(\mathbb C(z)\) to a constant tuple.
The auxiliary denominator \(Q\) need only satisfy the stated free injectivity hypothesis.
Use [the independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and arbitrary coupling over the sizes, allowing a deterministic subsequence.
Keep the active noises of the numerator, indexed by \(1\le j\le g\).
In this realization every inactive letter also has zero coefficient in the physical pencil.

Fix [compatible signs](Yin_C_F0561_v1.md#statement) \(\sigma_j\) with common transpose sign \(\tau\).
Write \(K_j=S(z)M_j(z)\) for \(0\le j\le g\) with
\[
          K_0^{\mathsf T}=\tau K_0,\qquad
          K_j^{\mathsf T}=\tau\sigma_j K_j \quad(j>0).
\]
One can choose \(S\) rational by the linear equations and [uniqueness up to a scalar](Yin_C_F0424_v1.md#pairs).
Work on compact regular sets with the finite exclusions in the prescription and [below](#channel).
Assume the minimum in [the phase distance](Yin_C_F0561_v1.md#statement) for these signs tends to zero.
Choose deterministic minimizing phases \(\lambda_i\) and conjugate the arrays by a diagonal unitary with squares \(\bar\lambda_i\).
For the resulting arrays \(W^\circledast\) this gives
\[
          \sum_{j=1}^g\mathbb E
             \|(W^\circledast_j)^\circ-
                      \sigma_j((W^\circledast_j)^\circ)^{\mathsf T}\|_{\rm HS}^2=o(n),
\]
where the circle removes the diagonal.
Indeed the sum equals twice \(n\) times the minimum.
Make the additional [deterministic site gauge](Yin_C_F0584_v1.md#phase) using any one fixed active color of \(W^\circledast\) and its sign.
Write \(\widehat W\) for the resulting arrays and
\[
                  \widehat M=I_n\otimes K_0+\sum_{j>0}\widehat W_j\otimes K_j .
\]
Neither gauge uses the sample.
The original source equations and targets are unchanged throughout this statement.

For \(0<\alpha<1\) put \(r=\lfloor\alpha n\rfloor\) and define
\[
\begin{split}
  \mathcal G(z)&=\{G\in M_p(\mathbb C):\ \|G-I_p\|\le 1/2,\quad
                               GK_j=K_jG^{\mathsf T}\ (j>0)\},\\
  \mathcal D_z(G)&=G\widehat M-\tau(G\widehat M)^{\mathsf T},\\
  d_{n,\alpha}(z)&=\min\left(1,\ \min_{G\in\mathcal G(z)}
                              s_{r+1}^{\downarrow}(\mathcal D_z(G))\right).
\end{split}                                                     \tag{1}
\]
Channel maps are repeated on all sites.
This tests the full sample, without dropping the diagonal or the omitted sites.
Allowing \(G\) accounts for a possible change in the drift.
In fact
\[
   \mathcal D_z(G)G^{-\mathsf T}
    =I_n\otimes(GK_0G^{-\mathsf T}-K_0)
                   +\sum_{j>0}(\widehat W_j-\sigma_j\widehat W_j^{\mathsf T})
                                                   \otimes K_j .       \tag{2}
\]
The two norms of \(G,G^{-1}\) are at most two.

Write \(h=(\log n)^3\).
The following assertions hold for every fixed \(\alpha\).

* For the [joint scalar observation](Yin_C_F0631_v1.md#row) use its polynomial list of phase sequences \(p_i\), with the same permitted use of independent data or the records at one site.
  There is a fixed \(\beta>0\) such that almost surely eventually, uniformly on the regular compact set in all those tests, the following implication holds.
  Normalize the two rows to \(\max(\|\rho|_{\mathcal P_+}\|,\|\rho'|_{\mathcal P_-}\|)=1\) on the [stacked target spaces](Yin_C_F0631_v1.md#notation).
  For every \(0<\theta\le e^{-4096h}\),
  \[
    \#\{i\in O:|\rho x_i^+ +p_i\rho' x_i^-|\ge\theta\}<\beta n
                 \quad\Longrightarrow\quad
                         d_{n,\alpha}(z)\le \theta e^{2048h}.           \tag{3}
  \]
  The fraction can be fixed before the choice of the additional one-site laws as there.
* Almost surely eventually, wherever \(d_{n,\alpha}(z)>0\), the two prescriptions on the same complex axes hold with right inverse norm at most
  \[
                             e^{2^{20}h}/d_{n,\alpha}(z).               \tag{4}
  \]
  This uses the same fixed widths, homogeneous constraints, deletions, site loss, [additional rows and support menus](Yin_C_F0631_v1.md#changes) and [Gaussian sources](Yin_C_F0631_v1.md#gaussian).
  For each fixed assignment the conditional interpolation estimate for the relaxed witnesses on the common input tests still permits any prescribed fixed exponential rate.
  One conditions only on the old data in that estimate.
  No uniformity over arbitrarily postselected assignments is used.

In particular a lower bound \(e^{-o(n)}\) in (1) suffices for independent prescriptions at cost \(e^{o(n)}\).
We give a [consequence in probability](#limit) and [tests on the entry laws](#laws).
These statements give no bound for independent targets at \(d_{n,\alpha}=0\).
The [symmetric example](Yin_C_F0631_v1.md#example) already rules out such a general assertion.

<a id="argument"></a>
<a id="transport"></a>
## Keeping the size of the observation through the two transfers

Consider a sequence violating (3) with the observed fractions tending to zero.
We use the [selection convention for a deterministic positive fraction](Yin_C_F0631_v1.md#graph), imposing growing finite lists of the almost-sure eventual tests at fixed rational tolerances.
If there were no such \(\beta\), each smaller proposed fraction would allow violations infinitely often with positive probability, hence a choice of increasing sizes meeting the required tests.
All the additional tests below are uniform eventual tests of this kind.
For measurability use the [real quantifier elimination convention](Yin_C_F0583_v1.md#convention), enlarging regular compact sets inside regular semialgebraic patches if necessary.
The minimum in (1) is over a nonempty compact set and can be tested by the same quantifiers.

Exchange the orientations if necessary to put the normalized restriction on the first side.
The one-sided estimate handles a zero second row.
Use the [restricted tuple](Yin_C_F0631_v1.md#notation) \(P\) of the first side, its restricted row \(s\) of norm bounded above and below, the [normalized quotient](Yin_C_F0631_v1.md#balanced) \(V,t\) of the second, and the [localized source bound (3)](Yin_C_F0631_v1.md#observability) there.
The coefficient matrices and the substitution and inverse in the normalization are uniformly bounded, including for the quotient selected by an unbounded row.
Write \(W^+=W,W^-=\bar W\), interchanging the symbols on an exchanged sequence.

For a positive \(u\) write \(L\equiv_u L'\) if the difference has rank \(o(n)\) up to operator norm error \(u n^{O(1)}\).
We only use this notation for \(u\) smaller than every inverse polynomial.
Use [tightness in singular values](Yin_C_F0631_v1.md#notation), so the upper singular counts divided by \(n\) tend uniformly to zero as the cutoff grows.
Products of a fixed number of tight matrices preserve this precision, since cutting each at norm \(n\) costs rank \(o(n)\).
The notation also applies to the uniform versions, by testing one fixed positive rank fraction at a time.

Put \(u_0=\theta e^{1024h}\) and \(u=\theta e^{1032h}\).
The [transfer of sources](Yin_C_F0631_v1.md#transport) and [transfer of inputs](Yin_C_F0631_v1.md#inputs) give tight site-diagonal maps \(R,D\) satisfying
\[
              V(W^-) R\equiv_u D P(W^+),\qquad
                        s\equiv_u\mathsf p\,tR,\qquad
                     \mathsf p=\operatorname{diag}(p_i).               \tag{5}
\]
Here \(s,t\) act at every site.
We specify the precision changes in these two arguments.

1. In (6) of the transfer of sources test a positive fraction of singular values above \(u_0\).
   The unchanged choice of \(J_1\) and the maximum-volume rows give an inverse costing \(n^{O(1)}/u_0\) in the source parameters.
   The observed error is at most \(\sqrt n\theta\), so the exact correction costs \(n^{O(1)}e^{-1024h}\) after the inverse repair.
   The projected errors are in the same derivative directions and have coefficients below \(e^{-512h}\).
   The [fixed precision calculation](Yin_C_F0631_v1.md#precision) with fresh derivative exponent \(32h\) applies, including the adaptive tables and the old variable count.
   This argument only uses the witness for existence of the small correction, so it need never fit an inverse minor at the scale \(\theta\).
   The estimate holds simultaneously for all the thresholds in (3).
   Projection off the observed second range, inversion above \(1/n\), the [subset comparison and disjoint pivot](Yin_C_F0583_v1.md#transfer) and the Schur lifts cost only polynomial factors modulo rank \(o(n)\).
   This gives both equations (8) of the input transfer at precision \(\equiv_{u_0}\).
2. In (9) there take the filter \((F^*F+u_0 I)^{-1}F^*\).
   On singular values at least \(1/n\) it costs at most \(n\) and its product with \(F\) misses identity by at most \(n^2u_0\).
   The other directions cost rank \(o(n)\) by the localized source bound and the lift formula.
   Thus the full filter works at precision \(\equiv_{u_0}\), even when its unrestricted norm is very large.
   Replacing the complementary repairs by Moore–Penrose inverses still changes the expression by rank \(o(n)\).
   The filter is rational with one additional real parameter \(u_0\) and polynomial degree on the same rank strata.
3. If a disjoint cut has a positive fraction above \(u\), the three-set selection and projection in (10) there retain a positive fraction above a constant times \(u\).
   The observed component is \(\equiv_{u_0}0\).
   By the joint lower margin of \(t\) and the noises, some output channel of the noise stack has a positive fraction above \(u e^{-2h}\).
   Otherwise stack the rank approximations for all the channels and the observation to contradict the retained lower bound.
   Apply the [independent rectangle estimate (13)](Yin_C_F0583_v1.md#random) with loss \(e^h\) and the rational families of (10).
   Its two bounded products use a mesh \(e^{-2h}\) with \(e^{O(n)}\) representatives even with \(u_0\) free.
   The successful row volumes cannot have a positive fraction of singular values below \(2e^{-h}\) on the polynomial norm test, since the volume upper bound would be \(\exp(-cnh+O(n\log n))\).
   The row failure probabilities \(2^n o(1)^{c'n}\) absorb all set and chart choices.
   This forces a positive fraction above \(u e^{-3h}\) in (10), contradicting \(\equiv_{u_0}0\).
   The [diagonal replacement and assembly](Yin_C_F0583_v1.md#diagonal) now give (5).

In particular neither the filter nor the disjoint cuts have taken a fixed power of \(\theta\) smaller than one.
The extra Gaussian columns and the removal of one incident phase site have the same sublinear rank costs as in the two transfers.

<a id="validation"></a>
## A rectangular test with arbitrary site weights

We spell out a uniform form of the [validation of the site equations](Yin_C_F0584_v1.md#validation).
Use \(X=W^\circledast\) or \(\bar W^\circledast\).
Let \(a_{il,j}\) be the [weighted direction medians](Yin_C_F0584_v1.md#switch) of \(\sigma_j\overline\Delta/\Delta\) for the corresponding independent differences.
Use conjugate phases on reversed edges.
They are \(1+o(1)\) off \(o(n^2)\) pairs for each color by the choice of the first gauge.
For arbitrary complex site weights \(v_{lj},u_{ij}\), consider the off-diagonal entries
\[
                 Z_{il}=\sum_j
                 \big(\sigma_j\overline{X_{j,il}}v_{lj}
                                      - X_{j,il}u_{ij}\big).
\]
On simultaneous almost-sure eventual tests, for every positive scale \(b\) as in the precision convention above, the implication
\[
                 Z\equiv_b0\quad\Longrightarrow\quad
                 u_{ij}=a_{il,j}v_{lj}+O(b n^{O(1)})
                     \quad\text{off }o(n^2)\text{ ordered pairs}       \tag{6}
\]
holds independently of the diagonal entries of \(Z\).
More precisely, it suffices to have the rank and norm bound on every disjoint rectangle.
The exponent lost in (6) beyond that bound can be fixed independently of the tested rank and pair fractions.
No independence between the weights and \(X\) is assumed.

Here are the details of this use of validation.
For a fixed pair allowance partition the sites into sufficiently many fixed nearly equal cells to neglect the squares of the cells.
Test one pair \(I,J\) of distinct cells and denote the norm tolerance by \(b_0>0\).
For every desired positive pair allowance on it there is a sufficiently small fixed \(\beta_0>0\) such that a rank loss \(\beta_0 n\) at \(b_0\) on the validation and training rectangles permits error \(C n^7 b_0\) on the remaining pairs.
To see this take the tolerance in [the finite-parameter test (7)](Yin_C_F0584_v1.md#switch) below half that allowance and fix its rank fraction.
Then take the exceptional site fraction in [the rectangular estimate (5)](Yin_C_F0584_v1.md#rectangle) small enough for all the finitely many substitutions below, both for the rank fraction and for the pair allowance.
Take \(k=\lfloor\kappa n\rfloor\) training sites \(L\) outside \(I\cup J\) with sufficiently small fixed \(\kappa\) for that estimate.
Finally require \((g+1)\beta_0 n<k/2\) and reserve room for \(\beta_0\) in the validation rank fraction.

Suppose the asserted uniform implication fails with probability at least \(n^{-5}\) infinitely often on the common leakage and polynomial norm tests of that argument.
Use \(2g+1\) conditionally independent members differing on \(I,J\) and its reflection only.
All can fail with probability at least \(n^{-5(2g+1)}\) by Jensen's inequality.
Select the violating weights and threshold in each member using that member alone and divide its weights by its own \(b_0\).
On \(L,J\) the reflected terms of any \(g+1\) members together have rows in the span of the \(gk\) common unreflected rows, up to rank \((g+1)\beta_0 n\) and norm \(\sqrt{g+1}\).
Thus (5) of that rectangular estimate eliminates one list of column weights in terms of the other \(g\) with bounded coefficients and bounded errors off the designated exceptional sites, by division by the largest coefficient.
Iterate to leave \(g\) lists.
On the transpose of \(I,L\) the same reasoning eliminates the row weights down to \(g\) lists.
Some member is outside both final lists.
Its two fitted families are linear combinations of other members' lists off the exceptional sites, up to bounded errors.
For each possible such member the other lists are specified independently of its validation rectangle given the shared data.
On this rectangle the errors cost \(C n^3\) in norm by the common input test and the exceptional sites cost only their row or column counts in rank.
Test (7) of the finite-parameter argument now costs \(100n^4\) times this norm tolerance and yields the claimed bound after undoing the division.
The exponentially small training and conditional validation failures, tested before imposing the joint failures, cannot absorb their inverse polynomial probability.
This proves the assertion simultaneously in the original weights and \(b_0\).
Take countably many decreasing fixed allowances and absorb the constants for each allowance into one extra factor \(n\) at sufficiently large sizes.
This gives (6) and applies entrywise to any fixed channel sizes, including rectangular maps and variable coefficients.

<a id="layers"></a>
## Removing the constant factors at the same precision

Order the three physical groups in [the one-sided pencil](Yin_C_F0626_v1.md#statement) so the coefficients are block upper triangular, with the nonconstant strict block between two constant groups.
For the transpose use the reverse order.
The extra direct summands are constant.
Use a strict flag in each constant group, keeping all copies of the middle block together.
In this order the two tuples of (5) have the following forms in uniformly bounded coordinates with uniformly bounded inverses.

* \(P\) has strict constant layers followed by a direct sum of copies of the first middle type, with nothing after it.
  Its noise images span the full output and every simple quotient is the first middle type.
* \(V\) has strict constant layers, then a direct sum of copies of the opposite middle type, then strict constant layers.
  Each group, including the middle one, can be empty.

Here the first and opposite middle types are respectively \(M_z,M_z^{\mathsf T}\), interchanged if the orientations were exchanged.
The absence of later layers in \(P\) follows from the [generating range in (3)](Yin_C_F0626_v1.md#algebra).
That range is supported in the initial constant group and the middle, and it projects onto the middle in the selected action slots.
Every normalized generator preserves these groups together.
The two further properties of \(P\) are the [noise span and quotient properties](Yin_C_F0631_v1.md#notation).
They also hold at the limiting regular level, using the original continuous coordinates of \(P\).

We justify the assertion on bounded coordinates, particularly for \(V\).
In taking a restriction intersect the input and output flags with the restricting pair.
In taking the quotient \(V\) project them by the two full row rank maps of its row pair.
These operations preserve equal dimensions at each step.
Indeed the common substitution after amplification carries each input flag space bijectively to its output, and intertwines the two quotient maps with the induced substitution.
Thus each resulting diagonal tuple is a restriction or quotient of the original diagonal tuple by an equal pair.
For strict layers this leaves zero or an equivalent layer.
For a sum of copies of the same strict layer, use the [amplified matrix units](Yin_C_F0623_v1.md#active).
The normalized algebra on this layer consists of all matrices on the amplified simple coordinates repeated on the copies.
Its invariant spaces are the simple coordinates tensored with a subspace of the copy space, by applying the individual matrix units.
Thus the new diagonal tuple is again a direct sum of copies up to equivalence.

First use orthonormal coordinates adapted to the two resulting flags.
The diagonal coefficients are bounded, as are their amplified substitutions and inverses, by triangularity and the bounds before the flag changes.
For a surviving layer choose expressions for the matrix units of its original amplified simple type as linear combinations of fixed words in the normalized generators.
The coefficients are bounded on the regular compact set by choosing a word basis and excluding the finite rank drops.
Consequently their images on this new diagonal layer are bounded, regardless of the initial equivalence.
For the image units \(E'_{ab}\), take an orthonormal basis of \(\operatorname{ran} E'_{11}\) and transport it by \(E'_{a1}\).
The resulting basis has bounded changes both ways since applying \(E'_{1a}\) recovers its \(a\)-th group of coordinates.
This realizes a bounded input equivalence of the normalized representations.
It respects the auxiliary matrix units \(I\otimes E_{kl}\), so it is an amplification of a channel equivalence.
The corresponding output equivalence obtained by multiplying by the new substitution on the left and the original inverse substitution on the right is bounded with bounded inverse too.
It intertwines all the corresponding coefficient maps tensored with \(E_{kl}\).
It therefore respects the same auxiliary matrix units, by testing on the coefficient images which span the full output.
This proves the assertion without bounding the quotient maps from the full second tuple.
Use the direct sum of these changes along the diagonal, leaving all off-diagonal coefficients bounded.

Conjugate the two physical arrays in (5) by the first deterministic gauge and its conjugate in the respective orientations.
This multiplies the site maps on their two sides by unit phases and preserves their norms.
For a block equation put \(X=W^\circledast\) or \(\bar W^\circledast\) according to the first side.
Suppose
\[
        A(\bar X)R'\equiv_b D' B(X),                                  \tag{7}
\]
where \(R',D'\) are site diagonal, \(A\) is strict, and \(B\) is either the whole \(P\) or a strict layer.
We use this equation only when the coefficients have limits after taking a subsequence and the indicated properties persist.
In particular \(B\) has an invertible substitution.
Write \(A^\sigma=(A_0,\sigma_1 A_1,\ldots,\sigma_g A_g)\).
If \(A^\sigma\) in the limit is inequivalent to every simple quotient of the limiting \(B\), then
\[
                         R'\equiv_b0,\qquad D'\equiv_b0.               \tag{8}
\]

To prove this, apply (6) to (7) to get
\[
             D'_i B_j=a_{il,j}\sigma_j A_jR'_l+O(b n^C)
                              \quad(j>0)
\]
on all but \(o(n^2)\) ordered pairs.
Drop \(o(n)\) sites to leave every site with all but \(o(n)\) neighbors passing in both orders, with \(a_{il,j}=1+o(1)\) there.
If \(A\) is noiseless then \(B\) has full noise image span, since two strict noiseless tuples would both be equivalent to a scalar nonzero drift.
This gives \(D'_i=O(b n^C)\) on these sites, and the invertible drift of \(A\) in (7) gives (8).
If \(B\) is noiseless, the joint noise kernel of \(A\) is zero so the same reasoning starts with \(R'_l\).

In the remaining case use the [strict noise margins](Yin_C_F0424_v1.md#pairs) for the vertical stack of \(A\) and the horizontal stack of \(B\), using the full noise span when \(B=P\).
Increase \(C\) to dominate the error exponent in (7) too.
Unless (8) holds we can pass to a subsequence with the maximum of the retained block norms at least \(b n^{C+1}\).
Divide the two lists by that maximum and remove the other sites at rank cost \(o(n)\).
All retained \(D'_i\) now agree up to \(o(1)\), by testing two of them at a common neighbor and using the horizontal margin.
All retained \(R'_l\) agree up to \(o(1)\) by the vertical margin.
Pass to a further subsequence where these common values tend to \(D_*,R_*\).
The maximum of their norms is one and \(\sigma_j A_jR_*=D_*B_j\) for the limiting coefficients with \(j>0\).
Also \(A_0R_*=D_*B_0\).
Indeed the input singular laws are tight and \(X_j-\sigma_j\bar X_j\) tends to zero in singular measure almost surely by [the singular count argument](Yin_C_F0559_v1.md#shifts) and (D-trunc).
Thus replacing the two lists by the constant limits in (7) after normalization leaves only the repeated drift discrepancy modulo a term tending to zero in singular measure.
Each singular value of the discrepancy occurs \(n\) times.
This proves the drift equation.

The kernel of \(R_*\) maps under \(B\) into the kernel of \(D_*\), so nonshrinkage gives \(\operatorname{rank}D_*\le\operatorname{rank}R_*\).
The image of \(R_*\) maps under \(A^\sigma\) into the image of \(D_*\), giving the reverse inequality with strictness for a nonzero proper image.
Thus both maps are onto.
Their kernels form an equal pair giving a strict quotient of \(B\) equivalent to \(A^\sigma\), a contradiction.
This proves (8).

Now work upwards from the last row layer of \(V\) in (5).
For each constant layer take \(A\) equal to that layer and \(B=P\).
Signed constant layers are inequivalent to the first middle type on the regular set by the [finite exclusions for constant types](Yin_C_F0631_v1.md#graph).
Hence (8) at \(b=u\) eliminates that row of both maps until we reach the middle.
The terms involving already eliminated rows preserve \(\equiv_u\), since their coefficients are bounded and the arrays tight.
Each remaining middle row of copies now gives (7) with \(A\) the opposite middle type.
In this equation work from the first column layer of \(P\) to its middle.
For each strict constant layer of \(P\) use (8) with that layer as \(B\).
The signed opposite middle type is nonconstant, so this eliminates all earlier columns at the same precision.
The middle of \(P\) is a direct sum.
Consequently each pair of middle copies gives (7) at \(b=u\) between the two middle types.

For at least one such pair, along a subsequence, a fixed positive fraction of sites have a block norm of \(R'\) or \(D'\) above \(e^{-h}\).
Otherwise all the middle rows would be \(\equiv_{e^{-h}}0\), including if \(V\) had no middle layer.
Then continue upwards through every remaining constant layer of \(V\) using (8) with \(B=P,\ b=e^{-h}\).
This would give \(R\equiv_{e^{-h}}0\), impossible by the second equation of (5) since \(t\) is bounded and \(\|s\|\) is bounded below.
All these eliminations have fixed length.
In particular no multiplicative loss in the exponent of \(\theta\) has been incurred by choosing the pair.

<a id="channel"></a>
## A single channel change on the full sample

In the first gauge write \(L=M_z(W^\circledast)\), \(M=SL\), \(N=\tau M^{\mathsf T}\).
In the original order of the two orientations the selected pair satisfies \(L^{\mathsf T}R'\equiv_u D'L\).
This gives
\[
        N P'\equiv_u Q'M,\qquad
               P'=S^{-\mathsf T}R',\qquad Q'=\tau D'S^{-1}.            \tag{9}
\]
In exchanged order \(L R'\equiv_u D'L^{\mathsf T}\) gives \(M P'\equiv_u Q'N\) with \(P'=R'S^{\mathsf T},\ Q'=\tau S D'\).
The lower bound on a positive fraction is preserved up to fixed factors.

As in the proof of (8) apply (6) and normalize by the maximum on the retained sites.
The loss is at most \(C e^h\).
The limiting pair now intertwines \(K\) with itself, since \(\sigma_j^2=1\).
By [strict expansion](Yin_C_F0424_v1.md#pairs) its two matrices are the same nonzero scalar times identity.
Divide by that scalar.
Off \(o(n)\) sites both lists thus tend uniformly to identity, with bounded inverses.
In the exchanged order multiply by the two site inverses to obtain \(N(P')^{-1}\equiv_{u e^h}(Q')^{-1}M\).
Filling discarded sites by identity costs rank \(o(n)\).
Hence in either order we have (9) with precision \(\equiv_{u e^h}\) and both lists tending to identity.

Apply (6) to this last equation with \(X=W^\circledast\), now always in this order.
It gives
\[
                Q'_i K_j=a_{il,j}K_jP'_l+O(u e^h n^{O(1)})
                                      \quad(j>0)
\]
off \(o(n^2)\) pairs.
Use [the synchronization of the channel maps](Yin_C_F0584_v1.md#channel) from its equation (9) through (11), followed by [the median gauge](Yin_C_F0584_v1.md#phase).
We detail why these steps hold at varying levels with the indicated precision.

* Choose the basis of noise columns in that argument over the field.
  In its congruence coordinates exclude the finitely many zeros and poles of the determinant and of each nonidentically zero coefficient entry, including the drift.
  The inverse basis and all divisions by a nonzero coefficient used on the connected graph are then uniformly bounded.
  The graph is connected by strict expansion.
* Dividing the equations at a common good neighbor gives the two actions of the reference ratios on the noise images with the stated error.
  Transposition with the fixed signs identifies the input ratio with the transpose of the output ratio.
  Reversal replaces each residual phase by its inverse, so it differs from one by at most the stated error since it tends to one.
  On drift-only entries the scalar site equation is diagonal at this precision.
  A diagonal matrix \(\equiv_{u e^h}0\) has all but \(o(n)\) entries of modulus \(u e^h n^{O(1)}\) or smaller.
  Thus subtracting the reference relation on drift-only edges and using the noise edges gives one common site phase by connectivity, with only polynomial further losses.
  Products with the arrays here use a polynomial norm after cutting the large diagonal entries at rank cost \(o(n)\).
* The \(0.99\) quantile and the coordinate medians use only one color and the laws, with no level parameter.
  They recover the common phases up to one scalar with error \(u e^h n^{O(1)}\) off \(o(n)\) sites, by the same common-neighbor comparison.
  Consequently after this second gauge there are matrices \(P_*,Q_*\) independent of the site, both tending to identity, with
  \[
          \tau\widehat M^{\mathsf T}P_*\equiv_{u e^h} Q_*\widehat M,\qquad
                     Q_*K_j-K_jP_*=O(u e^h n^{O(1)})\quad(j>0).        \tag{10}
  \]

Transpose (10) and average the resulting pair \((Q_*^{\mathsf T},P_*^{\mathsf T})\) with \((P_*,Q_*)\).
The sign identities preserve the noise equations under this operation.
The new output matrix \(G_0=(Q_*+P_*^{\mathsf T})/2\) now has input matrix \(G_0^{\mathsf T}\).
Project \(G_0\) onto the exact linear equations \(GK_j=K_jG^{\mathsf T}\) for \(j>0\).
After excluding the finite rank drops of this system its nonzero singular values are uniformly bounded below on the compact set.
The change is \(O(u e^h n^{O(1)})\), and the projection \(G\) still tends to identity.
Therefore \(G\in\mathcal G(z)\) eventually and
\[
            \mathcal D_z(G)\equiv_{u e^h}0,\qquad
                         u e^h=\theta e^{1033h}.
\]
Restoring every cut diagonal entry changes the rank by \(o(n)\).
Since \(\alpha>0\) is fixed this contradicts the selected failures of (3).

<a id="prescription"></a>
## Interpolation with a sample-dependent scale

Put \(d=d_{n,\alpha}(z)>0\) and use (3) with \(\theta=d e^{-4096h}\).
The right side of (3) would be strictly smaller than \(d\).
Thus the [fresh row argument](Yin_C_F0631_v1.md#fresh) gives (13) there with lower threshold
\[
                d e^{-8192h}\max_{v\in\mathcal U_0}|\lambda v|.
\]
The extra factor in the exponent absorbs the polynomial cost of an edge increment.
Keep the actual fresh vectors unchanged and use the derivative directions \(d\mathcal U_0\) instead of \(\mathcal U_0\).
This preserves all spans and the [bounded common sample of columns](Yin_C_F0631_v1.md#pilot).
The two count requirements in [the table argument](Yin_C_F0631_v1.md#tables) now hold for these directions with relative threshold \(e^{-8192h}/2\).
Use \(\kappa n=2^{16}h\) there, so \(8192h<\kappa n/2\) with room for the fixed cube constants.

The value \(d\) can be selected using every fresh entry.
In the adaptive comparison allow an arbitrary common real parameter \(0<d\le1\) subject to the two count requirements.
For a fixed witness it is fixed before sampling the other tables.
Each mixed derivative acquires the factor \(d^{|\nu|}\), with \(|\nu|\) bounded in terms of the fixed degree and fixed dimensions.
Thus the comparison products still have polynomial degree in a fixed number of extra variables and cost only \(O(\log n)\) more in the logarithm of the monomial count.
No conditional law at the realized value of \(d\) is needed.

Failure of (4) gives the [exact correction on the targets](Yin_C_F0626_v1.md#failure) of size at most \(C d e^{-2^{20}h}\).
Hence the errors in (18) of the [interpolation rank comparison](Yin_C_F0631_v1.md#rank) have coefficients at most \(e^{-2^{19}h}\) **in the scaled derivative directions**, using the polynomial ordinary norm bound.
This is below \(e^{-4\kappa n}\) as required in the [weighted cardinal polynomials](Yin_C_F0626_v1.md#weights).
Their coefficients again have only bounded degree in the extra variable per row.
The exact complementary equations, common row conditions and additional vanishing constraints have not changed.
Consequently the word separation, variable savings and conditional exponential probabilities apply with the same order of the choices, proving (4).
This also gives [the averaged reverse exchange test](Yin_C_F0633_v1.md#exchange) at the bound (4).
Indeed the uniform comparison with the extra parameter retains the arbitrary fixed exponential rate used there to sum over assignments with their mark weights.
One counts an exchange as failing this relative bound only at a positive \(d\).

<a id="scale"></a>
## A level-independent version

One can alternatively use the numerical scale \(\zeta=\min(1,\varepsilon)\) from [the construction for the strict factor](Yin_C_F0586_v1.md#statement).
Apply it to \(K\) and \(W^\circledast\), making its site gauge with the same active letter used above.
If needed, take a fixed rational channel congruence \(K'_j=C K_j C^{\mathsf T}\) putting that letter in the required invertible block form.
Such a basis exists by choosing a complement to the radical of the symmetric or alternating form, with bounded changes on compact sets after finite exclusions.

Use the [stages and rank allowances](Yin_C_F0586_v1.md#schedule) there, making their starts late enough also for (4) with \(\alpha=\delta_j=(j+1)^{-3}\) at stage \(j\).
Here the fixed prescription widths are the original ones in (4), independent of \(j\).
For any specified countable list of fixed tests one may include the first \(j\) in the choice of starts, with probability of a subsequent failure below \(2^{-j}\) at that stage.
The rank schedule is fixed before constructing \(\varepsilon\).
The [exclusion of fits (9)](Yin_C_F0586_v1.md#independent) then gives, for every fixed \(\xi>0\), almost surely outside vanishing area,
\[
                d_{n,\delta_{j(n)}}(z)\ \ge\ \zeta e^{-\xi n}
                                         \quad\text{when }\zeta>0 .
\]
Indeed a violation gives a fit by (2) with \(G_1=G^{-1},\ R_1=G^{-\mathsf T}\) in (6) of that argument.
After congruence use \(C G C^{-1}\) in place of \(G\), which conjugates the first noise action and gives the congruence by \(C\) on the right side of (2).
The norms and inverse norms are bounded, the noise equations are exact, and the rank allowance is precisely \(\lfloor\delta_{j(n)}n\rfloor\).
The norm tolerance is at most \(C' \zeta e^{-\xi n}\), so the excluded fit at \(\theta=\zeta e^{-\xi n/2}\) would hold.
This uses only the exclusion of fits, which imposes no bounds on the source lists.
Letting \(\xi\) decrease sufficiently slowly after these choices gives cost \(e^{o(n)}/\zeta\) for independent prescriptions wherever \(\zeta>0\), almost surely off vanishing area.
No common prescription at \(\zeta=0\) for the full physical pencil follows from this argument.

<a id="limit"></a>
## A sufficient hypothesis for convergence in probability

Suppose for almost every regular \(z\) and every \(a>0\) that
\[
             \lim_{\alpha\downarrow0}\limsup_n
                    \mathbb P\{d_{n,\alpha}(z)<e^{-an}\}=0.             \tag{11}
\]
It suffices to test positive rational \(a,\alpha\) with \(\alpha<1\).
Then [the comparison in probability for a strict numerator](Yin_C_F0633_v1.md#statement) holds with the present phase and defect assumptions, including the mean measures and the centered potential conclusions.
In particular, for \(M_z=\left(\begin{smallmatrix}D_{\rm out}-z&C\\ B&Q\end{smallmatrix}\right)\) of output order \(m\),
\[
    \mu_{D_{\rm out}(W)-C(W)Q(W)^\dagger B(W)}
             \quad\Longrightarrow\quad
    \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}
                                          \quad\text{in probability},
\]
with algebraic multiplicities, weight \(1/(mn)\), normalized channel trace and affiliated inverse.

Here are the changes in that comparison.
For a fixed compact chart, fixed widths and a fixed \(a>0\), consider the fraction of bad reverse exchanges in [its test (5)](Yin_C_F0633_v1.md#exchange) at cost \(e^{2an}\), including the permitted deletions.
Outside \(\{d_{n,\alpha}(z)<e^{-an}\}\) this fraction tends uniformly to zero almost surely by the averaged relative bound just proved, for fixed \(\alpha\).
The bounded lift factors and \(e^{2^{20}h}\) are absorbed by the second \(e^{an}\).
The fraction may be maximized over the eligible primary lists as in the original averaged argument.
Its expected integral on the chart tends to zero by first taking the upper limit in \(n\), then decreasing \(\alpha\), using reverse Fatou for the bounded probabilities and (11).
Thus by a deterministic diagonal choice it tends to zero in expected integral at some cost \(e^{b_n'}\) with \(b_n'=o(n)\).

On the covering by [the height disks](Yin_C_F0633_v1.md#probes) the sum of these expected integrals is \(o(1)\) by bounded overlap.
Omit disks of total area \(o(1)\) so the expected **relative** integrals on every remaining disk tend uniformly to zero, by a slowly decreasing cutoff.
Markov's inequality first over levels and then over members gives the required averaged reverse test for each fixed relative area allowance there, with failure probability tending uniformly to zero.
This event is imposed on the original members before the [primary cube selection](Yin_C_F0633_v1.md#primary).
In particular one need not compare the defects of different members.

Keep the original height estimates with \(g_1=n/(\log n)^4\).
In the cost of the reverse prescription and in (6) and (7) of that argument one may use \(g'_1=\max(g_1,b_n')=o(n)\) instead of \(g_1\).
The [derivative inequality (4)](Yin_C_F0624_v1.md#derivative) has just one factor of the prescription cost.
The new exponent \(8g'_1\) is still below \(\epsilon n/4\) eventually for each fixed \(\epsilon>0\).
Thus [the passage to fixed observations](Yin_C_F0633_v1.md#transfer) is unchanged.
The [finite probe argument](Yin_C_F0633_v1.md#sketch) uses its original cutoff in (8), independently of the cost just changed.
It sums the exceptional disk areas, so the extra deterministic omissions have no effect.
All further finite exclusions can be handled in the same order by deleting small neighborhoods and the disks meeting them.
This proves the asserted comparison and retains the restriction to convergence in probability.

<a id="laws"></a>
## Sufficient tests on the entry laws

Fix an active color \(d\) and a deterministic \(0<t_n\le1\) with \(\log(1/t_n)=o(n)\).
For an ordered edge or diagonal site write \(\Delta_{il}\) for the difference of two independent copies of the **normalized** entry \(\widehat W_{d,il}\).
Each of the following suffices for (11), with fixed \(c,\eta>0\).

1. On at least \(\eta n^2\) off-diagonal ordered pairs,
   \[
                \mathbb P\{|\Delta_{il}-\sigma_d\bar\Delta_{il}|
                                               \ge t_n\}\ge c/n.
   \]
2. The sign \(\sigma_d\) is negative and on at least \(\eta n\) sites,
   \[
                            \mathbb P\{2|\Delta_{ii}|\ge t_n\}\ge c .
   \]

In fact, for some fixed \(\alpha>0\), almost surely eventually \(d_{n,\alpha}(z)\ge c' t_n/n\) uniformly on the regular compact set, for a constant \(c'>0\) depending also on the compact set.
In the first test choose disjoint row and column sets containing at least \(\eta n^2/4\) tested ordered pairs, by averaging a two-part partition.
Draw the two copies on each tested position and retain a matching where the difference meets the threshold.
Except with exponentially small probability there is such a matching of size at least \(\gamma n\) for some \(\gamma>0\).
Indeed otherwise the endpoints of a maximal matching cover the successes with at most \(2\gamma n\) vertices.
For any such cover at least \(\eta n^2/8\) tests remain outside if \(\gamma\) is sufficiently small, and simultaneous failure costs at most \(\exp(-c\eta n/8)\).
The number of covers is \(\exp(O(\gamma\log(1/\gamma))n+o(n))\).
In the second test take the successful diagonal positions, whose count is at least \(\gamma n\) with the same probability estimate by independent concentration.

Use independent fair bits to choose the actual entries from the copies, exposing everything except the bits on the chosen matching.
Restrict to the square of its row and column endpoints ordered so that these entries are diagonal.
No reflected off-diagonal position of the matching occurs in the square.
In the diagonal test the two contributions at a varying position combine to twice its value.
Write \(F_j=\widehat W_j-\sigma_j\widehat W_j^{\mathsf T}\).
Simultaneously for all complex \(x_0,\ldots,x_g\) with \(x_d=1\), this square of
\[
                             x_0 I_n+\sum_{j>0}x_j F_j                 \tag{12}
\]
has more than \(\alpha n\) singular values above \(s=t_n/(10(n+1))\), except with exponentially small probability for small enough \(\alpha>0\).
Indeed use [the diagonal bit argument](Yin_C_F0584_v1.md#switch) with pivot weight \(((n+1)s)^{-k}\) on minors of order \(k\).
Under failure a maximizing pivot has \(k\le\alpha n\), since deleting a row and column gives inverse norm at most \(k/((n+1)s)\) on a nonempty pivot.
Every matched position outside its two index sets has Schur residual at most \((n+1)s\) by adjoining it.
The prediction uses only the at most \(2k\) incident bits.
As the two possible values differ by at least \(t_n\), each remaining choice is uniquely closer to the prediction.
After clearing the pivot determinant these comparisons are signs of real polynomials of degree \(O(n)\) in a fixed number of variables.
Thus the [polynomial sign count](Yin_C_F0409_v2.md#signs) bounds the number of possible assignments by
\[
                       n^{O(1)}\sum_{k\le\alpha n}\binom nk^2 2^{2k}.
\]
For small enough \(\alpha\) this is exponentially small relative to \(2^{\gamma n}\).
The empty pivot uses zero prediction.

Select an entry of \(K_d\) of modulus bounded below and divide that scalar channel of (2) by the entry.
It is a matrix of the form (12), including the unknown drift.
Restriction can only decrease each singular value and \(\|G^{-1}\|\le2\).
Summability proves the asserted bound uniformly, even if the channel entry is chosen at the tested level.

<a id="example"></a>
## A sparse singular denominator with all three letters active

For \(n\ge3\) take \(p_n=(\log n)/(6n)\), \(t=e^{-\sqrt n}\), independent strict upper entries in three independent Hermitian arrays and zero diagonals.
In each color an entry is zero with probability \(1-p_n\).
Conditional on being nonzero take the first color uniform on
\[
        \sqrt{\frac{2}{n p_n(1+t^2)}}\{1,-1,it,-it\}
\]
and each other color uniform on \(\{1,-1\}/\sqrt{n p_n}\).
These entries are centered with second absolute moment \(1/n\) and maximum modulus tending to zero, giving (L-off).
With every sign positive the phase distance tends to zero already at constant site phases.
After any deterministic site gauge at least one of the two perpendicular directions of the first color has imaginary projection at least \(1/\sqrt 2\) times its length.
Taking one copy zero and the other in that direction has probability \(p_n(1-p_n)\) counting both orders.
It verifies the first law test at \(t_n=t/\sqrt{n p_n}\) for all large sizes.

Take
\[
           M_z=\begin{pmatrix}
              W_1+iW_2-z & W_3\\
              W_3 & W_1+W_2+W_3
           \end{pmatrix}.
\]
The three noise matrices span the symmetric two-by-two matrices, so each nonzero input vector has full image span.
The first coefficient is identity and \(\operatorname{Tr}(M_1^{-1}M_0)=-z\) rules out equivalence to a constant tuple.
All signs and \(\tau\) are positive with \(S=I_2\).
The free denominator is semicircular of variance three and injective.
At finite sizes the count of sites isolated in the union of the three support graphs has mean \(n(1-p_n)^{3(n-1)}\sim\sqrt n\).
Two sites share just one pair of endpoints across the three colors.
Thus the variance divided by the squared mean is at most the reciprocal mean plus \((1-p_n)^{-3}-1\), which tends to zero.
The denominator is singular with probability tending to one.
The preceding conclusion gives convergence in probability for the Moore–Penrose evaluation of \(W_1+iW_2-W_3(W_1+W_2+W_3)^\dagger W_3\) despite this singularity and the vanishing phase distance.
The argument leaves open the case of exponentially small defects in (11), where (4) can cost an exponential and a useful common prescription would require a further comparison.

## Current assessment

[Selected decision](#decision-defect-reviewed)

## Assessment history

### Decision defect-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:12 |
| status | open |
| reason | The argument transports the error without taking fractional powers of it and retains a direction cost set by a defect of the sampled strict numerator. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Numerical test](#statement) | Quantitative implication for the full sampled numerator, separate prescriptions and their consequences. |
| argument | [Two transfers](#argument) | Whole proof for arbitrary auxiliary norms including the two gauges, precision, tests and example. |
| support | [Validation](#validation) | Rectangular estimate with arbitrary site weights and a varying threshold. |
| support | [Constant layers](#layers) | Bounded diagonal representatives and elimination at the same precision. |
| support | [Final change](#channel) | Recovering a channel change after the prescribed gauge. |
| support | [Right inverses](#prescription) | Interpolation on the scaled targets and uniformity in the selected scale. |
| support | [Common scale](#scale) | Passing to a numerical scale independent of the level, off vanishing area. |
| support | [Probability comparison](#limit) | Convergence under condition (11) in the strict case. |
| support | [Law tests](#laws) | Independent entry criteria with off-diagonal or diagonal activation. |
| support | [Three letters](#example) | A sparse singular denominator and vanishing pseudovariance distance. |
| dependency | [arrays, strict numerator, physical pencil and two source equations](Yin_C_F0631_v1.md#statement) | Strict numerator, unrestricted auxiliary columns, ordinary equations and the original two-list hypotheses apart from separation. |
| support | [the independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Lindeberg and diagonal conditions, arbitrary coupling. |
| dependency | [the phase distance](Yin_C_F0561_v1.md#statement) | Compatible signs and angular minimum on active letters. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#pairs) | Form, strict noise margins and uniqueness of the limiting intertwiner. |
| dependency | [the median gauge](Yin_C_F0584_v1.md#phase) | Deterministic gauge formed from one color. |
| dependency | [joint scalar observation](Yin_C_F0631_v1.md#row) | Joint scalar observation and prescribed one-site data. |
| dependency | [noise span and quotient properties](Yin_C_F0631_v1.md#notation) | Restriction to first target spaces and its simple quotients. |
| dependency | [additional rows and support menus](Yin_C_F0631_v1.md#changes) | Fixed support assignments, deletions and additional equations. |
| dependency | [Gaussian sources](Yin_C_F0631_v1.md#gaussian) | Gaussian sources among the allowed omitted inputs. |
| dependency | [symmetric example](Yin_C_F0631_v1.md#example) | Obstruction when the two orientations coincide. |
| dependency | [finite exclusions for constant types](Yin_C_F0631_v1.md#graph) | Simple quotient argument and exclusion of constant factors. |
| dependency | [real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Measurable choices in the finite-dimensional tests. |
| dependency | [normalized quotient](Yin_C_F0631_v1.md#balanced) | Bounded second observation and observable limits. |
| dependency | [localized source bound (3)](Yin_C_F0631_v1.md#observability) | Localized rank for the opposite tuple. |
| dependency | [transfer of sources](Yin_C_F0631_v1.md#transport) | Transfer into the source range via the old equations. |
| dependency | [transfer of inputs](Yin_C_F0631_v1.md#inputs) | Input comparison by filtered Schur lifts. |
| dependency | [fixed precision calculation](Yin_C_F0631_v1.md#precision) | Table degrees and exponential margins in the interpolation. |
| dependency | [subset comparison and disjoint pivot](Yin_C_F0583_v1.md#transfer) | Site-diagonal replacement with polynomial losses. |
| dependency | [independent rectangle estimate (13)](Yin_C_F0583_v1.md#random) | Independent interior estimate at small errors. |
| dependency | [diagonal replacement and assembly](Yin_C_F0583_v1.md#diagonal) | Combining the lifts into the full matrix comparison. |
| dependency | [validation of the site equations](Yin_C_F0584_v1.md#validation) | Training and validation on disjoint rectangles. |
| dependency | [the diagonal bit argument](Yin_C_F0584_v1.md#switch) | Diagonal bit estimate with a fixed number of parameters. |
| dependency | [the rectangular estimate (5)](Yin_C_F0584_v1.md#rectangle) | Eliminating \(g+1\) families of weights on a training rectangle. |
| dependency | [the one-sided pencil](Yin_C_F0626_v1.md#statement) | Orientation order with constant groups outside the middle. |
| dependency | [generating range in (3)](Yin_C_F0626_v1.md#algebra) | Support of the restricted system on the first flag. |
| dependency | [amplified matrix units](Yin_C_F0623_v1.md#active) | Amplified units for the normalized image on a repeated strict layer. |
| dependency | [the singular count argument](Yin_C_F0559_v1.md#shifts) | Convergence of the defect to zero in singular measure after the first gauge. |
| dependency | [the synchronization of the channel maps](Yin_C_F0584_v1.md#channel) | Connectivity, reference ratios and agreement of the site phases. |
| dependency | [fresh row argument](Yin_C_F0631_v1.md#fresh) | One palette of fresh row increments and corresponding target lists. |
| dependency | [bounded common sample of columns](Yin_C_F0631_v1.md#pilot) | Selection of the fresh columns and their effective spans. |
| dependency | [the table argument](Yin_C_F0631_v1.md#tables) | Adaptive row tables and bounded degrees for an additional real parameter. |
| dependency | [exact correction on the targets](Yin_C_F0626_v1.md#failure) | Small errors in the variable targets. |
| dependency | [interpolation rank comparison](Yin_C_F0631_v1.md#rank) | Exact rank reduction and old variable count using scaled directions. |
| dependency | [weighted cardinal polynomials](Yin_C_F0626_v1.md#weights) | Relative control of the cardinal polynomials in the interpolation. |
| dependency | [its test (5)](Yin_C_F0633_v1.md#exchange) | Reverse exchanges and integration of their failure fractions. |
| dependency | [the construction for the strict factor](Yin_C_F0586_v1.md#statement) | Numerical scale on the strict tuple with the same marked color. |
| dependency | [stages and rank allowances](Yin_C_F0586_v1.md#schedule) | Stage choices and the rank allowance in the comparison. |
| dependency | [exclusion of fits (9)](Yin_C_F0586_v1.md#independent) | Excluding fits on positive area at the level-independent scale. |
| dependency | [the comparison in probability for a strict numerator](Yin_C_F0633_v1.md#statement) | Probability conclusion with the indicated change of assumptions. |
| dependency | [the height disks](Yin_C_F0633_v1.md#probes) | Local heights, deficit costs and bounded overlap. |
| dependency | [primary cube selection](Yin_C_F0633_v1.md#primary) | Keeping the primary cube at positive probability. |
| dependency | [derivative inequality (4)](Yin_C_F0624_v1.md#derivative) | Loss linear in the direction cost. |
| dependency | [the passage to fixed observations](Yin_C_F0633_v1.md#transfer) | Passage from exchange estimates to level-independent observations. |
| dependency | [finite probe argument](Yin_C_F0633_v1.md#sketch) | Fixed tests on finitely many columns and exhaustion. |
| dependency | [polynomial sign count](Yin_C_F0409_v2.md#signs) | Bound on the number of predictions from the matching pivots. |

### Decision defect-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:41 |
| status | proved |
| reason | The independent review verifies both transfers at the stated precision, removal of the constant layers, the sample test, scaled interpolation, the limiting argument and the sufficient law tests. Independent targets require a positive defect. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Numerical test](#statement) | Quantitative implication for the full sampled numerator, separate prescriptions and their consequences. |
| argument | [Two transfers](#argument) | Whole proof for arbitrary auxiliary norms including the two gauges, precision, tests and example. |
| support | [Validation](#validation) | Rectangular estimate with arbitrary site weights and a varying threshold. |
| support | [Constant layers](#layers) | Bounded diagonal representatives and elimination at the same precision. |
| support | [Final change](#channel) | Recovering a channel change after the prescribed gauge. |
| support | [Right inverses](#prescription) | Interpolation on the scaled targets and uniformity in the selected scale. |
| support | [Common scale](#scale) | Passing to a numerical scale independent of the level, off vanishing area. |
| support | [Probability comparison](#limit) | Convergence under condition (11) in the strict case. |
| support | [Law tests](#laws) | Independent entry criteria with off-diagonal or diagonal activation. |
| support | [Three letters](#example) | A sparse singular denominator and vanishing pseudovariance distance. |
| dependency | [arrays, strict numerator, physical pencil and two source equations](Yin_C_F0631_v1.md#statement) | Strict numerator, unrestricted auxiliary columns, ordinary equations and the original two-list hypotheses apart from separation. |
| support | [the independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Lindeberg and diagonal conditions, arbitrary coupling. |
| dependency | [the phase distance](Yin_C_F0561_v1.md#statement) | Compatible signs and angular minimum on active letters. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#pairs) | Form, strict noise margins and uniqueness of the limiting intertwiner. |
| dependency | [the median gauge](Yin_C_F0584_v1.md#phase) | Deterministic gauge formed from one color. |
| dependency | [joint scalar observation](Yin_C_F0631_v1.md#row) | Joint scalar observation and prescribed one-site data. |
| dependency | [noise span and quotient properties](Yin_C_F0631_v1.md#notation) | Restriction to first target spaces and its simple quotients. |
| dependency | [additional rows and support menus](Yin_C_F0631_v1.md#changes) | Fixed support assignments, deletions and additional equations. |
| dependency | [Gaussian sources](Yin_C_F0631_v1.md#gaussian) | Gaussian sources among the allowed omitted inputs. |
| dependency | [symmetric example](Yin_C_F0631_v1.md#example) | Obstruction when the two orientations coincide. |
| dependency | [finite exclusions for constant types](Yin_C_F0631_v1.md#graph) | Simple quotient argument and exclusion of constant factors. |
| dependency | [real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Measurable choices in the finite-dimensional tests. |
| dependency | [normalized quotient](Yin_C_F0631_v1.md#balanced) | Bounded second observation and observable limits. |
| dependency | [localized source bound (3)](Yin_C_F0631_v1.md#observability) | Localized rank for the opposite tuple. |
| dependency | [transfer of sources](Yin_C_F0631_v1.md#transport) | Transfer into the source range via the old equations. |
| dependency | [transfer of inputs](Yin_C_F0631_v1.md#inputs) | Input comparison by filtered Schur lifts. |
| dependency | [fixed precision calculation](Yin_C_F0631_v1.md#precision) | Table degrees and exponential margins in the interpolation. |
| dependency | [subset comparison and disjoint pivot](Yin_C_F0583_v1.md#transfer) | Site-diagonal replacement with polynomial losses. |
| dependency | [independent rectangle estimate (13)](Yin_C_F0583_v1.md#random) | Independent interior estimate at small errors. |
| dependency | [diagonal replacement and assembly](Yin_C_F0583_v1.md#diagonal) | Combining the lifts into the full matrix comparison. |
| dependency | [validation of the site equations](Yin_C_F0584_v1.md#validation) | Training and validation on disjoint rectangles. |
| dependency | [the diagonal bit argument](Yin_C_F0584_v1.md#switch) | Diagonal bit estimate with a fixed number of parameters. |
| dependency | [the rectangular estimate (5)](Yin_C_F0584_v1.md#rectangle) | Eliminating \(g+1\) families of weights on a training rectangle. |
| dependency | [the one-sided pencil](Yin_C_F0626_v1.md#statement) | Orientation order with constant groups outside the middle. |
| dependency | [generating range in (3)](Yin_C_F0626_v1.md#algebra) | Support of the restricted system on the first flag. |
| dependency | [amplified matrix units](Yin_C_F0623_v1.md#active) | Amplified units for the normalized image on a repeated strict layer. |
| dependency | [the singular count argument](Yin_C_F0559_v1.md#shifts) | Convergence of the defect to zero in singular measure after the first gauge. |
| dependency | [the synchronization of the channel maps](Yin_C_F0584_v1.md#channel) | Connectivity, reference ratios and agreement of the site phases. |
| dependency | [fresh row argument](Yin_C_F0631_v1.md#fresh) | One palette of fresh row increments and corresponding target lists. |
| dependency | [bounded common sample of columns](Yin_C_F0631_v1.md#pilot) | Selection of the fresh columns and their effective spans. |
| dependency | [the table argument](Yin_C_F0631_v1.md#tables) | Adaptive row tables and bounded degrees for an additional real parameter. |
| dependency | [exact correction on the targets](Yin_C_F0626_v1.md#failure) | Small errors in the variable targets. |
| dependency | [interpolation rank comparison](Yin_C_F0631_v1.md#rank) | Exact rank reduction and old variable count using scaled directions. |
| dependency | [weighted cardinal polynomials](Yin_C_F0626_v1.md#weights) | Relative control of the cardinal polynomials in the interpolation. |
| dependency | [its test (5)](Yin_C_F0633_v1.md#exchange) | Reverse exchanges and integration of their failure fractions. |
| dependency | [the construction for the strict factor](Yin_C_F0586_v1.md#statement) | Numerical scale on the strict tuple with the same marked color. |
| dependency | [stages and rank allowances](Yin_C_F0586_v1.md#schedule) | Stage choices and the rank allowance in the comparison. |
| dependency | [exclusion of fits (9)](Yin_C_F0586_v1.md#independent) | Excluding fits on positive area at the level-independent scale. |
| dependency | [the comparison in probability for a strict numerator](Yin_C_F0633_v1.md#statement) | Probability conclusion with the indicated change of assumptions. |
| dependency | [the height disks](Yin_C_F0633_v1.md#probes) | Local heights, deficit costs and bounded overlap. |
| dependency | [primary cube selection](Yin_C_F0633_v1.md#primary) | Keeping the primary cube at positive probability. |
| dependency | [derivative inequality (4)](Yin_C_F0624_v1.md#derivative) | Loss linear in the direction cost. |
| dependency | [the passage to fixed observations](Yin_C_F0633_v1.md#transfer) | Passage from exchange estimates to level-independent observations. |
| dependency | [finite probe argument](Yin_C_F0633_v1.md#sketch) | Fixed tests on finitely many columns and exhaustion. |
| dependency | [polynomial sign count](Yin_C_F0409_v2.md#signs) | Bound on the number of predictions from the matching pivots. |
| review | [Independent review](../audits/reviews/Yin_R_F0675_v1.md#finding) | Independent review of quantitative transpose defects and the strict probability criterion. |
