---
author: Yin
---

# Comparing a logarithmic loss with the cost of moving its spectral projections

On [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) a change by an automorphism can preserve the entire singular law and still change the small spectral spaces.
We estimate the logarithmic loss by the costs of these changes, under a norm bound on the action on group labels.
All comparisons first use finite cutoffs.
The test works for general group von Neumann algebra inputs and also with a kernel.

## Statement

### Cutoff estimates

Let \(G\) be a discrete group with left regular representation, group trace summed on matrix diagonals \(\mathrm t\), and subgroup expectation \(E_H\) given by Fourier restriction.
Take \(H\le K\le G\) and a positive contraction \(P\in M_k(\mathcal N(K))\), \(k\ge1\), satisfying
\[
                        E_H P\ge\delta I,\qquad 0<\delta\le1.
\]
Use any finite probability distribution \(\mu\) on group automorphisms \(a\) preserving \(H\) onto itself.
They need not preserve \(K\).
Let \(M\) be the average of the permutations of \(\ell^2(G)\) sending \(\delta_g\) to \(\delta_{a(g)}\).
For \(n\ge1\) let \(\rho_n\) be the norm of the **compression of \(M^n\)** to \(\ell^2(K\setminus H)\), taken as zero on the zero space.

Take \(0<r\le1\), and suppose for some integer \(n\ge1\)
\[
                 \kappa=\delta/2-r^{-n/2}\rho_n>0.                    \tag{1}
\]
For \(T>0\), put
\[
 \begin{split}
       p_t&=\mathbf1_{[0,e^{-t}]}(P),\qquad
       L_T(P)=\int_0^T\mathrm t p_t\,dt,\\
       d_T(a)&=\mathrm t\log(P^r+aP+e^{-rT}I)
                             -\mathrm t\log(P^r+e^{-rT}I),\qquad
       d_T=\sum_a\mu(a)d_T(a).
 \end{split}
\]
Here \(aP\) denotes entrywise application of the automorphism.
Then
\[
 \begin{split}
      0&\le d_T\le k\log3+rL_T(P),\\
      \kappa L_T(P)
       &\le k r^{-n}\log(2/\delta)
                   + n\left(\sum_{j=1}^n r^{-j}\right)(2d_T+6k).
                                                                         \tag{2}
 \end{split}
\]
In particular a uniform bound on the added costs is equivalent to one on the loss when the parameters in (2) are controlled.
On the left the kernel, if present, costs \(T\) times its trace.
A sufficient condition for some \(n\) in (1) is that the restriction of \(M\) to \(\ell^2(G\setminus H)\) have spectral radius strictly below \(\sqrt r\), or directly that \(\liminf_n\rho_n^{1/n}<\sqrt r\).

### The infinite cutoff

