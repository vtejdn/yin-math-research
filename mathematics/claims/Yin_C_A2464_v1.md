---
author: Yin
---

# How many rows can occur first among the three neighbors of a column?

I obtained this result on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
Pair the rows and columns of a trinomial along one of its terms and let the pairs pass through a cut in any stationary order.
The largest average rank gain in this calculation is exactly the largest fraction of rows seen by taking the earliest neighbor of each column.
The latter test uses only six comparisons per row.
The two tests can use different orders.
I use the comparison by ordered rows in [C2462](Yin_C_A2462_v1.md#statement).

## Statement

### Two optimizations

Let \(Q=\langle g,h\rangle\) be noncyclic, with \(g,h,h^{-1}g\) of infinite order.
The column \(c_x\) at \(x\in Q\) is joined to rows \(r_x,r_{gx},r_{hx}\).
Stationarity means invariance in law under simultaneous right translations.

Take a random stationary total order on \(Q\).
In each triple \(x,gx,hx\) mark the earliest point.
Set
\[
 b=\max\mathbb P(1\text{ is marked at least once}) .                  \tag{1}
\]
The maximum is over such laws.
Full coverage \(b=1\) means that some such law makes the map from columns to their earliest neighbors bijective almost surely.

Use a second test with the same class of laws.
Place \(r_x,c_x\) consecutively in that order at the event for \(x\).
A cut uses earlier rows and later columns.
For a finite component count the rank increase when the row enters and the rank decrease when its column leaves as in [C2462](Yin_C_A2462_v1.md#sites-and-cuts), using any nonzero scalar on each edge.
The following prescription works even with infinite paths.

Omit the edges \(c_y r_y\) temporarily.
At event \(x\) take just the rows with index at most \(x\) and columns with index at least \(x\), using the chosen order.
Look at the two paths containing \(c_x,r_x\), respectively.
Use both endpoints of each, taking the site twice for a singleton.
Put
\[
 \begin{split}
 u_x&=\mathbf 1\{\text{both ends on the path of }c_x
                                      \text{ are columns}\},\\
 v_x&=\mathbf 1\{\text{at least one end on the path of }r_x
                                      \text{ is a column}\}.
 \end{split}
\]
An infinite end may be counted as either kind, almost surely without affecting either answer.
Indeed if on each side we inspect just \(2m\) edges from the site and regard any end still undetermined as arbitrary, the probability of ambiguity in either bit at a given event is at most \(2/m\), for each integer \(m\ge1\).

With the omitted term restored, the two counts for the pair are
\[
 d_{r_x}=u_x\vee v_x,\qquad d_{c_x}=1-u_xv_x.                         \tag{2}
\]
These are the finite component counts whenever the components involved are finite.
In general they are the limits in probability of the counts after the sparse deletions in the proof.
For every law,
\[
 \mathbb E(u_1+v_1)=1,\qquad
 \mathbb E d_{r_1}=\mathbb E d_{c_1},
 \qquad
 \boxed{\quad \max\mathbb E d_{r_1}=b .\quad}                          \tag{3}
\]
Equivalently the minimum probability that the two bits are both zero is \(1-b\), and the same holds for both one.
For instance if \(x\prec gx\) for every \(x\), the loss \(1-\mathbb E d_{r_1}\) is exactly the probability that \(1\) is later than both \(h\) and \(h^{-1}\).

### Consequences

The number \(b\) is unchanged by interchanging rows and columns.
It is the decreasing limit of rational upper bounds from linear programs on finite sets using the actual group identifications.
In particular \(b<1\) has a finite certificate.
If a finite nonempty set of \(n\) columns has no row incident to exactly one of them, or the transposed condition holds, then \(b\le1-1/n\).

Let \(G\to Q\) be a surjection of countable groups with kernel \(N\).
Choose representatives \(\sigma(s)\) for \(s\in S=\{1,g,h\}\) with \(\sigma(1)=1\).
Take square matrices \(B_s\) of common size \(l\) over \(\mathbb C N\) and use
\(A=\sum_{s\in S} B_s\sigma(s)\).
Write \(r,\Phi(t),\ell\) for trace rank, trace of \(\log(I+tA^*A)\) and trace of \(\log|A|\) respectively, with the appropriate input in each case.
Use regular traces summed on matrix diagonals, counting a kernel as \(-\infty\) for \(\ell\).

There exist \(p_s\ge0\), independent of the matrices and extension, with \(\sum_s p_s=b\) and
\[
        \Phi_A(t)\ \ge\ \sum_{s\in S}p_s\Phi_{B_s}(t)\quad(t>0),
        \qquad r(A)\ge\sum_{s\in S}p_s r(B_s).                      \tag{4}
\]
If \(b=1\), then \(\ell(A)\ge\sum_{p_s>0}p_s\ell(B_s)\).
In particular on \(Q\) every scalar trinomial with these labels and nonzero complex coefficients then has logarithm at least the logarithm of the least coefficient modulus.
For integral coefficients this proves injectivity and the sign bound.
A strict gap in (1) only limits these tests.

## Argument

### Finite paths and endpoints

The two terms \(g,h\) give disjoint doubly infinite paths.
In the path of \(c_x\) the columns have indices in \(\langle h^{-1}g\rangle x\), the rows in \(g\langle h^{-1}g\rangle x\).
The row \(r_x\) is on a different path, since otherwise both generators are powers of \(h^{-1}g\).
The paths have a consistent indexing by the step \(c_y,r_{gy},c_{h^{-1}gy}\).

First break all paths into finite ones by deleting some of these edges.
At the cut between the sites of a pair the only possible extra edge is \(c_x r_x\).
Every cut graph remains a forest.
In a finite forest the rank equals the maximum matching size by taking minors, since the nonzero terms of each square minor correspond to perfect matchings and there is at most one.
On a path the rank is the smaller side size.
A column on it can be removed with no rank loss exactly when both ends are columns, by splitting the path there.
Equivalently some kernel vector is nonzero at that column.
A row contributes one to rank exactly when at least one end is a column, by the transposed calculation.
Thus before restoring the edge the counts are \(v_x,1-u_x\).
In the row test the two paths involve disjoint sets of columns.
The extra term adds an independent way to see the old kernel precisely when \(u_x=1\).
This gives the first count in (2).
The net change across the pair is unaffected by the extra edge and equals \(v_x+u_x-1\), giving the other count.

Use two stationary deletions.
On each path independently choose a uniform residue class modulo \(m\) in its indexing and cut both path edges at each column in that class.
In the other deletion do this at rows.
The same law on cuts results from any choice of origin on each path.
The resulting path components have uniformly bounded sizes.
For either deletion the expected sum of the two bits is one.
Indeed on each finite path the total rank change over the row and column events for that path is zero, with counts \(v_x\) at its rows and \(1-u_y\) at its columns.
Average this identity by distributing each count uniformly over the vertices of its component and equating expected incoming and outgoing sums over the two sites at the identity.
This equality follows by summing over relative positions and translating each ordered pair of sites.

For each bit let its lower and upper readings be obtained by counting the unresolved ends at distance \(2m\) as rows and columns respectively.
Cutting columns gives bits at most the lower readings, except possibly \(u_x\) if \(c_x\) itself was cut.
Indeed every new endpoint reached from an uncut site is a row, and every continuing arm has stopped by that distance.
Cutting rows gives bits at least the upper readings, except possibly \(v_x\) if \(r_x\) was cut.
Each exception costs at most \(1/m\) in expectation.
The expected sum of the lower readings is at least \(1-1/m\), and that of the upper readings at most \(1+1/m\).
This proves the ambiguity bound and the asserted expectation in the limit.
For any fixed finite inspection the two deletions agree with the original graph there with probability tending to one.
This gives convergence of both counts and proves the equality of expectations in (3).
In the increasing case for \(g\), its edges are absent at the pair test.
Then \(u_x=0\) exactly for \(hx\prec x\) and \(v_x=0\) exactly for \(h^{-1}x\prec x\).

### Matching the events on each finite path

Keep one deletion with spacing \(m\).
We construct a stationary partial matching \(M\) with three properties.

* Each matched row precedes its column.
* A row or column is matched exactly when its count in (2) is one.
* At every cut the matched edges across it form a maximum matching in each cut component.

First use only the two path terms, working on each finite path separately with its inherited order of sites.
Discard the rows with zero rank gain and the columns with zero rank loss.
This preserves all cut ranks.
Indeed a discarded row is dependent on its predecessors on the columns present when it enters and remains so on the smaller column sets thereafter.
A discarded column is dependent on the still later columns on the rows present when it leaves and thus also on all earlier row sets.
Deleting one site therefore preserves all gains and losses at other events, so the argument iterates.

The remaining rows and columns are equally numerous by summing changes.
Keep in their square matrix only edges for which the row precedes the column.
This matrix is nonsingular.
In a dependence take the last row with nonzero coefficient and restrict to the columns later than that row.
All entries of the rows in the dependence on these columns are unchanged by this last restriction of edges, contradicting gain one.
Take the resulting unique perfect matching, allowing the empty case.
At each cut the number of its edges across the cut equals the number of retained rows already seen minus the number of retained columns already seen.
This is the rank at the cut, hence the maximum matching size.
This also gives the maximum on each component.

Add the edge \(r_x c_x\) at every pair with \(u_x=1,v_x=0\).
Both sites were unmatched.
These choices give exactly the incidences in (2).
At a cut inside a pair the rank has increased by \(1\) compared with the calculation using only the two path terms exactly when this edge was added, by the row calculation above.
Only the two finite path components there can be joined.
This proves all three properties, including at cuts between pairs.
All operations are measurable and commute with translations on the marked paths.

### Reordering the rows

Index the matched edges by \(p\) and denote their sites by \(R_p,C_p\).
For \(p\ne q\) draw an arrow \(p\to q\) when the edge \(R_p C_q\) exists in the graph after deletion, including all the diagonal edges.
We want \(R_q\) earlier than \(R_p\) in a new order.

In the original site order,
\[
                 R_q\prec C_p\quad\text{if }p\leadsto q,              \tag{5}
\]
including reachability in zero steps.
Take a simple directed path from \(p\) to \(q\).
If (5) fails, take the earliest column on that path, say \(C_i\).
It occurs before \(R_q\).
Starting at \(i\), stop at the first subsequent index \(j\) with \(R_j\) later than \(C_i\).
At the cut just before \(C_i\) leaves, all matched edges from \(i\) up to but excluding \(j\) are present across the cut.
Their columns are still present, as is \(C_j\), which has no matched row across the cut.
Use the successive arrows to rematch those rows one column forward.
This preserves maximum size in their finite cut component while avoiding \(C_i\).
That contradicts loss one at the column, proving (5).

Give each \(p\) the initial segment generated by all \(R_q\) reachable from it, including \(R_p\) itself.
Order these segments by inclusion.
The segment of \(q\) is contained in that of \(p\) for each arrow \(p\to q\).
For a tied class all its matched edges cross the common cut by (5).
Thus the arrows within it lie in finite forests after contracting the matching in the cut graph.
In particular its undirected components are finite and there are no directed cycles.
Order these components by independent continuous marks, then order within each one with targets of arrows first, choosing among the available vertices by independent continuous marks.
For example one may take the least of independent uniform site marks as a component mark and use a second independent family for the internal choices.
Append all unmatched rows at the end in their original order.
The construction is measurable by countability, using finite paths for reachability and countable tests for inclusion.
It preserves stationarity without assuming any general extension principle for invariant partial orders.

Every matched row now occurs first at its matched column.
Restoring the deleted path edges can spoil this assertion only at the columns of restored edges.
The expected number of these columns at the identity is at most \(2/m\), by counting deleted edges.
The same bound for the density of spoiled rows follows by transporting along the matching.
Consequently \(b\ge\mathbb E d_{r_1}\) on taking \(m\to\infty\).

Conversely, in the order of pairs, suppose \(r_x\) is the earliest neighbor of a column.
That column is still present when \(r_x\) enters since it is also incident to its own row.
No previous row uses it.
This gives gain one under either deletion if the indicated edge survives.
Passing to the limit proves the reverse bound.
A maximizing order in (1) exists as verified next, so the maximum in (3) is also attained.

### Finite witnesses and symmetry

The space of orders is a closed subspace of the countable product of comparison bits.
Laws on it are compact for convergence of probabilities of finite patterns, by diagonal extraction and consistency of the limiting finite marginals.
Stationarity is closed and the objective in (1) uses finitely many comparisons.
The class is nonempty by independent continuous marks.
For finite sets increasing to \(Q\), containing the sites of the test at \(1\), use probabilities on their total orders and impose equality of marginals on subsets carried to one another by right translations with their specified point correspondences.
These are finite rational linear constraints.
Their maxima decrease to (1) by the same extraction argument.
A strict gap thus occurs at a finite stage and can be certified by rational linear programming.

Pick one witnessing column for every marked row, using a fixed priority on the three labels.
This is a stationary matching.
Its density counted at columns equals that at rows by translation.
This proves the bijection assertion when coverage is full.
Order its selected columns by the reverse order of their selected rows, putting all unselected columns last in any stationary order, for instance by the original indices.
At each marked row its selected column comes first, since every other incident selected column was assigned to a strictly earlier row.
This proves symmetry by interchanging the sides.
If the stated set of \(n\) columns has no unique incident row, the first row incident to it is first for at least two of the columns.
At least one column in the set must remain unselected.
Taking expectations proves the claimed bound, also for the other side by symmetry.

### Logarithms

Take the matching from a maximizing law in (1), and let \(p_s\) be the probability that the row at \(1\) selects a column along label \(s\).
Apply the row residual identity [C2462 (4)](Yin_C_A2462_v1.md#the-logarithm-along-the-row-order).
Its proof uses only boundedness, covariance and the row order, so applies to these complex matrices without a finiteness hypothesis on cuts.
At a marked row project onto the selected input block.
Every earlier row vanishes there.
Hence the minimum matrix in that identity dominates \(I+tDD^*\) for the corresponding block \(D\) in the coordinates of [C2462 (1)](Yin_C_A2462_v1.md#sites-and-cuts).
Its singular distribution is that of \(B_s\) by translations and conjugation.
At every unmarked row the minimum is at least \(I\).
Trace monotonicity of the logarithm gives (4), with the rank comparison by division by \(\log t\) and passage to infinity.
At full coverage subtract \(l\log t\) on both sides and use decreasing convergence for \(t\ge1\).
This gives the assertion for \(\ell\), including possible kernels.

## Current assessment

[Selected decision](#decision-reviewed-first-neighbors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:48 |
| status | open |
| reason | Independent verification is pending for the two optimizations, the finite witnesses and the block comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, endpoint ambiguity, the optimum, special cases, symmetry, finite certificates and analytic implications. |
| argument | [Argument](#argument) | Endpoint truncations, simultaneous matchings across cuts, reachability and the order on ties, marginal limits and block residuals. |
| dependency | [C2462](Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) | Block coordinates and the proof of the residual identity (4) for a stationary order of rows, also used with complex coefficients. |

### Decision reviewed-first-neighbors

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:52 |
| status | proved |
| reason | I accept the equality of the two stationary optima, the endpoint estimate and the block comparison. The criterion requires full coverage for the stated universal logarithmic conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, endpoint ambiguity, the optimum, special cases, symmetry, finite certificates and analytic implications. |
| argument | [Argument](#argument) | Endpoint truncations, simultaneous matchings across cuts, reachability and the order on ties, marginal limits and block residuals. |
| dependency | [C2462](Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) | Block coordinates and the proof of the residual identity (4) for a stationary order of rows, also used with complex coefficients. |
| review | [R2436](../audits/reviews/Yin_R_A2436_v1.md#finding) | Both path counts, finite inspection, matching across all cuts, order on ties, finite witnesses and block estimates. |
