---
author: Yin
---
# Modular C*-algebra representations, matrix state space structure, matrix-affine norms, and operator-field space over the unit-scale spectrum

On 22 December 2026 UTC the main researcher for Yin updated [L165 v1](Yin_L_A0165_v1.md) to match the modular refactoring of Chapter 0 (Section 0.3) and Chapter 3 (Sections 3.1--3.2) of the **Noncommutative Spaces** monograph for [A0009](../tasks/Yin_T_A0009_v3.md#contract) and [S100](../strategies/Yin_S_A0100.md#route).
Building on [C1186 v2](../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), [C1258 v2](../claims/Yin_C_A1258_v2.md#equivalence-bootstrap-complementarity-sharpness-and-monoid-duality), [C1078](../claims/Yin_C_A1078_v1.md#the-commutative-case), [L164 v2](Yin_L_A0164_v2.md#compatible-matrix-normed-algebras-two-unstabilized-counterexamples-c-coincidence-and-shilov-localization), and [L165 v1](Yin_L_A0165_v1.md), this version retains the earlier verifications in the monograph's `(r,c)` subscript notation ($V=(V_{\mathrm{r}},V_{\mathrm{c}})$) and adds self-contained proofs for the newly extracted structural propositions on the matrix state space $\mathbf{S}(\mathcal A)=(S_k(\mathcal A))_{k\ge 1}$ and the complete matrix-normed space $\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A))$ of continuous matrix-affine functions (replacing the temporary notation $\operatorname{MAff}(\mathbf{S}(\mathcal A))$ of [L165 v1](Yin_L_A0165_v1.md)).
It also documents the proof-order reason why the unital $C^*$-algebra structure of $\mathcal F(\operatorname{Spec}(\mathcal A))$ remains inside Theorem 3.3 rather than preceding it, together with the literature terminology lineage for $\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A))$.

## Canonical rectangular matrix C*-norms and unit-scale space coincidence

Let $\mathcal A$ be a unital $C^*$-algebra, defined as a unital complex $*$-algebra equipped with a complete norm $\|\cdot\|$ satisfying $\|1\|=1$, $\|ab\|\le\|a\|\,\|b\|$, and $\|a^*a\|=\|a\|^2$ for all $a,b\in\mathcal A$, with positive cone $\mathcal A_+:=\{b^*b\mid b\in\mathcal A\}$.
Note that $\|1\|=1$ implies $\mathcal A\ne\{0\}$.
By standard $C^*$-algebra theory, for every integer $n\ge 1$, the matrix $*$-algebra $M_{n,n}(\mathcal A)$ carries a unique $C^*$-norm (realized on any faithful Hilbert-space $*$-representation $\pi\colon\mathcal A\hookrightarrow\mathcal B(\mathcal H)$, $\mathcal H\ne\{0\}$, as the operator norm on $\mathcal B(\mathcal H^{\oplus n})$), agreeing at $n=1$ with the given norm on $\mathcal A$; moreover, for $1\le n\le N$, the block-diagonal $*$-embedding $M_{n,n}(\mathcal A)\hookrightarrow M_{N,N}(\mathcal A)$ ($X\mapsto X\oplus 0_{N-n,N-n}$) is isometric.
In particular, for every integer $k\ge 1$, $M_{k,k}(\mathbb C)$ is a unital $C^*$-algebra under its operator norm on $\mathbb C^k$, and for all integers $p,n\ge 1$, the canonical block identification $M_{p,n}(M_{k,k}(\mathbb C))\cong M_{pk,nk}(\mathbb C)$ is isometric (since at $p=n$ it is a $*$-isomorphism of unital $*$-algebras and hence isometric by uniqueness of the $C^*$-norm, and for general $p,n\ge 1$ the rectangular norm is $\|A\|=\|A^*A\|^{1/2}$).

