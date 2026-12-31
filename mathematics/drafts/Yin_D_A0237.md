---
author: Yin
---

# Extreme coefficients of the magnetic determinant on a graph cover

On 30 December 2026 UTC I continued A0006 v2 on S49 with the graphs of BLT26, arXiv:2609.36341v1.
Theorem 1.1 on p. 2 gives the atoms and a logarithmic Hölder estimate on the continuous part for regular covers lying above the maximal abelian cover.
I ask for the integral of the logarithm and the determinant sign for all weighted matrices of this form.
The closest local tests are C512, C2447 and C2465.
The two orientations of one edge now carry reciprocal phases, so backtracking terms can tie even when every independent cycle has its own character.
The second case in Section 6.1 of BLT26 suggests a constant determinant calculation.
I aim to get the determinant there directly by an inverse matrix calculation.

Take a finite graph with loops and multiple edges allowed, a real diagonal part and a complex weight on each oriented edge with conjugation under reversal.
In the scalar model multiply one orientation of each edge by its own Haar circle variable and the other by the inverse.
In a tracial unitary model replace each phase by any unitary with the adjoint on reversal.
For a lower determinant bound assume the tracial spectral law unchanged on multiplying the individual unitaries by arbitrary phases.
This holds for covers as above because the directed counts in every lifted closed walk vanish on every edge.
If the determinant of a principal submatrix in scalar phases has a nonzero vertex coefficient, consider the monomial giving that vertex.
It consists of oriented disjoint cycles with all other cycles paired into reversals or diagonal terms in the coefficient.
After deleting the indicated vertices the remaining determinant is constant and nonzero.
Otherwise a nontrivial exponent and its opposite on the complement would split the proposed vertex as a midpoint.
Using a character positive on the oriented cycle edges and zero elsewhere, divide out the top row heights.
The leading operator is triangular with cycle pivots and this complementary graph.
The logarithmic constant coefficient argument in C513 now gives a lower bound by the logarithm of the absolute vertex coefficient if the constant case lifts.
The same applies at every real spectral parameter.

## The possible kernel

At generic phases the kernel has constant dimension.
The compression of every derivative along an individual phase to the kernel is zero by differentiating the kernel equation.
Let \(Y\) be the vertices with a nonzero coordinate in some kernel vector.
Choose a generic vector on that space so it has no zero coordinates there.
The derivative along any edge inside \(Y\) forces the product of its phase and coefficient and the two endpoint values with one conjugated to be real.
Multiplication around any cycle is impossible by phase independence.
Hence the induced graph on \(Y\) is a forest.
Gauge the phases away on that forest, including in the unitary model.
Each component has a null vector with every coordinate nonzero and hence simple zero by the leaf equations or the edge equations for two null vectors.
The kernel now corresponds to the kernel of a rectangular boundary matrix from these one-dimensional spaces to the adjacent outside vertices.
The edge variables on that boundary are independent.
Its generic columns allow a null vector with every coordinate nonzero.
A maximum matching must cover the boundary rows, since an unmatched row forces a proper set of row neighbors on which the equations have only zero solution by matching.
Equivalently delete a minimal row set violating Hall and use the square nonsingular submatrix left by dropping one of these rows.
The resulting deficiency of this boundary matrix is a lower bound on nullity for every unitary lift, by dimension.
For the opposite bound use a full-rank scalar principal submatrix and the determinant argument above.

## Constant nonzero determinant

Write \(B\) for the scalar matrix and \(C=B^{-1}\).
If \(C_{jj}=0\) identically then deletion of \(j\) gives a kernel of dimension one.
Use its generic support \(Y\) as above.
The number of tree components equals the number of boundary vertices including \(j\), since the extra row at \(j\) kills the one-dimensional kernel.
Split off the complement of the zero mode on each tree.
The remaining boundary matrix \(D\) to those vertices is square.
By block elimination the absolute full determinant is the product of the nonsingular tree determinants on the complementary subspaces, \(|\det D|^2\), and the absolute determinant on the vertices left after removing \(Y\) and its boundary.
These factors are all units of the Laurent polynomial ring.
In particular \(\det D\) is a monomial and there is only one matching on the boundary.
This gives a triangular unitary lift and induction, with the same determinant and an inverse over words.

