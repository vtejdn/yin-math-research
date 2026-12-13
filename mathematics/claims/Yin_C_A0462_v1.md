---
author: Yin
---
# Negative resolution and fixed-size unbounded negativity for the integral Determinant Conjecture

Context: completion of [Yin_T_A0006_v1](../tasks/Yin_T_A0006_v1.md#contract) and baseline lower-bound calibration for its upgraded successor.

## Statement

Let \(G\) be a discrete group, let \(\lambda_G\) be its left regular representation on \(\ell^2(G)\), and let \(\mathcal N(G)=\lambda_G(G)''\) carry its group trace \(\tau_G(T)=\langle\delta_e,T\delta_e\rangle\).
For \(k\ge 1\) and \(B\in M_k(\mathbb ZG)\), write \(\operatorname{Tr}_G=\operatorname{Tr}_k\otimes\tau_G\) (\(\operatorname{Tr}_k(I_k)=k\)), and let
\[
 \mathcal P_G(B):=\int_{(0,\infty)}\log t\,d\operatorname{Tr}_G\mathbf 1_{[0,t]}\bigl(|\lambda_G(B)|\bigr)\in[-\infty,\infty),
 \qquad
 \det_{\mathcal N(G)}^{(1)}(B):=\exp\bigl(\mathcal P_G(B)\bigr)\in[0,\infty),
 \tag{1}
\]
with \(\mathcal P_G(0):=0\) and \(\det_{\mathcal N(G)}^{(1)}(0):=1\).
For every rectangular rational group-ring matrix \(B=\sum_{g\in G}B_g g\in M_{r,s}(\mathbb QG)\), write \(\|B\|_{\ell^1}:=\sum_{g\in G}\sum_{i=1}^r\sum_{j=1}^s |(B_g)_{ij}|\).

1. **Negative resolution and fixed-size unbounded negativity.**
   There exist a finitely generated discrete group \(G_D\), an odd integer \(n=2d+1\ge 3\), a rational number \(\theta\in(0,1/3]\), an even positive integer \(k_0\ge 2\), and an infinite sequence of square integral group-ring matrices \(A_m\in M_n(\mathbb Z[G_D])\) (\(m=1,2,\dots\)) such that every \(A_m\) is invertible in \(M_n(\mathbb Q[G_D])\) (so \(\lambda_{G_D}(A_m)\) is injective with bounded inverse on \(\ell^2(G_D)^n\)) and satisfies
   \[
    \mathcal P_{G_D}(A_m)=-m k_0\theta\log 2<0,
    \qquad
    \det_{\mathcal N(G_D)}^{(1)}(A_m)=2^{-m k_0\theta}\in(0,1).
    \tag{2}
   \]
   In particular, \(\mathcal P_{G_D}(A_1)<0\) resolves the unrestricted integral Determinant Conjecture ([Yin_T_A0006_v1](../tasks/Yin_T_A0006_v1.md#contract)) negatively, and at the fixed group \(G_D\) and fixed matrix size \(n\),
   \[
    \inf_{B\in M_n(\mathbb Z[G_D])}\mathcal P_{G_D}(B)=-\infty,
    \qquad
    \inf_{\substack{B\in M_n(\mathbb Z[G_D])\\ \ker\lambda_{G_D}(B)=\{0\}}}\det_{\mathcal N(G_D)}^{(1)}(B)=0.
    \tag{3}
   \]

2. **Individual determinant-class finiteness and sharp logarithmic \(\ell^1\)-norm scaling of the witnesses.**
   Every witness \(A_m\in M_n(\mathbb Z[G_D])\) in part 1 satisfies \(\mathcal P_{G_D}(A_m)>-\infty\) individually and obeys the explicit lower bound
   \[
    \mathcal P_{G_D}(A_m)>-\theta\log\bigl(\|A_m\|_{\ell^1}+1\bigr)
    \qquad(\forall m\ge 1).
    \tag{4}
   \]
   Moreover, choosing the canonical reduced integer lifts \(U_m,V_m\) with coefficients in \(\{0,1,\dots,2^{m k_0}-1\}\) yields \(\|A_m\|_{\ell^1}\le C_0 K_0^m\) for finite constants \(C_0\ge 1\) and \(K_0>1\) independent of \(m\), hence two-sided logarithmic scaling
   \[
    -\theta\log\bigl(\|A_m\|_{\ell^1}+1\bigr)
    <\mathcal P_{G_D}(A_m)
    \le -c_1\log\bigl(\|A_m\|_{\ell^1}+1\bigr)
    \qquad(\forall m\ge 1)
    \tag{5}
   \]
   for a constant \(c_1>0\) independent of \(m\).
   Consequently, the family \((A_m)_{m\ge 1}\) rules out every matrix-independent lower bound \(\mathcal P_G(B)\ge -C(G,n)>-\infty\) while violating neither individual determinant-class finiteness \(\mathcal P_G(B)>-\infty\) nor a logarithmic lower bound in \(\|B\|_{\ell^1}\).

## Argument

### Existence of the trace-excess projection and infinite congruence family

By Theorem 1.1 of OpenAI's characteristic-two direct-finiteness construction ([Ope26a/Yin_U001](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001), audited line-by-line across Sections 1--6 on pp. 1--25 of `Ope26a.pdf`, with Linnik's theorem on the least prime in an arithmetic progression as its sole external theorem input), there exist a finite field \(K_2\) of characteristic two, a finitely presented (hence finitely generated) group \(H_2\), and finite sums \(a_2,b_2\in K_2[H_2]\) satisfying \(a_2b_2=1\) and \(b_2a_2\ne 1\).

Let \(d=[K_2:\mathbb F_2]\ge 1\) and set \(n=2d+1\ge 3\).
By Lemma 2.1 and Proposition 2.2 of OpenAI's determinant construction ([Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#binary-defect-and-rational-projection), audited across pp. 3--4 of `Ope26b.pdf`), representing \(K_2\) on its \(d\)-dimensional \(\mathbb F_2\)-vector space embeds \(K_2[H_2]\hookrightarrow M_d(\mathbb F_2[H_2])\) so that \(X=\rho(a_2)\) and \(Y=\rho(b_2)\) satisfy \(XY=I_d\ne YX\) and \(C=I_d-YX\ne 0\) satisfies \(C^2=C\), \(XC=0\), and \(CY=0\).
In the semidirect product
\[
 G_D=\Biggl(\bigoplus_{h\in H_2}C_3\Biggr)\rtimes H_2,
\]
generated finitely by a finite generating set of \(H_2\) together with the identity-coordinate generator \(z_1\) (\(z_h=hz_1h^{-1}\)), Proposition 2.2 constructs a finite subset \(S\subseteq H_2\setminus\{1\}\) and an orthogonal projection \(P=\operatorname{diag}(I_d,p)\in M_{d+1}(\mathbb Z[1/3][G_D])\) (\(P=P^*=P^2\)) cleared by the odd integer \(D=3^{1+|S|}\ge 3\), with group trace
\[
 \tau_{d+1}(P)=d+\theta,
 \qquad
 \theta=\frac{1}{3}\Bigl(\frac{2}{3}\Bigr)^{|S|}\in\Bigl(0,\frac{1}{3}\Bigr],
\]
whose mod-\(2\) reduction factors as \(\overline P=uv\) for explicit finite-support matrices \(u\in M_{(d+1)\times d}(\mathbb F_2[G_D])\) and \(v\in M_{d\times(d+1)}(\mathbb F_2[G_D])\).

Because \(D=3^{1+|S|}\ge 3\) is odd, \(2\) is coprime to \(D\) and \(2\not\equiv 1\pmod 3\), so the multiplicative order \(k_0:=\operatorname{ord}_D(2)\) is an even integer \(k_0\ge 2\) (specifically \(k_0=2\cdot 3^{|S|}\)).
For every integer \(m\ge 1\), put \(k_m:=m k_0\ge 2\) and \(q_m:=2^{k_m}>1\), so that \(q_m\equiv 1\pmod D\).

### Exact determinant evaluation and unbounded negativity

Fix \(m\ge 1\) and apply Lemmas 3.1--3.2 and Proposition 4.3 of `Ope26b` ([Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#corner-lifting-and-block-shear-determinant), audited across pp. 5--8 of `Ope26b.pdf`) with \(r=d\), \(m_{\mathrm{proj}}=d+1\), \(r+m_{\mathrm{proj}}=2d+1=n\), and \(q=q_m=2^{k_m}\).
First, Lemma 3.1 lifts \(\overline P=uv\) via the finite corner-ring geometric series \(Q_m=e_m+W_m+\cdots+W_m^{k_m-1}\) in \(e_m M_{d+1}((\mathbb Z/q_m\mathbb Z)[G_D])e_m\) (\(e_m=P_{q_m}\), \(W_m=e_m-e_m u_0 v_0 e_m\), \(W_m^{k_m}=0\)) to \(e_m=u_{q_m}v_{q_m}\) over \((\mathbb Z/q_m\mathbb Z)[G_D]\).
Next, for any finite integral lifts \(U_m\in M_{(d+1)\times d}(\mathbb Z[G_D])\) and \(V_m\in M_{d\times(d+1)}(\mathbb Z[G_D])\) of \(u_{q_m}\) and \(v_{q_m}\), Lemma 3.2 verifies that \(q_m\equiv 1\pmod D\) makes \(P+q_m(I_{d+1}-P)=q_m I_{d+1}+(1-q_m)P\) integral and congruent modulo \(q_m\) to \(U_m V_m\), so
\[
 A_m:=\begin{pmatrix}q_m I_d & V_m\\ U_m & q_m^{-1}\bigl(U_m V_m-P-q_m(I_{d+1}-P)\bigr)\end{pmatrix}\in M_n(\mathbb Z[G_D])
 \tag{6}
\]
has integer entries and admits the explicit finite-support rational group-ring inverse \(A_m^{-1}=R_1^{-1}\operatorname{diag}(q_m^{-1}I_d,-q_m P-(I_{d+1}-P))L_1^{-1}\in M_n(\mathbb Q[G_D])\).

Because \(A_m^{-1}\) has finite group support in \(M_n(\mathbb Q[G_D])\), \(\lambda_{G_D}(A_m^{-1})\) is a bounded two-sided inverse to \(\lambda_{G_D}(A_m)\) on \(\ell^2(G_D)^n\).
In particular, \(\ker\lambda_{G_D}(A_m)=\{0\}\) and the spectrum of \(|\lambda_{G_D}(A_m)|\) is contained in \([\|\lambda_{G_D}(A_m)^{-1}\|^{-1},\|\lambda_{G_D}(A_m)\|]\subset(0,\infty)\).
Spectral functional calculus for \(|\lambda_{G_D}(A_m)|=(\lambda_{G_D}(A_m)^*\lambda_{G_D}(A_m))^{1/2}\) therefore gives
\[
 \mathcal P_{G_D}(A_m)
 =\int_{(0,\infty)}\log t\,d\operatorname{Tr}_{G_D}\mathbf 1_{[0,t]}\bigl(|\lambda_{G_D}(A_m)|\bigr)
 =\frac{1}{2}\operatorname{Tr}_{G_D}\log\bigl(\lambda_{G_D}(A_m)^*\lambda_{G_D}(A_m)\bigr).
\]
By Lemmas 4.1--4.2 and Proposition 4.3 of `Ope26b`, the tracial logarithmic derivative vanishes identically along the \(C^1\) invertible block-shear path \(M_m(x)=L_x\operatorname{diag}(q_m I_d,-q_m^{-1}P-(I_{d+1}-P))R_x\) (\(x\in[0,1]\)) in the reduced group \(C^*\)-matrix algebra, reducing \(\frac{1}{2}\operatorname{Tr}_{G_D}\log(\lambda_{G_D}(A_m)^*\lambda_{G_D}(A_m))\) to its value at \(x=0\):
\[
 \mathcal P_{G_D}(A_m)
 =\bigl(d-\tau_{d+1}(P)\bigr)\log q_m
 =-\theta\log(2^{m k_0})
 =-m k_0\theta\log 2<0,
\]
which proves (2) and, letting \(m\to\infty\), both infima in (3).

### Two-sided logarithmic \(\ell^1\)-norm scaling

To verify part 2, note first that the upper-left block of \(A_m\) in (6) is \(q_m I_d\), whose \(d\) diagonal identity-element coefficients contribute \(d q_m\) to \(\|A_m\|_{\ell^1}\).
Hence \(\|A_m\|_{\ell^1}\ge d q_m\ge 2^{m k_0}\) for every integral lift \(A_m\), so \(\log(\|A_m\|_{\ell^1}+1)>\log(2^{m k_0})=m k_0\log 2\).
Multiplying by \(-\theta<0\) and combining with (2) gives
\[
 \mathcal P_{G_D}(A_m)
 =-m k_0\theta\log 2
 >-\theta\log\bigl(\|A_m\|_{\ell^1}+1\bigr)
 \qquad(\forall m\ge 1),
\]
proving (4).

For the matching upper bound on \(\|A_m\|_{\ell^1}\), fix once and for all finite integer-coefficient lifts \(\widetilde u_0\in M_{(d+1)\times d}(\mathbb Z[G_D])\) and \(\widetilde v_0\in M_{d\times(d+1)}(\mathbb Z[G_D])\) of \(u\) and \(v\) with coefficients in \(\{0,1\}\), and let \(u_0,v_0\) be their reductions modulo \(q_m\) in Lemma 3.1.
Let \(F_1\subset G_D\) be the finite union of \(\{1\}\) and the group supports of all entries of \(DP\), \(\widetilde u_0\), and \(\widetilde v_0\), with cardinality \(s_1:=|F_1|\ge 1\).
For every \(m\ge 1\), every entry of \(e_m=P_{q_m}\), \(u_0\), and \(v_0\) over \((\mathbb Z/q_m\mathbb Z)[G_D]\) is supported in \(F_1\), so every entry of \(W_m=e_m-e_m u_0 v_0 e_m\) is supported in the fixed finite product set \(F_4:=F_1^4\) of cardinality \(s_4:=|F_4|\le s_1^4\).
Consequently, for \(0\le j\le k_m-1\), every entry of \(W_m^j\) is supported in \(F_4^j\), and every entry of \(u_{q_m}=Q_m e_m u_0=\sum_{j=0}^{k_m-1}W_m^j e_m u_0\) is supported in \(F_4^{k_m-1}F_1^2\) (since \(1\in F_1\subseteq F_4\)), whose cardinality is at most \(s_1^2 s_4^{k_m}\), while every entry of \(v_{q_m}=v_0 e_m\) is supported in \(F_1^2\) of cardinality at most \(s_1^2\).

Choose \(U_m\) and \(V_m\) to be the canonical integer lifts of \(u_{q_m}\) and \(v_{q_m}\) whose coefficients on each group element lie in \(\{0,1,\dots,q_m-1\}\).
Then
\[
 \|V_m\|_{\ell^1}\le d(d+1)s_1^2 q_m,
 \qquad
 \|U_m\|_{\ell^1}\le d(d+1)s_1^2 s_4^{k_m} q_m.
\]
Using submultiplicativity \(\|U_m V_m\|_{\ell^1}\le\|U_m\|_{\ell^1}\|V_m\|_{\ell^1}\) and \(q_m^{-1}\|P+q_m(I_{d+1}-P)\|_{\ell^1}\le\|P\|_{\ell^1}+d+1\), the total \(\ell^1\)-norm of \(A_m\) in (6) satisfies
\[
 \|A_m\|_{\ell^1}
 \le d q_m+\|V_m\|_{\ell^1}+\|U_m\|_{\ell^1}+q_m^{-1}\|U_m\|_{\ell^1}\|V_m\|_{\ell^1}+\|P\|_{\ell^1}+d+1
 \le C_0(2 s_4)^{k_m}
 =C_0 K_0^m,
\]
where \(K_0:=(2 s_4)^{k_0}\ge 2^{k_0}>1\) and \(C_0\ge 1\) depends only on \(d\), \(s_1\), and \(\|P\|_{\ell^1}\).
Therefore \(\log(\|A_m\|_{\ell^1}+1)\le\log(2C_0 K_0^m)\le m\log(2C_0 K_0)\) for all \(m\ge 1\), which combined with (2) yields the right-hand inequality of (5) with \(c_1:=k_0\theta\log 2/\log(2C_0 K_0)>0\).
This proves every assertion of part 2.

## Provenance and comparison with the torsion-free universal counterexample

Provenance: `mixed` (assembling the fully audited characteristic-two direct-finiteness theorem [Ope26a/Yin_U001](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001) and nine-page determinant construction [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) with the infinite congruence family \(q_m=2^{m k_0}\) and two-sided logarithmic \(\ell^1\)-norm calibration for [Yin_T_A0006_v1](../tasks/Yin_T_A0006_v1.md#contract)).
In parallel, on Chiodo's finitely presented **torsion-free** universal group \(U\), [C434](../claims/Yin_C_A0434_v1.md#statement) (independently reviewed at its conditional scope in [R376](../audits/reviews/Yin_R_A0376_v1.md#rational-determinants)) realizes every \(r\in\mathbb Q_{>0}\) as \(\det_{\mathcal N(U)}^{(1)}(B)=r\) (\(\mathcal P_U(B)=\log r\in\mathbb R\), again giving \(\inf_{B\in M_2(\mathbb Z[U])}\mathcal P_U(B)=-\infty\) with \(\mathcal P_U(B)>-\infty\) individually) conditionally on the statement-level `MD26` characteristic-\(p\) torsion-free direct-finiteness input ([MD26/Yin_U001](../audits/literature/MD26/Yin_U001.md#md26-u001)).
Because the discrete-group contract [Yin_T_A0006_v1](../tasks/Yin_T_A0006_v1.md#contract) imposes no torsion-freeness restriction, the fully audited `Ope26a`--`Ope26b` chain above discharges all source-proof obligations unconditionally save the classical 1944 theorem of Linnik.

## Current assessment

[Selected decision](#decision-proved)

## Assessment history

### Decision proved

| Field | Value |
| --- | --- |
| date | 2026-12-13T11:37 |
| status | proved |
| reason | The complete source proofs of Ope26a (Sections 1--6) and Ope26b (Sections 1--5) and the project congruence-sequence and two-sided logarithmic l^1-norm calibration have been audited and independently verified end to end, with Linnik's classical least-prime theorem as sole external input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact hypotheses, quantifiers, and conclusions of Parts 1 and 2, including negative resolution of A0006 v1, fixed-size unbounded negativity, and two-sided logarithmic l^1-norm scaling. |
| argument | [Complete argument](#argument) | Infinite congruence family q_m = 2^{m k_0}, rational group-ring invertibility, spectral logarithmic determinant evaluation, and lower/upper l^1-norm bounds. |
| dependency | [Characteristic-two direct-finiteness audit](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001) | Complete proof audit of Theorem 1.1 of Ope26a (Sections 1--6, pp. 1--25), using Linnik's theorem as sole external input. |
| dependency | [Integral determinant counterexample audit](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) | Complete nine-page proof audit of Ope26b (Sections 1--5, pp. 1--9), including trace-excess projection, mod-2^k corner lifting, rational inverse, and block-shear logarithmic derivative. |
| review | [Independent full-chain completion finding](../audits/reviews/Yin_R_A0404_v1.md#c462-and-a0006-completion-finding) | Complete independent verification of Statement, Argument, and transitive Ope26a/Ope26b primary-source proofs. |
