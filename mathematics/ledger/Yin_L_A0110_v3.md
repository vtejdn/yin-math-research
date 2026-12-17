---
author: Yin
---
# Intrinsic Sylvester–KVV spectral architecture, gauge/fiber calibrations, and Chebyshev GNS vacuum recovery for symmetric noncommutative spectral theory

The main agent for Yin prepared this v3 synthesis and foundational calculation record on 17 December 2026 UTC for [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract) and its coordinating strategy [Yin_S_A0050](../strategies/Yin_S_A0050.md#route) (with child routes [Yin_S_A0051](../strategies/Yin_S_A0051.md#route), [Yin_S_A0052](../strategies/Yin_S_A0052.md#route), and [Yin_S_A0053](../strategies/Yin_S_A0053.md#route)), extending [v1](Yin_L_A0110_v1.md) and [v2](Yin_L_A0110_v2.md).
In addition to retaining the literature survey, the four-regime collapse obstructions for pointwise complex matrix-tower homomorphisms, the four-layer Sylvester–KVV definitions \(\mathfrak D_1\)–\(\mathfrak D_4\) with Propositions 1–2, and the explicit \(4\times 4\) scaling-HNN realization from [v2](Yin_L_A0110_v2.md), this v3 record incorporates the \(2\times 2\) similarity-versus-unitary gauge calibration of `(A1)`, the positive-singular-value commutative fiber calibration of `(A2)`, and Proposition 3 establishing universal Chebyshev diagonal vacuum recovery of \(\Pi_\tau^{(k)}(\Lambda)\) from naive GNS ball compressions together with the sharp \(6\)-versus-\(8\) uniform-trace and infrared-potential boundaries on \(F_2\).

<a id="literature-search-synthesis"></a>
## Literature search and structural gaps

- **Date and trigger:** 2026-12-17 UTC, triggered by initiating strategy design and candidate definitions for [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract).
- **Local audited inputs reused first:** [BMS17-U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001), [KV12-U001](../audits/literature/KV12/Yin_U001.md#kv12-u001), [PV23-U001](../audits/literature/PV23/Yin_U001.md#pv23-u001), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), [JZLA20-U001](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), [Coh06-U001](../audits/literature/Coh06/Yin_U001.md#coh06-u001), [PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001), and [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#fsp26-u001), together with Schofield–Malcolmson localization interfaces in [C814](../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
- **External search scope and queries:** Targeted web searches covering Voiculescu's *Free Analysis Questions I–II* fully matricial resolvent sets, Taylor and Kaliuzhnyi-Verbovetskyi–Vinnikov free noncommutative function theory, Salomon–Shalit–Shamovich noncommutative varieties and Gelfand transforms, Davidson–Kennedy noncommutative Choquet theory, Klep–Volčič and Helton–Mai–Speicher matrix-pencil free loci and realizations, Cohn–Malcolmson–Schofield–Goodearl–Li prime matrix ideals and Sylvester rank Choquet geometry, and R. Yang's projective spectrum and Maurer–Cartan \(1\)-forms on Banach and group algebras.
- **Verification depth and stop reason:** External items beyond the locally audited `U` units and [C814](../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) interfaces above are used solely for conceptual orientation and definition design without claiming unperformed full-paper proof audits; all three structural propositions below are proved directly from verified interfaces and elementary spectral/polynomial calculus.

Five existing frameworks each supply one symmetric ingredient while missing the cross-layer couplings required by [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract):

1. **Scalar projective spectrum and Maurer–Cartan forms (Yang 2009, 2024):**
   Testing invertibility of scalar pencils \(z_0 1+\sum_{j=1}^n z_j x_j\) over \([z_0:\dots:z_n]\in\mathbb P^n(\mathbb C)\) and pairing with \(L_X(z)^{-1}\mathrm dL_X(z)\) is generator-symmetric at matrix size \(k=1\), but cannot linearize higher-degree relations such as \(tbt^{-1}-b^2=0\) or detect higher-level Sylvester matrix ranks in \(\mathcal P(\mathcal A)\).
2. **Free noncommutative function theory and fully matricial bounded resolvents (Taylor 1972–1973; Voiculescu 2004, 2010; Kaliuzhnyi-Verbovetskyi–Vinnikov 2014; Klep–Volčič 2017; Helton–Mai–Speicher 2018; [BMS17-U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001)):**
   Replacing \(\mathbb C^{n+1}\) by the matrix tower \(\mathbf M(n)=\bigsqcup_{k\ge 1}M_k(\mathbb C)^{n+1}\) captures all polynomials and rational expressions through Schur linearization, but tracks bounded \(M_k(\mathcal M)\)-invertibility rather than affiliated \(M_k(L^0(\mathcal M))\)-invertibility, \(\varepsilon\downarrow 0\) logarithmic-potential residues, or presented cotangent syzygies.
3. **Noncommutative Gelfand transforms on scalar finite-dimensional representation varieties (Salomon–Shalit–Shamovich 2018, 2020):**
   Evaluating \(a\in\mathcal A\) homomorphically on \(V_{\mathrm{nc}}(\mathcal A;\mathbb C)=\bigsqcup_{k\ge 1}\mathrm{Hom}_{\mathrm{alg}}(\mathcal A,M_k(\mathbb C))\) preserves multiplication and matrix intertwinings, but collapses on non-residually-finite and representation-trivial presented algebras as quantified below.
4. **Matrix convexity and noncommutative Choquet theory (Webster–Winkler 1999; Davidson–Kennedy 2019, 2025):**
   Evaluating \(\mathcal A\) on its matrix state space \(\mathcal S_{\mathrm{mat}}(\mathcal A)=\bigsqcup_{k\ge 1}\mathrm{UCP}(\mathcal A,M_k(\mathbb C))\) is completely isometric on every operator system, but replaces multiplicativity by Stinespring/Hankel curvature \(\mathcal K_\varphi(a,b)=\varphi(a^*b)-\varphi(a)^*\varphi(b)\in M_k(\mathbb C)\) and sees \(C^*\)-norm envelopes rather than tracial affiliated closures.
5. **Prime matrix ideals and Sylvester rank spectra (Cohn 1971, [Coh06-U001](../audits/literature/Coh06/Yin_U001.md#coh06-u001); Malcolmson 1978, 1980; Schofield 1985; Goodearl 1979; Li 2021; [JZLA20-U001](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures)):**
   Prime matrix ideals and Sylvester matrix rank functions define an intrinsic trace-free noncommutative spectrum across all matrix levels, which becomes a complete spectral theory once equipped with KVV stalk-matrix evaluations, upper-triangular difference-differential tangent bundles, and tracial partial-trace potentials below.

<a id="matrix-tower-homomorphism-probe"></a>
## Preliminary probe of homomorphisms from an algebra to complex matrix towers

Let \((\mathcal A,X,\tau)\) be a finitely generated unital tracial \(*\)-algebra.
Testing direct homomorphisms from \(\mathcal A\) into towers of finite-dimensional complex matrix algebras separates four distinct regimes and rules out naive pointwise complex matrix-tower homomorphisms as a universal foundation.

1. **Benchmark survival and non-\(*\) rank distortion on \(\mathrm{BS}(1,2)=\langle b,t\mid tbt^{-1}=b^2\rangle\):**
   Because \(\mathrm{BS}(1,2)\cong\mathbb Z[1/2]\rtimes\mathbb Z\) is residually finite via odd primes \(p_k\rightarrow\infty\) and amenable, finite-quotient \(*\)-homomorphisms \(\pi_k:\mathbb C[\mathrm{BS}(1,2)]\rightarrow M_{d_k}(\mathbb C)\) separate \(\mathbb C[\mathrm{BS}(1,2)]\) and satisfy \(\operatorname{tr}_{d_k}\circ\pi_k\rightarrow\tau_{\mathrm{BS}(1,2)}\) pointwise.
   By contrast, non-unitary algebra homomorphisms include \(b\mapsto\bigl(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\bigr)\), \(t\mapsto\bigl(\begin{smallmatrix}\sqrt 2&0\\0&1/\sqrt 2\end{smallmatrix}\bigr)\in\mathrm{GL}_2(\mathbb C)\), under which \(b-1\) becomes nilpotent of normalized rank \(1/2\) even though \(\operatorname{rk}_{\tau_{\mathrm{BS}(1,2)}}(b-1)=1\).
2. **Collapse of all \(*\)-homomorphisms into matrix towers on \(\mathrm{BS}(2,3)=\langle b,t\mid tb^2t^{-1}=b^3\rangle\):**
   Let \(\pi:\mathbb C[\mathrm{BS}(2,3)]\rightarrow M_d(\mathbb C)\) be any unital \(*\)-homomorphism, so \(B=\pi(b),T=\pi(t)\in U(d)\) satisfy \(TB^2T^{-1}=B^3\).
   The eigenvalue multiset \(\Lambda_B\subset\mathbb T\) of \(B\) satisfies \(\{\lambda^2:\lambda\in\Lambda_B\}=\{\lambda^3:\lambda\in\Lambda_B\}\).
   Projecting the finitely generated subgroup \(\langle\Lambda_B\rangle\le\mathbb T\) modulo torsion onto \(\mathbb Z^q\) maps \(\Lambda_B\) to a finite multiset \(\bar\Lambda_B\) with \(2\bar\Lambda_B=3\bar\Lambda_B\), so comparing maximum Euclidean norms forces \(\bar\Lambda_B=\{0\}\) and every \(\lambda\in\Lambda_B\) is a root of unity.
   Comparing maximum \(2\)-adic and \(3\)-adic valuations of element orders across \(\Lambda_B^2=\Lambda_B^3\) yields \(\max(0,V_2-1)=V_2\) and \(\max(0,V_3-1)=V_3\), hence \(V_2=V_3=0\) and \(B^M=I_d\) with \(\gcd(M,6)=1\).
   Choosing \(r\in\mathbb Z\) with \(2r\equiv 1\pmod M\) gives \(B=(B^2)^r\), whence \(\pi(tbt^{-1})=T(B^2)^rT^{-1}=(B^3)^r=B^{3r}\) commutes with \(B\) and \(\pi([tbt^{-1},b]-1)=0\), whereas \([tbt^{-1},b]\ne 1\) in \(\mathrm{BS}(2,3)\) by HNN normal form.
3. **Total collapse of arbitrary algebra homomorphisms (and formal jets) into any pointwise-multiplied or algebraic direct-limit complex matrix tower on \(P\) and \(V_*\) ([C561](../claims/Yin_C_A0561_v1.md#statement)):**
   Let \(\mathcal T\) be any subalgebra of a direct product \(\prod_{i\in I}M_{d_i}(\mathbb C)\) equipped with coordinatewise matrix multiplication (covering projective limits \(\varprojlim M_{d_k}(\mathbb C)\) and all scalar-target free noncommutative function algebras \(\mathcal O_{\mathrm{nc}}(\Omega)\) under pointwise product), or any algebraic direct limit \(\varinjlim_k M_{d_k}(\mathbb C)\).
   Let \(\Phi:\mathcal A\rightarrow\mathcal T\) be any algebra homomorphism, not assumed unital or \(*\)-preserving.
   In the product case, each coordinate \(\phi_i:\mathcal A\rightarrow M_{d_i}(\mathbb C)\) sends \(1\) to an idempotent \(E_i=E_i^2\) of finite rank \(r_i\le d_i\) and compresses via \(\phi_i(a)=E_i\phi_i(a)E_i\) to a unital algebra homomorphism \(\mathcal A\rightarrow E_i M_{d_i}(\mathbb C)E_i\cong M_{r_i}(\mathbb C)\) (or \(0\) when \(r_i=0\)); in the algebraic direct-limit case, any finite generating set of \(\mathcal A\) lands inside a single finite stage \(M_{d_{k_0}}(\mathbb C)\) and reduces to the same corner compression.
   Consequently, on the three-generator torsion-free graph of cyclic groups \(P=\langle j,s,x\mid sjs^{-1}=j^2,\ xj^2x^{-1}=j^2\rangle\) of [C561, (3)](../claims/Yin_C_A0561_v1.md#an-infinite-order-element-killed-by-linear-representations), every such \(\Phi\) kills \([x,j]-1\ne 0\); on the two-generator finitely presented universal torsion-free group \(V_*\) of [C561](../claims/Yin_C_A0561_v1.md#statement), every algebra homomorphism \(\Phi:\mathbb CV_*\rightarrow\mathcal T\) satisfies \(\Phi(a)=\epsilon(a)\Phi(1)\) for the scalar augmentation \(\epsilon:\mathbb CV_*\rightarrow\mathbb C\).
   Moreover, because \(\mathrm{Hom}(V_*,(\mathbb C,+))=0\) (via \(x\mapsto\bigl(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\bigr)\in\mathrm{GL}_2(\mathbb C)\)), \(I(V_*)/I(V_*)^2\cong V_*^{\mathrm{ab}}\otimes_{\mathbb Z}\mathbb C=0\), so \(I(V_*)=I(V_*)^m\) for all \(m\ge 1\) and even the formal Taylor–Taylor power-series jet tower \(\varprojlim_m\mathbb CV_*/I(V_*)^m\) around the trivial matrix point collapses to \(\mathbb C\).
4. **Limits of asymptotic quotient towers (\(C^*\)-norm MF versus tracial \(L^2\)-ultraproducts):**
   Passing to the operator-norm asymptotic quotient \(\prod_k M_{d_k}(\mathbb C)/\bigoplus_k M_{d_k}(\mathbb C)\) cannot faithfully embed \(C^*_r(G)\) for any nonamenable group \(G\) (already \(F_2\) and \(G_{\mathrm{sc}}\)) by Rosenberg's quasidiagonality theorem, and Kazhdan stability blocks operator-norm unitary almost-representations on finitely presented Property-(T) and universal \(V_*\) models.
   Passing to the tracial Frobenius-norm ultraproduct \(\prod_{k\rightarrow\mathcal U}(M_{d_k}(\mathbb C),\operatorname{tr}_{d_k})\) fails outside Connes-embeddable tracial \(*\)-algebras, remains unproved on \(V_*\), and even on hyperlinear groups fails to preserve the `(A4)` singular boundary residue \(\nu_\tau(\Lambda)\) and potential \(\mathcal P_\tau(\Lambda)\) without an independent small-singular-value lower bound.

<a id="intrinsic-sylvester-kvv-architecture"></a>
## Intrinsic Sylvester–KVV candidate definitions (\(\mathfrak D_1\)–\(\mathfrak D_4\)) and structural propositions

Separating the intrinsic algebraic spectrum of \(\mathcal A\) from a chosen tracial measure \(\tau\)—while replacing scalar matrix targets \(M_k(\mathbb C)\) by universal rational-closure stalks \(\mathcal U_\rho(\mathcal A)\) or projective-dual pencils \(\mathbf M(n)\)—yields three progressive intrinsic candidate definitions \(\mathfrak D_1\)–\(\mathfrak D_3\) and their tracial unification \(\mathfrak D_4\).

### Definition \(\mathfrak D_1\) (Cohn–Zariski prime-matrix-ideal spectrum)

For any unital \(\mathbb C\)-algebra \(\mathcal A\) with generating tuple \(X=(x_1,\dots,x_n)\) and matrix tower \(\mathcal M(\mathcal A)=\bigsqcup_{k\ge 1}M_k(\mathcal A)\), define the **noncommutative Zariski spectrum** \(\mathfrak X_{\mathrm{Zar}}(\mathcal A):=\operatorname{Spec}_{\mathrm{pmi}}(\mathcal A)\cong\operatorname{epi\text{-}Spec}(\mathcal A)\) of all Cohn prime matrix ideals \(\mathcal P\subset\mathcal M(\mathcal A)\) (proper matrix ideals containing non-full matrices, closed under row/column determinantal sums \(\nabla\), and satisfying \(P\oplus Q\in\mathcal P\Longleftrightarrow P\in\mathcal P\text{ or }Q\in\mathcal P\)), topologized by basic pencil open sets \(U(\Lambda):=\{\mathcal P\in\mathfrak X_{\mathrm{Zar}}(\mathcal A):L_X(\Lambda)\notin\mathcal P\}\) (\(\Lambda\in\mathbf M(n)\)).
Each point \(\mathcal P\in\mathfrak X_{\mathrm{Zar}}(\mathcal A)\) carries its epic residue division ring \(\phi_{\mathcal P}:\mathcal A\rightarrow\mathcal K(\mathcal P)=\mathcal A_{\mathcal M(\mathcal A)\setminus\mathcal P}/\mathfrak m_{\mathcal P}\), turning every \(a\in\mathcal A\) into a global section \(\widehat a(\mathcal P)=\phi_{\mathcal P}(a)\) and every descriptor realization \(\mathfrak r=(u,\Lambda,v)\) into a local section \(\widehat{\mathfrak r}(\mathcal P)=u\,\phi_{\mathcal P}(L_X(\Lambda))^{-1}v\in\mathcal K(\mathcal P)\) on \(U(\Lambda)\).

### Definition \(\mathfrak D_2\) (Berkovich–Sylvester compact convex spectrum and universal rational-closure stalk sheaf)

Embed \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)\) into the compact convex space \(\mathcal P(\mathcal A)\) of all normalized Sylvester matrix rank functions \(\rho\) on \(\mathcal A\) (identifying \(\mathcal P\in\mathfrak X_{\mathrm{Zar}}(\mathcal A)\) with \(\rho_{\mathcal P}(M)=\operatorname{rank}_{\mathcal K(\mathcal P)}(\phi_{\mathcal P}(M))\in\mathcal P_{\mathbb Z}(\mathcal A)\)).
For **every** (not necessarily integer-valued) point \(\rho\in\mathcal P(\mathcal A)\), let \(\Sigma_\rho:=\bigsqcup_{k\ge 1}\{D\in M_k(\mathcal A):\rho(D)=k\}\), form the universal localization \(\lambda_\rho:\mathcal A\rightarrow\mathcal A_{\Sigma_\rho}\) extending \(\rho\) to \(\widetilde\rho\in\mathcal P(\mathcal A_{\Sigma_\rho})\) ([C814](../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units)), and quotient out the two-sided rank-zero ideal \(\mathfrak n_\rho:=\{y\in\mathcal A_{\Sigma_\rho}:\widetilde\rho(y)=0\}\) to define the **canonical rational-closure stalk algebra**
\[
 \phi_\rho:\mathcal A\longrightarrow\mathcal U_\rho(\mathcal A):=\mathcal A_{\Sigma_\rho}/\mathfrak n_\rho,
\]
equipped with faithful rank metric \(d_\rho(x,y)=\overline\rho(x-y)\) in which \(M\in M_k(\mathcal U_\rho(\mathcal A))\) is invertible if and only if \(\overline\rho(M)=k\).

<a id="proposition-zariski-extremality-and-tracial-stalk"></a>
**Proposition 1 (Unconditional extremality of \(\mathcal P_{\mathbb Z}(\mathcal A)\) and concrete tracial stalk isomorphism).**
Let \(\mathcal A\) be any unital \(\mathbb C\)-algebra.
1. *Every integer-valued normalized Sylvester matrix rank function \(\rho\in\mathcal P_{\mathbb Z}(\mathcal A)\) is an extreme point of \(\mathcal P(\mathcal A)\), so \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)\cong\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\).*
2. *If \(\mathcal A\subseteq\mathcal M\) is a unital subalgebra of a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state \(\tau\), then \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\) is canonically ring- and rank-isomorphic to the affiliated matrix-inversion rational closure \(\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)\subseteq R_{\mathcal A}\subseteq L^0(\mathcal M)\) generated by all entries of inverses of \(\operatorname{rk}_\tau\)-full square matrices over \(\mathcal A\) (with \(D_{\mathcal A}\subseteq\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)\), and equality \(D_{\mathcal A}=\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)=R_{\mathcal A}\) whenever \(\operatorname{rk}_\tau\in\mathcal P_{\mathbb Z}(\mathcal A)\)).*

