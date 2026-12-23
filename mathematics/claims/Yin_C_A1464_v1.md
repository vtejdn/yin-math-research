---
author: Yin
---
# Division on ordered series from the stabilizers of proper cuts

Consider a right order admitting cofinal order-preserving left translations.
If the stabilizer of every proper nonempty cut has a right Ore group algebra, the group algebra acts inside a division ring on the space of ordered series.
The conclusion holds through arbitrary successive inversions.
For complex coefficients a matrix of full rank in that division ring has full regular rank and a finite logarithmic integral.
The proof gives an explicit lower bound from any of the leading expressions it constructs.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [bounded series from C1463](Yin_C_A1463_v1.md#statement) and [the matrix realization of C1452](Yin_C_A1452_v1.md#argument).
For the motivating series problem see [Bergman, Theorem 11 and Questions 12 and 13, pp. 13–14](../literature/pdf/Ber19--berkeley.pdf#page=13).
Compare the [Conradian case with a given Hughes-free division ring](Yin_C_A1451_v1.md#statement).

## Statement

### Hypotheses and the series ring

Let \(k\) be a commutative field and let \(G\) be a right-ordered group.
Make the following two assumptions.

1. For each nonempty proper lower segment \(L\) of \(G\) the group algebra \(kH_L\) of its stabilizer \(H_L=\{g:L g=L\}\) is right Ore for nonzero elements.
   In particular the stabilizers may all be amenable.
2. The subgroup \(C=\{c\in G:x\mapsto c x\ \text{preserves the order}\}\) is cofinal in \(G\).
   This holds, for example, if powers of a central element are cofinal.

Use \(E_+\) for all \(k\)-series whose support is reverse well ordered, and \(E_-\) for those whose support is well ordered.
Right actions are multiplied in order of application.
On \(E_+\) use the largest label of each nonzero series and on \(E_-\) the smallest, writing these functions \(v_+\) and \(v_-\).
The division closure of \(kG\) in the ring of right-acting linear endomorphisms of \(E_+\) is a division ring \(D_+\).
The analogous assertion holds on \(E_-\), giving \(D_-\).
Here division closure means the smallest subring closed under taking inverses of its members invertible in the ambient ring.

The anti-isomorphism \(D_+\to D_-\) induced by \(g\mapsto g^{-1}\) and fixing \(k\) will be written \(d\mapsto d^\vee\).
For \(0\ne d\in D_+\) there is a strictly increasing bijection \(m_d:G\to G\) such that
\[
        v_+(\xi d)=m_d(v_+(\xi)),\qquad
        v_-(\eta d^\vee)=m_d^{-1}(v_-(\eta))                         \tag{1}
\]
for all nonzero inputs.
In particular every nonzero operator is detected on every monomial.
This gives the zero or bijective alternative in Bergman's two-column questions for these orders.
No embedding in a previously supplied division ring is assumed.

### Transfer to regular operators

For \(k\subseteq\mathbb C\), evaluate the group polynomials also by left convolution in the algebra \(U_G\) of affiliated operators.
Use the regular trace summed on matrix diagonals, \(\ell_G\) for the ordinary logarithmic integral counting the kernel, \(\mathcal P_G\) for the integral omitting zero and \(\mathscr L_G\) for the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Write \(D_G\) for the actual division closure of \(kG\) in \(U_G\).

Take a rational expression over \(kG\) such that every operand inverted has nonzero value on \(E_+\) in the preceding construction.
Then its evaluation \(F\) in \(U_G\) exists and belongs to \(D_G\cap\mathscr L_G\).
If the final series value \(d\) is nonzero, \(F\) is a unit in both rings.
For every \(x\in G\) there is a finite expression for \(F\) by [the rules of C1451](Yin_C_A1451_v1.md#expressions-at-two-labels), from \(x\) to \(m_d(x)\) with coefficient \(a=(x d)_{m_d(x)}\ne0\).
Here \(x\) in a series evaluation means the monomial.
The [realization of C1452](Yin_C_A1452_v1.md#argument) gives a bounded auxiliary square group matrix \(P\) with nonsingular scalar matrix \(P^\circ\) at its assigned levels and
\[
                 \ell_G(F)\ \ge\
           \log|a|+\log|\det P^\circ|-\ell_G(P)>-\infty.             \tag{2}
\]
We give the application below using the same trace normalization as C1452.

In particular, for any rectangular group matrix \(A\), put \(r=\operatorname{rank}_{D_+} A\).
Then
\[
                       \operatorname{rank}_{G} A\ge r .              \tag{3}
\]
A square submatrix of size \(r\) invertible over \(D_+\) is invertible over \(D_G\cap\mathscr L_G\), with logarithmic lower bound the sum of (2) over its pivots.
When \(\operatorname{rank}_G A=r\), this sum is also a lower bound for \(\mathcal P_G(A)\).
Equality of ranks is automatic for full row or column rank over \(D_+\).
The result makes no assertion that a zero series value must give zero in \(U_G\), or that (3) must be equality for a general rank.

## Argument

### Three evaluations and the finite rules

Track simultaneously the action on \(E_+\), the action on \(E_-\) with products reversed and group elements inverted, and, for \(k\subseteq\mathbb C\), the actual affiliated evaluation.
Thus a value is a tuple in a product ring with the second endomorphism ring taken opposite.
Equality of values throughout the proof includes equality in each component present.
The components are written \(T^+,T^-\) and \(T^{\rm an}\), with \((T U)^-=U^- T^-\) as right actions.
In the reverse argument take the opposite of the tuple ring and interchange the two series actions, using the reversed order.
The new group monomial \(g\) there is the old tuple for \(g^{-1}\), now in the opposite ring.
This convention requires no involution on \(k\).

The two series spaces pair by \(\sum_g\xi_g\eta_g\).
The sum is finite because a common infinite subset of the two supports would have both order properties.
The pairing is nondegenerate by the monomials.
For polynomials the two actions are adjoint for this pairing by right translation.
This adjunction persists through sums, products and simultaneous inversions by substitution.
Hence a zero action on one side is equivalent to a zero action on the other.

Use finite expressions \(T:u\to v\) with scalar coefficient as in [C1463](Yin_C_A1463_v1.md#cuts-and-expressions), allowing inversion also for operands already established to be units of the tuple ring with increasing leading bijections on both sides as in (1).
Inversion at nonzero coefficient exchanges the labels and inverts the coefficient.
At any change of expression we require equality of tuple values.
The rules give the indicated support bound and coefficient on every series supported at most at \(u\), by the argument of [C1451](Yin_C_A1451_v1.md#orders-and-the-action).
For inversion, nonzero coefficient identifies the value of the leading bijection at \(u\), so the inverse takes series below \(v\) strictly below \(u\), and gives the reciprocal coefficient at the boundary.
Reversing the expression into the opposite tuple ring gives an expression from \(v\) to \(u\) in the reversed order with the same coefficient.
This follows rule by rule, reversing the sequence in a product and exchanging the two kinds of widening.

All nonzero group polynomials have the required unit and leading properties.
For the series actions use [C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label), since \(F_p(x)=\max_{s\in\operatorname{supp}p}x s\) has inverse \(y\mapsto\min_s y s^{-1}\).
In the analytic component they are logarithmic units by the [one-entry estimate of C1418](Yin_C_A1418_v1.md#statement).
Thus \(\mathcal R\) of C1463 maps to the tuple ring and to its opposite with the indicated convention.

### Passing an upper part through an expression

For a fixed permitted expression \(T:u\to v\), take any \(\xi\in E_+\) and put \(\eta=\xi T^+\).
Write \(\xi_{\ge u}\) for its restriction to labels at least \(u\).
Take variables for \(\xi_{\ge u}\) and \(\eta_{\ge v}\).
We can augment this list by finitely many bounded series and linear identities over \(kG\) as in C1463 so that the resulting simultaneous replacements satisfy
\[
           \widehat{\xi_{\ge u}}\,T-\widehat{\eta_{\ge v}}:1\to v
                          \quad\text{with coefficient zero}.        \tag{4}
\]
Hats denote replacements mapped to the tuple ring.
The list can be combined with any other finite lists, using one variable for each shared series.
Only the bounded restrictions are replaced, so no lower bound for \(\xi\) or \(\eta\) is needed.

For a monomial at its exact labels the difference is zero by one linear identity on the two restrictions.
Zero itself also causes no error.
For a sum take both expressions with the same input series and impose addition on the upper output parts.
For a product insert the upper part of the intermediate series at the matching label.
The first error multiplied by the second expression has coefficient zero by composition, and the second error is added to it.
For an inverse use the expression for the operand from \(v\) to \(u\) on the input \(\eta\).
This gives the reverse error
\[
                      \widehat{\eta_{\ge v}}\,T^{-1}
                                       -\widehat{\xi_{\ge u}}
\]
with zero coefficient at \(u\), where \(T\) is the inverse being treated.
Multiply by \(-T\) from \(u\) to \(v\) to get (4).
The operand expression used here is the child of this inversion in the finite tree.

Finally suppose a step widens \(u'\to v'\) to \(u\to v\), where \(u\le u'\) and \(v'\le v\).
Include the identities separating the two interval parts on \([u,u')\) and \([v',v)\).
The first replacement has an expression ending at \(u'\) with coefficient zero, since its largest label, if present, is strictly lower.
Multiply by the original expression and widen the result to \(v\).
The second interval part contributes directly with zero coefficient at \(v\).
Adding the earlier error widened to \(v\) gives (4).
This completes induction on the tree.
C1463 supplies all the required simultaneous replacements, and its polynomial inverse expressions are admissible here.

### Recovering a leading term after cancellation

Suppose \(S\) is a finite sum of values \(T_i\) each equipped for every input \(u\) with an expression to \(m_i(u)\) having nonzero coefficient, for strictly increasing bijections \(m_i\).
The expressions may use the previously established inverses.
Take \(x,y\in G\) such that \(x S^+\) is supported at most at \(y\).
Then
\[
                        S:x\to y\quad
                    \text{with coefficient }(x S^+)_y .             \tag{5}
\]
For each \(i\) apply (4) to the monomial \(x\) and the expression for \(T_i\) from \(u_i=m_i^{-1}(y)\) to \(y\).
The upper input is \(x\) if \(x\ge u_i\) and zero otherwise.
In the latter case the omitted product \(x T_i\) has an expression from \(1\) to \(y\) with coefficient zero, by widening the output of the monomial \(x\) to \(u_i\) before composing.
Thus in both cases \(x T_i\) minus the replacement of \((xT_i^+)_{\ge y}\) has zero coefficient from \(1\) to \(y\).
Include in the simultaneous list the single equation
\[
                        \sum_i(xT_i^+)_{\ge y}=(xS^+)_y\,y.
\]
It holds in the original bounded series and hence holds for the replacements.
Adding the expressions and the monomial on the right gives \(x S:1\to y\) with the displayed coefficient.
Prepending \(x^{-1}:x\to1\) gives (5).
This is an equality also in the analytic component when present.
The same proof in the opposite ring gives the reverse assertion because the cut stabilizers are unchanged and the individual expressions reverse.

### From one leading term to a bijection

Every series action considered commutes with left translation by \(C\).
Indeed the latter is an order-preserving permutation of labels commuting with the right group action, and commutation persists through the ring operations and inverses.
Cofinality also gives coinitiality of \(C\).
For \(a\in G\), choose \(c\in C\) with \(c\ge a^{-1}\).
Then \(c a\ge1\) by right invariance, hence \(a\ge c^{-1}\) by left translation.
Thus \(C x\) is cofinal and coinitial for every \(x\).

If \(x S^+=0\) at some monomial, (5) gives expressions with coefficient zero at every output label.
In particular \(S^+\) kills every series with largest label at most \(x\), since a nonzero output could be tested at its own largest label.
Commuting with these cofinal translations shows that \(S^+\) vanishes everywhere.
The same reasoning applies to \(S^-\) in the reverse order.

Otherwise both actions are nonzero by adjunction and are nonzero on every monomial.
For \(y=v_+(x S^+)\), (5) now has nonzero coefficient, giving the leading label \(y\) for the output on **every** series of largest label \(x\).
All smaller input labels give strictly smaller largest labels.
Reversing the expression gives \(v_-(y S^-)=x\).
Repeating the argument from the reverse side proves that the two leading maps are inverse bijections.
By [the leading-label argument of C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label) each action is bijective.
In detail one cancels the leading term of a target using the unique preimage label and repeats at strictly decreasing labels in the selected order.
At a limit ordinal the series of selected terms exists and differs from each earlier partial sum by terms at strictly lower labels than those already selected.
The leading property therefore keeps the residual below every earlier cancelled label.
Distinct labels cannot continue past the cardinality of \(G\).
Injectivity follows immediately from the leading rule.

### Iterating the construction

Proceed by the maximum number of nested inversions in the written expression.
At depth zero the value is a sum of monomials.
At any further depth, each inverted operand has smaller depth and by hypothesis has nonzero action on \(E_+\).
Inductively that operand has leading expressions with nonzero coefficient at every input and the two bijections in (1).
In the complex case it is also an analytic logarithmic unit with inverse in the actual division closure, as verified below at each induction step.
Thus the inverse exists in the tuple ring and has expressions at every input by reversing those arrows.
Products of such inverses and nonzero monomials have the same property by composing bijections.
By distributivity the expression under consideration is a finite sum of these products, allowing an empty sum.
This use of the written expression requires no deletion of a partial sum detected as zero on series.
Apply (4) and (5) and the bijection argument above.
The possible extra inverses used for replacements in (4) are only the already verified group polynomial inverses.

For the analytic induction all components formed before the last step are in \(D_G\cap\mathscr L_G\), and sums and products stay there.
Whenever the new series value is nonzero, we have an expression (5) with nonzero coefficient.
Use the [finite elimination of C1452](Yin_C_A1452_v1.md#argument) on that expression in the analytic component.
Specifically its bounded realization has the form
\[
           W=\begin{pmatrix}P&B\\ C'&D_0\end{pmatrix},\qquad
           F=D_0-C'P^{-1}B
\]
with \(P\) invertible in the logarithmic ring with inverse over \(D_G\).
Its row and column labels \(r_i,t_j\) satisfy \(r_i s\le t_j\) for each term \(s\) in position \((i,j)\).
The scalar matrix \(P^\circ\) taking the coefficients at equality is invertible, and the same operation on \(W\) has determinant \(a\det P^\circ\).
An empty auxiliary block has logarithm zero and scalar determinant one.
The [equal-level estimate of C1418](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels) and [Schur factorization in C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) give (2).
It follows that \(F\) is a logarithmic unit, and its inverse belongs to \(D_G\) by division closure.
This step uses only the realization for a finite expression over a right order, without the subgroup hypotheses for producing expressions in C1452.
The induction is complete.

The resulting series values form a ring closed under inversion of each nonzero member, and every such value is built by the operations of division closure.
This proves the assertion about \(D_+\), with the reversed proof giving \(D_-\).
The adjunction and the allowed operations give the indicated anti-isomorphism, since the kernels of the two evaluations agree and reversing the construction gives all the values in the other ring.
For the two-column question the induced operator on the scalar kernel parametrized as in [Bergman, p. 14](../literature/pdf/Ber19--berkeley.pdf#page=14) is a difference \(y_1-x_1 x_2^{-1} y_2\) in this division ring whenever the second pivot is nonzero.
Interchanging rows handles a sole nonzero first pivot.

### Matrix comparison

Over \(D_+\) choose a nonsingular \(r\)-rowed square submatrix and eliminate by permutations and nonzero scalar pivots.
Such a submatrix exists by choosing independent columns and then independent rows of the restricted matrix.
The same steps on their **written** rational expressions are valid in the analytic component by the induction.
Each pivot is a logarithmic unit there.
Elimination on a square submatrix of full size \(r\) ends with no remaining block, so analytic inversion and addition of the pivot logarithms by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) give the asserted bound.
In particular its regular rank is \(r\), proving (3) by monotonicity.
If the ranks agree, the [equal-rank submatrix comparison of C1420](Yin_C_A1420_v1.md#reducing-to-scalar-sums) gives the bound on \(\mathcal P_G(A)\).
For \(r=0\) the matrix itself is zero by faithfulness on the group algebra.
For a deficient square or rectangular matrix we have used no vanishing of the residual block in the analytic component.

## Current assessment

[Selected decision](#decision-reviewed-division-at-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T19:24 |
| status | open |
| reason | The finite restrictions, direction of the two actions, induction through inversions and analytic rank comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Division on series under Ore hypotheses at proper cuts and cofinal left translations, leading bijections, logarithmic units and comparison with regular rank. |
| argument | [Argument](#argument) | Replace simultaneous bounded restrictions along a finite expression, use the reversed order for surjectivity and iterate through inversions with a logarithmic realization at each step. |
| dependency | [C1463](Yin_C_A1463_v1.md#decision-reviewed-bounded-replacements) | Simultaneous replacements with expressions respecting upper bounds. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar division, leading maps and bijectivity from a leading bijection. |
| dependency | [C1451](Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Rules on labels, with their soundness checked here for the established inverses. |
| dependency | [C1452](Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Finite realization of an expression and logarithmic inequality on an arbitrary right order. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Logarithmic units for group polynomials and the equal-level estimate. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic Schur factorization and trace convention. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Equal-rank submatrix comparison. |
| support | [Ber19](../literature/pdf/Ber19--berkeley.pdf#page=14) | Bergman, Questions 12 and 13 and the parametrization by the second pivot. |

### Decision reviewed-division-at-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-23T19:28 |
| status | proved |
| reason | I accept the proof after R1420. The bounded restrictions pass through a finite expression in both orders. Cofinal translations and the opposite action then give inverse leading bijections. Only the nonzero pivots are transferred to analytic units. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Division on series under Ore hypotheses at proper cuts and cofinal left translations, leading bijections, logarithmic units and comparison with regular rank. |
| argument | [Argument](#argument) | Replace simultaneous bounded restrictions along a finite expression, use the reversed order for surjectivity and iterate through inversions with a logarithmic realization at each step. |
| dependency | [C1463](Yin_C_A1463_v1.md#decision-reviewed-bounded-replacements) | Simultaneous replacements with expressions respecting upper bounds. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar division, leading maps and bijectivity from a leading bijection. |
| dependency | [C1451](Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Rules on labels, with their soundness checked here for the established inverses. |
| dependency | [C1452](Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Finite realization of an expression and logarithmic inequality on an arbitrary right order. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Logarithmic units for group polynomials and the equal-level estimate. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic Schur factorization and trace convention. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Equal-rank submatrix comparison. |
| support | [Ber19](../literature/pdf/Ber19--berkeley.pdf#page=14) | Bergman, Questions 12 and 13 and the parametrization by the second pivot. |
| review | [R1420](../audits/reviews/Yin_R_A1420_v1.md#finding) | Independent inspection of both actions, successive inversions, the logarithmic comparison and the limits of rank transfer. |
