---
author: Yin
---

# Recovering planar vectors from two directed relations on a sparse graph

<a id="statement"></a>
## Few parameters for many simultaneous tests

Use \(x\wedge y=x_1y_2-x_2y_1\) on \(\mathbb C^2\).
Fix \(0<\lambda\le10^{-6}\), \(D\ge1\), \(A\ge1\) and \(\alpha>0\).
Use natural logarithms.
At a given sample take a simple graph on \(V\subset[n]\) with \(|V|\ge 0.99n\), maximum degree at most \(4D\), and the following properties.

1. For \(I,J\subset V\) of sizes at least \(\lambda n\), the number of ordered edges from \(I\) to \(J\) is at least \(D|I||J|/(4n)\), including when they overlap.
2. Every set of at most \((\log n)^6\) vertices spans at most \(D/1000\) times its size in undirected edges.

Each vector \(t_i\in\mathbb C^2\), \(i\in V\), has norm at most \(n^A\).
Each ordered edge \(i\to j\) has an offset \(p_{ij}\in\mathbb C^2\) of norm at most \(n^A\) and a scalar \(r_{ij}\) with \(|r_{ij}|\le n^A\) such that
\[
        \|t_j-p_{ij}-r_{ij}t_i\|\le e^{-8\alpha n},\qquad
                              |t_i\wedge t_j|\ge n^{-A}.                 \tag{1}
\]
Both directions are required.
In every subset of at least \(10^{-5}D\) neighbors of any one vertex there must be a pair \(i,l\) with \(|t_i\wedge t_l|\ge n^{-A}\).

For all sufficiently large \(n\), values of the offsets and of at most \(n/(\log n)^2\) selected \(t_i\)'s suffice to compute approximations to all but at most \(\lambda n\) of the \(t_i,\ i\in V\), with error at most \(e^{-\alpha n}\).
More precisely there is a list of at most \(\exp(C_D n)\) systems of rational formulas for a given graph, including the choices of the selected and omitted vertices.
Some system has the asserted accuracy at the given data, with all denominators nonzero there.
Every coordinate has numerator and denominator degrees at most \((\log n)^{C}\) for a fixed \(C\).
The input scalars \(r_{ij}\) are not used by the formulas.

<a id="samples"></a>
## A joint count over logarithmically many samples

Take at most \(A\log n\) samples.
The graphs may vary among subgraphs, including vertex restrictions, of a fixed graph on \([n]\) of maximum degree at most \(4D\).
At each sample allow at most \(n^{1/2}\) additional complex variables, with independent choices of their **values** across samples.
For every ordered pair of distinct vertices give at most \(n^A\) choices of complex two-vectors \(p_{ij}\) linear in these variables at each sample.
The coefficients for each label are fixed in advance.
For the offsets used on graph edges in (1), require a common label per ordered edge over all samples in which it is used.

