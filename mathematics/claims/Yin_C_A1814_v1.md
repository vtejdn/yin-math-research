---
author: Yin
---

# Comparing a free Haar pencil with a circular pencil at every positive scale

For a homogeneous pencil with arbitrary bounded operator coefficients, replacing free Haar unitaries by free circular variables decreases the regularized determinant.
One may even enlarge each circular coefficient by a different factor at a cost proportional to its rank.
In the reverse direction a single bound works for every orthonormal list in a separate tracial algebra.

I obtained the comparison on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [the interpolation in C1808](Yin_C_A1808_v1.md#statement) with [the circular variational principle of C874 v2](Yin_C_A0874_v2.md#singular-law-and-saddle-point).
Only imaginary block diagonal shifts occur in the interpolation here.
This permits a comparison of the two singular laws of a single letter.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, and \(a_1,\ldots,a_d\in M\), \(d\ge1\).
Use the product state, still denoted by \(\tau\), when adding a separate tracial tensor factor.
In that factor take free Haar unitaries \(u_i\), or standard free circular elements \(c_i\) with \(\tau(c_i^*c_i)=1\).
Use also any bounded orthonormal list \(v_i\) there, requiring just \(\tau(v_i^*v_j)=\delta_{ij}\).
Set
\[
  H(a)=\sum_i a_i\otimes u_i,\qquad
  C(a)=\sum_i a_i\otimes c_i,\qquad
  T(a)=\sum_i a_i\otimes v_i .
\]
There is no joint law requirement between lists.
For \(t>0\) put
\[
      L_t(X)=\tau\log(I+tX^*X),\qquad
      m_t(X)=\tau\left(\frac{tX^*X}{I+tX^*X}\right),
      \qquad r(X)=\tau\mathbf1_{(0,\infty)}(|X|).
\]

For arbitrary \(0\le p_i<1\) write \(b_i=a_i/\sqrt{1-p_i}\).
Then
\[
  \begin{split}
   L_t(H(a))&\ge L_t(C(b))+\sum_i r(a_i)\big(p_i+\log(1-p_i)\big),       \tag{1}\\
   L_t(T(a))&\le L_t(C(a))+m_t(T(a)).                                   \tag{2}
  \end{split}
\]
In particular
\[
             0\le L_t(H(a))-L_t(C(a))\le m_t(H(a))\le r(H(a)).
\]
The two free pencils have equal rank and dominate the rank of every \(T(a)\).
An identity term may replace the first Haar unitary in the singular law of \(H(a)\).
Indeed left multiplication by \(u_1^*\) gives the identity and the remaining \(u_1^*u_i\) are again free Haar by a change of free basis.

## Argument

### A single letter

For \(x\ge0\) let
\[
    \psi(x)=\tau\log(1+x c_1^*c_1),\qquad h(x)=\log(1+x).
\]
Write \(y\in[0,1)\) for the unique solution of \(x=y/(1-y)^2\).
By [C874 v2 (1)–(2)](Yin_C_A0874_v2.md#singular-law-and-saddle-point) for the single coefficient \(1\), both minimizing variables are \(1-y\), so
\[
              \psi(x)=-2\log(1-y)-y,\qquad x\psi'(x)=y .
\]
Thus
\[
       h(x)-\psi(x)=\log(1-y+y^2)+y\le y\le \frac{x}{1+x}.
                                                                    \tag{3}
\]
For \(0\le p<1\),
\[
       h(x)-\psi(x/(1-p))\ge p+\log(1-p) .                            \tag{4}
\]
Indeed put \(q=x/(1+x)\).
The derivative in \(\log x\) for \(x>0\) is \(q-y(x/(1-p))\), of the sign of \(q-p\) since \(q/(1-q)^2=x/(1-q)\).
The minimum occurs at \(x=p/(1-p)\), also for \(p=0\) by continuity.
At zero the left side is always zero, so we need pay the negative right side only on the support of a positive operator substituted for \(x\).

### The shifts in a single replacement

Work over \(B=M_2(M)\) with the sum of the two diagonal traces, and let
\[
           K(X)=\begin{pmatrix}0&X\\ X^*&0\end{pmatrix}.
\]
The real part of the summed traced logarithm at \(iI-K(\sqrt t X)\) is \(L_t(X)\) by the two diagonal blocks of the square of \(K\).
In (1) replace one letter at a time, keeping the others, each Haar or circular, freely independent in the second factor.
These laws may be taken together in a free product.
In the notation of C1808 the two alternatives and the common other term are
\[
 A_1=K(\sqrt t\,a_i\otimes u_i),\quad
 A_0=K(\sqrt t\,b_i\otimes c_i),\quad
 Y=K\left(\sqrt t\sum_{j\ne i} a'_j\otimes z_j\right)
\]
where \(a'_j,z_j\) are the chosen coefficient and letter.
The sum may be zero.
Each alternative is free from \(Y\) over \(B\) for the expectation obtained by tracing the second factor.
Indeed on polynomials one expands centered blocks into sums with centered second factors, and the alternating expectations vanish by scalar freeness.
The bounded von Neumann algebra version follows by separate normality.

At \(Z=iI\) all the shifts \(W\) in [C1808 (1)](Yin_C_A1808_v1.md#statement) have the form \(i\,{\rm diag}(D,F)\) with \(D,F\) positive boundedly invertible in \(M\).
In fact the two laws and the other term are invariant individually under negation, since the free letters can be negated simultaneously.
Conjugation by \({\rm diag}(1,-1)\) negates each off-diagonal variable.
At an imaginary block diagonal argument \(W\), the expectation of the resolvent therefore commutes with this symmetry, and its adjoint is its negative by negation invariance.
This remains true for the mixed expectation in C1808.
Consequently the pair update there preserves the stated form.
Start the contraction iteration at \(iI,iI\), using the lower imaginary bound of C1808, and pass to the limit.

For each such shift the difference of real parts of the traced logarithms for \(A_1,A_0\) is
\[
           \tau\left[h(S)-\psi(S/(1-p_i))\right],\qquad
              S=t F^{-1/2} a_i^* D^{-1} a_i F^{-1/2} .                \tag{5}
\]
Indeed congruence by the inverse square root of the imaginary part gives the same real additive correction on both sides by [C1808](Yin_C_A1808_v1.md#the-same-real-shifts-for-the-two-components).
Then use the formula at \(iI\) and trace first in the second factor.
The support of \(S\) has trace \(r(a_i)\) because both changes are invertible.
Applying (4) on that support and averaging in C1808 proves the contribution in (1).
Adding all replacements proves (1).

### Allowing arbitrary orthonormal letters

Use [C874 v2 (1)](Yin_C_A0874_v2.md#singular-law-and-saddle-point), with equal weights and coefficients multiplied by \(\sqrt d\), to write
\[
  L_t(C(a))=\min_{U,V>0}
     \left(\tau(U+V-2I-\log U-\log V)+t\sum_i\tau(U a_i V a_i^*)\right).
\]
Here and below the trials are positive boundedly invertible.
For \(U,V\in M\) the sum is exactly \(\tau(U T(a) V T(a)^*)\) by orthonormality.
Allowing both trials in the full algebra of \(T(a)\), including the second tensor factor, can only decrease the minimum.
The new minimum is \(\tau\psi(tT(a)^*T(a))\) by the same principle with the single coefficient \(T(a)\) and a fresh circular letter.
This proves (2) by (3).

Setting all \(p_i=0\) gives the lower comparison and taking \(v_i=u_i\) gives the upper one for the Haar list.
Finally \(L_t(X)/\log t\to r(X)\) as \(t\to\infty\) by bounded convergence for bounded \(X\).
The errors in (1) with zero parameters and (2) are bounded, proving the rank assertions.

## Current assessment

[Selected decision](#decision-reviewed-haar-circular)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:45 |
| status | open |
| reason | Both inequalities and their rank consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank weighted comparison of regularized logarithms for the Haar and circular pencils and an upper bound for every orthonormal list. |
| argument | [Argument](#argument) | Use imaginary block diagonal subordination shifts for the lower bound and enlarge the domain of the two circular trials for the upper bound. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation (1), the contraction and congruence at the shifts. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Two-form minimization (1) and the scalar case of (2). |

### Decision reviewed-haar-circular

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:48 |
| status | proved |
| reason | I accept the proof. Sign symmetry keeps the relevant shifts imaginary and block diagonal, so the scalar comparison charges only the support trace. Enlarging the circular trials gives the upper estimate for orthonormal letters. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank weighted comparison of regularized logarithms for the Haar and circular pencils and an upper bound for every orthonormal list. |
| argument | [Argument](#argument) | Use imaginary block diagonal subordination shifts for the lower bound and enlarge the domain of the two circular trials for the upper bound. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation (1), the contraction and congruence at the shifts. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Two-form minimization (1) and the scalar case of (2). |
| review | [R1777](../audits/reviews/Yin_R_A1777_v1.md#finding) | Independent inspection of the full comparison, rank consequences, identity substitution and cited interfaces. |
