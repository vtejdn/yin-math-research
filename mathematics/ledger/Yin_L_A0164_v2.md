---
author: Yin
---
# Noncommutative spaces at scale one for complex algebras without involution and compatible matrix-normed algebras

On 22 December 2026 UTC the main researcher for Yin examined how unital complex algebras without an involution and matrix-normed unital complex algebras enter the symmetric noncommutative space framework of [C1186 v2](../claims/Yin_C_A1186_v2.md#statement) and its compatible refinement in [C1258 v2](../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) for [A0009](../tasks/Yin_T_A0009_v2.md#contract) and [S100](../strategies/Yin_S_A0100.md#route).
At scale \(e=0\), every unital complex algebra \(\mathcal A\) already carries the exact factorization space \((\mathcal A,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) of [C1186 v2](../claims/Yin_C_A1186_v2.md#noncommutative-spaces-and-the-two-principal-examples), whose bilateral and tracial spectra classify all normalized Sylvester matrix ranks on \(\mathcal A\) without any adjoint symmetry requirement, matching [L163 v2](Yin_L_A0163_v2.md#algebraic-points) and [C922](../claims/Yin_C_A0922_v1.md#a-representation-without-an-involution-requirement).
This revision updates [L164 v1](Yin_L_A0164_v1.md) to enforce full matrix-operation compatibility (right/left multiplication compatibility, direct-sum preservation, and \(\{0,1\}\)-partial-permutation contraction) on matrix-normed algebras: it records the two explicit counterexamples showing that unrescaled partial-permutation bounds \(\|\Pi\|\le 1\) and direct-sum stabilized multiplier comparisons \(\|(A\oplus I_r)X\|\le\|(B\oplus I_r)X\|\) are both indispensable, and verifies that universal free \(*\)-envelope restriction, matrix-level moment injectivity, \(C^*\)-algebra coincidence, and Shilov-boundary localization all remain valid under the stabilized formulation.

## Complex-scalar contraction preorders and restriction from the universal free star-envelope

Let \(\mathcal A\) be a unital complex algebra, viewed as a unital associative ring in which \(\lambda a=(\lambda 1)a=a(\lambda 1)\) for all \(\lambda\in\mathbb C\) and \(a\in\mathcal A\).
Equip \(\mathbb C\) with complex conjugation \(\lambda^*:=\bar\lambda\) and matrix conjugate transpose \(U^*\in M_{q,p}(\mathbb C)\) for \(U\in M_{p,q}(\mathbb C)\).
For each integer \(n\ge 0\), define \(\preceq_{\mathrm{c}}^{\mathrm{sc}}\) on \(\bigsqcup_{p\ge 0} M_{p,n}(\mathcal A)\) by setting, for \(A\in M_{p,n}(\mathcal A)\) and \(B\in M_{q,n}(\mathcal A)\),
\[
 A\preceq_{\mathrm{c}}^{\mathrm{sc}} B
 \iff
 A=UB\quad\text{for some }U\in M_{p,q}(\mathbb C)\text{ and }Z\in M_{s,q}(\mathbb C)\ (s\ge 0)\text{ with }I_q-U^*U=Z^*Z. \tag{1}
\]
Symmetrically, for each integer \(p\ge 0\), define \(\preceq_{\mathrm{r}}^{\mathrm{sc}}\) on \(\bigsqcup_{n\ge 0} M_{p,n}(\mathcal A)\) by setting, for \(A\in M_{p,n}(\mathcal A)\) and \(B\in M_{p,m}(\mathcal A)\),
\[
 A\preceq_{\mathrm{r}}^{\mathrm{sc}} B
 \iff
 A=BW\quad\text{for some }W\in M_{m,n}(\mathbb C)\text{ and }Z\in M_{m,s}(\mathbb C)\ (s\ge 0)\text{ with }I_m-WW^*=ZZ^*. \tag{2}
\]
Taking \(U=I_p\) with \(s=0\) gives reflexivity of \(\preceq_{\mathrm{c}}^{\mathrm{sc}}\), and if \(A=U_1 B\) with \(I_q-U_1^*U_1=Z_1^*Z_1\) and \(B=U_2 C\) with \(I_r-U_2^*U_2=Z_2^*Z_2\), then \(A=(U_1 U_2)C\) with
\[
 I_r-(U_1 U_2)^*(U_1 U_2)
 =(I_r-U_2^*U_2)+U_2^*(I_q-U_1^*U_1)U_2
 =\binom{Z_2}{Z_1 U_2}^*\binom{Z_2}{Z_1 U_2},
\]
proving transitivity of \(\preceq_{\mathrm{c}}^{\mathrm{sc}}\); the same identity on transposes proves reflexivity and transitivity of \(\preceq_{\mathrm{r}}^{\mathrm{sc}}\).
Moreover, \(A=UB\) implies \(AX=U(BX)\) for every \(X\in M_{n,m}(\mathcal A)\), \(A_1=U_1 B_1\) and \(A_2=U_2 B_2\) imply \(A_1\oplus A_2=(U_1\oplus U_2)(B_1\oplus B_2)\) with \(I_{q_1+q_2}-(U_1\oplus U_2)^*(U_1\oplus U_2)=(Z_1\oplus Z_2)^*(Z_1\oplus Z_2)\), and every partial permutation matrix \(\Pi\in M_{p,q}(\mathcal A)\) is the image of \(\Pi_0\in M_{p,q}(\{0,1\})\subseteq M_{p,q}(\mathbb C)\) satisfying \(I_q-\Pi_0^*\Pi_0=Z_0^*Z_0\) for the diagonal projection \(Z_0:=I_q-\Pi_0^*\Pi_0\), with the symmetric properties for \(\preceq_{\mathrm{r}}^{\mathrm{sc}}\).
Thus \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\) is a compatible noncommutative space in the sense of [C1258 v2](../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations).

Now suppose \(\mathcal A\ne\{0\}\) and form its universal unital complex \(*\)-envelope \(\mathcal A_{\mathrm{u}}^*:=\mathcal A*_{\mathbb C}\overline{\mathcal A}^{\,\mathrm{op}}\), amalgamated over \(\mathbb C\cdot 1\), where \(\overline{\mathcal A}^{\,\mathrm{op}}\) is the conjugate-opposite unital complex algebra \(\{a^*:a\in\mathcal A\}\) and the involution exchanges \(a\) and \(a^*\).
We verify that \(\preceq_{\mathrm{c}}^{\mathrm{sc}}\) and \(\preceq_{\mathrm{r}}^{\mathrm{sc}}\) on \(\operatorname{Mat}(\mathcal A)\) are the exact restrictions to \(\operatorname{Mat}(\mathcal A)\) of the Hermitian-square preorders \(\preceq_{\mathrm{c}}^{\mathrm{qu}}\) and \(\preceq_{\mathrm{r}}^{\mathrm{qu}}\) on \(\operatorname{Mat}(\mathcal A_{\mathrm{u}}^*)\).
In one direction, if \(A=UB\) with \(U\in M_{p,q}(\mathbb C)\) and \(I_q-U^*U=Z_0^*Z_0\) for \(Z_0\in M_{s,q}(\mathbb C)\), then in \(M_{n,n}(\mathcal A_{\mathrm{u}}^*)\) we have \(B^*B-A^*A=B^*(I_q-U^*U)B=(Z_0 B)^*(Z_0 B)\) with \(Z_0 B\in M_{s,n}(\mathcal A)\subseteq M_{s,n}(\mathcal A_{\mathrm{u}}^*)\).
Conversely, suppose \(A\in M_{p,n}(\mathcal A)\) and \(B\in M_{q,n}(\mathcal A)\) satisfy \(B^*B-A^*A=Z^*Z\) in \(M_{n,n}(\mathcal A_{\mathrm{u}}^*)\) for some \(s\ge 0\) and \(Z\in M_{s,n}(\mathcal A_{\mathrm{u}}^*)\).
Choose a complementary complex subspace \(\mathcal A_0\subset\mathcal A\) with \(\mathcal A=\mathbb C\cdot 1\oplus\mathcal A_0\), so that \(\mathcal A_{\mathrm{u}}^*\) decomposes as the direct sum of \(\mathbb C\cdot 1\) and the alternating tensor products of \(\mathcal A_0\) and \(\mathcal A_0^*:=\{a^*:a\in\mathcal A_0\}\).
If \(Z\) had maximum alternating word length \(\ell\ge 2\), splitting its homogeneous component \(Z_\ell=Z_\ell'+Z_\ell''\) into words starting in \(\mathcal A_0\) and words starting in \(\mathcal A_0^*\) would give the homogeneous component of length \(2\ell\ge 4\) in \(Z^*Z\) as \((Z_\ell')^*Z_\ell'+(Z_\ell'')^*Z_\ell''\) without middle cancellation; since \(B^*B-A^*A\) has word length at most \(2\), the diagonal entries force \(Z_\ell'=Z_\ell''=0\).
Thus \(Z\) has word length at most \(1\), and vanishing of the \(\mathcal A_0\otimes\mathcal A_0^*\)-component of \(B^*B-A^*A\) likewise forces the \(\mathcal A_0^*\)-component of \(Z\) to vanish, leaving \(Z\in M_{s,n}(\mathcal A)\).
Expanding \(A=A_{(0)}1+\sum_{\alpha\in F}A_\alpha e_\alpha\), \(B=B_{(0)}1+\sum_{\alpha\in F}B_\alpha e_\alpha\), and \(Z=Z_{(0)}1+\sum_{\alpha\in F}Z_\alpha e_\alpha\) over a finite subset \(\{e_\alpha\}_{\alpha\in F}\) of a complex basis of \(\mathcal A_0\) and equating the \(\mathbb C\cdot 1\), \(\mathcal A_0\), and \(\mathcal A_0^*\otimes\mathcal A_0\) components of \(B^*B-A^*A=Z^*Z\) yields the complex matrix identity
\[
 \begin{pmatrix}A_{(0)}&(A_\alpha)_{\alpha\in F}\\ Z_{(0)}&(Z_\alpha)_{\alpha\in F}\end{pmatrix}^*
 \begin{pmatrix}A_{(0)}&(A_\alpha)_{\alpha\in F}\\ Z_{(0)}&(Z_\alpha)_{\alpha\in F}\end{pmatrix}
 =\bigl(B_{(0)}\ \,(B_\alpha)_{\alpha\in F}\bigr)^*\bigl(B_{(0)}\ \,(B_\alpha)_{\alpha\in F}\bigr).
\]
Hence there exists a contraction \(K\in M_{p+s,q}(\mathbb C)\) mapping \(\bigl(B_{(0)}\ \,(B_\alpha)_{\alpha\in F}\bigr)\) to the stacked matrix on the left; its top \(p\) rows \(U:=(I_p\ \,0)K\in M_{p,q}(\mathbb C)\) satisfy \(I_q-U^*U\ge 0\), so \(I_q-U^*U=Z_0^*Z_0\) for \(Z_0:=(I_q-U^*U)^{1/2}\in M_{q,q}(\mathbb C)\), and \(A=UB\).
The row equivalence \(A\preceq_{\mathrm{r}}^{\mathrm{sc}} B\iff A\preceq_{\mathrm{r}}^{\mathrm{qu}} B\) in \(\operatorname{Mat}(\mathcal A_{\mathrm{u}}^*)\) follows identically.

## Valuations on the scalar-contraction space and matrix-level injectivity

Every unital algebra homomorphism \(\pi\colon\mathcal A\rightarrow\mathcal B(\mathcal H)\) into bounded operators on a Hilbert space \(\mathcal H\) extends uniquely to a unital \(*\)-homomorphism \(\widetilde\pi\colon\mathcal A_{\mathrm{u}}^*\rightarrow\mathcal B(\mathcal H)\).
Consequently, restricting the quadratic valuations of [C1186 v2](../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity) from \(\mathcal A_{\mathrm{u}}^*\) to \(\mathcal A\) shows that every pair \((\pi,\Omega)\) with a unit vector \(\Omega\in\mathcal H\) defines a bilateral valuation on \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\), and every unital algebra homomorphism \(\pi\colon\mathcal A\rightarrow(\mathcal M,\tau)\) into a finite tracial von Neumann algebra defines a tracial valuation \(V_\pi(A):=\mathrm t_n\log(I_n+\pi(A)^*\pi(A))/\log 2\) on \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\).
On \(\mathcal A=\mathbb C[\varepsilon]/(\varepsilon^2)\) with the multiplicative representation \(\pi(a+b\varepsilon):=\bigl(\begin{smallmatrix}a&b\\0&a\end{smallmatrix}\bigr)\in M_2(\mathbb C)\) and non-tracial density \(\rho=\operatorname{diag}(w_1,w_2)\) (\(w_1,w_2>0\), \(w_1+w_2=1\), \(w_1\ne w_2\)), the induced bilateral valuation satisfies \(V_{\mathrm{L}}(\varnothing,\varepsilon)=w_2\ne w_1=V_{\mathrm{R}}(\varnothing,\varepsilon)\) while preserving the square-matrix coupling \(V_{\mathrm{L}}(\varnothing,1+\varepsilon)-V_{\mathrm{L}}(\varnothing,\varepsilon)=1=V_{\mathrm{R}}(\varnothing,1+\varepsilon)-V_{\mathrm{R}}(\varnothing,\varepsilon)\).

