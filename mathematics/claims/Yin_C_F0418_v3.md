---
author: Yin
---

# Relative precision of the odd skew obstruction

<a id="statement"></a>
## Comparing the actual loss with a signed ratio

Use the [matrix polynomial or R1 setting](Yin_C_F0418_v2.md#statement) at an independent uniform planar level on a fixed positive-area bounded Borel patch, with (L-off), (D-trunc), centered off-diagonal entries of second absolute moment \(1/N\), and one monic irreducible block
\[
                  M=1+\sum_{j=1}^g B_j\otimes W_j .
\]
Use fixed block size \(q\) and active colors \(1,\ldots,g\), compact irreducible coefficient bounds and positive lower bounds on active norms.
Assume
\[
          d_N(\mathcal A,\sigma)\to0,\qquad
          S B_j=\sigma_j B_j^{\mathsf T}S,\qquad S^{\mathsf T}=-S
\]
for a fixed pattern, with \(S,S^{-1}\) bounded and Borel in the level.
Take \(K_j=S B_j\).
Fix the [square subsystem](Yin_C_F0421_v2.md#canonical) and impose the [nonzero entry bounds](Yin_C_F0415_v2.md#statement) with fixed positive margins.
These requirements can be imposed by further countable exhaustion.

For any [ordinary elimination](Yin_C_F0416_v1.md#statement) with the [second-index and restoration conclusions](Yin_C_F0417_v1.md#statement) and initial sites including all diagonal magnitudes above one, put
\[
             L(T)=M_{O,O}-M_{O,T}M_{T,T}^{-1}M_{T,O},\qquad O=T^c,
                             \qquad t(T)=s_1(L(T)).
\]
We use such choices independent of the level, including those from [the extended lists](Yin_C_F0419_v1.md#compatibility).
Use value one for an empty ordinary set or on a null event of failed invertibility.
All principal restrictions of this pencil are invertible almost surely by the [characteristic determinant argument](Yin_C_F0418_v1.md#statement).
In particular \(t(T)>0\).

Fix one such choice \(T_0\), \(b>0\) and \(0<\epsilon<b/4\).
Suppose along a subsequence there are events of probability bounded below positively on which \(t(T_0)\le e^{-bN}\).
The events may involve other variables.
There is a further subsequence and a second choice \(T\), independent of the level, with the following property on subevents still of probability bounded below positively.
Use the [deterministic gauge](Yin_C_F0412_v2.md#gauge) \(\widehat U\), and take
\[
       A=C\widehat U_O^* L(T)\widehat U_O,\qquad
                   k=\min(q|T|,q|O|).
\]
Here \(C\) uses the fixed rational subsystem formula in \(S,B_j\) and real scalar shifts \(d_j\) using only diagonals and deterministic data, tending to zero in probability in the ambient law.
Write \(\rho(A,k)\) for the [signed ratio through order \(k+1\)](Yin_C_F0422_v1.md#statement).
On the retained subevents,
\[
                e^{-\epsilon N}t(T_0)
                     \le \rho(A,k)\le e^{\epsilon N}t(T_0).             \tag{1}
\]
In addition for any two of the allowed ordinary choices, without the event assumption,
\[
                 \frac{\log^-t(T)-\log^-t(T_0)}{N}
                                  \longrightarrow0
                                       \quad\text{in probability}.      \tag{2}
\]
In (2) the two sets are evaluated on the same sample.
The assertion also holds on any other fixed block and patch with the same elimination and second-index conclusions there, without a sign condition.

<a id="intersection"></a>
## The same inverse on the common sites

For \(O_0=T_0^c\), let \(J=O_0\cap O\).
Both \(L(T_0)^{-1}\) and \(L(T)^{-1}\) restricted to \(J,J\) equal \((M^{-1})_{J,J}\).
No inclusion between the two eliminated sets is required.
For each fixed \(\alpha>0\), on \(t(T_0)\le e^{-\alpha N}\), write
\[
             L(T_0)^{-1}=t(T_0)^{-1}Y W^*+R
\]
using unit bottom right and left vectors of \(L(T_0)\).
Outside probability tending to zero the norm of \(R\) is at most \(e^{o(N)}\) by the second-index estimate, and both \(Y,W\) have norm at least \(e^{-o(N)}\) on \(J\).
Indeed [ordinary spread](Yin_C_F0416_v1.md#statement) at width one and each fixed small detection exponent gives a positive fraction of sites with detectable norm, whereas \(|T|=o(N)\) in probability.
Use a slowly decreasing detection exponent.
Consequently on this event
\[
                  t(T)^{-1}\ge\|(M^{-1})_{J,J}\|
                                  \ge t(T_0)^{-1} e^{-o(N)}
\]
outside vanishing probability, by subtracting the complementary norm.
Apply the argument also with the roles reversed and then let \(\alpha\) decrease to zero.
This proves (2).
For later use, on any event with \(t(T_0)\le e^{-bN}\) the two values agree up to factors \(e^{o(N)}\) in either direction after discarding vanishing probability.
All such rates can be chosen deterministically.

<a id="selection"></a>
## Conditioning at a positive quantile

Use the [relative alignment construction](Yin_C_F0421_v2.md#statement) with prescribed random threshold
\[
                     \theta=t(T_0)e^{\epsilon N/2},\qquad a=b/2 .
\]
The full joint law is prescribed before the second set \(T\) is chosen.
The construction uses the law and does not use the actual \(T_0\) as an initial set.
This matters since \(T_0\) can depend on off-diagonal entries.
Use all input colors and the required large diagonal sites as usual.
Use (2) on the new subsequence and restrict the events so that the estimates of the last paragraph hold there.
They still have probability bounded below positively.

Take two deterministic ordinary sites \(a_1,a_2\) as in [the preparation with a low-cost deletion list](Yin_C_F0418_v2.md#preparation), including the frame cost for the [full correction space](Yin_C_F0421_v2.md#ordinary).
This is possible by the same trace averaging since its dimension is \(o(N)\) in probability and it is defined before the choice of sites.
Keep the good mean defect requirement on \(a_1\).
Use the phase minimizer and second conjugation by the rotated medians there, with \(p_{i1}=1\).
Primes denote this combined deterministic gauge.
With \(n=N-2\) old sites including \(T\), put \(I=O\setminus\{a_1,a_2\}\).
We keep events where the pair is outside the reserved and eliminated sites, which costs vanishing probability.

Use [the conditional experiment](Yin_C_F0418_v2.md#conditional) for the bounded enlargement with identity channel multiplier, conjugating the ordinary coordinates by this combined gauge.
Write \(F_0\) for the old principal matrix with the extra coordinates, \(\widehat F\) for the full enlargement, and \(M_0\) for the original old pencil in the primed gauge.
The hat on \(\widehat F\) here means restoration of the pair.
The use of \(N\) for the fresh second moments and probe cutoff is as in [the enlargement proof](Yin_C_F0417_v1.md#restore).
The old size \(n\) is used for tests on \(M_0\), with real reciprocal rescaling of coefficients and inputs as in [the constraint argument](Yin_C_F0418_v2.md#constraints).

Retain frozen data with conditional probability bounded below positively for the restricted events.
In particular the countable old tests in the conditional experiment can be imposed with deterministic rates and summable failure budgets as there.
Use the old second-index bound, the bounds on the norm and offsets of the enlargement, spread on both sides, and the old norm retention and cap estimates as implications at each fixed positive exponent used in [the signed test](Yin_C_F0417_v1.md#signed).
The requirements on the full graph involving the restored entries can be imposed later in the ambient law.
All the underlying probabilities allow these additional restrictions with a remaining positive lower bound.
The fresh variables keep their independent laws when testing the conditional probability, even when the event itself depends on data other than the enlargement.

At each such frozen datum take a median \(t_*\) of \(t(T)\) under the conditional law restricted to the retained event.
It is positive and at most \(e^{-bN/2}\) for large sizes by (2) with the imposed rates.
Use the first lower quantile, measurable for example by testing distribution functions at rational thresholds.
The conditional probability **before** restricting to the event of
\[
                         s_1(\widehat F)\le t_*
\]
is bounded below positively by [lifting through the border](Yin_C_F0417_v1.md#border) and the half of the event with \(t(T)\le t_*\).
Retain from the event the other half with \(t(T)\ge t_*\), allowing both uses at equality.
It too has probability bounded below positively.
In particular the estimates below at precision \(t_*\) will be strong enough for this half, even for widely separated conditional scales.

By the [relative two-site test](Yin_C_F0407_v2.md#statement),
\[
             s_1(F_0)\le t_* e^{o(N)} .
\]
Moreover the \(q+1\) probe columns at \(a_1\) there have least singular value below \(t_*e^{o(N)}\) with probe probability tending to one.
These statements are uniform on the selected frozen sets.
At each fixed exponent they follow for every deterministic sequence of such data and thresholds, so any failure of uniformity would give a violating sequence.
Let the exponent tend to zero sufficiently slowly.
The old implications for capped vectors and spread apply since \(t_*\le e^{-bN/2}\).

<a id="rows"></a>
## Retaining relative precision through the two systems

Use \(O_*(t_*)\) for a norm at most \(t_* e^{o(N)}\) on the retained events.
Apply [the ordinary correction](Yin_C_F0417_v1.md#adjust) to both bottom vectors of \(F_0\) and extend through the eliminated sites exactly.
All the estimates there that use the residual are linear in it, with polynomial cost.
In the notation of the conditional experiment take
\[
          y=Y',\quad z=S^{-\mathsf T}\bar W',\qquad
                   A_1=S M_0,\quad U_1=\tau A_1^{\mathsf T},\quad\tau=-1 .
\]
Here \(Y',W'\) denote the corrected and extended vectors in the working gauge.
The ordinary norms of \(y,z\) are bounded above by a constant and below by an inverse polynomial, and there is no bound on \(T\).
We have
\[
    \|A_1y\|+\|U_1z\|+\|S L(T)'_{I,I}y_I\|
                     +\|(S L(T)'_{I,I})^{\mathsf T}z_I\|=O_*(t_*).
                                                                         \tag{3}
\]
The column conclusions for \(\binom{\omega K_j y_i}{\sigma_j\bar\omega K_j z_i}\) with weighted directions \(\omega\) hold at the same precision.
Indeed the channel multiplications are bounded and the correction changes ordinary blocks by \(O_*(t_*)\).
Each of the two separate projections has a \(q\)-column basis at inverse cost \(e^{\delta N}\) with probability bounded below for any sufficiently small fixed \(\delta>0\) by [the probe basis proof](Yin_C_F0407_v1.md#witnesses).

Apply [the volume argument](Yin_C_F0406_v4.md#graph) to these columns.
For a basis of the second projection at cost \(e^{\delta N}\) the volume of the whole basis is at least \(e^{-q\delta N}\).
On success of the small-value test for the next column the enlarged volume is \(O_*(t_*)\) by the bounded norms.
Thus the first projection differs from \(G\) times the second by at most \(O_*(t_*) e^{(q+1)\delta N}\), where \(G\) matches the two projections on the basis.
Choose the basis by averaging so the failure probability tends to zero.
A separate first-projection basis gives invertibility of \(G\) with inverse cost \(O(e^{\delta N})\) for small \(\delta\).
Indeed the projected comparison errors times the inverse basis cost tend to zero by the fixed upper exponent for \(t_*\).
Letting \(\delta\downarrow0\) sufficiently slowly gives subexponential norms and inverse norms, error \(O_*(t_*)\) and vanishing probe failure probability.
The median box argument incurs only a constant factor.
With a set \(F\supset T\) of \(o(n)\) old sites and the linear functions
\[
           T_i(G)=\left(\sum_j K_j^*K_j\right)^{-1}
                        \sum_j p_{ij} K_j^*G K_j,\qquad
                                 \mathcal T=\operatorname{diag}_i T_i(G)
\]
we obtain
\[
        \|\pi_{F^c}(y-\mathcal T z)\|=O_*(t_*),\qquad
         \max_{i\notin F,j}\|(K_jT_i(G)-p_{ij}G K_j)z_i\|=O_*(t_*).
                                                                         \tag{4}
\]
The median comparison uses success at conditional direction probability at least \(3/4\) for each color, discarding \(o(n)\) sites just as in the cited proof.

Use the capped vector \(v=\bar W'/r\) from [the original old equations](Yin_C_F0418_v2.md#constraints), with \(r\ge e^{-o(N)}\), covariance margin \(\kappa>0\) and cap \(L_0/\sqrt n\) on \(E_0\subset I\).
Then \(\|v_I\|\le e^{o(N)}\) and \(\|M_0^{\mathsf T}v\|=O_*(t_*)\).
Use [the relative frozen constraint bound](Yin_C_F0409_v2.md#statement) twice on these original equations.
Its high probability assertions hold in the unconditioned law for the old inputs and independent level.
All sets \(F\) are enumerated, so there is no conditioning on the set \(T\).
The threshold \(t_*\) itself need not be measurable in those row data.

First use the empty frozen row set and the family with site blocks
\((K_jT_i(G)-p_{ij}G K_j) S^{-\mathsf T}\) off each candidate \(F\), zero on \(F\).
This family is polynomial in the fixed number of real parameters of \(G\).
Its output on \(v\) has norm \(O_*(t_*)\) by (4).
The constraint bound for each fixed excess fraction \(\delta>0\) implies a count below \(\delta n\) at a threshold \(t_* e^{o(n)}\), increasing the error bound by the fixed reciprocal of its \(\gamma\).
Take a slowly decreasing excess fraction, keeping all new factors subexponential.
Thus after increasing \(F\) by \(o(n)\) sites
\[
                        \max_{i\notin F,j}
                         \|K_j T_i(G)-p_{ij}G K_j\|=O_*(t_*).           \tag{5}
\]

Next take \(A_c,U_c\) from \(A_1,U_1\) by setting each diagonal input of absolute value above one to zero.
Use the same fixed partition as in the original old constraints, so \(E_0\) off any cell \(J\) retains covariance margin \(\kappa/2\).
For each \(J,F\) use the polynomial family
\[
       \begin{pmatrix}
                  P_U(U_c)_{J,:}\\
                  P_A(A_c\mathcal T)_{J,:}
       \end{pmatrix} S^{-\mathsf T},
\]
where \(P_U\) annihilates exactly the sum of the ranges of \((U_c)_{J,F},(U_1)_{J,F}\) by orthogonal projection and \(P_A\) is defined likewise for \(A_c,A_1\).
These use only edges meeting \(J\), the diagonals and the independent specifications.
The columns on \(F\) vanish for every parameter and \(\|v_{F^c}\|\le e^{o(n)}\).
For actual \(F\) the remaining columns are unchanged by cutting.
Thus the outputs on \(v\) are
\[
             P_U(U_1z)_J/r,\qquad
             P_A\big((A_1y)_J+(A_1)_{J,F^c}
                                     (\mathcal T z-y)_{F^c}\big)/r ,
\]
of norm \(O_*(t_*)\) by (3)–(4) and the polynomial norm of the cut inputs outside negligible events.
Apply the same relative count, remove the right factor and undo the two projections at rank cost \(O(q|F|)\).
Multiplying the second row group by \(G^{-1}\) costs a subexponential factor.
This gives for every cell
\[
             \nu_{t_* e^{o(n)}}\begin{pmatrix}
                              (U_c)_{J,:}\\ (G^{-1}A_c\mathcal T)_{J,:}
                              \end{pmatrix}\le q|J|+o(n).               \tag{6}
\]
All threshold factors and rank allowances can be taken deterministic, leaving \(t_*\) as the only random part of the threshold.

<a id="finish"></a>
## Applying the relative channel and graph estimates

As in [the passage to a common channel](Yin_C_F0418_v2.md#channel), replace the off-diagonal blocks at \((i,h)\) of the second matrix in (6) by
\(\sum_j p_{hj}(W_j')_{ih}K_j\).
This costs rank \(o(n)\) from \(F\) and error \(O_*(t_*)\) elsewhere by (5).
The phase normalization gives mean square signed discrepancy \(o(n)\) for the zero-diagonal inputs and \(\sum_{i,j}|p_{ij}-1|^2=o(n)\).
The [simultaneous row comparison](Yin_C_F0414_v2.md#statement) therefore gives bounded \(D_i\) satisfying
\[
 \begin{split}
   \max_j\|D_iK_j-p_{ij}K_j\|&=O_*(t_*)\qquad\text{off }o(n)\text{ sites},\\
    \nu_{t_*e^{o(n)}}(G^{-1}A_c\mathcal T-\operatorname{diag}_i(D_i)U_c)
                                                       &=o(n).
 \end{split}
\]
Use again the real reciprocal rescaling to \(1/n\) second moments for the row comparison, removing it afterwards.
The thresholds are below a fixed exponential and the diagonal blocks and threshold choices are allowed simultaneously.
We used (5) once more to return to the cut product.

Now the [relative common map](Yin_C_F0415_v2.md#statement) applies.
It gives invertible \(R,G_1\) with subexponential norms and inverse norms.
With the vector estimate (4) on the ordinary sites, its conclusion yields
\[
 \begin{split}
       \|\pi_{I\setminus F'}(y-Rz)\|+\max_j\|K_jR-G_1 K_j\|
                                                   &=O_*(t_*),\\
      \nu_{t_*e^{o(n)}}\left((G_1^{-1}S R-S)\otimes 1_N+
                     \sum_j K_j\otimes(W'_j-\sigma_j W_j'{}^{\mathsf T})\right)
                                                   &=o(N)
 \end{split}
\]
with \(|F'|=o(n)\).
The last bound follows by restoring the cut diagonals and both sites at rank cost \(O(q|T|+q)\).
The vector bound uses only the ordinary norm of \(z\).
Normalize \(y_I,z_I\) together by the inverse of \(\|y_I\|\), a polynomial cost.
By (3) all the hypotheses of the relative alignment theorem hold, since on the retained events
\[
                      t_* e^{o(n)}\le t(T)e^{o(n)}
                              \le t(T_0)e^{o(n)}\le\theta
\]
for all sufficiently large sizes and all the finitely many costs.
We still have a positive lower probability after imposing the ambient high probability tests.

The graph of \(A\) on the full ordinary set is now within \(\theta e^{o(N)}\) of a maximal isotropic space of odd vertical dimension.
The ordinary part of \(A\) before subtracting the correction has polynomial norm and the correction has rank at most \(k\).
Here \(q|O|\) is even since \(S\) is skew invertible.
The signed ratio bound therefore gives
\[
               e^{-o(N)}\min(1,s_1(A))\le\rho(A,k)
                                         \le\theta e^{o(N)} .
\]
The norm and inverse norm of \(C\) are bounded, so (2) and the definition of \(\theta\) give (1).

## Current assessment

[Selected decision](#decision-relative-reviewed)

## Assessment history

### Decision relative-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:08 |
| status | open |
| reason | The common compression of the inverse permits two independent choices of the construction from the same laws. Conditional medians and the uniform estimates carry the precision of the first value to a signed minor ratio. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative obstruction](#statement) | Subsequence events, new choice and comparison to the original first value. |
| argument | [Intersection](#intersection) | Full proof beginning with the common inverse and invariance of normalized loss. |
| support | [Quantile](#selection) | Conditional probability and relative probe test. |
| support | [Both rows](#rows) | Extended vectors, polynomial families and projections of all large columns. |
| support | [Channel and graph](#finish) | Restoring the actual inputs and transfers to the signed ratio. |
| dependency | [Block setting](Yin_C_F0418_v2.md#statement) | Monic blocks, sign convention and independent levels. |
| dependency | [Subsystem](Yin_C_F0421_v2.md#canonical) | Choice of a rational channel formula. |
| dependency | [Common channel map](Yin_C_F0415_v2.md#statement) | Nonzero entry condition, relative scales and vector conclusion. |
| dependency | [Ordinary elimination](Yin_C_F0416_v1.md#statement) | Width-one spread on both sides. |
| dependency | [Second index](Yin_C_F0417_v1.md#statement) | Bound on the complementary inverse. |
| dependency | [Extended construction](Yin_C_F0419_v1.md#compatibility) | Same conclusions at the enlarged lists. |
| dependency | [Invertibility](Yin_C_F0418_v1.md#statement) | Characteristic determinant on all principal restrictions. |
| dependency | [Gauge](Yin_C_F0412_v2.md#gauge) | Deterministic physical gauge. |
| dependency | [Signed ratio](Yin_C_F0422_v1.md#statement) | Both polynomial comparisons. |
| dependency | [Relative alignment](Yin_C_F0421_v2.md#statement) | Preparation from the joint law and odd approximation on the ordinary set. |
| dependency | [Full space](Yin_C_F0421_v2.md#ordinary) | Frame to protect at deletion. |
| dependency | [Two sites](Yin_C_F0418_v2.md#preparation) | Low row costs and the two deterministic gauges. |
| dependency | [Conditional rows](Yin_C_F0418_v2.md#conditional) | Selection on positive probability events and old tests. |
| dependency | [Restoration](Yin_C_F0417_v1.md#restore) | Normalization and the permitted positions. |
| dependency | [Constraints](Yin_C_F0418_v2.md#constraints) | Cap, old equations and the cell partition. |
| dependency | [Signed test](Yin_C_F0417_v1.md#signed) | Norm retention, cap and covariance under extension. |
| dependency | [Lifting](Yin_C_F0417_v1.md#border) | Singular comparison to the enlarged matrix. |
| dependency | [Two-site precision](Yin_C_F0407_v2.md#statement) | Both implications at the conditional median. |
| dependency | [Correction](Yin_C_F0417_v1.md#adjust) | Linear residual costs and ordinary norm bounds. |
| dependency | [Probe bases](Yin_C_F0407_v1.md#witnesses) | Separate bases at each fixed small exponent. |
| dependency | [Recovery](Yin_C_F0406_v4.md#graph) | Volume and median comparisons. |
| dependency | [Polynomial tests](Yin_C_F0409_v2.md#statement) | All thresholds with projected exceptional columns. |
| dependency | [Stacked systems](Yin_C_F0418_v2.md#channel) | Replacement of noise blocks. |
| dependency | [Relative row bound](Yin_C_F0414_v2.md#statement) | Uniform comparison including arbitrary diagonal blocks. |

### Decision relative-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:12 |
| status | proved |
| reason | The shared inverse comparison and the conditional quantile justify the second elimination. Independent inspection verifies the precision of the rank and vector estimates and the two-sided comparison with the signed ratio. The opening sentence spells out the reviewed uniform level convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative obstruction](#statement) | Subsequence events, new choice and comparison to the original first value. |
| argument | [Intersection](#intersection) | Full proof beginning with the common inverse and invariance of normalized loss. |
| support | [Quantile](#selection) | Conditional probability and relative probe test. |
| support | [Both rows](#rows) | Extended vectors, polynomial families and projections of all large columns. |
| support | [Channel and graph](#finish) | Restoring the actual inputs and transfers to the signed ratio. |
| dependency | [Block setting](Yin_C_F0418_v2.md#statement) | Monic blocks, sign convention and independent levels. |
| dependency | [Subsystem](Yin_C_F0421_v2.md#canonical) | Choice of a rational channel formula. |
| dependency | [Common channel map](Yin_C_F0415_v2.md#statement) | Nonzero entry condition, relative scales and vector conclusion. |
| dependency | [Ordinary elimination](Yin_C_F0416_v1.md#statement) | Width-one spread on both sides. |
| dependency | [Second index](Yin_C_F0417_v1.md#statement) | Bound on the complementary inverse. |
| dependency | [Extended construction](Yin_C_F0419_v1.md#compatibility) | Same conclusions at the enlarged lists. |
| dependency | [Invertibility](Yin_C_F0418_v1.md#statement) | Characteristic determinant on all principal restrictions. |
| dependency | [Gauge](Yin_C_F0412_v2.md#gauge) | Deterministic physical gauge. |
| dependency | [Signed ratio](Yin_C_F0422_v1.md#statement) | Both polynomial comparisons. |
| dependency | [Relative alignment](Yin_C_F0421_v2.md#statement) | Preparation from the joint law and odd approximation on the ordinary set. |
| dependency | [Full space](Yin_C_F0421_v2.md#ordinary) | Frame to protect at deletion. |
| dependency | [Two sites](Yin_C_F0418_v2.md#preparation) | Low row costs and the two deterministic gauges. |
| dependency | [Conditional rows](Yin_C_F0418_v2.md#conditional) | Selection on positive probability events and old tests. |
| dependency | [Restoration](Yin_C_F0417_v1.md#restore) | Normalization and the permitted positions. |
| dependency | [Constraints](Yin_C_F0418_v2.md#constraints) | Cap, old equations and the cell partition. |
| dependency | [Signed test](Yin_C_F0417_v1.md#signed) | Norm retention, cap and covariance under extension. |
| dependency | [Lifting](Yin_C_F0417_v1.md#border) | Singular comparison to the enlarged matrix. |
| dependency | [Two-site precision](Yin_C_F0407_v2.md#statement) | Both implications at the conditional median. |
| dependency | [Correction](Yin_C_F0417_v1.md#adjust) | Linear residual costs and ordinary norm bounds. |
| dependency | [Probe bases](Yin_C_F0407_v1.md#witnesses) | Separate bases at each fixed small exponent. |
| dependency | [Recovery](Yin_C_F0406_v4.md#graph) | Volume and median comparisons. |
| dependency | [Polynomial tests](Yin_C_F0409_v2.md#statement) | All thresholds with projected exceptional columns. |
| dependency | [Stacked systems](Yin_C_F0418_v2.md#channel) | Replacement of noise blocks. |
| dependency | [Relative row bound](Yin_C_F0414_v2.md#statement) | Uniform comparison including arbitrary diagonal blocks. |
| review | [Independent review](../audits/reviews/Yin_R_F0422_v3.md#finding) | Invariance of the normalized loss and comparison on positive subevents, without any uniform lower threshold. |