For injective \(P\) use the positive logarithm \(J(Z)=\mathrm t\log^+|Z|\) of [C2770](Yin_C_A2770_v1.md#rows-relative-to-a-positive-matrix) and closed affiliated products.
With
\[
                        Z_a=(aP)^{1/2}P^{-r/2},
\]
one has
\[
           2J(Z_a)\le\lim_{T\to\infty}d_T(a)
                    =\mathrm t\log(I+Z_a^* Z_a)\le 2J(Z_a)+k\log2 .   \tag{3}
\]
Under (1), \(-\mathrm t\log P<\infty\) if and only if all these \(J(Z_a)\) are finite on the support of \(\mu\).
Without (1) a bounded \(J(Z_a)\) still controls the corresponding directed change in projections by (6) below.

For every square \(A\in M_k(\mathbb ZG)\) and integer \(c\ge\max(1,\|A\|_{\ell^1})\) bounding the total absolute coefficient sum, take
\[
             P=A^*A/c^2+\pi_{\ker A},\qquad H=\{e\},
             \qquad K=\langle\operatorname{supp} A\rangle .
\]
Then \(\delta=c^{-2k}\) suffices and
\[
           -\mathrm t\log P=2(\operatorname{rk}(A)\log c-\mathcal P_G(A)).
                                                                         \tag{4}
\]
The right hand side uses the logarithm on strictly positive singular values in summed trace.
This applies to singular matrices including \(A=0\).
The criterion thus compares both types of bound with the costs of moving the same matrix, allowing groups and automorphisms to vary and fixing \(k,c\) in the uniform test.

### A consequence even without a norm bound

Suppose \(P\) is injective with \(-\mathrm t\log P=\infty\).
Let \(\mathcal A\) be the group of automorphisms \(a\) with \(J((aP)^{1/2}P^{-1/2})<\infty\), taking \(r=1\).
It is indeed a subgroup.
For each finite subset of \(\mathcal A\), there are \(t_i\to\infty\) with
\[
                 \|a p_{t_i}-p_{t_i}\|_2^2=o(\mathrm t p_{t_i})        \tag{5}
\]
simultaneously for all its members.
Here \(\|V\|_2=(\mathrm t(V^*V))^{1/2}\).
The probability measures on \(G\) with weights \(\|[p_{t_i}]_g\|_{\rm HS}^2/\mathrm t p_{t_i}\) have maximum atom tending to zero and are asymptotically invariant in \(\ell^1\) under those maps.
They give asymptotically full mass to the complement of any fixed finite set.
In particular, for inner automorphisms from group elements \(g\) with
\(J(P^{1/2}g P^{-1/2})<\infty\), where \(g\) acts diagonally, this conclusion uses the actual conjugation action on group labels.

## Argument

### One directed change

For any positive contraction \(A\), write \(p_s(A)=\mathbf1_{[0,e^{-s}]}(A)\), and also use this projection for arbitrary positive bounded inputs.
We first show, with no hypothesis (1),
\[
         \int_0^T\mathrm t(p_t(I-a p_{rt}))\,dt
                              \le r^{-1}(2d_T(a)+6k).                 \tag{6}
\]
Set \(A=P^r,\ B=aP,\ D=A+B\).
For \(S=rT\), \(\epsilon=e^{-S}\) the spectral theorem gives
\[
 \begin{split}
  \int_0^S\mathrm t(p_s(A)-p_s(D))\,ds
      &=\mathrm t\log(D\vee\epsilon I)
           -\mathrm t\log(A\vee\epsilon I)-\mathrm t\log^+ D\\
      &\le d_T(a)+k\log2 .
 \end{split}
\]
Here \(\vee\) is scalar maximum in the functional calculus.
Use \(A\le I\) in the equality, \(D\vee\epsilon I\le D+\epsilon I\) and \(A+\epsilon I\le 2(A\vee\epsilon I)\) for the inequality.

For either \(V=A\) or \(V=B\),
\[
          \int_0^\infty \mathrm t(p_s(D)(I-p_s(V)))\,ds
              \le \int_0^\infty e^s\,\mathrm t(p_s(D)D)\,ds\le k .
\]
Indeed \(I-p_s(V)\le e^s V\le e^s D\), and the last integral on a spectral value \(0<d\le1\) of \(D\) gives \(1-d\), with zero contribution at \(d=0\) or \(d>1\).
For two projections \(p,q\) we have \(\mathrm t(pq)=\|pq\|_2^2\) by cyclicity.
Thus the integral of \(\mathrm t(p_s(A)(I-p_s(D)))\) on \([0,S]\) is at most \(d_T(a)+k\log2+k\) by adding back the reverse overlap to the trace difference.
Use
\[
       \|p(I-q)\|_2\le\|p(I-e)\|_2+\|e(I-q)\|_2
\]
for projections, inserting \(I-e+e\) between the two factors.
Apply this with \(p=p_s(A), e=p_s(D),q=p_s(B)\), square with factor two and use \(s=rt\).
The total constant is \(2\log2+4<6\), proving (6).

### Averaging a word

The function \(d_T(a)\) is nonnegative and increases with \(T\), since it equals
\[
             \mathrm t\log(I+B^{1/2}(A+e^{-rT}I)^{-1}B^{1/2})
\]
by congruence and determinant multiplicativity, using equality of the two nonzero Gram laws.
The original expression is at most \(k\log3+rL_T(P)\) by \(D\le2I\) and scalar comparison in the denominator.
This proves the first part of (2).

Choose independent letters \(a_j\) with law \(\mu\), and set \(w_j=a_1\cdots a_j\) acting by composition and \(w_0=1\).
Use the projection inequality in the preceding paragraph on the sequence
\(w_j p_{r^j t}\), \(0\le j\le n\).
After squaring with factor \(n\), integrate on \([0,T]\).
At the \(j\)-th step remove \(w_{j-1}\) by trace invariance, change variable to \(r^{j-1}t\) and apply (6) at cutoff \(r^{j-1}T\).
The cost there is bounded using \(d_T(a_j)\) by monotonicity.
Thus
\[
    L_T(P)-\int_0^T\mathrm t\big(p_t M^n p_{r^n t}\big)\,dt
           \le n\left(\sum_{j=1}^n r^{-j}\right)(2d_T+6k),            \tag{7}
\]
where \(M^n\) acts on each coefficient array and the expectation over the words has been taken.

The projections have Fourier support in \(K\), and \(M\) preserves the two orthogonal spaces on \(H\) and \(G\setminus H\).
For \(s\ge\log(2/\delta)\), applying \(E_H\) to \(P\le I-(1-e^{-s})p_s\) yields
\[
                    E_H p_s\le\frac{1-\delta}{1-e^{-s}}I
                                     \le(1-\delta/2)I .
\]
This bound is preserved by averaging.
The part of the integral in (7) on \(H\) is therefore at most
\[
                  (1-\delta/2)L_T(P)+kr^{-n}\log(2/\delta),
\]
using \(\mathrm t E_H p_t=\mathrm t p_t\) and the trivial bound on the initial interval.
For the remaining part, only inputs and outputs on \(K\setminus H\) are used.
Its absolute value is bounded by
\[
      \rho_n\int_0^T(\mathrm t p_t)^{1/2}(\mathrm t p_{r^n t})^{1/2}\,dt
                      \le \rho_n r^{-n/2} L_T(P)
\]
by Cauchy–Schwarz on the coefficient arrays and then in \(t\), since \(r^n T\le T\).
Inserting these bounds proves (2).
The spectral radius condition follows by the norm formula for the spectral radius on the invariant complement and the bound of the compression by that norm of the power.

### The two logarithms and the kernel

For injective \(P\) the displayed expression for \(d_T(a)\) passes to (3) by the argument of [C2770 (3)](Yin_C_A2770_v1.md#logarithmic-costs-and-powers).
Only the boundedness of \(B^{1/2}\) and injectivity of \(A\) are used in that limit.
Explicitly the positive term with identity removed increases and converges in measure to \(Z_a Z_a^*\), by inserting \(A(A+e^{-rT}I)^{-1}\) between \(Z_a\) and its adjoint.
Bounded continuous truncations give lower semicontinuity of the trace logarithm with identity added, and the same limiting operator bounds all terms from above.
The scalar comparison with \(2\log^+\) gives (3).
The integral defining \(L_T(P)\) increases to \(-\mathrm t\log P\) by nonnegative integration, which proves the assertions on finiteness.

For (4) the normalization on the orthogonal complement of the kernel and the value one on the kernel give the identity as in [C2762](Yin_C_A2762_v1.md#recovering-the-quadratic-form).
The numerical Gram \(F=[A^*A]_e\) has integer entries and norm at most \(c^2\).
The product of its positive eigenvalues, if any, is the absolute value of a nonzero coefficient of its characteristic polynomial and is at least one.
Thus on its support \(F/c^2\ge c^{-2k} I\).
On its numerical kernel every single-site vector with that value is killed by \(A\), by its quadratic form.
So the identity coefficient of \(\pi_{\ker A}\) is the identity on that numerical kernel, has no cross terms there and is positive on the remaining space.
This gives the claimed \(\delta\) including \(F=0\).

### The changes of finite cost

Take \(r=1\).
The elements \(Z_a\) of (3) satisfy
\[
                     Z_{ab}=a(Z_b) Z_a .
\]
The product rule for integrable positive logarithms in C2770 and preservation of singular laws give closure of \(\mathcal A\) under multiplication.
Moreover \(d_T(a^{-1})=d_T(a)\) by applying \(a\) to both terms and using \(\mathrm t\log(aP+\epsilon I)=\mathrm t\log(P+\epsilon I)\).
This proves closure under inverses by (3), and the identity belongs.

For every \(a\in\mathcal A\), (6) gives
\[
         \int_0^\infty \|p_t-a p_t\|_2^2\,dt
                 =2\int_0^\infty\mathrm t(p_t(I-a p_t))\,dt<\infty .
\]
Sum on the finite list.
Since the integral of \(\mathrm t p_t\) is infinite and finite on bounded intervals, the ratio of this sum of squared norms to \(\mathrm t p_t\) has lower limit zero at infinity.
This gives (5) along times with positive trace.
The normalized Fourier weights sum to one by Parseval.
The \(\ell^1\) difference from a transported measure is bounded by \(2\|p_t-a p_t\|_2/(\mathrm t p_t)^{1/2}\) by Cauchy–Schwarz.
Each Fourier coefficient matrix has Hilbert–Schmidt norm at most \(\mathrm t p_t\), by testing against a single-label coefficient matrix of Hilbert–Schmidt norm one and using its operator norm bound one against the positive projection.
Thus the maximum atom is at most \(\mathrm t p_t\to0\) by injectivity.
For \(a\) given by conjugating by \(g^{-1}\), \(Z_a=g^{-1}P^{1/2}g P^{-1/2}\), proving the last specialization.

## Current assessment

[Selected decision](#decision-reviewed-directed-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:01 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The cutoff bounds (2) under (1), the limits (3), the integral normalization (4) and the near invariance and diffuseness in (5). |
| argument | [Argument](#argument) | A common upper form for (6), integration along rescaled words, average on the two orthogonal label spaces and the subgroup of finite relative costs. |
| dependency | [C2770](Yin_C_A2770_v1.md#decision-reviewed-logarithmic-splitting) | Limit argument in (3) for bounded added rows, with the bounded operator version detailed here, and the sum and product rules for positive logarithms. |
| dependency | [C2762](Yin_C_A2762_v1.md#decision-reviewed-depth-gains) | Kernel correction in the normalization of (4). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Tracial determinant multiplicativity applied to the boundedly invertible regularizations. |

### Decision reviewed-directed-cost

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:05 |
| status | proved |
| reason | The finite cutoff estimate uses the compression after the full power, allowing intermediate labels outside the subgroup. Uniformity requires control of all coefficients in (2), including the reciprocal of the positive margin. The near invariance statement does not require that margin. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The cutoff bounds (2) under (1), the limits (3), the integral normalization (4) and the near invariance and diffuseness in (5). |
| argument | [Argument](#argument) | A common upper form for (6), integration along rescaled words, average on the two orthogonal label spaces and the subgroup of finite relative costs. |
| dependency | [C2770](Yin_C_A2770_v1.md#decision-reviewed-logarithmic-splitting) | Limit argument in (3) for bounded added rows, with the bounded operator version detailed here, and the sum and product rules for positive logarithms. |
| dependency | [C2762](Yin_C_A2762_v1.md#decision-reviewed-depth-gains) | Kernel correction in the normalization of (4). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Tracial determinant multiplicativity applied to the boundedly invertible regularizations. |
| review | [R2763](../audits/reviews/Yin_R_A2763_v1.md#finding) | Isolated independent review of the directed overlaps, word comparison, kernel correction and finite-cost action for the whole statement. |
