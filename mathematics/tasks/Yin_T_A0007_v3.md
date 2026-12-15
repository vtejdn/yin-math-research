---
author: Yin
---
# Does Lück's integral determinant bound hold for all hyperlinear groups?

## Contract

### Upgraded question

For a discrete group \(G\), let \(\lambda_G\) denote its left regular representation on \(\ell^2(G)\),
equip the group von Neumann algebra \(\mathcal N(G)=\lambda_G(G)''\) with its canonical group trace \(\tau_G(T)=\langle\delta_e,T\delta_e\rangle\),
and write \(\operatorname{Tr}_n\) for the usual trace on \(M_n(\mathbb C)\) with \(\operatorname{Tr}_n(I_n)=n\).
Put \(f(0)=0\) and \(f(t)=\log t\) for \(t>0\).
Retain Lück's integral determinant bound \(D(G)\) from [Yin_T_A0007_v1](Yin_T_A0007_v1.md#contract):
\[
   \mathcal P_G(A)=(\operatorname{Tr}_n\otimes\tau_G)
                  \bigl(f(|\lambda_G(A)|)\bigr)\ge 0
   \qquad(n\ge 1,\ A\in M_n(\mathbb ZG)).
\]

Call a countable discrete group \(H\) **hyperlinear** if \((\mathcal N(H),\tau_H)\) admits a trace-preserving normal \(*\)-homomorphism into a tracial ultrapower \((R^\omega,\tau_\omega)\) of the hyperfinite \(\mathrm{II}_1\) factor \(R\) along a free ultrafilter \(\omega\) on \(\mathbb N\).
By Rădulescu's theorem (`Rad08` Proposition 2.5; `Oza04` Proposition 7.1; `Pes08` Theorem 8.5), this is equivalent to requiring that for every finite subset \(F\subseteq H\) and every \(\varepsilon>0\),
there exist an integer \(k\ge 1\) and a map \(\rho:H\rightarrow U(k)\) into the \(k\times k\) unitary group (equipped with normalized matrix trace \(\operatorname{tr}_k(I_k)=1\) and Hilbert--Schmidt norm \(\|X\|_2=\sqrt{\operatorname{tr}_k(X^*X)}\)) satisfying
\[
   \|\rho(gh)-\rho(g)\rho(h)\|_2<\varepsilon\quad(g,h\in F),
   \qquad
   |\operatorname{tr}_k(\rho(g))|<\varepsilon\quad(g\in F\setminus\{e\}),
\]
or equivalently admitting an injective homomorphism into a metric ultraproduct \(\prod_{n\rightarrow\omega}(U(k_n),d_{\mathrm{HS}})\),
since amplification converts any uniform positive Hilbert--Schmidt separation from \(I_k\) into asymptotically vanishing normalized trace on \(H\setminus\{e\}\).
Call an arbitrary discrete group \(G\) **hyperlinear** when every finitely generated subgroup of \(G\) is hyperlinear.