Assume all the candidate offsets to be tested have norm at most \(n^A\).
There is a family of at most
\[
                                  \exp(C_{A,D} n\log n)                \tag{2}
\]
records, specified by the graph, candidates and fixed parameters.
Each record indicates the vertices used in each sample and a pass or fail decision in that sample for each ordered pair of distinct used vertices and each candidate label on it.
For every choice of data satisfying the hypotheses one record omits at most \(\lambda n\) vertices from each \(V\), uses only vertices in that \(V\), and on all indicated tests satisfies
\[
 \begin{split}
           |t_i\wedge(t_j-p_{ij})|\le e^{-\alpha n}
                                      &\quad\Longrightarrow\quad \text{pass},\\
                  \text{pass}&\quad\Longrightarrow\quad
                             |t_i\wedge(t_j-p_{ij})|\le e^{-\alpha n/4}.
 \end{split}                                                           \tag{3}
\]
The finite family can be listed measurably for Borel coefficients.
The records allow arbitrary decisions in the intervening range consistent with (3), in the sense that no additional accuracy is required there.
This addresses the counting step in the [two-orientation proposal](../ledger/Yin_L_F0080_v7.md#recovery).
No random graph assumption or existence of the relations is asserted.

<a id="formulas"></a>
## Formulas and their error bounds

Put
\[
       H=\lceil10\log\log n\rceil,\qquad \sigma=2\alpha n/H,\qquad
                              \xi=e^{-8\alpha n}.
\]
Call \(i\to j\) weak when \(|r_{ij}|<e^{-\sigma}\) and strong otherwise.
All polynomial losses in this proof are bounded by \(P=n^{C_A}\) with a sufficiently large fixed exponent.
They can be taken the same in the estimates for a single step.

First, with \(t_j\) known within error \(\eta\), a strong edge \(i\to j\) recovers \(t_i\) with error at most \(Pe^\sigma(\eta+\xi)\), provided \(\eta+\xi\le P^{-1}e^{-\sigma}\).
In fact, for the available value \(w\) of \(t_j\), use the intersection of the line \(p_{ji}+\mathbb C w\) and the span of \(w-p_{ij}\),
\[
               p_{ji}-\frac{p_{ji}\wedge(w-p_{ij})}
                                {w\wedge(w-p_{ij})} w .
\]
The denominator has modulus at least \(n^{-A}e^{-\sigma}/2\) since \(w\) and \(w-p_{ij}\) differ from \(t_j\) and \(r_{ij}t_i\) respectively by at most \(\eta+\xi\).
The true \(t_i\) has errors at most a polynomial times \(\eta+\xi\) in the two linear equations of these lines, by (1).
Inversion of the two-by-two coefficient matrix gives the bound.

Second, given two neighbors \(i,l\) of \(j\) satisfying the pair bound and known within \(\eta\le P^{-1}\), use the intersection of the two lines through \(p_{ij},p_{lj}\) with the available directions \(w_i,w_l\).
The determinant of their directions has modulus at least \(n^{-A}/2\).
For the first equation the true residual
\[
                |w_i\wedge(t_j-p_{ij})|
                        \le \|w_i\|\xi+ |r_{ij}|\eta\|t_i\|
\]
and the corresponding bound for the other equation give error at most \(P(\eta+\xi)\) in the solution.
When both incoming arrows are weak this improves to \(P(e^{-\sigma}\eta+\xi)\).
This improvement only uses the smallness of the two multipliers in (1).
Their values never enter the formula.
Finally any one incoming weak arrow approximates \(t_j\) by \(p_{ij}\) to within \(P(e^{-\sigma}+\xi)\), without any previously known vertices.

Here is a common way to extend a set \(J\) of computed vertices of size at least \(10^{-3}n\).
All but at most \(\lambda n\) vertices in \(V\) have at least \(10^{-5}D\) neighbors in \(J\).
Otherwise applying property 1 to the deficient vertices and \(J\) gives average at least \(D/4000\) on them.
Use the second formula with the pair property at each of the remaining vertices.
This costs just the factor \(P\) on the preceding error plus \(P\xi\).

<a id="many"></a>
## Many small multipliers

Suppose at least \(Dn/100\) directed edges are weak.
From any set containing all but \(\lambda n\) vertices in \(V\), there are at least \((1/100-4\lambda)Dn\) outgoing weak edges.
At least \(10^{-3}n\) vertices therefore receive at least \(10^{-5}D\) such edges, since otherwise their total would be at most \((4\cdot10^{-3}+10^{-5})Dn\).
First start with all vertices as possible sources, use one incoming weak arrow at each of these targets and then perform the common extension.
Repeat the operation from all computed vertices using the improved two-line estimate with weak incoming arrows to recover the next target set, followed each time by the common extension.
Nothing requires the same target or omitted set in two successive operations.

After \(s\) operations the maximum error on the vertices then computed is at most
\[
                           (4P^2)^s(e^{-s\sigma}+\xi)
                                                       \quad(1\le s\le H).
\]
Indeed the first bound follows by direct use of the estimates, and subsequently the error is at most \(P^2 e^{-\sigma}\) times the old error plus \(2P^2\xi\).
All intermediate accuracies needed for the intersections hold by induction for large \(n\), since \(H\log P=o(\sigma)\).
At \(s=H\) the error is below \(e^{-\alpha n}\).
No selected coordinates are needed in this case.

<a id="few"></a>
## Few small multipliers

Otherwise there are at least \(Dn/10\) unordered pairs with both directions strong.
Indeed property 1 with \(V,V\) gives at least \(0.99^2 Dn/8\) undirected edges, of which fewer than \(Dn/100\) have a weak direction.
On the graph of pairs strong in both directions successively remove vertices of current degree below \(D/50\).
At most \(Dn/50\) edges are lost.
The remaining graph has at least \(10^{-3}n\) vertices by the degree cap.

The closed neighborhood in this graph of any set of size at most \((\log n)^4\) has more than twice that size for a nonempty set, for all large \(n\).
Otherwise the neighborhood would span at least \(D/100\) times the original size by minimum degree, contradicting property 2.
Hence every ball of radius \(H\) contains at least \((\log n)^4\) vertices.
Some choice of at most \(n/(\log n)^2\) roots hits every such ball.
To see this, select each vertex independently with probability \(1/(2(\log n)^2)\).
By Markov the size bound holds with probability at least one half and the union bound for missing a ball is \(n\exp(-(\log n)^2/2)\).

Supply the root values and propagate along shortest paths from these roots using the first formula.
The maximum error at distance \(s\le H\) is at most \((2P e^\sigma)^s\xi\).
This preserves the required input precision for the next step since \(H\sigma=2\alpha n\).
Use the common extension from this remaining graph.
Its extra error cost is covered by the margin to \(e^{-\alpha n}\).

<a id="count"></a>
## Discrete choices and polynomial signs

For one sample record the weak and strong bits and, at each vertex, one bit per pair of its neighbors specifying whether the pair meets the determinant bound.
Also record the roots when needed.
Resolve all choices by fixed orders, including deletions, ties of shortest paths and choice of transverse pairs.
These data suffice at every iteration, so the number of possible systems is at most \(\exp(C_D n)\), with no factor \(H\) in the exponent.
Each intersection is a fixed rational operation on a bounded number of previous coordinates and offsets by the two-by-two formulas.
Thus the maximum numerator and denominator degree grows at most by a fixed factor per step, starting at one and with at most \(2H+2\) steps.
This proves the first assertion.

For the joint count, graph choices and formula systems cost at most \(\exp(O_{A,D}(n\log n))\) over all samples.
The common choice of one offset label on each used ordered edge costs at most \((n^A)^{4Dn}\) **in total**.
Fix all these data.
The approximations are rational in at most \(C_A n/\log n\) real variables, using the real and imaginary parts of the selected coordinates and additional variables over all samples.
Use a common positive threshold in \((e^{-\alpha n/2},2e^{-\alpha n/2})\) as one further real variable.
Test the modulus of each candidate wedge on the computed vectors against this threshold.
The wedge errors are polynomial times \(e^{-\alpha n}\), so a smaller computed modulus gives a pass decision satisfying (3), as long as ties are avoided.
The threshold can be chosen to avoid all ties at the actual data.

Square the moduli and clear denominators by multiplying by their squared moduli.
This gives polynomially many real strict sign tests of degree at most a fixed power of \(\log n\), including the tests of denominators being nonzero.
Zero denominators are excluded.
By the [polynomial sign bound (2)](Yin_C_F0409_v2.md#signs), the number of patterns is at most \(\exp(O_{A,D}(n))\) for these fixed discrete choices.
A choice with an identically vanishing required strict test gives no valid pattern.
All strict patterns with the indicated open threshold range can be found on rational real parameters by continuity and density.
Enumerating such rational tuples and taking the first occurrence of each pattern gives a Borel finite list, with unused slots padded by blanks if necessary.
Taking the union over the discrete choices proves (2) and (3).

## Current assessment

[Selected decision](#decision-graph-reviewed)

## Assessment history

### Decision graph-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:37 |
| status | open |
| reason | Two transverse incoming relations improve the precision when both multipliers are small. Otherwise roots in a large subgraph allow propagation along short paths. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rational reconstruction](#statement) | Precision, number of selected coordinates and degree in one sample. |
| argument | [Line formulas](#formulas) | Full proof starting with the one-edge and two-edge bounds. |
| support | [Joint count](#samples) | Family of records with one choice of labels on all samples. |
| support | [Many weak edges](#many) | Improving the precision in repeated operations. |
| support | [Few weak edges](#few) | Selection of roots and propagation. |
| support | [Discrete choices](#count) | Degree growth, strict polynomial tests and measurable enumeration. |
| dependency | [Two-orientation proposal](../ledger/Yin_L_F0080_v7.md#recovery) | Strategy-agent tree proposal with the lead agent's precision improvement. All estimates are proved here. |
| dependency | [Polynomial sign bound (2)](Yin_C_F0409_v2.md#signs) | Elementary strict-pattern estimate as a function of total degree and number of real parameters. |

### Decision graph-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:40 |
| status | proved |
| reason | The two reconstruction branches both reach exponential precision by short recursions. Independent inspection verifies the discrete cost over all samples and measurable sign enumeration. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rational reconstruction](#statement) | Precision, number of selected coordinates and degree in one sample. |
| argument | [Line formulas](#formulas) | Full proof starting with the one-edge and two-edge bounds. |
| support | [Joint count](#samples) | Family of records with one choice of labels on all samples. |
| support | [Many weak edges](#many) | Improving the precision in repeated operations. |
| support | [Few weak edges](#few) | Selection of roots and propagation. |
| support | [Discrete choices](#count) | Degree growth, strict polynomial tests and measurable enumeration. |
| dependency | [Two-orientation proposal](../ledger/Yin_L_F0080_v7.md#recovery) | Strategy-agent tree proposal with the lead agent's precision improvement. All estimates are proved here. |
| dependency | [Polynomial sign bound (2)](Yin_C_F0409_v2.md#signs) | Elementary strict-pattern estimate as a function of total degree and number of real parameters. |
| review | [Independent review](../audits/reviews/Yin_R_F0433_v1.md#finding) | Single graph recovery and the joint count assuming transverse pairs and relations in both directions. |
