---
author: Yin
---

# Long identical return sequences with prescribed eventual harmonic sums

Use one four-dimensional reflection throughout a graph and transport by group elements with **positive** unit coefficients.
At every starting position all returns through a positive power of the size can coincide for two walks on the same simple graph of logarithmic girth.
Nevertheless at later times the harmonic sums of one walk can have any of the limiting curves in (3) below, while the other has nonpositive limit.
Both walks can have a spectral gap at one, with no uniform gap required.
The same graph restrictions give tests for the three original questions.

I obtained the construction for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The large-girth construction adapts [C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements) to even degree and separates the edges carrying the labels by long chains.

## Statement

Use left convolution on any discrete group \(G\), the regular trace \(\mathrm t\) summed over coordinates, kernel dimension \(\nu\), and logarithmic determinant \(\mathcal P\) omitting zero.
Take a simple connected four-regular bipartite graph on \(N\) vertices per side.
Label each edge by a group element from the column end to the row end.
Let \(B\) be its labelled biadjacency.
Give the four incidences at each vertex four separate positions.
Let \(M\) send each column position to the paired row position by the assigned label.
With \(J_4\) the all-ones matrix, use
\[
  H=\bigoplus_{i=1}^N(I_4-J_4/2),\qquad
  U=\begin{pmatrix}0&M\\-M^*&0\end{pmatrix}
                          \begin{pmatrix}H&0\\0&H\end{pmatrix},\qquad
  S_n(U)=\sum_{j=1}^n\frac{\Re\mathrm t(U^j)}{j}.                     \tag{1}
\]
The minus sign in the return direction is part of the fixed rule.
In particular no variable signs are needed in \(M\).

### Restricted tests

There are absolute \(c,\alpha>0\) for which the following simultaneous restrictions are possible.

* The girth of the base is at least \(c\log N\).
* Every closed walk of length \(j\le N^\alpha\) on the base has identity group product, taking inverse labels backwards.
  Thus **each diagonal entry** of \(U^j\) in this range is the same scalar multiple of the group identity as with all labels trivial.

Under these restrictions the following hold.

1. For the entire torsion-free class, the two lower-bound properties in A0006 are respectively equivalent to
   \[
                   \sup_n S_n(U)<\infty                              \tag{2}
   \]
   for each walk without fixed vectors, and to a common finite upper bound in (2) at each \(N\) on those walks.
   For an arbitrary fixed group, or any family, the corresponding tests allow fixed vectors, subtracting \(\nu(I-U)\) in each numerator.
