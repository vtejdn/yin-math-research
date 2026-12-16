---
author: Yin
---

# Successful cubes retaining prescribed marked positions

<a id="statement"></a>
## A common exterior event of polynomial probability

Use a deterministic simple graph on any subset \(V_0\subset[n]\).
Mark its edges independently with probability \(b_n/n\), where \(b_n\to\infty\) and \(b_n\le\log n\).
Fix \(B,\delta>0\), a positive integer \(m\), and an integer \(k> 4\cdot2^m(B+4)\).
Let \(\mathcal F\) be an event of probability at least \(n^{-B}\).
For each configuration in \(\mathcal F\), designate at least \(\delta b_n n\) **ordered** marked edges.
Which edges are designated may depend on the whole configuration.

Then for large \(n\) there are a row \(j\) and fixed choices of its marked neighbors of the form
\[
               D(x)=D_*\cup\bigcup_{p=1}^m D_p^{x_p},
                             \qquad x\in\{0,1\}^m ,
\]
where all \(D_p^d\) have size \(k\), \(D_p^0\ne D_p^1\) for every \(p\), and the sets \(D_p^0\cup D_p^1\) are pairwise disjoint and disjoint from \(D_*\).
Under the original product law on edges **not touching \(j\)**, with probability at least \(n^{-(B+4)2^m}\) all the following hold together.

* Every one of the \(2^m\) configurations obtained by using \(D(x)\) at \(j\) lies in \(\mathcal F\).
* At that corner \(x\), every \(j\to l\) with \(l\in D_p^{x_p}\) is designated, simultaneously for all \(p\).

In particular \(J_p^d=D_p^d\setminus D_p^{1-d}\) gives the marks changed at the two ends of each axis, with \(J_p^0,J_p^1\) both nonempty.
If the edge weights are fixed they give the actual increments in the [two-site test](Yin_C_F0440_v1.md#statement).
This supplies the counting step of the [central cube construction](../ledger/Yin_L_F0080_v8.md#cube) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Keeping all the selected labels

Outside probability \(o(n^{-B})\) every marked degree is at most \((\log n)^2\), by the binomial upper bound at mean at most \(\log n\) and a union over all sites.
Also, with failure \(o(n^{-B})\), the total number of ordered marks from vertices whose allowed degree is below \(n^{1/2}\) is at most \(\delta b_n n/2\).
Indeed the number of unordered marks touching this deterministic set has mean at most \(b_n n^{1/2}\).
Apply the binomial bound at threshold \(\delta b_n n/4\), then double the count.
For any configuration in \(\mathcal F\) meeting these estimates, some row \(j\) of allowed degree at least \(n^{1/2}\) has at least \(\delta b_n/2\) designated outgoing marks.
In particular there are at least \(mk\) for large \(n\).
By summing over rows, choose one fixed \(j\) for which the event of success in \(\mathcal F\), at least this many designated outgoing marks and marked degree at most \((\log n)^2\) has probability at least \(n^{-B-1}/2\).

Take a uniform ordering of the marked neighbors at this row.
Require that the first \(mk\) all be designated.
On the preceding event this has conditional probability at least \((\log n)^{-2mk}\), since there is at least one acceptable ordered tuple.
Thus the resulting event has probability at least \(n^{-B-2}\) for large \(n\).
Reveal just the marked degree and all the ordered neighbors after the first \(mk\), whose set we call \(D_*\).
For at least one choice of these data the conditional probability of the event is still at least \(n^{-B-2}\).
The first \(mk\) neighbors in order are then a uniform injection into the remaining \(N\ge n^{1/2}-(\log n)^2\) allowed positions.
The other edges, not touching \(j\), still have their original product law independently of this tuple.
This conditional law is used **before** imposing any of the success requirements.

Partition those \(N\) positions uniformly into \(m\) labeled sets of sizes differing by at most one, independently of the tuple and the exterior edges.
Require each successive group of \(k\) labels to land in the corresponding part.
The probability of meeting this partition requirement, given any particular injection, is independent of the injection and positive.
Thus after conditioning on the requirement the success probability is unchanged.
Some fixed partition therefore gives success probability at least \(n^{-B-2}\) when each group is drawn independently and uniformly without replacement in its own part, and the exterior edges are drawn from their product law.
Forget the orders in these groups.
The configurations, the designations and the test of all \(mk\) positions are invariant under those orders.
One may hence use independent uniform \(k\)-subsets, each from a space of cardinality at least \(n^{k/3}\) eventually.

<a id="box"></a>
## Choosing the cube before the exterior marks

Fix exterior data for a moment and let \(f\) be the success indicator on that product of subset spaces.
For independent pairs of draws in each group one has
\[
           \mathbb E\prod_{x\in\{0,1\}^m}
                f(D_1^{x_1},\ldots,D_m^{x_m})
                                  \ \ge\ (\mathbb E f)^{2^m}.
\]
For one group this is equality.
Conditioning on both draws in the last group and applying induction to the product of the two slices gives a lower bound by the average of the \(2^{m-1}\)-st power of its mean over the other groups.
Jensen bounds this below by the same power of the averaged mean.
The averaged mean is the mean square of the average over the last group and is at least \((\mathbb E f)^2\).
This proves the inequality.

Averaging over the common exterior data and using Jensen again gives a lower bound \(n^{-(B+2)2^m}\).
The probability of coincidence of the two subsets in any group is at most \(m n^{-k/3}\), negligible compared with this lower bound.
After excluding such coincidences there is a fixed tuple of subset pairs for which the joint exterior success probability is at least \(n^{-(B+4)2^m}\).
The proof did not require disjointness between the two choices in a single group.

## Current assessment

[Selected decision](#decision-box-reviewed)

## Assessment history

### Decision box-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:32 |
| status | open |
| reason | Product sampling of labeled groups and repeated squaring preserve a polynomial mass of common exterior configurations. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Retained designations](#statement) | One fixed row and a full cube of specified central changes. |
| argument | [Choosing product groups](#proof) | Full argument starting with row degrees and the ordering of the actual designated neighbors. |
| support | [All corners with the same exterior](#box) | Repeated squaring, exclusion of coincident choices and selection of the fixed cube. |
| support | [Two-site test](Yin_C_F0440_v1.md#statement) | Intended interface for the differences of the two sets. |
| support | [Central cube construction](../ledger/Yin_L_F0080_v8.md#cube) | Origin of the successful cube proposal. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar singular loss for the affine case. |

### Decision box-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:44 |
| status | proved |
| reason | The independent review confirms the uniform injection law and common exterior probability. The box estimate proved here also follows by taking constants at all but one corner in [Green and Tao, Definition B.1 and Lemma B.2, pp. 1811–1812](../literature/pdf/GT10.pdf#page=61). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Retained designations](#statement) | One fixed row and a full cube of specified central changes. |
| argument | [Choosing product groups](#proof) | Full argument starting with row degrees and the ordering of the actual designated neighbors. |
| support | [All corners with the same exterior](#box) | Repeated squaring, exclusion of coincident choices and selection of the fixed cube. |
| support | [Two-site test](Yin_C_F0440_v1.md#statement) | Intended interface for the differences of the two sets. |
| support | [Central cube construction](../ledger/Yin_L_F0080_v8.md#cube) | Origin of the successful cube proposal. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar singular loss for the affine case. |
| review | [Independent review](../audits/reviews/Yin_R_F0446_v1.md#finding) | The full selection argument, including adaptive designations, repeated squaring, collisions and the normalization in the comparison. |
