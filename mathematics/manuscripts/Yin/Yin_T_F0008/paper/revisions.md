# Manuscript Revision Opinions

These opinions cover the writing review of Subsection 1.5 ("Proof mechanism and organization") in `paper/sections/introduction.tex`, checked against the current Section 3 proof in `paper/sections/main-proof.tex`.
Required corrections rest on the cited writing rules and the actual proof; optional suggestions state their expected reader benefit.

## Required corrections

### Undefined and improvised labels in the proof overview

The first paragraph of Subsection 1.5 uses "chiral real Dyson action", "the positive part of the critical-point defect", "the signs required by the block resolvent" and "one trace step" before the reader has any definition of these objects.
The body defines only the "real Dyson action" in `eq:chiral-dyson-action` (Section 3.2), never explains "chiral", and calls the relevant matrix $U^*U-1_m$ without naming it a defect.
Under [precise object names](../../../../../framework/rules/writing.md#precise-object-names) and the [modifier rule](../../../../../framework/rules/writing.md#direct-results-and-modifiers), which excludes terminology depending on a derivation not yet introduced, replace these labels by the mathematical content they stand for.
For example, say that the critical point satisfies the block Dyson equation of the hermitization at $i\varepsilon$, that a trace inequality shows the resulting block matrix has positive imaginary part, and that this sign condition identifies it with the expected resolvent.
Align the body with the same name: either drop "chiral" at the start of Section 3.2 or define it there as the symmetry $J_{2m}\mathscr R^*J_{2m}=-\mathscr R$ of the space $\mathcal S$.

### Inaccurate relation between the regularized objective and the Dyson action

Subsection 1.5 says the proof works by "identifying the regularized objective with a chiral real Dyson action".
In Section 3.2 the objective is not identified with the action; `eq:saddle-representation` expresses $\mathcal F_\varepsilon(c)$ as a minimum over $M$ and maximum over $Y$ of the action in the coordinates $(M,Y,c)$, and critical points of $\mathcal F_\varepsilon$ become critical points of the action.
Under the [comparison rule](../../../../../framework/rules/writing.md#mathematical-comparisons), state the actual relation, for example that the regularized objective is a partial minimum and maximum of a real Dyson action on block matrices, so its critical points solve the block Dyson equation.

### Incomplete account of the regularizer removal and of attainment

The sentence "After rescaling the trial variable, bounds obtained by testing fixed positive matrices remove the regularizer" describes only the upper bound in Section 3.3; the lower bound there is the trivial inequality $\varepsilon^2\Tr_m b\ge0$, and the conclusion also uses the monotone convergence $\log\Delta_\varepsilon(S)\downarrow\log\Delta(S)$.
The attainment sentence starts from "a critical point yields an explicit two-factor Fock-space factorization", omitting the preceding Section 3.4 step in which the signed-projection trace argument makes $Y=Z_b$ invertible and gives the identities `eq:boundary-identities` on which the factorization rests, and omitting the converse direction in Section 3.5, where bounded invertibility gives attainment by continuity of the regularized minimizers.
Under the [common defaults](../../../../../framework/rules/writing.md#common-mathematical-writing-defaults) on organizing exposition around the argument and the [relationship rule](../../../../../framework/rules/writing.md#direct-result-connections), describe both directions of the attainment equivalence and the step producing the factorization in one or two plain sentences.
In the same sentence, the stacked modifiers "explicit", "direct" and "directly" add no information and can be removed under the [modifier rule](../../../../../framework/rules/writing.md#direct-results-and-modifiers).

### Roadmap terms that do not match the stated results

In the organization paragraph, Section 5 is described as giving "the order-theoretic formula for strictly positive pencils", a name used nowhere else in the manuscript, and Section 4 and Appendix A are described without the results they prove.
Under the [notation and terminology consistency requirement](../../../../../framework/rules/writing.md#common-mathematical-writing-defaults) and the [relationship rule](../../../../../framework/rules/writing.md#direct-result-connections), refer to the stated results: Section 4 proves Proposition `prop:hs-formula`, Section 5 proves Theorem `thm:positive`, and Appendix A proves Lemma `lem:hs-global` used in Section 4.

## Optional suggestions

### Mechanisms of the secondary results

Subsection 1.5 is titled "Proof mechanism" but explains only Theorem `thm:main`.
One sentence each for Proposition `prop:hs-formula` (the change of variables of Lemma `lem:hs-coordinates`, the pointwise comparison in one direction and the global comparison of Appendix A in the other) and for Theorem `thm:positive` (the Fock-space square completion `eq:fock-square`, the Cauchy--Schwarz argument making $E_m(S^{-1})$ the least feasible matrix, and strict concavity of the derivative along segments) would let readers of the introduction see how these results are obtained, as the [author default policy](../../../../../profiles/Yin/writing/readme.md#default-policy) asks for the main proof mechanism.

### Contrast with the centered method

The introduction already notes, at the end of Subsection 1.2, that the proof uses the Dyson equation rather than the centered determinant identity.
Moving or repeating that contrast at the start of Subsection 1.5, with a short phrase on what the centered argument of Mai and Speicher relies on, would make the novelty of the mechanism easier to find.
