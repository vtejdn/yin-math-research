---
author: Yin
---

# The exact series at the sparse threshold for bounded free inverses

An isolated vertex of one color has probability \((1-p_n)^{n-1}\) when independent edges of that color are sampled with probability \(p_n\).
For a uniform guarantee of almost sure eventual exactness, the expected number of these vertices gives the entire summability test.
The result allows irregular lower bounds, including sparse subsequences of sizes.

<a id="statement"></a>
## A universal test for every coupling

Let \(p_n\in[0,1]\) be arbitrary and set
\[
                        \theta_n=n(1-p_n)^{n-1}\qquad(n\ge2).
\]
Use independent Hermitian inputs within each size with independent strict upper entries and real diagonal entries across sites and colors.
The total mass outside the point atoms of each strict upper marginal is at least \(p_n\).
Require [diagonal truncation](../tasks/Yin_T_F0013_v2.md#input-model) in every color, so the normalized diagonal entries satisfy \(n^{-1}\sum_i\mathbb E\min(|W_{j,ii}|^2,1)\to0\).
Use the [bounded free inverse tier](../tasks/Yin_T_F0012_v4.md#axis-b-operators) for a fixed affine denominator \(Q\), with the standard free semicircular tuple \(s\) and a faithful trace.

The following assertions hold.

* For each fixed \(Q\) with \(Q(s)^{-1}\) bounded, and every such sequence of one-size laws, for all sufficiently large \(n\),
\[
             \mathbb P\{\det Q(W)=0\}\le C_Q(\theta_n+n^{-2}).          \tag{1}
\]
  The threshold size can depend on the diagonal laws.
  If \(\theta_n\to0\), eventual exactness is therefore possible almost surely under some coupling.
* The guarantee of almost sure eventual exactness for every such \(Q\) and every such sequence of laws under **every** coupling holds if and only if
\[
                             \sum_n \theta_n<\infty .                   \tag{2}
\]
  The guarantee and its sharpness hold also when the raw strict upper entries must be centered with variance one and satisfy (L-off).
  Under these extra assumptions and (2) the [almost sure planar theorem](Yin_C_F0592_v1.md#statement) applies on the full sequence to any fixed affine realization with this denominator.
* For \(p_n=(2\log n+c\log\log n)/n\) eventually with \(c\) fixed, the threshold in (2) is \(c>1\).
  The condition is a universal guarantee over the stated tier.
  A particular denominator or sequence of laws may allow much smaller masses.

The [arbitrary marginal criterion](Yin_C_F0600_v1.md#marginals) remains available for a particular sequence in all tiers.
In particular (1) is only an upper bound and gives no converse for the existence of some coupling.

<a id="argument"></a>
## Reducing to one strict block and a sampled graph

Use the [strict flag](Yin_C_F0385_v15.md#blocks) on the denominator, since free injectivity excludes a shrunk subspace.
Noiseless diagonal blocks are invertible and it suffices to sum failure probabilities over the fixed noisy blocks, without independence between them.
Fix one of order \(q\) and retain only the \(g\) colors with nonzero coefficients \(B_j\).
Use \(D\) for its drift.

There exists a fixed \(\eta>0\) such that at a site with all \(|W_{j,ii}|\le\eta\) the following is impossible for this block of odd order \(q\),
\[
           (S_iD_i)^{\mathsf T}=-S_iD_i,\qquad
           (S_iB_j)^{\mathsf T}=\epsilon_j S_iB_j
                         \quad(S_i\ne0,\ \epsilon_j=\pm1),              \tag{3}
\]
where \(D_i=D+\sum_j W_{j,ii}B_j\).
Indeed the [bounded free exclusion](Yin_C_F0598_v1.md#domain) uses compactness for these equations, the strict expansion kernel argument at the limit and the odd obstruction for auxiliary real and imaginary inputs.
Take a common \(\eta\) for the finitely many blocks, arbitrary positive if no such odd blocks occur.
Call such small sites good, testing all input colors.
By diagonal truncation the expected number of other sites is \(o(n)\).
By independence and the exponential moment at one, the probability of fewer than \(n/2\) good sites is at most \(\exp(-n/2+o(n))\).

It suffices to work on sizes with \(\theta_n\le1\).
On these sizes put
\[
 p=\min(p_n,3\log n/n),\qquad \theta=n(1-p)^{n-1}.
\]
For large \(n\) we have \(\theta\le\theta_n+2n^{-2}\le2\) and
\((\log n)/2\le np\le3\log n\).
The lower bound follows from \((n-1)\log(1-p)\le\log(2/n)\) and \(np^2=o(1)\).
At each position choose independently an atomless component of weight \(p\) by using this amount of the normalized restriction outside the point atoms.
Use the remaining probability for the residual law, which may itself include atomless parts.
The indicators of the first component give independent graphs of common edge probability \(p\) in all retained colors.

We can draw all residual point values, including those not used, before sampling the graphs.
For the atomless component at each possible edge, also sample in advance its cell label in the [monomial decomposition](Yin_C_F0600_v1.md#marginals) for this block.
These choices can all be made independently across positions and of the indicators and diagonals.
Conditionally on them, the diagonal values and the graphs, each present position is an independent draw in its infinite cell.
Conditional singularity has probability either zero or one and requires precisely a determinant identity on the product of those cells.
In fact the feature vectors of the cell lie in its subspace and the law is null on proper subspaces, so nonvanishing anywhere on the product implies nonvanishing almost surely.
All uses of conditional identities may therefore be made with the cells and fixed values held fixed and only a finite number of possible edge masks.

<a id="low"></a>
## Exceptional vertices in the sampled graphs

Use all \(g\) colors together for graph distances, ignoring multiple edges in a path.
Fix \(\varepsilon=1/50\) and a sufficiently small constant \(d>0\).
Call a site low in a color if its degree there is less than \(d\log n\), and nearly low if that degree is at most \(d\log n+1\).
For a binomial variable with parameters \(n-l,p\), \(1\le l\le10\), the probability of being at most \(d\log n+1\) is at most
\[
                            C n^\varepsilon\theta/n .                 \tag{4}
\]
Indeed factor out \((1-p)^{n-l}\le2\theta/n\).
The remaining sum up to \(d\log n+1\) is bounded by the sum of \((4\log n)^k/k!\) in that range.
Using \(k!\ge(k/e)^k\) and then taking \(d\) small gives the bound.
Use \(Z\) for the set of sites low in at least one color and \(t=|Z|\), so \(\mathbb E t\le C n^\varepsilon\theta\).

We discard the following events, with total cost \(O(\theta+n^{-2})\).

* A site is isolated in one color, of probability at most \(g\theta\) by the union bound, or \(t>n^{1/7}\), covered by Markov's inequality.
* A site is nearly low in two colors, or two distinct nearly low sites lie at distance at most six.
  The first has probability at most \(C n^{2\varepsilon-1}\theta^2\) by independence and (4).
  For the second, specify a simple path of length \(l\le6\), the colors of the path edges and the two tested colors.
  Require the path and test the degrees from the endpoints only to vertices outside the path.
  These tests are independent of one another and of the path.
  Their joint probability with the path is at most \(p^l(C n^\varepsilon\theta/n)^2\).
  The union over at most \(C n^{l+1}\) choices at each length costs at most \(C(\log n)^6 n^{2\varepsilon-1}\theta^2=O(\theta)\).
* The maximum degree exceeds \(D_*\log n\) in some color.
  Taking \(D_*>3(e-1)+5\), the exponential moment at one gives a union bound \(O(n^{-3})\).

There is now at most one low color \(j_i\) at each \(i\in Z\), and no edges between vertices of \(Z\).
Every vertex outside \(Z\) has at most one neighbor in \(Z\).
The core \(C=[n]\setminus Z\) has minimum degree at least \(d\log n\) in each color even internally.
Indeed any loss dropping a degree below this threshold would give a nearly low vertex adjacent to one in \(Z\).
Every low color has at least one variable edge to the core.
The other colors at that site have at least \(d\log n\) neighbors there.

<a id="graphs"></a>
## Uniform graph properties on the core

We verify the hypotheses of the [common set for attachments](Yin_C_F0602_v1.md#attachments).
For \(t=0\) the same estimates will give the [unbordered product test](Yin_C_F0600_v1.md#statement).
Here the potentially large probability of lower degree failures has already been separated off.
We describe the remaining choices of constants and exceptional probabilities explicitly.

Use \(h=gq(q+1)/2\) and \(L=20(h+gq+q+1)\).
Apply the labeling step of the [partition proof](Yin_C_F0598_v1.md#sampling) to the core, where all degrees are between \(d\log n\) and \(D_*\log n\).
It gives \(2q\) parts with at least \(d_0\log n\) neighbors in each part at every vertex in each color, \(d_0=d/(4q)\).
Indeed the independent label failure bounds have a fixed positive exponent, the dependency degrees are \(O(\log^2 n)\), and exactly the same local lemma inequalities apply.
This is a deterministic existence conclusion for each such core.
Every part has at least \((d_0/D_*)|C|\) sites.
Use \(\tau=d_0/(2D_*)\).

Put \(\zeta=d_0/(4(L+1))\).
Outside probability \(O(n^{-3})\), no set of \(v\le\gamma n\) sites in the original sample spans \(\zeta v\log n\) or more edges in any single color, for some sufficiently small fixed \(\gamma>0\).
Indeed the [binomial estimate for small sets](Yin_C_F0598_v1.md#sampling) uses only \(p\le3\log n/n\) in this step.
It gives \((v/n)^{\zeta v\log n/4}\) after the union over sets of that size, and \(\zeta\log(1/\gamma)>16\) suffices.
Choose \(\beta<\min(\tau/100,\gamma/(L+1))\), then \(\delta>0\) as small as required in the [bordered hypotheses](Yin_C_F0601_v1.md#statement).
Use \(a_*=2g+1\) and a fixed integer \(b\) large enough for both the [bordered infinite-product test](Yin_C_F0602_v1.md#statement) and the [unbordered test](Yin_C_F0600_v1.md#argument) with these constants.

For the other graph property apply the [two-sample rank count](Yin_C_F0598_v1.md#sampling-rank) to the original sample with \(k_0=\lceil\delta n/2\rceil\).
It gives for each color, even after \(b\) incident deletions per vertex, fewer than \(k_0^2\) ordered off-diagonal nonzeros in any rank at most \(q\) matrix zero on the remaining edges in both orientations.
To see the uniform probability bound, use \(m_0=\lfloor p(\delta/2)^2n^2/8\rfloor\) marks.
The second graph has expected count at least \(4m_0\) on the support of a witness, and \(bn\le m_0/10\) for large \(n\).
The fair assignment and polynomial dimension estimate therefore bound failure by
\[
              2 e^{-c_0m_0}\binom{2qn+2m_0}{2qn}=O(n^{-3})
\]
with a fixed \(c_0>0\), since \(m_0\) is of order \(n\log n\).
The property passes to induced subgraphs by extending a witness by zero and extending the deletions by none at removed sites.
For every size \(n'=n-O(n^{1/7})\) in use, \(k_0\le\lceil\delta n'\rceil\).

If \(t>0\), choose the \(v_i\) of the attachment test among the neighbors of \(i\) in color \(j_i\).
They are distinct.
For each such pair choose the three lists, using the other colors at \(i\) and every color at \(v_i\).
Each choice has at least \(d\log n\) candidates in the core before exclusions, and within a pair we exclude only boundedly many sites to make all these choices distinct and avoid \(v_i\).
Lists from different pairs cannot intersect since they stay within distance two of their respective low vertices, separated by distance greater than six.
The same separation shows that any vertex can have neighbors from at most one such group of sites.
In particular it has at most one neighbor among the designated \(v_i\)'s and at most \(a_*\) in each indicated pivot set.
The bounds on the border orders and list sizes hold since \(t\le n^{1/7}\), \(q,g\) are fixed and \(|C|=n-o(n)\).

In the core or the core minus the selected \(v_i\)'s use the inherited parts.
After removing the indicated vertices, omitting neighbors in the pivot set and deleting at most \(b\) edges per vertex and color, every retained vertex still has at least \(d_0\log n/2\) neighbors available in each part and color for large \(n\).
The same holds after removing at most \(3t\) core vertices with at most three neighbors there per vertex and color, for the overlap condition.
Every part still has size at least \(\tau n'\).
A failure of expansion for \(u\le\beta n'\) sites would put at least \(d_0u\log n/4\) edges of a single color on at most \((L+1)u\) sites by adjoining the available neighbors outside the set in the failed part.
This contradicts the small-set estimate.
The maximum degree is less than \((n')^{1/8}\), and the [cut and component argument](Yin_C_F0598_v1.md#graph) yields connected nonbipartite colors also in the required overlaps.
This verifies the graph hypotheses simultaneously without conditioning the degree estimates on an adaptively chosen set of vertices.

<a id="conditional"></a>
## Revealing the incident edges last

With at least \(n/2\) good sites, the core contains a good site.
An invertible alternating family on the core at odd total order \(qn\) is excluded.
Indeed \(q\) would be odd, even walks and an odd closed walk in each color would give transpose signs at each site by [the noise equations](Yin_C_F0598_v1.md#uniqueness), and the diagonal equation would give (3).
For \(t=0\) the unbordered product test therefore precludes singularity with positive conditional probability.

For \(t>0\) we must avoid conditioning the rare neighborhoods on the separation and rank events.
Fix the set \(Z\), its low colors and the realized masks on \(C\).
Use only the following conditioning event in addition to the data drawn in advance.

1. There are no edges inside \(Z\).
2. The fixed core masks have minimum degree at least \(d\log n\) in each color internally.
3. At each \(i\in Z\) the degree into \(C\) is less than \(d\log n\) in \(j_i\) and at least \(d\log n\) in each other color.

These events for different prescribed sets, colors and core masks are disjoint, since they identify all low sites and their unique low colors.
They cover all remaining samples of positive \(t\), and may include samples discarded earlier.
On each such event of positive probability the masks from \(i\) into \(C\) in each color have independent Bernoulli laws restricted just by their respective count conditions.
In the low color exchangeability gives probability at most \(d\log n/|C|\) of a specified neighbor.
In each other color the probability is at most \(2p\), since the count restriction has probability at least \(1/2\) for large \(n\).
For this last estimate, the mean is \(|C|p\ge(\log n)/3\) and the binomial variance is at most the mean, so Chebyshev applies with the chosen small \(d\).

Within this conditional space all samples still under consideration that have a determinant identity are among the attachments in the [common-set result](Yin_C_F0602_v1.md#attachments).
If there are no such samples the contribution is zero.
Otherwise the core condition and the hypotheses about core deletions hold for this fixed core and the common set has size at most \((6q+2)t\).
It can be taken fixed before drawing the incident masks, since only the core and the finite list of possible masks and fixed data are involved.
Every remaining singular case requires at least one incident edge to that set.
In particular there is no union bound over possible choices of the common set.
The conditional probability of these cases is bounded by
\[
                            C t^2\log n/n .
\]
This estimate counts allowed cases by a larger event under the stated conditioning and does not divide by the probability of separation.
One may restrict the conditioning events to \(t\le n^{1/7}\).
Summing their contributions gives at most \(C n^{1/7}(\log n)\mathbb E t/n=O(\theta)\).
Together with the discarded probabilities and the finite sum over blocks this proves (1).

The [coupling criteria](Yin_C_F0600_v1.md#marginals) give both the assertion about some coupling and sufficiency of (2) for every coupling.
Eventual exactness permits the full sequence in the planar theorem when the upper hypotheses there are added.

<a id="sharp"></a>
## Necessity for the uniform guarantee

Suppose \(\sum_n\theta_n=\infty\).
Put \(w_n=\min(1,\theta_n)\), so \(\sum_n w_n=\infty\), and take
\[
             \epsilon_n=(1+\textstyle\sum_{j=2}^n w_j)^{-1/2}.
\]
Then \(\epsilon_n\to0\), \(n\epsilon_n\ge\sqrt n\) and \(\sum_n \epsilon_n w_n=\infty\), the last by comparison with the increments of the square root of the partial sums with one added.
Use \(p'_n=\max(p_n,\log n/(2n))\).
The quantity \(\min(1,n(1-p'_n)^{n-1})\) equals \(w_n\) for large \(n\), since \(n(1-\log n/(2n))^{n-1}\sim\sqrt n\).
Indices with \(p'_n>1/2\) contribute a finite sum of \(w_n\).

Adapt the [isolated-site example](Yin_C_F0598_v1.md#sharp) with one color, \(Q(x)=x-3\) and \(\lfloor n\epsilon_n\rfloor\) prescribed diagonal entries of \(W\) equal to three, the others zero.
This denominator has bounded free inverse.
Each raw upper entry is independently \(\chi U/\sqrt{p'_n}\), where \(\chi\) is Bernoulli with parameter \(p'_n\) and \(U\) is independent uniform on \([-\sqrt3,\sqrt3]\).
Its atomless mass is \(p'_n\), it has mean zero and variance one, and (L-off) holds since \(\sqrt{3/(np'_n)}\to0\).
The diagonals satisfy (D-trunc).
On the retained indices \(p'_n\le1/2\) the number \(Y\) of isolated prescribed sites has
\[
       \mu=\mathbb E Y=\lfloor n\epsilon_n\rfloor(1-p'_n)^{n-1},
             \qquad \mathbb EY^2\le\mu+2\mu^2 .
\]
This uses a single shared edge for two given sites.
Hence \(\mathbb P(Y>0)\ge\mu/(1+2\mu)\ge c_1\epsilon_n w_n\) for some fixed \(c_1>0\) at all large retained indices.
Every such event gives a zero row of \(Q(W)\).
The series diverges and independent sizes give infinitely many singular evaluations almost surely, as required.
Finally the logarithmic window has \(np_n^2\to0\) and \(\theta_n\sim 1/(n(\log n)^c)\), giving exactly the stated threshold.

## Current assessment

[Selected decision](#decision-series-reviewed)

## Assessment history

### Decision series-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:00 |
| status | open |
| reason | The proposed estimate separates small degrees and then conditions on the remaining graph. Its uniformity, the series test and the example await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform series](#statement) | One-size bound with arbitrary atomless mass lower bounds, every-coupling equivalence and sharp critical window. |
| argument | [Conditional entries](#argument) | Whole proof, starting with the fixed flag, compactness and independent component selection. |
| support | [Low degrees](#low) | Number, separation and internal core degree even on sparse subsequences. |
| support | [Graph properties](#graphs) | Labeling, rank, simultaneous expansion, three lists and all deletion hypotheses. |
| support | [Incident masks](#conditional) | Disjoint conditioning events, conditional exchangeability and common-set probability. |
| support | [Sharpness](#sharp) | Slowly vanishing diagonal count and necessity with the full upper moment hypotheses. |
| support | [diagonal truncation](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence, normalization and diagonal condition. |
| support | [bounded free inverse tier](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free inverse and exactness question. |
| dependency | [almost sure planar theorem](Yin_C_F0592_v1.md#statement) | Full-sequence weak consequence after eventual invertibility. |
| dependency | [coupling criteria](Yin_C_F0600_v1.md#marginals) | Monomial cells and both coupling tests. |
| dependency | [strict flag](Yin_C_F0385_v15.md#blocks) | Tight flag and determinant factorization. |
| dependency | [bounded free exclusion](Yin_C_F0598_v1.md#domain) | Small-site exclusion by the bounded free tier. |
| dependency | [common-set result](Yin_C_F0602_v1.md#attachments) | Full attachment assumptions, selected neighbors and the common set. |
| dependency | [unbordered product test](Yin_C_F0600_v1.md#statement) | Product criterion with no exceptional vertices. |
| dependency | [binomial estimate for small sets](Yin_C_F0598_v1.md#sampling) | Deterministic labeling step and small-set estimates with the changed lower degree premise. |
| dependency | [bordered hypotheses](Yin_C_F0601_v1.md#statement) | Constants and rank and pivot requirements. |
| dependency | [bordered infinite-product test](Yin_C_F0602_v1.md#statement) | Extra graph requirements after excluding the selected sites. |
| dependency | [unbordered test](Yin_C_F0600_v1.md#argument) | Choice of the deletion allowance in the unbordered case. |
| dependency | [two-sample rank count](Yin_C_F0598_v1.md#sampling-rank) | Rank test with the lower bound on the new sampling rate. |
| dependency | [cut and component argument](Yin_C_F0598_v1.md#graph) | Connectivity under removal of the indicated sites. |
| dependency | [the noise equations](Yin_C_F0598_v1.md#uniqueness) | Signs from the connected nonbipartite colors. |
| dependency | [isolated-site example](Yin_C_F0598_v1.md#sharp) | Second moment and diagonal obstruction adapted to arbitrary sequences. |

### Decision series-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:07 |
| status | proved |
| reason | The independent review verifies the event decomposition before sampling incident masks, the separation and rank estimates and the construction for every divergent series. The equivalence concerns the universal guarantee for every coupling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform series](#statement) | One-size bound with arbitrary atomless mass lower bounds, every-coupling equivalence and sharp critical window. |
| argument | [Conditional entries](#argument) | Whole proof, starting with the fixed flag, compactness and independent component selection. |
| support | [Low degrees](#low) | Number, separation and internal core degree even on sparse subsequences. |
| support | [Graph properties](#graphs) | Labeling, rank, simultaneous expansion, three lists and all deletion hypotheses. |
| support | [Incident masks](#conditional) | Disjoint conditioning events, conditional exchangeability and common-set probability. |
| support | [Sharpness](#sharp) | Slowly vanishing diagonal count and necessity with the full upper moment hypotheses. |
| support | [diagonal truncation](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence, normalization and diagonal condition. |
| support | [bounded free inverse tier](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free inverse and exactness question. |
| dependency | [almost sure planar theorem](Yin_C_F0592_v1.md#statement) | Full-sequence weak consequence after eventual invertibility. |
| dependency | [coupling criteria](Yin_C_F0600_v1.md#marginals) | Monomial cells and both coupling tests. |
| dependency | [strict flag](Yin_C_F0385_v15.md#blocks) | Tight flag and determinant factorization. |
| dependency | [bounded free exclusion](Yin_C_F0598_v1.md#domain) | Small-site exclusion by the bounded free tier. |
| dependency | [common-set result](Yin_C_F0602_v1.md#attachments) | Full attachment assumptions, selected neighbors and the common set. |
| dependency | [unbordered product test](Yin_C_F0600_v1.md#statement) | Product criterion with no exceptional vertices. |
| dependency | [binomial estimate for small sets](Yin_C_F0598_v1.md#sampling) | Deterministic labeling step and small-set estimates with the changed lower degree premise. |
| dependency | [bordered hypotheses](Yin_C_F0601_v1.md#statement) | Constants and rank and pivot requirements. |
| dependency | [bordered infinite-product test](Yin_C_F0602_v1.md#statement) | Extra graph requirements after excluding the selected sites. |
| dependency | [unbordered test](Yin_C_F0600_v1.md#argument) | Choice of the deletion allowance in the unbordered case. |
| dependency | [two-sample rank count](Yin_C_F0598_v1.md#sampling-rank) | Rank test with the lower bound on the new sampling rate. |
| dependency | [cut and component argument](Yin_C_F0598_v1.md#graph) | Connectivity under removal of the indicated sites. |
| dependency | [the noise equations](Yin_C_F0598_v1.md#uniqueness) | Signs from the connected nonbipartite colors. |
| dependency | [isolated-site example](Yin_C_F0598_v1.md#sharp) | Second moment and diagonal obstruction adapted to arbitrary sequences. |
| review | [Independent review](../audits/reviews/Yin_R_F0607_v1.md#finding) | Singularity probability and the sharp series for every-coupling exactness at arbitrary atomless mass lower bounds. |
