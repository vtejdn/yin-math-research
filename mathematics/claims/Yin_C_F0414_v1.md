---
author: Yin
---

# Small rank of two stacked row systems forces a sitewise relation

<a id="statement"></a>
## An implication allowing arbitrary diagonal blocks

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and zero-diagonal parts \(X_j\).
Fix \(q,g\), signs \(\sigma_j=\pm1\) and assume
\[
       \sum_j\mathbb E\|X_j-\sigma_j X_j^{\mathsf T}\|_{\rm HS}^2=o(n).
                                                                         \tag{1}
\]
Take deterministic phases \(p_{ij}\) of modulus one with
\[
                       \sum_{i,j}|p_{ij}-1|^2=o(n).
\]
Take \(q\)-square matrices \(K_j\), deterministic or jointly independent of the off-diagonal inputs, with fixed bounds
\[
          c\le\|K_j\|\le C,\qquad \sum_j K_j K_j^*\succeq c I_q .
\]
One may also specify the phases with the coefficients independently of the off-diagonal data, with the same deterministic error bounds.
Consider \(qn\)-square matrices \(U,V\) with arbitrary diagonal site blocks and off-diagonal site blocks
\[
       U_{il}=\sum_j \sigma_j \overline{(X_j)_{il}}K_j,\qquad
       V_{il}=\sum_j p_{lj}(X_j)_{il}K_j .                             \tag{2}
\]
Use \(\nu_t\) for the number of singular values strictly greater than \(t\).
In particular \(\nu_t(M)\le r\) means there is an approximation of rank at most \(r\) with operator norm error at most \(t\).

