---
author: Yin
---

# Semisimple Artinian regular closures, finite-subgroup K0-induction, and virtual-torsion splitting tests

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Decide complex strong Atiyah on discrete groups with bounded finite-subgroup orders (\(\ell(G)<\infty\)) by testing semisimple Artinian structure of \(\mathcal R_{\mathbb C,G}\), finite-subgroup \(K_0\)-induction surjectivity across finite and graph-of-groups extensions, and virtual-torsion splitting counterexample constructions. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Separate finite-subgroup averaging denominators \(\lvert F\rvert^{-1}\) producing negative integral determinants (C462) from individual determinant-class finiteness and \(\ell(G)^{-1}\mathbb Z\) rank quantization on bounded-torsion groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Dedicated primary route for Yin_T_A0005_v1; test finite-extension Moody and K0-induction surjectivity on virtually torsion-free groups with bounded finite-subgroup orders in parallel with finite-projector splitting falsification probes. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0002](Yin_S_A0002.md#route) | Carries bounded-torsion graph-of-groups permanence, finite-extension \(K_0\)-induction surjectivity, and virtual-torsion splitting obligations separated from torsion-free Bass–Serre localization. |
| predecessor | [Yin_S_A0013](Yin_S_A0013.md#route) | Carries semisimple Artinian regular-closure structure, scalar equality \(D_{\mathbb C,G}=\mathcal R_{\mathbb C,G}\), and external \(M_{\ell(G)}(\mathcal D)\) inner-rank comparison obligations separated from torsion-free right-commutator analysis. |

## Current question and mechanism

For a discrete group \(G\) whose finite subgroups have bounded orders with least common multiple \(\ell(G)<\infty\), [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) asks whether \(\operatorname{rk}_G(A)\in\ell(G)^{-1}\mathbb Z\) holds for every \(A\in M_{m,k}(\mathbb CG)\).
Unlike the torsion-free setting ([Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract)), nonzero zero divisors and nontrivial projections \(e_F=|F|^{-1}\sum_{h\in F}h\in\mathbb QG\) already exist inside \(\mathbb CG\), so \(D_{\mathbb C}(G)\) cannot be a division ring once \(\ell(G)>1\).
The structural target ([Lin93-U001](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems), [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis), [L97](../ledger/Yin_L_A0097_v1.md#coset-multiplicative-unitaries-and-unbounded-affiliation)) splits into two sharply opposed directions:

1. **Positive structural chain (Artinian crossed products and \(K_0\)-induction).**
   Even when a torsion-free normal subgroup \(H\triangleleft G\) of finite index \(m=[G:H]\) is known to have \(D_{\mathbb C}(H)\) a division ring, the crossed product \(D_{\mathbb C}(G)=D_{\mathbb C}(H)*(G/H)\) is semisimple Artinian and immediately yields rank denominator \(m^{-1}\mathbb Z\) ([C399 v4](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations)), whereas [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) demands the sharper denominator \(\ell(G)^{-1}\mathbb Z\) (which can be strictly larger in step size than \(m^{-1}\), for instance when \(G\) is torsion-free with \(\ell(G)=1<m\) as in [Yin_S_A0001](Yin_S_A0001.md#route), or when \(m\) contains primes absent from all finite subgroups of \(G\)).
   Establishing \(\ell(G)^{-1}\mathbb Z\) requires proving that the induction map \(\bigoplus_{F\le G\text{ finite}}K_0(\mathbb CF)\rightarrow K_0(D_{\mathbb C}(G))\) is surjective (or surjective after composing with the canonical trace).
2. **Refutation and virtual-torsion splitting probes.**
   Test whether a virtually torsion-free group \(G\) (for instance over a non-elementary hyperbolic or CAT(0)/product-of-trees kernel \(H\triangleleft G\) where \(D_{\mathbb C}(H)\) is a division ring) admits a twisted crossed-product idempotent in \(D_{\mathbb C}(H)*(G/H)\) whose trace lies in \([G:H]^{-1}\mathbb Z\setminus\ell(G)^{-1}\mathbb Z\), refuting [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) while preserving complex strong Atiyah on the torsion-free subgroup \(H\).

## Inputs and obstruction

- **Established project inputs:**
  [C399 v4](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) computes the additive rank group across graphs of virtually locally indicable groups and gives \(D_{\mathbb C}(G)=R_{\mathbb C}(G)\) under finite rank denominator; [C451](../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) proves \(D_{\mathbb C}(G)=R_{\mathbb C}(G)\) for every sofic group with finite rank denominator; [C515](../claims/Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) and [C516](../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) transfer determinant class across finite-edge graphs of groups; and [Yin_S_A0024](Yin_S_A0024.md#route) with [Yin_S_A0027](Yin_S_A0027.md#mechanism) governs the orthogonal question of passing the \(\ell(G)^{-1}\mathbb Z\) rank lattice from \(\overline{\mathbb Q}G\) to \(\mathbb CG\) under determinant-class hypotheses.
- **Central obstructions:**
  1. As audited in [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#why-condition-3-has-not-been-cleared), equality or surjectivity in \(G_0(\mathbb CG)\) does not automatically induce surjectivity on \(K_0(D_{\mathbb C}(G))\) without flatness or Artinian localization control, and finite quotients \(G/H\) can carry projective representations whose twisted group algebras split over \(D_{\mathbb C}(H)\) despite lifting to no finite subgroup \(F\le G\).
  2. Unlike torsion-free groups where \(\mathcal P_G(B)\ge 0\) remains open, groups with bounded torsion already violate \(\mathcal P_G(B)\ge 0\) ([C462](../claims/Yin_C_A0462_v1.md#statement), where \(\ell(G_D)<\infty\) or finite-order central elements supply rational projector denominators) and fail \(\mathrm{DC}_{\mathbb C}(H)\) at matrix size two ([C634](../claims/Yin_C_A0634_v1.md#statement), [C635](../claims/Yin_C_A0635_v1.md#statement)), blocking naive Mahler-determinant positivity arguments that do not isolate torsion denominators.

## Next step and decision conditions

1. **First discriminating probe (virtual-torsion prime mismatch):**
   Fix a torsion-free base group \(H\) with \(D_{\mathbb C}(H)\) a known division ring (such as a congruence subgroup or two-tree lattice from [Yin_S_A0001](Yin_S_A0001.md#route)) and an extension \(1\rightarrow H\rightarrow G\rightarrow Q\rightarrow 1\) with finite quotient \(Q\) (for example \(Q=C_p\times C_p\)) in which every element outside \(H\) of prime-power order either has infinite order or order \(p\), so \(\ell(G)=p\) while \([G:H]=p^2\).
   Test whether the central root and norm equations in \(D_{\mathbb C}(H)*Q\) ([C036 v2](../claims/Yin_C_A0036_v2.md#decision-reviewed-central-roots-and-intersections), [L03](../ledger/Yin_L_A0003_v1.md#complete-norm-criterion-and-the-half-rank-witness)) permit a simple Artinian block \(M_{p^2}(\mathcal D)\) (which would yield a projection of trace \(p^{-2}\notin\ell(G)^{-1}\mathbb Z\), refuting [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract)) or force every simple component of \(D_{\mathbb C}(H)*Q\) to have matrix size dividing \(p=\ell(G)\).
2. **Decision branch:**
   - If a trace-\(p^{-2}\) projection exists in \(D_{\mathbb C}(H)*(C_p\times C_p)\) with \(\ell(G)=p\), convert it via Gram/Schur clearing into an explicit finite matrix over \(\mathbb CG\) with rank outside \(p^{-1}\mathbb Z\) to resolve [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) negatively.
   - If cohomological Brauer-class obstruction forces matrix block sizes in \(D_{\mathbb C}(H)*Q\) to divide \(\ell(G)\) across finite extensions, formulate and test the general finite-extension transfer theorem from torsion-free strong-Atiyah kernels to bounded-torsion overgroups.
