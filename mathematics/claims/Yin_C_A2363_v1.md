---
author: Yin
---

# Multiplier comparisons in the generated cover and restriction of scalar valuations

On 29 December 2026 UTC I tested the analytic forgetful maps of [A0009 v6](../tasks/Yin_T_A0009_v6.md#completion-criteria) on [S116](../strategies/Yin_S_A0116.md#route).
In a non-selfadjoint operator algebra the column and row comparisons have exact meanings in the same \(C^*\)-envelope.
Three different requirements arise for maps.
One can ask for separate preservation of the comparisons, for a single extension preserving adjoints, or for restriction of all bilateral valuations, including their central mark tests.

## Statement

### Two orders from the norms

Let \(\mathcal A\) be a unital complex operator algebra with the analytic structure of [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes), represented in the minimal generated \(C^*\)-cover \(E\) of [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover).
Use the stabilized multiplier-norm preorders of [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations).
For rectangular matrices with common column count or common row count, respectively, we have
\[
 \begin{split}
   P\preceq_{\rm c}^{\rm nm}Q
      &\quad\Longleftrightarrow\quad P^*P\le Q^*Q\ \text{in matrices over } E,\\
   P\preceq_{\rm r}^{\rm nm}Q
      &\quad\Longleftrightarrow\quad PP^*\le QQ^*\ \text{in matrices over } E .
 \end{split}
 \tag{1}
\]
Explicitly, the left test in the first line is
\(\|(P\oplus I_r)X\|\le\|(Q\oplus I_r)X\|\) for all finite \(r\ge0\) and matching rectangular \(X\) over \(\mathcal A\).
In the second line multiply on the left instead.
Thus each order can also be evaluated on any single faithful maximal realization used to construct \(E\).
The result holds for every matrix algebra \(M_m(\mathcal A)\) in \(M_m(E)\).

### Separate and joint comparisons

Let \(h:\mathcal A\to D\) be a unital complex-linear map into a unital \(C^*\)-algebra.
Apply it to each entry of rectangular matrices.
Call preservation of both lines of (1) **separate preservation**, where in \(D\) one uses the positive orders on the right.
The following are exact tests.

1. Preservation of the column comparisons alone is equivalent to the following condition in a fixed faithful unital Hilbert space representation of \(D\).
   The action of \(h\) is the restriction to an invariant subspace of a unital \(*\)-representation of \(E\), with invariance required for \(\mathcal A\).
   Preservation of the row comparisons alone is equivalent to the corresponding assertion with invariance for \(\mathcal A^*\) and compression for \(h\).
2. The map \(h\) extends to a unital \(*\)-homomorphism \(E\to D\) if and only if it preserves at all sizes the **joint** comparisons
   \[
        P^*P+RR^*\le Q^*Q+SS^* .
     \tag{2}
   \]
   Here \(P,Q\) have \(n\) columns and \(R,S\) have \(n\) rows, with all entries taken from \(\mathcal A\).
   The extension is unique.

Each one-sided condition already implies that \(h\) is a completely contractive homomorphism.
In particular these tests apply to maps into another unital operator algebra by taking \(D\) to be its envelope.
A unital completely contractive homomorphism may fail even one of the separate requirements.
Both together can hold without (2).

### Restricting valuations at scale one

Use the scalar spectra in Definitions 2 and 3 of C1258 v2 with the multiplier preorders throughout, including on matrix algebras.
Suppose \(h\) is a unital complex algebra homomorphism, without a prior continuity assumption.

* Separate preservation suffices for entrywise restriction of tracial valuations from \(M_m(D)\) to \(M_m(\mathcal A)\) for every \(m\ge1\).
* Every bilateral valuation on \(M_m(D)\) restricts to a bilateral valuation on \(M_m(\mathcal A)\) for every \(m\ge1\) if and only if there is separate preservation and
  \[
               \|h(U)^{\mathsf T}\|\le\|U\|
                \quad\text{for every rectangular }U\text{ over }Z(\mathcal A).
   \tag{3}
  \]
  The transpose exchanges array positions without taking adjoints.

All the restriction maps thus obtained are continuous affine in the pointwise topologies.
For the inclusion \(\mathcal A\subset E\), (3) amounts to invariance of the norms under transposition on the center.
It can fail for a commutative subalgebra of \(M_3(\mathbb C)\).
Conversely all the indicated valuation restrictions can hold for a character which has no extension to a character on \(E\).
In that example even its individual bilateral and tracial valuations pulled back from the scalars cannot be obtained by restricting the respective valuations of \(E\).

## Argument

### Reading a column in a maximal realization

Use the maximal unital complete isometry \(\mathcal A\subset E\subseteq\mathcal B(H)\) constructed in C2357.
Maximality says that \(H\) reduces every dilation by a unital completely contractive linear map.
We use two elementary extension steps.
A unital complete contraction on a unital subspace of a \(C^*\)-algebra with values in bounded operators has a unital completely positive extension and hence a Stinespring dilation, by the proof in C2357.
We also need the rectangular version for a complete contraction on a subspace, without unit.
We give details to track the two corners.
Compare [Pau02](../audits/literature/Pau02/readme.md#yin), Lemma 8.1 and Theorems 8.2–8.3 on pp. 98–101.
The idea of a fixed lower entry is related to [Blecher, Effros and Zarikian](../audits/literature/BEZ02/readme.md), Theorem 4.6 in their preprint on endomorphisms of operator spaces.

Let \(W\subset M_{d,1}(E)\) be a linear subspace, and \(u:W\to\mathcal B(H,K)\) a complete contraction.
In \(M_{d+1}(E)\) use the subspace and map
\[
 \begin{pmatrix}\lambda I_d&w\\ z^*&\mu1\end{pmatrix}
 \longmapsto
 \begin{pmatrix}\lambda I_K&u(w)\\u(z)^*&\mu I_H\end{pmatrix},
 \qquad w,z\in W,\quad \lambda,\mu\in\mathbb C .
\]
This is completely positive.
At any matrix size the diagonal blocks of a positive input are positive scalar arrays tensored with identities.
Add \(\delta I\) to both for \(\delta>0\), and normalize both by their inverse square roots.
The new off-diagonal block is a contraction by block elimination and remains in the amplified subspace.
The image block is still contractive since \(u\) is completely contractive and commutes on amplifications with these scalar operations.
Undo the normalization and take \(\delta\downarrow0\).
Thus the map is unital completely positive and completely contractive by the positive two by two block test.
If needed take its continuous extension to the closure.

Extend and dilate it by the preceding unital step.
The two complementary diagonal projections compress to the two coordinate projections on \(K\oplus H\), so the first acts by identity on \(K\) and zero on \(H\), and conversely for the second.
Indeed the norm squared of the projection of a vector equals its scalar product with that projection, so there is no perpendicular part when the compression acts by identity or zero.
A unital representation of \(M_{d+1}(E)\) identifies with \(d+1\) copies of the space of a representation \(\pi\) of \(E\), with matrices acting by \(\pi\) entrywise.
To see this take the last diagonal range and use the matrix units in the last column as unitaries onto the other diagonal ranges.
Thus for isometries \(V:K\to H_\pi^d\), \(U:H\to H_\pi\) we have
\[
                            u(w)=V^*\pi(w)U.
 \tag{4}
\]

For \(P,Q\) of sizes \(p\times n,q\times n\), a column comparison on the left of (1) gives a complete contraction
\[
      u:\binom{Qx}{a}\longmapsto\binom{Px}{a},
             \qquad x\in M_{n,1}(\mathcal A),\quad a\in\mathcal A.
 \tag{5}
\]
Indeed at size one the norm inequality gives well-definedness.
At size \(m\), after a row permutation, the input is a column of two blocks with top \((I_m\otimes Q)X\) and bottom \(Z\), where \(X\) has size \(mn\times m\) and \(Z\) size \(m\times m\).
Replace each of the \(m\) copies of \(Q\) in turn by \(P\).
The remaining rows are an arbitrary permissible extra block for the comparison, after permutation, since all their entries are in \(\mathcal A\).
Each replacement can only decrease the norm.
This proves the assertion at all sizes.

Apply (4) with \(d=q+1\), \(K=H^{p+1}\) and this map.
Write \(J_i\) for injection into the \(i\)-th summand, with the space clear from the argument.
In (5) take \(x=0,a=1\).
Then \(V^*J_{q+1}U=J_{p+1}\), hence \(VJ_{p+1}=J_{q+1}U\) by equality of norms under compression.
Now \(x=0\) and arbitrary \(a\) give \(U^*\pi(a)U=a\).
By maximality \(UH\) reduces \(\pi(\mathcal A)\), so \(\pi(a)U=Ua\).
Taking \(x\) to be the \(n\) coordinate columns in (5), \(a=0\), gives
\[
                P=V^*
                  \binom{(I_q\otimes U)Q}{0}.
\]
It follows that \(P^*P\le Q^*Q\).
The reverse implication in (1) follows by adjoining identities and conjugating by \(X\).
The adjoint algebra on \(H\) is again maximal, since any dilation converts to one for \(\mathcal A\) by applying adjoints to the input and output.
Applying the column result there gives the row result.

For \(M_m(\mathcal A)\) the forward implication just proved uses only the column test (5) at all sizes.
Equivalently one can flatten all blocks over \(\mathcal A\).
The stabilized test over \(M_m(\mathcal A)\) implies the one over \(\mathcal A\) for the flattened arrays by padding the number of extra rows and the number of output columns of \(X\) to multiples of \(m\) with zeros.
The converse is immediate, as is the corresponding assertion for rows.
This proves (1) at every amplification.

### One dilation or two

Represent \(D\) faithfully on \(H_0\).
For the column test define on the span \(\mathcal S_{\rm c}\) of products \(a^* b\) the rule
\[
                        a^* b\longmapsto h(a)^*h(b).
\]
Preservation makes this well defined and completely positive.
In detail, start with formal complex linear combinations of products and their adjoints, using the displayed rule and linearity.
It respects formal adjoints.
A formally selfadjoint matrix expression is a difference of two sums of column squares.
Indeed collect rows \(u,v\) supported in single positions, absorb scalar coefficients in them, and write the expression as a sum of \((u^*v+v^*u)/2\).
Each such term is \(((u+v)^*(u+v)-(u-v)^*(u-v))/4\).
Stack rows to combine the positive and negative sums separately.
A relation equal to zero gives a comparison in both directions, so both Hermitian parts of any zero expression map to zero.
Every positive input matrix over that span admits a formally selfadjoint expression by symmetrizing.
Its comparison with zero proves positivity at that size.
The map is unital and agrees with \(h\) by using \(a=1\).

By the unital extension and dilation step there is a unital representation \(\pi\) of \(E\) compressing to this map on \(\mathcal S_{\rm c}\).
For \(a\in\mathcal A,\xi\in H_0\), the squared norm of \(\pi(a)\xi\) is \(\langle\xi,h(a)^*h(a)\xi\rangle\), the squared norm of its compression.
Thus \(H_0\) is invariant for \(\mathcal A\), proving multiplicativity and complete contractivity.
Conversely an invariant realization gives the required comparisons by testing norms of column outputs.
Use the same argument on adjoints for rows.

With the joint comparisons perform the construction once on the span of both kinds of products, \(a^*b\) and \(cd^*\).
The same formal argument works using columns in place of rows for the extra terms.
It gives exactly a difference of the sums in (2).
Now the compressed space is invariant for both sets of generators and hence reduces all of \(\pi(E)\).
This is also the multiplicative domain argument of [Pau02](../audits/literature/Pau02/readme.md#yin), Theorem 3.18.
Compression is a \(*\)-homomorphism whose range lies in \(D\), since \(E\) is generated by \(\mathcal A\) and the image of the faithful representation of \(D\) is closed.
Its values on the generators give uniqueness.
Conversely applying a \(*\)-homomorphism at any size to an inequality proves preservation of (2).

### Why central marks need another test

By [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) the two orders on any \(M_m(D)\) are the positive orders.
Formulas (4) and (5) there exhaust the scalar valuations of \(M_m(D)\).
Assume first that \(h\) preserves the two comparisons separately.
This works at every amplification by flattening as in (1).
The tracial rules (13)–(14) of C1258 v2 therefore pull back directly, as do the affine substitution rules of (9)–(10) there.
All other bilateral rules except the central mark tests pull back as well, since entrywise substitution respects identity, sums and products.

Fix \(m\ge1\) and a state on \(M_m(D)\).
Represent it by a unit vector \(\xi\) in its GNS representation on \(K\), and write the entries after substitution directly as operators on \(K\).
By (4) of C2361 its left valuation at \((A,B)\), with \(A\) of size \(p\times n\) and \(B\) having \(k\) columns \(b_j\), is
\[
           \sum_{j=1}^k\ \inf_{z_j\in K^n}
                   \big(\|z_j\|^2+\|Az_j+b_j\xi\|^2\big).
 \tag{6}
\]
Indeed the minimizer is \(-(I+A^*A)^{-1}A^*b_j\xi\).
Substituting gives the inverse of \(I+AA^*\) in the formula, since
\(I-A(I+A^*A)^{-1}A^*=(I+AA^*)^{-1}\).

Let \(U\) be a \(k\times\ell\) matrix over the center of \(M_m(\mathcal A)\) with \(U\preceq_{\rm r}^{\rm nm}I_k\), equivalently \(\|U\|\le1\) by (1).
The center consists of \(zI_m\) with \(z\in Z(\mathcal A)\), by commuting with the scalar matrix units and all diagonal copies.
A matrix of such entries is a permutation of \(m\) diagonal copies of the matrix of the \(z\)'s.
Consequently (3) makes the transpose of the represented array of operators a contraction, since the GNS representation is contractive also on matrices.
Call its original entries \(u_{jt}\).
For the mark \(BU\) try \(z'_t=\sum_j u_{jt}z_j\), with each \(u_{jt}\) acting on every coordinate.
Centrality before substitution gives
\[
           Az'_t+(BU)_t\xi=\sum_j u_{jt}(Az_j+b_j\xi).
\]
Contractivity of the transpose bounds both sums of squares in (6) by their sums before mixing.
Taking infima proves the left central test.
For the right test use the adjoint expression in (4) of C2361 with \(W^*\) for the left multiplier \(W\) in C1258 v2 (10).
Its entries commute with the adjoint entries, and the transpose bound for its image follows by taking the adjoint of the transpose bound for \(W\).
This proves sufficiency.

Conversely assume restriction of every bilateral valuation at every size.
Suppose \(P^*P\le Q^*Q\) with \(n>0\) columns.
Use \(m=n\) and form single columns \(\widetilde P,\widetilde Q\) over \(M_n(\mathcal A)\) by replacing each row by a matrix having that first row and zeros elsewhere.
After flattening the column squares are unchanged.
By (1) the comparison holds for these columns.
Apply the left affine rule (9) of C1258 v2 with empty baselines, one mark, and the empty substitution parameters.
The pulled-back valuations therefore order the empty values on \(\widetilde P,\widetilde Q\).
Use the vector states of \(M_n(D)\) in the amplified faithful representation on \(H_0^n\).
For a unit vector \((\xi_j)\) the first value is
\[
                        \sum_i\left\|\sum_j h(P_{ij})\xi_j\right\|^2
\]
by (4) of C2361, with the same expression for the second using \(Q\).
Thus the column comparison is preserved.
The right affine rule gives the row comparison by replacing each column with a matrix supported on its first column and using the adjoint expression.
Empty sizes contribute only zero.

For a central contraction \(U=(u_{jt})\) over \(\mathcal A\) with \(k>0\) rows, take the amplification \(m=k\) and use as central mark multiplier the matrix of \(u_{jt}I_k\).
As above this is a contraction.
Use empty baseline and the single row of marks
\(B=[E_{11}\ E_{12}\ \cdots\ E_{1k}]\) over \(M_k(\mathcal A)\).
The test (9) on any unit vector \((\xi_j)\in H_0^k\) forces
\[
              \sum_t\left\|\sum_j h(u_{jt})\xi_j\right\|^2
                    \le \sum_j\|\xi_j\|^2.
\]
This is (3) after scaling, since the faithful representation preserves the matrix norms.
This proves necessity.
Every restriction uses fixed coordinates and is continuous affine.
For the inclusion into \(E\), transposing twice gives the stated equality of norms.

### Three separations

First let \(\mathcal A\) be the upper triangular algebra in \(M_2(\mathbb C)\).
The first diagonal character is completely contractive and preserves column comparisons using the first invariant coordinate.
It fails row preservation since \(E_{11}E_{11}^*=E_{12}E_{12}^*\) with character values \(1,0\).
The last diagonal character reverses the roles, using \(E_{22}^*E_{22}=E_{12}^*E_{12}\).

Next use the algebra
\[
  \mathcal A=\left\{
       \left(\begin{pmatrix}a&x\\0&b\end{pmatrix},
             \begin{pmatrix}c&y\\0&a\end{pmatrix}\right)
                 \ \middle|\ a,b,c,x,y\in\mathbb C\right\}
          \ \subseteq M_2(\mathbb C)\oplus M_2(\mathbb C).
\]
Its envelope is the displayed direct sum.
Indeed \(X=(E_{12},0)\) and \(Y=(0,E_{12})\) generate the summands with their adjoints, and every nonzero closed ideal in the direct sum kills one of \(X,Y\) on passing to the quotient.
By C2357 no such quotient gives the minimal cover.
The character \(h=a\) has an invariant realization in the first summand and a realization invariant for adjoints in the second.
It also satisfies (3) by scalar transposition and complete contractivity.
Yet \(P=(E_{11},E_{22})\) satisfies
\[
                         P^*P=XX^*+Y^*Y,
\]
while \(h(P)=1\) and \(h(X)=h(Y)=0\).
Thus (2) fails.

If the pulled-back scalar bilateral valuation came from a state \(\varphi\) of the envelope, empty evaluations on the left at \(P,Y\) and on the right at \(X\) would give
\(\varphi(P^*P)=1,\ \varphi(Y^*Y)=\varphi(XX^*)=0\), a contradiction.
For a tracial valuation on the envelope the values at \(P,Y,X\) are the trace values at \(P^*P,Y^*Y,X^*X\) respectively, since these are projections and \(\log_2(1+t)=t\) at \(0,1\).
Traciality equates the last one to the value at \(XX^*\), giving the same contradiction.

Finally use the commutative algebra
\[
               \mathcal A=\mathbb C I_3+\mathbb C E_{13}+\mathbb C E_{23}
                         \subseteq M_3(\mathbb C).
\]
Its two generators with their adjoints generate the full simple algebra, hence the envelope.
For the inclusion, (2) holds but \(U=[E_{13}\ E_{23}]\) has norm \(1\) and transpose norm \(\sqrt2\).
Already at \(m=1\) the third vector state gives a failure of the left central test.
With empty baseline the mark \(1\) has value \(1\) and the mark \(U\) has value \(2\).
Thus even with the two orders identified by (1), the central condition has independent content.

## Current assessment

[Selected decision](#decision-reviewed-multiplier-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:22 |
| status | open |
| reason | The order, extension and restriction criteria and the separating examples await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stabilized orders, separate and joint dilation tests, exact bilateral restriction and the tracial implication. |
| argument | [Argument](#argument) | Column contraction, maximality, positive spans, central mixing, amplified tests and three separations. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Operator algebras with the prescribed matrix norms and their realizations. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Maximal realization, extension and dilation for unital subspaces, minimal cover and quotient criterion. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Compatibility, stabilized comparisons and the two scalar valuation rules. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Hermitian order and normalized state and trace formulas on matrix algebras. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Chapter VIII on positivity, GNS and faithful representations, isometry and closed range. |
| support | [Pau02](../audits/literature/Pau02/readme.md#yin) | Two by two system, extension, dilation and multiplicative domains as specified above. |
| support | [BEZ02](../audits/literature/BEZ02/readme.md) | Attribution for the related column test on endomorphisms of operator spaces. |

### Decision reviewed-multiplier-orders

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:28 |
| status | proved |
| reason | I accept the proof of the two order identities, the single-dilation criterion and the valuation tests. The norm-one convention uses nonzero unital algebras. The condition for tracial restriction here is sufficient and the bilateral equivalence is for all amplifications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stabilized orders, separate and joint dilation tests, exact bilateral restriction and the tracial implication. |
| argument | [Argument](#argument) | Column contraction, maximality, positive spans, central mixing, amplified tests and three separations. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Operator algebras with the prescribed matrix norms and their realizations. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Maximal realization, extension and dilation for unital subspaces, minimal cover and quotient criterion. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Compatibility, stabilized comparisons and the two scalar valuation rules. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Hermitian order and normalized state and trace formulas on matrix algebras. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Chapter VIII on positivity, GNS and faithful representations, isometry and closed range. |
| support | [Pau02](../audits/literature/Pau02/readme.md#yin) | Two by two system, extension, dilation and multiplicative domains as specified above. |
| support | [BEZ02](../audits/literature/BEZ02/readme.md) | Attribution for the related column test on endomorphisms of operator spaces. |
| review | [R2331](../audits/reviews/Yin_R_A2331_v1.md#finding) | Complete independent verification of the statement and argument, including the central mark test and all three examples. |