*Proof.*
For (1), suppose \(\rho\in\mathcal P_{\mathbb Z}(\mathcal A)\) satisfies \(\rho=\theta\rho_1+(1-\theta)\rho_2\) with \(0<\theta<1\) and \(\rho_1,\rho_2\in\mathcal P(\mathcal A)\).
For every \(D\in\Sigma_\rho\cap M_k(\mathcal A)\), the bounds \(0\le\rho_i(D)\le k\) and \(\theta\rho_1(D)+(1-\theta)\rho_2(D)=\rho(D)=k\) force \(\rho_1(D)=\rho_2(D)=k\), so \(\Sigma_\rho\subseteq\Sigma_{\rho_1}\cap\Sigma_{\rho_2}\).
By Schofield's extension theorem (`Li21` Theorem 8.4, as applied in [C814](../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units)), \(\rho,\rho_1,\rho_2\) extend to normalized Sylvester matrix rank functions \(\widetilde\rho,\widetilde\rho_1,\widetilde\rho_2\) on \(\mathcal A_{\Sigma_\rho}\).
By Malcolmson's fraction presentation (`Li21` Theorem 8.3; [C814](../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units)), any rectangular matrix \(Y\in M_{p,q}(\mathcal A_{\Sigma_\rho})\) has the form \(Y=\lambda_\rho(A)+\lambda_\rho(B)\lambda_\rho(D)^{-1}\lambda_\rho(C)\) with \(D\in\Sigma_\rho\cap M_k(\mathcal A)\); invertible block-triangular row and column operations over \(\mathcal A_{\Sigma_\rho}\) convert \(\lambda_\rho\bigl(\begin{smallmatrix}D&C\\-B&A\end{smallmatrix}\bigr)\) into \(\operatorname{diag}(\lambda_\rho(D),Y)\), forcing \(\widetilde\sigma(Y)=\sigma\bigl(\begin{smallmatrix}D&C\\-B&A\end{smallmatrix}\bigr)-k\) for each \(\sigma\in\{\rho,\rho_1,\rho_2\}\) and hence \(\widetilde\rho(Y)=\theta\widetilde\rho_1(Y)+(1-\theta)\widetilde\rho_2(Y)\).
For every \(y\in\mathfrak n_\rho\), nonnegativity gives \(\widetilde\rho_1(y)=\widetilde\rho_2(y)=0\), so subadditivity across matrix entries implies that \(\widetilde\rho,\widetilde\rho_1,\widetilde\rho_2\) all descend to normalized Sylvester matrix rank functions \(\overline\rho,\overline\rho_1,\overline\rho_2\) on \(\mathcal U_\rho(\mathcal A)=\mathcal A_{\Sigma_\rho}/\mathfrak n_\rho\).
Because \(\rho\) is integer-valued, \(\overline\rho\) takes integer values in \([0,1]\) on \(\mathcal U_\rho(\mathcal A)\) and is faithful, so every \(x\in\mathcal U_\rho(\mathcal A)\setminus\{0\}\) satisfies \(\overline\rho(x)=1\) and is therefore invertible in \(\mathcal U_\rho(\mathcal A)\), making \(\mathcal U_\rho(\mathcal A)\) a division ring.
On a division ring, Gaussian elimination reduces any rank-\(r\) rectangular matrix to \(\operatorname{diag}(I_r,0)\), so there is only one normalized Sylvester matrix rank function; thus \(\overline\rho_1=\overline\rho=\overline\rho_2\), and pulling back along \(\phi_\rho\) yields \(\rho_1=\rho=\rho_2\).

