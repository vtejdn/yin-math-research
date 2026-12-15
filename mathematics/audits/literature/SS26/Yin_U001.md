---
author: Yin
---
# Sauer, Schesler, and Fournier-Facio: finitely presented simple non-hyperlinear higher Brin--Thompson groups

<a id="ss26-u001"></a>
## Property (T) and non-hyperlinearity of \(nV\) and elementary matrix groups at large \(n\)

The inspected edition is [arXiv:2610.09524v2](readme.md#yin) (10 October 2026, 33 pages, by Roman Sauer and Eduard Schesler, with Appendix A by Francesco Fournier-Facio), read across all 33 pages on 15 December 2026 UTC at full statement, proof-architecture, and dependency depth (not yet an independent full-chain proof review).
Section 1 (pp. 4--5) explicitly discloses AI assistance during the discovery of the orthogonal-angle mechanism and drafting.

### Main results and group properties

For \(n\ge 1\), the \(n\)-dimensional Brin--Thompson group \(nV\) is the group of dyadic piecewise-affine homeomorphisms of the \(n\)-dimensional Cantor cube \(\mathfrak C^n=\{0,1\}^{\mathbb N}\times\cdots\times\{0,1\}^{\mathbb N}\).
By established topological-finiteness theorems of Brin, Hennig--Matucci, Belk--Bleak--Matucci--Zaremsky, and Fluch--Marschler--Witzel--Zaremsky cited on pp. 3--4 and p. 23, every \(nV\) is finitely presented, simple, and of type \(F_\infty\).

1. **Kazhdan's Property (T) for \(nV\) at large \(n\) (Theorem 1.1, pp. 3, 17--18):**
   There exists \(n_0\in\mathbb N\) such that for every \(n\ge n_0\), the group \(nV\) has Kazhdan's Property (T).
   Sections 2--5.1 (pp. 5--18) prove this directly via Delorme--Guichardet's affine isometric action criterion (`BHV08` Theorem 2.12.4): decomposing \(nV\) along coordinate-selective commuting involutions and shifted copies, an asymptomatic near-orthogonality estimate (`Sections 3--4`) forces every affine isometric Hilbert-space action of \(nV\) at large \(n\) to have bounded orbits and hence a global fixed point.
2. **Elementary affine-Hilbert-space proof of Property (T) for \(\operatorname{EL}_n(R)\) at large \(n\) (Section 5.3, Corollary 5.14, pp. 21--22):**
   Applying the exact same coordinate-orthogonality fixed-point theorem (`Theorem 4.7`) to elementary matrix groups \(\operatorname{EL}_n(R)\) over any finitely generated associative unital ring \(R\) recovers Kazhdan's Property (T) for \(\operatorname{EL}_n(R)\) for sufficiently large \(n=n(d)\) (depending only on the number \(d\) of ring generators of \(R\)), independently of the noncommutative universal-lattice machinery of `EJZ10`.
3. **Non-hyperlinearity of \(nV\) at large \(n\) (Theorem 1.4 / Appendix A, Corollary A.5, pp. 4, 23--25):**
   In Appendix A.1 (`pp. 23--25`), Fournier-Facio fixes a proper clopen dyadic subcube \(U_1\subsetneq\mathfrak C^n\) (for instance \(0\mathfrak C\times\mathfrak C^{n-1}\)) and lets \(\Gamma=\operatorname{Fix}_{nV}(U_1)=\{g\in nV : g|_{U_1}=\operatorname{id}_{U_1}\}\).
   Because \(\mathfrak C^n\setminus U_1\cong\mathfrak C^n\) dyadically, \(\Gamma\cong nV\) has Kazhdan's Property (T) for \(n\ge n_0\) (`Theorem 1.1`).
   Moreover, any element \(t\in nV\) mapping \(U_1\) onto a larger clopen dyadic subset \(t(U_1)\supseteq U_1\) satisfies \(t\Gamma t^{-1}=\operatorname{Fix}_{nV}(t(U_1))\le\Gamma\), and simplicity of \(nV\) (or direct dyadic transitivity in `Lemma A.4`, p. 24) shows that the compression semigroup \(P_\Gamma=\{t\in nV : t\Gamma t^{-1}\le\Gamma\}\) generates \(nV\), so \(\Gamma\) is infranormal in \(nV\).
   Applying [ALT26/Yin_U001](../ALT26/Yin_U001.md#alt26-u001) Corollary D (= `ALT26` Theorem B + [Tho26/Yin_U001](../Tho26/Yin_U001.md#tho26-u001) Theorem 1.2), for any homomorphism \(\pi:nV\rightarrow U(\mathcal M)\) into a tracial matrix ultraproduct, \(\pi(nV)\) normalizes \(C=\pi(\Gamma)'\cap\mathcal M\).
   Choosing a nontrivial element \(s\in\operatorname{Fix}_{nV}(\mathfrak C^n\setminus U_1)\) (supported strictly inside \(U_1\), so \(s\) commutes with \(\Gamma\)) and \(g\in nV\) moving \(\operatorname{supp}(s)\) into \(\mathfrak C^n\setminus U_1\) (so \(gsg^{-1}\in\Gamma\) does not commute with a second element \(r\in\Gamma\) moving \(\operatorname{supp}(gsg^{-1})\)), \(\pi(s)\in C\) implies \(\pi(gsg^{-1})\in C=\pi(\Gamma)'\cap\mathcal M\), forcing \(\pi([r,gsg^{-1}])=1\) on the nonidentity element \([r,gsg^{-1}]\in nV\); since \(nV\) is simple, \(\pi\) must be trivial (`Corollary A.5`, p. 25)!

### Applicability and comparison for [Yin_T_A0008_v2](../../../tasks/Yin_T_A0008_v2.md#contract)

- `SS26` Corollary A.5 upgrades non-hyperlinearity from finitely generated groups (`ALT26` Corollary C, `Zen26` Proposition 3.4) to a **finitely presented simple group of type \(F_\infty\)**, whose only tracial matrix-ultraproduct representation is trivial.
- However, completing a full-chain audit through \(nV\) requires auditing Sections 2--5.1 of `SS26` (18 pages) in addition to `ALT26` + `Tho26`, whereas `Zen26` Section 3 requires only 2 pages (plus `EJZ10` Theorem 1.1, or `SS26` Corollary 5.14 at large matrix size \(n\)) to close the existence of a finitely generated torsion-free non-hyperlinear group in [Yin_T_A0008_v2](../../../tasks/Yin_T_A0008_v2.md#contract).
