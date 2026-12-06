# F0008: Current Exposition Revision Opinions

These opinions concern the exposition of the [current manuscript](<main.tex>), using [F0001](<../../Yin_T_F0001/paper/main.tex>) as the requested comparison model.
F0001's [post-theorem explanations](<../../Yin_T_F0001/paper/sections/introduction.tex#L140-L147>) and [purpose-led coordinate-map argument](<../../Yin_T_F0001/paper/sections/preliminaries.tex#L61-L88>) illustrate the relevant allocation of detail: explain consequential constructions and reductions, while allowing suitable standard inputs and symmetric cases to remain concise.
This comparison does not adopt F0001's manuscript-specific organization or authorship declarations.
The existing [section plan, retained comparisons and Brown-application choices](<../conventions.md#expanded-manuscript-selection>) remain the working constraints.
The exposition suggestions below are optional, unlike the concrete referential correction identified separately; the disclosure discrepancy requires clarification rather than an inferred change of authorial choice.

## Correct the identity cited when excluding the origin

In the proof of `prop:brown-radial-details`, the sentence beginning ["At zero the first critical identity"](<sections/spectral.tex#L275-L290>) has the wrong referent.
The equality that becomes \(0=Y^{-*}\) when \(a_z=0\) and \(\rho=0\) is the second of the [two identities in `eq:boundary-identities`](<sections/main-proof.tex#L178-L183>), namely \(a_z=Y^{-*}+\rho(Y^*)\).
Replace the ordinal reference by that explicit identity, or refer to the second identity.
This is a required referential correction under the [precision and concrete-referent defaults](<../../../../../framework/rules/writing.md#L259-L280>), not a change to the spectral argument or a finding of a proof gap.

## Give the general formula a nearer interpretive bridge

Optional: supplement the [discussion immediately after `thm:main`](<sections/introduction.tex#L82-L141>) with a short explanation of how the positive trial, the real-linear solve and the quadratic correction fit the proof strategy.
The introduction already has an accurate [proof-mechanism paragraph](<sections/introduction.tex#L242-L249>); the issue is its distance from the unfamiliar functional, not the absence of an outline.
A brief connection to `eq:scaled-minimum` and the regularized optimizer would make the role of \(b\) concrete without repeating the proof or introducing another variational problem.
In [Section 3.1, before `eq:regularized-objective`](<sections/main-proof.tex#L7-L54>), state the local target \(\min_c\mathcal F_\varepsilon(c)=2m\log\Delta_\varepsilon(S)\), explain that \(c=\varepsilon^2b\) is the scaled trial, and identify \(\operatorname{Tr}c\) as the term controlling escape to infinity.
The target and rescaling are proved later in [Section 3.3](<sections/main-proof.tex#L130-L164>), but stating their purpose earlier would prevent readers from having to reconstruct why this particular regularization was chosen.
Retain the real-linear positivity estimate and the critical-point sign argument; this suggestion concerns orientation, not replacing those arguments with an appeal to convexity.

## Make the passage to the resolvent block explicit

Optional: in [Section 3.2, between `eq:signed-inverse` and `eq:physical-block`](<sections/main-proof.tex#L94-L128>), specify the diagonal scalar factors that transform \(\mathfrak q\) into \(\mathscr R\), rather than referring only to the "corresponding diagonal scalars."
One displayed relation, or a comparably explicit block calculation, would clarify how the signed block equation becomes the Dyson equation with the required imaginary-part sign.
This transition is the payoff of the preceding proof that \(P>0\); make that connection visible while retaining the uniqueness argument and its conclusion about every critical point.

## State the targets of the quadratic-comparison calculations

Optional: before the change of variables in the [proof of `prop:hs-comparison`](<sections/imaginary-hs.tex#L219-L258>), explain that the transformed Hilbert--Schmidt solution \(w=c^{1/2}h_bc^{1/2}\) is Hermitian whereas \(X=c^{1/2}Z_bc^{1/2}\) need not be.
Eliminating the skew-Hermitian component of \(X\) produces the effective Hermitian operator \(F\).
Then identify the comparison \(F\le\operatorname{id}+\Psi_+\) as the step that gives the energy inequality after inversion.
The subsection already [explains the two directions needed to compare the infima](<sections/imaginary-hs.tex#L136-L140>), so do not add a second generic overview or describe the global bound as missing.
Retain the congruence, Schur complement and positivity calculations: they justify the noncommutative comparison.

In [Appendix A, immediately before the positive-cone estimate](<sections/comparison-appendix.tex#L133-L159>), identify the remaining quantity as \(-\log\det Q_f+(\varepsilon/2)\operatorname{Tr}(DQ_f)\).
Apart from the overall factor \(1/m\), it is the combination left in `eq:hs-maximal-value` after substituting the corner determinant and trace identities.
Naming it before the minimization comparison would explain the matching coefficient and subsequent cancellation without requiring a backward reconstruction through several displays.
Keep the support/kernel analysis and inverse comparison in their selected appendix location.

## Relate the scalar coordinates used in the ordered formulas

Optional: beside the [isotropic action and `eq:minmax-isotropic`](<sections/ordered-minmax.tex#L98-L143>), state the one-atom specialization explicitly.
Although the scalar and isotropic actions both use \(p,q\), their \(p\)-coordinates differ: for \(\nu=\delta_a\),
\[
 \ell_{x,\delta_a,\sigma}(p,q)
   =\ell_{a-x,\sigma}(a-p,q).
\]
Beside the [matrix action `eq:minmax-matrix-action`](<sections/ordered-minmax.tex#L220-L237>), recall that for \(m=1\) and \(\eta=\sigma\operatorname{id}\), \(\mathcal H_{a_0}(u,v)=\ell_{a_0,\sigma}(u,v)\).
This small coordinate dictionary would let readers transfer the scalar calculation without silently identifying different real coordinates.
Keep the existing [distinction between isotropic covariance and strict Hilbert--Schmidt positivity](<sections/ordered-minmax.tex#L204-L219>); the dictionary does not make the two matrix cases a single hierarchy.

## Expose the stages of the matrix min--max proof

Optional: add an opening decomposition and short stage headings to the [proof of `thm:minmax-matrix`](<sections/ordered-minmax.tex#L239-L381>), comparable to the existing [three-part positive-pencil proof](<sections/positive-pencils.tex#L38-L115>).
The current transitions are accurate, but the long proof would be easier to navigate if it visibly separated existence and uniqueness of the inner maximum, convexity after maximizing, identification of the global value, and removal of regularization.
Move the explanation that the auxiliary Dyson equation proves uniqueness without restricting the free trial variables from the end of that construction to its [beginning](<sections/ordered-minmax.tex#L272-L309>).
This would distinguish the inner stationary problem from the later outer minimizer before introducing the doubled covariance and rescaled matrices.
Retain the reduced-Hessian calculation in the body and keep the specified extremum order; the suggestion neither asserts a global saddle point nor proposes a shorter proof through an exchange of extrema.

## Present the density mechanism before its stronger-hypothesis comparison

Optional: in the opening of [Section 7.5 and `lem:brown-matrix-regularizer`](<sections/spectral.tex#L420-L441>), explain that allowing a full positive matrix \(D\) supplies the arbitrary Hermitian perturbation directions used to identify the inverse Hessian.
The current introduction already says that the matrix regularizer proves Hessian positivity; the proposed sentence would explain why a scalar regularizer is enlarged for this argument.
Before [the density display in `prop:brown-optimizer-density`](<sections/spectral.tex#L492-L540>), identify the first two terms as curvature with \(b\) held fixed and the subtracted terms as the correction due to movement of the optimizer.
Retain the separate positive trace formula: positivity of the optimizer Hessian alone does not explain the sign of that difference.

Let the existing [computational interpretation, Dyson derivative comparison and stability remark](<sections/spectral.tex#L568-L600>) follow the proposition directly, and move the complete [circular-addition remark](<sections/spectral.tex#L558-L566>) after that discussion.
This would first finish the account of the two computational formulations, their stability and their convergence limits, then explain which additional hypotheses can supply uniform density control.
Preserve both contextual comparisons, the matrix-regularizer/inverse-Hessian proof and the weak-versus-pointwise distinction in the body.
A short forward reference to the [deterministic normalization check](<sections/spectral.tex#L632-L645>) would also help readers interpret the two real-direction contributions without moving the selected examples out of Section 7.6.

## Consider placing the exponential realization after the proof

Optional placement suggestion: move the intact [paragraph defining \(P(b)\) in `eq:positive-trial-matrix`](<sections/positive-pencils.tex#L31-L36>) after the proof, near the [comparison of the two optimizers](<sections/positive-pencils.tex#L121-L127>).
The paragraph already identifies \(P\) as a positive-matrix realization of the determinant objective through \(\log\det P(b)=J(b)\); the issue is its position immediately before a proof that does not use it, not a missing definition or an incorrect feasibility condition.
The proposed placement keeps \(P\) in Section 5 as selected while letting the feasibility discussion lead directly into the LMI, least feasible matrix and determinant argument.
No deletion of the display or its semantic label is proposed.

## Clarify the disclosure choice separately

The current [disclosure paragraph](<sections/introduction.tex#L258-L264>) describes ACME, human guidance and autonomous exploration but omits the model/extent and author-checking declarations still specified by the [manuscript-specific disclosure choices](<../conventions.md#L165-L175>).
The abstract still contains the [Astra text-origin sentence](<main.tex#L35-L43>).
The introduction is a protected pre-existing working change, and the current request establishes neither an override of those recorded choices nor the provenance of that edit.
Confirm which disclosure choice is current before revising either location; do not automatically restore the older wording or infer a new human-verification status.
This authority clarification is separate from the comparative exposition suggestions and does not block their consideration.
