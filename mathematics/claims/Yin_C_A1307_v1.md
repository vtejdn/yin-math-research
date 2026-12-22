---
author: Yin
---

# A uniformly conditioned basis after one right multiplication

A finite list in a tracial algebra of affiliated operators may have no moments, and distinct directions in its span may be concentrated on very different sets.
We can discard a prescribed trace at the right and put the remaining **whole** span in bounded position with a lower Gram bound independent of the list.
We allow a loss of dimension.
Even for a line this is needed when its support has arbitrarily small trace.

I developed this normalization for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
It permits estimates of singular tails after eliminating terms that separate off one tensor coordinate.
The input from [C1302](Yin_C_A1302_v1.md#statement) is used with the *full scalar matrix algebra* as conditioning algebra.

## Statement

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
For \(r\ge1\) take a complex linear subspace \(V\subseteq L^0(\mathcal M)\) of dimension at most \(r\).
Given \(0<\delta<1\), put \(\epsilon=\delta/(r+1)^2\).
There is a contraction \(w\in\mathcal M\) such that
\[
                   \tau(1-ww^*)\le\delta                              \tag{1}
\]
and \(Vw\) has a basis \(c_1,\dots,c_s\in\mathcal M\) with
\[
          \sum_{j=1}^s c_j^*c_j\le1,\qquad
       (\epsilon/2)I_s\le [\,\tau(c_i c_j^*)\,]_{i,j=1}^s
                      \le\epsilon I_s.                               \tag{2}
\]
For \(s=0\) the basis is empty.
If every nonzero element of \(V\) has support trace greater than \(r\epsilon\), we can take \(w\) positive with zero kernel and \(s=\dim V\).

## Argument

Take a current nonzero subspace of dimension \(d\le r\), initially \(V\), and write a basis as a column \(B\).
Work in \(M_d(\mathcal M)\) with normalized matrix trace and the entrywise trace onto \(M_d(\mathbb C)\).
For each positive integer \(u\) apply [C1302 (1)](Yin_C_A1302_v1.md#statement) to \(u^2 BB^*\) with the same \(\epsilon\).
Write \(b_u\) for the resulting positive invertible scalar matrix of norm at most one.
Set
\[
        Z=u b_u B,\quad w_u=(1+Z^*Z)^{-1/2},\qquad C=Z w_u .
\]
This is a bounded column since \(C^* C=f(Z^* Z)\le1\) for \(f(t)=t/(1+t)\).
By polar decomposition \(CC^*=f(ZZ^*)\), so the Gram matrix of its entries is
\[
             (\operatorname{id}\otimes\tau)(CC^*)
                   =\epsilon (I_d-b_u^2)(I_d-\epsilon b_u^2)^{-1}
                   \le\epsilon I_d.                                 \tag{3}
\]
Taking the **unnormalized** trace in (3) gives
\[
                   \tau(1-w_u^2)=\tau(f(Z^* Z))\le d\epsilon.        \tag{4}
\]
If \(b_u^2\le I_d/2\) for some \(u\), (3) is also at least \(\epsilon I_d/2\).
The entries span the right multiple of the current space by \(w_u\), and (3) proves their independence.
This finishes the construction at this step.

Otherwise choose unit eigenvectors \(\alpha_u\) for eigenvalues of \(b_u^2\) above \(1/2\), converging along a subsequence to a unit vector \(\alpha\).
Write \(z_u=\alpha_u^*B\) and \(z=\alpha^*B\ne0\).
The row \(\alpha_u^*C\) has norm at most one, so \(\|z_u w_u\|\le\sqrt2/u\).
We claim
\[
                           \tau(s(|z|))\le d\epsilon.                 \tag{5}
\]
Indeed \(z_u-z\to0\) in measure since the coefficients converge.
For each \(\rho>0\), on a fixed right projection of trace at least \(1-\rho\) all entries of \(B\) are bounded by cutting their absolute values and meeting the projections.
The norm of the restricted difference therefore tends to zero.
The rest of the difference has support trace at most \(\rho\), also after right multiplication by \(w_u\), by polar decomposition.
Thus \(z w_u\to0\) in measure.
For \(\lambda>0\), put \(p=\mathbf1_{[\lambda,\infty)}(|z|)\).
The bounded partial inverse \(p |z|^\dagger v^*\) for \(z=v|z|\) sends \(z w_u\) to \(p w_u\), where the dagger inverts on the support and is zero on the kernel.
Now \(p w_u\) is uniformly bounded and converges to zero in measure, hence in trace square norm by splitting its singular integral at any positive threshold.
But
\[
         \|p w_u\|_2^2=\tau(p)-\tau(p(1-w_u^2))\ge\tau(p)-d\epsilon .
\]
Letting \(\lambda\downarrow0\) proves (5).

Multiply the current subspace on the right by \(1-s(|z|)\).
This annihilates at least the direction \(z\), with loss in (1) at most \(d\epsilon\).
Use the same argument on the resulting smaller space until obtaining (2) or the zero space.
The product of all successive right multipliers is a contraction.
For contractions \(x,y\) the identity
\[
              1-xyy^*x^*=(1-xx^*)+x(1-yy^*)x^*
\]
shows that the trace losses add at most.
As dimensions strictly decrease between steps, the total loss is at most \(\epsilon r(r+1)/2\le\delta\).
Under the last hypothesis of the statement (5) cannot occur at the first step, giving the positive injective choice.
For \(V=0\) take the identity.

The normalization uses only tracial spectral calculus and the conditional cut of C1302.
In particular it requires no prior comparison between a norm on \(V\) and a quantile.

## Current assessment

[Selected decision](#decision-reviewed-uniform-basis)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T20:19 |
| status | open |
| reason | The uniform lower Gram bound with possible loss of dimension awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(2) and the large support case. |
| argument | [Argument](#argument) | Conditioning, passage to the small support direction and finite descent. |
| dependency | [C1302](Yin_C_A1302_v1.md#statement) | Equation (1) for the conditional expectation onto the full scalar matrix algebra. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |

### Decision reviewed-uniform-basis

| Field | Value |
| --- | --- |
| date | 2026-12-22T20:22 |
| status | proved |
| reason | The scalar conditioning gives the stated Gram bounds unless a direction can be removed within the trace budget. The review verifies the limit with a moving multiplier and all dimensions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(2) and the large support case. |
| argument | [Argument](#argument) | Conditioning, passage to the small support direction and finite descent. |
| dependency | [C1302](Yin_C_A1302_v1.md#statement) | Equation (1) for the conditional expectation onto the full scalar matrix algebra. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |
| review | [R1258](../audits/reviews/Yin_R_A1258_v1.md#finding) | Independent check of (1)–(2), the conditional cut, convergence and the strict support case. |
