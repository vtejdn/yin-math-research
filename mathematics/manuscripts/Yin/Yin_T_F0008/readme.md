---
author: Yin
---

# Yin_T_F0008: Affine Semicircular Determinant Manuscript

Primary goal: [Yin_T_F0008](../../../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
Current manuscript: **A variational formula for affine semicircular determinants**, [TeX entry](paper/main.tex), [build and writing record](paper/readme.md).
Generated PDF output belongs at `paper/main.pdf`; Git tracks it as permitted by the document `.gitignore`.
The [build record](paper/readme.md#latest-build) states the build status.
Actual external citation uses and their source-evidence links are recorded in [citation.md](citation.md).

The [Hexagon submission choices](conventions.md#hexagon-submission-choices) record the selected classifications, CC0 1.0 Universal license, and Yin's declarations about generation using OpenAI Astra and human checking and understanding.
These platform-specific declarations are separate from the concise, framework-level [ACME disclosure](paper/sections/introduction.tex#L261-L267) at the end of the introduction.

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
On 2026-12-11, revised proof versions [Yin_C_F0126_v2](../../../claims/Yin_C_F0126_v2.md) and [Yin_C_F0124_v2](../../../claims/Yin_C_F0124_v2.md) (independently reviewed in [Yin_R_F0392_v1](../../../audits/reviews/Yin_R_F0392_v1.md)) and [Yin_C_F0127_v3](../../../claims/Yin_C_F0127_v3.md) (independently reviewed in [Yin_R_F0392_v2](../../../audits/reviews/Yin_R_F0392_v2.md)) were adopted into Section 3 and Appendix A.1, preserving all earlier versions untouched; the proof-version transitions and verified structural obstructions are recorded in [Yin_L_F0079_v2](../../../ledger/Yin_L_F0079_v2.md) (preserving [Yin_L_F0079_v1](../../../ledger/Yin_L_F0079_v1.md) untouched).
Manuscript work does not reopen the completed research goal.
No literature-priority determination is claimed.

## Manuscript Section Plan

The [manuscript section plan](conventions.md#expanded-manuscript-selection) has seven sections: Yin_C_F0120 introduces the strict Hilbert--Schmidt comparison, Yin_C_F0122/Yin_C_F0125 supply ordered min--max formulas, and the spectral applications follow.
Yin_C_F0126/Yin_C_F0127 remain central, with Yin_C_F0121 the secondary positive-pencil result.

The [selected Brown subsections and appendix placement](conventions.md#brown-application-plan) give the writing order, hypotheses and proof sources.
The [spectral applications](paper/sections/spectral.tex) and the [comparison appendix](paper/sections/comparison-appendix.tex) contain the arguments.

| Fixed argument | Implemented use |
| --- | --- |
| [C_F0169](../../../claims/Yin_C_F0169_v1.md) | Matrix regularization, the positive optimizer Hessian and the variational formula for the Laplacian of the regularized logarithmic potential; Section 7.5; the calculation remains in the body. |
| [C_F0170](../../../claims/Yin_C_F0170_v1.md) | Centered rho=0 radial distribution, absolute continuity away from zero, positive-capacity absolute continuity and the exact spectral disk; Section 7.3. |
| [C_F0171](../../../claims/Yin_C_F0171_v1.md) | The invertibility criterion, contour mass and restriction of atoms of the Brown measure to eigenvalues of the constant term; Sections 7.2 and 7.4. |
| [C_F0172](../../../claims/Yin_C_F0172_v1.md) | Uniform capacity lower bound and absence of atoms of the Brown measure at positive capacity; Section 7.2; the optional disk-mass bound is not included. |

The responsible C arguments select the [complete project self-review](../../../audits/reviews/Yin_R_F0177_v1.md) at its actual four separate scopes.
The fixed C, L and R materials distinguish the author's arguments from the collaborators' checks and state their scope.
No independent whole-project proof review is inferred from these self-reviewed findings.
The completed Task and existing Claim decisions remain authoritative.

## Result and Proof Provenance

Repository IDs are confined to these records and source comments; reader-facing text uses semantic labels and ordinary theorem numbering.

| Manuscript label or passage | Authoritative statement and proof | Research review |
| --- | --- | --- |
| Introduction: `eq:phase-obstruction`; preliminaries: `eq:dyson-general`, `eq:primitive`, `eq:regularized-primitive` | [Yin_C_F0119](../../../claims/Yin_C_F0119_v1.md#yin_c_f0119) | [Main contributor review](../../../audits/reviews/Yin_R_F0127_v1.md#scope-of-the-passed-review), [determinant notation check](../../../audits/reviews/Yin_R_F0127_v1.md#review-of-the-determinant-notation-addendum) and [monotonicity author check](../../../audits/reviews/Yin_R_F0173_v1.md#monotonicity-self-review), each self-reviewed at its actual scope. |
| Main theorem: `thm:main`, `eq:main-determinant`; Section 3.1–3.3 | [Yin_C_F0126_v2 general formula](../../../claims/Yin_C_F0126_v2.md#statement), chiral real Dyson-action, positive-part trace and rescaling proof (original complete proof preserved in [Yin_C_F0126_v1](../../../claims/Yin_C_F0126_v1.md#yin_c_f0126)) | [Isolated v2 review, 2026-12-11](../../../audits/reviews/Yin_R_F0392_v1.md#c-f0126-v2-finding) (historical `v1` reviews retained in [Yin_R_F0128_v1](../../../audits/reviews/Yin_R_F0128_v1.md) and [Yin_R_F0174_v1](../../../audits/reviews/Yin_R_F0174_v1.md#determinant-presentation-finding)) |
| Main theorem: attainment equivalences, `eq:main-optimizer`; Section 3.4–3.5; `eq:full-spectrum` | [Yin_C_F0127_v3 attainment](../../../claims/Yin_C_F0127_v3.md#statement), positive-part trace and direct Fock-space power-decay factorization proof (earlier hermitized-gap `v1` and two-weight `v2` proofs preserved in [Yin_C_F0127_v1](../../../claims/Yin_C_F0127_v1.md#yin_c_f0127) and [Yin_C_F0127_v2](../../../claims/Yin_C_F0127_v2.md#statement)) | [Isolated v3 review, 2026-12-11](../../../audits/reviews/Yin_R_F0392_v2.md#c-f0127-v3-finding) (earlier `v1` and `v2` isolated reviews retained in [Yin_R_F0180_v1](../../../audits/reviews/Yin_R_F0180_v1.md#current-affine-attainment) and [Yin_R_F0392_v1](../../../audits/reviews/Yin_R_F0392_v1.md#c-f0127-v2-finding)) |
| Secondary theorem: `thm:positive`, `eq:positive-minimum`, `eq:optimizer-relation` | [Yin_C_F0121 final matrix-supersolution minimum](../../../claims/Yin_C_F0121_v1.md#minimum-over-all-matrix-supersolutions), its Fock iteration and strictness proof | [Selfadjoint review and extension](../../../audits/reviews/Yin_R_F0181_v1.md#original-f0072-account) |
| Preliminaries: `eq:stieltjes-interval`, `eq:stieltjes-atom`; applications: `eq:linearized-dyson`, `eq:potential-derivatives` | [Yin_C_F0123](../../../claims/Yin_C_F0123_v1.md#yin_c_f0123); Brown construction and weak convergence imported from MS17 | [Spectral review](../../../audits/reviews/Yin_R_F0181_v1.md#new-calculations-checked) |
| Introduction: `prop:hs-formula`; Section 4: its proof, `prop:imaginary-drift`, `prop:hs-comparison`; Appendix A | [C_F0120](../../../claims/Yin_C_F0120_v1.md), [C_F0124_v2](../../../claims/Yin_C_F0124_v2.md) (spectral-calculus inverse comparison assembled with retained [C_F0124_v1](../../../claims/Yin_C_F0124_v1.md)), the fixed [quadratic energy-order comparison](../../../claims/Yin_C_F0182_v1.md#quadratic-energy-order) and the parameterization in [C_F0164](../../../claims/Yin_C_F0164_v1.md#argument) | [Isolated v2 lemma/assembly review, 2026-12-11](../../../audits/reviews/Yin_R_F0392_v1.md#c-f0124-v2-finding) and [isolated v1 whole-proof review](../../../audits/reviews/Yin_R_F0178_v1.md#affine-infimum-whole-proof). The [citation map](citation.md) identifies the public Spe26 source of the displayed formula; the strict-domain correction is local. |
| Section 6: `prop:minmax-scalar`, `prop:minmax-isotropic`, `thm:minmax-matrix`, `eq:minmax-hs-square-completion` | [C_F0122](../../../claims/Yin_C_F0122_v1.md), [C_F0125](../../../claims/Yin_C_F0125_v1.md), [C_F0164](../../../claims/Yin_C_F0164_v1.md#argument) | [R_F0181, retained scalar/isotropic account](../../../audits/reviews/Yin_R_F0181_v1.md#original-f0071-account) and [R_F0125](../../../audits/reviews/Yin_R_F0125_v1.md). Bia97 is credited for the classical spectral coordinate and density. |
| Introduction: `cor:brown-capacity`, `prop:brown-radial`; Section 7: their proofs, `prop:brown-atoms`, `prop:brown-radial-details`, `prop:brown-stable-resolvent`, `cor:brown-contour-mass`, `lem:brown-matrix-regularizer`, `prop:brown-optimizer-density` | [C_F0169](../../../claims/Yin_C_F0169_v1.md), [C_F0170](../../../claims/Yin_C_F0170_v1.md), [C_F0171](../../../claims/Yin_C_F0171_v1.md), [C_F0172](../../../claims/Yin_C_F0172_v1.md) | See the retained L author and collaborator accounts and the [project self-review](../../../audits/reviews/Yin_R_F0177_v1.md). AK20 supplies a related-work comparison under stronger flatness hypotheses. |
| Section 7.3: `ex:brown-circular-coefficients` and the following cumulant explanation; brief mention in Introduction 1.4 | [C_F0173: complete coefficient and cumulant argument](../../../claims/Yin_C_F0173_v1.md#circular-example-statement); [DG24, Theorem 2.9 and Definition 2.10](../../../audits/literature/DG24/Yin_U001.md#dg24-u001) supplies the operator-valued circular terminology. | [Original independent coefficient/cumulant finding](../../../audits/reviews/Yin_R_F0130_v1.md#circular-example-independent-review) covers the example, complete local cumulant proof, source use and hypothesis interface. The Brown and spectral proofs retain their existing local inputs. |

The [open manuscript problems](paper/review.md) concern the paper itself.
The [document README](paper/readme.md) gives the source files and build instructions.

The current [introduction organization](conventions.md#intro-result-organization) presents the Hilbert--Schmidt formula, positive-pencil theorem, capacity corollary and proposition on the radial Brown measure as explicit results in Subsections 1.3--1.4.
Their proofs remain in Sections 4, 5 and 7.

## Writing References and Build Status

Primary style model: MSY23, as designated in the [writing profile](../../../../profiles/Yin/writing/readme.md#primary-model); the selected [MSY23 presentation observations](../../../audits/literature/MSY23/readme.md#presentation-observations) are recorded in its audit.
[MS24](../../../audits/literature/MS24/readme.md#presentation-observations) supplies determinant/capacity terminology and motivating exposition.
MS17 supplies operator-valued and Brown-measure conventions; Miy22 supplies the Fock-space realization.
The earlier mathematical inputs remain locally available.
Public AK20 and Bia97 were acquired and statement-checked for precise related-work attribution; see their [AK20](../../../audits/literature/AK20/readme.md) and [Bia97](../../../audits/literature/Bia97/readme.md) reading records.
No substantial source prose was reused.

The current source tree contains seven included sections and one comparison appendix; its generated output location is `paper/main.pdf`.
The [latest build record](paper/readme.md#latest-build) describes the last recorded compilation; it predates the current source edits.
