---
author: Yin
---

# A simple row quotient for a strictly expanding pencil over an algebraic curve

<a id="statement"></a>
## Left inversion using one extra row

Let \(F\) be a finite field extension of \(\mathbb C(z)\).
Write \(\mathcal D\) for the [division ring](Yin_C_F0477_v1.md#proof) of scalar rational evaluations at \(g\) free standard semicirculars \(s_j\), using ordinary inverses in the affiliated algebra.
Use the **algebraic** tensor product
\[
                           A=\mathcal D\otimes_{\mathbb C}F
\]
with \(F\) central.
Thus every entry is a finite sum of products of rational functions of the tuple alone and elements of \(F\) alone.

Let \(D,B_1,\ldots,B_g\in M_q(F)\) with \(q\ge1\) and some \(B_j\ne0\).
Suppose on every sheet outside finitely many base points these coefficients are [strictly expanding](Yin_C_F0424_v1.md#statement).
That is, writing \(C U=D U+\sum_j B_j U\) at a specialization,
\[
                  C\mathbb C^q=\mathbb C^q,\qquad
               \dim C U>\dim U\quad(0<\dim U<q).
\]
Set
\[
        M=D+\sum_j B_j s_j\in M_q(A),\qquad
                     V=A^{1\times q}/A^{1\times q} M .                \tag{1}
\]
Here multiplication by \(s_j\) is entrywise, and \(V\) is a left module.
The algebraic diagonal blocks obtained by a [two-sided flag](Yin_C_F0424_v1.md#flag) for the [rational eigenvalue question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) have these hypotheses whenever the block has noise.

Then \(V\) has finite dimension over \(\mathcal D\) on the left.
It is either zero or a simple left \(A\)-module.
More precisely, given any row \(b\in A^{1\times q}\), there are \(P\in M_q(A)\), \(c\in A^{q\times1}\) with
\[
                              PM+cb=I_q                               \tag{2}
\]
if \(b\notin A^{1\times q}M\) or if \(V=0\).
If \(V\ne0\) its \(q\) coordinate classes are linearly independent over \(F\).
In particular (2) holds for **every** nonzero \(b\in F^{1\times q}\), even when the drift is singular.
For an affine row \(b=b_0+\sum_j b_j s_j\) with coefficient rows over \(F\), if (2) fails then \(b=r M\) for a single \(r\in F^{1\times q}\).

The separation of the variables in \(A\) is essential to the conclusion being asserted.
There is no inversion of \(M\) in a larger ring in (2).
This develops the [proposal for one observed channel](../ledger/Yin_L_F0080_v9.md#channel).
A strategy agent for Yin also proposed differentiating the observability equations and using words in their coefficients.
We work with an arbitrary row relation and the action of the parameter on a finite-dimensional quotient.
For the standard difference rules compare [KV12, Definition 4.4, Corollary 4.11 and Section 4.4](../audits/literature/KV12/Yin_U001.md#kv12-rational-difference-differential).
The mixed evaluation and its consistency needed below are proved directly.

<a id="proof"></a>
## Finite dimension over the division ring

Use the [curve of evaluations](Yin_C_F0423_v1.md#curve) with a primitive generator and power basis of \(F\) over \(\mathbb C(z)\).
Use this basis in every coordinate, so the row map given by right multiplication by \(M\) has an enlarged matrix over \(\mathcal D\otimes\mathbb C(z)\).
Take \(z_0\in\mathbb C\) avoiding all poles, ramification and exceptional points in the hypotheses.
After specialization at \(z_0\), the enlarged map is equivalent over \(\mathbb C\) in the field coordinates to the direct sum over the sheets.
Indeed evaluating the powers at the distinct roots gives the invertible Vandermonde change of basis for multiplication by the coefficient entries.
Each specialized block is invertible over \(\mathcal D\) by the [affine determinant criterion](Yin_C_F0385_v15.md#statement) and the ordinary inverse convention, since strict expansion excludes a shrunk subspace.

Clear scalar denominators without vanishing at \(z_0\).
Substitute \(t=1/(z-z_0)\) and multiply by \(t\) to the degree of the resulting polynomial matrix in \(z\).
This gives a matrix over the central polynomial ring \(\mathcal D[t]\) with invertible leading coefficient, without changing the row span over \(\mathcal D\otimes\mathbb C(t)\).
In the enlarged quotient the image of the polynomial rows is thus finite-dimensional over \(\mathcal D\), by eliminating the leading term of each sufficiently high degree row.
This image is stable under \(t\), and every nonzero complex polynomial in \(t\) acts injectively on it because it acts invertibly on the quotient.
It therefore acts surjectively on the image as well.
This proves that all the rows with complex scalar denominators have the same image space, proving finite dimension in (1).
Every further quotient retains this finiteness.

<a id="mixed"></a>
## Mixed evaluations of rational identities

Represent elements of \(\mathcal D\) by ordinary rational expressions defined at \(s\).
One can write these without adjoints, pushing any adjoints through the operations and using the selfadjoint letters.
At a complex tuple \(U=(U_j)\) of size \(p\), interpret this chosen expression by ordinary substitution, with no Hermitian restriction.
For any fixed finite list of expressions and identities at \(s\), the following facts hold.

* There is a nonempty Zariski open set of such \(U\) at every sufficiently large size where the expressions are defined and the identities hold.
  If a given scalar expression is nonzero at \(s\), we can require its value to be invertible as well.
* We may enlarge the finite list of required inverses at \(U\) so that the identities also hold under the substitution over \(\mathcal D\)
\[
                   \xi_j=\begin{pmatrix}U_j&E_j\\0&s_j\end{pmatrix},
                          \qquad E_j\in\mathbb C^{p\times1} .            \tag{3}
\]
  This is simultaneous for all \(E_j\) on the same open set.
  For each scalar expression its upper right block is a finite sum of terms \(a(U) E_j a'(s)\), with the two scalar rational expressions \(a,a'\) fixed independently of the size.

To see the first assertion use the ordinary realizations, including all subexpressions, and the [zero identity bound](Yin_C_F0477_v1.md#relations).
For a zero scalar difference \(uL^{-1}v\) the bordered affine matrix has a shrunk subspace, so its rank at **any** complex tuple is at most \(p\) times the channel size of \(L\), by tensoring the subspace with \(\mathbb C^p\).
Hence the difference vanishes wherever the listed denominators are invertible.
Apply this entrywise and include the inverse of any designated nonzero element.
Nonemptiness of the joint open domain follows by testing the finitely many free injective denominators on auxiliary GUE tuples by the [fixed-law criterion](Yin_C_F0385_v17.md#statement), where planar strict upper laws exclude the alternating obstruction.

For (3) all expressions are defined by block triangularity.
The upper right block description follows by sums and products and the formula \(-G^{-1}CH^{-1}\) for the off-diagonal block of the inverse with diagonal blocks \(G,H\) and upper block \(C\), grouping coordinates by physical summands.
To check a mixed identity, first replace \(s\) there by a complex tuple \(Y\) of any sufficiently large size where the required denominators are invertible.
Replace \(E_j\) by \(E_j\otimes I_{\dim Y}\) and \(U_j\) by \(U_j\otimes I_{\dim Y}\).
Every listed affine denominator is invertible by triangularity, so the numerical identity holds by the rank argument above.
If an entry of the upper right block of the difference in (3) were nonzero in \(\mathcal D\), that entry, with \(U,E_j\) fixed, would give an ordinary rational expression at \(s\) invertible on some joint open set of \(Y\) by the first assertion.
The finite block identity makes its evaluation zero there, a contradiction.
This proves both facts.
It also shows that vanishing on nonempty open sets of arbitrarily large sizes forces a rational expression defined at \(s\) to vanish there, since two nonempty Zariski opens in the complex tuple space intersect by multiplying nonzero defining polynomials.

<a id="module"></a>
## Eliminating the mixed action of the parameter

Let \(W\) be any nonzero left \(A\)-module quotient of \(V\), with coordinate classes \(y_1,\ldots,y_q\).
Write \(y\) for the column of these classes so \(My=0\).
Choose a left \(\mathcal D\)-basis, representing each class as a row of length \(l=\dim_{\mathcal D} W\).
Multiplication by \(f\in F\) commutes with the left \(\mathcal D\)-action, so it is right multiplication by an \(l\)-square matrix \(T(f)\) over \(\mathcal D\).
The matrices \(T(f)\) commute and represent the field \(F\) since it is commutative.
In particular for \(Z=T(z)\) every nonzero complex polynomial in \(Z\) is invertible.

Take any relation \(b y=0\) with \(b=\sum_\lambda f_\lambda r_\lambda\), \(f_\lambda\in F,\ r_\lambda\in\mathcal D^{1\times q}\).
Use rational representatives of the entries of \(y_i,Z,T(f)\) for the finitely many coefficients of \(M\) and \(b\) and of the \(r_\lambda\).
The two relations \(My=0,\ b y=0\) are now ordinary rational identities at \(s\), for instance the second reads
\[
                      \sum_{\lambda,i}(r_\lambda)_i y_i T(f_\lambda)=0.
\]
Use (3) on these identities and the commutations of the indicated \(T(f)\) with \(Z\).
After grouping blocks, write the substituted \(Z\) as
\[
                   \begin{pmatrix} Z(U)&Z_{12}\\0&Z\end{pmatrix}.
\]
For the upper right block equation there is a unique rectangular \(J\) over \(\mathcal D\) solving
\[
                         Z(U)J-JZ=-Z_{12}.
\]
Indeed the left side defines a left \(\mathcal D\)-linear endomorphism on the rectangular matrices because \(Z(U)\) is complex.
A homogeneous solution \(J_0\) satisfies \(J_0 \pi(Z)=0\) for a nonzero complex polynomial \(\pi\) annihilating \(Z(U)\), by intertwining.
It must vanish, and the space has finite dimension.
For \(C_J=\left(\begin{smallmatrix}I&J\\0&I\end{smallmatrix}\right)\), conjugation \(L\mapsto C_J^{-1}LC_J\) therefore makes the substituted \(Z\) block diagonal.
It makes every indicated \(T(f)\) block diagonal too, since the transformed upper right block must solve the homogeneous equation.
Postmultiply each substituted row \(y_i\) by \(C_J\) and denote the new upper right block by \(\widetilde y_i\).
It is a column of \(p\) members of \(W\).
The lower right block is unchanged.
The upper right block identities in the new coordinates are consequently
\[
 \begin{split}
       M(U)\widetilde y+\sum_j (B_j\otimes E_j)y&=0,\\
       b(U)\widetilde y+\sum_{\lambda,i} f_\lambda
                          \big((r_\lambda)_i\big)_{12} y_i&=0,          \tag{4}
 \end{split}
\]
where \(M(U)=D\otimes I_p+\sum_j B_j\otimes U_j\), \(b(U)=\sum_\lambda f_\lambda r_\lambda(U)\), and the subscript \(12\) denotes the mixed block from (3) **before** any change of coordinates.
Indeed the scalar expressions on the left of \(y_i\) undergo no conjugation, while the unchanged lower diagonal \(T(f)\) on the right acts as \(f\) on \(W\).
All coefficients of the first equation and \(b(U)\) act over \(F\) on this space.

<a id="observable"></a>
## No relation among the coordinate classes over the curve field

Suppose \(b\in F^{1\times q}\) is nonzero and \(b y=0\).
The last sum in (4) vanishes, using constant coordinate rows \(r_\lambda\).
Hence
\[
        (b\otimes I_p) M(U)^{-1}\sum_j(B_j\otimes E_j)y=0             \tag{5}
\]
wherever \(M(U)\) is invertible over \(F\) on the joint domain.
For every sufficiently large \(p\) such a domain contains a nonempty Zariski open set over \(\mathbb C\).
Indeed specialize the coefficients at one good point and sheet and again test by the fixed-law GUE criterion.
Invertibility there implies invertibility over \(F\).
For that \(p\) equation (5) holds in fact at **every** complex tuple \(U\) with \(M(U)\) invertible over \(F\).
Clear the determinant and compare polynomials in the entries of \(U\) with coefficients in the complex vector space \(W\).
A vanishing polynomial on a nonempty complex open set has zero coefficients, by taking coordinates in their finite span.
This argument removes all rational domain restrictions from (5).

Choose one size \(p_0\) and complex tuple \(U^0\) with \(G=M(U^0)\) invertible over \(F\).
Let \(E_{ab}\) denote matrix units of that size.
The matrices over \(F\)
\[
                      C_{jab}=G^{-1}(B_j\otimes E_{ab})
\]
have no common nonzero proper invariant subspace.
To check this it suffices to specialize at a good point where \(G\) stays invertible.
We detail the complex argument.
For a nonzero invariant subspace \(T\) of the specialized tuple we have \((B_j\otimes E_{ab})T\subset G T\).
Consequently \((D\otimes I)T\subset G T\) as well, by subtracting the noise terms of \(G\).
The [amplified expansion](Yin_C_F0424_v1.md#amplification) with just identity site factors forces equality of dimensions and \(T=\mathbb C^q\otimes T_0\).
Since the images of the \(B_j\)'s span \(\mathbb C^q\) by the [joint noise property](Yin_C_F0424_v1.md#pairs), including the matrix units then gives \(G T\) equal to the whole space.
This proves the complex assertion.
Any invariant subspace over \(F\) would specialize to one of the same dimension outside finitely many further exceptions, by choosing a basis, preserving a nonzero maximal minor and specializing the invariance identities.
This proves the assertion over \(F\).

The rows of
\[
        (b\otimes I_{p_0}) C_{j_1 a_1 b_1}\cdots C_{j_k a_k b_k},
                            \qquad k\ge1 ,
\]
span \(F^{1\times qp_0}\).
Their common kernel is invariant and cannot be the whole space since the joint image of the \(C_{jab}\) is full and \(b\ne0\).
For each word, (5) implies its row equations on \(y\otimes e_{b_k}\), meaning the vector with blocks \(e_{b_k} y_i\), and also on vectors with any other terminal site in place of \(b_k\).
Here is the extraction in detail.
At a sufficiently large multiple \(p\) of \(p_0\) take \(U\) block upper triangular with copies of \(U^0\) on the diagonal.
For \(1\le l<k\) put \(E_{a_l b_l}\) in block \((l,l+1)\) of the color \(j_l\), with all other off-diagonal blocks zero.
Take \(E_{j_k}\) in (5) to be the column \(e_{a_k}\) on block \(k\) and zero elsewhere, with other columns \(E_j\) zero.
After grouping by site blocks the diagonal blocks of \(M(U)\) are \(G\), so it is invertible.
The first block in (5) gives the indicated word applied to \(y\otimes e_{b_k}\) times \((-1)^{k-1}\), by backward substitution.
For any other terminal site the word kills the vector already by its last matrix unit.
As the rows span, \(y=0\) in \(W^q\), contradicting generation of the nonzero quotient.
Thus the classes are independent over \(F\) in **every** nonzero quotient.

<a id="simple"></a>
## Arbitrary extra rows

Return to a general relation \(b y=0\) in a nonzero quotient.
Let \(\varphi_l:W\to F\) be \(F\)-linear functionals with \(\varphi_l(y_i)=\delta_{li}\), obtained by extending from the span of the coordinate classes.
From (4), taking one \(E_j\) arbitrary and all the others zero, we obtain
\[
    b(U)M(U)^{-1}(B_j\otimes E_j)y
                  =\sum_{\lambda,i} f_\lambda
                                 \big((r_\lambda)_i\big)_{12} y_i .    \tag{6}
\]
By (3) and its product rule the right side is a sum of fixed terms
\[
                    f_\lambda a(U) E_j \big(a'(s)y_i\big),
\]
where the vector \(a'(s)y_i\in W\) is independent of \(U\) and its size.
Applying \(\varphi_l\) entrywise and varying the column \(E_j\) proves
\[
              b(U)M(U)^{-1}(B_j\otimes I_p)=c_j(U)
\]
for a **single** row \(c_j\in A^{1\times q}\) at all sufficiently large sizes on the stated open domains.
Indeed its \(l\)-th entry is the fixed sum of terms \(f_\lambda\varphi_l(a'(s)y_i)a(s)\).

The joint image of the \(B_j\)'s is full over \(F\) by specialization.
Choose \(H_j\in M_q(F)\) with \(\sum_j B_j H_j=I_q\).
It follows for \(r=\sum_j c_j H_j\in A^{1\times q}\) that \(b(U)=r(U)M(U)\) on the open domains.
This implies \(b=rM\) in the algebraic tensor product.
To see this, expand the difference in a complex basis of the finite-dimensional span of its coefficients in \(F\).
At every allowed \(U\) each corresponding scalar rational difference vanishes at \(U\), by linear independence over \(\mathbb C\).
The mixed evaluation section's numerical test then shows it vanishes at \(s\).

When \(b=b_0+\sum_j b_j s_j\) is affine, the right side of (6) is just \((b_j\otimes E_j)y\).
Thus \(c_j=b_j\) works for the tested color and \(r\) can be taken over \(F\).
This proves the additional assertion about affine rows whenever the quotient by the given relation is nonzero.

Every relation in any nonzero quotient of \(V\) therefore already belongs to the original row span in (1).
So \(V\) has no nonzero proper submodule.
If adjoining \(b\) makes the quotient zero, writing each coordinate row in the augmented span gives exactly (2).
If it does not, the relation just proved puts \(b\) in the original row span.
Together with independence of the coordinate classes this proves the result.

## Current assessment

[Selected decision](#decision-simple-reviewed)

## Assessment history

### Decision simple-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:22 |
| status | open |
| reason | Finite dimension allows a change of coordinates separating the curve action in a mixed evaluation. Invariance of the coefficient rows then tests every relation in a quotient. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Row quotient](#statement) | Strict tuple on a finite extension, finite dimension, simplicity, left inversion and the affine test. |
| argument | [Polynomial rows](#proof) | Regular representation of the extension and finite-dimensionality after localization. |
| support | [Mixed substitution](#mixed) | Numerical and mixed identities, off-diagonal products and detection by complex tuples. |
| support | [Parameter action](#module) | Right matrices for field elements, simultaneous diagonalization of their mixed blocks, equations (4). |
| support | [Coordinate classes](#observable) | Specialized invertibility, amplified invariant spaces and word extraction for rows over the field. |
| support | [Arbitrary rows](#simple) | Functionals on the quotient, lifting the factorization, affine specialization and simplicity. |
| dependency | [Division ring](Yin_C_F0477_v1.md#proof) | Division ring and ordinary rational realizations. |
| dependency | [Strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion convention. |
| dependency | [Two-sided flag](Yin_C_F0424_v1.md#flag) | Strict tuples on the algebraic sheets. |
| dependency | [Rational eigenvalue question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Intended rational input scope. |
| dependency | [Proposal for one observed channel](../ledger/Yin_L_F0080_v9.md#channel) | Provenance of the observation question, without a proof premise. |
| dependency | [KV12, Definition 4.4, Corollary 4.11 and Section 4.4](../audits/literature/KV12/Yin_U001.md#kv12-rational-difference-differential) | Attribution for difference rules only. Mixed identities proved here. |
| dependency | [Curve of evaluations](Yin_C_F0423_v1.md#curve) | Power basis, specialization and the exceptional sets. |
| dependency | [Affine determinant criterion](Yin_C_F0385_v15.md#statement) | Free invertibility at regular points. |
| dependency | [Zero identity bound](Yin_C_F0477_v1.md#relations) | Shrunk bordered matrix and exact ordinary evaluation of identities. |
| dependency | [Fixed-law criterion](Yin_C_F0385_v17.md#statement) | Existence of simultaneous numerical domains at large sizes via planar auxiliary laws. |
| dependency | [Amplified expansion](Yin_C_F0424_v1.md#amplification) | Equality case for the channel action on several columns. |
| dependency | [Joint noise property](Yin_C_F0424_v1.md#pairs) | Joint image of the noise coefficients. |

### Decision simple-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:27 |
| status | proved |
| reason | The mixed substitution and the common change of coordinates are valid on the indicated domains. Word extraction separates the coordinate classes in every nonzero quotient. The functional argument lifts every further relation to the original row span and covers affine rows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Row quotient](#statement) | Strict tuple on a finite extension, finite dimension, simplicity, left inversion and the affine test. |
| argument | [Polynomial rows](#proof) | Regular representation of the extension and finite-dimensionality after localization. |
| support | [Mixed substitution](#mixed) | Numerical and mixed identities, off-diagonal products and detection by complex tuples. |
| support | [Parameter action](#module) | Right matrices for field elements, simultaneous diagonalization of their mixed blocks, equations (4). |
| support | [Coordinate classes](#observable) | Specialized invertibility, amplified invariant spaces and word extraction for rows over the field. |
| support | [Arbitrary rows](#simple) | Functionals on the quotient, lifting the factorization, affine specialization and simplicity. |
| dependency | [Division ring](Yin_C_F0477_v1.md#proof) | Division ring and ordinary rational realizations. |
| dependency | [Strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion convention. |
| dependency | [Two-sided flag](Yin_C_F0424_v1.md#flag) | Strict tuples on the algebraic sheets. |
| dependency | [Rational eigenvalue question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Intended rational input scope. |
| dependency | [Proposal for one observed channel](../ledger/Yin_L_F0080_v9.md#channel) | Provenance of the observation question, without a proof premise. |
| dependency | [KV12, Definition 4.4, Corollary 4.11 and Section 4.4](../audits/literature/KV12/Yin_U001.md#kv12-rational-difference-differential) | Attribution for difference rules only. Mixed identities proved here. |
| dependency | [Curve of evaluations](Yin_C_F0423_v1.md#curve) | Power basis, specialization and the exceptional sets. |
| dependency | [Affine determinant criterion](Yin_C_F0385_v15.md#statement) | Free invertibility at regular points. |
| dependency | [Zero identity bound](Yin_C_F0477_v1.md#relations) | Shrunk bordered matrix and exact ordinary evaluation of identities. |
| dependency | [Fixed-law criterion](Yin_C_F0385_v17.md#statement) | Existence of simultaneous numerical domains at large sizes via planar auxiliary laws. |
| dependency | [Amplified expansion](Yin_C_F0424_v1.md#amplification) | Equality case for the channel action on several columns. |
| dependency | [Joint noise property](Yin_C_F0424_v1.md#pairs) | Joint image of the noise coefficients. |
| review | [Independent review](../audits/reviews/Yin_R_F0492_v1.md#finding) | All assertions including singular drift, mixed identities, coordinate separation and affine rigidity at the stated input interfaces. |
