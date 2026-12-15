---
author: Yin
---
# Finitely presented simple non-hyperlinear higher Brin--Thompson groups

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Strengthened negative witness for the group Connes embedding problem: verify Kazhdan's Property (T) and infranormal subgroup collapse on higher Brin--Thompson groups \(nV\) at large \(n\), yielding a finitely presented simple group of type \(F_\infty\) with no nontrivial tracial matrix-ultraproduct representation. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Secondary route for Yin_T_A0008_v2 behind Yin_S_A0033: shares the ALT26 + Tho26 operator-algebraic core, requires ~18 additional pages of affine-Hilbert-space Kazhdan verification in SS26 instead of Zen26's 2-page congruence pair, and serves both as an EJZ10-free fallback and as an upgrade to finite presentability and simplicity. |

## Current Question or Precise Target

Conditional on the operator-algebraic normalization core (`ALT26` Theorem B + `Tho26` Theorem 1.2, audited under [Yin_S_A0033](Yin_S_A0033.md#route)), verify Sections 2--5.1 and Appendix A.1 of [SS26/Yin_U001](../audits/literature/SS26/Yin_U001.md#ss26-u001):
for sufficiently large \(n\in\mathbb N\), the \(n\)-dimensional Brin--Thompson group \(nV\) has Kazhdan's Property (T), contains the proper clopen-fixator subgroup \(\Gamma=\operatorname{Fix}_{nV}(U_1)\cong nV\) as an infranormal Kazhdan subgroup, and admits **only the trivial homomorphism** into \(U(\prod_{n\rightarrow\omega}(M_{d_n}(\mathbb C),\operatorname{tr}_{d_n}))\), making \(nV\) a finitely presented simple non-hyperlinear group (and in addition `SS26` Section 5.3 / Corollary 5.14 supplies an independent `EJZ10`-free proof of Property (T) for \(\operatorname{EL}_n(R)\) at large \(n\)).

## Inputs and Obstruction

1. **Shared prerequisite with [Yin_S_A0033](Yin_S_A0033.md#route):**
   Modules 1--3 of [Yin_S_A0033](Yin_S_A0033.md#route) (`ALT26` Theorem B, `Tho26` Theorem 1.2, and Rădulescu/Ozawa ultraproduct equivalence).
2. **Route-specific inputs and audit load:**
   - Established topological finiteness and simplicity of \(nV\) (Brin 2004/2005; Hennig--Matucci 2012; Fluch--Marschler--Witzel--Zaremsky 2013, cited in `SS26` p. 3 & p. 23—note that even without simplicity or finite presentability, Fournier-Facio's commutator \(\pi([r,gsg^{-1}])=1\) on `[r,gsg^{-1}] \ne 1` in `SS26` Corollary A.5 already proves non-hyperlinearity of the finitely generated Kazhdan group \(nV\)!).
   - Full local audit of `SS26` Sections 2--5.1 (pp. 5--18): coordinate-orthogonality angle decay on affine isometric Hilbert-space actions and Delorme--Guichardet's fixed-point criterion (`BHV08` Theorem 2.12.4).

## Next Step and Decision Conditions

- Keep `proposed` behind [Yin_S_A0033](Yin_S_A0033.md#route) unless either (a) Yin requests a **finitely presented** or **simple** non-hyperlinear group beyond the contract minimum of finite generation, or (b) an `EJZ10`-independent Property (T) proof via `SS26` Corollary 5.14 / Theorem 1.1 is desired during [Yin_S_A0033](Yin_S_A0033.md#route).
