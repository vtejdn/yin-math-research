# Almost-sure Brown measure convergence for polynomials in finite-variance Wigner matrices

Responsible writer: Yin (Sheng Yin).
This manuscript develops the completed [Task F0012](../../../tasks/Yin_T_F0012_v3.md#decision-original-brown-limit-completed).
For every fixed scalar noncommutative polynomial \(P\) in independent Wigner matrices whose entries have fixed centered laws with finite variance, it proves that the empirical eigenvalue distribution of \(P(W_N)\) converges almost surely to the Brown measure of \(P(s)\) under every coupling of the matrix sizes (Theorem A).
It also proves that the integrated contribution of the smallest singular values has summable large deviations (Theorem B).
The first version contains only the proofs of these two theorems.

- [TeX entry point, build instructions and build facts](paper/readme.md)
- [Citation map](citation.md)

The paper follows the argument rather than the research chronology.
The reductions and the linearization come first, followed by the separation of blocks at different parameters, the principal trims, joint detection, the restoration of the omitted sites and the area argument.
Each appendix proves one proposition or lemma of the main text.
The manuscript uses Yin's [author-wide policy](../../../../profiles/Yin/writing/readme.md), [free-probability policy](../../../../profiles/Yin/writing/free_probability.md) and [terminology](../../../../profiles/Yin/terminology.md).
It is an English research manuscript for free-probability and random-matrix readers.
The byline is omitted under the default for new manuscripts; this does not change the writer attribution above.

<a id="mathematical-provenance"></a>
## Mathematical provenance

| Manuscript result or argument | Responsible fixed material |
| --- | --- |
| Theorems `thm:A` and `thm:B` | [C_F0186 v47](../../../claims/Yin_C_F0186_v47.md#statement), with its base [C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#statement). |
| Coupling lemma, negative-part bound and the reduction of Theorem A to the bad-area bound; Theorem B from Theorem A (`reduction.tex`) | [The area proof of C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#area) and [the planar conclusion of C_F0186 v4](../../../claims/Yin_C_F0186_v4.md#statement). |
| Proposition `prop:hermitian` and its matrix form (`appendix-hermitian.tex`) | [C_F0186 v4](../../../claims/Yin_C_F0186_v4.md#statement), items 1–3, and its sections on rank stability, truncation, bounded differences and positive-log control. |
| Linearization, triangular blocks and the block reduction (`linearization.tex`) | [Monic constituents of C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#blocks) and [the word-chain transfer](../../../ledger/Yin_L_F0061_v2.md#linearization-transfer); Lemma `lem:free-blocks` uses the bounded triangular determinant formula of HS07, Proposition 2.24, with its short source proof and the exact trace normalization retained in [HS07-U001](../../../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) and its [monic specialization](../../../audits/literature/HS07/Yin_U001.md#monic-block-identity). |
| Separation of blocks (`separation.tex`) | [Generic separation in C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#separation) and [the reflected classes in C_F0186 v47](../../../claims/Yin_C_F0186_v47.md#nodes). |
| Lemma `lem:free-small-mass` (`appendix-small-mass.tex`) | [C_F0195 v2](../../../claims/Yin_C_F0195_v2.md#statement), part (1). |
| Lemma `lem:low-space` and the scalar sparse statement (`appendix-low-space.tex`) | [Low spaces in C_F0385 v12](../../../claims/Yin_C_F0385_v12.md#low), [C_F0385 v11](../../../claims/Yin_C_F0385_v11.md#statement), [row regularization in C_F0385 v9](../../../claims/Yin_C_F0385_v9.md#argument) and [the scalar test in C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#trims). |
| Proposition `prop:trims` (`appendix-trims.tex`) | [Principal trims in C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#trims) and the fixed-height argument of [C_F0385 v9](../../../claims/Yin_C_F0385_v9.md#trim). |
| Proposition `prop:nonaxial-detection` (`appendix-detection.tex`) | Candidate replacement in [C_F0186 v48](../../../claims/Yin_C_F0186_v48.md#app-detection); the reviewed route is [joint detection in C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#joint). |
| Proposition `prop:axial-detection` (`appendix-axial.tex`) | Candidate replacement in [C_F0186 v48](../../../claims/Yin_C_F0186_v48.md#app-axial); the reviewed route is [the axial cases of C_F0186 v47](../../../claims/Yin_C_F0186_v47.md#types) with [C_F0385 v13](../../../claims/Yin_C_F0385_v13.md#statement). |
| Proposition `prop:initial` (`appendix-initial.tex`) | [Initial groups in C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#initial) and [paired skew sites in C_F0186 v47](../../../claims/Yin_C_F0186_v47.md#packets). |
| Proposition `prop:regular` (`appendix-regular.tex`) | [Regular ratios in C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#regular), [the polarized recursion of C_F0363 v2](../../../claims/Yin_C_F0363_v2.md#argument), and [the Fourier estimate of C_F0363 v5](../../../claims/Yin_C_F0363_v5.md#fourier). |
| Uniform constants and the area argument (`area.tex`) | [The area proof of C_F0186 v46](../../../claims/Yin_C_F0186_v46.md#area) and [the planar return of C_F0186 v47](../../../claims/Yin_C_F0186_v47.md#area). |

The Task's [independent proof and contract review](../../../audits/reviews/Yin_R_F0190_v46.md#all-supports-completion) covers C_F0186 v47 and its chain.
It does not cover the candidate replacements in C_F0186 v48, which select no assessment and have been checked only by the writing agent.
Until those replacements are reviewed, the paper's joint-detection appendices rest on unreviewed arguments, although the reviewed route of v46 and v47 establishes the same conclusions.
The manuscript text has been drafted and checked by its writing agent; no separate independent review of the manuscript is claimed.
