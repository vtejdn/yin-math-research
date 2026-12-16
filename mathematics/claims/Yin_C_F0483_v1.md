---
author: Yin
---

# Left inverses for stacked Hermitian input equations by stopping paths at repeated sites

<a id="statement"></a>
## A criterion using one or two colors at a site

Use \(d\ge2\) independent Hermitian matrices of size \(n\), with all upper triangle entries independent within and across colors.
Assume centered strict uppers of second absolute moment \(1/n\).
Use arbitrary real diagonals \(x_{ij}=(W_j)_{ii}\).
Let \(A_1,\ldots,A_d\) be fixed complex \(m\)-square matrices and put
\[
    D=\operatorname{col}_{j=1}^d
            (I_m\otimes W_j-A_j\otimes I_n),\qquad
                        M_{ij}=x_{ij}I_m-A_j .
\]
Here \(\operatorname{col}\) stacks the indicated blocks vertically.
In site order the equations \(y=Dv\) read
\[
                 y_{ij}=M_{ij}v_i+\sum_{l\ne i}(W_j)_{il}v_l .
\]

Fix \(0<\rho<1\).
Assume at each site almost surely that for every pair of distinct colors one can choose two matrices \(K_{ij}\), supported on that pair and zero for the other colors, with
\[
            \sum_j K_{ij}M_{ij}=I_m,\qquad
                              \sum_j\|K_{ij}\|^2\le\rho .               \tag{1}
\]
Use measurable choices depending just on the diagonals.
Here \(\|\cdot\|\) is operator norm.
A site is good if for **each** color (1) is possible using that color alone, meaning that every \(M_{ij}\) is invertible with \(\|M_{ij}^{-1}\|^2\le\rho\).
Call the other sites exceptional and put \(\Lambda_n\) equal to their expected number.

In each row of the table there is an event \(\mathcal G_n\) on which \(D\) has a left inverse \(K\), with the following bounds.
Use the unnormalized Hilbert–Schmidt norm and assign zero to \(K\) off the event.
All constants may depend on \(d,m,\rho\).

| Hypothesis | \(\mathbb P(\mathcal G_n^c)\) at most | Bound for \(\|K\|_{\rm HS}^2/n\) |
| --- | --- | --- |
| \(d\ge6\) | \(C/n^2\) | bounded in expectation |
| \(d\ge4\) | \(C(1+\Lambda_n+\Lambda_n^2)/n^2\) | bounded in expectation |
| \(d\ge5\) | \(C/n\) | bounded in expectation |
| \(d\ge3\) | \(C(1+\Lambda_n)/n\) | bounded in expectation |
| \(d\ge3\) with (L-off) | \(o(1)\) | bounded in expectation |
| \(d=2\) with (L-off) and \(\Lambda_n=O(1)\) | \(o(1)\) | bounded in probability |

