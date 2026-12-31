---
author: Yin
---

# Extreme coefficients of a magnetic determinant and the logarithm on graph covers

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I consider when a finite graph gives a lower bound independent of all relations in a covering group beyond those detected by counting oriented edges.
[Bordenave, Li and Thomas, Theorem 1.1](../literature/pdf/BLT26--arxiv-v1.pdf#page=2) give the masses of atoms and logarithmic regularity for the covers considered below.
The aim here is a bound for the integral of the logarithm, including its sign for integral group matrices.
I give an independent argument, also for tracial unitary coefficients.

## Statement

### Two evaluations of a graph

Take a finite graph on \(n\) vertices, allowing loops, multiple edges and disconnected graphs.
Choose one orientation \(i\to j\) of each edge \(e\), a nonzero complex weight \(w_e\), and real \(b_i\).
Define
\[
  H(U)=\operatorname{diag}(b_i)+
          \sum_{e:i\to j}\big(w_e E_{ij}U_e+\overline{w_e}E_{ji}U_e^*\big).
                                                                    \tag{1}
\]
Both terms count on a loop.
Take arbitrary unitaries in a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
Use the **summed** trace \(\mathrm t=\operatorname{Tr}\otimes\tau\), trace dimension of the closed range for rank, and
\[
   \ell(T)=\lim_{\epsilon\downarrow0}\tfrac12\mathrm t\log(T^*T+\epsilon^2 I),
   \qquad
   \mathcal P(T)=\int_{(0,\infty)}\log s\,d\mu_{|T|}(s).
\]
The former counts any nonzero kernel as negative infinity.
All empty determinants are one and empty logarithms zero.
The scalar evaluation uses independent circle variables \(x_e\), with \(x_e^{-1}\) on reversal.
For a real energy \(\lambda\), put \(B=H-\lambda I\) in each model.
Write \(\rho\) for the generic rank of \(B(x)\), equivalently its rank over the rational function field in the \(x_e\).

Use the following condition only where specified.
For a closed walk of the graph use \(U_e\) in its chosen direction and \(U_e^*\) in reverse, in the order of the walk.
Suppose
\[
  \tau(U_{e_1}^{\sigma_1}\cdots U_{e_l}^{\sigma_l})=0
   \quad\text{if some edge has nonzero signed count along this walk},
   \qquad \sigma_j\in\{1,-1\}.                                      \tag{2}
\]
This holds also on every subgraph if it holds on the graph.

### Rank, inverse and logarithm

1. For **arbitrary** unitaries the rank of \(B(U)\) is at most \(\rho\).
   If \(\det B(x)\) is a nonzero constant \(c\), every \(B(U)\) has a bounded inverse given by one matrix of noncommutative polynomials in the unitaries and their adjoints with scalar coefficients independent of the evaluation.
   In this case \(\ell(B(U))=\log|c|\).

2. Under (2) the rank equals \(\rho\).
   There exists a principal set \(J\) of size \(\rho\) with \(p_J(x)=\det B(x)_{J,J}\) not identically zero.
   For **every** such \(J\) and every vertex \(\alpha\) of the convex hull of the exponent vectors of \(p_J\) with nonzero coefficients,
   \[
        \boxed{\quad \mathcal P(B(U))\ \ge\ \ell(B(U)_{J,J})
                       \ \ge\ \log|[x^\alpha]p_J|.\quad}              \tag{3}
   \]
   In particular the logarithm is finite.
   If \(w_e\) are Gaussian integers and \(b_i,\lambda\) are integers, it is nonnegative.

3. For any principal set with nonzero scalar determinant, of any size, each of its vertices as above determines a one-variable polynomial matrix \(F(z)\) constructed below.
   At \(z=1\) it gives the restricted \(B(U)\).
   For \(|z|=1\) it changes edge phases and multiplies certain rows by \(z\).
   At zero it is boundedly invertible for **arbitrary** unitary evaluations with an inverse polynomial in these unitaries and their adjoints, and \(\ell(F(0))\) is the logarithm of the absolute vertex coefficient.
   The inverse norm there is bounded in terms of just the finite scalar data and the vertex.

These results apply in particular to every connected normal cover of a finite connected graph whose map factors through the maximal abelian cover.
Its atom at \(\lambda\) for the normalized measure is \((n-\rho)/n\) for \(n>0\).
For integral weights, potential and energy, (3) gives the zero lower bound of A0006 v2 for this class at once, with no restriction on the order or the covering group.

## Argument

### Support of the generic nullspace

We first analyze any scalar graph of this form at a fixed real energy.
All almost-everywhere assertions about the phases refer to product Haar probability.
A nonzero Laurent polynomial vanishes only on a null set there, by induction with the one-variable assertion and Fubini.
In particular the generic rank is attained almost everywhere.
On an open set where a fixed maximal nonzero minor does not vanish, one has a rational basis of the kernel by solving for pivot coordinates.
The support \(Y\) of the kernel, the union of the supports of its vectors, is fixed outside a further null set by that same basis.
Choose phases outside these exceptional sets and a kernel vector \(v\) nonzero throughout \(Y\), avoiding finitely many proper hyperplanes.
For the zero kernel take \(Y\) empty.

Extend \(v\) differentiably in a neighborhood by using the basis with the same coefficients.
For each phase angle \(t_e\), differentiating \(Bv=0\) and multiplying by \(v^*\) gives \(v^*(\partial_{t_e} B)v=0\), since \(B\) is Hermitian.
Thus
\[
                      \overline{v_i} w_e x_e v_j\in\mathbb R
\]
for every edge, with the conjugate expression on reversal.
On a simple cycle in \(Y\) these nonzero real factors would give a real product of the oriented weights and phases around the cycle after division by the product of \(|v_i|^2\).
This condition has measure zero by varying one phase.
There are only finitely many such cycles, counting a loop or two parallel edges as well.
Hence the induced graph on \(Y\) is a forest.

On each of its trees remove the phases by a diagonal unitary change of basis along paths from a root.
The same change works for arbitrary unitary coefficients, recursively choosing vertex unitaries \(W_j\) with \(W_i^*U_e W_j=I\) on each oriented tree edge.
For scalar phases these entries are Laurent monomials.
Keep the outside vertices unchanged.
Each resulting scalar tree block \(T_a\) of \(B\) has a null vector \(h_a\) with no zero coordinates because \(v\) restricts to such a vector before the change of basis.
Its kernel is simple.
Indeed, one can further remove the phases of the fixed weights on a tree, making the block real symmetric.
For a second null vector \(u\), the edge quantities \(T_{ij}(h_i u_j-u_i h_j)\), where \(h\) is the transformed first vector, are antisymmetric with zero sum at every vertex.
On a finite tree they vanish by deleting leaves.
All ratios \(u_i/h_i\) are then equal, including the trivial assertion on a singleton.
Normalize each \(h_a\) to have norm one in the original scalar tree coordinates after the variable phases have been removed.

Let \(m\) be the number of these trees and \(R\) the set of vertices outside \(Y\) adjacent to \(Y\), of size \(r\).
The remaining equations on a vector supported on the forest null lines are those of a matrix \(D\) with rows \(R\) and columns the trees.
Each edge from \(R\) to the forest contributes its own phase or inverse, multiplied by a nonzero weight, a nonzero entry of \(h_a\) and a tree monomial.
For each fixed minor, a matching of its rows with its columns, including a choice of one edge for each pair, gives an individual nonzero term with a distinct monomial in the boundary variables.
Hence the generic rank on any row and column sets is their maximum matching size.
All these ranks may be taken simultaneously at the selected generic phases.

In fact there is a matching covering all rows.
Otherwise start with a maximum matching and follow alternating paths from the unmatched rows, first along unmatched edges to columns and then along matched edges back to rows.
Every reached column is matched, since otherwise flipping a shortest such path increases the matching.
All neighbors of reached rows are reached columns, since a reached matched row came from its matched column.
The reached rows are more numerous than the reached columns and have at least one such column if any row was unmatched.
Their equations have full column rank on these columns by the matching back to the rows.
This forces the coordinates of a null vector there to vanish, contradicting the vector nonzero on every tree.

Thus the generic nullity is
\[
                              n-\rho=m-r.                             \tag{4}
\]
Indeed all generic null vectors are supported on \(Y\), and the row equations on the tree lines are exactly \(D\).
For any unitary evaluation we still have \(m\) scalar tree lines tensored with the coefficient space after the tree change of basis.
The corresponding \(r\) rows have trace rank at most \(r\), so the vectors on those lines solving the boundary equations contribute nullity at least \(m-r\).
This proves the upper rank bound.

### When the scalar determinant is constant

We prove the constant assertion by induction on the vertex count, starting with the empty matrix.
For invertible operators in a finite tracial algebra the logarithm is unchanged by multiplication on either side by a block unitriangular shear.
Indeed for an invertible smooth path \(M(t)\),
\[
                  \frac{d}{dt}\ell(M(t))
                  =\operatorname{Re}\mathrm t(M(t)^{-1}M'(t)).
\]
Differentiate the trace logarithm of \(M^*M\) by the resolvent integral as in C512.
For a path multiplying by \(I+tN\) with \(N\) a single off-diagonal block, cyclicity and \(N^2=0\) give zero derivative.
Consequently triangular matrices with invertible diagonal blocks have the sum of their diagonal logarithms.
Multiplication by unitaries preserves the logarithm by functional calculus.

Suppose \(\det B(x)=c\ne0\) and write \(C=B(x)^{-1}\).
We distinguish two cases according to rational identities in \(x\).

#### A zero diagonal entry of the inverse

If \(C_{jj}=0\) identically, the deletion of vertex \(j\) has generic nullity one.
This follows from the cofactor identity and the rank drop of at most two on deleting a row and a column.
Use its generic kernel support \(Y\) and the preceding forest construction on that deletion.
There are \(m\) trees and \(m-1\) boundary vertices there by (4).
Vertex \(j\) must be adjacent to \(Y\), since otherwise the kernel extends by zero to the full matrix.
In the full graph the resulting boundary matrix \(D\) is therefore square of size \(m\).

Change basis on each tree as before, splitting off its null line by a fixed scalar unitary.
Order the coordinates by these lines, the enlarged boundary, the orthogonal complements of the tree lines, and the remaining vertices.
The full matrix, for scalars or unitaries, becomes
\[
             \begin{pmatrix}
              0&D^*&0&0\\
              D&*&*&*\\
              0&*&T&0\\
              0&*&0&B'
             \end{pmatrix}.                                          \tag{5}
\]
Here \(T\) is the invertible scalar restriction of the tree blocks to their complements, and \(B'\) is the induced graph on the remaining vertices.
For scalars the determinant is
\[
               c=(-1)^m(\det D)^*\,\det D\,\det T\,\det B',
\]
where the star conjugates coefficients and inverts the variables.
This follows by exchanging the first two column blocks and then moving block position two to the end in both the rows and the columns.
All factors are Laurent polynomials.
A product can be a nonzero constant only if each factor is a monomial times a nonzero constant, since the width in each variable adds under multiplication.
The selfadjoint determinant of \(B'\) is therefore a nonzero constant, including for an empty remainder.

There is just one perfect matching with choices of boundary edges in \(D\), by the distinct boundary monomials proved above.
Permute to place it on the diagonal.
There can be no other edge on a matched pair, and the directed graph of off-diagonal entries on the matched indices has no cycle, since one could use it to change the matching.
Ordering along this directed acyclic graph makes \(D\) triangular.
Each diagonal entry in any lift is a fixed nonzero scalar times a unitary word.
The inverse of \(D\) is polynomial in the unitaries and their adjoints by triangular substitution, and its logarithm is the sum of the logarithms of the absolute scalar factors, equal to \(\log|\det D(x)|\) on the torus.
By induction \(B'\) has the claimed inverse and logarithm.
The same permutations in (5) now give lower triangular blocks with invertible diagonal \(D^*,T,B',D\), in that order.
This proves polynomial invertibility and logarithm \(\log|c|\) for the full matrix after undoing the unitary changes of basis.

#### No zero diagonal entry of the inverse

Suppose now that each \(C_{jj}\) is nonzero as a rational function.
There is no loop, as varying just its phase would change the determinant by a nonconstant linear combination of the phase and its inverse times the nonzero deletion determinant.

Fix \(j\), let \(H_0\) be the inverse of the deletion, and let \(a\) be column \(j\) off the diagonal.
The scalar Schur complement
\[
              b_j-\lambda-a^*H_0a=\frac{c}{\det B(x)_{\widehat j,\widehat j}}
\]
is independent of the phases incident at \(j\).
Comparing the monomials from two distinct incident edges with other endpoints \(i,k\) gives \((H_0)_{ik}=0\), even if \(i=k\).
For a neighbor \(i\), \((H_0)_{ii}\) cannot vanish identically, since then row \(i\) of \(H_0\) vanishes on all neighbors and the inverse formula
\[
                 C_{\widehat j,\widehat j}=H_0+H_0a C_{jj}a^*H_0
\]
would give \(C_{ii}=0\).
Thus parallel edges are impossible and distinct neighbors have zero inverse entry between them.

Give each vertex \(p\ne j\) the set of labels \(i\) among neighbors of \(j\) with \((H_0)_{ip}\ne0\) as a rational function.
Every neighbor starts with just its own label.
Write \(h_{pq}=(H_0)_{pq}\).
Suppose \(p\) has the single label \(i\) and \(pq\) is an edge of the deletion, with oriented entry \(u=w x\) from \(p\) to \(q\), relabelling its orientation if needed.
For any different neighbor \(k\) of \(j\), differentiating \(h_{ik}=0\) with respect to the angle of \(x\), using the derivative of an inverse, gives
\[
                         h_{ip}u h_{qk}=h_{iq}\bar u h_{pk}.
\]
The right side vanishes since \(p\) has no label \(k\), using Hermitian symmetry on the torus.
Thus \(q\) has no label except possibly \(i\).
If \(q\) has none, the inverse formula gives \(h_{qq}=C_{qq}\ne0\).
Differentiating \(h_{iq}=0\) on the same edge now gives \(h_{ip}u h_{qq}=0\), a contradiction.
All these identities on generic phases are rational identities, so the nonzero products used here are legitimate.

Consequently no component of the deletion contains two different neighbors of \(j\).
This holds for every \(j\).
The graph has no cycles and phases can be removed on the whole graph, proving the inverse and logarithm assertions in the second case as well.

### Selecting the cycles of a vertex

Restrict for the moment to any principal subgraph with nonzero scalar determinant and call its matrix \(B\) again.
Let \(\alpha\) be a vertex of the exponent convex hull.
In a determinant term each edge has exponent in \(\{-1,0,1\}\).
The nonzero exponents pick individual oriented edges, fixing their rows and columns.
They form vertex-disjoint oriented cycles, including possibly loops or pairs of parallel edges.
Indeed a permutation consists of disjoint cycles, and the only cancellations within a term are two traversals of a single edge in opposite directions in a transposition.
A diagonal term can select a loop or the scalar potential.
Let \(I\) be the vertices used by the selected oriented edges, let \(B_0\) be the restriction to their complement and let \(a\) be the product of those oriented weights times the sign of their permutation.

For any exponent \(\beta\) in the variables on the complement, extended by zero elsewhere,
\[
                     [x^{\alpha+\beta}]\det B(x)
                            =a[x^\beta]\det B_0(x).
\]
The exponents on the selected cycles force their entire permutation and the chosen entries.
In particular the constant coefficient of \(\det B_0(x)\) is nonzero.
Any other exponent \(\beta\) with nonzero coefficient there would give also \(-\beta\) by selfadjointness on the torus.
Then \(\alpha\) would be the midpoint between two different exponents in the support, a contradiction.
Thus the complementary determinant is a nonzero constant \(c_0\).
This covers \(\alpha=0\) as well.

Orient each selected edge in the direction of its cycle.
Multiply its forward term in \(B(U)\) by \(z^{-1}\) and its reverse term by \(z\), leaving all other terms unchanged.
Then multiply every row of \(I\) by \(z\).
The resulting \(F(z)\) is polynomial, since all negative powers were in these rows.
At zero, in the order \(I,I^c\), it has the form
\[
                            F(0)=\begin{pmatrix}P&0\\ *&B_0(U)\end{pmatrix},
\]
where \(P\) is the cycle permutation with the chosen weighted unitaries.
The constant determinant result proves the asserted polynomial inverse, whose finite sum of absolute coefficients bounds its norm uniformly in the evaluation.
The triangular formula gives
\[
                         \ell(F(0))=\log|a|+\log|c_0|
                                     =\log|[x^\alpha]\det B(x)|.
\]

### Phase comparison, equal rank and covers

For \(|z|=1\) row multiplication preserves the singular law.
Under (2) the remaining edge phase changes preserve the traces of all powers of the selfadjoint matrix, by the expansion into closed walks.
The spectral law and hence the singular law are unchanged by bounded support.
For \(\epsilon>0\) the function
\[
           z\longmapsto\tfrac12\mathrm t\log(F(z)^*F(z)+\epsilon^2 I)
\]
is subharmonic by the trace differentiation in C512 with regularizing term \(\epsilon^2 I\).
Submean at zero and the decreasing limit give \(\ell(B(U))\ge\ell(F(0))\) on this principal subgraph.
In particular its matrix is injective by faithfulness.

For the full graph choose generic phases.
The product of the \(\rho\) nonzero eigenvalues of \(B(x)\) equals the sum of its principal minors of order \(\rho\), by the characteristic polynomial.
Thus some such minor is not identically zero, with the empty case allowed.
For each such minor the preceding bound gives rank \(\rho\) in the lift.
The full rank is at least this large and at most \(\rho\) by (4).
Since compression decreases the trace of the singular projection above every positive threshold as in C2423 (5), the two positive singular measures now have equal mass and ordered upper tails.
Integrate \(\log\max(s,\epsilon)\) on these measures and pass down to the logarithm to obtain (3).
At integral data as specified the scalar coefficients are Gaussian integers, giving the sign assertion.

For a normal cover choose lifts of the vertices and labels \(g_e\) as in the [voltage convention](../audits/literature/BLT26/Yin_U001.md#voltage-assignments-and-the-two-traces).
Inverting the fiber index converts the value at \(xg_e\) into left convolution by \(g_e\).
A closed base walk with label product the identity lifts to a closed walk upstairs.
If the map factors through the maximal abelian cover, the walk is therefore closed also on that cover and each signed edge count is zero.
Indeed the abelian covering records the integer cycle of the walk, which in a graph has no two-dimensional boundaries to quotient out.
The group trace gives (2).
Dividing the established kernel trace by \(n\) gives the claimed atom formula.
Independent Haar phases have this same generic nullity almost everywhere.
This recovers the equality of atomic masses with the maximal abelian cover.

### Scope

The [source comparison](../audits/literature/BLT26/Yin_U001.md#comparison-with-the-main-result) records the prior result on atoms, the interval estimate and the constant determinant case in BLT26.
The proof above uses none of those conclusions.
The local phase argument in C512 applies here after the complementary determinant and inverse have been identified.
A search on public ACME repositories, graph coverings, magnetic rank, maximal abelian covers and twisted Fuglede–Kadison determinants gave no further input needed in this argument.
The count condition can fail for a general integral matrix even on a torsion-free group, and (3) gives no comparison with such a specialization.

## Current assessment

[Selected decision](#decision-reviewed-magnetic-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary unitary upper rank and polynomial inverses, and exact rank, lower bound by every vertex coefficient and integral sign under the closed walk condition, including the cover convention. |
| argument | [Argument](#argument) | Generic kernel, boundary matching, constant determinant induction, complementary inverse, analytic deformation and singular counts. |
| support | [BLT26 U001](../audits/literature/BLT26/Yin_U001.md#voltage-assignments-and-the-two-traces) | Model, normalization, magnetic phases and the scope of the prior results. No theorem there is used in the proof. |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Subharmonic trace logarithm and the derivative on strictly positive paths in a finite tracial algebra. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Contraction comparison for the upper singular counts. |

### Decision reviewed-magnetic-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:12 |
| status | proved |
| reason | The generic support gives the rank upper bound for every lift. Splitting off the tree lines in a singular deletion and treating the other case by inverse entries give a polynomial inverse for the constant determinant. The isolated review checked both cases and each exposed coefficient comparison, including the cover interpretation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary unitary upper rank and polynomial inverses, and exact rank, lower bound by every vertex coefficient and integral sign under the closed walk condition, including the cover convention. |
| argument | [Argument](#argument) | Generic kernel, boundary matching, constant determinant induction, complementary inverse, analytic deformation and singular counts. |
| support | [BLT26 U001](../audits/literature/BLT26/Yin_U001.md#voltage-assignments-and-the-two-traces) | Model, normalization, magnetic phases and the scope of the prior results. No theorem there is used in the proof. |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Subharmonic trace logarithm and the derivative on strictly positive paths in a finite tracial algebra. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Contraction comparison for the upper singular counts. |
| review | [R2616](../audits/reviews/Yin_R_A2616_v1.md#finding) | All three claims, derivative and matching arguments, the full inverse induction, submean comparison, singular measures and covering conventions. |
