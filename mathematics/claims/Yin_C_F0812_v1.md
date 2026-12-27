---
author: Yin
---

# Sharp support bounds for a local resonance on a tree or a graph with one cycle

<a id="statement"></a>
## Two extremal configurations for the centered kernel test

We study the [local kernel equation on the first two channels](Yin_C_F0811_v1.md#threshold) used for [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Use real symmetric \(s\)-square matrices \(U,V,Z_0\) with diagonal zero and other entries in \(\{0,-1,1\}\).
Make a multigraph on the \(s\) sites with one undirected edge for each nonzero pair in each matrix, retaining the matrix labels and signs.
The excess \(h\) is the edge count minus \(s\) plus the number of connected components, including isolated vertices.
Consider the equations
\[
             Ux+Vy=0,\qquad Vx+(\lambda I+Z_0)y=0,\qquad
             y\ne0,\quad\lambda>0.                                    \tag{1}
\]
The vectors can be complex.
Only sufficiently large \(s\) are needed.

1. For \(h=0\) we have \(\lambda\le(s-2)/2\).
   If \(\lambda>(s-2)/2-1/8\), then the whole graph is a \(U\) edge with \(i\) leaves attached by \(V\) at one end and \(j\) leaves attached by \(V\) at the other, \(i+j=s-2\).
   In this case \(\lambda=\sqrt{ij}\).
   All edge signs are allowed.
2. For \(h\le1\) we have \(\lambda\le2(s-4)\).
   If \(\lambda>2(s-4)-1/8\), then the whole graph consists of a triangle of \(U\) edges with positive sign product, a single additional \(U\) edge attaching a fourth site to that triangle and \(k=s-4\) leaves attached by \(V\) to the fourth site.
   In this case \(\lambda=2k\).
   The signs on the additional edge and on the leaves are arbitrary.

Conversely all the indicated configurations with both tree leaf counts positive or with \(k>0\), respectively, solve (1) at the given positive parameter.
One solution has \(x\) supported on the sites of the \(U\) edges and \(y\) on the leaves, with all these coordinates nonzero on their respective supports.
In the near-equality cases every solution has a nonzero \(x\) coordinate at each indicated \(U\) site and a nonzero \(y\) coordinate at each indicated leaf.
Other coordinates are not asserted to vanish for every solution.
For independent fair signs on the \(V\) edges, among signs on each indicated shape the fraction allowing this particular solution with \(\sum y_l\ne0\) tends to one as \(s\to\infty\).

The tree includes the [two adjacent stars](Yin_C_F0811_v1.md#two-stars).
The configuration with one cycle uses fewer sites at the same parameter and has one more edge than a tree of its size.
These deterministic bounds and rigidity statements were obtained for Yin on 2026-12-27.
They only address the local equation.
Restrictions involving exterior rows or further letters must be imposed separately.

<a id="argument"></a>
## Eliminating the first channel

We use a symmetric generalized inverse \(G\) supported separately on the components of \(U\), with \(UGU=U\).
For a forest one can arrange
\[
              |G_{ij}|\le1,\qquad
        G_{ij}=0\quad\text{for vertices in the same part of a component}.
                                                                    \tag{2}
\]
When a component has one cycle one can arrange \(|G_{ij}|\le2\), still respecting the two parts if the component is bipartite.

Here are the details, refining the [minor calculation for the sparse matrix](Yin_C_F0811_v1.md#threshold).
For a bipartite component write its adjacency with signs as
\(\begin{pmatrix}0&D\\D^{\mathsf T}&0\end{pmatrix}\).
Invert a maximal nonsingular minor of \(D\), put its inverse back in the reversed row and column positions and complete by zeros to get \(D^-\).
Since the chosen columns span the image and the chosen rows determine the coefficients, \(D D^- D=D\).
Take the lower left block of \(G\) to be \(D^-\) and the upper right its transpose, with the other blocks zero.
Use zero at rank zero.
Each square minor of \(D\) has at most one nonzero permutation term in a forest and at most two with one cycle.
Indeed fixing one perfect matching, any other differs from it by a nonempty union of disjoint even cycles in the row and column graph.
With at most one cycle the difference is determined if nonempty.
Integrality and the cofactor formula give the asserted bounds.

For a connected component of \(U\) with a single odd cycle and \(v\) vertices use the bipartite graph of the full signed matrix on two copies of these vertices.
It is connected since traversing the odd cycle interchanges the copies in the lifted walk, and the original graph is connected.
It has \(2v\) vertices and \(2v\) edges, hence exactly one cycle.
Use the same maximal minor construction on the full square matrix.
It gives entries of modulus at most two, and averaging with the transpose preserves the generalized inverse identity and the bound.
These constructions are needed only on components with excess at most one.

Put
\[
                           K=V G V-Z_0 .
\]
From (1), \(x=-G V y+x_0\) for \(x_0\in\ker U\), and \(y^*Vx_0=-(Ux)^*x_0=0\).
It follows that
\[
                      \lambda\|y\|^2=y^*K y .                         \tag{3}
\]
We will use this equality separately on components of a graph of the two kinds of variables.
In particular we do not require \(\lambda y=K y\) without the orthogonal projection which removes \(Vx_0\).

<a id="forest"></a>
## The variable graph and the forest bound

Lift a \(U\) edge to the two \(x\) variables at its endpoints, a \(Z_0\) edge to the two \(y\) variables, and a \(V\) edge to both cross pairs \(x_i,y_j\) and \(y_i,x_j\).
This is the graph of the off-diagonal entries of the block matrix of (1).
The equations decompose over its connected components.
For any solution choose one such component with nonzero \(y\) and keep just that component of the solution.
Every \(U\) component of the retained \(x\) variables is a whole \(U\) component.
Equation (3) therefore holds with the restriction to these \(x\) and \(y\) variables, using the corresponding rectangular cross block and its transpose.
Write \(m\) for the number of retained \(y\) variables and \(r\) for the number of retained \(x\) variables, whether or not a particular entry is zero.

In a forest no component of this lifted graph contains both labels of any site.
Indeed, a simple path between the two labels would project to a closed nonempty walk with no immediate reversal.
At a given label each physical edge has at most one continuation specifying the label at its other endpoint.
Thus an immediate reversal would retrace the same lifted edge.
There is no such closed walk in a tree, as is seen by a vertex of greatest distance from the initial site.
This proves \(m+r\le s\).

Each retained \(y\) vertex is joined by at most one \(V\) edge to a given \(U\) component.
Two different \(y\) vertices can have a path through a common \(U\) component by their \(V\) edges for at most one such component, and then have no direct \(Z_0\) edge.
Otherwise the lifted graph would have a cycle, impossible by projection to the tree.
Consequently by (2) the compressed \(K\) has entries of modulus at most one.
Its diagonal is zero.
It joins only opposite parts of the forest, since a nonzero entry through \(G\) uses two \(V\) steps and an odd length path in \(U\).
If the \(y\) variables split into parts of sizes \(i_0,j_0\), its norm is the norm of the off-diagonal block, bounded by the Hilbert–Schmidt norm of that block and hence by \(\sqrt{i_0j_0}\le m/2\).
This reasoning gives \(\|K\|\le s/2\) on the full \(y\) space as well, even without (1), because the matrix is a direct sum over the lifted components.

If the retained component has no \(U\) edge, the through term vanishes and \(\lambda\le\sqrt{2s}\) by the Hilbert–Schmidt bound for \(Z_0\).
Otherwise \(r\ge2\), so \(\lambda\le(s-2)/2\) by (3).
For the strict near-equality in item 1 this forces \(r=2,\ m=s-2\).
In particular both \(x\) variables are the ends of the same \(U\) edge.
Every physical site occurs in the retained component, and its projection is a spanning tree.
Indeed the component is connected on distinct sites and the full graph is a forest.
There are therefore no unused physical edges.

Let \(i,j\) count the retained \(y\) vertices with a \(V\) edge to the respective ends of the \(U\) edge.
They are disjoint groups.
If \(l=m-i-j\) then exactly \(l\) edges of \(Z_0\) occur, since the total edge count is \(m+1\).
The off-diagonal block of \(K\) has at most \(ij+l\) nonzero entries.
For \(1\le l\le m\),
\[
                 \lambda^2\le ij+l\le (m-l)^2/4+l
                         \le\max\{(m-1)^2/4+1,m\}.
\]
This contradicts the strict near-equality for large \(m\).
Thus \(l=0\) and the shape is the one claimed.

<a id="cycle"></a>
## At most one cycle

If a cycle exists and is not entirely in \(U\), remove one edge on it with label \(V\) or \(Z_0\), keeping the same \(G\) of the forest \(U\).
For a removed \(Z_0\) edge the norm of \(K\) changes by at most one.
For a removed \(V\) edge let \(V'\) be the remaining matrix and \(J=V-V'\).
Every entry of \(V'G\) has modulus at most one.
In the physical forest a given site has at most one incident \(V'\) edge into any given \(U\) component, and we have (2).
It follows that
\[
        \|V'GJ\|+\|JGV'\|+\|JGJ\|\le 2\sqrt{2s}+2
\]
by retaining just the two columns or rows and then the two by two restriction.
Thus in this case \(\lambda\le s/2+O(\sqrt s)\), sufficient for item 2.

Suppose the unique cycle is in \(U\).
Now each lifted component still maps injectively to the physical sites.
Indeed in a tree attached to this cycle any edge path can be followed from either endpoint label in at most one way.
A simple lifted path joining the two labels of a site would give a closed walk without immediate reversal in the physical graph.
Such a walk must come to the cycle, go around it one or more times and return along the initial path in reverse.
The cycle permits only label \(x\), so the return would have to end at the starting label.
This proves the assertion and again \(m+r\le s\).

After contracting the \(U\) components the remaining physical edges are bridges between the contracted vertices.
In particular a \(y\) vertex cannot have two \(V\) edges into the same \(U\) component.
Two \(y\) vertices cannot share two such components or have both a common such component and a \(Z_0\) edge.
Thus on the retained component every entry of \(K\) has modulus at most two, also on the diagonal, by the bound on \(G\).
If the retained \(x\) vertices do not contain the cycle, its lifted component is a tree and the forest estimate applies.
If they do contain it and it is even, the same bipartition argument with the bound two gives \(\lambda\le m\).
For a triangle alone on the \(x\) side, \(G\) is the inverse with entries of modulus \(1/2\), by the three by three inverse formula.
In that case all entries of \(K\) have modulus at most one, so \(\lambda\le m\) again.
Consequently for a near-extremal value we need at least four \(x\) vertices.
The bound \(\lambda\le2m\le2(s-4)\) follows in the remaining cases, and near-equality forces \(r=4,\ m=s-4\).

<a id="four"></a>
### The four remaining first-channel variables

The four \(x\) vertices in this case contain a triangle.
If the fourth has no \(U\) edge into the triangle, all entries of the relevant \(G\) have modulus at most \(1/2\), again impossible near equality.
Otherwise write \(a\) for the fourth vertex, \(h\) for its neighbor and \(b,c\) for the two other triangle vertices.
Write the edge signs as
\[
           U_{ah}=u,\quad U_{hb}=v,\quad U_{hc}=w,\quad U_{bc}=w'.
\]
For \(Uz=t\) on this component,
\[
  z_h=t_a/u,\quad z_c=(t_b-vz_h)/w',\quad z_b=(t_c-wz_h)/w',
  \quad z_a=(t_h-vz_b-wz_c)/u .
\]
Thus the inverse entry at \(a,a\) is \(2vww'\) and every other entry has modulus at most one.
A \(y\) vertex without a \(V\) edge to \(a\) has every entry of its row of \(K\) of modulus at most one.
That would give
\[
                  \lambda\le\|K\|_{\rm HS}\le\sqrt{4m^2-3m}
                                             \le 2m-3/4 ,
\]
which is excluded.
Thus every \(y\) vertex has the prescribed \(V\) edge.
All \(s\) edges are accounted for.
The resulting \(K\) on these variables is \(2vww'\, t_V t_V^{\mathsf T}\), where \(t_V\) is the column of the leaf signs.
Since \(\lambda>0\), (3) requires \(vww'=1\).
Here \(U\) on the four \(x\) vertices is invertible, so \(\lambda y=K y\) directly and \(\lambda=2m\).
This also completes the bound and rigidity statement for item 2.

<a id="solutions"></a>
## The solutions with prescribed support

In the second shape set \(y=t_V\) on the leaves, let \(x\) on the four designated vertices be minus the above inverse applied to \(m e_a\), and set every other coordinate zero.
The four entries of \(x\) are nonzero by the displayed formulas.
These choices solve (1) at \(2m\), including the other lifted components, where the solution is zero.

In the first shape let \(\sigma\) be the sign of the central edge and \(t_i,t_j\) the columns of the two groups of leaf signs.
The \(U\) matrix on the two centers is its own inverse.
On the retained \(y\) vertices the matrix \(K\) has off-diagonal block \(\sigma t_i t_j^{\mathsf T}\) and zero diagonal blocks.
Consequently the only possible positive eigenvalue is \(\sqrt{ij}\), and both counts must be positive.
Its eigenvector has the two blocks \(t_i/\sqrt i,\ \sigma t_j/\sqrt j\).
Take the two central \(x\) entries from \(x=-G V y\) and again put all other entries zero.
Both central entries are nonzero.
In either shape the complementary lifted components have no nonzero \(y\) for a solution at positive parameter.
In fact the complementary \(y\) variables are the ones on the \(U\) sites, with no \(Z_0\) edges, and their component has no \(U\) edge among its \(x\) variables.
Equation (3) on each such component gives zero \(y\).
The positive eigenvalue in the designated component is simple.
Thus every solution with nonzero \(y\) has all the asserted nonvanishing entries.

With independent fair leaf signs, condition on the signs in all but the larger leaf group in the first case, or use all the leaves in the second.
The probability that the sum of the \(y\) coordinates vanishes is at most the largest point mass of a sum of that many fair signs.
For \(2l\) signs the largest mass is \(4^{-l}\binom{2l}l=\prod_{j=1}^l(1-1/(2j))\to0\), and one more sign cannot increase it.
This proves the assertion on sign choices.

## Current assessment

[Selected decision](#decision-support-extremes-reviewed)

## Assessment history

### Decision support-extremes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:43 |
| status | open |
| reason | A projection to the two variable types yields two proposed sharp bounds. The rigidity intervals, the inverse on the triangle and the exact solutions for arbitrary allowed signs require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two bounds](#statement) | Exact large-size upper bounds for the positive parameter on forests and graphs of excess at most one, with a fixed rigidity interval. |
| argument | [Elimination](#argument) | Componentwise symmetric generalized inverses and the quadratic identity. |
| argument | [Trees](#forest) | Separate variable graph, bipartite norm bound and near-maximal trees. |
| argument | [One cycle](#cycle) | Removal of mixed cycles and unique projection for a pure cycle. |
| argument | [Four variables](#four) | Triangle with one additional edge, inverse coefficient and saturation of the sign bound. |
| argument | [Kernel entries](#solutions) | Both converses, necessary activity on the two types of sites and the proportion with nonzero sum. |
| support | [minor calculation for the sparse matrix](Yin_C_F0811_v1.md#threshold) | The first two equations and minor bound to be sharpened here, with proofs of the new estimates given locally. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Local resonance as a test for full matching on singular samples. |
| support | [two adjacent stars](Yin_C_F0811_v1.md#two-stars) | Earlier equal leaf counts instance of the first configuration. |

### Decision support-extremes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:49 |
| status | proved |
| reason | The independent review verifies the sharp bounds, both rigidity intervals and the sign choices, including the need to use the quadratic identity on singular components. The proof concerns the two local equations, leaving the exterior rows and the probability estimates separate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two bounds](#statement) | Exact large-size upper bounds for the positive parameter on forests and graphs of excess at most one, with a fixed rigidity interval. |
| argument | [Elimination](#argument) | Componentwise symmetric generalized inverses and the quadratic identity. |
| argument | [Trees](#forest) | Separate variable graph, bipartite norm bound and near-maximal trees. |
| argument | [One cycle](#cycle) | Removal of mixed cycles and unique projection for a pure cycle. |
| argument | [Four variables](#four) | Triangle with one additional edge, inverse coefficient and saturation of the sign bound. |
| argument | [Kernel entries](#solutions) | Both converses, necessary activity on the two types of sites and the proportion with nonzero sum. |
| support | [minor calculation for the sparse matrix](Yin_C_F0811_v1.md#threshold) | The first two equations and minor bound to be sharpened here, with proofs of the new estimates given locally. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Local resonance as a test for full matching on singular samples. |
| support | [two adjacent stars](Yin_C_F0811_v1.md#two-stars) | Earlier equal leaf counts instance of the first configuration. |
| review | [Independent review](../audits/reviews/Yin_R_F0816_v1.md#finding) | Independent review of sharp support bounds and rigidity for the two local equations. |
