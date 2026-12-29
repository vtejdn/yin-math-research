---
author: Yin
---
# A common quadratic action with an adjoint choice for affine semicircular capacity

For [E0004, criterion 1(b)](../tasks/Yin_T_E0004_v1.md#completion-criteria) on [S6](../strategies/Yin_S_E0006.md#route) I consider the entire [common-parent question](../tasks/Yin_T_F0018_v2.md#contract).
The choice between a response and its adjoint can be made before the two matrix variables are optimized or after they are optimized.
The resulting values can differ at a fixed positive matrix.
The global optimization removes that difference.

## Statement

### A single action

Use arbitrary finite selfadjoint complex matrices \(a,a_j\) of size \(m\), including the case of no noise matrices.
Write \(\eta(x)=\sum_j a_j x a_j\), \(C_c(x)=cxc\), \(H_b=I+\eta(b)\), and let \(\operatorname{Tr}\) be the ordinary matrix trace.
The positive trial domain consists of pairs
\[
           b,c>0,\qquad cbc=H_b.                                      \tag{1}
\]
Either \(b>0\) arbitrary or \(c>0\) with \(C_c-\eta\succ0\) on Hilbert–Schmidt space parametrizes this entire domain, uniquely.
Write \(b_c=(C_c-\eta)^{-1}(I)\) and denote the other coordinate map by \(c_b\).

On a pair in (1), put
\[
 P=c^{1/2}bc^{1/2},\qquad A_j=c^{-1/2}a_jc^{-1/2},\qquad
 d=c^{-1/2}ac^{-1/2},\qquad \Psi(X)=\sum_j A_j X A_j.
\]
Use the real Hilbert–Schmidt inner product \((X,Y)=\operatorname{Re}\operatorname{Tr}(X^*Y)\), norm \(\|\cdot\|_2\), and
\[
     [X,Y]=(X,Y+\Psi(Y)),\qquad Q(X)=[X,X].
\]
The bracket is a real inner product, even when \(\eta\) has a negative eigenvalue as a Hilbert–Schmidt operator.

**Definition of the parent action.**
The two response variables \(X,Y\) range independently over **all** complex \(m\)-by-\(m\) matrices.
Put \(h=\operatorname{Re} X,\ k=\operatorname{Im} X\), the two Hermitian parts, and \(D(X)=\operatorname{Im}(P^{1/2}XP^{-1/2})\).
Use the two possible adjoint choices \(X_+=X,\ X_-=X^*\).
For \(\varepsilon\ge0\), the parent is
\[
 \begin{split}
 \mathcal A_\varepsilon(b,c,X,Y,\sigma)
  ={}&2\log\det c-m+\varepsilon^2\operatorname{Tr}b+2(d,h)\\
     &-2Q(h)-2\|D(X)\|_2^2-Q(Y)+2[Y,X_\sigma],
                \qquad \sigma\in\{+,-\}.                             \tag{2}
 \end{split}
\]
Thus only the **cross term** changes with the choice.
There is one constraint on the positive scales, a single quadratic metric for the coupling, and a squared imaginary part after changing coordinates.
There is no inverse of a response operator, determinant of a semicircular element or already optimized energy in the definition.

### Two orders and the global assertion

Set \(T_b(Z)=H_b Z b^{-1}+\eta(Z^*)\) on the real space of complex matrices.
The following exact eliminations hold on every fiber of (1):
\[
 \begin{split}
 \min_\sigma\max_{X,Y}\mathcal A_\varepsilon
    &=\log\det H_b-\log\det b-m
        +\operatorname{Re}\operatorname{Tr}\big(a T_b^{-1}(a)\big)
        +\varepsilon^2\operatorname{Tr}b
      =:V_\varepsilon(b),\\
 \max_{X,Y}\min_\sigma\mathcal A_\varepsilon
    &=2\log\det c-m+\operatorname{Tr}\big(a(C_c+\eta)^{-1}(a)\big)
        +\varepsilon^2\operatorname{Tr}b_c
      =:W_\varepsilon(c).                                            \tag{3}
 \end{split}
\]
The second order gives the same answer if the minimizer instead chooses a probability on the two signs before maximization and the payoff is its expectation.

For \(p\in[-1,1]\) let \(J_p\) be the maximum of the expected action when the mean sign is \(p\) (identify the signs with \(1,-1\)).
It depends only on \(|p|\).
It is strictly increasing in \(|p|\) unless \(P\) commutes with \(h_0=(I+\Psi)^{-1}d\), in which case it is constant.
Thus the two orders give an entire interval of intermediate values by varying the mean sign.
For \(\varepsilon>0\) all these values have a **common global minimum** on (1), and every minimizer of \(W_\varepsilon\) minimizes every \(J_p\).
For \(\varepsilon=0\) all the infima still agree, including a possible value of \(-\infty\).
Neither global assertion presupposes equality of the two known determinant formulas.

For the application write \(S=a+\sum_j a_j\otimes s_j\) for standard free semicirculars in a finite von Neumann algebra with a faithful tracial state.
Constant terms are tensored with the identity.
Use \(\varphi=\operatorname{tr}_m\otimes\tau\), with \(\operatorname{tr}_m=\operatorname{Tr}/m\).
For \(s>0\), denote by \(F(s)\) the common minimum divided by \(m\), at \(\varepsilon=\sqrt{s}\).
Then
\[
 F(s)=\varphi\log(S^2+sI),\qquad
 F'(s)=\operatorname{tr}_m b=\varphi((S^2+sI)^{-1}),                 \tag{4}
\]
where \(b\) is the scale from any minimizing pair for \(W_{\sqrt{s}}\).
In particular, if for some \(\gamma>0\)
\[
 \operatorname{tr}_m(x\eta(x))\ge\gamma(\operatorname{tr}_m x)^2
                    \quad (x\ge0),                                   \tag{5}
\]
then \(s F'(s)\le\sqrt{s/\gamma}\).
The comparison and eliminations in (1)–(3) require no such condition.

### Prior results and proof inputs

This is a mixed deduction.
The [fixed Yin26 comparison](../audits/literature/Kar26/Yin_U001.md#yin26-comparison) records the positive coordinates, signed objective, Hilbert–Schmidt objective and pointwise order, with the normalization of the regularization.
See also the earlier [signed action](Yin_C_F0126_v1.md#the-signed-schur-action-and-its-extremum-order), [positive coordinates](Yin_C_F0164_v1.md#statement) and [strict example](Yin_C_F0182_v1.md#strict-example-and-coincidence-cases).
The positive coordinate argument, Hermitian and skew-Hermitian comparison, and the Sylvester trial are treated as established ingredients.
In particular I checked [Kar26 v2, Lemma 8.4, Appendix C, pp. 55–57](../literature/pdf/Kar26--arxiv-v2.pdf#page=55) for the normalized quadratic form, the positivity estimate and the equation for the skew-Hermitian part.
The [regularized first variation](../audits/literature/Kar26/Yin_U001.md#kar26-u001) is the one in Kar26 v1, Sections 6–7.
The prior [attempt at one parent](../drafts/Yin_D_F0001.md#11-the-unresolved-common-elimination-step) identifies the extremum-order issue.
I give the finite-dimensional deductions below to specify both orders of (2) and the equality condition needed for their simultaneous minimization.
Only the identification in (4) invokes a determinant theorem, namely [Kar26 v1, Theorem 7.5](https://arxiv.org/html/2610.15180v1#S7.Thmtheo5) at its [checked scope](../audits/literature/Kar26/Yin_U001.md#kar26-u001).

## Argument

### Domains and coercive quadratics

For \(b>0\) the unique positive solution of (1) is
\[
           c_b=b^{-1/2}(b^{1/2}H_b b^{1/2})^{1/2}b^{-1/2}.
\]
It satisfies \(P-\Psi(P)=c^{-1}>0\).
The completely positive map \(X\mapsto P^{-1/2}\Psi(P^{1/2}XP^{1/2})P^{-1/2}\) sends \(I\) strictly below \(I\).
It therefore contracts the norm on Hermitian matrices by a factor strictly below one, by applying it to \(-I\le X\le I\).
By similarity and Hilbert–Schmidt selfadjointness all eigenvalues of \(\Psi\) have absolute value below one.
Here each eigenvalue has a Hermitian eigenvector by taking real or imaginary parts.
This implies \(C_c-\eta\succ0\) by congruence and proves positivity of the bracket.

Conversely, from \(C_c-\eta\succ0\) we get \(I-\Psi\succ0\).
For Hermitian \(H\), diagonalization gives
\[
        |(H,\Psi H)|\le (|H|,\Psi |H|)
\]
by replacing \(\lambda_i\lambda_l\) by \(|\lambda_i\lambda_l|\) against the nonnegative weights \(\sum_j |(A_j)_{il}|^2\).
Thus the absolute spectral radius is below one here too.
The Neumann series \(P=(I-\Psi)^{-1}c^{-1}>0\) gives \(b=c^{-1/2}P c^{-1/2}\), proving both the converse and the stated inverse coordinate map.

With \(X=c^{1/2}Z c^{1/2}\), write
\[
     (Z,T_b Z)=(X,MX),\qquad MX=PXP^{-1}+\Psi(X^*).
\]
The identity follows from \(cbc=H_b\) and cyclicity.
The operator \(M\) is real selfadjoint, and
\[
 (X,MX)\ \ge\ \operatorname{Tr}(X^*(P-\Psi(P))X P^{-1})>0
                    \quad(X\ne0).
\]
Indeed the second term is the sum of \(\operatorname{Re}\operatorname{Tr}(D_j^2)\) for \(D_j=P^{-1/2} X^* A_j P^{1/2}\).
Each is at least \(-\operatorname{Tr}(D_j^*D_j)\) by Cauchy–Schwarz.
Their squared norms sum to \(\operatorname{Tr}(X^*\Psi(P)X P^{-1})\).
Consequently both real-linear inverse problems in the signed calculation are nonsingular.

### Elimination without an exchange on a fiber

The basic identity is
\[
           (X,MX)= Q(h)-Q(k)+2\|D(X)\|_2^2 .                         \tag{6}
\]
Indeed \(\|B\|_2^2-\operatorname{Re}\operatorname{Tr}B^2=2\|\operatorname{Im}B\|_2^2\).
Use \(B=P^{1/2}XP^{-1/2}\), so \(\operatorname{Tr}B^2=\operatorname{Tr}X^2\).
The remaining real trace with \(\Psi\) is \((h,\Psi h)-(k,\Psi k)\).

At fixed mean sign \(p\), maximization in \(Y\) gives \(Y=h+ipk\) by completing the square.
Its contribution is \(Q(h)+p^2Q(k)\), since the real Hermitian and skew-Hermitian spaces are orthogonal for the bracket.
Apart from the constant line \(2\log\det c-m+\varepsilon^2\operatorname{Tr}b\), the maximum is therefore
\[
 \max_X\{2(d,h)-Q(h)-2\|D(X)\|_2^2+p^2Q(k)\}
       =\max_X\{2(d,h)-(X,MX)-(1-p^2)Q(k)\}.                         \tag{7}
\]
This is a strictly concave coercive maximization for every \(p\).
For \(p=\pm1\), \((d,h)=(a,Z)\) and the maximum is \((a,T_b^{-1}a)\).
The determinant identity from (1) gives the first line of (3).

For the other order, for each fixed \(X\) the minimum over the two signs is at most the arithmetic mean of the two payoffs.
At the maximizer of that mean in \(Y\), namely \(Y=h\), the two payoffs coincide.
This proves the exact reduction to \(p=0\) in (7).
It also proves the randomized assertion since that mean gives the least possible maximum in (7).

For every prescribed Hermitian \(h\) there is exactly one Hermitian \(k\) with \(D(h+ik)=0\).
Indeed \(PX=X^*P\) is equivalent to
\[
                         Pk+kP=i(Ph-hP).
\]
In a basis diagonalizing \(P\), divide by the strictly positive sums of pairs of eigenvalues.
This solves the whole inner problem in \(k\) at \(p=0\).
It does not impose that \(X\) be Hermitian.
The remaining maximum of \(2(d,h)-Q(h)\) occurs at \(h_0=(I+\Psi)^{-1}d\).
Since \(c^{-1/2}h_0 c^{-1/2}=(C_c+\eta)^{-1}a\), its value gives the second line of (3).

The unique \(k_0\) at \(p=0\) is nonzero exactly when \(P h_0\ne h_0P\).
In that case using the same pair in (7) gains \(p^2 Q(k_0)>0\) at every \(p\ne0\).
No maximizer there can have \(k=0\), so using it at a still larger \(|p|\) gives strict increase again.
If \(P h_0=h_0P\), \(X=h_0\) solves \(MX=d\) and makes \(Q(k)=0\), giving the same maximum throughout.
Continuity in \(p\) follows by inversion of the positive definite quadratic matrix in (7).
For instance, take no noise, \(a\) the two-by-two exchange matrix and \(b=\operatorname{diag}(1,4)\).
Then \(c=\operatorname{diag}(1,1/2)\) and the two response terms are \(5\) and \(4\), respectively.
This precludes pointwise interchange even at positive regularization.

### Global order and the limit at zero

For \(\varepsilon>0\), \(W_\varepsilon(c_b)\) is bounded below by
\[
             -\log\det b-m+\varepsilon^2\operatorname{Tr}b
\]
since \(H_b\ge I\) and the inverse quadratic energy is nonnegative.
The scalar function \(-\log x+\varepsilon^2 x\) tends to \(+\infty\) at both ends.
Thus a minimizing sequence stays in a compact subset of the positive cone in \(b\), and a minimizer exists by continuity.
Its \(c\) coordinate is in the open strict domain.

Set \(u=(C_c+\eta)^{-1}a\) and \(v=\varepsilon b_c\) at such a minimizer.
Differentiate the terms in \(W_\varepsilon\) as inverse quadratic forms in \(c\).
For a Hermitian increment \(D\) the derivatives of the two response terms are
\(-2\operatorname{Tr}(u c u D)\) and \(-2\operatorname{Tr}(v c v D)\) since \(C'_c[D](x)=Dxc+cxD\).
The resulting equation and its congruence by \(c^{1/2}\) are
\[
       c^{-1}=u c u+v c v,\qquad
                  I=h_0^2+\varepsilon^2 P^2 .                        \tag{8}
\]
It follows from positivity that \(\varepsilon P=(I-h_0^2)^{1/2}\) commutes with \(h_0\).
Thus the order gap vanishes at **every** minimizing pair of the smaller objective.
Since all \(J_p\) dominate that smaller objective everywhere, this proves the claimed simultaneous global minimum.
It justifies the orders only after taking the outer infimum.
No known value of that infimum has been used.

At zero regularization the domain is unchanged and each payoff differs from its regularized version by the same \(\varepsilon^2\operatorname{Tr}b\) on a pair.
For each order the infimum decreases to the unregularized infimum, by the lower bound from monotonicity and the upper bound obtained by testing any fixed pair before taking its infimum.
This works for \(-\infty\) and proves equality without asserting attainment or commutation of arbitrary unregularized minimizers.

### Recovering the value and the response at a given scale

Only now use Kar26 v1, Theorem 7.5 with shift zero, mean \(a\), covariance \(\eta\) and positive imaginary parameter \(\sqrt{s}\).
With its normalized trace the strict-domain objective there satisfies
\(W_{\sqrt{s}}(c)/m=2 F_{0,\sqrt{s}}(c)-1\).
The theorem gives the minimum of the right side as \(2\log\Delta(S-i\sqrt{s}I)\), which is precisely (4) by selfadjointness.
The strict domain suffices by the positive-parameter optimizer in that theorem.
The same identification tends to \(\varphi\log S^2\) by decreasing spectral calculus, counting zeros with logarithm \(-\infty\).

For any minimizing \(b\) at \(s\), use the same pair at \(s'>0\).
Then \(F(s')\le F(s)+(s'-s)\operatorname{tr}_m b\).
The spectral expression has derivative \(\varphi((S^2+sI)^{-1})\) by the uniform resolvent bound on a neighborhood of \(s\).
Taking the two one-sided quotients proves the derivative identity without a uniqueness assumption.
Finally (8) gives \(s\operatorname{tr}_m P^2\le1\).
Cyclicity and (1) give
\(\operatorname{tr}_m P^2=\operatorname{tr}_m(b H_b)\ge\gamma(\operatorname{tr}_m b)^2\) under (5).
This proves the last estimate.
Condition (5) holds, for example, if one coefficient \(a_j\) is bounded below by \(\sqrt\gamma I\).
Indeed every summand is the trace of the square of \(x^{1/2}a_jx^{1/2}\), and for that coefficient the normalized trace of the square dominates the square of the normalized trace, at least \(\gamma(\operatorname{tr}_m x)^2\).

## Current assessment

[Selected decision](#decision-reviewed-adjoint-choice)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:39 |
| status | open |
| reason | Independent inspection of the full-domain common parent and the capacity response is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One quadratic action, its two exact orders, the global proof, limiting values and derivative control. |
| argument | [Argument](#argument) | Domain, the adjoint choice, partial optimizations, strict gap, coercivity and normalization. |
| dependency | [Kar26 U001](../audits/literature/Kar26/Yin_U001.md#kar26-u001) | Theorem 7.5 in v1 identifies the regularized minimum in (4) in the selfadjoint setting, after the two global reductions have been proved. |

### Decision reviewed-adjoint-choice

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:46 |
| status | proved |
| reason | Both partial optimizations and the common global minimum hold without using either optimized expression to define the parent. R8 checked the full selfadjoint domain, limiting infima and the positive-scale derivative. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One quadratic action, its two exact orders, the global proof, limiting values and derivative control. |
| argument | [Argument](#argument) | Domain, the adjoint choice, partial optimizations, strict gap, coercivity and normalization. |
| dependency | [Kar26 U001](../audits/literature/Kar26/Yin_U001.md#kar26-u001) | Theorem 7.5 in v1 identifies the regularized minimum in (4) in the selfadjoint setting, after the two global reductions have been proved. |
| review | [R8](../audits/reviews/Yin_R_E0008_v1.md#finding) | Independent review of the statement, argument, actual dependencies and scope for the original Task. |
