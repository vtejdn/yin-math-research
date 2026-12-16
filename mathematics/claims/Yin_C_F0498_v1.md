---
author: Yin
---

# A common direction from tests on randomly ordered neighbors

<a id="statement"></a>
## From disjoint packets to a positive fraction of leaves

Fix \(0<c,\delta<1\) and integers \(d,K\ge1\).
Use at most \(n\) centers with prescribed leaf sets in \([n]\), each with at least \(cn\) leaves.
At each center take a uniform ordered sample of distinct leaves of prescribed length at most \(2b_n\), independently between centers, with \(b_n\to\infty,\ b_n\le\log n\).
This includes conditioning on the degrees used for [ordered grids](Yin_C_F0497_v1.md#statement).
Put \(s=d+1\).
Group the **positions** in these samples into disjoint tests, each using \(s\) packets of between 1 and \(K\) positions each.
The grouping is fixed before drawing the samples.
A test can use packets at the same center.

There are \(\lambda,c'>0\) depending only on the fixed constants such that except with probability at most \(e^{-c' n b_n}\) the following implication holds simultaneously for all invertible complex \(d\)-square matrices \(B_l\), \(l\in[n]\), and \(R>0\).
Suppose at least \(\delta n b_n\) tests admit a choice of one leaf from each packet and a unit vector \(x\in\mathbb C^d\) with
\[
                       \|B_l x\|\le R
                      \quad\text{for every chosen leaf }l .            \tag{1}
\]
The choices and direction can differ between tests.
Then there is **one** unit \(y\) with
\[
                       \|B_l y\|\le C_d R
                            \quad\text{on at least }\lambda n
                                      \text{ different leaves}.        \tag{2}
\]
One can take \(y\) to be a normalized column of the inverse of a matrix of \(d\) rows from among the \(B_l\).

