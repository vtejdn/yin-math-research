---
author: Yin
---
# Which polynomial matrices suffice to invert in an ordered crossed product?

A labeled polynomial matrix passes a finite test if all terms are below their prescribed levels and the terms at equality give an invertible matrix over the crossed product.
Universally inverting just these matrices already inverts every matrix nonsingular in the series division ring.
In particular the test generates finite proofs of invertibility and lower bounds on matrix rank, even before any comparison with an affiliated algebra.
The possible loss when interpreting formal zeros is concentrated in the radical of this one ring.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1469](Yin_C_A1469_v1.md#statement) with the universal localization itself as the additional evaluation.
After the reduction in part 1, the local ring and residue division ring assertions are [Cohn's Theorem 7.2.5(ii), pp. 423–424](../literature/pdf/Coh06.pdf#page=447), since division generation makes \(D\) an epic \(R\)-field.
I include a direct proof of this consequence.

## Statement

Take \(R=B*Q\) under [the two order conditions of C1469](Yin_C_A1469_v1.md#order-and-division), including the two-sided Ore condition on the cut stabilizers.
Let \(D\) be the resulting division ring on reverse well-ordered series.
Write \(\Sigma\) for the square matrices \(W\) over \(R\) admitting row and column labels \(r_i,t_j\in Q\) such that
\[
           r_i s\le t_j\quad(s\in\operatorname{supp}W_{ij}),\qquad
              W_0=\big((W_{ij})_{r_i^{-1}t_j}\big)_{i,j}
                           \quad\text{is invertible over }R .         \tag{1}
\]
The components in \(W_0\) include their homogeneous units.
Equivalently \(\operatorname{diag}(u_{r_i}) W_0\operatorname{diag}(u_{t_j}^{-1})\) is invertible over \(B\).
Use \(S=R[\Sigma^{-1}]\) for the unital ring obtained by adjoining the inverse entries and imposing both matrix inverse equations.

1. Every matrix in \(\Sigma\) is invertible in \(D\).
   Every square matrix over \(R\) invertible in \(D\) is already invertible over \(S\).
   Thus these two sets of matrices give canonically isomorphic universal localizations.
   Each individual inverse over \(S\) has finite expressions by ring operations on polynomial entries and entries of inverses of matrices (1), with finite derivations of both inverse equations from the indicated relations.
2. The natural map \(S\to D\) is onto.
   Every square matrix over \(S\) with invertible image over \(D\) is invertible over \(S\).
   Hence \(S\) is local with Jacobson radical \(I=\ker(S\to D)\).
   If \(\operatorname{Tor}_1^R(D,D)=0\), then \(I=I^2\).
   In particular this holds on the [group class of C1467](Yin_C_A1467_v1.md#statement).
3. For any normalized Sylvester matrix rank \(s\) on \(R\), full rank on the matrices (1) is equivalent to
   \[
                         s(X)\ge\operatorname{rk}_D X
                                   \quad\text{for all matrices }X .  \tag{2}
   \]
   On the same group class either condition gives equality throughout.
   For an arbitrary unital \(R\)-ring \(V\) inverting \(\Sigma\), evaluation of all successful division expressions factors through \(D\) precisely if the induced map from \(S\) kills \(I\).
   No claim that \(I=0\) in general is made.

## Argument

### Testing a singular matrix by one input label

The equivalence concerning \(W_0\) follows since conjugating on the two sides as indicated gives a matrix over \(B\).
A singular square matrix there has a nonzero kernel vector over \(B\), ruling out an inverse over \(R\).
A nonsingular one has its inverse already over \(B\).

Suppose \(dW=0\) with a nonzero row \(d\) over \(D\).
Use the increasing leading bijections of C1469 and take
\[
                      x=\min_{i:d_i\ne0}m_{d_i}^{-1}(r_i).
\]
In each series \(u_x d_i\) the terms have labels at most \(r_i\), and at least one hits its prescribed label.
Let \(b_i\) be the term there, possibly zero.
In position \(j\) of the row of outputs the term at \(t_j\) is exactly \((bW_0)_j\).
Indeed an input strictly below its own level stays strictly below the prescribed output for each right multiplier.
Thus \(bW_0=0\), contrary to (1).
This proves invertibility over \(D\) and supplies a map \(S\to D\).
In particular \(S\) is nonzero and \(R\) embeds.

### Taking the universal ring as a simultaneous evaluation

For each nonzero polynomial \(a\in R\) and input \(x\) take the output \(y=\max_{s\in\operatorname{supp}a}x s\).
The equality term of this one-entry matrix is a homogeneous unit.
Thus \(a\) is a unit of \(S\).
Use the two series actions of [C1469](Yin_C_A1469_v1.md#homogeneous-terms-and-the-opposite-action) together with the identity evaluation of \(R\) in \(S\).

We verify that the finite leading expressions of that proof can always be formed with equality also in \(S\).
Induct on inversion depth in a written expression successful over \(D\).
Before a new sum is treated, the inverted operands of smaller depth have already been proved units in \(S\) with leading expressions at every input and the two inverse leading bijections.
This gives the same expressions for their inverses by reversing arrows, and for products by composition.
For a sum, [the replacements on bounded series](Yin_C_A1469_v1.md#replacing-bounded-series) hold in the ring universally inverting the nonzero polynomials and therefore in \(S\).
Passing an upper part through an expression uses these polynomial linear identities, addition, multiplication and the inverse equations for the children of inversion nodes.
Consequently [C1469, (4) and (5)](Yin_C_A1469_v1.md#leading-terms-after-cancellation) hold with the same third component in \(S\).
In particular a nonzero value in \(D\) has a leading expression with nonzero coefficient at each input.
Zero partial sums need never be deleted in the third component.

For such a nonzero coefficient \(c\) use the [block arithmetic of C1469, (6)](Yin_C_A1469_v1.md#passing-to-the-affiliated-algebra).
Its realization over \(R\) has the form
\[
                      W=\begin{pmatrix}P&A\\ C&b\end{pmatrix},
                        \qquad T=b-CP^{-1}A .
\]
The auxiliary block satisfies (1), with empty block allowed, since its normalized matrix at equality is invertible over \(B\).
The full matrix satisfies (1) as well, since the Schur complement at equality after normalization is \(u_x c u_y^{-1}\in B^\times\).
These facts about the equality matrices are polynomial block calculations over \(B\) independent of any additional evaluation.
The block formula for \(T\) holds in \(S\) by the same upper triangular products and inverse formulas, since each auxiliary inverse exists there by (1).
Both \(W\) and \(P\) are units over \(S\), so Schur elimination makes \(T\) a unit of \(S\).
This completes the induction.

Every element of \(D\) is the value of a successful expression by division generation, proving surjectivity.
For an invertible matrix over \(D\) with entries in \(R\), use row and column permutations and nonzero scalar pivots.
Perform the same operations on the written expressions over \(S\).
No zero test needs to be transferred, since a nonsingular square matrix has a sequence of nonzero pivots ending with the empty matrix, and Schur elimination works over \(S\) using those units.
This proves part 1 by the universal property in both directions.
For the finiteness assertion use the presentation by inverse entries.
A relation in the quotient belongs before quotienting to the two-sided ideal generated by the defining relations, hence is a finite sum of their left and right multiples.
Only finitely many matrices, labels and coefficients of \(R\) occur, including the data certifying their membership in \(\Sigma\).
The construction does not require deciding equality in an arbitrary coefficient division ring.

### The local ring and rank comparison

Each entry of a matrix over \(S\) is a polynomial in elements of \(R\) and inverse entries of matrices in \(\Sigma\).
Every such inverse entry has a written expression successful over \(D\) and computing it in \(S\), by the preceding elimination.
Thus all entries have such expressions, and the same elimination applies to any square matrix over \(S\) with invertible image over \(D\).
In particular all elements outside \(I\) are units and none inside are.
This gives the local assertion and identifies the radical.

For the last assertion of part 2, the balancing identity in [C1453](Yin_C_A1453_v1.md#reduction-modulo-the-square-of-the-kernel) gives
\[
                        D\otimes_R S\simeq D\simeq D\otimes_R D .
\]
Indeed \(1\otimes z=\bar z\otimes 1\) extends from \(R\) to each inverted matrix entry by multiplying the inverse equation on the left by the inverse over \(D\), then to products and sums.
Use surjectivity for the second identification.
If the stated first self-Tor vanishes, tensoring \(0\to I\to S\to D\to0\) on the left by the right module \(D\) gives \(D\otimes_R I=0\).
It surjects onto \(I/I^2\) by multiplying after lifting the first factor to \(S\).
This gives \(I=I^2\).
On the indicated class the vanishing follows from C1467 by the coset independence in C1469.

For part 3, realize \(s\) by [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units) in a ring where full square matrices are units.
If \(s\) is full on \(\Sigma\), evaluation extends to \(S\), so every square submatrix of \(X\) invertible in \(D\) has full rank there.
A submatrix of size \(\operatorname{rk}_D X\) gives (2) by the product inequality.
The converse follows from part 1.
Equality on the class follows by [C1466](Yin_C_A1466_v1.md#maximality-under-an-independence-condition).
Finally the successful expressions realize all of \(S\) as proved above, and the quotient by \(I\) is \(D\).
This proves the assertion about factorization.

## Current assessment

[Selected decision](#decision-reviewed-labeled-localization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:14 |
| status | open |
| reason | The universal evaluation, finite proof and rank and radical conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generating the full matrix localization by labeled polynomial matrices, its radical, and the resulting rank criterion. |
| argument | [Argument](#argument) | Testing the leading row of a putative dependence, evaluating finite expressions in the universal ring, eliminating pivots and balancing tensors. |
| dependency | [C1469](Yin_C_A1469_v1.md#decision-reviewed-twisted-cut-comparison) | Division on series, finite replacements, expressions with homogeneous terms, block arithmetic and coset independence. |
| dependency | [C1453](Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Balancing through inverse entries and the conormal module. |
| dependency | [C1467](Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) | First self-Tor vanishes on the specified group class. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Realization of Sylvester ranks with full square matrices invertible. |
| dependency | [C1466](Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) | Maximality for the group class under the coset independence condition. |

### Decision reviewed-labeled-localization

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:18 |
| status | proved |
| reason | I accept the proof after R1429. The third evaluation sends the finite leading expressions to units whenever their leading coefficients are nonzero. I checked and added the attribution for the local ring consequence to Cohn on pp. 423–424. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generating the full matrix localization by labeled polynomial matrices, its radical, and the resulting rank criterion. |
| argument | [Argument](#argument) | Testing the leading row of a putative dependence, evaluating finite expressions in the universal ring, eliminating pivots and balancing tensors. |
| dependency | [C1469](Yin_C_A1469_v1.md#decision-reviewed-twisted-cut-comparison) | Division on series, finite replacements, expressions with homogeneous terms, block arithmetic and coset independence. |
| dependency | [C1453](Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Balancing through inverse entries and the conormal module. |
| dependency | [C1467](Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) | First self-Tor vanishes on the specified group class. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Realization of Sylvester ranks with full square matrices invertible. |
| dependency | [C1466](Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) | Maximality for the group class under the coset independence condition. |
| support | [Coh06, Theorem 7.2.5(ii)](../literature/pdf/Coh06.pdf#page=447) | Attribution of the local ring and residue conclusion for the full matrix localization, proved here directly. |
| review | [R1429](../audits/reviews/Yin_R_A1429_v1.md#finding) | Independent inspection of the three parts, the stated special cases, the prerequisite interfaces and the scope of Cohn’s theorem. |
