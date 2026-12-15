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
By Rădulescu's theorem, this is equivalent to requiring that for every finite subset \(F\subseteq H\) and every \(\varepsilon>0\),
there exist an integer \(k\ge 1\) and a map \(\rho:H\rightarrow U(k)\) into the \(k\times k\) unitary group (equipped with normalized matrix trace \(\operatorname{tr}_k(I_k)=1\) and Hilbert–Schmidt norm \(\|X\|_2=\sqrt{\operatorname{tr}_k(X^*X)}\)) satisfying
\[
   \|\rho(gh)-\rho(g)\rho(h)\|_2<\varepsilon\quad(g,h\in F),
   \qquad
   |\operatorname{tr}_k(\rho(g))|<\varepsilon\quad(g\in F\setminus\{e\}),
\]
or equivalently admitting an injective homomorphism into a metric ultraproduct \(\prod_{n\rightarrow\omega}(U(k_n),d_{\mathrm{HS}})\),
since replacing \(\rho\) by \((\rho\oplus I_k)^{\otimes m}\) amplifies any uniform positive Hilbert–Schmidt separation from \(I_k\) to asymptotically vanishing normalized trace.
Call an arbitrary discrete group \(G\) **hyperlinear** when every finitely generated subgroup of \(G\) is hyperlinear.