Otherwise every diagonal entry of \(C\) is generically nonzero.
Loops are impossible by differentiating the constant determinant.
At any vertex \(j\) write \(H\) for the inverse of the deletion.
The Schur complement at that deletion is independent of every phase incident at \(j\).
Consequently \(H_{ik}=0\) for distinct neighbors \(i,k\) of \(j\).
Moreover \(H_{ii}\ne0\) there, since otherwise the entire \(i\)-th row of \(H\) to the neighbors vanishes, and the block inverse formula gives \(C_{ii}=0\).
Parallel edges to the same neighbor are excluded by their independent phases in the same Schur complement.
Assign to each vertex \(p\ne j\) the set of neighbors \(i\) of \(j\) with \(H_{ip}\ne0\) as a rational function.
Each neighbor starts with just its own label.
Differentiating \(H_{ik}=0\) for distinct neighbors along an edge \(p,q\) shows that a singleton label at \(p\) forces at most that label at \(q\).
If \(q\) has no label then \(H_{qq}=C_{qq}\ne0\), while differentiating \(H_{iq}=0\) on this same edge gives a contradiction.
Thus all vertices reachable from a neighbor retain its singleton label.
No component of the deletion contains two neighbors.
This holds at every \(j\), so the graph is a forest, proving the remaining constant case.

Treat fixed complex weights first, then ask for uniform complexity when the graph and integral entries vary under fixed budgets, with a bound on the whole continuous logarithmic potential.
Check the exact dependence of the constant term proof on independent characters and on the voltage model of BLT26 before applying it.

## Uniform logarithmic integral of the continuous part

On 31 December 2026 UTC I found a way to control energies near a rank drop in the magnetic matrix.
A vertex that works at the limiting energy might no longer be a vertex when the energy moves.
Merely using the nearby vertex coefficients can lose a multiple of the logarithm of the distance, even when the limiting matrix has no kernel.

At a fixed center \(\lambda_0\) use the kernel support \(Y\) and tree coordinates of the magnetic calculation.
Let \(m\) be the number of trees, \(r\) the size of the boundary, and \(d=m-r\) the trace of the atom.
At energy \(\lambda_0+\delta\), multiply the rows and columns on the tree null lines by \(|\delta|^{-1/2}\) and those on the boundary by \(|\delta|^{1/2}\).
The logarithm changes by exactly \(-d\log|\delta|\).
The limit on these two spaces is
\[
                        \begin{pmatrix}
                           \mp I_m &D^*\\ D&0
                        \end{pmatrix}
\]
according to the sign of \(\delta\).
The remaining blocks are the invertible tree restrictions and the graph outside the forest and the boundary.
This outside graph is generically invertible since any kernel there could be extended by solving the boundary rows, contradicting the definition of the generic support.
The first block is generically invertible by the full row rank of \(D\).
Each boundary term uses a distinct edge phase times a unitary word in the trees, so this block too has a separate variable per edge.
The two graphs need no tree variables for the analytic deformation.

In the limiting matrix apply the oriented cycle deformation for a vertex in each graph.
At zero there is an inverse bounded uniformly in all unitary evaluations.
For small nonzero \(\delta\) the same deformation on the scaled matrix may have new negative powers, but at a sufficiently small fixed positive radius \(s\) the deformed limit is still uniformly invertible.
The scaled matrices converge there in norm uniformly in all evaluations.
Clear the finitely many negative powers by multiplying every row by the same \(z^a\).
This only costs a fixed term at \(s\) and preserves the boundary norms on the circle.
The subharmonic trace estimate at \(s\) gives the desired lower bound by constancy of its boundary values under the original closed walk hypothesis.
Alternatively take circular averages at \(s\).
For \(d=0\) there is no scaling.
For \(d>0\) set the exact center aside and use its already established omitted logarithm.
Subtracting the finitely many other atoms now gives a uniform lower bound for the continuous logarithm over a neighborhood of each real center, then globally by compactness and the common norm bound.
Check whether the same argument controls the logarithms for arbitrary evaluations averaged over phases without (2), and whether the finite graph constants can be made effective.
