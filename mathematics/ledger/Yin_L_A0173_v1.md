---
author: Yin
---

# Countermodel three-pillar separation, negative cycle-cutting and Weyl-multiplexing obstructions, non-selfadjoint automorphism-chain calibration, and the amenable finite-index crossed-product tower

On 28 December 2026 UTC, at Yin's direction, we synthesized and audited the structural countermodel boundaries and new strategic formulations across [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0002](../tasks/Yin_T_A0002_v2.md#contract), and [A0001](../tasks/Yin_T_A0001_v1.md#contract), complementing the self-contained positive reductions fixed in [C2165](../claims/Yin_C_A2165_v1.md#statement), [C2166](../claims/Yin_C_A2166_v1.md#statement), and [C2167](../claims/Yin_C_A2167_v1.md#statement).
This ledger entry records four durable structural findings: `(1)` the three-pillar separation across abstract tracial and torsion countermodels locking the canonical trace \(\tau_G\), `(2)` two negative obstructions ruling out unweighted cycle-cutting at \(\beta_1^{(2)}=0\) and continuous Heisenberg Weyl-polynomial multiplexing at exponential singular depth, `(3)` the non-selfadjoint order-two automorphism-product chain and Cohn matrix-fraction dilation framework for fixed-width torsion-free `A0006` testing together with its exponential-\(\ell^1\) anti-false-positive calibration, and `(4)` the non-elementary torsion-free amenable hierarchy for `A0002`, including the explicit six-generator non-elementary, non-virtually-locally-indicable benchmark \(G_{\mathrm{test}}\), the finite-index Tamari--Ore denominator bridge \(eb=a\), and the ordinal-tower scope boundary against `JZLA20` rational-tree-complexity growth.

<a id="three-pillar-separation-and-negative-obstructions"></a>
## Three-pillar countermodel separation and two negative obstructions on A0006

