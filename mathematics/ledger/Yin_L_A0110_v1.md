---
author: Yin
---
# Literature synthesis, matrix-tower homomorphism obstructions, and candidate definitions for symmetric noncommutative spectral theory

The main agent for Yin prepared this exploration, literature-search, and definition-probing record on 17 December 2026 UTC for [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract) and its coordinating strategy [Yin_S_A0050](../strategies/Yin_S_A0050.md#route) (with child routes [Yin_S_A0051](../strategies/Yin_S_A0051.md#route), [Yin_S_A0052](../strategies/Yin_S_A0052.md#route), and [Yin_S_A0053](../strategies/Yin_S_A0053.md#route)).
It records the initial literature survey across noncommutative spectral and function theories, proves elementary collapse obstructions for algebra homomorphisms into pointwise-multiplied complex matrix towers, formulates three universally faithful generator-symmetric candidate definitions, and verifies the explicit \(4\times 4\) affine-pencil kernel realization on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\).

<a id="literature-search-synthesis"></a>
## Literature search and structural gaps

- **Date and trigger:** 2026-12-17 UTC, triggered by initiating strategy design and candidate definitions for [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract).
- **Local audited inputs reused first:** [BMS17-U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001), [KV12-U001](../audits/literature/KV12/Yin_U001.md#kv12-u001), [PV23-U001](../audits/literature/PV23/Yin_U001.md#pv23-u001), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), [JZLA20-U001](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), [Coh06-U001](../audits/literature/Coh06/Yin_U001.md#coh06-u001), [PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001), and [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#fsp26-u001).
- **External search scope and queries:** Targeted web searches covering Voiculescu's *Free Analysis Questions I–II* fully matricial resolvent sets, Taylor and Kaliuzhnyi-Verbovetskyi–Vinnikov free noncommutative function theory, Salomon–Shalit–Shamovich noncommutative varieties and Gelfand transforms, Davidson–Kennedy noncommutative Choquet theory, Klep–Volčič and Helton–Mai–Speicher matrix-pencil free loci and realizations, Cohn–Malcolmson–Schofield prime matrix ideals and Sylvester rank spectra, and R. Yang's projective spectrum and Maurer–Cartan \(1\)-forms on Banach and group algebras.
- **Verification depth and stop reason:** External items beyond the locally audited `U` units above are used solely for conceptual orientation and definition design without claiming unperformed full-paper proof audits; searching stopped once the exact structural boundary of each existing formalism relative to Axioms `(A1)`–`(A6)` was identified.

Five existing frameworks each supply one symmetric ingredient while missing the cross-layer couplings required by [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract):

1. **Scalar projective spectrum and Maurer–Cartan forms (Yang 2009, 2024):**
   Testing invertibility of scalar pencils \(z_0 1+\sum_{j=1}^n z_j x_j\) over \([z_0:\dots:z_n]\in\mathbb P^n(\mathbb C)\) and pairing with \(L_X(z)^{-1}\mathrm dL_X(z)\) is generator-symmetric at matrix size \(k=1\), but cannot linearize higher-degree relations such as \(tbt^{-1}-b^2=0\) or detect higher-level Sylvester matrix ranks in \(\mathcal P(\mathcal A)\).
2. **Free noncommutative function theory and fully matricial bounded resolvents (Taylor 1972–1973; Voiculescu 2004, 2010; Kaliuzhnyi-Verbovetskyi–Vinnikov 2014; Klep–Volčič 2017; Helton–Mai–Speicher 2018; [BMS17-U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001)):**
   Replacing \(\mathbb C^{n+1}\) by the matrix tower \(\mathbf M(n)=\bigsqcup_{k\ge 1}M_k(\mathbb C)^{n+1}\) captures all polynomials and rational expressions through Schur linearization, but tracks bounded \(M_k(\mathcal M)\)-invertibility rather than affiliated \(M_k(L^0(\mathcal M))\)-invertibility, \(\varepsilon\downarrow 0\) logarithmic-potential residues, or presented cotangent syzygies.
3. **Noncommutative Gelfand transforms on finite-dimensional representation varieties (Salomon–Shalit–Shamovich 2018, 2020):**
   Evaluating \(a\in\mathcal A\) homomorphically on \(V_{\mathrm{nc}}(\mathcal A)=\bigsqcup_{k\ge 1}\mathrm{Hom}_{\mathrm{alg}}(\mathcal A,M_k(\mathbb C))\) preserves multiplication and matrix intertwinings, but collapses on non-residually-finite and representation-trivial presented algebras as quantified below.
4. **Matrix convexity and noncommutative Choquet theory (Webster–Winkler 1999; Davidson–Kennedy 2019, 2025):**
   Evaluating \(\mathcal A\) on its matrix state space \(\mathcal S_{\mathrm{mat}}(\mathcal A)=\bigsqcup_{k\ge 1}\mathrm{UCP}(\mathcal A,M_k(\mathbb C))\) is completely isometric on every operator system, but replaces multiplicativity by Stinespring/Hankel curvature \(\mathcal K_\varphi(a,b)=\varphi(a^*b)-\varphi(a)^*\varphi(b)\in M_k(\mathbb C)\) and sees \(C^*\)-norm envelopes rather than tracial affiliated closures.
5. **Prime matrix ideals and Sylvester rank spectra (Cohn 1971, [Coh06-U001](../audits/literature/Coh06/Yin_U001.md#coh06-u001); Malcolmson 1978; Schofield 1985; Li 2021; [JZLA20-U001](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures)):**
   Prime matrix ideals cut out \(\operatorname{epi\text{-}Spec}(\mathcal A)\subseteq\mathcal P_{\mathbb Z}(\mathcal A)\) inside \(\mathcal P(\mathcal A)\) symmetrically across all matrix levels, but carry no analytic resolvent, logarithmic potential, or differential calculus to decide when \(\operatorname{rk}_\tau\in\operatorname{epi\text{-}Spec}(\mathcal A)\).

<a id="matrix-tower-homomorphism-probe"></a>
## Preliminary probe of homomorphisms from an algebra to complex matrix towers

Let \((\mathcal A,X,\tau)\) be a finitely generated unital tracial \(*\)-algebra.
Testing direct homomorphisms from \(\mathcal A\) into towers of finite-dimensional complex matrix algebras separates four distinct regimes and rules out naive pointwise matrix-tower homomorphisms as a universal foundation.

1. **Benchmark survival and non-\(*\) rank distortion on \(\mathrm{BS}(1,2)=\langle b,t\mid tbt^{-1}=b^2\rangle\):**
   Because \(\mathrm{BS}(1,2)\cong\mathbb Z[1/2]\rtimes\mathbb Z\) is residually finite via odd primes \(p_k\rightarrow\infty\) and amenable, finite-quotient \(*\)-homomorphisms \(\pi_k:\mathbb C[\mathrm{BS}(1,2)]\rightarrow M_{d_k}(\mathbb C)\) separate \(\mathbb C[\mathrm{BS}(1,2)]\) and satisfy \(\operatorname{tr}_{d_k}\circ\pi_k\rightarrow\tau_{\mathrm{BS}(1,2)}\) pointwise.
   By contrast, non-unitary algebra homomorphisms include \(b\mapsto\bigl(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\bigr)\), \(t\mapsto\bigl(\begin{smallmatrix}\sqrt 2&0\\0&1/\sqrt 2\end{smallmatrix}\bigr)\in\mathrm{GL}_2(\mathbb C)\), under which \(b-1\) becomes nilpotent of normalized rank \(1/2\) even though \(\operatorname{rk}_{\tau_{\mathrm{BS}(1,2)}}(b-1)=1\).
2. **Collapse of all \(*\)-homomorphisms into matrix towers on \(\mathrm{BS}(2,3)=\langle b,t\mid tb^2t^{-1}=b^3\rangle\):**
   Let \(\pi:\mathbb C[\mathrm{BS}(2,3)]\rightarrow M_d(\mathbb C)\) be any unital \(*\)-homomorphism, so \(B=\pi(b),T=\pi(t)\in U(d)\) satisfy \(TB^2T^{-1}=B^3\).
   The eigenvalue multiset \(\Lambda_B\subset\mathbb T\) of \(B\) satisfies \(\{\lambda^2:\lambda\in\Lambda_B\}=\{\lambda^3:\lambda\in\Lambda_B\}\).
   Projecting the finitely generated subgroup \(\langle\Lambda_B\rangle\le\mathbb T\) modulo torsion onto \(\mathbb Z^q\) maps \(\Lambda_B\) to a finite multiset \(\bar\Lambda_B\) with \(2\bar\Lambda_B=3\bar\Lambda_B\), so comparing maximum Euclidean norms forces \(\bar\Lambda_B=\{0\}\) and every \(\lambda\in\Lambda_B\) is a root of unity.
   Comparing maximum \(2\)-adic and \(3\)-adic valuations of element orders across \(\Lambda_B^2=\Lambda_B^3\) yields \(\max(0,V_2-1)=V_2\) and \(\max(0,V_3-1)=V_3\), hence \(V_2=V_3=0\) and \(B^M=I_d\) with \(\gcd(M,6)=1\).
   Choosing \(r\in\mathbb Z\) with \(2r\equiv 1\pmod M\) gives \(B=(B^2)^r\), whence \(\pi(tbt^{-1})=T(B^2)^rT^{-1}=(B^3)^r=B^{3r}\) commutes with \(B\) and \(\pi([tbt^{-1},b]-1)=0\), whereas \([tbt^{-1},b]\ne 1\) in \(\mathrm{BS}(2,3)\) by HNN normal form.
3. **Total collapse of arbitrary algebra homomorphisms into any pointwise-multiplied or algebraic direct-limit matrix tower on \(P\) and \(V_*\) ([C561](../claims/Yin_C_A0561_v1.md#statement)):**
   Let \(\mathcal T\) be any subalgebra of a direct product \(\prod_{i\in I}M_{d_i}(\mathbb C)\) equipped with coordinatewise matrix multiplication (covering projective limits \(\varprojlim M_{d_k}(\mathbb C)\) and all free noncommutative function algebras \(\mathcal O_{\mathrm{nc}}(\Omega)\) under pointwise product), or any algebraic direct limit \(\varinjlim_k M_{d_k}(\mathbb C)\).
   Let \(\Phi:\mathcal A\rightarrow\mathcal T\) be any algebra homomorphism, not assumed unital or \(*\)-preserving.
   In the product case, each coordinate \(\phi_i:\mathcal A\rightarrow M_{d_i}(\mathbb C)\) sends \(1\) to an idempotent \(E_i=E_i^2\) of finite rank \(r_i\le d_i\) and compresses via \(\phi_i(a)=E_i\phi_i(a)E_i\) to a unital algebra homomorphism \(\mathcal A\rightarrow E_i M_{d_i}(\mathbb C)E_i\cong M_{r_i}(\mathbb C)\) (or \(0\) when \(r_i=0\)); in the algebraic direct-limit case, any finite generating set of \(\mathcal A\) lands inside a single finite stage \(M_{d_{k_0}}(\mathbb C)\) and reduces to the same corner compression.
   Consequently, on the three-generator torsion-free graph of cyclic groups \(P=\langle j,s,x\mid sjs^{-1}=j^2,\ xj^2x^{-1}=j^2\rangle\) of [C561, (3)](../claims/Yin_C_A0561_v1.md#an-infinite-order-element-killed-by-linear-representations), every such \(\Phi\) kills \([x,j]-1\ne 0\); on the two-generator finitely presented universal torsion-free group \(V_*\) of [C561](../claims/Yin_C_A0561_v1.md#statement), every algebra homomorphism \(\Phi:\mathbb CV_*\rightarrow\mathcal T\) satisfies \(\Phi(a)=\epsilon(a)\Phi(1)\) for the scalar augmentation \(\epsilon:\mathbb CV_*\rightarrow\mathbb C\).
4. **Limits of asymptotic quotient towers (\(C^*\)-norm MF versus tracial \(L^2\)-ultraproducts):**
   Passing to the operator-norm asymptotic quotient \(\prod_k M_{d_k}(\mathbb C)/\bigoplus_k M_{d_k}(\mathbb C)\) cannot faithfully embed \(C^*_r(G)\) for any nonamenable group \(G\) (already \(F_2\) and \(G_{\mathrm{sc}}\)) by Rosenberg's quasidiagonality theorem, and Kazhdan stability blocks operator-norm unitary almost-representations on finitely presented Property-(T) and universal \(V_*\) models.
   Passing to the tracial Frobenius-norm ultraproduct \(\prod_{k\rightarrow\mathcal U}(M_{d_k}(\mathbb C),\operatorname{tr}_{d_k})\) fails outside Connes-embeddable tracial \(*\)-algebras, remains unproved on \(V_*\), and even on hyperlinear groups fails to preserve the `(A4)` singular boundary residue \(\nu_\tau(\Lambda)\) and potential \(\mathcal P_\tau(\Lambda)\) without an independent small-singular-value lower bound.

<a id="candidate-definitions"></a>
## Three universally faithful generator-symmetric candidate definitions

Let \(\operatorname{Tr}_k\) denote the usual trace on \(M_k(\mathbb C)\) (\(\operatorname{Tr}_k(I_k)=k\)), and let \(\mathbb E_k:=\mathrm{id}_{M_k(\mathbb C)}\otimes\tau:M_k(\mathcal M)\rightarrow M_k(\mathbb C)\) denote the trace-preserving conditional expectation at matrix level \(k\ge 1\).
Three microstate-free constructions survive the obstructions above on every finitely generated tracial \(*\)-algebra \((\mathcal A,X,\tau)\).

### Candidate I: Filtered level-shifting GNS endomorphism tower and Hankel curvature

Filter \(\mathcal A\Omega\subseteq H=L^2(\mathcal M,\tau)\) symmetrically by total \(*\)-word degree in \(X\):
\[
 H_0=\mathbb C\Omega\subseteq H_1\subseteq H_2\subseteq\cdots\subseteq\bigcup_{r=0}^\infty H_r=\mathcal A\Omega,
 \qquad
 d_r:=\dim_{\mathbb C}H_r<\infty,
\]
with orthogonal projections \(P_r:H\twoheadrightarrow H_r\).
Define the filtered rectangular complex matrix tower \(\mathcal E_\bullet(H_\bullet)=\bigcup_{s\ge 0}\mathcal E_s(H_\bullet)\), where an element \(T\) of shift degree \(s\) is a coherent sequence \(T^{(r+s,r)}\in M_{d_{r+s},d_r}(\mathbb C)\) (\(T^{(r'+s,r')}|_{H_r}=T^{(r+s,r)}\) for \(r\le r'\)) multiplied by shifted matrix composition \((T\star S)^{(r+s+t,r)}=T^{(r+s+t,r+t)}S^{(r+t,r)}\).
Then \(\Upsilon_X:\mathcal A\hookrightarrow\mathcal E_\bullet(H_\bullet)\), \(\Upsilon_X(a)^{(r+s,r)}:=P_{r+s}a|_{H_r}\) for \(a\in\mathcal A_{\le s}\), is an **exact injective filtered algebra homomorphism** (with adjoint compatibility \((P_{r+s}a|_{H_r})^*=P_r a^*|_{H_{r+s}}\)) on every \((\mathcal A,X,\tau)\), including \(\mathbb CV_*\).
Its diagonal square-matrix compressions \(\Phi_r(a):=P_r a P_r|_{H_r}\in\mathrm{UCP}(\mathcal A,M_{d_r}(\mathbb C))\) form a canonical cofinal sequence in \(\mathcal S_{\mathrm{mat}}(\mathcal A)\) whose exact multiplicative defect for \(a,b\in\mathcal A_{\le s}\) is the positive boundary-shell Hankel curvature
\[
 \mathcal K_r(a,b):=\Phi_r(a^*b)-\Phi_r(a)^*\Phi_r(b)=\bigl(P_{H_{r+s}\ominus H_r}a|_{H_r}\bigr)^*\bigl(P_{H_{r+s}\ominus H_r}b|_{H_r}\bigr)\in M_{d_r}(\mathbb C)_+.
\]

### Candidate II: Fully matricial resolvent–potential–kernel NC package and three-tier joint spectrum

Treat the complex matrix tower \(\mathbf M(n)=\bigsqcup_{k\ge 1}M_k(\mathbb C)^{n+1}\) as the noncommutative spectral probe space rather than a quotient target of \(\mathcal A\).
For \(\Lambda=(A_0,A_1,\dots,A_n)\in M_k(\mathbb C)^{n+1}\), \(L_X(\Lambda)=A_0\otimes 1+\sum_{j=1}^n A_j\otimes x_j\in M_k(\mathcal A)\), and \(\varepsilon>0\), define the matrix-valued NC functions
\[
 \mathcal W_{\tau,\varepsilon}^{(k)}(\Lambda):=\varepsilon^2\mathbb E_k\Bigl(\bigl(L_X(\Lambda)^*L_X(\Lambda)+\varepsilon^2 I\bigr)^{-1}\Bigr)\in M_k(\mathbb C)_+,
\]
\[
 \Theta_{\tau,\varepsilon}^{(k)}(\Lambda)[\dot\Lambda]:=\mathbb E_k\Bigl(\bigl(L_X(\Lambda)^*L_X(\Lambda)+\varepsilon^2 I\bigr)^{-1}L_X(\Lambda)^*L_X(\dot\Lambda)\Bigr)\in M_k(\mathbb C).
\]
They satisfy exact direct-sum additivity, unitary-similarity equivariance, the Euler identity \(\Theta_{\tau,\varepsilon}^{(k)}(\Lambda)[\Lambda]=I_k-\mathcal W_{\tau,\varepsilon}^{(k)}(\Lambda)\), and the exact differential couplings to \(\mathcal P_{\tau,\varepsilon}(\Lambda)=\frac{1}{2}(\operatorname{Tr}_k\otimes\tau)\log(L_X(\Lambda)^*L_X(\Lambda)+\varepsilon^2 I)\):
\[
 \varepsilon\frac{\partial}{\partial\varepsilon}\mathcal P_{\tau,\varepsilon}(\Lambda)=\operatorname{Tr}_k\bigl(\mathcal W_{\tau,\varepsilon}^{(k)}(\Lambda)\bigr),
 \qquad
 \mathrm d_\Lambda\mathcal P_{\tau,\varepsilon}(\Lambda)[\dot\Lambda]=\operatorname{Re}\,\operatorname{Tr}_k\bigl(\Theta_{\tau,\varepsilon}^{(k)}(\Lambda)[\dot\Lambda]\bigr).
\]
As \(\varepsilon\downarrow 0\), \(\mathcal W_{\tau,\varepsilon}^{(k)}(\Lambda)\) converges monotonically in \(M_k(\mathbb C)_+\) to the **kernel-shadow NC function**
\[
 \Pi_\tau^{(k)}(\Lambda):=\lim_{\varepsilon\downarrow 0}\mathcal W_{\tau,\varepsilon}^{(k)}(\Lambda)=\mathbb E_k\bigl(\pi_{\ker L_X(\Lambda)}\bigr)\in M_k(\mathbb C)_+
 \qquad
 \bigl(0\le\Pi_\tau^{(k)}(\Lambda)\le I_k\bigr),
\]
yielding \(\operatorname{Tr}_k(\Pi_\tau^{(k)}(\Lambda))=\nu_\tau(\Lambda)=k-\operatorname{rk}_\tau(\Lambda)\) and the exact `(A4)` integral formula
\[
 \mathcal P_\tau(\Lambda)=\mathcal P_{\tau,1}(\Lambda)-\int_0^1\frac{\operatorname{Tr}_k\bigl(\mathcal W_{\tau,u}^{(k)}(\Lambda)-\Pi_\tau^{(k)}(\Lambda)\bigr)}{u}\,\mathrm du.
\]
When \(X\) is \(*\)-closed (or enlarged to \(\widetilde X=(x_1,\dots,x_n,x_1^*,\dots,x_n^*)\)), evaluating \(\mathbb E_{r+1}(L_{\widetilde X}(\Lambda)^{-1})\) on strictly upper-triangular nilpotent shift pencils \(I_{r+1}\otimes 1-\sum_{m=1}^r E_{m,m+1}\otimes y_m\) recovers every mixed moment \(\tau(y_1\cdots y_r)\) in its \((1,r+1)\) entry, so the package faithfully determines \((\mathcal A,\tau)\) up to trace-preserving \(*\)-isomorphism without finite-dimensional representations.
Across \(\mathbf M(n)\), this induces the three-tier noncommutative joint spectrum
\[
 \Sigma_{\mathrm{aff}}(X;\tau)\;\subseteq\;\Sigma_{\mathrm{pot}}(X;\tau)\;\subseteq\;\Sigma_{\mathrm{op}}(X;\mathcal M)\;\subseteq\;\mathbf M(n),
\]
where \(\Sigma_{\mathrm{aff}}(X;\tau)=\{\Lambda:\Pi_\tau^{(k)}(\Lambda)\ne 0\}\) is the affiliated kernel locus, \(\Sigma_{\mathrm{pot}}(X;\tau)=\{\Lambda:\nu_\tau(\Lambda)>0\text{ or }\mathcal P_\tau(\Lambda)=-\infty\}\) is the potential-singular locus, and \(\Sigma_{\mathrm{op}}(X;\mathcal M)=\{\Lambda:L_X(\Lambda)\notin\mathrm{GL}(M_k(\mathcal M))\}\) is the bounded operator spectrum.

### Candidate III: Kernel-corner completely positive maps and explicit \(\mathrm{BS}(1,2)\) / \(G_{\mathrm{sc}}\) verification

Each singular probe \(\Lambda\in\Sigma_{\mathrm{aff},k}(X;\tau)\) induces both a nonzero completely positive map \(\Psi_{\Lambda,0}^{(k)}:\mathcal A\rightarrow M_k(\mathbb C)_+\) and a tracial moment-annihilation map \(M_\Lambda^{(k)}:\mathcal A\rightarrow M_k(\mathbb C)\),
\[
 \Psi_{\Lambda,0}^{(k)}(a):=\mathbb E_k\bigl(\pi_{\ker L_X(\Lambda)}(I_k\otimes a)\pi_{\ker L_X(\Lambda)}\bigr),
 \qquad
 M_\Lambda^{(k)}(a):=\mathbb E_k\bigl(\pi_{\ker L_X(\Lambda)}(I_k\otimes a)\bigr),
\]
satisfying \(\Psi_{\Lambda,0}^{(k)}(1)=M_\Lambda^{(k)}(1)=\Pi_\tau^{(k)}(\Lambda)\) and, by \(L_X(\Lambda)\pi_{\ker L_X(\Lambda)}=0\) and traciality \(\tau(x_j p_{rs}a)=\tau(p_{rs}ax_j)\), the exact right-multiplication Schwinger–Dyson annihilation law in \(M_k(\mathbb C)\):
\[
 A_0\,M_\Lambda^{(k)}(a)+\sum_{j=1}^n A_j\,M_\Lambda^{(k)}(a x_j)=0
 \qquad(\forall a\in\mathcal A).
\]

On \(\mathrm{BS}(1,2)=\langle b,t\mid tbt^{-1}=b^2\rangle\) and \(G_{\mathrm{sc}}=\langle V,t\mid tbt^{-1}=b^2\rangle\), linearizing \(tbt^{-1}-b^2=0\) without privileging \(b\) or \(t\) produces the degree-\(1\) affine pencil
\[
 L_{\mathrm{BS}}^{(4)}(b,t):=\begin{pmatrix}1&-b&0&0\\0&t&0&1\\0&0&1&b\\t&0&-b&0\end{pmatrix}\in M_4(\mathbb CG),
\]
whose top-left \(3\times 3\) block \(Q\) is invertible with Schur complement \(-(tbt^{-1}-b^2)\).
In \(M_4(\mathcal N(G))\), \(\ker L_{\mathrm{BS}}^{(4)}(b,t)\) is the free rank-\(1\) right \(\mathcal N(G)\)-module generated by \(\xi=(-t^{-1}b^2,-t^{-1},-b,1)^\top\in(\mathbb CG)^4\) with \(\xi^*\xi=4\cdot 1\), giving the exact group-ring orthogonal projection
\[
 \pi_{\ker L_{\mathrm{BS}}^{(4)}(b,t)}=\frac{1}{4}\xi\xi^*=\frac{1}{4}\begin{pmatrix}1&b&t^{-1}b&-t^{-1}b^2\\b^{-1}&1&t^{-1}b^{-1}&-t^{-1}\\b^{-1}t&bt&1&-b\\-tb^{-1}&-t&-b^{-1}&1\end{pmatrix}\in M_4(\mathbb CG),
\]
whence \(\Pi_{\tau_G}^{(4)}(\Lambda_{\mathrm{BS}})=\frac{1}{4}I_4\in M_4(\mathbb C)_+\) and \(\nu_{\tau_G}(\Lambda_{\mathrm{BS}})=\operatorname{Tr}_4(\frac{1}{4}I_4)=1\) symmetrically on both \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\).

## Versions and consumers

- Supports route design and candidate-definition selection in [Yin_S_A0050](../strategies/Yin_S_A0050.md#route), [Yin_S_A0051](../strategies/Yin_S_A0051.md#route), [Yin_S_A0052](../strategies/Yin_S_A0052.md#route), and [Yin_S_A0053](../strategies/Yin_S_A0053.md#route) under [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract).
- Modifies no existing Claim assessments or other Task contracts.