Fix \(a>0,\ r_n=o(n)\) and \(P_n\ge1\) with \(\log P_n=o(n)\).
Partition the sites deterministically into a fixed sufficiently large number \(m\) of cells of sizes differing by at most one.
There is an error bound \(r'_n=o(n)\) such that with probability tending to one the following holds simultaneously for all diagonal blocks.
Suppose \(\|U\|+\|V\|\le P_n\) and for each cell \(I\)
\[
           \nu_{\exp(-an)}
             \begin{pmatrix}U_{I,:}\\ V_{I,:}\end{pmatrix}
                                            \le q|I|+r_n .              \tag{3}
\]
There is a site diagonal \(D=\operatorname{diag}_i D_i\) with uniformly bounded blocks such that
\[
 \begin{split}
                   \nu_{\exp(-an/50)}(V-DU)&\le r'_n,\\
            \max_j\|D_i K_j-p_{ij}K_j\|&\le e^{-an/50}
                                            \quad\text{off } r'_n
                                                     \text{ sites}.     \tag{4}
 \end{split}
\]
All counts of sites with a stated exception bound mean at most that many.
The construction of \(D\) uses just the off-diagonal data and coefficients and phases.
In particular no independence of the diagonal blocks is required.
The number of cells can be any sufficiently large fixed integer, independent of \(a\).

<a id="rectangle"></a>
## A wide rectangle has few small singular values

The following fact will be used for a training group and for independent differences.
Let \(I,J\) be disjoint with \(|J|\ge n/20\) and \(|I|\le\alpha n\) for a sufficiently small fixed \(\alpha>0\) depending only on \(g\).
For the vertical stack \(Z\) of \(\overline{(X_j)_{I,J}}\), all but \(o(n)\) of its \(g|I|\) row singular values are at least \(e^{-o(n)}\) with probability tending to one, with deterministic error bounds.
The same is true with independent differences throughout and uniformly for deterministic choices of these groups, including subsets of the row group.
The assertion means a uniform probability bound for each choice.

To see this, fix a small \(\delta>0\).
Consider \(Z^*v\) for \(v\in\mathbb C^{g|I|}\) with at least \(\delta n\) entries of modulus at least one.
In some color there are at least \(\delta n/g\) such entries.
In each column indexed by \(J\) the scalar small-ball bound [at a good row](Yin_C_F0398_v1.md#proof), equation (6), applied after conjugation if necessary, gives probability at most \(1/20\) for modulus below a sufficiently small fixed \(\lambda_\delta>0\), on all but \(o(n)\) deterministic indices in \(J\).
Use half the threshold on the coefficients and a larger fixed factor on the output window in choosing \(\lambda_\delta\).
Condition on the other colors, and also on the subtracted copy for the difference test.
The required goodness concerns only the first copy, by (L-off).
The tested columns are independent by disjointness of the groups.

Apply the [copied-row count](Yin_C_F0398_v1.md#spread) to these \(|J|\) outputs.
For fixed \(I,J\) use a countable dense set with the spare thresholds.
If half the outputs are small for some center, its copied count is at most \(|J|/4\) with conditional probability at least \(1/2\) for the first witness, by Markov.
The interchange estimate costs \(e^{-|J|/32}\) against at most
\(\sum_{k\le2g|I|}\binom{8|J|}{k}\) patterns for the two real coordinates of both copies, by the real linear hyperplane count there.
Choose \(\alpha\) small enough to absorb this cost uniformly for \(|J|\ge n/20\), independently of \(\delta\).
Thus with probability tending to one \(\|Z^*v\|\ge c_\delta\sqrt n\) simultaneously for the stated vectors.

If at least \(\epsilon n\) row singular values lie below a small fixed \(\rho>0\), let \(Q\) project onto that left singular space.
For a standard complex Gaussian \(h\), at least \(\epsilon n/2\) diagonal entries of \(Q\) are at least \(\epsilon/(2g)\), by the trace and \(g|I|\le gn\).
At each such coordinate \(Qh\) has modulus at least \(\sqrt{\epsilon/(4g)}\) with probability at least \(e^{-1/2}\).
Thus for some fixed positive probability depending only on \(\epsilon,g\), at least \(\delta n\) entries exceed this threshold for sufficiently small \(\delta>0\), by the expected count.
At the same time one may impose \(\|Qh\|\le C_\epsilon\sqrt n\) by Markov.
After rescaling to modulus one this contradicts the preceding lower bound when \(\rho\) is sufficiently small in terms of \(\epsilon,g\).
Taking \(\epsilon\downarrow0\) sufficiently slowly proves the assertion.
Multiplication by the horizontal concatenation of \(\sigma_jK_j\) on each site gives the same conclusion for \(U_{I,J}\) and for the difference version.
Indeed the adjoint of the horizontal map is bounded below and the preimage condition of perpendicularity to the bad directions of \(Z^*\) on each channel costs \(o(n)\) dimensions.
This uses the lower bound for \(\sum_j K_jK_j^*\).

We use deterministic \(o(n)\) bounds in what follows.
If the probability of a violation exceeding \(\epsilon n\) in a specified count tends to zero for every fixed \(\epsilon>0\), one may choose such a bound by taking finitely many tests at a time and then letting the tolerance decrease sufficiently slowly.
We use this also for counts normalized by \(n^2\) and for violations intersected with another event.
All finite collections of cells and colors can share the bounds.

<a id="training"></a>
## Estimating the row transformation on separate columns

Order the \(m\) cells cyclically.
Take \(m\) sufficiently large that each cell size is at most \(\alpha n\) for large sizes and \(m\ge40\).
For each cell \(I\) take \(J\) to be the next \(\lfloor m/10\rfloor\) cells in the cycle and \(H=(I\cup J)^c\).
Both column groups have size at least \(n/20\).
Work for now with one cell.
Write \(U_0=U_{I,:},V_0=V_{I,:}\).
Use the rectangle estimate for \(U_{I,J}\).
Let \(Z_0\) be its inverse on the singular spaces above half the selected subexponential cutoff, extended by zero onto the remaining singular spaces and embedded in the columns \(J\) of the site array.
Then
\[
             U_0Z_0=1-Q_0,\qquad \operatorname{rank}Q_0=o(n),\qquad
                  L=V_0 Z_0,\qquad LQ_0=0.                           \tag{5}
\]
Here \(Q_0\) is the projection on the remaining left singular directions.
The matrix \(L\) uses only \(I,J\) cross entries and the prior coefficients and phases.
Its norm is subexponential outside probability tending to zero by the norm bound for \(Z_0\) and the second moments on the training cross.

If (3) holds with the norm hypothesis, multiply the stack on the right by \([Z_0,\ 1-Z_0 U_0]\), and subtract \(L\) times its upper block from its lower block.
This gives
\[
                \begin{pmatrix}1-Q_0&Q_0 U_0\\0&V_0-LU_0\end{pmatrix}.
\]
All product factors have subexponential bounds, and removing the upper right block costs rank \(o(n)\).
The leading projection contributes \(q|I|-o(n)\) unit singular values.
Consequently
\[
                       \nu_{\exp(-3an/4)}(V_0-LU_0)=o(n) .              \tag{6}
\]
Here and below conclusions about arbitrary diagonal choices use only implications on the uniform bound events.

<a id="cuts"></a>
## Disjoint cuts of the fitted transformation

Condition on the coefficients, phases and training entries.
The test (6) restricted to columns \(H\) involves only independent \(I,H\) cross entries.
Take disjoint \(A,B\subset I\) maximizing \(\nu_{\exp(-an/2)}(L_{A,B})\) in site blocks.
This depends only on the frozen data, using deterministic tie breaking.
Except on an event of probability tending to zero, whenever the restricted test holds, this maximum is \(o(n)\).

Indeed resample every entry of the cross from \(B\) to \(H\), keeping the rows from \(I\setminus B\) unchanged.
The two restricted tests, with the same deterministic rank bound in (6), are independent and identically distributed conditional on the data held fixed in this resampling.
If both succeed, subtract on the rows \(A\).
There is no change in \(V_{A,H}\), so
\[
                   L_{A,B}\big(U_{B,H}-U'_{B,H}\big)
\]
has a rank \(o(n)\) approximation at error \(2e^{-3an/4}\).
But for the difference factor all but \(o(n)\) row singular values are at least \(e^{-o(n)}\) with probability tending to one, uniformly in the frozen training data, by [the rectangle estimate](#rectangle).
If the maximizing count were at least \(\epsilon n\) for fixed \(\epsilon>0\), the product would have at least \(\epsilon n-o(n)\) singular values greater than \(e^{-an/2-o(n)}\).
Use the adjoint on the corresponding left singular space of the first factor, imposing orthogonality of the intermediate vector to the exceptional directions of the second.
This is a contradiction.
For explicit probability accounting, on the frozen event of a large maximizing count, the joint probability of the two successes bounds below the square of the conditional single probability by Jensen over the unchanged validation rows.
Equivalently the unconditional probability of this large count together with both successes is at least the square of the probability with just one success.
The probability with both tends to zero, proving the claim without a union over cuts.

We record the passage to diagonal blocks.
Set \(\lambda=e^{-an/5}\).
Over all square submatrices \(P=L_{A',B'}\) of scalar entries with disjoint **underlying row and column site sets**, maximize
\[
                            |\det P|\,\lambda^{-k},
                         \qquad k=\text{size of }P ,
\]
including the empty determinant one.
Choose the first maximum.
Write \(r\) for the preceding maximum cut count.
Every such submatrix has at most \(r\) singular values above \(e^{-an/2}\), by restriction.
If \(k>2r\), the product bound using \(\max(1,\|L\|)^r e^{-(k-r)an/2}\) gives a value below one for large \(n\).
Thus \(k\le2r=o(n)\) on the indicated events.

Subtract \(L_{:,B'}P^{-1}L_{A',:}\), or zero for empty \(P\).
Outside the at most \(2k\) sites used in the pivot, each off-diagonal site block of the residual has every entry of modulus at most \(\lambda\).
Indeed adjoining its row and column indices to the pivot preserves the disjointness of the two underlying sets and multiplies the absolute determinant by that modulus.
Use the diagonal blocks of this residual outside the pivot sites and zero on the pivot sites to form \(D_I\).
Thus \(L-D_I\) is a sum of a rank \(o(n)\) matrix and an error of norm at most \(qn\lambda\), counting all rows and columns on pivot sites as exceptional.
Set to zero any blocks of \(D_I\) with norm greater than \(\|L\|+1\).
There are only \(o(n)\) such blocks by that rank approximation and the singular value inequality, so the conclusion remains true and \(\|D_I\|\le e^{o(n)}\).
Use these choices for every training sample, even when a test fails.
They are determined solely by the frozen data.
By (6) we now have
\[
                \nu_{\exp(-an/6)}(V_0-D_I U_0)=o(n)                    \tag{7}
\]
on (3) and the norm bound, outside probability tending to zero.
Each step from the validation to all columns here uses the original (6) on all columns.

<a id="directions"></a>
## Reading phases from the remaining cross entries

Choose a common \(\eta_n\downarrow0,\ \eta_n\ge n^{-1/4}\) so that except for \(o(n^2)\) unordered pairs in all colors the normalized second moments above \(\eta_n\) are uniformly \(o(1)\), meaning \(n\mathbb E|x|^2\mathbf1_{\{|x|>\eta_n\}}=o(1)\) for \(x=(X_j)_{il}\).
This follows by (L-off).
For each such position form \(\Delta=x'-x\) with independent copies.
Use the [weighted direction law](Yin_C_F0405_v1.md#signs) of \(\theta=\Delta/|\Delta|\) with weight
\[
              |\Delta|^2\mathbf1_{\{1/n\le|\Delta|\le2\eta_n\}} .
\]
Its total mass is \((2+o(1))/n\) before normalization.
Choose \(t_{il,j}\) by taking the real and imaginary medians of \(\sigma_j\theta^2\) under this probability and projecting the resulting point to a nearest unit number, with a fixed tie choice.
Take these choices for the upper orientation, conjugating them for the reverse orientation.
This uses medians for that orientation too and gives \(t_{li,j}=\bar t_{il,j}\).
Set both to one on excluded pairs.

The resulting \(t_{il,j}\) tend to one off \(o(n^2)\) positions, with uniform errors tending to zero.
Indeed by (1), \(n\mathbb E|x-\sigma_j\bar x|^2=o(1)\) uniformly off such a set by Markov on the indices.
For differences the expectation doubles by centering.
The weighted mean of \(|\sigma_j\theta^2-1|^2\) is consequently \(o(1)\), proving the assertion for the medians.

On (7) restricted to \(H\), outside probability tending to zero,
\[
                 \|D_i K_j-p_{lj}t_{il,j}K_j\|\le e^{-an/12}           \tag{8}
\]
for each \(j\) and all but \(o(n^2)\) pairs \(i\in I,l\in H\).
Here \(D_i\) is the block of \(D_I\).
We prove this by switching entries of a single color on a matching.
All decisions of which pairs violate (8) are fixed under the training conditioning.

At an eligible violating pair, the weighted probability that
\(\|D_i K_j-p_{lj}\sigma_j\theta^2K_j\|> e^{-an/12}/10\)
is at least \(1/4\).
In fact, if at least \(3/4\) of the mass has discrepancy at most \(u=e^{-an/12}/10\), take one such point on the unit circle.
The other such points lie within \(2u/\|K_j\|\) of it.
The two coordinate medians lie in that coordinate box, so projection to a nearest unit number changes the distance from the chosen point to at most \(4\sqrt2 u/\|K_j\|\).
The triangle inequality would give (8).
Consequently for independent unweighted copies at this pair the probability of
\[
           \|p_{lj}\Delta K_j-\sigma_j\bar\Delta D_i K_j\|
                                                       >e^{-an/10}       \tag{9}
\]
is at least \(c'/(n\eta_n^2)\) for large sizes.
Indeed multiply the discrepancy by \(|\Delta|\ge1/n\) and use the weight upper bound \(4\eta_n^2\).

Suppose at least \(\epsilon n^2\) eligible pairs violate (8).
Test independent pairs of copies on the \(I,H\) cross for this color.
With probability tending to one there is a matching of size at least \(\epsilon n/8\) satisfying (9).
Otherwise endpoints of a maximal matching of smaller size cover all successes.
Deleting any such endpoints leaves at least \(\epsilon n^2/2\) eligible violations.
The probability of no success there is at most \(\exp(-c'\epsilon n/(2\eta_n^2))\), and the choices of deleted sets cost at most \(2^{2n}\).
This bound tends to zero uniformly in the indicated frozen data.

As in [the matching switch](Yin_C_F0412_v1.md#matching), assign independent fair bits to the pairs and make a second assignment by refreshing only the matching bits.
Keep the other colors fixed.
Conditional on the training data, the two tests (7) restricted to \(H\) both succeed with probability at least the square of the probability of one success, by conditioning also on the pair samples, the other colors and the shared bits, and using Jensen.
With probability tending to one at least \(\epsilon n/32\) matching choices differ, under the hypothesis of many violations.
The difference of the two tested matrices is supported on these matching blocks, each with norm greater than \(e^{-an/10}\) by (9).
This contradicts a rank \(o(n)\) approximation at tolerance \(2e^{-an/6}\) from the two successes.
Thus on the frozen event of many violations the conditional chance of (7) on \(H\) tends uniformly to zero.
This proves (8).

<a id="reverse"></a>
## Combining both orientations

Combine the \(m\) choices into \(D\).
For a site \(i\), exclude all sites of its own cell and its \(\lfloor m/10\rfloor\) neighboring cells in each direction.
At most \((1/m+1/5)n+O(m)\) sites are excluded.
For the remaining pairs both orientations are validation pairs.
On the successful implications, discard also a symmetric set of \(o(n^2)\) pairs so that (8) holds in both directions and all colors, and \(t_{il,j}=1+o(1)\) uniformly.
Delete \(o(n)\) sites of large discarded degree and those not satisfying \(p_{ij}=1+o(1)\) uniformly.
On the remaining graph, each retained site has more than \(2n/3\) neighbors for large \(n\).
In particular every retained site belongs to a triangle.

Fix a color \(j\).
For each retained \(i\) choose one neighbor \(l\) and put \(b_i=p_{lj}t_{il,j}\), so \(b_i=1+o(1)\) and \(\|D_iK_j-b_i K_j\|\le e^{-an/12}\).
For every neighbor \(l'\) we have
\[
                 |b_i-p_{l'j}t_{il',j}|\le 2e^{-an/12}/c .
\]
Thus for \(z_i=b_i/p_{ij}\) one has \(z_i z_l=1+O(e^{-an/12})\) on edges by the reverse orientation identity.
Multiplying two such products in a triangle and dividing by the third gives \(z_i^2=1+O(e^{-an/12})\).
Since \(z_i=1+o(1)\), this gives \(z_i=1+O(e^{-an/12})\) uniformly.
Consequently the second bound in (4) holds on the retained sites, where \(D_i\) is bounded by a fixed constant by \(\sum K_jK_j^*\succeq c I_q\).
One can set all blocks above a sufficiently large fixed bound to zero, using only the blocks themselves for this decision.
The change costs rank \(o(n)\).
Stacking (7) over the fixed number of row cells adds their rank bounds and increases the error by at most \(\sqrt m\).
This proves (4), with deterministic exception bounds as specified after the rectangular estimate.
The construction and all probability tests use finite choices and Borel matrix operations.

## Current assessment

[Selected decision](#decision-rows-reviewed)

## Assessment history

### Decision rows-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:13 |
| status | open |
| reason | The proposed argument fits a row transformation on disjoint columns, tests its cuts by resampling, and identifies the diagonal blocks by two orientations of the remaining edges. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Row systems](#statement) | Rank hypothesis on finitely many cells, arbitrary diagonal blocks and common site estimates. |
| argument | [Rectangle](#rectangle) | Uniform conditional estimate for a wide cross block and independent differences. |
| support | [Training](#training) | Truncated right inverse and rank bound transferred to all columns. |
| support | [Cuts](#cuts) | Validation resampling and a determinant pivot with disjoint site sets. |
| support | [Directions](#directions) | Weighted median test and switches on a large matching. |
| support | [Reverse orientation](#reverse) | Triangle products and the common bounded diagonal map. |
| dependency | [Inputs](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and (L-off). |
| dependency | [Row concentration](Yin_C_F0398_v1.md#proof) | Scalar translated bound (6) for good rows. |
| dependency | [Copied rows](Yin_C_F0398_v1.md#spread) | Linear hyperplane count, comparison and spare thresholds. |
| dependency | [Difference directions](Yin_C_F0405_v1.md#signs) | Uniform normalization of the weighted cutoff. |
| dependency | [Matching](Yin_C_F0412_v1.md#matching) | Resampling after seeing the copies, with conditional product probabilities. |

### Decision rows-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:17 |
| status | proved |
| reason | Independent validation and a maximum determinant cut reduce the row map to bounded site blocks. Independent review confirms the implication including the lower probability bound in the rectangle estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Row systems](#statement) | Rank hypothesis on finitely many cells, arbitrary diagonal blocks and common site estimates. |
| argument | [Rectangle](#rectangle) | Uniform conditional estimate for a wide cross block and independent differences. |
| support | [Training](#training) | Truncated right inverse and rank bound transferred to all columns. |
| support | [Cuts](#cuts) | Validation resampling and a determinant pivot with disjoint site sets. |
| support | [Directions](#directions) | Weighted median test and switches on a large matching. |
| support | [Reverse orientation](#reverse) | Triangle products and the common bounded diagonal map. |
| dependency | [Inputs](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and (L-off). |
| dependency | [Row concentration](Yin_C_F0398_v1.md#proof) | Scalar translated bound (6) for good rows. |
| dependency | [Copied rows](Yin_C_F0398_v1.md#spread) | Linear hyperplane count, comparison and spare thresholds. |
| dependency | [Difference directions](Yin_C_F0405_v1.md#signs) | Uniform normalization of the weighted cutoff. |
| dependency | [Matching](Yin_C_F0412_v1.md#matching) | Resampling after seeing the copies, with conditional product probabilities. |
| review | [Independent review](../audits/reviews/Yin_R_F0418_v1.md#finding) | All row estimates and the joint implication for arbitrary diagonal completions on each prescribed partition. |