1. **Three-pillar countermodel separation locking \(\tau_G\).**
   Comparing the established divergent logarithmic models isolates three independent structural pillars of \(\mathbb Z[G]\subset(\mathcal N(G),\tau_G)\):
   * *Unitarity of the basis:* [C1894](../claims/Yin_C_A1894_v1.md#statement) satisfies \(\tau(R)\subseteq\mathbb Z\), simultaneous integer-coordinate Gram embeddings, integer matrix ranks, and all-prime trace congruences while achieving \(\mathcal P=-\infty\), because its generators \(z=2^{40}e^{i\theta}\) have \(\|z\|_{\mathrm{op}}=2^{40}>1\).
   * *Integrality of the trace on \(\mathbb Z[G]\):* [C1330](../claims/Yin_C_A1330_v1.md#statement) and [C1944](../claims/Yin_C_A1944_v1.md#statement) retain unitary group generators \(\|g\|_{\mathrm{op}}=1\) and integer ranks (or prescribed Haar laws on word balls) while achieving \(\mathcal P=-\infty\), because \(0<|\tau(w)|<1\) on long nonidentity words \(w\in G\setminus\{e\}\).
   * *Absence of two-torsion:* [C1114](../claims/Yin_C_A1114_v1.md#statement) retains both unitary group generators and \(\tau_\Gamma(\mathbb Z[\Gamma])\subseteq\mathbb Z\) at scalar width \(k=1\) with \(\mathcal P_\Gamma(x^*x)=-\infty\), because nontrivial involutions \(r^2=e\) (\(\tau_\Gamma(r^2)=1\)) generate elementary abelian \(2\)-subgroups \(H_j\cong(\mathbb Z/2\mathbb Z)^d\) of unbounded order on which small spectral projections have zero product-set expansion.
   Conversely, in any tracial representation \((\mathcal M,\tau)\) of \(\mathbb Z[G]\) with unitary images \(g^*g=1\), \(\tau(\mathbb Z[G])\subseteq\mathbb Z\), and faithfulness without \(2\)-torsion (\(g\ne e\implies g^2\ne 1\), so \(\|g\|=1\) and \(g\ne\pm 1\) in \(\mathcal M\) force \(|\tau(g)|<1\) by strict convexity of the unit ball of \(L^2(\mathcal M,\tau)\)), integrality \(\tau(g)\in\mathbb Z\cap(-1,1)\) forces \(\tau(g)=0\) for every \(g\in G\setminus\{e\}\), uniquely locking \(\tau=\tau_G\).
   Every valid proof mechanism for torsion-free `A0006` must therefore couple all three pillars simultaneously through group-basis coordinates or diagonal comultiplication \(D_0(\delta_g)=\delta_g\otimes\delta_g\), as implemented in [C2167](../claims/Yin_C_A2167_v1.md#statement).

2. **Negative Obstruction I: unweighted cycle-cutting vanishes on signed trinomials when \(\beta_1^{(2)}=0\).**
   On the excess-count \(q=1\) signed trinomial \(B=1+\sigma_1 g_1+\sigma_2 g_2\in\mathbb Z[G]\) of [C2154](../claims/Yin_C_A2154_v1.md#statement) (\(\sigma_1,\sigma_2\in\{\pm1\}\), \(g_1,g_2\in G\setminus\{e\}\) distinct), contracting the identity-term perfect matching identifies the bipartite incidence graph of [C2102 (6)](../claims/Yin_C_A2102_v1.md#statement) with the two-generator Cayley graph \(\operatorname{Cay}(G,\{g_1,g_2\})\).
   Under the \(L^2\)-Hodge decomposition of \(\ell^2(E)\) (of von Neumann dimension \(2\)) into \(\overline{\operatorname{im}d_0}\) (dimension \(1\) when \(\langle g_1,g_2\rangle\) is infinite), the closure \(\mathcal C_{\mathrm{fin}}\) of finite cycles, and harmonic \(1\)-cochains (dimension \(\beta_1^{(2)}(\langle g_1,g_2\rangle)\)), the finite-cycle projection has trace \(\gamma=1-\beta_1^{(2)}(\langle g_1,g_2\rangle)\).
   Consequently the unweighted cycle-cutting excess \((r(B)-\gamma)_+\le 1-\gamma=\beta_1^{(2)}(\langle g_1,g_2\rangle)\) vanishes identically whenever \(\beta_1^{(2)}=0\), including on \(\mathbb Z^2\), \(V_*\), and \(P_{\mathrm{fp}}\).

3. **Negative Obstruction II: continuous Heisenberg Weyl-polynomial multiplexing collapses at depth \(e^{-cN}\).**
   Replacing the torsion matrix units of [C608 Assertion 2](../claims/Yin_C_A0608_v1.md#statement) by integral Weyl polynomials \(\widehat E_{u,v}=X^{u-v}\sum_{l=0}^{D_N-1}\zeta^{-lv}Y^l\in\mathbb Z[H_3(\mathbb Z)]\) (\([X,Y]=Z\) central) on the torsion-free group \(U\times H_3(\mathbb Z)\) compresses a growing-size matrix \(A_N\in M_{k_N}(\mathbb Z[U])\) to a \(1\times 1\) scalar \(b_N\) of polynomial \(\ell^1\)-norm at the single central character fiber \(Z=e^{2\pi i/D_N}\).
   However, across the continuous Haar measure \(d\theta/(2\pi)\) on the central dual circle \(Z=e^{i\theta}\), a phase offset \(|\theta-2\pi/D_N|=\varepsilon\) perturbs singular values at depth \(e^{-cN}\) linearly by \(O(\operatorname{poly}(D_N)\varepsilon)\), confining singular values of size \(\le e^{-cN}\) to an arc of Haar measure \(O(\operatorname{poly}(D_N)e^{-cN})\) whose contribution \(O(cN\operatorname{poly}(D_N)e^{-cN})\) to \(\mathcal P_{U\times H_3(\mathbb Z)}(b_N)\) tends to \(0\) as \(N\to\infty\).
   Fixed-size torsion-free counterexamples cannot rely on narrow central-character spectral bands and require exact zero-error algebraic identities.

<a id="non-selfadjoint-automorphism-chains-and-calibration"></a>
## Non-selfadjoint automorphism-product chains, Cohn matrix intertwiners and anti-false-positive calibration

In [C2074](../claims/Yin_C_A2074_v1.md#statement)--[C2113](../claims/Yin_C_A2113_v1.md#statement), imposing a sign character \(\chi_j(\operatorname{supp}T_j)=\{-1\}\) and a Hermitian right-hand side \((I_k-T_j)(I_k+T_j)=I_k-T_j^2=A_{j+1}^*D_j A_{j+1}\) eliminated the linear Fréchet term in \(T_j\), created an odd-\(m\) augmentation determinant obstruction \(\det\varepsilon(T_0^2)=(-1)^m<0\), and forced any quotient killing the seed group to terminate finite strings in at most \(2K^2\) steps.

1. **Non-selfadjoint order-two automorphism formulation.**
   Fix a boundedly invertible integral seed \(B_0\in M_m(\mathbb Z[V_*])\) from [C1222](../claims/Yin_C_A1222_v1.md#statement) normalized to identity augmentation \(\varepsilon(B_0)=I_m\) with \(\mathcal P_{V_*}(B_0)=-b_0<0\), and put \(D=B_0\oplus B_0\in M_k(\mathbb Z[V_*])\) (\(k=2m\), \(\mathcal P_{V_*}(D)=-2b_0<0\)).
   On a torsion-free group \(G\) equipped with order-two group automorphisms \(\alpha_j,\tilde\alpha_j\) on the support subgroups of \(T_j,T_{j+1}\) (realizable in a torsion-free HNN extension via infinite-order stable letters \(s_j,\tilde s_j\) whose squares centralize the respective support subgroups), consider at fixed budget \(qT_j\in M_k(\mathbb Z[G])\), \(\|qT_j\|_{\ell^1}\le K\):
   \[
     \bigl(I_k-\alpha_j(T_j)\bigr)\bigl(I_k-T_j\bigr)=\bigl(I_k-T_{j+1}\bigr)\,D_j\,\bigl(I_k-\tilde\alpha_j(T_{j+1})\bigr)\qquad(0\le j<n). \tag{1}
   \]
   Splitting \(T_j=T_j^++T_j^-\) into \(\alpha_j\)-even and \(\alpha_j\)-odd parts restores the first-order linear operator \(-2T_j^+\) and commutator \([T_j^-,T_j^+]\) in \((I_k-T_j^+)^2-(T_j^-)^2+[T_j^-,T_j^+]\).
   Because group automorphisms preserve augmentation, applying \(\varepsilon\) gives \((I_k-\varepsilon(T_j))^2=(I_k-\varepsilon(T_{j+1}))^2\), solved identically for both odd and even \(m\) by \(\varepsilon(T_j)\equiv0\), while in any quotient with \(\overline D_j=I_k\) setting \(\alpha_j=\tilde\alpha_j\) allows constant quotient solutions \(\overline T_j\equiv\overline T_n\) without triggering `C2074`'s \(2K^2\) trace-termination bound.

2. **Two mandatory anti-false-positive constraints for discriminating probes on (1).**
   * *Affiliated invertibility of the even average \(I_k-T_j^+\):* Unlike `C2074`, where \((I_k-T_j)+(I_k+T_j)=2I_k\) automatically prevented shared kernels, in (1) we have \((I_k-\alpha_j(T_j))+(I_k-T_j)=2(I_k-T_j^+)\).
     To guarantee \(\ker(I_k-\alpha_j(T_j))\cap\ker(I_k-T_j)=\{0\}\)—and hence \(2\nu_j=\nu_{j+1}\implies\nu_j=0\) and Fuglede--Kadison multiplicativity \(\mathcal P_G(I_k-T_j)=-b_0+\mathcal P_G(I_k-T_{j+1})\)—probes must enforce \(I_k-T_j^+\in M_k(L^0(\mathcal N(G)))^\times\) (for instance \(\|T_j^+\|_{\mathrm{op}}<1\)).
   * *Exclusion of exponential-\(\ell^1\) off-diagonal product accumulation:* At \(q=1\) on \(V_*\times\langle z\rangle\) with \(\alpha_1(z)=z^{-1}\), the off-diagonal swap \(I_{2m}-T_1=\binom{0\ \ zI_m}{zB_1\ \ 0}\) solves \((I_{2m}-\alpha_1(T_1))(I_{2m}-T_1)=B_1\oplus B_1\), but has \(T_1^+=I_{2m}\) (violating invertibility of \(I_{2m}-T_1^+\)), \(\mathcal P_G(I_{2m}-T_1)=-b_0\) (zero single-step amplification over \(B_1\)), and iterating off-diagonal swaps across \(n\) commuting copies \(B_0,\ldots,B_{n-1}\) produces entries \(z_0 B_0\cdots B_{n-1}\) of exponential norm \(\|I_{2m}-T_0\|_{\ell^1}\asymp\|B_0\|_{\ell^1}^n\), which obeys \(-\mathcal P_G\asymp\log\|I_{2m}-T_0\|_{\ell^1}\) and violates neither Question (1) nor Question (2) of `A0006`.
     Valid multi-link probes on (1) must keep \(\|qT_j\|_{\ell^1}\le K\) bounded (or subexponential \(K_n=e^{o(n)}\) against Question (2)) with \(I_k-T_j^+\) invertible.

3. **Cohn matrix-fraction intertwining beyond scalar Ore fractions.**
   To bypass failure of the \(1\times 1\) common-denominator Ore condition in `C1960`/`C2088`, scalar dilation pairs \(XY=2^{-1}YX\) in \(D_{\mathbb Q}(G)^\times\) (which trigger the \(\sqrt T\) negative-log tail of [C1328 (4)](../claims/Yin_C_A1328_v1.md#statement) on a single fixed integral matrix) are represented via Cohn block-linearized matrix fractions \(X=e_1^*A_X^{-1}e_1\), \(Y=e_1^*A_Y^{-1}e_1\) (\(A_X,A_Y\in M_N(\mathbb Z[G])\cap M_N(L^0(\mathcal N(G)))^\times\)) as the polynomial block-intertwining system
   \[
     \begin{pmatrix}A_X&-e_1 e_1^*\\ 0&A_Y\end{pmatrix}M_R=M_L\begin{pmatrix}A_Y&-2e_1 e_1^*\\ 0&A_X\end{pmatrix},
     \qquad
     (e_1^*,0)M_L=(e_1^*,0),\quad M_R\binom{0}{e_1}=\binom{0}{e_1}
   \]
   over \(M_{2N}(\mathbb Q[G])\).

<a id="amenable-finite-index-tower-and-benchmark"></a>
## The non-elementary torsion-free amenable hierarchy, explicit benchmark G_test and finite-index Tamari-Ore bridge

1. **Clearance of left-orderable non-elementary amenable groups and the explicit benchmark \(G_{\mathrm{test}}\).**
   By Witte Morris (*Algebr. Geom. Topol.* 6, 2006, Theorem 1.1; statement-checked external input awaiting `U` registration before any `C` adoption), every finitely generated left-orderable amenable group admits an epimorphism onto \(\mathbb Z\), so every left-orderable amenable group is locally indicable and already satisfies `A0001`--`A0003` and complex determinant-class finiteness by [C513](../claims/Yin_C_A0513_v1.md#statement).
   To construct an explicit finitely generated torsion-free amenable benchmark strictly outside both the elementary-amenable class (`KLM88`/`Lin93`) and the virtually-locally-indicable class (`JZLA20`/[C513](../claims/Yin_C_A0513_v1.md#statement)), let \(\mathcal B\) be a finitely generated torsion-free non-elementary locally indicable amenable group (such as the Grigorchuk--Machì torsion-free intermediate-growth group \(\widehat G\) or the Basilica group \(\mathcal B\)), let \(P\) be Promislow's two-generator torsion-free virtually abelian non-unique-product group of [C776](../claims/Yin_C_A0776_v1.md#the-fourteen-labels) (\(|P_{\mathrm{ab}}|=16\), translation subgroup \(T\cong\mathbb Z^3\triangleleft_4 P\)), let \(\chi\colon P\to\{\pm1\}\) swap the factors of \(\mathcal B\times\mathcal B\) in \(Q_0=(\mathcal B\times\mathcal B)\rtimes_\chi P\), and put
   \[
     G_{\mathrm{test}}=P\wr Q_0=\Bigl(\bigoplus_{q\in Q_0}P_q\Bigr)\rtimes Q_0.
   \]
   Then \(G_{\mathrm{test}}\) is finitely generated, torsion-free, amenable, and non-elementary amenable (containing \(\mathcal B\)).
   For any finite-index subgroup \(N\le G_{\mathrm{test}}\) with normal core \(N_0\triangleleft G_{\mathrm{test}}\) of index \(K=[G_{\mathrm{test}}:N_0]<\infty\), since \(Q_0\) is infinite and \(|\operatorname{Hom}(P,G_{\mathrm{test}}/N_0)|\le K^2<\infty\), the pigeonhole principle selects \(K\) distinct coordinates \(q_1,\ldots,q_K\in Q_0\) inducing the same homomorphism \(\psi\colon P\to G_{\mathrm{test}}/N_0\); the elementwise-commuting diagonal subgroup \(\Delta_K(P)=\{(p,\ldots,p)\in\prod_{i=1}^K P_{q_i}:p\in P\}\cong P\) maps to \(\psi(p)^K=1\) by Lagrange's theorem, so \(P\cong\Delta_K(P)\le N_0\le N\), and \(|P_{\mathrm{ab}}|=16<\infty\) proves that \(G_{\mathrm{test}}\) is **not virtually locally indicable**.
   Yet its index-\(4\) normal subgroup \(G_1=(\bigoplus_{q\in Q_0}P_q)\rtimes((\mathcal B\times\mathcal B)\rtimes T)\) is an extension of the directed union \(\bigoplus P_q\) (whose division closure is a skew field by [Lin93 U001](../audits/literature/Lin93/Yin_U001.md#routine-lemmas-and-induction)) by the locally indicable group \((\mathcal B\times\mathcal B)\rtimes T\), so [C513 (1)](../claims/Yin_C_A0513_v1.md#statement) already proves that \(D_{\mathbb C}(G_1)\) is a skew field, reducing `A0001`--`A0003` on \(G_{\mathrm{test}}\) to the index-\(4\) crossed product \(D_{\mathbb C}(G_{\mathrm{test}})=D_{\mathbb C}(G_1)*(\mathbb Z/2\mathbb Z)^2\).

2. **The amenable finite-index Tamari--Ore denominator bridge and ordinal-tower scope calibration.**
   Let \(H\) be a finitely generated torsion-free amenable group containing a finite-index normal subgroup \(N\triangleleft H\) (\([H:N]=\ell<\infty\)) for which \(D_{\mathbb C}(N)\) is already a skew field.
   Because \(N\) is amenable and \(\mathbb C[N]\) is a domain, Tamari's right Ore condition gives \(D_{\mathbb C}(N)=\operatorname{Frac}(\mathbb C[N])\).
   If the simple Artinian crossed product \(D_{\mathbb C}(H)=D_{\mathbb C}(N)*(H/N)\cong M_s(\Delta)\) (\(s\mid\ell\)) had \(s\ge2\), any minimal projection \(e\in D_{\mathbb C}(H)\cap\mathcal N(H)\) (\(\tau_H(e)=1/s\)) would clear a single common right Ore denominator \(0\ne b\in\mathbb C[N]\) to satisfy
   \[
     e\,b=a\qquad\bigl(a\in\mathbb C[H],\ 0\ne b\in\mathbb C[N],\ \tau_H(e)=1/s\bigr), \tag{2}
   \]
   bypassing the non-attainment obstruction of [C1402](../claims/Yin_C_A1402_v1.md#statement) and placing \(e\) directly into the finite-denominator regime of [C1372 (2)](../claims/Yin_C_A1372_v1.md#two-bounds-on-every-central-summand).
   *Scope calibration:* Proving \(s=1\) for all such finite-index pairs \((H,N)\), combined with [C513](../claims/Yin_C_A0513_v1.md#statement), proves `A0001`--`A0003` by transfinite ordinal induction across the entire **ordinal tower \(\mathcal E\mathcal L\mathcal I_{\mathrm{tf}}\)** generated from \(\{1\}\) by directed unions, locally indicable extensions, and torsion-free finite-index extensions (including \(G_{\mathrm{test}}\)).
   It does **not** automatically cover arbitrary groups defined solely by local virtual indicability \(vb_1(H)>0\) for all \(1\ne H\le_{\mathrm{f.g.}}G\) without a well-founded normal/subnormal hierarchy, because decomposing a rational expression over \(D_{\mathbb C}(H)\) into an \(\ell\times\ell\) coset matrix over \(D_{\mathbb C}(N)\) increases the `JZLA20` rational expression tree complexity \(T_N\) used in [C513](../claims/Yin_C_A0513_v1.md#the-rank-reduction).

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0049](../strategies/Yin_S_A0049.md#route) | Records the three-pillar countermodel separation, negative obstructions I (`C2102` vanishing at \(\beta_1^{(2)}=0\)) and II (Heisenberg Weyl multiplexing collapse), and the non-selfadjoint automorphism-chain / Cohn matrix-intertwiner framework with its \(I_k-T_j^+\) invertibility and bounded-\(\ell^1\) calibration. |
| feedback | [Yin_S_A0110](../strategies/Yin_S_A0110.md#route) | Pairs [L169 Proposition 1](Yin_L_A0169_v1.md#subordination-collapse-to-g) with [C2167](../claims/Yin_C_A2167_v1.md#statement)'s torsion-free Schur--Hadamard resolvent conductance and bilinear \(\ell^1(G)\) polarization escaping `C1894` and `C1114`. |
| feedback | [Yin_S_A0003](../strategies/Yin_S_A0003.md#route) | Pairs `C1311`--`C1312` minimal square failures with [C2167](../claims/Yin_C_A2167_v1.md#statement)'s single-terminal-column base-\(M\) carry-erasure and Hausdorff--Young anti-concentration test. |
| feedback | [Yin_S_A0010](../strategies/Yin_S_A0010.md#route) | Supplies [C2165](../claims/Yin_C_A2165_v1.md#statement)'s all-rank binary-entropy / torsion-index lower bound and adelic orthogonal-pencil law together with the \(G_{\mathrm{test}}\) benchmark and finite-index Tamari--Ore bridge (2) for the ordinal tower \(\mathcal E\mathcal L\mathcal I_{\mathrm{tf}}\). |
