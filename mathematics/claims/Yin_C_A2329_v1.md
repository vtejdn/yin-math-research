---
author: Yin
---

# All logarithmic moments of the individual restrictions can miss divergence of a free sum

I obtained this example for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) on 29 December 2026 UTC.
In [C2104](Yin_C_A2104_v1.md#simultaneous-tests-of-the-two-projections-and-their-complements) the combined measurement fails determinant class although every single restriction has uniformly integrable squared logarithms.
Here **every finite logarithmic moment** is controlled, even allowing a different restriction at each threshold.
The example still works over the same diffuse subgroup and with an arbitrarily fast bound on the dimension deficit.

The construction uses measurable coefficients in the group von Neumann algebras.
It is an obstruction to tests that use only these estimates on subspaces.
It does not give matrices over the integral group ring.

## Statement

Take \(H=\mathbb Z^2,\ J=H\rtimes_A\mathbb Z\), where \(A=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\), and use
\[
 B_1=J\times J,\qquad B_2=H\times\mathbb Z,\qquad G=B_1 *_H B_2 .
\]
Use the first factor of \(B_1\) for the inclusion of \(H\).
This is the finitely presented torsion-free group of [C2104 (3)](Yin_C_A2104_v1.md#simultaneous-tests-of-the-two-projections-and-their-complements).
Write \(\tau\) for the group trace and \(\mathcal B=\mathcal N(H)\).
For a measurement \(Y\) put
\[
         r_q(Y)=\tau\mathbf1_{(q,\infty)}(|Y|),\qquad
         b_Y(q)=\tau\mathbf1_{(0,q]}(|Y|).
\]

For each nonincreasing \(\psi:[1,\infty)\to(0,1]\) there are projections \(P_i\in\mathcal N(B_i)\), free over \(\mathcal B\), of traces \(1/3,2/3\), respectively.
Their vertical stack \(Z\) is injective and
\[
 \begin{split}
 \int_{(0,\infty)}\log x\,d\mu_{|Z|}(x)&=-\infty,\\
 \sup_W \{\tau W-r_{e^{-v}}(P_1 W)-r_{e^{-v}}(P_2 W)\}
                              &\le\psi(v)\qquad(v\ge1).             \tag{1}
 \end{split}
\]
Here and below \(W\) ranges over all projections of \(\mathcal B\).
Both conclusions including injectivity hold also for the complementary pair.
For absolute \(c,C>0\), independently of \(\psi\),
\[
 \boxed{\quad
   \sup_{R,W} b_{R W}(e^{-v})\le C\exp(-c(\log(2+v))^2)
      \quad(v\ge1),\qquad
   R\in\{P_1,P_2,I-P_1,I-P_2\}.
       \quad}                                                       \tag{2}
\]
In particular the left side is integrable against \(v^{p-1}\,dv\) for every \(p>0\), and the \(p\)-th powers of the negative logarithms off zero have uniformly vanishing integral tails.

## Argument

A long path makes the dimension deficit small.
We add strictly upper triangular matrices on shorter intervals of the path.
For a fixed choice of sites, adding a small diagonal raises the rank in each short interval by at most one.
The number of diagonal entries required in a maximal minor can be large.
We control it by using one or two columns at each site, with a choice invisible to \(W\).

### A random triangular matrix

Fix a sufficiently large integer \(k\) and put
\[
          n=2^k,\qquad h=e^{\sqrt k},\qquad t=e^{-h},
                     \qquad \eta=e^{-k^2}.
\]
On \(n\) ordered sites use one row per site and two column positions per site.
Keep the first position and, independently with probability \(1/2\) at each site, the second.
Write \(m_j\in\{1,2\}\) for the number kept.
Unused columns are zero.

Construct \(B\) supported on strictly earlier rows than the column site.
In each dyadic interval of length \(2^l\), \(1\le l\le k\), fill the rectangle of its left rows and right column positions by
\[
                       \eta^{3l}\frac{G_0}{1+\|G_0\|_F},
\]
then zero the unused columns.
The \(G_0\) have independent real standard Gaussian entries, independently for all intervals and of the column choices, and \(\|\cdot\|_F\) denotes the Frobenius norm.
These rectangles partition the strictly upper positions and are disjoint in both coordinates at a fixed level.
Thus \(\|B\|\le\sum_l\eta^{3l}<1/4\).
Let \(D\) send each first column at \(j\) to \(e_j\), vanishing on the other positions.

Fix **arbitrary deterministic** row sites \(I_0\) and column sites \(U\).
Retain these rows and all kept positions of these column sites.
Call the restrictions of \(B,B+tD\) respectively \(M_0,M\).
The following bounds hold with absolute constants uniformly in the choices.
In these estimates \(c,C\) can change between occurrences.

* Outside an event of probability at most \(C e^{-c k^2}\), all positive singular values of \(M\) have negative logarithm at most \(Ck^3\), with at most **one** exception.
  Even this one has negative logarithm at most \(C k^6 h\).
* For \(v\ge e^{C_0 k}\) with an absolute \(C_0\) large enough, the probability of any positive singular value at most \(e^{-v}\) is at most \(C e^{-c\sqrt v}\).

These are estimates for each test separately.
We give details since a small singular value on a rare set can affect the logarithmic conclusions.

### Rank and the number of required diagonal entries

Condition on the column choices.
The retained strictly upper entries have a joint density since the radial rescaling before restriction is an invertible smooth change away from zero onto an open ball.
Thus almost surely each rank is the maximum size of a matching in the allowed positions.
Indeed the determinant of a matched minor has a nonzero monomial from the matching.
The only fixed nonzero entries are disjoint diagonal entries, so the selection of variable entries determines the other edges of that term.
The same reasoning applies after any deletions of rows and columns.

Put \(a=\sum_{j\in U}m_j\), \(b=|I_0|\) and
\[
      s_j=|\{i\in I_0:i<j\}|+\sum_{\substack{u\in U\\u>j}}m_u
                          \quad(1\le j\le n).
\]
Then the ranks satisfy
\[
 \begin{split}
 r_0&=\operatorname{rank} M_0=\min\{a,b,\min_j s_j\},\\
 r&=\operatorname{rank} M
              =\min\{a,b,\min_j(s_j+\mathbf1_{I_0\cap U}(j))\}.    \tag{3}
 \end{split}
\]
To see this, order the columns by site, putting the column with a diagonal last at a site.
The allowed row sets are nested initial segments.
On adding a column the largest matching in the prefix grows by one up to the size of the new allowed set, by using any unoccupied row there.
Iteration gives the minimum of the total column count and each prefix row capacity plus the number of remaining columns.
Before the diagonal at \(j\) the diagonal column remaining costs one, while including it adds at most one row.
This yields the displayed cuts at occupied sites, also when the first column is the only one there.
Cuts at empty sites are upper bounds by separating the earlier rows and later columns and do not decrease the minimum.

Suppose \(r=r_0+1\).
Then \(a,b>r_0\) and
\[
              L=\{j:s_j=r_0\}\subset I_0\cap U,\qquad p=|L|\ge1.
\]
Every matching of size \(r\) must use each diagonal in \(L\), since without it the corresponding cut would cost \(r_0\).
Delete these \(p\) rows and the \(p\) first columns at those sites, giving \(M_0',M'\).
For \(M_0'\) the two endpoint counts drop by \(p\) and the other counts become
\(s_j-p+\mathbf1_L(j)\).
Thus its rank is \(r-p\).
The rank of \(M'\) is also \(r-p\), since any matching there can be extended by the \(p\) deleted diagonals.
If \(\sigma_i\) are the singular values in decreasing order, the maximal minors give
\[
                  \prod_{i=1}^{r}\sigma_i(M)
                     =t^p\prod_{i=1}^{r-p}\sigma_i(M').             \tag{4}
\]
In fact each nonzero maximal minor factors using the indicated diagonals.
Conversely extending any row and column selections of size \(r-p\) by those diagonals gives exactly that factorization, even for a zero determinant.
Take the square root of the sum of squares of minors on each side, equivalently the Frobenius norm of the top nonzero exterior power.
Empty products are one.

### Visits to the minimum

For fixed \(U,I_0\), read \(s_j\) just at the successive sites \(j\in U\).
The increments have deterministic offsets and subtract the independent \(m_j\) of the **new** sites.
Subtract the first value throughout, leaving a walk with independent increments.
On the rank increase event, \(p\) counts the visits of this walk to its minimum.
We bound the probability of at least \(k^6\) visits, uniformly in the offsets.
An empty walk needs no estimate.

Take \(d=k^2\).
Starting at the first minimum, mark the next visit at distance at least \(d\) from the last mark, if one exists, and continue.
Here distance counts steps in the list of occupied sites.
Conditional on the history up to a specified mark, the only restriction on the future is to stay at or above the current value.
Indeed the specified visits, their first occurrences and minimality relative to all earlier times are conditions on the past after subtracting the first value.
This describes the conditional law even though the marks are defined using the final minimum.

For a continuation with another mark and with some \(m_j=2\) among the first \(d\) subsequent steps, change the first such 2 to 1.
The resulting continuation still satisfies the lower bound and has no further mark since all values from step \(d\) on have increased.
There are at most \(d\) preimages, and all bit strings of the same length are equiprobable.
Thus the conditional probability of this type of continuation is at most \(d/(d+1)\).
The unconditional probability of any run of \(d\) ones is at most \(n2^{-d}\).
Each mark accounts for at most \(d\) visits before the next possible mark.
Iterating the conditional estimate for successful transitions, then allowing the exceptional run, bounds the probability in question by
\[
              n2^{-d}+\left(\frac d{d+1}\right)^{k^4-1}
                           \le C e^{-c k^2}.                        \tag{5}
\]

### Conditioning of the triangular restrictions

Write \(\alpha(F)\) for the least positive singular value capped at one, with value one if the matrix vanishes.
Consider the dyadic recursion for \(M_0,M\) and for \(M_0'\) when needed.
The column choices already determine the subsets in all three, up to null events.
At level \(l\) the matrix in a node is
\[
           V=\begin{pmatrix}A_0&\theta G_1\\0&A_1\end{pmatrix},
       \qquad \theta=\eta^{3l},\qquad \|G_1\|\le1 ,
\]
where \(A_0,A_1\) come from its two children.
Compress \(G_1\) from \(\ker A_1\) to \(\ker A_0^*\), obtaining \(G_2\).
A column shear eliminates the part in the range of \(A_0\) using its inverse on the support.
A row shear eliminates the remaining part on \((\ker A_1)^\perp\) using the inverse of \(A_1\) on its range.
The resulting three maps \(A_0,A_1,\theta G_2\) have disjoint domain and range supports in their respective spaces.
The shear norms are at most \(1+\theta/\alpha(A_i)\) respectively.
Singular value comparison therefore gives
\[
        \alpha(V)\ge
       \frac{\min(\alpha(A_0),\alpha(A_1),\theta\alpha(G_2))}
        {(1+\theta/\alpha(A_0))(1+\theta/\alpha(A_1))}.              \tag{6}
\]

Let \(Y\) be the largest \(-\log\alpha(G_2)\) in these recursions, or zero if none.
Uniformly in the column choices,
\[
                         \Pr(Y>y)\le C e^{C k-y/2}\qquad(y\ge0).     \tag{7}
\]
Indeed conditional on the two children the numerator before radial normalization of \(G_2\) is a rectangular standard Gaussian by orthogonal invariance and independence.
The full denominator \(1+\|G_0\|_F\) exceeds \(e^{y/2}\) with probability at most \(C n e^{-y/2}\) by its first moment.
For the numerator, transpose if needed so the number of columns \(a_0\) does not exceed the number of rows.
If nonempty it has full column rank almost surely.
If its least singular value is below \(z\), one column has distance at most \(\sqrt{a_0}z\) from the others by using a largest coordinate of a unit singular vector.
Conditional on the others, a scalar normal component in their orthogonal complement gives probability at most \(C\sqrt{a_0}z\).
Sum over columns and nodes, taking \(z=e^{-y/2}\).
No independence from the denominator is required.

When \(Y\le k^2\), induction in (6) for the two unperturbed restrictions gives \(\alpha(V)\ge\eta^{3l+2}\).
At the leaves the unperturbed matrix vanishes.
Each child has \(\alpha\ge\eta^{3l-1}\), each shear costs at most \(1+\eta\) and \(\theta\alpha(G_2)\ge\eta^{3l+1}\).
In particular with \(g=\eta^{3k+2}/2\) and \(k\) large, \(t<g\).
By a perturbation of norm at most \(t\), the first \(r_0\) singular values of \(M\) and, when needed, the first \(r-p\) of \(M'\) are at least \(g\).

When \(r=r_0+1\), deleting \(p\) rows and \(p\) columns gives
\(\sigma_i(M')\ge\sigma_{i+2p}(M)\) in range by the min-max principle.
In (4) cancel against \(\prod_{i=1}^{r-1}\sigma_i(M)\) using this comparison for \(1\le i\le r-1-2p\), if any.
At most \(p+1\) numerator terms and \(2p\) denominator terms remain.
The former are at least \(g\) and the latter at most two.
Consequently
\[
                    \sigma_r(M)\ge t^p g^{p+1}2^{-2p}.
\]
Together with (5) and (7) this proves the first asserted bound on the positive singular values.

For the other bound, apply (6) directly to \(M\) without the good event.
The leaf costs \(-\log\alpha\) are at most \(h\).
At one step the maximum cost grows to at most three times the previous maximum plus \(3k^3+Y+2\log2\).
Thus the final cost is at most \(C\,3^k(h+k^3+Y)\).
For \(v\ge e^{C_0k}\) with \(C_0\) large, a cost at least \(v\) requires \(Y>\sqrt v\).
Now use (7).

### The long path in the fixed group

Choose \(N\) a multiple of \(n\), as large as needed so that \(1/(3N)\le\psi(h+3)\).
Use \(S e_j=e_{j-1}\) for \(2\le j\le N\) and \(S e_1=0\).
Let \(V_0\) be the block diagonal sum of copies of \(B+tD\) on successive intervals of length \(n\), using both column positions and zeroing unused ones.
We may repeat the very same random matrix in the intervals.
Form
\[
           X=[S,V_0],\qquad \widehat X=(XX^*)^{-1/2}X,\qquad
                            P_1=\widehat X^*\widehat X .
\]
There are three input positions per site.
The shift and the last diagonal column give a maximal minor of absolute value \(t\), and \(\|X\|\le2\).
Thus the inverse square root is bounded for this fixed part and has lower bound \(I/2\).
In particular these formulas define measurable bounded projections.

We implement each such construction on a part of \(\widehat H\) of positive measure, using the normalized corner trace and unit there.
Use [the matchings and freeness of C2104](Yin_C_A2104_v1.md#a-family-in-the-fixed-group).
In the first copy of \(J\), divide the part into \(N\) equal pieces and identify them with the first piece by piecewise powers of \(A\).
In the second copy of \(J\), divide its torus into three equal pieces and identify them in the same manner.
The corresponding partial isometries give matrix units by composing the identifications and their inverses.
Together with multiplication on the first piece in each coordinate this realizes the required matrices in the corner of \(\mathcal N(B_1)\), using one of the three positions for the output per site.
The trace is integration of the ordinary trace divided by \(3N\) on the inputs.
Use the second torus coordinate of this product of two probability spaces to realize all the bits and Gaussian entries, possible on the nonatomic first piece of that torus.
A projection \(W\in\mathcal B\) selects a subset of sites at each point of the first probability space, taking all three positions there.
Thus after that point is fixed, the subset is independent of every random choice above.

The projection \(P_1\) has normalized trace \(1/3\).
Use \(P_2\) of trace \(2/3\) from the last \(\mathbb Z\) in \(B_2\), cut down by the unit of the part.
It commutes with the base and contributes \(2\tau W/3\) to the rank above any threshold below one.
The two projections are free over the corner of the base.

### The deficit and the individual tails

Fix the subset \(U_0\) of selected sites in the long path.
The shift supplies \(|U_0|-\mathbf1_{\{1\in U_0\}}\) singular values at least one for the restricted \(X\).
If \(1\in U_0\), let \(j\) end the first run of selected sites.
The shift columns already span \(e_1,\ldots,e_{j-1}\) and miss \(e_j\).
The first column of \(V_0\) at \(j\) gives \(t e_j\) plus an earlier part of norm at most one.
Eliminate this part by a column shear of norm at most two on the selected submatrix.
Thus in all cases at least \(|U_0|\) singular values are at least \(t/2\).

The positive singular values for \(P_1 W\) equal those for the restricted \(\widehat X\), hence are bounded below in order by half those for the restricted \(X\).
With the trace factor \(1/(3N)\) and the contribution of \(P_2\), the dimension deficit at \(e^{-v}\) is at most \(1/(3N)\) for \(v\ge1\) and at most zero for \(v\ge h+3\).
Its supremum is zero in the latter range by using \(W=0\).
Consequently (1) holds for the deficit on this part, and [C1613 (1)](Yin_C_A1613_v1.md#statement) gives injectivity.

For the positive tails, the selected shift columns are distinct coordinate vectors after dropping zeros.
Use column shears to clear the entries of the selected \(V_0\) in those rows.
This costs a factor at most \(1+\|V_0\|\le3\), independently of the size.
The rest is block diagonal, with each block exactly a restriction \(M\) as above, using the remaining rows and the selected sites in that interval.
For \(v\) larger than an absolute constant, we may therefore count the positive singular values of those restrictions up to \(6 e^{-v}\).
The shift vectors themselves give no contribution.
We apply the two bounds for \(M\) at each interval and integrate using the second probability space.
The resulting normalized count on the part is bounded by an absolute constant times
\[
 \begin{cases}
  1, & v\le C_1 k^3,\\
  e^{-c k^2}+2^{-k}\mathbf1_{\{v\le C_1 k^6 h\}},
                  & C_1 k^3<v\le e^{C_2 k},\\
  e^{-c\sqrt v}, &v>e^{C_2 k}
 \end{cases}                                                       \tag{8}
\]
for sufficiently large absolute constants \(C_1,C_2\).
The factor \(2^{-k}\) counts at most one exceptional singular value per interval.
The bound is uniform before averaging over the first coordinate as well.
There is no union bound over the \(N\) sites.
The positive tail for \(P_2 W\) vanishes below one.

### The loss and the countable sum

On this part take the positive invertible \(Q\) in the base with value \(e^{2a_j}\) at site \(j\), where \(a_j=(N-j)h\).
Write \(\ell=\tau\log\) in the normalized corner.
The upper comparison of [C1616 (1)](Yin_C_A1616_v1.md#positive-forms) for the logarithm by any trial form, letting the regularizer decrease to zero, gives
\[
           2\mathcal P(Z)\le-\ell(Q)+\sum_{i=1}^2\ell(I+P_i Q P_i)
\]
where \(\mathcal P\) denotes the integral in (1), using injectivity.
The first projection contributes the average of
\[
         \frac1{3N}\log\frac{\det(X(I+Q)X^*)}{\det(XX^*)} ,
\]
where the determinants are of the indicated \(N\)-square products.
Indeed \(\widehat X\) identifies the support of \(P_1\) isometrically with the output.
The denominator is at least \(t^2\) by the shift minor.
Since \(I+Q\le2Q\), the numerator matrix has diagonal at site \(j\) at most \(6 e^{2a_j-2h}\).
The only entry in \(X\) at the same site is \(t\), and all other entries in that row are on later sites of weight at most \(e^{2a_j-2h}\), with squared coefficients summing to at most two.
The determinant is at most the product of these diagonal bounds.
The second projection contributes at most \(\frac2{3N}\sum_j(2a_j+\log2)\).
Since \(\ell(Q)=N^{-1}\sum_j2a_j\), this proves
\[
             \mathcal P(Z)\le-\tfrac13(1-1/N)h+C .                  \tag{9}
\]

Finally partition \(\widehat H\) into parts of measures proportional to \(e^{-\sqrt k}\) over all sufficiently large integers \(k\), and sum the two families of projections over these parts.
The parts reduce both operators and commute with every \(W\).
Hence all trace estimates combine with the indicated weights.
The stack is injective, its deficit satisfies (1) and its positive logarithm is bounded since \(\|Z\|\le\sqrt2\).
By (9) the negative logarithmic integral diverges since \(h=e^{\sqrt k}\).

In the first case of (8) the sum of the weights with \(k\ge (v/C_1)^{1/3}\) is at most \(C e^{-c v^{1/6}}\).
In the middle case \(\log v\le C_2 k\), and for the term with \(2^{-k}\) one even has \(\log v\le C\sqrt k\).
This gives (2) on summing (8).
For the complements use [C2104 (6) and the symmetry there](Yin_C_A2104_v1.md#complementary-tests).
The deficits agree on complementary trials, the two stacks have identical singular laws and the individual positive tails below one agree upon complementing both the projection and the trial.
Integration of (2) proves the moment assertions, including the endpoint term \(v^p b_{R W}(e^{-v})\) when estimating the integral beyond depth \(v\).

## Current assessment

[Selected decision](#decision-reviewed-all-restriction-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:41 |
| status | open |
| reason | Independent verification is pending for the random triangular restrictions, realization, uniform estimates and divergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary deficit, injectivity, divergence and all finite logarithmic moments with a moving trial. |
| argument | [Argument](#argument) | Matchings and minors, visits to the minimum, conditioning, long path, realization and integration. |
| dependency | [C2104](Yin_C_A2104_v1.md#decision-reviewed-diffuse-restrictions) | Fixed group, matching of torus pieces, freeness, corner realization and complement identities. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Kernel dimension from the limiting deficit in (1). |
| dependency | [C1616](Yin_C_A1616_v1.md#decision-reviewed-fixed-integrals) | Bound on the regularized log by each positive trial form in (1). |

### Decision reviewed-all-restriction-moments

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:45 |
| status | proved |
| reason | I accept the proof after independent review. The moving trials are independent of the second torus coordinate. The maximal minors require just the indicated diagonal entries, and visits to the minimum are estimated before any conditioning on a rank increase. This rules out deducing determinant class from these moment and deficit bounds alone for diffuse bases with measurable coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary deficit, injectivity, divergence and all finite logarithmic moments with a moving trial. |
| argument | [Argument](#argument) | Matchings and minors, visits to the minimum, conditioning, long path, realization and integration. |
| dependency | [C2104](Yin_C_A2104_v1.md#decision-reviewed-diffuse-restrictions) | Fixed group, matching of torus pieces, freeness, corner realization and complement identities. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Kernel dimension from the limiting deficit in (1). |
| dependency | [C1616](Yin_C_A1616_v1.md#decision-reviewed-fixed-integrals) | Bound on the regularized log by each positive trial form in (1). |
| review | [R2297](../audits/reviews/Yin_R_A2297_v1.md#finding) | Independent review of the counting, conditional singular estimates, fixed amalgam, weighted path and both projections with their complements. |
