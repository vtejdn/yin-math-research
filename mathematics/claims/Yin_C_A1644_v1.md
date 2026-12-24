---
author: Yin
---
# Conditional column distances and exact exterior moments of a sampled Gram inverse

Conditioning on the whole exterior of a finite block leaves a finite determinantal law whose weights are Gram determinants after removing the closed span of the selected exterior columns.
In the stationary injective case every finite pattern still has positive probability given this exterior.
The mean inverse identity then holds for all the minors of the inverse form simultaneously.

I developed this result on 24 December 2026 UTC for Yin under torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It explains the defect in the [inverse form inequality of C1643](Yin_C_A1643_v1.md#statement) by actual relations among columns.
For a comparison with the conditional intensity problem in a general point process setting see [Georgii and Yoo, Theorems 3.6 and 3.7](../audits/literature/GY05/readme.md#unaudited-discovery-overview).
The countable coordinate calculation here uses only the boundedness of the Gram operator and finite pattern formulas.

## Statement

### Conditional law

Use \(T,A=T^*T,K=A(1+A)^{-1},E,q_E,Z,M\) of [C1643](Yin_C_A1643_v1.md#inverse-forms) on a countable input set \(I\).
For a finite \(C\subseteq I\) let \(T_C\) denote the restriction to columns in \(C\).
Write \(Q_D\) for the projection onto the closure of the span of columns in a set \(D\).
Put
\[
           R_C=T_C^*(1-Q_{E\setminus C})T_C .
\]
Then for every \(U\subseteq C\), almost surely
\[
     \mathbb P(E\cap C=U\mid E\setminus C)
                  =\frac{\det R_C[U,U]}{\det(1+R_C)}.               \tag{1}
\]
On \(C\subseteq E\) the matrix \(R_C\) is invertible almost surely and \(Z[C]=R_C^{-1}\).
In particular
\[
 \boxed{\quad
         \det((1-K)[C,C])-\mathbb E\det Z[C]
               =\mathbb P(E\cap C=\varnothing,\ \ker R_C\ne0).
                       \quad}                                      \tag{2}
\]
The right side describes the loss of independence of the indicated columns modulo the closed span of the selected ones on the event that the entire block was omitted.

### Stationary inputs

For the stationary setting of [C1643](Yin_C_A1643_v1.md#stationary-equality-and-the-small-singular-values), take all the preceding laws and expectations conditionally on the background as well.
Almost surely \(Q_E T e_i\) is an actual image \(Tw\) with \(w\) square summable and supported on \(E\), simultaneously for all coordinate vectors \(e_i\).
In particular the event on the right of (2) is, up to null sets, omission of the block together with the existence of a square summable relation \(Tz=0\) supported on \(E\cup C\) with nonzero restriction to \(C\).

If \(T\) is injective almost surely, then simultaneously for all finite \(C\) the matrix \(R_C\) is positive definite almost surely and all the probabilities in (1) are positive.
Thus the law is equivalent to its image under each fixed finite set of bit flips.
For any two finite lists of distinct coordinates \(a,b\) of the same length, using the corresponding rows and columns of the inverse form on their union, one has
\[
                   \mathbb E[\det Z[a,b]\mid\text{background}]
                             =\det((1-K)[a,b]).                    \tag{3}
\]
Injectivity here does not require the range of \(T\) to be closed.

## Argument

### Eliminating a finite list and then exhausting the exterior

Fix \(C\) and increase finite sets \(F\supseteq C\) to \(I\).
Use the finite matrix \(B_F\) in [C1643](Yin_C_A1643_v1.md#finite-observations-of-the-countable-sample).
Given the observed exterior bits in \(F\setminus C\), write \(S=E\cap(F\setminus C)\).
The conditional weights on \(U\subseteq C\) are proportional to \(\det B_F[S\cup U,S\cup U]\).
For observations of positive probability \(B_F[S,S]\) is invertible on \(S\), since some principal matrix on a superset has positive determinant.
Eliminate this block.
The weights after division by \(\det B_F[S,S]\) are the principal minors of the resulting Schur complement \(R_C^F\) on \(C\), with total \(\det(1+R_C^F)\).

For \(x\) supported on \(C\) the quadratic form of this Schur complement is
\[
        \inf_{w\in\ell^2(S),\ u\in\ell^2(F^c)}
                    \left\{\|T(x+w+u)\|^2+\|u\|^2\right\}.            \tag{4}
\]
Indeed minimization in \(u\) first gives the Schur complement \(B_F\) of the block \(1+A[F^c,F^c]\), and minimizing in \(w\) gives the finite elimination just performed.

The limsup in (4) is at most \(\|(1-Q_{E\setminus C})Tx\|^2\) by using \(u=0\) and exhausting finite combinations of the selected exterior columns.
For the lower bound take approximate minimizers with error tending to zero.
The \(u\)'s are bounded by comparison with the two zero vectors and have supports escaping each finite set, so converge weakly to zero.
Project \(T(x+w+u)\) onto the orthogonal complement of the entire selected exterior span.
This removes \(Tw\) and leaves vectors converging weakly to \((1-Q_{E\setminus C})Tx\).
Weak lower semicontinuity of the norm proves the reverse inequality without a bound on the \(w\)'s.
Consequently \(R_C^F\to R_C\) in the finite matrix space.
All determinants in the conditional probabilities converge and the limiting denominator is at least one.
Convergence of the finite conditional expectations to those for the entire exterior, as in [C1631](Yin_C_A1631_v1.md#a-conditional-probability-with-strictly-positive-regularization), proves (1).

### Inverse form on an included block

On \(C\subseteq E\), formula (1) implies invertibility of \(R_C\) almost surely.
For \(x\) supported on \(C\), separate the chosen vector in the supremum defining \(q_E\) into its part \(z\) on \(C\) and its part on the selected exterior.
For fixed \(z\), optimizing over the latter part replaces the squared norm penalty by the squared distance to the exterior span.
Thus
\[
             q_E(x)=\sup_{z\in\ell^2(C)}
                        \{2\operatorname{Re}\langle x,z\rangle
                                           -\langle R_C z,z\rangle\}.
\]
This gives \(Z[C]=R_C^{-1}\).
If even one coordinate in \(C\) is omitted, its row and column in \(Z[C]\) vanish by the same definition.
Consequently by (1)
\[
        \mathbb E[\det Z[C]\mid E\setminus C]
             =\frac{\mathbf1_{\{\ker R_C=0\}}}{\det(1+R_C)} .
\]
But the conditional probability of omitting \(C\) has numerator one, and the unconditional omission probability is \(\det((1-K)[C,C])\) by inclusion-exclusion.
This proves (2).

### Actual images

For the stationary assertion put \(B=TE T^*\) and \(Q=Q_E\).
By [the inverse trace estimate in C1643 (4)](Yin_C_A1643_v1.md#stationary-equality-and-the-small-singular-values) and polar decomposition, \(B\) has finite inverse trace on its support \(Q\).
In particular, for a common bound \(L\) on \(\|T\|\) and \(\epsilon>0\),
\[
 \mathrm t\left(T^*Q(B+\epsilon\,1)^{-1}QT\right)
          \le L^2\,\mathrm t\left(Q(B+\epsilon\,1)^{-1}Q\right)
          \le L^2\,\mathrm t_Q(B^{-1}).
\]
Here the first inequality uses cyclicity and \(TT^*\le L^2\,1\).
By monotone convergence at each root and stationarity, almost surely \(QTe_i\) belongs to the domain of the inverse square root of \(B\) on \(Q\) for every \(i\).
It thus belongs to the actual range of \(B^{1/2}\), equal by polar decomposition to the range of \(TE\).
This gives the asserted image property simultaneously.

On omission of \(C\), a nonzero \(x\in\ker R_C\) has \(Tx=QTx\), hence \(Tx=Tw\) for some \(w\) supported on \(E\) by the image property and linearity.
Then \(x-w\) is the claimed relation.
Conversely restricting such a relation to \(C\) gives a nonzero member of \(\ker R_C\).

### The injective case

When \(T\) is injective, the right side of (2) vanishes by the preceding characterization.
The conditional probability of omitting \(C\) in (1) is strictly positive on every exterior with the stated formula.
Since \(R_C\) depends only on that exterior and the background, this also forces \(R_C\) to be positive definite almost surely.
Countability makes the result simultaneous.
All its principal determinants are then positive.
On each such conditional finite space all patterns have positive probability, so flipping any subset of \(C\) preserves the null events of the full law by conditioning.

Finally fix a finite coordinate set containing both lists, with a chosen ordering, and use [C1643 (1)](Yin_C_A1643_v1.md#inverse-forms) in their common degree.
The difference of the two exterior matrices there is positive after conditional expectation and has all diagonal entries zero by (2).
It vanishes, proving (3) after any row and column reorderings.
The empty minor equals one on both sides.

## Current assessment

[Selected decision](#decision-reviewed-conditional-inverse-minors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:36 |
| status | open |
| reason | The conditioning limit, identification of the missing event by square summable relations and equality of all exterior moments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full exterior conditioning and missing determinant formula on countable sets, actual interpolation by selected stationary columns, and finite flip equivalence and exact mixed minors for injective inputs. |
| argument | [Argument](#argument) | Compute the conditional finite probabilities with an exterior penalty, pass to the closed span by weak convergence and use inverse trace integrability to lift the projected columns to actual images. |
| dependency | [C1643](Yin_C_A1643_v1.md#decision-initial) | Finite effective matrices, exterior inequalities, inverse form and finite inverse trace. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite marginal probabilities, complementation and conditioning along an exhaustion. |
| support | [Georgii and Yoo](../audits/literature/GY05/readme.md#yin) | Context of conditional intensities for determinantal processes. |

### Decision reviewed-conditional-inverse-minors

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:39 |
| status | proved |
| reason | I accept the proof after independent inspection of the conditional exterior limit, the passage from projected columns to actual images and the exterior moment identities. The prerequisite on inverse forms also passed its separate review R1603. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full exterior conditioning and missing determinant formula on countable sets, actual interpolation by selected stationary columns, and finite flip equivalence and exact mixed minors for injective inputs. |
| argument | [Argument](#argument) | Compute the conditional finite probabilities with an exterior penalty, pass to the closed span by weak convergence and use inverse trace integrability to lift the projected columns to actual images. |
| dependency | [C1643](Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Finite effective matrices, exterior inequalities, inverse form and finite inverse trace. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite marginal probabilities, complementation and conditioning along an exhaustion. |
| support | [Georgii and Yoo](../audits/literature/GY05/readme.md#yin) | Context of conditional intensities for determinantal processes. |
| review | [R1604](../audits/reviews/Yin_R_A1604_v1.md#finding) | Independent review of the statement and argument, using the inverse form bounds inspected in the fixed proposal of C1643. |
