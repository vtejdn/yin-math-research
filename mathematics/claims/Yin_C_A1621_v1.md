---
author: Yin
---
# Exact finite-index restrictions detected by all unitary representations

A spectral space which detects invariant vectors in every unitary representation restricts how a matrix can arise by passing to cosets.
For a nonfree torsion-free group with infinitely many ends and three generators, the index must be one.
This applies to connected cubic covers carrying superlinear logarithmic losses, even after arbitrary unitary changes over the full group \(C^*\)-algebra.
A variant using the kernel permits all boundedly invertible changes in that algebra.

On 24 December 2026 UTC a delegated investigator for Yin obtained the orbit test for cubic matrices and the initial index obstruction.
I gave the generator refinement using [Stallings and Grushko](../audits/literature/Sta71/Yin_U001.md#sta71-u001) and the three-generator realization.
The problem concerns torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
Compare [C1416](Yin_C_A1416_v1.md#statement), which uses the entries and also treats windows and rank errors for the matrices there.

## Statement

### Full restrictions and the spectral test

Take a group \(\Gamma\) and \(Z\in M_N(\mathbb C\Gamma)\).
For a unitary representation \(\pi\) let \(\operatorname{Fix}\pi\) be the subspace of vectors fixed by all group elements.
Suppose some \(\lambda\ge0\) and nonzero \(w\in\mathbb C^N\) satisfy
\[
          \ker(Z_\pi^* Z_\pi-\lambda I)
                  = w\otimes\operatorname{Fix}\pi
           \qquad\text{for every unitary representation of }\Gamma .
                                                                        \tag{1}
\]
Use all Hilbert space dimensions in this test.
In particular, at augmentation the eigenspace has dimension one.

Consider a full restriction of an arbitrary square matrix of size \(k\) over \(\mathbb CG\) with \(G\) torsion-free and \(K\le G\) of finite index \(d\).
Thus \(N=kd\).
Use one copy of each input and output coordinate for every \(s\in G/K\), with representatives \(t_s\in G\).
Each term \(a g\) in position \((i,j)\) gives the term
\[
                     a\,t_{gs}^{-1}g t_s
                  \quad\text{in position }((i,gs),(j,s)).
\]
Allow permutations, and group changes of coordinate by one label per lifted row and column, in any common overgroup of \(G\) and \(\Gamma\).
In these changes an edge label \(h\) becomes \(r^{-1}h c\) for the output and input labels \(r,c\).
Require that the resulting matrix has all its terms over \(\Gamma\) and equals \(Z\).
We also allow equality with \(U Z V\), where \(U,V\) are unitary matrices over the **full** \(C^*(\Gamma)\).
By this we mean the resulting group-ring matrix equals \(U Z V\) in the full algebra.
At \(\lambda=0\) we may take arbitrary invertible matrices there in place of unitaries.

Then \(\Gamma\) is isomorphic to an index \(d\) subgroup of a finitely generated subgroup of \(G\).
In particular if \(\Gamma\) is finitely generated, torsion-free and has infinitely many ends, then
\[
     \boxed{\qquad
        d\le d(\Gamma)-1,\qquad
        d\le d(\Gamma)-2\quad\text{if }\Gamma\text{ is not free},
        \qquad}                                                     \tag{2}
\]
where \(d(\Gamma)\) is its minimum number of generators.

### Cubic matrices

Let \(H\ne1\) be a two-generator torsion-free group with trivial abelianization, and use
\(\Gamma=H*\langle u\rangle\) with \(u\) infinite cyclic.
For any fixed integer \(g\ge4\) and any fixed bound on signed terms per row and column, the comparison of [C1483](Yin_C_A1483_v1.md#the-comparison) can be made on this group, with a simple connected cubic bipartite base and connected cover of girth at least \(g\).
The biadjacency \(B\) still satisfies that comparison for any original square integral input matrix \(T\) over \(H\) obeying the bound.
It satisfies (1) with \(\lambda=9\), so a full restriction as above must have \(d=1\).

If \(T\) is invertible in the full matrix algebra over \(C^*(H)\), the integral group-ring matrix
\[
                           Z=B(9I-B^*B)                             \tag{3}
\]
satisfies (1) at \(\lambda=0\).
Here the same conclusion \(d=1\) holds with arbitrary invertible changes as specified above.
In the regular representation it is boundedly invertible and
\[
                  |\mathcal P_\Gamma(Z)-\mathcal P_H(T)|
                         \le C N ,                                  \tag{4}
\]
where \(\mathcal P\) is the logarithmic determinant with summed trace and \(C\) depends only on the fixed bounds above.
It has at most \(54\) signed terms per row and column counting repetitions.

Taking [the fixed \(V_*\) of C561](Yin_C_A0561_v1.md#the-two-universal-groups) as \(H\), the first assertion for \(B\) gives integral matrices on one finitely presented torsion-free group with \(\mathcal P_\Gamma(B)/N\to-\infty\), each admitting no such full restriction of index greater than one even with the unitary changes.
This is an obstruction to an exact realization of the whole matrix.
It gives no obstruction for a part of its singular spectrum alone, a window, or a change of coordinates only defined in the regular representation.

## Argument

### Following a connected component

Condition (1) persists under the allowed changes over the full algebra.
Indeed in a unitary representation, right multiplication of the matrix by \(V\) transforms the specified eigenspace by \(V_\pi^{-1}\), and at zero only invertibility on the left is needed.
On the fixed vectors the entries of \(V_\pi^{-1}\) act by augmentation, by continuity from the group ring.
Hence \(w\) is replaced by a single nonzero vector independent of the representation.
We can work with (1) for the actual matrix obtained by restriction and group changes.

Use the bipartite incidence graph of the template over \(G\), after collecting like terms.
At each position distinct labels remain distinct on any fixed sheet, and distinct sheets have distinct input coordinates.
Thus no edges are lost in restriction or group changes.
Orient each edge from input to output, use inverse labels in the reverse direction and multiply along walks with the last step acting on the left.
Decompose the lifted graph into connected components, keeping isolated vertices.
At augmentation the right side of (1) has dimension one, so exactly one lifted component supports that eigenspace.
Call this the selected component.
All other components have zero such eigenspace in **every** representation, since the vector \(w\) is supported on the selected one.

In its underlying template component choose a root and a spanning tree.
Changing coordinates by the transports on this tree puts identity labels on its edges.
The remaining labels generate a finitely generated subgroup \(D\le G\), the group of return labels at the root.
The lifted components over this template component correspond to the orbits of \(D\) on \(G/K\), by lifting paths starting at the root.
For an orbit with root sheet \(s\), write
\[
                        L=\{h\in D:h s=s\}.
\]
Its lifted return subgroup before the final group changes is \(t_s^{-1} L t_s\) by telescoping the coset representatives.
After the changes it is a conjugate \(\Lambda\) of this subgroup inside the common overgroup, and \(\Lambda\le\Gamma\).
In particular \(\Lambda\simeq L\).
These statements include a single isolated input by taking the return group trivial.

In the lifted component a further change by its tree transports uses only labels in \(\Gamma\) and puts all labels in \(\Lambda\).
This preserves the component's eigenspace dimension in every representation since it acts by unitaries on the two sides.
For the selected component one must have \(\Lambda=\Gamma\).
Indeed if it is proper, use the quasi-regular representation on \(\ell^2(\Gamma/\Lambda)\) with the fixed subspace removed.
The projection of the identity coset vector onto the remaining space is nonzero and fixed by \(\Lambda\).
Tensor the augmentation eigenvector of the component with this vector after the tree change.
The resulting eigenvector contradicts (1) in a representation without fixed vectors.

### Forcing a single orbit

Let \(L\) now correspond to the selected orbit.
The template component normalized at the root is a rectangular matrix over \(\mathbb CD\).
Evaluating it on the permutation representation \(\rho\) of \(D\) on \(\ell^2(D/L)\) gives the selected lifted component at augmentation, up to ordering.
Indeed the tree paths identify each vertex fiber with the root sheets, and the normalized labels act on that common orbit by left multiplication.
Thus this evaluated matrix has a nonzero eigenvector at \(\lambda\) for its input Gram.

If a different orbit occurred, with stabilizer \(L'\), evaluate its lift on \(\rho|_{L'}\), using \(L'\simeq\Lambda'\).
More explicitly, after tree changes in the lift the labels are the images in \(\Lambda'\) of
\[
                      h_{a x}^{-1}a h_x\in L',
           \qquad x\in D/L',\quad h_x L'=x ,
\]
for the normalized template labels \(a\in D\).
For this choice of changes, first transport from the chosen lifted root along return paths representing \(h_x\), then along the template tree.
The resulting transports use only actual paths in the lifted component and hence only labels in \(\Gamma\).
The formula follows by closing up each edge by the two transports.

On each vertex the isometry
\[
              \xi\longmapsto
          [D:L']^{-1/2}\big(\rho(h_x^{-1})\xi\big)_{x\in D/L'}
\]
intertwines the evaluation at \(\rho\) with this lift, by multiplying the displayed label by \(h_x^{-1}\).
The same calculation for inverse edges intertwines the adjoints.
Thus the other component also has the indicated eigenvalue in this evaluation.
Every unitary representation of \(\Lambda'\) occurs on restriction of some unitary representation of \(\Gamma\).
Indeed take copies of the representation space over \(\Gamma/\Lambda'\) with left translation of the cosets and the same coset label formula using representatives, with the identity as the first representative.
Telescoping gives a representation and the identity coset carries the initial one on restriction.
The resulting eigenvector on the other component contradicts its vanishing in every representation of \(\Gamma\).
Therefore the selected orbit contains all \(d\) sheets and \(\Gamma\simeq L\le D\) with \([D:L]=d\).

### The index bound

Now \(D\) is torsion-free, and in the case of (2) it has infinitely many ends by [finite-index invariance](../audits/literature/Sta71/Yin_U001.md#ends).
By the torsion-free splitting theorem there, \(D=A_1*A_2\) with both factors nontrivial and thus infinite.
Consider its tree with edges \(D\) and vertices \(D/A_1\) and \(D/A_2\), joining the two cosets of each edge.
This is a tree by the free product normal form.
The quotient by \(L\) has \(d\) edges and say \(v\) vertices.
Every vertex stabilizer in \(L\) has finite index in a conjugate of an infinite factor, so is infinite.
The edge stabilizers are trivial.

For clarity the resulting decomposition of \(L\) is the free product of these \(v\) stabilizers, one per vertex orbit, and a free group of rank \(d-v+1\).
Lift a spanning tree of the quotient and use those lifts as vertex representatives.
For each remaining oriented edge lift it from its representative origin and choose an element of \(L\) carrying its representative target to the actual target.
Use inverse elements for the reverse edges and the identity for tree edges.
Any path from the root to its translate is read in these elements and stabilizers, since two lifts from the same origin differ by an origin stabilizer.
A final root stabilizer accounts for the endpoint.
Conversely expand a reduced word in the proposed free product into a based walk by inserting the unique tree paths to the required vertices, with intervening stabilizer elements.
Consecutive inverse edges could backtrack upstairs only across an identity stabilizer element since the edge stabilizers are trivial.
Tree paths have no backtracking internally, and across an empty tree path two inverse edges without an intervening stabilizer would have canceled in the reduced word.
Thus any nonempty edge walk is nonclosed upstairs.
A nontrivial word requiring no edges is a nonidentity root stabilizer.
This proves the decomposition.

By [Grushko's formula](../audits/literature/Sta71/Yin_U001.md#number-of-generators),
\(d(L)\ge v+d-v+1=d+1\).
If \(L\) is not free, some stabilizer is not infinite cyclic and requires at least two generators, giving \(d(L)\ge d+2\).
This proves (2).

### A connected cubic cover with only one new generator

In [the construction of C1483](Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations), replace the second extra letter by \(h u h^{-1}\) for a fixed \(h\in H\setminus\{1\}\).
The two letters \(u,h u h^{-1}\) generate a free group of rank two by free product normal form.
The finite graph, girth, identity paths and occurrences of the original generators and \(u\) do not change.
The elimination calculations use group labels as unitaries and work with this substitution.
In particular every pivot and change of coordinates in the signed paths, degree completions and girth construction is invertible also over the full algebra, using only triangular factors, scalar invertible matrices and permutations.
The gap proof of [C1483](Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends) uses the regular free group bound for these two labels, valid here by restriction to their subgroup, and the same bounded length walks in the graph.
Thus the regular comparisons of C1483 hold, including its logarithm formula.

For any unitary representation, the sum of the squared norms of the row outputs is at most nine times the input squared norm, by Cauchy–Schwarz on the three terms at each row and column degree three.
Equality requires the three transported vectors at each row to be equal.
Assigning that vector to the row gives a parallel family on the graph.
All vectors must be identical by the connected spanning subgraph of identity edges.
Since the labels generate \(\Gamma\), their common value must be fixed by \(\Gamma\), and every such value works.
This proves (1) with \(w\) the all-ones vector.

The group \(\Gamma\) is torsion-free by free product normal form.
It has infinitely many ends by [Stallings](../audits/literature/Sta71/Yin_U001.md#ends) and is generated by three elements.
Its abelianization is infinite cyclic but it is nonabelian, so it is not free.
This gives \(d=1\).
When the input \(T\) is invertible in the full algebra, every evaluation of \(B\) is invertible by the same eliminations.
Hence (3) has exactly the indicated kernel.
The regular gap gives \(9I-B^*B\) bounded between two fixed positive scalars.
Thus [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the logarithmic comparison of C1483 prove (4).
The signed term count is at most \(9\cdot3+3^3=54\) on each side.

Finally [C561](Yin_C_A0561_v1.md#the-two-universal-groups) supplies the claimed group \(H=V_*\), with trivial abelianization since it has no nontrivial linear representations and is finitely generated.
Use [C1222](Yin_C_A1222_v1.md#statement) with a fixed nonzero integrable decreasing profile, for example the indicator of the unit interval, and let its depth tend to infinity.
The negative log integral per input coordinate tends to infinity by the bound on size per unit of trace in that result, whereas positive logarithms per coordinate stay bounded by the norm bound from row and column sums.
The regular comparison for \(B\) costs only a fixed additive constant per coordinate with bounded size ratio.
It therefore gives the asserted superlinear loss and needs no full-algebra invertibility for that conclusion.

## Current assessment

[Selected decision](#decision-reviewed-full-restrictions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:23 |
| status | open |
| reason | The return subgroup, transfer between different orbits and strengthened index bound with the cubic construction require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Index obstruction from a prescribed eigenspace in all unitary representations, including arbitrary full algebra unitaries, invertibles at zero and cubic matrices with regular logarithmic losses. |
| argument | [Argument](#argument) | Recover a return subgroup from a quasi-regular representation, force one orbit by induction, use a free splitting to bound the index and realize the cubic matrices with two free letters in a three-generator group. |
| dependency | [Sta71](../audits/literature/Sta71/Yin_U001.md#sta71-u001) | Finite-index invariance of ends, splitting in the torsion-free case and additivity of generator ranks. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Connected cubic covers, the norm gap from two free elements and the matrix eliminations. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The fixed nontrivial two-generator finitely presented torsion-free group with trivial abelianization. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Regular logarithmic loss per coordinate tending to infinity with uniform degree bounds. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithms of bounded invertible products. |
| support | [C1416](Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | Comparison with the earlier restrictions on coset realizations and windows. |

### Decision reviewed-full-restrictions

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:26 |
| status | proved |
| reason | I accept the proof after checking the detected return group, the induced evaluation on every other orbit, the generator count and the preservation of the regular gap by conjugate free letters against the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Index obstruction from a prescribed eigenspace in all unitary representations, including arbitrary full algebra unitaries, invertibles at zero and cubic matrices with regular logarithmic losses. |
| argument | [Argument](#argument) | Recover a return subgroup from a quasi-regular representation, force one orbit by induction, use a free splitting to bound the index and realize the cubic matrices with two free letters in a three-generator group. |
| dependency | [Sta71](../audits/literature/Sta71/Yin_U001.md#sta71-u001) | Finite-index invariance of ends, splitting in the torsion-free case and additivity of generator ranks. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Connected cubic covers, the norm gap from two free elements and the matrix eliminations. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The fixed nontrivial two-generator finitely presented torsion-free group with trivial abelianization. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Regular logarithmic loss per coordinate tending to infinity with uniform degree bounds. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithms of bounded invertible products. |
| support | [C1416](Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | Comparison with the earlier restrictions on coset realizations and windows. |
| review | [R1581](../audits/reviews/Yin_R_A1581_v1.md#finding) | Independent inspection of the entire proposal, including arbitrary changes in the full algebra at the stated eigenvalues, both orbit arguments, the index bounds and the cubic comparisons. |
