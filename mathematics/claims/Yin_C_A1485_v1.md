---
author: Yin
---
# Every logarithmic limit on the same sequence of cubic graphs

There are finite cubic bipartite graphs whose ordinary normalized logarithmic determinants converge to the tree value.
Changing labels on a vanishing fraction of their edges suffices to realize every smaller limit on connected regular covers by a single finitely presented torsion-free group.
The base graph, available edges, finite alphabet and group can all be fixed before choosing the limit.

I developed this construction for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on 23 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route).
It combines the [input specialization of C1484](Yin_C_A1484_v1.md#prescribing-the-logarithms) with independent control of the finite determinant by signed double covers.

## Statement

Let \(\lambda=\tfrac12\log(4/3)\).
Use the group \(\Gamma\), fixed finite alphabet, graph convention and summed traces of [C1484](Yin_C_A1484_v1.md#statement).
There are \(c,\delta>0\) and a sequence of simple connected cubic bipartite graphs \(G_j\) with \(N=N_j\to\infty\) vertices on each side and girth at least \(c\log N\), with the following properties.

* Their ordinary biadjacencies \(C_j\) are invertible with
  \[
                 N^{-1}\log|\det C_j|\longrightarrow\lambda .
  \]
* There is a specified set of at most \(N^{1-\delta}\) edges in \(G_j\).
  Keep all other labels equal to the identity.
  For every \(\alpha\in[-\infty,\lambda]\) there are labelings on these sets giving connected regular \(\Gamma\)-covers with boundedly invertible biadjacency \(B_j\) and adjacency \(\mathcal A_j\) such that
  \[
                \frac{\mathcal P_\Gamma(\mathcal A_j)}{2N}
                    =\frac{\mathcal P_\Gamma(B_j)}{N}
                       \longrightarrow \alpha.                     \tag{1}
  \]
  The inverse bounds can depend on \(j\).
* At each \(j\) the attainable normalized logarithms contain an arithmetic progression whose largest term equals \(N^{-1}\log|\det C_j|\), whose smallest term tends to \(-\infty\) and whose spacing tends to zero.
  All these graphs have the same normalized adjacency moments as the cubic tree for degrees less than \(c\log N\).
  No sequence of labelings even allowing singular operators and omitting zero from the integral can have an upper limit greater than \(\lambda\).

All graphs and conclusions may be restricted to a tail of the sequence.
The argument gives large losses at growing matrix size and leaves finiteness for an arbitrary single torsion-free integral matrix open.

## Argument

### Finite graphs approaching the tree value

We first produce simple connected cubic bipartite graphs of girth at least \(h\) and side size at most \(\exp(Ah)\) with invertible biadjacency \(C\) and
\[
                   \frac{\log|\det C|}{\operatorname{size}(C)}
                                   \ge\lambda-1/h .                  \tag{2}
\]
Here \(\operatorname{size}(C)\) is the number of rows and \(A\) is absolute.

We include the cubic case of Schrijver's permanent bound [as stated in Gurvits (17), p. 10](../literature/pdf/Gur08--arxiv-v2.pdf#page=10), using the capacity argument of [Lemma 3.2](../literature/pdf/Gur08--arxiv-v2.pdf#page=14) and [Theorem 4.10](../literature/pdf/Gur08--arxiv-v2.pdf#page=19).
For any such cubic biadjacency on \(s\) rows put
\[
   p(z)=\prod_i\sum_j C_{ij}z_j,\qquad
   \operatorname{cap}(p)=\inf_{x_i>0}\frac{p(x)}{\prod_i x_i}.
\]
The product has capacity \(3^s\) by arithmetic-geometric means in the rows, equality holding at all ones.
It has degree \(s\), nonnegative coefficients, degree at most three in each variable and no zero with all imaginary parts positive.
The last condition is stability, equivalent here by homogeneity to using positive real parts.

For this class of homogeneous polynomials, with degree equal to the number of variables, let \(q\) be the coefficient of degree one in the last variable.
We show that for positive capacity \(q\) is stable with
\[
                    \operatorname{cap}(q)\ge(4/9)\operatorname{cap}(p).
                                                                    \tag{3}
\]
We use the elementary fact that locally uniform limits of nonvanishing polynomials on a product of upper half planes are nonvanishing or identically zero.
Indeed a zero of a nonzero limiting polynomial can be isolated on a complex line towards a point of nonvanishing, and Rouché's theorem on a small circle contradicts nonvanishing of the approximants.

For positive real values of the other variables, the polynomial \(R(t)\) in the last variable has only real nonpositive roots.
Approximate the other variables from the upper half plane, use the limit fact and then reality and nonnegativity of the coefficients.
Its degree \(d\) lies between one and three since a missing variable would give zero capacity.
We have
\[
                   R'(0)\ge (4/9)\inf_{t>0} R(t)/t .
\]
This follows at zero if \(R(0)=0\), and at infinity for \(d=1\).
Otherwise write \(R(t)=R(0)\prod_{i=1}^d(1+b_i t)\) with \(b_i>0\).
The product is at most \((1+\bar b t)^d\), where \(\bar b\) is the mean.
Evaluation at \(t=1/((d-1)\bar b)\) gives the factor \(((d-1)/d)^{d-1}\ge4/9\).
This proves the capacity bound and \(q\ne0\).

For complex values of the other variables in the upper half plane the degree stays \(d\), since the leading coefficient is the nonzero polynomial limit obtained by setting \(t=iy\), dividing by \((iy)^d\) and sending \(y\) to infinity.
For \(t\) in the upper half plane the logarithmic derivative is a sum of reciprocals of differences from roots in the closed lower half plane, with strictly negative imaginary part.
The derivative therefore has no zero there.
Setting \(t=0\) by a limit from above proves stability of \(q\).
The final one-variable step just takes its linear coefficient, with the capacity of a constant equal to the constant.
Iteration of (3) bounds the square-free coefficient, hence the permanent, below by
\[
                          3^s(4/9)^s=(4/3)^s.
\]

Give the edges independent uniform signs and denote the signed biadjacency by \(C^\sigma\).
Expanding the square of the determinant, only identical matchings survive expectation, so
\[
           \mathbb E(\det C^\sigma)^2=\operatorname{per} C .
\]
Thus some signing satisfies \(s^{-1}\log|\det C^\sigma|\ge\lambda\).
Its double cover uses parallel sheets on positive edges and switches sheets on negative edges.
The symmetric and antisymmetric sheet coordinates split the biadjacency as \(C\oplus C^\sigma\).
This preserves invertibility when \(C\) is invertible, keeps the graph simple and does not shorten girth.
When \(s^{-1}\log|\det C|<\lambda\) this double cover must be connected.
Otherwise each of its components maps bijectively to the connected base, so choosing the sheets of one component assigns signs to vertices whose products are the edge signs.
Row and column signs would then preserve the absolute determinant, a contradiction.

Start with the finite graph of [C1484's reflections](Yin_C_A1484_v1.md#short-explicit-edge-replacements) for \(g=h\).
It has nonzero integer determinant and size at most \(\exp(ah)\) on each side.
Whenever (2) fails, the preceding operation at least halves the deficit from \(\lambda\).
Starting with deficit at most \(\lambda\), this takes at most \(O(\log h)\) steps.
This proves (2).
For these graphs the left side in (2) converges to \(\lambda\) as \(h\to\infty\), by [the universal upper bound](Yin_C_A1484_v1.md#the-common-local-law).

### Joining components while preserving the original matrices

Use \(D_g\) of C1484 and the five-by-five matrix \(D_0\) denoted by \(D\) in [the degree completion of C1483](Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations).
Replace each of its fourteen edges, counting repetitions, by a fresh copy of the deleted-edge graph of \(D_g\) with the two attachments of C1483, using identity labels throughout.
Write \(Z_g\) for the resulting biadjacency of size \(q_g=5+14l_g\).
It gives a connected simple graph of girth at least \(g\) with just the first old row and column of degree two, all other vertices of degree three.
Every path between those two vertices must traverse at least one replacement from end to end and has length at least \(g\).
Eliminating the copies leaves \(-D_0/2\), so
\[
            (Z_g^{-1})_{11}=0,\qquad
       |\det Z_g|=9\cdot 2^{-5}|\det D_g|^{14}.                    \tag{4}
\]
The inverse entry follows from the old diagonal block of the inverse, which is the inverse of the Schur complement.

To join two disjoint connected simple cubic bipartite bases of girth at least \(g\), choose one edge in each.
In each case subdivide the edge into a path of length five as in [C1483](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths), carrying the old label once and using identities on the other four edges.
This adds two deficient rows and two deficient columns to each graph.
For each deficient row attach a fresh \(Z_g\) by its first column and connect its first row to a deficient column in the other graph, using each deficiency once and all identity attachments.
We obtain a connected simple cubic bipartite graph of girth at least \(g\).
A new cycle must lie within a copy or traverse one between its two attachments, and subdivision only lengthens old cycles.
The property of having a spanning connected subgraph of identity edges is preserved if present on both bases, since each subdivided path has at most one nonidentity label.

By (4) the added blocks have zero Schur correction.
Then the four new row-column pairs in the paths eliminate by unit triangular pivots, returning the exact direct sum of the two biadjacencies.
This works for all labels, even if an old edge carrying a variable label was subdivided.
It preserves bounded invertibility for every finite construction, in both directions.
For invertible inputs the size and logarithm of the direct sum increase respectively by
\[
           d_g=4+4q_g,\qquad c_g=4\log|\det Z_g|,
           \qquad 0\le c_g\le d_g\log3 .                           \tag{5}
\]
Indeed the integer determinant in (4) is nonzero and the graph degree bound gives the norm bound three.
The logarithmic calculation uses the same unit triangular eliminations as [C1483](Yin_C_A1483_v1.md#matrix-comparison).
One can repeat the operation on the current graph and a fresh disjoint component any finite number of times.

### Sizes and available logarithms

Use the sequence of large integers \(L\) with \(f=1_{(0,1)}\) in [the proof of C1484](Yin_C_A1484_v1.md#effect-on-the-whole-list).
Retain its notation \(M,D,\eta\) and choose \(g=\lfloor\kappa\log L\rfloor\) with a sufficiently small fixed \(\kappa>0\) as specified below.
Call this component the first graph, of side size \(n_L\).
It has two labelings with a connected spanning identity subgraph, retaining occurrences of all generators in either case.
Let \(P_0\) be the logarithm with the input labels set to the identity.
By C1484 this is also the ordinary finite logarithm, so \(0\le P_0\le n_L\log3\).
Restoring the input labels gives the logarithm \(P_0-W_L\) where
\[
        W_L\sim DL,\qquad
        L\le D\le M=L^{O(1)},\qquad
        n_L=O(DL^{1-\eta/2}).                                      \tag{6}
\]
Indeed the restored logarithm divided by \(DL\) tends to \(-1\), and \(P_0/(DL)\to0\).
The union of positions carrying nonidentity labels in the two choices has size \(O(M)\).
Before the last substitution this follows from \(m=O(M)\) in C1484, and each former edge contributes at most one label afterwards.

For the second graph use (2) with \(h=bg\), taking an integer \(b\) so large that \(b\log 2/2>a\).
Write \(s_L\) for its side size and \(Q_L\) for its ordinary logarithm.
Use only identity labels.
A tree ball of radius \(\lfloor(h-1)/2\rfloor\) gives \(s_L\ge c_0 2^{h/2}\) with an absolute \(c_0>0\).
Thus \(d_g=O(e^{ag})=o(s_L)\).
Choose \(\kappa\) so that \(a\kappa<\eta/4\) and \(Ab\kappa<1/2\), ensuring \(s_L\le L^{1/2}\).
In particular
\[
                \frac{Q_L+c_g}{s_L+d_g}\longrightarrow\lambda .
                                                                    \tag{7}
\]

Take \(K=L\) copies of the first graph and
\[
                  J=\left\lceil
                  \frac{KDL^{1-\eta/4}}{s_L+d_g}
                               \right\rceil
\]
copies of the second.
Join them by (5) with \(K+J-1\) successive operations, making all graph choices independently of labels.
The resulting side size satisfies
\[
    N=K(n_L+d_g)+J(s_L+d_g)-d_g
                    \sim KDL^{1-\eta/4}=L^{O(1)} .                  \tag{8}
\]
Indeed \(K(n_L+d_g)=o(KDL^{1-\eta/4})\) by (6) and \(d_g=o(s_L)\), and rounding costs at most \(s_L+d_g\).
Consequently \(g\ge c\log N\) for a fixed \(c>0\).
All nonidentity positions in any of our choices lie in a fixed set of size \(O(KM)\), since even repeated subdivisions propagate each old label to only one new edge.
Its ratio to \(N\) is \(O(L^{-\eta/4})\) by \(M\le n_L\), hence at most \(N^{-\delta}\) for some \(\delta>0\) by (8).
The spanning identity connections and the retained generator labels ensure connectivity of every chosen cover.

When no input labels are restored, universality of the joining formula gives the same logarithm as on the ordinary finite base.
Dividing by \(N\) gives
\[
         a_L=\frac{KP_0+JQ_L+(K+J-1)c_g}{N}\longrightarrow\lambda
\]
by (5)–(8).
Restoring exactly \(i\) input pencils, \(0\le i\le K\), gives the values
\[
                          a_L-iW_L/N .
\]
The spacing is asymptotic to \(L^{-1+\eta/4}\) while \(K W_L/N\sim L^{\eta/4}\).
Choosing the nearest value for a finite target and the smallest value for \(-\infty\) proves (1).
The adjacency identity follows by the equal singular distributions of the two blocks.
The moment assertion and the universal upper bound follow from [C1484](Yin_C_A1484_v1.md#computing-the-tree-value).

## Current assessment

[Selected decision](#decision-reviewed-cubic-limits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:40 |
| status | open |
| reason | The permanent calculation, invertible joins, sparse positions and quantitative limits await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All limits up to the tree value and a dense progression of logarithms on the same sequence of cubic bases, using a fixed torsion-free group and a sparse set of available labels. |
| argument | [Argument](#argument) | Use the cubic permanent bound and double covers for ordinary determinants, a two-port inverse with a zero entry for joining components and independent switches of the input pencils to tune the total logarithm. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-initial) | Finite graphs from integral reflections, two labelings of a single base, sizes, restored logarithms, tree moments and upper bound. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Positive paths, the degree completion matrix, edge replacements and triangular pivot calculations. |
| support | [Gur08, equation (17)](../literature/pdf/Gur08--arxiv-v2.pdf#page=10) | Schrijver bound and attribution for the direct capacity proof via Lemma 3.2 and Theorem 4.10. |

### Decision reviewed-cubic-limits

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:48 |
| status | proved |
| reason | I accept the proof after independent inspection of the whole progression, including both endpoints. I checked the attribution for the signed second moment on p. 188 of Karp's survey. The calculation does not require an efficient sampling method. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All limits up to the tree value and a dense progression of logarithms on the same sequence of cubic bases, using a fixed torsion-free group and a sparse set of available labels. |
| argument | [Argument](#argument) | Use the cubic permanent bound and double covers for ordinary determinants, a two-port inverse with a zero entry for joining components and independent switches of the input pencils to tune the total logarithm. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Finite graphs from integral reflections, two labelings of a single base, sizes, restored logarithms, tree moments and upper bound. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Positive paths, the degree completion matrix, edge replacements and triangular pivot calculations. |
| support | [Gur08, equation (17)](../literature/pdf/Gur08--arxiv-v2.pdf#page=10) | Schrijver bound and attribution for the direct capacity proof via Lemma 3.2 and Theorem 4.10. |
| support | [Kar91, §8.1.2](../literature/pdf/Kar91.pdf#page=24) | Attribution to Godsil and Gutman of the squared determinant identity proved by expansion. |
| review | [R1442](../audits/reviews/Yin_R_A1442_v1.md#finding) | Independent inspection of the proof and both supporting constructions, including direct verification of the uses of C1484. |
