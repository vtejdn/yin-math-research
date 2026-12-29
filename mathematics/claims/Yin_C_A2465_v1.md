---
author: Yin
---

# One stationary matching for all finite cut components and a triangular form

I obtained this result on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In the [ordered test of C2462](Yin_C_A2462_v1.md#statement), suppose each cut has finite components and the rank on each component is as large as the support permits.
The same average rank gain can be achieved by selecting finite square matrices of full rank and putting them in triangular order.
In the forest case single entries suffice.
The key is a matching which realizes all the cut maxima simultaneously, even for an order without a first site and a graph with infinite components.

## Statement

### Graph and matching

Use a countable group \(Q\), with finitely many row and column types, one site per type at every point of \(Q\).
Use a simple bipartite graph of bounded degree with a finite list of possible edges at each type, given by displacements \(y=sx\) from a column at \(x\) to a row at \(y\).
Allow a random subgraph and a random total order of all sites with jointly stationary law under simultaneous right translations.

At each initial segment use the graph on the rows inside it and columns outside it.
Assume almost surely all components of all such cuts are finite.
Use \(\nu\) for the maximum matching size of any finite graph.
Let \(d_r\) be the gain in \(\nu\) on insertion of row \(r\), and \(d_c\) the loss on removal of column \(c\), computed on the affected components.
These bits are the counts of [C2462](Yin_C_A2462_v1.md#sites-and-cuts) for generic scalar entries.
Write \(\langle\cdot\rangle_R,\langle\cdot\rangle_C\) for expectations summed over the indicated types at the identity.

There is a jointly stationary random matching \(M\), allowing an extension of the probability space, such that almost surely

1. every matched row precedes its matched column,
2. a site is matched exactly when its bit is one,
3. in every component of every cut the edges of \(M\) across that cut form a maximum matching.

In particular \(\gamma=\langle d_r\rangle_R=\langle d_c\rangle_C\).

### The triangular form

Call a selection of equally many rows and columns per block triangular if it consists of disjoint finite nonempty square blocks with a total order of the blocks and no edge from the row of an earlier block to the column of a later block.
The selected sites need not exhaust the graph.
We use jointly stationary selections and orders, with size measured by the expected number of selected rows at the identity.

The matched sites above admit a triangular selection of size \(\gamma\), each block with its own perfect matching.
When every cut is a forest the blocks can be taken to be single edges.
Conversely any triangular selection with a perfect matching in each block yields a site order with finite cut components and the same count \(\gamma\).
Singleton blocks give forest cuts.
Consequently over site orders with finite forest components at every cut, the optimal count is exactly the maximum expected number of rows at the identity which occur first at some adjacent column in a stationary order of rows.
This last assertion concerns all site orders subject to the forest condition, including for the graph in [C2464](Yin_C_A2464_v1.md#two-optimizations).

### Actual ranks and logarithms

For the analytic assertion take the graph of a matrix \(A\) over \(\mathbb C G\) for a surjection \(G\to Q\) of countable groups with kernel \(N\).
Use left convolution, regular traces summed on matrix diagonals, blocks of common size \(l\) and the coordinates of [C2462 (1)](Yin_C_A2462_v1.md#sites-and-cuts) over \(N\), with all nonzero terms of the same type pair and displacement grouped into one edge.
Write \(r(T)\) for trace rank, \(\Phi_T(t)=\mathrm t\log(I+tT^*T)\) and \(\mathcal P(T)\) for the logarithm on positive singular values omitting the kernel.

If each component of every cut has trace rank \(l\nu\) almost surely, **each selected diagonal block \(D\) in the construction has full trace rank**.
Conversely any triangular selection with full trace rank on each diagonal block yields an order with the displayed component rank condition and the same count.
Thus the two sets of attainable counts coincide under these respective rank requirements.

For any triangular selection with full rank on the blocks, write \(D_r\) for the entire diagonal block containing a selected row site \(r\) and \(n_r\) for its number of row sites.
Use zero summands at unselected sites and denote the selection size by \(\gamma\).
Then
\[
 \Phi_A(t)\ \ge\ \left\langle \Phi_{D_r}(t)/n_r\right\rangle_R
       \quad(t>0),\qquad r(A)\ge l\gamma.                              \tag{1}
\]
If \(r(A)=l\gamma\), then
\[
               \mathcal P(A)\ge
                  \left\langle\mathcal P(D_r)/n_r\right\rangle_R .      \tag{2}
\]
For integral \(A\) the sign bound follows if \(N\) has nonnegative omitted-zero logarithms on all square integral matrices and \(l\gamma\) equals or approaches \(r(A)\).
No invariance choice of a height on \(N\) is needed here.
For cuts with a rank loss from the support maximum the matching continues to concern the support alone.

## Argument

### Dual prices for all the cuts

First suppose every cut component has at most \(k\) sites for a fixed \(k\).
Call an edge active if its row precedes its column.
For each nontrivial component \(F\) occurring across cuts, count it only once for its whole interval of existence.
As in [C2462](Yin_C_A2462_v1.md#accounting-for-the-changes-at-a-cut), this interval begins just after a definite creating event and ends just before a destroying event.
Indeed the rows of the component must be in the segment and its columns outside.
External columns adjacent to those rows must be inside and external rows adjacent to those columns outside.
These finite tests give both endpoints.
Only boundedly many such components touch any one site by the size and degree bounds.

On active edges set
\[
         w_{rc}=d_r+d_c+\#\{F:rc\in E(F)\}.                          \tag{3}
\]
For a stationary fractional matching, the expected total weight counted at rows is at most
\[
 B=\langle d_r\rangle_R+\langle d_c\rangle_C+
     \mathbb E\sum_{v\text{ at }1}\sum_{F\text{ created at }v}\nu(F).
                                                                         \tag{4}
\]
Indeed each component receives fractional mass at most \(\nu(F)\), by the finite bipartite matching bound.
Here and below assigning the value of a component to its creating or destroying site preserves the expected sum by stationarity, by summing over relative site positions.
For the finite fractional bound one may approximate from below by multiples of \(1/a\), take the corresponding integer edge multiplicities and complete to an \(a\)-regular bipartite multigraph by a reflected copy and edges to the reflected sites for the missing degrees.
A regular finite bipartite graph of positive degree has a perfect matching by the neighbor count, so successive removals give \(a\) matchings.

By the proof of [C512 (6)](Yin_C_A0512_v1.md#stationary-fractional-matchings-and-potentials), the maximum is attained and is the minimum expected sum of nonnegative stationary prices \(p_r,p_c\) such that \(p_r+p_c\ge w_{rc}\) at active edges.
Use the joint graph and order as the field, put zero weights on absent or inactive edges and drop any mass there.
The prices may be bounded by the maximum weight.
We prove the minimum is at least \(B\).

Give a row an initial budget \(p_r-d_r\) at its entry.
While that row is present, subtract one for each nontrivial component containing it, once for the component's interval, at its creation.
Just before a column \(c\) leaves, the current budget \(b_r\) of every adjacent earlier row satisfies
\[
                          b_r\ \ge\ d_c-p_c .                         \tag{5}
\]
In fact each component charged there contains the edge \(rc\), since \(c\) has been present throughout.

On each component track the minimum total current budget of the rows of a maximum matching.
This value adds over disjoint components and is zero on isolated sites.
Compute a change at an event before charging any newly created components.

* On adding a row with gain zero the old matching is available.
  With gain one some maximum matching uses the new row.
  One can retain a minimum cost old set of rows and add this new row.
  To see this, give the edges independent indeterminates and use rank over the rational function field.
  Every submatrix has rank its matching number by distinct monomials in minors.
  The old rows used are a basis and the new row is outside the old span.
  Thus in either case the increase is at most \(p_r-d_r\), using \(p_r\ge0\) in the zero case.
* On removing a column with loss zero the previous row basis remains independent.
  The projection dropping the column preserves the dimension of the entire row span, so it is injective there.
  With loss one, a minimizing maximum matching used the column and one can drop its incident row along with it.
  By (5) the change is at most \(p_c-d_c\) in both cases.

These statements include merging or splitting components, using their union in the comparison.
Charging a new \(F\) now reduces the tracked value by exactly \(\nu(F)\).
All budgets and values are bounded for fixed \(k\).
A component's value after charging stays unchanged until it is destroyed.
Consequently the expected sum of all changes at the identity is zero by transport from creation to destruction.
This proves the required lower bound on prices.

### An ordinary matching and unbounded component sizes

To obtain an ordinary matching, take a maximizing fractional field \(f\).
For a positive integer \(a\), replace each edge by \(\lfloor a f_e\rfloor\) copies.
As in the finite calculation, adjoin a copy with sides interchanged and connect each site to its own copy with multiplicity filling the degree to \(a\).
This gives a stationary \(a\)-regular graph of bounded multiplicities.
An ordinary stationary perfect matching exists on an extension of its law.
Indeed the constant edge fractions \(1/a\) saturate all sites.
The [short augmenting path proof in C512](Yin_C_A0512_v1.md#an-ordinary-matching-up-to-arbitrarily-small-loss) gives stationary matchings approaching that density, using named copies of the edges.
Take a limit of joint laws to attain it.
Finite labels for multiplicities and edge choices, together with the graph and comparison bits, suffice for this limit by diagonal extraction of finite marginals.
The data already prescribed keep their law, and the density and matching conditions are local.
One can also keep the fractional field by including its bounded coordinates in the compact product, or just use the integer multiplicities with their prescribed joint law.

Repeat on the remaining regular graph until all edges have been partitioned into \(a\) matchings.
Choose one uniformly and keep its edges on the original side of the construction, forgetting multiplicities.
Conditionally on the graph, order and multiplicities each original edge is used with probability \(\lfloor a f_e\rfloor/a\).
Thus the expected weight tends to \(B\).
Taking a further limit gives a jointly stationary ordinary matching attaining (4).
For this passage the bits and weights on the given laws are determined by bounded neighborhoods for fixed \(k\).
Indeed only connected sets of at most \(k\) sites around the indicated site and their boundaries can be involved, and existence of a component is decided by the finite comparisons above.

Every component must attain its maximum, since every deficit counted at a creation site in (4) is nonnegative.
There are only countably many sites.
At each event the change in the number of crossing matched edges on affected components is exactly the signed incidence of that site in the matching, giving property 2 as well.

Without a uniform bound, at each site the largest size of its component over all cuts is finite almost surely.
This follows by compactness of the space of initial segments and local finiteness, as in [C2462](Yin_C_A2462_v1.md#removing-the-size-bound).
Delete all edges at sites where this maximum exceeds \(k\).
Apply the result above and take a subsequential limit of the original data, the reduced graph and the matching.
The reduced graph tends locally to the original graph almost surely.
The matching properties pass to the limit.
For property 3 any violation has a finite witness specifying a component, its incident boundary, the comparisons allowing that component to occur and the matching on it.
Property 1 is local, and property 2 again follows by taking changes.
This proves the simultaneous assertion.

### Ordering the blocks

Write \(R_p,C_p\) for the two sites of a matched edge \(p\).
On these edges put arrows \(p\to q\) for distinct indices with \(R_p C_q\) an edge of the original graph.
The argument for [C2464 (5)](Yin_C_A2464_v1.md#reordering-the-rows) uses only the three matching properties and finiteness at cuts.
It gives \(R_q\prec C_p\) whenever \(q\) is reachable from \(p\), including \(p\) itself.
Indeed at the earliest column on a violating path one could shift the matching forward along the path up to the first row not yet present.
This would preserve maximum size while avoiding the column, contrary to its loss one.

Let \(S_p\) be the initial segment generated by the reachable rows.
Then \(R_p\in S_p,\ C_p\notin S_p\) and \(S_q\subseteq S_p\) at each arrow.
Order by inclusion of the segments.
Among indices with the same segment take the undirected components of the arrows, one block per component.
These blocks are finite since their matched edges cross the common cut.
They can be ordered within the tie by independent continuous marks, for instance the least of independent uniform marks on their rows.
This gives a stationary triangular selection.
For a forest cut there are no directed cycles even of length two inside a block, since contracting the matching in a forest preserves acyclicity and gives no parallel edges.
Order each such finite block with arrow targets first, breaking choices by independent continuous marks.
This gives singleton blocks.

Conversely put unselected columns first and unselected rows last, ordered using independent continuous labels.
Between them take the blocks in order and in each place all its rows before all its columns.
Use independent continuous labels within each side.
Only a cut passing through one block can have edges, and those edges are confined to the block.
Its perfect matching shows there is gain one for every selected row and loss one for every selected column.
In particular singleton blocks give forest cuts.
For the comparison to first neighbors, in a singleton selection use its row order followed by the unselected rows.
Every selected row is first at its selected column.
Conversely in any row order select one witnessing column for every row which is first somewhere.
There is no conflict and the same order gives a triangular selection.
The expected first count is a finite sum of cylinder probabilities, maximized by compactness of the stationary joint laws with fixed graph marginal, as in [C2464](Yin_C_A2464_v1.md#finite-witnesses-and-symmetry).

### Why the blocks have full rank

Assume the component ranks are \(l\nu\).
At any cut the deletion of all globally unmatched sites preserves the rank of the cut matrix on each original component.
For a single unmatched row its rank gain at insertion is zero, by the rank hypothesis before and after the event.
Its row map therefore vanishes on the kernel of the earlier rows there, by rank-nullity and faithfulness.
This persists on restriction to later sets of remaining columns and on adjoining more rows.
The same reasoning for the adjoint, reversing time, applies to an unmatched column.
Thus removing one such site preserves all cut ranks.
In particular the argument iterates for any finite list, as the zero changes at the other events persist.
It works on unions of the finitely many relevant components using additivity.
At the given cut only finitely many deletions affect any given original component.
The restriction of \(M\) across that cut is still maximum on each remaining component, since it lost no edge there.
The trace rank equals \(l\nu\) on each remaining component as well, since the rank cannot exceed that bound.
The latter bound follows by a vertex cover of size \(\nu\), or by counting rows reachable by alternating paths from unmatched rows and using their neighboring columns together with the other rows as a cover.

Fix a block before any refinement into singletons.
At its common cut \(S\) consider the finite component containing it after the deletions.
Split the indices represented by sites in this component into three classes according as \(S_p\) is strictly smaller than, equal to or strictly larger than \(S\).
All present columns of the smaller class have their matched rows present.
All present rows of the larger class have their matched columns present.
In the middle class both ends are present whenever one is.
Consequently the crossing matching size is
\[
  \#\{\text{smaller columns}\}+
  \#\{\text{middle pairs}\}+\#\{\text{larger rows}\}.
\]
Remove the smaller columns and larger rows.
The rank drops by at most \(l\) per removed site.
The only possible edges left are between middle sites by the inclusions on arrows.
They split into the square blocks constructed above, so all these blocks must have full rank.
Refinement in the forest case preserves this property by finite triangularity.
For example a singular first diagonal block in a square upper or lower block triangular matrix forces a rank loss by restricting to the first block column or row as appropriate, and the same rank bound at any diagonal block follows by removing the surrounding rows and columns on their respective sides.

In the converse construction each nonempty matrix across a cut is a row or column restriction of a full rank square block.
It has full row or column rank respectively, and hence the asserted ranks component by component.

### The analytic comparison

Order selected row blocks as constructed, with a stationary refinement to individual row sites and with unselected rows last.
Use the row minimum formula [C2462 (4)](Yin_C_A2462_v1.md#the-logarithm-along-the-row-order), valid with complex coefficients by the same bounded positive path argument.
For each selected row, retain only the input sites of its own block in the quadratic form for that minimum, keeping the identity term.
All earlier rows outside the block vanish on those sites.
Dropping their squared norms as well can only decrease the minimum.
The resulting comparison is to the row minimum for the finite diagonal block alone.

On each block the sum of its internal trace logarithms of these minima is \(\Phi_D(t)\).
This is the same proof of the minimum formula in the finite matrix algebra over \(N\), summing all sites in the block, where the normalized residual columns again give a unitary.
Distribute this sum equally among the rows of the block.
Stationarity equates the two expected sums by transport, since the block computations are invariant under changes of representatives and right translation as in [C2462](Yin_C_A2462_v1.md#covariance-of-finite-calculations).
The contributions are nonnegative and their normalized sums are bounded by \(l\log(1+t\|A\|^2)\).
This gives (1), with division by \(\log t\) and passage to infinity for the rank.
At equal ranks subtract \(l\gamma\log t\) and use decreasing convergence on positive singular values for \(t\ge1\), giving (2).
For the sign assertion under approximation use \(\Phi_D(t)\ge l n_r\log t\) on every full rank block by the assumed sign over \(N\).
Pass first to the limit in the selection sizes at fixed \(t\), and then to infinity.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-matchings)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:55 |
| status | open |
| reason | Independent verification is pending for the stationary matching, the equivalence with triangular selections and the analytic implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All graph and matching assertions, equality of counts, the forest case, the two full rank requirements and the logarithmic comparisons. |
| argument | [Argument](#argument) | Dual budgets and transport, rounding and limits, triangular ordering, preservation of actual ranks, block residuals and limits. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Proof of stationary fractional matching duality (6) and ordinary approximation by short augmenting paths. |
| dependency | [C2462](Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) | Ordered cuts, component intervals and truncation, covariance and the block residual identity (4). |
| dependency | [C2464](Yin_C_A2464_v1.md#decision-reviewed-first-neighbors) | Reachability argument (5) with the three matching properties and compactness for stationary orders. |

### Decision reviewed-simultaneous-matchings

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:00 |
| status | proved |
| reason | I accept the simultaneous matching and triangular form. Actual full ranks on the diagonal use the rank hypothesis on the cuts. I have made the finite matching attribution explicit below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All graph and matching assertions, equality of counts, the forest case, the two full rank requirements and the logarithmic comparisons. |
| argument | [Argument](#argument) | Dual budgets and transport, rounding and limits, triangular ordering, preservation of actual ranks, block residuals and limits. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Two finite matching facts, proof of stationary fractional matching duality (6) and ordinary approximation by short augmenting paths. |
| dependency | [C2462](Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) | Ordered cuts, component intervals and truncation, covariance and the block residual identity (4). |
| dependency | [C2464](Yin_C_A2464_v1.md#decision-reviewed-first-neighbors) | Reachability argument (5) with the three matching properties and compactness for stationary orders. |
| support | [Paf10](../literature/pdf/Paf10.pdf#page=105) | As in C512, Paffenholz, 19 February 2013 version, p. 11–1 on (11.2) and [p. 11–2](../literature/pdf/Paf10.pdf#page=106) on Theorem 11.2. These attribute the finite matching polytope and vertex cover facts proved in C512. |
| review | [R2437](../audits/reviews/Yin_R_A2437_v1.md#finding) | Simultaneous matching, all order and rank conclusions, logarithmic bounds, and the finite matching facts with their source pages. |