For (2), a square matrix \(D\in M_k(L^0(\mathcal M))\) is invertible in \(M_k(L^0(\mathcal M))\) if and only if \(\operatorname{rk}_{L^0(\mathcal M)}(D)=k\) (since faithfulness of \(\operatorname{Tr}_k\otimes\tau\) on projections forces \(\operatorname{LP}(D)=\operatorname{RP}(D)=I_k\)).
Hence \(\mathcal A\hookrightarrow L^0(\mathcal M)\) inverts \(\Sigma_{\operatorname{rk}_\tau}\) and induces a unique unital algebra homomorphism \(\psi:\mathcal A_{\Sigma_{\operatorname{rk}_\tau}}\rightarrow L^0(\mathcal M)\).
Every element \(y=\lambda(a)+\lambda(b)\lambda(D)^{-1}\lambda(c)\in\mathcal A_{\Sigma_{\operatorname{rk}_\tau}}\) (\(D\in\Sigma_{\operatorname{rk}_\tau}\cap M_k(\mathcal A)\)) evaluates to \(\psi(y)=a+bD^{-1}c\), which equals the \((1,k+2)\) entry of the inverse of the \(\operatorname{rk}_\tau\)-full block upper-triangular matrix
\[
 M=\begin{pmatrix}1&b&-a\\0&D&c\\0&0&1\end{pmatrix}\in\Sigma_{\operatorname{rk}_\tau}\cap M_{k+2}(\mathcal A),
\]
so \(\psi(\mathcal A_{\Sigma_{\operatorname{rk}_\tau}})=\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)\) (containing \(D_{\mathcal A}\) by induction on scalar inversions via bordered pivots \(\widetilde D=\bigl(\begin{smallmatrix}D&c\\-b&a\end{smallmatrix}\bigr)\)).
Identical block elimination over \(\mathcal A_{\Sigma_{\operatorname{rk}_\tau}}\) and \(L^0(\mathcal M)\) gives \(\widetilde{\operatorname{rk}}_\tau(y)=\operatorname{rk}_\tau\bigl(\begin{smallmatrix}D&c\\-b&a\end{smallmatrix}\bigr)-k=\operatorname{rk}_{L^0(\mathcal M)}(\psi(y))\), so faithfulness of \(\operatorname{rk}_{L^0(\mathcal M)}\) yields \(\ker\psi=\mathfrak n_{\operatorname{rk}_\tau}\) and \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\xrightarrow{\sim}\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)\). \(\square\)

