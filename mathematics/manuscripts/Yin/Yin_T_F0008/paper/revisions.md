# Manuscript Revision Opinions

This file records current writing-review opinions for `paper/main.tex` and its included sections in `paper/sections/`, together with directly coupled manuscript bibliography and tracking records.
Required corrections are grounded in effective rules under the four writing layers or concrete wording, notation, layout, and bibliographic defects.
Optional suggestions identify clarity and presentation improvements whose omission does not violate a governing rule.

## Required corrections

### Missing article in the abstract

In `paper/main.tex`, the abstract states that the infimum is attained if and only if the pencil is "invertible as bounded operator".
Under the common wording check in [writing rules](../../../../../framework/rules/writing.md#manuscript-writing-rule-checks), insert the missing indefinite article so the sentence reads "invertible as a bounded operator".

### Unstated empty-noise case ($n=0$) in the setup

In `paper/sections/introduction.tex`, Section 1.1 ("Background and notation") and Definition `def:affine-pencil` introduce $s_1,\ldots,s_n$ and $S:=a_0+\sum_{j=1}^n a_j\otimes s_j$ without specifying that $n=0$ (the deterministic case with empty sum and $\eta=0$) is permitted.
Later proofs explicitly branch on $n=0$ in `paper/sections/main-proof.tex` (Section 3.4, "When $n=0$") and `paper/sections/positive-pencils.tex` (Section 5.2, "If $n=0$"), and Sections 4 and 7 also allow $\eta=0$.
In addition, the "Positivity from coefficients" paragraph in `paper/sections/positive-pencils.tex` constructs the full Fock space $\bigoplus_{k\ge1}(\mathbb C^n)^{\otimes k}$ without mentioning $n=0$, unlike the immediately following paragraph.
Under [definition presentation](../../../../../profiles/Yin/writing/readme.md#definition-statements) and [common writing defaults](../../../../../framework/rules/writing.md#common-mathematical-writing-defaults), state explicitly in Section 1.1 and Definition `def:affine-pencil` that $n\ge 0$ (with the empty sum equal to zero), and align the opening of the proof in `paper/sections/positive-pencils.tex` so the $n=0$ branch is handled consistently across both steps.

### Undefined subscripted determinant symbols $\Delta_\tau$ and $\Delta_\varphi$

Throughout `paper/sections/ordered-minmax.tex` (Sections 6.1--6.4, including Propositions `prop:minmax-scalar` and `prop:minmax-isotropic`, Theorem `thm:minmax-matrix`, Remark `rem:minmax-square-completion`, and their proofs), the text writes $\Delta_\tau$ and $\Delta_\varphi$ eleven times without defining either symbol.
Section 1.1 defines bare $\Delta$ (and $\Delta_m$ for finite matrices), and Sections 1--5, 7, and Appendix A consistently write $\Delta(\cdot)$ without a state subscript.
Under the cross-section notation check in [writing rules](../../../../../framework/rules/writing.md#manuscript-writing-rule-checks) and [manuscript conventions](../conventions.md), replace $\Delta_\tau$ and $\Delta_\varphi$ by $\Delta$ throughout `paper/sections/ordered-minmax.tex`, or define the subscripted notation explicitly if a distinction is intended.

### Inconsistent Hilbert--Schmidt norm notation and unused inner-product alias

Sections 6.3 (`paper/sections/ordered-minmax.tex`, writing $\|u\|_2$ and $\|v\|_2$), 7.5 (`paper/sections/spectral.tex`, writing $\|k\|_2$), and Appendix A (`paper/sections/comparison-appendix.tex`, writing $\|a\|_2$) use the norm $\|\cdot\|_2$ without ever defining it, whereas Section 4 (`paper/sections/imaginary-hs.tex`, Remark `rem:capacity-congruence` and Proposition `prop:hs-comparison`) defines and uses $\|\cdot\|_{\mathrm{HS}}$ for the same Frobenius/Hilbert--Schmidt norm.
Separately, Section 6.3 defines the alias $\langle x,y\rangle_2:=\operatorname{Tr}(x^*y)$, which duplicates the standing pairing $\langle x,y\rangle:=\operatorname{Tr}(x^*y)$ already introduced in Sections 1.3 and 2.3 and is never used afterward.
Under [notation in context](../../../../../framework/rules/writing.md#notation-in-context) and the cross-section notation check in [writing rules](../../../../../framework/rules/writing.md#manuscript-writing-rule-checks), standardize on a single Hilbert--Schmidt norm symbol defined at first use across Sections 4, 6, 7, and Appendix A, and remove the unused alias $\langle x,y\rangle_2$ in Section 6.3.

### Mixed terminology between "selfadjoint" and "Hermitian"

Across `paper/sections/imaginary-hs.tex` (proof of Lemma `lem:hs-coordinates`), `paper/sections/ordered-minmax.tex` (proof of Theorem `thm:minmax-matrix` and Remark `rem:minmax-square-completion`), `paper/sections/spectral.tex` (Section 7.5, including Lemma `lem:brown-matrix-regularizer` and Proposition `prop:brown-optimizer-density`), and `paper/sections/comparison-appendix.tex` (proof of Lemma `lem:hs-global`), the manuscript uses "Hermitian" thirteen times alongside fifty-six occurrences of "selfadjoint", including both terms within the same proof.
Under the terminology-consistency check in [writing rules](../../../../../framework/rules/writing.md#manuscript-writing-rule-checks) and [style selection](../../../../../profiles/Yin/writing/readme.md#style-selection), standardize on "selfadjoint" for matrices $x=x^*\in M_m(\mathbb C)$ throughout.

### Local symbol shadowing, incomplete Fock-space action, and duplicated Fock setup

Several local notation and setup issues affect readability across Sections 2, 3, and 5 under [notation in context](../../../../../framework/rules/writing.md#notation-in-context), [defining equality](../../../../../profiles/Yin/writing/readme.md#defining-equality), and [definition citations](../../../../../profiles/Yin/writing/readme.md#definition-citations).
In `paper/sections/dyson.tex` (Section 2.1, uniqueness proof of the Dyson equation), $W$ and $V$ are introduced for $iG$ and $-i(w1_d-A)$ in the HRFS07 comparison sentence and then immediately reassigned in the same paragraph to $V_j:=-\operatorname{Im}G_j$, $W:=V_1^{-1/2}DV_2^{-1/2}$, and $V:=-\operatorname{Im}G$; choose distinct local symbols for the two steps.
In `paper/sections/main-proof.tex` (Section 3.4), the orthonormal basis $e_1,\ldots,e_n$ of $\mathbb C^n$ is introduced without stating that $\ell_j$ acts by prepending $e_j$ (so $e_1,\ldots,e_n$ goes unused even though the degree-raising step and $\ell_j^*\Omega=0$ depend on that action), the dummy operator $A\in\{A_{\mathrm{ann}},A_{\mathrm{cr}}\}$ shadows the standing hermitization drift block $A$ used earlier in Section 3, the computed adjoint formula $\Psi^*(x):=\sum_{j=1}^n x_j^*xx_j$ uses `:=` instead of `=` and unnecessarily redefines the standing pairing $\langle x,y\rangle:=\operatorname{Tr}(x^*y)$, and $q:=1-\|H\|^{-1}$ duplicates $1-\delta$ with $\delta:=\|H\|^{-1}$ introduced immediately above (while colliding with the minimizer letter $q$ in Theorem `thm:positive`).
In `paper/sections/positive-pencils.tex` (Section 5.2, proof of Theorem `thm:positive`), the full Fock space $\mathcal F$, left creation operators $\ell_j$, vacuum vector $\Omega$, and the exact citation `\cite[Section 2.1, pp.~3--5]{Miy22}` are all re-introduced from scratch despite already appearing in Section 3.4, and bare $I$ denotes $I_{\mathcal F}$ in the creation relations before shifting to $1_m\otimes I_{\mathcal F}$ in `\eqref{eq:fock-square}` and the Cauchy--Schwarz step.
State the prepending action of $\ell_j$ on $e_1,\ldots,e_n$ once in Section 3.4, rename the dummy operator $A$, replace `:=` with `=` in the adjoint formula for $\Psi^*$ (dropping the repeated pairing definition), simplify $q$ to $1-\delta$ (or one consistent parameter), and have Section 5.2 refer back to Section 3.4 for the Fock-space realization and `Miy22` citation while writing $1_m\otimes I$ explicitly to match Section 3.4.

### Cross-section notation drift in limits, expectation brackets, identities, indicators, and sign operators

Five smaller cross-section notation inconsistencies appear across the sections under [mathematical symbols](../../../../../profiles/Yin/terminology.md#mathematical-symbols), [manuscript conventions](../conventions.md), and [writing rules](../../../../../framework/rules/writing.md#manuscript-writing-rule-checks).
First, limit expressions mix `\rightarrow`, `\to`, and the visibly longer `\longrightarrow` across `paper/sections/introduction.tex` (Section 1.2), `paper/sections/main-proof.tex` (Sections 3.1, 3.4, and 3.5, including `\longrightarrow` and `\rightarrow` in the same sentence in Section 3.4), `paper/sections/positive-pencils.tex` (Section 5.2), `paper/sections/ordered-minmax.tex` (Sections 6.1 and 6.3), `paper/sections/spectral.tex` (Section 7.3), and `paper/sections/comparison-appendix.tex` (Appendix A); use `\rightarrow` by default for limits (preserving `\downarrow` where decreasing approach matters).
Second, `paper/sections/dyson.tex` (Definition `def:cauchy-transform` and the moment recursion) uses square brackets $E_d[\cdots]$, whereas the rest of Section 2 and all other sections use parentheses $E_m(\cdots)$ and $E_{2m}(\cdots)$; change both bracketed occurrences to parentheses.
Third, `paper/sections/introduction.tex` (opening paragraph of Section 1.1) writes $T-zI$ before introducing $1_m$, whereas subsequent passages in Sections 1.1 and 1.4 write $T-z1_m$ in line with [manuscript conventions](../conventions.md); align $T-zI$ with $T-z1_m$ or clarify that $I$ denotes the ambient unit for a general operator $T\in\mathcal M$.
Fourth, `paper/sections/main-proof.tex` uses bold $\mathbf{1}_{[0,\infty)}$ and $\mathbf{1}_{(0,\infty)}$ for spectral projections, whereas `paper/sections/spectral.tex` uses plain $1_{\{0\}}$ (Section 7.2) and $1_{\{|z|^2<v\}}$ (Section 7.6), which visually resemble the matrix identity $1_m$; use $\mathbf{1}$ consistently for indicator functions and spectral projections.
Fifth, `paper/sections/ordered-minmax.tex` (Section 6.1) writes `\operatorname{sgn}`, whereas `paper/sections/comparison-appendix.tex` (Appendix A) writes `\operatorname{sign}`; choose one operator name throughout.

### Double thin-space and fraction-spacing misuse of `\dd` in Section 6

In `paper/main.tex`, `\dd` is defined as `\,d`, which already inserts a leading thin space.
In `paper/sections/ordered-minmax.tex` (Section 6.2, proof of Proposition `prop:minmax-isotropic`), four integrals write `\,\dd\nu(t)` or `\,\dd x` (inserting a double thin space before `d`) and four derivatives write `\frac{\dd\mu_S}{\dd x}` or `\frac{\dd}{\dd x}` (inserting unwanted leading thin spaces inside fraction numerators and denominators).
Under the macro-consumer check in [writing rules](../../../../../framework/rules/writing.md#manuscript-writing-rule-checks), drop the redundant `\,` before `\dd` in integrals and use plain `d` (or a separate unspaced differential macro) inside derivative fractions.

### Sentence-oriented source layout splits in TeX prose

Under [sentence-oriented source layout](../../../../../framework/rules/organization.md#sentence-oriented-source-layout), each natural sentence in maintained prose belongs on a single physical line.
Two sentences in `paper/sections/introduction.tex` (Section 1.1, split after semicolons before `see \cite[Section 1.11 and Chapter 2, Section 2]{MS17}.` and `see also \cite{FK52,Gur04}.`) and one sentence in `paper/sections/main-proof.tex` (Section 3.1, split after a colon before the inline trace identity `$\operatorname{Re}\Tr(X^*a_jY^*a_j)=\ldots$.`) are each broken across two physical lines.
Join each split sentence onto one line (or place the trace verification in `paper/sections/main-proof.tex` in a displayed equation if preferred).

### Bibliography formatting, title-case protection, and canonical-file drift

When `paper/references.bib` is processed by `paper/yin-amsalpha.bst`, several entries violate [manuscript bibliography policy](../../../../../profiles/Yin/writing/readme.md#manuscript-references) or drift from the canonical [references.bib](../../../../literature/references.bib) under [citations and bibliography](../../../../../framework/rules/writing.md#citations-notation-and-versions).
Because `format.title` in `paper/yin-amsalpha.bst` applies `"t" change.case$`, unprotected proper names in three titles will render in lowercase: `Dyson` in `AEK19`, `non-Hermitian` in `BSS18` (already brace-protected as `non-{Hermitian}` and `{Hermitian}` in the canonical bibliography, leaving the manuscript subset out of sync), and `Brown` in `BYZ24`; in addition, `HL00` writes `{R}-Diagonal` (upright roman `R`) instead of `{$R$}-diagonal` (as in canonical `references.bib`, `DG24`, and the manuscript prose).
For book entries, `MS17` combines `publisher = {Springer New York}` with `address = {New York}` (printing "Springer New York, New York"), prints a physical-description `note = {First edition; xiv + 336 pages}`, and retains a stray `journal` field, while `BV04` omits `address = {Cambridge}`.
For unpublished arXiv preprints, `paper/yin-amsalpha.bst` prints both `year` and `note` on `@misc` entries, causing `MS24` (`year = {2024}` and `note = {Public preprint, arXiv:2406.15922v1 (2024).}`) to print the year twice alongside a stray `journal` field, and the five arXiv `@misc` entries (`MS24`, `BCG25`, `Bel15`, `Kun26`, `AK20`) format their printed arXiv details inconsistently between `note` ("Public preprint", "Preprint") and `howpublished`, all carrying version suffixes.
In `ACSY24`, the `author` field uses raw UTF-8 `Cébron` instead of BibTeX-safe `C{\'e}bron` (contrasting the TeX accent escapes used in `AEK19`, `BSS18`, `AK20`, `AK26`, and `HS09`), which risks mangled sorting or output under 8-bit `bibtex`.
Brace-protect the proper names in `AEK19`, `BSS18`, and `BYZ24`, align `HL00` with `{$R$}-diagonal` (synchronizing with canonical `references.bib` where applicable), clean `MS17` (`publisher = {Springer}`, drop `note` and `journal`) and add `address = {Cambridge}` to `BV04`, unify the printed format of the five unpublished arXiv `@misc` entries without repeating the year in `MS24`, replace `Cébron` with `C{\'e}bron` in `ACSY24`, and optionally normalize the single-hyphen `pages` ranges in `Gur04`, `GGOW20`, and `HL00` to `--`.

### Stale citation-map locator and incomplete review-anchor link

In `citation.md` (under `Spe26`), the third row lists `paper/sections/imaginary-hs.tex, positive-matrix formula discussion` separately from the fourth row `rem:hs-strict-domain`, whereas both `\cite{Spe26}` occurrences in `paper/sections/imaginary-hs.tex` currently reside inside Remark `rem:hs-strict-domain`.
In `readme.md` (Documents and Scope table, row covering `C_F0170_v2` and `C_F0171_v2`), the review link `[Isolated C_F0170_v2 and C_F0171_v2 reviews, 2026-12-11]` targets only `Yin_R_F0392_v3.md#c-f0171-v2-finding`, omitting the separate `#c-f0170-v2-finding` anchor in that review file.
Under [manuscript review and citation records](../../../../../framework/rules/writing.md#manuscript-review-and-citation-records), update the `Spe26` locator in `citation.md` to reflect that both uses occur inside `rem:hs-strict-domain`, and link both finding anchors in `readme.md`.

## Optional suggestions

### Unused preamble macro `\E`

`paper/main.tex` defines `\newcommand{\E}{\mathbb E}` without using `\E` anywhere in the manuscript; removing the unused macro keeps the preamble clean.

### Preprint edition qualifiers on citations to published journal articles

In `paper/sections/spectral.tex`, six citations to journal articles (`BSS18`, `HL00`, `AK26` twice, `Zho26`, and `BYZ24`) carry `"arXiv version"` or `"author preprint"` locators, whereas `paper/yin-amsalpha.bst` prints only formal journal publication metadata for `@article` entries under [manuscript bibliography policy](../../../../../profiles/Yin/writing/readme.md#manuscript-references), leaving readers without a printed arXiv or preprint identifier in the reference list.
Retaining those qualifiers is truthful whenever only the preprint edition was inspected; verifying the matching theorem and section numbers in the published journal versions would allow dropping the preprint qualifiers cleanly, or otherwise identifying the specific preprint where helpful for reader lookup.

### Uniform directional-variation notation

In `paper/sections/main-proof.tex` (Section 3.2, `dc`) and `paper/sections/spectral.tex` (Section 7.5, `da`), short first-variation calculations use informal differentials `dc` and `da`, while neighboring derivative steps use explicit directional derivatives such as `D_D b_D[k]` or `\left.\frac{d}{dt}\right|_{t=0}`.
Adopting one explicit directional-variation notation across Sections 3.2 and 7.5 would make those derivative steps more uniform for the reader.

### Local expository polish in Sections 1, 2, 6, 7, and Appendix A

In `paper/sections/introduction.tex` (Subsection 1.3), restating briefly inside Proposition `prop:hs-formula` and Theorem `thm:positive` that $a_0,\ldots,a_n$ are selfadjoint (rather than relying only on the preceding subsection sentence) would make those environments self-contained for readers jumping directly to the statements.
In `paper/sections/dyson.tex`, introducing $Q_k:=E_d(K^k)$ before the moment recursion and writing $r,s\ge 0$ beneath the sum $\sum_{r+s=k-2}$ would read more smoothly, and broadening the opening sentence of Section 2.4 ("We record two tools for identifying spectral gaps...") would reflect that the positive-map spectral-radius lemma is also used independently in Sections 4--7.
In `paper/sections/ordered-minmax.tex`, naming $\lambda_1,\ldots,\lambda_m$ explicitly as the eigenvalues of $a_0$ (counted with multiplicity) when defining $\nu:=m^{-1}\sum_{j=1}^m\delta_{\lambda_j}$ in Section 6.2 and adding a bracketed title to Remark `rem:minmax-square-completion` in Section 6.4 would match the style of all other twelve remarks.
In `paper/sections/spectral.tex` (Section 7.5), keeping $a_0$ and $\mathcal V$ inside Lemma `lem:brown-matrix-regularizer` (rather than locally renaming them to $a$ and $\mathcal V_a$ when the constant term is fixed throughout the lemma) would avoid an unnecessary symbol shift before Proposition `prop:brown-optimizer-density`.
In `paper/sections/comparison-appendix.tex` (Appendix A), the final perturbation step could substitute directly into the immediately preceding displayed identity for the perturbed operator rather than citing the broad range `\eqref{eq:hs-kernel-determinant}--\eqref{eq:hs-effective-equation}`.
