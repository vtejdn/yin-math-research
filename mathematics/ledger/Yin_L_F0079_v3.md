---
author: Yin
---

# Proof simplifications for the affine semicircular determinant formulas and structural obstructions to further reduction

Record kind: substantive proof-version operation and structural-obstruction ledger for [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
Date: 2026-12-11.
Responsible human: Yin.
Authorization: direct user instructions on 2026-12-11 to investigate simpler proofs and substantive simplifications across the affine semicircular determinant claims, to adopt all verified substantive simplifications in fixed mathematical materials first, and then to synchronize the companion exposition.
Completed Task [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008) is not reopened; this record updates [Yin_L_F0079_v1](Yin_L_F0079_v1.md) and [Yin_L_F0079_v2](Yin_L_F0079_v2.md) (both preserved untouched) to track all newly authored simplified Claim proof versions (`Yin_C_F0127_v4`, `Yin_C_F0121_v2`, `Yin_C_F0182_v2`, `Yin_C_F0125_v2`, `Yin_C_F0171_v2`, `Yin_C_F0170_v2`) alongside `Yin_C_F0126_v2` and `Yin_C_F0124_v2`, and to refine Obstruction 1's closing wording without altering the Task contract or claiming new Claim assessments here.

## Proof-version transitions

All earlier fixed proof versions remain preserved untouched as historical alternative support:

| Claim family | Preserved earlier version(s) | Current / candidate revision | Mathematical replacement and removed machinery |
| --- | --- | --- | --- |
| General positive-matrix infimum | [Yin_C_F0126_v1](../claims/Yin_C_F0126_v1.md) | [Yin_C_F0126_v2](../claims/Yin_C_F0126_v2.md) | Replaces polar-factor unitary extension, the completely positive map norm identity \(\|\Psi\|=\|\Psi(I)\|\) and Neumann series with a four-line trace inequality using \(e=\mathbf{1}_{[0,\infty)}(U^*U-I)\); replaces the auxiliary signed matrix \(q\), both block inversions and manual trace rearrangements with the chiral real Dyson action \(\Psi_\varepsilon\) on \(\mathcal S=\{X:J_{2m}X^*J_{2m}=-X\}\), whose gradient satisfies \(\mathcal G^*\in\mathcal S\), and evaluates the minimum in one line by tracing the Dyson equation. |
| Attainment, uniqueness and spectrum criterion | [Yin_C_F0127_v1](../claims/Yin_C_F0127_v1.md), [Yin_C_F0127_v2](../claims/Yin_C_F0127_v2.md), [Yin_C_F0127_v3](../claims/Yin_C_F0127_v3.md) | [Yin_C_F0127_v4](../claims/Yin_C_F0127_v4.md) | Relative to `v1` and `v2`, replaces hermitized-gap analytic continuation and two-weight Fock similarity contractions with direct Fock power identities, direct geometric power decay from \(0\le\Psi^k(I_m)\le q^kH_R\) and \(\operatorname{Tr}((\Psi^*)^k(I_m))=\operatorname{Tr}(\Psi^k(I_m))\le q^k\operatorname{Tr}(H_R)\), telescoping \(\sum_{k=0}^\infty\Psi^k(I_m)=H_R\), and orthogonal Fock-level inner products for \(E((S^*S)^{-1})=R\). Relative to `v3`, merges the two-step positive-part trace proof of \(K=W=P=0\) into a single trace inequality \(\operatorname{Tr}|K|=\operatorname{Tr}(\Phi(e_+-e_-)W)\le(1-\delta)\operatorname{Tr}|W|=(1-\delta)\operatorname{Tr}|K|\) via \(e_\pm=\mathbf{1}_{(0,\infty)}(\pm K)\), and resolves the two minor notational clarifications noted in `Yin_R_F0392_v2`. |
| Strict Hilbert--Schmidt formula | [Yin_C_F0124_v1](../claims/Yin_C_F0124_v1.md) | [Yin_C_F0124_v2](../claims/Yin_C_F0124_v2.md) | Replaces the Woodbury/block-elimination resolvent perturbation formula and \(P=0\) case split in \((J-A)^{-1}\le(I-A)^{-1}\) with a single-operator spectral-calculus proof on \(T=D_0^{-1/2}PD_0^{-1/2}\), whose spectrum lies in \(\{0\}\cup(\frac12,\infty)\). |
| Strictly positive selfadjoint pencils | [Yin_C_F0121_v1](../claims/Yin_C_F0121_v1.md) | [Yin_C_F0121_v2](../claims/Yin_C_F0121_v2.md) | Replaces the monotone iteration \(q_{k+1}=(a_0-\eta(q_k))^{-1}\), finite-depth Fock compression, subtree Schur elimination, scalar orthogonal-complement extension and strong resolvent convergence for \(q\le R\) with a four-line Cauchy--Schwarz proof on the Fock square completion using \((I+T)^*(w\otimes\Omega)=w\otimes\Omega\); proves global minimality and strict uniqueness simultaneously via strict concavity of \(h(t)=\frac{d}{dt}J(q+tY)=\operatorname{Tr}(F(q+tY)Y)\) (\(h''(t)=-2\operatorname{Tr}((R_t^{-1/2}YR_t^{-1/2})^3)<0\)), removing differentiation of the gap Dyson equation, the auxiliary map \(\Phi_q\), the spectral-radius estimate \(r(\Phi_q)<1\) and the Hessian calculation at \(q\). |
| Pointwise order of HS and general quadratic energies | [Yin_C_F0182_v1](../claims/Yin_C_F0182_v1.md) | [Yin_C_F0182_v2](../claims/Yin_C_F0182_v2.md) | Replaces the Hermitian/skew-Hermitian \(2\times 2\) block decomposition of \(K(X)=PXP^{-1}\), the \(KJK=J\) block identities, \(B(D+I)^{-1}B^*=A-I\) and the Schur complement \(F\) with a direct evaluation of the inner maximization for \(q_{\mathrm{gen}}(R)\) at the explicit trial matrix \(X_{jk}=\frac{2p_k}{p_j+p_k}w_{jk}\) in an eigenbasis of \(P\) (giving \(X+X^*=2w\), \(K(X)=X^*\) and \(q_{\mathrm{gen}}(R)\ge q_{\mathrm{HS}}(R)+\langle y,(I+\Psi)y\rangle_{\mathbb R}\)), sharpening the equality condition to the exact equivalence \(q_{\mathrm{gen}}(R)=q_{\mathrm{HS}}(R)\Leftrightarrow[P,w]=0\). |
| Matrix positive-HS ordered minimax | [Yin_C_F0125_v1](../claims/Yin_C_F0125_v1.md) | [Yin_C_F0125_v2](../claims/Yin_C_F0125_v2.md) | Replaces the entire \(2m\times 2m\) doubled circular Dyson construction (\(\mathcal G\), \(\Xi\), \(2n\) Kraus matrices, Hadamard unitary and \(\mathbb D\)-congruence) for uniqueness of \(V_\varepsilon(U)\) with a direct row-column contraction on \(W=Q_1^{-1/2}(Q_1-Q_2)Q_2^{-1/2}\) inside \(M_m(\mathbb C)\), and justifies \(r(\eta\mathcal S_R)<1\) directly from \(\eta\mathcal S_R(V)<V\) by elementary positive-map power decay. |
| Stable resolvent certificate, contour mass and Brown atoms | [Yin_C_F0171_v1](../claims/Yin_C_F0171_v1.md) | [Yin_C_F0171_v2](../claims/Yin_C_F0171_v2.md) | Replaces the smallest-singular-value lower bound, \(\varepsilon^2 I_m\) shift and operator-monotonicity limit in Section 6 Step 3 (\(T-zI_m=A(I_m+C)\)) with direct bounded Fuglede--Kadison determinant multiplicativity from [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001) and [Yin_L_F0036](../ledger/Yin_L_F0036_v1.md), and proves \(Q-\Psi_g(Q)>0\Rightarrow r(\Psi_g)<1\) directly by elementary positive-map power decay. |
| Centered \(\rho=0\) radial Brown measure and spectral disk | [Yin_C_F0170_v1](../claims/Yin_C_F0170_v1.md) | [Yin_C_F0170_v2](../claims/Yin_C_F0170_v2.md) | Replaces the duplicate Section 4 Stein-equation, Neumann-series and CP-norm derivation of \(\sigma(T)=\{|z|^2\le r(\eta)\}\) with direct specialization of the independently proved affine \(\rho=0\) region and exterior potential of [Yin_C_F0171_v2](../claims/Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) to \(a_0=0\), and obtains the finite-regularization normalization check directly from \(P_\varepsilon>0\) in [Yin_C_F0126_v2](../claims/Yin_C_F0126_v2.md#argument). |

`Yin_C_F0126_v2` and `Yin_C_F0124_v2` are independently reviewed in [Yin_R_F0392_v1](../audits/reviews/Yin_R_F0392_v1.md) and adopted in their respective Claim decisions, and `Yin_C_F0127_v3` is independently reviewed in [Yin_R_F0392_v2](../audits/reviews/Yin_R_F0392_v2.md) and adopted in its Claim decision.
The six newly authored candidate revisions (`Yin_C_F0127_v4`, `Yin_C_F0121_v2`, `Yin_C_F0182_v2`, `Yin_C_F0125_v2`, `Yin_C_F0171_v2`, `Yin_C_F0170_v2`) retain their prior selected decisions in `Current assessment` (with `Yin_C_F0182_v2` unselected, matching `Yin_C_F0182_v1`) until isolated independent review is completed and recorded in a fixed `R` material.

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
Global optimality and uniqueness of the critical point in [Yin_C_F0126_v2](../claims/Yin_C_F0126_v2.md) cannot be deduced from Euclidean or affine-invariant Riemannian geodesic convexity of \(F_\varepsilon\) or \(\mathcal V\) on the positive definite cone.
Within this variable, establishing uniqueness and global optimality therefore relies on the critical-point identification through the Dyson equation (or another argument not based on Euclidean or geodesic convexity of \(F_\varepsilon\) or \(\mathcal V\)).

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
In the Fock-space factorization \(S(Y^*\otimes 1)=(I_m\otimes 1+\sum_j x_j\otimes\ell_j^*)(I_m\otimes 1+\sum_j x_j\otimes\ell_j)\) of [Yin_C_F0127_v2](../claims/Yin_C_F0127_v2.md), [Yin_C_F0127_v3](../claims/Yin_C_F0127_v3.md) and [Yin_C_F0127_v4](../claims/Yin_C_F0127_v4.md) (with \(x_j=a_jY^*\) and \(\Psi(X)=\sum_j x_jXx_j^*\) satisfying \(r(\Psi)<1\)), attempt to turn both factors \(A_{\mathrm{ann}}\) and \(A_{\mathrm{cr}}\) simultaneously into one-step contractions (norm strictly less than \(1\)) by a single similarity \((Q^{-1/2}\otimes 1)(\cdot)(Q^{1/2}\otimes 1)\) with \(Q>0\), which would require a single \(Q>0\) satisfying both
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
However, this obstruction rules out simultaneous one-step contraction under a single weight, not direct power decay of \(A_{\mathrm{ann}}^k\) and \(A_{\mathrm{cr}}^k\); [Yin_C_F0127_v3](../claims/Yin_C_F0127_v3.md) and [Yin_C_F0127_v4](../claims/Yin_C_F0127_v4.md) bypass similarity weights and \(P_2\) altogether by estimating the powers directly from \(\Psi^k(I_m)\) and \((\Psi^*)^k(I_m)\).
