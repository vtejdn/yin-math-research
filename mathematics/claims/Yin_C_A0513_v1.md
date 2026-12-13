---
author: Yin
---

# Determinant class on locally indicable groups and reduction to subgroups with finite abelianization

The main agent for Yin developed this argument on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the related [integer rank question](../tasks/Yin_T_A0001_v1.md#contract).
The starting points are [Jaikin-Zapirain and López-Álvarez on the complexity of Laurent coefficients](../audits/literature/JZLA20/Yin_U001.md#key-induction), [C158 on subgroups](Yin_C_A0158_v3.md#minimal-expressions-and-strict-decrease) and the [cyclic extension calculation of L98](../ledger/Yin_L_A0098_v1.md#cyclic-extensions).
The additional step keeps the logarithms under control when only the coefficients of smaller complexity are known to have integrable inverses.

## Statement

Let \(G\) be a discrete group and \(k\subseteq\mathbb C\) a subfield stable under complex conjugation.
Use left convolution, \(M_G=\mathcal N(G)\) with its group trace, and the sum of that trace on matrix diagonals.
Let \(U_G\) be the affiliated algebra and \(D_k(G)\) the division closure of \(kG\) there.
For a bounded matrix \(A\), let
\[
        \mathcal P_G(A)=\int_{(0,\infty)}\log u\,d\mu_{|A|}(u)
\]
with this trace, omitting zero even for rectangular matrices.
Write
\[
        \mathscr L_G=\{X\in U_G:\tau_G(\log^+|X|)<\infty\}.
\]
The positive part of the logarithm is zero at zero.

1. \(D_k(G)\) is a division ring if and only if \(D_k(P)\) is a division ring for every finitely generated \(P\le G\) with finite abelianization.
2. Suppose \(D_k(G)\) is a division ring.
   Then the following are equivalent.
   * For every such \(P\), every **injective square** matrix \(A\) over \(kP\) has \(\mathcal P_P(A)>-\infty\).
   * \(D_k(G)\subseteq\mathscr L_G\).
   * Every finite matrix over \(kG\) has \(\mathcal P_G(A)>-\infty\).

In particular, on **every virtually locally indicable group**, every finite **complex** group-ring matrix is of determinant class with zero omitted.
Here locally indicable means that each nontrivial finitely generated subgroup maps onto the infinite cyclic group.
The conclusion includes singular matrices and arbitrary complex constants.

More generally if \(N\lhd G\) has \(D_k(N)\) a division ring and determinant class for all injective square matrices over \(kN\), then both properties pass to \(G\) when \(G/N\) is locally indicable.
Thus part 2 applies with \(k=\mathbb Q\) to the integral question and separately with \(k=\mathbb C\) to complex coefficients.
The assertion of determinant class alone passes to finite extensions of the resulting groups.
No lower bound of one for integral matrices is asserted.
For the torsion-free question, if [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) holds, failure of individual determinant class on any torsion-free group forces an injective integral example of determinant zero on a finitely generated subgroup with finite abelianization.

## Argument

### The rank reduction

We detail the change in the [induction of JZLA20, Theorem 6.1 and Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof).
For \(H\le G\) write \(D_H=D_k(H)\).
Actual subgroup inclusions preserve the affiliated operations and spectral distributions and reflect units by [right coset decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
In particular \(D_H\subseteq D_G\), and if \(D_G\) is a division ring then each \(D_H\) is one too.
The other implication in part 1 will use induction.

Recall the [tree and source from JZLA20, Section 4](../audits/literature/JZLA20/Yin_U001.md#rational-complexity).
For \(V_H=k^\times H\), formal expressions in \(\operatorname{Rat}(V_H)\) use sums, products and a rational operation evaluated as the actual inverse when it exists and zero otherwise.
Write \(T_H(y)\) for the least rooted tree of an expression for \(y\in D_H\), allowing also formal zero.
The order is a well-order.
The tree of an expression does not change on enlarging \(H\) or multiplying by a group unit in \(V_H\), so
\[
       T_G(y)\le T_H(y),\qquad T_H(yv)=T_H(y)\quad(v\in V_H).
\]
For the latter equality multiply back by the inverse unit.

Fix \(0\ne y\in D_G\).
Take a minimizing expression, stripping off a right factor in \(V_G\) to make it primitive by Theorem 4.4 there, and use \(y\) for the result of the same normalization.
The stripped unit and its inverse are bounded, so neither the inverse assertion nor logarithmic integrability in either direction is affected.
Let \(H\) be the image in \(G\) of the source of this primitive expression.
It is finitely generated, the expression belongs to \(\operatorname{Rat}(V_H)\), and \(T_H(y)=T_G(y)\).
If \(H\) has finite abelianization the hypothesis of part 1 gives invertibility.
Otherwise the finitely generated abelianization maps onto \(\mathbb Z\) by [the structure theorem](../literature/pdf/Hun74.pdf#page=102).
Choose such a quotient of \(H\) with kernel \(J\), a lift \(t\) of one and \(\alpha=\operatorname{Ad}_t\).
Thus \(H=J\rtimes\langle t\rangle\).

For this step, before knowing that \(D_H\) is a division ring, we use the following precise source interface.
The analytical rank on \(kH\) is the natural extension of its rank on \(kJ\) by [JZLA20, Proposition 3.11](../audits/literature/JZLA20/Yin_U001.md#hughes-free).
This uses only the cyclic quotient being considered.
The actual \(*\)-regular envelopes have positive definite involution, and conjugation preserves the coefficient rank and involution.
Thus [equation (7) of JZLA20 and the common ambient ring](../audits/literature/JZLA20/Yin_U001.md#natural-extensions) identify the actual regular envelope for \(kH\) with the regular closure in a common ring containing the skew Laurent series over the regular envelope for \(kJ\).
The embeddings agree on the group ring.
The identification preserves \(D_H,D_J\) and their rational operations, by [Lemma 4.5 in the same paper](../literature/pdf/JZLA20--arxiv-v4.pdf#page=23), since the respective regular envelopes are regular subrings.
This uses a ring embedding on formal series and a \(*\)-map on Laurent polynomials, as in the [source corrections](../audits/literature/JZLA20/Yin_U001.md#source-corrections).
The rank comparison in the source uses right multiplication on rows.
Inversion of the group basis and transposition interchange that convention with left convolution on columns, preserving the trace ranks and the subgroup inclusions.

Assume all nonzero elements of strictly smaller \(G\)-complexity are invertible in \(D_G\).
Then all nonzero elements of strictly smaller \(H\)-complexity than \(y\) in \(D_H\) are invertible there, by the two complexity comparisons and reflection of units.
By [Proposition 5.1 of JZLA20](../audits/literature/JZLA20/Yin_U001.md#key-induction), the formal expansion and its homogeneous terms satisfy
\[
     y=\sum_{j\ge v} y_j,\qquad
     y_j\in D_J t^j,\qquad y_v\ne0,\qquad
                      T_H(y_j)<T_H(y)\quad(y_j\ne0).                \tag{1}
\]
Indeed the proposition first gives the weak inequality.
Equality would require every minimizing expression for \(y\) to lie in \(\operatorname{Rat}(V_J)t^j\).
Theorem 4.4(iii) would then put the source of the chosen expression in \(V_J\), contradicting its image \(H\).
In particular \(y_v\) is invertible by induction and \(y_vt^{-v}\) is invertible in \(D_J\).
Factoring out the leading monomial gives a formal geometric inverse in the common ring.
By division closure this is an inverse in the identified \(D_H\).
This completes the well-ordered induction for part 1.
The argument only uses the common ring on finitely generated \(H\), even when \(G\) is uncountable.

### The logarithmic ring and a polynomial at height zero

Use [Haagerup and Schultz, Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
In every matrix size the affiliated operators with integrable positive logarithm form a \(*\)-ring, and the ordinary determinant counting the kernel is multiplicative there.
This ring on square matrices is exactly the matrix ring over \(\mathscr L_G\), by cutting with matrix units and adding the corners.
Write \(\ell_G(X)\) for the logarithm of this ordinary determinant, using the summed trace.
An element of this logarithmic ring is a unit of the ring if and only if \(\ell_G(X)>-\infty\).
In fact the two positive logarithms for the operator and its inverse account for the two parts of the original logarithm.
For a bounded injective square matrix \(\ell_G=\mathcal P_G\).
All these comparisons are preserved in actual subgroups.
Elementary block shears over the logarithmic ring have \(\ell_G=0\), since a sign conjugation takes such a shear to its inverse.

For \(H=J\rtimes\langle t\rangle\) let
\[
                   L=\sum_{j=0}^b L_j t^j
\]
be a square matrix with coefficients over \(\mathscr L_J\) and \(L_0\) invertible over \(\mathscr L_J\).
Then \(L\) is invertible over \(\mathscr L_H\), and
\[
                              \ell_H(L)\ge\ell_J(L_0).              \tag{2}
\]
To see this put \(S=\sum_j L_j L_j^*\), \(C=(I+S)^{-1/2}\).
Here \(C\) is bounded and its inverse is in the logarithmic ring by applying spectral calculus to \(S\) in that ring.
Each \(C L_j\) is bounded, since \(C L_j L_j^* C\le I\).
For \(z\) in the disk use the bounded polynomial \(\sum_j C L_j t^j z^j\).
The [submean inequality of C509](Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost) for the regularized trace logarithm applies.
All boundary values have the spectral law of \(CL\) in absolute value by the character action on height.
Letting the regularization decrease to zero gives \(\ell_H(CL)\ge\ell_J(CL_0)>-\infty\).
Cancel the finite \(\ell_J(C)\) by multiplicativity to obtain (2).

### Division by the height variable after cancelling the constant

Assume now \(D_G\) is a division ring, so all \(D_H\) are division rings.
For \(H=J\rtimes\langle t\rangle\) we use the elementary realization of \(D_H\) as skew rational functions in \(t\) inside \(D_J((t;\alpha))\).
The [cyclic coordinate argument of C158](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) works over \(k\) verbatim.
Indeed bounded common clearing in \(U_J\) and disjoint Fourier cosets prove independence of different powers over \(D_J\).
Nonzero polynomials have common nonzero left multiples by the dimension count for polynomials of bounded degree over \(D_J\).
Thus the fractions inside \(D_H\) form a division ring containing \(kH\) and exhaust \(D_H\).
Equality in the formal series division ring is tested by the same common denominators.
Proposition 5.1 applies also in this realization with coefficient ring \(D_J\) and ambient ring \(D_J((t;\alpha))\).
In particular for **any** \(b\in D_H\) its nonzero homogeneous terms have \(H\)-complexity at most \(T_H(b)\).
Strictness in (1) holds for a primitive minimizing expression with source projecting onto \(H\).

Set \(R=D_J\cap\mathscr L_J\), a ring invariant under \(\alpha\) and its inverse.
It need not yet be a division ring.
Form a subring \(S\) of the skew rational functions by starting with the polynomials \(R[t;\alpha]\) and using addition, multiplication and inverses of elements with constant term in \(R^\times\).
All its formal series have no negative degrees and coefficients in \(R\).
The inverse series is constructed by factoring out the invertible constant and using the geometric series with remaining terms of positive degree.
Conjugation by \(t^{\pm1}\) preserves \(S\).
We need the additional identity
\[
                        (a-a_0)t^{-1}\in S\qquad (a\in S),           \tag{3}
\]
where \(a_0\) denotes the constant coefficient.
For polynomials this is immediate.
Writing \(\partial a=(a-a_0)t^{-1}\), it is additive and
\[
 \partial(ab)=a\,\partial b+(\partial a)\alpha(b_0),\qquad
 \partial(a^{-1})=-a^{-1}(\partial a)\alpha(a_0^{-1})
                         \quad(a_0\in R^\times).
\]
These follow from \(t b_0 t^{-1}=\alpha(b_0)\), and prove (3) by induction on the construction.
This argument uses a single formal variable of discrete height.

Every member of \(S\) evaluates inside \(\mathscr L_H\).
To verify this without any convergence assertion for formal series, use the [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations)
\[
                     a=D-C B^{-1}E .
\]
The four blocks are over \(R[t;\alpha]\), with \(B\) square and \(B(0)\) invertible over \(R\).
Use \(B=1\) and zero off-diagonal blocks for a polynomial.
For sums take block diagonal pivots, and for products use
\[
 B=\begin{pmatrix} B_1&E_1 C_2\\0&B_2\end{pmatrix},\qquad
 C=(C_1,D_1 C_2),\qquad E=\binom{E_1D_2}{E_2},\qquad D=D_1D_2 .
\]
The two terms with one inverse and the term with both inverses give the indicated product in order.
For an allowed inverse use the full matrix \(\left(\begin{smallmatrix}B&E\\ C&D\end{smallmatrix}\right)\) as the new pivot and extract its bottom right inverse entry, with a sign on one extraction vector.
The constant matrix is invertible over \(R\) by elimination with \(B(0)\) and \(a_0\).
The same Schur identities hold in formal series and in \(D_H\), and (2) puts every evaluated pivot inverse over \(\mathscr L_H\).
This proves the assertion.

The set \(S t^{\mathbb Z}=\{a t^j:a\in S,\ j\in\mathbb Z\}\) is a ring by shifting to a common lower height for sums and using conjugation for products.
It is contained in \(\mathscr L_H\).
For a nonzero member \(b\), if its lowest degree is \(v\), then \(bt^{-v}\in S\).
Indeed after removing its displayed final power, apply (3) a finite number of times while the constant vanishes.
Consequently
\[
 \begin{split}
    &b\in S t^{\mathbb Z},\quad b\ne0,\quad
          \text{the leading term of }b\text{ is }d t^v,\quad d\in R^\times\\
    &\hspace{35mm}\Longrightarrow\quad
                       b^{-1}=t^{-v}(bt^{-v})^{-1}\in S t^{\mathbb Z}. \tag{4}
 \end{split}
\]

### Induction for logarithms

Assume the first condition of part 2.
On each finitely generated \(P\) of finite abelianization this gives \(D_P\subseteq\mathscr L_P\).
Indeed, any expression for a nonzero element can be taken with actual inverses only, replacing operations on zero by zero.
Its Schur realization has a group-ring pivot invertible in affiliated matrices.
The pivot is injective, so by hypothesis its inverse has integrable positive logarithm.
This gives the assertion by ring closure, including for the inverse of each nonzero element.

Prove by induction on \(T_G(y)\) that every nonzero \(y\in D_G\) and its inverse belong to \(\mathscr L_G\).
Make the same primitive normalization and choose \(H\) as in part 1.
The preceding paragraph settles the case of finite abelianization.
Otherwise take the cyclic quotient and the rings \(R,S\) just used.

We check that the normalized \(y\) belongs to \(S t^{\mathbb Z}\).
In its formal expression every input \(b\) to a rational operation has
\[
                         T_H(b)<T_H(y)=T_G(y).
\]
In fact the formal tree increases strictly at the operation and does not decrease at surrounding operations by [JZLA20, Lemma 4.3](../literature/pdf/JZLA20--arxiv-v4.pdf#page=22).
Use the formal nonempty sums and products of the universal expression, with the adjoined zero treated separately, so multiplication by a formal zero cannot erase that strict increase.
For such a nonzero \(b\) the leading term \(d t^v\) has \(H\)-complexity at most \(T_H(b)\) by the weak bound above.
It follows that
\[
                        T_G(d)\le T_H(d)=T_H(d t^v)<T_G(y).
\]
By induction \(d,d^{-1}\) have integrable positive logarithm, and their laws in \(J\) and \(G\) agree.
Thus \(d\in R^\times\).
Now read the expression from its leaves.
The homogeneous units \(k^\times H\) are in \(S t^{\mathbb Z}\), the two ring operations stay there, and at every nonzero inverse input the condition of (4) has just been verified.
An inverse-or-zero operation on zero contributes zero.
This proves the claim about \(y\).

Finally use the **strict** bound in (1) on the leading term of \(y\) itself.
It gives exactly the same membership in \(R^\times\) for the leading coefficient, so (4) applies once more, to \(y^{-1}\).
We obtain the second condition of part 2.
No summation of a formal Laurent expansion in the affiliated algebra has been used.

### Singular matrices and the group consequences

Conversely if \(D_G\subseteq\mathscr L_G\), Gaussian elimination over \(D_G\) yields for any finite \(kG\)-matrix of rank \(q>0\) a \(q\)-square submatrix invertible over \(D_G\).
The rank agrees with the affiliated rank by the invertible row and column transformations.
The inverse of the submatrix lies over \(\mathscr L_G\), so its logarithm is finite.
The [full-rank minor comparison in C509](Yin_C_A0509_v1.md#stabilization-and-iteration) compares positive singular values without a coefficient restriction.
For a threshold \(u>0\), the spectral subspace of the minor for \([u,\infty)\), in the corresponding input coordinates, meets the spectral subspace for \([0,u)\) of the full matrix trivially.
Thus the positive small singular-value mass of the full matrix is at most that of the minor, using their common rank \(q\).
In particular its logarithmic integral is no smaller.
A rank-zero matrix has omitted-zero logarithm zero.
The third condition now follows, and restriction to subgroups gives the first.

If \(G/N\) is locally indicable, every finitely generated \(P\le G\) with finite abelianization lies in \(N\).
Otherwise its image would map onto \(\mathbb Z\).
The two properties on \(N\) thus supply the hypotheses for parts 1 and 2, using the actual subgroup embeddings.
Take \(N=1\) and \(k=\mathbb C\) to get the locally indicable case.
For a subgroup of index \(l\), restricting the input to all cosets gives a matrix over the subgroup group ring and multiplies the full spectral trace by \(l\), by [the finite-index calculation](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations).
This gives the virtually locally indicable conclusion.

Under complex strong Atiyah on a torsion-free \(G\), \(D_{\mathbb C}(G)\) is a division ring by [the division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
Hence so is \(D_{\mathbb Q}(G)\), since every nonzero member is then an affiliated unit.
Part 2 with \(k=\mathbb Q\) and clearing scalar denominators give the final assertion, as nonzero scalar multiples change the logarithm by a finite amount.

### Scope of the source use

For this implication we checked the project arguments on cyclic extensions, subgroup intersections and logarithms, the inspected editions of JZLA20 and HS07, and public literature on locally indicable groups, Hughes-free division rings and determinant class.
We used the division closure and Laurent coefficient machinery of JZLA20, without finding in this search a determinant-class statement supplying the logarithmic induction itself.
The [recorded corrections and external inputs for JZLA20](../audits/literature/JZLA20/Yin_U001.md#source-corrections) apply.
We use its cited well-order and source results at the scope stated there, without rechecking the separate proofs of these combinatorial results.
The argument does not resolve the general torsion-free questions of integrality or determinant class.

## Current assessment

[Selected decision](#decision-reviewed-indicable-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:20 |
| status | open |
| reason | The two reductions, the constant-term argument over the logarithmic ring and their scope for singular matrices await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both equivalences, complex coefficients on virtually locally indicable groups, the relative case and the conditional localization of an integral counterexample. |
| argument | [Argument](#argument) | Whole proof including the common ring for the first induction, (1)–(4), all inverse inputs and the singular matrix comparison. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations and the actual affiliated operations. |
| dependency | [JZLA20 on rank](../audits/literature/JZLA20/Yin_U001.md#natural-extensions) | The common regular ambient ring, Proposition 3.11 in the [Hughes-free rank argument](../audits/literature/JZLA20/Yin_U001.md#hughes-free) and the [analytical induction](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof). |
| dependency | [JZLA20 on expressions](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Lemmas 4.1–4.3 and 4.5 and Theorem 4.4 for trees, source and regular inclusions, and [Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction) on all homogeneous terms and the equality case. |
| dependency | [C158](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | The actual Ore fractions and the application of the complexity comparison once the division closure is a division ring. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The logarithmic ring, fractions, determinant multiplicativity and the inverse criterion in the finite trace setting. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Height averaging for bounded polynomials and the comparison using an invertible submatrix of the full rank. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant Schur realization of scalar rational expressions, with the polynomial operations checked here over the skew ring. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76 for the finitely generated abelianization. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Finite-index trace normalization. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of the complex division ring property and complex integer ranks for torsion-free groups. |
| support | [L98](../ledger/Yin_L_A0098_v1.md#log-integrable-ring) | The earlier cyclic extension argument assuming the entire division ring on the kernel is logarithmically integrable. |

### Decision reviewed-indicable-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:38 |
| status | proved |
| reason | At a primitive expression whose source admits a cyclic quotient, strict decrease of the leading term and weak decrease at all inverse inputs suffice. Division by the height variable preserves the proper expressions after a cancellation, so the logarithmic induction requires no summation of a formal series in the affiliated algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both equivalences, complex coefficients on virtually locally indicable groups, the relative case and the conditional localization of an integral counterexample. |
| argument | [Argument](#argument) | Whole proof including the common ring for the first induction, (1)–(4), all inverse inputs and the singular matrix comparison. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations and the actual affiliated operations. |
| dependency | [JZLA20 on rank](../audits/literature/JZLA20/Yin_U001.md#natural-extensions) | The common regular ambient ring, Proposition 3.11 in the [Hughes-free rank argument](../audits/literature/JZLA20/Yin_U001.md#hughes-free) and the [analytical induction](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof). |
| dependency | [JZLA20 on expressions](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Lemmas 4.1–4.3 and 4.5 and Theorem 4.4 for trees, source and regular inclusions, and [Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction) on all homogeneous terms and the equality case. |
| dependency | [C158](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | The actual Ore fractions and the application of the complexity comparison once the division closure is a division ring. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The logarithmic ring, fractions, determinant multiplicativity and the inverse criterion in the finite trace setting. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Height averaging for bounded polynomials and the comparison using an invertible submatrix of the full rank. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant Schur realization of scalar rational expressions, with the polynomial operations checked here over the skew ring. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76 for the finitely generated abelianization. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Finite-index trace normalization. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of the complex division ring property and complex integer ranks for torsion-free groups. |
| support | [L98](../ledger/Yin_L_A0098_v1.md#log-integrable-ring) | The earlier cyclic extension argument assuming the entire division ring on the kernel is logarithmically integrable. |
| review | [Independent finding R456](../audits/reviews/Yin_R_A0456_v1.md#finding) | Both reductions, the two distinct uses of a series ring, the logarithmic calculations and the field, subgroup and finite-index applications. |
