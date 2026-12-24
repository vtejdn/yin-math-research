---
author: Yin
---

# An integral determinant formula from subexponential growth of coefficient words

The group labels may satisfy arbitrary relations.
For an injective pencil, subexponential growth of the number of nonzero words in the normalized coefficients suffices for a nonnegative logarithmic determinant.
In torsion-free groups only finitely many tests of words against the identity enter the formula, and the same coefficient data give a uniform power bound at zero.

I obtained the formula for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The finite coefficient test is [C1712](Yin_C_A1712_v1.md#statement).
Normalization by the constant coefficient can introduce denominators.
A single factorization in \(\mathbb Z[x]\) controls them even when different cycles have different orders in the group.

## Statement

Let \(\Gamma\) be any discrete group and take arbitrary labels \(g_1,\ldots,g_q\in\Gamma\), with repetitions allowed.
Set
\[
           T=A_0-\sum_{i=1}^q A_i g_i,\qquad
           A_i\in M_n(\mathbb Z),\qquad \det A_0\ne0,\qquad
           M_i=A_0^{-1}A_i ,
\]
where \(n,q\ge1\).
Assume the number \(b_k\) of words of length \(k\) with nonzero \(M\)-product satisfies \(\limsup b_k^{1/k}\le1\).
Use any decomposition as in condition 2 of C1712.
For each cycle \(j\) of length \(p_j\), start at one position and follow the \(p_j\) transitions in order of action on a column.
Write \(H_j\) for the return matrix and \(u_j\in\Gamma\) for the product of the corresponding labels in the same multiplication order as the matrices, last action on the left.
Write \(t_j\) for the order of \(u_j\), possibly infinite.

The matrix \(T\) is injective exactly when
\[
                   \det(I-H_j^{t_j})\ne0
                     \quad\text{for every finite }t_j .              \tag{1}
\]
For each \(j\) let \(f_j(x)\) be the primitive integral multiple with positive constant term of \(\det(I-H_j x^{p_j})\), and put \(d=\det A_0/\prod_j f_j(0)\).
Then \(d\) is a nonzero integer.
Under (1), with the trace \(\mathrm t\) summed on diagonals,
\[
     \ell(T)=\mathrm t\log |T|
             =\log|d|+\sum_j \int \log |f_j(x)|\,d\nu_{p_jt_j}(x)
             \ \ge 0 ,                                             \tag{2}
\]
where \(\nu_a\) is uniform measure on the \(a\)-th roots of unity and \(\nu_\infty\) is normalized Haar measure on the unit circle.

For torsion-free groups the injectivity test and the logarithm in the injective case therefore depend only on which \(u_j\) equal the identity.
In that case of injectivity,
\[
                    \mathrm t\mathbf1_{[0,s]}(|T|)\le C s^{1/n}
                              \qquad(0<s\le1),                       \tag{3}
\]
with \(C\) depending only on the coefficient list, uniformly in torsion-free groups and labels.
This estimate also holds for arbitrary groups under (1) if all eigenvalues of every \(H_j\) on the unit circle are roots of unity.
In particular this extra condition holds if the normalized coefficients are integral and satisfy [C1712 (1)](Yin_C_A1712_v1.md#statement), using its decomposition with finite order returns.

## Argument

### Eliminating a cycle

Multiplication on the left by \(A_0^{-1}\) and constant similarity give an upper triangular block matrix with an identity on each zero line.
On a cycle write the equations in the order of the transitions starting from the chosen position.
Each next variable is determined by the previous variable through an invertible constant map times its group label, plus the corresponding right hand side.
Eliminating the \(p_j-1\) successive variables leaves \(I-H_j u_j\) on the starting position.
Concretely each elimination uses an identity pivot, a row shear to clear its column and a column shear to clear its row.
The closing coefficient is the ordered product by successive substitution.
This includes the length one case with no elimination.
These are bounded invertible operations with norms and inverse norms bounded in terms of the coefficients and fixed decomposition.
Their logarithmic determinants vanish by conjugacy of each shear with its inverse, using simultaneous permutations if needed.
Performing them on every diagonal block preserves block triangularity.

A square upper triangular matrix over a finite von Neumann algebra is injective exactly when all its square diagonal blocks are injective.
Indeed injectivity on the first input block is necessary.
Once the first diagonal block is invertible in the affiliated ring, a shear there separates it and induction applies.
For \(I-H_j u_j\) the trace law is computed by substituting \(x\) for \(u_j\) with law \(\nu_{t_j}\), since the trace of each power tests whether that power is the identity.
For infinite order the singular fibers are a null set since \(\det(I-H_j x)\) has constant term one.
For finite order a singular fiber exists precisely when an eigenvalue of \(H_j\) is a \(t_j\)-th root of unity.
This proves (1).

At injectivity the logarithms of all diagonal blocks are finite.
For the infinite order fibers this follows by factorization into linear factors and local integrability of logarithmic singularities on the circle, and for finite order it follows from (1).
By [HS07, Propositions 2.5–2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), their inverses belong to the ring with integrable positive logarithm and the summed logarithmic determinant is additive under multiplication there.
One can thus clear the remaining upper blocks by shears in this ring, each with logarithm zero by the same sign conjugacy.
Restoring the constant multiplier and canceling the similarity gives
\[
             \ell(T)=\log|\det A_0|+
                  \sum_j\int \log|\det(I-H_j x)|\,d\nu_{t_j}(x).
                                                                    \tag{4}
\]

### An integral product with independent orders

Use the same decomposition and elimination with every label replaced by one commuting indeterminate \(x\).
On a cycle the return acquires \(p_j\) copies of \(x\).
Hence
\[
           \det\left(A_0-x\sum_i A_i\right)
                    =\det A_0\prod_j\det(I-H_j x^{p_j})
                    =d\prod_j f_j(x).
\]
The product of primitive polynomials is primitive by reduction modulo each prime in the polynomial ring over a field.
The left side has integral coefficients, so \(d\) is integral.
Taking the \(p_j\)-th power of a variable with law \(\nu_{p_jt_j}\) gives law \(\nu_{t_j}\).
Substitution into (4) gives (2).

For finite order the product of \(f_j\) over the \(p_jt_j\)-th roots is the determinant of \(f_j\) of the cyclic permutation matrix of that size.
It is a nonzero integer by (1).
For infinite order the mean logarithm is at least \(\log |f_j(0)|\).
Indeed the mean of \(\log|1-cx|\) is zero for \(|c|<1\) by the power series, and for \(|c|=1\) by radial convergence dominated near the singular angle by a constant plus the absolute logarithm of angular distance.
For \(|c|>1\) factoring out \(-cx\) gives the mean \(\log|c|\).
Thus every term of (2) is nonnegative.

### A uniform tail at zero

Triangularize each \(H_j\) over \(\mathbb C\) within its return block.
The resulting matrix is upper triangular of size \(n\), with bounded entries uniformly in the labels.
The scalar diagonal entries are \(1\) or \(1-\lambda u_j\).
Each has singular count \(O(s)\) for \(0<s\le1\) in the cases claimed.
For \(|\lambda|\ne1\) this follows by the gap from zero.
For infinite order use Haar length on the circle, and for order one use (1).
For a root of unity \(\lambda\) of order \(a\) and a finite order \(t_j\), (1) gives a distance of at least \(c/(a t_j)\) from zero for all \(1-\lambda x\) at \(t_j\)-th roots \(x\), by their angular spacing in the \(a t_j\)-th roots.
An arc of length \(O(s)\) captures at most \(O(s+1/t_j)\) mass.
The distance bound absorbs \(1/t_j\) whenever the count is nonzero.

The scalar diagonal inverses therefore have upper tails \(O(1/t)\) at \(t\ge1\).
Each path in the inverse uses at most \(n\) such factors with uniformly bounded entries between them.
Applying the product and sum inequalities of [C1710 (3)](Yin_C_A1710_v1.md#elementary-tail-comparisons) at thresholds proportional to \(t^{1/n}\) gives an inverse upper tail \(O(t^{-1/n})\).
The bounded equivalences and the constant multiplier preserve this order.
Polar decomposition at threshold \(1/(2s)\) proves (3).
One can fix the rational decomposition from the coefficient list before choosing any labels.

## Current assessment

[Selected decision](#decision-reviewed-cycle-determinant)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:43 |
| status | open |
| reason | The handling of denominators, finite orders and uniformity awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity criterion, nonnegative logarithm with separate cycle orders, and uniform power bound. |
| argument | [Argument](#argument) | Cycle elimination, primitive factorization and inverse paths. |
| dependency | [C1712](Yin_C_A1712_v1.md#decision-reviewed-coefficient-cycles) | Rational flag, cycles and the integral finite-order case. |
| dependency | [C1710](Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Elementary singular tail inequalities (3). |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring and multiplicativity. |

### Decision reviewed-cycle-determinant

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:48 |
| status | proved |
| reason | The primitive polynomial separates the denominators before averaging over the independent cycle orders. R1673 verifies the formula, nonnegativity and the claimed uniformity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity criterion, nonnegative logarithm with separate cycle orders, and uniform power bound. |
| argument | [Argument](#argument) | Cycle elimination, primitive factorization and inverse paths. |
| dependency | [C1712](Yin_C_A1712_v1.md#decision-reviewed-coefficient-cycles) | Rational flag, cycles and the integral finite-order case. |
| dependency | [C1710](Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Elementary singular tail inequalities (3). |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring and multiplicativity. |
| review | [R1673](../audits/reviews/Yin_R_A1673_v1.md#finding) | Full independent inspection of the cycle calculation and the power bound at the cited interfaces. |
