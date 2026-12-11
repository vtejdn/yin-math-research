---
author: Yin
---

# Amenable F0003-F0004 closure boundaries, quasi-idempotent barriers, and formal noncommutative rational series

This bounded exploration record was developed for Yin on 11 December 2026 during user-directed discussion combining [T_F0003](../tasks/Yin_T_F0003_v2.md#contract) and [T_F0004](../tasks/Yin_T_F0004_v1.md#contract) with the torsion-free amenable case of [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0002](../tasks/Yin_T_A0002_v1.md#contract), and [A0003](../tasks/Yin_T_A0003_v3.md#contract), together with a parallel exploration via formal noncommutative rational series.
All local task execution boundaries remain stopped and unchanged.
The newly supplied proofs, counterexample obstructions, and strategic comparisons below are self-checked exploratory arguments and have not received independent review.

<a id="f0003-f0004-amenable-boundaries-and-quasi-idempotent-barrier"></a>
## F0003-F0004 closure boundaries and the quasi-idempotent barrier on torsion-free amenable groups

For a discrete group \(G\), write \(\mathcal N(G)\) for its group von Neumann algebra with canonical trace \(\tau\), \(C^*_r(G)\subseteq\mathcal N(G)\) for its reduced group \(C^*\)-algebra, \(U_G:=L^0(\mathcal N(G))\), \(D_G:=\operatorname{Div}_{U_G}(\mathbb CG)\), and \(R_G\) for the \(*\)-regular closure of \(\mathbb CG\) in \(U_G\).
Denote by \(\operatorname{Rat}_{\mathcal B}(\mathbb CG)\) the matrix rational closure of \(\mathbb CG\) inside an ambient unital ring \(\mathcal B\) containing \(\mathbb CG\).
The first proposition tests the exact bounded-closure equality of [T_F0003](../tasks/Yin_T_F0003_v2.md#contract) and the \(L^2\)-to-boundedness and \(L^2\)-resolvent criteria of [T_F0004](../tasks/Yin_T_F0004_v1.md#target-and-source-boundaries) across discrete and torsion-free amenable groups.

### Proposition 1 (Spectral-permanence identity, abelian-subgroup obstructions, and virtually nilpotent classification)

Let \(G\) be a discrete group.
Then the following assertions hold.

1. Spectral permanence of \(C^*_r(G)\subseteq\mathcal N(G)\) and positive Gram elimination identify all four bounded closures:
   \[
    \mathcal D_{\mathrm{bdd}}(G)
    :=\operatorname{Div}_{C^*_r(G)}(\mathbb CG)
     =\operatorname{Div}_{\mathcal N(G)}(\mathbb CG)
     =\operatorname{Rat}_{C^*_r(G)}(\mathbb CG)
     =\operatorname{Rat}_{\mathcal N(G)}(\mathbb CG)
    \subseteq D_G\cap C^*_r(G).
    \tag{1}
   \]
2. If \(G\) contains a subgroup \(H\cong\mathbb Z^2\), then \(D_G\cap\mathcal N(G)\not\subseteq C^*_r(G)\), and in particular \(D_G\cap\mathcal N(G)\supsetneq\operatorname{Div}_{\mathcal N(G)}(\mathbb CG)\).
3. If \(G\) contains a subgroup \(H\cong\mathbb Z^5\) with basis \(g_1,\ldots,g_5\), then \(Q_5:=\sum_{j=1}^5(2-g_j-g_j^{-1})\in\mathbb Z[H]\subseteq\mathbb Z[G]\) is an affiliated unit in \(U_G\) whose inverse satisfies \(Q_5^{-1}\in D_G\cap L^2(\mathcal N(G))\setminus\mathcal N(G)\), while \(0\in\sigma(Q_5)\) despite \((0-Q_5)^{-1}\in L^2(\mathcal N(G))\).
4. Among finitely generated torsion-free virtually nilpotent groups \(G\), the bounded division-closure equality \(D_G\cap\mathcal N(G)=\operatorname{Div}_{\mathcal N(G)}(\mathbb CG)\) holds if and only if \(G\cong\{1\}\) or \(G\cong\mathbb Z\).

*Proof.*
For part 1, because \(C^*_r(G)\) is a unital \(C^*\)-subalgebra of \(\mathcal N(G)\), a matrix \(Q\in M_N(C^*_r(G))\) is invertible in \(M_N(\mathcal N(G))\) if and only if it is invertible in \(M_N(C^*_r(G))\).
Induction over scalar inversion formulas starting from \(\mathbb CG\subset C^*_r(G)\) gives \(\operatorname{Div}_{\mathcal N(G)}(\mathbb CG)=\operatorname{Div}_{C^*_r(G)}(\mathbb CG)\), and the same spectral permanence gives \(\operatorname{Rat}_{\mathcal N(G)}(\mathbb CG)=\operatorname{Rat}_{C^*_r(G)}(\mathbb CG)\).
Since \(\operatorname{Div}_{C^*_r(G)}(\mathbb CG)\) is a division-closed \(*\)-subring of \(C^*_r(G)\), writing \(Q^{-1}=(Q^*Q)^{-1}Q^*\) for \(Q\in M_N(\operatorname{Div}_{C^*_r(G)}(\mathbb CG))\cap\mathrm{GL}_N(C^*_r(G))\) and eliminating the strictly positive matrix \(Q^*Q\ge\delta I_N\) by positive scalar Schur complements ([C132](../claims/Yin_C_A0132_v1.md#argument)) proves \(\operatorname{Rat}_{C^*_r(G)}(\mathbb CG)=\operatorname{Div}_{C^*_r(G)}(\mathbb CG)\).

For part 2, let \(g_1,g_2\) generate \(H\cong\mathbb Z^2\le G\), and set \(P:=2-g_1-g_1^{-1}\) and \(Q:=(2-g_1-g_1^{-1})+(2-g_2-g_2^{-1})\in\mathbb CH\).
Under the Fourier identification \(\mathcal N(H)\cong L^\infty(\mathbb T^2)\), \(Q(z_1,z_2)=|z_1-1|^2+|z_2-1|^2\) vanishes only at the Haar-null singleton \((1,1)\), so \(Q\in U_H^\times\subseteq U_G^\times\) and \(f:=PQ^{-1}\in D_H\cap\mathcal N(H)\subseteq D_G\cap\mathcal N(G)\) satisfies \(0\le f\le 1\).
The canonical trace-preserving conditional expectation \(E_H:\mathcal N(G)\to\mathcal N(H)\) is norm-contractive and maps \(\mathbb CG\) onto \(\mathbb CH\), so \(E_H(C^*_r(G))\subseteq C^*_r(H)\cong C(\mathbb T^2)\).
If \(f\) belonged to \(C^*_r(G)\), then \(f=E_H(f)\) would have a continuous representative on \(\mathbb T^2\), which is impossible because \(|z_1-1|^2/(|z_1-1|^2+|z_2-1|^2)\) equals \(1\) along \(z_2=1\) (\(z_1\ne 1\)) and \(0\) along \(z_1=1\) (\(z_2\ne 1\)) near \((1,1)\) (compare [C_F0091](../claims/Yin_C_F0091_v1.md#statement) and [C388 v1](../claims/Yin_C_A0388_v1.md#statement)).

For part 3, on \(\mathbb T^5\) with coordinates \(z_j=e^{\mathrm i\theta_j}\) (\(\theta\in[-\pi,\pi]^5\)), \(Q_5(e^{\mathrm i\theta})=4\sum_{j=1}^5\sin^2(\theta_j/2)\) vanishes only at \(\theta=0\), so \(0\in\sigma_{C^*_r(H)}(Q_5)=\sigma_{\mathcal N(G)}(Q_5)\) and \(Q_5\in U_H^\times\subseteq U_G^\times\) has an unbounded inverse \(Q_5^{-1}\in D_H\setminus\mathcal N(H)\subseteq D_G\setminus\mathcal N(G)\).
Using \(2|\sin(\theta_j/2)|\ge(2/\pi)|\theta_j|\) on \([-\pi,\pi]\) gives \(Q_5(e^{\mathrm i\theta})\ge(4/\pi^2)\|\theta\|_2^2\), so in polar coordinates on \(\mathbb R^5\),
\[
 \|Q_5^{-1}\|_{L^2(\mathcal N(G))}^2
 =\|Q_5^{-1}\|_{L^2(\mathbb T^5)}^2
 \le\frac{\pi^4}{16(2\pi)^5}\int_{\|\theta\|_2\le\pi\sqrt{5}}\|\theta\|_2^{-4}\,d\theta
 <\infty.
\]

For part 4, \(G=\{1\}\) is immediate, and for \(G\cong\mathbb Z\) the principal-ideal cancellation of [C_F0087](../claims/Yin_C_F0087_v1.md#yin_c_f0087) (or [Miy26-U003](../audits/literature/Miy26/Yin_U003.md#remark-36-sharp-distinctions-at-l1)) gives \(D_{\mathbb Z}\cap\mathcal N(\mathbb Z)=\mathcal D_{\mathrm{bdd}}(\mathbb Z)\).
Conversely, let \(G\ne\{1\}\) be a finitely generated torsion-free virtually nilpotent group, and pass to the finite-index normal core \(N\triangleleft G\) of a finite-index nilpotent subgroup; then \(N\ne\{1\}\) is finitely generated, torsion-free, and nilpotent, so its center \(Z(N)\) is a nontrivial finitely generated torsion-free abelian group.
If \(\operatorname{rank}Z(N)\ge 2\), then \(\mathbb Z^2\le Z(N)\le G\) and part 2 applies.
If \(\operatorname{rank}Z(N)=1\), write \(Z(N)=\langle z\rangle\cong\mathbb Z\).
When \(N\ne Z(N)\), choose \(y\in Z_2(N)\setminus Z(N)\); for every \(x\in N\), \([y,x]\in Z(N)\) commutes with \(y\), so \([y^k,x]=[y,x]^k\) for all \(k\in\mathbb Z\), and torsion-freeness forces \(y^k\notin Z(N)\) for all \(k\ne 0\), yielding \(\langle z,y\rangle\cong\mathbb Z^2\le N\le G\).
Finally, when \(N=Z(N)=\langle z\rangle\cong\mathbb Z\) has index \(m=[G:N]<\infty\), every \(g\in G\) satisfies \(gzg^{-1}=z^{\epsilon(g)}\) with \(\epsilon(g)\in\{\pm 1\}\); since \(g^m\in N\) commutes with \(g\), \((g^m)^{\epsilon(g)}=g^m\) forces \(\epsilon(g)=1\) for \(g\ne 1\), placing \(N\le Z(G)\).
Choosing coset representatives \(t_1,\ldots,t_m\) of \(N\) in \(G\) and writing \(gt_i=t_{\sigma_g(i)}h_i(g)\) with \(h_i(g)\in N\le Z(G)\), the central transfer map \(\tau_{\mathrm{tr}}(g):=\prod_{i=1}^m h_i(g)\in N\) is a group homomorphism satisfying \(\tau_{\mathrm{tr}}(h)=h^m\) on \(N\); any \(g\in\ker\tau_{\mathrm{tr}}\) has \((g^m)^m=\tau_{\mathrm{tr}}(g^m)=1\), hence \(g=1\) by torsion-freeness, embedding \(G\) into \(N\cong\mathbb Z\) and forcing \(G\cong\mathbb Z\).
\(\square\)

Proposition 1 rules out proving strong Atiyah on torsion-free amenable groups via universal `F0003` bounded-closure equality \(D_G\cap\mathcal N(G)=\mathcal D_{\mathrm{bdd}}(G)\) or universal `F0004` \(L^2\)-boundedness \(D_G\cap L^2(\mathcal N(G))\subseteq\mathcal N(G)\): only projection/idempotent descent \(\operatorname{Proj}(R_G)\subseteq\mathcal D_{\mathrm{bdd}}(G)\) survives beyond \(\mathbb Z\).
On the positive side, combining the \(C^*\)-assembly absence of nontrivial projections in [L94](Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness) with continuous functional calculus yields a sharp \(\tfrac{1}{4}\) quasi-idempotent norm barrier and an explicit logarithmic-capacity lower bound on integral square-zero witnesses.

### Proposition 2 (Universal quasi-idempotent C*-assembly barrier and capacity lower bound)

Let \(G\) be a torsion-free amenable discrete group.

1. Every selfadjoint element \(y=y^*\in C^*_r(G)\) with \(\eta:=\|y-y^2\|<\tfrac{1}{4}\) satisfies
   \[
    \min\bigl(\|y\|,\|1-y\|\bigr)
    \le\frac{1-\sqrt{1-4\eta}}{2}
    <\frac{1}{2}.
    \tag{2}
   \]
   In particular, for every nontrivial orthogonal projection \(p\in\mathcal N(G)\) with \(0<\tau(p)<1\) and every \(y=y^*\in C^*_r(G)\) with \(\|y-y^2\|<\tfrac{1}{4}\),
   \[
    \|p-y\|_{L^2(\mathcal N(G))}
    >\frac{1}{2}\min\Bigl(\tau(p)^{1/2},(1-\tau(p))^{1/2}\Bigr),
    \tag{3}
   \]
   so every sequence \(y_k=y_k^*\in C^*_r(G)\) converging to \(p\) in measure in \(U_G\) satisfies \(\liminf_{k\to\infty}\|y_k-y_k^2\|\ge\tfrac{1}{4}\).
2. Every nonzero square-zero integral group-ring element \(D=\sum_{g\in G}D_g g\in\mathbb Z[G]\) (\(D^2=0\)) satisfies \(\|D\|_2^2\ge 4\), \(\|D\|^2>2\|D\|_2^2\ge 8\), and logarithmic capacity \(\operatorname{cap}(\sigma(D^*D))=\|D\|^2/4>2\).

*Proof.*
For part 1, \(y\in C^*_r(G)\) is a norm limit of a sequence in \(\mathbb CG_{\mathrm{sa}}\), whose countable union of supports generates a countable torsion-free amenable subgroup \(G_0\le G\) with \(y\in C^*_r(G_0)_{\mathrm{sa}}\).
Every \(t\in\sigma(y)\subset\mathbb R\) satisfies \(|t-t^2|\le\eta<\tfrac{1}{4}\), which confines \(\sigma(y)\) to the disjoint union
\[
 \left[\frac{1-\sqrt{1+4\eta}}{2},\,\frac{1-\sqrt{1-4\eta}}{2}\right]
 \cup
 \left[\frac{1+\sqrt{1-4\eta}}{2},\,\frac{1+\sqrt{1+4\eta}}{2}\right].
\]
Hence \(q:=\mathbf 1_{(1/2,\infty)}(y)\in C^*_r(G_0)\) is a continuous functional calculus projection, so \(q\in\{0,1\}\) by part 1 of the amenable proposition in [L94](Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness).
Since \(\tfrac{1}{2}(\sqrt{1+4\eta}-1)<\eta<\tfrac{1}{2}(1-\sqrt{1-4\eta})\) for \(0<\eta<\tfrac{1}{4}\) (and both vanish at \(\eta=0\)), \(q=0\) gives \(\|y\|\le\tfrac{1}{2}(1-\sqrt{1-4\eta})<\tfrac{1}{2}\), while \(q=1\) gives \(\|1-y\|\le\tfrac{1}{2}(1-\sqrt{1-4\eta})<\tfrac{1}{2}\), proving (2).
If \(\|y\|=r<\tfrac{1}{2}\), then \(\|p-y\|_2\ge\|p(p-y)\|_2\ge\|p\|_2-\|py\|_2\ge(1-r)\tau(p)^{1/2}>\tfrac{1}{2}\tau(p)^{1/2}\); symmetrically, \(\|1-y\|<\tfrac{1}{2}\) gives \(\|p-y\|_2>\tfrac{1}{2}(1-\tau(p))^{1/2}\), proving (3).
If a sequence \(y_k=y_k^*\in C^*_r(G)\) had a subsequence with \(\|y_k-y_k^2\|<\tfrac{1}{4}\) and \(y_k\to p\) in measure, (2) would bound \(\|y_k\|<\tfrac{3}{2}\) uniformly along that subsequence, upgrading measure convergence to \(L^2\)-convergence and contradicting (3).

For part 2, if \(0\ne D\in\mathbb Z[G]\) satisfies \(D^2=0\), augmentation gives \(\sum_g D_g=\varepsilon(D)=0\).
Because \(G\) is torsion-free, \(|\operatorname{supp}(D)|\ge 3\): a singleton \((c_1 g_1)^2\ne 0\), and for \(D=c_1 g_1+c_2 g_2\) with \(g_1\ne g_2\), vanishing of \(D^2=c_1^2 g_1^2+c_1 c_2(g_1g_2+g_2g_1)+c_2^2 g_2^2\) requires \(g_1^2=g_2^2\) and \(g_1g_2=g_2g_1\), forcing \((g_1g_2^{-1})^2=1\) and \(g_1=g_2\).
Since \(\sum_g D_g^2\equiv\sum_g D_g=0\pmod 2\) and at least three integers \(D_g\) are nonzero, \(\|D\|_2^2=\sum_g D_g^2\ge 4\).
By part 3 of the amenable proposition in [L94](Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness), \(p_+=\mathbf 1_{(0,\infty)}(D^*D)\) satisfies \(\tau(p_+)\le\tfrac{1}{2}\) and \(\operatorname{supp}(\nu_{D^*D})=[0,\|D\|^2]\), so \(\nu_{D^*D}((0,\|D\|^2/2))>0\) gives strict inequality
\[
 4\le\|D\|_2^2=\int_{(0,\|D\|^2]}\lambda\,d\nu_{D^*D}(\lambda)<\|D\|^2\tau(p_+)\le\tfrac{1}{2}\|D\|^2,
\]
whence \(\|D\|^2>8\) and \(\operatorname{cap}([0,\|D\|^2])=\|D\|^2/4>2\).
\(\square\)

<a id="formal-noncommutative-rational-series-exploration"></a>
## Formal noncommutative rational series: convergent quotient realizations, radial limits, and geodesic sections

Let \(G=\langle S\rangle\) be a finitely generated discrete group with \(S\ne\varnothing\).
Set \(A:=S\sqcup\bar S\), \(A_e:=\{e_0\}\sqcup A\), and let \(\pi:\mathbb C\langle A_e\rangle\twoheadrightarrow\mathbb CG\) send \(e_0\mapsto 1_G\), \(s\mapsto s\), and \(\bar s\mapsto s^{-1}\).
Following [DR97-U001](../audits/literature/DR97/Yin_U001.md#statements-and-their-precise-scope), a formal series \(T\in\mathbb C\langle\!\langle A_e\rangle\!\rangle\) is recognizable (rational) when \((T,w)=\lambda_0\mu(w)\gamma\) for a unital monoid homomorphism \(\mu:A_e^*\to M_n(\mathbb C)\) and constant vectors \(\lambda_0\in\mathbb C^{1\times n}\), \(\gamma\in\mathbb C^{n\times 1}\), with linear matrix \(M_\mu:=\sum_{x\in A_e}\mu(x)\otimes x\in M_n(\mathbb C\langle A_e\rangle)\).

### Proposition 3 (Operator-convergent recognizable series characterization of \(\mathcal D_{\mathrm{bdd}}(G)\) and radial Abel limits for \(R_G\))

Let \(G=\langle S\rangle\) be a finitely generated discrete group with \(S\ne\varnothing\).

1. An operator \(y\in U_G\) belongs to \(\mathcal D_{\mathrm{bdd}}(G)\) if and only if there exist \(n\ge 1\) and a linear representation \((\lambda_0,\mu,\gamma)\) over \(A_e\) such that the spectral radius in \(M_n(C^*_r(G))\) satisfies \(\rho(\pi(M_\mu))<1\) and
   \[
    y=\lambda_0\bigl(I_n-\pi(M_\mu)\bigr)^{-1}\gamma=\sum_{m=0}^\infty\lambda_0\pi(M_\mu)^m\gamma
    \qquad\text{in }C^*_r(G).
    \tag{4}
   \]
   When \(G\) is torsion-free and amenable, no nontrivial idempotent or projection in \(\mathcal N(G)\) admits a representation (4) with \(\rho(\pi(M_\mu))<1\).
2. Every \(u\in R_G\) admits a single recognizable series \(T_u\in\mathbb C\langle\!\langle A_e\rangle\!\rangle^{\mathrm{rat}}\) with linear matrix \(M_\mu\) whose radial rescalings \(rM_\mu\) (\(0<r<1\)) satisfy \(\rho(r\pi(M_\mu))<1\), \(y_r:=\lambda_0(I_n-r\pi(M_\mu))^{-1}\gamma\in\mathcal D_{\mathrm{bdd}}(G)\), and \(y_r\to u\) in measure in \(U_G\) as \(r\uparrow 1\).
   In particular, for \(0\ne a\in\mathbb CG\) and \(0<\beta<\|a\|^{-2}\), choosing a homogeneous degree-\(d\) lift \(\widehat X\in\mathbb C\langle A_e\rangle\) of \(X:=1-\beta a^*a\in\mathbb CG_{\mathrm{sa}}\) defines \(T_r:=(1-r)(1-r\widehat X)^{-1}\in\mathbb C\langle\!\langle A_e\rangle\!\rangle^{\mathrm{rat}}\), which satisfies \(\lim_{r\uparrow 1}(T_r,w)=0\) for every individual word \(w\in A_e^*\) while
   \[
    \dim_{\mathcal N(G)}\ker a
    =\lim_{r\uparrow 1}\tau\bigl(\pi(T_r)\bigr)
    =\lim_{r\uparrow 1}(1-r)\bigl\langle(1-r\widehat X)^{-1},\,\mathbf 1_{\mathcal W_G}\bigr\rangle,
    \tag{5}
   \]
   where \(\mathcal W_G:=\{w\in A_e^*:\pi(w)=1_G\}\).
   If \(G\) is torsion-free amenable and \(0\ne a\in\overline{\mathbb Q}G\) has \(\ker_{\ell^2}a\ne 0\), then \(y_r:=\pi(T_r)\in\mathcal D_{\mathrm{bdd}}(G)_+\) obeys \(\|y_r-y_r^2\|_{C^*_r(G)}=\tfrac{1}{4}\) for all \(r\in[(1+\beta\|a\|^2)^{-1},1)\) whereas \(\tau(y_r-y_r^2)=O(1/|\log(1-r)|)\to 0\) as \(r\uparrow 1\).

*Proof.*
For sufficiency in part 1, \(\rho(\pi(M_\mu))<1\) implies \(\pi(M_\mu)^m\to 0\) in norm in \(M_n(C^*_r(G))\), so [DR97-U004](../audits/literature/DR97/Yin_U004.md#lemma-11-decaying-powers-and-scalar-inverses) Lemma 11 (or Proposition 1(1) above) places every entry of \((I_n-\pi(M_\mu))^{-1}\), and hence \(y\), inside \(\mathcal D_{\mathrm{bdd}}(G)\).
Conversely, let \(y\in\mathcal D_{\mathrm{bdd}}(G)=\operatorname{Rat}_{C^*_r(G)}(\mathbb CG)\).
By Higman linearization ([Coh85-U001](../audits/literature/Coh85/Yin_U001.md#matrix-inverses-and-linearization)), write \(y=u_0 Q^{-1}v_0\) with constant vectors \(u_0\in\mathbb C^{1\times N}\), \(v_0\in\mathbb C^{N\times 1}\), and \(Q\in M_N(\mathbb CG)\cap\mathrm{GL}_N(C^*_r(G))\).
Put \(H:=Q^*Q\in M_N(\mathbb CG)_+\cap\mathrm{GL}_N(C^*_r(G))\), so \(\delta I_N\le H\le MI_N\) for some \(0<\delta\le M\).
Choose \(\beta\in(0,M^{-1})\) and set \(X_\beta:=I_N-\beta H\), so \(\|X_\beta\|_{M_N(C^*_r(G))}\le 1-\beta\delta<1\) and \(y=\beta u_0(I_N-X_\beta)^{-1}Q^*v_0\).
Choose \(d\ge 1\) at least the maximum \(S\)-word length occurring in \(\operatorname{supp}(X_\beta)\cup\operatorname{supp}(Q^*v_0)\), and lift each occurring group element \(g\) to a word \(w_g\in A_e^d\) of exact length \(d\) by padding on the right with powers of \(e_0\) (using \(e_0^d\) for \(1_G\)).
This yields homogeneous degree-\(d\) polynomial matrices \(\widehat X_\beta\in M_N(\mathbb C\langle A_e\rangle)\) and \(\widehat W\in M_{N,1}(\mathbb C\langle A_e\rangle)\) with \(\pi(\widehat X_\beta)=X_\beta\) and \(\pi(\widehat W)=\beta Q^*v_0\).
Form the \((N+1)\)-square homogeneous degree-\(d\) matrix and constant border vectors
\[
 \widehat Z:=\begin{pmatrix}\widehat X_\beta&\widehat W\\ 0&0\end{pmatrix}\in M_{N+1}(\mathbb C\langle A_e\rangle),
 \qquad \widetilde u_0:=\begin{pmatrix}u_0&0\end{pmatrix},
 \qquad \widetilde v_0:=\begin{pmatrix}0\\ 1\end{pmatrix}.
\]
Then \(\widetilde u_0(I_{N+1}-\pi(\widehat Z))^{-1}\widetilde v_0=\beta u_0(I_N-X_\beta)^{-1}Q^*v_0=y\), and \(\|\pi(\widehat Z)^k\|\le\|X_\beta\|^{k-1}(\|X_\beta\|+\|\beta Q^*v_0\|)\) for \(k\ge 1\).
Write \(\widehat Z=\sum_{j=1}^K B_j x_{j,1}\cdots x_{j,d}\) with \(B_j\in M_{N+1}(\mathbb C)\) and \(x_{j,i}\in A_e\).
Introducing \(d-1\) intermediate state blocks \(\mathbb C^{N+1}\) along each of the \(K\) length-\(d\) paths builds a \(\mathbb Z/d\mathbb Z\)-graded linear matrix \(M_\mu=\sum_{x\in A_e}\mu(x)\otimes x\in M_n(\mathbb C\langle A_e\rangle)\) whose \(d\)-step return compression to the base block \(V_0=\mathbb C^{N+1}\) equals \(\widehat Z\), so taking \(\lambda_0=(\widetilde u_0,0,\ldots,0)\) and \(\gamma=(\widetilde v_0^{\mathsf T},0,\ldots,0)^{\mathsf T}\) preserves \((I_n-M_\mu)^{-1}\) on \(V_0\).
Because every walk of length \(m=kd+r\) (\(k\ge 1\), \(0\le r<d\)) enters \(V_0\) within \(d\) steps and executes at least \(k-1\) consecutive \(d\)-step loops through \(V_0\), \(\|\pi(M_\mu)^m\|\le C\|\pi(\widehat Z)^{k-1}\|\le C'(1-\beta\delta)^{(m/d)-3}\), giving \(\rho(\pi(M_\mu))\le(1-\beta\delta)^{1/d}<1\) and (4).
The torsion-free amenable exclusion follows immediately from Proposition 1(1) and part 1 of the amenable proposition in [L94](Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness).

For part 2, every \(u\in R_G\) has a realization \(u=d_0-cQ^{[-1]}b\) with \(Q\in M_N(\mathbb CG)\) and \(b,c,d_0\) over \(\mathbb CG\) ([C137](../claims/Yin_C_A0137_v1.md#single-vector-vanishing-and-equation-1)).
Put \(H:=Q^*Q\in M_N(\mathbb CG)_+\), choose \(\beta\in(0,(\|Q\|^2+1)^{-1})\), and set \(X_\beta:=I_N-\beta H\), so \(0<X_\beta\le I_N\) in \(M_N(C^*_r(G))\).
Lift \(d_0\), \(c\), \(X_\beta\), and \(\beta Q^*b\) to homogeneous degree-\(d\) polynomials over \(A_e\) and apply the same \(\mathbb Z/d\mathbb Z\)-graded state-splitting construction to obtain \((\lambda_0,\mu,\gamma)\) such that, for every \(r\in(0,1)\), scaling \(\mu(x)\mapsto r^{1/d}\mu(x)\) gives \(\rho(r^{1/d}\pi(M_\mu))\le r^{1/d}<1\) and evaluates to
\[
 y_r=d_0-\beta c\bigl(I_N-rX_\beta\bigr)^{-1}Q^*b
    =d_0-r^{-1}c(\varepsilon_r I_N+H)^{-1}Q^*b\in\mathcal D_{\mathrm{bdd}}(G),
 \qquad \varepsilon_r:=\frac{1-r}{r\beta}>0.
\]
Let \(P_Q:=\mathbf 1_{\{0\}}(H)=p_{\ker Q}\); because \(P_Q Q^*=(QP_Q)^*=0\), the vector \(Q^*b\) lies in \((I_N-P_Q)U_G^N\).
On \(I_N-P_Q\), \(\mathbf 1_{(0,\eta)}(H)\) has trace tending to zero as \(\eta\downarrow 0\), while on \(\mathbf 1_{[\eta,\infty)}(H)\) we have \(\|r^{-1}(\varepsilon_r I_N+H)^{-1}-H^{[-1]}\|\le(\varepsilon_r+(1-r)\|H\|)/(r\eta^2)\to 0\) as \(r\uparrow 1\).
Thus \(r^{-1}(\varepsilon_r I_N+H)^{-1}(I_N-P_Q)\to H^{[-1]}\) in measure, and continuity of affiliated matrix operations in measure ([FK86-U001](../audits/literature/FK86/Yin_U001.md#fk86-u001)) together with \(H^{[-1]}Q^*=Q^{[-1]}\) gives \(y_r\to u\) in measure.
For \(p_{\ker a}=1-(a^*a)^{[-1]}a^*a\), taking \(X=1-\beta a^*a\) simplifies \(y_r\) to \(\pi(T_r)=(1-r)(1-rX)^{-1}=\varepsilon_r(\varepsilon_r+a^*a)^{-1}\).
Each fixed word \(w\in A_e^*\) appears in \(\widehat X^m\) for at most one \(m=|w|/d\), so \((T_r,w)=(1-r)r^m(\widehat X^m,w)\to 0\) as \(r\uparrow 1\), while norm-continuity of \(\tau\) on \(C^*_r(G)\) gives (5).
When \(G\) is torsion-free amenable and \(0\ne a\in\overline{\mathbb Q}G\) has \(\ker_{\ell^2}a\ne 0\), \(0<\tau(p_{\ker a})<1\) prevents \(P_c=\mathbf 1_{(c,\infty)}(a^*a)\in C^*_r(G_0)\) from equaling \(1\) (since \(1-P_c\ge p_{\ker a}\)) while \(\|a\|^2\in\sigma(a^*a)\) prevents \(P_c=0\) for \(0<c<\|a\|^2\), so part 1 of the amenable proposition in [L94](Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness) gives \(\sigma(a^*a)=[0,\|a\|^2]\).
Hence \(\varepsilon_r\in\sigma(a^*a)\) for all \(\varepsilon_r\le\|a\|^2\), giving \(\|y_r-y_r^2\|=\sup_{\lambda\in[0,\|a\|^2]}\varepsilon_r\lambda/(\varepsilon_r+\lambda)^2=\tfrac{1}{4}\), while [C347 v7](../claims/Yin_C_A0347_v7.md#statement) gives \(\nu_{a^*a}((0,\sqrt{\varepsilon_r}))=O(1/|\log\varepsilon_r|)\) and \(\tau(y_r-y_r^2)\le\tfrac{1}{4}\nu_{a^*a}((0,\sqrt{\varepsilon_r}))+\sqrt{\varepsilon_r}=O(1/|\log(1-r)|)\).
\(\square\)

### Proposition 4 (Geodesic normal-form recognizability exclusion on subexponential-growth groups and the \(\mathbb Z^2\) Pascal obstruction)

Let \(G=\langle S\rangle\) be a finitely generated discrete group, \(A:=S\sqcup\bar S\), and \(\sigma:G\hookrightarrow A^*\) any geodesic normal-form section (\(|\sigma(g)|=|g|_S\)).
For \(f\in L^2(\mathcal N(G))\), define its zero-extended geodesic formal series \(\widehat S_\sigma(f):=\sum_{g\in G}\tau(f\lambda_G(g)^*)\sigma(g)\in\mathbb C\langle\!\langle A\rangle\!\rangle\).

1. Suppose \(G\) has subexponential volume growth: \(\limsup_{m\to\infty}|S_m|^{1/m}=1\), where \(S_m:=\{g\in G:|g|_S=m\}\).
   If \(f\in L^2(\mathcal N(G))\) has recognizable geodesic series \(\widehat S_\sigma(f)\in\mathbb C\langle\!\langle A\rangle\!\rangle^{\mathrm{rat}}\), then \(\sum_{g\in G}|\tau(f\lambda_G(g)^*)|<\infty\) and \(f\in\ell^1(G)\subseteq C^*_r(G)\).
   Consequently, if \(G\) is also torsion-free (including any torsion-free group of intermediate growth), no nontrivial projection or idempotent in \(\mathcal N(G)\) has a recognizable geodesic formal series.
2. On \(G=\mathbb Z^2=\langle g_1,g_2\rangle\) with shortlex geodesic section \(\sigma(k_1,k_2)=x_1^{k_1}x_2^{k_2}\) on \(k_1,k_2\ge 0\), the bounded unit \(u:=(3-g_1-g_2)^{-1}\in\mathcal D_{\mathrm{bdd}}(\mathbb Z^2)\cap\ell^1(\mathbb Z^2)\) satisfies \((\widehat S_\sigma(u),x_1^{k_1}x_2^{k_2})=3^{-k_1-k_2-1}\binom{k_1+k_2}{k_1}\) for all \(k_1,k_2\ge 0\), and every leading \((N+1)\times(N+1)\) Hankel minor has determinant
   \[
    \det\Bigl(\bigl(\widehat S_\sigma(u),x_1^{k_1}x_2^{k_2}\bigr)\Bigr)_{0\le k_1,k_2\le N}=3^{-(N+1)^2}\ne 0
    \qquad(N\ge 0).
    \tag{6}
   \]
   Thus \(\widehat S_\sigma(u)\) has infinite Hankel rank and is not recognizable in \(\mathbb C\langle\!\langle A\rangle\!\rangle\).

*Proof.*
For part 1, let \(b_m:=\sum_{|g|_S=m}|\tau(f\lambda_G(g)^*)|^2\), so \(\sum_{m=0}^\infty b_m=\|f\|_2^2<\infty\).
Because \(\sigma\) is injective and length-preserving, \(b_m=\sum_{|w|=m}|(\widehat S_\sigma(f),w)|^2\).
By Theorem 3 of [DR97-U001](../audits/literature/DR97/Yin_U001.md#statements-and-their-precise-scope) and the Hadamard-energy argument of [DR97-U004](../audits/literature/DR97/Yin_U004.md#lemma-10i-decay-and-the-bounded-operator), recognizability of \(\widehat S_\sigma(f)\) makes \(E(t)=\sum_{m=0}^\infty b_m t^m\) a rational scalar function analytic on \(|t|\le 1\), yielding constants \(M>0\) and \(c\in(0,1)\) with \(b_m\le Mc^m\) for all \(m\ge 0\).
By Cauchy--Schwarz,
\[
 \sum_{g\in G}\bigl|\tau(f\lambda_G(g)^*)\bigr|
 =\sum_{m=0}^\infty\sum_{|g|_S=m}\bigl|\tau(f\lambda_G(g)^*)\bigr|
 \le\sqrt{M}\sum_{m=0}^\infty |S_m|^{1/2}c^{m/2}
 <\infty,
\]
because \(\limsup_{m\to\infty}|S_m|^{1/(2m)}=1<c^{-1/2}\).
Hence \(h:=\sum_{g\in G}\tau(f\lambda_G(g)^*)\lambda_G(g)\) converges absolutely in \(\ell^1(G)\subseteq C^*_r(G)\) with \(h\delta_e=f\delta_e\), identifying \(f=h\in C^*_r(G)\) (compare [C_F0015](../claims/Yin_C_F0015_v1.md#statement)).
Every finitely generated group of subexponential growth is amenable (since \(\liminf_{m\to\infty}|S_m|/|B_{m-1}|=0\) supplies Følner balls), so when \(G\) is torsion-free, part 1 of the amenable proposition in [L94](Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness) excludes any nontrivial idempotent in \(C^*_r(G)\).

For part 2, \(\|g_1+g_2\|_{C^*_r(\mathbb Z^2)}=2<3\), so \(u=\tfrac{1}{3}\sum_{m=0}^\infty 3^{-m}(g_1+g_2)^m\in\mathcal D_{\mathrm{bdd}}(\mathbb Z^2)\cap\ell^1(\mathbb Z^2)\) has Fourier coefficient \(3^{-k_1-k_2-1}\binom{k_1+k_2}{k_1}\) at \(g_1^{k_1}g_2^{k_2}\) for \(k_1,k_2\ge 0\).
Factoring \(3^{-k_1-1}\) from row \(k_1\) and \(3^{-k_2}\) from column \(k_2\) extracts \(3^{-\sum_{k=0}^N(2k+1)}=3^{-(N+1)^2}\) and leaves the Pascal matrix \(P_N=\bigl(\binom{k_1+k_2}{k_1}\bigr)_{0\le k_1,k_2\le N}\).
By the Chu--Vandermonde identity \(\binom{k_1+k_2}{k_1}=\sum_{j=0}^{\min(k_1,k_2)}\binom{k_1}{j}\binom{k_2}{j}\), \(P_N=L_N L_N^{\mathsf T}\) where \(L_N=\bigl(\binom{k_1}{j}\bigr)_{0\le k_1,j\le N}\) is unit lower-triangular, so \(\det P_N=(\det L_N)^2=1\), proving (6); infinite Hankel rank precludes recognizability by [DR97-U001](../audits/literature/DR97/Yin_U001.md#statements-and-their-precise-scope) Theorem 2.
\(\square\)

<a id="strategic-synthesis-and-route-recommendations"></a>
## Strategic comparison across the A0001-A0003 routes

Combining [L94](Yin_L_A0094_v1.md) with Propositions 1--4 above refines the methodological boundaries of the active and paused Atiyah routes without changing any Task contract or resuming stopped execution runs:

- **What is ruled out on amenable and non-free groups:** Proposition 1 closes direct transfer of full `F0003` bounded-closure equality or `F0004` \(L^2\)-resolvent boundedness to any group containing \(\mathbb Z^2\) or \(\mathbb Z^5\), Proposition 2(2) rules out direct Fekete--Szegő capacity contraction on \(\sigma(D^*D)=[0,\|D\|^2]\) for integral square-zero elements (\(\operatorname{cap}>2>1\)), and Proposition 4(2) rules out characterizing \(\mathcal D_{\mathrm{bdd}}(G)\) or \(D_G\) by geodesic normal-form recognizability once \(\mathbb Z^2\le G\).
- **Where the sharpest amenable leverage now sits ([S_A0006](../strategies/Yin_S_A0006.md) and [S_A0010](../strategies/Yin_S_A0010.md)):** For any hypothetical algebraic zero divisor \(0\ne a\in\overline{\mathbb Q}G\) on a torsion-free amenable group, Proposition 3(2) produces an explicit recognizable bounded-closure curve \(y_r=\pi(T_r)\in\mathcal D_{\mathrm{bdd}}(G)_+\) locked in a sharp \(L^\infty\)-versus-\(L^2\) pinch: \(\|y_r-y_r^2\|_{C^*_r(G)}\equiv\tfrac{1}{4}\) near \(r=1\) by \(C^*\)-assembly while \(\tau(y_r-y_r^2)=O(1/|\log(1-r)|)\to 0\) by the integral determinant bound.
- **Where non-free analytical-algebraic fusion has immediate concrete targets ([S_A0002](../strategies/Yin_S_A0002.md), [S_A0004](../strategies/Yin_S_A0004.md), and [S_A0013](../strategies/Yin_S_A0013.md)):** On the scaling HNN test group \(G_{\mathrm{sc}}\) ([S_A0002](../strategies/Yin_S_A0002.md)), the canonical homomorphism \(\Phi:\mathcal S\to D_{G_{\mathrm{sc}}}\) of [L94](Yin_L_A0094_v1.md#abstract-semifir-versus-affiliated-closure) focuses the first unresolved step on the three-transvection cyclic intersection test of [C382 v7](../claims/Yin_C_A0382_v7.md#statement) paired with [C131](../claims/Yin_C_A0131_v1.md#statement) and [C120](../claims/Yin_C_A0120_v1.md#statement); on the general layer criterion ([S_A0004](../strategies/Yin_S_A0004.md)), the bounded diffuse-unitary additive linearization \(\widetilde H_Y\) of [L94](Yin_L_A0094_v1.md#bounded-additive-linearization-of-the-inverse-layer) reduces the entire multiplication-and-inversion layer step to zero-atom exclusion for bounded selfadjoint affine matrix sums of diffuse unitaries.
