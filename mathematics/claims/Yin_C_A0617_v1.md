---
author: Yin
---

# A lower bound on the layer sizes for approximating three permutations at once

The main researcher for Yin developed this deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#trace-loss-for-layered-matrices).
The researcher developing [C616](Yin_C_A0616_v1.md#statement) observed that counting the possible lists and the switches for a single permutation restricts the number of layers in fixed coordinates.
We allow a common arbitrary relabeling on the input side and another on the output side.
We also allow extra coordinates, nonuniform list sizes, affine maps and errors measured by rank and squared tracial \(L^2\)-norm.
The order attained for the general upper bound in C616 is necessary for representing all the matrices by these layers.

## Statement

Take an integer \(n\ge4\), and set
\[
            d_0=\log_2 n,\qquad
            L_n=n d_0^2/\log_2 d_0 .
\]
Choose three independent uniform permutations of \(\{1,\ldots,n\}\).
Let \(A\) be the sum of their permutation matrices, with each nonzero entry optionally replaced by its value times an arbitrary unitary in a finite von Neumann algebra with a faithful normal tracial state.
We sum the trace on the diagonal, use the trace of the range projection for rank, and put \(\|E\|_2^2=\operatorname{tr}(E^*E)\).
All matrices of operators in the statement are bounded.
The result holds simultaneously for all choices of the algebra and unitaries.

Fix a positive integer \(h\) independent of \(n\).
The following rules describe the allowed **positions** of a comparison matrix \(B\) of size \(n\).

* Choose \(D=2^d\ge n\) and two injections of the \(n\) indices into \(\mathbb F_2^d\), one for the inputs and one for the outputs.
* Take \(h\) lists of layers, allowing empty lists.
  In layer \(j\) of list \(\alpha\), specify \(m_{\alpha j}\ge1\) affine maps of \(\mathbb F_2^d\) to itself, possibly singular.
  Starting from each input, follow each list, choosing one of the indicated maps at each step and applying it to the current address.
  Choices can be made separately for every initial input, even if intermediate addresses coincide.
  An empty list leaves the address unchanged.
* The entry at row \(i\), column \(x\) may be nonzero only if some list sends the address of input \(x\) to the address of output \(i\).
  The entries at allowed positions are arbitrary.

Use the size
\[
                       K=D\sum_{\alpha,j}\max(d,m_{\alpha j}) .
\]
For fixed \(\delta,\gamma\ge0\) with
\[
                       \gamma+3(2h+7)\delta<1,                         \tag{1}
\]
the probability of **any** realization
\[
           A-B=R+E,\qquad
           \operatorname{rk}R+\|E\|_2^2\le\delta n,\qquad
           K\le\gamma L_n                                             \tag{2}
\]
is at most
\[
                   n^{-(1-\gamma-3(2h+7)\delta-o(1))n}.                \tag{3}
\]
For (2) when all the lists are empty the two injections can still be arbitrary.
In (3) the \(o(1)\) depends only on \(h,\gamma,\delta\).

For example take \(h=5\), \(\gamma=1/2\), \(\delta=1/200\).
There are nonnegative integral matrices with every row and column sum three which, even up to both errors in (2), require \(K>L_n/2\).
They can be chosen by a terminating finite search for all sufficiently large \(n\).
In particular for the direct representation of these positions by the five products in [C616 (2)](Yin_C_A0616_v1.md#statement), even with common input and output relabelings as above, the factor \(4DMJ\) prescribed there is at least a constant times \(L_n\).
Conversely the direct representation by the grouped switches there, with identity padding followed by restriction to the original coordinates, attains \(O(L_n)\) for these matrices.

The lower bound concerns the size charged for the layers.
Neither the size of an arbitrary regular expression nor an implementation giving only inequalities on the singular counts has been bounded below.
In particular the test matrices with their original scalar entries have no negative omitted-zero logarithmic determinant.

## Argument

### Missing positions and an operator estimate

Fix an allowed set of positions.
There are at most \(h\) per column.
For one of the three target permutations \(\pi\), let \(T\) consist of inputs \(x\) for which \((\pi(x),x)\) is missing.
On \(T\) draw an arrow \(x\to y\) for distinct inputs if \((\pi(y),x)\) is either an allowed position or one of the positions of the three permutations.
Each vertex has at most \(h+3\) outgoing arrows, since \(\pi\) is injective.
In every nonempty induced subgraph the undirected graph obtained by ignoring orientations has average degree at most \(2(h+3)\).
Repeatedly choosing a vertex of at most this degree and deleting it and all its neighbors gives an independent set \(T'\) of size at least \(|T|/(2h+7)\).

Compress \(A-B=R+E\) to the columns \(x\in T'\) and the rows \(\pi(x)\) in the corresponding order.
By construction the left side becomes a diagonal \(Z\) with each entry a positive integer times a unitary.
Thus \(Z^*Z\ge I\).
Write \(R',E'\) for the corresponding compressions.
We have \(\operatorname{rk}R'\le\operatorname{rk}R\) and \(\|E'\|_2\le\|E\|_2\).
For the first inequality, restriction on the right can only shrink the range, and restriction on the left can only shrink the initial support.
The two support traces agree by [polar decomposition](../literature/pdf/AP18.pdf#page=39), applied in a matrix algebra with rectangular operators placed in an off-diagonal corner.
The second inequality follows by summing the squares of the entry norms.

For the projection \(P\) onto the kernel of \(R'\) we obtain
\[
             |T'|-\operatorname{rk}R'=\operatorname{tr}P
                \le\|ZP\|_2^2=\|E'P\|_2^2\le\|E\|_2^2 .
\]
It follows from (2) that at most \((2h+7)\delta n\) positions of \(\pi\) are missing.
Adding this for all three target permutations, with multiplicity at coincidences, gives at most
\[
                              \eta n,\qquad \eta=3(2h+7)\delta          \tag{4}
\]
missing choices out of \(3n\).
For a fixed allowed set the number of ordered triples meeting (4) is at most
\[
                              2^{3n} h^{3n} n^{\eta n} .               \tag{5}
\]
Indeed mark the exceptions with a subset of the \(3n\) positions, use any of the at most \(h\) allowed destinations elsewhere, and allow arbitrary destinations at the exceptions.
Requiring permutations can only reduce the count.

### Counting the allowed sets

Enlarge each allowed set to all the destinations specified by its lists and choices, keeping the condition of at most \(h\) per column.
When every list is empty, the enlarged set is a partial matching, of which there are at most \((n+1)^n\) by choosing an output or no output per column.
This deals with the unbounded choice of \(D\) in that case.

Otherwise \(Dd\le K\le\gamma L_n\), so
\[
                  d_0\le d\le d_0+O(\log d_0),\qquad
                  \sum_{\alpha,j}m_{\alpha j}\le\gamma L_n/D
                                                   =O(d_0^2).
\]
For \(\gamma=0\) there is no such case.
The parameters \(d\), list lengths and list sizes can be specified in \(O_h(d_0^2\log d_0)\) bits, since the total number of layers is bounded by the sum of the sizes.
An affine map takes at most \(d^2+d\) bits, so all maps together take \(O(d_0^4)\) bits.
The two injections take at most \(2nd=(2+o(1))n d_0\) bits.
These bounds allow repeated maps and unused addresses.

For fixed such data, the number of choices of paths is at most \(\prod_{\alpha,j} m_{\alpha j}^n\).
Its base-two logarithm satisfies, for large \(n\),
\[
 \begin{split}
         n\sum_{\alpha,j}\log_2 m_{\alpha j}
          &\le n\,\frac{\log_2 d}{d}\sum_{\alpha,j}\max(d,m_{\alpha j})\\
          &\le K\,\frac{\log_2 d_0}{d_0}\le\gamma n d_0 .
 \end{split}
\]
Here \((\log_2 t)/t\) decreases for \(t\ge3\), and \(n\le D\).
Altogether the enlarged position sets have count at most \(n^{(2+\gamma+o(1))n}\).
The bounds do not count operator entries.

Multiply by (5) and divide by \((n!)^3\).
Since \(\sum_{j=1}^n\log j\ge\int_1^n\log u\,du\), this gives (3).
In particular some ordered triple fails (4) for every enlarged set with the asserted size bound.
For the example one can test that combinatorial condition by finite enumeration.
To avoid a real-number comparison at equality, enumerate with the larger rational upper bound
\[
            \frac{3n\lceil\log_2 n\rceil^2}
                   {5\lfloor\log_2\lfloor\log_2 n\rfloor\rfloor}
\]
on \(K\).
Its ratio to \(L_n\) tends to \(3/5\), and (1) still holds with \(h=5,\delta=1/200\) and, for example, \(\gamma=2/3\).
A partial matching in the empty case can be included directly, since every partial matching is obtained by the two injections in a sufficiently large common set.
The found triple then fails (4) at the smaller bound.

### Scope of the lower bound

For the common width \(m\) and depth \(t\) of C616, \(K=5Dt\max(d,m)\).
The factors there satisfy \(M\ge2\max(d,m,t)\) and \(J\ge t\), so
\[
                               4DMJ\ge(8/5)K .
\]
In the opposite direction the [grouped switches of C616](Yin_C_A0616_v1.md#grouping-binary-switches) for the original matrices use translations, which are affine, and the five lists with the stated order for \(4DMJ\).
Zeros on unused positions of a weighted product are permitted.
For the scalar integral test matrices the product of the nonzero squared singular values is a positive integer, given up to sign by the first nonzero coefficient at zero of the characteristic polynomial of \(A^*A\).
This explains why the counting argument alone gives no example of logarithmic divergence.

## Current assessment

[Selected decision](#decision-reviewed-three-permutations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T14:23 |
| status | open |
| reason | Missing positions give a diagonal compression even with arbitrary operator entries. The resulting probability bound and its application to the sizes in C616 await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers in (1)–(3), the finite search, the matching upper order and the limits on the layer model. |
| argument | [Argument](#argument) | Whole proof including (4)–(5), compression with two errors, the two arbitrary injections, bit counts, empty lists and search. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=39) | Author draft, pp. 33–34, Proposition 2.2.4 and the preceding support conventions for polar decomposition, also [checked for C613](../audits/reviews/Yin_R_A0563_v1.md#finding). |
| dependency | [C616](Yin_C_A0616_v1.md#grouping-binary-switches) | Grouped permutations with five lists and the trace factor in (1) there, used for the matching upper order. |
| support | [C570](Yin_C_A0570_v1.md#counting-lists-and-permutations) | Earlier counting question for individual tables with uniformly approximable systems. |

### Decision reviewed-three-permutations

| Field | Value |
| --- | --- |
| date | 2026-12-14T14:31 |
| status | proved |
| reason | An independent set of missing positions gives a diagonal compression with singular values at least one. Both errors restrict its size. Counting the shared injections and all destination choices gives the stated exponent and the matching order for direct representations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers in (1)–(3), the finite search, the matching upper order and the limits on the layer model. |
| argument | [Argument](#argument) | Whole proof including (4)–(5), compression with two errors, the two arbitrary injections, bit counts, empty lists and search. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=39) | Author draft, pp. 33–34, Proposition 2.2.4 and the preceding support conventions for polar decomposition, also [checked for C613](../audits/reviews/Yin_R_A0563_v1.md#finding). |
| dependency | [C616](Yin_C_A0616_v1.md#grouping-binary-switches) | Grouped permutations with five lists and the trace factor in (1) there, used for the matching upper order. |
| support | [C570](Yin_C_A0570_v1.md#counting-lists-and-permutations) | Earlier counting question for individual tables with uniformly approximable systems. |
| review | [Independent finding R567](../audits/reviews/Yin_R_A0567_v1.md#finding) | Entire proof of (1)–(5), including operator entries, a single path per list and input, the search cutoff, the layer comparison and its limits. |
