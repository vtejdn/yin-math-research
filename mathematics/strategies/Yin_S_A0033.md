---
author: Yin
---
# Wreath-free characteristic-two rank-excess lift on hyperbolic 2-complexes of finite abelian groups

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v3](../tasks/Yin_T_A0007_v3.md#contract) | Primary refutation-direction and discriminating probe: lift positive-characteristic rank excess directly on a finitely presented word-hyperbolic finite-subgroup multiple HNN extension \(G\) without wreath products, reducing \(\text{hyperlinear}\Longrightarrow D(G)\) on this family equivalently to hyperlinearity of a 2-dimensional CAT(-1) polygon complex \(N\) of finite abelian groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Primary discriminating route for Yin_T_A0007_v3: eliminates the non-sofic acting-group wreath-product barrier in C462 and isolates a sharp equivalence between hyperlinear failure of D(G) and hyperlinearity of a finite-abelian CAT(-1) 2-complex. |

## Current Question or Precise Target

1. **Unconditional wreath-free hyperbolic determinant-violation target (Step A):**
   In [JZ26/Yin_U001](../audits/literature/JZ26/Yin_U001.md#jz26-u001) Section 3 at \(p=2\), \(q=4\) (\(h=2\)), and \(\ell=3\), let \(N\) be the finitely presented word-hyperbolic 2-dimensional CAT(-1) polygon complex of \((\mathbb Z/3\mathbb Z)^2\) vertex groups over a bipartite incidence graph of girth \(\ge 14\), let \(H=N\times\langle x\rangle\) (\(x^3=1\)), and let \(G\) be the finitely presented word-hyperbolic multiple HNN extension of \(H\) over finite subgroups \(K_v\times\langle x\rangle\cong(\mathbb Z/3\mathbb Z)^3\) keeping \(x\) central.
   Verify in full detail that:
   - the central-character projection \(P_{\alpha_0}=(1-\frac{1+x+x^2}{3})(\frac{1}{9}\sum_{g\in K_*}x^{\alpha_0(g)}g)\in\mathbb Z[1/3][G]\) satisfies \(27 P_{\alpha_0}\in\mathbb Z[G]\), \(P_{\alpha_0}^*=P_{\alpha_0}=P_{\alpha_0}^2\), and \(\tau_G(P_{\alpha_0})=\frac{2}{27}>0\), while \(P=\operatorname{diag}(I_r,P_{\alpha_0})\in M_{r+1}(\mathbb Z[1/3][G])\) has mod-\(2\) reduction factoring through \(r\) columns over \(\mathbb F_2[G]\);
   - applying the already audited block-shear lift of [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) Lemmas 3.1--3.2 and Proposition 4.3 at \(q'=2^{18}\equiv 1\pmod{27}\) yields an explicit integral matrix \(A\in M_{2r+1}(\mathbb Z[G])\) invertible in \(M_{2r+1}(\mathbb Q[G])\) with \(\mathcal P_G(A)=-\frac{2}{27}\log q'<0\);
   - by [Ued08/Yin_U001](../audits/literature/Ued08/Yin_U001.md#ued08-u001) Proposition 2.1 and `Oza04` Proposition 7.3 (compare [CF26/Yin_U001](../audits/literature/CF26/Yin_U001.md#cf26-u001) Corollary 5.17), **\(G\) is hyperlinear if and only if \(N\) is hyperlinear**.
2. **Hyperlinearity vs. Hilbert--Schmidt obstruction on finite-abelian 2-complexes (Step B):**
   Determine whether the 2-dimensional CAT(-1) finite-abelian polygon complex \(N\) is hyperlinear—or more generally whether **any** hyperlinear base group \(N_0\) containing finite \(3\)-subgroups \(K_v\cong(\mathbb Z/3\mathbb Z)^2\) can satisfy the `JZ26` Section 2--3 mod-\(2\) rank-one interpolation relations!
   - If \(N\) (or a modified hyperlinear finite-abelian complex \(N_0\)) is hyperlinear, Step A immediately constructs a finitely presented (word-hyperbolic) hyperlinear counterexample \(G\) with \(\mathcal P_G(A)<0\), **negatively resolving [Yin_T_A0007_v3](../tasks/Yin_T_A0007_v3.md#contract)**.
   - Conversely, if the `JZ26` / `ST26` Dvir polynomial-interpolation identity (\(-\bigoplus_{i\in I} Y_i = \sum_x H_x\otimes Z_x\) with \(\operatorname{rank} H_x\le 1\), compare `ST26` Theorem 3.1) extends from permutation matrices modulo \(q\) to approximate unitary representations in \(U(k_n)\) (forcing non-hyperlinearity of \(N\)), that would exhibit a **word-hyperbolic non-hyperlinear group** (answering Ozawa's hyperbolic-group question in `Oza04` p. 2 & p. 27 via a Kazhdan-free geometric mechanism) while explaining why characteristic-two rank-excess complexes cannot live inside \(R^\omega\).

## Inputs and Obstruction

- **Verified local inputs:** [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) Sections 3--5 (audited in [C462](../claims/Yin_C_A0462_v1.md#decision-proved) and [R404](../audits/reviews/Yin_R_A0404_v1.md)), [Ued08/Yin_U001](../audits/literature/Ued08/Yin_U001.md#ued08-u001) Proposition 2.1, and `Oza04` Proposition 7.3 (amalgamated free products over finite-dimensional subalgebras preserve liftable traces / \(R^\omega\)-embeddability).
- **Central mathematical obstruction in Step B:**
  On `ST26` p. 5 (Lemma 3.2) and `JZ26` Section 2, non-soficity / non-residual-finiteness of the underlying polygon complex relies on comparing **finite-field rank** (\(\operatorname{rank}_{\mathbb F_2}\) or \(\operatorname{rank}_{\mathbb F_q}\)) with **characteristic-zero / real rank** via Hadamard's determinant bound on **integer** (`{0,1}` permutation) matrices.
  General unitary matrices in \(U(k_n)\) have arbitrary complex entries (not integers), so Hadamard's mod-\(p\) rank bound fails directly on \(U(k_n)\)!
  Whether continuous unitary representations in \(U(R^\omega)\) can satisfy the local `(\mathbb Z/3\mathbb Z)^2` polygon commutation relations while realizing the mod-\(2\) rank collapse in \(\mathbb F_2[G]\) (analogous to how root-of-unity phases make `BJ26` and [C467](../claims/Yin_C_A0467_v1.md#statement) hyperlinear despite non-soficity!), or whether an operator-algebraic rank/von Neumann dimension inequality in \(R^\omega\) still obstructs \(N\hookrightarrow U(R^\omega)\), is the exact crux of Step B.

## Next Step and Decision Conditions

1. **Inexpensive discriminating probe before full `JZ26` audit:**
   Test directly in `(R^\omega,\tau_\omega)` whether an embedding `N \hookrightarrow U(R^\omega)` (hence `G \hookrightarrow U(R^\omega)`) is obstructed by the `JZ26` polygon relations:
   note that `(R^\omega,\tau_\omega)` only enforces **characteristic-zero** trace/rank subadditivity (so `G` is directly finite over `\mathbb C`), whereas `G`'s rank defect lives strictly in **characteristic two** (`\mathbb F_2[G]`), where `\mathbb F_2[G]` does **not** map into `R^\omega`!
   Simultaneously test whether \(N\) can be approximated in \(U(k_n)\) by Weyl/Clifford phase-twisted tensor products over the girth-14 bipartite graph (since \((\mathbb Z/3\mathbb Z)^2\) admits irreducible 3-dimensional projective Heisenberg representations in \(U(3)\) over \(3^{-1}\mathbb Z[\zeta_{12}]\), which by [C636](../claims/Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds) in [Yin_S_A0034](Yin_S_A0034.md#route) would simultaneously enforce finite individual and logarithmic complexity lower bounds for [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) on \(G\) while permitting \(\mathcal P_G(A)<0\)).
2. **Decision branch:**
   - If a concrete projective/unitary matrix model embeds (or approximately embeds) `N` into `U(R^\omega)`, audit Step A (`JZ26` Section 3 + `Ope26b` Sections 3--5 + `Ued08`/`Oza04`) in full to refute `hyperlinear => D(G)` and complete [Yin_T_A0007_v3](../tasks/Yin_T_A0007_v3.md#contract).
   - If an `R^\omega` rank/trace obstruction rules out `N \hookrightarrow U(R^\omega)`, record that hyperlinearity obstruction on `JZ26`'s polygon complex and shift `Yin_T_A0007_v3` priority to [Yin_S_A0034](Yin_S_A0034.md#route) and [Yin_S_A0022](Yin_S_A0022.md#route).
