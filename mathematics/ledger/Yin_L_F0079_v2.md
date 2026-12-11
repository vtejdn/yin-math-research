---
author: Yin
---

# Proof simplifications for the affine semicircular determinant formulas and structural obstructions to further reduction

Record kind: substantive proof-version operation and structural-obstruction ledger for [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
Date: 2026-12-11.
Responsible human: Yin.
Authorization: direct user instructions on 2026-12-11 to investigate simpler proofs and substantive simplifications for the affine semicircular determinant arguments, and subsequently to fix the direct Fock power-decay simplification of `Yin_C_F0127` in the mathematical materials and update the companion exposition accordingly.
Completed Task [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008) is not reopened; this record updates [Yin_L_F0079_v1](Yin_L_F0079_v1.md) (preserved untouched) to track the further `v3` proof simplification of `Yin_C_F0127` and sharpen the consequence of Obstruction 3 without altering the Task contract or claiming new Claim assessments here.

## Proof-version transitions

All earlier fixed proof versions remain preserved untouched as historical alternative support:

| Claim family | Preserved earlier version(s) | Current / candidate revision | Mathematical replacement and removed machinery |
| --- | --- | --- | --- |
| General positive-matrix infimum | [Yin_C_F0126_v1](../claims/Yin_C_F0126_v1.md) | [Yin_C_F0126_v2](../claims/Yin_C_F0126_v2.md) | Replaces polar-factor unitary extension, the completely positive map norm identity \(\|\Psi\|=\|\Psi(I)\|\) and Neumann series with a four-line trace inequality using \(e=\mathbf{1}_{[0,\infty)}(U^*U-I)\); replaces the auxiliary signed matrix \(q\), both block inversions and manual trace rearrangements with the chiral real Dyson action \(\Psi_\varepsilon\) on \(\mathcal S=\{X:J_{2m}X^*J_{2m}=-X\}\), whose gradient satisfies \(\mathcal G^*\in\mathcal S\), and evaluates the minimum in one line by tracing the Dyson equation. |
| Attainment, uniqueness and spectrum criterion | [Yin_C_F0127_v1](../claims/Yin_C_F0127_v1.md), [Yin_C_F0127_v2](../claims/Yin_C_F0127_v2.md) | [Yin_C_F0127_v3](../claims/Yin_C_F0127_v3.md) | Relative to `v1`, replaces the polar-factor unitary extension, CP-map norm identity, \(2m\times 2m\) hermitization stability certificate, holomorphic implicit-function theorem, Dyson half-plane uniqueness for \((2)\Rightarrow(3)\) and [Yin_C_F0123](../claims/Yin_C_F0123_v1.md) Stieltjes-gap analytic continuation with the two-step positive-part trace proof of \(K=W=P=0\) and explicit Fock-space factorization \(S(Y^*\otimes 1)=F_1F_2\). Relative to `v2`, further removes the second weight \(P_2=\sum_{p\ge 0}(\Psi^*)^p(I_m)\), the spectral-radius subproof for \(\widetilde\Psi\), both similarity conjugations and the word-by-word orthonormal expansion, using the direct power identities \(A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k=\Psi^k(I_m)\otimes 1_{\mathcal F}\) and \((A_{\mathrm{cr}}^*)^kA_{\mathrm{cr}}^k=(\Psi^*)^k(I_m)\otimes 1_{\mathcal F}\), direct geometric power decay from \(0\le\Psi^k(I_m)\le q^kH_R\) and \(\operatorname{Tr}((\Psi^*)^k(I_m))=\operatorname{Tr}(\Psi^k(I_m))\le q^k\operatorname{Tr}(H_R)\), telescoping \(\sum_{k=0}^\infty\Psi^k(I_m)=H_R\), and orthogonal Fock-level inner products for \(E((S^*S)^{-1})=R\). |
| Strict Hilbert--Schmidt formula | [Yin_C_F0124_v1](../claims/Yin_C_F0124_v1.md) | [Yin_C_F0124_v2](../claims/Yin_C_F0124_v2.md) | Replaces the Woodbury/block-elimination resolvent perturbation formula and \(P=0\) case split in \((J-A)^{-1}\le(I-A)^{-1}\) with a single-operator spectral-calculus proof on \(T=D_0^{-1/2}PD_0^{-1/2}\), whose spectrum lies in \(\{0\}\cup(\frac12,\infty)\). |

`Yin_C_F0126_v2` and `Yin_C_F0124_v2` are independently reviewed in [Yin_R_F0392_v1](../audits/reviews/Yin_R_F0392_v1.md) and adopted in their respective Claim decisions; `Yin_C_F0127_v3` retains the reviewed `v2` decision in `Current assessment` until isolated independent review of `v3` is completed and recorded in a fixed `R` material.

## Verified structural obstructions to further simplification

The following three explicit counterexamples establish exact mathematical barriers explaining why specific tempting shortcuts fail.
They refute only the attempted auxiliary methods described below, not the theorems themselves or alternative routes that bypass those auxiliary properties.

### Obstruction 1: failure of Euclidean and geodesic convexity of \(\mathcal V(R)\) and \(F_\varepsilon(Q)\)

**Attempted simplification.**
Prove uniqueness of the critical point and global minimality of \(F_\varepsilon\) (or \(\mathcal V\)) on the positive definite cone directly by Euclidean convexity or Riemannian geodesic convexity (along \(R(t)=R_0^{1/2}e^{tX}R_0^{1/2}\)), avoiding the critical-point identification through the Dyson equation.

**Counterexample and calculation.**
Take \(m=n=1\), \(a\in\mathbb R\), and \(a_1=1\), so \(S=a+s_1\), \(\eta(R)=R\), \(\rho(Y)=Y\), and \(H_R=1+R\).
For \(R>0\), the inner equation \(\mathcal T_R(Y)=(1+R)R^{-1}Y+\overline Y=a\) has the unique real solution \(Z_R=aR/(1+2R)\), giving
\[
 \mathcal V(R)=\log(1+R)-\log R-1+\frac{a^2R}{1+2R}
 \qquad (R>0).
\]
Differentiating twice with respect to \(R\) gives
\[
 \mathcal V'(R)=\frac{1}{1+R}-\frac{1}{R}+\frac{a^2}{(1+2R)^2},\qquad
 \mathcal V''(R)=-\frac{1}{(1+R)^2}+\frac{1}{R^2}-\frac{4a^2}{(1+2R)^3}.
\]
At \(R=1\),
\[
 \mathcal V''(1)=-\frac14+1-\frac{4a^2}{27}=\frac34-\frac{4a^2}{27}<0
 \qquad\text{whenever }|a|>\frac94.
\]
Since \(F_\varepsilon(\varepsilon^2 R)=\mathcal V(R)+\varepsilon^2 R\) adds only a linear term in \(R\), one has \(F_\varepsilon''(\varepsilon^2)=\varepsilon^{-4}\mathcal V''(1)<0\) for every \(\varepsilon>0\) whenever \(|a|>9/4\), so neither \(\mathcal V\) nor \(F_\varepsilon\) is Euclidean convex.

Along the one-dimensional positive-cone geodesic \(R(t)=e^t\), put \(g(t):=\mathcal V(e^t)=\log(1+e^t)-t-1+\frac{a^2e^t}{1+2e^t}\).
Then
\[
 g'(t)=-\frac{1}{1+e^t}+\frac{a^2e^t}{(1+2e^t)^2},\qquad
 g''(t)=\frac{e^t}{(1+e^t)^2}+a^2\frac{e^t(1-2e^t)}{(1+2e^t)^3}.
\]
At \(t=0\) (that is, \(R=1\)),
\[
 g''(0)=\frac14-\frac{a^2}{27}<0
 \qquad\text{whenever }|a|>\frac{3\sqrt3}{2}.
\]
For any fixed \(\varepsilon>0\), along the geodesic \(Q(t)=\varepsilon^2 e^t\) we have \(F_\varepsilon(Q(t))=g(t)+\varepsilon^2 e^t\), whose second derivative at \(t=0\) is
\[
 \left.\frac{d^2}{dt^2}\right|_{t=0}F_\varepsilon(\varepsilon^2 e^t)
   =\frac14+\varepsilon^2-\frac{a^2}{27}<0
 \qquad\text{whenever }|a|>\sqrt{27\Bigl(\frac14+\varepsilon^2\Bigr)}.
\]

**Consequence.**
Global optimality and uniqueness of the critical point in [Yin_C_F0126_v2](../claims/Yin_C_F0126_v2.md) cannot be deduced from Euclidean or Riemannian geodesic convexity of \(F_\varepsilon\) or \(\mathcal V\) on the positive definite cone.
The positive-part trace proof of \(P>0\) and Dyson uniqueness remain structurally necessary in this variable.

### Obstruction 2: infeasibility of matching block-diagonal slices in \(\mathcal B_\Theta\)

**Attempted simplification.**
Deduce the upper bound \(\log\Delta_\varphi(S)\le\frac{1}{2m}\mathcal V(R)\) of [Yin_C_F0126](../claims/Yin_C_F0126_v2.md) directly from the \(2m\times 2m\) hermitized Hilbert--Schmidt formula [Yin_C_F0124](../claims/Yin_C_F0124_v2.md) by inserting a block-diagonal trial matrix \(b=\operatorname{diag}(b_1,b_2)\) (\(b_1,b_2>0\)) that reproduces the determinant term and the off-diagonal inverse equation of \(\mathcal V(R)\).

**Characterization and counterexample.**
For \(b=\operatorname{diag}(b_1,b_2)\) with \(b_1,b_2>0\), the \((1,2)\)-block of \((\mathcal C_b+\Theta)\left(\begin{smallmatrix}0&Y\\Y^*&0\end{smallmatrix}\right)=H_a\) is \(b_1Yb_2+\rho(Y^*)=a\).
Requiring \(b_1Yb_2=H_RYR^{-1}\) for all \(Y\in M_m(\mathbb C)\) forces \((H_R^{-1}b_1)Y=Y(R^{-1}b_2^{-1})\) for all \(Y\), hence by Schur's lemma \(b_1=\lambda H_R\) and \(b_2=\lambda^{-1}R^{-1}\) for some scalar \(\lambda>0\).
Every such \(b(\lambda):=\operatorname{diag}(\lambda H_R,\lambda^{-1}R^{-1})\) also matches \(\log\det b(\lambda)=\log\det H_R-\log\det R\) and makes \(\mathcal C_{b(\lambda)}-\Theta\) strictly positive on the off-diagonal block subspace (by the same Cauchy--Schwarz inequality as in [Yin_C_F0126_v2](../claims/Yin_C_F0126_v2.md)).

However, feasibility \(b(\lambda)\in\mathcal B_\Theta\) additionally requires Hilbert--Schmidt positivity of \(\mathcal C_{b(\lambda)}-\Theta\) on the block-diagonal subspace \(\operatorname{diag}(X_1,X_2)\), which fails already for \(m=2\), \(n=2\).
Take
\[
 a_1:=E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
 a_2:=E_{22}=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
 R:=3I_2.
\]
For any \(2\times 2\) matrix \(Y=(y_{ij})\), \(\eta(Y)=a_1Ya_1^*+a_2Ya_2^*=y_{22}I_2\), and \(\eta^*(I_2)=a_1^*a_1+a_2^*a_2=2E_{22}\).
Thus \(\eta(R)=3I_2\), \(H_R=4I_2\), and \(b(\lambda)=\operatorname{diag}(4\lambda I_2,\frac13\lambda^{-1}I_2)\).
For any \(\lambda>0\), test the block-diagonal Hermitian matrix
\[
 X:=\operatorname{diag}\bigl(\lambda^{-1}I_2,\,18\lambda E_{22}\bigr).
\]
Then \(\mathcal C_{b(\lambda)}(X)=\operatorname{diag}(16\lambda I_2,\,2\lambda^{-1}E_{22})\) and \(\Theta(X)=\operatorname{diag}(18\lambda I_2,\,2\lambda^{-1}E_{22})\), so
\[
 \langle X,\mathcal C_{b(\lambda)}(X)\rangle_{\mathrm{HS}}
   =\operatorname{Tr}(16I_2)+\operatorname{Tr}(36E_{22})=32+36=68,
\]
whereas
\[
 \langle X,\Theta(X)\rangle_{\mathrm{HS}}
   =\operatorname{Tr}(18I_2)+\operatorname{Tr}(36E_{22})=36+36=72.
\]
Hence
\[
 \langle X,(\mathcal C_{b(\lambda)}-\Theta)(X)\rangle_{\mathrm{HS}}=68-72=-4<0
 \qquad\text{for every }\lambda>0.
\]

**Consequence.**
For this two-by-two model at \(R=3I_2\), no block-diagonal matrix \(b=\operatorname{diag}(b_1,b_2)\) matching the off-diagonal equation of \(\mathcal V(R)\) lies in the strict Hilbert--Schmidt domain \(\mathcal B_\Theta\).
Consequently [Yin_C_F0126](../claims/Yin_C_F0126_v2.md) is not a diagonal-slice specialization of [Yin_C_F0124](../claims/Yin_C_F0124_v2.md).

### Obstruction 3: failure of a single-weight simultaneous one-step Fock contraction

**Attempted simplification.**
In the Fock-space factorization \(S(Y^*\otimes 1)=(I_m\otimes 1+\sum_j x_j\otimes\ell_j^*)(I_m\otimes 1+\sum_j x_j\otimes\ell_j)\) of [Yin_C_F0127_v2](../claims/Yin_C_F0127_v2.md) and [Yin_C_F0127_v3](../claims/Yin_C_F0127_v3.md) (with \(x_j=a_jY^*\) and \(\Psi(X)=\sum_j x_jXx_j^*\) satisfying \(r(\Psi)<1\)), attempt to turn both factors \(A_{\mathrm{ann}}\) and \(A_{\mathrm{cr}}\) simultaneously into one-step contractions (norm strictly less than \(1\)) by a single similarity \((Q^{-1/2}\otimes 1)(\cdot)(Q^{1/2}\otimes 1)\) with \(Q>0\), which would require a single \(Q>0\) satisfying both
\[
 \Psi(Q)=\sum_{j=1}^n x_jQx_j^*<Q
 \qquad\text{and}\qquad
 \Psi^*(Q^{-1})=\sum_{j=1}^n x_j^*Q^{-1}x_j<Q^{-1}.
\]

**Counterexample and proof for arbitrary (possibly non-diagonal) \(Q>0\).**
Take \(m=3\), \(n=4\), \(\alpha:=\sqrt{3/5}\), \(a:=I_3\), and
\[
 a_1:=\alpha E_{13},\qquad
 a_2:=\alpha E_{23},\qquad
 a_3:=\alpha E_{31},\qquad
 a_4:=\alpha E_{32}.
\]
Note that \(a_j^2=0\) for every \(j\), so \(\rho(I_3)=\sum_j a_j^2=0\).
For any \(3\times 3\) matrix \(X=(x_{ij})\),
\[
 \eta(X)=\Psi(X)=\alpha^2\operatorname{diag}\bigl(x_{33},\,x_{33},\,x_{11}+x_{22}\bigr),
 \qquad
 \Psi^*(X)=\alpha^2\operatorname{diag}\bigl(x_{33},\,x_{33},\,x_{11}+x_{22}\bigr).
\]
On the diagonal positive matrix \(D=\operatorname{diag}(1,1,\sqrt2)\), \(\Psi(D)=\sqrt2\,\alpha^2 D\), so \(r(\Psi)=\sqrt2\,\alpha^2=3\sqrt2/5<1\).
In fact, solving \((I-\Psi)(R_*)=I_3\) gives \(R_*=\operatorname{diag}(40/7,40/7,55/7)>0\) with \(H_{R_*}=R_*\), \(Y_*=I_3\) (so \(x_j=a_jY_*^*=a_j\)) and \(P=H_{R_*}^{-1}-Y_*R_*^{-1}Y_*^*=0\); thus \((R_*,Y_*)\) is an actual unregularized critical point of \(\mathcal V_{I_3}\) for a boundedly invertible pencil \(S\).

Now suppose for contradiction that some \(Q=(q_{ij})>0\) (not assumed diagonal) satisfies both \(\Psi(Q)<Q\) and \(\Psi^*(Q^{-1})<Q^{-1}\), and set \(P:=Q^{-1}=(p_{ij})>0\).
Because \(Q>0\), all diagonal entries \(q_{11},q_{22},q_{33}\) are strictly positive, so \(0<\Psi(Q)<Q\).
Because matrix inversion reverses the Loewner order on positive definite matrices,
\[
 P=Q^{-1}<\Psi(Q)^{-1}
   =\alpha^{-2}\operatorname{diag}\!\left(\frac{1}{q_{33}},\,\frac{1}{q_{33}},\,\frac{1}{q_{11}+q_{22}}\right).
\]
Comparing the \((3,3)\) diagonal entries gives \(p_{33}<\frac{1}{\alpha^2(q_{11}+q_{22})}\).
On the other hand, comparing the \((3,3)\) diagonal entries of \(P>\Psi^*(P)\) gives \(p_{33}>\alpha^2(p_{11}+p_{22})\).
Combining the two inequalities yields
\[
 \alpha^4(p_{11}+p_{22})(q_{11}+q_{22})<1.
\]
However, for any \(Q>0\) and \(P=Q^{-1}\), Cauchy--Schwarz on \(\mathbb C^3\) gives \(1=\langle Q^{1/2}e_i,Q^{-1/2}e_i\rangle^2\le q_{ii}p_{ii}\) for \(i=1,2\), and therefore
\[
 (p_{11}+p_{22})(q_{11}+q_{22})
   \ge\bigl(\sqrt{p_{11}q_{11}}+\sqrt{p_{22}q_{22}}\bigr)^2
   \ge(1+1)^2=4.
\]
Hence \(4\alpha^4<1\), contradicting \(\alpha^2=3/5\) (for which \(4\alpha^4=36/25>1\)).

**Comparison with direct power decay in the same example.**
Even though no single similarity weight \(Q>0\) contracts both \(A_{\mathrm{ann}}\) and \(A_{\mathrm{cr}}\) in one step—and indeed in the unweighted inner product \(\Psi(I_3)=\Psi^*(I_3)=\frac35\operatorname{diag}(1,1,2)\) gives \(\|A_{\mathrm{ann}}\|^2=\|A_{\mathrm{cr}}\|^2=\frac65>1\)—the powers decay geometrically without any similarity conjugation.
Specifically, for every integer \(j\ge 0\),
\[
 \Psi^{2j}(I_3)=(\Psi^*)^{2j}(I_3)=\Bigl(\frac{18}{25}\Bigr)^j I_3,\qquad
 \Psi^{2j+1}(I_3)=(\Psi^*)^{2j+1}(I_3)=\Bigl(\frac{18}{25}\Bigr)^j\frac35\operatorname{diag}(1,1,2),
\]
so \(\|A_{\mathrm{ann}}^{2j}\|=\|A_{\mathrm{cr}}^{2j}\|=(3\sqrt2/5)^{j}\) and \(\|A_{\mathrm{ann}}^{2j+1}\|=\|A_{\mathrm{cr}}^{2j+1}\|=\sqrt{6/5}\,(3\sqrt2/5)^{j}\).

**Consequence (refined from `v1`).**
Even for an actual invertible critical point of \(\mathcal V_a\), no single similarity weight \(Q>0\) need simultaneously turn both Fock factors \(A_{\mathrm{ann}}\) and \(A_{\mathrm{cr}}\) into one-step contractions.
If one proves invertibility of \(F_1\) and \(F_2\) by one-step similarity contractions, the two factors must therefore use separate weights (as in [Yin_C_F0127_v2](../claims/Yin_C_F0127_v2.md)).
However, this obstruction rules out simultaneous one-step contraction under a single weight, not direct power decay of \(A_{\mathrm{ann}}^k\) and \(A_{\mathrm{cr}}^k\); [Yin_C_F0127_v3](../claims/Yin_C_F0127_v3.md) bypasses similarity weights and \(P_2\) altogether by estimating the powers directly from \(\Psi^k(I_m)\) and \((\Psi^*)^k(I_m)\).