### Definition \(\mathfrak D_3\) (Stalk-amplified KVV free NC transforms, dual free loci, and upper-triangular cotangent calculus)

Liberating KVV free noncommutative function theory from scalar matrix targets \(M_k(\mathbb C)\) produces two dual trace-free realizations coupled directly to Axiom `(A5)`:
1. **(\(\mathfrak D_{3\mathrm{a}}\)) Stalk-matrix KVV representation variety:**
   For any unital target \(\mathbb C\)-algebra \(\mathcal W\) (in particular \(\mathcal W=\mathcal U_\rho(\mathcal A)\) at \(\rho\in\mathcal P(\mathcal A)\), or \(\mathcal W=\mathcal Q_{\mathrm{fin}}(H):=\mathcal B(H)/\mathcal F(H)\)), define \(V_{\mathrm{nc}}(\mathcal A;\mathcal W):=\bigsqcup_{k\ge 1}\mathrm{Hom}_{\mathrm{alg}}(\mathcal A,M_k(\mathcal W))\).
   Whenever \(\rho\) is faithful on \(\mathcal A\) (such as \(\rho=\operatorname{rk}_\tau\) on \(\mathbb CV_*\)), \(V_{\mathrm{nc}}(\mathcal A;\mathcal U_\rho(\mathcal A))\) contains the faithful stalk point \(\phi_\rho\) at \(k=1\) and its full \(\mathrm{GL}_k(\mathcal U_\rho(\mathcal A))\)-similarity and direct-sum tower across all \(k\ge 1\), turning every \(a\in\mathcal A\) (and \(r\in\mathcal U_\rho(\mathcal A)\) on its nonsingular domain) into a multiplicative, direct-sum-preserving, similarity-equivariant KVV free noncommutative function \(\widehat r_\rho\).
