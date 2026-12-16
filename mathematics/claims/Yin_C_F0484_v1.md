---
author: Yin
---

# Determinant limits despite a singular two-site input

<a id="statement"></a>
## A family of affine pencils and scalar polynomials

Fix \(1\le d\le6\), \(R=8\), \(\theta_j=(j-1)\pi/d\), and set
\[
 \begin{split}
    A_j&=R\begin{pmatrix}0&e^{i\theta_j}\\e^{-i\theta_j}&0\end{pmatrix},
      \qquad D=\operatorname{col}_{j=1}^d(I_2\otimes X_j-A_j\otimes I),\\
    L&=\begin{pmatrix}0&D^*\\D&I_{2d}\end{pmatrix},
         \qquad H=\binom{1}{X_1/R},\qquad Q=DH,\qquad F=Q^*Q .
 \end{split}
\]
The column notation denotes vertical stacking, and identities are amplified at the input size.
Take \(M=L\) of size \(a=2+2d\) or \(M=F\) of size \(a=1\).
Both have bounded inverses at the free standard semicircular tuple \(s\).
Both are singular at a common Hermitian tuple of size two with zero diagonals.
Use [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc), including arbitrary couplings across sizes.
Put
\[
       l_n=(an)^{-1}\log|\det M(W)|,\quad
       l=(\operatorname{tr}_a\otimes\tau)\log|M(s)|,\quad
       \Delta_{an}(M(W))=e^{l_n},\quad \log0=-\infty .
\]
Here \(\operatorname{tr}_a\) and the free trace \(\tau\) are normalized.
Use \(x_{ij}=(W_j)_{ii}\) in normalized units.

Under the average **raw** diagonal second moment bound
\[
                            \sup_n\sum_{i,j}\mathbb E|x_{ij}|^2<\infty , \tag{1}
\]
the following are exact thresholds for guarantees over all such arrays.

| Conclusion for either \(M\) | Range in this family |
| --- | --- |
| \(l_n\to l\) in probability, or \(\Delta_{an}(M(W))\to e^l\) in any specified positive finite absolute mean | \(d\ge2\) |
| \(\limsup_n l_n=l\) almost surely in every coupling | \(d\ge2\) |
| \(l_n\to l\) almost surely in every coupling | \(d\ge4\) |

Thus universal invertibility on finite Hermitian inputs is unnecessary even for the last guarantee.
With the weaker average **normalized** bound
\[
                        \sup_n n^{-1}\sum_{i,j}\mathbb E|x_{ij}|^2<\infty, \tag{2}
\]
the first two thresholds become \(d\ge3\).
The third guarantee holds at \(d=6\) and fails for \(d\le4\).
We leave this guarantee at \(d=5\) under (2) undecided here.

