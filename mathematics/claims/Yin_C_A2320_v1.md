---
author: Yin
---

# Two commutators and a fixed action on 168 coordinates

I obtained this reduction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The length of the initial balanced product and its matrix size disappear in the final test.
The noncentral version of the construction will also allow a prescribed right factor in an operator norm.

## Statement

For a discrete group \(H\) use the actual division closure \(D_K(H)\) or star-regular closure \(R_K(H)\) of the group ring for \(K=\mathbb Q,\mathbb C\), inside the affiliated algebra for left convolution.
Write \(\mathcal A\) for the chosen ring.
We use its units and put \([P,Q]=PQP^{-1}Q^{-1}\).
An extension of groups uses the natural inclusion of the rings.

Let \(D=\mathrm{SL}_2(\mathbb F_7)/\{\pm I\}\).
On its 168 elements take the permutations \(u,v\) given by left multiplication by the respective images of
\[
           S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
           ST,\quad T=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\]
Fix a \(v\)-cycle \(O\) once for all.
For any group \(L\) use the automorphisms \(\alpha,\beta\) permuting the factors of \(L^D\) by \(u,v\).
Write \(\iota_d\) for the inclusion into factor \(d\) and define
\[
 \begin{split}
         J(Z)&=\prod_{d\in O}\iota_d(Z),\\
         X(Y)&=\alpha(Y)^{-1}Y,\qquad
         W(Y)=\beta^2(X(Y))\,\beta(X(Y))\,X(Y).                        \tag{1}
 \end{split}
\]
Here \(Z\) is a unit on \(L\) and \(Y\) is a unit on \(L^D\).
In particular \(Y\) is unrestricted by equations.
The map \(J\) is multiplicative and sends a scalar \(q\) to \(q^3\).

### Arbitrary products of commutators

For every finite product \(Z\) of commutators of scalar units on \(H\), there is an overgroup \(L\) with
\[
             Z=[P,Q][R,s],\qquad W(Y)=J(Z),                           \tag{2}
\]
where \(P,Q,R\in\mathcal A(L)^\times\), \(s\in L\) and \(Y\in\mathcal A(L^D)^\times\).
One can require \(Y\) to be a product of units in at most 84 distinct factors, one preselected factor per \(u\)-cycle.
The overgroup preserves finite generation, finite presentability and torsion-freeness whenever present.
No centrality of \(Z\) is needed.

### Balanced matrix products

Take one of the classes of finitely generated or finitely presented torsion-free groups.
The following are equivalent, with the group allowed to change in the class.

1. For some \(H\) in the class there are invertible matrices \(U_i\) of a common positive size \(n\) over \(R_K(H)\), and a balanced product
   \[
          \prod_j \gamma_j(U_{i(j)})^{\epsilon_j}=\lambda I_n,\quad
          \lambda\in K^\times,\quad |\lambda|\ne1,\qquad
          \sum_{j:\,i(j)=i}\epsilon_j=0\quad\text{for each }i,          \tag{3}
   \]
   using group automorphisms \(\gamma_j\) acting entrywise and signs \(\epsilon_j=\pm1\).
2. On some group in the class, \([P,Q][R,s]=q\) for three scalar units and one group element as in (2), where \(q\in K\) is real and greater than one.
3. On the fixed permutation action in (1) with \(L\) in the class one has \(W(Y)=q^3\) for such a \(q\).

