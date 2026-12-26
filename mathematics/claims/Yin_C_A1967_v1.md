---
author: Yin
---

# A spectral radius test for large spaces of intertwiners

A vertex of degree three can occur in an extension graph with quite small spaces of intertwiners.
For the obstruction in [C1966](Yin_C_A1966_v1.md#statement), even the part with large multiplicities and large ranks on **both** sides must have adjacency spectral radius strictly greater than two when the size is sufficiently large.
The comparison is uniform in the number of simple types, their dimensions and the bases of extension classes.

I obtained the estimates for Yin on 26 December 2026 UTC on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract).
I use the classical McKay graphs of finite subgroups of \(\mathrm{SU}(2)\) to realize each of the small graphs by two systems of rectangular matrices.
This makes the original target a direct summand of a representation obtained from just two linear maps.
The cutting estimate uses the retraction onto the target, since a lower rank bound for maps to a summand need not hold for maps to the larger representation.

## Statement

Let \(\mathcal Q\) be a finite bipartite quiver with all arrows from top vertices to bottom vertices.
Forgetting directions gives a symmetric adjacency matrix \(A\), counting all parallel arrows.
Give vertex \(i\) a positive integral weight \(d_i\).
Take two complex representations \(U,V\), with
\[
           \sum_i d_i\dim U_i,\quad\sum_i d_i\dim V_i\le D.
\]
Write \(\mathcal H\) for the space of morphisms \(f=(f_i:U_i\to V_i)\), so \(V_a f_i=f_j U_a\) on each arrow \(a:i\to j\).
Suppose every nonzero \(f\) has \(\sum_i d_i\operatorname{rank}f_i\ge R>0\).
If the spectral radius of \(A\) is at most two, then
\[
 \boxed{\quad
       \dim\mathcal H\le \frac{434D^2}{\sqrt R},\qquad
       \dim\mathcal H\le\frac{432 L D^2}{R}
                    \quad\text{for } L=\sum_i d_i .
       \quad}                                                        \tag{1}
\]
The bounds hold also if only the subgraph of arrows nonzero in **both** representations has this spectral radius bound.
The first estimate is useful with growing \(L\).
For degree at most two [C1966 (6)](Yin_C_A1966_v1.md#a-weighted-bound-for-paths-and-cycles) has a stronger bound independent of \(L\).

For [the finite order pairs of C1940](Yin_C_A1940_v1.md#three-common-coordinates) take a source \(X\) and target \(Y\) of dimensions at most \(D\).
Suppose every nonzero intertwiner has rank at least \(R=\rho D\), \(0<\rho\le1\).
Use the notation of C1966 for the two layers when \(Y\) is an extension of a semisimple representation by a semisimple representation.
The source is arbitrary.

* If the extension graph of \(Y\) in some bases has spectral radius at most two, then
  \[
                 \dim\operatorname{Hom}(X,Y)
                          \le 435D^2/\sqrt R .
  \]
  Add \(eD\) to the bound if the two operators of the target can be changed by maps of ranks summing to \(e\) to reach such a target.
  There is the same test for changing the source.
  Thus in arrays of length at least two with zero diagonal and normalized gap \(\delta>0\) off the diagonal, one such end with \(e\le\delta D/2\) gives \(D\le870^2/(\rho\delta^2)\), hence bounded length by the minor argument of C1966.
* Suppose \(\dim\operatorname{Hom}(X,Y)\ge\delta D^2\), \(0<\delta\le1\), and
  \[
                              R>7000/\delta^2.
  \]
  For **every** common choice of extension bases retain only vertices of multiplicity at least \(\delta D/8\) in both representations and arrows between them of rank at least \(\delta^3D/64\) in both.
  This graph has spectral radius **strictly greater than two**.
  As in C1966 use the top and the next radical layer of \(X\) for the source data.

The three parallel arrows in the construction of C1966 have spectral radius three and keep the original length problem.
These tests do not settle that problem or the deletion question.

## Argument

### Two orthogonality identities on the small graphs

We first show that for every connected component with spectral radius at most two there are Hilbert spaces \(E_i\) of dimensions \(1\le m_i\le6\), and for every arrow \(a:i\to j\) two maps
\(L_{a,s}:E_i\to E_j\), \(s=1,2\), satisfying
\[
 \begin{aligned}
      \sum_s L_{b,s} L_{a,s}^*&=\delta_{ab} I_{E_j}
                         &&\text{for }a,b\text{ with the same source},\\
      \sum_s L_{a,s}^* L_{b,s}&=\delta_{ab}(m_j/m_i) I_{E_i}
                         &&\text{for }a,b\text{ with the same target}.
 \end{aligned}                                                      \tag{2}
\]
For distinct arrows the right hand side means the zero map between the indicated spaces.
Deleting edges and vertices preserves these conditions.

Here are the graphs needed in this argument.
The classification and the representation graphs below are classical, as in [EGH+11, Problems 5.3 and 5.5](../audits/literature/EGH+11/Yin_U001.md#egh11-u001).
I give the details to specify the singular case and the identities used for (2).
For cycles of even length, allowing two parallel edges, take dimensions one and color the edges alternately by the two coordinate vectors.
Paths and isolated vertices are covered by deletion.

For the other components the necessary containing graphs are as follows.

* Take a path of \(l\ge1\) vertices of label two.
  Add two leaves of label one at each end, all four at the same vertex if \(l=1\).
* Take a star with three arms of lengths \(p_i-1\), with
  \[
                     (p_1,p_2,p_3)=(3,3,3),(2,4,4),(2,3,6).
  \]
  Put the least common multiple of the \(p_i\) at the center and interpolate linearly down each arm to zero one step beyond its end.

Indeed each listed graph and every cycle has a strictly positive vector \(m\) satisfying \(Am=2m\), using the indicated labels or ones around the cycle.
This gives spectral radius two by taking a maximum of a coordinate ratio in an eigenvector.
Such a connected graph cannot occur properly inside a larger connected graph of spectral radius at most two.
The vector extended by zero already has Rayleigh quotient at least two, and equality would require it to be an eigenvector, impossible at an added neighboring vertex.
Additional edges on the old vertices strictly increase the quotient.

Thus after cycles the only cases with a vertex of degree at least four or two distinct vertices of degree three are already on the list, by taking a four-leaf star or the shortest path between branching vertices with two extra neighbors at each end.
For a tree with one trivalent vertex and no larger degree, write the three lengths as \(p_i-1\) in increasing order.
The form \(2I-A\) is positive semidefinite.
At central value one with linear interpolation as above, its quadratic form is
\(\sum_i 1/p_i-1\), by summing squared differences along the three arms including the terminal zero.
Thus \(p_1=3\) forces \((3,3,3)\), and \(p_1>3\) is excluded.
When \(p_1=2\), the choices \(p_2=2,3,4\) give respectively a subgraph of the first family with sufficiently long path, a subgraph for \((2,3,6)\), or \((2,4,4)\).
There are no other cases, and equality in the reciprocal sum occurs only in the three displayed triples.
In particular the connected graphs at spectral radius exactly two have the listed shapes or are cycles.

### Realizing the labels by irreducibles

For a finite subgroup \(K\le\mathrm{SU}(2)\) containing \(-I\), take one unitary model \(E_i\) per simple complex representation.
Let \(W=\mathbb C^2\) with the defining action.
Connect \(i,j\) according to the multiplicity of \(E_j\) in \(W\otimes E_i\).
Finite representations split by averaging an inner product.
The defining representation is self-dual by its determinant pairing, so the multiplicities are symmetric by moving \(W\) to the other side of a Hom space.
The sign of the central \(-I\) alternates, giving a bipartite graph.
Its dimension vector satisfies \(Am=2m\).

This graph is connected.
The matrix entries of \(W\) separate a finite set of points, so their unital algebra gives all functions on \(K\) by interpolation.
Products of entries are matrix coefficients of tensor powers, whose coefficient spaces under right translations are quotients of sums of those powers.
Every simple occurs under these translations, since
\(\operatorname{Hom}_K(E_i,\mathbb C^K)\) is isomorphic to \(E_i^*\) by evaluation at the identity, with inverse \(\ell\mapsto[x\mapsto(g\mapsto\ell(gx))]\).
This also gives \(\sum_i m_i^2=|K|\) by simplicity and complete reducibility, the [sum of squares formula](../audits/literature/EGH+11/Yin_U001.md#two-statements-for-attribution).
Thus tensor powers reach every vertex from the trivial one.
Any positive vector for eigenvalue two is proportional to the displayed labeling, by propagation of a maximal coordinate ratio along neighbors.
Here both minima are one so the labels give the dimensions exactly.

For the first family use \(m=l+1\), the diagonal matrix with entries \(e^{\pm\pi\mathrm i/m}\) and the matrix sending the two basis vectors to the second vector and minus the first, respectively.
The latter inverts the diagonal generator by conjugation and squares to its \(m\)-th power.
There are \(4m\) elements, in two distinct cosets of the diagonal subgroup.
Every simple has dimension at most two by taking the span of an eigenvector of the diagonal generator and its translate by the second generator.
The defining representation is irreducible since its two distinct diagonal lines are exchanged.
Hence we have the first family, with \(4+4l\) the sum of squares.

For the three exceptional trees take the inverse images in \(\mathrm{SU}(2)\) of the rotation groups isomorphic to \(A_4,S_4,A_5\), of respective inverse image orders \(24,48,120\).
Use the signed permutation model on the zero-sum subspace for \(S_4\), its restriction to \(A_4\), and the faithful projective pair for \(A_5\) from [C334](Yin_C_A0334_v1.md#the-octahedral-and-icosahedral-markings).
Each rotation action is irreducible over \(\mathbb C\).
Otherwise there is a complex invariant line by unitarity, giving a real line if it is invariant under conjugation, and otherwise a real plane by adjoining its conjugate, hence also an invariant real line by orthogonal complementation.
A finite rotation group preserving a line has a cyclic subgroup of index at most two by the action on that line and rotations around it.
The largest element orders in the three permutation groups are \(3,4,5\), excluding this.
So some dimension is three and only the exceptional graphs remain, whose sums of squares in the displayed order are precisely \(24,48,120\).

For each arrow \(a:i\to j\) take the corresponding orthogonal isometric inclusion \(E_j\to W\otimes E_i\), using orthogonal copies for repetitions.
Let its two components be \(L_{a,1}^*, L_{a,2}^*\).
The first identity of (2) is orthogonality.
For common target \(j\), the second sum is the partial trace over \(W\) of the inclusion for \(a\) times the adjoint of the inclusion for \(b\).
It intertwines the two source simples by invariance of partial trace under unitary changes on \(W\).
For identical source it is scalar, with trace \(\delta_{ab}m_j\) by the first identity.
This proves (2) for either choice of top vertices.

### A direct summand obtained from a pair of maps

Put \(P=\bigoplus_{i\ {\rm top}} E_i\otimes V_i\) and \(Q=\bigoplus_{j\ {\rm bottom}} E_j\otimes V_j\).
On these spaces form two maps \(B_s:P\to Q\), \(s=1,2\), with blocks
\[
                        (B_s)_{ji}=\sum_{a:i\to j}L_{a,s}\otimes V_a .
\]
They have total input and output dimension at most \(6D\).
Define a new target \(Z\) on the original quiver by
\[
       Z_i=\operatorname{Hom}_{\mathbb C}(E_i,P),\qquad
       Z_j=\operatorname{Hom}_{\mathbb C}(E_j,Q),\qquad
       Z_a(T)=\sum_{s=1}^2 B_s T L_{a,s}^* \quad(a:i\to j).
\]
Embed \(V_i\) at each vertex by sending \(v\) to \(x\mapsto x\otimes v\) in its own summand, with the analogous rule at \(j\).
These maps give a morphism \(J:V\to Z\) by the first identity in (2).
Define \(H_i:Z_i\to V_i\) by keeping the summand with the same label and applying the normalized matrix trace on the \(E_i\) factor, and take the corresponding map at \(j\).
They retract the embeddings.
For an arrow \(a:i\to j\), decompose \(T:E_i\to P\) into the components at each \(i'\).
On an elementary component \(M\otimes v\) there, \(M:E_i\to E_{i'}\), the formula for \(H_j Z_a\) is
\[
        \sum_{b:i'\to j}\frac1{m_j}
             \operatorname{Tr}\left(\sum_s L_{a,s}^* L_{b,s} M\right)V_b v .
\]
The second identity in (2) makes this zero for \(i'\ne i\) and equal to \((\operatorname{Tr} M/m_i)V_a v\) for \(i'=i\).
Thus \(H:Z\to V\) is a morphism with \(HJ=I\).

Use the [finite Kronecker decomposition of C1000](Yin_C_A1000_v1.md#the-finite-labels-and-multiplicities) on \(B_1,B_2\), changing bases in \(P,Q\) together with the corresponding changes in \(Z,J,H\).
In the [block coordinates](Yin_C_A1000_v1.md#the-calculation-on-blocks), put one edge between a top and a bottom coordinate if either matrix has a nonzero entry there.
This graph is a union of paths, allowing isolated points.
Indeed two shifted rectangular identities give one path.
An identity and a Jordan block give edges between corresponding positions with additional edges joining successive positions in one direction, also a path.
Coinciding entries require just one edge.

### The cost of the cuts

Assume \(R>6L\), the second estimate of (1) being immediate from \(\dim\mathcal H\le D^2\) otherwise.
For one coordinate of \(P\) keep together all its copies in the spaces \(Z_i\) on top, of total weight \(\sum_{i\ {\rm top}} d_i m_i\le6L\).
Similarly each coordinate of \(Q\) has weight at most \(6L\).
The total weight of the path coordinates is at most \(36LD\).
Break each path into consecutive pieces of weight less than \(R\), taking the longest available initial piece each time.
Every two neighboring pieces have combined weight at least \(R\), so over all paths at most \(72LD/R\) edges cross these cuts.
At each such edge discard the top coordinate in all its copies.
This leaves a subrepresentation of \(Z\), since all arrows start at the top.
The formula for \(Z_a\) shows it is a direct sum over the remaining pieces, each of weight strictly below \(R\).

For \(f\in\mathcal H\) impose that \(Jf\) miss the discarded coordinates.
Each discarded top coordinate costs at most \(\sum_{i\ {\rm top}}m_i\dim U_i\le6D\) linear conditions.
For a surviving morphism project \(Jf\) to any one of the pieces, include that piece back into \(Z\), and apply \(H\).
This gives a morphism \(U\to V\) of weighted rank strictly below \(R\), hence zero.
Summing gives \(f=HJf=0\).
The cost is at most \(432LD^2/R\), proving the second estimate.

If one of \(U_a,V_a\) vanishes, impose \(V_a f_i=f_j U_a=0\) at no cost and remove that arrow.
For clarity, for any removed arrows with these vanishing conditions, restrict target top spaces to the common kernels of their outgoing removed arrows and quotient source bottom spaces by the sum of incoming removed images.
Use the restricted or projected maps on the other arrows.
This gives the **full** morphism space of the remaining system with no change in weighted ranks by [C1966 (7)–(8)](Yin_C_A1966_v1.md#applying-the-bound-to-extension-arrows).
The same applies on setting some vertex maps to zero and removing those vertices with all incident arrows.
In this latter case one lifts the omitted vertex maps by zero.

For \(R\ge1\) set \(f_i=0\) whenever either original multiplicity at \(i\) is below \(D/\sqrt R\).
This costs at most
\[
                 \frac D{\sqrt R}\sum_i(\dim U_i+\dim V_i)
                                  \le\frac{2D^2}{\sqrt R}.
\]
The remaining vertices have total weight at most \(\sqrt R\) by their original source multiplicities.
Deletions preserve the spectral radius bound, by testing nonnegative vectors in the Rayleigh quotient, and the second estimate now proves the first one.
For \(R<1\) use the trivial bound.
The empty quiver gives only zero morphisms throughout.

### Two layers

Use [C1966 (4)–(5)](Yin_C_A1966_v1.md#the-extension-coefficients).
The term \(h\) in the top right contributes at most \((D/R)^2\) for \(R\ge1\).
The remaining system has the stated weighted rank hypothesis with weights given by the simple dimensions.
Thus (1) proves the bound \(435D^2/\sqrt R\), again trivial when \(R<1\).
For a changed target take the largest submodule in the common kernel of the two changes as in [C1966](Yin_C_A1966_v1.md#applying-the-bound-to-extension-arrows).
The cost is at most \(eD\), and the graph for that submodule is a subgraph for the same extension bases because the two layer inclusions are injective.
Transpose to get the source test.
The size bound follows by subtracting \(\delta D^2/2\) from the required lower bound.

For the last assertion make the restrictions with \(\epsilon=\delta/8\) in [the same argument of C1966](Yin_C_A1966_v1.md#applying-the-bound-to-extension-arrows).
Removing the small multiplicities costs at most \(\delta D^2/4\), leaving vertex weight at most \(8/\delta\).
The arrows of small rank on either side then cost at most another \(\delta D^2/4\), since there are at most \(1/(4\epsilon^2)\) arrows and each costs at most \(D\,\delta\epsilon^2 D\).
If the retained graph had spectral radius at most two, the total dimension would be at most
\[
                 \frac{\delta D^2}{2}
                    +\frac{3456D^2}{\delta R}
                    +\frac{D^2}{R^2}
                             <\delta D^2
\]
for the stated \(R\), a contradiction.

## Current assessment

[Selected decision](#decision-reviewed-extension-radius)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:52 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both weighted estimates, two-layer perturbations, the length consequence and the strict spectral radius threshold after both rank cuts. |
| argument | [Argument](#argument) | Graph list and dimensions, the two orthogonality identities, the embedding and retraction, coordinate cuts and all constants. |
| dependency | [C334](Yin_C_A0334_v1.md#decision-actual-small-index-actions-and-four-projective-phases) | Rotation models of the permutation groups and the special-unitary double cover, including the faithful projective pair for the alternating group on five letters. |
| dependency | [C1000](Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | Finite Kronecker list and block coordinates. |
| dependency | [C1966](Yin_C_A1966_v1.md#decision-reviewed-extension-arrows) | The two-layer Hom calculation with its source quotient, the weighted rank condition, exact restrictions and quotients, perturbations, minor bound, three-arrow example and cost of retaining only large ranks and multiplicities. |
| dependency | [C1940](Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Order pair reduction and normalized off-diagonal gap for the finite matrix length question. |
| support | [EGH+11 U1](../audits/literature/EGH+11/Yin_U001.md#egh11-u001) | Classical graph and McKay exercises and the sum of squares formula for attribution. The graph and dimension arguments are supplied here. |

### Decision reviewed-extension-radius

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:04 |
| status | proved |
| reason | I accept the proof after R1934. The retraction in the cutting argument uses the lower bound on the original morphisms. The spectral radius obstruction leaves the three parallel arrows outside the bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both weighted estimates, two-layer perturbations, the length consequence and the strict spectral radius threshold after both rank cuts. |
| argument | [Argument](#argument) | Graph list and dimensions, the two orthogonality identities, the embedding and retraction, coordinate cuts and all constants. |
| dependency | [C334](Yin_C_A0334_v1.md#decision-actual-small-index-actions-and-four-projective-phases) | Rotation models of the permutation groups and the special-unitary double cover, including the faithful projective pair for the alternating group on five letters. |
| dependency | [C1000](Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | Finite Kronecker list and block coordinates. |
| dependency | [C1966](Yin_C_A1966_v1.md#decision-reviewed-extension-arrows) | The two-layer Hom calculation with its source quotient, the weighted rank condition, exact restrictions and quotients, perturbations, minor bound, three-arrow example and cost of retaining only large ranks and multiplicities. |
| dependency | [C1940](Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Order pair reduction and normalized off-diagonal gap for the finite matrix length question. |
| support | [EGH+11 U1](../audits/literature/EGH+11/Yin_U001.md#egh11-u001) | Classical graph and McKay exercises and the sum of squares formula for attribution. The graph and dimension arguments are supplied here. |
| review | [R1934](../audits/reviews/Yin_R_A1934_v1.md#finding) | Independent verification of all assertions, including the graph cases, two partial trace identities, the retraction, estimates and scope of the sources. |
