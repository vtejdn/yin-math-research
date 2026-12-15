---
author: Yin
---

# Simultaneous changes in the rows of a sparse random graph

<a id="statement"></a>
## Dense sets of tests forced by a polynomial probability

Fix constants
\[
       B>0,\quad 0<\delta<1/2,\quad 0<\chi<1,\quad
       0<\eta,\zeta<1/10 .
\]
There are \(0<\lambda\le10^{-6}\), \(0<\varepsilon<\lambda\) and an integer \(K\) with the following property.
One can then fix any \(C\ge1,\ 0<c<1,\ \alpha>0\).
Let \(V_0\subset[n]\) have at least \((1-\varepsilon)n\) sites.
Use a deterministic simple graph on \(V_0\) having at least \(0.4|I||J|\) ordered edges from \(I\) to \(J\) for every \(I,J\subset V_0\) of sizes at least \(\lambda n\), allowing overlap.
The two orientations of each edge have fixed complex weights \(d_{ij}\) with
\[
                            n^{-C}\le |d_{ij}|\le n^C .
\]
Mark unordered edges independently with probability \(b_n/n\), where \(b_n\to\infty\), \(b_n\le\log n\).
For any event \(\mathcal F\) on the marked sets of probability at least \(n^{-B}\), the following is true for all sufficiently large \(n\).

There is a marked set in \(\mathcal F\), a pool \(U\subset V_0\) of size at most \(n^\delta\), and for some ordered marked edges \(i\to j\), choices of the following moves with that pool.
A move is a pair of marked sets in \(\mathcal F\) whose indicators differ only in the star of \(i\).
The first minus the second on that star equals one at \(j\), with other nonzero differences \(\beta_l=\pm1\) at at most \(K\) neighbors \(l\in U\setminus\{j\}\).
The two sets agree with the chosen marked set off the star.
Both directions can have their own moves.
For any ordered edge and any such list of at most \(K\) signed pool positions write
\[
                            p_{ij}=-\sum_l\beta_l(d_{il}/d_{ij})t_l .
                                                                         \tag{1}
\]
Call this a candidate even when the list has no corresponding move.
The empty list is allowed.

The following implication holds for **every** measurable family of vectors \(t_i=t_i(z)\in\mathbb C^2\), \(i\in V_0\), on any probability space of parameters \(z\).
Assume \(\|t_i\|\le n^C\).
At each parameter outside a null set let there be a measurable choice of \(G_z\subset V_0\) with \(|G_z|\ge(1-\varepsilon)n\) such that
\[
      c\le\|t_i\|\le C\ (i\in G_z),\qquad
      \#\{i\in G_z: |t_i\wedge u|<c\}\le\varepsilon n
                                   \quad(\|u\|=1).
                                                                         \tag{2}
\]
Here \(x\wedge y=x_1 y_2-x_2 y_1\).
Suppose for each chosen move, whenever both endpoints are in \(G_z\),
\[
                    |t_i\wedge(t_j-p_{ij})|\le e^{-10\alpha n}.         \tag{3}
\]
Then for **every** \(I,J\subset V_0\) of sizes at least \(\eta n\), at least \(n^{2-\chi}\) ordered edges from \(I\) to \(J\) have a candidate, one fixed list per edge, for which
\[
     |t_i(z)\wedge(t_j(z)-p_{ij}(z))|\le e^{-\alpha n/4}
                    \quad\text{on a set of measure at least }1-\zeta.   \tag{4}
\]
The set of parameters can depend on the edge.
The conclusion concerns candidate lists, without requiring all these edges to be marked.

<a id="moves"></a>
## A common pool for both orientations

