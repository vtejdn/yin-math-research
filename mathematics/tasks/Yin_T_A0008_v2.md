---
author: Yin
---
# Intrinsic algebraic and p-adic characterizations of Lück's integral determinant bound

## Contract

### Original question

For a discrete group \(G\), let \(\lambda_G\) denote its left regular representation on \(\ell^2(G)\), equip the group von Neumann algebra \(\mathcal N(G)=\lambda_G(G)''\) with its canonical group trace \(\tau_G(T)=\langle\delta_e,T\delta_e\rangle\), and let \(L^0(\mathcal N(G))\) be its \(*\)-regular ring of closed densely defined affiliated operators.
Write \(\operatorname{Tr}_n\) for the unnormalized trace on \(M_n(\mathbb C)\) with \(\operatorname{Tr}_n(I_n)=n\), and write \(\operatorname{rk}_G(X)=(\operatorname{Tr}_m\otimes\tau_G)(\pi_{\overline{\operatorname{im}\lambda_G(X)}})\) for the regular rank of \(X\in M_{m,n}(\mathbb CG)\).
With \(f(0)=0\) and \(f(t)=\log t\) for \(t>0\), retain the omitted-zero logarithmic Fuglede--Kadison determinant
\[
   \mathcal P_G(A):=(\operatorname{Tr}_n\otimes\tau_G)\bigl(f(|\lambda_G(A)|)\bigr)\in[-\infty,\infty)
   \qquad(n\ge 1,\ A\in M_n(\mathbb ZG)).
\]
Write \(D(G)\) when \(\mathcal P_G(A)\ge 0\) holds for every \(n\ge 1\) and every \(A\in M_n(\mathbb ZG)\), and write \(D^\infty(G)\) when \(D(G^r)\) holds for every integer \(r\ge 1\).

For each prime \(p\), let
\[
   \mathcal B_p(G):=\varprojlim_{a\ge 1}(\mathbb Z/p^a\mathbb Z)G
\]
be the \(p\)-adic completed group ring, and let \(R_p(G)\subseteq\mathcal B_p(G)\) denote the subring of scalar rational evaluations \(BA^{-1}C\), where \(A\in M_d(\mathbb ZG)\) (\(d\ge 1\)) has a two-sided inverse modulo \(p\) in \(M_d(\mathbb F_p G)\) and \(B\in M_{1,d}(\mathbb ZG)\), \(C\in M_{d,1}(\mathbb ZG)\).
Call \(G\) **\(p\)-adically evaluation-faithful** at \(p\), written \(\mathrm{EF}_p(G)\), if every square matrix \(A\in M_d(\mathbb ZG)\) invertible modulo \(p\) has \(\lambda_G(A)\) invertible in \(M_d(L^0(\mathcal N(G)))\) and every such triple \((A,B,C)\) satisfies
\[
   BA^{-1}C=0\text{ in }\mathcal B_p(G)
   \quad\Longleftrightarrow\quad
   B\lambda_G(A)^{-1}C=0\text{ in }L^0(\mathcal N(G)).
\]
Write \(\mathrm{EF}(G)\) when \(\mathrm{EF}_p(G)\) holds for every prime \(p\), and write \(\mathrm{EF}^\infty(G)\) when \(\mathrm{EF}(G^r)\) holds for every integer \(r\ge 1\).
Write \(\mathrm{SF}_+(G)\) when \(M_d(\mathbb F_p G)\) is directly finite (\(\bar X\bar Y=I_d\Longrightarrow\bar Y\bar X=I_d\)) for every prime \(p\) and every \(d\ge 1\)—equivalently, when the group algebra \(kG\) is stably finite over every field \(k\) of arbitrary characteristic \(0\) or \(p>0\)—and write \(\mathrm{SF}_+^\infty(G)\) when \(\mathrm{SF}_+(G^r)\) holds for every integer \(r\ge 1\).

