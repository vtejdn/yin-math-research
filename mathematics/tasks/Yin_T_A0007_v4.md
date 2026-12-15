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
The [explicit hyperlinear nonsofic example of C467](../claims/Yin_C_A0467_v1.md#statement) separates hyperlinearity from soficity.
Non-hyperlinear groups, for example those considered in [ALT26](../audits/literature/ALT26/Yin_U001.md#alt26-u001), distinguish this question from the unrestricted one.
Individual \(L^2\)-determinant class finiteness \(\mathcal P_G(A)>-\infty\) and complexity-controlled lower bounds outside \(D(G)\) remain under [Yin_T_A0006](Yin_T_A0006_v2.md#contract).

### Starting evidence and decisive mechanisms

The [earlier formulation](Yin_T_A0007_v3.md#starting-evidence-and-decisive-mechanisms) used an invalid choice of parameters and attributed a scalar counterexample to the wrong stage of the construction.
This revision preserves the question, group and trace conventions, and completion criteria.
It corrects the starting evidence, on which the choice of candidate group depends.

1. For the [incidence group in C464](../claims/Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) one already has an integral matrix with rational group-ring inverse and negative logarithm.
   For [Jaikin-Zapirain's construction](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) one must use \(q=p^h\) with \(h\) sufficiently large in the existence argument.
   The specialization \(q=4,\ell=3\) fails the stated conditions.
   The original group \(N\) is the colimit on the cone.
   Its vertex averages give the modular identity of Proposition 3.2 and hence the same [projection comparison](../claims/Yin_C_A0464_v1.md#statement).
   Indeed writing each scalar matrix \(W_v\) as a column times a row, with zero factors permitted, factors \(I_m\) through the direct sum of the vertex averages of trace \(|V|/\ell^2<m\).
   Hyperlinearity of this \(N\) would suffice for a negative answer.
   The [later HNN extension and finite direct factor](../audits/literature/JZ26/Yin_U001.md#the-module-surjection-and-the-scalar-counterexample) serve the positive-characteristic direct-finiteness problem.
2. On the [hyperlinear nonsofic example in C467](../claims/Yin_C_A0467_v1.md#statement) full Galois averaging of the indicated finite representations cannot recover the regular trace.
   The [central quotients in BJ26](../audits/literature/BJ26/Yin_U001.md#bj26-u001) supply further groups to examine.
   Identifying a nonsofic group and identifying a negative value on that same group are separate obligations.
3. [S33](../strategies/Yin_S_A0033.md#route) tests the incidence obstruction and possible hyperlinear images.
   [S22](../strategies/Yin_S_A0022.md#route) and [S34](../strategies/Yin_S_A0034.md#route) also consider positive results and the limitations of approximation methods.
   None of the cited starting results settles the unrestricted implication.

### Completion criteria

Either prove that every hyperlinear discrete group \(G\) satisfies \(\mathcal P_G(A)\ge 0\) for all \(n\ge 1\) and all \(A\in M_n(\mathbb ZG)\), or prove the existence of a hyperlinear discrete group \(G\), an integer \(n\ge 1\), and a matrix \(A\in M_n(\mathbb ZG)\) satisfying \(\mathcal P_G(A)<0\).
Completion requires a full proof or counterexample chain—verifying both hyperlinearity of \(G\) and \(\mathcal P_G(A)<0\) under the canonical group trace \(\tau_G\), unnormalized matrix trace \(\operatorname{Tr}_n\), and omitted-zero convention \(f(0)=0\) in the negative case—together with an independent full-chain review covering this exact contract.
Partial resolutions establishing or refuting \(D(G)\) on explicit hyperlinear nonsofic subclasses or proving operator-algebraic permanence of \(D(G)\) under graph-of-groups operations ([Yin_S_A0022](../strategies/Yin_S_A0022.md#route), [Yin_S_A0034](../strategies/Yin_S_A0034.md#route)) count as substantive progress without closing the full contract unless they settle the general hyperlinear class or produce a hyperlinear counterexample to \(D(G)\).

## Current decision

[Selected decision](#decision-incidence-inputs)

## Lifecycle and completion

### Decision incidence-inputs

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:37 |
| status | active |
| authority | Yin assigned continued parallel work on A0005–A0008 under the existing mathematical objectives. |
| reason | The corrected source checks separate the modular identity on the initial group from the stable and scalar conclusions on larger groups. The hyperlinear determinant question and its completion requirements are unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | The integral determinant bound on every hyperlinear group, with full-chain independent review required for completion. |
| support | [Prior decision](Yin_T_A0007_v3.md#decision-hyperlinear-determinant-literature-refresh) | Earlier question and search scope, subject to the correction in this version. |
| support | [Sofic converse](Yin_T_A0007_v1.md#decision-determinant-converse-fails) | The completed different implication from the original question. |
| support | [C464](../claims/Yin_C_A0464_v1.md#decision-reviewed-modular-comparison) | Projection comparison and its application before the character construction. |
| support | [JZ26](../audits/literature/JZ26/Yin_U001.md#jz26-u001) | Presentation, valid parameters and scope of the modular identity. |
| support | [C467](../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | A hyperlinear nonsofic group and a limitation of full Galois averages. |
