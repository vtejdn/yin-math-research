---
author: Yin
---

# Sharp error bounds for the two-summand variational formula applied to many free summands

I obtained this result on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In passing from two to several groups one would like to use the same height estimate on every group and a single metric on their common inputs.
The two-summand formula then gives an error of either sign.
The largest possible excess per input is already approachable by rank-one matrices.
The proof of its upper bound uses a second optimization in the base algebra and the complementary projection of a row of operators.

## Statement

Let \(\mathcal M\) be a von Neumann algebra with a faithful normal finite trace \(\tau\) of mass \(n>0\) and a trace preserving expectation \(E\) onto a unital von Neumann subalgebra \(\mathcal B\).
Use \(>0\) for positive boundedly invertible elements, and \(\ell=\tau\log\) for bounded positive elements, with zero counted at \(-\infty\).
Let \(A_1,\ldots,A_m\) be bounded positive elements of \(\mathcal M\), free over \(\mathcal B\), \(m\ge2\).
Set
\[
 \begin{split}
   T&=\sum_i A_i,\qquad
   M(Z)=\sup_{G>0,\ G\in\mathcal B}
               \{\ell(Z+G)-\tfrac12\ell(I+G^2)\},\\
   M_B(A)&=M(B^{-1/2}A B^{-1/2}),\qquad
   V=\inf_{B>0,\ B\in\mathcal B}\{\ell(B)+\sum_i M_B(A_i)\}.
 \end{split}
\]
Put \(f(x)=x\log x-(1-x)\log(1-x)\) on \([0,1]\), with \(0\log0=0\), and
\[
      \kappa=\max_{0<x\le1}\frac{f(x)}{2x}.
\]
The maximizing point is the unique root of \(2x+\log(1-x)=0\) in \((0,1)\), by differentiation and strict concavity of the left hand side of that equation.
Then
\[
 \boxed{\quad \ell(T)+\tfrac12 mn f(1/m)\ \le\ V\ \le\ \ell(T)+n\kappa .\quad}     \tag{1}
\]
The lower constant is optimal for each \(m\), and the upper constant is optimal uniformly in \(m\) and the algebras.
For \(m=2\) one has \(V=\ell(T)\) by [C1816 (2)](Yin_C_A1816_v1.md#statement).
For any \(m\) the upper bound improves to \(V\le\ell(T)\) if the \(p_i\) in (2) below commute for strictly positive data, or do so after arbitrarily small common positive scalar shifts for general data.
In particular this works for an abelian base.

If a conjugate-linear involutive star automorphism preserves the base, commutes with the expectation, conjugates the trace and fixes the summands, (1) and the improved upper bound still hold with the infimum restricted to invariant \(B\).
The trials in \(M\) can be left unrestricted.

## Argument

We use [bounded multiplicativity and the trace derivative](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
For \(Z\ge0\), \(M(Z)\) is finite, nonnegative, monotone and norm continuous by [C1816](Yin_C_A1816_v1.md#the-inner-optimization).
It suffices to work with \(aI\le A_i\le bI\), \(0<a\le b<\infty\).
Indeed adding \(\delta I\) to each summand and taking the infimum as \(\delta\downarrow0\) recovers both sides, since the two infima commute and the traced logarithm decreases to its extended value.

For strictly positive data use
\[
 \begin{split}
  R&=T^{-1},\qquad C=E(R)^{-1},\qquad H_i=C-E(A_iR)C,\\
  q_i&=C^{-1/2}H_i C^{-1/2},\qquad p_i=I-q_i,\qquad \sum_i p_i=I.       \tag{2}
 \end{split}
\]
By [C2327 (6) and its derivation](Yin_C_A2327_v1.md#common-perturbations-and-the-optimal-constant) with the regularizing scalar tending to zero in norm, the \(H_i\) are positive in \(\mathcal B\) and
\[
  E((A_i+H_i)^{-1})=C^{-1},\qquad
  \sum_i H_i=(m-1)C,\qquad \ell(T)=\sum_i\ell(A_i+H_i)-(m-1)\ell(C).       \tag{3}
\]
Comparison of the inverses gives \(aI\le C-H_i\le bI\), and \(H_i=\sum_{j\ne i}(C-H_j)\).
Thus \(C,H_i,p_i,q_i\) are bounded above and bounded away from zero in terms of \(a,b,m\).

### A common upper bound in the base

For fixed \(A\), \(M_B(A)\) decreases in the operator order on \(B\).
Indeed in [C1816 (1)](Yin_C_A1816_v1.md#statement) take the inverse-form trial \(B^{1/2} K B^{1/2}\).
By polar decomposition, \(M_B(A)\) is the supremum over \(K>0\) in the base of
\[
        \ell(I+A^{1/2}K A^{1/2})
             -\tfrac12\ell(I+(K^{1/2}B K^{1/2})^2).
\]
The second traced logarithm increases along positive directions by the trace derivative.

Put \(b_i=(p_i q_i)^{1/2}\) and \(B_i=C^{1/2}b_i C^{1/2}\).
For \(M_{B_i}(A_i)\) the trial \(G_i=B_i^{-1/2} H_i B_i^{-1/2}\) attains the supremum.
Indeed \(B_i H_i^{-1}B_i=C-H_i\), and (3) gives
\[
 E((B_i^{-1/2}A_i B_i^{-1/2}+G_i)^{-1})=(G_i+G_i^{-1})^{-1}.
\]
This is the unique stationary point, which maximizes by [C1816](Yin_C_A1816_v1.md#the-inner-optimization).
Since \(B_i^{-1/2} C^{1/2} b_i^{1/2}\) is unitary, \(G_i\) is unitarily conjugate to \((q_i p_i^{-1})^{1/2}\).
Consequently
\[
             M_{B_i}(A_i)=\ell(A_i+H_i)-\ell(C)-\tfrac12\ell(q_i).
\]
For any \(D\) in the base with \(D\ge b_i^2\) for every \(i\), choose \(B=C^{1/2}D^{1/2}C^{1/2}\).
Then \(B\ge B_i\) by monotonicity of the square root, which follows by integrating the increasing functions \(x/(t+x)\) against \(dt/(\pi\sqrt t)\) for \(t>0\).
Thus
\[
              V\le\ell(T)+\tfrac12\left(\ell(D)-\sum_i\ell(q_i)\right).   \tag{4}
\]
If all \(p_i\) commute, use \(D=\prod_i q_i\), since \(\prod_{j\ne i}(I-p_j)\ge I-\sum_{j\ne i}p_j=p_i\).

### Choosing the common upper bound without commutation

Fix \(0<\epsilon<1/2\).
On the product of the intervals \(\epsilon I\le W_i\le2I\) in the base maximize
\[
        \ell(D)-\sum_i\tau(W_i)+\epsilon\sum_i\ell(W_i),
                    \qquad D=\sum_i b_i W_i b_i.                         \tag{5}
\]
A unique maximum exists.
The intervals are weak star compact and the traced logarithms are upper semicontinuous there as infima of their continuous affine tangents.
Concavity and strict concavity in the individual regularizing terms follow by differentiating twice, since the second derivative in direction \(H=H^*\) at \(Z>0\) is \(-\tau((Z^{-1/2} H Z^{-1/2})^2)\).
In particular all choices in (4) made here and in the commuting case are invariant for invariant data.

Write \(\theta_i=b_i D^{-1} b_i\), so \(0<\theta_i\le W_i^{-1}\).
The gradient \(\theta_i-I+\epsilon W_i^{-1}\) is strictly negative when compressed to the spectral projection at \(2\) and strictly positive on that at \(\epsilon\).
Varying inward there shows both projections vanish.
On the spectral interval \([\epsilon+\delta,2-\delta]\) arbitrary selfadjoint corner variations in both directions are possible.
Letting \(\delta\downarrow0\) shows the whole gradient vanishes.
In particular \(D\ge b_i^2\) and
\[
     X_i=W_i^{1/2}\theta_i W_i^{1/2}=W_i-\epsilon I,\qquad
     0\le X_i\le I,\qquad \sum_i\tau(X_i)=n.                            \tag{6}
\]

Use the sum trace on matrices over the base and the restricted trace in corners, with subscripts on \(\ell\) when needed.
Write \(J_i\) for the coordinate inclusions, and put
\[
  U=[p_1^{1/2}\ \cdots\ p_m^{1/2}],\qquad Q=I-U^*U,\qquad
  S=\operatorname{diag}(q_i^{1/2}W_i^{1/2}),\qquad
  L=Q(SS^*)^{-1}Q|_Q .
\]
Then \(UU^*=I\), \(D=USS^*U^*\), and by the Schur complement
\[
                 \ell_Q(L)=\ell(D)-\sum_i\ell(q_i)-\sum_i\ell(W_i).      \tag{7}
\]
Indeed the complementary Schur block after removing \(D\) from \(SS^*\) on \(U^*U\) is \(L^{-1}\).
The triangular elimination factors have logarithmic determinant zero by the trace derivative along the segments from the identity.

With \(S^{-*}=(S^*)^{-1}\), let \(V_i=L^{-1/2}Q S^{-*}J_i\).
Then
\[
   \sum_i V_i V_i^*=Q,\qquad V_i^* V_i=I-X_i=:Y_i,\qquad
                        V_i^* L V_i=W_i^{-1}.                           \tag{8}
\]
For the middle identity the row of the \(V_i\) has initial projection onto \(S^{-1}\operatorname{im}Q=\ker(US)\).
The complementary projection \(S^*U^*D^{-1}US\) has diagonal blocks \(X_i\).
The last identity uses \(J_i^* Q J_i=q_i\), so in particular \(Y_i\) is bounded away from zero.

Compress the logarithm by the isometry \(V_iY_i^{-1/2}\).
The compression is at most the logarithm of the compression, by applying the Schur complement inequality for the inverse to \(L+tQ\) and integrating the resolvent formula for the logarithm over \(t>0\).
Since \(Y_i\) commutes with \(W_i\), (8) gives
\[
    \ell_Q(L)=\sum_i\tau(V_i^*(\log L)V_i)
                    \le -\sum_i \tau(Y_i\log(Y_i W_i)).
\]
Combining with (6) and (7) gives
\[
 \begin{split}
    \ell(D)-\sum_i\ell(q_i)
      &\le \sum_i\tau(X_i\log W_i-Y_i\log Y_i)\\
      &\le \sum_i\tau(f(X_i))+mn\epsilon
       \le 2n\kappa+mn\epsilon .
 \end{split}
\]
Here \(x\log((x+\epsilon)/x)\le\epsilon\) for \(x>0\).
Let \(\epsilon\) tend to zero in (4).

### The lower bound by independent changes of basis

Fix any \(B>0\) in the base.
Replacing each \(A_i\) by \(B^{-1/2}A_i B^{-1/2}\) preserves freeness over the base and subtracts \(\ell(B)\) from \(\ell(T)\).
It therefore suffices to prove
\[
                 \sum_i M(A_i)\ge\ell(T)+\tfrac12 mn f(1/m).             \tag{9}
\]
Replace the summands independently by unitary conjugates in the base along a sequence approaching the supremum of \(\ell(T)\) over these changes.
This preserves freeness and the left hand side of (9).
Use (2) and (3) for the varying data, with uniform positive bounds as above.

Along this sequence \(\|[C^{-1},H_i]\|_2\to0\), where \(\|X\|_2^2=\tau(X^*X)\).
Indeed the derivative of \(\ell(T)\) upon varying the \(i\)-th summand by conjugation by \(e^{tK}\), \(K^*=-K\) in the base, is at zero
\[
    \tau(K E(A_iR-RA_i))=\tau(K(C^{-1}H_i-H_i C^{-1})).
\]
Choose \(K=-[C^{-1},H_i]\), uniformly bounded.
The second derivative is uniformly bounded in absolute value since it is the trace of \(T^{-1}T''-T^{-1}T'T^{-1}T'\) and both derivatives of the rotating summand are bounded by the commutator estimates.
A derivative bounded below by a fixed positive number on a subsequence would thus allow a uniform improvement, proving the assertion.

Take \(G_i=(q_i p_i^{-1})^{1/2}\) in \(M(A_i)\) and write
\[
    L_i=\log(H_i^{-1/2}G_i H_i^{-1/2}),\qquad
    F(t)=\ell(A_i+H_i^{1/2}\exp(tL_i) H_i^{1/2}).
\]
Then \(F\) is convex.
Writing \(Z=H_i^{1/2}\exp(tL_i/2)\) and \(P=Z^*(A_i+ZZ^*)^{-1} Z\), a positive contraction, gives
\(F''(t)=\tau(P L_i(I-P)L_i)\ge0\).
Thus
\[
 \begin{split}
   \ell(A_i+G_i)&\ge\ell(A_i+H_i)+\tau(H_i^{1/2}C^{-1}H_i^{1/2}L_i)\\
       &=\ell(A_i+H_i)+\tau\big(q_i(\log G_i-\log C-\log q_i)\big)+o(1).
 \end{split}
\]
The last equality uses only the asymptotic commutation of \(C\) and \(H_i\).
In the algebra of norm bounded sequences modulo the norm closed two-sided ideal of sequences tending to zero in \(\|\cdot\|_2\), these elements commute.
Continuous functional calculus there gives the identities inside the trace because all spectra involved stay in fixed compact positive intervals away from zero.
The resulting errors have trace tending to zero by Cauchy-Schwarz.

Since \(I+G_i^2=p_i^{-1}\), this yields
\[
             M(A_i)\ge\ell(A_i+H_i)-\tau(q_i\log C)
                                +\tfrac12\tau(f(p_i))+o(1).
\]
By (3) it remains to show \(\sum_i\tau(f(p_i))\ge mn f(1/m)\).

For \(g(x)=x\log x\) the function of \(N\)
\[
       \tau\big(g(N+L)+g(N-L)-2g(N)\big)
\]
decreases under positive increments for fixed selfadjoint \(L\) with \(N\pm L>0\).
Indeed the trace gradient is \(\log(N+L)+\log(N-L)-2\log N\le0\) by the same compression inequality applied to the direct sum with the equal-weight isometry.
For two entries \(N\pm L\) in our list, \(N\le I-N\).
Comparison at \(N\) and \(I-N\) shows that averaging this pair can only decrease the sum of the traces of \(f\).
Iterate with a pair of largest distance in \(\|\cdot\|_2\).
The sum of squared distances to \(I/m\) decreases by half the squared distance of the pair at each step, so the largest distance tends to zero and the fixed mean gives convergence to \(I/m\).
The traced functions converge by uniform polynomial approximation.
This proves (9) upon taking the limit along the changes of basis.

### Sharp examples

Take the whole matrix algebra as base and ambient algebra, with the unnormalized trace.
Freeness over the base is automatic.
Then \(M(Z)=\tfrac12\ell(I+Z^2)\), first for \(Z>0\) by the stationary trial \(Z^{-1}\), then by continuity.
For all \(A_i=I\) the scalar minimization on each eigenvalue of \(B\) gives \(B=\sqrt{m-1}\,I\), attaining the lower bound in (1).

In dimension \(d<m\) take \(m\) unit vectors \(u_i\) with \(\sum_i p u_i u_i^*=I\), \(p=d/m\).
For instance, take the columns of the first \(d\) rows of the normalized Fourier matrix of order \(m\) and divide by \(\sqrt p\).
Put \(A_i=p u_i u_i^*\), so \(T=I\).
For \(s_i=\langle u_i,(\log B)u_i\rangle\) we have
\[
 \ell(B)+\sum_i M_B(A_i)
     =\sum_i\left(p s_i+\tfrac12\log(1+p^2\langle u_i,B^{-1}u_i\rangle^2)\right)
     \ge\sum_i\left(p s_i+\tfrac12\log(1+p^2e^{-2s_i})\right)
\]
by scalar Jensen.
All the separate minima are attained together at \(B=\sqrt{p(1-p)}\, I\), giving \(V=d f(p)/(2p)\).
For \(d=2,m=3\) one may take three real unit vectors at angles \(2\pi/3\), giving a strict excess.
Letting \(d/m\) approach the maximizing point proves optimality of the uniform upper constant.
These examples concern the analytic variational formula and make no assertion about the sign of a group-ring determinant.

## Current assessment

[Selected decision](#decision-reviewed-many-summands)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:28 |
| status | open |
| reason | Independent verification is pending for both bounds, the common trial in a general base and the extremal examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two sharp comparisons for several summands, with the commuting and invariant variants. |
| argument | [Argument](#argument) | Choice of the metric, complementary compression, independent rotations, averaging and optimality. |
| dependency | [C1816](Yin_C_A1816_v1.md#decision-reviewed-general-base) | Inverse trials, continuity, stationary maximization and the two-summand identity. |
| dependency | [C2327](Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Subordination identities and the formula for the traced logarithm in (3). |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Trace derivatives and bounded multiplicativity in finite tracial algebras. |

### Decision reviewed-many-summands

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:32 |
| status | proved |
| reason | I accept both comparisons and sharpness at the stated scopes. The correction for noncommuting base operators matters even for real matrices. The sign for group-ring inputs requires a further argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two sharp comparisons for several summands, with the commuting and invariant variants. |
| argument | [Argument](#argument) | Choice of the metric, complementary compression, independent rotations, averaging and optimality. |
| dependency | [C1816](Yin_C_A1816_v1.md#decision-reviewed-general-base) | Inverse trials, continuity, stationary maximization and the two-summand identity. |
| dependency | [C2327](Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Subordination identities and the formula for the traced logarithm in (3). |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Trace derivatives and bounded multiplicativity in finite tracial algebras. |
| review | [R2396](../audits/reviews/Yin_R_A2396_v1.md#finding) | Independent verification of the full estimate, variants, examples and the three inputs used. |