The [Elek–Szabó theorem](../audits/literature/ES05/Yin_U001.md#es05-u001) proves \(D(G)\) for every sofic group \(G\).
The [completed v1 resolution](Yin_T_A0007_v1.md#decision-determinant-converse-fails) ([C495](../claims/Yin_C_A0495_v1.md#statement), strengthened to finitely presented torsion-free groups with polynomial-time word problem in [C590](../claims/Yin_C_A0590_v1.md#statement)) disproved the converse \(D(G)\Longrightarrow\text{sofic}\), while [C462](../claims/Yin_C_A0462_v1.md#statement) disproved \(D(G)\) across general discrete groups.
Does every hyperlinear discrete group \(G\) satisfy \(D(G)\)?

### Reduction to finitely generated groups and scope boundaries

Every subgroup \(H\le G\) of a hyperlinear discrete group is hyperlinear by restricting the trace-preserving embedding on finitely generated subgroups,
and right-coset decomposition of \(\ell^2(G)\) preserves \(\mathcal P_G(A)=\mathcal P_H(A)\) on the finitely generated support subgroup \(H=\langle\bigcup_{i,j}\operatorname{supp}(A_{ij})\rangle\le G\).
It therefore suffices to resolve the question for finitely generated hyperlinear groups.

Groups with torsion are allowed, and the determinant threshold remains \(1\) (\(\mathcal P_G(A)\ge 0\)), including singular matrices under \(f(0)=0\).
Whether every discrete group is hyperlinear—the group Connes embedding problem, to which the reverse implication \(D(G)\Longrightarrow\text{hyperlinear}\) is logically locked—is separated as [Yin_T_A0008](Yin_T_A0008_v1.md#contract).
Individual \(L^2\)-determinant class finiteness \(\mathcal P_G(A)>-\infty\) and complexity-controlled lower bounds outside \(D(G)\) remain under [Yin_T_A0006](Yin_T_A0006_v2.md#contract).

### Starting evidence and decisive mechanisms

1. **Asymmetry with the group Connes embedding problem and the [C462](../claims/Yin_C_A0462_v1.md#statement) dichotomy.**
   In [C462](../claims/Yin_C_A0462_v1.md#statement), the finitely generated group \(G_D=(\bigoplus_{h\in H_2}C_3)\rtimes H_2\) built from the characteristic-two direct-finiteness counterexample \(H_2\) of [Ope26a/Yin_U001](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001) and the congruence block-shear lift of [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) unconditionally satisfies \(\mathcal P_{G_D}(A_1)<0\).
   Consequently, an affirmative proof of \(\text{hyperlinear}\Longrightarrow D(G)\) would immediately prove that \(G_D\) is non-hyperlinear and negatively resolve [Yin_T_A0008](Yin_T_A0008_v1.md#contract).
   Conversely, establishing hyperlinearity of \(G_D\)—or constructing a provably hyperlinear group with a positive-characteristic direct-finiteness defect and lifting it to a negative logarithmic determinant (since embedding \(\mathcal N(G)\hookrightarrow R^\omega\) enforces direct finiteness in characteristic zero without ruling out characteristic-two defects)—suffices to refute \(\text{hyperlinear}\Longrightarrow D(G)\) independently of [Yin_T_A0008](Yin_T_A0008_v1.md#contract).
2. **Breakdown of Galois-conjugate integrality and explicit hyperlinear nonsofic central extensions ([C467](../claims/Yin_C_A0467_v1.md#statement), [C470](../claims/Yin_C_A0470_v1.md#statement), [C481](../claims/Yin_C_A0481_v1.md#statement), [Yin_S_A0022](../strategies/Yin_S_A0022.md#route)).**
   On the explicit finitely generated hyperlinear nonsofic group \(P=\Gamma\rtimes F_2=H/\iota(\mathbb Z)\) of [C467](../claims/Yin_C_A0467_v1.md#statement) (and on Burton–Juschenko's dyadic central extension [BJ26](../literature/pdf/BJ26.pdf#page=2)), full Galois averages of normalized finite-image monomial unitary characters always lie in the sofic trace closure and cannot approximate \(\tau_P\).
   Unitary approximations to \(P\) must therefore break Galois conjugacy symmetry, and small positive singular values collapsing into the limiting kernel can send finite-dimensional normalized logarithmic determinants of lifted operators to \(-\infty\) even when the limiting value is positive ([C467](../claims/Yin_C_A0467_v1.md#statement), [C470](../claims/Yin_C_A0470_v1.md#statement)).
   Testing the finite-ball regularized logarithm difference \(F_R(t)\ge\nu\log t\) on the negative central summand \(p=(1-j)/2\) ([C481](../claims/Yin_C_A0481_v1.md#statement)) either detects a concrete hyperlinear violation of \(D(P)\) or establishes central-extension permanence of \(D(G)\) across this explicit hyperlinear nonsofic class.
3. **Comparison with general traces ([Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#man25-u001)).**
   For general tracial states on free groups, finite-dimensional irreducible non-regular unitary characters of finite cyclic groups already violate the integral determinant inequality when separated from their Galois conjugates, while Manzoor proved \(D\nRightarrow\text{co-hyperlinear}\) for invariant random subgroup traces.
   The preliminary literature search on 15 December 2026 confirmed that whether the \(\{0,1\}\)-valued regular trace \(\tau_G\) of every hyperlinear discrete group satisfies \(D(G)\) remains open.

### Completion criteria

Either prove that every hyperlinear discrete group \(G\) satisfies \(\mathcal P_G(A)\ge 0\) for all \(n\ge 1\) and all \(A\in M_n(\mathbb ZG)\), or prove the existence of a hyperlinear discrete group \(G\), an integer \(n\ge 1\), and a matrix \(A\in M_n(\mathbb ZG)\) satisfying \(\mathcal P_G(A)<0\).
Completion requires a full proof or counterexample chain—verifying both hyperlinearity of \(G\) and \(\mathcal P_G(A)<0\) under the canonical group trace \(\tau_G\), unnormalized matrix trace \(\operatorname{Tr}_n\), and omitted-zero convention \(f(0)=0\) in the negative case—together with an independent full-chain review covering this exact contract.
Partial resolutions establishing or refuting \(D(G)\) on explicit hyperlinear nonsofic subclasses such as central extensions over residually finite or sofic quotients ([Yin_S_A0022](../strategies/Yin_S_A0022.md#route)) count as substantive progress without closing the full contract unless they produce a hyperlinear counterexample to \(D(G)\).

## Current decision

[Selected decision](#decision-hyperlinear-determinant-bound)

## Lifecycle and completion

### Decision hyperlinear-determinant-bound

| Field | Value |
| --- | --- |
| date | 2026-12-15T05:49 |
| status | active |
| authority | Yin instructed upgrading Task A0007 to test whether Lück's integral determinant bound holds for all hyperlinear groups, while separating the group Connes embedding problem into Task A0008. |
| reason | With the sofic converse D(G) => sofic negatively resolved in v1 by Yin_C_A0495_v1, testing whether hyperlinearity implies D(G) isolates the forward boundary of Lück's determinant bound on Connes-embeddable group von Neumann algebras without tying completion criteria to the unsolved group Connes embedding problem. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Whether every hyperlinear discrete group satisfies Lück's integral determinant bound in every matrix size under the regular group trace and omitted-zero kernel convention. |
| support | [Completed v1 sofic-converse refutation](Yin_T_A0007_v1.md#decision-determinant-converse-fails) | Prior audited refutation of D(G) => sofic via Yin_C_A0495_v1. |
| support | [Discrete-group determinant counterexample](../claims/Yin_C_A0462_v1.md#decision-proved) | Unconditional finitely generated group G_D with P_{G_D}(A_1) < 0, linking positive resolution of this Task to non-hyperlinearity of G_D and supplying a candidate counterexample if G_D is hyperlinear. |
| support | [Explicit hyperlinear nonsofic extension](../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | Hyperlinear nonsofic group P = Gamma \rtimes F_2 and breakdown of Galois-averaged monomial determinant positivity. |
