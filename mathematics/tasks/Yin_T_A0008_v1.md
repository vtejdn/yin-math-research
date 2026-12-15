---
author: Yin
---
# The Connes embedding problem for group von Neumann algebras

## Contract

### Original question

For a countable discrete group \(G\), let \(\lambda_G\) denote its left regular representation on \(\ell^2(G)\), and let \(\mathcal N(G)=\lambda_G(G)''\) denote its group von Neumann algebra equipped with the canonical faithful normal tracial state \(\tau_G(T)=\langle\delta_e,T\delta_e\rangle\).
Does \((\mathcal N(G),\tau_G)\) admit a trace-preserving normal \(*\)-homomorphism into a tracial ultrapower \((R^\omega,\tau_\omega)\) of the hyperfinite \(\mathrm{II}_1\) factor \(R\) along a free ultrafilter \(\omega\) on \(\mathbb N\) for every countable discrete group \(G\)?

Equivalently, by Rădulescu's theorem, call a countable discrete group \(G\) **hyperlinear** if for every finite subset \(F\subseteq G\) and every \(\varepsilon>0\),
there exist an integer \(k\ge 1\) and a map \(\rho:G\rightarrow U(k)\) into the \(k\times k\) unitary group (with normalized trace \(\operatorname{tr}_k(I_k)=1\) and Hilbert–Schmidt norm \(\|X\|_2=\sqrt{\operatorname{tr}_k(X^*X)}\)) such that
\[
   \|\rho(gh)-\rho(g)\rho(h)\|_2<\varepsilon\quad(g,h\in F),
   \qquad
   |\operatorname{tr}_k(\rho(g))|<\varepsilon\quad(g\in F\setminus\{e\}),
\]
or equivalently if \(G\) embeds into a metric ultraproduct \(\prod_{n\rightarrow\omega}(U(k_n),d_{\mathrm{HS}})\),
where amplification via \((\rho\oplus I_k)^{\otimes m}\) converts any uniform positive Hilbert–Schmidt distance from \(I_k\) into asymptotically vanishing normalized trace on \(G\setminus\{e\}\).
Calling an arbitrary discrete group hyperlinear when every finitely generated subgroup is hyperlinear, determine whether every discrete group is hyperlinear, or whether there exists a finitely generated non-hyperlinear discrete group.

### Reduction to finitely generated groups and scope boundaries