Here is a useful refinement.
Suppose the \(B_l\) are inverses of ordered bases drawn from one finite list of at most \(N\) columns in \(\mathbb C^d\), without any extra factors.
Then for the leaves in (2) there are at most \(N^d\) possible coefficient vectors \(B_l y\).
This follows by counting the ordered bases.
The application to [partial observations](Yin_C_F0495_v1.md#statement) uses a short list shared by all leaves.
Merely counting sparse tuples at a polynomially small density would not give the fixed positive fraction there.

<a id="words"></a>
## A comparison with a small constant fraction

We give the counting argument for \(k\) independent uniform \(s\)-tuples from \([n]^s\), allowing repeats.
Take \(k=\lceil\delta n b_n\rceil\).
For each tuple use two fixed polynomials \(P,Q\) of bounded degree \(D\ge1\) in the same \(h=O(n)\) real variables.
At any parameter point call a tuple strong if
\[
                   |P|\le e^{-100}|Q|,\quad Q\ne0 ,
\]
and weak if the reverse test
\[
                   |Q|\le e^{-100}|P|,\quad P\ne0
\]
**fails**.
In particular a strong tuple is weak.
For each fixed \(A>0\) there is a constant \(\beta>0\) such that for all sufficiently large \(n\), the probability that some point makes all \(k\) draws strong and at most \(\beta n^s\) tuples weak is below \(e^{-Ak}\).
We use the [separated polynomial products](Yin_C_F0491_v1.md#rank) with constant list size in place of the sparse word estimate.

Suppose the probability is at least \(e^{-Ak}\), fixing one parameter point for each qualifying word of tuples.
Sample a list of \(M\) tuples independently with replacement at each of the \(k\) positions, independently across positions.
A word choosing one index at each position has probability at least \(e^{-Ak}(1-\beta)^{k(M-1)}\) to qualify and to have all other entries in the lists fail the weak test at the chosen parameter point.
Choose the integer \(M\) with \(\log M\ge 4A+20\), then \(\beta=1/(2M)\).
Averaging gives fixed lists with at least \(\exp(k(\log M-A-1))\) such index words.

Greedily retain \(\lceil e^k\rceil\) of these words at pairwise Hamming distance at least \(k/4\).
This is possible since the number within distance \(k/4\) of one word is at most \(2^k M^{k/4}\).
Form the product polynomial for each retained word, using \(Q\) at its selected indices and \(P\) everywhere else in the \(k\) lists.
Evaluate the products as columns against their points as rows.
Each diagonal entry is nonzero and in its row every off-diagonal entry has modulus at most \(e^{-25k}\) times the diagonal modulus, by at least \(k/4\) changed selections and the two tests.
This yields full rank by comparing a largest coordinate of a hypothetical kernel vector in its row.
But the rank is at most the number of monomials of degree at most \(D k M\) in \(h\) variables.
Its logarithm is bounded by
\[
              h\big(1+\log(1+D k M/h)\big)=o(k),
\]
using \(h/k\to0\) and taking at least one variable.
This proves the counting assertion.

<a id="samples"></a>
## Applying the count to the samples

Replace the samples at each center by independent draws with replacement from its prescribed set.
The probability of no repeated leaves within any center is at least \(\exp(-O_c(b_n^2))\) over all centers.
Indeed use the product of conditional probabilities \(1-i/N\) for a set of size \(N\ge cn\) and \(0\le i<2 b_n\), with \(\log(1-i/N)\ge-2i/N\) eventually.
Conditioning on this event gives the stated law.
For a fixed selection of \(k\) disjoint tests and one position in each of their packets, the tuple distribution before conditioning is bounded by \(c^{-sk}\) times the uniform product distribution in the count.
There are at most \(2^{2n b_n} K^{sk}\) selections.
Choose \(A\) sufficiently large in terms of \(c,s,K,\delta\) so the product of these costs, the conditioning cost and \(e^{-Ak}\) is at most \(e^{-2k}\) eventually.
The conclusion of the count therefore holds for every such selection, in the sense that all selected tuples strong at a common point force more than \(\beta n^s\) weak tuples.
The assertion is vacuous if there are too few tests.

Apply it with real and imaginary parts of \(B_l\) and the real variable \(R\).
For a tuple \(l_1,\ldots,l_s\), set
\[
     Z=\sum_{j=1}^s B_{l_j}^* B_{l_j},\qquad
     P=\det Z,\qquad Q=e^{100}s R^2\operatorname{Tr}(\operatorname{adj}Z) .
\]
These are polynomials of bounded degree, and for the parameters in use \(Z\) is positive definite.
As \(\operatorname{Tr}(\operatorname{adj}Z)/P=\operatorname{Tr} Z^{-1}\), condition (1) gives \(\lambda_{\min}(Z)\le s R^2\) and hence a strong tuple.
Weakness implies
\[
                        \lambda_{\min}(Z)\le e^{200}s d R^2 .
\]
Thus more than \(\beta n^s\) tuples admit a unit vector \(x\) with \(\|B_{l_j}x\|\le C'_d R\) at each of their positions, where \(C'_d=e^{100}\sqrt{s d}\).

<a id="direction"></a>
## One column prescribed by at most \(d\) leaves

For each such tuple take \(d\) rows from its stacked matrices with largest absolute determinant and form a square matrix \(H\) of these rows.
It is invertible.
All other rows are combinations of those in \(H\) with coefficients bounded by one in modulus, by Cramer's rule.
Since \(\|H x\|\le\sqrt d\,C'_d R\), some column \(w\) of \(H^{-1}\) has norm at least \(1/(d C'_d R)\).
Every row in the stack applied to \(w\) has modulus at most one.
Thus \(y=w/\|w\|\) satisfies (2) on the tuple with \(C_d=d^{3/2}C'_d\).

Keep the choices of row positions in the stack, column number and one tuple position unused by those rows.
There is always such a position because \(s=d+1\).
There are boundedly many such choices in terms of \(d\).
Some choice works on at least \(\lambda n^{d+1}\) tuples for a fixed \(\lambda>0\).
Fixing all tuple entries outside the unused position in at most \(n^d\) ways, one obtains at least \(\lambda n\) different leaves in that position with exactly the same \(H\) and \(y\).
This proves (2).

## Current assessment

[Selected decision](#decision-directions-reviewed)

## Assessment history

### Decision directions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:25 |
| status | open |
| reason | A product rank estimate forces positive density, and one inverse column then covers a positive fraction of leaves. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common direction](#statement) | Uniform tests, constants and the finite column refinement. |
| argument | [Constant density](#words) | Full proof beginning with the list count for separated tests. |
| support | [Neighbor samples](#samples) | Cost of choices and polynomial test for an approximate intersection. |
| support | [Common inverse column](#direction) | Extracting one direction on many leaves. |
| dependency | [Ordered grids](Yin_C_F0497_v1.md#statement) | Intended sampling convention only. |
| dependency | [Partial observations](Yin_C_F0495_v1.md#statement) | Positive fraction needed in the application only. |
| dependency | [Separated polynomial products](Yin_C_F0491_v1.md#rank) | Product rank method, repeated here at constant density. |

### Decision directions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:27 |
| status | proved |
| reason | Disjoint ordered samples permit a constant-density comparison uniform over all leaf matrices. The independent check verified the extraction of a single column and the finite list bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common direction](#statement) | Uniform tests, constants and the finite column refinement. |
| argument | [Constant density](#words) | Full proof beginning with the list count for separated tests. |
| support | [Neighbor samples](#samples) | Cost of choices and polynomial test for an approximate intersection. |
| support | [Common inverse column](#direction) | Extracting one direction on many leaves. |
| dependency | [Ordered grids](Yin_C_F0497_v1.md#statement) | Intended sampling convention only. |
| dependency | [Partial observations](Yin_C_F0495_v1.md#statement) | Positive fraction needed in the application only. |
| dependency | [Separated polynomial products](Yin_C_F0491_v1.md#rank) | Product rank method, repeated here at constant density. |
| review | [Independent review](../audits/reviews/Yin_R_F0502_v1.md#finding) | Sampling and replacement costs, comparison rank, inverse column and simultaneous scope. |
