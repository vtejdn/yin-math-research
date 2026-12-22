---
author: Yin
---
# Unital C*-algebras, canonical matrix norms and noncommutative Gelfand representations on the unit-scale spectrum

On 22 December 2026 UTC the main researcher for Yin verified the mathematical statements backing Section 3.2 of the **Noncommutative Spaces** monograph for [A0009](../tasks/Yin_T_A0009_v2.md#contract) and [S100](../strategies/Yin_S_A0100.md#route), together with the scale-notation standardization $s\in\{0,1\}$ (`scale`, `zero scale`, `unit scale`) across Chapters 1 and 3.
Building on [C1186 v2](../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), [C1258 v2](../claims/Yin_C_A1258_v2.md#equivalence-bootstrap-complementarity-sharpness-and-monoid-duality), [C1078](../claims/Yin_C_A1078_v1.md#the-commutative-case), and [L164 v2](Yin_L_A0164_v2.md#compatible-matrix-normed-algebras-two-unstabilized-counterexamples-c-coincidence-and-shilov-localization), this note verifies the rectangular matrix-norm structure of a unital $C^*$-algebra, the affine homeomorphism between its state space and its unit-scale spectrum $\operatorname{Spec}(\mathcal A)$, the primary scalar affine function representation (Kadison-type noncommutative Gelfand theorem with commutative Gelfand specialization), and the three companion representations (matrix-affine completely isometric representation, continuous intertwining operator-field $*$-isomorphism over $\operatorname{Spec}(\mathcal A)$, and direct-sum Gelfand--Naimark Hilbert-space embedding).

## Canonical rectangular matrix C*-norms and unit-scale space coincidence

Let $\mathcal A$ be a unital $C^*$-algebra, defined as a unital complex $*$-algebra equipped with a complete norm $\|\cdot\|$ satisfying $\|1\|=1$, $\|ab\|\le\|a\|\,\|b\|$, and $\|a^*a\|=\|a\|^2$ for all $a,b\in\mathcal A$, with positive cone $\mathcal A_+:=\{b^*b\mid b\in\mathcal A\}$.
Note that $\|1\|=1$ implies $\mathcal A\ne\{0\}$.
By standard $C^*$-algebra theory, for every integer $n\ge 1$, the matrix $*$-algebra $M_{n,n}(\mathcal A)$ carries a unique $C^*$-norm (realized on any faithful Hilbert-space $*$-representation $\pi\colon\mathcal A\hookrightarrow\mathcal B(\mathcal H)$, $\mathcal H\ne\{0\}$, as the operator norm on $\mathcal B(\mathcal H^{\oplus n})$), agreeing at $n=1$ with the given norm on $\mathcal A$; moreover, for $1\le n\le N$, the block-diagonal $*$-embedding $M_{n,n}(\mathcal A)\hookrightarrow M_{N,N}(\mathcal A)$ ($X\mapsto X\oplus 0_{N-n,N-n}$) is isometric.

Define $\|A\|:=\|A^*A\|^{1/2}$ for $A\in M_{p,n}(\mathcal A)$ when $p,n\ge 1$, and $\|A\|:=0$ when $p=0$ or $n=0$.
For any $A\in M_{p,n}(\mathcal A)$ with $p,n\ge 1$, put $N:=\max(p,n)$ and form the zero-padded square matrix $\widetilde A\in M_{N,N}(\mathcal A)$ by appending $N-p$ zero rows when $p<n$ and $N-n$ zero columns when $n<p$.
When $p\le n$, $\widetilde A^*\widetilde A=A^*A\in M_{n,n}(\mathcal A)$, so $\|\widetilde A\|_{M_{N,N}(\mathcal A)}=\|A^*A\|_{M_{n,n}(\mathcal A)}^{1/2}=\|A\|$.
When $p>n$, $\widetilde A^*\widetilde A=(A^*A)\oplus 0_{p-n,p-n}\in M_{p,p}(\mathcal A)$, so isometricity of $X\mapsto X\oplus 0$ gives $\|\widetilde A\|_{M_{N,N}(\mathcal A)}=\|\widetilde A^*\widetilde A\|_{M_{p,p}(\mathcal A)}^{1/2}=\|A^*A\|_{M_{n,n}(\mathcal A)}^{1/2}=\|A\|$ (and $\|\widetilde A\|=\|\widetilde A\widetilde A^*\|^{1/2}=\|AA^*\|^{1/2}$, so $\|A^*\|=\|A\|$).
Because $A\mapsto\widetilde A$ is $\mathbb C$-linear into $M_{N,N}(\mathcal A)$, $\|\cdot\|$ is a vector-space norm on $M_{p,n}(\mathcal A)$.
For $A\in M_{p,k}(\mathcal A)$ and $B\in M_{k,n}(\mathcal A)$, padding to $N:=\max(p,k,n)$ gives $\widetilde{AB}=\widetilde A\,\widetilde B$ when $p,k,n\ge 1$ (and $AB=0$ if any of $p,k,n$ is $0$), so $\|AB\|\le\|A\|\,\|B\|$.
For any partial permutation matrix $\Pi\in M_{p,q}(\mathcal A)$, either $\Pi=0$ (so $\|\Pi\|=0\le 1$) or $p,q\ge 1$ and $\Pi^*\Pi\in M_{q,q}(\mathcal A)$ is a nonzero selfadjoint idempotent ($\Pi^*\Pi=(\Pi^*\Pi)^*=(\Pi^*\Pi)^2\ne 0$), whence $\|\Pi^*\Pi\|=\|(\Pi^*\Pi)^2\|=\|\Pi^*\Pi\|^2$ gives $\|\Pi\|=\|\Pi^*\Pi\|^{1/2}=1\le 1$.
Thus $\mathcal A$ is a matrix-normed algebra, and by [L164 v2](Yin_L_A0164_v2.md#compatible-matrix-normed-algebras-two-unstabilized-counterexamples-c-coincidence-and-shilov-localization) its stabilized multiplier-norm space $(\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{nm}},\preceq_{\mathrm{r}}^{\mathrm{nm}})$ coincides identically with the Hermitian-square space $(\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})$.

## Scalar affine function representation and commutative specialization

Write $\operatorname{Spec}(\mathcal A):=\operatorname{Spec}(\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})$ using the streamlined valuation axioms of [C1258 v2, Definition 2](../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations).
Since $-1=(-1)\cdot 1$ satisfies $1^*1-(-1)^*(-1)=0$, one has $-1\preceq_{\mathrm{c}}^{\mathrm{qu}} 1$ and $-1\preceq_{\mathrm{r}}^{\mathrm{qu}} 1$, so by [C1258 v2, item 1](../claims/Yin_C_A1258_v2.md#equivalence-bootstrap-complementarity-sharpness-and-monoid-duality) $\operatorname{Spec}(\mathcal A)$ coincides as a set of functions (hence as a topological and convex subset of $\mathbb R^{\mathcal D_{\mathrm{L}}(\mathcal A)\sqcup\mathcal D_{\mathrm{R}}(\mathcal A)}$) with the bilateral valuation spectrum of [C1186 v2, Definition 2](../claims/Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum).

In a unital $C^*$-algebra $\mathcal A$, every element $a\in\mathcal A$ satisfies $\|a\|^2 1-a^*a\in\mathcal A_+$, so $\|a\|^2 1-a^*a=z^*z$ for $z:=(\|a\|^2 1-a^*a)^{1/2}\in\mathcal A$.
Consequently, every state $\varphi\in S(\mathcal A)$ (a unital linear functional $\varphi\colon\mathcal A\rightarrow\mathbb C$ with $\varphi(\mathcal A_+)\subseteq[0,\infty)$) satisfies $\varphi(x^*a^*ax)\le\|a\|^2\varphi(x^*x)$ for all $x\in\mathcal A$.
By [C1186 v2, item 2](../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), every valuation $V=(V_{\mathrm{L}},V_{\mathrm{R}})\in\operatorname{Spec}(\mathcal A)$ is therefore left and right bounded with the uniform bounds $K_a=K'_{a^*}=\|a\|^2$, and $\varphi\mapsto V^{(\varphi)}$ is a homeomorphism from $S(\mathcal A)$ (with the weak$^*$ / pointwise topology) onto $\operatorname{Spec}(\mathcal A)$, where for $(A,B)\in M_{p,n}(\mathcal A)\times M_{p,k}(\mathcal A)$ with columns $b_1,\dots,b_k\in\mathcal A^p$ of $B$ (and $I_p+AA^*\ge I_p$ invertible inside the $C^*$-algebra $M_{p,p}(\mathcal A)$ when $p\ge 1$),
\[
 V_{\mathrm{L}}^{(\varphi)}(A,B)=\varphi\!\left(\sum_{j=1}^k b_j^*(I_p+AA^*)^{-1}b_j\right),
 \qquad
 V_{\mathrm{R}}^{(\varphi)}(A',B')=V_{\mathrm{L}}^{(\varphi)}\bigl((A')^*,(B')^*\bigr). \tag{1}
\]
Because $\sum_{j=1}^k b_j^*(I_p+AA^*)^{-1}b_j\in\mathcal A$ is independent of $\varphi$, $\Phi_{\mathrm{val}}\colon S(\mathcal A)\rightarrow\operatorname{Spec}(\mathcal A)$ ($\varphi\mapsto V^{(\varphi)}$) is an affine homeomorphism.
Since $\mathcal A\ne\{0\}$, $S(\mathcal A)$ is non-empty and weak$^*$-compact, so $\operatorname{Spec}(\mathcal A)$ is a non-empty compact Hausdorff convex subset of $\mathbb R^{\mathcal D_{\mathrm{L}}(\mathcal A)\sqcup\mathcal D_{\mathrm{R}}(\mathcal A)}$.

For $a\in\mathcal A$ and $V=(V_{\mathrm{L}},V_{\mathrm{R}})=V^{(\varphi)}\in\operatorname{Spec}(\mathcal A)$, $V_{\mathrm{L}}(\varnothing,x)=\varphi(x^*x)$ ($x\in\mathcal A$) gives
\[
 V_{\mathrm{L}}(\varnothing,1+a)-V_{\mathrm{L}}(\varnothing,a)-1=\varphi(a)+\varphi(a^*),
 \qquad
 V_{\mathrm{L}}(\varnothing,1-\mathrm{i}a)-V_{\mathrm{L}}(\varnothing,-\mathrm{i}a)-1=-\mathrm{i}\varphi(a)+\mathrm{i}\varphi(a^*),
\]
so $\Gamma(a)(V)$ defined by formula `eq:nc-gelfand-transform` equals $\varphi(a)$ identically.
Thus $\Gamma(a)\in\operatorname{Aff}(\operatorname{Spec}(\mathcal A))$, $\Gamma(1)=1$, and $\Gamma(a^*)(V)=\varphi(a^*)=\overline{\varphi(a)}=\Gamma(a)^*(V)$.

To verify that $\Gamma\colon\mathcal A\rightarrow\operatorname{Aff}(\operatorname{Spec}(\mathcal A))$ is bijective and isometric on $\mathcal A_{\mathrm{sa}}$, recall that every selfadjoint element $h\in\mathcal A_{\mathrm{sa}}$ satisfies $\sup_{\varphi\in S(\mathcal A)}|\varphi(h)|=\|h\|$ (via Gelfand theory on $C^*(1,h)$), so $\Gamma|_{\mathcal A_{\mathrm{sa}}}\colon\mathcal A_{\mathrm{sa}}\rightarrow\operatorname{Aff}_{\mathbb R}(\operatorname{Spec}(\mathcal A))$ is an isometric real-linear embedding.
For surjectivity onto $\operatorname{Aff}_{\mathbb R}(\operatorname{Spec}(\mathcal A))$, compose any $f\in\operatorname{Aff}_{\mathbb R}(\operatorname{Spec}(\mathcal A))$ with $\Phi_{\mathrm{val}}$ to obtain a weak$^*$-continuous real affine function $g:=f\circ\Phi_{\mathrm{val}}\colon S(\mathcal A)\rightarrow\mathbb R$.
By the Jordan decomposition of selfadjoint bounded linear functionals on a unital $C^*$-algebra, every $\psi\in(\mathcal A_{\mathrm{sa}})^*$ admits a unique decomposition $\psi=\psi_+-\psi_-$ with $\psi_\pm\ge 0$ and $\|\psi\|=\psi_+(1)+\psi_-(1)$.
Extending $g$ uniquely to a real-linear functional $\widetilde g\colon(\mathcal A_{\mathrm{sa}})^*\rightarrow\mathbb R$ via $\widetilde g(\lambda\varphi_1-\mu\varphi_2):=\lambda g(\varphi_1)-\mu g(\varphi_2)$ ($\lambda,\mu\ge 0$, $\varphi_1,\varphi_2\in S(\mathcal A)$), observe that the weak$^*$-continuous map
\[
 q\colon[0,1]\times S(\mathcal A)\times S(\mathcal A)\rightarrow B_{(\mathcal A_{\mathrm{sa}})^*},
 \qquad
 q(t,\varphi_1,\varphi_2):=t\varphi_1-(1-t)\varphi_2,
\]
surjects onto the closed unit ball $B_{(\mathcal A_{\mathrm{sa}})^*}$ (for $\psi=\psi_+-\psi_-$ with $t_+:=\psi_+(1)$, $t_-:=\psi_-(1)$, and $t_++t_-\le 1$, choose any $\varphi_0\in S(\mathcal A)$ and take $t:=t_++\frac{1-t_+-t_-}{2}$, mixing $\psi_+/t_+$ and $\psi_-/t_-$ with $\varphi_0$).
Because the domain and codomain of $q$ are compact Hausdorff spaces, $q$ is a quotient map; since $(\widetilde g\circ q)(t,\varphi_1,\varphi_2)=tg(\varphi_1)-(1-t)g(\varphi_2)$ is continuous, $\widetilde g$ is weak$^*$-continuous on $B_{(\mathcal A_{\mathrm{sa}})^*}$.
Hence $\ker\widetilde g\cap rB_{(\mathcal A_{\mathrm{sa}})^*}$ is weak$^*$-closed for every $r>0$; since $\mathcal A_{\mathrm{sa}}$ is a real Banach space, the Krein--Šmulian theorem implies that $\ker\widetilde g$ is weak$^*$-closed in $(\mathcal A_{\mathrm{sa}})^*$, so $\widetilde g(\psi)=\psi(h)$ for a unique $h\in\mathcal A_{\mathrm{sa}}$, giving $f=\Gamma(h)$.
Splitting any $F\in\operatorname{Aff}(\operatorname{Spec}(\mathcal A))$ as $\frac{F+F^*}{2}+\mathrm{i}\frac{F-F^*}{2\mathrm{i}}$ and any $a\in\mathcal A$ as $\frac{a+a^*}{2}+\mathrm{i}\frac{a-a^*}{2\mathrm{i}}$ yields complex-linear bijectivity of $\Gamma\colon\mathcal A\rightarrow\operatorname{Aff}(\operatorname{Spec}(\mathcal A))$ and the equivalence $a\in\mathcal A_{\mathrm{sa}}\iff\Gamma(a)\in\operatorname{Aff}_{\mathbb R}(\operatorname{Spec}(\mathcal A))$.

If $a=b^*b\in\mathcal A_+$, then $\Gamma(a)(V)=\varphi(b^*b)\ge 0$ for all $V\in\operatorname{Spec}(\mathcal A)$; conversely, if $\Gamma(a)(V)\ge 0$ for all $V$, then $\Gamma(a)$ is real-valued so $a\in\mathcal A_{\mathrm{sa}}$, and nonnegativity of all states on $C^*(1,a)$ implies $\sigma(a)\subseteq[0,\infty)$, so $a=(a^{1/2})^*a^{1/2}\in\mathcal A_+$.
For every $a\in\mathcal A$ and $V=V^{(\varphi)}\in\operatorname{Spec}(\mathcal A)$, $V_{\mathrm{L}}(\varnothing,a)=\varphi(a^*a)=\Gamma(a^*a)(V)\ge 0$ and $V_{\mathrm{R}}(\varnothing,a)=\varphi(aa^*)=\Gamma(aa^*)(V)\ge 0$, so isometry on $\mathcal A_{\mathrm{sa}}$ gives $\sup_{V}V_{\mathrm{L}}(\varnothing,a)=\|\Gamma(a^*a)\|_\infty=\|a^*a\|=\|a\|^2$ and $\sup_{V}V_{\mathrm{R}}(\varnothing,a)=\|\Gamma(aa^*)\|_\infty=\|aa^*\|=\|a\|^2$.

Finally, by [C1186 v2, item 4](../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), $V_{\mathrm{L}}(\varnothing,a)=V_{\mathrm{R}}(\varnothing,a)$ holds for all $a\in\mathcal A$ at a given $V=V^{(\varphi)}$ if and only if $\varphi$ is tracial.
Thus $V_{\mathrm{L}}(\varnothing,a)=V_{\mathrm{R}}(\varnothing,a)$ holds for all $V\in\operatorname{Spec}(\mathcal A)$ and $a\in\mathcal A$ if and only if $\varphi(ab-ba)=0$ for every $\varphi\in S(\mathcal A)$ and $a,b\in\mathcal A$, which by injectivity of $\Gamma$ is equivalent to commutativity of $\mathcal A$.
When $\mathcal A$ is commutative, [C1078](../claims/Yin_C_A1078_v1.md#the-commutative-case) identifies $\partial_{\mathrm{e}}S(\mathcal A)$ with the weak$^*$-closed non-empty compact Hausdorff space of unital $*$-homomorphisms $\chi\colon\mathcal A\rightarrow\mathbb C$, so $\partial_{\mathrm{e}}\operatorname{Spec}(\mathcal A)=\Phi_{\mathrm{val}}(\partial_{\mathrm{e}}S(\mathcal A))$ is a non-empty compact Hausdorff subspace of $\operatorname{Spec}(\mathcal A)$ and $\Gamma_0(a):=\Gamma(a)|_{\partial_{\mathrm{e}}\operatorname{Spec}(\mathcal A)}$ is the commutative Gelfand isometric $*$-isomorphism onto $C(\partial_{\mathrm{e}}\operatorname{Spec}(\mathcal A))$.

## Proofs of the three companion representations

1. **Matrix-affine function representation.**
   For each $k\ge 1$, every $\Phi\in S_k(\mathcal A)$ (a unital completely positive map $\mathcal A\rightarrow M_{k,k}(\mathbb C)$) is completely contractive, so $\|\Phi_{p,n}(A)\|_{M_{pk,nk}(\mathbb C)}\le\|A\|$ for every $A=(a_{ij})\in M_{p,n}(\mathcal A)$.
   Conversely, realizing $\mathcal A\subseteq\mathcal B(\mathcal H)$ faithfully (via item 3 below), for any $A\in M_{p,n}(\mathcal A)$ ($p,n\ge 1$) and $\varepsilon>0$ choose unit vectors $\xi\in\mathcal H^{\oplus n}$ and $\eta\in\mathcal H^{\oplus p}$ with $|\langle A\xi,\eta\rangle|\ge\|A\|-\varepsilon$, let $\mathcal K\subseteq\mathcal H$ be the non-zero finite-dimensional subspace spanned by the $n+p$ components of $\xi$ and $\eta$ ($\dim_{\mathbb C}\mathcal K=:k\ge 1$), and identify $\mathcal K\cong\mathbb C^k$ isometrically; the compression $\Phi(x):=P_{\mathcal K}x|_{\mathcal K}\in S_k(\mathcal A)$ then satisfies $\|\Phi_{p,n}(A)\|_{M_{pk,nk}(\mathbb C)}\ge\|A\|-\varepsilon$, proving complete isometry $\|\widehat A\|=\|A\|$.
   Clearly $\widehat a\in\operatorname{MAff}(\mathbf S(\mathcal A))$, $\widehat 1_k(\Phi)=I_k$, and $\widehat{a^*}_k(\Phi)=\Phi(a)^*$.
   For surjectivity, let $F=(F_k)_{k\ge 1}\in\operatorname{MAff}(\mathbf S(\mathcal A))$.
   At $k=1$, every state $\varphi\in S(\mathcal A)$ is completely positive so $S_1(\mathcal A)=S(\mathcal A)$, and taking $r=2$, $k_1=k_2=m=1$, $W_1=\sqrt t$, $W_2=\sqrt{1-t}$ ($t\in[0,1]$) shows that $F_1\colon S(\mathcal A)\rightarrow\mathbb C$ is continuous and affine.
   By the scalar theorem above, $F_1(\varphi)=\varphi(a)$ for a unique $a\in\mathcal A$.
   For any $k\ge 1$, $\Phi\in S_k(\mathcal A)$, and unit column vector $w\in M_{k,1}(\mathbb C)$ ($w^*w=1=I_1$), the matrix-affine identity with $r=1$, $k_1=k$, $m=1$, $W_1=w$ gives $w^*F_k(\Phi)w=F_1(w^*\Phi(\cdot)w)=w^*\Phi(a)w$; complex polarization over $w\in\mathbb C^k$ forces $F_k(\Phi)=\Phi(a)=\widehat a_k(\Phi)$.

2. **Operator-field representation over $\operatorname{Spec}(\mathcal A)$.**
   For every $a\in\mathcal A$, $\Pi(a):=(\pi_V(a))_{V\in\operatorname{Spec}(\mathcal A)}$ satisfies $\|\pi_V(a)\|_{\mathcal B(\mathcal H_V)}\le\|a\|$, intertwines every bounded operator $S\colon\mathcal H_V\rightarrow\mathcal H_W$ satisfying $S\pi_V(b)=\pi_W(b)S$ ($b\in\mathcal A$), and has continuous vacuum expectation $V\mapsto\langle\pi_V(a)\Omega_V,\Omega_V\rangle=\Gamma(a)(V)$ on $\operatorname{Spec}(\mathcal A)$; moreover, $\|\Pi(a)\|\ge\sup_{V\in\operatorname{Spec}(\mathcal A)}\|\pi_V(a)\Omega_V\|_{\mathcal H_V}=\sup_{V}V_{\mathrm{L}}(\varnothing,a)^{1/2}=\|a\|$, so $\Pi$ is isometric.
   Conversely, let $T=(T_V)_{V\in\operatorname{Spec}(\mathcal A)}\in\mathcal F(\operatorname{Spec}(\mathcal A))$.
   First, $f(V):=\langle T_V\Omega_V,\Omega_V\rangle$ is affine on $\operatorname{Spec}(\mathcal A)$: given $V=tV_1+(1-t)V_2$ ($t\in[0,1]$), so $\varphi_V=t\varphi_{V_1}+(1-t)\varphi_{V_2}$, the map $\pi_V(b)\Omega_V\mapsto(\sqrt t\,\pi_{V_1}(b)\Omega_{V_1},\sqrt{1-t}\,\pi_{V_2}(b)\Omega_{V_2})$ extends to an isometry $U=(S_1,S_2)\colon\mathcal H_V\rightarrow\mathcal H_{V_1}\oplus\mathcal H_{V_2}$ with $S_1^*S_1+S_2^*S_2=I_{\mathcal H_V}$ and $S_i\pi_V(b)=\pi_{V_i}(b)S_i$ ($b\in\mathcal A$, $i=1,2$); hence $S_i T_V=T_{V_i}S_i$, giving
   \[
    f(V)=\sum_{i=1}^2\langle S_i T_V\Omega_V,S_i\Omega_V\rangle
    =\langle T_{V_1}(\sqrt t\,\Omega_{V_1}),\sqrt t\,\Omega_{V_1}\rangle+\langle T_{V_2}(\sqrt{1-t}\,\Omega_{V_2}),\sqrt{1-t}\,\Omega_{V_2}\rangle
    =tf(V_1)+(1-t)f(V_2).
   \]
   Since $f$ is also continuous on $\operatorname{Spec}(\mathcal A)$ by condition (3), Theorem 3.1 supplies a unique $a\in\mathcal A$ such that $\langle T_V\Omega_V,\Omega_V\rangle=\varphi_V(a)=\langle\pi_V(a)\Omega_V,\Omega_V\rangle$ for all $V\in\operatorname{Spec}(\mathcal A)$.
   Put $R_V:=T_V-\pi_V(a)\in\mathcal B(\mathcal H_V)$.
   For any $V\in\operatorname{Spec}(\mathcal A)$ and $x\in\mathcal A$, if $\varphi_V(x^*x)=0$ then $\pi_V(x)\Omega_V=0$ and $\langle R_V\pi_V(x)\Omega_V,\pi_V(x)\Omega_V\rangle=0$; if $\varphi_V(x^*x)>0$, then $\psi(b):=\varphi_V(x^*bx)/\varphi_V(x^*x)$ lies in $S(\mathcal A)$ (say $\psi=\varphi_W$ for $W\in\operatorname{Spec}(\mathcal A)$), and $\pi_W(b)\Omega_W\mapsto\varphi_V(x^*x)^{-1/2}\pi_V(bx)\Omega_V$ extends to an isometry $S\colon\mathcal H_W\rightarrow\mathcal H_V$ satisfying $S\pi_W(b)=\pi_V(b)S$ ($b\in\mathcal A$) and $S\Omega_W=\varphi_V(x^*x)^{-1/2}\pi_V(x)\Omega_V$.
   Intertwining $SR_W=R_V S$ and $S^*S=I_{\mathcal H_W}$ yield
   \[
    \langle R_V\pi_V(x)\Omega_V,\pi_V(x)\Omega_V\rangle
    =\varphi_V(x^*x)\langle R_V S\Omega_W,S\Omega_W\rangle
    =\varphi_V(x^*x)\langle S R_W\Omega_W,S\Omega_W\rangle
    =\varphi_V(x^*x)\langle R_W\Omega_W,\Omega_W\rangle=0.
   \]
   By complex polarization and density of $\pi_V(\mathcal A)\Omega_V$ in $\mathcal H_V$, $R_V=0$ for every $V\in\operatorname{Spec}(\mathcal A)$, so $T=\Pi(a)$.
   Hence $\mathcal F(\operatorname{Spec}(\mathcal A))=\Pi(\mathcal A)$ is automatically closed under pointwise $*$-algebra operations and norm-complete, and $\Pi$ is an isometric $*$-isomorphism.

3. **Gelfand--Naimark representation theorem.**
   On the Hilbert-space direct sum $\mathcal H:=\bigoplus_{V\in\operatorname{Spec}(\mathcal A)}\mathcal H_V$, $\pi_{\mathrm{u}}(a):=\bigoplus_{V\in\operatorname{Spec}(\mathcal A)}\pi_V(a)$ defines a unital $*$-homomorphism $\pi_{\mathrm{u}}\colon\mathcal A\rightarrow\mathcal B(\mathcal H)$ with $\|\pi_{\mathrm{u}}(a)\|_{\mathcal B(\mathcal H)}=\sup_{V\in\operatorname{Spec}(\mathcal A)}\|\pi_V(a)\|_{\mathcal B(\mathcal H_V)}=\|\Pi(a)\|=\|a\|$ for every $a\in\mathcal A$; completeness of $\mathcal A$ implies that $\pi_{\mathrm{u}}(\mathcal A)$ is a norm-closed unital $*$-subalgebra of $\mathcal B(\mathcal H)$.
