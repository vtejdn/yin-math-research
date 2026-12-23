---
author: Yin
---
# A row divisible by a prime power in ordered two-column elimination

A congruence on two rows forces a determinant congruence through the third power of every prime on any right-ordered group.
At higher precision a single row obtained by division can give the full bound.
The divided row need not belong to the original two rows, and its construction need not give a new polynomial relation on them.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1449](Yin_C_A1449_v1.md#dividing-one-row) and [scalar division from C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label).
The point is that one operator on the right relates the two columns at all precisions.
A row with one invertible constant after division controls that operator on the whole space of series supported on the negative cone.

## Statement

### A bound at finite precision

Let \(V\) be a commutative discrete valuation ring with uniformizer \(\pi\), valuation \(v(\pi)=1,\ v(0)=+\infty\), residue field \(k\) and quotients \(V_m=V/\pi^m V\) for \(m\ge1\).
Let \(G\) be right ordered and put \(M=\{g:g\le1\}\).
Use \([\,\cdot\,]_1\) for the coefficient at the identity and a bar for reduction over \(k\).
Suppose that \(N\ge1\) and
\[
      T\in M_{2,b}(V[M]),\qquad \psi\in(VG)^{1\times2},
                   \qquad \bar\psi\ne0,\qquad
                   \psi T=0\bmod\pi^N,
\]
with \(b\ge2\).
Use \(B=[T]_1\) and let \(s\) be the smallest valuation of an entry of \(B\).
Then every two-column minor satisfies
\[
                          v(\det B_{*,J})\ \ge\ \min(N,3).           \tag{1}
\]
If \(s=0\) the bound is \(N\).

Here is a test at any \(N\) when \(\bar T\ne0\).
Let \(0\le q<N\) and suppose that a row \(r\in(VG)^{1\times2}\) has
\[
             rT=\pi^q W\bmod\pi^N,\qquad
             W\in (V[M])^{1\times b},\qquad
                   [\bar W]_1\ne0.                                 \tag{2}
\]
Then
\[
                  v(\det B_{*,J})\ \ge\ N-q+s.                      \tag{3}
\]
In particular \(q\le s\) suffices for the bound \(N\).
If also \(r\in(V[M])^{1\times2}\) and \([\bar r]_1\ne0\), the bound \(N\) always holds, even if \(q>s\).
The estimate is automatic when \(B=0\), and we use the usual extended convention in (3).

For a test from the given relation take the largest \(y\) in the combined support of \(\bar\psi\) for the left order \(z\preceq y\) defined by \(y^{-1}z\in M\).
Put \(\eta=y^{-1}\psi\) and \(t=\eta|_M\).
Define \(e\) to be the minimum of \(N\) and the valuations of the coefficients outside \(M\) of \(\eta\), using \(e=N\) if there are none.
Then \(e\ge1\), and at all \(N\) we also have
\[
                   \boxed{\quad v(\det B_{*,J})\ge
                                   \min(N,e+1+s).\quad}             \tag{4}
\]
In particular if \(e=N-1\) or \(e=N\) there is no loss.
No group algebra in the statement is assumed to have common denominators.

### Application to denominators

In the [ordered elimination of C1449](Yin_C_A1449_v1.md#application-to-the-logarithmic-determinant), use any terminating integral two-row instance at trivial stabilizer.
The omitted-zero logarithm \(\mathcal P_G\) uses the regular trace summed on matrix diagonals.
Rank one gives \(\mathcal P_G(A)\ge0\).
At rank two use the final determinant \(\Delta\), maximum denominator exponents \(N_l\) of the subtraction multipliers and sets of positions \(E_l\) of that claim.
Then
\[
           \mathcal P_G(A)\ \ge\ \log|\Delta|
              \ \ge -\sum_l\max(0,N_l-3)\log l .                    \tag{5}
\]
In particular fourth-power-free common denominator suffices for the nonnegative sign.
One can omit a prime from the loss when the test for full precision above, the coset test of [C1449](Yin_C_A1449_v1.md#statement) or that of [C1454](Yin_C_A1454_v1.md#relations-and-the-sign-after-cancellation) applies to it.
For instance, in the translated order of C1449 suppose the largest point in the left order among the terms of \(l^{N_l}\Lambda\) with unit coefficient is also largest among all terms with coefficient of valuation less than \(N_l-1\), where \(N_l\ge3\).
Then that prime costs nothing.
Here \(\Lambda\) is the translated sum of multipliers in C1449.
The conclusions concern the determinant at termination and do not imply termination.

## Argument

### Acting on the right at all precisions

For \(1\le m\le N\) let \(E_m\) be the space of \(V_m\)-series on \(G\) with reverse well-ordered support for the right order.
Finite group algebra elements act on the right, and their products act in order of application.
Write \(P_m\) and \(P_m^0\) for the subspaces supported at most at \(1\) and strictly below \(1\), respectively.
Call an action preserving both subspaces compatible here.
On \(P_m/P_m^0=V_m\) it induces multiplication by a scalar.
Actions by polynomials in \(V[M]\) are compatible with scalar their constant coefficient, since \(M\) is a monoid with \(M\cap M^{-1}=\{1\}\).

Every polynomial with nonzero residue acts invertibly on \(E_m\).
Indeed on \(E_1\) this is [C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label), and the reduction maps are onto by lifting coefficients on the same supports.
The successive layers \(\pi^j E_m/\pi^{j+1}E_m\) are copies of \(E_1\) with this same action.
Invertibility follows by lifting an output one layer at a time and using injectivity on the first nonzero layer of any nonzero input.
The inverse actions commute with reduction by uniqueness.
This is the scalar lifting argument of [C1453](Yin_C_A1453_v1.md#series-at-finite-precision) and uses no division ring for \(kG\).

If the polynomial is in \(V[M]\) with invertible constant then its inverse action is compatible.
On the residue space the leading map \(x\mapsto\max_{g\in\operatorname{supp}\bar p}xg\) for this polynomial \(p\) is strictly increasing and fixes \(1\).
Thus the two restrictions are bijective, and the same lifting argument applies on both subspaces.

### A common action for all the rows

Suppose \(\bar T\ne0\).
Choose \(j\) with \(\bar\psi_j\ne0\) and let \(i\) denote the other row.
As operators on \(E_N\) we have
\[
                         T_j=-\psi_j^{-1}\psi_i T_i .
\]
This holds by applying the original relation to all inputs and using the inverse action, with the same equation at each smaller precision.
In particular \(\bar T_i\ne0\).
Choose a column \(d\) with \(\bar T_{id}\ne0\).
With the convention that all products denote operators on the right, put
\[
             X_c=T_{id}^{-1}T_{ic}\qquad(1\le c\le b).
\]
Then \(T_{hc}=T_{hd}X_c\) for both rows \(h\) and \(X_d=1\).
Every row in (2) satisfies
\[
                      W_c=W_d X_c\quad\text{on }E_{N-q}.             \tag{6}
\]
Indeed the corresponding equality holds after multiplication by \(\pi^q\) on \(E_N\).
The kernel of that multiplication is \(\pi^{N-q} E_N\), and every input at the lower precision lifts.

Choose \(a\) with \([\bar W_a]_1\ne0\).
Equation (6) at precision one gives \(\bar W_d\ne0\) and \(\bar T_{ia}\ne0\), since otherwise the operator on the right for \(c=a\) would vanish.
We can therefore make the original construction with \(a\) in place of \(d\).
Now (6) gives
\[
                 X_c=W_a^{-1}W_c\quad\text{on }E_{N-q}
\]
with this new choice.
All the actions \(X_c\) are compatible at that precision.
Denote their scalars by \(\alpha_c\).
Passing to the one-coordinate quotient shows
\[
               B_{hc}\equiv B_{ha}\alpha_c,\qquad
               [W_c]_1\equiv[W_a]_1\alpha_c\pmod{\pi^{N-q}}.        \tag{7}
\]
Lifting the \(\alpha_c\) to \(V\), subtract their multiples of column \(a\) from the respective columns.
Equivalently expand each minor using the rank-one matrix with entries \(B_{ha}\alpha_c\) and the residual matrix divisible by \(\pi^{N-q}\).
Each residual entry is also divisible by \(\pi^s\), so every surviving term is divisible by \(\pi^{N-q+s}\) when \(B\ne0\).
This proves (3).

If \(r\) is supported on \(M\) with \([r_h]_1\) a unit, replace row \(h\) of \(B\) by \([W]_1\).
The new minors vanish modulo \(\pi^{N-q}\) by (7).
Multiplying that row by \(\pi^q\) gives \([r]_1 B\) modulo \(\pi^N\) by (2).
Thus the original minors multiplied by the unit \([r_h]_1\) vanish modulo \(\pi^N\), proving the additional assertion.
For \(s=0\) simply use an original row with an invertible constant and \(q=0\).

### Reading the precision from the relation

First suppose \(\bar T\ne0\).
The normalization in the statement has \([\bar t]_1\ne0\) and gives
\[
           tT=(t-\eta)T\bmod\pi^N,\qquad tT\in\pi^e M_{1,b}(V[M]).
\]
Indeed the left order is the one in [C1449](Yin_C_A1449_v1.md#dividing-one-row), so all terms of \(\bar\eta\) are in \(M\), with at least one at the identity.
If \(e=N\), taking constants and using one unit of \([t]_1\) gives the bound \(N\) directly by replacing a row.
If \(e<N\), use \(W=tT/\pi^e\).
A unit in its constant row proves the bound \(N\) by (2) and the additional assertion.
Otherwise \([t]_1 B\) is divisible by \(\pi^{e+1}\).
Replace a row whose coefficient in \([t]_1\) is a unit by this combination.
The other row remains divisible by \(\pi^s\), proving (4).
Since \(e\ge1\), this gives (1) when \(s\ge1\), and \(s=0\) was already handled.

If \(\bar T=0\), let \(f\) be the smaller of \(N\) and the minimum valuation of all coefficients of \(T\).
For \(f=N\) the assertions on the minors are immediate.
Otherwise apply the result to \(\pi^{-f}T\) at precision \(N-f\) with the same \(\psi\).
The new parameters are \(s-f\) and \(\min(e,N-f)\).
Adding \(2f\) to the bound on each minor gives (1) and (4) as stated, including the trivial case of zero constant matrix.

### Returning to the ordered elimination

At a prime with \(N=N_l>0\), use the [translated matrix of C1449](Yin_C_A1449_v1.md#from-the-last-comparison-to-a-congruence).
It has two columns, determinant of constants \(l^N\Delta\), and relation \(\psi=(l^N\Lambda,1)\) modulo \(l^N\).
Thus (1) implies \(v_l(\Delta)\ge-\max(0,N_l-3)\).
At \(N_l=0\) the last coefficients are integral over the local ring.
This proves (5) by the logarithmic estimate in C1449 and the absolute value bound from the reduced denominator.
Each of the indicated full-precision tests removes the corresponding prime.
For the stated example every point of the translated sum is strictly larger than \(1\) for the right order and hence also for the associated left order.
The unit coefficients occur at the points of maximal denominator exponent.
The hypothesis on the largest such point therefore gives \(e\ge N_l-1\).
Equation (4) with \(s\ge0\) finishes the proof.

## Current assessment

[Selected decision](#decision-reviewed-divided-row)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T19:09 |
| status | open |
| reason | The assertion on all minors, both precision estimates and the denominator application await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A third-power bound for two-row minors, a test by one divided row at arbitrary precision and the resulting prime losses on termination. |
| argument | [Argument](#argument) | Use scalar division on ordered series to express every column through one column, pass to a compatible quotient after row division and normalize the given relation. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar division and the leading map on an arbitrary right order. |
| dependency | [C1449](Yin_C_A1449_v1.md#decision-reviewed-prime-divisibility) | Normalization by the left order, translated congruence, coset test and logarithmic estimate at termination. |
| dependency | [C1454](Yin_C_A1454_v1.md#decision-reviewed-subgroup-lengths) | Further coset test for omission of a prime. |
| support | [C1453](Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Lifting a scalar invertible action through the finite coefficient filtration. |

### Decision reviewed-divided-row

| Field | Value |
| --- | --- |
| date | 2026-12-23T19:13 |
| status | proved |
| reason | I accept the proof after R1418. A single column action survives division with the indicated precision loss, and one unit constant makes that action compatible with the cone. The wording before (4) now states it as a separate estimate, as verified in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A third-power bound for two-row minors, a test by one divided row at arbitrary precision and the resulting prime losses on termination. |
| argument | [Argument](#argument) | Use scalar division on ordered series to express every column through one column, pass to a compatible quotient after row division and normalize the given relation. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar division and the leading map on an arbitrary right order. |
| dependency | [C1449](Yin_C_A1449_v1.md#decision-reviewed-prime-divisibility) | Normalization by the left order, translated congruence, coset test and logarithmic estimate at termination. |
| dependency | [C1454](Yin_C_A1454_v1.md#decision-reviewed-subgroup-lengths) | Further coset test for omission of a prime. |
| support | [C1453](Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Lifting a scalar invertible action through the finite coefficient filtration. |
| review | [R1418](../audits/reviews/Yin_R_A1418_v1.md#finding) | Independent inspection of both estimates for all minors, the row test and the logarithmic application including the example. |