Only the last two rows assume [the off-diagonal Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model), in the given normalization.
For instance, with \(d\ge4\) and \(\Lambda_n=O(1)\), in every coupling almost surely \(s_{\min}(D)\ge n^{-2}\) eventually.
This follows by summability and Markov's inequality on \(\mathcal G_n\).
The estimate develops the [proposal using stopped paths](../ledger/Yin_L_F0080_v12.md#stopped) for [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions).

<a id="proof"></a>
## Orthogonality of trails

Condition on all diagonals.
Starting at every site use (1) to expand
\[
           v_i=\sum_j K_{ij}y_{ij}
                -\sum_{l\ne i}\sum_j(W_j)_{il}K_{ij}v_l .             \tag{2}
\]
The choices can depend on the site and color path so far and on the diagonals alone.
At each step choose only colors unused on earlier edges incident to the present site.
This condition ensures that every unordered colored edge occurs at most once in a path, including paths which immediately return by a different color.
A return is a step whose destination is any previously visited site.
Stop by the third return or earlier as specified below.
There are finitely many terms, since after \(\ell\) steps with \(k\) returns there are exactly \(\ell+1-k\) distinct sites.
The expansion gives a matrix identity
\[
                             I=TD+B.                                  \tag{3}
\]
The matrix \(T\) records the first sum in (2) at every node expanded, while \(B\) records the coefficients of the vectors left at the stopping sites.

In a fixed block of \(T\) or \(B\), two terms with different sets of unordered colored edges are orthogonal in conditional mean square.
Indeed at least one independent centered entry occurs just once across the two products.
For a fixed starting site and fixed edge set the number of traversals with \(k\le3\) returns is bounded by a numerical constant.
View the edges with colors as a multigraph without loops, possibly with parallel edges.
For positive length there are at most two degree-one vertices, and the sum of the degrees minus two at each vertex is \(2k-2\).
Thus the total excess over two at vertices of degree at least three is at most \(2k\), and the sum of degrees there is at most \(6k\).
Ordering the incident edges for choices at these vertices and making the initial choice if elsewhere suffices, since continuation at any degree-two vertex after arrival is forced.
For zero length there is just the initial choice of (1), fixed given the diagonals.
Cauchy–Schwarz now costs only a bounded factor within each edge set.

For a site string of length \(\ell\), summing the squared norms of the nonrandom coefficient products over the admissible color branches costs at most \(m\rho^\ell\) in squared Hilbert–Schmidt norm.
This follows by summing the product of squared operator norms down the tree of choices using (1), with one further factor at most \(\rho\) for a terminal residual in \(T\).
The conditional second moment of each random product is \(n^{-\ell}\) by independence.
There are at most \((1+\ell)^{2k} n^{\ell+1-k}\) site strings, by specifying the \(k\) return positions and the earlier sites to which they return.
Thus
\[
             \mathbb E\|T\|_{\rm HS}^2\le Cn,\qquad
             \mathbb E\|B_k\|_{\rm HS}^2\le Cn^{1-k},                 \tag{4}
\]
where \(B_k\) denotes the stopped terms with \(k\) returns.
The bounds also apply to selected subsets of terms determined by the diagonals and the paths.
For lengths greater than \(J\) the bounds have an additional factor at most \(C\sum_{\ell>J}(1+\ell)^6\rho^\ell\).
All these bounds hold conditionally as well.

For the unconditional bound on \(B_k\), imposing at least \(b\le2\) distinct exceptional sites on the string gives the improvement
\[
                   C n^{1-k}(\Lambda_n/n)^b .                          \tag{5}
\]
Indeed mark their first occurrences, at cost at most \((1+\ell)^b\), and sum the probabilities for their distinct labels.
These probabilities factor by diagonal independence, and the sum is at most \(\Lambda_n^b\) in place of \(n^b\).
The additional length factor is summable against the geometric weight.

<a id="choices"></a>
## Reserving colors for late returns

In these four constructions take \(\mathcal G_n=\{\|B\|\le1/2\}\).
Then (3) gives \(K=(I-B)^{-1}T\) there, proving the desired expectation bound by (4).
It remains to estimate \(\mathbb E\|B\|_{\rm HS}^2\).

For six colors, at any site visited for the first time, choose two colors from \(\{1,2,3\}\) avoiding the incoming one.
At every return before the third, choose any two unused incident colors.
This is always possible.
Every arrival edge before expansion was sent from a new site except possibly the single edge leaving the first return on the way to the second.
Every other edge so far, including earlier exits from the present site, was also sent using the first three colors.
Thus at most four colors have been used upon arrival at the second return.
At the first there are at most three.
Stopping at the third gives \(C/n^2\) by (4).
For five colors stop at the second return, giving \(C/n\) since the first three colors suffice until the first return.
Extra colors in these and subsequent rules can be ignored.

With at least three colors there is another rule.
On a simple path of good sites choose just one color from the first two at each step, avoiding the incoming one.
After encountering an exceptional site, use pairs avoiding the incoming color at new sites.
Stop at the first return if any exceptional site has been seen by then.
Otherwise all choices to this point used just the first two colors and the current site is good.
Use a fresh single color there, continue at new sites with the usual avoidance rule and stop at the second return.
The first stop costs \(C\Lambda_n/n\) by (5), and the other costs \(C/n\).

For four colors we can do better.
Use the following rules.

* Before the first return, with no exceptions seen, continue with one of the first two colors avoiding the incoming one.
  On first reaching an exceptional site, choose any two colors avoiding the incoming one.
  Along each resulting branch retain a pair consisting of the actual outgoing color and the incoming color at this site, adding any other color to the outgoing one if the site was the start.
  Continue on subsequent good new sites using this pair one color at a time with the same avoidance.
  After two distinct exceptional sites have been visited, use any admissible pair at new sites.
* At the first return stop if two distinct exceptional sites have been visited.
  With just one exceptional site and a return to that site, all edges incident to it on the path have colors within the retained pair.
  Thus two unused colors remain.
  With a return to a good site, at most three incident edges have been used there, leaving at least one color.
  When no exceptions have been seen, choose the single exit color from the first three.
* Between the first and second returns, as long as no exceptional site has been seen, choose a single color among the first three avoiding the incoming one.
  In all other cases at new sites choose any two avoiding the incoming one.
  At the second return stop if any exceptional site has been seen.
  Otherwise only the first three colors have been used and the good site allows a single fresh exit color.
  Continue on new sites with any pair avoiding the incoming one and stop on the third return.

Applying (5) for \((k,b)=(1,2),(2,1),(3,0)\) gives the second row of the table.

<a id="cycle"></a>
## Norm decay for terms with one return

For the remaining two rows assume (L-off).
Consider any part of \(B\) made of paths stopped at their **first** return.
Denote it by \(C_n\).
We claim \(\|C_n\|\to0\) in probability.
By (4) it suffices to prove this at each fixed maximum length \(J\), taking \(J\to\infty\) last.

For fixed \(0<\eta<1/2\), truncate each strict upper \(w\) at \(|w|\le\eta\) by discarding the rest and recentering.
The resulting variables \(\widehat w\) have magnitude at most \(2\eta\), second moment at most \(1/n\) and
\[
         \mathbb E|w-\widehat w|^2
                        \le\mathbb E|w|^2\mathbf1_{\{|w|>\eta\}} .
\]
Keep path choices unchanged, using reflections for reversed edges.
In expected squared Hilbert–Schmidt norm the change to the stopped matrix at this fixed length cutoff is \(o(1)\).
Indeed telescope the product at one marked edge.
The orthogonality argument still applies since every version used at an edge is centered, and within an edge set the multiplicities including the marked position are bounded in terms of \(J\).
At length \(\ell\) with one return there are \(\ell\) distinct sites.
For each given marked unordered colored edge there are at most \(C_J n^{\ell-2}\) remaining choices including the orientations and colors.
The other entries give \(n^{1-\ell}\) in the squared bound, so the total is at most
\[
       \frac{C_J}{n}\sum_{j,i<l}
            \mathbb E|(W_j)_{il}|^2\mathbf1_{\{|(W_j)_{il}|>\eta\}}
                      =o(1).
\]

Write \(C\) for the truncated matrix at lengths up to \(J\).
Expand \(\mathbb E\operatorname{Tr}((C^*C)^2)\), conditioning first on the diagonals.
Four paths are joined at their endpoints by the trace, making a connected colored multigraph on \(v\) distinct sites with \(e\) distinct unordered colored edges.
An edge used just once gives zero.
For every other pattern the absolute sum over labellings is at most
\[
                   C_J n^{v-e}(2\eta)^{\sum_f(m_f-2)}
\]
where \(m_f\) counts appearances of edge \(f\), using \(\mathbb E|\widehat w|^{m_f}\le(2\eta)^{m_f-2}/n\).
There are finitely many patterns.
Each path contains a cycle, possibly of length two with parallel edges.
Thus \(e\ge v\), and for equality the graph has only one cycle, as seen by removing a spanning tree's single extra edge.
Each path then traverses the entire cycle, so its edges have multiplicities at least four.
The fourth moment is bounded by \(C_J(n^{-1}+\eta^2)\).
Since it dominates \(\mathbb E\|C\|^4\), taking \(n\) large first and \(\eta\) small second gives the claim.
For \(d\ge3\) we may simply choose two fresh colors at each new site and stop at the first return.
The claim proves the fifth row using (3) and (4).

<a id="two"></a>
## A separate estimate for two colors

For \(d=2\) start with (1) on both colors at every starting site.
At later good new sites use the color different from the incoming one.
Stop at the first return or the first visit at positive time to an exceptional site, whichever is earlier.
Decompose \(B\) with starting sites as rows, terminal sites as columns and \(O,E\) denoting good and exceptional sites.
The norm of \(B_{OO}\) vanishes in probability by the first-return argument.
For \(B_{OE}\) the squared Hilbert–Schmidt norm has expectation \(O(1)\), by (5) with \((k,b)=(0,1),(1,1)\) and \(\Lambda_n=O(1)\).
For the entire row block starting in \(E\) the expected squared Hilbert–Schmidt norm is \(O(1/n)\).
Indeed for a stop with no return the two exceptional sites are distinct, giving \((0,2)\).
A stop with a return uses \((1,1)\).

Write \(B=N+H\), keeping just block \(OE\) in \(N\).
Thus \(N^2=0,\ \|N\|=O_{\mathbb P}(1)\), and \(\|H\|\to0\) in probability.
On the event \(\|(I+N)H\|\le1/2\), of probability tending to one, use
\[
             (I-B)^{-1}=(I-(I+N)H)^{-1}(I+N)
\]
which is bounded in probability there.
Equation (3) and the estimate for \(T\) prove the final row.

## Current assessment

[Selected decision](#decision-trails-reviewed)

## Assessment history

### Decision trails-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:50 |
| status | open |
| reason | Stopping on repeated sites yields square-summable coefficients by orthogonality of colored edges. Adaptive color choices reserve enough equations for two late returns. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Left inverse bounds](#statement) | Table of probabilities, norm bounds and almost sure lower estimate. |
| argument | [Orthogonality](#proof) | Distinct edges, multiplicities, conditional second moments and marked vertices. |
| support | [Choices at returns](#choices) | First four cases of the table including four colors with few exceptional sites. |
| support | [One return](#cycle) | Truncation and fourth trace estimate under the averaged Lindeberg condition. |
| support | [Two colors](#two) | Triangular form in the good and exceptional sets and a bounded inverse in probability. |
| dependency | [The off-diagonal Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model) | Normalized off-diagonal tail condition only in the last two rows. |
| dependency | [Proposal using stopped paths](../ledger/Yin_L_F0080_v12.md#stopped) | Motivating strategy for three and seven colors. Proof and other choices given here. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Purpose for pencil limits. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Purpose for scalar polynomial limits. |

### Decision trails-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:54 |
| status | proved |
| reason | The six estimates follow from pathwise color choices, independent edge products and the norm bound for first returns. Independent inspection verified the exceptional site improvement and the two-color decomposition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Left inverse bounds](#statement) | Table of probabilities, norm bounds and almost sure lower estimate. |
| argument | [Orthogonality](#proof) | Distinct edges, multiplicities, conditional second moments and marked vertices. |
| support | [Choices at returns](#choices) | First four cases of the table including four colors with few exceptional sites. |
| support | [One return](#cycle) | Truncation and fourth trace estimate under the averaged Lindeberg condition. |
| support | [Two colors](#two) | Triangular form in the good and exceptional sets and a bounded inverse in probability. |
| dependency | [The off-diagonal Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model) | Normalized off-diagonal tail condition only in the last two rows. |
| dependency | [Proposal using stopped paths](../ledger/Yin_L_F0080_v12.md#stopped) | Motivating strategy for three and seven colors. Proof and other choices given here. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Purpose for pencil limits. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Purpose for scalar polynomial limits. |
| review | [Independent review](../audits/reviews/Yin_R_F0487_v1.md#finding) | The full table, multiplicities, all color choices, Lindeberg truncation, fourth trace calculation and the stated almost sure singular value bound. |
