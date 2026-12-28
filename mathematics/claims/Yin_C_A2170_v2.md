---
author: Yin
---

# Unsigned Markov-Gram Nash decay, signed-trinomial modulus oscillation, wreath resolvent profiles and carry-erasure boundaries on torsion-free group rings

On the subordination-collapsed integer-Gram pencil \(M(c)=(1+c)T_0 T_0^*+EE^*\in M_m(\mathbb Z[G])\) of [C2167 v2](Yin_C_A2167_v2.md#statement), testing contrasting torsion-free regimes separates unsigned Laplacian pencils from signed group-ring cancellations.
In the unsigned Markov-Gram class \(T_0 T_0^*=d_0 I-\sum_{s\in S_1}p_s\lambda_s\), positivity of \(z_c=M(c)^{-1}\delta_e\) and coset-summed one-dimensional Nash inequalities force the unconditional differential inequality \(-\widetilde\psi'(s)\ge c_1 e^s\widetilde\psi(s)^3\) and \(\psi(c)\le C c^{-1/2}\) across all torsion-free groups.
For signed trinomials, \(120^\circ\) Hilbert-space locking and \(O(1)\) real-modulus oscillation break superlevel coarea bounds, and on the torsion-free wreath benchmark \(K=[1-(1-x_0)U\ \ 1]\) over \(\mathbb Z\wr\mathbb Z\) ([C1849](Yin_C_A1849_v1.md#statement)) decoupled Schur continued fractions yield \(\widetilde\psi(s)=\frac{\pi^2}{6s^2}+O(s^{-5/2}\sqrt{\log s})\), refuting every single-scale differential inequality \(-\widetilde\psi'(s)\ge c_1 e^s\widetilde\psi(s)^\kappa\) (\(\kappa>1\)).
On the terminal binomial-product trial \(x=b\,u^*u\) of [C1323](Yin_C_A1323_v1.md#statement) and [C2167 v2 Part 2](Yin_C_A2167_v2.md#statement), exact tree-resolvent evaluation shows that balanced base-\(M\) layer \(2L\) and above are already erased everywhere on \(F_2\) for \(b=1+a+b_{\mathrm{gen}}\) despite \(D(0)=4/3>1\), while both Hausdorff--Young flatness and top-layer carry erasure hold verbatim on the \(2\)-torsion counterexample of [C1114](Yin_C_A1114_v1.md#statement).

These results were obtained for Yin on 28 December 2026 UTC for the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S110](../strategies/Yin_S_A0110.md#route), [S49](../strategies/Yin_S_A0049.md#route), and [S3](../strategies/Yin_S_A0003.md#route), and revised in `v2` following [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2170-v1-finding).

## Statement

For any discrete group \(G\ne\{e\}\) with left regular von Neumann algebra \((\mathcal N(G),\tau_G)\) and any \(L=[T_0\ \ E]\in M_{m,m+1}(\mathbb Z[G])\) satisfying \(0<\lambda I_m\le LL^*\le K I_m\), put \(D=I-E^*(LL^*)^{-1}E\in C_r^*(G)_+\) (\(0\le D\le I\)), \(M(c)=(1+c)T_0 T_0^*+EE^*\in M_m(\mathbb R[G])_+\), \(U_c=(I+cD)^{-1}\ge(1+c)^{-1}I>0\), \(\psi(c)=\tau_G(U_c)\), \(\widetilde\psi(s)=\psi(e^s)\), \(\mathcal S_{\mathrm{good}}=\{s\ge0:-\widetilde\psi'(s)\le\frac{1}{2}\widetilde\psi(s)\}\), \(u_c=U_c\delta_e\in\ell^2(G)\), \(\mu_c(g)=|u_c(g)|^2/\|u_c\|_2^2\), \(z_c=M(c)^{-1}E\delta_e\in\ell^2(G)^m\), and \(\mathcal E_4(c)=\|\mu_c\|_{\ell^2(G)}^2=\|u_c\|_{\ell^4(G)}^4/\|u_c\|_{\ell^2(G)}^4\).

1. **Collision sandwich, unsigned Markov-Gram Nash decay, and signed-trinomial modulus oscillation.**
   * For every discrete group \(G\ne\{e\}\) and every \(c>0\), \(\psi(c)^2\le\mu_c(e)^2\le\mathcal E_4(c)\le\|\mu_c\|_{\ell^\infty(G)}\), with \(\mathcal E_4(c)\le\|\mu_c\|_{\ell^\infty(G)}\le 2\psi(c)\) whenever \(\log c\in\mathcal S_{\mathrm{good}}\).
   * Suppose \(G\ne\{e\}\) is torsion-free, \(m=1\), \(E=1\), and \(T_0 T_0^*=d_0 I-\sum_{s\in S_1}p_s\lambda_s\in\mathbb Z[G]\) where \(S_1=S_1^{-1}\subset G\setminus\{e\}\) is nonempty finite, \(p_s=p_{s^{-1}}>0\), and \(d_0=\sum_{s\in S_1}p_s\).
     Then \(z_c\ge0\) pointwise on \(G\) with \(\|z_c\|_{\ell^1(G)}=1\), every \(s\in\mathcal S_{\mathrm{good}}\) satisfies
     \[
       -\widetilde\psi'(s)\ge c_1 e^s\widetilde\psi(s)^3,\qquad c_1=\frac{\min_{s_*\in S_1}p_{s_*}}{16 K^6}>0, \tag{1}
     \]
     and across **all** scales \(s\ge0\) (\(c=e^s\ge1\)) one has \(\widetilde\psi(s)\le C e^{-s/2}\) (\(\psi(c)\le C c^{-1/2}\)) with \(C=\max\{1,(2c_1)^{-1/2}\}\).
   * Conversely, let \(m=1\), \(E=1\), and let \(T_0=\sum_{s\in S_0}\sigma_s\lambda_s\in\mathbb Z[G]\) be any signed trinomial (\(|S_0|=3\), \(\sigma_s\in\{\pm1\}\)) on a discrete group \(G\).
     For every \(c>0\), \(z_c=(I+(1+c)T_0 T_0^*)^{-1}\delta_e\in\ell^2(G;\mathbb R)\) and its signed translates \(v_s=\sigma_s\lambda_s^*z_c\) satisfy, for every ordering \(S_0=\{s_1,s_2,s_3\}\),
     \[
       \langle v_{s_1},v_{s_2}\rangle_{\ell^2(G)}=-\frac{1}{2}\|z_c\|_2^2+\frac{1}{2}\|T_0^*z_c\|_2^2-\langle T_0^*z_c,v_{s_3}\rangle_{\ell^2(G)},
       \qquad
       \sum_{s_1,s_2\in S_0}\bigl\||z_c(s_1\cdot)|-|z_c(s_2\cdot)|\bigr\|_{\ell^2(G)}^2\ge\frac{3}{8}\|z_c\|_{\ell^2(G)}^2-\frac{3}{4}\|T_0^*z_c\|_{\ell^2(G)}^2. \tag{2}
     \]

2. **Contrasting exact profiles on \(\mathbb Z\) and \(\mathbb Z\wr\mathbb Z\) and refutation of single-scale ODEs.**
   * On \(G=\mathbb Z=\langle t\rangle\) with \(L=[1-t\ \ 1]\) and \(\rho=\frac{2c+3-\sqrt{4c+5}}{2(1+c)}\in(0,1)\), for every \(c>0\) and \(n\in\mathbb Z\) one has \(z_c(n)=\frac{\rho^{|n|}}{\sqrt{4c+5}}\), \(\psi(c)=\frac{1}{1+c}+\frac{c}{(1+c)\sqrt{4c+5}}=\frac{1}{2}c^{-1/2}+O(c^{-1})\), \(\mathcal E_4(c)=\frac{1}{2}c^{-1/2}+O(c^{-1})\), and \(\|T_0^*z_c\|_2^2=\frac{2(1-\rho)}{(4c+5)(1+\rho)}=\frac{1}{4}c^{-3/2}+O(c^{-2})\).
   * On \(G=\mathbb Z\wr\mathbb Z=(\bigoplus_{j\in\mathbb Z}\mathbb Z)\rtimes\langle U\rangle\) with lamp generator \(x_0\) at \(0\) and [C1849](Yin_C_A1849_v1.md#statement)'s injective wreath pencil \(L=[1-(1-x_0)U\ \ 1]\), under the lamp-Fourier identification \(\ell^2(G)\cong L^2(\mathbb T^{\mathbb Z},\mathbb P;\ell^2(\mathbb Z))\) sending \(\delta_{U^n a}\mapsto\chi_\theta(a)e_n\) (\(w_m(\theta)=1-e^{i\theta_{-m}}\)), \(F_0(\theta)=\langle M(c)(\theta)^{-1}e_0,e_0\rangle=(1+B_+(\theta_{-1},\ldots)+B_-(\theta_0,\ldots))^{-1}\) decouples into independent half-line continued fractions \(B_+=\frac{(1+c)(1+B'_+)}{1+B'_++(1+c)|w_1|^2}\) and \(B_-=\frac{(1+c)(1+B'_-)}{2+c+B'_-}|w_0|^2\), while \(z_c=M(c)^{-1}\delta_e\) satisfies the exact identity
     \[
       \|z_c(U\cdot)-z_c\|_{\ell^2(G)}^2+\|z_c(x_0 U\cdot)-z_c\|_{\ell^2(G)}^2=4\|z_c\|_{\ell^2(G)}^2\qquad(c>0) \tag{3}
     \]
     and the asymptotic resolvent profile
     \[
       \widetilde\psi(s)=\frac{\pi^2}{6s^2}+O\left(\frac{\sqrt{\log s}}{s^{5/2}}\right)\qquad(s\to\infty). \tag{4}
     \]
     Consequently, no differential inequality \(-\widetilde\psi'(s)\ge c_1 e^s\widetilde\psi(s)^\kappa\) (for any finite \(\kappa>1\) and \(c_1>0\)) can hold on \(\mathcal S_{\mathrm{good}}\) across torsion-free groups.

3. **Scalar carry-erasure floor, exact \(F_2\) top-layer erasure at \(D(0)=4/3\), and torsion-blindness on `C1114`.**
   * Let \(G\ne\{e\}\) be torsion-free, let \(0\ne b=\sum_{s\in S}b_s s\in\mathbb Z[G]\) (\(k=1,r=0\)), and put \(T=b^*b\) and \(D(t)=\exp(\tau_G\log(T+t))\) (\(t\ge0\)).
     Over all binomial trials \(u=\prod_{i=1}^L(M+\sigma_i w_i)\) (\(M\ge2,L\ge1,\sigma_i\in\{\pm1\},w_i\in G\setminus\{e\}\)) with \(x=b\,u^*u\in\mathbb Z[G]\),
     \[
       \inf_{M,L,\sigma_i,w_i}\frac{\langle x,b\rangle_{\ell^2(G)}}{M^{2L}}=D(0),\qquad
       \frac{\|x\|_{\ell^\infty(G)}}{M^{2L}}\ge\frac{\max_{s\in S}|x(s)|}{M^{2L}}\ge\frac{D(0)}{\|b\|_{\ell^1(G)}}. \tag{5}
     \]
   * On \(\mathbb Z^2=\langle t_1,t_2\rangle\) with \(b=1+t_1+t_2\), \(D(0)\ge 18^{1/6}>3/2\) gives \(\max_{s\in\{e,t_1,t_2\}}|x(s)|>\frac{1}{2}M^{2L}\), so for every odd \(M\ge3\) and \(L\ge1\) the balanced base-\(M\) digits in layer \(2L\) and above (\(j\ge 2L\)) never vanish identically across \(\mathbb Z^2\).
     By contrast, on \(F_2=\langle a,b_{\mathrm{gen}}\rangle\) with \(b=1+a+b_{\mathrm{gen}}\), one has \(D(0)=4/3\) and \(\lim_{t\downarrow0^+}\|b D(t)(T+tI)^{-1}\|_{\ell^\infty(F_2)}=4/9<1/2\); hence for every sufficiently large odd \(M\ge3\) there exists a trial \(u=\prod_{i=1}^L(M+\sigma_i w_i)\) on \(F_2\) whose integer product \(x=b\,u^*u\) satisfies \(\|x\|_{\ell^\infty(F_2)}<\frac{1}{2}M^{2L}\) (erasing every balanced base-\(M\) digit in layer \(2L\) and above across all \(g\in F_2\), while \(\max_{s\in\{e,a,b_{\mathrm{gen}}\}}|x(s)|\ge\frac{4}{9}M^{2L}>\frac{1}{2}M^{2L-1}\) forbids erasing all balanced base-\(M\) digits in layer \(2L-1\) and above).
   * On the finitely presented \(2\)-torsion counterexample \((\Gamma,b)\) of [C1114](Yin_C_A1114_v1.md#statement) (\(T=b^*b\) injective with \(\tau_\Gamma\log T=-\infty\)), inequalities (4)--(5), the scale sequence \(S_n\to\infty\) with \(\|\widehat v_{e^{-S_n}}\|_{\ell^q(\Gamma)}/\|v_{e^{-S_n}}\|_{L^2(\mathcal N(\Gamma))}\to0\) (\(2<q\le\infty\)), and top-layer base-\(M\) carry erasure \(\|b\,u^*u\|_{\ell^2(\Gamma)}<\frac{1}{4}M^{2L}\) of [C2167 v2 Part 2](Yin_C_A2167_v2.md#statement) all hold verbatim.

## Argument

### Unsigned Nash differential inequality and signed-trinomial rigidity

In part 1, \(0<(1+c)^{-1}I\le U_c\le I\) gives \(0<\|u_c\|_2^2=\tau_G(U_c^2)\le\tau_G(U_c)=\psi(c)=u_c(e)\), whence \(\mu_c(e)=u_c(e)^2/\|u_c\|_2^2\ge\psi(c)\) and \(\psi(c)^2\le\mu_c(e)^2\le\sum_{g\in G}\mu_c(g)^2=\mathcal E_4(c)\le\|\mu_c\|_{\ell^\infty(G)}\).
For every \(g\in G\), Cauchy--Schwarz and right-translation invariance of \(U_c\) give \(|u_c(g)|=|\langle U_c^{1/2}\delta_e,U_c^{1/2}\rho_{g^{-1}}\delta_e\rangle|\le\tau_G(U_c)=\psi(c)\), while differentiating \(\widetilde\psi(s)=\tau_G((I+e^s D)^{-1})\) gives \(\|u_{e^s}\|_2^2=\tau_G(U_{e^s}^2)=\widetilde\psi(s)+\widetilde\psi'(s)\), which is at least \(\frac{1}{2}\psi(c)\) whenever \(s=\log c\in\mathcal S_{\mathrm{good}}\), proving \(\|\mu_c\|_{\ell^\infty(G)}\le\psi(c)^2/(\frac{1}{2}\psi(c))=2\psi(c)\).

Next assume \(G\ne\{e\}\) is torsion-free, \(m=1\), \(E=1\), and \(T_0 T_0^*=d_0 I-\sum_{s\in S_1}p_s\lambda_s\).
Because \(\langle T_0 T_0^*\xi,\xi\rangle=\frac{1}{2}\sum_{s\in S_1}p_s\|\lambda_s^*\xi-\xi\|_2^2=0\) forces invariance along infinite \(\langle s_*\rangle\cong\mathbb Z\) (\(s_*\in S_1\)), \(T_0^*\) and \(T_0\) are injective on \(\ell^2(G)\), satisfying all hypotheses of [C2167 v2 Part 1](Yin_C_A2167_v2.md#statement).
Put \(P=d_0^{-1}\sum_{s\in S_1}p_s\lambda_s\) and \(\alpha=\frac{(1+c)d_0}{1+(1+c)d_0}\in(0,1)\); since \(\|P\|_{\mathrm{op}}\le1\) and \(P\) preserves \(\ell^1(G)_+\) isometrically, \(z_c=(1+(1+c)d_0)^{-1}\sum_{k=0}^\infty\alpha^k P^k\delta_e\) converges in \(\ell^1(G)\cap\ell^2(G)\) with \(z_c\ge0\) and \(\|z_c\|_{\ell^1(G)}=1\).
For any nonzero \(f\in\ell^1(\mathbb Z)\), \(\widehat f(\theta)=\sum_{n\in\mathbb Z}f(n)e^{-in\theta}\) obeys \(|\widehat f(\theta)|\le\|f\|_1\) and \(|1-e^{i\theta}|^2=4\sin^2(\theta/2)\ge\frac{4}{\pi^2}\theta^2\) on \([-\pi,\pi]\); splitting \(\int_{-\pi}^\pi|\widehat f(\theta)|^2\frac{d\theta}{2\pi}\) at \(\eta=\frac{\pi}{2}\|f\|_2^2/\|f\|_1^2\in(0,\frac{\pi}{2}]\) gives \(\|f\|_2^2\le\frac{\eta}{\pi}\|f\|_1^2+\frac{\pi^2}{4\eta^2}\|f-\lambda_1^*f\|_2^2=\frac{1}{2}\|f\|_2^2+\frac{\|f\|_1^4}{\|f\|_2^4}\|f-\lambda_1^*f\|_2^2\), proving \(\|f-\lambda_1^*f\|_{\ell^2(\mathbb Z)}^2\ge\frac{1}{2}\|f\|_2^6/\|f\|_1^4\).
Choose \(s_*\in S_1\) minimizing \(p_{s_*}\); because \(G\) is torsion-free and \(s_*\ne e\), \(H=\langle s_*\rangle\cong\mathbb Z\).
Decomposing \(G=\bigsqcup_{\omega\in H\backslash G}H\omega\) with \(a_\omega=\|z_c|_{H\omega}\|_2^2\) and \(b_\omega=\|z_c|_{H\omega}\|_1\) (\(\sum_\omega b_\omega=1\)), Hölder's inequality \((\sum_{b_\omega>0}a_\omega)^3\le(\sum_{b_\omega>0}a_\omega^3 b_\omega^{-4})(\sum_{b_\omega>0}b_\omega^2)^2\) (with \(\sum b_\omega^2\le 1\)) sums the \(\mathbb Z\)-Nash bound across cosets, and since \(s_*\ne s_*^{-1}\) in torsion-free \(G\) with \(p_{s_*}=p_{s_*^{-1}}\),
\[
  \|T_0^*z_c\|_2^2=\frac{1}{2}\sum_{s\in S_1}p_s\|\lambda_s^*z_c-z_c\|_2^2\ge p_{s_*}\|\lambda_{s_*}^*z_c-z_c\|_2^2\ge\frac{p_{s_*}}{2}\|z_c\|_2^6.
\]
Moreover, at \(m=1,E=1\), \(X=T_0 T_0^*\in[0,K-1]\) commutes with \(U_c=(I+X)(I+(1+c)X)^{-1}\), so \(M(c)^{-1}=(I+X)^{-1}U_c\ge K^{-1}U_c>0\) and \(\|z_c\|_2^2=\tau_G(M(c)^{-2})\ge K^{-2}\tau_G(U_c^2)=K^{-2}\|u_c\|_2^2\).
For \(s=\log c\in\mathcal S_{\mathrm{good}}\), \(\|u_c\|_2^2\ge\frac{1}{2}\widetilde\psi(s)\) gives \(\|z_c\|_2^6\ge\frac{1}{8K^6}\widetilde\psi(s)^3\), and combining with \(\|T_0^*z_c\|_2^2\le e^{-s}(-\widetilde\psi'(s))\) from [C2167 v2 (3)](Yin_C_A2167_v2.md#statement) yields \(-\widetilde\psi'(s)\ge\frac{p_{s_*}}{16K^6}e^s\widetilde\psi(s)^3\), proving (1).
To deduce \(\widetilde\psi(s)\le C e^{-s/2}\) for all \(s\ge0\), put \(c_2=\min\{1,2c_1\}>0\) and \(g(s)=\widetilde\psi(s)^{-2}-c_2 e^s\); since \(0<\widetilde\psi(0)\le1\), \(g(0)\ge0\).
If \(g(s_1)<0\) for some \(s_1>0\), let \(s_0=\sup\{s\in[0,s_1]:g(s)\ge0\}\), so \(g(s_0)=0\) and \(g(s)<0\) on \((s_0,s_1]\); on \((s_0,s_1]\), \(s\in\mathcal S_{\mathrm{good}}\) implies \(g'(s)=-2\widetilde\psi(s)^{-3}\widetilde\psi'(s)-c_2 e^s\ge(2c_1-c_2)e^s\ge0>g(s)\), while \(s\notin\mathcal S_{\mathrm{good}}\) (\(-\widetilde\psi'(s)>\frac{1}{2}\widetilde\psi(s)\)) implies \(g'(s)>\widetilde\psi(s)^{-2}-c_2 e^s=g(s)\), so \(\frac{d}{ds}(e^{-s}g(s))>0\) on \((s_0,s_1]\), contradicting \(e^{-s_1}g(s_1)<0=e^{-s_0}g(s_0)\).

For a signed trinomial \(T_0=\sum_{s\in S_0}\sigma_s\lambda_s\), put \(r=T_0^*z_c=v_{s_1}+v_{s_2}+v_{s_3}\in\ell^2(G;\mathbb R)\).
Expanding \(\|r-v_{s_3}\|_2^2=\|v_{s_1}+v_{s_2}\|_2^2\) with \(\|v_{s_i}\|_2=\|z_c\|_2\) gives the inner-product identity in (2).
At each \(x\in G\), order \(|v_{(1)}(x)|\ge|v_{(2)}(x)|\ge|v_{(3)}(x)|\ge0\) (if \(v_{(1)}(x)=0\) then \(|v_{(1)}(x)|\le 2(|v_{(1)}(x)|-|v_{(3)}(x)|)+|r(x)|\) holds trivially, so assume \(|v_{(1)}(x)|>0\) with sign \(\epsilon_1=\operatorname{sgn}(v_{(1)}(x))\in\{\pm1\}\)).
If \(\epsilon_1 v_{(2)}(x)\ge0\), then \(|r(x)|\ge\epsilon_1 r(x)=|v_{(1)}|+|v_{(2)}|+\epsilon_1 v_{(3)}\ge|v_{(1)}|+|v_{(2)}|-|v_{(3)}|\ge|v_{(1)}|\); if \(\epsilon_1 v_{(2)}(x)<0\) and \(\epsilon_1 v_{(3)}(x)\ge0\), then \(\epsilon_1 r(x)=|v_{(1)}|-|v_{(2)}|+|v_{(3)}|\ge0\), so \(2(|v_{(1)}|-|v_{(3)}|)+|r(x)|=3|v_{(1)}|-|v_{(2)}|-|v_{(3)}|\ge|v_{(1)}|\); finally, if \(\epsilon_1 v_{(2)}(x)<0\) and \(\epsilon_1 v_{(3)}(x)<0\), then \(|v_{(1)}|\ge|v_{(2)}|+|v_{(3)}|\) implies \(|v_{(1)}|\ge 2|v_{(3)}|\) and \(2(|v_{(1)}|-|v_{(3)}|)\ge|v_{(1)}|\), whereas \(|v_{(1)}|<|v_{(2)}|+|v_{(3)}|\) implies \(|r(x)|=|v_{(2)}|+|v_{(3)}|-|v_{(1)}|\) and \(2(|v_{(1)}|-|v_{(3)}|)+|r(x)|=|v_{(1)}|+|v_{(2)}|-|v_{(3)}|\ge|v_{(1)}|\).
In all cases \(|v_{(1)}|\le 2(|v_{(1)}|-|v_{(3)}|)+|r(x)|\), so \(\frac{1}{3}\sum_{s\in S_0}z_c(sx)^2\le|v_{(1)}|^2\le 8(|v_{(1)}|-|v_{(3)}|)^2+2|r(x)|^2\le\frac{8}{3}\sum_{s_1,s_2\in S_0}(|z_c(s_1 x)|-|z_c(s_2 x)|)^2+2|(T_0^*z_c)(x)|^2\); summing over \(x\in G\) proves (2).

### Exact Fourier and wreath continued-fraction profiles

In part 2, on \(G=\mathbb Z\), Fourier transform sends \(M(c)\) to \(1+(1+c)(2-2\cos\theta)=\frac{1+c}{\rho}(1-\rho e^{i\theta})(1-\rho e^{-i\theta})\), whose geometric-series partial fraction gives \(z_c(n)=\frac{\rho^{|n|}}{\sqrt{4c+5}}\) and all stated moments.
On \(G=\mathbb Z\wr\mathbb Z\) with \(T_0=1-(1-x_0)U\), under \(\mathcal U(\delta_{U^n a})(\theta)=\chi_\theta(a)e_n\) we have \(T_0(\theta)e_n=e_n-w_{n+1}(\theta)e_{n+1}\) and \((T_0(\theta)^*\xi)_n=\xi_n-\overline{w_{n+1}(\theta)}\xi_{n+1}\), so \(F_0(\theta)^{-1}=\inf_{\xi\in\ell^2(\mathbb Z),\,\xi_0=1}(\sum_n|\xi_n|^2+(1+c)\sum_n|\xi_n-\overline{w_{n+1}}\xi_{n+1}|^2)\) splits at \(\xi_0=1\) into the stated independent half-line Schur recursions for \(B_+\) and \(B_-\).
For almost every \(\theta\in\mathbb T^{\mathbb Z}\) (\(w_m(\theta)\ne0\) for all \(m\in\mathbb Z\)), conjugating \(M(c)(\theta)\) by the diagonal unitary \(V_\theta e_m=(\prod_{k\le m}\frac{w_k(\theta)}{|w_k(\theta)|})e_m\) (normalized at \(m=0\)) makes \(V_\theta^*M(c)(\theta)V_\theta\) real symmetric, so \((V_\theta^*M(c)(\theta)^{-1}e_0)_n\in\mathbb R\) and \(F_{n+1}(\theta)\overline{F_n(\theta)}\in\mathbb R\cdot w_{n+1}(\theta)\).
Because \((1+e^{-i\theta_{-(n+1)}})w_{n+1}(\theta)=(1+e^{-i\theta_{-(n+1)}})(1-e^{i\theta_{-(n+1)}})=-2i\sin\theta_{-(n+1)}\in i\mathbb R\) is purely imaginary, \(\operatorname{Re}\langle(\lambda_U^*+\lambda_{x_0 U}^*)z_c,z_c\rangle=0\), proving \(\|\lambda_U^*z_c-z_c\|_2^2+\|\lambda_{x_0 U}^*z_c-z_c\|_2^2=4\|z_c\|_2^2\) and hence (3).

By [C1849 (1)](Yin_C_A1849_v1.md#statement) at \(a=0\), \(T_0=X_0\) is injective with \(\|X_0\|_{\mathrm{op}}\le 3\) and \(F_0(t)=\tau_G(\mathbf 1_{[0,e^{-t}]}(|X_0|))=\frac{\pi^2}{24 t^2}+O(t^{-5/2}\sqrt{\log t})\) for \(t\ge2\).
Since \(T_0 T_0^*\) has the same spectral distribution as \(|X_0|^2\) and \(D=T_0 T_0^*(I+T_0 T_0^*)^{-1}\), setting \(e^{s'}=1+e^s\) and integrating by parts gives
\[
  \widetilde\psi(s)=\int_{-\log 3}^\infty\frac{1+e^{-2t}}{1+e^{s'-2t}}\,d(-F_0(t))
  =O(e^{-s})+\int_{-\log 3}^\infty F_0(t)\frac{2e^{s'-2t}}{(1+e^{s'-2t})^2}\,dt.
\]
Substituting \(u=2t-s'\) (\(t=\frac{s'+u}{2}\)) and integrating against the probability density \(\frac{e^{-u}}{(1+e^{-u})^2}\,du\) proves (4).
If \(-\widetilde\psi'(s)\ge c_1 e^s\widetilde\psi(s)^\kappa\) held on \(\mathcal S_{\mathrm{good}}\) for some \(\kappa>1\) and \(c_1>0\), then for large \(S\) the bad subset \([S,2S]\setminus\mathcal S_{\mathrm{good}}\) satisfies \(\widetilde\psi(2S)\cdot|[S,2S]\setminus\mathcal S_{\mathrm{good}}|\le\int_{[S,2S]\setminus\mathcal S_{\mathrm{good}}}\widetilde\psi(s)\,ds\le 2\int_S^{2S}(-\widetilde\psi'(s))\,ds\le 2\widetilde\psi(S)\), so \(|[S,2S]\setminus\mathcal S_{\mathrm{good}}|\le 2\widetilde\psi(S)/\widetilde\psi(2S)=8+o(1)\) by (4); since \(\frac{d}{ds}(\widetilde\psi(s)^{1-\kappa})\ge(\kappa-1)c_1 e^s\) on \([S,2S]\cap\mathcal S_{\mathrm{good}}\) and \(\ge0\) everywhere, integrating over \([S,2S]\cap\mathcal S_{\mathrm{good}}\) (of Lebesgue measure \(\ge S-9\), hence \(\ge\int_S^{2S-9}(\kappa-1)c_1 e^s\,ds\)) would force \(\widetilde\psi(2S)^{1-\kappa}\ge(\kappa-1)c_1(e^{2S-9}-e^S)\), contradicting \(\widetilde\psi(2S)^{1-\kappa}\asymp S^{2(\kappa-1)}\).

### Carry floor, exact Kesten-McKay tree evaluation on F_2, and C1114 torsion-blindness

In part 3, for \(v=M^{-2L}u^*u\) on torsion-free \(G\), \(\tau_G\log v=0\) by [C1323](Yin_C_A1323_v1.md#statement), so for every \(t>0\) Jensen's inequality and bounded Fuglede--Kadison determinant multiplicativity give \(M^{-2L}\langle x,b\rangle+t\tau_G(v)=\tau_G(v^{1/2}(T+tI)v^{1/2})\ge\exp(\tau_G\log(v^{1/2}(T+tI)v^{1/2}))=D(t)\); letting \(t\downarrow0^+\) gives \(M^{-2L}\langle x,b\rangle\ge D(0)\) and \(|\langle x,b\rangle|\le\|b\|_1\max_{s\in S}|x(s)|\).
Conversely, for any \(t>0\), \(\widetilde v_t=D(t)(T+tI)^{-1}\in\mathcal N(G)_+^\times\) has real group-basis coefficients and \(\tau_G\log\widetilde v_t=0\), so the upper-bound Trotter product approximation in [C1323](Yin_C_A1323_v1.md#the-penalized-formula) supplies trials \(v=M^{-2L}u^*u\) arbitrarily close to \(\widetilde v_t\) in \(L^2(\mathcal N(G))\), sending \(M^{-2L}\langle x,b\rangle=\tau_G(Tv)\to D(t)\tau_G(T(T+tI)^{-1})\le D(t)\downarrow D(0)\) and proving (5).

On \(\mathbb Z^2\), for each fixed \(\theta_1\in[-\pi,\pi]\), Jensen's formula in \(z=e^{i\theta_2}\) gives \(\int_{-\pi}^\pi\log|1+e^{i\theta_1}+e^{i\theta_2}|^2\frac{d\theta_2}{2\pi}=\log^+(2+2\cos\theta_1)\ge0\), which is at least \(\log 3\) on \(|\theta_1|\le\pi/3\) (measure \(1/3\)) and at least \(\log 2\) on \(\pi/3<|\theta_1|\le\pi/2\) (measure \(1/6\)), so \(D(0)\ge 3^{1/3}2^{1/6}=18^{1/6}>(729/64)^{1/6}=3/2\) (as \(18\cdot 64=1152>729\)), forcing \(\max_{s\in S}|x(s)|>\frac{1}{2}M^{2L}\); since an integer whose balanced base-\(M\) digits (\(|d|\le\frac{M-1}{2}\) for odd \(M\ge3\)) all vanish in layers \(j\ge 2L\) has modulus at most \(\frac{M-1}{2}\frac{M^{2L}-1}{M-1}=\frac{1}{2}(M^{2L}-1)<\frac{1}{2}M^{2L}\), the digits of \(x\) in layers \(j\ge 2L\) cannot all vanish identically.

On \(F_2=\langle a,b_{\mathrm{gen}}\rangle\), embed \(F_2\hookrightarrow\Gamma_3=\langle s_1\rangle*\langle s_2\rangle*\langle s_3\rangle\) (\(s_i^2=e\)) via \(a=s_1 s_2\) and \(b_{\mathrm{gen}}=s_1 s_3\), so \(b=s_1 A_{\mathbb T_3}\) and \(T=b^*b=A_{\mathbb T_3}^2\) where \(A_{\mathbb T_3}=s_1+s_2+s_3\) is the adjacency operator of the \(3\)-regular tree \(\mathbb T_3\).
For \(y>0\), the unique radial \(\ell^2(\Gamma_3)\) solution to \((iyI-A_{\mathbb T_3})G_{iy}=\delta_e\) is \(G_{iy}(g)=G_{iy}(0)w(iy)^{|g|}\) where \(2w^2-iyw+1=0\) with \(|w|<2^{-1/2}\) gives \(w(iy)=-i\frac{\sqrt{y^2+8}-y}{4}\) and \(G_{iy}(0)=(iy-3w(iy))^{-1}=\frac{-4i}{y+3\sqrt{y^2+8}}\).
Hence \(\frac{d}{dy}\tau_{F_2}\log(A_{\mathbb T_3}^2+y^2 I)=\tau_{F_2}(\frac{2y}{A_{\mathbb T_3}^2+y^2 I})=-2\operatorname{Im}G_{iy}(0)=\frac{8}{y+3\sqrt{y^2+8}}=\frac{3\sqrt{y^2+8}-y}{y^2+9}\).
Substituting \(y=\sqrt 8\sinh u\) (\(\frac{3\sqrt{y^2+8}}{y^2+9}\,dy=(3-\frac{3}{8\sinh^2 u+9})\,du\), where \(v=\tanh u\) gives \(\int_0^\infty\frac{3\,du}{8\sinh^2 u+9}=\int_0^1\frac{3\,dv}{9-v^2}=\frac{1}{2}\log 2\) and \(3u_R=3\log R-\frac{3}{2}\log 2+o(1)\) at \(y=R\to\infty\)) together with \(\int_0^R\frac{-y\,dy}{y^2+9}=-\log R+\log 3+o(1)\) yields \(\int_0^R\frac{8\,dy}{y+3\sqrt{y^2+8}}=\log(R^2)-\log\frac{4}{3}+o(1)\), proving \(\tau_{F_2}\log T=\lim_{R\to\infty}(\tau_{F_2}\log(T+R^2 I)-\int_0^R\frac{8\,dy}{y+3\sqrt{y^2+8}})=\log\frac{4}{3}\) and \(D(0)=\frac{4}{3}\).
Moreover, at \(t=y^2>0\), \(A_{\mathbb T_3}(A_{\mathbb T_3}^2+y^2 I)^{-1}\delta_e=-\operatorname{Re}(G_{iy})\) vanishes at even word lengths \(|g|=2m\) (since \(G_{iy}(0)\) and \(w(iy)\) are purely imaginary) and equals \((-1)^m\frac{4}{y+3\sqrt{y^2+8}}(\frac{\sqrt{y^2+8}-y}{4})^{2m+1}\) at \(|g|=2m+1\), maximized in modulus at \(|g|=1\); left-multiplying by \(s_1\) gives \(\|b\widetilde v_t\|_{\ell^\infty(F_2)}=D(t)\frac{\sqrt{t+8}-\sqrt t}{\sqrt t+3\sqrt{t+8}}<\frac{1}{3}D(t)\), which tends to \(\frac{4}{9}<\frac{1}{2}\) as \(t\downarrow0^+\).
Choosing \(t_0>0\) with \(D(t_0)<\frac{11}{8}\) gives \(\|b\widetilde v_{t_0}\|_{\ell^\infty(F_2)}<\frac{11}{24}\), and approximating \(\widetilde v_{t_0}\) within \(\frac{1}{24\sqrt 3}\) in \(L^2(\mathcal N(F_2))\) by \(v=M^{-2L}u^*u\) for every sufficiently large odd \(M\ge3\) via [C1323](Yin_C_A1323_v1.md#the-penalized-formula) yields \(\|b v\|_{\ell^\infty(F_2)}\le\|b\widetilde v_{t_0}\|_{\ell^\infty(F_2)}+\|b\|_2\|v-\widetilde v_{t_0}\|_2<\frac{1}{2}\), forcing all balanced base-\(M\) digits of \(x=b\,u^*u\) in layers \(j\ge 2L\) to vanish since any nonzero digit at \(j_*\ge 2L\) for odd \(M\) implies \(|x(g)|\ge M^{j_*}-\frac{M-1}{2}\frac{M^{j_*}-1}{M-1}=\frac{1}{2}(M^{j_*}+1)>\frac{1}{2}M^{2L}\) (whereas \(\max_{s\in\{e,a,b_{\mathrm{gen}}\}}|x(s)|\ge\frac{4}{9}M^{2L}>\frac{1}{2}(M^{2L-1}-1)\) forbids simultaneous vanishing of all digits in layers \(j\ge 2L-1\)).

Finally, neither the Hadamard three-lines proof of (4), the spectral Hölder split of (5) in [C2167 v2 Part 2](Yin_C_A2167_v2.md#noncommutative-hausdorff-young-interpolation-and-top-layer-base-m-carry-erasure), nor the upper-bound Trotter approximation \(M^{-L}u\to e^{a'}\) at \(\tau_\Gamma(a')=0\) (\(a'(e)=0\), so \(da'=\sum_{i=1}^{k'}\sigma_i g_i\) uses only \(g_i\in\Gamma\setminus\{e\}\)) in [C1323](Yin_C_A1323_v1.md#the-penalized-formula) uses torsion-freeness of the ambient group; hence all three properties hold verbatim on the \(2\)-torsion counterexample \((\Gamma,b)\) of [C1114](Yin_C_A1114_v1.md#statement).

## Current assessment

[Selected decision](#decision-reviewed-markov-wreath-profiles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:38 |
| status | open |
| reason | Initial formulation in v1 before repairing the general-group collision bound proof, signed-trinomial sign split, and layer >= 2L carry wording per R2136. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Earlier v1 statement](Yin_C_A2170_v1.md#statement) | Initial statement of Parts 1--3. |
| argument | [Earlier v1 argument](Yin_C_A2170_v1.md#argument) | Initial proof inspected in R2136. |
| review | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2170-v1-finding) | Independent review verifying (1)--(5) and identifying the three local repairs. |

### Decision repaired-v2

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:28 |
| status | open |
| reason | Added the direct general-group Cauchy--Schwarz collision bound, completed the signed-trinomial sign case split, and stated carry non-erasure accurately on layers j >= 2L and j >= 2L-1 per R2136; awaiting independent verification of v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Collision sandwich, unsigned Markov-Gram Nash decay (1), signed-trinomial modulus oscillation (2), wreath continued-fraction and \(s^{-2}\) profile (3)--(4) refuting single-scale ODEs, and scalar carry floor (5) with \(F_2\) and `C1114` boundaries. |
| argument | [Argument](#argument) | Complete proof via direct Cauchy--Schwarz collision bounds, coset-summed 1D Nash inequalities, Grönwall integration across good and bad scales, real trinomial sector bounds, lamp-Fourier Schur continued fractions, C1849 tail integration, Kesten--McKay tree resolvents, and C1323 Trotter approximation. |
| dependency | [C2167 v2](Yin_C_A2167_v2.md#decision-reviewed-resolvent-conductance) | Part 1 good-scale resolvent bounds and bilinear polarization inequality (3), and Part 2 Hadamard three-lines Hausdorff--Young and anti-concentration inequalities (4)--(5). |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Equation (1) at zero drift giving the exact \(t^{-2}\) small-singular-value profile of \(1-(1-x_0)U\) on \(\mathbb Z\wr\mathbb Z\). |
| dependency | [C1323](Yin_C_A1323_v1.md#decision-reviewed-binomial-products) | Zero log-determinant of torsion-free binomial multipliers and upper-bound Trotter realization of positive real multipliers of zero log-determinant. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Finitely presented two-torsion group and injective scalar Gram element with \(\tau_\Gamma\log T=-\infty\). |
| support | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2170-v1-finding) | Initial isolated independent review of v1 motivating the three local repairs. |

### Decision reviewed-markov-wreath-profiles

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:45 |
| status | proved |
| reason | Independent third-party gap-repair recheck R2136 verified the direct Cauchy--Schwarz collision bound, three-way trinomial sign split, layer >= 2L / 2L-1 carry non-erasure statements, and all four resolved dependencies, completing whole-argument independent coverage. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Collision sandwich, unsigned Markov-Gram Nash decay (1), signed-trinomial modulus oscillation (2), wreath continued-fraction and \(s^{-2}\) profile (3)--(4) refuting single-scale ODEs, and scalar carry floor (5) with \(F_2\) and `C1114` boundaries. |
| argument | [Argument](#argument) | Complete proof via direct Cauchy--Schwarz collision bounds, coset-summed 1D Nash inequalities, Grönwall integration across good and bad scales, real trinomial sector bounds, lamp-Fourier Schur continued fractions, C1849 tail integration, Kesten--McKay tree resolvents, and C1323 Trotter approximation. |
| dependency | [C2167 v2](Yin_C_A2167_v2.md#decision-reviewed-resolvent-conductance) | Part 1 good-scale resolvent bounds and bilinear polarization inequality (3), and Part 2 Hadamard three-lines Hausdorff--Young and anti-concentration inequalities (4)--(5). |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Equation (1) at zero drift giving the exact \(t^{-2}\) small-singular-value profile of \(1-(1-x_0)U\) on \(\mathbb Z\wr\mathbb Z\). |
| dependency | [C1323](Yin_C_A1323_v1.md#decision-reviewed-binomial-products) | Zero log-determinant of torsion-free binomial multipliers and upper-bound Trotter realization of positive real multipliers of zero log-determinant. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Finitely presented two-torsion group and injective scalar Gram element with \(\tau_\Gamma\log T=-\infty\). |
| review | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2170-v2-finding) | Independent third-party whole-argument verification of v2 and all declared dependencies. |
| support | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2170-v1-finding) | Initial isolated independent verification of unchanged proof steps. |
