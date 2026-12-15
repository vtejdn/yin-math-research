---
author: Yin
---
# Full-chain local proof audit of Kazhdan-infranormal non-hyperlinear split extensions and doubles

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Negative resolution of the group Connes embedding problem by assembling and auditing a complete, self-contained proof that an explicit finitely generated (and torsion-free) discrete group built from an infranormal nonnormal Kazhdan pair is not hyperlinear. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Primary route for Yin_T_A0008_v2: offers a complete, ~35-page self-contained proof chain from established Kazhdan inputs to a finitely generated torsion-free non-hyperlinear group with no open conjectural bridge. |

## Current Question or Precise Target

Establish with full local proofs at the exact conventions of [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) that the finitely generated torsion-free split permutational wreath extension
\[
   E=\Biggl(\bigoplus_{\Gamma_0/H_0}\mathbb Z\Biggr)\rtimes\Gamma_0
\]
of [Zen26/Yin_U001](../audits/literature/Zen26/Yin_U001.md#zen26-u001) Proposition 3.4—where \(\Gamma_0=\ker(\operatorname{EL}_3(\mathbb Z[x_1^{\pm 1},x_2^{\pm 1},x_3^{\pm 1}])\rtimes\operatorname{SL}_3(\mathbb Z)\rightarrow\operatorname{SL}_3(\mathbb F_3)^2)\) and \(H_0=\operatorname{EL}_3(\mathbb Z[x_1,x_2,x_3])\cap\Gamma_0\) (or in parallel the characteristic-\(p\) amalgamated double \(\Gamma=G*_H G\) of [ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001) Corollary C and [Tho26/Yin_U001](../audits/literature/Tho26/Yin_U001.md#tho26-u001) Theorem 1.3)—admits no injective homomorphism into \(U(\prod_{n\rightarrow\omega}(M_{d_n}(\mathbb C),\operatorname{tr}_{d_n}))\), and hence that \((\mathcal N(E),\tau_E)\) admits no trace-preserving normal \(*\)-homomorphism into \((R^\omega,\tau_\omega)\).

Unlike exploratory routes with unproven mathematical conjectures, every component theorem in this chain already exists in full detail across `ALT26`, `Tho26`, `Zen26`, and `Oza04`/`Rad08`, so verified completion of the four modular proof steps below plus an independent full-chain review `R` is **sufficient to complete [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract)**.

## Inputs and Obstruction

1. **Established external Kazhdan input:**
   `EJZ10` Theorem 1.1 and Corollary 1.2 (already inspected in [EJZ10/Yin_U001](../audits/literature/EJZ10/Yin_U001.md#ejz10-u001) and accepted in [C492](../claims/Yin_C_A0492_v1.md#a-finite-presentation)), giving Kazhdan's Property (T) for \(\operatorname{EL}_3(R_+)\) and \(\operatorname{EL}_3(R)\), together with standard finite-index and semidirect-product Property (T) permanence (`BHV08` Theorems 1.7.1 and 1.4.5).
   (If desired, even `EJZ10` can be replaced by the elementary 12-page affine-Hilbert-space proof of Property (T) for \(\operatorname{EL}_n(R)\) at large \(n\) in [SS26/Yin_U001](../audits/literature/SS26/Yin_U001.md#ss26-u001) Corollary 5.14.)
2. **Identified dependency repair already diagnosed during literature intake:**
   In [ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001) Lemma 4.2, the quantum Cheeger inequality \(h_Q(\mathbf B)\le\sqrt{2\lambda(\mathbf B)}\) is cited without proof from `LQW+25` Theorem 1.9(2), while the underlying physics proofs in `Has07` Appendix A (eq. (A7)) and `TKR+10` Lemma 20 (eqs. (84)--(88)) contain sign-shift slips when reducing to nonnegative eigenvector coordinates.
   Replacing their sign shift by the median-shift decomposition \(y_i=x_i-\mu=u_i-v_i\) (`|\operatorname{supp}(u)|,|\operatorname{supp}(v)|\le d/2`) on the diagonal doubly stochastic matrix \(P_{ij}=\operatorname{Tr}_d(E_{ii}\Phi_{\mathbf B}(E_{jj}))\) closes this external dependency locally in twelve lines.
3. **Remaining audit obligations (all recent autumn-2026 preprints carry AI-assistance disclosures and require line-by-line verification):**
   - **Module 1 (Equivalence interface):** Verify the direction \((\mathcal N(E),\tau_E)\hookrightarrow(R^\omega,\tau_\omega)\Longrightarrow E\hookrightarrow U(\prod_{n\rightarrow\omega}(M_{d_n}(\mathbb C),\operatorname{tr}_{d_n}))\) (which is the elementary Kaplansky-density / UHF matrix-subfactor approximation direction of `Oza04` Theorem 6.1 / Proposition 7.1 and `Rad08` Proposition 2.5, together with amplification for the converse so both sides of the contract equivalence are locked).
   - **Module 2 (Quantum expander block decomposition and internality):** Audit line-by-line Sections 2--5 of [ALT26/Yin_U001](../audits/literature/ALT26/Yin_U001.md#alt26-u001) (including a self-contained local proof of Araki--Yamagami's inequality `AY81` Theorem 1 and the median-shift quantum Cheeger lemma) to fix Theorem B as a local Claim.
   - **Module 3 (Relative Stinespring near-inclusion repair and conditional-median no-drift):** Audit line-by-line Sections 2--5.1 of [Tho26/Yin_U001](../audits/literature/Tho26/Yin_U001.md#tho26-u001) (Lemma 2.3, Proposition 3.1, Lemma 4.1, Theorem 4.2, Proposition 5.1, Theorem 1.2) to fix Corollary D as a local Claim.
   - **Module 4 (Torsion-free infranormal pair and split extension collapse):** Audit line-by-line Propositions 3.1--3.4 of [Zen26/Yin_U001](../audits/literature/Zen26/Yin_U001.md#zen26-u001) (2 pages: 3-adic congruence torsion-freeness, compression-semigroup generation of \(\Gamma_0\), and the 10-line commutator collapse \(\pi([r,tat^{-1}])=1\) in \(E\)).

## Next Step and Decision Conditions

1. **First discriminating check:** Start with Modules 2 and 3 (specifically checking every quantifier and dimension-modification step in `ALT26` Theorem 3.12 -> Theorem 4.3 -> Theorem 5.2 and `Tho26` Proposition 3.1 -> Theorem 4.2), since those two theorems carry 100% of the analytical weight.
2. **Continuation and fallback conditions:**
   - If Modules 1--4 verify without gaps (or with routine local repairs), register the modular Claims `C`, submit the full chain to an isolated independent reviewer `R`, and close [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract).
   - If any algebraic snag appears in `Zen26` Proposition 3.3's mod-3 congruence compression generation, switch Module 4 immediately to `KT26` Theorem E + `Tho26` Theorem 1.3 (`G *_H G` over \(\mathbb F_q[x_1^{\pm 1},x_2^{\pm 1},x_3^{\pm 1}]\), 2 pages) or to [Yin_S_A0034](Yin_S_A0034.md#route) (`nV`), which leave the Task completion unaffected.
   - If an irreparable gap were uncovered inside `ALT26` Theorem B itself, record the exact counterexample or failed step in `ALT26/Yin_U001` and redirect to the tailored-game Hilbert--Schmidt stability / hyperbolic-group dichotomy mechanisms in [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract).
