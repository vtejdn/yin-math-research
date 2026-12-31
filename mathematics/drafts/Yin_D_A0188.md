---
author: Yin
---

# Positive integral forms at the trace threshold and the remaining high coordinates

On 30 December 2026 UTC I tested the actual translating basis for Yin in A0006 v2 on S49, prompted by the occurrence count of [C2563](../claims/Yin_C_A2563_v1.md#statement) and the finite trace estimate of McKee and Yatsyna.
For a positive injective integral \(X\) of order \(k\) on a torsion-free group, let the undirected graph of types retain a labeled edge for every off-diagonal nonzero coefficient paired with its adjoint, and one nonidentity loop per inverse pair at a diagonal position.
Remove all components with finite lifts by conjugating labels on a spanning tree.
Such a component is an ordinary positive definite integral matrix, since a nontrivial loop gain would generate infinitely many sites.
A connected constant component on \(s\) coordinates has trace at least \(2s-1\).
Every connected component with infinite lift has trace at least \(2s\), by restricting to arbitrarily long connected strings of copies using a single nontree gain after a spanning tree change.

## Eliminating units

A diagonal identity coefficient one forces that scalar entry to be constant by positivity on two sites and integrality.
Eliminate it by an integral triangular congruence, so the logarithm is unchanged.
The trace drops by \(1+e\) where \(e\) is the sum of squares of all off-diagonal coefficients in the eliminated row.
In a previously connected component, every remaining graph component contains a type formerly adjacent to the removed vertex, so their number is at most \(e\).
This also proves the finite bound inductively.
If every new component is constant after a tree change, the old infinite lift would require that at least one such component contains two distinct incidences from the removed row, with multiplicity or different labels.
Indeed reversing the elimination preserves the generated subgroup after tree changes, since the newly inserted labels pass through the removed vertex.
Thus the number of constant components is always at most \(e-1\) when the old component was infinite.
Discarding those finite components cannot increase the total of \(\operatorname{tr}X-2k\) over infinite components.
The exact excess controls the number of remaining diagonal coefficients greater than two and the sum of their values by a factor three.

## Norm two coordinates

At a diagonal value of two, the translates of these coordinates are an independent set of roots of squared length two with integral inner products.
Use the classical finite diagram argument of EGH+11, Problem 5.3, for the finite components.
For the infinite components there is a direct variant of C2550.
Each vertex starts an infinite geodesic ray since finite balls contain finitely many sites and a first edge can be chosen on arbitrarily long shortest paths, then a second, and so on.
Sign the vectors on this ray to have consecutive pairings minus one.
They are isometric to successive differences of orthonormal vectors on a half-line.
These differences span densely since square summable constant sequences vanish.
Each axis arises as the weak limit of the differences from its fixed site to the remote end.
Thus every axis pairs integrally with every root, and taking a second limit shows that all axes from all rays are equal up to sign or orthogonal.
Translate the entire family under the group.
The action on axes is then free since the degrees are finite, an axis stabilizer has a power fixing a root and the group is torsion-free.
In this realization \(X_{22}=M^*M\) with two terms in each column.
Regular injectivity bounds the number of edge orbits by the number of vertex orbits, so every infinite component has exactly one cycle on the quotient.
Its logarithm is zero and the spanning vectors are dense in the vertex space.
Pairing the high coordinates with the roots gives integer coordinates on the infinite axes by square summability, hence integral group ring vectors and a bounded energy removal.

For the remaining finite root components the pairings belong to dual lattices.
Projection to type A gives \(U^*U-(n+1)^{-1}t^*t\) for integral coordinates \(U\) with column sums \(t\), and the root determinant is \(n+1\).
Unbounded denominators are the issue.
For type D and the exceptional types the denominators are bounded.
Test whether one can resolve all the dependence on growing type A components using the determinant of their blocks and the bounded energy on the complement.
In particular, at zero excess the norm two calculation would force nonnegative logarithm on the original input.

## Reversing the elimination and reducing to a Gram matrix

Use \(b=\mathrm t X-2k+c\), with \(c\) the number of components with finite lifts.
Eliminate units on all components until none remain.
For the above unit row giving \(c'\) constant components and \(p\) infinite ones on its former component, the drop in \(b\) is \(e-c'\) from a constant component or \(e-c'-1\) from an infinite one.
Both are nonnegative by the incidence count.
At zero excess a constant component with no units is impossible.
In reversing a zero-cost pivot on an infinite component, if \(p=1\) there is one signed monomial attachment to every child and the only possible nontrivial gains are conjugate to those in the infinite child.
If \(p=0\), there is one extra signed monomial attachment, since a coefficient of absolute value two costs four.
All labels can then be reduced into a single cyclic subgroup.
The same is true on a remaining infinite norm two component if its incidence graph has exactly one cycle.
Thus the zero case has cyclic labels after separate changes on components even before elimination.

For positive \(b\), keep the pivot rows, each giving an actual integral outer product on the original positions still present at that step.
At termination the number \(c_*\) of remaining constant components plus the number \(h\) of identity coefficients strictly above two is at most \(b\).
Delete those \(h\) coordinates from the last block.
The remaining constant components of norm two either were intact or meet a deleted coordinate through an inner product of integer modulus at least one.
For any high coordinate the sum of squared lengths of its projections on these different components of types is at most its identity coefficient.
Any one incident component costs at least \(1/2\) by projection onto a single root of squared length two.
Thus their total number \(a\) is at most \(c_*+2(2h+b-c_*)\le6b\).
Each constant component on more than eight coordinates has a signed incidence factor with at most one more row than columns.
Omit all smaller constant components in this last block.

Consequently there is an integral rectangular \(B\) with at most \(k+a\) rows, \(k\) columns and
\[
        \mathrm t B^*B\le \mathrm t X,\qquad
             \operatorname{rk}(X-B^*B)\le 2h+8a\le50b.
\]
If \(b=0\), this gives a square Gram matrix with no modification.
Deleting just the final \(h\) positions in the original matrix gives nonnegative logarithm, since all earlier pivots survive and the remaining constant or cyclic blocks have that sign.

For a sequence with an atomless weak limit of the probability laws and bounded normalized first moments, the initial number \(c\) divided by \(k\) tends to zero.
Otherwise there would be a positive fraction of small finite components of bounded trace, so a positive spectral mass on a fixed finite set.
At a limiting normalized trace of two, use the rectangular approximation, padding to square order with \(o(k)\) zeros, and apply the singular part of C2563.
This gives a description by squares of finite forest adjacency laws and proves the logarithmic sign on all nonzero integral polynomials in the limiting variable.
Conversely such atomless limits arise by squaring finite forest adjacency matrices, first removing their kernels by a perturbation on as few vertices as the nullity.
Use a diagonal addition to the Gram on coordinate rows independent on the kernel.
No first moment of the limit strictly above two is possible by lower semicontinuity.
A strict loss of first moment of an atomless limit at this trace threshold is excluded by C2563 applied to the Gram matrices.

## A kernel and the incidence map

Use the stronger parameter \(b=\mathrm t X-2k+c+\dim_G\ker X\) for every positive semidefinite integral \(X\).
A zero on the scalar diagonal gives an isolated zero block by positivity, costing zero in \(b\).
For a unit on that diagonal, any nonidentity coefficient on the same type would have modulus one and force proportional vectors on every pair of consecutive translates by its label.
This contradicts finite support along the infinite cyclic subgroup generated by that label.
Use the unit shear as before, allowing zero rows afterwards.
The nullity is unchanged until such rows are discarded, and the log correction is finite and nonnegative by C347 v7.
Each infinite component consisting of norm two vectors still has the geodesic rays.
A consecutive pairing of modulus two would force proportionality and an edge skipping a vertex on the ray.
An axis can occur only finitely many times by local finiteness of the nonorthogonality graph, also for repeated collinear pairs.
The only other orthogonal vectors using an incident pair are on the perpendicular line in its plane, hence again finite in number.
The incidence map \(M\) has dense range since every axis is a weak limit of integer sums of its columns.
In particular its rank is exactly the number \(v\) of axis orbits.
Choose a spanning tree and one additional edge of nontrivial gain.
Their \(v\) columns have dense range and logarithm zero by leaf elimination and the binomial at the last cycle, hence \(\mathcal P(M)\ge0\) by comparison of \(MM^*\).
The integral kernel dimension \(s-v\) accounts for the excess columns.
For a constant norm two component use its finite vector rank to decide whether it embeds by signed incidences.
If the rank is at most eight, omit the entire block at rank cost at most eight even for arbitrarily many repeated sites.
The above rank and trace comparison, zero case and limit pass unchanged, since the nullity fraction vanishes at an atomless weak limit.

For the comparison with MY14 I checked the publisher's article, Theorem 1 and Section 2.1, and for EGH+11 the classification in Problem 5.3 of arXiv v5, pp. 78–80.
These are attributions.
All needed arguments can be given locally.

## Exact logarithm on the omitted part

For the terminal matrix take all the low coordinates of squared norm two together.
In orthonormal coordinates on their span, let \(M\) map those sites to their actual vectors and \(U\) give the projections of the high sites.
Here \(M\) has dense range, using the incidence map on all the infinite components and an ordinary basis per lifted finite component after a tree switch.
In each case \(U\) has finite support.
Write \(Z\) for the positive high block and set \(S=Z-U^*U\ge0\), \(Q=\mathbf1_{\{0\}}(S)\).
Then
\[
    X_*=L^*L,\qquad L=\begin{pmatrix}M&U\\0&S^{1/2}\end{pmatrix},
    \qquad
    \mathcal P(X_*)=\mathcal P(S)+\mathcal P(MM^*+UQU^*).
\]
Indeed \(LL^*\) has kernel \(0\oplus\ker S\) by injectivity of \(M^*\).
Add this projection, and factor the result as \(V\operatorname{diag}(MM^*+UQU^*,I)V^*\), with \(V\) upper triangular of diagonal \(I,S^{1/2}+Q\) and upper right block \(U(I-Q)\).
The last logarithm is finite and bounded below by the sum of the logarithms of the finite root lattice determinants, by choosing a full independent subset in each lattice and an injective unicyclic set in each infinite component and comparing on the row Gram side.
This gives a lower bound with all denominator credits even for singular inputs, with an exact factorization when there are no kernels.

Use C2549 on \(Z\) and twelve times the sum of projected Gram matrices of the finite D and E components, integral by the dual basis.
Their trace bounds are \(3b,36b\).
The remaining contribution is integral with squared coefficient sum at most \(3b\) on the infinite axes and the type A calculation gives the rows in the comparison of D189.
Thus the only unbounded quantities in the final expression are the positive denominators.
After clearing the factor twelve uniformly, obtain the comparisons for all positive group matrices at bounded \(b\).
Conversely the explicit realization in D189 can have \(c\le h\) by omitting zero rows, since every finite root component meets a high site.
For the uniform question, a lower bound on the enlarged injective tests implies the original uniform bound and hence integer ranks in the whole class.
Select an injective principal submatrix of the same rank for each rational Schur complement using that inference, without assuming integer ranks in the reduction.
