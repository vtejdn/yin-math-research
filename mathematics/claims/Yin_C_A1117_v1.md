---
author: Yin
---
# Commutative graph laws and real points at infinity

This is a deduction for Yin on 21 December 2026 UTC applying [A0009](../tasks/Yin_T_A0009_v2.md#contract) to the abelian tests in [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The graph condition only compares two matrices at a time.
When their entries commute, it controls products of arbitrarily many graphs.
For a finitely generated commutative algebra the resulting compact spectrum has no extra points beyond limits and mixtures of ordinary scalar evaluations.
For the fraction field of a torsion-free abelian group there is a different dense family, since evaluation at a single group character need not extend to the field.

## Statement

Use the graph laws of [C1111](Yin_C_A1111_v1.md#graph-families), including points with vertical parts.
Thus for every rectangular \(X\) with \(n\) columns we have a projection \(\pi_X\) of summed trace \(n\) in matrices over a common finite tracial von Neumann algebra.
With \(G_X=[I;X]\), every formal identity \(G_X^*K G_Y=0\) for scalar \(K\) imposes \(\pi_X K\pi_Y=0\).
The topology uses all joint moments of the entries.
For a unital commutative complex \(*\)-algebra \(A\) let \(A_+\) be its commutative localization at all \(1+\sum_i a_i^*a_i\), and put
\[
  \mathcal B(A)=\mathbb C\big[\text{entries of }P_X:
                              X\text{ over }A\big]\subseteq A_+,
  \qquad P_X=G_X(I+X^*X)^{-1}G_X^* .                               \tag{1}
\]
The indicated inverses exist by expansion of the Gram determinant in squared minors.
Write \(K(A)\) for the space of unital \(*\)-characters of \(\mathcal B(A)\) with pointwise convergence.

1. The entries of all \(\pi_X\) commute.
   Graph laws are affinely homeomorphic to regular Borel probability measures on the compact space \(K(A)\).
   The correspondence evaluates (1) at the characters and takes the joint law.
   It suffices to use the projections in (1) for single columns of any height.
   More generally, in a graph law on **any** unital complex \(*\)-algebra, the graph entries from two elementwise commuting \(*\)-subalgebras commute with each other.
2. If \(A\) is finitely generated as a \(*\)-algebra, the characters induced from \(*\)-characters of \(A\) are dense in \(K(A)\).
   Every graph law is therefore a limit of finite mixtures of ordinary scalar evaluations.
   Limits throughout may be nets.
3. For a countable torsion-free abelian group \(\Delta\), let
   \[
          Z=\widehat\Delta,\qquad \mu=\text{Haar probability},
          \qquad K=\operatorname{Frac}(\mathbb C\Delta)
                                          \subset L^0(Z,\mu).
   \]
   Every graph law on \(K\) is a limit of the ordinary multiplication laws on \(Z\) with **only the measure changed** to \(w\mu\) for probabilities with continuous strictly positive \(w\).
   The unique graph law on \(K\) over the regular law of \(\mathbb C\Delta\) is its original affiliated realization.
4. Let \(h\) be any real measurable function finite almost everywhere on \(Z\).
   Consider graph laws on the actual algebra \(K[h]\) over this fixed law on \(K\).
   The maximum vertical dimension at \(h\) is
   \[
          \begin{cases}
              0 & h\text{ algebraic over }K,\\
              1 & h\text{ transcendental over }K .
          \end{cases}                                               \tag{2}
   \]
   In the algebraic case all extensions are tight.
   They are exactly the joint distributions obtained by choosing, measurably and possibly at random over \(Z\), a real root of the monic minimal polynomial of \(h\) evaluated on \(Z\).
   In particular there is a unique extension if and only if there is just one distinct real root almost everywhere.
   Already on the circle such uniqueness need not give \(h\in K\).

No assertion of density for general noncommutative algebras or of descent from a nonabelian overgroup is used.

## Argument

### Commuting projections from commuting coefficients

Use the output projection \(\pi[U]\) of [C1111](Yin_C_A1111_v1.md#reading-a-graph-family) when \(U^*U\ge I\) in the order of sums of squares.
Its trace is the column count, \(\pi[G_X]=\pi_X\) and for \(H_X=[-X^*;I]\) we have \(\pi[H_X]=1-\pi_X\).
If \(L U=G_X B\) for a scalar row map \(L\) then \(L\) carries the assigned output into \(\pi_X\).
Indeed the scalar map on graph coordinates sending \((z,Uz)\) to the two blocks of \(LUz\) lands formally in \(G_X\) and hence does so on the assigned spaces.
The same works for \(H_X\) by a signed permutation.
Also \(U^*L U=0\) for scalar \(L\) implies \(\pi[U]L\pi[U]=0\).

Take any finite list of matrices \(X_i\) whose coefficient \(*\)-algebras commute across different positions.
In each position choose \(U_i=G_{X_i}\) or \(H_{X_i}\).
Use the Kronecker product \(U=\bigotimes_i U_i\), multiplying the entries in the given algebra.
It contains the identity among its rows.
The output of \(U\) is assigned a subspace of each coordinate lift of \(\pi[U_i]\), where the other matrix indices carry identities.
Indeed, selecting the other output indices gives a matrix of the form \(U_i B\) by commutation of coefficients.
The \(2^l\) choices for \(l\) positions therefore give pairwise orthogonal assigned spaces.
Their traces sum to the full output dimension, by multiplying the sums of the two column counts at each position.
Faithfulness gives an orthogonal decomposition.
Every lifted projection is the sum of the pieces lying on its chosen side, since all other pieces lie in its complement.
Thus these lifted projections commute and
\[
                        \pi[U]=\prod_i\pi[U_i]^{(i)} ,               \tag{3}
\]
where the superscript denotes the coordinate lift.
With two positions, looking at matrix entries gives precisely commutation between the two sets of entries.
This proves the assertion even in a noncommutative ambient algebra.

For the rest assume \(A\) commutative.
Use the commutative unital \(C^*\)-algebra generated by the entries of all graph projections.
We use its character space and joint distribution with the standard Gelfand representation conventions of [C844](Yin_C_A0844_v1.md#symmetries-and-the-commutative-case) and [C1078](Yin_C_A1078_v1.md#the-commutative-case).
The trace is integration against a regular probability of full support by faithfulness.
In (3) repetitions of any one matrix are now allowed.

### One column at a time

At every character the rank of \(\pi_X\) is exactly the column count \(n\).
Indeed, alternating \(n+1\) copies on the output of the formal \(G_X^{\otimes(n+1)}\) gives zero by multilinearity over the commutative algebra.
This scalar operation kills the assigned space by the preceding rules, using its squared norm.
By (3) the corresponding exterior power of the evaluated subspace is zero.
Thus its dimension is at most \(n\), and equality everywhere follows from continuity of the trace of the matrix projection, full support and its integral \(n\).

Write \(v_X\) for the column of maximal minors of \(G_X\), ordered with its leading \(1\) first.
For \(n>0\), wedging the outputs of \(n\) copies formally lands in the span of \(v_X\).
This follows on basis columns from the alternating formula.
Since \(v_X\) itself is a graph column, the assigned wedge lands in \(\pi[v_X]\).
At each character both sides have dimension one, so this projection is the exterior line of the assigned space.
The projection onto an \(n\)-plane is recovered linearly from the projection onto its exterior line.
For instance for a unit exterior vector \(\xi\), the squared length of contraction of \(\xi\) by a vector \(z\) equals the squared length of the projection of \(z\) onto the plane.
Expand in an orthonormal basis of the plane to see this identity and polarize.
The same recovery holds formally for (1) from \(v_X v_X^*/(v_X^*v_X)\).
Indeed \(v_X^*v_X=\det(G_X^*G_X)\) by the determinant expansion.
The contraction with a single row replaces that determinant by its first variation in the direction \(G_X^*zz^*G_X\), by expansion in minors of the stack with an extra row \(z^*G_X\) weighted by a scalar.
Expanding instead by the adjugate and dividing by the original determinant gives \(z^*P_Xz\).
Empty input has zero projection.
Consequently the algebra in (1) and the concrete graph entries are both generated by their single-column cases.

### Relations in the localization

For a column \(v=[1;a_1;\ldots;a_j]\) write \(P[v]=vv^*/(v^*v)\).
Any polynomial relation between the entries of these projections is a linear combination of entries of a single tensor product of such projections.
Use a factor for every occurrence, replacing unused factors by their trace one, and use transposed entries for conjugates.
Thus for some tensor product column \(U\) and scalar matrix \(L\) the relation reads \(U^*L U/(U^*U)=0\) in \(A_+\).
No injectivity of \(A\rightarrow A_+\) is needed.
Some product of denominators kills \(U^*L U\) already in \(A\).
Write this product as \(V^*V\) with \(V\) another tensor product of graph columns.
Then
\[
                   (U\otimes V)^*(L\otimes I)(U\otimes V)=0
\]
over \(A\).
By (3) and the graph rule this identity holds on the assigned tensor lines.
Taking the scalar trace at each character proves the original relation on the assigned projections, since the extra line has trace one.

This gives a representation of \(\mathcal B(A)\) in the commutative graph algebra, and hence a joint probability on \(K(A)\).
Conversely at each character of \(\mathcal B(A)\) the matrices \(P_X\) are projections of the right trace by direct multiplication and cyclicity over the commutative localization.
All graph orthogonality identities hold.
Characters are specified by these bounded entries subject to their closed algebraic relations, so their space is compact in the product topology.
Integration gives a graph law on taking the multiplication representation with its faithful trace modulo null functions.
Joint moments determine the measure and its topology by uniform density of the selfadjoint coordinate algebra in the continuous functions.
This gives the first assertion, including the empty-space convention if there is no law.

### Real points

Assume \(A\) finitely generated.
Take selfadjoint generators using real and imaginary parts.
Then \(A_+\) is obtained from a quotient of a polynomial ring by real equations by allowing inverses of sums \(1+\sum a_i^*a_i\).
The selfadjoint relations among finitely many selfadjoint generators are real polynomial equations.
There is a finite list sufficient for them, by the polynomial basis theorem, or directly by choosing polynomials for the finitely many minimal leading monomials as in the [upward closed set argument of C393](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action).
Taking real and imaginary parts also handles all complex relations.

Fix a character \(\chi\) of \(\mathcal B(A)\).
A basic neighborhood may be given by finitely many strict inequalities \(q_i>0\) on selfadjoint elements of this algebra satisfied at \(\chi\).
Introduce real auxiliary variables for the finitely many inverse denominators occurring in expressions for these elements, with equations imposing the inverses.
Then the \(q_i\) can be taken as real polynomials in the enlarged list of variables.
Real solutions give \(*\)-characters of \(A\) in the required neighborhood.

If there is no solution, [the Positivstellensatz for sign conditions](../audits/literature/LPR20/readme.md#sign-certificates) gives an identity in \(A_+\)
\[
                 \prod_i q_i^{2a_i}+\sum_j b_j^2
                                    \prod_i q_i^{e_{ij}}=0,         \tag{4}
\]
where the exponents are nonnegative integers and \(b_j=b_j^*\in A_+\).
Indeed the real equations vanish in this localization.
The \(b_j\) need not lie in \(\mathcal B(A)\).
Write \(b_j=c_j/d\) with \(c_j=c_j^*\in A\) and a common product \(d\) of the stated denominators.
Since products of sums of squares in this commutative algebra are sums of squares,
\[
                 D=d^2+\sum_j c_j^2=1+\sum_l t_l^*t_l
\]
where the list includes each \(c_j\) and a decomposition of \(d^2-1\).
Thus \(c_j^2/D,\ d^2/D\) belong to \(\mathcal B(A)\) and are nonnegative at \(\chi\), by the diagonal entries of the graph projection of the column with entries \(t_l\) and their sums.
They sum to one.
Multiplying (4) by \(d^2/D\) gives a combination of strictly positive numbers at \(\chi\) with these nonnegative weights, a contradiction.
This proves density.
Finite mixtures suffice for the laws by approximating the integrals of finitely many continuous functions at once, using a finite cover on which their oscillations are small.

### Fractions on an abelian group

Use [the Fourier identification of C455](Yin_C_A0455_v1.md#projections-on-direct-powers).
Finitely many coefficients involve a finitely generated free abelian subgroup \(\Delta_0\subseteq\Delta\).
Restriction to \(\widehat{\Delta_0}\) sends Haar measure to Haar measure, as is also seen from the integrals of the monomials.
A nonzero Laurent polynomial vanishes on a Haar null set by induction on the number of variables and the finite zero set in one variable.
Thus every nonzero fraction defines an affiliated unit.
The division closure and regular closure of \(\mathbb C\Delta\) here both equal \(K\).
The assertion on the regular law follows by [C1115 (1)](Yin_C_A1115_v1.md#graph-laws-on-a-regular-closure), or by uniqueness of the inverse graph for each denominator in [C1111](Yin_C_A1111_v1.md#vertical-and-horizontal-parts).

Take a finite collection of moments of graph projections over \(K\).
All entries of the matrices being tested lie in the finitely generated \(*\)-algebra of Laurent polynomials on \(\widehat{\Delta_0}\) with a finite list of nonzero denominators and their adjoints inverted.
Restrict a proposed law to this algebra.
The second assertion approximates these moments by finite mixtures of torus evaluations where the denominators are nonzero.
There the tested graph entries are continuous on a neighborhood.
Approximate each such evaluation by averaging on that neighborhood with a continuous nonnegative density of integral one supported sufficiently near the point.
Mix the densities and add a small positive proportion of Haar probability, making the density strictly positive.
The graph entries are bounded everywhere they are defined, so this last change has arbitrarily small cost.
Pull back the density to \(Z\).
This gives a faithful ordinary realization on the entire field.
The finite tests prove the third assertion.

### Algebraicity over the regular law

For \(h\) transcendental the actual \(*\)-algebra \(K[h]\) is polynomial in one selfadjoint variable.
Send it to successive real constants tending to infinity and leave the field fixed.
Any cluster graph law has vertical dimension one at \(h\) by [C1111 (3)](Yin_C_A1111_v1.md#vertical-and-horizontal-parts).

If \(h\) is algebraic, let \(p(T)=\sum_{j=0}^d a_jT^j\) be its monic minimal polynomial.
This means the monic generator of the relation ideal in \(K[T]\).
It is fixed under conjugation by uniqueness and is square-free since \(L^0(Z,\mu)\) is reduced.
At almost every character of the graph algebra the graphs of the finitely many coefficients are ordinary lines over the corresponding point of \(Z\).
Indeed the restriction to \(K\) is its prescribed law.
Take a tensor product consisting of the graph column of the coefficient list and \(d\) copies of the graph column for \(h\).
The polynomial equation is a scalar linear row killing that column, selecting in term \(j\) the coefficient \(a_j\) and \(j\) output positions of \(h\), with all other positions inputs.
By (3) the row kills the assigned tensor line.
If the \(h\) line were vertical, only the leading term could remain and it would be nonzero since \(a_d=1\).
Thus the line is finite almost everywhere and its value is a real root, by selfadjointness or the scalar graph orthogonality identity.
Tightness on the generators now gives an ordinary law on the whole algebra.

For precision the unitary characters from \(\Delta\) give a \(Z\)-valued coordinate with Haar law since the group is countable and their joint distribution is fixed.
Every individual rational function is the corresponding measurable function of this coordinate almost everywhere.
The joint law of this coordinate with the real value of \(h\) is a probability on \(Z\times\mathbb R\) concentrated on the evaluated roots, with first marginal \(\mu\).
All other graphs are determined by these coordinates.
Conversely any such probability gives an affiliated representation since \(K[h]=K[T]/(p)\) and every field denominator remains invertible almost everywhere.
This is the asserted meaning of random choice.

The least and greatest real roots can be selected measurably wherever roots exist.
Indeed existence in a compact rational interval is tested by zero infimum of the absolute polynomial value over a countable dense subset of the interval.
Use countable unions of these tests to locate the extremes.
If the two differ on positive measure their distributions over \(Z\) differ, for example by integrating a bounded strictly increasing function of the selected root.
This proves the uniqueness criterion.

Finally take \(Z=\mathbb T\) with coordinate \(z\) and \(h\) the real cube root of \((z+z^{-1})/2\).
A cube in \(\mathbb C(z)\) cannot have a pole of order one at zero.
Hence \(T^3-(z+z^{-1})/2\) is irreducible over \(K\), since a reducible cubic has a root.
It has just one real root at each point of the circle.
This proves the last assertion and separates (2) and uniqueness from membership in the division closure.

## Current assessment

[Selected decision](#decision-reviewed-commutative-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:51 |
| status | open |
| reason | The tensor incidence argument, localization at sums of squares, density and the distinction between tightness and rationality need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Commutation, scalar coordinates, probability measures, finite generation, abelian fractions and algebraicity at the regular law. |
| argument | [Argument](#argument) | Tensor products, exterior lines, real certificates, density by positive Haar weights, root choices and example. |
| dependency | [C1111](Yin_C_A1111_v1.md#decision-reviewed-graphs) | Graph projection rules, compactness, generator tightness and inversion. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Commutative representation and support via joint distribution. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Character topology and commutative recovery with arbitrary generating families. |
| dependency | [LPR20](../audits/literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 with sign conditions over the reals and the monoid and cone in Definition 1.2.4. |
| dependency | [C455](Yin_C_A0455_v1.md#decision-reviewed-diagonal-projections) | Fourier model on the dual group. |
| dependency | [C1115](Yin_C_A1115_v1.md#decision-reviewed-vertical-excess) | Fixed regular law on the division closure. |
| support | [C393](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Finite monomial basis argument for the defining ideal. |

### Decision reviewed-commutative-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:05 |
| status | proved |
| reason | The tensor incidence argument controls all products of graph entries. The sign certificate uses weights already in the bounded algebra, and the extension test distinguishes algebraicity from uniqueness of the real root. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Commutation, scalar coordinates, probability measures, finite generation, abelian fractions and algebraicity at the regular law. |
| argument | [Argument](#argument) | Tensor products, exterior lines, real certificates, density by positive Haar weights, root choices and example. |
| dependency | [C1111](Yin_C_A1111_v1.md#decision-reviewed-graphs) | Graph projection rules, compactness, generator tightness and inversion. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Commutative representation and support via joint distribution. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Character topology and commutative recovery with arbitrary generating families. |
| dependency | [LPR20](../audits/literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 with sign conditions over the reals and the monoid and cone in Definition 1.2.4. |
| dependency | [C455](Yin_C_A0455_v1.md#decision-reviewed-diagonal-projections) | Fourier model on the dual group. |
| dependency | [C1115](Yin_C_A1115_v1.md#decision-reviewed-vertical-excess) | Fixed regular law on the division closure. |
| support | [C393](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Finite monomial basis argument for the defining ideal. |
| review | [R1072](../audits/reviews/Yin_R_A1072_v1.md#finding) | All four assertions with the localization, positivity and Haar inputs. |