2. **(\(\mathfrak D_{3\mathrm{b}}\)) Projective-dual pencil free locus and stalk resolvent:**
   Over the pure complex matrix tower \(\mathbf M(n)=\bigsqcup_{k\ge 1}M_k(\mathbb C)^{n+1}\), each \(\rho\in\mathcal P(\mathcal A)\) cuts out the **\(\rho\)-free locus** \(\mathcal Z_\rho(X):=\bigsqcup_{k\ge 1}\{\Lambda\in M_k(\mathbb C)^{n+1}:\rho(L_X(\Lambda))<k\}\), on whose KVV fully matricial complement \(\Omega_\rho(X)=\mathbf M(n)\setminus\mathcal Z_\rho(X)\) the **stalk resolvent** \(\mathbf R_\rho^{(k)}(\Lambda):=\phi_\rho(L_X(\Lambda))^{-1}\in M_k(\mathcal U_\rho(\mathcal A))\) is an exact KVV free NC function satisfying \(\mathbf R_\rho\bigl(\begin{smallmatrix}\Lambda_1&\Xi\\0&\Lambda_2\end{smallmatrix}\bigr)_{1,2}=-\mathbf R_\rho(\Lambda_1)\phi_\rho(L_X(\Xi))\mathbf R_\rho(\Lambda_2)\).

