---
author: Yin
---

# Regularity after extending the center, including inseparable extensions

In the non-discrete case one can take approximate inner inverses in the scalar extension itself.
The two matrices used to detect a rank from below in [C1020](Yin_C_A1020_v1.md#reduction-of-a-pencil) provide the two parts of such an inverse.
The restriction to non-discrete rings matters for extending by a transcendental element.

## Statement

Let \(E\) be a simple unital von Neumann regular ring complete for a faithful normalized Sylvester rank \(r\), and \(K=Z(E)\).
Write \(E_F=E\otimes_K F\) for a field extension \(F/K\).

* For every finite extension, \(E_F\) is simple regular with center \(F\), complete in its unique normalized Sylvester rank.
  That rank is normalized restriction of scalars.
  No separability assumption is needed.
* If \(E\) is non-discrete, then for every simple extension \(F=K(\lambda)\), including the rational function field, \(E_F\) has a unique normalized Sylvester rank \(\rho\).
  Each matrix \(X\) over \(E_F\) satisfies
  \[
                 \inf_{Y}\rho(X-XYX)=0                              \tag{1}
  \]
  with \(Y\) over \(E_F\) of the transpose size.
  The rank completion of \(E_F\) is regular.
  In the transcendental case we leave the identification of the center of the completion to a separate argument.

## Argument

### Scalar extension and completeness

For every \(F\), \(E_F\) is simple with center \(F\).
Use the minimal length argument of [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators) with one change for a simple coefficient ring.
In a nonzero ideal choose a nonzero \(\sum_{i=1}^h a_i\otimes u_i\) of shortest length, the \(u_i\) independent over \(K\).
Replace the coefficients by \(\sum_j x_j a_i y_j\), choosing \(x_j,y_j\in E\) to make the first coefficient the identity by simplicity.
The result remains nonzero.
Its commutators with \(E\) vanish by minimality, so all coefficients are central by independence.
This gives a nonzero scalar in the ideal, hence a unit.
The same commutation test on any element proves the assertion about the center.

For a finite extension of degree \(d\), use a \(K\)-basis of \(F\) starting with the unit and represent its left multiplications on columns.
This embeds \(E_F\) into \(M_d(E)\).
Flatten and divide \(r\) by \(d\).
The result extends \(r\), is faithful, is independent of basis by conjugacy and is complete.
Indeed the first column gives all coefficients, so a Cauchy sequence gives Cauchy sequences in \(E\) and their limits give convergence in every entry.
Entrywise convergence implies rank convergence by summing the errors.
For a tower of finite extensions the product basis gives restriction of scalars in stages with the same normalization.
For \(F=K(t)\) take the rank of [C1020](Yin_C_A1020_v1.md#central-restriction).
For a simple algebraic extension uniqueness already follows by pulling back along \(E[t]\to E_F\), since every rank on the field \(F\) is its ordinary rank and the map is onto.
For the transcendental extension uniqueness is also in C1020.
Simplicity gives faithfulness.

### Correcting small defects

In any faithful rank ring, if (1) holds for a given \(X\), it holds after taking its direct sum with a matrix also satisfying (1), and conversely each diagonal summand inherits (1) by compression.
Multiplication on the two sides by invertibles preserves (1) by transforming the inverse candidate on the opposite sides.
An approximation \(X'\) changes the defect for any fixed \(Y\) by at most \(3\rho(X-X')\) in rank, by subtracting one factor at a time.
In particular (1) on a dense subring passes to its rank completion, where the matrix ranks and operations extend by continuity.
The Sylvester conditions pass by limits and faithfulness follows from the metric.

If (1) holds for every matrix in a complete ring, there are exact inner inverses.
Start with \(Y=0,\ D=X-XYX\).
For a nonzero defect choose \(Z\) with \(\rho(D-DZD)\le \rho(D)/4\).
Replace \(Y\) by
\[
                   Y+(I-YX)ZDZ(I-XY).
\]
The change has rank at most \(\rho(D)\).
The new defect is \(D-DZDZD\), of rank at most \(2\rho(D-DZD)\) by inserting \(DZD\) in the difference.
Iteration stops or gives a Cauchy sequence with defects tending to zero.
Its limit is an inner inverse.

### From the last endomorphism back to the pencil

Assume \(E\) non-discrete and \(F=K(\lambda)\).
After clearing a nonzero scalar denominator and linearizing as in [C1020](Yin_C_A1020_v1.md#one-coefficient-at-a-time), it suffices to prove (1) for \(X=B+\lambda A\).
We use the polynomial identities [C1020, (4)](Yin_C_A1020_v1.md#the-output-reached-in-finitely-many-steps) and [(5)](Yin_C_A1020_v1.md#the-input-invisible-to-all-remaining-rows) evaluated at \(\lambda\).
Retain \(P,Q,H,W,D,G,L_i,L,T\) there, now with \(D=WXH=WX\).
In particular \(G=GH\) and \(GL=\binom{T-\lambda L}{0}\).

If \(L\ne0\), the corner \(L M_b(E)L\) is again non-discrete irreducible continuous with center \(K L\) and normalized rank \(r/r(L)\), by [BS24, Remark 4.8](../audits/literature/BS24/Yin_U001.md#bs24-u001).
Approximate \(T\) in that corner by members of unital copies of \(M_n(K)\) by [BS24, Theorem 9.5](../audits/literature/BS24/Yin_U001.md#bs24-u001).
After tensoring with \(F\) each such copy gives \(M_n(F)\) with identity \(L\) inside the extended corner.
Thus the approximations minus \(\lambda L\) have inner inverses there.
The rank errors still tend to zero since \(\rho\) extends \(r\).
The defect estimate gives (1) for \(T-\lambda L\) and hence for \(GL\), padding the inverse by a zero column block.
For \(L=0\) the same conclusion is immediate.

Choose \(U=LU\) with small defect for \(GL\), possible by left compression.
For \(Z_iG=H-L_i\) put \(Y_i=Z_i+U(I-GZ_i)\).
Then
\[
 \begin{split}
   G-GY_iG &= (I-GU)GL_i,\\
   \rho(G-GY_iG)&\le
          \rho(GL-GLU GL)+r(L_i)-r(L).
 \end{split}
\]
The two terms can be made arbitrarily small.
Since \(G=J_1 D,\ D=J_2G\) with the explicit coefficient matrices in C1020, the defect of \(Y_iJ_1\) for \(D\) equals \(J_2(G-GY_iG)\).
We may compress the candidate to a matrix \(V=HVW\), since \(D=WDH\).
This gives (1) for \(D\).

Finally \(XU_j=Q_j\) from C1020.
For \(Y=VW+U_j(I-XVW)\) the defect is
\[
                  X-XYX=(I-Q_j)(X-XVWX).
\]
Its \(W\) part is \(D-DVD\), since \(WX=D\) and \(V=HVW\).
Its \(Q-Q_j\) part has rank at most \(r(Q)-r(Q_j)\), tending to zero.
This proves (1), and the correction argument proves regularity of the completion.

### Finite extensions

For a non-discrete starting ring and a finite simple extension the preceding completion already equals \(E_F\).
The extended ring remains non-discrete since it contains \(E\) isometrically.
Successive simple extensions now prove the first assertion for all finite extensions.

If \(E\) is discrete, it is simple Artinian by [BS24, Remark 4.5](../audits/literature/BS24/Yin_U001.md#bs24-u001).
For finite \(F/K\) the ring \(E_F\) has finite length on the left over \(E\), hence is itself simple Artinian.
Indeed as a ring module over itself the sum of its minimal left ideals is a nonzero two-sided ideal, since each right multiplication takes a simple module to zero or a simple module.
It is the whole ring and a finite direct sum suffices by finite length.
Thus right multiplication on the left regular module admits an inner inverse by splitting kernel and image, giving regularity.
In both cases uniqueness on the resulting simple complete regular ring follows from [C1020](Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring).

## Current assessment

[Selected decision](#decision-reviewed-regular-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:20 |
| status | open |
| reason | Check the existence of inner inverses in finite scalar extensions and of approximate inverses in the non-discrete generic extension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regularity and completeness for finite extensions including inseparable ones, uniqueness and approximate inner inverses in the indicated one-generator case. |
| argument | [Argument](#argument) | Finite rank normalization, correction of defects, lifting through both stages of the pencil reduction, iteration and the Artinian case. |
| dependency | [C1020](Yin_C_A1020_v1.md#statement) | Uniqueness, coefficient splittings, invertible linearization and the finite identities (4) and (5). |
| dependency | [BS24](../audits/literature/BS24/Yin_U001.md#bs24-u001) | Non-discrete corners, density in them and the discrete alternative. |
| support | [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators) | Minimal length computation in a division ring, extended here by normalizing the first coefficient using simplicity. |

### Decision reviewed-regular-extension

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:25 |
| status | proved |
| reason | The two finite factorizations recover approximate inner inverses, and the size of the next correction is bounded by the current defect rank. Finite changes of scalars are already complete. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regularity and completeness for finite extensions including inseparable ones, uniqueness and approximate inner inverses in the indicated one-generator case. |
| argument | [Argument](#argument) | Finite rank normalization, correction of defects, lifting through both stages of the pencil reduction, iteration and the Artinian case. |
| dependency | [C1020](Yin_C_A1020_v1.md#statement) | Uniqueness, coefficient splittings, invertible linearization and the finite identities (4) and (5). |
| dependency | [BS24](../audits/literature/BS24/Yin_U001.md#bs24-u001) | Non-discrete corners, density in them and the discrete alternative. |
| support | [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators) | Minimal length computation in a division ring, extended here by normalizing the first coefficient using simplicity. |
| review | [R980](../audits/reviews/Yin_R_A0980_v1.md#finding) | Both statements, finite and inseparable extensions, the amplified corner argument, the two defect lifts and regularity in the completion. |
