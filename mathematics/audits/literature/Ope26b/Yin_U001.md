---
author: Yin
---
# Complete proof audit of the integral group-ring determinant counterexample

<a id="ope26b-u001"></a>
## Source scope, conventions, and dependency structure

The inspected source is the [9-page author PDF](readme.md#yin) (*A Counterexample to the Group-Ring Determinant Conjecture*, OpenAI, 23 September 2026, where printed and PDF page numbers coincide).
All 9 pages of `Ope26b.pdf` (Sections 1--5, pp. 1--8, and References, pp. 8--9) were read and checked line-by-line on 13 December 2026, including Theorems 1.1--1.2, Lemma 2.1, Proposition 2.2, Lemmas 3.1--3.2, Lemmas 4.1--4.2, Proposition 4.3, and the Section 5 assembly.
This unit records Yin's direct source-proof audit; the independent full-chain review for completing [Yin_T_A0006_v1](../../../tasks/Yin_T_A0006_v1.md#contract) is recorded in [Yin_R_A0404_v1](../../reviews/Yin_R_A0404_v1.md).

**Exact agreement with repository determinant conventions (Section 1, p. 1):**
For a discrete group \(G\) and \(A\in M_n(\mathbb Z[G])\), `Ope26b` uses the left regular representation \((L_g\xi)(h)=\xi(g^{-1}h)\) on \(\ell^2(G)\), entrywise left convolution \(T_A=\lambda_G(A)\) on \(\ell^2(G)^n\), and the unnormalized matrix trace \(\tau_n(T)=\sum_{i=1}^n\langle Te_i,e_i\rangle=(\operatorname{Tr}_n\otimes\tau_G)(T)\) (\(\tau_n(I_n)=n\)), where \(e_i\) has \(\delta_1\) in coordinate \(i\).
When \(T_A\) has a bounded inverse on \(\ell^2(G)^n\), spectral functional calculus for \(|T_A|=(T_A^*T_A)^{1/2}\) identifies equation (1.2) on p. 1 directly with the unnormalized omitted-zero logarithmic Fuglede--Kadison determinant \(\mathcal P_G(A)\) of [Yin_T_A0006_v1](../../../tasks/Yin_T_A0006_v1.md#contract):
\[
 \log\det_{\mathcal N(G)}(T_A)
 =\frac{1}{2}\tau_n\bigl(\log(T_A^*T_A)\bigr)
 =\int_{(0,\infty)}\log t\,d\operatorname{Tr}_G\mathbf 1_{[0,t]}\bigl(|T_A|\bigr)
 =\mathcal P_G(A),
 \qquad
 \det_{\mathcal N(G)}(T_A)=\det_{\mathcal N(G)}^{(1)}(A),
\]
while the normalized positive-square probability spectral measure \(\mu_A\) of equation (1.1) satisfies \(\int_{(0,\infty)}\log u\,d\mu_A(u)=\frac{2}{n}\mathcal P_G(A)\).
As noted on p. 1, the inversion unitary \(\delta_g\mapsto\delta_{g^{-1}}\) fixes \(\delta_1\) and conjugates left convolution by \(A\) to right convolution by \(A^*\) on row vectors, preserving the positive-square spectral measure under either convention.

**Sole external input:**
Theorem 1.2 (p. 2) imports only Theorem 1.1 of the characteristic-two companion [Ope26a/Yin_U001](../Ope26a/Yin_U001.md#ope26a-u001) (a finite field \(K_2\) of characteristic two, a finitely generated group \(H_2\), and \(a_2,b_2\in K_2[H_2]\) with \(a_2b_2=1\ne b_2a_2\)), whose own proof is audited in full in [Ope26a/Yin_U001](../Ope26a/Yin_U001.md#ope26a-u001).
Every subsequent step in `Ope26b` (Sections 2--5, pp. 3--8) is proved in full within the 9-page text without importing spectral-distribution theorems for wreath products, determinant-approximation theorems, or external operator-algebra lemmas (even the tracial logarithmic derivative on \(C^*\)-algebras is proved locally by norm-convergent power series in Lemma 4.1).

<a id="binary-defect-and-rational-projection"></a>
## Section 2: From characteristic-two direct-finiteness failure to a trace-excess rational projection

1. **Binary matrix representation (Lemma 2.1, p. 3):**
   Setting \(d=[K_2:\mathbb F_2]\ge 1\) and choosing an \(\mathbb F_2\)-basis of \(K_2\), the left-multiplication representation \(K_2\hookrightarrow M_d(\mathbb F_2)\) applied coefficientwise yields an injective unital ring homomorphism \(\rho:K_2[H_2]\hookrightarrow M_d(\mathbb F_2[H_2])\).
   The images \(X=\rho(a_2)\) and \(Y=\rho(b_2)\) satisfy \(XY=I_d\) and \(C:=I_d-YX\ne 0\), with \(C^2=C\), \(XC=0\), and \(CY=0\) (eq. (2.1)).
2. **Commuting order-three coordinate isolation (Proposition 2.2, pp. 3--4):**
   Pick an entry \(C_{ij}\ne 0\) and a group element \(h_0\in\operatorname{supp}(C_{ij})\); since coefficients lie in \(\mathbb F_2\), left multiplication by \(h_0^{-1}\) gives \(h_0^{-1}C_{ij}=1+\sum_{s\in S}s\) for a finite subset \(S\subseteq H_2\setminus\{1\}\) (possibly empty, eq. (2.2)).
   Form the semidirect product
   \[
    G_D=\Biggl(\bigoplus_{h\in H_2} C_3\Biggr)\rtimes H_2,
   \]
   where \(H_2\) permutes the cyclic coordinates \(z_h\) (\(z_h^3=1\)) by left translation \(s z_h s^{-1}=z_{sh}\).
   The coordinate averages \(p_h=\frac{1+z_h+z_h^2}{3}\in\mathbb Z[1/3][G_D]\) satisfy \(p_h^*=p_h=p_h^2\) and commute pairwise, so
   \[
    p:=p_1\prod_{s\in S}(1-p_s)\in\mathbb Z[1/3][G_D]
   \]
   satisfies \(p^*=p=p^2\) and \(D p\in\mathbb Z[G_D]\) for the odd integer \(D=3^{1+|S|}\).
   For each \(s\in S\), \(sps^{-1}\) contains the factor \(s p_1 s^{-1}=p_s\) whereas \(p\) contains \(1-p_s\), so commutativity of the coordinate projections yields \(psp=p(sps^{-1})s=0\) (eq. (2.3)), without needing disjointness among further translates.
   Because the coordinates \(\{1\}\cup S\) are distinct in \(\bigoplus_{h\in H_2}C_3\), the identity coefficient of \(p\) is the product of the individual identity coefficients:
   \[
    \tau_1(p)=[1]p=\frac{1}{3}\Bigl(\frac{2}{3}\Bigr)^{|S|}=:\theta>0
    \tag{2.4}
   \]
   (\(\theta=1/3\) if \(S=\varnothing\)).
   Reducing \(\mathbb Z[1/3]\to\mathbb F_2\) (\(3\equiv 1\pmod 2\)) turns (2.2) and (2.3) into \(\bar p h_0^{-1}C_{ij}\bar p=\bar p\).
   Taking \(f\) to be the \(1\times d\) row with \(\bar p h_0^{-1}\) in column \(i\) and \(w\) the \(d\times 1\) column with \(\bar p\) in row \(j\) gives \(fCw=\bar p\), so \(P:=\operatorname{diag}(I_d,p)\in M_{d+1}(\mathbb Z[1/3][G_D])\) is an orthogonal projection of trace \(\tau_{d+1}(P)=d+\theta\) whose mod-\(2\) reduction factors through \(d\) columns as
   \[
    u=\begin{pmatrix}X\\ fC\end{pmatrix}\in M_{(d+1)\times d}(\mathbb F_2[G_D]),
    \qquad
    v=\begin{pmatrix}Y & Cw\end{pmatrix}\in M_{d\times(d+1)}(\mathbb F_2[G_D]),
    \qquad
    uv=\begin{pmatrix}XY & XCw\\ fCY & fC^2w\end{pmatrix}=\operatorname{diag}(I_d,\bar p)=\overline P,
   \]
   using \(XY=I_d\), \(XC=0\), \(CY=0\), and \(C^2=C\) in the exact indicated multiplication order.

<a id="corner-lifting-and-block-shear-determinant"></a>
## Sections 3--5: Nilpotent corner lifting mod \(2^k\), rational inverse, and block-shear trace invariance

1. **Lifting the low-rank factorization modulo \(q=2^k\) (Lemma 3.1, p. 5):**
   For any discrete group \(G\), \(m,r\ge 1\), odd \(D>0\), and idempotent \(P\in M_m(\mathbb Q[G])\) with \(DP\in M_m(\mathbb Z[G])\) and \(\overline P=uv\) over \(\mathbb F_2[G]\) (\(u\) of size \(m\times r\), \(v\) of size \(r\times m\)), let \(q=2^k\) (\(k\ge 1\)), \(\mathcal R=(\mathbb Z/q\mathbb Z)[G]\), and \(e=P_q\in M_m(\mathcal R)\) (well-defined since \(\gcd(D,q)=1\)).
   Choosing arbitrary finite lifts \(u_0,v_0\) over \(\mathcal R\), set \(Z=eu_0v_0e\) and \(W=e-Z\) inside the corner ring \(eM_m(\mathcal R)e\) (whose multiplicative identity is \(e\)).
   Modulo \(2\), \(Z\equiv\overline P uv\overline P=\overline P^3=\overline P\), so every coefficient of \(W\) is divisible by \(2\); therefore every product of \(k\) elements of \(W\) is divisible by \(2^k=q\), giving \(W^k=0\) in \(M_m(\mathcal R)\).
   The finite geometric sum \(Q=e+W+\cdots+W^{k-1}\in eM_m(\mathcal R)e\) satisfies \(QZ=ZQ=e-W^k=e\), so \(u_q:=Qeu_0\in M_{m\times r}(\mathcal R)\) and \(v_q:=v_0e\in M_{r\times m}(\mathcal R)\) have finite support and satisfy \(u_qv_q=Qeu_0v_0e=QZ=e=P_q\).
2. **Integral block matrix with explicit rational group-ring inverse (Lemma 3.2, pp. 5--6):**
   Assume additionally \(P=P^*=P^2\) and choose \(q=2^k>1\) with \(q\equiv 1\pmod D\) (valid for every multiple \(k\) of \(\operatorname{ord}_D(2)\) since \(D\) is odd).
   Pick arbitrary finite integral lifts \(U\in M_{m\times r}(\mathbb Z[G])\) and \(V\in M_{r\times m}(\mathbb Z[G])\) of \(u_q,v_q\).
   Because \(D\mid(q-1)\), the matrix \(P+q(I_m-P)=qI_m+(1-q)P\) lies in \(M_m(\mathbb Z[G])\) and reduces modulo \(q\) to \(P_q=e\equiv UV\pmod q\); hence \(UV-P-q(I_m-P)\) is entrywise divisible by \(q\) in \(M_m(\mathbb Z[G])\), making
   \[
    A=\begin{pmatrix}qI_r & V\\ U & q^{-1}\bigl(UV-P-q(I_m-P)\bigr)\end{pmatrix}\in M_{r+m}(\mathbb Z[G])
    \tag{3.1}
   \]
   genuinely integral.
   Setting \(J=-q^{-1}P-(I_m-P)\) (which satisfies \(J^{-1}=-qP-(I_m-P)\in M_m(\mathbb Q[G])\)) and \(B=\operatorname{diag}(qI_r,J)\), the block shears \(L_x=\begin{pmatrix}I_r & 0\\ xU/q & I_m\end{pmatrix}\) and \(R_x=\begin{pmatrix}I_r & xV/q\\ 0 & I_m\end{pmatrix}\) (\(x\in[0,1]\), with inverses obtained by negating their off-diagonal blocks) satisfy without commuting any entries
   \[
    M(x):=L_x B R_x=\begin{pmatrix}qI_r & xV\\ xU & x^2 UV/q+J\end{pmatrix},
    \tag{3.2}
   \]
   so \(A=M(1)\) has the explicit finite-support rational group-ring inverse \(A^{-1}=R_1^{-1}B^{-1}L_1^{-1}\in M_{r+m}(\mathbb Q[G])\).
3. **Tracial logarithmic derivative and exact negative determinant family (Lemmas 4.1--4.2, Proposition 4.3, and Section 5, pp. 6--8):**
   On the \(C^*\)-closure \(\mathcal A_n\subseteq\mathcal B(\ell^2(G)^n)\) of \(M_n(\mathbb C[G])\), \(\tau_n\) is a continuous self-adjoint trace (\(|\tau_n(C)|\le n\|C\|\)).
   For any \(C^1\) invertible path \(M:[0,1]\to\mathcal A_n\), compactness gives \(0<\delta\le N(x):=M(x)^*M(x)\le cI\) for all \(x\in[0,1]\), so \(W(x)=I-N(x)/c\) has \(\|W(x)\|\le\rho=1-\delta/c<1\); termwise differentiation of the uniformly norm-convergent series \(\log N=(\log c)I-\sum_{j\ge 1}W^j/j\) and tracial cyclicity \(\tau_n((W^j)')=j\tau_n(W^{j-1}W')\) (without assuming \(N\) and \(N'\) commute) give \(\frac{d}{dx}\tau_n(\log N)=\tau_n(N^{-1}N')=2\operatorname{Re}\tau_n(M'M^{-1})\) (Lemma 4.1).
   Along \(M(x)=L_x B R_x\), \(M'M^{-1}=L_x'L_x^{-1}+(L_xB)(R_x'R_x^{-1})(L_xB)^{-1}\); both \(L_x'L_x^{-1}\) and \(R_x'R_x^{-1}\) have zero diagonal blocks and hence zero trace, so tracial cyclicity yields \(\frac{d}{dx}\tau_{r+m}(\log(M(x)^*M(x)))=0\) (Lemma 4.2).
   Evaluating at \(x=0\), where \(B^*B=\operatorname{diag}(q^2 I_r,q^{-2}P+(I_m-P))\) and \(\log(B^*B)=2\log q\,\operatorname{diag}(I_r,-P)\) by orthogonality \(P=P^*=P^2\), gives
   \[
    \log\det_{\mathcal N(G)}(T_A)
    =\frac{1}{2}\tau_{r+m}\bigl(\log(T_A^*T_A)\bigr)
    =\bigl(r-\tau_m(P)\bigr)\log q,
    \tag{4.2}
   \]
   with positive-square spectrum bounded inside \([\|T_A^{-1}\|^{-2},\|T_A\|^2]\subset(0,\infty)\) because \(A^{-1}\in M_{r+m}(\mathbb Q[G])\) acts boundedly on \(\ell^2(G)^{r+m}\) (Proposition 4.3).
   In Section 5 (p. 8), specializing to \(G=G_D\), \(r=d\), \(m=d+1\), \(n=2d+1\), and \(\tau_{d+1}(P)=d+\theta\) produces, for **every** \(q=2^k>1\) with \(q\equiv 1\pmod{3^{1+|S|}}\), an integral matrix \(A\in M_{2d+1}(\mathbb Z[G_D])\) invertible over \(\mathbb Q[G_D]\) satisfying
   \[
    \mathcal P_{G_D}(A)=\log\det_{\mathcal N(G_D)}(T_A)=-\theta\log q<0,
    \qquad
    0<\det_{\mathcal N(G_D)}(T_A)=q^{-\theta}<1,
   \]
   and \(G_D\) is finitely generated by a finite generating set of \(H_2\) together with \(z_1\) (since \(z_h=hz_1h^{-1}\)).
   Non-soficity of \(G_D\) (via Elek--Szabó's determinant bound applied to \(A^*A\)) is noted on p. 8 solely as an external consequence, never as a premise of the proof.
