---
author: Yin
---

# Comparing two row systems uniformly down to zero scale

<a id="statement"></a>
## Relative precision after fitting a diagonal transformation

Take exactly the [stacked row setting](Yin_C_F0414_v1.md#statement) with its mean signed discrepancy (1), coefficient bounds, phases \(p_{ij}\) and deterministic partition.
Thus in site blocks, off the diagonal,
\[
       U_{il}=\sum_j \sigma_j \overline{(X_j)_{il}}K_j,\qquad
       V_{il}=\sum_j p_{lj}(X_j)_{il}K_j .
\]
Use \(\nu_t\) for the count of singular values strictly above \(t\) and \(s_k^\downarrow\) for decreasing order, padded by zeros.
Fix \(a>0,\ r_n=o(n)\) and \(P_n\ge1\) with \(\log P_n=o(n)\).
There exist deterministic \(r'_n=o(n)\) and \(L_n\ge1\) with \(\log L_n=o(n)\), and a uniformly bounded site diagonal matrix \(D=\operatorname{diag}_i D_i\) using just the coefficients, phases and off-diagonal entries, with this property.
With probability tending to one, simultaneously for **every** \(0\le t\le e^{-an}\) and all diagonal blocks with \(\|U\|+\|V\|\le P_n\), the tests
\[
             \nu_t\begin{pmatrix} U_{I,:}\\ V_{I,:}\end{pmatrix}
                           \le q|I|+r_n\qquad\text{for every cell }I      \tag{1}
\]
imply
\[
 \begin{split}
                   \nu_{L_n t}(V-DU)&\le r'_n,\\
            \max_j\|D_i K_j-p_{ij}K_j\|&\le L_n t
                                        \qquad\text{off }r'_n
                                                      \text{ sites}.    \tag{2}
 \end{split}
\]
Here the number of nearly equal cells is any sufficiently large fixed integer as in the cited setting.
The same \(D\) works at all the scales in (1).
In the proof \(t e^{o(n)}\) denotes \(t\) times a deterministic subexponential bound, so it means zero at \(t=0\).

<a id="cuts"></a>
## Testing a scale determined by the training columns

Fix one cell \(I\), with the [training columns](Yin_C_F0414_v1.md#training) \(J\) in the next \(\lfloor m/10\rfloor\) of the \(m\) cells in cyclic order and \(H=(I\cup J)^c\).
Use \(U_0=U_{I,:},V_0=V_{I,:}\).
On events of probability tending to one, with the truncated inverse \(Z_0\) of \(U_{I,J}\) embedded in the full column sites and \(L=V_0Z_0\), we have
\[
    U_0 Z_0=1-Q_0,\qquad LQ_0=0,\qquad \operatorname{rank}Q_0=o(n),
                    \qquad \|Z_0\|+\|L\|\le e^{o(n)} .
\]
This uses the [wide rectangle estimate](Yin_C_F0414_v1.md#rectangle).
The choices are independent of the entries on \(I,H\) conditional on the prescribed coefficients and phases.
Multiplying the stack in (1) by \([Z_0,\ 1-Z_0U_0]\) and subtracting \(L\) times the upper block from the lower gives
\[
               \begin{pmatrix}1-Q_0&Q_0 U_0\\0&V_0-LU_0\end{pmatrix}.
\]
The rank approximation from (1) has error \(t e^{o(n)}\) after these operations, below one for all large \(n\).
Deleting the upper right block costs \(\operatorname{rank}Q_0\) or less in rank.
The upper left block contributes \(q|I|-\operatorname{rank}Q_0\) unit singular values.
Thus for a deterministic \(r=o(n)\),
\[
                      s_{r+1}^\downarrow(V_0-LU_0)\le t e^{o(n)}.        \tag{3}
\]

For fixed \(\delta>0\), write \(h=\lceil\delta n\rceil\) and let
\[
                 u=\max_{A,B\subset I,\ A\cap B=\varnothing}
                                      s_h^\downarrow(L_{A,B}).
\]
This uses only the training data.
For every fixed \(\epsilon>0\), with probability tending to one,
\[
       u>0\quad\Longrightarrow\quad
                 s_{r+1}^\downarrow((V_0-LU_0)_{:,H})>u e^{-\epsilon n}.
                                                                         \tag{4}
\]
Indeed choose the first maximizing cut.
If the contrary weak inequality holds, resample the rows from \(B\) to \(H\).
Both tests use the same training value \(u\) and the same cut.
Conditional on the training data and the unchanged validation entries the trials are independent with equal probability.
Thus the probability of \(u>0\) and two successes bounds below the square of the probability with a single success.
Subtract on \(A\).
This gives a rank at most \(2r\) approximation with error at most \(2u e^{-\epsilon n}\) to
\[
                         L_{A,B}(U_{B,H}-U'_{B,H}).
\]
By the rectangle estimate for differences, uniformly for the selected row set conditional on training, the second factor has all but \(o(n)\) row singular values at least \(e^{-o(n)}\) outside probability tending to zero.
Thus at least \(h-o(n)\) singular values of the product are at least \(u e^{-o(n)}\), by the [cut argument](Yin_C_F0414_v1.md#cuts) on the adjoint.
This is impossible on the two successes for large \(n\).
The proof gives (4) without a union over cuts or thresholds.

<a id="pivot"></a>
## Recovering a diagonal matrix at the scale of the cut

Choose \(\delta,\epsilon\downarrow0\) sufficiently slowly in (4).
This gives a training value \(u\) for \(h=o(n)\) with \(u\le t e^{o(n)}\) whenever (3) holds, outside probability tending to zero.
Use square submatrices \(P=L_{A',B'}\) of scalar entries whose underlying row and column sites are disjoint.
If \(u>0\), put \(\lambda=(qn+1)u\) and maximize
\[
                              |\det P|\lambda^{-k}
\]
over their orders \(k\), including the empty value one.
If the chosen order is positive, every entry of \(P^{-1}\) has modulus at most \(1/\lambda\) by deleting a row and a column.
Thus \(s_{\min}(P)\ge\lambda/k>u\), which implies \(k<h\) by the maximizing cut bound and restriction.
At \(u=0\) use a largest order nonzero minor of the indicated kind, also of order below \(h\), and put \(\lambda=0\).
In all cases use deterministic tie choices.

Subtract the rank-\(k\) matrix \(L_{:,B'}P^{-1}L_{A',:}\) from \(L\), with the zero convention at order zero.
Every remaining off-diagonal entry outside the pivot sites has modulus at most \(\lambda\), by adjoining its row and column to the pivot and using the determinant formula.
For \(\lambda=0\) this follows by maximal order.
Thus retaining the diagonal site blocks of the difference outside the pivot sites and zeros elsewhere gives \(D_I\) with
\[
                      L-D_I=\text{rank }o(n)+\text{error of norm }
                                                            \le qn\lambda.
\]
Indeed all rows and columns on pivot sites cost at most \(4qk\) in rank.
Set blocks of \(D_I\) with norm exceeding \(\|L\|+1\) to zero.
Since \(qn\lambda<1\) on the retained tests for large sizes, there are only \(o(n)\) such blocks there, by singular value comparison.
All these choices use training data also when the tests fail.
Combining (3) and the product with \(U_0\) yields, for deterministic \(r_1=o(n)\),
\[
                  s_{r_1+1}^\downarrow(V_0-D_IU_0)\le t e^{o(n)} .     \tag{5}
\]

<a id="validation"></a>
## A training quantile for the phase comparison

Use the [direction medians](Yin_C_F0414_v1.md#directions) \(t_{il,j}\) at the same good positions as there.
They are deterministic, \(t_{li,j}=\bar t_{il,j}\), and tend uniformly to one off \(o(n^2)\) pairs.
Fix a color \(j\), and let \(w\) be the \(\lceil\delta n^2\rceil\)-th largest of
\[
                       \|(D_I)_i K_j-p_{lj}t_{il,j}K_j\|
\]
over the good pairs \(i\in I,l\in H\), padded by zeros.
Again this is known from training.
For every fixed \(\epsilon,\delta>0\), with probability tending to one,
\[
       w>0\quad\Longrightarrow\quad
           s_{r_1+1}^\downarrow((V_0-D_IU_0)_{:,H})>w e^{-\epsilon n}. \tag{6}
\]
In fact at each of the at least \(\delta n^2\) indicated pairs for \(w>0\), with weighted direction probability at least \(1/4\),
\[
                 \|(D_I)_i K_j-p_{lj}\sigma_j\theta^2 K_j\|>w/10 .
\]
Otherwise the coordinate median box and nearest unit projection as in the cited direction proof would give discrepancy at most \((1+4\sqrt2)w/10<w\).
Thus on unweighted independent copies at that pair the difference of the validation blocks in this color has norm greater than \(w/(10n)\) with probability at least \(c/(n\eta_n^2)\), by the lower length \(1/n\), upper length \(2\eta_n\) and mass of the weighted law.
As in the direction proof, with probability tending to one a matching of size at least \(\delta n/8\) meets this difference test.
Indeed otherwise deleting at most \(\delta n/4\) endpoints covers all successes, at probability cost bounded by \(2^{2n}\exp(-c\delta n/(2\eta_n^2))\).
Switch independent fair choices on this matching as in [the matching switch](Yin_C_F0412_v1.md#matching).
The two successes of the contrary weak inequality with \(w>0\) have joint probability at least the square of the single probability, using the same shared data and Jensen's inequality.
With probability tending to one on \(w>0\) at least \(\delta n/32\) matching choices differ.
Each gives a separate singular value above \(w/(10n)\) for the difference.
The two successes would give a rank at most \(2r_1\) approximation at error \(2w e^{-\epsilon n}\), proving (6).

Taking \(\delta,\epsilon\downarrow0\) slowly, (5)–(6) give the discrepancy bound \(t e^{o(n)}\) off \(o(n^2)\) pairs, for each cell and color.
Now apply [the combination of both orientations](Yin_C_F0414_v1.md#reverse).
In detail, after discarding \(o(n)\) sites, each site has more than \(2n/3\) neighbors available in both orientations with these bounds and both \(t_{il,j},p_{ij}\) uniformly \(1+o(1)\), also using \(p_{lj}=1+o(1)\).
Fixing a neighbor for each \(i\) gives \(b_i=p_{lj}t_{il,j}\) differing from the same expression for any of its neighbors by at most \(t e^{o(n)}\), using the active norm lower bound.
The unit numbers \(z_i=b_i/p_{ij}\) have \(z_i z_l=1+O(t e^{o(n)})\) on neighbor pairs by conjugacy.
Every retained site belongs to a triangle, yielding \(z_i^2=1+O(t e^{o(n)})\).
Since \(z_i=1+o(1)\), division by \(1+z_i\) gives \(z_i=1+O(t e^{o(n)})\), with no root loss.
Thus \(D_i=(D_I)_i\) satisfies the second bound of (2) on these sites.
By the lower bound on \(\sum_j K_jK_j^*\) these blocks are bounded by a fixed constant.
Set any blocks above that bound to zero using only their norms.
This costs rank \(o(n)\) on the event.
Stack (5) over the fixed number of cells, adding rank costs and multiplying the maximum error by at most \(\sqrt m\).
All steps used events independent of the choice of \(t\) and diagonal blocks, with deterministic rates selected by taking finitely many accuracies at a time.
This proves (2).

## Current assessment

[Selected decision](#decision-relative-reviewed)

## Assessment history

### Decision relative-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:52 |
| status | open |
| reason | Validation compares with singular values and directional quantiles chosen before the independent entries. The pivot bound uses the inverse entries and therefore retains the relative scale. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative rows](#statement) | Single transformation, all scales and all diagonal blocks. |
| argument | [Training cut](#cuts) | Full proof starting from the truncated inverse. |
| support | [Pivot](#pivot) | Inverse entries for a penalized determinant and the exact rank case. |
| support | [Phase quantile](#validation) | Matching at a random training threshold and combination on triangles. |
| dependency | [Row systems](Yin_C_F0414_v1.md#statement) | Input and partition assumptions. |
| dependency | [Training](Yin_C_F0414_v1.md#training) | Splitting the columns and estimating the transformation. |
| dependency | [Rectangle](Yin_C_F0414_v1.md#rectangle) | Wide matrices and independent differences. |
| dependency | [Cuts](Yin_C_F0414_v1.md#cuts) | Comparison on the adjoint under resampling. |
| dependency | [Directions](Yin_C_F0414_v1.md#directions) | Differences, medians and matching existence. |
| dependency | [Two orientations](Yin_C_F0414_v1.md#reverse) | Common neighbors and sign selection. |
| dependency | [Switching](Yin_C_F0412_v1.md#matching) | Conditional independence after pairing copies. |

### Decision relative-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:00 |
| status | proved |
| reason | Training thresholds permit the switching tests without knowing the achieved error. Independent inspection confirms the exact pivot case, relative estimates and uniformity over diagonal choices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative rows](#statement) | Single transformation, all scales and all diagonal blocks. |
| argument | [Training cut](#cuts) | Full proof starting from the truncated inverse. |
| support | [Pivot](#pivot) | Inverse entries for a penalized determinant and the exact rank case. |
| support | [Phase quantile](#validation) | Matching at a random training threshold and combination on triangles. |
| dependency | [Row systems](Yin_C_F0414_v1.md#statement) | Input and partition assumptions. |
| dependency | [Training](Yin_C_F0414_v1.md#training) | Splitting the columns and estimating the transformation. |
| dependency | [Rectangle](Yin_C_F0414_v1.md#rectangle) | Wide matrices and independent differences. |
| dependency | [Cuts](Yin_C_F0414_v1.md#cuts) | Comparison on the adjoint under resampling. |
| dependency | [Directions](Yin_C_F0414_v1.md#directions) | Differences, medians and matching existence. |
| dependency | [Two orientations](Yin_C_F0414_v1.md#reverse) | Common neighbors and sign selection. |
| dependency | [Switching](Yin_C_F0412_v1.md#matching) | Conditional independence after pairing copies. |
| review | [Independent review](../audits/reviews/Yin_R_F0418_v2.md#finding) | Complete implication at all thresholds in the closed interval and dependence of the common diagonal matrix. |
