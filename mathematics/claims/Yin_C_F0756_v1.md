---
author: Yin
---

# Linear estimates for combinations of signed transposes with different site phases

<a id="statement"></a>
<a id="fit"></a>
## A simultaneous estimate for a diagonal correction

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider a rank comparison on the entire space of channel coefficients.
A development agent for Yin obtained the linear fit and phase selection below on 2026-12-27.
The [strict pair test](Yin_C_F0674_v1.md#statement) passes to subquotients and can lose a power of the threshold.
The [repeated unit example](Yin_C_F0689_v1.md#statement) prevents certain individual targets at linear cost.
The following estimate is linear on the coefficients of a matrix combination and allows a different diagonal unitary for each letter.
Even for zero physical diagonals one must allow a fitted diagonal, since a matrix with zero diagonal can agree with a diagonal up to small rank.

Use the [independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), with zero diagonal for this calculation.
The strict upper entries in letter \(j\) are \(\chi_{ik,j} X_{ik,j}\) for deterministic unit phases and real centered \(X_{ik,j}\) of variance \(1/n\).
Use Hermitian reflection on reversing the sites.
Take fixed \(g\) letters, arbitrary deterministic signs \(\sigma_j\), and arbitrary deterministic diagonal unitaries \(H_j=\operatorname{diag}(h_j(i))\), all allowed to vary with size.
Write
\[
 Z_j=\sigma_j W_j^{\mathsf T},\qquad
 F_j=Z_j H_j-H_jW_j,\qquad F(c)=\sum_{j=1}^g c_j F_j .
\]
In particular \(F_j^{\mathsf T}=-\sigma_j F_j\), even when the \(H_j\)'s differ.
For \(r_n=o(n)\) prescribed, write \(s_{r_n+1}\) for the corresponding singular value in decreasing order.

There are deterministic complex diagonal matrices \(C_j=o(1)\) in norm, zero at positive sign, a bounded deterministic \(g\)-square matrix \(P\) preserving the two sign groups, and a deterministic \(R_n=o(n)\) with the following properties.
Put
\[
  D_j=(\sigma_j-1)H_j C_j,\qquad E_j=F_j-D_j
       =\sigma_j(W_j-C_j)^{\mathsf T}H_j-H_j(W_j-C_j).
\]
Almost surely eventually, simultaneously for arbitrary \(c\in\mathbb C^g\), complex diagonal \(D\) and \(\theta>0\),
\[
 s_{r_n+1}(F(c)-D)\le \theta
 \quad\Longrightarrow\quad
 \|P c\|+s_{R_n+1}\left(D-\sum_j c_jD_j\right)
                                  \le n^{20}\theta .                 \tag{2}
\]
On the same events we have
\[
                   E_j=\sum_k P_{kj} Y_k+L_j ,
              \qquad \operatorname{rank}L_j\le R_n .                 \tag{3}
\]
Each \(Y_k\) either has bounded norm or equals \(F_k\).
In particular, for any \(o(n)\) indices the sum of \(\log^+\) of their singular values is \(o(n)\) in probability.
The actual random matrices are used in (2) and (3).
On the square off the deterministic erasure below, the \(L_j\) can be taken to have range in the sum of a deterministic space of dimension \(o(n)\) and the coordinate space on a further \(o(n)\) sites determined by per-edge failures.
On the full square one also allows the actual omitted columns.

We obtain as well deterministic numbers \(t_j\ge0\), an exceptional deterministic set of \(o(n)\) sites and tests on unordered pairs off this set, of total failure probability \(o(n)\) when summed over those pairs.
For candidate records retained only when both endpoints of the candidate law pass, every eligible change \(d\) at pair \(i,l\) in the center row \(i\) satisfies
\[
   \left|\sigma_j \bar d\, h_j(l)-h_j(i)d\right|\le 2t_j,\qquad
       \min(t_j,1)|c_j|\le C\|P c\| \quad\text{for all }c .           \tag{4}
\]
Only \(o(n^2)\) eligible positions need be dropped in probability, using the [two-candidate construction](Yin_C_F0441_v1.md#sampling).
These conclusions impose no lower bound on a nonzero coefficient of \(P\), on the angles between its rows, or on \(\theta\).
Taking \(\theta\downarrow0\) in (2) covers exact ranks.
All deterministic objects can depend on the prescribed sequence \(r_n\) and on the laws at the sizes in question and the given signs and diagonal unitaries.
Assertions of eventual probability one use only the individual-size estimates and hold for arbitrary coupling.

We also give a [choice of the deterministic phases](#gauges) recovering both sides of any approximate relation (8), with absolute error independent of the norms being recovered.

<a id="argument"></a>
<a id="matching"></a>
## A separate test on the change of each letter

For each fixed letter draw an independent copy of its entries, denoting the resulting error by \(F'_j\).
We use the [finite-dimensional matching argument](Yin_C_F0683_v1.md#thin) with one change.
A diagonal \(D\) of unrestricted complexity disappears on each matching rectangle.
We give details to ensure uniformity on the full sample.

Fix \(b>0\) and consider all \(u\in\mathbb C^g\) for which \(s_{r_n+1}(F(u)-D')\le1\) for some diagonal \(D'\).
With probability at least \(1-e^{-c_b n}\) for large \(n\), no such \(u\) has a matching of size at least \(bn\) among the pairs with
\[
                  |u_j|\,|(F_j-F'_j)_{il}|>n^3 .
\]
To see this condition on the unordered copies at each pair and on all other letters, leaving independent fair swaps of the copies.
The graphs in question are nested threshold graphs on the fixed magnitudes, so there are at most \(n^2+1\) graphs.
For each graph with such a matching use one prescribed matching of size \(\lceil b n\rceil\).
Orient it with disjoint row and column sets and form the square in matching order.
The physical diagonal never occurs there and neither do the reflections of the matching entries.
Freeze all other swaps.

If the singular value test holds, this square is of rank at most \(r_n\) up to norm one.
At most \(r_n\) selected rows span all its other rows up to Euclidean errors at most \(1+r_n\), by the maximum volume choice on an isometry spanning the range of the approximant.
Indeed every row of the isometry is a combination of the selected rows with coefficients of modulus at most one.
Enumerate the selected row indices and their bits, at cost \(\exp(o(n))\).
At any fixed \(u\), two passing choices on an unselected row put the corresponding coordinate vector within \(2(1+r_n)/n^3\) of the selected row span by subtraction.
At most \(2r_n\) coordinates have this property by the trace of the projection.
The pattern of passing choices has only \(n^{O_g(1)}\) possibilities as \(u\) varies.
Indeed on each rank stratum the row projection follows from the leading nonzero denominator coefficient in the regularized Gram inverse formula, with polynomial degrees in \(n\).
Use the [polynomial sign estimate](Yin_C_F0409_v2.md#signs) including equality tests by taking the strict signs after adding and subtracting one further variable that can be chosen arbitrarily small and positive.
Thus each pattern allowing a witness fixes all but \(2r_n\) of the remaining bits.
The count proves the stated exponential estimate.

As a consequence there is a deterministic \(a_n=o(n)\) such that almost surely eventually every such \(u\) with \(u_j\ne0\) satisfies
\[
 \min_{T\subset[n]}\left(
 |T|+\sum_{i<l,\ i,l\notin T}
    \Pr\{|(F_j-F'_j)_{il}|>2n^3/|u_j|\}\right)\le a_n .              \tag{5}
\]
Here the probabilities are evaluated at the indicated numerical parameters using two independent copies.
Indeed fix a positive fractional lower bound on the minimum for a violation and select a witness from the first sample.
Measurability can be obtained by restricting \(u,D'\) to successive compact balls and requiring the strict violation on a closed subinterval of the allowed values of \(|u_j|\).
The strict violation set is open by lower semicontinuity of the probabilities and the finite minimum.
Use the [real quantifier convention](Yin_C_F0583_v1.md#convention) on these closed intervals and the singular value constraint.
Given the first sample, at each pair the probability of exceeding \(n^3/|u_j|\) against the fresh copy is at least half the corresponding summand in (5), by the triangle inequality for two fresh copies.
If the matching number were below \(bn\), the endpoints of a maximal matching would give a cover of at most \(2bn\) sites.
For sufficiently small \(b\) each particular cover costs \(\exp(-c n)\) by independence, and the number of covers is at most \(\exp(O(b\log(1/b))n+o(n))\).
This contradicts the preceding matching estimate except with exponentially small probability.
Take sufficiently late deterministic starts for decreasing fixed fractional tolerances and the fixed number of letters to obtain (5) with summable exceptions.

Let \(t_j\) be the smallest threshold replacing \(2n^3/|u_j|\) in (5) for which its deterministic minimum is at most \(a_n\).
One may take \(a_n\ge1\).
The minimum threshold is attained by right continuity, also at zero.
Consequently any successful \(c,D,\theta\) in (2) has
\[
                             t_j |c_j|\le 2 n^3\theta                 \tag{6}
\]
by scaling.
For each letter choose one minimizing erasure and take their union.
On the remaining pairs choose a deterministic value \(M_{j,il}\) in the support of \((F_j)_{il}\) against which the probability of a discrepancy above \(t_j\) is at most four times the independent copy probability.
Require also \(|M_{j,il}|^2\le4\mathbb E|(F_j)_{il}|^2\).
Both bounds hold simultaneously for some value by averaging each of the two tests.
Use \((M_j)_{li}=-\sigma_j(M_j)_{il}\), zero diagonal and zeros meeting the erasure.
The failures off the erasure have total probability \(o(n)\).
The number of their endpoints is bounded eventually by a deterministic \(o(n)\) outside summable failures, by the exponential moment at one.
The first inequality of (4) follows by subtraction on a change where both candidates pass.
The probability of losing an eligible candidate off the erasure is at most \(2n/b_n\) times the original failure probability, by the two mixture weights for all sufficiently large sizes.
This proves the asserted candidate loss.

<a id="coordinates"></a>
## Deterministic coefficient coordinates and the diagonal fit

Take the letters with \(t_j>n^{-2}\) as separate coordinates of \(P\), using the identity there, \(D_j=C_j=0\) and \(Y_j=F_j\).
Their \(c_j\) in (2) are at most \(2n^5\theta\) in modulus by (6).
Almost surely eventually \(\|F_j\|\le n^3\) for all letters, by the second moment bound on the squared Hilbert–Schmidt norms and Markov's inequality.
Thus these separate terms cost \(O(n^8\theta)\) in norm in (2).
Take the symmetric and skew parts of the remaining matrix separately, at cost at most twice the rank loss.
Only the symmetric part retains \(D\).
Work on one of these two groups of the remaining letters at a time.

For these letters \(\sum_j\|M_j\|_{\rm HS}^2=o(n)\).
In fact, on the retained pairs the expected sum of squares of the errors \((F_j)_{il}-M_{j,il}\) is \(o(n)\).
On passing pairs use \(t_j\le n^{-2}\), and on failures with \(|(F_j)_{il}|\le1\) use the total failure probabilities and the bound \(|M_{j,il}|\le4/\sqrt n\).
Above one use (L-off), since \(|(F_j)_{il}|\le2|(W_j)_{il}|\).
The desired assertion follows by centering of \(F_j\) and Jensen's inequality, since \(M_j\) vanishes on the erasure.

For a successful triple in (2), after replacing \(F_j\) by \(M_j\) in the retained group, there is a deterministic \(r'_n=o(n)\) such that
\[
                s_{r'_n+1}(M(c)-D)\le n^{10}\theta,\qquad
                         M(c)=\sum_j c_j M_j .                         \tag{7}
\]
Here \(D\) means zero for the skew group and \(c\) is restricted to that group.
Indeed on entries off the erasure and outside the failed edges the replacement costs at most \(2g n^3\theta\) per entry by (6).
The failed edges are supported on the square of their endpoints.
Rows and columns meeting the deterministic erasure and the failed edges together cost sublinear rank.
Enlarge \(r'_n\) to include those costs and to ensure
\[
                  \sup_{\|c\|\le1}s_{r'_n+1}(M(c))\le u_n,\qquad
                                   u_n\to0 ,
\]
by the squared norm sum just proved.
One can take \(u_n>0\).

In the group of dimension \(d'\) consider the deterministic set
\[
 \mathcal S=\{w:\ \max_j t_j|w_j|\le 1/n,\quad
    s_{r'_n+1}(M(w)-D(w))\le1\text{ for some complex diagonal }D(w)\}.
\]
Require \(D(w)=0\) in the skew group.
The ball of radius \(B_n=\min(n,1/u_n)\) belongs to this set by using \(D(w)=0\).
For a successful triple the vector \(c/(n^{10}\theta)\) belongs to \(\mathcal S\) by (6) and (7).
For an empty symmetric group (7) itself bounds \(D\) up to the stated rank, and the empty skew group needs no estimate.

Fix \(n\), truncate \(\mathcal S\) at a radius \(L>B_n\) and take a basis matrix \(T_L\) with columns in the truncation and determinant modulus at least half the supremum there.
Every element of the truncation has coordinates of modulus at most two, by replacement of one column.
In particular \(P_L=T_L^{-1}\) has norm at most \(2\sqrt{d'}/B_n\).
Write \(w^k\) for the columns, choose the corresponding diagonals \(D(w^k)\) and put
\[
                D_j^{(L)}=\sum_k (P_L)_{kj}D(w^k).
\]
Each \(M_j-D_j^{(L)}\) is a sum of a rank at most \(d'r'_n\) matrix and a matrix of norm at most \(C/B_n\).
Subtracting \(M_j\) gives \(s_{(d'+1)r'_n+1}(D_j^{(L)})\le u_n+C/B_n\).
Set the largest \((d'+1)r'_n\) diagonal entries in modulus to zero in each \(D_j^{(L)}\), with the resulting union of sites added to a deterministic exceptional set.
Use the modified \(D_j^{(L)}\) from now on.
For each fixed size we can pass to a subsequence \(L\to\infty\) with this set fixed, \(P_L\to P\) on this group and \(D_j^{(L)}\to D_j\).
Then \(D_j=o(1)\) in norm as \(n\to\infty\).
Set \(C_j=-H_j^{-1} D_j/2\) in the symmetric group and zero in the skew one.
The choices are deterministic.
For all \(c\) we have
\[
                  t_j |c_j|\le \sqrt{d'}\,\|P c\|/n
\]
on this group, since each \(t_j|w_j^k|\le 1/n\) and \(T_L P_L c=c\).
Together with the separate coordinates this proves the second inequality of (4).

For a successful triple the coordinate bound on the truncation gives \(\|P_L c\|\le 2\sqrt{d'}\,n^{10}\theta\) once \(L\) is sufficiently large, with no restriction on the size of \(c/\theta\).
Before the diagonal truncations, \(M(c)-\sum_j c_j D_j^{(L)}\) is a sum of the \(d'\) basis residuals with precisely these coordinates.
The truncations add only \(O_g(r'_n)\) to the rank cost.
Subtract (7) and take \(L\to\infty\), using continuity of singular values.
This proves (2), with the displayed larger power covering the bounded number of sums and both groups.
No lower singular value of the limiting \(P\) was used.

To see (3), take for the \(k\)-th basis residual \(M(w^k)-D(w^k)\) a deterministic decomposition of rank at most \(r'_n\) plus norm at most one.
Denote the small norm part by \(Y_k^0\).
Add to it the matrix with entries \(\sum_j w_j^k((F_j)_{il}-(M_j)_{il})\) off the deterministic erasure and the failed edges, zero elsewhere.
The resulting \(Y_k^{(L)}\) has norm at most \(1+d'\), since the added entries have modulus at most \(d'/n\).
In the expansion with \(P_L\) the remaining output spaces off the erasure lie in the ranges of the deterministic rank terms and diagonal truncations, plus the failed endpoint axes.
Pass further in the deterministic subsequence for the projections onto these deterministic spaces to converge at fixed size.
One can also take convergence of \(Y_k^0\) and of the \(t_j w_j^k\), which are bounded.
This gives convergence of the \(Y_k^{(L)}\) samplewise, since terms with \(t_j=0\) have exactly zero discrepancy on successful edges.
On the square off the erasure split each residual before taking the limit into the deterministic residual for \(M_j-D_j^{(L)}\) and the random discrepancy on failed edges.
The deterministic residual after subtracting \(\sum_k(P_L)_{kj}Y_k^0\) converges and has range in the limiting deterministic space.
The random discrepancy on those edges does not depend on \(L\).
This proves the claimed range statement.
On the full square extend by the omitted rows and columns, charging at most twice the erasure size in rank.
The rank costs in these arguments are bounded by a fixed multiple of \(r'_n\) and the deterministic erasure and endpoint bounds, giving a common \(R_n=o(n)\).

Finally the bounded \(Y_k\)'s have the asserted positive logarithmic tail.
For the others use \(\mathbb E\|F_k\|_{\rm HS}^2\le 4n\), so the sum of positive logarithms over the largest \(l=o(n)\) singular values is bounded by \((l/2)\log(1+\|F_k\|_{\rm HS}^2/l)=o_{\mathbb P}(n)\) by concavity.
The empty sum is zero.

<a id="gauges"></a>
## Site gauges determined by the directions

Extend \(\chi_{ik,j}\) to reversed pairs by conjugation.
For each letter choose the deterministic sign by a majority of the signs of the real parts of
\[
        a_{ik}a_{kl}a_{li},\qquad a_{ik}=\bar\chi_{ik,j}/\chi_{ik,j},
\]
over ordered distinct triples, assigning either sign at a zero real part and breaking ties arbitrarily.
Set \(q_{ik,j}=\sigma_j a_{ik}\), so \(q_{ik,j}=\sigma_j\bar d/d\) on every nonzero increment in this order.
The sign in this construction is unrestricted when the resulting equations have only small solutions.
For each \(j\) use the [quantile and median choice](Yin_C_F0584_v1.md#phase) directly on \(q_{ik,j}\).
Minimize the \(0.99\) quantile of \(|q_{ik,j}-b_i\bar b_k|\) on ordered pairs over unit lists \(b\).
Take \(h_j(i)\) to be the unit projection of the two coordinate medians of \(q_{ik,j} b_k\) over \(k\ne i\), with an arbitrary unit value at zero.
This fixes the \(H_j\) in (2) before the array experiment.

For matrices \(U_i,V_i\) of any fixed common dimensions and \(e\ge0\) suppose
\[
               \|U_i-q_{ik,j} V_k\|\le e
                            \quad\text{off }o(n^2)\text{ pairs}.       \tag{8}
\]
There is a matrix \(Z\) such that, off \(o(n)\) sites,
\[
              U_i=h_j(i)Z+O(e),\qquad V_i=h_j(i)Z+O(e).
\]
The constants are absolute and independent of the norms in (8).
Indeed leave sites with all but \(o(n)\) incident pairs good in both orders.
Each \(U_i\) is within \(2e\) of a phase times any other \(U_k\) by using a common neighbor.
Also each \(V_i\) is within \(e\) of a phase times some \(U_k\).
Thus we can take \(Z=0\) if their largest retained norm is at most \(100 e\).
Otherwise, on every good triangle at \(i\), \(U_i\) is within \(3e\) of the product of its three \(q\)'s times \(V_i\).
The reverse triangle gives the conjugate product.
The product therefore lies within \(C e/\|V_i\|\) of a sign by subtraction, and all good triangles at one vertex give the same sign.
The numerical cutoff 100 suffices since \(\|V_i\|\ge 96e\) in this case.
This sign is the same at all the retained vertices by the density of good triangles and cyclic permutation.
It is positive by the majority choice.
Consequently \(U_i=V_i+O(e)\).
Comparing through common neighbors to one reference matrix \(U_*\) gives trial phases \(b_i'\) with \(U_i=b_i' U_*+O(e)\) and \(q_{ik,j}=b_i'\bar b_k'+O(e/\|U_*\|)\) on the good pairs.
This bounds the minimizing quantile at the same scale.
Comparison along a single row having at least \(0.97n\) good fits for both lists aligns the two phase lists on these columns up to a common unit scalar and the same error.
At every retained site a strict majority of the translates used in the medians are consequently within that error of its aligned trial phase.
Taking medians and projecting back to the circle costs an absolute factor, using the trivial distance bound two if the error is large.
Absorb the common unit scalar into \(Z\).
This proves the assertion following (8).

## Current assessment

[Selected decision](#decision-linear-fit-reviewed)

## Assessment history

### Decision linear-fit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:10 |
| status | open |
| reason | The proposed estimate fits all combinations with deterministic coordinates after erasing rare edges and correcting a diagonal on each letter. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform fit](#statement) | Linear estimates for every combination, small diagonal corrections, common range bounds and the selection of phases. |
| argument | [Matching](#argument) | Off-diagonal swaps with a free fitted diagonal and a deterministic cutoff for each letter. |
| argument | [Coordinates](#coordinates) | Deterministic near-maximal determinants at bounded radii, the limit and actual residuals. |
| argument | [Phase selection](#gauges) | Deterministic sign and diagonal unitary for absolute errors in the two-site relation. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the actual singular samples. |
| dependency | [strict pair test](Yin_C_F0674_v1.md#statement) | Earlier strict subquotient comparison. |
| dependency | [repeated unit example](Yin_C_F0689_v1.md#statement) | Scope of the power loss for some individual tests. |
| support | [independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) | The normalized upper entries and coupling. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#sampling) | Weights of the two candidate laws and loss of usable positions. |
| dependency | [finite-dimensional matching argument](Yin_C_F0683_v1.md#thin) | Deletion and matching argument on the full sample. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Fixed dimensional sign count including zero. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurable witness for a strictly violating interval. |
| dependency | [quantile and median choice](Yin_C_F0584_v1.md#phase) | Quantile minimization, alignment and the coordinate medians. |

### Decision linear-fit-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:21 |
| status | proved |
| reason | The independent review verifies the matching argument with a free diagonal, the common linear fit and its range bounds and the phase choice by triples. The signs, rank schedules and unitaries are deterministic and the coefficient limit can be singular. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform fit](#statement) | Linear estimates for every combination, small diagonal corrections, common range bounds and the selection of phases. |
| argument | [Matching](#argument) | Off-diagonal swaps with a free fitted diagonal and a deterministic cutoff for each letter. |
| argument | [Coordinates](#coordinates) | Deterministic near-maximal determinants at bounded radii, the limit and actual residuals. |
| argument | [Phase selection](#gauges) | Deterministic sign and diagonal unitary for absolute errors in the two-site relation. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the actual singular samples. |
| dependency | [strict pair test](Yin_C_F0674_v1.md#statement) | Earlier strict subquotient comparison. |
| dependency | [repeated unit example](Yin_C_F0689_v1.md#statement) | Scope of the power loss for some individual tests. |
| support | [independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) | The normalized upper entries and coupling. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#sampling) | Weights of the two candidate laws and loss of usable positions. |
| dependency | [finite-dimensional matching argument](Yin_C_F0683_v1.md#thin) | Deletion and matching argument on the full sample. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Fixed dimensional sign count including zero. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurable witness for a strictly violating interval. |
| dependency | [quantile and median choice](Yin_C_F0584_v1.md#phase) | Quantile minimization, alignment and the coordinate medians. |
| review | [Independent review](../audits/reviews/Yin_R_F0760_v1.md#finding) | Independent review of the simultaneous diagonal fit and selection of site phases. |
