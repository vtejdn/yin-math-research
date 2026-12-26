---
author: Yin
---
# Large intertwiner spaces for extensions of semisimple representations

A delegated researcher for Yin investigated the [finite matrix test of C1940](Yin_C_A1940_v1.md#three-common-coordinates) on 26 December 2026 UTC, along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract).
I checked the layer computation, the decomposition on paths and cycles, the quantitative bounds and the examples.
It concerns the [ordinary tensor comparison of C541](Yin_C_A0541_v1.md#scope-of-the-comparison).

Suppose one end of the intertwining problem is an extension of a semisimple module by a semisimple module.
If the extension uses at most two arrows at each simple type in each layer, the lower bound on individual ranks forces a linear bound on the dimension of the entire intertwiner space.
The other end is arbitrary.
There is a quantitative obstruction using the ranks of the arrows at both ends.
Three parallel arrows already retain the full finite matrix length question, even with two fixed four-dimensional simple types and equal multiplicities.

## Statement

All modules are finite-dimensional complex representations of \(\Gamma=C_2*C_3\) with generators \(s,t\) of orders dividing two and three.
Write \(X\) for the source and \(Y\) for the target of an intertwiner.
Let \(\dim X,\dim Y\le D\), \(0<\rho,\delta\le1\), and assume
\[
  \operatorname{rank} f\ge R=\rho D
  \quad\text{for every nonzero }f\in\operatorname{Hom}_\Gamma(X,Y).
  \tag{1}
\]
Suppose \(Y\) has a semisimple submodule \(B_Y\) with semisimple quotient \(A_Y\).
Use the extension coefficients defined below.
They give a bipartite graph with one vertex per simple type in the top \(A_Y\) and separately in the bottom \(B_Y\).
The arrows go from top to bottom and parallel arrows count separately.

* If the nonzero arrows of \(Y\) have maximum degree at most two in some choice of extension bases, then
  \[
                 \dim\operatorname{Hom}_\Gamma(X,Y)\le 5D/\rho .
                 \tag{2}
  \]
  The same bound with \(eD\) added holds if the target generators can be changed by maps of ranks summing to \(e\) to reach such a representation.
  Transposing the two generator equations gives the corresponding source test.
* Suppose \(\dim\operatorname{Hom}_\Gamma(X,Y)\ge\delta D^2\) and \(D>10/(\rho\delta)\).
  Use the source layers \(A_X=X/\operatorname{rad}X\) and \(B_X=\operatorname{rad}X/\operatorname{rad}^2 X\) defined below.
  In **every** common choice of extension bases there must be at least three arrows incident to one vertex with the following properties.
  At each endpoint the simple type has multiplicity at least \(\delta D/8\) in the indicated layer of both representations.
  On each of the three arrows **both** coefficient matrices have rank at least \(\delta^3D/64\).
  The top and bottom types meeting these multiplicity thresholds are disjoint.

For the arrays of C1940 take \(X=X_j,Y=Y_i\), with zero diagonal Hom spaces and the two lower bounds off the diagonal.
If even one target passes the first test with \(e\le\delta D/2\), the size bound \(D\le10/(\rho\delta)\) follows for length at least two.
This also bounds the length.
Indeed for fixed \(D\) and arbitrary source generator matrices as variables, choose for each target a maximal square minor of the system on \(D^2\) unknowns, nonzero at its matching source by diagonal injectivity.
The minors vanish at all other listed sources and are linearly independent by evaluation.
They have degree at most \(D^2\) in \(2D^2\) scalar variables, so the length is at most \(\binom{3D^2}{D^2}\).
Here both sides have dimension \(D\), as in C1940.

The [construction with three arrows](#three-parallel-arrows) below embeds every list in the order pair reduction of C1940 in two layers with two fixed four-dimensional simple types, preserving length and relative ranks and dividing the normalized gap by 64.
The linear order in (2) is needed even at two indices of equal sizes with zero diagonal, as shown in the [last example](#sharp-order-and-unresolved-step).

## Argument

### The extension coefficients

For each simple type fix one model \(S_u\), with \(d_u=\dim S_u\).
For a top type \(u\) and bottom type \(v\) choose a complement \(W_{vu}\) in
\[
 \operatorname{Hom}_{\mathbb C}(S_u,S_v)
   = W_{vu}\ \oplus
      \big(\operatorname{Hom}_{s}(S_u,S_v)+
                 \operatorname{Hom}_{t}(S_u,S_v)\big).
\]
The subscripts on the right impose intertwining for the single indicated generator.
Fix a basis in each complement.
An arrow from \(u\) to \(v\) corresponds to one basis element.

For \(0\rightarrow B\rightarrow E\rightarrow A\rightarrow0\) with semisimple ends write
\[
 A=\bigoplus_u S_u\otimes A_u,\qquad
 B=\bigoplus_v S_v\otimes B_v
\]
using multiplicity spaces \(A_u,B_v\).
Choose a section commuting with \(s\) and another commuting with \(t\), by averaging over the respective finite cyclic groups.
Their difference, the second minus the first, lands in \(B\).
Changing the two sections independently removes its components in the sum of the two single-generator intertwiner spaces.
The remaining map \(L:A\rightarrow B\) has blocks
\[
                  L_{vu}=\sum_{a:u\rightarrow v} W_a\otimes E_a ,
                  \qquad E_a:A_u\rightarrow B_v .
\]
Here \(W_a\) is the chosen basis element and \(E_a\) is the arrow matrix.
This component is independent of the sections since changes lie in the removed sum.
In the first splitting, in order \(B,A\), the generators are
\[
 s_E=\operatorname{diag}(s_B,s_A),\qquad
 t_E=G_L\operatorname{diag}(t_B,t_A)G_L^{-1},\qquad
 G_L=\begin{pmatrix}I&L\\0&I\end{pmatrix}.
 \tag{3}
\]
Conversely every such choice of arrow matrices gives a representation by (3), since the individual orders are preserved.

For a finite module \(M\), let \(\operatorname{rad}M\) be the intersection of kernels of all maps to simples and put \(\operatorname{rad}^2M=\operatorname{rad}(\operatorname{rad}M)\).
Only finitely many kernels are needed by finite dimension.
The quotient by this radical embeds in a finite direct sum of simples and is semisimple by the [elementary complement argument of C1940](Yin_C_A1940_v1.md#distance-in-rank-to-completely-reducible-pairs).
Every map \(X\rightarrow Y\) sends \(\operatorname{rad}X\) into \(B_Y\) since \(A_Y\) is semisimple.
Its restriction to \(\operatorname{rad}X\) therefore kills \(\operatorname{rad}^2 X\).
Thus the quotient map \(X\rightarrow X/\operatorname{rad}^2 X\) identifies the Hom spaces, preserving individual ranks by surjectivity.
Use the extension with ends \(B_X,A_X\) on this quotient and write \(X_a,Y_a\) for the two sets of arrow matrices.

In the first splittings any intertwiner is upper triangular,
\[
                 \begin{pmatrix}w&h\\0&z\end{pmatrix}.
\]
The diagonal maps intertwine both generators on the layers.
They are tuples \(w_v,z_u\) on multiplicity spaces, tensored with the identity on the corresponding simples.
Indeed a nonzero map of simples is an isomorphism and an endomorphism is scalar by its eigenspace.
The first generator requires \(h\) to intertwine \(s\).
The second requires \(h+wL_X-L_Yz\) to intertwine \(t\), by conjugating with the two matrices \(G_L\).
Since \(wL_X-L_Yz\) has entries in the chosen complements, it vanishes.
The exact system is consequently
\[
       h\in\operatorname{Hom}_\Gamma(A_X,B_Y),\qquad
       Y_a z_u=w_v X_a \quad(a:u\rightarrow v).
       \tag{4}
\]
Conversely these equations suffice and \(h\) is independent.

If a type occurs in both \(A_X,B_Y\), taking \(h\) of multiplicity rank one on this type in (4) shows \(d_u\ge R\).
Both sums of multiplicities over these common types are thus at most \(D/R\).
The dimension of all \(h\) is the sum of products of matching multiplicities, hence at most the product \((D/R)^2\) of those two bounds.
In particular no type can occur with multiplicity at least \(\delta D/8\) in both these layers when \(D>10/(\rho\delta)\), since then \(R>8/\delta\).
Setting \(h=0\) in (4) shows that each nonzero solution of the arrow equations has weighted rank
\[
             \sum_u d_u\operatorname{rank}z_u
                      +\sum_v d_v\operatorname{rank}w_v \ \ge R .
             \tag{5}
\]
The equality with the rank in the original problem uses both block diagonality and the surjectivity of the source quotient.

### A weighted bound for paths and cycles

Consider any finite bipartite quiver with all arrows from top to bottom and maximum degree at most two, counting parallel arrows.
Assign each vertex \(i\) an arbitrary positive integer weight \(d_i\).
Let \(U,V\) be two representations with \(\sum_i d_i\dim U_i,\sum_i d_i\dim V_i\le D\).
Their morphisms \(f\) satisfy \(V_a f_i=f_j U_a\) on each arrow \(a:i\rightarrow j\).
If every nonzero morphism has \(\sum_i d_i\operatorname{rank}f_i\ge R\), then for \(R\ge1\)
\[
                     \dim\operatorname{Hom}(U,V)\le4D^2/R .
                     \tag{6}
\]
The following decomposition and cutting argument keeps the weights even when the number of types or their sizes grow with \(D\).

#### Obtaining the needed coordinates

Each component is a path, an isolated vertex or an even cycle, including a pair of parallel arrows.
A path or isolated vertex can be completed to an even cycle by adding vertices of zero dimension and zero arrows.
Choose an alternating coloring of the cycle edges.
After numbering its top and bottom vertices modulo \(m\), let the first color go from \(i\) to \(i\) and the second from \(i\) to \(i+1\).

Take the direct sums of all top and bottom spaces of \(V\) in this component and assemble the arrows of each color into a single map.
These two maps form a rectangular Kronecker pair.
Place an identical copy of the pair at every position around the cycle, using its first map on each first-color arrow and its second map on each second-color arrow.
The resulting representation contains the original as a direct summand.
Indeed at position \(i\) take the original summands labeled \(i\) on both sides.
For each fixed offset \(r\), the summands labeled \(i+r\) form another subrepresentation because the arrows preserve that offset.
Together they give a direct sum over all offsets.

Apply the [finite Kronecker decomposition of C1000](Yin_C_A1000_v1.md#the-finite-labels-and-multiplicities) to the pair before placing the copies, with the [blocks displayed there](Yin_C_A1000_v1.md#the-calculation-on-blocks).
The changes of basis apply simultaneously at each position.
For a rectangular block or a regular block with a nilpotent arrow, the basis vectors of the two spaces form a path under the nonzero entries, alternating between the two arrow colors.
This follows directly from the two shifted identities, or from the identity and the nilpotent Jordan block.
An isolated coordinate is allowed.
After placing the copies the path lifts to disjoint paths.
Starting at any copy of its initial coordinate, each next edge determines a unique copy of the next coordinate, with the inverse rule for moving backwards.
Forgetting the vertex labels of one lifted path and collecting the two colors recovers that single indecomposable Kronecker block.
Consequently the lifted path is indecomposable, since a direct sum splitting would give one of the block.

For a regular block with both arrows invertible, all maps around the cycle are isomorphisms.
Any direct summand of such a representation has this same property, by the two diagonal blocks of each isomorphism.
On an indecomposable summand use bases transported along the cycle minus one edge to make those edge maps identities.
The last map is invertible and can be put in Jordan form by simultaneous similarity at all vertices.
It has a single Jordan block since otherwise the summand would split.
In these coordinates the basis vectors form a sequence of cycles, one per Jordan coordinate.
The distinguished edge has a nonzero diagonal entry on each cycle and one additional entry from a top coordinate to the bottom coordinate on the neighboring cycle for each adjacent pair.

For clarity, these two descriptions cover the indecomposable summands of the original representation itself.
Split it into indecomposables by dimension induction.
For any one of these, say \(C\), the identity of \(C\) is a sum of the maps obtained by including it into the enlarged representation, projecting through each of the summands just described and retracting to \(C\).
At least one composite is invertible.
Indeed each noninvertible endomorphism of \(C\) is nilpotent, since the generalized eigenspaces on the direct sum of the vertices give a splitting if two eigenvalues occur.
A sum of nilpotents has trace zero, whereas the identity has positive trace.
The invertible composite exhibits \(C\) as a direct summand of the indicated piece.
In the path case that piece is already indecomposable, and in the invertible case the argument with transported bases applies to \(C\).
This proof of the required coordinates uses the finite Kronecker list directly, with no bound involving the length of the cycle.

#### Cutting top coordinates

Count a basis coordinate at vertex \(i\) with weight \(d_i\).
For a list of total weight \(W\) form consecutive groups of weight strictly below \(R\) by taking the longest available initial segment each time, using a singleton for a term of weight at least \(R\).
Every pair of consecutive groups has total weight at least \(R\), so there are at most \(2W/R\) boundaries by counting each term at most twice.

On a path apply this rule to its coordinates.
At each boundary delete the top endpoint of the crossing edge.
The retained top coordinates together with all bottom coordinates give a subrepresentation because all arrows start at the top.
The surviving pieces now have weight below \(R\), apart from possible isolated coordinates of weight at least \(R\).

For a sequence of cycles let \(w\) be the weight of a single cycle and \(W\) their total weight.
If \(w<R\), group the whole cycles by the same rule and delete the top endpoint of the one link across each boundary.
If \(w\ge R\), delete the top endpoint of the distinguished edge in every cycle at cost \(W/w\le W/R\) coordinates.
This removes every link and opens the cycles into paths, to which the preceding path rule applies at cost at most \(2W/R\).
Thus over the whole representation we have deleted at most \(3D/R\) top coordinates.

Requiring the image of a morphism to lie in the retained subrepresentation costs at most \(D\) linear conditions per deleted coordinate, by taking the corresponding row of its vertex matrix.
The retained direct summands of weight below \(R\) receive no nonzero map from \(U\).
Indeed composition with the inclusion into \(V\) preserves the weighted rank and gives a contradiction.
There are at most \(D/R\) remaining isolated coordinates of weight \(d_i\ge R\), each receiving a space of maps of dimension at most \(\dim U_i\le D/R\).
The sum \(3D^2/R+(D/R)^2\) is at most \(4D^2/R\) for \(R\ge1\).
This proves (6).

### Applying the bound to extension arrows

One can discard a family of arrows in (4) by imposing
\[
                        Y_a z_u=0,\qquad w_vX_a=0
                        \tag{7}
\]
on each of them.
The two matrices already agree there.
Writing \(x_u=\dim A_{X,u}\), \(y_u=\dim A_{Y,u}\), \(p_v=\dim B_{X,v}\), \(q_v=\dim B_{Y,v}\), the cost for that arrow is at most
\[
                \min\{x_u\operatorname{rank}Y_a,\ q_v\operatorname{rank}X_a\}.
                \tag{8}
\]
For the retained equations replace the target top space at \(u\) by the intersection of the kernels of the discarded \(Y_a\) leaving \(u\), and replace the source bottom space at \(v\) by its quotient by the sum of the images of the discarded \(X_a\) entering \(v\).
Restrict the retained \(Y_a\) to those subspaces and postcompose the retained \(X_a\) with those quotient maps.
These changes give exactly the full morphism space for the retained quiver.
In one direction each \(z_u\) takes values in the indicated subspace and each \(w_v\) factors through the quotient by (7).
In the other direction composition with the inclusions and quotient maps restores (7) and the retained equations.
Ranks are unchanged by these injections on output and surjections on input.
In particular (5) holds for the full morphism space to which we apply (6).

For (2) discard all arrows with \(Y_a=0\) at zero cost.
If \(R\ge1\), add the bound \((D/R)^2\) for \(h\) to (6), obtaining \(5D^2/R\).
For \(R<1\) even the trivial bound \(D^2\) suffices.
For the perturbation assertion let \(Y'\) denote the changed representation.
As in the [rank perturbation argument of C1940](Yin_C_A1940_v1.md#distance-in-rank-to-completely-reducible-pairs), the original intertwiners killed on the left by both changes have codimension at most \(eD\).
Their images lie in the largest submodule \(M\) of \(Y'\) in the common kernel, and conversely every map into \(M\) gives such an original intertwiner.
Use \(M\cap B_{Y'}\) for its bottom layer and the image in \(A_{Y'}\) for the top.
The inclusion induces injections on both layers, so its arrow equation (4) implies that each coefficient zero in \(Y'\) is also zero on \(M\).
Here the calculation of the upper triangular maps applies to any map preserving the two filtrations.
Thus \(M\) satisfies the same degree bound and (1) holds for all maps into it.
Applying (2) gives the claimed perturbation estimate.
To exchange the two ends transpose the generator matrices and the intertwiner.
In (3) reverse the order of the two dual layers after transposing.
The new section difference is \(-L^{\mathsf T}\), and transposing the single-generator intertwiner spaces gives the corresponding spaces for the new simples in reverse order.
The latter are simple since the annihilator of an invariant subspace for the transposes is invariant for the originals.
Thus transposed extension bases preserve the degrees with reversed arrows.

For the simultaneous rank assertion put \(\epsilon=\delta/8\).
First impose \(z_u=0\) whenever \(\min(x_u,y_u)<\epsilon D\), and \(w_v=0\) whenever \(\min(p_v,q_v)<\epsilon D\).
This costs at most
\[
          \epsilon D\left(\sum_u(x_u+y_u)+\sum_v(p_v+q_v)\right)
             \le 2\epsilon D^2 .
\]
On every arrow incident to a vertex removed this way, (7) now holds by (4).
Delete those vertices, with the same restrictions and quotients as above at their retained neighbors.
Conversely all solutions of the retained system lift by zero at the removed vertices, so (5) still applies.

Let \(H,K\) be the remaining sets of top and bottom vertices.
Since every retained source multiplicity before the quotients is at least \(\epsilon D\), we have
\(\sum_{u\in H}d_u+\sum_{v\in K}d_v\le1/\epsilon\).
The number of possible arrows is bounded by
\[
      \sum_{u\in H,v\in K}\dim W_{vu}
          \le\left(\sum_{u\in H}d_u\right)\left(\sum_{v\in K}d_v\right)
          \le 1/(4\epsilon^2).
\]
Discard all remaining arrows for which either original matrix has rank below \(\delta\epsilon^2 D\).
Restrictions and quotients do not increase those ranks.
Thus by (8) the new cost is at most \(\delta D^2/4\).
If the remaining graph had maximum degree at most two, (6) and the bound on \(h\) would give
\[
                \dim\operatorname{Hom}_\Gamma(X,Y)
                      \le \delta D^2/2 +5D/\rho < \delta D^2 .
\]
This proves the asserted three incident arrows and the two rank thresholds, without choosing an arrow basis after seeing the maps.

### Three parallel arrows

Let \(S\) be the zero-sum subspace of the permutation representation on five letters for
\[
                     s=(1\,2)(3\,4),\qquad t=(1\,3\,5).
\]
The product \(st=(1\,4\,3\,5\,2)\), acting with \(t\) first, is transitive.
The stabilizer of \(2\) contains \(t\) and its conjugate by \((st)^3\), whose fixed letters are \(2,3\).
Their two three-cycles act transitively on the other four letters.
Thus the permutation group is doubly transitive and every commuting matrix has constant diagonal and constant off-diagonal entries.
The action is unitary, so an invariant subspace of \(S\) gives a commuting orthogonal projection on the full permutation space.
Its restriction to \(S\) must be scalar by the preceding two orbits.
Hence \(S\) is simple.

Put \(T=S\) as vector spaces and multiply the action of \(t\) on \(T\) by \(\omega=\exp(2\pi\mathrm i/3)\), keeping the same action of \(s\).
Then \(T\) is simple as well.
The multiplicities of \(1,-1\) for \(s\) on both modules are \(2,2\).
Those of \(1,\omega,\omega^2\) for \(t\) are \(2,1,1\) on \(S\) and \(1,2,1\) on \(T\), so the simples are distinct.
There are exactly three available arrows from \(S\) to \(T\).
Indeed the two single-generator intertwiner spaces have dimensions \(8\) and \(5\) by the matching eigenspaces, and their intersection is zero.
Thus \(\dim W_{TS}=16-8-5=3\).

For any pair \(P,Q\) of \(D\)-square matrices use (3) with top \(S\otimes\mathbb C^D\), bottom \(T\otimes\mathbb C^D\), and the three arrow matrices
\[
                         cI,\quad cP,\quad cQ
                         \qquad(c>0).
                         \tag{9}
\]
Use the same basis of \(W_{TS}\) and the same \(c\) for every member of an array.
The bottom is exactly the sum of all simple submodules.
Indeed a simple submodule projecting nontrivially to the top would have type \(S\).
For its inclusion use (4) with source bottom zero.
The first arrow gives \(cz=0\), contradicting that projection.
The bottom is also exactly the radical.
Any map to a simple nonzero on the bottom would have target type \(T\).
For such a map with target top zero, the first arrow forces \(cw=0\).
Thus the bottom is killed by all maps to simples and the semisimple quotient detects every vector outside it.

It follows that any intertwiner of these representations preserves the bottom.
In (4) the independent upper right entry vanishes since \(S,T\) are distinct.
The first arrow forces the two multiplicity maps to coincide, say with \(Z\).
If the source pair is \(\widetilde P,\widetilde Q\), the two other equations read
\[
                         PZ=Z\widetilde P,\qquad QZ=Z\widetilde Q.
\]
Every such \(Z\) works, and the rank on the representation of size \(8D\) is \(8\operatorname{rank}Z\).
In particular the zero diagonal, individual relative rank lower bound and length are preserved, and a normalized Hom gap \(\delta\) becomes \(\delta/64\).
The representation at \(c=0\) is the amplification of a fixed unitary representation with finite image, since both factors come from permutations and scalar cube roots.
For any finite list we can make the generators in (3) arbitrarily close to that pair by using one sufficiently small positive \(c\).

Start now with the order pairs in [C1940](Yin_C_A1940_v1.md#three-common-coordinates).
For each of those pairs every nonzero scalar triple \((x,y,z)\) gives \(\operatorname{rank}(xI+yP+zQ)\ge D/3\) by the [plane calculation there](Yin_C_A1940_v1.md#restriction-to-a-scalar-subspace-in-three-coordinates).
Hence every nonzero linear combination of the arrows in (9) has rank at least \(D/3\), including after any change of extension basis.
All the hypotheses just used are simultaneous on the same list.
Consequently the finite matrix length question survives even when every representation has exactly these two layers, these two fixed simple types and all three directions of such large rank.

### Sharp order and unresolved step

The linear dependence on \(D\) in (2) is needed even for two parallel arrows and equal sizes with a zero diagonal.
In (3) use the same \(S,T\) and set the third arrow to zero.
For an integer \(m\ge1\) take as source multiplicity spaces the polynomials of degree below \(m\) at the top and below \(m+1\) at the bottom, with maps \(p\mapsto p\) and \(p\mapsto xp\).
Take the same target construction using \(2m\).
The bottom is again the sum of the simple submodules by injectivity of the first arrow, so (4) applies and \(h=0\).
The equations imply \(w(x^j)=z(x^j)\) for \(0\le j<m\) and \(w(x^{j+1})=xz(x^j)\) for these same \(j\).
Consequently both maps multiply by the polynomial \(z(1)\), of degree at most \(m\) from the image of \(x^{m-1}\).
Every such polynomial works.
This gives a Hom space of dimension \(m+1\) with all nonzero maps injective, for source size \(4(2m+1)\) and target size \(D=4(4m+1)\).
To obtain two indices of equal sizes denote these modules by \(X^+,Y^+\).
Multiply the action of \(s\) on each by \(-1\) to obtain \(X^-,Y^-\), with the same Hom calculation since both sides change by the same sign.
The degree condition persists since changing both signs preserves the single-generator intertwiner spaces.
On the simple layers of the plus modules, \((st)^5\) acts by \(1\) on \(S\) and by \(\omega^5\) on \(T\).
On the minus modules these eigenvalues have opposite signs.
The spectra of \((st)^5\) on the plus and minus modules are therefore disjoint by triangularity, so every intertwiner between opposite signs vanishes by generalized eigenspaces.
Pad \(X^\pm\) with \(8m\) copies of the trivial representation to obtain sources of dimension \(D\).
This adds no maps to either target because all simple submodules of each target have dimension four.
Use targets \(Y^+,Y^-\) in that order and the padded sources in the reverse order of signs.
The diagonal is zero and each off-diagonal Hom space has dimension \(m+1\), with all nonzero maps of rank \(4(2m+1)>D/2\).
Here the normalized gap tends to zero.

The proof of (6) cuts coordinates using the two alternating colors.
For three arrows in (9), retaining the first arrow identifies the two vertex maps and leaves two unrestricted matrix equations on one map.
No bound on the number of indices for that system follows from the path decomposition.
A further test would have to use compatibility across different pairs of indices in this three-arrow case, or exhibit arrays of unbounded length there.
The argument does not decide the general length question or deletion in A0003.

## Current assessment

[Selected decision](#decision-reviewed-extension-arrows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:43 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Linear bound with perturbations, the three incident arrows with large ranks on both sides, the two fixed simple types and the sharp order at two indices. |
| argument | [Argument](#argument) | The exact morphism spaces on the two layers, weighted path and cycle argument, deletion costs, finite image examples and preservation of the order pair test. |
| dependency | [C1940](Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Order pairs, high individual ranks and plane bound in the reduction, elementary complement and perturbation arguments. |
| dependency | [C1000](Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | Finite indecomposable Kronecker block list for the two colors. |
| support | [C541](Yin_C_A0541_v1.md#scope-of-the-comparison) | Origin of the ordinary tensor comparison, without use of its conclusions. |

### Decision reviewed-extension-arrows

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:49 |
| status | proved |
| reason | I accept the proof after R1933. The lower bound on every nonzero arrow direction in the three-arrow construction uses the plane test for the order pairs produced by C1940. The comparison remains open for general three-arrow data. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Linear bound with perturbations, the three incident arrows with large ranks on both sides, the two fixed simple types and the sharp order at two indices. |
| argument | [Argument](#argument) | The exact morphism spaces on the two layers, weighted path and cycle argument, deletion costs, finite image examples and preservation of the order pair test. |
| dependency | [C1940](Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Order pairs, high individual ranks and plane bound in the reduction, elementary complement and perturbation arguments. |
| dependency | [C1000](Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | Finite indecomposable Kronecker block list for the two colors. |
| support | [C541](Yin_C_A0541_v1.md#scope-of-the-comparison) | Origin of the ordinary tensor comparison, without use of its conclusions. |
| review | [R1933](../audits/reviews/Yin_R_A1933_v1.md#finding) | Independent verification of the full statement and argument, both examples, all extension bases and the two input scopes. |
