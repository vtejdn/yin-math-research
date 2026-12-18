---
author: Yin
---

# Yin_T_F0008: Affine Semicircular Determinant Manuscript

Primary goal: [Yin_T_F0008](../../../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
The Hexagon manuscript, **A variational formula for affine semicircular determinants**, has its [TeX entry](hexagon/main.tex) and [build and writing record](hexagon/readme.md) in `hexagon/`.
The document-local `.gitignore` keeps its generated `hexagon/main.pdf` tracked in Git.
The [build record](hexagon/readme.md#latest-build) states the build status.
The [focused paper manuscript](paper/readme.md), **A variational formula and attainment criterion for affine semicircular determinants**, has its [TeX entry](paper/main.tex) in `paper/` and centers on [Yin_C_F0126_v2](../../../claims/Yin_C_F0126_v2.md) and [Yin_C_F0127_v4](../../../claims/Yin_C_F0127_v4.md) with direct spectral consequences.
Actual external citation uses and their source-evidence links are recorded in [citation.md](citation.md).

The [Hexagon submission choices](conventions.md#hexagon-submission-choices) record the selected classifications, CC0 1.0 Universal license, and Yin's declarations about generation using OpenAI Astra and human checking and understanding.
These platform-specific declarations are separate from the concise, framework-level [ACME disclosure](hexagon/sections/introduction.tex#L379-L385) at the end of the introduction.

The [contextual literature findings](literature-seek.md) retain the selective search scope, bounded findings and useful uncited leads beyond the indispensable proof inputs.
The current manuscript develops Yin's authorized substantive comparisons at the corresponding definitions, proofs and nearby remarks; its bibliography uses the canonical source entries.
The [citation map](citation.md) identifies the passages actually used for each comparison.
Contextual comparisons retain their stated hypothesis and reading boundaries; optional search leads do not require further citations.

## Documents and Scope

On 2026-09-13 the user selected Yin_C_F0126 and Yin_C_F0127 as the combined main theorem, Yin_C_F0121 as the secondary theorem, the Yin_C_F0119 scalar phase obstruction as introductory motivation for rho, and Yin_C_F0123 as a spectral application, then authorized the manuscript around that selection.
The seven-section manuscript below implements this selection with complete proofs; the [Task record](../../../tasks/Yin_T_F0008_v1.md#completion-and-evidence) records the primary, secondary and application results.
The necessary Yin_C_F0119 Dyson identities and Yin_C_F0123 spectral-gap interface appear in the preliminaries.
The main formula directly recovers the full centered MS24 identity, including singular outputs and zero capacity.

Yin_C_F0120, Yin_C_F0122, Yin_C_F0124 and Yin_C_F0125 are included in the manuscript.
The scalar elliptic examples and the additional rational L2 and divergence consequences of Yin_C_F0127 are omitted.
The included Yin_C_F0127 assertions are attainment, critical points, bounded invertibility, unique optimizer and the resulting full-spectrum criterion.
The proof therefore does not import Yin_C_F0095 or Miy26.
The [comparison record](../../../ledger/Yin_L_F0033_v1.md) retains the broader research picture and original alternatives.

The selection is a manuscript organization authorized by the user.
No reusable lemmas have been extracted, and the project Claim Role fields have not changed.
On 2026-12-11, independently reviewed simplified proof versions were adopted across the manuscript—[Yin_C_F0126_v2](../../../claims/Yin_C_F0126_v2.md) and [Yin_C_F0124_v2](../../../claims/Yin_C_F0124_v2.md) (reviewed in [Yin_R_F0392_v1](../../../audits/reviews/Yin_R_F0392_v1.md)), [Yin_C_F0127_v3](../../../claims/Yin_C_F0127_v3.md) (reviewed in [Yin_R_F0392_v2](../../../audits/reviews/Yin_R_F0392_v2.md)), and the subsequent full-manuscript simplification batch [Yin_C_F0127_v4](../../../claims/Yin_C_F0127_v4.md), [Yin_C_F0121_v2](../../../claims/Yin_C_F0121_v2.md), [Yin_C_F0182_v2](../../../claims/Yin_C_F0182_v2.md), [Yin_C_F0125_v2](../../../claims/Yin_C_F0125_v2.md), [Yin_C_F0171_v2](../../../claims/Yin_C_F0171_v2.md) and [Yin_C_F0170_v2](../../../claims/Yin_C_F0170_v2.md) (reviewed in [Yin_R_F0392_v3](../../../audits/reviews/Yin_R_F0392_v3.md))—while preserving every earlier Claim version untouched; all proof-version transitions and verified structural obstructions are recorded in [Yin_L_F0079_v3](../../../ledger/Yin_L_F0079_v3.md) (preserving [Yin_L_F0079_v1](../../../ledger/Yin_L_F0079_v1.md) and [Yin_L_F0079_v2](../../../ledger/Yin_L_F0079_v2.md) untouched).
On 2026-12-18, Yin authorized elevating the symmetric two-positive-matrix formulation to `thm:main` in `hexagon/` and subsequently adopting its direct symmetry-first geodesic-convexity proof [Yin_C_F0531_v4](../../../claims/Yin_C_F0531_v4.md) (independently reviewed in [Yin_R_F0535_v4](../../../audits/reviews/Yin_R_F0535_v4.md), preserving [Yin_C_F0531_v1](../../../claims/Yin_C_F0531_v1.md), [Yin_C_F0531_v2](../../../claims/Yin_C_F0531_v2.md) and [Yin_C_F0531_v3](../../../claims/Yin_C_F0531_v3.md) together with [Yin_R_F0535_v1](../../../audits/reviews/Yin_R_F0535_v1.md), [Yin_R_F0535_v2](../../../audits/reviews/Yin_R_F0535_v2.md) and [Yin_R_F0535_v3](../../../audits/reviews/Yin_R_F0535_v3.md) untouched) in Section 3, deducing both `Proposition~\ref{prop:hs-formula}` and the single-matrix chiral reduction `thm:single-matrix` directly in Section 4, removing Appendix A (`sections/comparison-appendix.tex`), and leaving `paper/` unchanged.
Manuscript work does not reopen the completed research goal.
On 2026-12-19, both `hexagon/` and `paper/` were revised under Yin's author-wide [standard-conventions and degenerate-cases rule](../../../../profiles/Yin/writing/readme.md#standard-conventions-and-degenerate-cases): explicit extended-value conventions and remarks on $-\infty$ values, zero determinants and empty sums were removed, and `paper/` now states its setting with $n\ge1$, matching `hexagon/`, while the fixed Claims keep their $n\ge0$ coverage.
No literature-priority determination is claimed.

## Manuscript Section Plan

The [manuscript section plan](conventions.md#expanded-manuscript-selection) has seven sections without appendices: Section 3 gives the direct geodesic-convexity proof of the symmetric main theorem `Yin_C_F0531_v4`, Section 4 treats imaginary constant terms (`Yin_C_F0120`), deduces `Proposition~\ref{prop:hs-formula}` by diagonal specialization and derives the single-matrix chiral reduction `thm:single-matrix` via `Yin_C_F0182_v2` and `Yin_C_F0127_v4`, `Yin_C_F0121_v2` is the secondary positive-pencil result, `Yin_C_F0122`/`Yin_C_F0125_v2` supply ordered min--max formulas, and the spectral applications follow.

The [selected Brown subsections](conventions.md#brown-application-plan) give the writing order, hypotheses and proof sources.
The [spectral applications](hexagon/sections/spectral.tex) contain the arguments.

| Fixed argument | Implemented use |
| --- | --- |
| [C_F0169](../../../claims/Yin_C_F0169_v1.md) | Matrix regularization (via determinant multiplicativity), the positive optimizer Hessian and the variational formula for the Laplacian of the regularized logarithmic potential; Section 7.5; the calculation remains in the body. |
| [C_F0170_v2](../../../claims/Yin_C_F0170_v2.md) | Centered rho=0 radial distribution, absolute continuity away from zero, positive-capacity absolute continuity and the exact spectral disk (by specialization of C_F0171_v2); Section 7.3 (preserving [C_F0170_v1](../../../claims/Yin_C_F0170_v1.md)). |
| [C_F0171_v2](../../../claims/Yin_C_F0171_v2.md) | The invertibility criterion, contour mass and restriction of atoms of the Brown measure to eigenvalues of the constant term (via determinant multiplicativity); Sections 7.2 and 7.4 (preserving [C_F0171_v1](../../../claims/Yin_C_F0171_v1.md)). |
| [C_F0172](../../../claims/Yin_C_F0172_v1.md) | Uniform capacity lower bound and absence of atoms of the Brown measure at positive capacity; Section 7.2; the optional disk-mass bound is not included. |

`C_F0169` and `C_F0172` select the [complete project self-review](../../../audits/reviews/Yin_R_F0177_v1.md) at their respective scopes, whereas `C_F0170_v2` and `C_F0171_v2` adopt the isolated independent reviews in [Yin_R_F0392_v3](../../../audits/reviews/Yin_R_F0392_v3.md) (preserving their `v1` self-reviewed findings in `Yin_R_F0177_v1`).
The fixed C, L and R materials distinguish the author's arguments from the collaborators' checks and state their scope.
No independent whole-project proof review is inferred from these self-reviewed findings.
The completed Task and existing Claim decisions remain authoritative.

## Result and Proof Provenance

Repository IDs are confined to these records and source comments; reader-facing text uses semantic labels and ordinary theorem numbering.

| Manuscript label or passage | Authoritative statement and proof | Research review |
| --- | --- | --- |
| Introduction: `eq:phase-obstruction`; preliminaries: `eq:dyson-general`, `eq:primitive`, `eq:regularized-primitive` | [Yin_C_F0119](../../../claims/Yin_C_F0119_v1.md#yin_c_f0119) | [Main contributor review](../../../audits/reviews/Yin_R_F0127_v1.md#scope-of-the-passed-review), [determinant notation check](../../../audits/reviews/Yin_R_F0127_v1.md#review-of-the-determinant-notation-addendum) and [monotonicity author check](../../../audits/reviews/Yin_R_F0173_v1.md#monotonicity-self-review), each self-reviewed at its actual scope. |
| Symmetric main theorem: `thm:main`, `eq:main-determinant`, `eq:symmetric-minimizers`, `eq:symmetric-minimizers-b`, `eq:symmetric-regularized-minimum`; Section 3 (`sec:main-proof`) | [Yin_C_F0531_v4 direct geodesic-convexity proof, connected minimizer manifold and reductions](../../../claims/Yin_C_F0531_v4.md#statement) (Parts 1--3), using `Yin_C_F0119_v1` and the Fock realization of `Yin_C_F0127_v4` (earlier versions preserved in [Yin_C_F0531_v1](../../../claims/Yin_C_F0531_v1.md), [Yin_C_F0531_v2](../../../claims/Yin_C_F0531_v2.md) and [Yin_C_F0531_v3](../../../claims/Yin_C_F0531_v3.md)) | [Isolated v4 review, 2026-12-18](../../../audits/reviews/Yin_R_F0535_v4.md#finding) (earlier isolated reviews retained in [Yin_R_F0535_v1](../../../audits/reviews/Yin_R_F0535_v1.md), [Yin_R_F0535_v2](../../../audits/reviews/Yin_R_F0535_v2.md) and [Yin_R_F0535_v3](../../../audits/reviews/Yin_R_F0535_v3.md)) |
| Single-matrix chiral reduction: `thm:single-matrix`, `eq:single-determinant`, `eq:scaled-minimum`, `eq:main-optimizer`; Section 4.3 (`subsec:chiral-symmetry`); `eq:full-spectrum` | [Yin_C_F0531_v4 Part 4.2](../../../claims/Yin_C_F0531_v4.md#statement) (anchoring $b_1=b_{1,\varepsilon}$ via `Yin_C_F0182_v2`, capacity duality, $SO(2)$ invariance, left-handed dual and $m\ge 2$ scalar-forcing unitary obstruction) together with [Yin_C_F0127_v4](../../../claims/Yin_C_F0127_v4.md#statement) (critical-point uniqueness; standalone chiral Dyson-action proofs preserved in [Yin_C_F0126_v1](../../../claims/Yin_C_F0126_v1.md) and [Yin_C_F0126_v2](../../../claims/Yin_C_F0126_v2.md)) | [Isolated v4 review, 2026-12-18](../../../audits/reviews/Yin_R_F0535_v4.md#finding) and [isolated C_F0127_v4 review, 2026-12-11](../../../audits/reviews/Yin_R_F0392_v3.md#c-f0127-v4-finding) (historical `C_F0126` reviews retained in [Yin_R_F0392_v1](../../../audits/reviews/Yin_R_F0392_v1.md#c-f0126-v2-finding), [Yin_R_F0128_v1](../../../audits/reviews/Yin_R_F0128_v1.md) and [Yin_R_F0174_v1](../../../audits/reviews/Yin_R_F0174_v1.md#determinant-presentation-finding)) |
| Secondary theorem: `thm:positive`, `eq:positive-minimum`, `eq:optimizer-relation` | [Yin_C_F0121_v2 matrix-supersolution minimum](../../../claims/Yin_C_F0121_v2.md#statement), direct Fock Cauchy--Schwarz and strict segment-derivative concavity proof (original staged certificate/iteration proof preserved in [Yin_C_F0121_v1](../../../claims/Yin_C_F0121_v1.md#minimum-over-all-matrix-supersolutions)) | [Isolated v2 review, 2026-12-11](../../../audits/reviews/Yin_R_F0392_v3.md#c-f0121-v2-finding) (historical `v1` isolated review retained in [Yin_R_F0181_v1](../../../audits/reviews/Yin_R_F0181_v1.md#f0079-full-strengthened-supersolution-theorem)) |
| Preliminaries: `eq:stieltjes-interval`, `eq:stieltjes-atom`; applications: `eq:linearized-dyson`, `eq:potential-derivatives` | [Yin_C_F0123](../../../claims/Yin_C_F0123_v1.md#yin_c_f0123); Brown construction and weak convergence imported from MS17 | [Spectral review](../../../audits/reviews/Yin_R_F0181_v1.md#new-calculations-checked) |
| Introduction: `prop:hs-formula`; Section 4.1–4.2: its proof, `lem:hs-global`, `prop:imaginary-drift`, `prop:hs-comparison` | [Yin_C_F0531_v4 Part 4.1](../../../claims/Yin_C_F0531_v4.md#statement) (diagonal specialization of `thm:main`, replacing the standalone corner/involution proof retained in [C_F0124_v1](../../../claims/Yin_C_F0124_v1.md) and [C_F0124_v2](../../../claims/Yin_C_F0124_v2.md)), [C_F0120](../../../claims/Yin_C_F0120_v1.md), [C_F0182_v2](../../../claims/Yin_C_F0182_v2.md#statement) (preserving [C_F0182_v1](../../../claims/Yin_C_F0182_v1.md#quadratic-energy-order)) and [C_F0164](../../../claims/Yin_C_F0164_v1.md#argument) | [Isolated Yin_C_F0531_v4 review](../../../audits/reviews/Yin_R_F0535_v4.md#finding) and [isolated C_F0182_v2 review](../../../audits/reviews/Yin_R_F0392_v3.md#c-f0182-v2-finding) (historical `C_F0124` reviews retained in [Yin_R_F0392_v1](../../../audits/reviews/Yin_R_F0392_v1.md#c-f0124-v2-finding) and [Yin_R_F0178_v1](../../../audits/reviews/Yin_R_F0178_v1.md#affine-infimum-whole-proof)). The [citation map](citation.md) identifies the public Spe26 source of the displayed formula; the strict-domain correction is local. |
| Section 6: `prop:minmax-scalar`, `prop:minmax-isotropic`, `thm:minmax-matrix`, `eq:minmax-hs-square-completion` | [C_F0122](../../../claims/Yin_C_F0122_v1.md), [C_F0125_v2](../../../claims/Yin_C_F0125_v2.md#statement) (direct M_m(C) row-column contraction proof, preserving [C_F0125_v1](../../../claims/Yin_C_F0125_v1.md)), [C_F0164](../../../claims/Yin_C_F0164_v1.md#argument) | [R_F0181, retained scalar/isotropic account](../../../audits/reviews/Yin_R_F0181_v1.md#original-f0071-account) and [isolated C_F0125_v2 review, 2026-12-11](../../../audits/reviews/Yin_R_F0392_v3.md#c-f0125-v2-finding) (historical `v1` self-review retained in [R_F0125](../../../audits/reviews/Yin_R_F0125_v1.md)). Bia97 is credited for the classical spectral coordinate and density. |
| Introduction: `cor:brown-capacity`, `prop:brown-radial`; Section 7: their proofs, `prop:brown-atoms`, `prop:brown-radial-details`, `prop:brown-stable-resolvent`, `cor:brown-contour-mass`, `lem:brown-matrix-regularizer`, `prop:brown-optimizer-density` | [C_F0169](../../../claims/Yin_C_F0169_v1.md), [C_F0170_v2](../../../claims/Yin_C_F0170_v2.md#statement), [C_F0171_v2](../../../claims/Yin_C_F0171_v2.md#statement), [C_F0172](../../../claims/Yin_C_F0172_v1.md) (preserving [C_F0170_v1](../../../claims/Yin_C_F0170_v1.md) and [C_F0171_v1](../../../claims/Yin_C_F0171_v1.md)) | [Isolated C_F0170_v2 review](../../../audits/reviews/Yin_R_F0392_v3.md#c-f0170-v2-finding) and [isolated C_F0171_v2 review](../../../audits/reviews/Yin_R_F0392_v3.md#c-f0171-v2-finding) (2026-12-11), and [project self-review for C_F0169/C_F0172](../../../audits/reviews/Yin_R_F0177_v1.md). AK20 supplies a related-work comparison under stronger flatness hypotheses. |
| Section 7.3: `ex:brown-circular-coefficients` and the following cumulant explanation; brief mention in Introduction 1.4 | [C_F0173: complete coefficient and cumulant argument](../../../claims/Yin_C_F0173_v1.md#circular-example-statement); [DG24, Theorem 2.9 and Definition 2.10](../../../audits/literature/DG24/Yin_U001.md#dg24-u001) supplies the operator-valued circular terminology. | [Original independent coefficient/cumulant finding](../../../audits/reviews/Yin_R_F0130_v1.md#circular-example-independent-review) covers the example, complete local cumulant proof, source use and hypothesis interface. The Brown and spectral proofs retain their existing local inputs. |

The [open manuscript problems](hexagon/review.md) concern the Hexagon manuscript.
The [document README](hexagon/readme.md) gives the source files and build instructions.

The current [introduction organization](conventions.md#intro-result-organization) presents the Hilbert--Schmidt formula, positive-pencil theorem, capacity corollary and proposition on the radial Brown measure as explicit results in Subsections 1.3--1.4.
Their proofs remain in Sections 4, 5 and 7.

## Writing References and Build Status

Primary style model: MSY23, as designated in the [writing profile](../../../../profiles/Yin/writing/readme.md#primary-model); the selected [MSY23 presentation observations](../../../audits/literature/MSY23/readme.md#presentation-observations) are recorded in its audit.
[MS24](../../../audits/literature/MS24/readme.md#presentation-observations) supplies determinant/capacity terminology and motivating exposition.
MS17 supplies operator-valued and Brown-measure conventions; Miy22 supplies the Fock-space realization.
The earlier mathematical inputs remain locally available.
Public AK20 and Bia97 were acquired and statement-checked for precise related-work attribution; see their [AK20](../../../audits/literature/AK20/readme.md) and [Bia97](../../../audits/literature/Bia97/readme.md) reading records.
No substantial source prose was reused.

The Hexagon source tree contains seven included sections without appendices.
The [latest build record](hexagon/readme.md#latest-build) describes the last recorded compilation, which predates the current source edits.
