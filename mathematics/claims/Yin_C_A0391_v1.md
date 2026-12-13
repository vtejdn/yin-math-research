---
author: Yin
---
# Exact Pauli-fiber elimination of the stable quadratic envelope

Context: the [common-parent Task](../tasks/Yin_T_A0004_v1.md#contract).
This is an exact HS-side partial optimization, not a solution of the common-parent Task.

## Statement

Let m>=1, let a,a_1,...,a_k be selfadjoint complex m by m matrices, and allow k=0.
Use the unnormalized complex Hilbert--Schmidt pairing <X,Y>=Tr(X^*Y), and write C_c(X)=cXc and eta(X)=sum_j a_j X a_j.
Set B_eta={c>0:C_c-eta>0 as a Hilbert--Schmidt operator} and

\[
 W(c)=2\log\det c-m+
 \operatorname{Tr}\bigl(a(\mathcal C_c+\eta)^{-1}a\bigr).
 \tag{1}
\]

On M_{2m}, set B_j=sigma_x tensor a_j, K_0=sigma_x tensor a, and Theta(Q)=sum_j B_j Q B_j.
For C in B_Theta={C>0:C_C-Theta>0} and arbitrary Hermitian Q, define

\[
 \mathfrak P_0(C,Q)=\log\det C-m+\operatorname{Tr}(K_0Q)
 -\frac12\operatorname{Tr}(Q\Theta(Q))
 -\frac12\operatorname{Tr}(QCQC).
 \tag{2}
\]

Let U_z=sigma_z tensor I and U_x=sigma_x tensor I, and put alpha_s(C)=U_s C U_s^*.
For positive matrices, # denotes the affine-invariant geometric midpoint.
Define the explicit map

\[
 D(C)=C\#\alpha_z(C),\qquad
 \mathcal R(C)=D(C)\#\alpha_x(D(C)).
 \tag{3}
\]

Then R maps B_Theta into {I_2 tensor c:c in B_eta}, fixes every matrix in that set, and depends only on C, not on a or a target determinant value.
For every c in B_eta there is the exact ordered fiber optimization

\[
 \boxed{
 W(c)=\min_{\substack{C\in\mathcal B_\Theta\\
                  \mathcal R(C)=I_2\otimes c}}
             \ \max_{Q=Q^*}\mathfrak P_0(C,Q).
 }
 \tag{4}
\]

The outer minimum is attained at C=I_2 tensor c.
At that representative the unique inner maximizer is Q=sigma_x tensor (C_c+eta)^{-1}a.
The two optimization orders in (4) are not interchanged.

## Proof

### Stable-domain geometry

We give the needed finite-dimensional geometry explicitly.
For any positivity-preserving, HS-selfadjoint map Phi, one has ||Phi||=lambda_max(Phi), though Phi can have negative HS eigenvalues.
Indeed, an extremal eigenmatrix can be chosen Hermitian because Phi preserves adjoints.
Writing it as H=H_+-H_-, all pairings <H_s,Phi(H_t)> are nonnegative, so

\[
 \|\Phi\|\|H\|_2^2
 =|\langle H,\Phi H\rangle|
 \le\langle |H|,\Phi|H|\rangle
 \le\lambda_{\max}(\Phi)\|H\|_2^2.
 \tag{5}
\]

For a CP, HS-selfadjoint map T, put Psi_c=C_{c^{-1/2}} T C_{c^{-1/2}}.
Consequently c in B_T if and only if ||Psi_c||<1, and then both C_c-T and C_c+T are strictly HS-positive.
Consider the cone geodesic c_t=c_0^{1/2}exp(tX)c_0^{1/2}, where X=X^* and c_1 is its other endpoint.
On HS space let P=C_{c_0^{1/2}}, D_X(Y)=XY+YX, and Psi=P^{-1}TP^{-1}.
Then C_{c_t}=P exp(tD_X) P.
The normalized Psi_{c_t} is unitarily equivalent to

\[
 F(t)=e^{-tD_X/2}\Psi e^{-tD_X/2}.
 \tag{6}
\]

For example, write A_t=P exp(tD_X/2), so C_{c_t}=A_tA_t^*, and use the unitary C_{c_t}^{-1/2}A_t.
The entire operator-valued function F(z) is bounded on the closed strip 0<=Re z<=1.
For V_y=exp(-iyD_X/2), the boundary operators are F(iy)=V_y Psi V_y and F(1+iy)=V_y F(1)V_y.
These are two-sided unitary factors, not necessarily unitary conjugations.
The scalar three-lines theorem applied to <v,F(z)w> gives

\[
 \|\Psi_{c_t}\|\le
       \|\Psi_{c_0}\|^{1-t}\|\Psi_{c_1}\|^t<1,
 \tag{7}
\]

unless T=0, when feasibility is immediate.
Thus B_T is geodesically convex, including when T has negative HS eigenvalues.

For completeness, let A(t)=C_{c_t} and R(t)=(A(t)+T)^{-1}.
One has A''=A'A^{-1}A' and direct differentiation gives

\[
 R''=RA'(2R-A^{-1})A'R
     =L^*(I-\widehat T)(I+\widehat T)^{-1}L\succeq0,
 \quad
 L=A^{-1/2}A'R,\quad
 \widehat T=A^{-1/2}TA^{-1/2}.
 \tag{8}
\]

The middle factor is positive because ||widehat T||<1.
Therefore every fixed-source inverse quadratic term <A_0,(C_c+T)^{-1}A_0> is geodesically convex on B_T.
The logarithmic determinant is affine along a cone geodesic.
This proof uses no global logarithmic-determinant variational formula.

### Quadratic envelope and finite midpoint retraction

For C in B_Theta, the operator C_C+Theta is strictly positive and preserves adjoints.
Square completion on the real Hilbert space of Hermitian Q yields the finite maximum

\[
 \mathcal E_0(C):=\max_{Q=Q^*}\mathfrak P_0(C,Q)
 =\log\det C-m+
 \frac12\langle K_0,(\mathcal C_C+\Theta)^{-1}K_0\rangle,
 \tag{9}
\]

with unique maximizer Q=(C_C+Theta)^{-1}K_0.
The preceding geometry applies to Theta on M_{2m}, so B_Theta and E_0 are geodesically convex.
Both alpha_x and alpha_z preserve B_Theta and E_0.
Conjugation by U_x fixes B_j and K_0, whereas conjugation by U_z negates both; the source sign disappears in (9).
The automorphisms alpha_x and alpha_z commute even though U_x and U_z anticommute.
Symmetry and unitary equivariance of # show that D(C) is alpha_z-fixed, hence D(C)=diag(A,B).
The second midpoint remains alpha_z-fixed and becomes alpha_x-fixed, giving

\[
 \mathcal R(C)=\operatorname{diag}(A\#B,A\#B).
 \tag{10}
\]

Both midpoint steps stay in B_Theta, and geodesic convexity and invariance give

\[
 \mathcal E_0(\mathcal R(C))\le\mathcal E_0(C).
 \tag{11}
\]

At C=I_2 tensor c, the Pauli decomposition of C_C-Theta has the two operator types C_c-eta and C_c+eta.
Therefore C is in B_Theta exactly when c is in B_eta.
At that representative, (C_C+Theta)^{-1}K_0=sigma_x tensor (C_c+eta)^{-1}a and E_0(C)=W(c).
Every C in the fiber in (4) therefore has E_0(C)>=W(c), while its representative I_2 tensor c belongs to the fiber and gives equality.
This proves every assertion, without a stationarity argument or a minimax exchange.

## Sources and scope

The domain and inverse-term geometry used in (5)--(8) is the applicable finite-dimensional specialization of Kargin [Kar26, Lemmas 5.1 and 5.5--5.6, Corollary 5.7 and Proposition 5.8], rather than a new global-geometry assertion.
The exact original passages are available in the [local full source](../literature/pdf/Kar26/source.html#S5.Thmtheo5) and the [public version](https://arxiv.org/html/2610.15180v1#S5.Thmtheo5).
The proof above includes the specialization and its negative-HS-spectrum interface explicitly.
The two-midpoint retraction and ordered fiber statement (3)--(4) are the partial-elimination result retained for the present Task.
The parent (2) is the unregularized stable envelope, with all Hermitian Q.
This statement does not replace the full positive C-cone in the separate entropy maximization, does not recover V(b), and does not assert regularized Pauli symmetry.
Its extraction context is the [earlier parent attempt](../drafts/Yin_D_F0001.md#11-the-unresolved-common-elimination-step), not a logical dependence on either known optimization value.
Active assessment selection and F-series ownership for this result have been transferred to [Yin_C_F0389_v1](Yin_C_F0389_v1.md#statement) under [Yin_T_F0018_v1](../tasks/Yin_T_F0018_v1.md#contract).

## Current assessment

## Assessment history

### Decision proved

| Field | Value |
| --- | --- |
| date | 2026-12-06T11:46 |
| status | proved |
| reason | The complete supplied proof establishes the exact unregularized stable HS-side fiber elimination, with an applicable independent whole-proof finding and precision recheck; the common-parent Task is not thereby completed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact strict-domain retraction, ordered fiber identity, attainment and inner uniqueness. |
| argument | [Complete proof](#proof) | Stable-domain geometry, quadratic square completion and the two-midpoint retraction. |
| review | [Independent whole-proof finding](../audits/reviews/Yin_R_A0332_v1.md#pauli-fiber-finding) | The exact statement and complete proof, including the final citation clarification, at the finding's stated limits. |