First we show that for any fixed \(\rho>0\) one may take \(K\) sufficiently large depending on \(B,\delta,\rho\), so with conditional probability tending to one given \(\mathcal F\), moves can be chosen on all but \(\rho b_n n\) ordered marked edges.
For this step use an auxiliary uniform ordering of the marked neighbors at each site.
We can assume the total number of ordered marked edges is at most \(4b_n n\), by the binomial exponential bound before conditioning.
This part of the proof implements the [one-position pool proposal](../ledger/Yin_L_F0080_v7.md#pool).

Partition each ordered list into consecutive groups of a fixed length \(k\), ignoring the last incomplete group.
At a given row and group, condition on all edges off this row, its marked degree and all positions in the order outside this group.
Before imposing \(\mathcal F\) the remaining tuple is a uniform injection in the available neighbors, since the mark probabilities are equal.
The orderings in the other rows are not conditioned on.
The graph need not have large minimum degree.
For the pool argument it is enough to ignore rows with fewer than \(n^{1-\omega}\) neighbors, for a small constant \(\omega>0\) chosen below.
Their total incident mark count has mean at most \(b_n n^{1-\omega}\) and exceeds \(\rho b_n n/8\) with superpolynomially small probability by counting unordered edges and doubling.
Likewise the probability any row has more than \(n^{1-\omega}/2\) marks is superpolynomially small for \(\omega<1/2\).
For each remaining group there are at least \(n^{k(1-2\omega)}\) possible injections for large \(n\).
In conditional probability given \(\mathcal F\), with probability tending to one all these groups have successful fractions at least \(n^{-B-5}\).
Indeed the unconditional probability of \(\mathcal F\) and a smaller fraction at any specified group is at most \(n^{-B-5}\), and there are at most \(n^2\) indices.

Choose \(0<\gamma<\delta/16\), \(0<\omega<\rho\gamma/1000\).
The following choices can be made with \(\rho<1\).
For every group with the stated lower bounds partition the successful injections into cells as in the [injection argument](../ledger/Yin_L_F0080_v3.md#fibers).
As long as at least
\[
                     n^{k(1-2\omega)-B-10}
\]
tuples remain, take their uniform law.
If an atom on any \(r\ge1\) still free coordinates has probability greater than \(n^{-(1-\gamma)r}\), fix its values there and continue with the conditional uniform law.
Each step increases the density relative to all words in \([n]\) on the remaining free coordinates by a factor greater than \(n^{\gamma r}\).
Thus at most \((2\omega k+B+10)/\gamma\) coordinates become fixed.
When no step is possible take this cell out and repeat.
Break ties in fixed order.
The leftover has relative size at most \(n^{-5}\) in the successful family.
Conditionally on the fiber data and success, the actual tuple is uniform there.
A union bound removes all leftovers with probability tending to one.

For a specified free coordinate in a cell, except with conditional probability at most \(n^{-\gamma}\), the realized value \(j\) has probability at least \(n^{-1-\gamma}\), since there are at most \(n\) values.
The expected number of exceptions on the groups meeting the bounds and lying in cells, given \(\mathcal F\), is at most \(4 b_n n^{1-\gamma}\) if restricted to ordered mark count at most \(4b_n n\).
This restriction is visible on each fiber before choosing the tuple.
Markov thus discards at most \(\rho b_n n/8\) further labels with conditional probability tending to one.
Taking \(k\) sufficiently large makes the fraction fixed in each cell less than \(\rho/16\), and incomplete groups cost at most \(kn=o(b_n n)\).

Condition in a cell also on one of the retained values \(j\) in its specified position.
For \(r\ge1\) still free coordinates each atom now has probability at most
\[
                  n^{1+\gamma-(1-\gamma)(r+1)}
                                      \le n^{-(1-3\gamma)r}.
\]
Under the original cell law without this last conditioning, forbid \(j\) on all free positions.
This loses probability at most \(k n^{-(1-\gamma)}\), so both laws on their remaining free coordinates have atom bounds \(2 n^{-(1-3\gamma)r}\).
No fixed position other than the specified one uses \(j\), by injectivity.

Include each site of \(V_0\) independently in a trial pool with probability \(p=n^{-1+\delta/2}\).
Under either law with \(f\) free positions, let \(Z\) be the mass of words with all free values in the pool.
Then \(\mathbb E Z=p^f\).
For two independent words the probability of at least \(r\) shared values is at most \(C_k n^{-(1-3\gamma)r}\), by specifying the positions after fixing the first word.
Consequently
\[
       \frac{\mathbb E Z^2}{p^{2f}}
            \le1+C_k\sum_{r=1}^k (n^{-(1-3\gamma)}/p)^r=1+o(1).
\]
This includes \(f=0\).
The probability of no such word is eventually below \(1/2\).
Take the union of \(\lceil 10\log_2 n\rceil\) independent trial pools.
With positive probability its size is at most \(n^\delta\) by Markov and it works for both choices for every retained position, by the union bound.
The two successful words give the desired difference, at one specified position and at most \(K=2k\) pool positions.
The total losses above are below \(\rho b_n n\).
Consequently for most marked sets given \(\mathcal F\) the asserted choices exist.
Fix one such system as a function of the marked set alone whenever it exists.

<a id="graphs"></a>
## Two disjoint edge samples

Choose \(0<\lambda<10^{-7}\eta^2\zeta\), \(\rho=\lambda^2/1000\), and use the preceding \(K\).
Set \(\sigma=\lambda^2/1000\), and choose \(0<\varepsilon<\lambda\) so small that \(4\varepsilon<\sigma\lambda/100\).
Choose a sufficiently large **fixed** \(D\), which may depend also on \(B,c,C\).
Split the marks independently, retaining each in a first graph with probability \(D/b_n\) for large \(n\), and putting the rest in a second graph.
Before conditioning on \(\mathcal F\) the first graph has independent edges of probability \(D/n\) on the allowed pairs.
Given this graph, all remaining allowed unordered pairs enter the second independently with probability
\[
                              (b_n-D)/(n-D).
\]
In particular this conditional description has not exposed any choice of moves.

Here are properties of the first graph that fail with probability \(o(n^{-B})\) before conditioning.

* Its total number of ordered edges is at most \(4Dn\).
  All \(I,J\subset V_0\) of sizes at least \(\lambda n\) have at least \(0.35 D |I||J|/n\) ordered edges from \(I\) to \(J\).
  These follow by exponential bounds on independent indicators of unordered pairs with weights at most two, then a union bound over \(4^n\) choices.
  Indeed one may divide weights by two and bound each exponential moment by that of a Bernoulli of the same mean by convexity.
  The exponents for the lower bounds are at least a positive absolute constant times \(D\lambda^2 n\).
* Fewer than \(\lambda n\) sites have degree above \(4D\).
  For any fixed \(\lceil\lambda n\rceil\) sites the sum of degrees has mean at most \(D\lceil\lambda n\rceil\).
  The same argument pays for the choices of sites.
* Every subset of size at most \((\log n)^6\) spans at most \(D/1000\) times its size in unordered edges.
  For size \(s\) the failure probability including the choice of the subset is at most
\[
                  n^s(500 e\,s/n)^{Ds/1000}.
\]
  This follows by the binomial upper bound from mean at most \(Ds^2/(2n)\).
  Take \(D\) large compared with \(1000(B+2)\).

* For every assignment satisfying (2), all but at most \(\lambda n\) sites have fewer than \(\sigma D\) neighbors in every set
\[
                       \{j\in G_z: |t_j\wedge u|<c/4\},
                                      \qquad \|u\|=1.                  \tag{5}
\]
  To prove this, use fixed finite nets on the ball of radius \(C\) and the unit sphere so fine that the wedge changes by less than \(c/8\).
  Record each site in \(G_z\) by its vector label and all other sites by a blank.
  For each direction label, use the set of nonblank sites with discretized wedge below \(c/2\).
  It contains the original set at the corresponding direction, and has size at most \(\varepsilon n\) by (2).
  A violation would give \(\lceil\lambda n\rceil\) sites with assigned direction labels sending at least \(\sigma D\lceil\lambda n\rceil\) ordered edges in total into their own assigned sets.
  For each fixed labeling with the required size bounds the mean is at most \(D\varepsilon\lceil\lambda n\rceil\).
  The exponential bound has exponent at least a fixed positive multiple of \(\sigma D\lambda n\).
  All choices together number at most \(\exp(C_{c,C}n)\), which fixes a sufficient size of \(D\).
  This proof only uses the values on \(G_z\).

The second graph has the following properties except with probability \(o(n^{-B})\) before conditioning on success.
Every \(I,J\subset V_0\) of sizes at least \(\eta n\) has at least \(\eta^2 b_n n/4\) ordered edges from \(I\) to \(J\).
Also all sets of at most \(4\lambda n\) sites have at most \(20\lambda b_n n\) ordered edges incident to them, counting both orientations.
Use its unconditional marginal edge probability \((b_n-D)/n\) and the same exponential estimates, with exponents growing faster than \(n\) since \(b_n\to\infty\).
For the incidence bound, the unordered mean at any one set is at most \(4\lambda b_n n\).

<a id="validation"></a>
## Counting before testing the unused marks

For a given pool, the lists in (1) number at most \((2n+1)^K\) per ordered edge.
Fix \(s=\lceil L\log n\rceil\), with \(L\) large depending on \(K,\zeta\).
For every fixed proposed measurable vector family on its probability space, there exist \(s\) parameters for which (2), (3) hold with their assumed scopes, and the following is true for all candidates.
If a candidate passes the numerical inequality in (4) at a fraction at least \(1-\zeta/2\) of the samples, its passing measure is at least \(1-\zeta\).
Indeed independent draws work by the Bernoulli deviation bound with exponent at least \(s\zeta^2/2\) and a union bound over \(n^2(2n+1)^K\) tests.
The parameter choices need not be independent of the marked set in subsequent uses.

For the moment reveal **only** the first graph.
Delete all vertices of degree above \(4D\) for use as the fixed graph in the [joint polynomial sign count](Yin_C_F0429_v1.md#samples).
Consider all pools \(U\) of the permitted size and their full candidate lists (1).
These depend only on the fixed data and the enumerated pool.
The variables are the two components at each pool site separately in each sample, fewer than \(n^{1/2}\) complex variables per sample for large \(n\).
Take a fixed \(A\) sufficiently large for the sample and label counts, all polynomial norm bounds below and the [single-sample recovery](Yin_C_F0429_v1.md#statement).
The sign count supplies at most \(\exp(C_{A,D}n\log n)\) records per pool.
Subgraphs, used vertex sets and every possible common choice of graph edge labels are already covered by these records.

For each record form the set \(\mathcal L\) of ordered allowed edges with some **one** candidate passing on used endpoints on at least \((1-\zeta/2)s\) samples.
For any \(I,J\) as above with \(|\mathcal L\cap(I\times J)|<n^{2-\chi}\), the conditional probability that the second graph contains at least \(\eta^2 b_n n/8\) ordered edges in this intersection is at most
\[
                           \exp(-c_{\eta,\chi} b_n n\log n).
\]
Indeed this requires at least \(\eta^2 b_n n/16\) unordered pairs, while the conditional binomial mean is at most \(2b_n n^{1-\chi}\).
The binomial bound \((e\,\text{mean}/\text{threshold})^{\text{threshold}}\) proves the estimate.
The union bound over \(4^n\) pairs of sets, at most \(2^n\) pools and the records still gives \(o(n^{-B})\), uniformly in the first graph.
In particular this step does not condition on success, chosen moves or fitted vectors.

<a id="application"></a>
## Applying the count to one successful configuration

Condition now on \(\mathcal F\).
All the preceding graph and validation estimates hold with conditional probability tending to one.
With conditional probability tending to one there are also the common pool and moves already fixed before splitting.
Given such a marked set, the expected number of ordered edges of the first graph missing a chosen move is at most \(\rho Dn\) under the split.
Thus with conditional probability at least \(1/2\) this count is at most \(2\rho Dn\).
We may fix a successful configuration and split with all these properties.

For any vector family satisfying the hypotheses take the samples above.
In each, restrict the first graph to \(G_z\), removing also the vertices over the degree bound and the exceptions in (5).
Remove every unordered edge missing a move in either direction and every edge with endpoint wedge below \(c^2/4\) in modulus.
There are at least \((1-\varepsilon-2\lambda)n\) vertices left.
The missing-move deletion costs at most \(4\rho Dn\) ordered edges.
The wedge deletion costs at most \(\sigma Dn\), by (5) with the unit direction of the given endpoint.
The ordered edge count between retained sets of sizes at least \(\lambda n\) thus stays above \(D|I||J|/(4n)\) since \(4\rho+\sigma<0.1\lambda^2\).
The small-set and degree conditions persist.
Any \(10^{-5}D\) or more neighbors contain a pair with wedge at least \(c^2/4\) in modulus, since otherwise taking the direction of one of them violates (5).

Use the fixed moves on the retained edges.
Equation (3) gives the approximation required for recovery by orthogonally projecting \(t_j-p_{ij}\) on the span of \(t_i\), since its distance to that span is the wedge modulus divided by \(\|t_i\|\ge c\).
All candidate offsets have norm at most \(K n^{3C}\), and the scalar projection coefficients are bounded by \((C+K n^{3C})/c\).
Thus the polynomial bounds used for \(A\) can indeed be fixed in advance.
The sign count now gives one enumerated record with the two implications of its equation (3).
It omits at most \(4\lambda n\) vertices of \([n]\) at any sample.
Every ordered marked edge of the second graph with a chosen move passes on this record with the same label whenever both vertices are used, by (3) here.

For each \(I,J\) of sizes at least \(\eta n\), start with at least \(\eta^2 b_n n/4\) ordered edges of the second graph in \(I\times J\).
There are at most \(\rho b_n n\) missing moves.
Averaging the incidence bound for omitted vertices over the samples costs at most \(40\lambda b_n n/\zeta\) edges on which the fraction of samples with both endpoints used is below \(1-\zeta/2\).
After these losses at least \(\eta^2 b_n n/8\) edges remain in \(\mathcal L\cap(I\times J)\).
By the validation property this intersection has size at least \(n^{2-\chi}\).
Every edge therein has one label passing the numerical test of (4) on at least the required fraction of samples, by the second implication of the sign count.
The sampling property proves (4) on a set of the claimed measure.
This proves the simultaneous assertion.

## Current assessment

[Selected decision](#decision-changes-reviewed)

## Assessment history

### Decision changes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:41 |
| status | open |
| reason | Moving one label against a common small pool and splitting the marked graph force many tests on the same parameter space. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conditional simultaneous changes](#statement) | Existence of a successful set, pool and common moves with the implication for all admissible measurable families. |
| argument | [Single-position moves](#moves) | Full argument starting from ordered groups, including uniformity of the small pool. |
| support | [Two edge samples](#graphs) | Degree, sparsity, direction and cut bounds. |
| support | [Joint count](#validation) | Independent testing against all records and all large pairs of site sets. |
| support | [One successful configuration](#application) | Thinning fixed moves, applying recovery and selecting common candidate labels. |
| dependency | [One-position pool proposal](../ledger/Yin_L_F0080_v7.md#pool) | Original proposal for the extra conditioning. Full quantitative proof here. |
| dependency | [Injection argument](../ledger/Yin_L_F0080_v3.md#fibers) | Earlier diffuse cell construction and pool argument, reproduced with the conditional change. |
| dependency | [Joint polynomial sign count](Yin_C_F0429_v1.md#samples) | Simultaneous sign records covering varying graphs with common offset labels. |
| dependency | [Single-sample recovery](Yin_C_F0429_v1.md#statement) | Graph hypotheses and recovery precision at each sample. |

### Decision changes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:45 |
| status | proved |
| reason | Diffuse cells permit single-position changes and joint sign counting tests them on an independent second graph. Independent inspection checks the conditioning, graph constants, quantifier order and selection of one configuration. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conditional simultaneous changes](#statement) | Existence of a successful set, pool and common moves with the implication for all admissible measurable families. |
| argument | [Single-position moves](#moves) | Full argument starting from ordered groups, including uniformity of the small pool. |
| support | [Two edge samples](#graphs) | Degree, sparsity, direction and cut bounds. |
| support | [Joint count](#validation) | Independent testing against all records and all large pairs of site sets. |
| support | [One successful configuration](#application) | Thinning fixed moves, applying recovery and selecting common candidate labels. |
| dependency | [One-position pool proposal](../ledger/Yin_L_F0080_v7.md#pool) | Original proposal for the extra conditioning. Full quantitative proof here. |
| dependency | [Injection argument](../ledger/Yin_L_F0080_v3.md#fibers) | Earlier diffuse cell construction and pool argument, reproduced with the conditional change. |
| dependency | [Joint polynomial sign count](Yin_C_F0429_v1.md#samples) | Simultaneous sign records covering varying graphs with common offset labels. |
| dependency | [Single-sample recovery](Yin_C_F0429_v1.md#statement) | Graph hypotheses and recovery precision at each sample. |
| review | [Independent review](../audits/reviews/Yin_R_F0434_v1.md#finding) | Common changes and dense candidate relations for all families meeting the hypotheses of the implication. |