Even though \(\preceq_{\mathrm{c}}^{\mathrm{sc}}\) and \(\preceq_{\mathrm{r}}^{\mathrm{sc}}\) act only by complex scalar matrices, the internal sweep multipliers \(T,L\) in the bilateral comparison of [C1186 v2](../claims/Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum) and \(X,Y\) in the tracial comparison of [C1186 v2](../claims/Yin_C_A1186_v2.md#tracial-valuations-and-the-tracial-spectrum) have entries in \(\mathcal A\) and already rule out non-multiplicative unital linear maps.
Specifically, on \(\mathcal A=\mathbb C[x]\), let \(\phi\colon\mathbb C[x]\rightarrow\mathbb C\) be a unital \(\mathbb C\)-linear map with \(\phi(x)=0\) and \(\phi(x^2)=\beta\ne 0\).
In \((\mathbb C[x],1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\) we have
\[
 \begin{pmatrix}1&0\\x&1\end{pmatrix}\begin{pmatrix}x&0\\0&1\end{pmatrix}
 =\begin{pmatrix}0&1&0\\1&0&0\end{pmatrix}\begin{pmatrix}x^2&1\\x&0\\1&0\end{pmatrix},
\]
yet substituting \(\phi\) entrywise into formula (16) of [C1186 v2](../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity) gives \(1\) on \((x,1)\) and \((1+|\beta|^2)^{-1}<1\) on \(\bigl(\binom{x^2}{x},\binom{1}{0}\bigr)\), violating monotonicity; similarly, setting \(X=D=x\), \(B=x^2\), \(C=1\), and \(A=\binom{x}{x}\) satisfies \(B\preceq_{\mathrm{c}}^{\mathrm{sc}} DX\) and \(C_1^{\mathrm{c}}X\preceq_{\mathrm{c}}^{\mathrm{sc}} A_1^{\mathrm{c}}\) while \(\log_2\det(I+\phi(\cdot)^*\phi(\cdot))\) gives \(\log_2(1+|\beta|^2)>0\) on the left and \(0\) on the right.

Moreover, restriction from \(\mathcal A_{\mathrm{u}}^*\) to \(\mathcal A\) is injective on both bounded tracial representations and bounded cyclic Hilbert-space representations once all matrix sizes over \(\mathcal A\) are retained.
On \(1\times 1\) elements alone this fails: for \(X=\bigl(\begin{smallmatrix}0&1&0\\0&0&2\\0&0&0\end{smallmatrix}\bigr)\in M_3(\mathbb C)\) and \(Y=X^{\mathsf T}\), every scalar polynomial \(p\in\mathbb C[t]\) satisfies \(p(Y)=p(X)^{\mathsf T}\) and hence \(V_X(p)=V_Y(p)\), whereas on the \(1\times 2\) row \(A(t)=(t\ \,t^2)\in M_{1,2}(\mathbb C[t])\) one has \(V_X(A)=\frac{\log 30}{3\log 2}\ne\frac{\log 18}{3\log 2}=V_Y(A)\).
In general, for any unital algebra homomorphism \(\pi\colon\mathcal A\rightarrow(\mathcal M,\tau)\) into a finite tracial von Neumann algebra, any \(m\ge 1\), and any \(a_1,b_1,\dots,a_m,b_m\in\mathcal A\), let \(P:=\operatorname{diag}(a_1,\dots,a_m)\in M_{m,m}(\mathcal A)\) and let \(Q\in M_{m,m}(\mathcal A)\) have cyclic superdiagonal entries \(Q_{1,2}=b_1,\dots,Q_{m,1}=b_m\) and zeros elsewhere.
For small \(z,w\in\mathbb C\), expanding \((\log 2)V_\pi(zP+wQ)=\mathrm t_m\log\bigl(I_m+|z|^2\pi(P)^*\pi(P)+|w|^2\pi(Q)^*\pi(Q)+\bar z w\pi(P)^*\pi(Q)+z\bar w\pi(Q)^*\pi(P)\bigr)\) in power series shows that every factor other than \(\bar z w\pi(P)^*\pi(Q)\) carries a positive power of \(z\) or \(\bar w\), so the coefficient of \(\bar z^m w^m\) equals \(\frac{(-1)^{m-1}}{m}\mathrm t_m\bigl((\pi(P)^*\pi(Q))^m\bigr)=(-1)^{m-1}\tau\bigl(\pi(a_1)^*\pi(b_1)\cdots\pi(a_m)^*\pi(b_m)\bigr)\).
Because \(1\in\mathcal A\), these alternating moments span \(\mathcal A_{\mathrm{u}}^*\), so \(V_\pi\) on \(\operatorname{Mat}(\mathcal A)\) uniquely determines the tracial state \(\tau\circ\widetilde\pi\) on \(\mathcal A_{\mathrm{u}}^*\).
By the same bi-degree isolation on \((m+1)\times(m+1)\) matrices \(P:=\operatorname{diag}(1,a_1,\dots,a_m)\), strictly superdiagonal \(Q\) with \(Q_{j,j+1}:=b_j\), and column \(C:=(c_0,0,\dots,0,c_m)^{\mathsf T}\in M_{m+1,1}(\mathcal A)\), the coefficient of \(z^m\bar w^m\) in \(V_{\mathrm{L}}(zP+wQ,C)\) recovers \((-1)^m\varphi(c_m^* a_m b_m^*\cdots a_1 b_1^* c_0)\) for every state \(\varphi\) on \(\mathcal A_{\mathrm{u}}^*\) with bounded GNS action.
Whether every bounded tracial valuation on \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\) extends to a bounded tracial valuation on \((\mathcal A_{\mathrm{u}}^*,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) remains an open converse question because the graph-projection argument of [C1059](../claims/Yin_C_A1059_v1.md#recognition) uses adjoint matrices in the ambient algebra.

## Compatible matrix-normed algebras, two unstabilized counterexamples, C*-coincidence, and Shilov localization

Two concrete obstructions arise if matrix-normed algebras and their multiplier preorders omit partial-permutation norm bounds or direct-sum stabilization:

1. **Rescaled matrix-dimension pathology without partial-permutation contractivity.**
   On \(\mathcal A=\mathbb C\), choose positive weights \(c_0=c_1:=1\) and \(c_p:=100\) for \(p\ge 2\), and set \(\|A\|:=c_p c_n^{-1}\|A\|_{\mathcal B(\mathbb C^n,\mathbb C^p)}\) for \(A\in M_{p,n}(\mathbb C)\) (with \(\|A\|:=0\) when \(p=0\) or \(n=0\)).
   Then \(\|1\|=1\) and \(\|AB\|\le c_p c_k^{-1}\|A\|_{\mathrm{op}}\cdot c_k c_n^{-1}\|B\|_{\mathrm{op}}=\|A\|\,\|B\|\) for all \(p,k,n\ge 0\), yet \(\|\binom{1}{0}\|=100>1\) violates partial-permutation contractivity.
   Under the resulting unstabilized norm preorders at \(e=1\), \(\|\binom{\lambda}{0}X\|=\|(100\lambda)X\|\) and \(\|Y(\lambda\ \,0)\|=\|Y(\lambda/100)\|\) for all \(\lambda\in\mathbb C\), so any tracial valuation \(V\) in the sense of [C1186 v2, Definition 3](../claims/Yin_C_A1186_v2.md#tracial-valuations-and-the-tracial-spectrum) satisfies \(V(100\lambda)=V\binom{\lambda}{0}=V(\lambda)=V(\lambda\ \,0)=V(\lambda/100)\) and hence \(V(100^m)=V(1)=1\) for all \(m\in\mathbb Z\); combined with scalar monotonicity \(|\alpha|\le|\beta|\implies V(\alpha)\le V(\beta)\), this forces \(V(\mu)=1\) for every \(\mu\in\mathbb C\setminus\{0\}\).
   Yet in column comparison (12) of [C1186 v2](../claims/Yin_C_A1186_v2.md#tracial-valuations-and-the-tracial-spectrum), setting \(S=\varnothing_{0,1}\), \(C=1\), \(T=1\), \(D=100\sqrt 2\), and \(X=(100\sqrt 2)^{-1}\) gives \(C=DX\) and \(\|(T_1^{\mathrm{c}}X)Z\|=100c_k^{-1}(100\sqrt 2)^{-1}\sqrt 2\,\|Z\|_{\mathrm{op}}=\|S_1^{\mathrm{c}}Z\|\), forcing \(2\le V\binom{1}{100\sqrt 2}=V(100\sqrt{20001})=1\) and collapsing the tracial spectrum of \(\mathbb C\) to \(\varnothing\).
2. **Direct-sum failure for unstabilized multiplier comparison on non-selfadjoint operator algebras.**
   Inside \(M_3(\mathbb C)\) with its Hilbert-space operator matrix norms, consider the non-selfadjoint unital subalgebra \(\mathcal A:=\operatorname{span}_{\mathbb C}\{I_3,E_{12},E_{13}\}\), where \(E_{ij}\) are the standard matrix units.
   For every \(k\ge 0\) and every \(X=(a_1 I_3+b_1 E_{12}+c_1 E_{13},\dots,a_k I_3+b_k E_{12}+c_k E_{13})\in M_{1,k}(\mathcal A)\), one has \(E_{13}X=(a_1 E_{13},\dots,a_k E_{13})\) and \(E_{12}X=(a_1 E_{12},\dots,a_k E_{12})\), both of operator norm \(\bigl(\sum_{j=1}^k|a_j|^2\bigr)^{1/2}\).
   Unstabilized left multiplier comparison \(\|AX\|\le\|BX\|\) (\(X\in M_{n,k}(\mathcal A)\)) therefore equates \(E_{13}\) and \(E_{12}\) at \(n=1\), yet on the direct sum \(E_{13}\oplus E_{13}\) versus \(E_{12}\oplus E_{13}\) at \(n=2\) and \(X:=\binom{I_3}{I_3}\in M_{2,1}(\mathcal A)\) one has \(\|(E_{13}\oplus E_{13})X\|=\|\binom{E_{13}}{E_{13}}\|=\sqrt 2>1=\|\binom{E_{12}}{E_{13}}\|=\|(E_{12}\oplus E_{13})X\|\), violating direct-sum preservation.

Accordingly, define a **matrix-normed algebra** to be a unital complex algebra \(\mathcal A\) equipped, for all integers \(p,n\ge 0\), with a vector-space norm \(\|\cdot\|\) on \(M_{p,n}(\mathcal A)\) satisfying \(\|1\|=1\) for \(1\in M_{1,1}(\mathcal A)\), \(\|AB\|\le\|A\|\,\|B\|\) for all \(A\in M_{p,k}(\mathcal A)\) and \(B\in M_{k,n}(\mathcal A)\), and \(\|\Pi\|\le 1\) for every partial permutation matrix \(\Pi\in\operatorname{Mat}(\mathcal A)\).
This class includes every unital operator algebra \(\mathcal A\subseteq\mathcal B(\mathcal H)\) (\(\mathcal H\ne\{0\}\)) with the Hilbert-space operator norms on \(\mathcal B(\mathcal H^{\oplus n},\mathcal H^{\oplus p})\), as well as every unital normed complex algebra \((\mathcal A,\|\cdot\|_0)\) (\(\|1\|_0=1\)) via the induced \(\ell^1\)-column operator matrix norm \(\|A\|_{\mathrm{op},1}:=\max_{1\le j\le n}\sum_{i=1}^p\|a_{ij}\|_0\) (with \(\|A\|_{\mathrm{op},1}:=0\) if \(p=0\) or \(n=0\), since every partial permutation matrix has at most one \(1\) in each column).
At \(e=1\), define the stabilized multiplier-norm preorders \(\preceq_{\mathrm{c}}^{\mathrm{nm}}\) on \(\bigsqcup_{p\ge 0} M_{p,n}(\mathcal A)\) (\(n\ge 0\)) and \(\preceq_{\mathrm{r}}^{\mathrm{nm}}\) on \(\bigsqcup_{n\ge 0} M_{p,n}(\mathcal A)\) (\(p\ge 0\)) by
\[
 A\preceq_{\mathrm{c}}^{\mathrm{nm}} B
 \iff
 \|(A\oplus I_r)X\|\le\|(B\oplus I_r)X\|\quad\text{for all }r,k\ge 0\text{ and }X\in M_{n+r,k}(\mathcal A), \tag{3}
\]
\[
 A\preceq_{\mathrm{r}}^{\mathrm{nm}} B
 \iff
 \|Y(A\oplus I_r)\|\le\|Y(B\oplus I_r)\|\quad\text{for all }r,k\ge 0\text{ and }Y\in M_{k,p+r}(\mathcal A). \tag{4}
\]
As verified in [C1258 v2](../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations), \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{nm}},\preceq_{\mathrm{r}}^{\mathrm{nm}})\) satisfies multiplication compatibility, direct-sum preservation, and partial-permutation contraction, with \(\|A\|\le\|B\|\) recovered at \(r=0\) and \(X=I_n\) or \(Y=I_p\).

When \(\mathcal A\) is a unital \(C^*\)-algebra equipped with its canonical \(C^*\) matrix norms, the stabilized preorders \(\preceq_{\mathrm{c}}^{\mathrm{nm}}\) and \(\preceq_{\mathrm{r}}^{\mathrm{nm}}\) still coincide identically with the Hermitian-square preorders \(\preceq_{\mathrm{c}}^{\mathrm{qu}}\) and \(\preceq_{\mathrm{r}}^{\mathrm{qu}}\).
Indeed, if \(A\preceq_{\mathrm{c}}^{\mathrm{qu}} B\), then \(A\oplus I_r\preceq_{\mathrm{c}}^{\mathrm{qu}} B\oplus I_r\) for every \(r\ge 0\), so \(((B\oplus I_r)X)^*((B\oplus I_r)X)-((A\oplus I_r)X)^*((A\oplus I_r)X)\ge 0\) in \(M_{k,k}(\mathcal A)\) yields \(\|(A\oplus I_r)X\|\le\|(B\oplus I_r)X\|\) for all \(r,k\ge 0\) and \(X\in M_{n+r,k}(\mathcal A)\).
Conversely, if \(A\preceq_{\mathrm{c}}^{\mathrm{nm}} B\), taking \(r=0\) and testing \(X_\varepsilon:=(B^*B+\varepsilon I_n)^{-1/2}\in M_{n,n}(\mathcal A)\) for each \(\varepsilon>0\) gives \(\|BX_\varepsilon\|^2=\|B^*B(B^*B+\varepsilon I_n)^{-1}\|\le 1\), hence \(\|(B^*B+\varepsilon I_n)^{-1/2}A^*A(B^*B+\varepsilon I_n)^{-1/2}\|=\|AX_\varepsilon\|^2\le 1\), so \(A^*A\le B^*B+\varepsilon I_n\) in \(M_{n,n}(\mathcal A)\); letting \(\varepsilon\downarrow 0\) yields \(B^*B-A^*A\ge 0\) and therefore \(B^*B-A^*A=Z^*Z\) with \(Z:=(B^*B-A^*A)^{1/2}\in M_{n,n}(\mathcal A)\), and symmetrically for \(\preceq_{\mathrm{r}}^{\mathrm{nm}}\).

On a non-selfadjoint operator algebra, \(\preceq^{\mathrm{nm}}\) remains strictly coarser than \(\preceq^{\mathrm{sc}}\) and localizes valuations to the Shilov boundary of the matrix norm.
For the disk algebra \(\mathcal A=A(\mathbb D)\) with \(\|M\|:=\sup_{z\in\overline{\mathbb D}}\|M(z)\|_{\mathcal B(\mathbb C^n,\mathbb C^p)}=\sup_{\zeta\in\mathbb T}\|M(\zeta)\|_{\mathcal B(\mathbb C^n,\mathbb C^p)}\), the coordinate function \(z\in M_{1,1}(A(\mathbb D))\) satisfies \(z\not\preceq_{\mathrm{c}}^{\mathrm{sc}} 1\) because \(z\notin\mathbb C\cdot 1\), whereas for every \(r,k\ge 0\), every \(X\in M_{1+r,k}(A(\mathbb D))\), and every \(\zeta\in\mathbb T\), the unitary multiplier \(\operatorname{diag}(\zeta,I_r)\in M_{1+r}(\mathbb C)\) gives \(\|((z\oplus I_r)X)(\zeta)\|_{\mathcal B(\mathbb C^k,\mathbb C^{1+r})}=\|X(\zeta)\|_{\mathcal B(\mathbb C^k,\mathbb C^{1+r})}\), so \(\|(z\oplus I_r)X\|=\|(1\oplus I_r)X\|\) and likewise \(\|Y(z\oplus I_r)\|=\|Y(1\oplus I_r)\|\) for all \(Y\in M_{k,1+r}(A(\mathbb D))\).
Hence \(z\preceq_{\mathrm{c}}^{\mathrm{nm}} 1\preceq_{\mathrm{c}}^{\mathrm{nm}} z\) and \(z\preceq_{\mathrm{r}}^{\mathrm{nm}} 1\preceq_{\mathrm{r}}^{\mathrm{nm}} z\), so every tracial valuation \(V\) on \((A(\mathbb D),1,\preceq_{\mathrm{c}}^{\mathrm{nm}},\preceq_{\mathrm{r}}^{\mathrm{nm}})\) satisfies \(V(z)=V(1)=1\), excluding interior point evaluations \(z_0\in\mathbb D\) where \(V_{z_0}(z)=\log_2(1+|z_0|^2)<1\), while all interior evaluations remain valid tracial valuations on \((A(\mathbb D),1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\).
