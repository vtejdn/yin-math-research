---
author: Yin
---

# A sharp diagonal second moment test for stacked equations, on any set of sizes

<a id="statement"></a>
## Three different universal conditions

Use the [stacked family](Yin_C_F0484_v1.md#statement), now for any fixed \(d\ge1\).
Take \(R\ge8\) fixed, large enough when \(d\ge2\) that \(R^2(1-\cos(\pi/d))>2\).
For \(d\le6\) one may keep \(R=8\).
Explicitly use selfadjoint letters and put
\[
 \begin{split}
   A_j&=R\begin{pmatrix}0&e^{i\theta_j}\\e^{-i\theta_j}&0\end{pmatrix},
            \qquad \theta_j=(j-1)\pi/d,\\
   D&=\operatorname{col}_{j=1}^d(I_2\otimes X_j-A_j\otimes I),\qquad
     L=\begin{pmatrix}0&D^*\\D&I_{2d}\end{pmatrix},\\
   H&=\binom{1}{X_1/R},\qquad Q=DH,\qquad F=Q^*Q .
 \end{split}
\]
Amplify constants by the physical identity.
For \(M=L\) of size \(a=2+2d\) or \(M=F\) of size \(a=1\), write
\[
       l_n=(an)^{-1}\log|\det M(W)|,\qquad
       l=(\operatorname{tr}_a\otimes\tau)\log|M(s)|,\qquad
       \Delta_{an}(M(W))=e^{l_n}.
\]
Use \(\log0=-\infty\), normalized traces and free standard semicirculars \(s\).
Both free evaluations \(M(s)\) are boundedly invertible.

Fix an arbitrary infinite set \(\mathcal N\) of sizes.
Take deterministic \(0\le b_n\le Cn\).
Over the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc) impose
\[
                      \sum_{i,j}\mathbb E|(W_j)_{ii}|^2\le b_n        \tag{1}
\]
in normalized units.
There is no common law requirement.
In the following table each row gives a necessary and sufficient condition for a guarantee over this class.
Take every limit and series along \(\mathcal N\).

| Guarantee | Condition |
| --- | --- |
| \(l_n\to l\) in probability | \(d\ge3\), or \(d=2\) and \(b_n/\sqrt n\to0\) |
| \(\limsup l_n=l\) almost surely in every coupling | \(d\ge3\), or \(d=2\) and \(\liminf b_n/\sqrt n=0\) |
| \(l_n\to l\) almost surely in every coupling | \(\displaystyle\sum_{n\in\mathcal N}(n^{2-d}+b_n^2 n^{1-d})<\infty\) |

In the first row one may equivalently ask for convergence of the roots to \(e^l\) in any specified positive finite absolute mean, or for \(\mathbb P\{\det M(W)\ne0\}\to1\).
In the last row one may equivalently ask for eventual invertibility almost surely in every coupling.
In the middle row one may equivalently ask for infinitely many invertible sizes almost surely in every coupling.
These equivalences concern guarantees over the class, allowing all the atomic laws there.
The positive assertions apply to both \(M\)'s simultaneously.

In particular, on all sizes or on either parity, bounded \(b_n\) gives thresholds \(2,2,4\) for the three rows.
For \(b_n=Cn\), \(C>0\), the thresholds are \(3,3,5\), settling the five-color case left open under the normalized moment bound.
At four colors almost sure convergence is guaranteed precisely for \(\sum b_n^2/n^3<\infty\).
On powers of two with bounded \(b_n\) the threshold for almost sure convergence drops to three.
These are specific classifications in [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions).

For every negative answer the counterexample can use centered entries and simultaneous singularities of \(L,F\).
For the last row use independent sizes.
All negative convergence answers also hold if we require densities on the strict uppers and exact invertibility almost surely at every size, replacing simultaneous singularities by
\[
                       0<\Delta_{an}(M(W))\le e^{-u_n}                \tag{2}
\]
for both matrices on the same events, with any prescribed \(u_n\to\infty\).
This last alternative makes no assertion of a density on constrained diagonals.

<a id="proof"></a>
## From the left inverse to the logarithm

