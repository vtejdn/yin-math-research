---
author: Yin
---

# Singular counts for Wigner pencils with a lower bound on the truncated variance in most columns

<a id="statement"></a>
## Counting the exceptional singular values

Use the [compact families of strict pencils](Yin_C_F0399_v1.md#statement), including the same array model with (L-off) and (D-trunc).
Thus \(M=D\otimes I_n+\sum_{j=1}^g B_j\otimes W_j^{(n)}\) has \(q\) channels.
Write \(k_M(t)=\#\{s_i(M)\le e^{-t}\}\).
In particular this counts exact zeros.
All estimates below concern one deterministic coefficient tuple at a time, with uniform bounds in the compact family.

Let \(d_n\rightarrow\infty\), \(d_n\le n\), and \(0\le r_n=o(n)\).
Use normalized entries and an independent copy denoted by a prime.
Assume that outside a fixed set of at most \(r_n\) exceptional columns, for every remaining column \(l\) and every color \(j\)
\[
      \sum_{i\ne l}
      \mathbb E |W_{j,il}-W'_{j,il}|^2
           \mathbf1_{\{|W_{j,il}-W'_{j,il}|\le d_n^{-1/2}\}}
                                                        \ge \eta>0.     \tag{1}
\]
The exceptional set is deterministic at each size.
In (1) the expectation includes the indicator.
One may always find some such sequences under (L-off), by first fixing the cutoff, using the averaged second-moment tail of the symmetrized differences, and then taking a sufficiently slow sequence by diagonal selection.
The utility of (1) is in specifying rates.

There are \(c,C,T>0\) such that except for probability \(O(n^{-4})\), simultaneously for dyadic \(T\le t\le n^2\),
\[
   k_M(t)\le Cn e^{-c\sqrt t}
              + C\big(r_n+n e^{-c d_n}+\log n\big).                     \tag{2}
\]
No assumption about densities or the directions of support is needed.
Consequently, above the first \(h_n=\lceil C(r_n+n e^{-c d_n}+\log n)\rceil\) indices in increasing order there is asymptotic uniform integrability of every fixed positive power of the negative singular logs, almost surely under each coupling.
Precisely, for each \(p>0\) this means
\[
   \lim_{L\to\infty}\limsup_{n\to\infty}
       n^{-1}\sum_{i>h_n}(\log^-s_i(M))^p
                             \mathbf1_{\{\log^-s_i(M)>L\}}=0 .
\]
Here and below constants in an index can be enlarged to account for rounding.

<a id="few"></a>
## Reducing the logarithmic term to a constant

Suppose for some fixed \(A>0,\ 0<\kappa\le1\) each color satisfies, outside \(o(n^2)\) pairs,
\[
            \mathbb P\{|W_{j,il}-W'_{j,il}|\ge n^{-A}\}
                                            \ge n^{-1+\kappa}.          \tag{3}
\]
Then in (2) one can replace \(\log n\) by \(1\) at dyadic \(t\ge C_0\log n\).
The asymptotic uniform integrability assertion holds with the same replacement in its index.
Here the number of exceptional columns and the term \(n e^{-c d_n}\) are still present.

Even without (1), under (3) the [common compression alternative](Yin_C_F0399_v1.md#statement) holds with the entry threshold \(k\ge\lceil40q\log n\rceil\) replaced by a sufficiently large fixed integer for dyadic \(t\ge C_0\log n\) up to \(n^2\).
The original summable failure estimate \(O(n^{-30})\) for that alternative is retained.
The new integer can depend on \(q,A,\kappa\), independently of the compression fraction and of the compact family, with the starting size allowed to depend on the latter parameters.

<a id="proof"></a>
## Sparse inputs at a specified scale

We prove a uniform row estimate.
In estimates below constants are positive and may change from line to line.
Let \(m=\lfloor\theta n\rfloor\) with sufficiently small fixed \(\theta\).
Consider integers \(l\) with
\[
           l_0=\max(1,2\lceil r_n\rceil,\lceil n e^{-c_*d_n}\rceil)
                     \le l\le m,\qquad
             p_l=\min(1,l d_n/n),                                      \tag{4}
\]
where \(c_*>0\) will be sufficiently small.
Call a row available if all diagonal entries there have modulus at most one.
By (D-trunc) the number of unavailable rows exceeds any fixed positive fraction with exponentially small probability, by independent bounded concentration.
Condition on diagonal data outside this failure, taking the fraction small enough in terms of \(\eta\).

For each \(F\) of size at most \(2l\), consider scalar inputs \(y_j\) supported on \(F\).
If at least \(c_0 l\) distinct nonexceptional columns \(a\in F\) have \(\max_j|y_{j,a}|\ge1\), then on at least \(c_1 n p_l\) available rows outside \(F\)
\[
                      \left|\sum_j(W_j y_j)_i\right|
                                       > c_1\sqrt{l/n}.                 \tag{5}
\]
Here \(c_0\) is any fixed small constant used below.
With failure \(O(n^{-10})\) this holds simultaneously for all the indicated sets, scales and inputs.
The constants \(c_*,\theta\) can depend on \(c_0,\eta\) and the fixed numbers of channels and colors.

For a fixed input choose one witnessing color \(j(a)\) on each such column, using a relaxed threshold \(1/2\) to allow approximation.
Sum the truncated second moments in (1) over the chosen columns with these colors.
The contribution of rows in \(F\) and of unavailable rows is at most \(2(|F|+\#\{\text{unavailable}\})/n\) per column.
Since every off-diagonal entry has second moment \(1/n\), there are at least \(c n\) available exterior rows whose sum of truncated moments is at least \(c l/n\).
Fix one such row.
For the chosen edges write \(Z_a=W_{j(a),ia}-W'_{j(a),ia}\), and let \(V=\sum_a|Z_a|^2\mathbf1_{\{|Z_a|\le d_n^{-1/2}\}}\).
Then
\[
       \mathbb EV\ge c l/n,\qquad
       \mathbb EV^2\le(\mathbb EV)^2+d_n^{-1}\mathbb EV .
\]
Hence \(V\ge c l/n\) with probability at least \(c p_l\) by the second moment inequality.
The differences have independent fair signs conditional on their values up to sign.
On that event the conditional sign variance of the selected sum with its actual coefficients is at least \(V/4\), and its fourth moment is at most three times the square of its variance by expansion.
One can include the differences of all the other terms in that sign sum, since they are independent and centered under the signs.
Thus with probability at least \(c p_l\) the row difference has modulus above \(c\sqrt{l/n}\).
The triangle inequality yields the same lower bound up to constants for the row itself.
A real or imaginary part then exceeds a smaller threshold in absolute value.

Here are details ensuring uniformity when \(p_l\) is small.
Use the open test that the maximum of the absolute real and imaginary parts exceeds that smaller threshold.
For each fixed input the expected number of successes is at least \(a n p_l\) for a constant \(a>0\).
The tested rows are independent because only exterior-to-\(F\) edges enter.
If a rational input has count below \(a n p_l/4\), select a first such witness.
On independent copied rows its count is at least \(a n p_l/2\) with conditional probability at least \(1/2\) by the variance bound, since \(np_l\) tends uniformly to infinity.
For a fixed label pattern on the two samples with total count \(s\), these two inequalities require \(s\ge a n p_l/2\) and a difference of at least \(s/3\).
After independent swaps per row, that difference is a sum of at most \(s\) independent fair signs, giving probability at most \(2e^{-c s}\).
As in the [two-sample hyperplane count](Yin_C_F0398_v1.md#spread), the number of label patterns for each \(F\) is at most
\(\sum_{v\le2g|F|}\binom{8n}{v}\).
A tiny contraction of the input handles ties in the complementary closed tests.
With all choices of \(F\) the cost is at most \(\exp(C l\log(en/l))\).
For \(p_l=1\) choose \(\theta\) small enough, and otherwise use \(\log(en/l)\le1+c_* d_n\) with \(c_*\) small.
In both cases the cost is absorbed in \(e^{-c n p_l}\), leaving a bound at most \(n^{-12}\) per scale by the same choices, since \(l\log(en/l)\ge\log(en)\).
Take a union and pass from rational approximations with threshold \(1/2\) to the original inputs, reducing the output threshold strictly.
This proves (5).

<a id="propagate"></a>
## Mass outside the largest sites

We also need an upper bound when the tolerance for discarded rows tends to zero.
Except for probability \(O(n^{-9})\), simultaneously at the scales (4), for every channel vector \(y\), the contribution \(My\) on available sites is bounded at each site by
\[
                        C p_l^{-32}\|y\|/\sqrt n                         \tag{6}
\]
outside at most \(c_1 p_l n/2\) sites.
For \(p_l\ge n^{-1/4}\) use the [two-triangle estimate](Yin_C_F0398_v1.md#spread).
For a single triangle the expected supremum of the average of the clipped real coordinate tests is at most \(C/K\) at level \(K/\sqrt n\) on the unit ball.
Take \(K=C'/p_l\), and use bounded differences with tolerance a sufficiently small multiple of \(p_l\).
This costs \(\exp(-c p_l^2 n)\).
Combine the fixed number of triangles, real and imaginary parts, colors and channels.
The sitewise drift and available diagonals satisfy the assertion by a squared norm count.
For \(p_l<n^{-1/4}\), each off-diagonal matrix has Frobenius norm at most \(n^6\) except for probability \(O(n^{-11})\) by the expectation of its square.
This suffices directly.
Both tests (5) and (6) work also for \(M^*\), since only the channel coefficients are adjointed.

Fix a \(d\)-plane on which \(M\) has norm at most \(e^{-t}\), and let \(Z\) be an isometry onto it.
Order its site blocks \(Z_i\) by decreasing Hilbert--Schmidt norms \(u_i\), retaining the actual sites in this order.
Here \(u_i\le\sqrt q\) and \(\sum u_i^2=d\).
Set
\[
                         f(l)=\sum_{i>l}u_i^2+d e^{-2t}.
\]
For \(l_0\le l\le m\) and \(l\le h\le 2l\) we claim
\[
                         f(h)\ge c p_l^{65} l u_l^2 .                    \tag{7}
\]
It suffices to consider \(u_l>0\).
Let \(F\) be the first \(h\) sites.
Among the first \(l\) at least half are nonexceptional.
For a standard complex Gaussian \(g'\in\mathbb C^d\), put \(y=Zg'\).
At each of these sites \(\|y_i\|\ge u_l/2\) with fixed positive probability by the second moment estimate applied to the squared norm.
Thus a fixed positive fraction of \(l\) sites meet this bound with fixed positive probability, by the expectation and the upper bound on the count.
Choose a realization with this property and
\[
                     \|My\|^2+\|\pi_{F^c}y\|^2\le C f(h)
\]
by Markov's inequality, where \(\pi_{F^c}\) keeps all channels outside \(F\).

The joint noise kernel is zero with a uniform lower bound for the stacked map.
At a fixed positive fraction of these sites one common output coordinate of the \(B_j y_i\) has modulus at least \(c u_l\) for some color, by pigeonholing over the coordinates.
Use (5) on that output coordinate, dividing the coefficients on \(F\) by \(c u_l\) and choosing \(c_0\) sufficiently small.
Thus \(M\pi_F y\), with the restriction extended by zero, exceeds \(c\sqrt{l/n}\,u_l\) in norm at each of at least \(c_1 p_l n\) available sites off \(F\).
Remove the exceptions of (6) for \(\pi_{F^c} y\).
Either the bound in (6) is at least half that lower threshold, or \(My\) has at least half the threshold on all remaining sites.
The first case gives \(f(h)\ge c p_l^{64}l u_l^2\), the second \(f(h)\ge c p_l l u_l^2\).
This proves (7).

Suppose \(d\ge4q l_0\).
Start at \(j=\min(m,\lfloor d/(2q)\rfloor)\), where \(f(j)\ge d/2\).
By (7), with \(h=\min(2l,m)\),
\[
            f(l)\le f(h)+l u_l^2\le C(n/l)^{65} f(h).
\]
Doubling up to \(m\) in at most \(C\log(eq n/d)\) steps gives
\[
                         f(m)\ge d\exp(-C\log^2(eq n/d)).                \tag{8}
\]
The case \(l=h=m\) of (7) gives \(m u_m^2\le C f(m)\) since \(p_m=1\) eventually.
All bounds apply to the adjoint with its own ordering.
They do not require an upper bound on the unavailable diagonals.

<a id="delete"></a>
## Testing the rows of a low singular subspace

Use \(\gamma=1/(16(q+1))\) and \(b_t=e^{-\gamma t}\) as in the [channel visibility argument](Yin_C_F0399_v1.md#visibility).
If
\[
                    t\ge C_2\log^2(eq n/d)+T_2
\]
for sufficiently large constants, (8) gives \(f(m)>d e^{-\gamma t}\).
Off the first \(m\) sites the retained squared row mass is therefore at least \(d e^{-\gamma t}/2\), and the maximum squared row norm is at most a constant times this actual retained mass divided by \(m\).
These are precisely the two bounds used in the second branch of that argument, now with no additional exceptional set.
Choose \(\theta\) small enough for the [rectangular estimate](Yin_C_F0399_v1.md#flat) and then the visibility fraction \(\beta>0\) sufficiently small compared to \(\theta\).
In particular removing another \(\beta n\) rows costs at most a quarter of the remaining mass.
The same Gaussian selection and erasure of large coordinates give, if visibility fails, a normalized vector on the retained sites with covariance minimum at most \(C(n/d)e^{-\gamma t}\) and full residual at most \(C e^{-t+\gamma t/2}\).
Both fall below the rectangular threshold after increasing \(C_2,T_2\), with the site bound fixed after \(\theta\) is fixed.
This contradicts the rectangular estimate for \(q>1\), or directly the row mass for \(q=1\).
Thus for every unit \(a\) at least \(\beta n\) sites \(i\) have
\[
            \max_j\|\pi_{\operatorname{ran}Z}(B_j^*a\otimes e_i)\|
                                                 \ge b_t,               \tag{9}
\]
with the corresponding assertion for the adjoint.

If (2) fails with \(k=k_M(t)\), every \(d\ge k/2\) in the low spaces has \(d\ge4q l_0\) and meets this threshold on \(t\), taking \(c\le c_*\) sufficiently small and \(C,T\) sufficiently large.
Indeed failure of the first term forces \(\log(eq n/d)\le c\sqrt t\) for \(C\ge2eq\).
Moreover \(k\ge40q\log n\).
Use the [principal deletion proof](Yin_C_F0399_v1.md#deletion) with (9) on both sides.
The left restriction costs at most \(q\lfloor10\log n\rfloor\), and the right restriction at most that plus \(q^2\), leaving at least \(k/2\) dimensions on each side.
The conditional exterior bound and list count therefore give failure at most \(\exp(-10\lfloor10\log n\rfloor)\) per scale in addition to the input exceptions.
This proves (2).

In particular the count beyond the stated index is at most \(Cn e^{-c\sqrt t}\) at these dyadic levels.
It is zero there at the last such level for large \(n\), since that level is at least \(n^2/2\).
Summing \(C_p t^p e^{-c\sqrt t}\) over the dyadic tail gives uniform integrability for every \(p>0\) on the common eventual event.

<a id="fast"></a>
## Faster restoration using separated copies

We prove the two improvements under (3).
The rows with more than \(o(n)\) exceptional entries can be discarded at a total cost of \(o(n)\) sites in choosing the rows for restoration, by averaging over each color with a sufficiently slow vanishing tolerance.
More explicitly if the union of exceptional pairs has cardinality at most \(\epsilon_n^2 n^2\) with \(\epsilon_n\to0\), discard rows incident to more than \(\epsilon_n n\) exceptional pairs.

Consider a vector sum of independent entries of one remaining row with at least \(c' n\) coefficients of norm at least \(b>0\) in a color, allowing independent added terms.
At radius \(n^{-A-3} b\) its concentration probability in any ball is
\[
                                O_{c'}(n^{-\kappa/2}).                  \tag{10}
\]
To prove this project onto an independent standard complex Gaussian vector.
With probability \(1-O_{c'}(n^{-2})\) at least \(c'n/2\) of the specified scalar coefficients have modulus at least \(b/n\), by Markov on the number of failures.
A vector in the original ball maps within twice its radius of the projected center with conditional probability at least \(3/4\).
Thus it suffices to estimate the scalar event on the good projections.

For each usable entry draw two copies and choose one by an independent fair sign.
With probability \(1-\exp(-c n^\kappa)\), at least \(c n^\kappa\) projected terms have possible values separated by \(b n^{-A-1}\) or more, by (3) and the independent indicator bound.
Condition on the copies.
At least half of these differences project to the real axis or at least half to the imaginary axis with magnitude at least \(b n^{-A-1}/\sqrt2\) on that axis.
Freeze the other signs and orient these choices increasingly on the chosen axis.
The resulting count is the real signed interval estimate of [Erdős, Theorem 1, p. 898](../audits/literature/Erd45/readme.md#interval-theorem), after translation and scaling the smallest half-difference to one.
The interval then fits inside an open interval of length two.
We include the count to specify the estimate in full.
The choices giving the required interval form an antichain of subsets since every strict increase exceeds the interval length.
For \(v\) such choices, a uniformly random permutation gives a nested chain meeting this antichain at most once.
Each subset of cardinality \(h\) occurs with probability \(\binom vh^{-1}\), so the count is at most the middle binomial coefficient, \(O(2^v/\sqrt v)\).
This proves (10), also for sums of differences by conditioning on the subtracted copy.

In the [exterior power test](Yin_C_F0399_v1.md#exterior), retain (11) there and take
\(K_0=n,\ v=n^{-A-3}\) in its proof.
The large norm exception is \(O(n^{-2})\) by the uniform second moment.
A group in the sampling without replacement misses the required positive fraction with conditional probability \(O(1/n)\) by the hypergeometric variance.
The projected coefficient test at each of the \(q\) mixed exterior steps has failure \(O(n^{-\kappa/2})\) by (10).
Thus the conditional probability of \(s_{\min}(T_0)\le u\) is at most
\[
              O(n^{-2})+O(n^{-\kappa/2^{q+1}})
\]
whenever \(2^q n^{q-1}u<(v b)^q\), by the same \(2^q\)-vertex comparison.
In the deletion application \(b=b_t/2,\ u=C e^{-t/2}/b_t\), so this holds for \(t\ge C_0\log n\) since \(1/2-(q+1)\gamma>0\).

In the principal deletion proof now use a fixed integer \(d_0\) so large that \(d_0\kappa/2^{q+1}>35\).
The number of choices per step for an anomalous matrix is still at least \(\beta n/2\), removing the extra \(o(n)\) rows and the previously selected sites.
For \(k\ge 2(qd_0+q^2)\) the left and right restrictions still leave at least \(k/2\) dimensions.
The expected list bound divided by \((\beta n/2)^{d_0}\) is \(O(n^{-35})\), sufficient also after summing over levels.
This works with (9) under (1), and separately with the original visibility alternative and its original exponential input estimates for the common compression even if (1) is unused.
In the latter case take the starting size large enough for the original fixed threshold depending on the compression fraction.
The constants in the new entry index depend only on \(q,\kappa\).
For (2) the original estimates at smaller levels allow \(O(\log n)\) more indices.
Their normalized dyadic contribution up to \(C_0\log n\) is \(O_p((\log n)^{p+1}/n)\) for any fixed log power \(p>0\), with the subscript denoting dependence on \(p\).
This proves both improvements.

## Current assessment

[Selected decision](#decision-columns-reviewed)

## Assessment history

### Decision columns-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:57 |
| status | open |
| reason | A scale-dependent estimate on exterior rows propagates the mass of low singular spaces, and a separate estimate uses polynomially separated copies to shorten the lists. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Column bound](#statement) | Singular counts and logarithmic powers above the exceptional indices. |
| support | [Few indices](#few) | Quantitative improvement under separation and the distinct compression version. |
| argument | [Row test](#proof) | Complete proof including the count of exterior rows. |
| support | [Mass propagation](#propagate) | Leakage estimates and dyadic iteration of the squared row mass. |
| support | [Deletion](#delete) | Visibility, dimension costs and dyadic summation. |
| support | [Faster restoration](#fast) | Sign estimates for projected sums, exterior powers and fixed list length. |
| dependency | [Setting and compression](Yin_C_F0399_v1.md#statement) | Strict compact tuples, array conditions and the alternative improved in the last assertion. |
| dependency | [Triangle bounds](Yin_C_F0398_v1.md#spread) | Clipped averages, independent swaps and hyperplane counts. |
| dependency | [Rectangular estimate](Yin_C_F0399_v1.md#flat) | Exclusion of missing channel covariance after a small erasure on either side. |
| dependency | [Visibility](Yin_C_F0399_v1.md#visibility) | Gaussian column selection and the compression alternative. |
| dependency | [Exterior powers](Yin_C_F0399_v1.md#exterior) | Mixed exterior induction and box probability bound. |
| dependency | [Principal deletion](Yin_C_F0399_v1.md#deletion) | Projection tests, independent reverse exposures and list count. |
| dependency | [Erdős 1945](../audits/literature/Erd45/readme.md#interval-theorem) | Theorem 1, printed p. 898, attribution of the real signed interval bound and the antichain argument proved here. |

### Decision columns-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:02 |
| status | proved |
| reason | The lower bound on truncated column variance propagates the mass of singular subspaces from their effective dimension to a positive fraction of sites. An independent review verifies both this estimate and the shorter lists under separation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Column bound](#statement) | Singular counts and logarithmic powers above the exceptional indices. |
| support | [Few indices](#few) | Quantitative improvement under separation and the distinct compression version. |
| argument | [Row test](#proof) | Complete proof including the count of exterior rows. |
| support | [Mass propagation](#propagate) | Leakage estimates and dyadic iteration of the squared row mass. |
| support | [Deletion](#delete) | Visibility, dimension costs and dyadic summation. |
| support | [Faster restoration](#fast) | Sign estimates for projected sums, exterior powers and fixed list length. |
| dependency | [Setting and compression](Yin_C_F0399_v1.md#statement) | Strict compact tuples, array conditions and the alternative improved in the last assertion. |
| dependency | [Triangle bounds](Yin_C_F0398_v1.md#spread) | Clipped averages, independent swaps and hyperplane counts. |
| dependency | [Rectangular estimate](Yin_C_F0399_v1.md#flat) | Exclusion of missing channel covariance after a small erasure on either side. |
| dependency | [Visibility](Yin_C_F0399_v1.md#visibility) | Gaussian column selection and the compression alternative. |
| dependency | [Exterior powers](Yin_C_F0399_v1.md#exterior) | Mixed exterior induction and box probability bound. |
| dependency | [Principal deletion](Yin_C_F0399_v1.md#deletion) | Projection tests, independent reverse exposures and list count. |
| dependency | [Erdős 1945](../audits/literature/Erd45/readme.md#interval-theorem) | Theorem 1, printed p. 898, attribution of the real signed interval bound and the antichain argument proved here. |
| review | [Independent review](../audits/reviews/Yin_R_F0403_v2.md#finding) | Entire argument including the variable tolerances, asymptotic logarithmic tails and both improvements under the separated copies hypothesis. |