<a id="proposition-kvv-cotangent-identification"></a>
**Proposition 2 (Exact identification of KVV upper-triangular difference-differential tangents with \(\Omega^1(\mathcal A)\)).**
Let \(\mathcal A=\mathcal A_{\mathrm{free}}/\mathcal I\) be a presented unital \(\mathbb C\)-algebra (with \(\mathcal A_{\mathrm{free}}=\mathbb C\langle x_1,\dots,x_n\rangle\) or \(\mathbb CF_n\)), let \(\mathcal W\) be any unital \(\mathbb C\)-algebra, and let \(\pi_1\in\mathrm{Hom}_{\mathrm{alg}}(\mathcal A,M_{k_1}(\mathcal W))\) and \(\pi_2\in\mathrm{Hom}_{\mathrm{alg}}(\mathcal A,M_{k_2}(\mathcal W))\).
The space \(T_{(\pi_1,\pi_2)}V_{\mathrm{nc}}(\mathcal A;\mathcal W)\) of off-diagonal maps \(\bar D:\mathcal A\rightarrow M_{k_1,k_2}(\mathcal W)\) for which \(a\mapsto\bigl(\begin{smallmatrix}\pi_1(a)&\bar D(a)\\0&\pi_2(a)\end{smallmatrix}\bigr)\) lies in \(V_{\mathrm{nc},k_1+k_2}(\mathcal A;\mathcal W)\) (the domain of KVV first-order difference-differential evaluation \(\Delta F(\pi_1,\pi_2)\)) is canonically isomorphic via \(\Omega^1(\mathcal A)=\ker(m:\mathcal A\otimes_{\mathbb C}\mathcal A\rightarrow\mathcal A)\) to
\[
 T_{(\pi_1,\pi_2)}V_{\mathrm{nc}}(\mathcal A;\mathcal W)
 \;\cong\;
 \mathrm{Der}_{\mathbb C}\bigl(\mathcal A,\,M_{k_1,k_2}(\mathcal W)_{(\pi_1,\pi_2)}\bigr)
 \;\cong\;
 \mathrm{Hom}_{\mathcal A\text{-}\mathcal A}\bigl(\Omega^1(\mathcal A),\,M_{k_1,k_2}(\mathcal W)_{(\pi_1,\pi_2)}\bigr),
\]
cut out inside generator tuples \((E_1,\dots,E_n)\in M_{k_1,k_2}(\mathcal W)^n\) precisely by vanishing on the Fox conormal image \(d_{\mathrm{Fox}}(\mathcal I/\mathcal I^2)\) of Axiom `(A5)`.
In particular, taking \(\mathcal W=\mathcal Q_{\mathrm{fin}}(H)=\mathcal B(H)/\mathcal F(H)\) and \(\pi_1=\pi_2=\bar\rho:\mathcal A^{\mathrm{op}}\rightarrow\mathcal Q_{\mathrm{fin}}(H)\) (\(a\mapsto\rho_a+\mathcal F(H)\)) identifies unipotent upper-triangular self-intertwiners \(\bigl(\begin{smallmatrix}1&\bar T\\0&1\end{smallmatrix}\bigr)\) of \(\bar\rho\oplus\bar\rho\) with local-commutation operators \(\{T\in\mathcal B(H):[\rho_a,T]\in\mathcal F(H)\ \forall a\in\mathcal A\}\) ([C131 v4](../claims/Yin_C_A0131_v4.md#statement)).

*Proof.*
For any \(\mathbb C\)-linear map \(D:\mathcal A_{\mathrm{free}}\rightarrow M_{k_1,k_2}(\mathcal W)\), block matrix multiplication shows that \(\Pi_D(f):=\bigl(\begin{smallmatrix}\pi_1(\bar f)&D(f)\\0&\pi_2(\bar f)\end{smallmatrix}\bigr)\) is a unital \(\mathbb C\)-algebra homomorphism if and only if \(D(1)=0\) and \(D(fg)=\pi_1(\bar f)D(g)+D(f)\pi_2(\bar g)\) for all \(f,g\in\mathcal A_{\mathrm{free}}\) (uniquely determined by \(E_j=D(x_j)\), with \(D(x_j^{-1})=-\pi_1(\bar x_j)^{-1}E_j\pi_2(\bar x_j)^{-1}\) when \(\mathcal A_{\mathrm{free}}=\mathbb CF_n\)).
Because \(D(\mathcal I^2)\subseteq\pi_1(\overline{\mathcal I})D(\mathcal I)+D(\mathcal I)\pi_2(\overline{\mathcal I})=0\), \(\Pi_D\) descends to \(\mathcal A=\mathcal A_{\mathrm{free}}/\mathcal I\) if and only if \(D\) annihilates \(\mathcal I/\mathcal I^2\), which by the universal derivation \(d:\mathcal A\rightarrow\Omega^1(\mathcal A)\) (\(d(a)=a\otimes 1-1\otimes a\)) and right exactness of \(\mathcal I/\mathcal I^2\xrightarrow{d_{\mathrm{Fox}}}\Omega^1(\mathcal A_{\mathrm{free}})\otimes_{\mathcal A_{\mathrm{free}}^e}\mathcal A^e\rightarrow\Omega^1(\mathcal A)\rightarrow 0\) gives the stated \(\mathcal A\)-bimodule isomorphism.
At \(\mathcal W=\mathcal Q_{\mathrm{fin}}(H)\) and \(\pi_1=\pi_2=\bar\rho\), \(\bigl(\begin{smallmatrix}1&\bar T\\0&1\end{smallmatrix}\bigr)\bigl(\begin{smallmatrix}\bar\rho_a&0\\0&\bar\rho_a\end{smallmatrix}\bigr)\bigl(\begin{smallmatrix}1&-\bar T\\0&1\end{smallmatrix}\bigr)=\bigl(\begin{smallmatrix}\bar\rho_a&\bar T\bar\rho_a-\bar\rho_a\bar T\\0&\bar\rho_a\end{smallmatrix}\bigr)\), whose \((1,2)\) entry vanishes in \(\mathcal Q_{\mathrm{fin}}(H)\) if and only if \([\rho_a,T]\in\mathcal F(H)\). \(\square\)

### Definition \(\mathfrak D_4\) (Four-layer tracial unification and `(A1)`/`(A2)` \(2\times 2\) calibrations)

Combining \(\mathfrak D_1\)–\(\mathfrak D_3\) with \(\mathbb E_k:=\mathrm{id}_{M_k(\mathbb C)}\otimes\tau:M_k(\mathcal M)\rightarrow M_k(\mathbb C)\) (where \(\operatorname{Tr}_k\) is the usual trace on \(M_k(\mathbb C)\), \(\operatorname{Tr}_k(I_k)=k\)) yields the four-layer architecture for [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract):
1. **Base spectrum:** Compact convex Berkovich–Sylvester spectrum \(\mathcal P(\mathcal A)\) containing \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\).
2. **Rational-closure sheaf and KVV free functions:** Universal stalk bundle \(\{\phi_\rho:\mathcal A\rightarrow\mathcal U_\rho(\mathcal A)\}_{\rho\in\mathcal P(\mathcal A)}\) with \(V_{\mathrm{nc}}(\mathcal A;\mathcal U_\rho(\mathcal A))\), dual free loci \(\mathcal Z_\rho(X)\subset\mathbf M(n)\), and stalk resolvents \(\mathbf R_\rho^{(k)}(\Lambda)\in M_k(\mathcal U_\rho(\mathcal A))\).
3. **KVV tangent/cotangent calculus:** Upper-triangular tangent functor \(T_{(\pi_1,\pi_2)}V_{\mathrm{nc}}(\mathcal A;\mathcal W)\cong\mathrm{Hom}_{\mathcal A^e}(\Omega^1(\mathcal A),M_{k_1,k_2}(\mathcal W))\).
4. **Tracial resolvent–potential–kernel enhancement and exact \(2\times 2\) gauge/fiber boundaries:**
   - *Gauge calibration for `(A1)`:* Contravariant pullback under any invertible generator change \(X\mapsto TX\) (\(T\in\mathrm{GL}_n(\mathbb C)\)) leaves \(L_X(\Lambda)\in M_k(\mathcal M)\) identical, giving full \(\mathrm{GL}_n(\mathbb C)\) generator symmetry across all layers.
     Under auxiliary similarity \(\Lambda\mapsto S\Lambda S^{-1}\) (\(S\in\mathrm{GL}_k(\mathbb C)\)), algebraic/stalk invariants and injective-locus \(\mathcal P_\tau(\Lambda)\) (\(\nu_\tau(\Lambda)=0\), by Fuglede–Kadison multiplicativity against boundedly invertible \(S\otimes 1\)) are \(\mathrm{GL}_k(\mathbb C)\)-invariant, whereas on singular non-normal pencils such as \(e_{12}\) and \(2e_{12}=\operatorname{diag}(2,1)e_{12}\operatorname{diag}(1/2,1)\in M_2(\mathbb C)\) (\(\nu_\tau=1\)), fixed-Euclidean-metric potentials give \(\mathcal P_\tau(e_{12})=0\ne\log 2=\mathcal P_\tau(2e_{12})\), confirming that fixed-metric analytic quantities carry \(U(k)\)-unitary covariance and upgrade to full \(\mathrm{GL}_k(\mathbb C)\) covariance by transporting the Hermitian metric \((S,G)\mapsto(S\Lambda S^{-1},(S^{-1})^*GS^{-1})\).
   - *Fiber calibration for `(A2)`:* On a single commutative point, \(L=\operatorname{diag}(2,0)\in M_2(\mathbb C)\) satisfies \(\mathcal P_\tau(L)=\operatorname{Tr}_2(f(|L|))=\log 2\ne 0=f(|\det L|)\), confirming that commutative fiber disintegration integrates the positive-singular-value sum \(\operatorname{Tr}_k(f(|L_z(\Lambda)|))=\sum_{\sigma_i(L_z(\Lambda))>0}\log\sigma_i(L_z(\Lambda))\), which equals \(\log|\det L_z(\Lambda)|\) on the full-rank regime \(\nu_\tau(\Lambda)=0\).

<a id="candidate-definitions"></a>
## Concrete tracial matrix-tower realizations, Chebyshev vacuum recovery, and \(\mathrm{BS}(1,2)\) / \(G_{\mathrm{sc}}\) verification

At the marked tracial point \(\operatorname{rk}_\tau\in\mathcal P(\mathcal A)\), three concrete complex-matrix-tower realizations accompany \(\mathfrak D_4\) on every finitely generated tracial \(*\)-algebra \((\mathcal A,X,\tau)\).

### Realization I: Filtered level-shifting GNS endomorphism tower, Hankel curvature, and Chebyshev vacuum recovery

Filter \(\mathcal A\Omega\subseteq H=L^2(\mathcal M,\tau)\) symmetrically by total \(*\)-word degree in \(X\):
\[
 H_0=\mathbb C\Omega\subseteq H_1\subseteq H_2\subseteq\cdots\subseteq\bigcup_{r=0}^\infty H_r=\mathcal A\Omega,
 \qquad
 d_r:=\dim_{\mathbb C}H_r<\infty,
\]
with orthogonal projections \(P_r:H\twoheadrightarrow H_r\).
Define the filtered rectangular complex matrix tower \(\mathcal E_\bullet(H_\bullet)=\bigcup_{s\ge 0}\mathcal E_s(H_\bullet)\) of coherent blocks \(T^{(r+s,r)}\in M_{d_{r+s},d_r}(\mathbb C)\) under shifted composition \((T\star S)^{(r+s+t,r)}=T^{(r+s+t,r+t)}S^{(r+t,r)}\); then \(\Upsilon_X:\mathcal A\hookrightarrow\mathcal E_\bullet(H_\bullet)\), \(\Upsilon_X(a)^{(r+s,r)}:=P_{r+s}a|_{H_r}\) (\(a\in\mathcal A_{\le s}\)), is an **exact injective filtered algebra homomorphism** on every \((\mathcal A,X,\tau)\), including \(\mathbb CV_*\), and its diagonal compressions \(\Phi_r(a):=P_r a P_r|_{H_r}\in\mathrm{UCP}(\mathcal A,M_{d_r}(\mathbb C))\) have boundary-shell Hankel defect \(\mathcal K_r(a,b)=(P_{H_{r+s}\ominus H_r}a|_{H_r})^*(P_{H_{r+s}\ominus H_r}b|_{H_r})\in M_{d_r}(\mathbb C)_+\).

<a id="proposition-chebyshev-gns-vacuum-recovery"></a>
**Proposition 3 (Universal Chebyshev diagonal vacuum recovery of \(\Pi_\tau^{(k)}(\Lambda)\) and the \(F_2\) trace/infrared dichotomy).**
Let \((\mathcal A,X,\tau)\) be any finitely generated tracial \(*\)-algebra, let \(L=L_X(\Lambda)\in M_k(\mathcal A)\) be any affine pencil with naive ball compression \(L_r:=(I_k\otimes P_r)L(I_k\otimes P_r)\in M_k(\mathcal B(H_r))\), and write \(\mathbb E_{k,0}:=\mathrm{id}_{M_k(\mathbb C)}\otimes\langle\,\cdot\,\Omega,\Omega\rangle:M_k(\mathcal B(H_r))\rightarrow M_k(\mathbb C)\).
1. *Exact order-\(r\) vacuum moment matching:* For every integer \(0\le m\le r\), \(\mathbb E_{k,0}((L_r^*L_r)^m)=\mathbb E_k((L^*L)^m)\in M_k(\mathbb C)\).
2. *Exponential Chebyshev resolvent bound and self-energy-free kernel-shadow recovery:* For all \(r\ge 1\) and \(0<\varepsilon\le\|L\|_{\mathrm{op}}\) (with zero convention at \(L=0\)),
   \[
    \Bigl\|\mathbb E_{k,0}\Bigl(\varepsilon^2\bigl(L_r^*L_r+\varepsilon^2 I\bigr)^{-1}\Bigr)-\mathcal W_{\tau,\varepsilon}^{(k)}(\Lambda)\Bigr\|_{M_k(\mathbb C)}
    \;\le\;
    4\exp\!\left(-\frac{(r+1)\varepsilon}{\sqrt{2}\|L\|_{\mathrm{op}}}\right).
   \]
   Consequently, along **every** diagonal schedule \(\varepsilon_r\downarrow 0\) satisfying \(r\varepsilon_r\rightarrow\infty\), \(\lim_{r\rightarrow\infty}\mathbb E_{k,0}(\varepsilon_r^2(L_r^*L_r+\varepsilon_r^2 I)^{-1})=\Pi_\tau^{(k)}(\Lambda)\in M_k(\mathbb C)_+\) unconditionally without boundary self-energy \(\Sigma_{r,\varepsilon}\).
3. *Sharp failure boundaries on \(F_2=\langle x_1,x_2\rangle\):*
   - *Uniform-trace distortion:* For \(A=x_1+x_1^{-1}+x_2+x_2^{-1}\) and \(L=2-A\), \(d_r=|B_r|=2\cdot 3^r-1\) and \(|S_r|=4\cdot 3^{r-1}\) give \(\|L_r\delta_g\|_2^2=8\) on \(B_{r-1}\) and \(5\) on \(S_r\), so \(\lim_{r\rightarrow\infty}\operatorname{tr}_{d_r}(L_r^*L_r)=\frac{1}{3}\cdot 8+\frac{2}{3}\cdot 5=6\ne 8=\tau_{F_2}(L^*L)\).
   - *Non-commutativity of \(\varepsilon\downarrow 0\) before \(r\rightarrow\infty\):* For \(A\) itself, \(\Pi_{\tau_{F_2}}^{(1)}(A)=0\), yet every even ball \(B_{2q}\) carries the radial alternating kernel vector \(\psi_q=\sum_{m=0}^q(-3)^{-m}\mathbf 1_{S_{2m}}\in\ker A_{2q}\) with \(\langle\pi_{\ker A_{2q}}\Omega,\Omega\rangle\ge\|\psi_q\|_2^{-2}=(1+\frac{4}{3}q)^{-1}>0\).
   - *Infrared logarithmic-potential barrier:* Because \(\int_0^{\varepsilon_r}u^{-1}\,\mathrm du=\infty\) in the `(A4)` radial integral below, order-\(r\) polynomial matching alone does not force \(\mathcal P_\tau(\Lambda)\) convergence without near-zero singular-value control on \((0,\varepsilon_r)\) or retention of the exact boundary self-energy \(\Sigma_{r,\varepsilon}\).

*Proof.*
Because \(H_s\) is defined symmetrically in \(X\) and \(X^*\), both \(L\) and \(L^*\) map \(\mathbb C^k\otimes H_s\) into \(\mathbb C^k\otimes H_{s+1}\), so \(L_r|_{\mathbb C^k\otimes H_s}=L|_{\mathbb C^k\otimes H_s}\) and \(L_r^*|_{\mathbb C^k\otimes H_s}=L^*|_{\mathbb C^k\otimes H_s}\) whenever \(0\le s\le r-1\).
For any \(v\in\mathbb C^k\), writing \(\langle(L_r^*L_r)^{2q}(v\otimes\Omega),v\otimes\Omega\rangle=\|(L_r^*L_r)^q(v\otimes\Omega)\|_2^2\) (\(2q\le r\)) and \(\langle(L_r^*L_r)^{2q+1}(v\otimes\Omega),v\otimes\Omega\rangle=\|L_r(L_r^*L_r)^q(v\otimes\Omega)\|_2^2\) (\(2q+1\le r\)) matches \(\langle(L^*L)^m(v\otimes\Omega),v\otimes\Omega\rangle\) for all \(0\le m\le r\), proving (1) by polarization.
For (2), set \(M=\|L\|_{\mathrm{op}}^2>0\), so \(\sigma(L_r^*L_r),\sigma(L^*L)\subseteq[0,M]\).
Mapping \(x=\frac{M}{2}(1+t)\) (\(t\in[-1,1]\)) writes \(g_\varepsilon(x)=\varepsilon^2/(x+\varepsilon^2)=\delta/(t+a)\) with \(\delta=2\varepsilon^2/M\) and \(a=1+\delta\).
Truncating the Chebyshev series \(\delta(t+a)^{-1}=\delta(a^2-1)^{-1/2}(1+2\sum_{m=1}^\infty(-q)^m T_m(t))\) (\(q=a-\sqrt{a^2-1}\in(0,1)\)) at degree \(r\) gives a degree-\(r\) polynomial \(p_{r,\varepsilon}\) with \(\|g_\varepsilon-p_{r,\varepsilon}\|_{L^\infty([0,M])}\le\frac{2\delta q^{r+1}}{\sqrt{a^2-1}(1-q)}=(1+\sqrt{\frac{a-1}{a+1}})q^{r+1}\le 2q^{r+1}\).
For \(0<\varepsilon\le\sqrt M\) (\(\delta\le 2\)), \(1-q=\frac{2\sqrt\delta}{\sqrt{2+\delta}+\sqrt\delta}\ge\frac{1}{2}\sqrt\delta=\frac{\varepsilon}{\sqrt{2M}}\), whence \(q\le\exp(-\varepsilon/\sqrt{2M})\); applying contractivity of the UCP maps \(\mathbb E_{k,0}\) and \(\mathbb E_k\) plus (1) yields the stated bound and diagonal limit.
In (3), direct neighbor counts on \(B_r\) give \(6\) versus \(8\), and \((A_{2q}\psi_q)(g)=0\) holds on \(S_{2m}\) identically while on \(S_{2m-1}\) (\(1\le m\le q\)) the unique parent in \(S_{2m-2}\) and three children in \(S_{2m}\) sum to \((-3)^{-(m-1)}+3(-3)^{-m}=0\), with \(\|\psi_q\|_2^2=1+\sum_{m=1}^q 9^{-m}\cdot 4\cdot 3^{2m-1}=1+\frac{4}{3}q\). \(\square\)

### Realization II: Partial-trace resolvent–potential–kernel NC package and three-tier joint spectrum

For \(\Lambda=(A_0,A_1,\dots,A_n)\in M_k(\mathbb C)^{n+1}\), \(L_X(\Lambda)=A_0\otimes 1+\sum_{j=1}^n A_j\otimes x_j\in M_k(\mathcal A)\), and \(\varepsilon>0\), define the \(M_k(\mathbb C)\)-valued KVV NC functions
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
 \Sigma_{\mathrm{aff}}(X;\tau)=\mathcal Z_{\operatorname{rk}_\tau}(X)\;\subseteq\;\Sigma_{\mathrm{pot}}(X;\tau)\;\subseteq\;\Sigma_{\mathrm{op}}(X;\mathcal M)\;\subseteq\;\mathbf M(n),
\]
where \(\Sigma_{\mathrm{aff}}(X;\tau)=\{\Lambda:\Pi_\tau^{(k)}(\Lambda)\ne 0\}\) is the affiliated kernel free locus, \(\Sigma_{\mathrm{pot}}(X;\tau)=\{\Lambda:\nu_\tau(\Lambda)>0\text{ or }\mathcal P_\tau(\Lambda)=-\infty\}\) is the potential-singular locus, and \(\Sigma_{\mathrm{op}}(X;\mathcal M)=\{\Lambda:L_X(\Lambda)\notin\mathrm{GL}(M_k(\mathcal M))\}\) is the bounded operator spectrum.

