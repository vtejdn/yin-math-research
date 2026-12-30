# Revision Opinions: A Gelfand Duality by Bloch Balls

Scope: writing review of the current [main.tex](main.tex) and all three files in `sections/` against the [general writing rules](../../../../../framework/rules/writing.md) and Yin's [author-wide writing policy](../../../../../profiles/Yin/writing/readme.md), with MSY23 and the Yin_T_F0001 manuscript as style models.
Mathematical correctness of the backing Claims was not re-examined; items marked *needs evidence* concern unsupported assertions or attributions.
Each item gives a locator, the problem, the applicable requirement and the needed action, and is marked **required** or *suggested*.

## A. Claims of scope and comparisons

1. **Required.** [main.tex#L41](main.tex#L41), [introduction.tex#L5](sections/introduction.tex#L5), [#L13](sections/introduction.tex#L13).
   The abstract says the norm and multiplication are "defined intrinsically on these scalar functions", and the introduction lists "determined intrinsically on $X$" as the feature that other approaches give up.
   The norm and product here are defined from the pair $(S(\mathcal A),\mathcal G(\mathcal A))$; the family $\mathcal G(\mathcal A)$ is extra data determined by $\mathcal A$, and $S(\mathcal A)=S(\mathcal A^{\mathrm{op}})$ shows that the state space alone cannot determine the product.
   Requirement: [truthful contributions and comparisons](../../../../../framework/rules/writing.md#common-mathematical-writing-defaults), [comparison strength](../../../../../framework/rules/writing.md#mathematical-comparisons).
   Action: state that the structure is defined from $S(\mathcal A)$ together with the family $\mathcal G(\mathcal A)$ of continuous affine maps $B^3\to S(\mathcal A)$, and rephrase the Alfsen–Shultz sentence so that the comparison is between two kinds of additional data (orientations with Jordan compressors versus $\mathcal G(\mathcal A)$), not between "direct" and "indirect" definitions.
2. **Required; needs evidence.** [introduction.tex#L13](sections/introduction.tex#L13).
   "Alfsen and Shultz … give up defining the norm and multiplication directly on these scalar functions" characterizes AS01 without a locator.
   Action: check the AS01 passage and replace the evaluative phrase by a precise description with a chapter or theorem locator.
3. **Required.** [introduction.tex#L12](sections/introduction.tex#L12).
   "recovers neither the $C^*$-norm on $\mathcal A$ nor the product" conflicts with the later use of "Kadison's isometry" ([#L58](sections/introduction.tex#L58)), which recovers the norm on self-adjoint elements.
   Action: write that Kadison's representation recovers the norm only on $\mathcal A_{\mathrm{sa}}$ and does not recover the product.
4. **Required.** [introduction.tex#L15-L16](sections/introduction.tex#L15-L16).
   "We show that every unital $C^*$-algebra can be realized as an algebra of continuous affine functions on its state space" is followed by "point evaluation already gives this identification", so the stated contribution is immediately described as known.
   Action: state the known linear identification first and then the contribution: the $C^*$-norm and multiplication are recovered on $\operatorname{Aff}(S(\mathcal A))$ from $\mathcal G(\mathcal A)$.
5. **Required.** [main-theorem.tex#L164](sections/main-theorem.tex#L164).
   "to recover the norm, the map $a\mapsto a^*a$, and the product … it suffices to restrict to the Bloch ball $B^3$" compares with DK25/KS22 without naming the aspect: those works characterize which abstract noncommutative convex sets arise from $C^*$-algebras, while Theorem 1.1 reconstructs a given $\mathcal A$ from $(S(\mathcal A),\mathcal G(\mathcal A))$ and gives no intrinsic characterization of the pairs $(K,\mathcal G)$ that arise.
   Action: name the compared aspect (reconstruction of a given algebra versus characterization of the objects) and state this limit.
6. **Required; needs evidence.** [main-theorem.tex#L168](sections/main-theorem.tex#L168).
   "$2$-positivity automatically fixes the orientation (excluding the transpose map on $M_2(\mathbb C)$)" is asserted without proof or citation.
   Action: add the short argument relating $\mathcal G(\mathcal A^{\mathrm{op}})$ to $\mathcal G(\mathcal A)$ through the transpose on $B^3$, or cite a source, or remove the assertion.
7. *Suggested.* [main.tex#L33-L36](main.tex#L33-L36).
   "Gelfand duality" usually denotes an equivalence of categories, while the note proves a representation theorem without functoriality or a characterization of the pairs $(K,\mathcal G)$.
   The title was chosen by Yin; the profile asks titles to [match the preserved structure](../../../../../profiles/Yin/writing/readme.md#modular-statements-and-hierarchy).
   Action: Yin to decide whether to keep "duality" or use a representation-theorem title; keep the keywords consistent with the decision.

## B. Terminology

8. **Required.** "quadratic functional" for $\mathcal Q_{\mathcal G}$: [preliminaries.tex#L4](sections/preliminaries.tex#L4), [#L81-L83](sections/preliminaries.tex#L81-L83), [main-theorem.tex#L94](sections/main-theorem.tex#L94), [#L161](sections/main-theorem.tex#L161), [introduction.tex#L64](sections/introduction.tex#L64).
   $\mathcal Q_{\mathcal G}$ sends a function to a function, so "functional" (scalar-valued) misdescribes it.
   Requirement: [precise object names](../../../../../framework/rules/writing.md#precise-object-names).
   Action: refer to "the map $\mathcal Q_{\mathcal G}$" or to the defining formula, including in the title of Subsection 2.2.
9. **Required.** "Bloch-ball maps" ([preliminaries.tex#L4](sections/preliminaries.tex#L4), [#L81](sections/preliminaries.tex#L81)) and "matrix-free and rotation-invariant formulas" ([#L106](sections/preliminaries.tex#L106)) are improvised compound labels.
   Action: write "continuous affine maps from $B^3$" and describe the formulas directly (scalar values at $\rho_1^\pm,\rho_2^\pm$; supremum over unit vectors $u$).
10. *Suggested.* "note" ([preliminaries.tex#L250](sections/preliminaries.tex#L250)) versus "manuscript" ([introduction.tex#L63](sections/introduction.tex#L63)): use one word consistently.

## C. Organization of statements

11. **Required.** [introduction.tex#L21-L33](sections/introduction.tex#L21-L33) (Notation 1.1).
    The environment introduces the core objects of Theorem 1.1 and asserts that $\|\cdot\|_{\mathcal G(\mathcal A)}$ is a norm and that $\mathcal Q_{\mathcal G(\mathcal A)}(f)(\varphi)$ equals the decomposed supremum; these are proved only in Proposition 2.4.
    Requirement: [definitions separated from assertions](../../../../../profiles/Yin/writing/readme.md#definition-statements).
    Action: keep only the defining formula with `:=`, move the decomposition to the mechanism paragraph with a reference to Proposition 2.4, and consider a `Definition` environment since these are core concepts.
12. *Suggested.* Notation 1.1 duplicates Definitions 2.3 and 2.5.
    Action: let Definition 2.5 recall Notation 1.1 (or vice versa) instead of restating $\Theta_\Phi$ and $\mathcal G(\mathcal A)$.
13. **Required.** [preliminaries.tex#L144](sections/preliminaries.tex#L144).
    The set $\mathcal U_{\mathcal G}(f)$ is defined inside the statement of Proposition 2.4.
    Requirement: [new objects in a preceding Definition](../../../../../profiles/Yin/writing/readme.md#modular-statements-and-hierarchy).
    Action: move it into Definition 2.3 or into a remark preceding the proposition.
14. *Suggested.* [preliminaries.tex#L108-L148](sections/preliminaries.tex#L108-L148).
    Proposition 2.4 combines norm equivalence, three formulas for $\mathcal Q_{\mathcal G}$, the real chord formula, the $\star$ identities, the supremum identity, the $C^*$-identity and the least-majorant property.
    The real chord formula (2.9), the four-point formula, the $C^*$-identity (2.11) and the least-majorant property are no longer used in Section 3 or the introduction.
    Action: split into (a) the norm statement, (b) the formulas for $\mathcal Q_{\mathcal G}$ needed later, and (c) the algebraic identities; move unused characterizations to a remark or drop them with Yin's approval.
15. *Suggested.* Definitions 2.1, 2.3 and 2.5 each collect several concepts (compact convex spaces, extreme points, affine maps, $\operatorname{Aff}(K)$, Bloch ball and $\operatorname{Aff}(B^3,K)$; unitary invariance, norm, $\mathcal Q_{\mathcal G}$, $\star$; state space, $S_2(\mathcal A)$, $\mathcal G(\mathcal A)$, $\Gamma$).
    Action: split along the profile's one-concept-per-definition rule, or move familiar background (extreme points, affine maps, state space) into prose.
16. *Suggested.* [preliminaries.tex#L27-L79](sections/preliminaries.tex#L27-L79).
    The identification $B^3\cong S(M_2(\mathbb C))$ and the affine representation in Lemma 2.2 are standard; the sentence at L27 conflates a state with its density matrix.
    Action: state the identification as the affine homeomorphism $\rho\mapsto\operatorname{Tr}_2(\rho\,\cdot\,)$ with a citation, present Lemma 2.2 as a recalled standard fact with the explicit Pauli formula, and shorten the proof by extending an affine function from $B^3$ to its affine hull.
17. *Suggested.* [main-theorem.tex#L2](sections/main-theorem.tex#L2).
    Section 3 also contains Proposition 3.1, Corollary 3.3 and two remarks; a title such as "Proofs of the main results" fits the content.
18. *Suggested.* [main-theorem.tex#L100-L112](sections/main-theorem.tex#L100-L112).
    Corollary 3.3 combines five equivalences with the reconstruction of $C(X)$; condition (iii) is a direct transcription of $a^*a=aa^*$.
    Action: consider separating the equivalences from the reconstruction of $C(\partial_{\mathrm e}S(\mathcal A))$.
19. *Suggested; needs evidence.* [main-theorem.tex#L141-L150](sections/main-theorem.tex#L141-L150).
    The identification of the extreme states of $C(\Sigma)$ with point evaluations is standard.
    Action: cite a precise locator (to be verified in Con90) and shorten the proof, unless self-containment of this step is intended.

## D. Proof details and notation

20. **Required.** [main-theorem.tex#L49](sections/main-theorem.tex#L49).
    Proposition 2.4(ii) assumes unitary invariance; cite Lemma 2.6 where it is applied to $\mathcal G(\mathcal A)$.
21. **Required.** [main-theorem.tex#L81-L86](sections/main-theorem.tex#L81-L86).
    The step from $\varphi(b^*a^*)=e_1^*\Phi(b)^*\Phi(a^*)e_1$ to $\varphi(ab)=e_1^*\Phi(a)\Phi(b)e_1$ uses $\Phi(a^*)=\Phi(a)^*$ for positive maps without saying so.
    Action: state this property where it is used.
22. *Suggested.* [main-theorem.tex#L73](sections/main-theorem.tex#L73): the representation $f=\Gamma(a)$ comes from Lemma 2.7, not Theorem 1.1.
23. *Suggested.* Symbol reuse: $D$ for factors in $M_2(\mathcal A)_+$ and for $D(w)$ in Proposition 3.1; $x$ for points of $K$ and for elements $x_1,x_2,x\in\mathcal A$; $\alpha$ for an affine map (Lemma 2.2) and for $\varphi(a)$; $c$ for Pauli coefficients, a Hahn–Banach constant and $c\in C_{\mathbb R}(\Sigma)$; $k$ for the polarization index and for $k\in\mathcal A_{\mathrm{sa}}$ in the proof of Corollary 3.3.
    Action: rename the local occurrences that can be confused.
24. *Suggested.* [main-theorem.tex#L94](sections/main-theorem.tex#L94).
    The last sentence of Remark 3.2 ("upgrades these two-dimensional compressions") is evaluative and unrelated to the remark's subject.
    Action: delete the sentence or state the precise relation.
25. *Suggested.* [introduction.tex#L11](sections/introduction.tex#L11) and [main.tex#L42](main.tex#L42) are long sentences; split them.
    [introduction.tex#L61-L62](sections/introduction.tex#L61-L62): place "for all $f\in\operatorname{Aff}(S(\mathcal A))$" before the equation, and note that $C(\partial_{\mathrm e}S(\mathcal A))$ presupposes that $\partial_{\mathrm e}S(\mathcal A)$ is compact (closed in $S(\mathcal A)$), as stated in Corollary 3.3.
