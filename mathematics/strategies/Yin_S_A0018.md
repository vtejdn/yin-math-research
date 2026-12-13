---
author: Yin
---
# Determinant-bound tests on un-enlarged modular-defect base groups and IRS derandomization

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Test whether un-enlarged modular-defect non-sofic base groups or deterministic word-problem embeddings of non-co-hyperlinear invariant random subgroups satisfy Lück's determinant bound \(D(G)\) in all matrix sizes, or already admit intrinsic negative-determinant witnesses without external group enlargement. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether Lück's determinant bound holds or fails on the un-enlarged Ope26a and MD26 modular-defect base groups before attempting deterministic word-problem embeddings of non-co-hyperlinear IRSs. |

## Current question and mechanism

This main strategy investigates the modular-defect and non-co-hyperlinear refutation/calibration frontier of [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract), maintaining a strict mechanism boundary from hyperlinear central-extension cocycle permanence over sofic quotients ([Yin_S_A0022](Yin_S_A0022.md#route)) and recursion-theoretic radical complexity ([Yin_S_A0019](Yin_S_A0019.md#route)).
Every currently proved group failure of Lück's determinant bound ([Yin_C_A0462_v1](../claims/Yin_C_A0462_v1.md#statement), [Yin_C_A0463_v1](../claims/Yin_C_A0463_v1.md#statement)) passes from a primary positive-characteristic direct-finiteness counterexample to an enlarged semidirect product or HNN extension so that an external low-determinant unit falls into a modular defect ideal.

1. **Un-enlarged modular-defect non-sofic base groups.**
   - **The central-character-locked group \(G_{\mathrm{Ope26a}}=L\times F\) ([Ope26a/Yin_U001](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing)):** Here \(z\in Z(G_{\mathrm{Ope26a}})\) has odd prime order \(\ell\ge 5\), \(K_2=\mathbb F_2[t]/(1+t+\dots+t^{\ell-1})\), and the characteristic-two reverse defect \(\Delta=1-ba\) of \(ab=e\) lies strictly inside the single central character sector \(e\,\mathbb F_2[G_{\mathrm{Ope26a}}]\) where \(z\) acts nontrivially, whereas \((1-e)\mathbb F_2[G_{\mathrm{Ope26a}}]\) embeds into the group algebra of a free-by-finite sofic quotient.
     Without the external involutive automorphism \(x\) adjoined in [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#binary-defect-and-rational-projection) to conjugate \(z\mapsto z^{-1}\) and couple sectors, the low-determinant unit \(1+z\) (of \(\langle z\rangle\)-determinant \(2^{1/\ell}<2\)) vanishes modulo \(2\) on the \((1-e)\)-sector and is invertible on the \(e\)-sector, blocking direct sector reflection.
   - **The torsion-free hyperbolic base group \(H_{\mathrm{MD26}}\) ([MD26/Yin_U001](../audits/literature/MD26/Yin_U001.md#md26-u001)):** Prior to adjoining the four commuting HNN stable letters \(t_1,t_2,t_3,t_4\) of [Yin_C_A0463_v1](../claims/Yin_C_A0463_v1.md#statement), test whether the intrinsic defect ideal of \(A_0,B_0\in M_r(\mathbb Z[H_{\mathrm{MD26}}])\) modulo \(3\) already contains the mod-\(3\) reduction of some \(h\in\mathbb Z[H_{\mathrm{MD26}}]\cap\mathcal N(H_{\mathrm{MD26}})^\times\) with \(\det_{\mathcal N(H_{\mathrm{MD26}})}(h)<3\) under the same-group Schur construction of [Yin_S_A0017](Yin_S_A0017.md#current-question-and-mechanism).

2. **Deterministic word-problem derandomization of non-co-hyperlinear IRSs.**
   [Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#man25-u001) constructs invariant random subgroups on \(F_d\) whose integrated traces lie in \(\mathcal T_{\mathrm{det}}(F_d)\setminus\mathcal T_{\mathrm{hyp}}(F_d)\).
   Test whether a group-theoretic word-problem or Higman--HNN encoding can replace random subgroup averaging by a single normal subgroup \(N\triangleleft F_d\) without destroying \(\mathcal P_{F_d/N}(A)\ge 0\) when word collisions create exact singular-value kernels.

## Verified inputs and current obstructions

- [Yin_C_A0462_v1](../claims/Yin_C_A0462_v1.md#statement) and [Yin_C_A0463_v1](../claims/Yin_C_A0463_v1.md#statement) verify that enlarging \(G_{\mathrm{Ope26a}}\) or \(H_{\mathrm{MD26}}\) destroys \(D(G)\), while [Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#man25-u001) establishes non-co-hyperlinear IRS separation inside \(\mathcal T_{\mathrm{det}}(F_d)\).
- **Obstruction on \(G_{\mathrm{Ope26a}}\) and \(H_{\mathrm{MD26}}\):** Showing that \(D(G)\) holds on either base group requires controlling all matrix sizes \(n\ge 1\) despite a nontrivial positive-characteristic defect ideal, whereas refuting \(D(G)\) on the base group requires producing an intrinsic unit lift \(h\in\mathcal N(G)^\times\) of determinant strictly below \(p\) inside that restricted defect ideal.
- **Obstruction on IRS derandomization:** In `Man25`, small fractional expectation \(0<\mathbb P(w\in H)\ll 1\) keeps \(1-w\) invertible with near-zero logarithmic loss, whereas setting \(\mathbf 1_N(w)\in\{0,1\}\) introduces discrete spectral jumps at kernel boundaries.

## Next discriminating steps and decision conditions

1. Apply the same-group \((2rt+1)\times(2rt+1)\) Schur reduction of [Yin_S_A0017](Yin_S_A0017.md#current-question-and-mechanism) to \(G_{\mathrm{Ope26a}}\) at \(p=2\) and to \(H_{\mathrm{MD26}}\) at \(p=3\): determine whether any element \(h\in\mathbb Z[G]\cap\mathcal N(G)^\times\) reducing modulo \(p\) into the respective defect ideal can satisfy \(\det_{\mathcal N(G)}(h)<p\), or whether central-sector orthogonality in \(G_{\mathrm{Ope26a}}\) forces \(\det_{\mathcal N(G_{\mathrm{Ope26a}})}(h)\ge 2\) on all such lifts.
2. If Step 1 produces intrinsic negative-determinant matrices on both \(G_{\mathrm{Ope26a}}\) and \(H_{\mathrm{MD26}}\), record those claims (eliminating external extensions from `A0006` counterexamples) and test IRS derandomization only if [Yin_S_A0019](Yin_S_A0019.md#route) or [Yin_S_A0022](Yin_S_A0022.md#route) does not settle `A0007` first; if central-sector orthogonality blocks all low-determinant lifts on \(G_{\mathrm{Ope26a}}\), test \(2\times 2\) and general matrix permanence across its \((1-e)\) sofic sector and \(e\) twisted sector.

## Evidence and changes

- On `2026-12-13` UTC, central-extension Haar-Galois cocycle permanence over residually finite or sofic quotients (including the hyperlinear non-sofic dyadic de Cornulier--Thom group `BJ26` and Deligne central extensions) and intermediate linear/weak soficity interpolation were separated into the independent active route [Yin_S_A0022](Yin_S_A0022.md#route) so that `Yin_S_A0018` focuses exclusively on modular-defect non-sofic base groups and non-co-hyperlinear IRS derandomization.
