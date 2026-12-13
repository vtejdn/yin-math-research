---
author: Yin
---
# A positive-reference metric fiber has a strict HS response gap

Context: the [common-parent Task](../tasks/Yin_T_A0004_v1.md#contract).
This is a counterexample to a specific proposed auxiliary-metric elimination, not a nonexistence theorem for all parent functionals.

## Statement

Let sigma_x,sigma_y,sigma_z be the Pauli matrices, put F=I+sigma_x/2 and kappa=3/8, and define on M_2

\[
 \eta(X)=\kappa\operatorname{Tr}(FX)F,\qquad a=\sigma_z.
 \tag{1}
\]

This map has a finite selfadjoint Kraus representation and is CP and HS-selfadjoint, with ||eta||_{2 to 2}=15/16<1.
Consequently c=I belongs to B_eta={c>0:C_c-eta>0}, and its strict-HS objective is

\[
 W(I)=-2+\operatorname{Tr}\bigl(a(I+\eta)^{-1}a\bigr)=0.
 \tag{2}
\]

For every b>0 with b-eta(b)>0, the real-linear operator

\[
 \mathcal L_b(Z)=bZb^{-1}+\eta(Z^*)
 \tag{3}
\]

is strictly positive and invertible on real Hilbert--Schmidt space.
Nevertheless the exact metric-fiber infimum is

\[
 \boxed{
 \inf_{\substack{b>0\\b-\eta(b)>0}}
 \left\{-2+\operatorname{ReTr}\bigl(a\mathcal L_b^{-1}a\bigr)\right\}
 =\frac{16}{45}>W(I).
 }
 \tag{4}
\]

The infimum in (4) is not attained with b-eta(b)>0.

In particular, consider the auxiliary positive-reference family H=L+eta(b), L>0, and the general response T_{L,b}(Z)=HZb^{-1}+eta(Z^*).
Its objective is V_L(b)=log det H-log det b-2+Re Tr(a T_{L,b}^{-1}a).
On the balancing fiber cbc=H at c=I, the exact conditions are H=b and L=b-eta(b)>0, so (4) says that eliminating all such positive reference metrics cannot give W(I).

## Proof

### Coefficients, feasibility and positivity

Let sigma_0=I and take the four selfadjoint coefficients

\[
 a_\mu=\sqrt{\kappa/2}\,F^{1/2}\sigma_\mu F^{1/2},
 \qquad \mu=0,x,y,z.
 \tag{5}
\]

The Pauli identity sum_mu sigma_mu Y sigma_mu=2 Tr(Y)I gives sum_mu a_mu X a_mu=eta(X).
As an HS operator, eta is the positive rank-one map kappa |F><F|, so its norm is kappa Tr(F^2)=15/16.
Moreover Tr(Fa)=0, hence eta(a)=0 and (2) follows from Tr(a^2)=2.

For any Z, weighted Hilbert--Schmidt Cauchy--Schwarz gives

\[
 |\operatorname{Tr}(FZ^*)|^2
 \le\operatorname{Tr}(Fb)\operatorname{Tr}(Z^*FZb^{-1}).
 \tag{6}
\]

For example, apply it to b^{1/2}F^{1/2} and b^{-1/2}Z^*F^{1/2}.
The real-HS quadratic form of (3) therefore satisfies

\[
 \langle Z,\mathcal L_bZ\rangle_{\mathbb R}
 =\operatorname{Tr}(Z^*bZb^{-1})
   +\kappa\operatorname{Re}\bigl[(\operatorname{Tr}(FZ^*))^2\bigr]
 \ge\operatorname{Tr}(Z^*(b-\eta(b))Zb^{-1})>0
 \tag{7}
\]

for Z nonzero.
The operator is real-HS-selfadjoint, so it is positive and invertible.

Both (3) and its objective are invariant under positive scalar rescaling of b.
Normalize p=b/Tr b and write

\[
 p=\tfrac12I+x\sigma_x+y\sigma_y+z\sigma_z,
 \quad x,y,z\in\mathbb R,\qquad
 d_0=\det p=\tfrac14-x^2-y^2-z^2>0.
 \tag{8}
\]

Here Tr(Fp)=1+x and eta(p)=kappa(1+x)F.
Evaluating the positive slack p-eta(p) on a sigma_x eigenvector of eigenvalue +1 gives

\[
 0<\tfrac12+x-\tfrac{9}{16}(1+x)
   =\tfrac{7x-1}{16},\qquad x>\tfrac17.
 \tag{9}
\]

### Exact real-linear inverse response

Put d=Tr(FpFp^{-1}) and s=Tr(Fpa p^{-1}).
The Pauli identities give

\[
 d=\tfrac52+\frac{y^2+z^2}{d_0},\qquad
 s=\frac{-2xz+iy}{d_0}.
 \tag{10}
\]

One has 1-kappa d>0.
Indeed, applying positivity (7) to the nonzero matrix Z=i p^{-1}Fp gives the strictly positive quadratic value d(1-kappa d), and d>0.
If X=L_p^{-1}a and tau=Tr(FX^*), equation (3) gives

\[
 X=p^{-1}ap-\kappa p^{-1}Fp\,\tau,\qquad
 \tau+\kappa d\overline\tau=s.
 \tag{11}
\]

Thus Re tau=Re s/(1+kappa d) and Im tau=Im s/(1-kappa d).
Writing q(p)=Re Tr(aX), one obtains

\[
 q(p)=2+\frac{4(x^2+y^2)}{d_0}
 -\frac{\kappa(2xz/d_0)^2}{1+\kappa d}
 +\frac{\kappa(y/d_0)^2}{1-\kappa d}.
 \tag{12}
\]

All denominator signs in this formula have now been justified by feasibility, not assumed.
Set A=1+(5/2)kappa=31/16.
The x-dependent portion of q-2 can be regrouped as

\[
 \frac{4x^2(A d_0+\kappa y^2)}
 {d_0(A d_0+\kappa(y^2+z^2))}.
 \tag{13}
\]

The remaining terms are 4y^2/d_0+kappa y^2/[d_0^2(1-kappa d)] and are nonnegative.
The identity

\[
 \begin{aligned}
 &(A d_0+\kappa y^2)(d_0+y^2+z^2)
       -d_0(A d_0+\kappa(y^2+z^2))\\
 &\qquad=A d_0y^2+(A-\kappa)d_0z^2
                +\kappa y^2(y^2+z^2)\ge0
 \end{aligned}
 \tag{14}
\]

and d_0+y^2+z^2=1/4-x^2 therefore imply

\[
 q(p)\ge2+\frac{4x^2}{1/4-x^2}
       >2+\frac{16}{45}=\frac{106}{45},
 \tag{15}
\]

using 1/7<x<1/2.
This proves the strict lower bound for every admissible b, including complex Hermitian p with y nonzero.

### Sharpness

Take p_x=I/2+x sigma_x with 1/7<x<5/19.
It is positive, and p_x-eta(p_x)>0 follows by checking its two sigma_x eigenvectors: the slack eigenvalues are (7x-1)/16 and (5-19x)/16.
For these matrices y=z=0, so (12) becomes q(p_x)=2+4x^2/(1/4-x^2).
Letting x decrease to 1/7 proves that its infimum is exactly 106/45, hence (4) holds and is not attained.

## Scope and reconstruction

The response and all constants in (4) are exact finite-matrix calculations; no known logarithmic-determinant optimization value or numerical evidence is used in the proof.
The source of the candidate is the [positive-reference route](../strategies/Yin_S_A0014.md), not an additional mathematical premise.
The strict gap concerns the pointwise c=I fiber of that candidate, not the equality of the original global infima and not every possible parent functional.
Active assessment selection and F-series ownership for this result have been transferred to [Yin_C_F0390_v1](Yin_C_F0390_v1.md#statement) under [Yin_T_F0018_v1](../tasks/Yin_T_F0018_v1.md#contract).

## Current assessment

## Assessment history

### Decision proved

| Field | Value |
| --- | --- |
| date | 2026-12-06T11:46 |
| status | proved |
| reason | The complete complex-Hermitian metric calculation establishes the exact 16/45 gap and nonattainment, with an applicable independent whole-proof finding and notation recheck; only the specified positive-reference bridge is obstructed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact positive-reference fiber gap, nonattainment and reconstruction. |
| argument | [Complete proof](#proof) | Hermitian Kraus realization, real-HS positivity, full Bloch-coordinate lower bound and sharpness. |
| review | [Independent whole-proof finding](../audits/reviews/Yin_R_A0332_v1.md#metric-fiber-finding) | The exact statement and complete proof, including the final real-part notation clarification, at the finding's stated limits. |
