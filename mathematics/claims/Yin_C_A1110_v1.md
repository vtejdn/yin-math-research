---
author: Yin
---
# Deterministic signed recovery with a short circuit for the incidence matrix

A delegated researcher developed this project deduction for Yin on 21 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The signed expansions in [C785](Yin_C_A0785_v1.md#statement) give few storage labels and preserve the girth of the two incidence graphs.
In [C787](Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) the integer matrix between the two sets of translations is free in the translation count.
For an addition circuit it matters how the nonzero entries are arranged.
We choose the recovery labels by lines in a three-dimensional space so that the middle matrix decomposes into small matrices of cyclic convolutions.

## Statement

Write \([r]=\{1,\ldots,r\}\).
Let \(d\) be a sufficiently large integer and put
\[
 u=2^{15},\qquad K=2^d,\qquad D=2^{(u-1)d},\qquad
 m=K^5,\qquad M=m^3=u^d.
\]
Let \(W\ge 1\) be an integer and set
\[
 q=WD,\qquad n=3Mq^2+1,\qquad T=(Mn^2)^2.
\]
In each of \(T\) copies \(c\) take two finite simple bipartite graphs of girth at least eight.
Their common vertex class consists of lines \(\xi\), and their other vertex classes consist of separate left and right main vertices.
Different copies have disjoint vertices.
Each side of each copy has a list of \(q\) positions indexed by \([W]\times[D]\), separate from the graph vertices.

Fix any subset \(\Theta\subseteq [W]\times[D]\times[D]\) and a sign \(\sigma_{wab}\) for each of its triples.
In each copy assign each \((w,a,b)\in\Theta\) to one line, where it matches left position \((w,a)\) with right position \((w,b)\).
The assignments may vary between copies, with the sole condition that on each line all assigned pairs form a partial matching.
Write \(\xi(c,w,a,b)\) for the assigned line.
The same subset and signs are used throughout.

There is a construction with the following properties.

* Introduce at most \(O(TWD^2K^{-3})\) auxiliary vertices per side.
  Each such vertex serves a single position across copies and carries a sum of coordinate vectors at that position in a subset of the copies.
  Write the sums as columns \(X_\mu\) on the left and \(Y_\lambda\) on the right, with coordinate sets of size \(Tq\) on each side.
* For every assigned pair in copy \(c\) one has \(K^2\) auxiliary pairs \((\mu_{ij},\lambda_{ij})\), indexed by \(i,j\in\{0,1\}^d\), with signs \(\epsilon_i,\epsilon'_j\in\{-1,1\}\) satisfying
  \[
       e_{c,w,a}e_{c,w,b}^{\mathsf T}
       =\sum_{i,j}\epsilon_i\epsilon'_j
                    X_{\mu_{ij}}Y_{\lambda_{ij}}^{\mathsf T}.       \tag{1}
  \]
  The left and right labels serve \((w,a)\) and \((w,b)\), respectively.
  The auxiliary pairs on any one line together form a matching.
  No auxiliary pair is used twice over all lines and copies.
  Joining each line to its auxiliary vertices preserves simplicity and girth at least eight on both sides.
* Form the integer matrix \(A\) between the two sets of auxiliary vertices, placing \(\sigma_{wab}\epsilon_i\epsilon'_j\) in each used entry \((\mu_{ij},\lambda_{ij})\) and zeros elsewhere.
  For any group and any group elements \(g_\mu,h_\lambda\) attached to the vertices one can compute
  \[
             X\operatorname{diag}(g_\mu^{-1})\, A\,
                         \operatorname{diag}(h_\lambda)Y^{\mathsf T}.       \tag{2}
  \]
  Here a circuit for a matrix computes its left action on a variable column.
  If \(g_\mu^{-1}h_\lambda=z_\xi\) for each auxiliary pair on \(\xi\), (2) equals
  \[
     \sum_{c,\,(w,a,b)\in\Theta}
       \sigma_{wab}z_{\xi(c,w,a,b)}e_{c,w,a}e_{c,w,b}^{\mathsf T}.          \tag{3}
  \]

More precisely, suppose \(W,D\) are polynomially bounded in a large integer \(P\).
For each fixed rational \(\nu>0\) the [signed addition circuits of C482](Yin_C_A0482_v1.md#statement) compute (2) up to one common positive integer factor, with
\[
                     O(TWD^2 K^{-1.7} P^\nu)                       \tag{4}
\]
gates per independent instance of (2).
The bound is for simultaneous computation on \(J\) independent input columns, divided by \(J\), where \(J\) is a suitable polynomially bounded power of two or any multiple thereof.
The group elements may vary between instances in the same group.
The factor is polynomially bounded in \(P\) and all its prime factors are bounded independently of \(P\).
Both this factor and the batch size can be chosen independently of \(\Theta\), the signs and the assignments for the given dimensions.
The construction is effective.
The bound counts both translations, the integer matrix and both changes between positions and auxiliary labels.
Any maps before or after (2) used to supply input coordinates or combine output coordinates are separate.

## Argument

### Recoveries at one block

Within a block of \(M\) sources label the sources by \(s\in[M]\).
Identify this set by fixed bijections both with \([u]^d\), writing the tuple as \(a(s)\), and with the cube \([m]^3\), writing the point as \(z(s)\).
Identify \([D]\) with the set of tuples of \(d\) even-cardinality subsets of \([u]\).
Denote the tuple for \(\ell\) by \(E(\ell)\).
For \(i\in\{0,1\}^d\), form \(\alpha_i(s,\ell)\) from \(E(\ell)\) by toggling the membership of \(a(s)_h\) in coordinate \(h\) whenever \(i_h=1\).
For a box \(\alpha=(\alpha_1,\ldots,\alpha_d)\) write
\[
                   X_\alpha=\sum_{a(s)\in\prod_h\alpha_h}x_s
\]
for the corresponding sum of source symbols.
For every \(s,\ell\),
\[
       x_s=\sum_i\epsilon_i X_{\alpha_i(s,\ell)},\qquad
       \epsilon_i=\prod_h
       (2\mathbf 1_{\{a(s)_h\in(\alpha_i(s,\ell))_h\}}-1).         \tag{5}
\]
The two alternatives in each coordinate contribute the indicator of the subset containing \(a(s)_h\) minus the indicator of the other subset.
Their difference is the indicator of that one entry, proving (5) by multiplication over the coordinates.
For fixed \(i,s\) the map \(\ell\mapsto\alpha_i(s,\ell)\) is a bijection onto all \(D\) boxes whose coordinate parities are \(i\).
This permits a fixed label and one source to determine the recovery index.

Use a prime \(p\in(m,16m]\) by [C608](Yin_C_A0608_v1.md#primes-and-the-two-targets), applied with \(N=16m\).
For each ordered pair \((i,j)\) of bit strings of length \(d\) choose a distinct \(h_{ij}\in[K^2]\).
The color \(C_{ij}(s)\) is the affine line in \(\mathbb F_p^3\) through \(z(s)\) parallel to
\[
                           (1,h_{ij},h_{ij}^2).
\]
There are \(p^2=O(m^2)\) colors for each type \((i,j)\), each with at most \(m\) sources by the first coordinate.
Retain only colors containing at least one source.
Use as the \(K^2\) labels of the left recovery \((s,\ell)\)
\[
                     (i,j,C_{ij}(s),\alpha_i(s,\ell)).             \tag{6}
\]
Each label carries the sum for its box.
On the right use \((i,j,C_{ij}(s),\alpha_j(s,\ell))\) and the corresponding right source sums.
Each side therefore uses \(O(K^2m^2D)\) labels per block.

As in [C785](Yin_C_A0785_v1.md#statement), join a vertex for each recovery to its source and all its labels.
This graph has girth at least eight on each side.
Indeed distinct recoveries at one source share only the source by the box bijection.
Different sources can share a label of at most one type, since two distinct points determine a direction.
Each recovery has only one label of any given type, excluding four-cycles.
In a six-cycle the three recovery vertices must have three distinct pairwise intersections.
If two recoveries have one source and the third has another, both intersections with the third would use its unique label of the type joining those sources.
If all sources agree, the intersections are all the source.
For three distinct sources, two equal direction types would force all three types equal and all three intersections to be the same label.
Three distinct directions are linearly independent by the Vandermonde determinant, whereas the three nonzero displacements around the triangle sum to zero.
This excludes six-cycles.

### Blocks and the two incidence graphs

Use the [copy partition of C785](Yin_C_A0785_v1.md#grouping-positions-across-copies), with its two parameters set to \(M,q\).
Write
\[
  \Gamma=(\mathbb Z/n\mathbb Z)^2,\qquad
  c=((s,U),(t,V))\in([M]\times\Gamma)^2,\qquad f(r)=(r,r^2)\in\Gamma .
\]
Number the positions on the two sides by any fixed bijections \(r(w,a),r'(w,b)\) with \([q]\).
At the indicated positions abbreviate these two numbers to \(r,r'\).
In copy \(c\) the left block is
\[
                  (r,U-sf(r),t,V)
\]
and its source index is \(s\).
The right block is
\[
                  (r',s,U,V-tf(r'))
\]
and its source index is \(t\).
Each block contains one source for each value of its source index.
The copy and block incidence graphs have girth at least eight, and a left block and a right block have at most one copy in common by the cited construction.

Use separate labels in the \(Tq/M\) blocks on each side.
The total count on each side is
\[
 O\big((Tq/M)K^2m^2D\big)=O(TWD^2K^{-3}).
\]
For \((w,a,b)\) in a copy use left recovery index \(\ell=b\) and right recovery index \(\ell=a\).
In particular, different occurrences of one position in a copy have distinct recovery indices.
Pair the left and right labels of the same type \((i,j)\).
Then (1) follows from (5) with the source symbols taken to be the indicated coordinate vectors.
The signs can depend on the two source indices and the recoveries.

We use the [incidence argument of C785](Yin_C_A0785_v1.md#expansion-and-the-two-incidence-graphs).
In a copy a block serves a single position, hence uses at most one recovery on any line by the partial matching hypothesis.
Distinct lines in one copy have disjoint auxiliary labels because their common blocks use different recoveries of the same source.
Thus each line gives a matching, and a repeated auxiliary pair anywhere is impossible since its blocks determine the copy.
Lines in distinct copies can intersect only in a single common block, by the absence of four-cycles between copies and blocks.
Two intersections there would give a four-cycle in the recovery graph.
For three lines in two copies the two intersections with the lone line must use this same block.
The other two recoveries in the block already share their source, so distinct intersections with the lone line would give a six-cycle in the recovery graph.
For three lines in three copies all three pairwise intersections must use a single block if they exist, by the absence of four- and six-cycles between copies and blocks.
Three distinct intersections again violate the girth of the recovery graph.
Within one copy every intersection of distinct lines is at a main vertex, where the original girth condition applies.
This proves all the graph assertions.
Equation (3) follows by multiplying (1) by the common signed group element for each assigned pair and summing.

### Circuits on the four cyclic coordinates

To compute all box sums of one block, apply in each successive coordinate the \(2^u\)-by-\(u\) matrix of subset membership, sending the \(u\) inputs to all their subset sums.
The total cost per block is \(O_u((2^u)^d)=O_u(KD)\) because the lengths of the intermediate arrays increase by the fixed ratio \(2^u/u>1\).
The labels select these values with repetitions.
For the transpose, first add the inputs for each common box, then use the transposed membership matrices in reverse order with the same geometric cost bound.
This accounts for \(Y^{\mathsf T}\) and \(X\) in (2) within \(O(TWD^2K^{-3})\) gates.
The two sets of group translations also fit this bound.

It remains to compute \(A\).
Fix \(w,i,j\), left and right colors \(C,C'\) of this type and boxes \(\alpha,\beta\) of parities \(i,j\), respectively.
Let \(s\) run over the sources of color \(C\) and \(t\) over those of \(C'\).
For each \(s,t\) define \(b_s,a_t\) by
\[
            \alpha_i(s,b_s)=\alpha,\qquad \alpha_j(t,a_t)=\beta .
\]
They exist uniquely by the box bijections.
Use the position numbers
\[
             r_t=r(w,a_t),\qquad r'_s=r'(w,b_s).
\]
For the fixed data the right labels form input arrays indexed by \(s\) with block
\((r'_s,s,U,V-tf(r'_s))\), while the left labels form output arrays indexed by \(t\) with block
\((r_t,U-sf(r_t),t,V)\).
Here the two free coordinates of each block range over \(\Gamma^2\).
In particular, on input we know \(s,b_s,\beta\) and thus recover \(\alpha=\alpha_i(s,b_s)\) as well as the left color \(C_{ij}(s)\), without knowing \(t\).
On output we know \(t,a_t,\alpha\) and recover \(\beta=\alpha_j(t,a_t)\) as well as the right color \(C_{ij}(t)\), without knowing \(s\).
Thus the arrays for different fixed data partition both sets of labels, allowing unused labels or zero arrays.

For each \(t,s\), the difference between the output and input coordinate pairs is
\[
                          (-sf(r_t),\,tf(r'_s))\in\Gamma^2.         \tag{7}
\]
As \(U,V\) vary, the input pair ranges bijectively over \(\Gamma^2\).
The coefficient for this shift is zero if \((w,a_t,b_s)\notin\Theta\).
Otherwise it is \(\sigma_{w a_t b_s}\epsilon_i\epsilon'_j\) with signs from (5), independent of \(U,V\).
The assignments to physical lines do not enter these coefficients.
Thus each block of \(A\) is a matrix of cyclic convolutions on four coordinates, padded to \(m\times m\), with at most one nonzero entry in each kernel.
The [matrix convolution estimate (3a) of C1107](Yin_C_A1107_v1.md#statement) applies with volume \(n^4\) and bounded bit size.
Use the same padding, formulas and recursion depths for all blocks, giving common scaling and batching by the [construction of C1107](Yin_C_A1107_v1.md#fixed-rational-formulas-and-integer-additions).
This works on translated inputs as well because signed integer additions act on arbitrary group-ring elements.

There are \(O(WK^2m^4D^2)\) choices of the fixed data.
The cost per instance for all blocks is
\[
       O\big(WK^2m^4D^2 n^4 m^{1.26}P^\nu\big)
       =O\big(TWD^2 K^2 m^{-0.74}P^\nu\big),
\]
which is (4) since \(m=K^5\).
All dimensions are polynomially bounded under the hypotheses.
The auxiliary prime can be found by trial division and all label and block assignments are explicit.
The scaling enters only in the action of \(A\), so the entire output has the common factor asserted in the statement.

## Current assessment

[Selected decision](#decision-reviewed-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:48 |
| status | open |
| reason | The deterministic incidence argument and the separation into cyclic convolutions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All prescribed triples, copy and line conditions, signed expansion, graph requirements and effective circuit bounds. |
| argument | [Argument](#argument) | Colors and box recovery, block partitions, incidence verification, reindexing, shifts and costs. |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Supply of primes in the interval used for directions and colors. |
| dependency | [C785](Yin_C_A0785_v1.md#decision-reviewed-signed-recovery) | Copy partition with parameters M and q, and transfer from recovery girth to the two graphs of lines. |
| dependency | [C1107](Yin_C_A1107_v1.md#statement) | Matrix convolution estimate (3a) for four cyclic axes, common multiplier and simultaneous batch size. |
| support | [C482](Yin_C_A0482_v1.md#statement) | Circuit convention for signed additions and group translations. |
| support | [C787](Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) | Occurrence of the middle integer matrix between label translations in the earlier construction. |

### Decision reviewed-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:04 |
| status | proved |
| reason | Coloring the recovery labels by affine lines preserves the required incidences. The repeated integer maps reduce to cyclic convolutions of the stated size. Independent inspection confirms the signs, partitions and power saving. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All prescribed triples, copy and line conditions, signed expansion, graph requirements and effective circuit bounds. |
| argument | [Argument](#argument) | Colors and box recovery, block partitions, incidence verification, reindexing, shifts and costs. |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Supply of primes in the interval used for directions and colors. |
| dependency | [C785](Yin_C_A0785_v1.md#decision-reviewed-signed-recovery) | Copy partition with parameters M and q, and transfer from recovery girth to the two graphs of lines. |
| dependency | [C1107](Yin_C_A1107_v1.md#statement) | Matrix convolution estimate (3a) for four cyclic axes, common multiplier and simultaneous batch size. |
| support | [C482](Yin_C_A0482_v1.md#statement) | Circuit convention for signed additions and group translations. |
| support | [C787](Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) | Occurrence of the middle integer matrix between label translations in the earlier construction. |
| review | [R1064](../audits/reviews/Yin_R_A1064_v1.md#finding) | The complete construction, geometric incidence conditions, ordered group products and integer cost, including the use of C1107. |
