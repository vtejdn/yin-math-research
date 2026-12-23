---
author: Yin
---
# Prime divisibility of the last determinant in ordered two-row elimination

An integer matrix can produce rational multipliers when leading terms cancel.
For a right order I obtain a nonnegative logarithmic bound if the reduced denominators of these multipliers are cube-free, or if the positions with denominators at a given prime belong to a coset of an amenable subgroup for each exceptional prime.
The two tests can be mixed prime by prime.
In particular two or fewer cancellations always suffice for the sign, without any restriction on the magnitudes of the integer coefficients.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1448](Yin_C_A1448_v1.md#the-determinant-estimate) and the [formal scalar division of C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label).
The two orders associated with the same positive cone serve different purposes in the proof.

## Statement

### A divisibility test on the negative cone

Let \(G\) be a right-ordered group with identity \(1\), let \(M=\{g:g\le1\}\) and write \([T]_1\) for the matrix of coefficients at \(1\).
Fix a prime \(l\), \(R=\mathbb Z_{(l)}\), the valuation \(v_l(l)=1\) with \(v_l(0)=+\infty\), and \(N\ge1\).
Suppose
\[
           T\in M_n(R[M]),\qquad \psi\in (RG)^{1\times n},\qquad
           \psi T\equiv0\pmod {l^N},\qquad \bar\psi\ne0,              \tag{1}
\]
where the bar denotes reduction modulo \(l\), and \(n\ge1\).
Then
\[
                         v_l(\det[T]_1)\ge N                         \tag{2}
\]
under either of the following hypotheses.

* For some subgroup \(H\) and some \(a_i\in G\), the support of \(\psi_i\) modulo \(l^N\) lies in \(H a_i\) for every \(i\), and \(\mathbb F_l H\) has the left Ore property for nonzero elements.
  In particular \(H\) may be amenable.
* We have \(n=2\) and \(N\le2\).

For general \(n\) the bound of one always holds, and for \(n=2\) we always have the bound \(\min(N,2)\).
There is no support condition on the entries of \(T\) beyond membership in \(R[M]\).

### Application to the logarithmic determinant

Use the left regular trace summed on matrix diagonals and the logarithmic integral \(\mathcal P_G\) omitting the zero singular values.
Take
\[
                      A=\begin{pmatrix}p_1&p_2\\c_1&c_2\end{pmatrix}
                         \in M_2(\mathbb ZG),\qquad p_1,p_2\ne0 .
\]
Run the [calculation of C1448](Yin_C_A1448_v1.md#calculation-over-the-stabilizer) with trivial stabilizer and suppose it terminates.
A rank-one result always gives \(\mathcal P_G(A)\ge0\).
At rank two write \(x_1>\cdots>x_h>x\) for the points of the \(h\) subtractions followed by the last comparison.
Use \(\lambda_j\in\mathbb Q\) for the common multiplier at subtraction \(j\) and put
\[
          \Delta=d_1(x)v_2-d_2(x)v_1\in\mathbb Q^\times ,
\]
where \(v_i\) are the last residual coefficients and \(d_i(x)\) are the corresponding top-row coefficients.
For each prime \(l\) put
\[
          E_l=\{x_j:v_l(\lambda_j)<0\},\qquad
          N_l=\max(\{0\}\cup\{-v_l(\lambda_j):1\le j\le h\}).
\]
Call a prime exceptional here if \(N_l\ge3\) and \(E_l\) is contained in no coset \(H a\) with \(\mathbb F_l H\) left Ore as above.
Then
\[
             \boxed{\quad
             \mathcal P_G(A)\ge\log|\Delta|
                \ \ge -\sum_{l\ {\rm exceptional}}(N_l-2)\log l .
                    \quad}                                         \tag{3}
\]
In fact \(v_l(\Delta)\ge0\) at every other prime, and the denominator of \(\Delta\) divides the product of the displayed prime powers at the exceptional ones.

Thus the bound of zero holds whenever, for each prime separately, either \(N_l\le2\) or the points of \(E_l\) lie in one coset of an amenable subgroup.
Any two points lie in a coset of a cyclic group, so at most two subtractions suffice.
Another sufficient condition for zero is that
\[
              \prod_{j=1}^h \gcd(|d_1(x_j)|,|d_2(x_j)|)              \tag{4}
\]
be cube-free.
These conclusions require no estimate for the nonzero singular values of the original entries.
They do not give termination for arbitrary supports.

## Argument

### Dividing one row

The cone \(M\) is a monoid with \([ab]_1=[a]_1[b]_1\) for sums supported in \(M\).
The associated left order is
\[
                        z\preceq y\quad\Longleftrightarrow\quad
                                      y^{-1}z\in M .
\]
This is a left order since \(M\) is closed under products, meets \(M^{-1}\) in \(\{1\}\) and covers \(G\) together with \(M^{-1}\).
We may discard the terms of \(\psi\) zero modulo \(l^N\).
Choose \(y\) largest for \(\preceq\) in the combined support of \(\bar\psi\), and an index \(j\) for which it occurs.
Write
\[
                     \eta=y^{-1}\psi=t+l h,\qquad
                   t=\eta|_M .
\]
Indeed every term outside \(M\) has coefficient divisible by \(l\).
In particular \([t_j]_1\) is a unit of \(R\).
The row \(w=tT/l\) is over \(R[M]\) by (1).
Replace row \(j\) of \(T\) by \(w\) to form \(T'\).
Ordinary multilinearity gives
\[
                   l\det[T']_1=[t_j]_1\det[T]_1 .                   \tag{5}
\]
This proves the bound of one at every size.

### Continuing in cosets

Suppose first that the Ore hypothesis holds and \(N>1\).
Then \(y\in H a_j\).
For \(H'=a_j^{-1}H a_j\), the entries \(\eta_i,t_i\) are supported in \(H'a_j^{-1}a_i\), and in particular \(\eta_j,t_j\) belong to \(RH'\).
The residue group algebra of \(H'\) is again left Ore and is a domain by the right order.

We can find \(c,d\in RH'\) with
\[
                 c\eta_j\equiv d t_j\pmod{l^N},\qquad
                            \bar c=\bar d\ne0.                      \tag{6}
\]
Here is a lifting proof.
Start with \(c=d=1\) modulo \(l\).
If \(c\eta_j-d t_j=l^b u\) at precision \(b<N\), choose \(f,g\) over \(RH'\) with \(\bar f\ne0\) and \(\bar f\bar u=\bar g\bar t_j\) by left Ore, using \(f=1,g=0\) when \(\bar u=0\).
Replace \(c,d\) by \(f c,f d+l^b g\).
The precision increases by one and the two residues remain equal and nonzero.
This proves (6).
Amenability suffices by the [finite-set argument of C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label), or directly by taking a finite nonempty right Følner set \(F\) with \(|F(\operatorname{supp}\bar u\cup\operatorname{supp}\bar t_j)|<2|F|\) in the nonzero case.
Two multipliers supported in \(F\) have a nontrivial solution of the homogeneous linear system, necessarily nonzero on both sides by the domain property.

Define
\[
             \psi'_j=d,\qquad
             \psi'_i=(c\eta_i-d t_i)/l\quad(i\ne j).
\]
These entries are integral over the local coefficient ring in the sense that all coefficients belong to \(R\), since \(\bar\eta=\bar t\).
They have the stated coset supports \(H'a_j^{-1}a_i\) and \(\bar\psi'_j\ne0\).
By (6) and \(l w=tT\),
\[
                     l\psi'T'=c\eta T+(d t_j-c\eta_j) T_j
                                           \equiv0\pmod{l^N},
\]
where \(T_j\) denotes the original row.
Induction applied to \(T'\) at precision \(N-1\) and (5) prove (2).

### Two rows to second precision

Now let \(n=2,\ N\ge2\) without the coset hypothesis.
Write \(i\) for the other row.
If \(\det[T']_1\) were a unit, the constant rows of \(\bar w\) and \(\bar T_i\) would be independent.
We have
\[
                  \bar t\bar T=0,\qquad
                  \bar h\bar T=-\bar w .                            \tag{7}
\]
Use the space of \(\mathbb F_l\)-series with reverse well-ordered support for the original **right** order.
By [scalar division in C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label) there is a series \(\xi\) with \(\xi\bar t_j=\bar h_j\), since \(\bar t_j\ne0\).
The products by finite sums associate, so (7) gives
\[
                  (\bar h_i-\xi\bar t_i)\bar T_i=-\bar w .
\]
Choose an entry \(a\) of \(\bar T_i\) nonzero at \(1\).
Right multiplication by \(a\) has strictly increasing leading map \(z\mapsto\max_{s\in\operatorname{supp}a}z s\), taking \(1\) to \(1\).
As \(\bar w\) is supported in \(M\), the series in parentheses has support in \(M\) as well.
Taking the coefficient at \(1\) now contradicts independence of the two constant rows.
Thus (5) gives the bound of two.
This step uses no division by a matrix on series.

### From the last comparison to a congruence

At rank one the [bound of C1448](Yin_C_A1448_v1.md#the-determinant-estimate) and the nonzero integer leading coefficient give the result.
At rank two use the same bound, choosing any one column per subtraction.
The determinant of the scalar matrix there is the product of those earlier leading coefficients times \(\Delta\), by the [row calculation of C1448](Yin_C_A1448_v1.md#triangular-columns-and-the-rank-test).
Cancellation of their logarithms proves the first inequality in (3).

For the arithmetic assertion, give \(G\) the right order in which \(g\le' h\) means \(xg\le xh\).
In column \(i\) let \(s_i\) be the maximizing group label of \(p_i\) at \(x\).
Put
\[
           P_i=p_i s_i^{-1},\qquad C_i=x^{-1}c_i s_i^{-1},\qquad
           \Lambda=\sum_j\lambda_j x^{-1}x_j,\qquad
                         B_i=C_i-\Lambda P_i .
\]
Then \(P_i,B_i\) are supported in the new \(M\), since the top row at \(x\) and the residual are bounded in column \(i\) by \(x s_i\).
Their constant coefficients are \(d_i(x),v_i\), respectively.
If \(N=N_l>0\), use
\[
                T=\begin{pmatrix}P_1&P_2\\ l^N B_1&l^N B_2\end{pmatrix},
                \qquad \psi=(l^N\Lambda,1).
\]
We have \(\psi T=l^N(C_1,C_2)\), and \(\det[T]_1=l^N\Delta\).
The support of \(\psi_1\) modulo \(l^N\) equals \(x^{-1}E_l\).
If \(E_l\subseteq H a\), it lies in \((x^{-1}H x)x^{-1}a\), and the singleton for \(\psi_2\) presents no restriction.
Thus (2) and the unconditional bound of two for \(N\ge2\) give the asserted valuations.
When \(N_l=0\) the coefficients of both residuals already belong to \(R\).
The ordinary absolute value of a nonzero rational is at least the reciprocal of its reduced positive denominator, proving (3).

Finally, if the common denominator through step \(j-1\) divides an integer \(D>0\), then both \(D\lambda_j d_i(x_j)\) are integers by the residual equations.
Bézout's identity gives integrality after multiplying \(D\lambda_j\) by the corresponding greatest common divisor.
Induction starting at \(D=1\) bounds the common denominator by divisibility into (4).
This completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-prime-divisibility)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T17:16 |
| status | open |
| reason | The support, valuation and determinant arguments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Prime divisibility for a constant matrix with a primitive congruence relation and the resulting sign and denominator bounds for terminating two-row elimination. |
| argument | [Argument](#argument) | A row from the associated left order, Ore lifting or scalar series division, and normalization at the last comparison. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar right division on series, its leading map and the finite-set Ore argument. |
| dependency | [C1448](Yin_C_A1448_v1.md#decision-reviewed-single-window) | Determinant lower bound and finite scalar factorization at the last comparison. |

### Decision reviewed-prime-divisibility

| Field | Value |
| --- | --- |
| date | 2026-12-23T17:19 |
| status | proved |
| reason | I accept the proof after R1405. The left order keeps a primitive coefficient at the identity, and either lifting over the coset subgroup or scalar division on right-ordered series supplies the additional divisibility. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Prime divisibility for a constant matrix with a primitive congruence relation and the resulting sign and denominator bounds for terminating two-row elimination. |
| argument | [Argument](#argument) | A row from the associated left order, Ore lifting or scalar series division, and normalization at the last comparison. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar right division on series, its leading map and the finite-set Ore argument. |
| dependency | [C1448](Yin_C_A1448_v1.md#decision-reviewed-single-window) | Determinant lower bound and finite scalar factorization at the last comparison. |
| review | [R1405](../audits/reviews/Yin_R_A1405_v1.md#finding) | Independent inspection of the congruence, the prime-by-prime bounds and their use after terminating cancellations. |