By [C587](../claims/Yin_C_A0587_v1.md#statement), [C591 v2](../claims/Yin_C_A0591_v2.md#statement), and [C602](../claims/Yin_C_A0602_v1.md#statement), every discrete group \(G\) unconditionally satisfies the downward implication chain
\[
   D^\infty(G)\ \Longrightarrow\ \mathrm{EF}^\infty(G)\ \Longrightarrow\ \mathrm{SF}_+^\infty(G)\ \Longrightarrow\ \mathrm{SF}_+(G),
   \qquad
   D^\infty(G)\ \Longrightarrow\ D(G),
\]
without any restriction on torsion or external metric approximability.
This Task investigates whether Lück's integral determinant bound admits an intrinsic algebraic and \(p\)-adic characterization across discrete groups through two coupled questions:

1. **Direct-product permanence and single-group modular and \(p\)-adic consequences.**
   Determine whether \(D(G_1)\) and \(D(G_2)\) imply \(D(G_1\times G_2)\) for arbitrary discrete groups—in particular whether single-group \(D(G)\) implies \(D^\infty(G)\)—and whether \(D(G)\) on a single copy of \(G\) already implies \(\mathrm{EF}(G)\) and \(\mathrm{SF}_+(G)\) without passing to finite direct powers \(G^r\).
2. **Converse characterization versus stably finite counterexample separation.**
   Determine whether all-characteristic stable finiteness across finite direct powers \(\mathrm{SF}_+^\infty(G)\), or its \(p\)-adic-to-affiliated rational evaluation strengthening \(\mathrm{EF}^\infty(G)\) (or an explicit intrinsic quantitative multi-prime rank-loss compatibility condition over \(\mathbb ZG\) and \((\mathcal B_p(G))_p\) using no external finite-dimensional approximation), conversely implies \(D(G)\) and \(D^\infty(G)\), or whether there exists a discrete group \(G\) satisfying \(\mathrm{SF}_+^\infty(G)\) (or even \(\mathrm{EF}^\infty(G)\)) that nevertheless violates \(D(G)\).

### Reduction to finitely generated groups and scope boundaries

Each of the properties \(D(G)\), \(D^\infty(G)\), \(\mathrm{EF}_p(G)\), \(\mathrm{EF}^\infty(G)\), \(\mathrm{SF}_+(G)\), and \(\mathrm{SF}_+^\infty(G)\) holds for a discrete group \(G\) if and only if it holds for every finitely generated subgroup \(H\le G\), because every matrix test involves only finitely many group elements while right-coset decomposition preserves \(\mathcal P_G(A)=\mathcal P_H(A)\) and induces faithful inclusions \(\mathcal B_p(H)\hookrightarrow\mathcal B_p(G)\) and \(L^0(\mathcal N(H))\hookrightarrow L^0(\mathcal N(G))\) ([C373 v3](../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), [C587](../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse)).
It therefore suffices to resolve both questions on finitely generated discrete groups.

Groups with arbitrary torsion are included in the primary scope, and tracking the torsion-free restriction in parallel is explicitly included wherever torsion-free structure affects direct-product permanence or converse characterization.
Individual \(L^2\)-determinant class finiteness \(\mathcal P_G(B)>-\infty\) and complexity-controlled lower bounds outside \(D(G)\) remain under [Yin_T_A0006](Yin_T_A0006_v2.md#contract), while testing whether external tracial-ultraproduct approximability (`hyperlinear`) implies \(D(G)\) remains under [Yin_T_A0007](Yin_T_A0007_v4.md#contract).

### Starting evidence and decisive mechanisms

The [first version](Yin_T_A0008_v1.md#starting-evidence-and-decisive-mechanisms) went beyond the evidence when inferring that all determinant failures require a failure of stable finiteness on the same group.
This revision keeps both questions and the completion criteria unchanged.

1. On a single group, [C587](../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) gives the affiliated inverses and a homomorphism from completed rational evaluations under \(D(G)\).
   [C604](../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) gives higher precision rank inequalities, restrictions to the sofic radical and stable finiteness if that radical is locally finite.
   [C638](../claims/Yin_C_A0638_v1.md#decision-reviewed-centralizer-restriction) passes the determinant bound on the resulting ring to centralizers of suitable locally finite normal subgroups.
   In particular the stable special linear group in the residue characteristic is now covered when its centralizer is trivial in the indicated ambient group.
   [S37](../strategies/Yin_S_A0037.md#route) tracks extensions beyond these hypotheses.
2. On direct powers, [C591 v2](../claims/Yin_C_A0591_v2.md#statement) and [C602](../claims/Yin_C_A0602_v1.md#statement) prove the implications stated above.
   [C559](../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) permits a sofic factor in the product question, and [C590](../claims/Yin_C_A0590_v1.md#statement) gives finitely presented torsion-free nonsofic examples satisfying \(D^\infty\).
   The [simultaneous bounds of C598](../claims/Yin_C_A0598_v1.md#statement) and the [support threshold of C606](../claims/Yin_C_A0606_v1.md#statement) are quantitative inputs.
3. [C464](../claims/Yin_C_A0464_v1.md#statement) converts a modular factorization through a projection of insufficient trace into a negative integral logarithm.
   In the case of the identity target, the same comparison gives a matrix invertible modulo \(p\) of deficient regular rank, as in the [integral elimination](../claims/Yin_C_A0464_v1.md#integral-elimination).
   This already precludes \(\mathrm{EF}_p\).
   [Jaikin-Zapirain's finite-group construction](../audits/literature/JZ26/Yin_U001.md#the-module-surjection-and-the-scalar-counterexample) distinguishes the original incidence group from the further extensions used to obtain failures of stable or scalar direct finiteness.
   In particular one must examine all powers of the original group to use it for separation by \(\mathrm{SF}_+^\infty\).
   Neither a one-sided inverse failure nor stable finiteness of that group follows from the trace inequality alone in these arguments.

### Completion criteria

Completion of this Task requires resolving both coupled characterization questions (1) and (2) by complete proofs or fully audited counterexamples under the canonical group trace \(\tau_G\), unnormalized matrix trace \(\operatorname{Tr}_n\), and omitted-zero convention \(f(0)=0\), together with an independent full-chain review covering this exact contract:

- **Branch (1) (Direct-product permanence and single-group consequences):**
  Either prove that \(D(G_1)\) and \(D(G_2)\) imply \(D(G_1\times G_2)\) for all discrete groups (so \(D(G)\Longleftrightarrow D^\infty(G)\), automatically upgrading [C591 v2](../claims/Yin_C_A0591_v2.md#statement) and [C602](../claims/Yin_C_A0602_v1.md#statement) to single-group implications \(D(G)\Longrightarrow\mathrm{EF}(G)\Longrightarrow\mathrm{SF}_+(G)\)), or construct audited discrete groups \(G_1,G_2\) satisfying \(D(G_1)\) and \(D(G_2)\) while \(D(G_1\times G_2)\) fails and determine whether single-group \(D(G)\) can fail \(\mathrm{SF}_+(G)\) or \(\mathrm{EF}(G)\).
- **Branch (2) (Converse characterization or stably finite counterexample separation):**
  Either establish an exact necessary and sufficient intrinsic algebraic/\(p\)-adic characterization of \(D^\infty(G)\) (determining whether \(\mathrm{SF}_+^\infty(G)\) or \(\mathrm{EF}^\infty(G)\) suffices, or proving equivalence with an explicit intrinsic multi-prime/\(p\)-adic rank-loss inequality while separating \(\mathrm{SF}_+^\infty(G)\) or \(\mathrm{EF}^\infty(G)\) if strictly weaker), or construct an audited discrete group \(G\) satisfying \(\mathrm{SF}_+^\infty(G)\) (and determine whether it also satisfies \(\mathrm{EF}^\infty(G)\)) together with a square integral matrix \(A\in M_n(\mathbb ZG)\) satisfying \(\mathcal P_G(A)<0\).

Partial resolutions—such as settling single-group \(D(G)\Longrightarrow\mathrm{SF}_+(G)\) or \(D(G)\Longrightarrow\mathrm{EF}(G)\) without full direct-product permanence, resolving Branch (1) separately from Branch (2), or resolving either branch first on the torsion-free class—count as substantive progress without closing the full contract prematurely.

## Current decision

[Selected decision](#decision-separate-modular-conditions)

## Lifecycle and completion

### Decision separate-modular-conditions

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:37 |
| status | active |
| authority | Yin assigned continued parallel work on A0005–A0008, including the development of their related strategies. |
| reason | Keep both characterization questions unchanged while distinguishing failure of modular rank comparison from failure of stable finiteness on a specified group. The centralizer restriction adds a new sufficient condition on one group. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Direct-product permanence and single-group modular/p-adic consequences of D(G), together with converse intrinsic characterization of D(G) and D^infinity(G) via all-characteristic stable finiteness and p-adic rational evaluation faithfulness or counterexample separation. |
| support | [Completed p-adic and affiliated rational evaluation comparison](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Construction of the p-adic-to-affiliated rational evaluation homomorphism and bordered mod-p rank bounds under D(G). |
| support | [Direct-power determinant bound to positive-characteristic stable finiteness](../claims/Yin_C_A0591_v2.md#decision-reviewed-forest-selection) | Proof that D^infinity(G) implies stable finiteness of kG in every positive characteristic and single-group defect determinant bounds. |
| support | [Unconditional injectivity of p-adic rational evaluation under direct-power bounds](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) | Proof of D^infinity(G) => EF^infinity(G) => SF_+^infinity(G) across all discrete groups without torsion restrictions. |
| support | [Simultaneous coprime rank-loss and singular-lift determinant comparison](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) | Single-group multi-prime rank-loss additivity on singular lifts and two-term residue restriction. |
| support | [Finitely presented torsion-free nonsofic D^infinity separation](../claims/Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | Existence of finitely presented torsion-free nonsofic groups satisfying D^infinity(G), EF^infinity(G), and SF_+^infinity(G). |
| support | [Prior decision](Yin_T_A0008_v1.md#decision-initial) | Original two questions and completion criteria, with the superseded restriction on possible separation mechanisms explained here. |
| support | [Centralizer comparison](../claims/Yin_C_A0638_v1.md#decision-reviewed-centralizer-restriction) | A sufficient condition for evaluation faithfulness without a direct-power assumption. |
| support | [Modular projection comparison](../claims/Yin_C_A0464_v1.md#decision-reviewed-modular-comparison) | Negative logarithms and the initial incidence group. |
| support | [JZ26](../audits/literature/JZ26/Yin_U001.md#jz26-u001) | Scope and group of each conclusion in the characteristic-dependent construction. |
