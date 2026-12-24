---
author: Yin
---

# Only two and three occur in the ratios of matching sums between two rays

For a signed bipartite graph with two ends, compare the ordinary determinants from the two complementary choices of endpoints to retain.
At norm strictly below \(3/\sqrt2\) the ratio in absolute value has no prime factors except two and three.
In a block with at least three vertices and no cut vertex the only nonzero ratios are two and three themselves.
All products with positive or negative integer exponents occur on graphs with cuts.

I obtained the calculation on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [the two vertices per layer of C1778](Yin_C_A1778_v1.md#statement).

## Statement

Let \(K\) be a finite simple bipartite graph with edge signs, and \(u,v\) two distinct vertices.
Attach a ray to each of them, disjoint elsewhere, and require the norm of the resulting symmetric signed adjacency to be strictly below \(\lambda=3s\), where \(s=2^{-1/2}\).
For a finite induced graph use the absolute determinant of its matrix from columns to rows, taking zero for a nonsquare matrix and one for the empty matrix.

Use two states, keeping \(u\) in the first and deleting it in the second.
If \(u,v\) are on opposite sides, keep both in the first and neither in the second.
If they are on the same side, keep just \(u\) in the first and just \(v\) in the second.
All other vertices are always kept.
Let \(d_+,d_-\) be the two absolute determinants and assume \(d_+d_->0\).

Then
\[
                        d_+/d_-=2^p3^q,\qquad p,q\in\mathbb Z.     \tag{1}
\]
If \(K\) is connected with at least three vertices and no cut vertex then the terminals are opposite and \((d_+,d_-)\) is \((2,1)\) or \((3,1)\).
Both occur.
Conversely all ratios in (1) occur with coprime \(d_+,d_-\), for either choice of terminal sides.
They can be obtained with \(O(1+|p|+|q|)\) vertices and with the norm bounded by \(\lambda-\epsilon\) for an absolute \(\epsilon>0\).

## Argument

### A single block

Suppose first the graph is connected with at least three vertices and no cut vertex.
For distance one the [negative square of C1778](Yin_C_A1778_v1.md#statement) gives \((2,1)\).
Otherwise use its two vertices in each intermediate layer, with layer indices \(0,\ldots,m\) starting at \(u\).
If \(m\) is even then the whole graph has equal side sizes, so deleting just one terminal does not give a square matrix.
Thus \(m\) is odd, at least three.
Use \(u\) on the row side.

Write \(C_i\) for the signed matrix going from the two vertices at distance \(i\) to those at distance \(i+1\), \(1\le i\le m-2\).
None has a zero row or column.
Write \(e\) for the column of signs from \(u\) into the first layer and \(w\) for the column from \(v\) into layer \(m-1\).
Then
\[
 \begin{split}
 d_-&=\prod_{i\ {\rm odd}}|\det C_i|,\\
 d_+/d_-&=\left|e^{\mathsf T} C_1^{-1}C_2^{\mathsf T}
                    C_3^{-1}\cdots C_{m-2}^{-1}w\right| .          \tag{2}
 \end{split}
\]
In the second line the factors in increasing order are the inverses at odd indices and transposes at even indices.
Indeed deleting the terminals leaves a block upper bidiagonal matrix with the odd matrices on the diagonal.
Solving successively from the last even layer for the odd variables gives the second line, taking absolute value to remove the overall sign.

### Positivity from the two rays

Eliminate the open rays in \((\lambda I-A)/s\), where \(A\) is the enlarged adjacency.
An open ray has adjacency norm at most two and first diagonal resolvent at \(\lambda\) equal to \(s\) by geometric continuation.
Thus the two terminal diagonals are two, all other diagonals three and edge weights have magnitude \(\sqrt2\).
The remaining matrix is positive definite.
Eliminating \(u\) and then each successive layer gives
\[
 F_1=3I-ee^{\mathsf T},\qquad
 F_{i+1}=3I-2C_i F_i^{-1}C_i^{\mathsf T}>0,\qquad
                      w^{\mathsf T}F_{m-1}^{-1}w<1 .               \tag{3}
\]
The last test is at \(v\).
All tests are also sufficient for strict norm since there are finitely many layers, the ray inverses are bounded and the spectrum is symmetric by bipartiteness.

Put \(a=(1,1)^{\mathsf T}, b=(1,-1)^{\mathsf T}\), and switch signs to have \(e=a\).
Initially \(F_1\) has eigenvalues \(1,3\) along \(a,b\), respectively.
As long as the eigenvalues have the form \(1,h\) along \(a,b\), \(2<h\le3\), a signed permutation step can be made the identity by relabeling and switching at its output.
It preserves the form with \(h\) replaced by \(3-2/h\).
In particular after a permutation \(h\le7/3\).

Any row using both entries must be \(\pm b^{\mathsf T}\), since \(a^{\mathsf T}F_i^{-1}a=2\) would make the next diagonal negative.
Two double rows require \(3-8/h>0\), possible only at the very first step, where singular \(C_1\) is excluded by (2).
Thus apart from permutations we are left with one double and one single row.
By switching and permuting outputs their matrix is
\[
           K_0=\begin{pmatrix}1&0\\1&-1\end{pmatrix}
                    \quad\text{or}\quad K_0 J,\qquad
           J=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
In either case (3) gives
\[
             F_{i+1}=D(h)=
               \begin{pmatrix}2-1/h&-2/h\\-2/h&3-4/h\end{pmatrix}.
\]
For \(h=3\) this restores the form with eigenvalues \(1,7/3\).
For \(h\le7/3\) the step must be the last, as we now verify.

### Why there can be no further layer

Since \(D(h)\le D(7/3)\) in operator order, any permitted continuation would still be permitted from \(D(7/3)\).
This follows inductively from (3) by order reversal under inversion.
At the latter matrix the inverse is
\[
                    \begin{pmatrix}1&2/3\\2/3&11/9\end{pmatrix}.
\]
On the two coordinate vectors and \(b,a\) the values of its quadratic form are respectively \(1,11/9,8/9,32/9\).
A row in the continuation requires value below \(3/2\), excluding \(a\) and its negative.
Two identical rows up to sign would require a value below \(3/4\).
The two coordinate rows give diagonal entries \(1,5/9\) and off-diagonal modulus \(4/3\) in the next matrix.
The second coordinate and \(b\) give diagonals \(5/9,11/9\) and off-diagonal modulus \(10/9\).
Both violate positivity.
Only the first coordinate and \(b\) remain, giving after switches
\[
          E=\begin{pmatrix}1&-2/3\\-2/3&11/9\end{pmatrix},
          \qquad E^{-1}=\tfrac17\begin{pmatrix}11&6\\6&9\end{pmatrix}.
\]
Here the final test in (3) fails since the lesser value on \(a,b\) is \(8/7\).
The only eligible rows are the second coordinate and \(b\) up to signs, again with no repetitions.
Together they would give diagonals \(3/7,5/7\) and off-diagonal modulus \(6/7\), impossible.
This proves the last-step assertion.

### The two determinants

Thus the only possible nonpermutation matrices are at indices \(1\) and \(m-2\), both odd.
All \(C_i\) are unimodular.
The terminal \(w\) must be \(\pm b\), since for the form with eigenvalues \(1,h\) the vector \(a\) fails the last test in (3), and for \(D(h)\) with \(h\le7/3\) it already fails for \(D(7/3)\).
If there is no nonpermutation step the ratio in (2) vanishes.
With just one such step it is three, since \(K_0^{-1}=K_0\), \(Ja=a\) and \(a^{\mathsf T}K_0=(2,-1)\).
With two such steps take the scalar product of \((2,-1)\) with \(K_0 b=(1,2)^{\mathsf T}\) or its interchange.
The possible absolute values are zero and three.
This proves \((d_+,d_-)=(3,1)\) under the nonvanishing hypothesis.

For existence take \(m=3\), \(e=a,C_1=K_0,w=b\).
The two layers have all required incidences, and the graph consists of a cycle through both terminals and both pairs of intermediate vertices, with one extra edge.
The last test is \(6/7<1\).
For the negative square with adjacent terminals, switch to the matrix \(H\) of [C1774 v2](Yin_C_A1774_v2.md#statement) with the first row and first column the terminals.
In the scaled test of (3) the diagonal on each side is \(\operatorname{diag}(2,3)\).
Eliminating the column side leaves
\[
                  \tfrac13\begin{pmatrix}1&-1\\-1&4\end{pmatrix}>0 .
\]
This verifies strict norm in both cases.

### Removing a cut vertex

We prove (1) by induction on size.
A graph on two vertices satisfying the determinant hypotheses is a single edge with ratio one.
For any size, the two terminals must be in the same component, since changing just one vertex of a component changes its row minus column count.
Other components give common factors and may be discarded, retaining the two rays.
In the connected case suppose \(c\) is a cut vertex.

If some component \(Y\) after deleting \(c\) contains no terminal, whether \(c\) must be matched into \(Y\) is forced by the side counts of \(Y\), independently of the state.
Indeed all vertices of \(Y\) must be covered, and the only possible external matching partner is \(c\).
If \(Y\) is balanced its determinant factors out and we delete \(Y\).
Otherwise \(c\) is used there in both states and so is not a terminal.
The determinant on \(Y\cup\{c\}\) factors out and we delete this entire set.
These factorizations follow from the signed matching expansion after grouping rows and columns, since all matchings use only edges within the two separate sets.
The factors are nonzero and the remaining enlarged graph is an induced subgraph, giving the induction step.

Otherwise there are exactly two components after deleting \(c\), each with one terminal.
Adjoin \(c\) to each, using terminal pairs \(u,c\) and \(c,v\).
The norm condition holds for each pair with its own rays.
For instance from \(c\) continue by a shortest path to \(v\) in the discarded part followed by the old ray at \(v\).
This gives an induced subgraph with the required signs up to switching along the ray.
In each state the side counts force which piece uses \(c\).
The choice reverses between states because the status of \(u\) reverses.
Thus both determinants factor, up to sign before taking absolute values, into the corresponding determinants for the two pieces.
Within each piece the two complementary choices are exactly its prescribed states by balance.
Both ratios satisfy (1) by induction and multiplication or division preserves (1).

### Realizing all powers at bounded cost per factor

Use the two blocks just constructed in any sequence, taking \(|p|\) squares and \(|q|\) six-vertex graphs.
Join successive blocks by paths from the right terminal of one to the left terminal of the next.
Use paths of sufficiently large fixed lengths, allowing two consecutive lengths for the parity choice.
Permit also one extra edge at either end, moving that terminal outwards.
This only extends the same ray in the norm test.

Once the left end of a block is kept or deleted in its own determinant, its right end must have the same status, since the two sides are opposite and the block is balanced.
Across a joining path of odd length the next block has the same status, and across an even length it has the opposite status.
Indeed the internal vertices must be covered and a path with prescribed endpoint use has either one matching or none.
If the preceding block uses its right end, an odd length needs neither end for the path and an even length needs just the far end.
If the preceding block omits its right end the path must use that end and the choices reverse.
The extra left edge reverses the initial status and the extra right edge chooses the side of the final terminal without changing the block factors.
Consequently we can put each factor in its intended determinant and get coprime values.
With no blocks use a single edge or a two-edge path.

For the uniform norm, in \(\lambda I-A\) eliminate the open rays and the interiors of the joining paths.
For disconnected blocks with rays the resulting ordinary forms have a common lower bound \(\delta I\), \(\delta>0\), by the two strict tests above.
For a path of length \(l\) the change from two separate rays on the endpoint form has norm at most
\[
                            s\frac{s^l+s^{2l}}{1-s^{2l}}
\]
by the geometric interpolation in [C1775 (4)](Yin_C_A1775_v1.md#the-length-needed-for-one-connection).
The changes have disjoint endpoints, so their combined norm is below \(\delta/2\) for sufficiently large fixed lengths.
The eliminated operator is bounded below by \((\lambda-2)I\) since all its components are paths.
The coupling between it and the retained coordinates has uniformly bounded norm by the degree bound.
Thus the triangular elimination and its inverse are uniformly bounded, giving a uniform positive lower bound on \(\lambda I-A\).
Bipartiteness gives the asserted gap and the lengths give the size bound.

## Current assessment

[Selected decision](#decision-reviewed-two-primes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:57 |
| status | open |
| reason | The ratio classification, two strict examples and composition bounds await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Prime restriction on the two endpoint determinants, exact block values and realization of all ratios with uniform norm gap and linear size. |
| argument | [Argument](#argument) | Two-dimensional pivot inequalities, possible signed transitions, articulation factorizations and series constructions with a common norm bound. |
| dependency | [C1778](Yin_C_A1778_v1.md#decision-initial) | Shape of a finite connected graph with no cut vertex and two leads at strictly subcritical norm. |
| dependency | [C1775](Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Formula (4) for a finite path in the adjacency form at the threshold. |
| support | [C1774 v2](Yin_C_A1774_v2.md#decision-reviewed-four-ports) | Notation for the signed square. |

### Decision reviewed-two-primes

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:00 |
| status | proved |
| reason | I accept the layer calculation and both directions of the ratio classification. The input used conditionally by R1741 is proved in C1778 after R1740. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Prime restriction on the two endpoint determinants, exact block values and realization of all ratios with uniform norm gap and linear size. |
| argument | [Argument](#argument) | Two-dimensional pivot inequalities, possible signed transitions, articulation factorizations and series constructions with a common norm bound. |
| dependency | [C1778](Yin_C_A1778_v1.md#decision-reviewed-two-layers) | Shape of a finite connected graph with no cut vertex and two leads at strictly subcritical norm. |
| dependency | [C1775](Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Formula (4) for a finite path in the adjacency form at the threshold. |
| support | [C1774 v2](Yin_C_A1774_v2.md#decision-reviewed-four-ports) | Notation for the signed square. |
| review | [R1741](../audits/reviews/Yin_R_A1741_v1.md#finding) | Independent inspection of the entire calculation, the two examples and the uniform realization, using the C1778 statement. |
