---
author: Yin
---
# Determinant-bound tests on primary non-sofic base groups and non-co-hyperlinear derandomization

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Test whether known explicit non-sofic groups prior to auxiliary group enlargement or derandomized non-co-hyperlinear trace constructions satisfy Lück's determinant bound \(D(G)\) in all matrix sizes, seeking either a counterexample to the converse or universal determinant failure across known non-sofic mechanisms. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether Lück's determinant bound holds or fails on the un-enlarged Ope26a, MD26, and Burton--Juschenko non-sofic base groups before attempting general IRS derandomization. |

## Current question and mechanism

This main strategy investigates the refutation and boundary-calibration direction of [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract): every currently proved failure of Lück's determinant bound ([Yin_C_A0462_v1](../claims/Yin_C_A0462_v1.md#statement), [Yin_C_A0463_v1](../claims/Yin_C_A0463_v1.md#statement)) passes from a primary non-sofic base group to a larger semidirect product or HNN extension in order to move a low-determinant unit into a modular defect ideal.
We test whether \(D(G)\) can in fact hold on an un-enlarged non-sofic group—which would resolve `A0007` negatively—or whether intrinsic determinant witnesses already exist on the primary base groups themselves.

1. **Primary non-sofic base groups with modular or hyperlinear structure.**
   - **The central-character-locked group \(G_{\mathrm{Ope26a}}=L\times F\) ([Ope26a/Yin_U001](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing)):** Here \(z\in Z(G_{\mathrm{Ope26a}})\) has odd prime order \(\ell\ge 5\), \(K_2=\mathbb F_2[t]/(1+t+\dots+t^{\ell-1})\), and the characteristic-two reverse defect \(\Delta=1-ba\) of \(ab=e\) lies strictly inside the single central character sector \(e\,\mathbb F_2[G_{\mathrm{Ope26a}}]\) where \(z\) acts nontrivially, while \((1-e)\mathbb F_2[G_{\mathrm{Ope26a}}]\) embeds into the group algebra of a free-by-finite quotient.
     Without the external involutive automorphism \(x\) adjoined in [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#binary-defect-and-rational-projection) to conjugate \(z\mapsto z^{-1}\) and mix sectors, the low-determinant unit \(1+z\) (whose \(\langle z\rangle\)-determinant is \(2^{1/\ell}<2\)) vanishes modulo \(2\) on the trivial character sector and is invertible on the \(e\)-sector, blocking direct application of the \(x\)-reflection projection.
   - **The torsion-free hyperbolic base group \(H_{\mathrm{MD26}}\) ([MD26/Yin_U001](../audits/literature/MD26/Yin_U001.md#md26-u001)):** Prior to adjoining the four commuting HNN stable letters \(t_1,t_2,t_3,t_4\) of [Yin_C_A0463_v1](../claims/Yin_C_A0463_v1.md#statement), test whether the intrinsic defect ideal of \(A_0,B_0\in M_r(\mathbb Z[H_{\mathrm{MD26}}])\) modulo \(3\) intersects the mod-\(3\) reduction of any \(h\in\mathbb Z[H_{\mathrm{MD26}}]\cap\mathcal N(H_{\mathrm{MD26}})^\times\) with \(\det_{\mathcal N(H_{\mathrm{MD26}})}(h)<3\).
   - **The hyperlinear non-sofic dyadic de Cornulier--Thom group \(G_{\mathrm{BJ26}}\) (`BJ26`, `arXiv:2612.02968`):** Constructed as a central quotient of the dyadic Jacobi group over \(\mathbb Z[1/2]\) with Prüfer-\(2\) center \(Z\cong\mathbb Z[1/2]/\mathbb Z\) and residually finite quotient \(\operatorname{Sp}_{2n}(\mathbb Z[1/2])\ltimes(\mathbb Z[1/2])^{2n}\), \(G_{\mathrm{BJ26}}\) is hyperlinear (\(\tau_{G_{\mathrm{BJ26}}}\in\mathcal T_{\mathrm{hyp}}(F_d)\setminus\mathcal T_{\mathrm{sof}}(F_d)\)) yet non-sofic.
     Deciding \(D(G_{\mathrm{BJ26}})\) discriminates sharply in both directions: if \(D(G_{\mathrm{BJ26}})\) holds, `A0007` is refuted; if \(D(G_{\mathrm{BJ26}})\) fails, even hyperlinearity of an actual discrete group fails to imply Lück's determinant bound.

2. **Central extensions and derandomization of non-co-hyperlinear traces.**
   - Test central extensions \(1\to C\to\widetilde\Gamma\to\Gamma\to 1\) (including Deligne-type non-residually-finite central extensions of high-rank lattices and the \(2\)-adic character disintegration \(\mathcal N(G_{\mathrm{BJ26}})\cong\int_{\widehat Z}^\oplus \mathcal N(Q,c_\chi)\,d\chi\) over twisted cocycles of a sofic quotient \(Q\)) to determine whether twisted projective matrix determinants over a sofic quotient remain bounded below by \(1\).
   - Test whether the `MIP* = RE` invariant-random-subgroup separation \(\mathcal T_{\mathrm{det}}(F_d)\setminus\mathcal T_{\mathrm{hyp}}(F_d)\) in [Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#man25-u001) admits a deterministic word-problem embedding into a single normal subgroup trace \(\mathbf 1_N\) preserving \(D(F_d/N)\).

## Verified inputs and current obstructions

- [Yin_C_A0462_v1](../claims/Yin_C_A0462_v1.md#statement) and [Yin_C_A0463_v1](../claims/Yin_C_A0463_v1.md#statement) verify that enlarging \(G_{\mathrm{Ope26a}}\) or \(H_{\mathrm{MD26}}\) kills \(D(G)\), while [Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#man25-u001) proves that non-sofic IRS traces can satisfy all integral determinant inequalities.
- The extension permanence calculations in [Yin_L_A0098_v1](../ledger/Yin_L_A0098_v1.md#cyclic-extensions) establish log-integrability tools for cyclic and \(\Gamma_p\)-quotients, without yet covering non-split central torsion extensions over non-amenable lattices.
- **Main obstruction for proving \(D(G)\) on a candidate non-sofic group:** Verifying \(D(G)\) requires controlling \(\mathcal P_G(A)\ge 0\) simultaneously across *all* matrix sizes \(n\ge 1\) and all \(A\in M_n(\mathbb Z[G])\), where a central character disintegration \(\int_{\widehat Z}\mathcal P_{Q,c_\chi}(A_\chi)\,d\chi\) replaces integral coefficients \(\mathbb Z[Q]\) by cyclotomic/cocycle-twisted coefficients in \(\mathbb Z[\chi(Z)][Q,c_\chi]\) whose individual fiber determinants need not each exceed \(1\) unless Galois or Haar averaging across \(\chi\in\widehat Z\) restores the product bound.

## Next discriminating steps and decision conditions

1. Analyze the Haar-averaged cocycle determinant \(\int_{\widehat Z}\mathcal P_{Q,c_\chi}(A_\chi)\,d\chi\) for central extensions \(1\to Z\to G\to Q\to 1\) with \(Q\) residually finite (specifically \(G_{\mathrm{BJ26}}\) and finite-center lattice extensions): test on \(1\times 1\) and \(2\times 2\) matrices whether Weil/metaplectic \(\sqrt p\)-denominators in finite unitary approximations allow \(\mathcal P_G(A)<0\), or whether Galois averaging over characters \(\chi\in\widehat Z\) of the same order forces \(\int_{\widehat Z}\mathcal P_{Q,c_\chi}(A_\chi)\,d\chi\ge 0\) via the soficity of \(Q\).
2. For \(G_{\mathrm{Ope26a}}\), test whether the same-group Schur construction of [Yin_S_A0017](Yin_S_A0017.md#current-question-and-mechanism) applied at \(p=2\) can reach any \(h\in\mathbb Z[G_{\mathrm{Ope26a}}]\cap\mathcal N(G_{\mathrm{Ope26a}})^\times\) with \(\det_{\mathcal N(G_{\mathrm{Ope26a}})}(h)<2\) inside the \(e\)-sector defect ideal, or whether every unit lift in that sector has determinant \(\ge 2\).
3. **Continuation and redirection conditions:** If Step 1 establishes \(\int_{\widehat Z}\mathcal P_{Q,c_\chi}(A_\chi)\,d\chi\ge 0\) for all \(A\in M_n(\mathbb Z[G_{\mathrm{BJ26}}])\) (using \(Q\) residually finite and Galois invariance across dyadic character orbits!), prioritize full verification and independent review as a negative resolution of `A0007`; if intrinsic negative-determinant witnesses are found on \(G_{\mathrm{BJ26}}\), \(G_{\mathrm{Ope26a}}\), and \(H_{\mathrm{MD26}}\), record those claims (strengthening `A0006` / refuting the hyperlinear determinant conjecture) and shift primary weight back to the positive implication in [Yin_S_A0017](Yin_S_A0017.md#route).
