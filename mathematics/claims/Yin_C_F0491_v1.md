---
author: Yin
---

# A count for sparse families of labeled tests with a polynomial comparison

<a id="statement"></a>
## Counting words that have a common witness

Fix \(0<\chi<1\), \(C\ge1\) and an integer \(L\ge 10^5(C+1)/\chi\).
At size \(n\), use a nonempty finite set \(\mathcal O\) of at most \(n^C\) objects.
Give each object at most \(n^C\) labels, possibly none.
Take \(1\le k\le n^C\), an integer.
A witness \(x\) specifies nested sets of labels at each object \(o\),
\[
                    G_0(x,o)\subseteq\cdots\subseteq G_L(x,o).
\]
Call an object strong if \(G_0\ne\varnothing\) and weak if \(G_L\ne\varnothing\).
The class of witnesses is arbitrary, subject to the next test.

For every step \(0\le a<L\) and each object and label \(o,\lambda\), fix two complex polynomials \(P_{a,o,\lambda},Q_{a,o,\lambda}\) of degrees at most \(D\ge1\) in the same \(d\ge1\) real variables.
For each \(x,a\) there should exist a random point \(u\in\mathbb R^d\) such that **separately for each label**, with probability at least \(1-10^{-4}\),
\[
\begin{array}{lll}
 \lambda\in G_a(x,o)
        &\Longrightarrow& |P(u)|\le e^{-100}|Q(u)|,\quad Q(u)\ne0,\\
 \lambda\notin G_{a+1}(x,o)
        &\Longrightarrow& |Q(u)|\le e^{-100}|P(u)|,\quad P(u)\ne0 .
\end{array}                                                            \tag{1}
\]
The two polynomials in each test use these fixed indices.
There is no restriction on intermediate labels, no bound on coefficients or on \(u\), and no independence assumption across tests at \(u\).
The point may have a different law for each witness and step.

There is a constant \(c_0>0\) depending only on \(\chi,C\) such that for all sufficiently large \(n\), if
\[
                            d(1+\log D)\le c_0 k ,
\]
the fraction of ordered words in \(\mathcal O^k\) for which **one witness** makes all \(k\) entries strong but at most \(n^{-\chi}|\mathcal O|\) objects weak is less than
\[
                                  n^{-\chi k/100}.                      \tag{2}
\]
Repetitions are allowed.
The threshold for \(n\) may depend on \(\chi,C,L\).

