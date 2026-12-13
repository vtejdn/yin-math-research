---
author: Yin
---
# Effective Pi-0-1 compactness, determinant versus sofic radicals, and Turing-complexity separation

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Compare the recursion-theoretic complexity of the determinant marked-group locus \(\mathcal G_{\mathrm{det}}(F_d)\) against the sofic marked-group locus \(\mathcal G_{\mathrm{sof}}(F_d)\) via effective \(\Pi^0_1\) compactness and the enumerability of quotient radicals on finitely presented groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Activate to prove recursive enumerability of the determinant radical on finitely presented groups and test whether Turing-machine permutation-stability encodings force the sofic radical outside RE. |

## Current question and mechanism

This strategy attacks [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) globally on the Cantor space \(\{0,1\}^{F_d}\) of \(d\)-generated marked groups by recursion theory and effective descriptive set theory, keeping a completely disjoint boundary from fixed-group matrix calculations ([Yin_S_A0017](Yin_S_A0017.md#route), [Yin_S_A0018](Yin_S_A0018.md#route), [Yin_S_A0022](Yin_S_A0022.md#route)).

1. **Effective \(\Pi^0_1\) closedness of \(\mathcal G_{\mathrm{det}}(F_d)\) and recursive enumerability of \(\operatorname{Rad}_{\mathrm{det}}(G)\).**
   A binary map \(\tau=\mathbf 1_N\in\{0,1\}^{F_d}\) belongs to the marked-group space \(\mathcal M_d\) if and only if it satisfies the computable local Boolean clopen axioms \(1\in N\), \(w\in N\Rightarrow w^{-1}\in N\), \(u,v\in N\Rightarrow uv\in N\), and \(w\in N\Rightarrow s w s^{-1}\in N\) for generators \(s\).
   By [Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#finite-word-tests), \(\mathbf 1_N\in\mathcal T_{\mathrm{det}}(F_d)\) if and only if for every \(m\ge 1\), every \(A\in M_m(\mathbb Z[F_d])\), and every \(n\ge 1\), the computable rational polynomial trace \((\operatorname{Tr}_m\otimes\mathbf 1_N)(g_n^{n^6}(A^*A))\ge 0\) (or equivalently exceeds \(-2^{-k}\) along rational floor approximations of the coefficients).
   Consequently, \(\mathcal G_{\mathrm{det}}(F_d):=\mathcal T_{\mathrm{det}}(F_d)\cap\mathcal M_d\) is an **effectively closed (\(\Pi^0_1\)) subset** of \(\{0,1\}^{F_d}\).
   By the effective König Lemma on compact \(\Pi^0_1\) classes, for every finite presentation \(G=\langle s_1,\dots,s_d\mid R\rangle\), the **determinant radical**
   \[
      \operatorname{Rad}_{\mathrm{det}}(G):=\bigcap\bigl\{N\triangleleft F_d : R\subseteq N,\ D(F_d/N)\bigr\}
   \]
   is **recursively enumerable (`RE` / \(\Sigma^0_1\))**: a word \(w\in F_d\) lies in \(\operatorname{Rad}_{\mathrm{det}}(G)\) if and only if the clopen cylinder \(\{\mathbf 1_N : R\subseteq N,\ w\notin N\}\) has empty intersection with \(\mathcal G_{\mathrm{det}}(F_d)\), which is witnessed at a finite tree depth.

2. **Bidirectional discriminating comparison with the sofic radical \(\operatorname{Rad}_{\mathrm{sof}}(G)\).**
   Define the **sofic radical** \(\operatorname{Rad}_{\mathrm{sof}}(G):=\bigcap\{N\triangleleft F_d : R\subseteq N,\ F_d/N\text{ sofic}\}\supseteq\operatorname{Rad}_{\mathrm{det}}(G)\).
   - **Refutation route for `A0007` without hand-evaluating all matrix sizes:** If any computable family of finite presentations \(\mathcal M\mapsto(R_{\mathcal M};v_{\mathcal M})\) indexed by Turing machines satisfies: (i) when \(\mathcal M\) halts, \(G_{\mathcal M}=\langle S\mid R_{\mathcal M}\rangle\) admits a finite or sofic quotient in which \(v_{\mathcal M}\ne 1\), whereas (ii) when \(\mathcal M\) does not halt, \(v_{\mathcal M}\in\operatorname{Rad}_{\mathrm{sof}}(G_{\mathcal M})\), then \(\{(\mathcal M,v_{\mathcal M}) : v_{\mathcal M}\in\operatorname{Rad}_{\mathrm{sof}}(G_{\mathcal M})\}\) is \(\Pi^0_1\)-hard (not `RE`), immediately forcing \(\operatorname{Rad}_{\mathrm{sof}}(G_{\mathcal M})\ne\operatorname{Rad}_{\mathrm{det}}(G_{\mathcal M})\) for some \(\mathcal M\) and proving \(\mathcal G_{\mathrm{sof}}(F_d)\subsetneq\mathcal G_{\mathrm{det}}(F_d)\) (`A0007` is false).
   - **Positive structural constraint if `A0007` holds:** Conversely, any proof of `A0007` forces \(\operatorname{Rad}_{\mathrm{sof}}(G)\) to be `RE` for every finitely presented group \(G\)—a sharp structural contrast with Bridson--Wilton's theorem that triviality of the profinite completion (\(v\in\operatorname{Rad}_{\mathrm{prof}}(G)\)) is \(\Pi^0_1\)-complete and non-`RE`—meaning every failure of soficity across all quotients of \(\langle S\mid R\rangle\) leaving \(w\ne 1\) must admit a finite syntactic certificate.

## Verified inputs and current obstructions

- [BS15/Yin_U001](../audits/literature/BS15/Yin_U001.md#bs15-u001) identifies \(\mathcal G_{\mathrm{sof}}(F_d)=\mathcal T_{\mathrm{sof}}(F_d)\cap\mathcal M_d\) and \(\mathcal G_{\mathrm{det}}(F_d)=\mathcal T_{\mathrm{det}}(F_d)\cap\mathcal M_d\), while [Man25/Yin_U001](../audits/literature/Man25/Yin_U001.md#finite-word-tests) supplies the monotone rational polynomial upper bounds \(g_n^N\) for \(\ln_+\) on bounded intervals.
- **Technical verification obligation on Step 1:** In `Man25` Lemma 3.5, the coefficients of \(g_n^N\) are explicit rational combinations of binomials and logarithms \(\ln(k/N)\); one must verify effective rational upper approximations \(\widetilde g_{n,k}\in\mathbb Q[t]\) decreasing pointwise to \(\tfrac{1}{2}\ln_+(t)\) on \([0,\lVert A\rVert_{\ell^1}^2]\) so that strict negativity is semi-decidable on \(\{0,1\}^{F_d}\).
- **Main obstruction on Step 2:** Classic Slobodskoi / Bridson--Wilton encodings force absence of *finite* quotients on non-halting runs while still allowing infinite *sofic* quotients unless the encoding couples halting directly to permutation almost-homomorphism stability (as in `MIP* = RE` subgroup-test presentations).

## Next discriminating steps and decision conditions

1. Write down and verify the explicit computable rational polynomial sequence \(\widetilde g_{n,k}\in\mathbb Q[t]\) establishing as a rigorous lemma that \(\mathcal G_{\mathrm{det}}(F_d)\subset\{0,1\}^{F_d}\) is an effective \(\Pi^0_1\) class and \(\operatorname{Rad}_{\mathrm{det}}(G)\) is uniformly `RE` in finite presentations \(G=\langle S\mid R\rangle\).
2. Inspect finite-presentation permutation-stability reductions (Bowen--Chapman--Lubotzky--Vidick `MIP* = RE` group tests and `Ope26a`/`MD26` local trade systems) to determine whether halting vs. non-halting of a Turing machine \(\mathcal M\) can separate existence of a finite/sofic quotient (\(v_{\mathcal M}\ne 1\)) from universal sofic annihilation (\(v_{\mathcal M}\in\operatorname{Rad}_{\mathrm{sof}}(G_{\mathcal M})\)).
3. **Activation and redirection conditions:** Activate autonomously as soon as a concrete presentation template for Step 2 is selected or when Step 1's effective-certificate theorem is needed by [Yin_S_A0017](Yin_S_A0017.md#route); pause if permutation-stability encodings inherently produce `RE` (rather than co-`RE`) obstructions to soficity.
