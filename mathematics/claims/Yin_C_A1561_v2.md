---
author: Yin
---
# Comparing a full ordered matrix with its shifted abelian quotient over a number field

To pass from \(X-\lambda I\) to integer polynomials in \(X\) one needs a lower bound that accounts for algebraic conjugates together.
For ordered matrices through size three a common computation in every embedding supplies such a comparison.
It gives exact agreement of ranks in the original group and the quotient, and compares actual full logarithms with a formal additive weight.
The correction for a denominator in the shift variable is essential.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [C1554](Yin_C_A1554_v1.md#statement), [C1555](Yin_C_A1555_v1.md#statement) and [C1556](Yin_C_A1556_v1.md#statement).

## Statement

Let \(\mathbb Q(i)\subseteq K\subset\mathbb C\) be a finite extension of \(\mathbb Q(i)\).
Write \(d=[K:\mathbb Q(i)]\) and use all \(d\) embeddings \(\sigma\) into \(\mathbb C\) fixing \(\mathbb Q(i)\).
Apply them only to scalar coefficients.
Use the quotient \(G=\langle u,v\rangle\to\Lambda\) of C1556, including torsion-freeness of \(G\).
Let \(F_K=K(X_j:j\in\mathbb Z)\) and use skew Laurent series in \(v\) with coefficients in \(F_K\) as in C1554.
Let \(D_K\) be the division subring generated there by \(K\Lambda\).

For \(f\in F_K^\times\) and an invertible square matrix \(B\) over \(D_K\), put
\[
  \beta_K(f)=d^{-1}\beta\left(\prod_{\sigma}\sigma f\right),
      \qquad b_K(B)=\sum_p\beta_K(c(p)),                              \tag{1}
\]
where \(p\) ranges over elimination pivots and \(c(p)\) is the first series coefficient.
The weight \(b_K\) is well defined, additive on products, unchanged on extending \(K\), and agrees with \(b\) from C1554 for matrices over \(D_{\mathbb Q(i)}\).
For a rational function \(f\) of one coordinate, \(\beta_K(f)\) is the mean of the logarithmic circle means of the \(\sigma f\).

Let \(Z\) be a square of size at most three whose entries are finite sums of \(f(u)g(v)\) with single-variable rational functions over \(K\).
Let \(\overline Z\) denote the evaluation of the same expressions in \(D_K\) with \(u=X_0\).
Use the summed regular trace for ranks and full logarithmic determinants in \(G\).
Then
\[
       \rho_G(\sigma Z)=\operatorname{rank}_{D_K}(\overline Z)
                            \qquad\text{for all }\sigma .            \tag{2}
\]
For \(h\in K(v)^\times\) write \(h_0\in K^\times\) for the coefficient of its first nonzero Laurent term at zero and set
\[
               \kappa_K(h)=\frac1d\sum_\sigma
                      \big(m(\sigma h)-\log|\sigma h_0|\big),
\]
with \(m\) the logarithmic circle mean.
Suppose \(Z\) has full rank.
Choose any \(H\in{\rm GL}_n(K(v))\), \(n\) the size of \(Z\), such that \(ZH\) is a finite sum of powers of \(v\) with coefficients in \(K(u)\) on the left.
A scalar common denominator always works.
Then
\[
                     \frac1d\sum_\sigma\ell_G(\sigma Z)
                                      \ \ge\ b_K(\overline Z)-\kappa_K(\det H).   \tag{3}
\]
For Laurent powers in the shift one can take \(H=I\), giving zero correction.
No analytic determinant comparison with a general quotient is assumed.

## Argument

### Norms and extreme coefficients

The product in (1) is the field norm.
Indeed for a simple extension, multiplication in the power basis splits by the Vandermonde change of coordinates at the distinct roots as in [C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms).
The same argument works after adjoining indeterminates, keeping the basis by clearing polynomial denominators and comparing coefficients.
Each embedding at one stage has as many continuations to a simple extension as the degree by separability.
Iterating proves the assertion, including invariance of the normalized weight under extension.
The shift and the norm commute.
Thus the proof of C1554 (1) and (2) applies with \(\beta_K\), including the formula at an invertible constant term and zero cost for shears and shift powers.
First coefficients are unaffected by extending the scalar field.
Agreement with the original weight and the one-variable formula follow by multiplicativity of the norm and additivity of \(\beta\).

A nonzero Laurent polynomial \(H\) over \(K\) without nonconstant one-variable factors up to units has a norm with the same absence of such factors over \(\mathbb Q(i)\).
Indeed over \(K\) the coefficients in all variables except a given one have gcd a unit as Laurent polynomials in that one variable.
The one-variable Bézout identity persists under each embedding and over \(\mathbb C\).
A one-variable linear factor over \(\mathbb C\) dividing the product would divide some conjugate, contradicting this identity.
In particular no nonmonomial one-variable factor divides the norm over the base field.

Suppose \(H_l\) is the lowest nonzero coefficient in a chosen variable of \(H\).
All embeddings have that same lowest exponent, so the lowest coefficient of the norm is the norm of \(H_l\).
By [C1555 (3)](Yin_C_A1555_v1.md#argument) on the base field,
\[
                              \beta_K(H_l)\ge\beta_K(H).             \tag{4}
\]
This holds also when only the factors in the chosen variable have been removed.
Indeed the other one-variable factors multiply both sides by the same functions before taking weights.
One can remove the factors one variable at a time by the indicated gcd calculations.
No unique factorization of algebraic integers in \(K\) is needed.

### Averaging the two analytic bounds

Both bounds of C1555 hold over \(K\) with \(\beta_K\) on the right and the mean of the corresponding logarithms on the left.
Here are the changes in those arguments.

For a polynomial square with one generator on a single row or column, remove the whole one-variable factor of the determinant for that generator by taking the gcd over \(K\), up to a power of the variable.
The same division with remainder and the rank comparison in [C1555](Yin_C_A1555_v1.md#keeping-a-factor-of-the-determinant) work after every embedding, since nonzero determinants and vanishing remainders persist.
The cost averaged over the embeddings is exactly the weight of the factor.
The first coefficient matrix with nonzero commuting determinant occurs at the same degree for all embeddings.
The height estimate therefore uses one and the same smaller list of matrices.
Induction and (4) give the bound after the removal.
The single-variable terminal calculation and the separate clearing of denominators on the rows contribute exactly their averaged circle means.

For the ordered scalar rational product sum, write its commuting value as \(H\prod_j f_j(X_j)\) over \(K\), clearing all separate denominators and removing all one-variable factors of the numerator.
Use the [ordered expansion of C1555](Yin_C_A1555_v1.md#ordered-rational-functions).
The outer factor contributes \(\beta_K(f_1)\) after averaging.
The first coefficient of \(H\) is nonzero at every embedding, so induction in the remaining variables and (4) give at least
\[
            \beta_K(f_1)+\beta_K(H_l)+\sum_{j>1}\beta_K(f_j)
                              \ \ge\ \beta_K\left(H\prod_j f_j\right).
\]
Constants give equality to start the induction.
This explains why the extremal coefficient in (4) suffices even if the individual embeddings have different logarithmic losses.

### The comparison in size three

First assume \(Z\) is Laurent in \(v\) and take \(H=I\).
Clear a common denominator on the left in \(u\) and pad by identities to size three.
The costs of this left clearing agree in (3) by (1) and the circle formula, since \(u\) goes to the single coordinate \(X_0\).
Ranks change only by the padding.
We can thus work with Laurent entries.

The rank criterion in C1556 gives the same answer for all embeddings in the original group and the quotient.
Indeed \(\Lambda\) itself is torsion-free by projection to the shift and torsion-freeness of the base.
The two coefficient ranks are computed by minors.
When both are three, every choice in the proof of C1556 can be made over \(K\), and gives the same tests after applying an embedding.
Specifically the constant kernel choices and leading row bases use linear elimination over \(K\) and \(K(a)\), and comparison of the leading coefficients in distinct variables uses identities of rational functions.
The common constant line in (3) there is determined by the coefficients or component ratios of one of these rows.
The two ratio series are computed over \(K(a)\).
Agreement with a common constant pair at a given degree is invariant under embeddings, since membership in \(K\) of a rational function is tested by proportional coefficient lists.
If they agree in that way at every degree, the specialization giving the zero rectangle can use an element of the infinite field \(K\) outside finitely many poles.
This proves the assertion about the tests.
The analytic rank in the quotient equals the series rank by [C567](Yin_C_A0567_v1.md#statement) over \(\mathbb C\), and extending the series division ring does not change elimination rank.
This proves (2).

In the full case the [two calculations of C1556](Yin_C_A1556_v1.md#two-calculations-of-the-costs) now use the same operations across all embeddings.
Their averaged analytic costs agree with their formal \(b_K\) costs by (1).
The changes of powers of the shift, permutations and shears still cost zero.
At the last height zero matrix, either the rows use one coordinate each with at most one repeated coordinate, or eliminating the unit row leaves the ordered scalar of C1556 (4) with the other pivot cost restored.
The two averaged bounds just proved apply respectively to these cases.
That determinant in the commuting coordinates is nonzero and so computes the formal first weight at the terminal matrix by the constant term formula.
The height zero inequality in the original group, followed by cancellation of the equal costs, gives (3).

### The cost of the shift denominator

Apply the result just proved to \(ZH\).
The matrix \(H\) is invertible in every evaluation.
On the original side this follows from one-variable rational inversion in the logarithmic ring of [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), using the infinite order of \(v\).
On the formal side \(K(v)\) embeds as the rational functions in the shift.
Thus (2) holds for the original matrix as well.
At full rank the actual logarithm of \(\sigma H\) is \(m(\det\sigma H)\) by clearing its denominators and integrating the cyclic determinants.
Its formal weight is computed by ordinary elimination over \(K(v)\), so
\[
             b_K(H)=\beta_K\big((\det H)_0\big)
                       =d^{-1}\sum_\sigma\log|\sigma((\det H)_0)|.
\]
Subtracting these costs gives (3).

For the necessity of this term take \(G=\Lambda,\ K=\mathbb Q(i)\) and \(Z=(1-2v)^{-1}\) in size one.
The formal series starts with one, whereas the analytic logarithm is \(-\log2\) by the [circle mean](Yin_C_A1519_v1.md#circular-means).
Choosing \(H=1-2v\) gives equality in (3).
Omitting the correction in the presence of arbitrary rational functions of \(v\) would give a false lower bound of zero.

## Current assessment

[Selected decision](#decision-reviewed-averaged-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:19 |
| status | open |
| reason | The comparison with the explicit shift correction awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equal rank in all embeddings and the shifted abelian quotient through size three, with a formal lower bound at full rank including the correction for shift denominators. |
| argument | [Argument](#argument) | Use field norms in the common elimination and compare the two costs of right clearing separately. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Splitting multiplication in a simple extension using the power basis. |
| dependency | [C567](Yin_C_A0567_v1.md#decision-reviewed-quotient-divisibility) | Analytic and skew Laurent series rank for the indicated quotient. |
| dependency | [C1554](Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Additive first coefficient weight and the constant term formula. |
| dependency | [C1555](Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | One-variable factors, ordered rational evaluations and coefficient costs over the base field. |
| dependency | [C1556](Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | Rank and the two terminal computations in size three. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and multiplicativity for shift fractions. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle means for the shift denominator. |

### Decision reviewed-averaged-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:25 |
| status | proved |
| reason | I accept the proof after checking the field norm, the choices in both terminal reductions and the subtraction for the right clearing matrix against R1523. The displayed example establishes the necessity of the correction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equal rank in all embeddings and the shifted abelian quotient through size three, with a formal lower bound at full rank including the correction for shift denominators. |
| argument | [Argument](#argument) | Use field norms in the common elimination and compare the two costs of right clearing separately. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Splitting multiplication in a simple extension using the power basis. |
| dependency | [C567](Yin_C_A0567_v1.md#decision-reviewed-quotient-divisibility) | Analytic and skew Laurent series rank for the indicated quotient. |
| dependency | [C1554](Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Additive first coefficient weight and the constant term formula. |
| dependency | [C1555](Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | One-variable factors, ordered rational evaluations and coefficient costs over the base field. |
| dependency | [C1556](Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | Rank and the two terminal computations in size three. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and multiplicativity for shift fractions. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle means for the shift denominator. |
| review | [R1523](../audits/reviews/Yin_R_A1523_v1.md#finding) | Independent check of the weight, the ranks, the averaged bound and the example including the sign of the correction. |