This implements the [thinning](../ledger/Yin_L_F0080_v13.md#count) and [separated pattern](../ledger/Yin_L_F0080_v13.md#bits) proposals for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The degree may grow and the tests can compare two variable quantities.
A witness need only admit the indicated sampling laws, with no reconstruction from its labels.

<a id="marks"></a>
## Marked stars

Here is a consequence.
Mark a finite list of positions independently, with probabilities at most \(b_n/n\) where \(b_n\rightarrow\infty,\ b_n\le\log n\).
Each object specifies \(r\ge1\) distinct positions, with \(r\) fixed, and \(|\mathcal O|\le C_1 n^{r+1}\).
For example take ordered stars of \(r\) edges with center and distinct leaves in \([n]\), marking undirected edges, with any fixed finite number of colors.
For fixed \(\delta>0\) take \(k=\lfloor\delta n b_n\rfloor\), enlarging \(C\) and then \(L\) as needed.
For a fixed comparison system as above, if
\(d(1+\log D)=o(n b_n)\), the probability that there is a witness for which

* at least \(k\) strong objects have all their positions marked and have pairwise disjoint sets of positions, and
* at most \(n^{-\chi}|\mathcal O|\) objects are weak

is at most \(\exp(-\chi k\log n/200)\) for large \(n\).
The same estimate holds under \(d(1+\log D)\le c_0 k\).
A union over \(\exp(o(n b_n\log n))\) prescribed systems with common bounds still leaves probability \(\exp(-\Omega(n b_n\log n))\).
One may include invalid tuples with no labels to use a larger ambient count.
No disjointness is required of weak objects.

Indeed the qualifying words with pairwise disjoint position sets have distinct objects and every ordering of the same collection qualifies.
By (2) and independence the probability is at most
\[
     \frac{|\mathcal O|^k n^{-\chi k/100}}{k!}
                          (b_n/n)^{rk}
      \le n^{-\chi k/100}
                     \left(e C_1 n b_n^r/k\right)^k .
\]
Here \(k!\ge(k/e)^k\) by summing the log against its integral.
The extra factor has log \(O(k(1+\log b_n))\), giving the claim.
All events concern subsets of a finite configuration space when the system is fixed.

<a id="thinning"></a>
## Isolating one label per selected position

Suppose the fraction \(f\) in (2) is at least \(n^{-\chi k/100}\).
For each qualifying word choose a single witness certifying it.
In each of the \(k\) positions sample a list of \(m=\lfloor n^{\chi/4}\rfloor\) objects independently and uniformly with replacement.
Choose one index in each list uniformly, all choices independent.
Given the index word and the selected objects forming a qualifying word, the other draws independently avoid all weak objects for its chosen witness with probability at least
\[
                      (1-n^{-\chi})^{k(m-1)}=\exp(-o(k)).
\]
Here the witness depends only on the selected objects.
Some realization of the lists therefore has at least \(m^k f\exp(-o(k))\) index words satisfying all these requirements.
Fix the lists.
We retain their index words even when distinct lists or indices use the same objects.

For each such word and its witness the passing sets at the selected indices are nonempty and increasing.
Summing their consecutive log cardinality increments over the \(L\) steps and \(k\) positions gives at most \(C k\log n\).
There is a step \(a\) for which
\[
                     |G_{a+1}|/|G_a|\le n^{\chi/100}                    \tag{3}
\]
at all but \(0.01 k\) positions.
Otherwise the sum would exceed \(0.01 k L(\chi/100)\log n\).
Keep a subfamily with the same step, the same set of positions meeting (3) and the same indices elsewhere.
This loses a factor at most \(L 2^k m^{0.01 k}\).
Call the positions meeting (3) retained.

Independently at each retained position and each index, take a retention probability chosen uniformly from
\[
              2^{-j},\qquad 1\le j\le 2+\lceil C\log_2 n\rceil .
\]
At that position and index keep each label independently with this probability conditional on it.
For a given word at a selected index, write \(s=|G_{a+1}|\).
One choice of probability \(p\) satisfies \(1/(4s)\le p\le1/(2s)\).
Given this choice the probability of keeping exactly one label in \(G_a\) and no other in \(G_{a+1}\) is
\[
                 |G_a|p(1-p)^{s-1}\ge |G_a|/(8s)
\]
by the elementary lower bound \(1-(s-1)p\) for the last factor.
Thus the chance that this happens simultaneously at the retained positions is at least
\((c n^{-\chi/100}/\log n)^k\), for some \(c>0\) depending only on \(C\).
Averaging again fixes a thinning for which at least \(n^{\chi k/8}\) distinct index words survive.
Indeed after division by \(k\log n\) the logarithm of the derived lower bound is at least
\[
            \chi/4-\chi/100-0.01\chi/4-\chi/100-o(1)>\chi/8 .
\]
This holds also when \(k\) grows slowly since \(L\) is fixed.

<a id="patterns"></a>
## Producing all binary patterns on many tests

Take as coordinates the triples consisting of a retained position, an index there and a label kept by the thinning at that index.
There are \(M\le k m n^C\le n^{2C+1}\) such triples.
Assign each surviving word the subset of the unique passing triples it selected, one per retained position.
The subsets distinguish these words, since the indices on the other positions were fixed.
Every triple in a subset has label in \(G_a\) for that word's witness.
Every triple outside the subset has label **outside** \(G_{a+1}\), by uniqueness after thinning at selected indices and by failure even of the weak test at all nonselected indices.

Use the [Sauer–Shelah lemma as stated in CF22, arXiv v1, Definition 2.1 and Theorem 2.2, p. 3](../audits/literature/CF22/readme.md#unaudited-discovery-overview).
Here is its short argument, so this reference serves for attribution.
If \(h\) is the largest size of a coordinate set on which every subset occurs by restriction, then the number of distinct subsets in the original family is at most \(\sum_{j=0}^h\binom Mj\).
Indeed delete one coordinate and form the two projected families according as that coordinate is present or absent.
Their union has the same upper bound \(h\) on this size, their intersection has upper bound \(h-1\) since it permits both extensions, and the sum of their cardinalities is the original cardinality.
This gives the binomial bound by induction from \(M=0\), taking size bound \(-1\) to mean an empty family.

Consequently \(h\ge c_2 k\) for a fixed \(c_2>0\) depending only on \(\chi,C\).
For instance use \(\sum_{j=0}^h\binom Mj\le (1+M)^h\) for \(h\ge1\), by encoding subsets in lists padded with a blank.
The case \(h=0\) would give at most one word.
Choose \(h\) such coordinates and one witnessing word for each of their \(2^h\) patterns.

<a id="rank"></a>
## Separating products of polynomials

For each pattern choose a single point of its witness law in (1) where the comparisons are correct on at least \(0.99h\) coordinates.
This is possible by the expected number of errors.
Keep exactly \(\lceil0.99h\rceil\) correct coordinates for that pattern and then fix one common such set by pigeonholing.
Restrict to it and drop repetitions, losing a factor of at most
\[
                         \binom h{\lfloor0.01h\rfloor} 2^{0.01h}
\]
overall relative to \(2^h\).
Greedily take patterns at pairwise Hamming distance greater than \(0.01h\).
Each selection excludes at most \(\sum_{j\le0.01h}\binom hj\) patterns.
Both binomial costs without the power of two are at most
\[
                  (1+0.01)^h (0.01)^{-0.01h}\le e^{0.06h},
\]
by weighting the binomial expansion.
We obtain more than \(e^{h/2}\) patterns.
Each has a point at which every remaining comparison is correct.

For each of these patterns form a polynomial by multiplying, on each coordinate, the larger of the two factors in modulus **as prescribed by that pattern**, using \(Q\) for membership and \(P\) for nonmembership.
The polynomial has degree at most \(hD\).
Evaluate them as columns at the chosen points as rows in matching order.
Every diagonal entry is nonzero.
After dividing each row by that entry, every off-diagonal modulus is at most \(e^{-h}\) by (1) and the Hamming separation.
The matrix has full rank, since the sum of off-diagonal moduli in any row is less than \(2^h e^{-h}<1\), excluding a nonzero kernel vector by its largest coordinate.

On the other hand its rank is at most the number of monomials of degree at most \(hD\) in \(d\) variables.
It suffices to take an integer degree bound \(D\), rounding down if necessary.
Thus the log rank is at most
\[
       \log\binom{hD+d}{d}\le d\left(1+\log D+\log(1+h/d)\right).
\]
Since \(h\ge c_2 k\), the ratio of this bound to \(h\) is at most
\[
                c_0/c_2+(c_0/c_2)\log(1+c_2/c_0)
\]
by monotonicity of \(x\log(1+1/x)\) for \(x>0\).
Choose \(c_0\) sufficiently small to make this less than \(1/2\), a contradiction.
This proves (2).

## Current assessment

[Selected decision](#decision-labels-reviewed)

## Assessment history

### Decision labels-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:40 |
| status | open |
| reason | Selecting and thinning independent lists turns a large family of successful words into separated patterns. Products chosen by the patterns contradict the polynomial dimension bound. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Word count](#statement) | Nested tests with a random evaluation per witness and step. |
| argument | [Selecting labels](#thinning) | Avoiding weak competitors, controlling size changes and isolating labels. |
| support | [Binary restrictions](#patterns) | Sauer–Shelah extraction and the size of the testing set. |
| support | [Polynomial products](#rank) | One point per pattern, deletion of errors and the dimension contradiction. |
| support | [Independent marks](#marks) | Disjoint marked objects, star application and uniform union cost. |
| dependency | [Thinning](../ledger/Yin_L_F0080_v13.md#count) | Origin of the label selection idea, no proof premise. |
| dependency | [Separated pattern](../ledger/Yin_L_F0080_v13.md#bits) | Origin of the sampling and rank argument, no proof premise. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended triangular-array problem. |
| dependency | [Sauer–Shelah lemma as stated in CF22, arXiv v1, Definition 2.1 and Theorem 2.2, p. 3](../audits/literature/CF22/readme.md#unaudited-discovery-overview) | Attribution to the stated Sauer–Shelah bound with a direct proof here. |

### Decision labels-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:48 |
| status | proved |
| reason | Independent inspection confirms the uniform losses, the marginal sampling requirement, the separated products and the factorial in the marked bound. The review also records the standard row dominance criterion used with its elementary proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Word count](#statement) | Nested tests with a random evaluation per witness and step. |
| argument | [Selecting labels](#thinning) | Avoiding weak competitors, controlling size changes and isolating labels. |
| support | [Binary restrictions](#patterns) | Sauer–Shelah extraction and the size of the testing set. |
| support | [Polynomial products](#rank) | One point per pattern, deletion of errors and the dimension contradiction. |
| support | [Independent marks](#marks) | Disjoint marked objects, star application and uniform union cost. |
| dependency | [Thinning](../ledger/Yin_L_F0080_v13.md#count) | Origin of the label selection idea, no proof premise. |
| dependency | [Separated pattern](../ledger/Yin_L_F0080_v13.md#bits) | Origin of the sampling and rank argument, no proof premise. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended triangular-array problem. |
| dependency | [Sauer–Shelah lemma as stated in CF22, arXiv v1, Definition 2.1 and Theorem 2.2, p. 3](../audits/literature/CF22/readme.md#unaudited-discovery-overview) | Attribution to the stated Sauer–Shelah bound with a direct proof here. |
| review | [Independent review](../audits/reviews/Yin_R_F0495_v1.md#finding) | All assertions including the growing degree and uniform constants. See the sources section of the review for the Lévy–Desplanques attribution, Mec19 p. 60. |
