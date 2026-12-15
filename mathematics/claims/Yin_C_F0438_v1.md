---
author: Yin
---

# Simultaneous star changes using only a positive fraction of the rows

<a id="statement"></a>
## A source set, a row class and a bounded number of lost tests

Use the [marked graph and move conventions](Yin_C_F0430_v1.md#statement), including the ordered cut lower bound \(0.4|I||J|\), mark probability \(b_n/n\), \(b_n\to\infty,\ b_n\le\log n\), the directed weights and the signed list rule (1) there.
Fix
\[
      0<u<1,\quad 0<\eta<u/100,\quad 0<\delta<1/2,\quad 0<\chi<1,
                         \qquad 0<\zeta<1/10 .
\]
There exist \(0<\varepsilon<\lambda<10^{-6}\) and a positive integer \(m_0\) depending only on these parameters with the following property.
Use cut sizes at least \(\lambda n\), and \(|V_0|\ge(1-\varepsilon)n\).
Fix any \(B>0,\ C\ge1,\ 0<c<1,\ \alpha>0\), using weight moduli between \(n^{-C}\) and \(n^C\).
There is a fixed list length \(K\).
Let \(\mathcal F\) be any event on marked sets.
For each row \(i\) give each member of \(\mathcal F\) a label in \(\{0,1,2\}\), possibly different in different rows.

Except for probability less than \(n^{-B}\) **within the original probability space**, members of \(\mathcal F\) have the following certificate.
There is a pool \(U\subset V_0\) of at most \(n^\delta\) sites with moves on some ordered marked edges.
Both alternatives of a move at \(i\) belong to \(\mathcal F\), have the **same label at \(i\) as the member**, and agree off that star with the member.
Their difference at the distinguished neighbor is one and there are at most \(K\) other nonzero differences of signs \(\pm1\) at pool sites.
For each move one may lose up to 24 of any \(m\ge m_0\) tests.
The loss choices may depend on the move.

More precisely, let \(S\subset V_0\) be any set of \(\lfloor un\rfloor\) sources.
For test \(a\in[m]\), let \(t_i=t_i^{(a)}(z)\in\mathbb C^2\) on \(V_0\) with parameter \(z\) in a probability space, and suppose for every test the uniform hypotheses of the cited implication hold,
\[
 \begin{split}
   &\|t_i\|\le n^C,\quad |G_z|\ge(1-\varepsilon)n,\quad
                  c\le \|t_i\|\le C\quad(i\in G_z\subset V_0),\\
   &\#\{i\in G_z: |t_i\wedge w|<c\}\le\varepsilon n
                                                 \quad(\|w\|=1).
 \end{split}                                                           \tag{1}
\]
These are measurable choices almost everywhere, possibly using separate spaces and sets for each test.
Suppose that for each supplied move \(i\to l\) **from \(S\)**, on each test not lost there,
\[
                |t_i\wedge(t_l-p_{il})|\le e^{-10\alpha n}
                                      \quad(i,l\in G_z)                 \tag{2}
\]
almost everywhere, using the offset \(p_{il}=-\sum_j\beta_j(d_{ij}/d_{il})t_j\) for the signed list of that move.
The lost test indices at a move do not depend on \(z\).
No outgoing test is required from vertices outside \(S\).

Then **one test** has the following conclusion.
For every \(I\subset S,\ J\subset V_0\) of sizes at least \(\eta n\), there are at least \(n^{2-\chi}\) ordered allowed edges in \(I\times J\), each with one candidate list of length at most \(K\), such that
\[
                       |t_i\wedge(t_l-p_{il})|\le e^{-\alpha n/4}        \tag{3}
\]
on a set of measure at least \(1-\zeta\).
As before the edges in (3) need not be marked.
One may restrict to a prescribed finite collection of families and tests when using the assertion conditionally with Borel input data.
This version is for the [first-index problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) after [matching the two factors](Yin_C_F0437_v1.md#statement) in a pair of external configurations.

<a id="moves"></a>
## Retaining the row label

Choose
\[
           0<\lambda<10^{-9}u\eta^2\zeta,\qquad
     \rho=10^{-6}\lambda^2,\qquad 0<\varepsilon<10^{-4}\lambda\rho .
\]
Take \(m_0\) with \(192/m_0<\rho\).
We first prove existence of at least one certificate when \(\mathbb P(\mathcal F)\ge n^{-B}\).
The final probability assertion follows by applying existence to any failing subset of this mass, since the restricted labels are unchanged, and a certificate for the subset also works in the original event.

The [common pool construction](Yin_C_F0430_v1.md#moves) gives, with conditional probability tending to one on \(\mathcal F\), moves on all but \(\rho b_n n\) ordered marked edges with both alternatives retaining the label.
Here are the changes.
Order each row's marked neighbors randomly and use groups of a sufficiently large fixed length \(k\).
In the fiber of one group use as successes those in \(\mathcal F\) with one specified label at that row.
The injection law before success is still uniform.
In the unconditional union bound for fractions below \(n^{-B-5}\) sum over the three labels as well as the at most \(n^2\) groups.
The bound is \(3n^2 n^{-B-5}\) before conditioning.
For cell decomposition and the lower marginal estimate, condition in each fiber also on the realized label.
The actual tuple is uniform on that successful set, so the bounds on discarded labels and the two diffuse laws remain exactly those of the cited proof after averaging.
The degree and mark count exceptions and the pool argument use no label assumption.
Use \(K=2k\) and fix the chosen moves as functions of the marked set before splitting.
We may require also at most \(4b_n n\) ordered marked edges.

Split as in the [two graph argument](Yin_C_F0430_v1.md#graphs) using a sufficiently large fixed \(D\).
The first graph has unconditional mark probability \(D/n\).
Given only that graph, the second has independent edges of probability \((b_n-D)/(n-D)\) on remaining allowed pairs.
As in that proof, with conditional probability at least \(1/2\) under the split the ordered edges of the first graph without moves number at most \(2\rho Dn\).
This follows by Markov with conditional mean at most \(\rho Dn\).
Once a successful split is chosen below, the sum over all tests of the fractions
\[
      \frac{\#\{\text{lost ordered moves in the first graph}\}}{Dn}
      +\frac{\#\{\text{lost ordered moves in the second graph}\}}{b_n n}
\]
is at most 192, using also the first graph bound of \(4Dn\) ordered edges.
Thus one test loses at most \(\rho Dn\) and \(\rho b_n n\) respectively.
This choice can be made after the losses have been specified.
We will count uniformly over all choices for this one test.

<a id="graph"></a>
## Recovering the sources before the other sites

Take the following first graph properties, each with failure \(o(n^{-B})\) before conditioning.

1. There are at most \(4Dn\) ordered edges and fewer than \(\lambda n\) vertices of degree above \(4D\).
   All ordered cuts of sizes at least \(\lambda n\) have at least \(0.35D|I||J|/n\) edges.
2. For every \(S\) of the indicated size \(n'=\lfloor un\rfloor\), fewer than \(\lambda n\) sites have more than \(3uD\) neighbors in \(S\).
   Every set of at most \((\log n)^6\) vertices spans at most \(uD/2000\) times its size in undirected edges.
3. For every assignment in (1), all but at most \(\lambda n\) sites have fewer than \(\rho D\) neighbors in **each** set
\[
                       \{j\in G_z: |t_j\wedge w|<c/4\},
                                                \quad\|w\|=1 .          \tag{4}
\]

For the first property use the exponential estimates in the two graph argument.
The extra degree bound follows the same way for fixed \(S\) and \(\lceil\lambda n\rceil\) sites, with mean at most \(uD\lceil\lambda n\rceil\), threshold three times this and independent unordered indicators of weights at most two.
The exponential bound beats \(4^n\) choices when \(D\) is sufficiently large.
The small set estimate uses the binomial bound for sets of size \(s\), now
\(n^s(1000e\,s/(un))^{uDs/2000}\)
including the choices, summable over these sizes with sum \(o(n^{-B})\).
For (4) use the finite nets in the cited argument.
The discretized sets contain the indicated sets and have size at most \(\varepsilon n\), so the mean total over \(\lceil\lambda n\rceil\) prescribed sites with specified net directions is bounded by \(D\varepsilon\lceil\lambda n\rceil\).
The threshold \(\rho D\lceil\lambda n\rceil\) gives an exponential estimate beating the fixed exponential number of net labels and choices.

At a sample point of the chosen test, discard from \(V_0\) sites outside \(G_z\), sites over either degree bound and the exceptional sites in (4).
There are at most \((\varepsilon+3\lambda)n\) discarded sites.
On the surviving part of \(S\) use the induced first graph.
Remove edges with either direction missing a move or losing this test, and edges with \(|t_i\wedge t_l|<c^2/4\).
At most \(6\rho Dn\) ordered edges are lost for missing or lost moves.
The small wedges cost at most \(\rho Dn\), by (4) with the normalized vector at the source.
Every remaining cut of sizes at least \(\lambda n\) still has at least \(0.3D|I||J|/n\) ordered edges.

Use [two-direction recovery](Yin_C_F0429_v1.md#statement) on \(S\), identifying it with \([n']\), with parameters
\[
            D'=uD,\qquad \lambda'=2\lambda/u,\qquad \alpha'=\alpha/u .
\]
Take \(D\) sufficiently large that \(D'\ge1\).
The vertex count is at least \(0.99 n'\), the degree is at most \(4D'\), and \(\lambda'<10^{-6}\).
The required cut sizes are at least \(\lambda n\) for large \(n\), with \(D'/(4n')\le0.3D/n\), and the small set inequality follows from the stronger bound above.
Every set of at least \(10^{-5}D'\) neighbors contains a pair with wedge at least \(c^2/4\), since otherwise (4) at the vertex with the normalized direction of one of the neighbors would be violated.
Here \(\rho<10^{-5}u\).
Both directed relations follow from (2) by projection on the source line, with error at most \(e^{-10\alpha n}/c\le e^{-8\alpha'n'}\).
The offsets and the multipliers have polynomial bounds by (1), the fixed list length, the weight bounds and the norm lower bound.
All fixed polynomial exponents can be enlarged when changing from \(n\) to \(n'\).

Consequently the rational formulas recover vectors on a set \(S_0\subset S\) with \(|S_0|\ge n'-6\lambda n\), with error at most \(e^{-\alpha'n'}\).
Extend to the remaining retained sites using just incoming edges from \(S_0\) with valid moves.
All but fewer than \(\lambda n\) of them have at least \(10^{-5}D'\) such neighbors.
Otherwise use the cut from \(S_0\) to these deficient sites.
Before losing at most \(3\rho Dn\) directed moves it has at least \(0.35D|S_0|\) times the deficient fraction of all sites, contradicting the deficiency.
At each such target (4) again gives two neighbors of wedge at least \(c^2/4\).
Use the [two-line intersection formula](Yin_C_F0429_v1.md#formulas) with their incoming offsets.
No outgoing move at the target is needed.
Its error is at most \(n^{C'}(e^{-\alpha'n'}+e^{-8\alpha'n'})\) for a fixed \(C'\).
Including the discarded sites and those missed by extension, at most \(6\lambda n\) sites of \(V_0\) are omitted.
The error on all computed sites is at most \(e^{-0.9\alpha n}\) for large \(n\).

<a id="count"></a>
## Validating against the second graph

We spell out how to count these choices before using the second graph.
Use \(s=\lceil L\log n\rceil\) samples, with \(L\) sufficiently large for \(K,\zeta\).
As in the [validation argument](Yin_C_F0430_v1.md#validation), for any proposed test there exist samples in its full-measure set such that for every candidate on every edge, validity of (3) on at least \((1-\zeta/2)s\) samples implies validity on measure at least \(1-\zeta\).
This follows by independent sampling with the Bernoulli deviation bound against at most \(n^2(2n+1)^K\) tests.

Fix only the first graph meeting the above properties, the candidate weights and a pool.
Count all sources, subgraphs, choices of used vertices and recovery formulas.
There are at most \(2^n\) choices of \(S\).
For each sample the interior formulas cost at most \(\exp(O_D(n))\) including subgraphs, by the [formula count](Yin_C_F0429_v1.md#count) and the bound on total edges.
The final extensions cost at most \((1+(4D)^2)^n\) per sample by the degree bound, allowing omissions.
The choices of signed lists for first graph edges cost at most \((2n+1)^{4K Dn}\) once for all samples.
This includes lists used in extensions.
The number of selected complex coordinates per sample is \(O(n/(\log n)^2)\) including the pool and the selected roots.
The rational degrees remain bounded by a fixed power of \(\log n\) after the one extra intersection.
Use the same polynomial sign argument on computed wedges with common threshold in
\((e^{-\alpha n/2},2e^{-\alpha n/2})\).
The approximation error \(e^{-0.9\alpha n}\) absorbs all polynomial factors here.
This gives at most \(\exp(O(n\log n))\) records, including the discrete choices.
For all ordered pairs of computed sites and all candidate lists in each sample the recorded tests have
\[
  |t_i\wedge(t_l-p_{il})|\le e^{-10\alpha n}
          \quad\Longrightarrow\quad \text{pass}
          \quad\Longrightarrow\quad |t_i\wedge(t_l-p_{il})|
                                              \le e^{-\alpha n/4}.
\]
The Borel enumeration there works with exactly the same strict signs.
No parameters of the fitted vectors are revealed to condition the second graph.

For each record form the list of ordered edges having a single candidate passing on computed endpoints on at least \((1-\zeta/2)s\) samples.
As in the validation argument, with failure \(o(n^{-B})\), for every pool, record and pair \(I,J\) of sets with sizes at least \(\eta n\), a list with fewer than \(n^{2-\chi}\) edges in \(I\times J\) has fewer than \(\eta^2 b_n n/8\) ordered second graph edges there on the list.
Indeed the latter threshold would require at least half as many unordered edges against mean at most \(2 b_n n^{1-\chi}\) conditional on the first graph.
The binomial bound costs \(\exp(-c_{\eta,\chi}b_n n\log n)\) per choice, which beats the record count and the additional \(8^n\) choices.

By the unconditional marginal of the second graph, with failure \(o(n^{-B})\) it has at least \(\eta^2 b_n n/4\) ordered edges in every such cut.
Every set of at most \(6\lambda n\) sites is incident to at most \(30\lambda b_n n\) ordered edges, counting both orientations.
These use the same weighted exponential bounds and the union over sets, since \(b_n\to\infty\).

We can now condition on \(\mathcal F\) and take one configuration and split satisfying the pool, graph, split and validation conclusions, by their failure bounds and the positive conditional probability of the split estimate.
For any family in the statement take the selected test, samples and record above.
If \(I\subset S\), at most \(2\rho b_n n\) second graph edges in the cut lack a move or lose this test.
Averaging the incident count at missed vertices over the samples costs at most \(60\lambda b_n n/\zeta\) further edges with both endpoints computed on fewer than \((1-\zeta/2)s\) samples.
By (2), at least \(\eta^2 b_n n/8\) ordered second graph edges in the cut therefore appear on the list.
The validation property and sampling give (3) with the asserted counts.
This proves the result.
For a finite collection of Borel applications the tests on the good areas and the lost test labels can be made by integration and finite choices as in the [restricted certificate observation](Yin_C_F0435_v1.md#rates).

## Current assessment

[Selected decision](#decision-sources-reviewed)

## Assessment history

### Decision sources-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:23 |
| status | open |
| reason | A large source set suffices to train the two-direction reconstruction and to extend it by incoming intersections to almost all sites. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Changes from a source fraction](#statement) | Three row labels, finitely many lost tests per move and common test selection. |
| argument | [Preserving a row label](#moves) | Full proof starting with conditional fractions, a common pool and the split. |
| support | [Interior recovery and extension](#graph) | Graph estimates uniform over all source sets followed by one intersection step. |
| support | [Validation](#count) | Sign count with common lists, independent testing and probability bounds. |
| dependency | [Marked graph and move conventions](Yin_C_F0430_v1.md#statement) | Graph hypotheses, list convention and weight bounds. |
| dependency | [First-index problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Motivation in the affine setting. |
| support | [Matching the two factors](Yin_C_F0437_v1.md#statement) | Intended use of two orientations and an inactive label. |
| dependency | [Common pool construction](Yin_C_F0430_v1.md#moves) | Diffuse cells and the common pool after keeping one label. |
| dependency | [Two graph argument](Yin_C_F0430_v1.md#graphs) | Graph split and exponential concentration estimates. |
| dependency | [Two-direction recovery](Yin_C_F0429_v1.md#statement) | Recovery applied to the induced graph on sources. |
| dependency | [Two-line intersection formula](Yin_C_F0429_v1.md#formulas) | Transfer of precision by two incoming edges. |
| dependency | [Validation argument](Yin_C_F0430_v1.md#validation) | Simultaneous sampling and validation on the remaining edges. |
| dependency | [Formula count](Yin_C_F0429_v1.md#count) | Formula enumeration, rational degrees and polynomial sign bounds. |
| dependency | [Restricted certificate observation](Yin_C_F0435_v1.md#rates) | Probability outside the failing subset and Borel finite versions. |

### Decision sources-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:28 |
| status | proved |
| reason | Independent inspection confirms the induced source graph thresholds, the incoming extension and the count with common labels and lost tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Changes from a source fraction](#statement) | Three row labels, finitely many lost tests per move and common test selection. |
| argument | [Preserving a row label](#moves) | Full proof starting with conditional fractions, a common pool and the split. |
| support | [Interior recovery and extension](#graph) | Graph estimates uniform over all source sets followed by one intersection step. |
| support | [Validation](#count) | Sign count with common lists, independent testing and probability bounds. |
| dependency | [Marked graph and move conventions](Yin_C_F0430_v1.md#statement) | Graph hypotheses, list convention and weight bounds. |
| dependency | [First-index problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Motivation in the affine setting. |
| support | [Matching the two factors](Yin_C_F0437_v1.md#statement) | Intended use of two orientations and an inactive label. |
| dependency | [Common pool construction](Yin_C_F0430_v1.md#moves) | Diffuse cells and the common pool after keeping one label. |
| dependency | [Two graph argument](Yin_C_F0430_v1.md#graphs) | Graph split and exponential concentration estimates. |
| dependency | [Two-direction recovery](Yin_C_F0429_v1.md#statement) | Recovery applied to the induced graph on sources. |
| dependency | [Two-line intersection formula](Yin_C_F0429_v1.md#formulas) | Transfer of precision by two incoming edges. |
| dependency | [Validation argument](Yin_C_F0430_v1.md#validation) | Simultaneous sampling and validation on the remaining edges. |
| dependency | [Formula count](Yin_C_F0429_v1.md#count) | Formula enumeration, rational degrees and polynomial sign bounds. |
| dependency | [Restricted certificate observation](Yin_C_F0435_v1.md#rates) | Probability outside the failing subset and Borel finite versions. |
| review | [Independent review](../audits/reviews/Yin_R_F0442_v1.md#finding) | Uniform test for every source set with labels retained within individual row fibers. |