The ranges hold also with sizes restricted to either parity.
To disprove the first two guarantees we give eventual singularity almost surely for every coupling and convergence of every positive finite root moment to zero.
For failure of the last guarantee we give infinitely many singular sizes almost surely on both parities with independent sizes.
All failures allow centered entries.
One can replace singularity by \(0<\Delta_{an}(M(W))\le e^{-b_n}\) for arbitrary \(b_n\to\infty\) with a joint density.
This develops [the stopped path proposal](../ledger/Yin_L_F0080_v12.md#stopped) for [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions).

<a id="diagonals"></a>
## An exact diagonal test without moment bounds

Under just (L-off) and (D-trunc) take
\[
      \Lambda_n=\sum_i\mathbb P\{\max_j|x_{ij}|>4\},\qquad
      J_n=n^{-1}\sum_{i,j}\log^+|x_{ij}|,\qquad
      B_n=n^{-1}\sum_i\log^+\sqrt{\sum_j |x_{ij}|^2}.
\]
Here \(\log^+0=0\), and \(B_n\) uses the logarithm of the Euclidean length.
For \(d\ge3\), and also for \(d=2\) if \(\Lambda_n=O(1)\), in probability
\[
          l_n\to l\quad\Longleftrightarrow\quad J_n\to0,
                  \qquad l_n-l-4B_n/a\to0\quad(M=L).                 \tag{3}
\]
The same assertions hold almost surely in any given coupling for \(d=6\), and also for \(d\ge4\) when
\[
                      \sum_n (1+\Lambda_n)^2/n^2<\infty .             \tag{4}
\]
Infinite errors from singularity count as failures.
The forward and reverse implications for the scalar \(F\) need no explicit formula for its positive log excess.

<a id="proof"></a>
## Free, deterministic and site calculations

The lower identity block gives \(|\det L|=\det(D^*D)\) at finite size.
The same logarithm identity holds at \(s\) with **unnormalized** channel traces by the [Schur identity](Yin_C_F0394_v1.md#proof).
There each block of \(D\) expands by at least \(R-2\), since \(A_j/R\) is unitary and \(\|s_j\|=2\).
Since the first row of \(H\) is the identity, \(Q\) also has a lower bound.
Thus \(L\) and \(F\) are boundedly invertible there.
At \(X_j=A_j^{\mathsf T}\) the stacked equations annihilate \(v=e_1\otimes e_1+e_2\otimes e_2\) by transposition.
As \(H e_1=v\), both matrices in the statement are singular.

For \(d\ge2\) use the [left inverse estimates](Yin_C_F0483_v1.md#statement).
At each site for any two distinct colors \(j,k\) the sum of the two squared blocks with real diagonal values \(x,x'\) is
\[
       (x^2+(x')^2+2R^2)I_2-2x A_j-2x'A_k .
\]
Since \(|\cos(\theta_j-\theta_k)|\le\cos(\pi/d)\),
\(\|x A_j+x'A_k\|\le R\sqrt{1+\cos(\pi/d)}\sqrt{x^2+(x')^2}\).
Minimizing the resulting quadratic gives a lower bound \(R^2(1-\cos(\pi/d))I_2\).
The Moore–Penrose inverse of the two stacked blocks gives a left inverse with sum of the squared block norms at most \(2/(R^2(1-\cos(\pi/d)))<1/2\) throughout the indicated range \(2\le d\le6\).
At any site with all diagonal magnitudes at most four, each individual block expands by at least four.
Thus one can use \(\rho=1/2\), with expected number of exceptional sites at most \(\Lambda_n=o(n)\) by (D-trunc).

In the probability regimes of (3), with probability tending to one \(D\) has a left inverse \(K\) with \(\|K\|_{\rm HS}^2/n\) bounded in probability after extension by zero.
Select the fourth or last row of the estimates as applicable.
In the almost sure regimes use the first or second row.
Then the failure probabilities are summable, and on success the same normalized square with zero extension is bounded in expectation.
A left inverse of \(Q\) on each success is the first \(n\) rows of \(K\), since \(KD=I_{2n}\).

<a id="loss"></a>
## Negative tails and the distinction between the modes

Write \(Y=D\) or \(Q\), using the singular list on the domain.
By [weak convergence](Yin_C_F0397_v1.md#weak) for \(Y^*Y\) and continuity of the square root, the singular probabilities converge weakly almost surely.
Use \(1/n\) in every singular sum below, thus retaining the constant number of domain channels as the mass.
For \(t\ge0\) the negative log excess over \(t\) divided by \(n\) on success is bounded by
\[
          n^{-1}\sum_i(\log^-s_i(Y)-t)^+
               \le e^{-2t} n^{-1}\sum_i s_i(Y)^{-2}
               \le e^{-2t} n^{-1}\|K\|_{\rm HS}^2 .
\]
Indeed a left inverse maps the orthonormal left singular vectors to the right vectors divided by the singular values.
Hence this excess vanishes in probability as \(n\to\infty\) then \(t\to\infty\).

In the almost sure regimes \(s_{\min}(Y)\ge n^{-2}\) eventually almost surely by Markov's inequality and summability.
In both modes the negative sum divided by \(n\) tends to zero in probability since the free singular lists are supported above one.
In the almost sure regimes, clip the negative logarithms at \(2\log n\), including at zero.
The normalized clipped sum also tends to zero in probability.
Use [row-block concentration](Yin_C_F0186_v4.md#row-concentration) for this clipped test.
Changing an upper triangle row block affects a single input by rank at most two, so by expanding fixed products it affects \(Y\) by bounded rank.
Singular interlacing and the variation \(2\log n\) give differences bounded by \(C\log n/n\) for the normalized sum.
Thus deviations by a fixed \(\epsilon>0\) from the expectation cost at most \(2\exp(-c_\epsilon n/(\log n)^2)\) for \(n\ge2\).
Concentration in probability around a deterministic sequence and convergence in probability to zero force the sequence of expectations to tend to zero.
By summability the clipped sums tend to zero almost surely and eventually coincide with the original sums.
This also controls the positive singular logs of \(D^\dagger\), which on success are the negative singular logs of \(D\).

<a id="positive"></a>
## Recovering the diagonals from the positive logs

Say that a fixed channel sequence has negligible top sums if
\[
             n^{-1} F_{\lfloor\delta n\rfloor}(Y),\qquad
             F_k(Y)=\sum_{i=1}^k\log^+s_i(Y)
\]
with singular values in decreasing order and padded with zeros, vanishes in the specified mode as \(n\to\infty\) and then \(\delta\downarrow0\).
For probability use the limsup of probabilities above each positive tolerance.
For almost sure convergence use the pathwise limsup first.
With weak singular convergence to a compactly supported law this condition is equivalent to convergence of the normalized total positive logs to their limiting integral.
Indeed clipping above a fixed log threshold beyond the limiting support gives convergence of the clipped means.
Its excess is eventually contained in any fixed positive fraction of the top terms.
Conversely the top fraction contributes at most its clipped cap times the fraction plus the full excess.
Here and below all almost sure statements about fractions can be made first at a countable sequence decreasing to zero.

The [sum and product bounds](Yin_C_F0186_v37.md#argument)
\[
       F_k(U+V)\le k\log2+F_k(U)+F_k(V),\qquad
       F_k(UV)\le F_k(U)+F_k(V)
\]
preserve this property under fixed block operations.
Constant amplifications have it.
The zero-diagonal parts of all inputs have it almost surely by the [pathwise half power estimate](Yin_C_F0393_v1.md#paths), since \(\log^+u=o(u^{1/2})\) at infinity.
The diagonal matrices have the property together exactly when \(J_n\to0\).
Indeed the total count of entries exceeding one in modulus is \(o(n)\) almost surely by (D-trunc) and independent bounded differences for the normalized count.
Thus \(J_n\to0\) implies the property for both \(D\) and \(Q\).
By the negative tail result and the determinant identities,
\[
              l_n=\frac{2}{an}\sum_i\log s_i(Y),\qquad
                   Y=D\ (M=L),\qquad Y=Q\ (M=F),
\]
with the corresponding free identity, this suffices for \(l_n\to l\).

Conversely convergence of the logs gives negligible top sums for \(Y\) by subtraction of the negative part.
Every \(W_j\) is a compression of \(D\) to its first input channel and the first output channel of block \(j\).
For \(Y=Q\), use \(H=D^\dagger Q\) on success, and the negligible top sums of \(D^\dagger\) proved above.
Thus \(W_1\) has the property by taking the second coordinate of \(H\).
The first coordinate of the \(j\)-th block of \(Q\) equals \(W_j-e^{i\theta_j}W_1\).
Hence all inputs have the property in either case.
Failures of the inverse construction are eventually absent almost surely or have vanishing probability, according to the regime.
Subtracting the zero-diagonal parts now yields \(J_n\to0\).

For the formula for \(L\), put \(D_0=\operatorname{col}_j(I_2\otimes\operatorname{diag}W_j)\).
Its singular values are the diagonal row lengths in \(B_n\), each twice.
Only \(o(n)\) of these exceed one almost surely by the same count argument using threshold \(1/\sqrt d\).
Thus \(F_{\lfloor\delta n\rfloor}(D_0)/n=2B_n\) eventually for each \(\delta>0\).
The difference \(D-D_0\) has negligible top sums almost surely.
Applying the sum bound in both directions shows that the normalized top sum of \(D\) differs from \(2B_n\) by a vanishing error in the iterated limit, even if \(B_n\) is unbounded.
Subtracting this top sum from the total leaves the limiting positive integral in that limit, by clipping as before.
This proves the second assertion of (3).

Under (2) one has \(J_n\to0\) almost surely.
The expected average sum of \(\log^+|x_{ij}|\) vanishes by (D-trunc) and \(\log^+u=o(u^2)\).
Discard values of \(\log^+|x_{ij}|\) above \(3\log n\), an event of summable probability by (2), then use bounded differences as for the negative logs.
Under (1) we also have \(\Lambda_n=O(1)\).
This proves the asserted positive log convergence results, and the [root moment implication](Yin_C_F0385_v19.md#modes) gives every positive finite absolute mean of the root errors under (2) whenever convergence in probability was obtained.
In these regimes the positive singular log sums converge almost surely even when only the probability conclusion for the negative part is available.
The free singular values exceed one and the negative logs are nonnegative, giving \(\limsup l_n\le l\) almost surely.
From convergence in probability extract an almost surely converging deterministic subsequence by summable deviation probabilities, giving equality in any coupling and on either parity.

<a id="pairs"></a>
## Which two-site failures survive independence?

For \(d=1\) the tuple \(X_1=A_1^{\mathsf T}\) is a single real edge.
The [tree obstruction](Yin_C_F0464_v1.md#statement) applies to \(L,F\), both invertible at zero, and gives all the stated failures for this case.

For \(d=2,3\) under (1), let \(k=\lfloor n/\sqrt{\log n}\rfloor\) for large sizes.
Use zero diagonal and a distinguished set of \(k\) sites.
Outside it use independent real strict uppers with fair signs times \(1/\sqrt n\).
On pairs meeting both sets, take signed magnitude \(n^2\) with probability \(n^{-5}\), otherwise zero.
Inside the set use independent strict upper entries
\[
       (W_j)_{il}=\pm(A_j^{\mathsf T})_{12}
               \quad\text{with total probability }1/(nR^2),
\]
and otherwise zero, with fair signs and Hermitian reflection.
The desired pair is one with every prescribed entry at its positive sign and all other strict upper positions incident to its sites zero.

One such pair makes \(L,F\) singular by restriction.
For each candidate the probability is asymptotic to \((2nR^2)^{-d}\), as the other incident positions are zero with probability \(1-o(1)\).
Distinct pairs sharing a site are incompatible.
The sum of intersection probabilities over disjoint pairs of candidates is \(O(k^4 n^{-2d})\), by retaining just the two sets of prescribed nonzeros.
Thus the probability of at least one desired pair is at least \(c k^2 n^{-d}\) for all large sizes by the two-term inclusion bound.
This is nonsummable even on each parity for \(d=2,3\).
Use independent sizes to obtain the infinitely many failures under (1).

For (2) we use one fewer random edge on the same two sites.
Apply a fixed simultaneous unitary conjugation of the physical tuple \(A_j^{\mathsf T}\) by a unitary diagonalizing \(A_1^{\mathsf T}\).
Denote the results by \(B_j\).
They have the same singularity property by unitary equivariance, and \(|(B_j)_{12}|=R|\sin\theta_j|\), by using the normalized sum and difference of the two coordinate vectors as basis.
On the same \(k\)-set give each diagonal of color \(j\) the value \(\pm |(B_j)_{11}|\) with independent fair signs.
The two prescribed diagonal values are opposites by trace zero.
Use zero diagonals elsewhere.
For each nonzero \((B_j)_{12}\) use this entry with a fair sign and total probability \(1/(n|(B_j)_{12}|^2)\) inside the set, otherwise zero.
Use the rare \(n^2\) choice also inside the set on color one, where \(B_1\) is diagonal.
Keep the other laws as before, with all independent positions and colors.

For \(d=4\) the same pair estimate, now including the diagonal patterns with probabilities bounded below by a positive constant, gives a lower bound \(c k^2 n^{-3}\).
This proves the additional failure on both parities.
For \(d=2\) the mean count is at least \(c k^2/n\) by the same single pair estimate, which needs just one prescribed edge.
To bound the probability of missing all desired pairs, expose independent positions as in the [component count estimate](Yin_C_F0464_v1.md#count).
The count changes by at most two per entry.
Indeed a change can affect only isolated pairs meeting its endpoints in each configuration.
For strict uppers compare with absence for a variance bound of four times the probability of presence.
The exterior block is irrelevant.
Thus the variance budget is \(O(k+k^2/n+n^2 n^{-5})=O(k)\) including the diagonals.
The exponential estimate applied at the mean deficit gives probability at most \(\exp(-c' k^3/n^2)\) for large \(n\).
This is summable and smaller than every fixed inverse power.

In these pair constructions all strict uppers have second absolute moment \(1/n\).
Each exceptional pair has at least one endpoint in the distinguished set of size \(o(n)\).
Their fraction among all pairs tends to zero, proving (L-off).
The normalized diagonal entries are bounded, with nonzero values allowed only on that same set, giving (D-trunc) and (2).
Use ordinary fair signs times \(1/\sqrt n\) with zero diagonals at any initial sizes where needed.
The norm of either evaluated polynomial is bounded by a fixed polynomial in \(n\) on these supports.
Thus for the eventual failures at \(d=2\) every positive finite moment of the determinant root vanishes in the limit.

Use the [uniform perturbation](Yin_C_F0464_v1.md#smoothing) by bounded independent continuous noise for the density variants.
Each unperturbed support at fixed size is finite.
The noise size can be chosen deterministically positive, at most \(1/n\), preserving all upper bounds on the failure events in the form \(\Delta_{an}\le e^{-b_n}\) for \(L,F\) simultaneously by continuity.
The polynomial zero set has measure zero since both matrices are invertible at zero, giving strict positivity.
The variance rescaling preserves the strict upper assumptions and the diagonal bounds in their respective regimes, and the support bound remains polynomial.
Independent couplings may be retained.
This proves all the stated negative results.

## Current assessment

[Selected decision](#decision-colors-reviewed)

## Assessment history

### Decision colors-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:54 |
| status | open |
| reason | The inverse estimates control negative logarithms despite the singular two-site input. Positive logarithms detect large diagonals, and isolated pairs give the stated failures. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Thresholds](#statement) | Probability, root moments, upper limits, almost sure claims and exclusions under the two moment bounds. |
| argument | [The stacked system](#proof) | Free and finite identities, singular witness and all left inverse assumptions. |
| support | [Original diagonals](#diagonals) | Moment-free criteria in their stated regimes, including the offset for L. |
| support | [Negative logs](#loss) | Inverses and concentration of clipped negative logarithms. |
| support | [Positive logs](#positive) | Equivalences, diagonal offset, root moments and every coupling upper limit. |
| support | [Two sites](#pairs) | All negative ranges, both parities and smoothing. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Model, diagonal and strict upper tests. |
| dependency | [The stopped path proposal](../ledger/Yin_L_F0080_v12.md#stopped) | Strategy proposal only. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Affine pencil conclusions. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar conclusions. |
| dependency | [Schur identity](Yin_C_F0394_v1.md#proof) | Trace normalization and Schur determinant. |
| dependency | [Left inverse estimates](Yin_C_F0483_v1.md#statement) | Rows one, two, four and six of the table in their stated regimes. |
| dependency | [Weak convergence](Yin_C_F0397_v1.md#weak) | Almost sure weak convergence for the fixed Gram matrices. |
| dependency | [Row-block concentration](Yin_C_F0186_v4.md#row-concentration) | Row concentration with growing variation. |
| dependency | [Sum and product bounds](Yin_C_F0186_v37.md#argument) | Sum and product bounds on top logarithms. |
| dependency | [Pathwise half power estimate](Yin_C_F0393_v1.md#paths) | Half power on paths for zero-diagonal colors. |
| dependency | [Root moment implication](Yin_C_F0385_v19.md#modes) | Root moment transfer from probability under (2). |
| dependency | [Tree obstruction](Yin_C_F0464_v1.md#statement) | One-color case. |
| dependency | [Component count estimate](Yin_C_F0464_v1.md#count) | Conditional variance comparison and exponential estimate. |
| dependency | [Uniform perturbation](Yin_C_F0464_v1.md#smoothing) | Rescaling and deterministic choice of a small noise. |

### Decision colors-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:58 |
| status | proved |
| reason | Independent inspection confirms the thresholds under the raw bound, the stated normalized cases, diagonal tests and two-site obstructions. The five-color almost sure question under the normalized bound is left open here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Thresholds](#statement) | Probability, root moments, upper limits, almost sure claims and exclusions under the two moment bounds. |
| argument | [The stacked system](#proof) | Free and finite identities, singular witness and all left inverse assumptions. |
| support | [Original diagonals](#diagonals) | Moment-free criteria in their stated regimes, including the offset for L. |
| support | [Negative logs](#loss) | Inverses and concentration of clipped negative logarithms. |
| support | [Positive logs](#positive) | Equivalences, diagonal offset, root moments and every coupling upper limit. |
| support | [Two sites](#pairs) | All negative ranges, both parities and smoothing. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Model, diagonal and strict upper tests. |
| dependency | [The stopped path proposal](../ledger/Yin_L_F0080_v12.md#stopped) | Strategy proposal only. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Affine pencil conclusions. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar conclusions. |
| dependency | [Schur identity](Yin_C_F0394_v1.md#proof) | Trace normalization and Schur determinant. |
| dependency | [Left inverse estimates](Yin_C_F0483_v1.md#statement) | Rows one, two, four and six of the table in their stated regimes. |
| dependency | [Weak convergence](Yin_C_F0397_v1.md#weak) | Almost sure weak convergence for the fixed Gram matrices. |
| dependency | [Row-block concentration](Yin_C_F0186_v4.md#row-concentration) | Row concentration with growing variation. |
| dependency | [Sum and product bounds](Yin_C_F0186_v37.md#argument) | Sum and product bounds on top logarithms. |
| dependency | [Pathwise half power estimate](Yin_C_F0393_v1.md#paths) | Half power on paths for zero-diagonal colors. |
| dependency | [Root moment implication](Yin_C_F0385_v19.md#modes) | Root moment transfer from probability under (2). |
| dependency | [Tree obstruction](Yin_C_F0464_v1.md#statement) | One-color case. |
| dependency | [Component count estimate](Yin_C_F0464_v1.md#count) | Conditional variance comparison and exponential estimate. |
| dependency | [Uniform perturbation](Yin_C_F0464_v1.md#smoothing) | Rescaling and deterministic choice of a small noise. |
| review | [Independent review](../audits/reviews/Yin_R_F0488_v1.md#finding) | All assertions for L and F, including clipping, diagonal equivalences, the two parity restrictions and both counterexample regimes. |
