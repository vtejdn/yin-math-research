---
author: Yin
---

# An averaging identity for logarithms and spectral counts under free addition

Adding the same free summand preserves any uniform interval for the difference of two logarithmic potentials, tested at all selfadjoint shifts from the base.
It does the same for positive spectral masses.
One probability measure gives both comparisons in the open upper half-plane, for an arbitrary finite tracial base.
In particular the bound for the logarithms still holds after removing common kernel contributions.

I obtained the result on 25 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For positive operators over a finite-dimensional base a determinant comparison at positive shifts can also be obtained from [C691 (4)–(5)](Yin_C_A0691_v1.md#positive-summands) by comparing the objectives.
[Bercovici and Voiculescu, Propositions 4.13 and 4.14](../audits/literature/BV93/readme.md#yin), already give the uniform distribution function bounds for scalar free addition and positive free multiplication, even for unbounded variables.
Here I interpolate the law of one bounded summand over the base and retain the complex logarithm.

## Statement

Let \(B\) be a von Neumann algebra with a faithful normal finite trace \(\tau\).
For \(j=0,1\), let \(A_j,Y_j\) be bounded selfadjoint elements of a finite tracial von Neumann algebra containing \(B\) unitally, with trace extending \(\tau\), also faithful and normal.
They are free over \(B\) for the trace-preserving expectation \(E_j\).
Assume the two \(Y_j\) have the same \(B\)-valued law.
Write \(T_j=A_j+Y_j\) and use \(\tau,E\) in the appropriate algebra.

For selfadjoint \(X\) and \(\operatorname{Im} Z>0\) in \(B\), where \(>0\) means positive invertible, put
\[
   L_X(Z)=\tau\operatorname{Log}(Z-X),\qquad G_X(Z)=E((Z-X)^{-1}).
\]
Use the principal logarithm.
For \(0\le t\le1\) set
\[
   G_t=(1-t)G_{A_0}+tG_{A_1},\qquad G_Y=G_{Y_j},\qquad
   h_a(W)=G_a(W)^{-1}-W\quad(a=t,Y).
\]
For each \(Z\) as above there is a unique pair in the upper half-plane satisfying
\[
      W_t=Z+h_Y(V_t),\qquad V_t=Z+h_t(W_t).
\]
Then
\[
           L_{T_1}(Z)-L_{T_0}(Z)
           =\int_0^1\big(L_{A_1}(W_t)-L_{A_0}(W_t)\big)\,dt.          \tag{1}
\]
In particular a uniform bound on either component of the difference throughout the upper half-plane transfers with constant one to the sums.

For \(D=D^*\in B\) set
\[
   l_X(D)=\tau\log|X-D|,\qquad
   p_X(D)=\tau\mathbf1_{(0,\infty)}(X-D).
\]
The full logarithm \(l\) includes zero and may be \(-\infty\).
For the pair indexed by \(0,1\) write \(\delta f_X=f_{X_1}-f_{X_0}\), taking a logarithmic difference only at finite values.
Writing \(W_t=D_t+iQ_t\) in selfadjoint parts, we have
\[
   \delta L_T(Z)=
      \int_0^1\!\int_{\mathbb R}
      \big(\delta l_A(D_t+uQ_t)+i\pi\,\delta p_A(D_t+uQ_t)\big)
                   \frac{du}{\pi(1+u^2)}\,dt.                       \tag{2}
\]
The integrand is defined and integrable almost everywhere for this probability measure.

* If \(\delta p_A(D)\) belongs to a fixed closed interval at every selfadjoint \(D\in B\), so does \(\delta p_T(D)\).
* Suppose \(\delta l_A(D)\) belongs to a fixed bounded closed interval whenever both values are finite.
  Then at every selfadjoint \(D\) the two \(l_{T_j}(D)\) are simultaneously finite or simultaneously \(-\infty\).
  The kernel traces of \(T_j-D\) agree.
  For the logarithms omitting zero, the same simultaneous finiteness holds, and at finite values their difference belongs to the given interval.

Both interval conclusions still hold with
\[
                        T_j=H_j+C_j A_j C_j^*                         \tag{3}
\]
when the bounded pair \(H_j=H_j^*,C_j\) is free from \(A_j\) over \(B\) and has a common joint \(B\)-valued star law for \(j=0,1\).
In particular this covers free multiplicative convolution with an arbitrary bounded nonnegative variable, including one with a kernel, by taking \(C_j=Y_j^{1/2}\), \(H_j=0\).
The factor one cannot be reduced in general, as the choice \(H_j=0,\ C_j=I\) shows.

## Argument

### Dependence on the mixing weight

At each \(t\), \(G_t\) is the transform for the direct sum \(A_0\oplus A_1\) with diagonal \(B\) and the mixture of the expectations and traces.
At an endpoint discard the zero-weight component.
For any of these selfadjoint variables \(X\) or either \(Y_j\), let \(P\) project the trace Hilbert space onto \(L^2(B)\).
It reduces left multiplication by \(B\) and compresses left multiplication by \(X\) to \(E(X)\).
Write \(U_\perp\) for the compression of an operator \(U\) to the complementary space and \(D_X=(1-P)XP\) from \(L^2(B)\) to that space.
For \(\operatorname{Im}W\ge dI,\ d>0\), put \(R=(W_\perp-X_\perp)^{-1}\), which has norm at most \(1/d\) by strict positivity of the imaginary part, also giving the adjoint lower bound.
Schur complementation in \(W-X\) gives
\[
   h_X(W)=-E(X)-D_X^*R D_X,\qquad
   h_X'(W)[U]=D_X^*R U_\perp R D_X .
\]
In particular the inverse of the compressed resolvent used here exists.
With \(Q=\operatorname{Im}W\) we have
\[
   \operatorname{Im}h_X(W)
        =D_X^*R^* Q_\perp R D_X=D_X^*R Q_\perp R^*D_X\ge0.
\]
Let \(K\) bound the operator norms of all the variables and choose \(0<dI<\operatorname{Im}Z\).
Both maps \(W\mapsto Z+h_X(W)\) in the system send the region
\[
     \operatorname{Im}W\ge dI,\quad
     \|W\|\le M=\|Z\|+K+K^2/d+1
\]
into itself, and every solution lies there.
Use the tangent norm \(\|U\|_W=\|Q^{-1/2}U Q^{-1/2}\|\).
For \(W'=Z+h_X(W)\) the two identities for the imaginary part and
\[
       0\le\operatorname{Im} h_X(W)
                    \le(1-d/M)\operatorname{Im} W'
\]
give \(\|h_X'(W)[U]\|_{W'}\le(1-d/M)\|U\|_W\).
Indeed factor \(U_\perp\) through \(Q_\perp^{1/2}\) on both sides.
The middle factor has norm at most \(\|U\|_W\) since \(P\) reduces \(B\), and each outside factor after scaling at \(W'\) has norm at most \(\sqrt{1-d/M}\).

The distance obtained by infimizing piecewise smooth path length for this norm is complete.
It lies between \(1/M\) and \(1/d\) times the ordinary distance by the pointwise bounds and convexity of the region.
The simultaneous update of the pair is a contraction in the maximum of the two distances.
This proves existence and uniqueness.
Its derivative in the pair at the fixed point has norm less than one for the maximum tangent norm.
Thus the identity minus that derivative is invertible by the geometric series.
The implicit function theorem gives continuously differentiable dependence on \(t\), one-sided at the endpoints, since the transform being inverted is affine in \(t\) and locally invertible as an element of \(B\).
The local solutions stay in the upper half-plane and hence agree with the unique pair.

### Cancellation in the traced logarithm

The differential of \(\tau\operatorname{Log}M\) is \(\tau(M^{-1}\,dM)\) on the operator upper half-plane.
In the holomorphic contour formula the trace cycles the two resolvents together, giving this derivative by the scalar derivative of the logarithm in functional calculus.
In particular \(dL_X(W)=\tau(G_X(W)\,dW)\).
The common law of the \(Y_j\) gives common \(G_Y,L_Y\) by norm series near \(i m I\) for large \(m\) and analytic continuation on the convex upper half-plane.

Put \(F_t=W_t+V_t-Z\), so
\[
           F_t^{-1}=G_t(W_t)=G_Y(V_t),\qquad \operatorname{Im} F_t>0.
\]
At either endpoint \(j\), [Belinschi, Mai and Speicher, Theorem 2.2](../audits/literature/BMS17/Yin_U001.md#operator-valued-transforms-and-subordination) gives \(F_j^{-1}=G_{T_j}(Z)\) and analytic dependence of the pair on \(Z\).
Its hypotheses hold for the two bounded selfadjoints free with respect to the unital completely positive expectation, without a dimension condition on \(B\).
Then
\[
          L_{T_j}(Z)=L_{A_j}(W_j)+L_Y(V_j)-\tau\operatorname{Log} F_j. \tag{4}
\]
Indeed the differential on the right is \(\tau(F_j^{-1}\,dZ)\).
At \(Z=i m I\) with \(m\to\infty\), all three arguments on the right are \(i m I+O(1)\) by the compression bounds.
Thus each logarithm after tracing equals \(\tau(I)\operatorname{Log}(i m)+o(1)\), fixing the constant.

Now differentiate
\[
        (1-t)L_{A_0}(W_t)+t L_{A_1}(W_t)
                      +L_Y(V_t)-\tau\operatorname{Log} F_t
\]
in \(t\) at fixed \(Z\).
The three argument derivatives have total contribution
\(\tau(F_t^{-1}(W_t'+V_t'-F_t'))=0\).
The derivative of the weights leaves exactly the integrand in (1), and (4) gives the endpoints.

### The same real shifts for the two components

For \(W=D+iQ,\ Q>0\), set \(S=Q^{-1/2}(X-D)Q^{-1/2}\).
Along \(Q^{v/2}(iI-S)Q^{v/2}\), \(0\le v\le1\), the traced logarithm has derivative \(\tau\log Q\).
Thus
\[
                  L_X(W)=\tau\log Q+\tau\operatorname{Log}(iI-S).
\]
For \(d\gamma(u)=du/(\pi(1+u^2))\) and real \(x\) we have
\[
   \int\log|x-u|\,d\gamma(u)=\tfrac12\log(1+x^2),\qquad
   \pi\int\mathbf1_{\{x>u\}}\,d\gamma(u)=\arg(i-x).
\]
For the first identity write \(x=\tan a,\ u=\tan b\) with both angles in \((-\pi/2,\pi/2)\).
The integrals of \(\log|\sin(a-b)|\) and \(\log|\cos b|\) cancel over a period, leaving \(-\log\cos a\).
This also bounds the integral of the absolute logarithm uniformly for bounded \(x\).
The second identity follows by integrating the density.

Since \(X-D-uQ=Q^{1/2}(S-uI)Q^{1/2}\), [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) after normalizing the trace gives \(l_X(D+uQ)=\tau\log Q+\tau\log|S-uI|\), even for determinant zero.
[Congruence invariance in C1805 (3)](Yin_C_A1805_v1.md#congruence-in-the-affiliated-ring) gives \(p_X(D+uQ)=\tau\mathbf1_{(u,\infty)}(S)\).
Integrating the two scalar identities against the spectral measure gives
\[
               L_X(W)=\int\big(l_X(D+uQ)+i\pi p_X(D+uQ)\big)\,d\gamma(u).
\]
The integrands are measurable by bounded continuous spectral approximation and limits.
For \(W=W_t\), both \(Q_t\) and its inverse are uniformly bounded, as are \(D_t\) and the corresponding \(S\).
Hence absolute integrability holds also in the two parameters, and (1) gives (2).

### A free change of variables, even with a kernel

We first show that for (3) the same interior interval bounds hold on \(\operatorname{Re}\delta L_T\) and \(\operatorname{Im}\delta L_T/\pi\) as in (2).
For a block matrix \(M\) with strictly positive imaginary part, a diagonal block \(D'\) and its Schur complement \(S'\) also have strictly positive imaginary part.
For the complement evaluate the quadratic form on a vector extended to make the rows of the pivot block vanish.
In summed trace,
\[
           \tau\operatorname{Log}M
             =\tau\operatorname{Log}D'+\tau\operatorname{Log}S'.       \tag{5}
\]
To see this scale both off-diagonal blocks by \(v\) from zero to one.
Strict positivity persists by convexity.
The traced derivative of the left side is that of the right side, by factoring into two unit triangular matrices and the block diagonal with entries \(D',S'\).
Indeed the trace of the inverse times the derivative of a product is the sum of those traces for its factors, and the triangular factors contribute zero.
Equality at zero proves (5).

In the amplified algebra over \(M_3(B)\) take
\[
  \widehat A_j=\operatorname{diag}(0,0,A_j),\qquad
  \widehat Y_j=\begin{pmatrix}H_j&-C_j&0\\-C_j^*&0&-I\\0&-I&0\end{pmatrix}.
\]
The amplified expectation is entrywise.
Thus the pairs are free over \(M_3(B)\) by expanding centered alternating products, and the second summands have the same law there.
At any upper half-plane argument for \(\widehat A_j\), pivot on the first two diagonal coordinates together.
By (5) the difference \(\delta L_{\widehat A}\) equals \(\delta L_A\) at the Schur complement of that pivot in the argument, which lies in the upper half-plane of \(B\).
The single-variable integral in the preceding section therefore gives the input bounds at this larger size without a trace factor.
Apply (1) at the larger size.

In the resulting sum use the argument \(\operatorname{diag}(Z,i\eta I,i\eta I)\) and now pivot on the last two coordinates.
As \(\eta\downarrow0\), the pivot tends to
\[
              \begin{pmatrix}0&I\\I&-A_j\end{pmatrix},
       \quad\text{with inverse}\quad
              \begin{pmatrix} A_j&I\\ I&0\end{pmatrix}.
\]
The Schur complement tends in norm to \(Z-H_j-C_j A_j C_j^*\).
The pivot's traced logarithm tends to \(i\pi\tau(I)\) for either \(j\).
Indeed the limiting pivot on a spectral value of \(A_j\) has real eigenvalues of opposite sign with product \(-1\), bounded away from zero uniformly for bounded \(A_j\).
Hence (5) and passage to the limit transfer the two closed interval bounds to (3).

### Passage to the boundary

At \(Z=D+\epsilon I+i\epsilon^2 I\), \(\operatorname{Im}L_X(Z)/\pi\) tends to \(p_X(D)\) by scalar bounded convergence on the spectrum of \(X-D\), with limit zero also at its zero atom.
This proves the spectral assertion.
For the logarithmic assertion use \(Z=D+i\epsilon I\).
Now
\[
          \operatorname{Re}L_X(Z)
                      =\tfrac12\tau\log\big((X-D)^2+\epsilon^2 I\big)
\]
decreases to \(l_X(D)\).
Division by \(\log\epsilon\) gives the kernel trace in the limit by bounded convergence, since on the bounded spectrum the quotients are uniformly bounded for \(0<\epsilon<1/2\).
A bounded difference therefore gives the stated simultaneous finiteness and equality of kernel traces.
Subtract this common kernel trace times \(\log\epsilon\) from both sides before taking the limit.
The two remaining integrals decrease to the logarithms omitting zero, which proves all the remaining assertions.

## Current assessment

[Selected decision](#decision-reviewed-free-interpolation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:13 |
| status | open |
| reason | The interpolation with an arbitrary base, the singular congruence and the boundary assertions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Averaging formulas (1) and (2), preservation of signed interval bounds under free addition and (3), and removal of the kernel terms. |
| argument | [Argument](#argument) | Use a strict contraction to vary a direct sum law, differentiate (4), average both components on real lines and eliminate a free pair in a three by three matrix. |
| dependency | [BMS17 U1](../audits/literature/BMS17/Yin_U001.md#operator-valued-transforms-and-subordination) | Theorem 2.2 at the two endpoints, for bounded selfadjoints over an arbitrary tracial base. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for the bounded congruence, including determinant zero. |
| dependency | [C1805](Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) | Invariance of positive spectral mass under invertible congruence in (3) of that claim. |
| support | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Earlier positive variational comparison at finite-dimensional base. |
| support | [BV93](../audits/literature/BV93/readme.md#yin) | Earlier scalar estimates of Propositions 4.13 and 4.14 for the uniform distance of distribution functions. |

### Decision reviewed-free-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:16 |
| status | proved |
| reason | I accept the proof. The two resolvent identities give a contraction even over a diffuse base, and the same averaging preserves both intervals through the corner reduction and the separate boundary limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Averaging formulas (1) and (2), preservation of signed interval bounds under free addition and (3), and removal of the kernel terms. |
| argument | [Argument](#argument) | Use a strict contraction to vary a direct sum law, differentiate (4), average both components on real lines and eliminate a free pair in a three by three matrix. |
| dependency | [BMS17 U1](../audits/literature/BMS17/Yin_U001.md#operator-valued-transforms-and-subordination) | Theorem 2.2 at the two endpoints, for bounded selfadjoints over an arbitrary tracial base. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for the bounded congruence, including determinant zero. |
| dependency | [C1805](Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) | Invariance of positive spectral mass under invertible congruence in (3) of that claim. |
| support | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Earlier positive variational comparison at finite-dimensional base. |
| support | [BV93](../audits/literature/BV93/readme.md#yin) | Earlier scalar estimates of Propositions 4.13 and 4.14 for the uniform distance of distribution functions. |
| review | [R1771](../audits/reviews/Yin_R_A1771_v1.md#finding) | Independent inspection of the full interpolation, the real shifts, both block calculations, endpoint limits, the examples and the five cited interfaces. |