The [Elek--Szabó theorem](../audits/literature/ES05/Yin_U001.md#es05-u001) proves \(D(G)\) for every sofic group \(G\).
The [completed v1 resolution](Yin_T_A0007_v1.md#decision-determinant-converse-fails) ([C495](../claims/Yin_C_A0495_v1.md#statement), strengthened to finitely presented torsion-free groups with polynomial-time word problem in [C590](../claims/Yin_C_A0590_v1.md#statement)) disproved the converse \(D(G)\Longrightarrow\text{sofic}\), while [C462](../claims/Yin_C_A0462_v1.md#statement) disproved \(D(G)\) across general discrete groups.
Does every hyperlinear discrete group \(G\) satisfy \(D(G)\)?

### Reduction to finitely generated groups and scope boundaries

Every subgroup \(H\le G\) of a hyperlinear discrete group is hyperlinear by restricting the trace-preserving embedding on finitely generated subgroups,
and right-coset decomposition of \(\ell^2(G)\) preserves \(\mathcal P_G(A)=\mathcal P_H(A)\) on the finitely generated support subgroup \(H=\langle\bigcup_{i,j}\operatorname{supp}(A_{ij})\rangle\le G\).
It therefore suffices to resolve the question for finitely generated hyperlinear groups.

Groups with torsion are allowed, and the determinant threshold remains \(1\) (\(\mathcal P_G(A)\ge 0\)), including singular matrices under \(f(0)=0\).
Because finitely generated non-hyperlinear groups exist ([ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001), [Zen26/Yin_U001](../audits/literature/Zen26/Yin_U001.md#zen26-u001), [SS26/Yin_U001](../audits/literature/SS26/Yin_U001.md#ss26-u001)), the class of hyperlinear groups is a proper superclass of sofic groups, and testing \(\text{hyperlinear}\Longrightarrow D(G)\) is non-vacuously separated from the general discrete-group failure in [C462](../claims/Yin_C_A0462_v1.md#statement).
Individual \(L^2\)-determinant class finiteness \(\mathcal P_G(A)>-\infty\) and complexity-controlled lower bounds outside \(D(G)\) remain under [Yin_T_A0006](Yin_T_A0006_v2.md#contract).

### Starting evidence and decisive mechanisms

1. **Wreath-free reduction of determinant violation to hyperbolic 2-complexes of finite abelian groups ([JZ26/Yin_U001](../audits/literature/JZ26/Yin_U001.md#jz26-u001), [CF26/Yin_U001](../audits/literature/CF26/Yin_U001.md#cf26-u001), [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001), [Ued08/Yin_U001](../audits/literature/Ued08/Yin_U001.md#ued08-u001), [Yin_S_A0035](../strategies/Yin_S_A0035.md#route)).**
   In [C462](../claims/Yin_C_A0462_v1.md#statement), passing from \(H_2\) to the regular wreath product \(G_D=(\bigoplus_{h\in H_2}C_3)\rtimes H_2\) created an extra operator-algebraic barrier to testing hyperlinearity, because known QWEP and hyperlinearity permanence theorems for regular wreath products require a sofic acting group ([Zen26/Yin_U001](../audits/literature/Zen26/Yin_U001.md#zen26-u001) Theorem 1.2; `HS18`; `AB26`).
   Combining [JZ26/Yin_U001](../audits/literature/JZ26/Yin_U001.md#jz26-u001) Section 3.3 (at \(p=2\), \(q=4\), \(\ell=3\)) directly with [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) Sections 3--5 eliminates the wreath product altogether: on the finitely presented word-hyperbolic multiple HNN extension \(G\) of \(H=N\times C_3\) over finite subgroups \((\mathbb Z/3\mathbb Z)^3\), the self-adjoint central-character projection \(P_{\alpha_0}=e_{\mathbb Q}Q_{\alpha_0}\in\mathbb Z[1/3][H]\) already supplies an odd-denominator trace-excess projection in \(M_{r+1}(\mathbb Z[1/3][G])\) factoring through \(r\) columns modulo \(2\), yielding \(\mathcal P_G(A)<0\) directly on \(G\).
   Because hyperlinearity is preserved in both directions across finite multiple HNN extensions over finite subgroups ([Ued08/Yin_U001](../audits/literature/Ued08/Yin_U001.md#ued08-u001) Proposition 2.1; `Oza04` Proposition 7.3; [CF26/Yin_U001](../audits/literature/CF26/Yin_U001.md#cf26-u001) Corollary 5.17), \(G\) is hyperlinear **if and only if** the 2-dimensional CAT(-1) polygon complex \(N\) of \((\mathbb Z/3\mathbb Z)^2\) vertex groups is hyperlinear; thus proving \(N\) (or a modified finite-abelian 2-complex carrying a mod-\(2\) rank defect) hyperlinear immediately refutes \(\text{hyperlinear}\Longrightarrow D(G)\).
2. **Breakdown of Galois-conjugate integrality and explicit hyperlinear nonsofic central extensions ([C467](../claims/Yin_C_A0467_v1.md#statement), [C470](../claims/Yin_C_A0470_v1.md#statement), [C481](../claims/Yin_C_A0481_v1.md#statement), [BJ26/Yin_U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001), [CF26/Yin_U001](../audits/literature/CF26/Yin_U001.md#cf26-u001), [Yin_S_A0022](../strategies/Yin_S_A0022.md#route)).**
   By [CF26/Yin_U001](../audits/literature/CF26/Yin_U001.md#cf26-u001) Theorem B, finite-order central extensions of \(\operatorname{SL}_n(\mathbb Z)\) (\(n\ge 2\)) pull back from \(\operatorname{SL}_n(\mathbb Z/4\mathbb Z)\) and are residually finite (hence sofic, satisfying \(D(G)\)).
   By contrast, on the genuine hyperlinear nonsofic extensions \(P=\Gamma\rtimes F_2=H/\iota(\mathbb Z)\) of [C467](../claims/Yin_C_A0467_v1.md#statement) and the \(S\)-arithmetic and rational Jacobi central quotients \(K_\ell\) and \(P_n\) of [BJ26/Yin_U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001), full Galois averages of finite-image monomial unitary characters always lie in the sofic trace closure and cannot approximate the group trace.
   Unitary approximations must therefore break Galois conjugacy symmetry, allowing small positive singular values to drive finite-dimensional normalized logarithmic determinants to \(-\infty\) even when the limiting determinant is positive ([C467](../claims/Yin_C_A0467_v1.md#statement), [C470](../claims/Yin_C_A0470_v1.md#statement)); testing the finite-ball regularized difference ([C481](../claims/Yin_C_A0481_v1.md#statement)) and ultraproduct singular-value tail bounds ([Yin_S_A0036](../strategies/Yin_S_A0036.md#route)) probes both positive permanence and potential counterexamples.
3. **Open status across the 2026 literature ([Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#man25-u001), [ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001)).**
   Whereas explicit Kazhdan-infranormal non-hyperlinear groups are now constructed in [ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001), [Tho26/Yin_U001](../audits/literature/Tho26/Yin_U001.md#tho26-u001), [Zen26/Yin_U001](../audits/literature/Zen26/Yin_U001.md#zen26-u001), and [SS26/Yin_U001](../audits/literature/SS26/Yin_U001.md#ss26-u001), full literature search on 15 December 2026 UTC confirmed that whether the \(\{0,1\}\)-valued regular trace \(\tau_G\) of every hyperlinear discrete group satisfies \(D(G)\) remains completely open.

### Completion criteria

Either prove that every hyperlinear discrete group \(G\) satisfies \(\mathcal P_G(A)\ge 0\) for all \(n\ge 1\) and all \(A\in M_n(\mathbb ZG)\), or prove the existence of a hyperlinear discrete group \(G\), an integer \(n\ge 1\), and a matrix \(A\in M_n(\mathbb ZG)\) satisfying \(\mathcal P_G(A)<0\).
Completion requires a full proof or counterexample chain—verifying both hyperlinearity of \(G\) and \(\mathcal P_G(A)<0\) under the canonical group trace \(\tau_G\), unnormalized matrix trace \(\operatorname{Tr}_n\), and omitted-zero convention \(f(0)=0\) in the negative case—together with an independent full-chain review covering this exact contract.
Partial resolutions establishing or refuting \(D(G)\) on explicit hyperlinear nonsofic subclasses or proving operator-algebraic permanence of \(D(G)\) under graph-of-groups operations ([Yin_S_A0022](../strategies/Yin_S_A0022.md#route), [Yin_S_A0036](../strategies/Yin_S_A0036.md#route)) count as substantive progress without closing the full contract unless they settle the general hyperlinear class or produce a hyperlinear counterexample to \(D(G)\).

## Current decision

[Selected decision](#decision-hyperlinear-determinant-literature-refresh)

## Lifecycle and completion

### Decision hyperlinear-determinant-literature-refresh

| Field | Value |
| --- | --- |
| date | 2026-12-15T06:41 |
| status | active |
| authority | Yin requested a comprehensive literature search and strategy formulation for the upgraded hyperlinear determinant Task A0007. |
| reason | Full literature collection on 15 December 2026 UTC confirmed that hyperlinear => D(G) remains open while yielding a wreath-free reduction of positive-characteristic rank-excess determinant violation to hyperlinearity of Jaikin-Zapirain's 2-dimensional CAT(-1) finite-abelian polygon complex N (via JZ26, Ope26b, Ued08, Oza04, and CF26). |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Whether every hyperlinear discrete group satisfies Lück's integral determinant bound in every matrix size under the regular group trace and omitted-zero kernel convention. |
| support | [Prior v2 upgraded contract](Yin_T_A0007_v2.md#decision-hyperlinear-determinant-bound) | Initial hyperlinear determinant contract upgrading v1. |
| support | [Completed v1 sofic-converse refutation](Yin_T_A0007_v1.md#decision-determinant-converse-fails) | Prior audited refutation of D(G) => sofic via Yin_C_A0495_v1. |
| support | [Discrete-group determinant counterexample](../claims/Yin_C_A0462_v1.md#decision-proved) | Audited block-shear determinant lift from rational odd-denominator projections with mod-2 rank excess. |
| support | [Word-hyperbolic direct-finiteness counterexample inspection](../audits/literature/JZ26/Yin_U001.md#jz26-u001) | Wreath-free CAT(-1) finite-abelian polygon complex N and central-C_ell finite-subgroup multiple HNN extension G. |
| support | [Graph-of-groups hyperlinearity permanence inspection](../audits/literature/CF26/Yin_U001.md#cf26-u001) | Hyperlinearity equivalence across finite-subgroup HNN extensions and exclusion of SL_n(Z) central extensions as nonsofic candidates. |
| support | [Explicit hyperlinear nonsofic extension](../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | Hyperlinear nonsofic group P = Gamma \rtimes F_2 and breakdown of Galois-averaged monomial determinant positivity. |