In 2 and 3 use \(D_K\) for the finitely generated class and \(R_K\) for the finitely presented class.
In 3 the restriction to products on the preselected factors is optional.
For finitely generated torsion-free groups the first condition is also equivalent to using just full Schur complements over \(KH\) in (3) as in [C2222](Yin_C_A2222_v1.md#balanced-products).
The equivalences are existential and need not preserve a prescribed multiplier.

For \(K=\mathbb Q\) either class of examples gives a fixed square integral matrix on a group in the same class with omitted-zero logarithmic determinant equal to minus infinity.
For \(K=\mathbb C\) one gets such a matrix at least on a finitely generated torsion-free group.
The result supplies no example of (3) in these classes.

## Argument

### Collecting commutators on different factors

The inclusions used here preserve trace, actual inverses and relative inverses by right coset decomposition, as in [C2317](Yin_C_A2317_v1.md#from-the-two-products-to-actual-commutators).
Operators on distinct direct factors commute by the tensor representation, also in the affiliated algebra.

Write \(Z=c_1\cdots c_k\) with \(c_i=[p_i,q_i]\), taking \(k\ge1\) by inserting the identity if needed.
Use
\[
                           L=H^k\rtimes\mathbb Z
\]
where the generator \(s\) shifts the factors cyclically from \(i\) to \(i+1\), identifying \(H\) with the first factor.
This group retains the stated properties by projection, the finite direct product and the finite action relations on the generators in a finite presentation.
For a list \((a_i)\) write \(\langle a_i\rangle\) for the product of its entries in their respective factors.
Set
\[
       P=\langle p_i\rangle,\qquad Q=\langle q_i\rangle,\qquad
       R=\langle z_i\rangle,\qquad
       z_1=1,\quad z_i=c_i^{-1}z_{i-1}\quad(2\le i\le k).
\]
Then \([P,Q][R,s]=\langle c_i z_i z_{i-1}^{-1}\rangle\) with \(z_0=z_k\).
All factors except the first give one and the first gives \(c_1\cdots c_k\), proving the first equality of (2).

### A single prescribed value at a vertex

The first column of a determinant-one matrix over \(\mathbb F_7\) has 48 choices and the second has seven, giving \(|D|=168\).
The matrices \(T\) and its conjugate by \(S\) generate upper and lower elementary additions by taking powers.
The given generators \(S,ST\) therefore generate \(\mathrm{SL}_2(\mathbb F_7)\) by elimination, since a nonzero pivot can be obtained by addition and a diagonal \(\operatorname{diag}(a,a^{-1})\) is the product
\[
  \begin{pmatrix}1&a\\0&1\end{pmatrix}
  \begin{pmatrix}1&0\\-a^{-1}&1\end{pmatrix}
  \begin{pmatrix}1&a\\0&1\end{pmatrix} S .
\]
Consequently \(u,v\) generate a transitive action.
Since \(S^2=(ST)^3=-I\) and \(T\) has order seven, \(u,v,u^{-1}v\) have all cycles of lengths \(2,3,7\), respectively.

Make a graph with the 56 cycles of \(v\) as vertices and the 84 pairs of \(u\) as edges, each occurrence \(d\) belonging to its \(v\)-cycle.
It is connected and has no loops since an element of order two cannot be in the cyclic group of order three in this regular action.
Right multiplication acts transitively on the vertices.
Deleting any single vertex leaves a connected graph, since this holds at a leaf of a spanning tree and hence everywhere by transitivity.
Discard two edges at \(O\), retaining one there.
The graph remains connected.

We seek units \(x_d\in\mathcal A(L)^\times\) with \(x_{ud}=x_d^{-1}\), equal to one on the two discarded pairs.
Impose the words \(x_d x_{vd} x_{v^2d}\) with target one at every vertex except \(O\), whose target is \(Z\).
At that vertex **only a single occurrence remains**.
Thus all cyclic rotations will have the exact same value even at the noncentral target.

We check that the resulting word has room for both commutators.
Use the [paired word count of C2317](Yin_C_A2317_v1.md#equations-on-cyclic-words).
Before deletion the successor on occurrences is \(v\) and the pairing is \(u\), so \(f\) counts the 24 cycles of \(vu\).
Deleting a pair first transposes its two occurrences on the input side of the successor-times-pairing permutation, then skips them in the resulting cycles.
Indeed this resumes the word just after each removed occurrence, skipping again if necessary.
No vertex word empties here, so there is no empty-word correction.
The first transposition joins distinct cycles since \(u\) is not in the cyclic group of order seven generated by \(vu\).
The second can increase the count by at most one.
Hence \(f\le24\) after both deletions.

Join the vertex equations along a spanning tree toward \(O\), eliminating a leaf at each step.
The final word has
\[
                      m=84-2-55=27,\qquad m+1-f\ge4 .
\]
To allow rotations during elimination prescribe the conjugacy class of \(Z\) at the root and retain the exact identity at the other vertices.
Eliminating a leaf sets its edge variable to the inverse of the remaining leaf word, up to the choice of sign, so substitution at the parent gives precisely the joined cyclic word.
The equivalence is reversible with this conjugacy condition.
By C2317 (5) the final word attains every product of two commutators.
Hence it attains \(Z\), and reversing the substitutions gives the required conjugacy class.
Conjugate every variable by the same unit to obtain exactly \(Z\).

Choose one preselected occurrence on each pair of \(u\).
Take \(Y\) to be the product of \(\iota_d(x_d)\) on these occurrences.
Then \(X(Y)\) is the product on all occurrences, since the partners take the inverse values.
In \(W(Y)\) the factors at \(d\) give \(x_{vd}x_{v^2d}x_d\).
All contributions away from \(O\) equal one and the three on \(O\) each give \(Z\).
This proves (2).

### Removing the matrix size

Suppose first that some complex group-ring matrix has nonintegral rank in the chosen class.
By [C2314 (2)](Yin_C_A2314_v1.md#statement), under the corresponding failure of [A0001](../tasks/Yin_T_A0001_v1.md#contract) or [A0004](../tasks/Yin_T_A0004_v2.md#contract) we get a product of commutators equal to \(1/2\) in the indicated rational ring.
Invert the product, using \([p,q]^{-1}=[q,p]\).
This supplies the scalar two in either coefficient field.

Suppose now that all complex group-ring ranks in the class are integral, and take (3).
Form \(J_0=H\rtimes F\) with \(F\) free on one generator per occurrence, acting by the given group automorphisms.
It remains in the same class by projection and the finite action relations as above.
The ring \(R_K(J_0)\) is a division ring equal to \(D_K(J_0)\).
Indeed a scalar in the regular closure has integral rank by the [projected graph calculation of C837](Yin_C_A0837_v1.md#projecting-a-solution-space) and its [algebraic operations](Yin_C_A0837_v1.md#the-algebraic-operations).
A nonzero scalar thus has both supports one and its relative inverse is an inverse.
The division closure inside this division ring is closed under adjoints by reversing expressions, and hence is itself star-regular.

In this ring all the \(\gamma_j(U_{i(j)})\) are matrix conjugates of the corresponding \(U_{i(j)}\) by group elements times \(I_n\).
Apply the [Dieudonné determinant as in C517](Yin_C_A0517_v1.md#statement).
In the abelianization of the unit group the terms on the left cancel by balance, so the class of \(\lambda^n\) is trivial.
Thus \(\lambda^n\) is a finite product of commutators of scalar units.
Taking its adjoint again gives a finite product of commutators, since the adjoint reverses products and sends \([p,q]\) to \([(q^*)^{-1},(p^*)^{-1}]\).
Multiplying the two values and inverting if necessary yields \(q=|\lambda|^{2n}\) or its reciprocal, chosen greater than one.

In both rank cases (2) now gives 2 and 3 of the statement, retaining the group restrictions.
Conversely 2 is a balanced product directly, and in 3 the three inverse occurrences of \(Y\) in (1) balance its three positive occurrences on the finite direct power.
Under the chosen action \(\alpha(X(Y))X(Y)=1\) since \(\alpha^2=1\), so 3 also gives precisely a solution of [C2317 (1)](Yin_C_A2317_v1.md#statement) for the triple \((2,3,7)\).

In the finitely generated case 2 uses only actual inverses.
The [linear systems of C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) write each of these units as a Schur complement of a full pivot with entries over \(KH\) on the resulting group.
The construction is algebraic, uses the same coefficients and allows unbounded outputs before any spectral comparison.
The whole matrix is full since the output is a unit.
Thus 2 supplies (3) with full Schur complements.
Conversely such complements lie in the regular closure by [matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions), and are units there by fullness.

For rational coefficients apply C2317 directly to 3.
For complex coefficients a finitely presented input also qualifies as a finitely generated input, so use the Schur form just obtained and [C2222 (3)](Yin_C_A2222_v1.md#balanced-products).
The cost of passing from complex to integral coefficients there need not preserve a prescribed group.

## Current assessment

[Selected decision](#decision-reviewed-fixed-permutations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:52 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two commutators, a fixed permutation word for noncentral values, balanced matrix tests and the integral consequences. |
| argument | [Argument](#argument) | Cyclic shift, deletion at one vertex, elimination, the two rank cases and the Schur form. |
| dependency | [C2317](Yin_C_A2317_v1.md#decision-reviewed-three-periods) | Coset and tensor inclusions, paired word values, cyclic joins and rational tail transfer. |
| dependency | [C2314](Yin_C_A2314_v1.md#decision-reviewed-two-conjugates) | Actual scalar commutators in the two rational rings under rank failure. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Integral rank for regular expressions under the group-ring hypothesis. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Multiplicativity and the diagonal rule of the Dieudonné determinant in a division ring. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual linear system for rational expressions, with arbitrary scalar coefficients retained. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Inversion of full square matrices over the actual regular closure. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Integral singular tail from a balanced product with arbitrary complex coefficients. |

### Decision reviewed-fixed-permutations

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:55 |
| status | proved |
| reason | Cyclic shifts collect any finite product on one factor. The selected vertex and the two deleted pairs give the exact noncentral value. R2288 confirms the word count, both rank branches and the integral transfers at the stated scopes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two commutators, a fixed permutation word for noncentral values, balanced matrix tests and the integral consequences. |
| argument | [Argument](#argument) | Cyclic shift, deletion at one vertex, elimination, the two rank cases and the Schur form. |
| dependency | [C2317](Yin_C_A2317_v1.md#decision-reviewed-three-periods) | Coset and tensor inclusions, paired word values, cyclic joins and rational tail transfer. |
| dependency | [C2314](Yin_C_A2314_v1.md#decision-reviewed-two-conjugates) | Actual scalar commutators in the two rational rings under rank failure. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Integral rank for regular expressions under the group-ring hypothesis. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Multiplicativity and the diagonal rule of the Dieudonné determinant in a division ring. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual linear system for rational expressions, with arbitrary scalar coefficients retained. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Inversion of full square matrices over the actual regular closure. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Integral singular tail from a balanced product with arbitrary complex coefficients. |
| review | [R2288](../audits/reviews/Yin_R_A2288_v1.md#finding) | Independent inspection of both constructions and the balanced matrix equivalences. |
