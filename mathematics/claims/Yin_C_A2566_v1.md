---
author: Yin
---

# The first moment of positive integral group matrices and squares of forest laws

I investigated the positive case of the [second moment reduction](Yin_C_A2563_v1.md#statement) for Yin on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route).
It matters for [A0006](../tasks/Yin_T_A0006_v2.md#contract) that the group ring need contain no given Gram factor.
I start with the finite trace estimate of [McKee and Yatsyna, Theorem 1](https://doi.org/10.1016/j.laa.2013.11.032) and use infinite paths as in [C2550](Yin_C_A2550_v1.md#at-determinant-two-the-nonconstant-scalar-is-cyclic) to recover integral coordinates.
The argument below includes the finite estimate.

## Statement

Let \(G\) be a torsion-free discrete group, \(X=\sum_g X_g g\in M_k(\mathbb ZG)\) positive semidefinite in the left regular representation, possibly with kernel.
Use the group trace \(\mathrm t\) summed on matrix diagonals, trace dimension for rank, and \(\mathcal P\) for the integral of the logarithm on the strictly positive singular spectrum.
Use the graph with vertices the \(k\) positions, called types.
A nonzero coefficient at \(g\) in \(X_{ij}\) gives the edge from \(j\) to \(i\) with label \(g\), identified with its reverse with label \(g^{-1}\).
Omit the terms on the diagonal at the identity.
In the lifted graph the corresponding edges run from \((j,u)\) to \((i,gu)\).
Let \(c\) count the components of the type graph whose lifts consist of finite components, including isolated vertices.
Write
\[
 b=\mathrm t X-2k+c+\dim_G\ker X
   =\mathrm t X-k-\operatorname{rk}X+c .
\]

Then the following hold.

1. \(b\ge0\).
   If \(b<1\), then \(b=0\) and on each component all labels can be put in a single cyclic subgroup by changing the basis at each type by a group element.
   Thus \(\mathcal P(f(X))\ge0\) for every \(f\in\mathbb Z[t]\) in this case.
   If also \(X\) is injective, \(\mathcal P(X)=0\).
2. Deleting at most \(\lfloor b\rfloor\) types from \(X\) leaves a principal submatrix with nonnegative \(\mathcal P\).
   There is an integral matrix \(B\) over the same group with \(k\) columns and at most \(k+6b\) rows such that
   \[
          \mathrm t(B^*B)\le\mathrm t X,\qquad
          \operatorname{rk}(X-B^*B)\le50b.                        \tag{1}
   \]
   In particular at zero excess \(X\) is exactly an integral square Gram matrix, padding by zero rows if needed.
3. Suppose along a sequence, with groups and orders allowed to vary, the probability laws of \(X\) converge weakly to an atomless probability \(\nu\).
   Then
   \[
                         \liminf \mathrm t X/k\ \ge\ 2.             \tag{2}
   \]
   When this lower limit equals two, \(\int x\,d\nu=2\), and \(\nu\) is the image under \(t\mapsto t^2\) of an atomless weak limit of adjacency probability laws of ordinary finite unweighted forests.
   In particular
   \[
                     \int\log|f(x)|\,d\nu(x)\ge0
                              \qquad(0\ne f\in\mathbb Z[t]).       \tag{3}
   \]
   Every such image occurs with equality in (2), even with injective ordinary integral matrices.

The condition in (2) is on the sequence.
For a larger lower limit we make no assertion about equality of that value with the first moment of \(\nu\).
The rank comparison in (1) does not control the logarithm on the deleted subspace.

## Argument

### Components and elimination

Conjugating by a diagonal matrix of group elements changes labels to \(h_i^{-1}g h_j\).
Choose \(h_i\) along a spanning tree of a connected component to make its tree labels trivial.
If every remaining label is trivial, each lifted component is a copy of the finite graph.
Otherwise an extra edge and the tree give a closed walk of nonidentity gain, meaning the product in order of action on a lifted site.
Its powers give infinitely many sites by torsion-freeness.
Call the former components constant and the latter infinite.
When labels of a connected component lie in a subgroup, right cosets give its regular trace in that subgroup, as in [C1762](Yin_C_A1762_v1.md#logarithm-of-a-symbol).

Set \(d_i=(X_e)_{ii}\) with \(e\) the group identity.
This is the squared length of \(v_{i,u}=X^{1/2}\delta_{i,u}\) at every \(u\), so a zero gives a zero row and column.
An isolated zero costs zero in \(b\) and can be set aside.
All pairings of these real vectors are integral and reproduce the entries of the regular operator.
If \(d_i=1\), then \(X_{ii}=1\).
Otherwise a nontrivial label in this entry would give unit vectors paired to \(1\) or \(-1\).
Iterating the resulting proportionality along the powers of the label contradicts finite support.

After moving such a type to the front of its component write
\[
 X_{\rm comp}=
 \begin{pmatrix}1&w\\w^*&D\end{pmatrix}
 =
 \begin{pmatrix}1&0\\w^*&I\end{pmatrix}
 \begin{pmatrix}1&0\\0&S\end{pmatrix}
 \begin{pmatrix}1&w\\0&I\end{pmatrix},
 \qquad S=D-w^*w .
\]
The remaining matrix \(S\) is positive semidefinite and integral.
Its nullity is unchanged, and the trace drops by \(1+E\) with \(E=\mathrm t(w^*w)\) the sum of the squares of all coefficients in \(w\).
The logarithm drops by a finite nonnegative term, zero for injective inputs.
Indeed apply the [metric formulas of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) first on the right, then on the left.
The right shear has logarithm zero, and its inverse sends \((0,y)\) in the kernel of the diagonal factor to \((-wy,y)\), increasing the compressed squared metric to at least the identity.
The range closure of the diagonal factor is unchanged by the right shear, so the inverse adjoint for the left shear gives the same correction.
This uses no sign hypothesis on the group.

Let \(c'\) and \(p\) count constant and infinite components of \(S\) in this step.
Every component receives at least one incident term from \(w\).
Indeed without one, \(w^*w\) would vanish on the corresponding rows, leaving the same disconnected part before elimination.
Hence \(E\ge c'+p\).
A constant parent has only constant children, by working in constant coordinates.
An infinite parent satisfies \(E\ge c'+1\), even if \(p=0\).
Otherwise there is one signed monomial attachment to each constant child.
After switching the children to constant coordinates, change their common labels by a separate right multiplication of the basis changes on each child to trivialize all attachments.
Then \(D=S+w^*w\) is also constant in the new coordinates, a contradiction.

Thus the drop in \(b\) is the nonnegative integer
\[
           E-c'\quad\text{for a constant parent},\qquad
           E-c'-1\quad\text{for an infinite parent}.               \tag{4}
\]
For a constant connected positive definite integral symmetric matrix this is a direct proof of the bound \(2k-1\) on the trace from below.
In [McKee and Yatsyna, Section 2.1](https://www.sciencedirect.com/science/article/pii/S0024379513007702) a single neighbor is changed to lower the trace in a minimal counterexample.
Here we eliminate the entire unit row and count all resulting components.
In detail, repeat until all remaining \(d_i\ge2\), setting aside zero rows whenever they arise.
At termination, with \(c_*\) constant components, the remaining excess is
\[
           b_*=\sum_i(d_i-2)+c_*+\dim_G\ker X_*
                       \le b ,                                    \tag{5}
\]
where \(X_*\) is the remaining matrix.
All terms are nonnegative, giving the finite bound and \(b\ge0\) in general.

### Infinite components of squared length two

We analyze any principal block with \(d_i=2\) everywhere.
Use Gram vectors from \(X^{1/2}\) as above, also when the block is inside a larger positive matrix.
The nonorthogonality graph of the sites, joining distinct sites with nonzero pairing, is the lift.
Each component is locally finite by finite support.
Every vertex in an infinite component starts an infinite geodesic ray.
Indeed there are arbitrarily long shortest paths from the vertex, and one can choose each next edge so that arbitrarily long such extensions remain possible.

On the ray each consecutive pairing has modulus one.
Modulus two would make the two vectors proportional, giving a shortcut to the vertex after that pair.
All nonconsecutive pairings vanish.
Choose signs to make consecutive pairings minus one, and call the resulting vectors \(w_j\) for \(j\ge0\).
Their Gram matrix is that of successive differences of the coordinate vectors in \(\ell^2(\mathbb N_0)\).
The differences span densely since square summable constant sequences vanish.
Thus on the closed ray span there is an orthonormal basis \(a_j\) with
\[
             w_j=a_j-a_{j+1},\qquad
             a_j=\mathrm{weak}\lim_{N\to\infty}\sum_{l=j}^N w_l.
                                                                    \tag{6}
\]
As in [C2550](Yin_C_A2550_v1.md#at-determinant-two-the-nonconstant-scalar-is-cyclic), every \(a_j\) pairs integrally with every site vector, including any outside the block, by taking limits of integers.
A second application gives integral pairings between the unit vectors of any two such rays.
Their real lines thus agree or are orthogonal.

Use all these lines as axes.
Every site vector of the component is a sum of two different axes with signs, since it starts a ray.
Conversely all axes belong to the closed span of the site vectors by (6).
Every axis occurs only finitely often.
Indeed fix a site vector on it.
Those sharing only the given axis pair nontrivially with it.
Those sharing both axes have only finitely many possible values, and any one value occurs finitely often by local finiteness.
The right action of \(G\) permutes the axes because we used all rays.
An axis stabilizer permutes the nonempty finite set of incident sites.
A power of each stabilizing element fixes a site, forcing that element to be trivial by torsion-freeness.
Orient the axes freely on representatives and transport these orientations by right translation.

Consider a connected infinite type component on \(s\) types, taking all its lifted copies.
There are finitely many axis orbits, say \(v\), since each uses an incidence at some site.
In these coordinates the Gram block has the form
\[
                  M^*M,\qquad M\in M_{v,s}(\mathbb ZG),
\]
with precisely two signed occurrences per column, on different axes at the identity site.
The entries are the coefficients of the images of the identity sites, since the map commutes with right translation.
Its range is dense by (6).
In particular \(s\ge v\) and its nullity is \(s-v\).
If there are other types outside the block, their projections onto these axes also have integral coordinates by (6).
Each projected vector has finite support by square summability.

The graph with the axes as vertices and the sites as edges has infinite connected components.
All edges within a lifted component are connected because successive nonorthogonal vectors share an axis, and the graph is locally finite.
Its quotient on the \(v\) orbits is connected by connectedness of the type graph.
Represent a column with occurrences \(\pm g,\pm h\) at two row positions by an edge between those positions with label \(hg^{-1}\) in that direction, allowing loops.
This recovers the lifted adjacency since the two endpoints at site \(u\) are at \(gu,hu\).
After making the labels on a spanning tree trivial there is an extra edge of nontrivial label, since otherwise the lifted components would be finite.
These switches are group changes on rows of \(M\), and individual group changes on columns put one occurrence in each at the identity up to sign.

Take just the tree and this extra edge, giving \(v\) columns \(M_0\).
One can first take a spanning tree rooted on the unique cycle, including all but one edge of the cycle.
The leaf rows give signed unit pivots.
After their deletion, the cycle equations determine one successive variable from its predecessor with a signed unit until the final pivot is \(1\pm g\) up to signed group factors, with \(g\ne e\) the gain around the cycle.
Indeed substitute one variable at a time after the tree switch.
For a loop this is already the single entry.
The pivots other than the last are invertible, so elimination is by permutations and triangular shears of logarithm zero.
The last pivot is injective with logarithm zero by the infinite cyclic integral of \(\log|1\pm z|\).
Hence \(M_0\) is injective with logarithm zero.
Now \(MM^*\ge M_0M_0^*\) gives
\[
                   \mathcal P(M^*M)=\mathcal P(MM^*)\ge0
\]
by polar decomposition and spectral comparison for the injective operators on the row space.
For the comparison, projection onto the spectral subspace above \(t\) for the larger operator is injective on the corresponding subspace for the smaller one.
Integrate the resulting distribution comparison with logarithms truncated below and then pass to the limit.
If \(s=v\), this logarithm is zero, and after the switches every occurrence in \(M\) has label in one cyclic subgroup.
The changes on columns are exactly diagonal conjugation on the Gram block.

### Constant components of squared length two

Here are the finite facts we need, including the case of dependencies.
For the diagram step compare [Etingof et al., Problem 5.3, pp. 78–80](../literature/pdf/EGH+11--arxiv-v5.pdf#page=78).
After a tree switch work with a finite connected set of site vectors of squared length two and integral pairings, allowing repetitions.
In their Euclidean span of dimension \(r\), their integral span is a lattice.
Pairing with \(r\) independent members gives an invertible linear map into \(\mathbb R^r\) taking that span of integer combinations into \(\mathbb Z^r\).
The lattice is even by expansion of the squared norm.
Call all lattice vectors of squared length two roots.
There are only finitely many.
Use a real linear functional nonzero on each root, and call a positive root simple if it is not the sum of two positive roots.
Every positive root is a sum of simple ones by descent on the functional values.
Distinct simple roots have nonpositive pairing, since pairing one would make the difference a root, positive in one direction.
Their pairings thus belong to \(\{0,-1\}\).
They are linearly independent.
Indeed on moving coefficients of opposite signs to opposite sides of a relation, the common vector has nonpositive squared length by the cross pairings, while a nonempty positive combination has positive functional value.
Thus the simple roots form a lattice basis.

Their diagram has an edge for each pairing minus one and is connected.
Otherwise each root lies in one orthogonal summand by evenness, contradicting connectedness of the given generators and their spanning property.
Its Gram matrix \(2I-A\) for the adjacency \(A\) is positive definite.
A cycle is impossible by testing the vector one on the cycle and zero elsewhere.
A degree at least four is impossible by putting two at the center and one at four neighbors.
Two vertices of degree three are impossible by putting two along their joining path and one at the four outside neighbors at the ends.
All three tests give nonpositive quadratic form.

A path on \(r\) vertices has Gram determinant \(r+1\) by the tridiagonal recursion.
With one branch point and arm lengths \(a\le b'\le d\), elimination of the three paths gives central pivot
\[
               \frac1{a+1}+\frac1{b'+1}+\frac1{d+1}-1>0,
\]
since the endpoint entry of the inverse on a path of length \(a\) in vertices is \(a/(a+1)\) by the cofactor formula.
It follows that \(a=1\), and either \(b'=1\) or \(b'=2\) and \(d=2,3,4\).
The determinants in these cases, from the product of path determinants and this pivot, are respectively \(4\) and \(3,2,1\).
Thus the possibilities are \(A_r,D_r,E_6,E_7,E_8\).

For \(A_r\) take the consecutive coordinate differences on \(r+1\) axes.
For \(D_r\) take the consecutive differences on \(r\) axes and the sum of the last two axes.
These give the specified simple Gram matrices, so every original root has integral coordinates and uses exactly two distinct axes with signs.
Consequently any constant component of rank greater than eight admits an integral Gram representation with at most one more row than the number of types.
For a linearly independent list of the generators, the determinant of their Gram matrix equals the computed lattice determinant, since that list and the simple roots are both lattice bases.

### Restoring the pivots and controlling the rank

Let \(h\) count the types at termination with \(d_i>2\), called high here.
By (5)
\[
                 h+c_*\le b,\qquad
                 \sum_{\rm high}d_i\le 2h+b-c_*\le3b .             \tag{7}
\]
Delete these \(h\) positions in the original matrix.
All earlier unit eliminations still work in order, giving the same Schur complements restricted to the surviving positions, since the rank one subtraction just restricts the row \(w\).
Zero rows set aside remain zero at their steps.
The final block on the retained types has squared lengths two.
Its infinite components have nonnegative logarithm by the incidence calculation.
Each constant component has nonnegative logarithm since the product of its positive eigenvalues is, up to sign, a nonzero integer characteristic coefficient, with empty product one.
Restoring the pivots proves the principal submatrix assertion.

If \(b<1\), all the drops in (4) vanish and (5) leaves only infinite components of squared length two.
The terminal nullity is an integer by the incidence calculation, hence zero.
Thus \(b=0\).
For injective \(X\) the terminal logarithm and all corrections are zero.
For arbitrary \(X\) at zero excess the cyclic description also survives restoration.
Indeed constant parents and isolated zeros already have trivial labels after switching.
For an infinite parent, (4) gives \(E=c'+1\), so \(p\le1\).
If \(p=1\), every child has just one signed monomial attachment.
After putting each child into cyclic or constant coordinates, trivialize its attachment by changing all its basis changes \(h_j\) to \(h_j t\) for the same \(t\) on that child.
This only conjugates its internal subgroup.
If \(p=0\), every child is constant, and there is exactly one extra attachment after choosing one for each child.
Indeed any coefficient of absolute value at least two would already cost at least three extra in \(E\).
Trivialize the selected attachments and retain the one extra label.
In either case \(S,w\) and therefore \(S+w^*w\) have all labels in a common cyclic subgroup.
Induction proves the description, and [C1762](Yin_C_A1762_v1.md#logarithm-of-a-symbol) applies to \(f(X)\) on each component, including rank drops.

For (1) count the constant components of the terminal block after the high positions are deleted.
At most \(c_*\) were already intact.
Every other one is incident to a high position.
At a fixed high position use its identity-site vector and all translates of each incident component.
A nonzero inner product with some site of squared length two has absolute value at least one.
Thus projection onto the closed span of that lifted family costs at least \(1/2\) in squared norm.
Here a component of types uses all its lifted copies together, so a label on the incident edge always permits that identity site.
Different components give orthogonal spans.
Consequently their total number \(a\) satisfies
\[
                        a\le c_*+2(2h+b-c_*)\le6b .
\]

Write \(X\) as the sum of the outer products of the eliminated rows \((1,w)\) and the remaining block, each extended by zeros at previously removed positions.
This follows by subtracting that outer product at each step.
Keep all these rows.
In the remaining block set the high rows and columns to zero, at rank cost at most \(2h\).
Omit the constant components of rank at most eight, at total rank cost at most \(8a\).
Realize all other components by the integral Gram representations above, using at most one extra row per constant component and no extra row on any infinite component.
Undo the group changes on the columns of these representations.
Stacking with the retained pivot rows gives \(B\) with at most \(k+a\) rows.
The two deletions only decrease the trace, and \(2h+8a\le50b\), proving (1).

### Atomless limits

For (2) we may work on a subsequence realizing a finite lower limit.
The normalized nullities tend to zero by the closed-set bound for \(\{0\}\).
Also \(c/k\to0\).
Indeed components with more than \(L\) types number at most \(k/L\) and those of trace above \(M\) number at most \(\mathrm t X/M\).
All remaining constant components have spectra in a fixed finite set by the tree switch and the bound on entries by the trace.
Each contributes at least \(1/k\) of the probability law to that set, whose mass tends to zero by atomlessness.
Let \(L,M\) tend to infinity.
Since \(b\ge0\), this proves (2).

At equality, \(b/k\to0\) on the chosen subsequence.
The Gram matrices in (1) have the same weak limit.
Indeed the difference in distribution functions is bounded by the normalized rank of the difference, by intersecting spectral subspaces with its kernel and comparing quadratic forms.
Padding \(B\) with zero rows or columns to square size \(\max(k,\#\text{rows})\) changes the normalized laws by a vanishing amount.
The resulting singular laws converge to the image of \(\nu\) under \(x\mapsto\sqrt{x}\), still atomless.
Their second moments have upper limit at most two.
The [singular assertion of C2563](Yin_C_A2563_v1.md#statement) bounds the second moment of the limit below by two, and lower semicontinuity bounds it above by two.
This proves the claimed first moment and the description by forests, as well as (3) by applying the polynomial conclusion there to \(f(t^2)\).

Conversely, given a sequence of finite forest adjacency matrices \(A\) with atomless limiting law, take \(X=A^2\).
Its normalized trace is at most two by counting edges and its probability law converges to the desired image, atomless since every fiber is finite.
For injectivity add a diagonal projection onto as many coordinate positions as the nullity of \(A\), chosen so that restriction to these positions is injective on its kernel.
Such positions exist by a full rank minor of a basis matrix.
The sum is positive definite, and both the trace increase per position and normalized rank cost tend to zero by atomlessness.
Thus the same limit occurs with lower limit two by (2).

## Current assessment

[Selected decision](#decision-reviewed-first-moment)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:38 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The trace bound with kernel, zero case, deletions, Gram approximation and both directions for atomless limits. |
| argument | [Argument](#argument) | Elimination with counted components, geodesic rays, finite root lattices, incidence matrices, restoration and passage to the limit. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Metric corrections for the two shears, with possible kernels and infinite negative logarithms. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic label changes and logarithm of an integral Laurent symbol with possible singularities. |
| dependency | [C2563](Yin_C_A2563_v1.md#decision-reviewed-forests) | Singular second moment threshold, forest characterization and logarithms of polynomials in the square. |
| support | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | The construction of axes by weak limits in the scalar case. |
| support | [McKee and Yatsyna, Theorem 1](../audits/literature/MY14/readme.md#yin) | Finite positive definite trace estimate, proved here by elimination. |
| support | [Etingof et al., Problem 5.3](../literature/pdf/EGH+11--arxiv-v5.pdf#page=78) | The finite diagram classification, with the needed proof given here. |

### Decision reviewed-first-moment

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:44 |
| status | proved |
| reason | R2545 checked the kernel correction, the finite and infinite root components, the trace and rank costs and both directions for limits. The approximation controls weak limits without a lower logarithm bound on the removed part. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The trace bound with kernel, zero case, deletions, Gram approximation and both directions for atomless limits. |
| argument | [Argument](#argument) | Elimination with counted components, geodesic rays, finite root lattices, incidence matrices, restoration and passage to the limit. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Metric corrections for the two shears, with possible kernels and infinite negative logarithms. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic label changes and logarithm of an integral Laurent symbol with possible singularities. |
| dependency | [C2563](Yin_C_A2563_v1.md#decision-reviewed-forests) | Singular second moment threshold, forest characterization and logarithms of polynomials in the square. |
| support | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | The construction of axes by weak limits in the scalar case. |
| support | [McKee and Yatsyna, Theorem 1](../audits/literature/MY14/readme.md#yin) | Finite positive definite trace estimate, proved here by elimination. |
| support | [Etingof et al., Problem 5.3](../literature/pdf/EGH+11--arxiv-v5.pdf#page=78) | The finite diagram classification, with the needed proof given here. |
| review | [R2545](../audits/reviews/Yin_R_A2545_v1.md#finding) | Independent review of the entire statement and argument, including all three conclusions for positive semidefinite inputs. |
