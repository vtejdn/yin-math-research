---
author: Yin
---

# Detecting an uncancelled cyclic denominator by translating a finite list of cosets

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) for Yin.
In a cyclic extension there can be no gap for the first differences.
The proof below uses the growth of a truncated geometric sum in the trace norm of order two.
It allows arbitrary affiliated coefficients on the normal subgroup.

## Statement

Use the regular trace \(\tau\) and affiliated algebras \(U_G\) of [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions), and write
\[
      d_T(t)=\tau\mathbf1_{(t,\infty)}(|T|),\qquad
      \mathcal V_M=\left\{\sum_{i=1}^k f_i x_i:
                      k<\infty,\ f_i\in U_M,\ x_i\in G\right\}
\]
for a subgroup \(M\le G\) of a discrete group.
Say that \(T\) satisfies the tail condition if
\[
                         \liminf_{t\to\infty}t\, d_T(t)=0 .           \tag{1}
\]

First, for distinct right cosets \(M x_i\), \(k\ge1\), put \(T=\sum_{i=1}^k f_i x_i\) and \(A=(\sum_i f_i f_i^*)^{1/2}\).
Then for all \(t>0\),
\[
                d_{f_i}(t)\le d_A(t)\le \frac{4k}{3}\,d_T(t/2).      \tag{2}
\]
In particular the coefficients on these cosets are unique.

Now let \(s\) normalize \(M\) with no nonzero power in \(M\).
Take \(p(s)=\prod_{\ell=1}^d(1-\alpha_\ell s)\), with \(d\ge1\) and \(|\alpha_\ell|=1\).
Let \(Y\in U_G\) satisfy
\[
             p(s)Y=X=\sum_i f_i x_i\in\mathcal V_M,\qquad
             D Y\text{ satisfies (1) for some unit }D\in U_M.         \tag{3}
\]
Here a unit has an inverse in the affiliated algebra.
For instance one may use \(D=1-a\) with \(a\in M\) of infinite order.
Then
\[
   \boxed{\quad Y\in\mathcal V_M,\qquad
       Y=\sum_{i,j} \lambda_{ij}\,s^j f_i x_i
         \quad\text{with finitely many }j\in\mathbb Z
         \text{ and }\lambda_{ij}\in\mathbb Z[\alpha_\ell^{\pm1}:1\le\ell\le d].
          \quad}                                                     \tag{4}
\]
Thus if all phases are one, only integer sums of left translates are needed.
Conversely for any \(Y\in\mathcal V_M\) there is a unit \(D\) in \(U_M\) making \(D Y\) bounded.

## Argument

### Tail estimates on individual cosets