2. Universal complex integer rank on torsion-free groups is equivalent to integrality of \(\nu(I-U)\) on just the first group of [C2101](Yin_C_A2101_v1.md#statement).
   One can also test the universal deletion assertion this way.
   On each finitely generated torsion-free group, allowing unit phases times group labels, the integer-rank assertion is equivalent to \(\nu(I-U)\in2\mathbb Z\) for all these walks, and complete deletion to rationality of the fixed vector projections in the actual division closure of \(\mathbb CG\).
   With phases the short closed walks still have trivial group product, in fact their total phases are also one.
3. There exists such a walk with no fixed vector and \(S_n(U)\to+\infty\) on a finitely generated group.
   Under failure of A0001 this also holds on a finitely generated torsion-free group.

### Prescribing the long-time behavior

Fix the two-generator finitely presented torsion-free group \(G\) in [C1222](Yin_C_A1222_v1.md#statement), with its generating pair.
For any decreasing nonnegative \(f\in L^1(0,\infty)\), take \(\eta=10^{-10}\).
For all sufficiently large real \(L\) one can choose positive integers \(D,N\), and two walks \(U,U_0\) as in (1) on the same base with
\[
 \begin{gathered}
    L\le D\le N=L^{O(1)},\qquad N/(DL)=O_f(L^{-\eta/2}),\\
    \boxed{\quad
      \sup_{t\ge0}\left|
          \frac{S_{\lfloor\exp(t L)\rfloor}(U)}{2DL}
              -\int_0^\infty\min(t,f(s))\,ds\right|\longrightarrow0 .
            \quad}                                                  \tag{3}
 \end{gathered}
\]
For bounded step functions of compact support the error is \(O_f(L^{-\eta/2})\).
The graph and both labellings satisfy the preceding girth and short product restrictions for some positive \(c,\alpha\), allowing dependence on \(f\) here.
All labels belong to the pair, their inverses and the identity.
Changing \(o(N)\) labels suffices.
Both labelled covers on group fibers are connected and both \(I-U,I-U_0\) are boundedly invertible.
Moreover
\[
     \lim_{n\to\infty} S_n(U_0)\le0,\qquad
         \sup_{n\ge1}|S_n(U_0)|=O(N).
\]
If \(f\ne0\), for some \(\gamma>0\) the finite limit of \(S_n(U)\) is at least \(N^{1+\gamma}\) for all sufficiently large \(L\).
In particular its values through time \(N^\alpha\) agree exactly with those of the second walk.
This is a growing-size obstruction.
It does not give divergence on one torsion-free group matrix.

## Argument

### A four-regular graph with a specified inverse entry

Take \(g\ge4\) integral.
In dimension five with basis \(e_0,\ldots,e_4\) put
\[
    u_i=e_0+3e_i,\qquad v_i=-8e_0+3e_i,\qquad
          R_i=I-2u_i v_i^{\mathsf T}\quad(1\le i\le4).
\]
Since \(v_i^{\mathsf T}u_i=1\), these are integral involutions of determinant \(-1\).
All have the same reduction modulo three, negating just coordinate zero.
On the span of the independent \(u_i\), the change in their coordinates replaces \(x_i\) by
\[
                       -x_i+16\sum_{j\ne i}x_j
\]
and fixes the others.
A nonempty word with consecutive letters distinct moves the all-ones vector in these coordinates.
After the first step there is a unique maximum at the changed position, and each next step creates a strictly larger maximum at the next position with all entries still positive.

For a fixed integer \(K\ge2\) bounding the absolute row sums of the \(R_i\), use the least \(k\) with \(3^k>K^g+1\).
The preceding words through length \(g\) remain nonidentity modulo \(3^k\), by bounding each entry of the difference from the identity.
Let \(\Delta\) be the finite group generated by these reductions.
Its Cayley graph is connected, simple and four-regular with girth greater than \(g\), and is bipartite by reduction modulo three.
The kernel \(\Delta_0\) of this reduction is a three-group, since the successive kernels of reduction from \(3^{j+1}\) to \(3^j\) are subgroups of the additive matrices modulo three by writing \(I+3^j X\).
Translations preserving the sides act transitively on each side, and the coordinate permutations fixing \(e_0\) permute the directions transitively.
Thus the graph is edge transitive by side-preserving automorphisms.

Its biadjacency \(C_g\) is invertible modulo three.
Otherwise the full adjacency would have nonzero kernel over \(\mathbb F_3\).
The number of nonzero vectors in that kernel is prime to three, so the action by \(\Delta_0\) has a fixed nonzero vector, by counting orbits.
It is constant on each of the two sides, and adjacency interchanges those constants times four, impossible for a kernel vector.
Consequently \(C_g\) is invertible over the rationals.
Its side size \(l\) is at most \(3^{25k}\le\exp(A g)\) for an absolute \(A\).

The inverse entry opposite any edge equals \(1/4\), by edge transitivity and each diagonal entry of \(C_g C_g^{-1}\).
Removing one edge leaves a connected graph since some edge is on a cycle and the edges are transitive.
Its two deficient vertices have distance at least \(g-1\).
For its biadjacency \(D_g\), the rank-one inverse formula gives
\[
       \det D_g=\tfrac34\det C_g,\qquad (D_g^{-1})_{ji}=\tfrac13,
          \qquad 1\le|\det D_g|\le4^l,\quad\|D_g^{-1}\|\le4^l,      \tag{4}
\]
where the deleted edge was in row \(i\), column \(j\).
The last bounds use the integer determinant and the norm at most four.
This gives the even degree counterpart of the [cubic calculation of C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements).

### Preparing the four incidences

Start with any \(m_0\)-square matrix \(T\) listed with at most four signed terms per row and per column.
Use only these labels and, optionally, at most \(m_0\) specified further group elements.
For the phase version allow unit phases in the initial terms.
We first obtain a connected bipartite multigraph of degree four, with \(m_0\le m=O(m_0)\) vertices per side.
All operations through this step amount to adjoining identity blocks and multiplying on both sides by invertibles over \(\mathbb CG\) with norms and inverse norms bounded by absolute constants.

Use [C1483](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) through the replacement by positive paths.
Specifically add cancelling identity pairs at positions \((j,j),(j+1,j)\) with cyclic indices.
For each optional label add one cancelling pair at its own diagonal site.
Split rows of degree greater than three by replacing two terms by a new variable and imposing their sum minus that variable as a new equation.
Do the same to columns by adjunction.
The old degrees are bounded by ten, so the simultaneous rounds are bounded in number, with identity pivots up to sign and bounded row and column sums for each elementary change and its inverse.
Replace a signed occurrence by a path with two new row-column pairs for a plus and three for a minus.
Indeed solving \(y_j+y_{j+1}=0,\ y_b+a x=0\) along a chain of \(b\) pairs gives \(y_1=(-1)^b a x\) for insertion in the old row.
This uses unit pivots.
An initial unit phase can be kept with its label on a positive path.
The cancelling identity edges give a spanning connected identity subgraph, since every split joins the two pieces by identity edges ignoring signs, and each new path has its initial portion labelled by identities.
Every specified label still occurs and each original occurrence uses just one edge for its label.

For each matched pair of missing row and column incidences insert the matrix
\[
            D_*=\begin{pmatrix}
             0&0&1&2\\0&2&1&1\\1&2&0&1\\2&0&2&0
            \end{pmatrix}.
\]
It is connected, has first row and column sums three and the others four, determinant \(16\) and vanishing first principal cofactor, by expansion.
Use parallel identity edges for entries two.
Join the old row to its first column and its first row to the old column by identity edges.
The correction vanishes since \((D_*^{-1})_{11}=0\).
The number of missing incidences agrees on the two sides.
Simultaneous elimination has bounded norm and inverse norm for the factors by the fixed inverse and the degree bounds, as in [C1483](Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations).
If \(p\) blocks were used, the injective logarithm has increased by \(p\log16\), with no contribution from the preceding unit pivots.
Here and below ordinary multiplicativity on injective square matrices and the zero logarithms of shears use [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).

### The long chains

Replace **every** edge of the multigraph by \(b\ge1\) successive copies of the deleted graph (4).
Join the old row to column \(j\) in the first copy by the old label, row \(i\) of each copy to column \(j\) of the next by the identity, and row \(i\) of the last copy to the old column by the identity.
Use identity labels within the copies.
Thus
\[
                               N=m(1+4bl).
\]
The graph is simple, connected and four-regular.
A simple cycle contained in the interior of a chain lies inside one copy.
A cycle leaving a chain after entering from an endpoint must traverse the chain, so the girth is at least \(g\).
The identity subgraph remains spanning and connected by following the old identity paths and attaching the remaining chain interiors to their column endpoints.
If the optional labels generate \(G\), the graph on group fibers is connected, since based loops using one labelled edge and identity paths realize the generators or their inverses.

Any closed walk of length at most \(b\) has identity product.
Indeed between successive visits to old vertices it cannot cross a full chain.
It returns at the same end where it entered, with the corresponding label cancelled by its inverse, and a walk visiting no old vertices sees only identities.
One may start reading at any old visit since a cyclic shift only conjugates the product.
The same reasoning applies to phases.
Each step of (1) changes position at a vertex and crosses one edge.
A diagonal term of a power therefore follows such a closed walk, so at these lengths all diagonal entries agree with those of the unlabelled walk.

The matrix of the internal variables of each chain is block upper triangular with diagonal blocks \(D_g\) and connecting blocks \(e_i e_j^{\mathsf T}\).
The inverse from the last row \(i\) to the first column \(j\) has entry \((-1)^{b-1}3^{-b}\) by (4) and back substitution.
Thus the Schur complement on the old variables is \((-1/3)^b\) times the previous matrix.
The internal block has norm at most four and nonzero integer determinant, so its inverse has norm at most \(4^{bl}\).
Eliminating all chains at once uses connecting maps of norms at most four.
Absorbing the pivots, scalar, permutations and the earlier changes gives
\[
 \begin{split}
       B &=D_1(T\oplus I_{N-m_0})D_2,\qquad
             \|D_i\|,\|D_i^{-1}\|\le\exp(O(bl)),\\
       \mathcal P(B)&=\mathcal P(T)+p\log16+
                      4mb\log|\det D_g|-mb\log3
                    \qquad(T\text{ injective}).                     \tag{5}
 \end{split}
\]
The factors and their inverses have entries in \(\mathbb CG\).
The second line allows \(-\infty\).
The first gives equal nullities and equivalent rationality of the kernel projections by [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
As in [C1483](Yin_C_A1483_v1.md#matrix-comparison), the decreasing singular quantiles on the positive part are within factors \(\exp(O(bl))\).
Indeed for a bounded left multiplier compare the input Grams in operator order and then the high spectral subspaces by dimension.
For a right multiplier take adjoints, and use the inverse bounds for the opposite comparison.
Consequently logarithmic finiteness is simultaneous, with difference \(O(Nbl)\) when finite.

### The restricted tests

Choose \(g=\max(4,\lceil\log(m+2)\rceil)\), \(b=m+2\).
Then \(N\le(m+2)^{C}\) for an absolute \(C\) by (4) and the size estimate before it.
Thus \(c=\alpha=1/C\) work, increasing \(C\) if necessary.
For any signed walk in [C2151](Yin_C_A2151_v1.md#statement) take its matrix \(4C_0^* M C_0\) as \(T\), where \(C_0\) is the corresponding isometry of four-position constant columns.
It has four listed terms at each row and column, and arbitrary phases can be passed through in the phase version.
Use no optional labels here.
The bound for \(N\) depends only on the initial size.
Use the new incidence permutation in (1) on the resulting graph.
Its four-position compression is precisely \(B\) after multiplication by four.

By [C2151 (2)](Yin_C_A2151_v1.md#fixed-vectors-and-the-signed-logarithm),
\[
 \nu(I-U)=2\nu(B),\qquad
          \mathcal P(2(I-U))=2\mathcal P(B)+(8N+2\nu(B))\log2 .       \tag{6}
\]
Rationality of the two kernel projections is equivalent.
The same relations hold for the starting walk with \(T\) in place of \(B\).
Thus the ranks, fixed vector projections and both lower-bound tests transfer with no change of group, by (5) and the [harmonic comparison of C2151](Yin_C_A2151_v1.md#ordinary-partial-sums).
The restriction to no fixed vectors when testing the whole torsion-free class, the single group for the universal integer test and the divergence examples all follow there, since absence of fixed vectors passes in both directions.
For the universal deletion test use [C2090](Yin_C_A2090_v1.md#the-two-universal-implications).
This proves parts 1–3.

### The harmonic sums at all times

For any walk (1) without fixed vectors, uniformly for \(n\ge1\),
\[
         S_n(U)=2\int\min(\log n,\log^- x)\,d\mu_{|B|}(x)+O(N).     \tag{7}
\]
Indeed [C2151 (4)](Yin_C_A2151_v1.md#ordinary-partial-sums) replaces the scalar sum by \(\min(\log n,\log^-|1-z|)\) at bounded cost for \(|z|=1,\ z\ne1\).
Here \(\log^- x=\max(0,-\log x)\).
The spectral law of \(U\) is invariant under \(z\mapsto-z\) by conjugation by the two constant signs on its sides.
For each pair \(z,-z\), the sum of the two truncated functions differs by at most \(\log2\) from \(\min(\log n,\log^-|1-z^2|)\).
The larger of \(|1-z|,|1+z|\) is between \(\sqrt2\) and two, and their product is \(|1-z^2|\).
Thus one integrates the last function with factor \(1/2\).
By the [two reflections in C2151](Yin_C_A2151_v1.md#fixed-vectors-and-the-signed-logarithm), \(|I-U^2|\) has twice the singular law of \(2(I-p-q)\), where \(p,q\) are the two range projections there.
Indeed \(U^2\) is conjugate to the direct sum of the two negative products of the reflections in opposite orders, and multiplication by one reflection gives their sum for the singular comparison.
The singular law of \(2(I-p-q)\) consists of two copies of that of \(|B|/2\) and additional mass \(2N\) at two.
The rescaling by two costs \(O(N)\), proving (7).
This calculation also shows that bounded invertibility of \(B\) gives bounded invertibility of \(I-U\).
For a walk with no fixed vector the exact limit is \(-2\mathcal P(B)\) by (6) and C2151, allowing \(+\infty\).

Take now \(T\) from [C1222 (2)–(3)](Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) with side size \(m_0\), generating pair as indicated and trace unit \(D\).
These pencils are boundedly invertible, have at most three terms on either side, and become matrices of determinant of absolute value one when all labels are set to one.
The [choice of \(D\)](Yin_C_A1222_v1.md#prescribing-all-depths-together) is a positive integer multiple of \(\lceil L\rceil\).
We have
\[
                D\le m_0=L^{O(1)},\qquad m_0/(DL)=O_f(L^{-\eta}).
\]
Include the two generators as optional labels, separately from all input occurrences.
Use \(g=\lfloor\kappa\log L\rfloor\) with \(0<A\kappa<\eta/8\), and \(b=\lfloor L^{\eta/8}\rfloor\) for large \(L\).
Then \(bl\le L^{\eta/4}\), \(N=O(m_0 bl)\) and
\[
                          Nbl/(DL)=O_f(L^{-\eta/2}).
\]
Polynomial size in \(L\) gives the two asserted positive constants for the girth and short returns.

For \(n=\lfloor\exp(t L)\rfloor\) the difference between \(\log n\) and \(t L\) is bounded by \(\log2\).
Apply (7) and the singular comparison of (5), using that the minimum with a fixed cutoff and the negative part are both one-Lipschitz in the logarithmic variable.
The extra identity coordinates contribute zero to the truncated negative part.
After division by \(2DL\), the discrepancy from
\[
                      \int_0^\infty \min(t,w_{T,L,D}(s))\,ds
\]
is \(O_f(L^{-\eta/2})\) uniformly in \(t\), where \(w\) is the decreasing list of \(\log^-|T|/L\) in trace units \(D\) from C1222.
Its \(L^1\) approximation to \(f\) proves (3) and the asserted rate.

Change just the labels of the initial pencil to the identity to obtain \(U_0\).
This uses at most \(3m_0=o(N)\) edge changes.
The optional pairs ensure connectivity of both covers.
Formula (5) gives bounded invertibility for both biadjacencies, and for the second it gives exactly the logarithm of the ordinary unlabelled biadjacency since the optional pairs cancel in either case.
This last logarithm is nonnegative by the nonzero integer determinant.
The positive logarithmic part for the second matrix is at most \(N\log4\), so its entire negative part costs at most this much as well.
Formula (7) and the exact limit now give both assertions about \(U_0\).
Passing to the limit in \(t\) in the uniform estimate (3) gives a positive limit after normalization if \(f\ne0\) in \(L^1\).
The bound on \(N/(DL)\) and polynomial size imply the asserted superlinear power.

## Current assessment

[Selected decision](#decision-reviewed-long-returns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:44 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both lower-bound tests, integer rank and fixed projection criteria, existence cases, graph and short return conditions, and uniform prescribed curves with a connected comparison walk. |
| argument | [Argument](#argument) | Congruence construction, positive incidence completion, chains, invertible changes with (5), transfer (6), truncated harmonic comparison (7) and two labellings. |
| dependency | [C2151](Yin_C_A2151_v1.md#decision-reviewed-reflection-walks) | Full test equivalences, individual examples, two-reflection law and harmonic comparison with its atom correction. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Bounded sparse splitting, positive paths, zero-correction degree completion method and singular comparison. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary logarithmic multiplicativity and unit triangular factors. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational kernel transport under invertible changes including the ambient algebra. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence between the integer-rank assertion and complete deletion. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Single finitely presented torsion-free group, invertible pencils with monomial determinant, sizes, trace units and convergence with the stated rate. |
| support | [C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements) | Odd-degree prototype for the congruence construction. |
| support | [C2101](Yin_C_A2101_v1.md#statement) | Identification of the first factor used in the test from C2151. |

### Decision reviewed-long-returns

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:49 |
| status | proved |
| reason | I accept the restrictions with absolute constants for the three tests, the prescribed harmonic curves with their own constants, and the long agreement at every position. The size growth in the examples remains essential to these conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both lower-bound tests, integer rank and fixed projection criteria, existence cases, graph and short return conditions, and uniform prescribed curves with a connected comparison walk. |
| argument | [Argument](#argument) | Congruence construction, positive incidence completion, chains, invertible changes with (5), transfer (6), truncated harmonic comparison (7) and two labellings. |
| dependency | [C2151](Yin_C_A2151_v1.md#decision-reviewed-reflection-walks) | Full test equivalences, individual examples, two-reflection law and harmonic comparison with its atom correction. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Bounded sparse splitting, positive paths, zero-correction degree completion method and singular comparison. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary logarithmic multiplicativity and unit triangular factors. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational kernel transport under invertible changes including the ambient algebra. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence between the integer-rank assertion and complete deletion. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Single finitely presented torsion-free group, invertible pencils with monomial determinant, sizes, trace units and convergence with the stated rate. |
| support | [C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements) | Odd-degree prototype for the congruence construction. |
| support | [C2101](Yin_C_A2101_v1.md#statement) | Identification of the first factor used in the test from C2151. |
| review | [R2124](../audits/reviews/Yin_R_A2124_v1.md#finding) | Independent verification of the full statement and proof, including both finite gadgets, the two labellings, spectral comparison and uniform error. |
