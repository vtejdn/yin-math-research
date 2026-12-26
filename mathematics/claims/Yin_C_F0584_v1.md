---
author: Yin
---

# Fitting the site phases of a nearly signed tuple with arbitrary active ranks

<a id="statement"></a>
## From site matrices to one channel comparison

For the [planar array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling of sizes.
At a fixed regular evaluation take a [strictly expanding tuple](Yin_C_F0424_v1.md#statement) of order \(q\) with all \(g\ge1\) noises active and
\[
 K_0^{\mathsf T}=\tau K_0,\qquad K_j^{\mathsf T}=\tau\sigma_j K_j,\qquad
 \sigma_j,\tau\in\{1,-1\}.
\]
Suppose in the present deterministic site coordinates
\[
      \sum_{j=1}^g\mathbb E\|W_j^\circ-\sigma_j(W_j^\circ)^{\mathsf T}\|_{\rm HS}^2=o(n),
      \qquad
      M=I_n\otimes K_0+\sum_{j=1}^g W_j\otimes K_j,\qquad V=\tau M^{\mathsf T}.       \tag{1}
\]
The circle suppresses the diagonal.
There is a deterministic diagonal unitary \(D_n\) depending only on the off-diagonal laws of one active color and its sign.
Write \(\widehat W_j=D_nW_jD_n^{-1}\).
We determine it [below](#phase).
Its use in (1) preserves the small mean distance.

Fix \(a>0,\ 0<\eta,\delta<1\).
There is \(0<\gamma<\min(a,\delta)\) with the following almost-sure eventual implication, simultaneously for all \(0<\theta\le e^{-a n}\).
Suppose two site-diagonal matrices with \(q\)-square blocks \(P_i,Q_i\) satisfy
\[
 \begin{split}
   \max_i\{\|P_i\|,\|Q_i\|\}&\le e^{\gamma n},\\
   \#\{i:\|Q_i\|\ge e^{-\gamma n}\}&\ge \eta n,\\
   \nu_{e^{\gamma n}\theta}
      \left(V\operatorname{diag}_l(P_l)-\operatorname{diag}_i(Q_i)M\right)
                                &\le\gamma n .                        \tag{2}
 \end{split}
\]
Then there are two invertible \(q\)-square matrices \(G,R\), with their four norms including inverse norms at most \(e^{\delta n}\), satisfying
\[
 \begin{split}
 \max_{j\ge1}\|K_jR-GK_j\| &\le e^{\delta n}\theta,\\
 \nu_{e^{\delta n}\theta}\left(
   I_n\otimes(G^{-1}K_0R-K_0)
       +\sum_{j=1}^g(\widehat W_j-\sigma_j\widehat W_j^{\mathsf T})\otimes K_j
                               \right)&\le \delta n .                                 \tag{3}
 \end{split}
\]
Here \(\nu_u\) counts singular values strictly above \(u\).
One can include \(\theta=0\) by compactness at each size.
In particular the hypotheses on \(P_i,Q_i\) need no invertibility, deterministic specifications or independence from the array.
The conclusion applies at a fixed point and makes no choice over a spectral domain.

<a id="argument"></a>
## Rank precision and conditioning

Suppose no such \(\gamma\) exists and take a sequence of positive \(\gamma\)'s tending to zero.
For each one there is positive probability of infinitely many failures.
All finite tests and witness selections can be taken measurable by [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field), with compact gauges and fixed ties in the construction below.
Use the [subsequence convention for numerical comparisons](Yin_C_F0558_v1.md#argument).
Impose growing finite lists of almost-sure eventual common tests at fixed tolerances.
For every \(\gamma\) and fixed list there are still infinitely many sizes at which failure together with these tests has probability at least \(n^{-4}\), by the first Borel–Cantelli lemma.
Select one sufficiently large size for each \(\gamma\), increasing so that all common test errors below tend to zero.
The choice of matrices and threshold for the selected failure uses that member alone.
Write \(\simeq\) for equality up to rank \(o(n)\) and operator norm error \(E_0=\theta e^{o(n)}\), where all vanishing tolerances are deterministic on the selected events.
In particular
\[
           V\operatorname{diag}(P_l)\simeq\operatorname{diag}(Q_i) M,\qquad
          \max_i(\|P_i\|+\|Q_i\|)\le e^{o(n)} ,                        \tag{4}
\]
and \(\|Q_i\|\ge e^{-o(n)}\) on at least \(\eta n\) sites.
Division of a member's equation by its own \(\theta\) leaves norm error \(e^{o(n)}\), with no size bound on the rescaled multipliers.

Cut every diagonal entry larger than one in modulus to zero until the end of the proof.
This has rank cost \(o(n)\) almost surely by independent bounded concentration and (D-trunc).
Keep the original notation.
The zero-diagonal arrays have norm at most \(n^2\) eventually almost surely by the second moments, and their [singular laws](Yin_C_F0397_v1.md#weak) are tight.
The cut diagonal parts vanish in normalized squared Hilbert–Schmidt norm almost surely by the same concentration.
Use also the singular count tests for (1) below and the uniform leakage events at the fixed choices used in the proof.
All such almost-sure requirements are imposed as common tests as just specified.
For a failure of probability at least \(n^{-B}\) with \(B\) fixed, \(m\) conditionally independent members with the same retained data all fail with probability at least \(n^{-Bm}\) by Jensen.
The independent tests used to exclude that possibility are taken before conditioning on the failure event.

<a id="rectangle"></a>
## Fitting several unknown weights at a time

We will fit the weights on a rectangle using observations from other entries, even though (4) allows arbitrary dependence on the whole array.
First we prove a rectangular estimate.
For \(g\) independent scalar noise rectangles \(X_j\) on the same row and column sites, of size \(k\)-by-\(l\), set \(m=g+1\).
Assume the site sets are disjoint, \(l\) is at least a fixed positive fraction of \(n\), and \(k=\lfloor\kappa n\rfloor\) for a sufficiently small fixed \(\kappa>0\).
Conjugations and signs are allowed.
For arbitrary complex column weights \(z^{a,j}_v\) define the \(m\) matrices
\[
                    Y_a=\sum_{j=1}^g X_j\operatorname{diag}_v(z^{a,j}_v)
                           \qquad (1\le a\le m).
\]
Fix a small fraction \(\epsilon>0\) before choosing \(\kappa\).
Except with exponentially small probability on the common input tests, uniformly for all weights and \(u>0\),
\[
 \nu_u\begin{pmatrix}Y_1\\ \vdots\\Y_m\end{pmatrix}
                 \le (g+1/2)k
 \ \Longrightarrow\
 \exists\, z\in\mathbb C^m,\quad \|z\|=1,\quad
          \max_j\left|\sum_a z_a z^{a,j}_v\right|
                    \le C u\quad\text{off }\epsilon n\text{ columns}.                \tag{5}
\]
The common input tests here are [uniform leakage](Yin_C_F0399_v1.md#proof) with fixed tolerances.
We do not bound any of the weights.

Take an isometry onto a subspace of dimension at least \(k/2\) on which the transpose of the stack has norm at most \(u\).
Write \(P_1,\ldots,P_m\) for its components.
There is a common restriction of its domain to a subspace of dimension at least \(2^{-m^2}k/2\) on which each \(P_a^*P_b\) compresses to a scalar matrix.
Indeed take the \(m^2\) Hermitian matrices given by the diagonal products and the real and imaginary Hermitian parts of the other products.
For one Hermitian matrix of order \(d_0\) there is a compression of dimension \(\lceil d_0/2\rceil\) equal to a scalar.
Pair its lowest and highest eigenvectors, then its second lowest and second highest, and so on.
On each pair take a unit vector with quadratic form equal to the same median eigenvalue, keeping also a middle eigenvector when needed.
The disjoint coordinate supports give all the vanishing cross terms.
Successive compressions preserve the earlier scalar matrices.

On the final domain of dimension \(d_1\) the matrix of scalars is positive with trace one.
Thus for a unitary \(U\) the maps \(P'_a=\sum_b U_{ba}P_b\) are \(\lambda_a Q_a\), where nonzero \(\lambda_a\) are positive and their \(Q_a\) are isometries with mutually orthogonal ranges.
Let \(s\) be the number of these nonzero terms, ordered first, with \(\lambda_1\ge1/\sqrt m\).
Only these \(s\) terms enter the tested equation, with transformed weights
\(z'^{a,j}_v=\sum_b\overline U_{ba} z^{b,j}_v\).
Taking the \(v\)-th row of the restricted transpose gives
\[
         \left\|\sum_{a=1}^s\sum_j
              \lambda_a z'^{a,j}_v (X_j)_{:,v}^{\mathsf T}Q_a\right\|\le u .      \tag{6}
\]

Here is the site bound used on these isometries.
There are \(p=sg\) vectors \(y_1,\ldots,y_p\) in \(\mathbb C^{d_1}\) of bounded norms for which the \(p\)-square matrices
\[
         C_v=\left(\sqrt n\,(X_j)_{:,v}^{\mathsf T}Q_a y_l
                                           \right)_{l,(a,j)}
\]
have minimum stretch bounded below by a fixed positive constant except on \(\epsilon n\) columns, simultaneously in the sense that such vectors exist for every system of isometries.
Take the \(y_l\) to be independent standard complex Gaussians divided by \(\sqrt{d_1}\) to see that there is a choice such that the matrix \(Z\) of the \(sp\) columns \(Q_a y_l\) has bounded norm and retains column Gram at least \(I/4\) on a set of rows where each row has norm at most \(L/\sqrt n\), for large fixed \(L\).
In fact the whole Gram is the direct sum of \(s\) copies of the Gram of the \(y_l\), which tends to identity in probability.
The expected sum of squared row norms above the cap is at most \(C n k/(L^2d_1^2)\) by the Gaussian fourth moments and \(\|Q_a\|=1\).
This gives a choice by Markov's inequality.

Use the [uniform quadratic test](Yin_C_F0553_v1.md#quadratic) with the following changes to obtain the assertion for **every** such \(Z\).
At a fixed center inside this class, and on a fixed capped set giving the lower Gram bound, the \(p^2\) entries of \(C_v\) contributed by this set couple at any fixed accuracy, off \(o(n)\) deterministic columns, to a centered realified Gaussian with complex covariance bounded above and below by fixed positive multiples of the identity.
This follows from the [cross-row coupling](Yin_C_F0399_v1.md#cross) on \(g\) independent copies of the same capped coefficients.
The uncapped terms add an independent shift.
For any such shift the probability of Gaussian determinant of modulus at most \(t\) is at most \(C t^{1/p}\).
Indeed write the Gaussian vector as \(F g_0\) for a standard real \(2p^2\)-vector \(g_0\), with \(FF^*\) bounded below.
The homogeneous degree-\(p\) determinant after substitution has coefficient norm bounded below because \(F\) has a bounded complex right inverse.
Some real unit vector has polynomial value bounded below by fixed-dimensional norm equivalence, since a complex polynomial vanishing on all real points vanishes identically.
Condition on the perpendicular Gaussian coordinates.
The one-variable polynomial has leading coefficient bounded below, so one of its \(p\) roots is within \(C t^{1/p}\) of the remaining real Gaussian coordinate on the tested event.
This proves the bound, uniformly in the shift.

By leakage at a fixed small fraction for the columns of \(Z\), all but \(\epsilon n/4\) of the matrices \(C_v\) have norm bounded by a fixed constant.
Indeed outside the leakage rows the unscaled squared norms sum to a bounded constant, so use the squared norm count there.
Take a Hilbert–Schmidt net of mesh \(c_0 t\) in the allowed class, with at most \((C/t)^{2ksp}\) centers.
Again by leakage and the squared norm count, the change in \(C_v\) has norm below \(t\) off another \(\epsilon n/4\) columns for small enough \(c_0\).
If at least \(\epsilon n\) columns have minimum stretch below \(t\), some center has at least \(\epsilon n/3\) good columns of bounded norm and minimum stretch below \(2t\).
At coupling accuracy \(t\) these two tests imply Gaussian determinant at most \(C' t\), apart from a coupling failure of probability at most \(t\) at large sizes.
The columns are independent at a fixed center.
The factor \((C''t^{1/p})^{\lfloor\epsilon n/3\rfloor}\) pays for the net and \(2^n\) column sets if \(2\kappa s p<\epsilon/(4p)\) and then \(t\) is sufficiently small.
Use all the finitely many \(s\)'s.
This proves the site bound with a fixed positive constant.
Apply the site bound with exceptional allowance \(\epsilon/2\), reducing \(\kappa\) as required.
To return to (6), take the **whole restricted transpose**, of operator norm at most \(u\), applied to the \(p\) probes \(y_l\).
Writing \(w_v=(\lambda_a z'^{a,j}_v)_{a,j}\), the sum of the squared norms of these outputs gives
\[
             \frac1n\sum_v\|C_v w_v\|^2
                         \le u^2\sum_{l=1}^p\|y_l\|^2\le C u^2 .
\]
Thus \(\|C_vw_v\|\le C_\epsilon u\) outside another \(\epsilon n/2\) columns, so \(\lambda_1|z'^{1,j}_v|\le C u\) for each \(j\) off the total exceptional set.
Thus \(z_a=\overline U_{a1}\) works in (5).

<a id="switch"></a>
## Matching at every scale with a fixed number of fitted parameters

For color \(j\) use the [weighted direction medians](Yin_C_F0554_v1.md#argument) with \(a_{il,j}\) the unit projection of the two coordinate medians of \(\sigma_j\overline\Delta/\Delta\) for the independent difference on the ordered pair \(i,l\).
Take the reverse phase by conjugation and assign one on excluded pairs.
Use the weight \(|\Delta|^2\) on \([1/n,2\gamma_n]\) in modulus, where \(\gamma_n\downarrow0\) sufficiently slowly as in the [direction law](Yin_C_F0414_v1.md#directions).
On all but \(o(n^2)\) pairs the mass is \((2+o(1))/n\).
By (1) these phases are \(1+o(1)\) off \(o(n^2)\) pairs.
They depend only on the entry laws.

On a disjoint rectangle \(I,J\) consider the scalar matrix
\[
  Z(x)_{il}=\sum_j\big[\sigma_j\overline{(W_j)_{il}}\,v_{lj}(x)
                                 -(W_j)_{il}u_{ij}(x)\big] .
\]
The weights are arbitrary complex linear families in a fixed number of variables with coefficients specified independently of the rectangle.
For each fixed \(\epsilon>0\) and sufficiently small fixed \(\beta>0\) we claim, outside exponentially small probability, simultaneously in all complex parameters \(x\) and all real \(s>0\),
\[
   \nu_s(Z(x))\le\beta n
   \ \Longrightarrow\
       |u_{ij}(x)-a_{il,j}v_{lj}(x)|\le 100 n^4 s
                       \quad \text{off }\epsilon n^2\text{ pairs for each }j.      \tag{7}
\]
We give the uniformity argument since a net at the absolute scale of the weights is unavailable.

Fix one color, hold the others unchanged and make two independent copies on each edge of this color.
For fixed \(x,s\), on each good pair violating the displayed bound, the difference
\[
         |\sigma_j\overline\Delta\,v_{lj}(x)-\Delta u_{ij}(x)|
\]
exceeds \(5n^3s\) with probability at least \(c_0/(n\gamma_n^2)\).
Indeed at least one quarter of the tilted directions have the phase discrepancy above one tenth the tested distance by the [coordinate median argument](Yin_C_F0554_v1.md#validation).
This includes a zero value of \(v_{lj}\) directly.
Use the two length cutoffs and the tilted mass to remove the weight.

With failure bounded by \(\exp(-c_\epsilon n/\gamma_n^2)\), whenever the premise of many such violating pairs holds for any \(x,s\), the edges with difference above \(5n^3s\) contain a matching of size \(\lfloor \epsilon n/16\rfloor\).
Otherwise remove the endpoints of a maximal small matching.
At least \(\epsilon n^2/2\) violating good pairs remain and none has the indicated difference.
To justify simultaneity for the fitted coefficients, take another independent pair of copies at every edge.
For the violating parameters and cover selected on the first experiment, on the second at least \(c_\epsilon n/\gamma_n^2\) uncovered differences exceed the threshold with probability at least \(1/2\), by independent concentration.
Now condition on the two experiments up to independent swaps at each edge.
The possible sets of differences exceeding the threshold in both arrays number \(n^{O(1)}\) jointly, by the [fixed-parameter polynomial sign bound](Yin_C_F0409_v2.md#signs) applied to their squared moduli minus the squared threshold.
For strict exceedance sets, any equalities can be avoided by increasing \(s\) slightly while preserving the strict exceedances.
For a fixed pattern and cover, leaving all the large uncovered differences on the second side costs at most \(2^{-c_\epsilon n/\gamma_n^2}\), or is impossible if some pair is large on both sides.
There are at most \(2^{2n}\) covers.
This proves the claimed bound with a decreased constant.

Condition on the original two copies, using independent fair bits to choose each entry.
By the same sign bound the number of possible difference patterns is polynomial, so it suffices to use one prescribed matching of that size for each successful pattern.
Condition on all bits off this matching.
Restrict to the square on its row and column endpoints ordered so the matched pairs are diagonal.
Only these diagonal entries still vary.
If the rank premise in (7) holds, choose a scalar pivot on this square maximizing absolute determinant times \(((n+1)s)^{-k}\) at order \(k\), allowing the empty determinant.
Deleting a row and column gives inverse norm at most \(k/((n+1)s)\) on a nonempty pivot.
Thus \(k\le\beta n\) by the rank premise.
On every diagonal position outside its row and column index sets the Schur residual has modulus at most \((n+1)s\) by adjoining the position.
For prescribed pivot indices and the at most \(2k\) incident bits, the Schur prediction uses no further bits.
At most one of the two possibilities at each remaining diagonal position can meet the residual bound, by the matching discrepancy.
Equivalently the valid choice is strictly closer to the prediction than the other one.
Comparison of the squared distances after clearing the pivot determinant gives real polynomial signs in \(x\) of degree \(O(n)\).
Consequently at most \(n^{O(1)}\) assignments of the remaining bits are possible for these pivot specifications, by the same sign bound.
The total count, including the matching patterns, is at most
\[
            n^{O(1)}\sum_{k\le\beta n}\binom nk^2 2^{2k}.
\]
It is exponentially small relative to \(2^{\lfloor\epsilon n/16\rfloor}\) for small enough \(\beta\).
This proves (7).
The argument uses no bound on the linear coefficients or their condition numbers.

<a id="validation"></a>
## Validation of the site equations

We claim
\[
             Q_i K_j=a_{il,j}K_j P_l+O(\theta e^{o(n)})
                  \quad\text{for all }j\text{ off }o(n^2)\text{ ordered pairs}.     \tag{8}
\]

Work on one scalar channel position of (4) and denote the corresponding entries of \(Q_i K_j,K_jP_l\) by \(u_{ij},v_{lj}\), respectively.
To prove the assertion for this position it suffices to work on disjoint deterministic validation rectangles \(I,J\) of small fixed positive fractions.
Indeed a partition into a sufficiently large fixed number of equal cells loses an arbitrarily small fraction of pairs on the diagonal cell squares.
If the implication fails at some fixed pair fraction and fixed logarithmic loss \(\xi n\), we may therefore fix a rectangle, position and color where it fails with at least inverse polynomial probability on the earlier tests.
Take the fraction \(\epsilon\) in (7) smaller than half that violating fraction in units of \(n^2\).
A positive fraction of the sites remains outside \(I\cup J\).

Take \(2g+1\) conditionally independent members with the same data off the validation rectangle and its reflection.
Require all to be in this failure event.
On a training set \(L\) of \(k=\lfloor\kappa n\rfloor\) sites outside \(I\cup J\), use (4) on \(L,J\), divided for each member by its own \(\theta_a\).
The matrices
\[
                    \sum_j \sigma_j\overline{(W_j)_{L,J}}
                                 \operatorname{diag}_{l\in J}
                                            (v_{lj}^{(a)}/\theta_a)
\]
all have rows in the span of the \(gk\) rows of the common unreflected rectangles, modulo rank \(o(n)\) and norm \(e^{o(n)}\).
Thus the stack of any \(g+1\) of them satisfies the premise of (5) at \(u=e^{o(n)}\) since \(k\) is a fixed positive fraction.
On transposing (4) on \(I,L\), the same holds for the weights \(u_{ij}^{(a)}/\theta_a\) on \(I\), interchanging the two orientations.
All these training rectangles are independent arrays before imposing success.
Use (5) with its exceptional fraction sufficiently small relative to \(\epsilon\) and the rank allowance \(\beta\) in (7), then \(\kappa\) sufficiently small.

For the first collection of weights eliminate one member of a \(g+1\) tuple by dividing the relation in (5) by its largest coefficient.
Continue until \(g\) members remain.
By substitution, off at most \((g+1)\) times the chosen exceptional fraction of sites, every eliminated member is in the scalar span of these remaining ones up to error \(e^{o(n)}\), simultaneously over the \(g\) colors.
The coefficient costs in these substitutions are bounded by constants depending only on \(g\).
Do this independently for the second collection of weights.
Some member belongs to neither remaining list, since there were \(2g+1\) of them.
For this member the unscaled weights on both sides are linear combinations of the other members' weights up to \(\theta e^{o(n)}\) off the exceptional sites, with scalar coefficients of unrestricted size after incorporating the thresholds.

For each possible member the two families using the other members are specified without its own validation entries, conditionally on the shared data and those other members.
Apply (7) for all these possibilities.
In replacing the weights by their fits in the validation square of (4), the exceptional sites cost only their row or column counts in rank, and the errors elsewhere cost \(\theta e^{o(n)}\) in norm by the input bounds.
The chosen exceptional fraction makes the total lost rank fraction less than \(\beta\).
Thus (7) gives (8) with the stated \(\epsilon n^2\) pair exceptions in the rectangle, plus the pairs meeting exceptional sites.
These additional exceptions can be made smaller than \(\epsilon n^2\).
The logarithmic losses can be made below \(\xi n\), including the factor \(100n^4\).
The conditional exponential failures for (7) and the training failures in (5) cannot absorb the inverse polynomial probability of joint failures.
This contradiction proves (8) on the selected events after discarding events of smaller probability.
More explicitly for each fixed pair fraction and logarithmic loss the event of violation with the common tests has probability below \(n^{-5}\) eventually, since otherwise the preceding conditional comparison applies to a subsequence.
Let both tolerances decrease sufficiently slowly to retain positive probability together with the original failures.
All uses of conditional independence here concern the testing families before imposing the joint event, and do not require a selected set of member indices to be independent of that event.

<a id="channel"></a>
## Synchronizing the channel maps

Discard \(o(n)\) sites to leave a set of size \(n-o(n)\) on which every site has all but \(o(n)\) neighbors passing (8) in both directions and satisfying \(a_{il,j}=1+o(1)\) for every \(j\).
Use the maximum norm of the remaining blocks \(P_i,Q_i\) to normalize both lists at once.
This norm and its reciprocal are at most \(e^{o(n)}\) by the choice after (4).
Keep the normalized notation.
Uniformly on this set, \(Q_i-Q_{i'}=o(1)\) and \(P_l-P_{l'}=o(1)\).
For the first assertion use (8) at a common neighbor \(l\) and the lower margin for the horizontal noise stack, and for the second use a common neighbor \(i\) and the vertical margin.
At a reference site \(r\) we get \(K_jP_r-Q_r K_j=o(1)\).
Also \(K_0P_r-Q_r K_0=o(1)\).
Indeed replacing the two lists by constants in (4) costs an error tending to zero in singular measure, since the input singular laws are tight and discarded sites have rank cost \(o(n)\).
In this sense \(V-M\) tends to zero by (1), the diagonal assumption and the [singular count concentration](Yin_C_F0559_v1.md#shifts).
The noise terms after the replacement tend to zero in the same sense by the just obtained coefficient equations.
The constant drift discrepancy is repeated \(n\) times, proving the assertion.
By compactness and the [intertwining lemma](Yin_C_F0424_v1.md#pairs) the two normalized matrices are within \(o(1)\) of the same scalar identity of modulus tending to one.
In particular all retained blocks and inverses are uniformly bounded.

Write \(E_0=\theta e^{o(n)}\) in norm estimates, allowing fixed extra factors of \(e^{o(n)}\) and hence \(E_0=o(1)\).
Choose the reference \(r\) among the preceding sites.
At each retained \(i\) use a common good neighbor \(l\) of \(i,r\) and put
\[
       D_i=Q_r^{-1}Q_i,\qquad
       p_{ij}=a_{il,j}/a_{rl,j},\qquad p_{rj}=1 .
\]
Then \(p_{ij}=1+o(1)\) uniformly.
Using (8) in both directions and conjugacy of the phases gives
\[
 D_i K_j=p_{ij} K_j+O(E_0),\qquad
 K_j P_i P_r^{-1}=p_{ij}K_j+O(E_0),\qquad
                  P_i=D_i^{\mathsf T}P_r+O(E_0).                     \tag{9}
\]
For the last equality transpose the first one, use the fixed sign of \(K_j\), and use the vertical margin.
For any good pair \(i,l\), substitution into (8) gives
\[
       Q_r K_j=(a_{il,j}p_{lj}/p_{ij})K_j P_r+O(E_0).
\]
The reverse pair replaces the scalar by its reciprocal.
Since the scalar tends to one and \(K_jP_r\) has norm bounded below, it is \(1+O(E_0)\).
Consequently
\[
                   Q_r K_j=K_j P_r+O(E_0),\qquad
                   p_{ij}=a_{il,j}p_{lj}+O(E_0)                       \tag{10}
\]
on the good pairs.
Also \(P_i=P_rD_i^{\mathsf T}+O(E_0)\) by testing the difference from (9) after multiplication by each \(K_j\) on the left and using (9) and (10).
For this test both products give \(p_{ij}K_jP_r+O(E_0)\).

The [connected channel argument](Yin_C_F0421_v3.md#connectivity) now makes the phases independent of the color to the same precision, up to fixed reference factors.
Here are details without an anchored phase.
Choose a basis \(C_0\) of columns from all the noise matrices.
Let \(\Lambda_i\) be diagonal with the entry \(p_{ij}\) at each column from \(K_j\).
Then \(D_i=C_0\Lambda_i C_0^{-1}+O(E_0)\) by (9).
Use (4) multiplied on the left by \(Q_r^{-1}\), and apply the channel congruence by \(C_0^{-1}\).
Write \(K'_j=C_0^{-1}K_j C_0^{-\mathsf T}\), and \(B'=C_0^{-1}Q_r^{-1}K_0P_r C_0^{-\mathsf T}\).
The noise entries on both sides are scalar multiples of their \(K'_j\) up to \(O(E_0)\), by (9), (10) and the input bounds.
If all the noise entries at \(u,v\) vanish, its scalar site matrix gives the diagonal test
\[
             B'_{uv}(\Lambda_i)_{vv}
                       -(\Lambda_i)_{uu}(K'_0)_{uv}=O(E_0)
\]
off \(o(n)\) sites, since a diagonal with more large entries would violate the rank bound.
On a nonzero entry of \(K'_j\), \(j\ge1\), its two diagonal phases agree with \(p_{ij}\) up to \(O(E_0)\) by (9) and transposition.

Choose a new reference \(r_1\) after removing all the finite exceptional sets for the diagonal tests, meaning the union of the \(o(n)\) sets for the finitely many entries.
On any drift-only edge subtract the test at \(r_1\) times the ratio of the two phases at \(v\).
The ratios of \((\Lambda_i)_{uu}\) and \((\Lambda_i)_{vv}\) to their values at \(r_1\) agree up to \(O(E_0)\), using \((K'_0)_{uv}\ne0\).
The same holds on every noise edge.
The graph of nonzero entries of all \(K'_j\), including drift, is connected by strict expansion, since otherwise one component would give a proper coordinate subspace mapped to itself.
Thus for a unit scalar \(\lambda_i\)
\[
 \begin{split}
       &D_i=\lambda_i D_{r_1}+O(E_0),\qquad
                     p_{ij}=\lambda_i p_{r_1 j}+O(E_0),\\
       &P_i=\lambda_i P_{r_1}+O(E_0),\qquad
                     Q_i=\lambda_i Q_{r_1}+O(E_0),\\
       &Q_{r_1}K_j=K_jP_{r_1}+O(E_0),\qquad
                     \lambda_i=a_{il,j}\lambda_l+O(E_0)
                                           \quad\text{on good pairs}.             \tag{11}
 \end{split}
\]
For the second assertion of the first line each active color has some nonzero entry.
The first assertion of the last line follows by applying (9) and (10) at \(r_1\).
This also covers \(q=1\).

<a id="phase"></a>
## The site gauge is fixed by the laws

Choose one active color and use just its phases \(a_{il}\), with diagonal entries one.
Use the [deterministic gauge](Yin_C_F0554_v1.md#argument) for these phases.
That is, minimize the \(0.99\) quantile of \(|\alpha_i-a_{il}\alpha_l|\) over unit phases, and put \(Z_i\) equal to the unit projection of the two coordinate medians of \(a_{il}\alpha_l\) over \(l\).
Use fixed ties and \(D_n^2=\operatorname{diag}(Z_i)\) with a deterministic choice of square roots.
Since \(a_{il}=1+o(1)\) off \(o(n^2)\) pairs, the constant choice makes the quantile \(o(1)\).
A row of high density then shows at least \(0.97n\) minimizing phases are within \(o(1)\) of a single unit number.
Thus \(Z_i\) is within \(o(1)\) of the same number off \(o(n)\) sites, which preserves (1) by the second moment calculation in [the signed normalization](Yin_C_F0560_v1.md#argument).

By (11) the minimizing quantile is \(O(E_0)\).
As in [the median comparison](Yin_C_F0554_v1.md#gauge), the ratios \(\alpha_l/\lambda_l\) agree with a single unit scalar \(\mu\) at this precision on at least \(0.97n\) sites by using one common good row.
At every retained \(i\), all but \(o(n)\) neighbors satisfy the last equality of (11).
Hence \(Z_i=\mu\lambda_i+O(E_0)\) there by the coordinate medians.
Write \(\widehat M=I_n\otimes K_0+\sum_j \widehat W_j\otimes K_j\) with the cut diagonals.
Putting \(P_*=P_{r_1},\ Q_*=Q_{r_1}\) and using (4) yields
\[
     \widehat V (I_n\otimes P_*)\simeq(I_n\otimes Q_*)\widehat M,\qquad
        \widehat V=\tau\widehat M^{\mathsf T}.
\]
Indeed the two site multipliers in (4) are \(\overline\mu D_n^2\) on the retained sites, so multiply on the left and right by \(D_n^{-1}\) and cancel the scalar.
Use \(G=Q_*^{-1},\ R=P_*^{-1}\).
Then \(\widehat M R\simeq G\widehat V\) in sitewise channel notation and (11) gives \(K_jR-GK_j=O(E_0)\).
Multiply by \(G^{-1}\) and restore the cut diagonal entries at rank cost \(o(n)\) to obtain (3) with rank \(o(n)\) and norm error \(\theta e^{o(n)}\).
This contradicts the selected failures at fixed \(\delta\).
For the zero threshold the conclusion follows by taking a sequence of positive thresholds at each such size, since both inverses are bounded and the singular values are continuous.

## Current assessment

[Selected decision](#decision-phases-reviewed)

## Assessment history

### Decision phases-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:05 |
| status | open |
| reason | Training on separate rectangles and validating a finite family of weights give a proposed reduction from sample-dependent site matrices to deterministic phases and one channel pair. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Site comparison](#statement) | All quantifiers, both signs, singular input blocks, choice by the laws, stability of (1) and the relative tolerance including zero. |
| argument | [Rank precision](#argument) | Whole proof, starting with common events and the choice of a sequence of failures. |
| support | [Weights](#rectangle) | Uniform estimate on several scalar rectangles with arbitrary weights, including the normalization of all probes. |
| support | [Switches](#switch) | Simultaneous ordered-pair estimates with finite-parameter fits at every scale. |
| support | [Validation](#validation) | Conditional repetitions, selection of a common omitted member and passage to the constraints on most ordered pairs. |
| support | [Channels](#channel) | First qualitative and then relative control, including drift-only entries. |
| support | [Site phases](#phase) | A single diagonal unitary fixed by one law and transfer to the hatted equations. |
| support | [planar array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar question. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array laws, scaling and within-size independence. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion and both joint noise margins. |
| dependency | [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | Measurable failure witnesses. |
| dependency | [subsequence convention for numerical comparisons](Yin_C_F0558_v1.md#argument) | Contradiction and rank conventions. |
| dependency | [singular laws](Yin_C_F0397_v1.md#weak) | Tightness of the input singular laws. |
| dependency | [uniform leakage](Yin_C_F0399_v1.md#proof) | Upper bounds and stability outside discarded coordinates. |
| dependency | [uniform quadratic test](Yin_C_F0553_v1.md#quadratic) | Prototype for the uniform determinant test. |
| dependency | [cross-row coupling](Yin_C_F0399_v1.md#cross) | Fixed-accuracy Gaussian approximation on the capped set. |
| dependency | [deterministic gauge](Yin_C_F0554_v1.md#argument) | Weighted direction medians and deterministic phase selection. |
| dependency | [direction law](Yin_C_F0414_v1.md#directions) | Truncation range and tilted mass. |
| dependency | [coordinate median argument](Yin_C_F0554_v1.md#validation) | Phase discrepancy under the tilted measure. |
| dependency | [fixed-parameter polynomial sign bound](Yin_C_F0409_v2.md#signs) | Uniform switch patterns and Schur predictions. |
| dependency | [singular count concentration](Yin_C_F0559_v1.md#shifts) | Small singular measure of the signed error. |
| dependency | [intertwining lemma](Yin_C_F0424_v1.md#pairs) | Scalarity of exact intertwiners. |
| dependency | [connected channel argument](Yin_C_F0421_v3.md#connectivity) | Connecting channel coordinates by nonzero entries including drift. |
| dependency | [the signed normalization](Yin_C_F0560_v1.md#argument) | Preservation of the small mean distance. |
| dependency | [the median comparison](Yin_C_F0554_v1.md#gauge) | Uniform phase comparison up to a common scalar. |

### Decision phases-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:18 |
| status | proved |
| reason | The rectangular estimates and validation preserve the relative scale before the common site phases are chosen by one input law. Independent review confirms this fixed-evaluation implication, including sample-dependent site blocks and the zero endpoint. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Site comparison](#statement) | All quantifiers, both signs, singular input blocks, choice by the laws, stability of (1) and the relative tolerance including zero. |
| argument | [Rank precision](#argument) | Whole proof, starting with common events and the choice of a sequence of failures. |
| support | [Weights](#rectangle) | Uniform estimate on several scalar rectangles with arbitrary weights, including the normalization of all probes. |
| support | [Switches](#switch) | Simultaneous ordered-pair estimates with finite-parameter fits at every scale. |
| support | [Validation](#validation) | Conditional repetitions, selection of a common omitted member and passage to the constraints on most ordered pairs. |
| support | [Channels](#channel) | First qualitative and then relative control, including drift-only entries. |
| support | [Site phases](#phase) | A single diagonal unitary fixed by one law and transfer to the hatted equations. |
| support | [planar array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar question. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array laws, scaling and within-size independence. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion and both joint noise margins. |
| dependency | [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | Measurable failure witnesses. |
| dependency | [subsequence convention for numerical comparisons](Yin_C_F0558_v1.md#argument) | Contradiction and rank conventions. |
| dependency | [singular laws](Yin_C_F0397_v1.md#weak) | Tightness of the input singular laws. |
| dependency | [uniform leakage](Yin_C_F0399_v1.md#proof) | Upper bounds and stability outside discarded coordinates. |
| dependency | [uniform quadratic test](Yin_C_F0553_v1.md#quadratic) | Prototype for the uniform determinant test. |
| dependency | [cross-row coupling](Yin_C_F0399_v1.md#cross) | Fixed-accuracy Gaussian approximation on the capped set. |
| dependency | [deterministic gauge](Yin_C_F0554_v1.md#argument) | Weighted direction medians and deterministic phase selection. |
| dependency | [direction law](Yin_C_F0414_v1.md#directions) | Truncation range and tilted mass. |
| dependency | [coordinate median argument](Yin_C_F0554_v1.md#validation) | Phase discrepancy under the tilted measure. |
| dependency | [fixed-parameter polynomial sign bound](Yin_C_F0409_v2.md#signs) | Uniform switch patterns and Schur predictions. |
| dependency | [singular count concentration](Yin_C_F0559_v1.md#shifts) | Small singular measure of the signed error. |
| dependency | [intertwining lemma](Yin_C_F0424_v1.md#pairs) | Scalarity of exact intertwiners. |
| dependency | [connected channel argument](Yin_C_F0421_v3.md#connectivity) | Connecting channel coordinates by nonzero entries including drift. |
| dependency | [the signed normalization](Yin_C_F0560_v1.md#argument) | Preservation of the small mean distance. |
| dependency | [the median comparison](Yin_C_F0554_v1.md#gauge) | Uniform phase comparison up to a common scalar. |
| review | [Independent review](../audits/reviews/Yin_R_F0587_v1.md#finding) | Independent review of the validation rectangles, site phases and the two channel matrices. |