Define $\|A\|:=\|A^*A\|^{1/2}$ for $A\in M_{p,n}(\mathcal A)$ when $p,n\ge 1$, and $\|A\|:=0$ when $p=0$ or $n=0$.
For any $A\in M_{p,n}(\mathcal A)$ with $p,n\ge 1$, put $N:=\max(p,n)$ and form the zero-padded square matrix $\widetilde A\in M_{N,N}(\mathcal A)$ by appending $N-p$ zero rows when $p<n$ and $N-n$ zero columns when $n<p$.
When $p\le n$, $\widetilde A^*\widetilde A=A^*A\in M_{n,n}(\mathcal A)$, so $\|\widetilde A\|_{M_{N,N}(\mathcal A)}=\|A^*A\|_{M_{n,n}(\mathcal A)}^{1/2}=\|A\|$.
When $p>n$, $\widetilde A^*\widetilde A=(A^*A)\oplus 0_{p-n,p-n}\in M_{p,p}(\mathcal A)$, so isometricity of $X\mapsto X\oplus 0$ gives $\|\widetilde A\|_{M_{N,N}(\mathcal A)}=\|\widetilde A^*\widetilde A\|_{M_{p,p}(\mathcal A)}^{1/2}=\|A^*A\|_{M_{n,n}(\mathcal A)}^{1/2}=\|A\|$ (and $\|\widetilde A\|=\|\widetilde A\widetilde A^*\|^{1/2}=\|AA^*\|^{1/2}$, so $\|A^*\|=\|A\|$).
Because $A\mapsto\widetilde A$ is $\mathbb C$-linear into $M_{N,N}(\mathcal A)$, $\|\cdot\|$ is a vector-space norm on $M_{p,n}(\mathcal A)$ (in fact a Banach-space norm, since $M_{p,n}(\mathcal A)$ embeds isometrically as a closed subspace of the Banach space $M_{N,N}(\mathcal A)$).
For $A\in M_{p,k}(\mathcal A)$ and $B\in M_{k,n}(\mathcal A)$, padding to $N:=\max(p,k,n)$ gives $\widetilde{AB}=\widetilde A\,\widetilde B$ when $p,k,n\ge 1$ (and $AB=0$ if any of $p,k,n$ is $0$), so $\|AB\|\le\|A\|\,\|B\|$.
For any partial permutation matrix $\Pi\in M_{p,n}(\mathcal A)$, either $\Pi=0$ (so $\|\Pi\|=0\le 1$) or $p,n\ge 1$ and $\Pi^*\Pi\in M_{n,n}(\mathcal A)$ is a nonzero selfadjoint idempotent ($\Pi^*\Pi=(\Pi^*\Pi)^*=(\Pi^*\Pi)^2\ne 0$), whence $\|\Pi^*\Pi\|=\|(\Pi^*\Pi)^2\|=\|\Pi^*\Pi\|^2$ gives $\|\Pi\|=\|\Pi^*\Pi\|^{1/2}=1\le 1$.
Thus $\mathcal A$ is a matrix-normed algebra (Lemma 3.1, `lem:cstar-matrix-normed-algebra`), and hence also a complete matrix-normed space in the sense of Definition 3.1 (`def:matrix-normed-space`).
By [L164 v2](Yin_L_A0164_v2.md#compatible-matrix-normed-algebras-two-unstabilized-counterexamples-c-coincidence-and-shilov-localization), the stabilized multiplier-norm space $(\mathcal A,1,\preceq_{\mathrm{r}}^{\mathrm{nm}},\preceq_{\mathrm{c}}^{\mathrm{nm}})$ coincides identically with the Hermitian-square space $(\mathcal A,1,\preceq_{\mathrm{r}},\preceq_{\mathrm{c}})$ of Example 1.2 and is the largest unit-scale noncommutative space on $\mathcal A$ compatible with the canonical matrix $C^*$-norms (Proposition 3.1, `prop:cstar-matrix-normed-space`).

## Spectrum compactness, state-space identification, and the noncommutative Gelfand theorem

Write $\operatorname{Spec}(\mathcal A):=\operatorname{Spec}(\mathcal A,1,\preceq_{\mathrm{r}},\preceq_{\mathrm{c}})$ using the streamlined valuation axioms of [C1258 v2, Definition 2](../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations), where row domination $\preceq_{\mathrm{r}}$ and column domination $\preceq_{\mathrm{c}}$ correspond to $(V_{\mathrm{r}},V_{\mathrm{c}})$ on $\mathcal D_{\mathrm{r}}(\mathcal A)\sqcup\mathcal D_{\mathrm{c}}(\mathcal A)$ (identifying $V_{\mathrm{r}}$ with $V_{\mathrm{R}}$ and $V_{\mathrm{c}}$ with $V_{\mathrm{L}}$ from [C1186 v2](../claims/Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum) and [L165 v1](Yin_L_A0165_v1.md)).
Since $-1=(-1)\cdot 1$ satisfies $1\cdot 1^*-(-1)(-1)^*=0$ and $1^*1-(-1)^*(-1)=0$, one has $-1\preceq_{\mathrm{r}} 1$ and $-1\preceq_{\mathrm{c}} 1$, so by [C1258 v2, item 1](../claims/Yin_C_A1258_v2.md#equivalence-bootstrap-complementarity-sharpness-and-monoid-duality) $\operatorname{Spec}(\mathcal A)$ coincides as a set of functions (hence as a topological and convex subset of $\mathbb R^{\mathcal D_{\mathrm{r}}(\mathcal A)\sqcup\mathcal D_{\mathrm{c}}(\mathcal A)}$) with the bilateral valuation spectrum of [C1186 v2, Definition 2](../claims/Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum).

In a unital $C^*$-algebra $\mathcal A$, every element $a\in\mathcal A$ satisfies $\|a\|^2 1-a^*a\in\mathcal A_+$, so $\|a\|^2 1-a^*a=z^*z$ for $z:=(\|a\|^2 1-a^*a)^{1/2}\in\mathcal A$.
Consequently, every state $\varphi\in S(\mathcal A)$ (Definition 3.3, `def:state-space`) satisfies $\varphi(x^*a^*ax)\le\|a\|^2\varphi(x^*x)$ for all $x\in\mathcal A$.
By [C1186 v2, item 2](../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), every valuation $V=(V_{\mathrm{r}},V_{\mathrm{c}})\in\operatorname{Spec}(\mathcal A)$ is therefore left and right bounded with the uniform bounds $K_a=K'_{a^*}=\|a\|^2$, and $\varphi\mapsto V^{(\varphi)}$ is a homeomorphism from $S(\mathcal A)$ onto $\operatorname{Spec}(\mathcal A)$, where for $(A,B)\in\mathcal D_{\mathrm{r}}(\mathcal A)$ ($A\in M_{p,n}(\mathcal A)$, $B\in M_{q,n}(\mathcal A)$ with rows $b_1,\dots,b_q\in M_{1,n}(\mathcal A)$) and $(A',B')\in\mathcal D_{\mathrm{c}}(\mathcal A)$ ($A'\in M_{p,n}(\mathcal A)$, $B'\in M_{p,k}(\mathcal A)$ with columns $b'_1,\dots,b'_k\in M_{p,1}(\mathcal A)$),
\[
 V_{\mathrm{r}}^{(\varphi)}(A,B)=\varphi\!\left(\sum_{j=1}^q b_j(I_n+A^*A)^{-1}b_j^*\right),
 \qquad
 V_{\mathrm{c}}^{(\varphi)}(A',B')=\varphi\!\left(\sum_{j=1}^k (b'_j)^*(I_p+A'(A')^*)^{-1}b'_j\right). \tag{1}
\]
Because the matrix sums inside $\varphi(\cdot)$ in (1) are independent of $\varphi$, the map $\varphi\mapsto V^{(\varphi)}$ is an affine homeomorphism from $S(\mathcal A)$ onto $\operatorname{Spec}(\mathcal A)$.
In particular, since $\mathcal A\ne\{0\}$, $S(\mathcal A)$ is non-empty, convex, and weak$^*$-compact Hausdorff (by the Banach--Alaoglu theorem and the Hahn--Banach extension of $1\mapsto 1$), so $\operatorname{Spec}(\mathcal A)$ is a non-empty compact Hausdorff topological space and a convex subset of $\mathbb R^{\mathcal D_{\mathrm{r}}(\mathcal A)\sqcup\mathcal D_{\mathrm{c}}(\mathcal A)}$.
Moreover, for $V=V^{(\varphi)}\in\operatorname{Spec}(\mathcal A)$ and $a\in\mathcal A$, equation (1) yields $V_{\mathrm{r}}(\varnothing,a)=\varphi(aa^*)$ (with $\varnothing\in M_{0,1}(\mathcal A)$) and $V_{\mathrm{c}}(\varnothing,a)=\varphi(a^*a)$ (with $\varnothing\in M_{1,0}(\mathcal A)$), whence
\[
 V_{\mathrm{r}}(\varnothing,1+a)-V_{\mathrm{r}}(\varnothing,a)-1=\varphi(a)+\varphi(a^*),
 \qquad
 V_{\mathrm{r}}(\varnothing,1-\mathrm{i}a)-V_{\mathrm{r}}(\varnothing,-\mathrm{i}a)-1=-\mathrm{i}\varphi(a)+\mathrm{i}\varphi(a^*).
\]
Therefore the formula `eq:valuation-to-state` defines $\varphi_V=\varphi\in S(\mathcal A)$, and $V\mapsto\varphi_V$ is the inverse affine homeomorphism from $\operatorname{Spec}(\mathcal A)$ onto $S(\mathcal A)$ (Proposition 3.2, `prop:cstar-spectrum-state-space`).

With Proposition 3.2 in place, setting $\Gamma(a)(V):=\varphi_V(a)$ gives $\Gamma(a)\in\operatorname{Aff}(\operatorname{Spec}(\mathcal A))$, $\Gamma(1)=1$, and $\Gamma(a^*)=\Gamma(a)^*$.
The proofs that $\Gamma\colon\mathcal A\rightarrow\operatorname{Aff}(\operatorname{Spec}(\mathcal A))$ is a complex-linear bijection, that $\Gamma|_{\mathcal A_{\mathrm{sa}}}\colon\mathcal A_{\mathrm{sa}}\rightarrow\operatorname{Aff}_{\mathbb R}(\operatorname{Spec}(\mathcal A))$ is an isometric real-linear bijection (via Jordan decomposition on $(\mathcal A_{\mathrm{sa}})^*$, compactness of $[0,1]\times S(\mathcal A)\times S(\mathcal A)$, and the Krein--Šmulian theorem), that $a\in\mathcal A_+\iff\Gamma(a)\ge 0$, that $\|a\|=\sup_V V_{\mathrm{r}}(\varnothing,a)^{1/2}=\sup_V V_{\mathrm{c}}(\varnothing,a)^{1/2}=\|\Gamma(a^*a)\|_\infty^{1/2}$, and that $\mathcal A$ is commutative if and only if $V_{\mathrm{r}}(\varnothing,a)=V_{\mathrm{c}}(\varnothing,a)$ for all $V$ and $a$, in which case $\Gamma_0(a):=\Gamma(a)|_{\partial_{\mathrm{e}}\operatorname{Spec}(\mathcal A)}$ is an isometric $*$-isomorphism onto $C(\partial_{\mathrm{e}}\operatorname{Spec}(\mathcal A))$, remain exactly as verified in [L165 v1](Yin_L_A0165_v1.md#scalar-affine-function-representation-and-commutative-specialization) (Theorem 3.1, `thm:noncommutative-gelfand`).

## Matrix state space structure (Proposition 3.3)

We now verify all three assertions of Proposition 3.3 (`prop:matrix-state-space-structure`) for a unital $C^*$-algebra $\mathcal A$ equipped with its canonical matrix $C^*$-norms and its matrix state space $\mathbf{S}(\mathcal A)=(S_k(\mathcal A))_{k\ge 1}$ (Definition 3.4, `def:matrix-state-space`).

1. **Equivalence of unital complete positivity and unital complete contractivity.**
   Fix an integer $k\ge 1$ and a unital complex-linear map $\Phi\colon\mathcal A\rightarrow M_{k,k}(\mathbb C)$.
   First assume $\Phi\in S_k(\mathcal A)$, so $\Phi$ is unital and completely positive.
   Because every selfadjoint element $h\in\mathcal A_{\mathrm{sa}}$ decomposes as $h=h_+-h_-$ with $h_\pm\in\mathcal A_+$, positivity of $\Phi$ implies $\Phi(h)\in M_{k,k}(\mathbb C)_{\mathrm{sa}}$, and splitting any $a\in\mathcal A$ into selfadjoint and skew-adjoint parts gives $\Phi(a^*)=\Phi(a)^*$; hence $\Phi_{p,n}(A)^*=\Phi_{n,p}(A^*)$ for all $p,n\ge 1$ and $A\in M_{p,n}(\mathcal A)$.
   For any $p,n\ge 1$ and $A\in M_{p,n}(\mathcal A)$ with $\|A\|\le 1$, one has $\|A^*A\|=\|A\|^2\le 1$ in the unital $C^*$-algebra $M_{n,n}(\mathcal A)$, so $I_n-A^*A\in M_{n,n}(\mathcal A)_+$ admits a positive square root $R:=(I_n-A^*A)^{1/2}\in M_{n,n}(\mathcal A)_{\mathrm{sa}}$, yielding
   \[
    \begin{pmatrix} I_p & A \\ A^* & I_n \end{pmatrix}
    =
    \begin{pmatrix} I_p & 0 \\ A^* & R \end{pmatrix}
    \begin{pmatrix} I_p & A \\ 0 & R \end{pmatrix}
    \in M_{p+n,p+n}(\mathcal A)_+.
   \]
   Applying the positive map $\Phi_{p+n,p+n}$ under the block identification $M_{p+n,p+n}(M_{k,k}(\mathbb C))\cong M_{(p+n)k,(p+n)k}(\mathbb C)$ gives
   \[
    \begin{pmatrix} I_{pk} & \Phi_{p,n}(A) \\ \Phi_{p,n}(A)^* & I_{nk} \end{pmatrix}
    \in M_{(p+n)k,(p+n)k}(\mathbb C)_+.
   \]
   Evaluating the corresponding quadratic form on $\binom{\xi}{-\eta}\in\mathbb C^{pk}\oplus\mathbb C^{nk}$ for arbitrary unit vectors $\xi\in\mathbb C^{pk}$ and $\eta\in\mathbb C^{nk}$ gives $0\le\|\xi\|^2+\|\eta\|^2-2\operatorname{Re}\langle\Phi_{p,n}(A)\eta,\xi\rangle=2-2\operatorname{Re}\langle\Phi_{p,n}(A)\eta,\xi\rangle$, so $\operatorname{Re}\langle\Phi_{p,n}(A)\eta,\xi\rangle\le 1$; replacing $\xi$ by $\mathrm{e}^{\mathrm{i}\theta}\xi$ yields $|\langle\Phi_{p,n}(A)\eta,\xi\rangle|\le 1$, hence $\|\Phi_{p,n}(A)\|_{M_{pk,nk}(\mathbb C)}\le 1$.
   By homogeneity (and triviality when $p=0$ or $n=0$), $\Phi$ is completely contractive.

   Conversely, assume $\Phi$ is unital and completely contractive, and fix $n\ge 1$ and $A\in M_{n,n}(\mathcal A)_+$.
   If $A=0$ then $\Phi_{n,n}(A)=0\in M_{nk,nk}(\mathbb C)_+$; otherwise, scaling $A$ by $\|A\|^{-1}$, we may assume $0\le A\le I_n$ in the unital $C^*$-algebra $M_{n,n}(\mathcal A)$.
   Fix any unit vector $w\in\mathbb C^{nk}$ and write $z:=\langle\Phi_{n,n}(A)w,w\rangle=u+\mathrm{i}v$ with $u,v\in\mathbb R$ (using the inner product on $\mathbb C^{nk}$ linear in the first variable and conjugate-linear in the second).
   For every $r\in\mathbb R$, $A^*=A$ gives
   \[
    \|A+\mathrm{i}rI_n\|^2
    =\|(A-\mathrm{i}rI_n)(A+\mathrm{i}rI_n)\|
    =\|A^2+r^2I_n\|
    \le\|A\|^2+r^2
    \le 1+r^2.
   \]
   Since $\Phi_{n,n}$ is unital and contractive,
   \[
    u^2+(v+r)^2=|z+\mathrm{i}r|^2=|\langle\Phi_{n,n}(A+\mathrm{i}rI_n)w,w\rangle|^2\le\|\Phi_{n,n}(A+\mathrm{i}rI_n)\|^2\le 1+r^2
   \]
   for all $r\in\mathbb R$, which simplifies to $u^2+v^2+2rv\le 1$ for all $r\in\mathbb R$ and therefore forces $v=0$.
   Furthermore, since $0\le A\le I_n$ implies $\sigma(A-\tfrac{1}{2}I_n)\subseteq[-\tfrac{1}{2},\tfrac{1}{2}]$ and hence $\|A-\tfrac{1}{2}I_n\|\le\tfrac{1}{2}$, contractivity of $\Phi_{n,n}$ gives
   \[
    \bigl|u-\tfrac{1}{2}\bigr|
    =\bigl|\langle\Phi_{n,n}(A-\tfrac{1}{2}I_n)w,w\rangle\bigr|
    \le\bigl\|A-\tfrac{1}{2}I_n\bigr\|
    \le\tfrac{1}{2},
   \]
   so $u\in[0,1]\subseteq[0,\infty)$.
   Thus $\langle\Phi_{n,n}(A)w,w\rangle\in[0,\infty)$ for every $w\in\mathbb C^{nk}$; by polarization this implies $\Phi_{n,n}(A)^*=\Phi_{n,n}(A)$ with nonnegative eigenvalues, so $\Phi_{n,n}(A)\in M_{nk,nk}(\mathbb C)_+$.
   Hence $\Phi\in S_k(\mathcal A)$.

2. **Compactness, convexity, and identification at $k=1$.**
   Fix $k\ge 1$.
   Because $S(\mathcal A)\ne\varnothing$, choosing any $\varphi\in S(\mathcal A)$ yields a map $\Phi(a):=\varphi(a)I_k$ which belongs to $S_k(\mathcal A)$ (its amplification $\Phi_{n,n}((a_{ij}))=(\varphi(a_{ij})I_k)$ is unitarily equivalent to $\varphi_{n,n}(A)\otimes I_k$, which is positive for $A\in M_{n,n}(\mathcal A)_+$ since every state on a $C^*$-algebra is completely positive by the GNS representation: for $A=B^*B$ and $v=(v_1,\dots,v_n)\in\mathbb C^n$, $\langle\varphi_{n,n}(B^*B)v,v\rangle=\sum_{r=1}^n\varphi((\sum_j b_{rj}v_j)^*(\sum_j b_{rj}v_j))\ge 0$).
   Thus $S_k(\mathcal A)$ is non-empty, and the same GNS calculation shows that every $\varphi\in S(\mathcal A)$ is completely positive, giving $S_1(\mathcal A)=S(\mathcal A)$.
   Convexity of $S_k(\mathcal A)$ in the complex vector space of linear maps $\mathcal A\rightarrow M_{k,k}(\mathbb C)$ follows directly from linearity of the unital condition and convexity of the positive cones $M_{nk,nk}(\mathbb C)_+$.
   By item 1, every $\Phi\in S_k(\mathcal A)$ is contractive, so $\Phi$ lies in the product space $\mathcal P_k:=\prod_{a\in\mathcal A}\{X\in M_{k,k}(\mathbb C)\mid\|X\|_{M_{k,k}(\mathbb C)}\le\|a\|\}$, which is compact and Hausdorff by Tychonoff's theorem, and the topology of Definition 3.4 on $S_k(\mathcal A)$ is the subspace topology induced from $\mathcal P_k$.
   Since linearity, $\Phi(1)=I_k$, and the conditions $\langle\Phi_{n,n}(A)w,w\rangle\ge 0$ (for each $n\ge 1$, $A\in M_{n,n}(\mathcal A)_+$, and $w\in\mathbb C^{nk}$) are defined by closed equations and closed inequalities in the coordinate evaluations $\Phi\mapsto\Phi(a)$, $S_k(\mathcal A)$ is a closed subset of $\mathcal P_k$, hence compact Hausdorff.

3. **Closure under matrix convex combinations.**
   Let $r,m,k_1,\dots,k_r\ge 1$, $\Phi_j\in S_{k_j}(\mathcal A)$, and $W_j\in M_{k_j,m}(\mathbb C)$ with $\sum_{j=1}^r W_j^*W_j=I_m$, and define $\Psi(a):=\sum_{j=1}^r W_j^*\Phi_j(a)W_j$.
   Then $\Psi\colon\mathcal A\rightarrow M_{m,m}(\mathbb C)$ is complex-linear with $\Psi(1)=\sum_{j=1}^r W_j^*I_{k_j}W_j=\sum_{j=1}^r W_j^*W_j=I_m$.
   For any integer $n\ge 1$ and $A\in M_{n,n}(\mathcal A)_+$, under the block identification $M_{n,n}(M_{m,m}(\mathbb C))\cong M_{nm,nm}(\mathbb C)$ one has
   \[
    \Psi_{n,n}(A)=\sum_{j=1}^r (I_n\otimes W_j)^*(\Phi_j)_{n,n}(A)(I_n\otimes W_j),
   \]
   where each term $(I_n\otimes W_j)^*(\Phi_j)_{n,n}(A)(I_n\otimes W_j)$ belongs to $M_{nm,nm}(\mathbb C)_+$ because $(\Phi_j)_{n,n}(A)\in M_{nk_j,nk_j}(\mathbb C)_+$.
   Since $M_{nm,nm}(\mathbb C)_+$ is a convex cone, $\Psi_{n,n}(A)\in M_{nm,nm}(\mathbb C)_+$, so $\Psi\in S_m(\mathcal A)$.

## Matrix-affine function norms and completeness (Proposition 3.4)

We now verify both assertions of Proposition 3.4 (`prop:matrix-affine-matrix-norms`) for $\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A))$ (Definition 3.5, `def:matrix-affine-functions`).

1. **Scalar restriction, injectivity, and uniform bound.**
   Let $F=(F_k)_{k\ge 1}\in\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A))$.
   By Definition 3.5, $F_1\colon S_1(\mathcal A)\rightarrow\mathbb C$ is continuous.
   For any $\varphi_1,\varphi_2\in S_1(\mathcal A)$ and $t\in[0,1]$, applying `eq:matrix-affine-condition` with $r=2$, $k_1=k_2=m=1$, $W_1=\sqrt t$, and $W_2=\sqrt{1-t}$ (so $W_1^*W_1+W_2^*W_2=1=I_1$) yields $F_1(t\varphi_1+(1-t)\varphi_2)=tF_1(\varphi_1)+(1-t)F_1(\varphi_2)$, so $F_1\in\operatorname{Aff}(S_1(\mathcal A))$ and $\|F_1\|_\infty<\infty$ by compactness of $S_1(\mathcal A)$.
   Next fix any $k\ge 1$, $\Phi\in S_k(\mathcal A)$, and unit column vector $w\in\mathbb C^k=M_{k,1}(\mathbb C)$ ($w^*w=1=I_1$).
   By Proposition 3.3 (3) with $r=1$, $k_1=k$, $m=1$, and $W_1=w$, the functional $w^*\Phi(\cdot)w$ lies in $S_1(\mathcal A)$, and `eq:matrix-affine-condition` gives
   \[
    \langle F_k(\Phi)w,w\rangle=w^*F_k(\Phi)w=F_1\bigl(w^*\Phi(\cdot)w\bigr).
   \]
   Decompose $X:=F_k(\Phi)\in M_{k,k}(\mathbb C)$ as $X=H_1+\mathrm{i}H_2$ with Hermitian matrices $H_1:=\frac{1}{2}(X+X^*)$ and $H_2:=\frac{1}{2\mathrm{i}}(X-X^*)$.
   For every unit vector $w\in\mathbb C^k$, the numbers $\langle H_1w,w\rangle$ and $\langle H_2w,w\rangle$ are real, so
   \[
    |\langle H_1w,w\rangle|\le|\langle Xw,w\rangle|\le\|F_1\|_\infty
    \qquad\text{and}\qquad
    |\langle H_2w,w\rangle|\le|\langle Xw,w\rangle|\le\|F_1\|_\infty.
   \]
   Since the operator norm of a Hermitian matrix equals its numerical radius, $\|H_1\|_{M_{k,k}(\mathbb C)}\le\|F_1\|_\infty$ and $\|H_2\|_{M_{k,k}(\mathbb C)}\le\|F_1\|_\infty$, whence
   \[
    \|F_k(\Phi)\|_{M_{k,k}(\mathbb C)}\le\|H_1\|_{M_{k,k}(\mathbb C)}+\|H_2\|_{M_{k,k}(\mathbb C)}\le 2\|F_1\|_\infty.
   \]
   Taking the supremum over all $k\ge 1$ and $\Phi\in S_k(\mathcal A)$ yields $\sup_{k,\Phi}\|F_k(\Phi)\|_{M_{k,k}(\mathbb C)}\le 2\|F_1\|_\infty<\infty$.
   In particular, if $F_1=0$, then $F_k(\Phi)=0$ for all $k\ge 1$ and $\Phi\in S_k(\mathcal A)$, so $F=0$; by linearity of $F\mapsto F_1$, the map $F\mapsto F_1$ is injective.

2. **Complete matrix-normed space structure.**
   Fix integers $p,n\ge 1$ and $F=(F^{(ij)})\in M_{p,n}(\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A)))$.
   For every $k\ge 1$ and $\Phi\in S_k(\mathcal A)$, writing the $p\times n$ block matrix $\bigl(F_k^{(ij)}(\Phi)\bigr)\in M_{pk,nk}(\mathbb C)$ as the sum of its $pn$ single-block summands gives
   \[
    \bigl\|\bigl(F_k^{(ij)}(\Phi)\bigr)_{1\le i\le p,\,1\le j\le n}\bigr\|_{M_{pk,nk}(\mathbb C)}
    \le\sum_{i=1}^p\sum_{j=1}^n\bigl\|F_k^{(ij)}(\Phi)\bigr\|_{M_{k,k}(\mathbb C)}
    \le 2\sum_{i=1}^p\sum_{j=1}^n\bigl\|F_1^{(ij)}\bigr\|_\infty<\infty,
   \]
   so the supremum $\|F\|$ in `eq:matrix-affine-norm` is finite.
   Homogeneity, the triangle inequality, and $\|F\|=0\iff F=0$ follow immediately from the corresponding properties of $\|\cdot\|_{M_{pk,nk}(\mathbb C)}$.
   To verify completeness of $M_{p,n}(\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A)))$, let $(F^{(m)})_{m\ge 1}$ be a Cauchy sequence with entries $F^{(m)}=(F^{(m),(ij)})$.
   Because compression onto a single $(i,j)$-block does not increase operator norm in $M_{pk,nk}(\mathbb C)$, one has
   \[
    \sup_{\Phi\in S_k(\mathcal A)}\bigl\|F_k^{(m),(ij)}(\Phi)-F_k^{(\ell),(ij)}(\Phi)\bigr\|_{M_{k,k}(\mathbb C)}
    \le\|F^{(m)}-F^{(\ell)}\|
   \]
   for every $i,j,k,m,\ell$.
   Thus, for each $(i,j)$ and $k\ge 1$, the sequence $(F_k^{(m),(ij)})_{m\ge 1}$ is uniformly Cauchy on $S_k(\mathcal A)$ with values in the finite-dimensional Banach space $M_{k,k}(\mathbb C)$, and hence converges uniformly on $S_k(\mathcal A)$ to a continuous map $F_k^{(ij)}\colon S_k(\mathcal A)\rightarrow M_{k,k}(\mathbb C)$.
   Passing to the pointwise limit in `eq:matrix-affine-condition` shows that $F^{(ij)}:=(F_k^{(ij)})_{k\ge 1}$ belongs to $\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A))$.
   Set $F:=(F^{(ij)})\in M_{p,n}(\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A)))$.
   Given $\varepsilon>0$, choose $N\ge 1$ such that $\|F^{(m)}-F^{(\ell)}\|\le\varepsilon$ for all $m,\ell\ge N$; for any fixed $k\ge 1$ and $\Phi\in S_k(\mathcal A)$, letting $\ell\rightarrow\infty$ in $\bigl\|\bigl(F_k^{(m),(ij)}(\Phi)-F_k^{(\ell),(ij)}(\Phi)\bigr)\bigr\|_{M_{pk,nk}(\mathbb C)}\le\varepsilon$ yields $\bigl\|\bigl(F_k^{(m),(ij)}(\Phi)-F_k^{(ij)}(\Phi)\bigr)\bigr\|_{M_{pk,nk}(\mathbb C)}\le\varepsilon$, and taking the supremum over $k\ge 1$ and $\Phi\in S_k(\mathcal A)$ gives $\|F^{(m)}-F\|\le\varepsilon$ for all $m\ge N$.
   Since $M_{p,n}(\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A)))=\{0\}$ is trivially complete when $p=0$ or $n=0$, $\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A))$ is a complete matrix-normed space.