The [two-site calculation](Yin_C_F0484_v1.md#proof) applies for this \(d,R\).
Free invertibility uses only \(R>2\).
The two rows of colors \(j,k\) with arbitrary real diagonal values give a stacked Gram matrix bounded below by \(R^2(1-\cos(\pi/d))I_2\) for \(d\ge2\).
Thus the sum of squared block norms of the corresponding left inverse is at most \(2/(R^2(1-\cos(\pi/d)))<1\).
Use the [estimate for repeated sites](Yin_C_F0486_v1.md#statement).
The expected number of sites having a diagonal of magnitude greater than \(R/2\) is at most \(4b_n/R^2\), and is also \(o(n)\) by (D-trunc).

For \(d\ge3\), on the success event supplied there, \(D\) has a left inverse \(K\) with \(\mathbb E[\|K\|_{\rm HS}^2\mathbf1_{\rm success}]\le C'n\).
Failure has probability tending to zero, at most \(C'(n^{2-d}+b_n^2 n^{1-d})\).
For \(d=2\) on any subsequence with \(b_n/\sqrt n\to0\), failure has probability tending to zero and the normalized square \(\|K\|_{\rm HS}^2/n\) extended by zero is bounded in probability.
In all cases the first \(n\) rows give a left inverse of \(Q\).

Use the [negative logarithm argument](Yin_C_F0484_v1.md#loss) and [positive logarithm argument](Yin_C_F0484_v1.md#positive), whose estimates apply at these fixed dimensions and scale.
For clarity, \(l_n\) is \(2/(an)\) times the singular log sum of \(Y=D\) or \(Q\), respectively, and the same identity holds with the free channel trace.
The singular lists on their domains converge weakly almost surely by the [Gram comparison](Yin_C_F0397_v1.md#weak), and the free lists are supported above one.
The positive log sums with normalization \(1/n\) converge almost surely under (1).
Indeed the [zero-diagonal half power](Yin_C_F0393_v1.md#paths) handles each off-diagonal part, and the positive diagonal log sums divided by \(n\) vanish almost surely using (D-trunc), (1), clipping at \(3\log n\) and bounded differences.
These bounds pass to the fixed polynomials by the top sum inequalities.
This proves the almost sure upper bound in every coupling.

In the first row's positive regimes the negative tails vanish in probability, since on success the log excess beyond \(t>0\) divided by \(n\) is at most \(e^{-2t}\|K\|_{\rm HS}^2/n\).
Thus \(l_n\to l\) in probability and the [root moment implication](Yin_C_F0385_v19.md#modes) applies under (1).
In the positive regimes of the second row this convergence in probability holds along a deterministic subsequence.
Extract a further almost surely convergent subsequence by summable bounds and use the upper bound to conclude.
In the last row success is eventual by summability, and \(s_{\min}(Y)\ge n^{-2}\) eventually almost surely by Markov's inequality.
The negative sum divided by \(n\), clipped termwise at \(2\log n\), concentrates with summable deviations by changing one upper row block at a time, as in the negative logarithm argument.
Convergence in probability to zero therefore gives almost sure convergence, and the clipping is eventually immaterial.
This proves all upper assertions, including invertibility since \(l\) is finite.

<a id="construction"></a>
## Two possible costs of a joint singularity

At \(d=1\) the one-edge [tree construction](Yin_C_F0464_v1.md#statement) with zero diagonals gives eventual simultaneous failure as in the [earlier pair examples](Yin_C_F0484_v1.md#pairs).
For \(d\ge2\) use either of the following two versions of that pair construction.
Take \(2\le k=k_n=o(n)\) on the sizes of interest and zero diagonals outside a distinguished \(k\)-set.
Use fair signs times \(1/\sqrt n\) on strict uppers wholly outside it and signed magnitude \(n^2\) with probability \(n^{-5}\), otherwise zero, across the cut.
Use independent entries in each color and across colors, always with Hermitian reflection and equal probabilities on opposite signs.

* For cost \(q=d\) keep all diagonals zero.
  Inside the set, each strict upper of color \(j\) takes the two signed values of \((A_j^{\mathsf T})_{12}\) with total probability \(1/(nR^2)\), and zero otherwise.
* For cost \(q=d-1\) take \(B_j\) the simultaneous conjugates of \(A_j^{\mathsf T}\) diagonalizing \(A_1^{\mathsf T}\) by the sum and difference basis.
  Then \(|(B_j)_{12}|=R|\sin\theta_j|\).
  Inside the set use signed diagonals of magnitude \(|(B_j)_{11}|\).
  The total diagonal second moment is at most \(dR^2 k\), so use this version only when \(dR^2 k\le b_n\).
  For \(j>1\) each internal strict upper takes the two signed versions of \((B_j)_{12}\) with total probability \(1/(n|(B_j)_{12}|^2)\), and zero otherwise.
  Use the rare \(n^2\) law for internal strict uppers of color one.

Use only sufficiently large sizes, filling unused sizes with fair signs times \(1/\sqrt n\) above zero diagonals.
All strict uppers have second absolute moment \(1/n\).
Exceptional pairs have fraction \(o(1)\), proving (L-off), and (D-trunc) follows by the size of the distinguished set.
For an ordered-by-index pair in that set, require exactly the first tuple or its conjugate on that pair in the respective versions, with all other incident off-diagonals zero.
The probability lies between \(c n^{-q}\) and \(C' n^{-q}\).
Indeed all required nonzero diagonals have a prescribed sign with constant probability and the other incident entries are absent with probability \(1-o(1)\).
Such an isolated pair forces both singularities by the two-site calculation and equivariance under simultaneous conjugation.

Events for different pairs sharing a site are incompatible.
The sum of intersection probabilities of disjoint pairs is \(O(k^4 n^{-2q})\), by retaining the required nonzero edges.
The second moment bound for the pair count, or Cauchy–Schwarz with its indicator of positivity, therefore gives
\[
            \mathbb P\{\text{at least one such pair}\}
                               \ge c'\min(1,k^2 n^{-q}).                \tag{3}
\]

<a id="lower"></a>
## Matching each negative regime

For \(d=2\) when the first row fails, \(b_n\ge\epsilon\sqrt n\) on an infinite subsequence for some \(\epsilon>0\).
Take \(q=1\) and \(k=\lfloor c_0\sqrt n\rfloor\) there with \(0<c_0<\epsilon/(dR^2)\).
By (3) the simultaneous failure probabilities are bounded below by a fixed positive constant.
This contradicts each first-row guarantee.
If the second row fails use the same choice at all sufficiently late sizes in \(\mathcal N\).
Couple the events to contain a common event of positive probability, by comparing one uniform random number to the individual probabilities and taking conditional samples inside and outside the events at each size.
This preserves each entire size law, hence the required within-size independence.
On that event the upper limit is \(-\infty\) and invertibility is eventually absent.

For the last row first suppose \(\sum n^{2-d}=\infty\).
Use \(q=d\).
Choose \(\delta_n\downarrow0\) sufficiently slowly that \(n\delta_n\to\infty\) and
\(\sum\delta_n^2 n^{2-d}=\infty\).
For example partition the divergent sum into successive finite blocks with sums at least one and take \(1/\sqrt j\) on block \(j\), enlarged to at least \(n^{-1/2}\).
With \(k=\lfloor n\delta_n\rfloor\), (3) gives a divergent sum of failure probabilities.

If instead \(\sum n^{2-d}<\infty\) but \(\sum b_n^2 n^{1-d}=\infty\), use \(q=d-1\).
This case has \(d\ge3\).
Choose \(0<\delta_n\le1\) tending to zero so slowly that \(\sum\delta_n^2 b_n^2 n^{1-d}=\infty\), by the same block argument.
Take \(k=\lfloor\delta_n b_n/(dR^2)\rfloor\), using only sizes with \(k\ge2\).
This is \(o(n)\) by the assumed bound on \(b_n\).
The terms discarded contribute only \(O(\sum n^{1-d})<\infty\), and on the retained sizes rounding costs at most a constant factor.
Since \(q\ge2\), \(k^2 n^{-q}\to0\).
Thus (3) again gives divergence.
In both cases independence across sizes yields simultaneous singularities infinitely often almost surely along \(\mathcal N\).
This proves sharpness for the third row.

For the absolute continuity alternative, use the [small independent perturbation](Yin_C_F0464_v1.md#smoothing) just on strict uppers, leaving every diagonal unchanged.
Add a positive deterministic multiple, at most \(1/n\), of independent variables uniform on the disk of radius \(\sqrt{2/n}\), restoring the variances by the corresponding common rescaling of the strict uppers.
This preserves all entry hypotheses and (1).
Conditional on the diagonals the determinants are nontrivial polynomials in the real coordinates of the strict uppers.
For \(d\ge2\), at zero strict uppers (1) of the left inverse estimate gives a positive lower bound for \(D\) and hence full column rank of \(Q\), regardless of diagonals.
For \(d=1\) the diagonals are zero and zero substitution works directly.
Therefore these polynomials are nonzero almost surely by iterated one-variable root counting.
At each fixed size the original supports are finite, so continuity permits a deterministic noise multiplier small enough to give the upper bound in (2) for both matrices on all original failure events, uniformly over the bounded noise.
For \(d=1\) use the discrete tree construction before adding this noise.
The desired couplings may be used first on the discrete inputs and then extended by independent perturbations.
The negative convergence conclusions persist since \(l\) is finite for each matrix.

## Current assessment

[Selected decision](#decision-series-reviewed)

## Assessment history

### Decision series-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:10 |
| status | open |
| reason | The left inverse probabilities give one series on any prescribed set of sizes. Zero-diagonal and diagonalized pair constructions test its two summands separately. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp thresholds](#statement) | The family, size set, diagonal budget, all modes, invertibility and counterexample regimes. |
| argument | [Positive implications](#proof) | Free lower bound, almost sure upper bound, log and root limits, eventual success. |
| support | [Two-site inputs](#construction) | Raw and diagonalized versions, second moments and probabilities. |
| support | [Necessity](#lower) | Choices of sizes and site counts, coupling, both divergent series and perturbation. |
| dependency | [Stacked family](Yin_C_F0484_v1.md#statement) | Earlier examples and the five-color question. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular hypotheses and normalization. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Affine determinant question. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar prescribed determinant question. |
| dependency | [Two-site calculation](Yin_C_F0484_v1.md#proof) | Free invertibility, pair bound and singular witness. |
| dependency | [Estimate for repeated sites](Yin_C_F0486_v1.md#statement) | Quantitative estimates for stacked equations and two-color regime. |
| dependency | [Negative logarithm argument](Yin_C_F0484_v1.md#loss) | From inverse bounds to negative log tails and clipped concentration. |
| dependency | [Positive logarithm argument](Yin_C_F0484_v1.md#positive) | Polynomial top sum argument and trace normalizations. |
| dependency | [Gram comparison](Yin_C_F0397_v1.md#weak) | Almost sure weak convergence for Gram matrices. |
| dependency | [Zero-diagonal half power](Yin_C_F0393_v1.md#paths) | Half power on zero-diagonal input paths. |
| dependency | [Root moment implication](Yin_C_F0385_v19.md#modes) | All positive root moments under (1). |
| dependency | [Tree construction](Yin_C_F0464_v1.md#statement) | One-color construction. |
| dependency | [Earlier pair examples](Yin_C_F0484_v1.md#pairs) | Two-site patterns and incident entries. |
| dependency | [Small independent perturbation](Yin_C_F0464_v1.md#smoothing) | Density perturbation restricted to strict uppers. |

### Decision series-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:14 |
| status | proved |
| reason | Independent inspection confirms the three exact universal conditions, including the five-color case and the thresholds on sparse sets of sizes. Both costs in the divergence construction are matched by centered arrays. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp thresholds](#statement) | The family, size set, diagonal budget, all modes, invertibility and counterexample regimes. |
| argument | [Positive implications](#proof) | Free lower bound, almost sure upper bound, log and root limits, eventual success. |
| support | [Two-site inputs](#construction) | Raw and diagonalized versions, second moments and probabilities. |
| support | [Necessity](#lower) | Choices of sizes and site counts, coupling, both divergent series and perturbation. |
| dependency | [Stacked family](Yin_C_F0484_v1.md#statement) | Earlier examples and the five-color question. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular hypotheses and normalization. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Affine determinant question. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar prescribed determinant question. |
| dependency | [Two-site calculation](Yin_C_F0484_v1.md#proof) | Free invertibility, pair bound and singular witness. |
| dependency | [Estimate for repeated sites](Yin_C_F0486_v1.md#statement) | Quantitative estimates for stacked equations and two-color regime. |
| dependency | [Negative logarithm argument](Yin_C_F0484_v1.md#loss) | From inverse bounds to negative log tails and clipped concentration. |
| dependency | [Positive logarithm argument](Yin_C_F0484_v1.md#positive) | Polynomial top sum argument and trace normalizations. |
| dependency | [Gram comparison](Yin_C_F0397_v1.md#weak) | Almost sure weak convergence for Gram matrices. |
| dependency | [Zero-diagonal half power](Yin_C_F0393_v1.md#paths) | Half power on zero-diagonal input paths. |
| dependency | [Root moment implication](Yin_C_F0385_v19.md#modes) | All positive root moments under (1). |
| dependency | [Tree construction](Yin_C_F0464_v1.md#statement) | One-color construction. |
| dependency | [Earlier pair examples](Yin_C_F0484_v1.md#pairs) | Two-site patterns and incident entries. |
| dependency | [Small independent perturbation](Yin_C_F0464_v1.md#smoothing) | Density perturbation restricted to strict uppers. |
| review | [Independent review](../audits/reviews/Yin_R_F0491_v1.md#finding) | All probability, absolute mean, every-coupling and invertibility guarantees, the sharp negative constructions and the density alternative. |
