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
Individual \(L^2\)-determinant class finiteness \(\mathcal P_G(B)>-\infty\) and complexity-controlled lower bounds outside \(D(G)\) remain under [Yin_T_A0006](Yin_T_A0006_v2.md#contract), while testing whether external tracial-ultraproduct approximability (`hyperlinear`) implies \(D(G)\) remains under [Yin_T_A0007](Yin_T_A0007_v3.md#contract).

### Starting evidence and decisive mechanisms

1. **Unconditional \(p\)-adic rational evaluation faithfulness and positive-characteristic stable finiteness under \(D^\infty(G)\) ([C587](../claims/Yin_C_A0587_v1.md#statement), [C591 v2](../claims/Yin_C_A0591_v2.md#statement), [C602](../claims/Yin_C_A0602_v1.md#statement), [C603](../claims/Yin_C_A0603_v1.md#statement), [C606](../claims/Yin_C_A0606_v1.md#statement)).**
   Under single-group \(D(G)\), [C587](../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) proves that every integral matrix \(A\) invertible modulo \(p\) is invertible in \(M_d(L^0(\mathcal N(G)))\) with \(\mathcal P_G(A)\ge(\operatorname{rk}_{\mathbb F_p G}(\bar S))\log p\) on bordered reductions, yielding a well-defined ring homomorphism \(\theta_{G,p}:R_p(G)\rightarrow L^0(\mathcal N(G))\) whose kernel modulo \(p\) must have support size at least two on every occupied coset of the sofic radical \(R_{\mathrm{sof}}(G)\).
   Assuming \(D^\infty(G)\) with no torsion hypothesis, [C591 v2](../claims/Yin_C_A0591_v2.md#statement) proves \(\mathrm{SF}_+^\infty(G)\), and [C602](../claims/Yin_C_A0602_v1.md#statement) combines [C598](../claims/Yin_C_A0598_v1.md#statement) with Zel'manov's restricted Burnside theorem to prove that \(\theta_{G,p}\) is injective at every prime \(p\), establishing \(D^\infty(G)\Longrightarrow\mathrm{EF}^\infty(G)\Longrightarrow\mathrm{SF}_+^\infty(G)\), while [C603](../claims/Yin_C_A0603_v1.md#statement) and [C606](../claims/Yin_C_A0606_v1.md#statement) give sharp computable finite-power rank lower bounds under divergent precision-support envelopes.
2. **Single-group permanence classes and the characteristic-\(p\) finitary linear testbed ([C559](../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions), [C590](../claims/Yin_C_A0590_v1.md#statement), [C598](../claims/Yin_C_A0598_v1.md#statement), [C604](../claims/Yin_C_A0604_v1.md#statement), [C614](../claims/Yin_C_A0614_v1.md#statement), [C619](../claims/Yin_C_A0619_v1.md#statement), [Yin_S_A0037](../strategies/Yin_S_A0037.md#route)).**
   Direct products \(G\times J\) with a sofic factor \(J\) preserve \(D(-)\) ([C559](../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions)), and finitely presented torsion-free nonsofic groups satisfying \(D^\infty(G)\) with polynomial-time word problem exist ([C590](../claims/Yin_C_A0590_v1.md#statement)), confirming that \(D^\infty(G)\) strictly exceeds the sofic class.
   On a single group \(G\) without direct-power assumptions, [C598](../claims/Yin_C_A0598_v1.md#statement) adds simultaneous rank losses across relatively prime moduli even on singular integral lifts and restricts any two-term residue in \(\ker\theta_{G,p}\) to \(p=2\) with relative order two, while [C619](../claims/Yin_C_A0619_v1.md#statement) proves injectivity of \(\theta_{G,p}\) from single-group \(D(G)\) whenever a locally finite sofic radical \(R_{\mathrm{sof}}(G)\) is separated by finitary complex representations, finitary permutations, or prime-to-\(p\) finitary linear actions—isolating characteristic-\(p\) finitary linear radicals ([Yin_S_A0037](../strategies/Yin_S_A0037.md#next-step-and-decision-conditions)) as a decisive gate for testing \(D(G)\stackrel{?}{\Longrightarrow}D^\infty(G)\).
3. **Positive-characteristic mechanism of all known \(D(G)\) failures versus Archimedean singular-value accumulation ([C462](../claims/Yin_C_A0462_v1.md#statement), [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001), [JZ26/Yin_U001](../audits/literature/JZ26/Yin_U001.md#jz26-u001), [C516](../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), [C635](../claims/Yin_C_A0635_v1.md#statement)).**
   Every currently known counterexample to \(D(G)\)—both [C462](../claims/Yin_C_A0462_v1.md#statement) and the wreath-free word-hyperbolic multiple HNN construction from [JZ26/Yin_U001](../audits/literature/JZ26/Yin_U001.md#jz26-u001) and [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001)—operates by violating \(\mathrm{SF}_+(G)\) at \(p=2\) via a rational odd-denominator projection whose mod-\(2\) rank drops below its \(L^2\) trace.
   Consequently, refuting the converse \(\mathrm{SF}_+^\infty(G)\Longrightarrow D(G)\) or \(\mathrm{EF}^\infty(G)\Longrightarrow D(G)\) requires an audited purely Archimedean or multi-prime small-singular-value accumulation mechanism without any single-prime direct-finiteness failure, whereas proving an implication from \(\mathrm{SF}_+^\infty(G)\), \(\mathrm{EF}^\infty(G)\), or a quantitative multi-prime rank-loss inequality over \(\mathbb ZG\) and \((\mathcal B_p(G))_p\) would furnish the first intrinsic characterization of \(D^\infty(G)\) independent of external metric approximations.

### Completion criteria

Completion of this Task requires resolving both coupled characterization questions (1) and (2) by complete proofs or fully audited counterexamples under the canonical group trace \(\tau_G\), unnormalized matrix trace \(\operatorname{Tr}_n\), and omitted-zero convention \(f(0)=0\), together with an independent full-chain review covering this exact contract:

- **Branch (1) (Direct-product permanence and single-group consequences):**
  Either prove that \(D(G_1)\) and \(D(G_2)\) imply \(D(G_1\times G_2)\) for all discrete groups (so \(D(G)\Longleftrightarrow D^\infty(G)\), automatically upgrading [C591 v2](../claims/Yin_C_A0591_v2.md#statement) and [C602](../claims/Yin_C_A0602_v1.md#statement) to single-group implications \(D(G)\Longrightarrow\mathrm{EF}(G)\Longrightarrow\mathrm{SF}_+(G)\)), or construct audited discrete groups \(G_1,G_2\) satisfying \(D(G_1)\) and \(D(G_2)\) while \(D(G_1\times G_2)\) fails and determine whether single-group \(D(G)\) can fail \(\mathrm{SF}_+(G)\) or \(\mathrm{EF}(G)\).
- **Branch (2) (Converse characterization or stably finite counterexample separation):**
  Either establish an exact necessary and sufficient intrinsic algebraic/\(p\)-adic characterization of \(D^\infty(G)\) (determining whether \(\mathrm{SF}_+^\infty(G)\) or \(\mathrm{EF}^\infty(G)\) suffices, or proving equivalence with an explicit intrinsic multi-prime/\(p\)-adic rank-loss inequality while separating \(\mathrm{SF}_+^\infty(G)\) or \(\mathrm{EF}^\infty(G)\) if strictly weaker), or construct an audited discrete group \(G\) satisfying \(\mathrm{SF}_+^\infty(G)\) (and determine whether it also satisfies \(\mathrm{EF}^\infty(G)\)) together with a square integral matrix \(A\in M_n(\mathbb ZG)\) satisfying \(\mathcal P_G(A)<0\).

Partial resolutions—such as settling single-group \(D(G)\Longrightarrow\mathrm{SF}_+(G)\) or \(D(G)\Longrightarrow\mathrm{EF}(G)\) without full direct-product permanence, resolving Branch (1) separately from Branch (2), or resolving either branch first on the torsion-free class—count as substantive progress without closing the full contract prematurely.

## Current decision

[Selected decision](#decision-initial)

## Lifecycle and completion

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T11:08 |
| status | active |
| authority | Yin approved establishing Task A0008 on the intrinsic algebraic and p-adic characterization of Lück's integral determinant bound connecting single-group versus direct-power determinant bounds, all-characteristic stable finiteness, and p-adic completed rational evaluations. |
| reason | With D(G) => sofic refuted in Yin_T_A0007_v1 (C495, C590), external hyperlinear permanence separated in Yin_T_A0007_v3, and D^infinity(G) => EF^infinity(G) => SF_+^infinity(G) proved unconditionally in C587, C591_v2, and C602 while every known counterexample to D(G) (C462, JZ26/Ope26b) proceeds through failure of SF_+(G), the decisive intrinsic characterization problem is to settle direct-product permanence D(G) <=> D^infinity(G) (and single-group SF_+(G) / EF(G)) together with the converse question of whether SF_+^infinity(G) or EF^infinity(G) implies D(G) or separates via an all-characteristic stably finite counterexample. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Direct-product permanence and single-group modular/p-adic consequences of D(G), together with converse intrinsic characterization of D(G) and D^infinity(G) via all-characteristic stable finiteness and p-adic rational evaluation faithfulness or counterexample separation. |
| support | [Completed p-adic and affiliated rational evaluation comparison](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Construction of the p-adic-to-affiliated rational evaluation homomorphism and bordered mod-p rank bounds under D(G). |
| support | [Direct-power determinant bound to positive-characteristic stable finiteness](../claims/Yin_C_A0591_v2.md#decision-reviewed-forest-selection) | Proof that D^infinity(G) implies stable finiteness of kG in every positive characteristic and single-group defect determinant bounds. |
| support | [Unconditional injectivity of p-adic rational evaluation under direct-power bounds](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) | Proof of D^infinity(G) => EF^infinity(G) => SF_+^infinity(G) across all discrete groups without torsion restrictions. |
| support | [Simultaneous coprime rank-loss and singular-lift determinant comparison](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) | Single-group multi-prime rank-loss additivity on singular lifts and two-term residue restriction. |
| support | [Finitely presented torsion-free nonsofic D^infinity separation](../claims/Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | Existence of finitely presented torsion-free nonsofic groups satisfying D^infinity(G), EF^infinity(G), and SF_+^infinity(G). |
| support | [Discrete-group determinant counterexample via mod-2 direct-finiteness failure](../claims/Yin_C_A0462_v1.md#decision-proved) | Baseline determinant counterexample illustrating positive-characteristic rank-excess violation of D(G). |