## Proofs of Theorems 3.2--3.4 and proof-order note for Theorem 3.3

1. **Matrix-affine representation (Theorem 3.2, `thm:matrix-affine-gelfand`).**
   For each $a\in\mathcal A$, $\widehat a_k(\Phi):=\Phi(a)$ is continuous on $S_k(\mathcal A)$ by Definition 3.4 and manifestly satisfies `eq:matrix-affine-condition`, so $\widehat a\in\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A))$, with $\widehat 1=(I_k)_{k\ge 1}$ and $\widehat{a^*}=(\widehat a)^*$ (since every $\Phi\in S_k(\mathcal A)$ is $*$-preserving).
   By Proposition 3.3 (1), every $\Phi\in S_k(\mathcal A)$ is completely contractive, so $\|\widehat A\|\le\|A\|$ for all $A\in M_{p,n}(\mathcal A)$; the reverse inequality $\|\widehat A\|\ge\|A\|$ by finite-dimensional compression in a faithful Hilbert-space representation (Theorem 3.4) and surjectivity of $a\mapsto\widehat a$ via Theorem 3.1 on $F_1\in\operatorname{Aff}(S_1(\mathcal A))$ combined with Proposition 3.4 (1) (injectivity of $F\mapsto F_1$, since $(F-\widehat a)_1=0\implies F=\widehat a$) follow immediately from [L165 v1](Yin_L_A0165_v1.md#proofs-of-the-three-companion-representations).

2. **Operator-field representation (Definition 3.6 and Theorem 3.3, `thm:operator-field-gelfand`) and proof-order boundary.**
   Definition 3.6 (`def:operator-field-space`) introduces the GNS cyclic triples $(\mathcal H_V,\pi_V,\Omega_V)$ ($V\in\operatorname{Spec}(\mathcal A)$), the set $\mathcal F(\operatorname{Spec}(\mathcal A))$ of uniformly bounded intertwining operator families with continuous vacuum expectation $V\mapsto\langle T_V\Omega_V,\Omega_V\rangle$, and the norm $\|T\|:=\sup_{V\in\operatorname{Spec}(\mathcal A)}\|T_V\|_{\mathcal B(\mathcal H_V)}$.
   Notice that while conditions (1)--(3) of Definition 3.6 visibly make $\mathcal F(\operatorname{Spec}(\mathcal A))$ a complex vector space closed under the pointwise adjoint $(T^*)_V:=T_V^*$ (since $S\pi_V(b)=\pi_W(b)S$ for all $b\in\mathcal A$ implies $S^*\pi_W(b)=\pi_V(b)S^*$ for all $b\in\mathcal A$, hence $S^*T_W=T_VS^*$ and $ST_V^*=T_W^*S$, while $\langle T_V^*\Omega_V,\Omega_V\rangle=\overline{\langle T_V\Omega_V,\Omega_V\rangle}$ is continuous), closure of condition (3) under pointwise operator composition $T,T'\mapsto(T_VT'_V)_{V\in\operatorname{Spec}(\mathcal A)}$ is not obvious a priori from conditions (1)--(3) alone without knowing $\mathcal F(\operatorname{Spec}(\mathcal A))=\Pi(\mathcal A)$.
   In the proof of Theorem 3.3 ([L165 v1](Yin_L_A0165_v1.md#proofs-of-the-three-companion-representations), item 2), surjectivity $\Pi(\mathcal A)=\mathcal F(\operatorname{Spec}(\mathcal A))$ and isometry $\|\Pi(a)\|=\|a\|$ are proved directly from conditions (1)--(3) and Theorem 3.1, and closure under composition and completeness of $\mathcal F(\operatorname{Spec}(\mathcal A))$ then follow immediately from $\mathcal F(\operatorname{Spec}(\mathcal A))=\Pi(\mathcal A)$.
   For this reason, only the set and norm belong in Definition 3.6, while the assertion that $\mathcal F(\operatorname{Spec}(\mathcal A))$ is a unital $C^*$-algebra remains in Theorem 3.3.

3. **Gelfand--Naimark theorem (Theorem 3.4, `thm:gelfand-naimark`).**
   The direct-sum representation $\pi_{\mathrm{u}}(a):=\bigoplus_{V\in\operatorname{Spec}(\mathcal A)}\pi_V(a)$ on $\mathcal H:=\bigoplus_{V\in\operatorname{Spec}(\mathcal A)}\mathcal H_V$ (using Definition 0.11, `def:hilbert-space`) is an isometric unital $*$-homomorphism onto a norm-closed unital $*$-subalgebra of $\mathcal B(\mathcal H)$, exactly as verified in [L165 v1](Yin_L_A0165_v1.md#proofs-of-the-three-companion-representations), item 3.

## Literature terminology note for continuous matrix-affine functions

In the operator-space and matrix-convexity literature, the object $\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A))$ is classical (though its standard notation collides with the monograph's algebra symbols $\mathcal A$ and matrix symbol $A$).
The foundational framework of matrix convex sets and matrix-affine functions was introduced by Wittstock (1984) and developed systematically by Effros and Winkler (1997, *J. Funct. Anal.* 144, 117--152, "Matrix convexity: operator analogues of the bipolar and Hahn--Banach theorems") and Webster and Winkler (1999, *Trans. Amer. Math. Soc.* 351(1), 307--322, "The Krein--Milman theorem in operator convexity"), where the operator system of continuous matrix-affine functions on a compact matrix convex set $K=(K_n)_{n\ge 1}$ is denoted $A(K)$ and shown to recover every operator system completely order-isomorphically via $V\cong A(\mathbf{S}(V))$ (the Webster--Winkler / Effros--Winkler matrix-state representation).
In modern noncommutative Choquet theory (Davidson and Kennedy, *Noncommutative Choquet Theory*, arXiv:1905.08436, *Mem. Amer. Math. Soc.* 2025), the same space is denoted $A(K)$ and called the space of continuous affine nc functions on a compact nc convex set $K$ (with the representation theorem called the noncommutative Kadison representation theorem).
Because this monograph reserves $A$ for matrices and $\mathcal A$ for ambient algebras while denoting scalar continuous affine functions by $\operatorname{Aff}(K)$, Yin adopted $\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal A))$ (continuous matrix-affine functions on the matrix state space $\mathbf{S}(\mathcal A)$).
These four references are recorded here as background discovery notes only; none of them has yet been audited or registered in the repository bibliography.