Use the following elementary estimates throughout, as in [C2348](Yin_C_A2348_v1.md#columns-with-coefficients-on-a-quotient).
An operator \(T\) splits at height \(t\) into a part of norm at most \(t\) and one of rank \(d_T(t)\).
Conversely such a decomposition with rank bound \(b\) gives \(d_T(t)\le b\) by intersecting the larger spectral subspace with the kernel of the second part.
Rank here means trace of the range projection.
Consequently multiplication on either side by contractions cannot increase \(d_T(t)\).
Any fixed finite sum of bounded left and right multiples of a single \(T\) satisfying (1) also satisfies (1), even after adding a bounded term.
Indeed for a common cutoff \(t\) the new norm bound is \(O(t+1)\) and the ranks lost add.
This argument needs no common subsequence for unrelated operators.

Let \(A^\dagger\) be the inverse on the support of \(A\), zero elsewhere.
The row \((f_i)_i\) has polar decomposition \(A(b_i)_i\), with \(b_i=A^\dagger f_i\) and \(\sum_i b_i b_i^*\) the support of \(A\).
This gives the first inequality of (2) by contraction.
The norm of \(B=\sum_i b_i x_i=A^\dagger T\) is at most \(\sqrt{k}\) by the row and column norms.
For \(P=\mathbf1_{(t,\infty)}(A)\),
\[
                \|P B\|_2^2=\sum_i\|P b_i\|_2^2=\tau(P)
\]
by orthogonality of the Fourier supports on distinct cosets.
The output support of \(P B\) has trace at most \(\tau(P)\), so
\[
                \tau(P)\le\tfrac14\tau(P)+k\,d_{PB}(1/2).
\]
Since \(t P A^\dagger\) is contractive this proves (2).
For the converse after (4), given a finite expression for \(Y\) use the left multiplier \((1+\sum_i f_i f_i^*)^{-1/2}\) on its coefficients, using the same row estimate.

### One cyclic difference

Write \(J=\langle M,s\rangle\).
First take \(p(s)=1-\alpha s\).
Group the terms of \(X\) on individual cosets \(J x\) and cancel the right representative \(x\) when considering each group of terms.
Both \(Y\) and \(D Y\) are in \(\mathcal V_J\), by left multiplication on \(X\) by operators over \(J\).
By (2) with \(J\), the second condition of (3) holds on each such coset separately.
It suffices to prove (4) for that part, now in \(U_J\).

Put \(u=\alpha s\).
The unique form \(s^j m\) in \(J\) gives
\[
          X=\sum_j u^j h_j,\qquad
          Y=Y_0+(1-u)^{-1}h,\qquad
          h=\sum_j h_j,\quad Y_0=\sum_j\frac{u^j-1}{1-u}h_j,           \tag{5}
\]
where \(h_j\in U_M\) and the sums are finite.
The quotient in \(Y_0\) is a signed Laurent polynomial with integer coefficients.
In (5) each original term contributes to \(u^j h_j\) with its own coset exponent \(j\).
Consequently \(Y_0\) has the required form (4).
We will prove \(h=0\).

Suppose \(h\ne0\).
Use \(R=(1+\sum_j h_j^* h_j)^{-1/2}\in\mathcal N(M)\) to make all \(h_j R\) bounded by the column version of the row estimate.
This multiplier is a unit in \(U_M\), so \(f=hR\ne0\).
Write
\[
                         V=(1-u)^{-1}f=Y R-Y_0 R.
\]
We have \(d_V(t)=O(1/t)\) for \(t\ge1\) by right multiplication by \(f\) and the Haar law of \(u\).
For every \(\delta>0\) there is a projection \(P\in\mathcal N(M)\) with \(\tau(1-P)<\delta\) such that \(P V\) satisfies (1).
Indeed take a high cutoff on \(|(D^{-1})^*|\) so \(P D^{-1}\) is bounded.
Then \(P Y R=P D^{-1}(D Y)R\), and \(P Y_0 R\) is bounded.

### Two estimates for a geometric sum

Fix such a \(P\) with \(2\delta\|f\|^2<\|f\|_2^2/2\), using operator norm without subscript.
For \(n\ge1\) set
\[
           P_n=P\wedge s^n P s^{-n},\qquad
           Z_n=P_n(1-u^n)V=P_n\sum_{j=0}^{n-1}u^j f .
\]
Then \(P_n\in\mathcal N(M)\) has complementary trace less than \(2\delta\).
The summands lie on distinct cosets \(M s^j\), also after multiplication by \(P_n\).
Consequently
\[
 \begin{split}
       \|Z_n\|&\le n\|f\|,\\
       \|Z_n\|_2^2
          &=\sum_{j=0}^{n-1}\|P_n u^j f\|_2^2
            \ge n(\|f\|_2^2-2\delta\|f\|^2)> n\|f\|_2^2/2 .          \tag{6}
 \end{split}
\]

On the other hand \(Z_n=P_n P V-P_n u^n P V\).
Cut \(P V\) at height \(t\ge1\).
The lower part has squared Hilbert norm at most
\[
               2\int_0^t x\,d_{PV}(x)\,dx=O(t)
\]
by the \(O(1/x)\) estimate at infinity.
Writing \(Z_n\) as the difference of the two lower contributions and the difference of the two upper ones, the former has squared Hilbert norm \(O(t)\).
The latter has rank at most \(2d_{PV}(t)\) and norm at most \(n\|f\|+2t\) by subtraction from the bounded operator \(Z_n\).
Thus with constants independent of \(n,t\),
\[
                  \|Z_n\|_2^2=O\big(t+(n+t)^2d_{PV}(t)\big).         \tag{7}
\]
Choose \(t\to\infty\) with \(t\,d_{PV}(t)\to0\) and take
\[
               n=\left\lceil t\,(t\,d_{PV}(t)+1/t)^{-1/2}\right\rceil .
\]
Then \(t/n\to0\) and \(n\,d_{PV}(t)\to0\).
This contradicts (6).

### Several cyclic differences

For a fixed Laurent polynomial \(q\), \(q(s)Y\) satisfies the second condition of (3) with a possibly different left multiplier.
Indeed
\[
                   q(s)Y=\sum_j q_j(s^j D^{-1}s^{-j})s^j D Y .
\]
Simultaneously make the finitely many operators \(s^j D^{-1}s^{-j}\) over \(M\) bounded by a common left multiplier as after (4).
The tail estimate for finite sums of multiples of one operator applies.
Take \(q(s)=p(s)/(1-\alpha_1 s)\).
The result for one difference gives \(q(s)Y\) from \(X\) by the prescribed finite operations.
Use induction on the remaining factors with the original \(D Y\) to obtain (4).
All coefficient operations in (5) use only the indicated phases, their inverses and integers.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:13 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual coset tails and finite recovery in a cyclic extension from a left multiplier with small tails. |
| argument | [Argument](#argument) | Polar normalization, reduction to a single residue, orthogonal translates and a cutoff contradiction, followed by iteration. |
| dependency | [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated calculus, subgroup copies, regular trace and Haar law. |
| dependency | [C2348](Yin_C_A2348_v1.md#columns-with-coefficients-on-a-quotient) | Norm and rank splitting for spectral counts, restated here. |

### Decision reviewed-cyclic-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:15 |
| status | proved |
| reason | R2328 checked the coset estimate, the shared cutoff for the two translates and the iteration over phases. Orthogonality forces linear growth of the squared Hilbert norm unless the residue vanishes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual coset tails and finite recovery in a cyclic extension from a left multiplier with small tails. |
| argument | [Argument](#argument) | Polar normalization, reduction to a single residue, orthogonal translates and a cutoff contradiction, followed by iteration. |
| dependency | [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated calculus, subgroup copies, regular trace and Haar law. |
| dependency | [C2348](Yin_C_A2348_v1.md#columns-with-coefficients-on-a-quotient) | Norm and rank splitting for spectral counts, restated here. |
| review | [R2328](../audits/reviews/Yin_R_A2328_v1.md#finding) | Whole statement and argument, including the two stated inputs and control of the phase coefficients. |
