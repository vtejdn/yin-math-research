---
author: Yin
---
# The Connes embedding problem for group von Neumann algebras

## Contract

### Original question

For a countable discrete group \(G\), let \(\lambda_G\) denote its left regular representation on \(\ell^2(G)\), and let \(\mathcal N(G)=\lambda_G(G)''\) denote its group von Neumann algebra equipped with the canonical faithful normal tracial state \(\tau_G(T)=\langle\delta_e,T\delta_e\rangle\).
Does \((\mathcal N(G),\tau_G)\) admit a trace-preserving normal \(*\)-homomorphism into a tracial ultrapower \((R^\omega,\tau_\omega)\) of the hyperfinite \(\mathrm{II}_1\) factor \(R\) along a free ultrafilter \(\omega\) on \(\mathbb N\) for every countable discrete group \(G\)?

Equivalently, by Rădulescu's theorem (`Rad08` Proposition 2.5; `Oza04` Proposition 7.1; `Pes08` Theorem 8.5), call a countable discrete group \(G\) **hyperlinear** if for every finite subset \(F\subseteq G\) and every \(\varepsilon>0\),
there exist an integer \(k\ge 1\) and a map \(\rho:G\rightarrow U(k)\) into the \(k\times k\) unitary group (with normalized trace \(\operatorname{tr}_k(I_k)=1\) and Hilbert--Schmidt norm \(\|X\|_2=\sqrt{\operatorname{tr}_k(X^*X)}\)) such that
\[
   \|\rho(gh)-\rho(g)\rho(h)\|_2<\varepsilon\quad(g,h\in F),
   \qquad
   |\operatorname{tr}_k(\rho(g))|<\varepsilon\quad(g\in F\setminus\{e\}),
\]
or equivalently if \(G\) embeds into a metric ultraproduct \(\prod_{n\rightarrow\omega}(U(k_n),d_{\mathrm{HS}})\),
where amplification via \((\rho\oplus I_k)^{\otimes m}\) (or `Oza04` Proposition 7.1's block amplification \(\operatorname{diag}(\theta_n(s)\otimes 1,\theta_n(s)\otimes\theta_n(s))^{\otimes m_n}\)) converts any uniform positive Hilbert--Schmidt distance from \(I_k\) into asymptotically vanishing normalized trace on \(G\setminus\{e\}\).
Calling an arbitrary discrete group hyperlinear when every finitely generated subgroup is hyperlinear, determine whether every discrete group is hyperlinear, or whether there exists a finitely generated non-hyperlinear discrete group.

### Reduction to finitely generated groups and scope boundaries

Because trace-preserving embeddings \(\mathcal N(H)\subseteq\mathcal N(G)\hookrightarrow R^\omega\) pass to subgroups and any countable union of an increasing chain of Connes-embeddable group von Neumann algebras remains Connes-embeddable,
universal hyperlinearity of countable discrete groups is strictly equivalent to hyperlinearity of every finitely generated discrete group.
Writing \(G=F_d/N\) with \(F_d\) free of finite rank \(d\), hyperlinearity of \(G\) is equivalent to the \(\{0,1\}\)-valued indicator \(\mathbf 1_N\) being a pointwise limit on \(F_d\) of normalized finite-dimensional unitary characters \(\operatorname{tr}_{k_n}\circ\rho_n\) (compare the permutation-character criterion for soficity in [BS15/Yin_U001](../audits/literature/BS15/Yin_U001.md#bs15-u001)).

Although `MIP* = RE` (Ji--Natarajan--Vidick--Wright--Yuen) refuted the general Connes embedding problem for arbitrary separable tracial von Neumann algebras and [Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#man25-u001) constructs non-co-hyperlinear invariant random subgroups of free groups, those earlier counterexamples realize fractional traces \(\tau:F_d\rightarrow[-1,1]\) rather than a \(\{0,1\}\)-valued normal-subgroup indicator \(\mathbf 1_N\).
Targeted literature search and primary-source inspection on 15 December 2026 UTC identified a coherent family of autumn-2026 preprints claiming explicit finitely generated non-hyperlinear groups built on a shared tracial-ultraproduct core ([ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001) Theorem B and [Tho26/Yin_U001](../audits/literature/Tho26/Yin_U001.md#tho26-u001) Theorem 1.2):
the elementary-matrix amalgamated double \(G*_H G\) ([ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001) Corollary C; [Tho26/Yin_U001](../audits/literature/Tho26/Yin_U001.md#tho26-u001) Theorem 1.3; `KT26` Theorem E),
Zeng's finitely generated torsion-free split permutational wreath extension \(E=(\bigoplus_{\Gamma_0/H_0}\mathbb Z)\rtimes\Gamma_0\) and double \(\Gamma_0*_{H_0}\Gamma_0\) ([Zen26/Yin_U001](../audits/literature/Zen26/Yin_U001.md#zen26-u001) Propositions 3.4--3.5),
and higher Brin--Thompson groups \(nV\) at large \(n\) ([SS26/Yin_U001](../audits/literature/SS26/Yin_U001.md#ss26-u001) Theorem 1.4 / Corollary A.5).
Because these recent preprints are unrefereed and have not yet undergone a complete local proof audit and independent full-chain review in this repository, this Task remains `active` until at least one complete proof chain is verified at the exact contract conventions.
Whether hyperlinearity implies Lück's integral determinant bound \(D(G)\) is tracked separately in [Yin_T_A0007](Yin_T_A0007_v3.md#contract).

### Starting evidence and candidate mechanisms

1. **Infranormal Kazhdan relative-commutant internality and conditional-median no-drift ([ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001), [Tho26/Yin_U001](../audits/literature/Tho26/Yin_U001.md#tho26-u001), [Zen26/Yin_U001](../audits/literature/Zen26/Yin_U001.md#zen26-u001), [Yin_S_A0033](../strategies/Yin_S_A0033.md#route)).**
   In \(\mathcal M=\prod_{n\rightarrow\omega}(M_{d_n}(\mathbb C),\operatorname{tr}_{d_n})\), [ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001) Theorem B proves that the relative commutant \(\pi(H)'\cap\mathcal M\) of any homomorphism from a finitely generated Kazhdan group \(H\) is an internal subalgebra \([A_n]_\omega\) (via Araki--Yamagami spectral cuts, minimal-block Schur rigidity, and a quantum Cheeger bound whose local sign-shift gap in `Has07` and `TKR+10` admits a self-contained twelve-line median-shift proof), while [Tho26/Yin_U001](../audits/literature/Tho26/Yin_U001.md#tho26-u001) Theorem 1.2 proves via Stinespring near-inclusion repair and \(D_n\)-conditional medians that \(\pi(G)\) normalizes \(\pi(H)'\cap\mathcal M\) whenever \(H<G\) are Kazhdan and \(H\) is infranormal in \(G\).
   Applied to the torsion-free congruence pair \(H_0<\Gamma_0\le\operatorname{EL}_3(\mathbb Z[x_1^{\pm 1},x_2^{\pm 1},x_3^{\pm 1}])\rtimes\operatorname{SL}_3(\mathbb Z)\) (Kazhdan by `EJZ10` Theorem 1.1), every tracial matrix-ultraproduct representation of the finitely generated torsion-free split extension \(E=(\bigoplus_{\Gamma_0/H_0}\mathbb Z)\rtimes\Gamma_0\) kills a nonidentity commutator \([r,tat^{-1}]\) ([Zen26/Yin_U001](../audits/literature/Zen26/Yin_U001.md#zen26-u001) Proposition 3.4);
   alternatively, [SS26/Yin_U001](../audits/literature/SS26/Yin_U001.md#ss26-u001) Corollary A.5 applies the same core to \(\operatorname{Fix}_{nV}(U_1)\cong nV<nV\) to obtain a finitely presented simple witness ([Yin_S_A0034](../strategies/Yin_S_A0034.md#route)).
2. **Hyperlinear-radical complexity and Hilbert--Schmidt unitary stability ([C492](../claims/Yin_C_A0492_v1.md#statement)--[C495](../claims/Yin_C_A0495_v1.md#statement), [C590](../claims/Yin_C_A0590_v1.md#statement), [C467](../claims/Yin_C_A0467_v1.md#statement)).**
   Contrapositively to universal hyperlinearity, non-enumerability (\(\notin\Sigma^0_1\)) of the hyperlinear radical on finite presentations also implies the existence of a finitely presented non-hyperlinear group.
   Unlike explicit central extensions ([BJ26/Yin_U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001), [C467](../claims/Yin_C_A0467_v1.md#statement)), where continuous root-of-unity phases in \(U(k_n)\) absorb central multiplicative defects, Kazhdan conjugation spectral gap in [ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001) rigidifies relative commutants modulo vanishing Hilbert--Schmidt norm without requiring discrete permutation components.
3. **Comparison with the determinant-violating hyperbolic and wreath groups ([C462](../claims/Yin_C_A0462_v1.md#statement), [JZ26/Yin_U001](../audits/literature/JZ26/Yin_U001.md#jz26-u001)).**
   The determinant counterexample \(G_D=(\bigoplus_{h\in H_2}C_3)\rtimes H_2\) of [C462](../claims/Yin_C_A0462_v1.md#statement) and the wreath-free word-hyperbolic finite-subgroup HNN extension \(G\) built from [JZ26/Yin_U001](../audits/literature/JZ26/Yin_U001.md#jz26-u001) and [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) lack Kazhdan's Property (T), so their hyperlinearity remains an open discriminating question tracked under [Yin_T_A0007](Yin_T_A0007_v3.md#contract).

### Completion criteria

Either prove that every finitely generated discrete group \(G\) is hyperlinear (equivalently, \((\mathcal N(G),\tau_G)\) embeds trace-preservingly into \(R^\omega\) for every countable discrete group \(G\)), or prove the existence of a finitely generated discrete group \(G\) that is not hyperlinear.
Completion requires a complete locally verified proof or counterexample argument—establishing all equivalences used between Hilbert--Schmidt unitary approximation, \(U(\prod_\omega M_{d_n}(\mathbb C))\) embeddability, and trace-preserving \(R^\omega\)-embeddability at the exact contract conventions without unverified preprint black boxes—together with an independent full-chain review covering this exact contract.

## Current decision

[Selected decision](#decision-literature-audit-refresh)

## Lifecycle and completion

### Decision literature-audit-refresh

| Field | Value |
| --- | --- |
| date | 2026-12-15T06:41 |
| status | active |
| authority | Yin requested a comprehensive literature collection and strategy formulation following establishment of Task A0008. |
| reason | Full primary-source search on 15 December 2026 UTC located autumn-2026 preprints (ALT26, Tho26, KT26, Zen26, SS26) claiming explicit finitely generated and finitely presented simple non-hyperlinear groups; v2 updates the starting evidence from v1's preliminary search note while keeping the Task active pending complete local proof audit and independent full-chain review. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Whether every discrete group is hyperlinear (equivalently, whether every countable discrete group von Neumann algebra embeds trace-preservingly into R^omega), or a finitely generated non-hyperlinear group exists. |
| support | [Prior v1 initial contract](Yin_T_A0008_v1.md#decision-initial) | Initial problem formulation and separation from Yin_T_A0007. |
| support | [Relative-commutant internality inspection](../audits/literature/ALT26/Yin_U001.md#alt26-u001) | Inspected statement and dependency structure of Theorem B and Corollaries C--D in ALT26 arXiv v2, including the quantum Cheeger dependency audit. |
| support | [Conditional-median no-drift inspection](../audits/literature/Tho26/Yin_U001.md#tho26-u001) | Inspected statement and proof mechanism of Theorem 1.2 and Theorem 1.3 in Tho26 arXiv v1. |
| support | [Torsion-free split non-hyperlinear extension inspection](../audits/literature/Zen26/Yin_U001.md#zen26-u001) | Inspected torsion-free Kazhdan infranormal pair and ten-line non-hyperlinear split extension E in Zen26 arXiv v2 Section 3. |
| support | [Higher Brin--Thompson Kazhdan and non-hyperlinearity inspection](../audits/literature/SS26/Yin_U001.md#ss26-u001) | Inspected finitely presented simple non-hyperlinear witness nV in SS26 arXiv v2 Corollary A.5. |