### Realization III: Kernel-corner completely positive maps and explicit \(\mathrm{BS}(1,2)\) / \(G_{\mathrm{sc}}\) verification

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
whose top-left \(3\times 3\) block \(Q\) is invertible with Schur complement \(-(tbt^{-1}-b^2)\), cutting out \(\mathcal P(\mathbb C[\mathrm{BS}(1,2)])=\{\rho\in\mathcal P(\mathbb CF_2):\rho(L_{\mathrm{BS}}^{(4)}(b,t))=3\}\).
In \(M_4(\mathcal N(G))\), \(\ker L_{\mathrm{BS}}^{(4)}(b,t)\) is the free rank-\(1\) right \(\mathcal N(G)\)-module generated by \(\xi=(-t^{-1}b^2,-t^{-1},-b,1)^\top\in(\mathbb CG)^4\) with \(\xi^*\xi=4\cdot 1\), giving the exact group-ring orthogonal projection
\[
 \pi_{\ker L_{\mathrm{BS}}^{(4)}(b,t)}=\frac{1}{4}\xi\xi^*=\frac{1}{4}\begin{pmatrix}1&b&t^{-1}b&-t^{-1}b^2\\b^{-1}&1&t^{-1}b^{-1}&-t^{-1}\\b^{-1}t&bt&1&-b\\-tb^{-1}&-t&-b^{-1}&1\end{pmatrix}\in M_4(\mathbb CG),
\]
whence \(\Pi_{\tau_G}^{(4)}(\Lambda_{\mathrm{BS}})=\frac{1}{4}I_4\in M_4(\mathbb C)_+\) and \(\nu_{\tau_G}(\Lambda_{\mathrm{BS}})=\operatorname{Tr}_4(\frac{1}{4}I_4)=1\) symmetrically on both \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\).

## Versions and consumers

- Extends [v1](Yin_L_A0110_v1.md) and [v2](Yin_L_A0110_v2.md) with the \(2\times 2\) `(A1)`/`(A2)` calibrations and Proposition 3 (universal Chebyshev diagonal vacuum recovery of \(\Pi_\tau^{(k)}(\Lambda)\) and the \(F_2\) \(6\)-versus-\(8\) uniform-trace / infrared dichotomy), serving as the primary reference for [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#flexible-milestones) and [Yin_S_A0050](../strategies/Yin_S_A0050.md#route)–[Yin_S_A0053](../strategies/Yin_S_A0053.md#route).
- Modifies no existing Claim assessments or other Task contracts.
