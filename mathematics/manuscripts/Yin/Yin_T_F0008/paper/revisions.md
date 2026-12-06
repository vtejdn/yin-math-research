# Writing Revision Opinions

## Corrections Required by the Current Writing Rules

### Normalize the opening finite-dimensional comparison

In [the opening determinant comparison](<sections/introduction.tex#L14>), replace “extends the absolute determinant of a finite matrix” with “extends the normalized absolute determinant of a finite matrix”.
Under the trace convention in `def:determinant-capacity`, the finite-dimensional expression is $|\det b|^{1/m}$, not $|\det b|$.
The definition itself is already correct; only the introductory description needs adjustment to satisfy the [normalization convention](<../../../../../profiles/Yin/terminology.md#L28>).

### Distinguish the inner objective from the absorbed prefactor

In [the attainment argument](<sections/main-proof.tex#L253-L255>), the phrase “the expression minimized in” `eq:main-determinant` is identified with $\exp(\mathcal V(b)/(2m))$.
However, [the displayed main formula](<sections/introduction.tex#L104-L113>) leaves $e^{-1/2}$ outside the infimum, so its inner expression is $\exp((\mathcal V(b)+m)/(2m))$.
Use: “The expression inside the infimum in \eqref{eq:main-determinant} is $\exp((\mathcal V(b)+m)/(2m))$, so it has exactly the same minimizers and critical points as $\mathcal V$.”
Alternatively, explicitly absorb the prefactor before asserting the original pointwise identity.
This satisfies the [distinction between pointwise identities and equality of optimizers](<../../../../../framework/rules/writing.md#L350-L354>).
The positive constant does not change the minimizers or critical points; no change to the main theorem is suggested.

### Restore the selfadjoint hypothesis in the isotropic recovery example

The separate paragraph beginning [“For isotropic covariance”](<sections/spectral.tex#L611-L613>) invokes `prop:minmax-isotropic` and a one-dimensional spectral density without explicitly carrying forward the selfadjoint-coefficient condition from the preceding paragraph.
Begin instead: “When the coefficients are selfadjoint and $\eta(b)=\sigma\tr_m(b)1_m$, Proposition~\ref{prop:minmax-isotropic} reduces the calculation to the two real variables $p,q$.”
Keep the distinction between this spectral density on the real line and the planar Brown densities.
Isotropy alone is not the full hypothesis of the cited proposition, and the [manuscript's recovery-example choice](<../conventions.md#L85-L92>) requires the hypotheses of these examples to remain explicit.
This corrects the scope of the local summary, not the statement of the cited proposition.

### Make the printed bibliography follow the adopted reference-list policy

The [reference-list policy](<../../../../../profiles/Yin/writing/readme.md#L303-L326>) requires formal publication details for published works, an arXiv identifier and year for unpublished arXiv preprints, and accurate sentence-case titles.
The selected style actually prints `note` for both [articles](<yin-amsalpha.bst#L734-L749>) and [miscellaneous entries](<yin-amsalpha.bst#L904-L912>), but its [declared input fields](<yin-amsalpha.bst#L85-L111>) do not include `eprint` or `url`.
Consequently, remove the printed preprint-edition commentary from [DG24](<references.bib#L299-L312>) and [HL00](<references.bib#L326-L338>), and the expanded-publication history from [GGOW20](<references.bib#L161-L175>).
Preserve any necessary inspected-edition information and theorem or page locators in the existing [citation map](<../citation.md>) and source records rather than erasing the provenance or silently changing editions.
Conversely, [Bel15](<references.bib#L214-L223>) and [AK20](<references.bib#L314-L324>) currently place their arXiv identifiers only in fields that this style does not read, while their printed notes contain revision dates rather than the identifiers.
Put the required identifiers into a field that the selected style prints, or make a narrowly scoped style adjustment; do not assume that storing an `eprint` field makes it visible.
The [title formatter](<yin-amsalpha.bst#L400-L405>) also applies `change.case$`, so protect the proper name “Neumann” in the HL00 and [Zho26](<references.bib#L364-L376>) titles, for example as `von {Neumann}`.
These are source-level formatting findings; they do not constitute a check of the generated bibliography's layout or labels.

### Correct genuine local definitions and sentence endings

In [the opening of the imaginary-shift section](<sections/imaginary-hs.tex#L4-L10>), define the newly centered local operator by $T:=\sum_j a_j\otimes s_j=T^*$, following the [definition-equals rule](<../../../../../profiles/Yin/writing/readme.md#L166-L173>).
The accompanying specialization of $\eta$ and the identity $S=a_0+T$ need not be mechanically changed to definitions.
End that display with a period before the new sentence “For the formula”.
Likewise, [the first pencil display in the Dyson section](<sections/dyson.tex#L9-L14>) should end the sentence before the capitalized “Put”, rather than joining the two sentences with a comma.
These are localized notation and syntax corrections, not a request to replace every equality sign or alter mathematical hypotheses.

## Optional Revisions and Polishing

### State the critical-point assumption before using stationarity

At the start of [the regularized critical-point analysis](<sections/main-proof.tex#L56-L69>), consider replacing the second sentence by “Fix a critical point $c>0$ of $\mathcal F_\varepsilon$, and put $Y:=Y_{\varepsilon,c}$.”
Introduce `eq:regularized-critical` with “The vanishing first variation in every selfadjoint direction gives”.
This would make the condition used in the calculation immediately visible, following the [guidance on hypotheses and logical dependencies](<../../../../../framework/rules/writing.md#L259-L275>).
The current subsection already indicates that it identifies critical points, so this is optional signposting, not a finding of an unstated hypothesis or a missing proof.

### Announce the two comparisons needed for the Hilbert--Schmidt formula

At [the opening of the strict-domain proof](<sections/imaginary-hs.tex#L136-L150>), add a short explanation of how `lem:hs-coordinates`, `prop:hs-comparison` and `lem:hs-global` fit together.
For example:

> The change of variables below matches the determinant factors, but not generally the quadratic corrections.
> We prove equality of the infima by combining a pointwise comparison with a separate global bound.

The [closing discussion](<sections/imaginary-hs.tex#L284-L309>) already explains this distinction correctly; introducing the idea earlier would help readers understand why the global comparison is necessary.
Keep the noncommuting example and both comparison directions.
This borrows the useful habit of explaining relationships between results in the [F0001 introduction](<../../Yin_T_F0001/paper/sections/introduction.tex#L140-L213>), without importing its structure or manuscript-specific choices.

### Identify the congruence used in the correction comparison

In [the proof of `prop:hs-comparison`](<sections/imaginary-hs.tex#L218-L245>), the statement that $K+\Psi J$ is a congruence of $\mathcal T_b$ can be made immediately checkable.
With $c=c_b$, write

$$
\mathcal P(X):=c^{-1/2}Xc^{-1/2},\qquad
K+\Psi J=\mathcal P\,\mathcal T_b\,\mathcal P.
$$

Explain that $\mathcal P$ is selfadjoint and invertible for the real Hilbert--Schmidt inner product, and then invoke the existing quadratic-form bound.
The current transformed equations already encode this calculation; spelling it out would clarify the positive-definiteness step that supports the Schur complement, without adding another lemma.

### Give the comparison appendix its mathematical strategy before the auxiliary inverse bound

After [the target regularized estimate](<sections/comparison-appendix.tex#L4-L20>), add a brief explanation of the support-and-kernel elimination used later.
For example:

> We maximize the regularized difference over the constant term.
> At a maximizer, the Dyson equation makes the determinant contribution on the support of the real part equal to one.
> Eliminating this corner leaves a positive matrix equation on the kernel, to which Lemma~\ref{lem:imaginary-minimum} applies.

This explains why the inverse comparison precedes the corner decomposition and how the proof returns to positive-cone minimization.
The current subsection structure and complete corner calculations should remain.

### Specify the real-to-complex identification for the inverse Hessian

In [the statement of `lem:brown-matrix-regularizer`](<sections/spectral.tex#L422-L438>), the Hessian is defined on the real space of Hermitian matrices, whereas complete positivity is a property of the displayed complex-linear matrix map.
Consider the following introduction to `eq:brown-inverse-hessian`:

> The real Hessian $\mathfrak H_D$ is positive definite.
> Its inverse on Hermitian matrices extends complex-linearly to a completely positive map on $M_m(\mathbb C)$.

The displayed formula already supplies this extension; the extra phrase makes the object types explicit without changing the argument or asserting global convexity.

### Name the normalization used for auxiliary Dyson uniqueness

In [the uniqueness step for the inner matrix maximizer](<sections/ordered-minmax.tex#L285-L295>), replace “and adjunction if needed” with a definite choice of sign or adjoint and congruence.
For example, put $\mathbb D:=\operatorname{diag}(D,D)$ and identify the normalized solution $-\mathbb D^{1/2}\mathcal G\mathbb D^{1/2}$, whose imaginary part is negative, together with its congruenced mean and covariance.
This connects `eq:minmax-auxiliary-dyson` directly to the fixed convention in the Dyson section, rather than leaving the operation to an “if needed” instruction.
The suggestion concerns the clarity of the reduction, not a claim that uniqueness has not been proved.

### State the density subsection's regularized scope at its entrance

At [the beginning of the optimizer-density subsection](<sections/spectral.tex#L420-L423>), consider adding: “We first compute the density of the regularized Brown measure for $\varepsilon>0$; the passage to $\mu_T$ below is weak convergence.”
This would orient the reader before the matrix-regularizer lemma and Hessian calculation.
Retain the [later warning](<sections/spectral.tex#L584-L585>) that weak convergence does not imply pointwise density convergence or absolute continuity for arbitrary coefficients, as well as the explicitly stronger hypotheses in the circular-addition comparison.

### Make two introductory transitions explicit

In [the capacity-reduction calculation](<sections/introduction.tex#L139-L146>), say “substituting $b=tc$ and letting $t\rightarrow\infty$” before the displayed limit.
The direction is inferable from the formula, but need not remain implicit.
At [the beginning of the Brown-measure subsection](<sections/introduction.tex#L206-L208>), consider “For arbitrary complex coefficient matrices, let $T:=a_0+\sum_j a_j\otimes s_j$”.
The preceding selfadjoint assumption is already limited to its own subsection; this reminder would simply help readers notice the return to the general setting.

### Describe the abstract's LMI minimum as a constrained optimization

In [the abstract](<main.tex#L39-L41>), replace “Strictly positive pencils admit a minimum over a linear matrix inequality” with “For strictly positive pencils, the determinant is given by a constrained minimum whose feasible set is defined by a linear matrix inequality.”
The minimum is taken over a set of matrices, not over an inequality.
This is a wording improvement rather than a change in mathematical content, and it should not displace the principal determinant formula and attainment result or alter the chosen AI disclosure.