Because trace-preserving embeddings \(\mathcal N(H)\subseteq\mathcal N(G)\hookrightarrow R^\omega\) pass to subgroups and any countable union of an increasing chain of Connes-embeddable group von Neumann algebras remains Connes-embeddable,
universal hyperlinearity of countable discrete groups is strictly equivalent to hyperlinearity of every finitely generated discrete group.
Writing \(G=F_d/N\) with \(F_d\) free of finite rank \(d\), hyperlinearity of \(G\) is equivalent to the \(\{0,1\}\)-valued indicator \(\mathbf 1_N\) being a pointwise limit on \(F_d\) of normalized finite-dimensional unitary characters \(\operatorname{tr}_{k_n}\circ\rho_n\) (compare the permutation-character criterion for soficity in [BS15/Yin_U001](../audits/literature/BS15/Yin_U001.md#bs15-u001)).

Although `MIP* = RE` (Ji–Natarajan–Vidick–Wright–Yuen) refuted the general Connes embedding problem for arbitrary separable tracial von Neumann algebras and [Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#man25-u001) constructs non-co-hyperlinear invariant random subgroups of free groups, those counterexamples realize fractional traces \(\tau:F_d\rightarrow[-1,1]\) rather than a \(\{0,1\}\)-valued normal-subgroup indicator \(\mathbf 1_N\).
The preliminary literature search on 15 December 2026 confirmed that the existence of a non-hyperlinear discrete group remains open.
Whether hyperlinearity implies Lück's integral determinant bound \(D(G)\) is tracked separately in [Yin_T_A0007](Yin_T_A0007_v2.md#contract).

### Starting evidence and candidate mechanisms

1. **Hyperlinear-radical complexity criterion on finite presentations.**
   For a finite presentation \(P=\langle x_1,\dots,x_d\mid R\rangle\) and a word \(w\in F_d\), say that \((d,R,w)\) belongs to the **hyperlinear radical** if every hyperlinear quotient of \(P\) kills \(w\).
   If every finitely generated group were hyperlinear, then \(P\) itself would be hyperlinear and the hyperlinear radical would coincide with normal-closure membership \(w\in\langle\!\langle R\rangle\!\rangle\), which is computably enumerable (\(\Sigma^0_1\)).
   Contrapositively, proving that the hyperlinear radical on finite presentations is not computably enumerable immediately implies the existence of a finitely presented non-hyperlinear group (any presentation \(P\) admitting a word \(w\notin\langle\!\langle R\rangle\!\rangle\) killed in all hyperlinear quotients is itself non-hyperlinear).
2. **Gap between permutation stability and Hilbert–Schmidt unitary stability ([C492](../claims/Yin_C_A0492_v1.md#statement)–[C495](../claims/Yin_C_A0495_v1.md#statement), [C590](../claims/Yin_C_A0590_v1.md#statement), [C467](../claims/Yin_C_A0467_v1.md#statement)).**
   Explicit central-extension nonsofic groups such as [BJ26](../literature/pdf/BJ26.pdf#page=2) and [C467](../claims/Yin_C_A0467_v1.md#statement) are provably hyperlinear because root-of-unity phase twists in \(U(k_n)\) absorb central multiplicative defects within vanishing Hilbert–Schmidt norm.
   Similarly, the nonsofic reductions from [BCV24](../audits/literature/BCV24/Yin_U001.md#bcv24-u001) in [C492](../claims/Yin_C_A0492_v1.md#statement)–[C495](../claims/Yin_C_A0495_v1.md#statement) and [C590](../claims/Yin_C_A0590_v1.md#statement) rely on discrete expanding components of finite permutation actions ([AT26](../literature/pdf/AT26.pdf#page=4)), whereas \(U(k_n)\) is connected and permits continuous phase deformations.
   Upgrading tailored-game reductions to rule out hyperlinear quotients requires replacing permutation-groupoid decomposition by **Hilbert–Schmidt unitary stability** (cohomological vanishing or operator-bimodule rigidity modulo controlled projective phases) capable of decoding synchronous quantum strategies from approximate unitary representations of a quotient group.
3. **Shared hyperlinearity dichotomy on the [C462](../claims/Yin_C_A0462_v1.md#statement) determinant counterexample.**
   The finitely generated group \(G_D=(\bigoplus_{h\in H_2}C_3)\rtimes H_2\) of [C462](../claims/Yin_C_A0462_v1.md#statement) (built over the girth-at-least-\(12\) finite-abelian complex and finite-subgroup HNN extension \(H_2\) of [Ope26a/Yin_U001](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001)) unconditionally violates \(D(G_D)\).
   Determining whether \(H_2\) and \(G_D\) are hyperlinear forms a win-win probe shared with [Yin_T_A0007](Yin_T_A0007_v2.md#contract): hyperlinearity of \(G_D\) negatively resolves [Yin_T_A0007](Yin_T_A0007_v2.md#contract), whereas any obstruction to Hilbert–Schmidt unitary approximation of \(H_2\) or \(G_D\) negatively resolves this Task.

### Completion criteria

Either prove that every finitely generated discrete group \(G\) is hyperlinear (equivalently, \((\mathcal N(G),\tau_G)\) embeds trace-preservingly into \(R^\omega\) for every countable discrete group \(G\)), or prove the existence of a finitely generated discrete group \(G\) that is not hyperlinear.
Completion requires a complete proof or counterexample argument with all equivalences between Hilbert–Schmidt unitary approximation and trace-preserving \(R^\omega\)-embeddability verified at the exact conventions used, together with an independent full-chain review covering this exact contract.

## Current decision

[Selected decision](#decision-initial)

## Lifecycle and completion

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T05:49 |
| status | active |
| authority | Yin authorized establishing Task A0008 as a separate research task on the group Connes embedding problem alongside upgrading Task A0007 to v2. |
| reason | Whether every discrete group has a Connes-embeddable group von Neumann algebra remains open after MIP* = RE and uses Hilbert–Schmidt unitary stability and operator-algebraic rigidity mechanisms distinct from Lück's integral determinant inequalities in Yin_T_A0007_v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Whether every discrete group is hyperlinear (equivalently, whether every countable discrete group von Neumann algebra embeds trace-preservingly into R^omega), or a finitely generated non-hyperlinear group exists. |
| support | [Discrete-group determinant counterexample](../claims/Yin_C_A0462_v1.md#decision-proved) | Finitely generated group G_D violating D(G_D), providing a shared test object whose non-hyperlinearity would resolve this Task and whose hyperlinearity would resolve Yin_T_A0007_v2. |
| support | [Nonsofic tailored-game separation](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation) | Baseline tailored-game-to-presentation reduction for non-enumerability of the sofic radical, highlighting the permutation-to-unitary stability gap for the hyperlinear radical. |
