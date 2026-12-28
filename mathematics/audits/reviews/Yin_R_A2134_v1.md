---
author: Yin
---

# Initial independent review of amenable covolume bounds, Hopf-square and hyperbolic fiber bridges, and torsion-free resolvent conductance

## C2165 v1 finding

At 2026-12-28T06:24 UTC an isolated independent reviewer inspected for Yin the full statement, argument, and declared dependencies of [C2165 v1](../../claims/Yin_C_A2165_v1.md#decision-initial) against [A0002 v2](../../tasks/Yin_T_A0002_v2.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
Automatic conversation-memory loading, proposer deliberation, and unrequested coordination checks were excluded under the isolated review boundary.

All main assertions (1)--(4), well-definedness of the intrinsic Steinitz minor norm \(m_{\mathcal O}(L)\), equality on \(\mathbb Z/2\mathbb Z\), and the countermodel separations against [C771](../../claims/Yin_C_A0771_v1.md#statement) and [C1135](../../claims/Yin_C_A1135_v1.md#statement) are mathematically true.
In Part 1, unimodular completion of a primitive kernel basis, Schur complementation of \(U^{\mathsf T}U\) in \(E^{\mathsf T}E\), and restriction of \(T_F^*T_F=P_F x^*x P_F\) to \(\ker_{\mathbb R}(T_F)^\perp\) establish (1) across all boundary ranks \(d=0\) and \(k=0\).
In Part 2, conjugation invariance of the full set of \(D\) embeddings of \(K\) makes the Hermitian inner product on \(\Psi_{E_0}(K[E_0])\) real with \(\det(\Omega^*\Omega)=|\Delta_K|\), generalized Hölder across the \(D\) embeddings establishes (6) for arbitrary nonzero fractional ideals \(\mathfrak a\), left Følner invariance cancels the zero-atom term \((k_F/|F|)\log\varepsilon\) in (7), and positive-operator domination \(Q_F\le P_F(1-\pi'_\sigma)P_F\) and \(Q'_F\le P_{SF}\pi_\sigma P_{SF}\) gives \(L^1\) diagonal convergence to \(1-r\) and \(r\) in (8).
In Part 3, orthogonal spectral decomposition \(\pi_B+\pi_Z=I\) proves (3), while lifting \(\bar v_0\in\bar K_l(F)\) with \(Z\bar v_0\in\operatorname{im}_{\mathbb F_l}(B|_F\bmod l)\) modulo \(l^2\) and rank--nullity establish (4) together with \(0\in\sigma_{C_r^*(H)}(B+Z)\) on torsion-free amenable groups.

Two local defects prevent adopting `proved` on `v1` directly:
1. In the comparison paragraph for the prime-image countermodel of [C771](../../claims/Yin_C_A0771_v1.md#the-finite-sum-and-primeness), `v1` states that \(d_0^*d_0\) is supported on the single fiber \(X_0\cong\mathbb T^6\) and equals \(7|f_0|^2\cdot\frac{1}{7}J_7\) there.
   In [C771](../../claims/Yin_C_A0771_v1.md#the-subtori-and-the-group-trace), \(X=\bigcup_{k\in H}X_k\) consists of eight subtori of measure \(1/8\) each, and \(d_0 d_0^*=7\rho(f_0 f_0^*)\) from [C771 (8)](../../claims/Yin_C_A0771_v1.md#the-finite-sum-and-primeness) has one nonzero eigenvalue \(7|f_0(k\chi)|^2\) out of eight on every subtorus \(X_k\) (whereas support on \(X_0\) alone would give rank \(1/64\) instead of \(1/8\)), while on \(X_0\) itself \(\rho_\chi(d_0^*d_0)\) carries monomial phases \(\chi(g_k^2)\) unitarily conjugate to \(\frac{1}{7}J_7\).
   Routing the spectral measure directly through \(d_0 d_0^*=7\rho(f_0 f_0^*)\) and tracial equality of the positive singular laws of \(d_0\) and \(d_0^*\) establishes \(\mathcal P_\tau(d_0)=\frac{1}{16}\log 7<\frac{1}{2}h(1/8)\) cleanly.
2. Two prose citations target the nonexistent anchor `#amenable-limits` in [C1092](../../claims/Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) instead of `#densities-of-finite-solutions-and-outputs`, and the final Baum--Connes trace-integrality citation to [C1098](../../claims/Yin_C_A1098_v1.md#projections-and-finite-sets-of-cosets) should point to `#projections-and-finite-sets-of-cosets` rather than `#the-two-parity-supports`.

## C2166 v1 finding

At 2026-12-28T06:24 UTC the same isolated independent reviewer inspected for Yin the full statement, argument, and eleven declared dependencies of [C2166 v1](../../claims/Yin_C_A2166_v1.md#decision-initial) against [A0004 v2](../../tasks/Yin_T_A0004_v2.md#contract), [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract), and [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).

All four numbered conclusions (1)--(4) are mathematically valid (with \(H_p\) countable in Part 2).
In Part 1, measure-continuous affiliated extensions via [C836 (1)](../../claims/Yin_C_A0836_v1.md#inclusions), cancellation of the constant first column in \((\Delta(\tilde v)-\iota_1(\tilde v))\gamma=0\), conditional expectation \(\mathbb E_{G_\Delta}[\iota_1(X)\iota_2(Y)]=\Delta(X\odot Y)\), and affiliated invertibility of \(p\odot(1-p)\) via [C935 (3)](../../claims/Yin_C_A0935_v1.md#a-torsion-free-group) are verified.
In Part 2, torsion-freeness and finite-presentability preservation of \(\widehat C_h=(C_h\times C_h)/\langle(z,z)\rangle\), untwisted diagonal embedding \(\delta_p(H_p)\), opposite-phase cocycle cancellation on \(D_0\delta_h=\delta_h\otimes\delta_h\), contravariant lift \(W_{\tilde g}^{(\pm t)}\) to \(C_h\), and circular Gaussian rotation equations (5)--(8) of [C935](../../claims/Yin_C_A0935_v1.md#rotating-an-independent-copy) are verified by hand.
In Part 3, nonvanishing \(\tau_{P*\mathbb Z}(g_{12}g_{12}^*)=\theta(1-\theta)>0\), closable derivation extension via [C923 (1)](../../claims/Yin_C_A0923_v1.md#statement) yielding (3), and unitriangular Schur factorization yielding (4) are verified.

Four interface and quantifier repairs are required in `v2` before `proved` adoption:
1. Line 78 invokes [C137 (2)](../../claims/Yin_C_A0137_v1.md#single-vector-vanishing-and-equation-1) directly on an arbitrary countable group \(G\), whereas `C137` requires a finitely generated marked group; the proof must first pass to the finitely generated subgroup \(G_0\le G\) generated by the finite supports of the \(\mathbb C[G]\)-entries in a relative-inverse expression for \(u\in R_G\) (and pad \(K_0\) with a zero column when \(M=1\) so \(M-1\ge1\)).
2. Part 2's statement omits `"countable"` on \(H_p\), which is required when invoking the countable almost-sure Gaussian column intersections of [C935](../../claims/Yin_C_A0935_v1.md#rotating-an-independent-copy).
3. Line 116 and the dependency table cite [C157 v2](../../claims/Yin_C_A0157_v2.md#statement) for the equivalence between integer complex matrix ranks and skew-field division closure \(D_{H_p}=R_{H_p}\), which is absent from `C157 v2`; the actual audited project sources are [MSY23 U005](../literature/MSY23/Yin_U005.md#theorem-525-the-complete-equivalence) (Theorem 5.25) and [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected).
4. Line 148 writes \(x_e\in C_r^*(P)_+\cap D_P\), whereas [C414 (3)](../../claims/Yin_C_A0414_v1.md#the-spectral-tests) and [C2101 (1)](../../claims/Yin_C_A2101_v1.md#the-factors) only establish affiliated invertibility of \(T^*T+R^*R\) and hence \(x_e\in\mathcal N(P)_+\cap D_P\), which suffices for \(h=\pi_{\ker x_e}\in\mathcal N(P)\cap R_P=\mathcal N(P)\cap D_P\).

## C2167 v1 finding

At 2026-12-28T06:24 UTC the isolated independent reviewer inspected for Yin the full statement, argument, and declared dependencies of [C2167 v1](../../claims/Yin_C_A2167_v1.md#decision-initial) against [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

Part 1 ((1)--(3)) and Part 2's noncommutative Hausdorff--Young inequality (4), cap-optimizer anti-concentration bound (5), and unbounded scale sequence \(S_n\to\infty\) are verified with zero mathematical gaps, noting only that (1) should be written as \(-\tau_G\log D\le\int_0^\infty\widetilde\psi(s)\,ds\le-\tau_G\log D+\log 2\) in \([0,+\infty]\) to avoid \((+\infty)+(-\infty)\) when \(\tau_G\log D=-\infty\), and that reality of \(u_c(g)\in\mathbb R\) follows from \(L\in M_{m,m+1}(\mathbb Z[G])\).

However, `proved` adoption of `v1` is rejected because of a quantifier-reversal defect and conditional counterexample in the final multi-layer carry-erasure clause of Part 2, together with an unverified historical attribution:
1. Line 131 applies [C1323 (2)--(3)](../../claims/Yin_C_A1323_v1.md#the-two-determinant-questions) with accuracy \(\varepsilon=\frac{1}{2}M^{-r_0}\) (\(r_0\ge1\)) depending on \(M\), whereas `C1323 (2)` proves \(\forall\varepsilon>0\,\exists M_0(\varepsilon)\,\forall M\ge M_0(\varepsilon),\ \inf_{L,u,c}M^{-2L}\|x\|_2<\varepsilon\) (with Trotter and range-rounding errors of order \(O(M^{-1})\)).
   Moreover, whenever a torsion-free group \(G\ne\{e\}\) admits an injective pair \((b^{(0)},B^{(0)})\) with \(\tau_G\log(y_0^*y_0)=-\infty\), setting \(b=\binom{1}{b^{(0)}}\) and \(B=\operatorname{diag}(2,2B^{(0)})\) satisfies every hypothesis of Part 2 while refuting \(\|b\,u^*u+M^{2L-1}Bc\|_2<\frac{1}{2}M^{2L-r_0}\) for \(r_0=3+\lceil\log_3(1+\|b^{(0)}\|_{\mathrm{op}})\rceil\) and every \(M\ge3\), because the first coordinate forces \(c_1\in\mathbb Z[G]\setminus\{0\}\) and the denominator-\(M\) defect \(-\frac{2}{M}(b^{(0)}c_1-B^{(0)}c')\) has \(\ell^2\)-norm at least \(2/M\).
   Applying `C1323 (2)` at fixed \(\varepsilon=1/4\) validly yields \(\|x\|_{\ell^2(G)^k}<\frac{1}{4}M^{2L}\) (\(r_0=0\)), which erases balanced base-\(M\) layer \(2L\) and above (\(d_{g,a}^{(j)}=0\) for all \(j\ge 2L\)) across all \(M\ge3\).
2. Line 110 attributes (4) to Kunze (1958) without a checked primary-source locator in `references.bib` or a pending entry in `mathematics/maintenance.md`, although the local Hadamard three-lines proof on lines 111--122 is completely self-contained.

## Review relationships

| Review | Relationship |
| --- | --- |
| [C2165 v1 finding](#c2165-v1-finding) | independently reviewed |
| [C2166 v1 finding](#c2166-v1-finding) | independently reviewed |
| [C2167 v1 finding](#c2167-v1-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [C2165 v1 finding](#c2165-v1-finding) | [C2165 v1 statement](../../claims/Yin_C_A2165_v1.md#statement) | Verification of (1)--(4), Steinitz minor norm invariance, equality on \(\mathbb Z/2\mathbb Z\), and countermodel separations. |
| [C2165 v1 finding](#c2165-v1-finding) | [C2165 v1 argument](../../claims/Yin_C_A2165_v1.md#argument) | Verification of (1)--(9) and identification of the C771 subtorus wording defect on line 177 and broken prose anchors to C1092. |
| [C2166 v1 finding](#c2166-v1-finding) | [C2166 v1 statement](../../claims/Yin_C_A2166_v1.md#statement) | Verification of (1)--(4) and identification of the omitted countability quantifier on \(H_p\) in Part 2. |
| [C2166 v1 finding](#c2166-v1-finding) | [C2166 v1 argument](../../claims/Yin_C_A2166_v1.md#argument) | Verification of all core proofs and identification of the C137 finite-support subgroup step, C157 v2 dependency mismatch, and \(\mathcal N(P)_+\) membership of \(x_e\). |
| [C2167 v1 finding](#c2167-v1-finding) | [C2167 v1 statement](../../claims/Yin_C_A2167_v1.md#statement) | Verification of Part 1 ((1)--(3)) and Part 2 ((4)--(5)) and refutation of the \(r_0\ge 2\) multi-layer carry-erasure clause for general \(B\ne 0\). |
| [C2167 v1 finding](#c2167-v1-finding) | [C2167 v1 argument](../../claims/Yin_C_A2167_v1.md#argument) | Verification of Freiman conductance, bilinear polarization, and Hadamard three-lines interpolation, and identification of the line 131 quantifier reversal and unverified Kunze attribution. |
