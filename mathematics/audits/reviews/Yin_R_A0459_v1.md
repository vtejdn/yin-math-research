---
author: Yin
---

# Independent review of both logarithmic tails and the coefficient field of a free product

## Finding

At 2026-12-13T23:32 UTC I independently reviewed the [C516 v1 candidate](../../claims/Yin_C_A0516_v1.md#decision-initial) of 2026-12-13T23:29 UTC for Yin.
The unfiltered file had Git blob hash `06610b7b64711daa3356fcfc6db513477b46d9c0`.
I worked in a separate agent context and took no part in proof development or repair.
I received the locator, hash and review scope without development dialogue, author defenses or prior conclusions on C516.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the reviews of C515 and C496.

**Verdict.** The complete argument establishes (1), the four equivalent conditions, the finite-edge transfer and both assertions of (2) with the stated consequences.
For distinct factors the required determinant class concerns the algebraic closure of their joint field.
The individual integral hypotheses alone have not been shown to give that extension.
This review makes no Claim or Task decision and supplies no uniform lower bound.

### The two spectral comparisons

Conjugation stability makes \(KJ\) a unital star subring with the inherited positive definite involution.
The construction in JZ19, Proposition 3.4, reaches each entry in finitely many steps.
For the relative inverse gate put \(e=a^{[-1]}a\) and \(f=aa^{[-1]}\).
The right image of \(a^*\) is \(eU\), and its kernel is \((I-f)U\).
Thus the equations in C158 impose \(ey=y\) and \(ay=fv\), forcing \(y=a^{[-1]}v\) and allowing a witness \(w\) for every \(v\).
Using Proposition 3.2 for adjoints gives the same recursion on the preceding expressions.
The finite systems in C399 therefore realize the full graph with independent auxiliary variables.
Multiplying the system by a common nonzero integer clears rational denominators without changing its kernel or rescaling the coordinate rows.
This construction has no rank completion step.

For \(H=(I+X^*X)^{-1/2}\), both \(H\) and \(XH\) are bounded and \(H^2+(XH)^*XH=I\).
Since \(H\) has an affiliated inverse, the column with these two entries and \(J_0P\) have exactly the same affiliated image.
The common left support is \(Q\), even when the bounded image of \(J_0P\) is nonclosed.
The positive contraction \(J_0PJ_0^*\) is consequently bounded above by \(Q\).
For either coordinate inclusion \(j\), vanishing of the compressed quadratic form means \(j\xi\in\ker Q\) for both operators.
This gives equal supports in each comparison of (4), including the possibly zero output support.

In the common support an excess of the low spectral dimension for the larger operator would give a nonzero intersection with the strictly higher spectral subspace of the smaller one.
The quadratic forms rule this out also at an atom of the threshold.
Polar decomposition for the output block transports the positive spectrum by \(r\mapsto r^2/(1+r^2)\).
The input block transports it by \(r\mapsto 1/(1+r^2)\), with no mass at zero and the original kernel sent to \(1\).
For \(t>0\) the inverse image of \((0,1/(1+t^2)]\) under this decreasing function is exactly \([t,\infty)\).
The sum trace gives the same nonzero spectral counts for either Gram matrix of a rectangle.

On \(\operatorname{ran}P\) the Gram forms of \(B_i\) and \(J_i\) agree.
The spectral subspace of the restricted Gram matrix in \([0,a^2]\) has zero intersection with the spectral subspace of \(|B_i|\) in \((a,\infty)\), giving the required comparison on \([0,a]\).
Since \(\ker B_i=\ker D\cap\ker J_i\), the restriction retains the entire kernel.
Subtracting its trace before extending by zero removes any contribution from nonunique auxiliary lifts.
This proves (1) with a single pair of matrices for all thresholds.
For \(u>0\) both substituted thresholds equal \((1+e^{2u})^{-1/2}\le e^{-u}\).
Integrating the counts by Tonelli gives both logarithmic bounds even for infinite integrals.
The remaining estimate follows from \(L_+(B_i)\le\operatorname{rk}(B_i)\log\max(1,\|B_i\|)\), also for a zero matrix.

### Regular closure and fields

The estimates imply condition 2 under condition 1, and scalar restriction gives condition 3.
Conversely positive definiteness gives matrix regularity, and the relative inverse of the square embedding with block \(X\) has the relative inverse of \(X\) in the opposite block.
Uniqueness identifies these inverses in the affiliated algebra.
Under condition 3, each single-entry corner of each embedded matrix has finite positive logarithm.
The HS07 ring property gives the same for the sums, since normalizing the finite matrix trace only multiplies the integrals by a positive constant.
On the nonzero supports polar decomposition sends the singular law of \(X\) to its reciprocal for the relative inverse.
Thus the second sum controls \(L_-(X)\) even when either kernel is nontrivial.
This gives condition 2 and hence condition 1.

An ambient unit in the regular closure has its ordinary inverse there, so \(D_K(J)\subseteq R_K(J)\) and the scalar intersection of the latter is a field stable under conjugation.
Condition 2 applies to the whole group ring over this intersection.
For a simple algebraic extension of degree \(d\), multiplication on the power basis gives a \(d\)-fold enlargement over the original field.
Evaluation at the \(d\) distinct roots intertwines every coefficient simultaneously, with separate invertible changes on input and output.
For a left change \(S\), the new Gram matrix lies between \(\|S^{-1}\|^{-2}X^*X\) and \(\|S\|^2 X^*X\) with the same kernel.
These scalar rescalings change the logarithms off zero by at most a finite constant times rank.
Adjoints give the right change.
Additivity of \(L_-\) on direct sums now gives finiteness for the original summand regardless of the conjugate ranks.
Finite towers cover every given matrix, proving condition 4, and \(K\subseteq F_K(J)\) gives the converse.
The same scalar comparison and zero padding justify the integral and rational conventions.

### Graphs and the joint field

Condition 4 at each vertex gives determinant class over the indicated common \(k\).
C515 requires invariance on all complex matrices and determinant class only over \(k\), exactly the two available properties.
I checked that its descent uses complex polynomial rank constraints on idempotents before passing to orthogonal projections.
The base is finite dimensional, so only finitely many parameters occur, and conjugation stability and algebraic closedness keep the range projections over \(k\).
This argument accommodates finite edge groups of unbounded orders and needs no integer rank hypothesis.
In particular \(k=\overline{\mathbb Q}\) is available under the specified invariance.

For an ordinary free product the base in C515 (10) is a complex matrix algebra.
A maximizing projection \(W\) has integer trace and each \(L_iW\) is a matrix over the corresponding complex group ring, so the stack has integer nullity.
Word splitting and stacking add only identity blocks, giving integer ranks on the product.
For one coefficient automorphism \(\sigma\) preserving the two factor ranks, every base idempotent \(P\) goes to an idempotent of the same ordinary rank.
Its range projection has the same image, including after applying each row.
Transporting \(L_iP\) to \((\sigma L_i)(\sigma P)\) preserves both rank terms, and the inverse automorphism preserves ranks by substitution.
Thus the maxima agree without requiring \(\sigma\) to commute with conjugation.
Finite iteration applies because a matrix uses finitely many factors.
Conversely on each right coset of a subgroup, left convolution is a copy of the subgroup operator, with the identity vector reading the same spectral measure.
This gives restriction of both rank invariance and determinant class.

Cyclic reduction excludes torsion and reduces the ICC check to words of length one or cyclically reduced words of length at least two.
In the first case conjugating by powers from another nontrivial factor gives distinct reduced words.
In the second case the powers from the first factor leave distinct final syllables, with at most one initial cancellation since the chosen element has infinite order.
Thus C496 part 1 applies to the factors and product, with its ICC conclusion applicable to the product.
Its rank test detects each tuple of generating coordinates as the unique zero of a Schur complement.
In the converse direction the coordinate relations make coefficient transport well defined on the complex span of the rational division ring, and the Ore argument extends it to the complex division ring where elimination computes rank.
The ICC identification uses the scalar center and the shortest dependence argument only after establishing the division property.

The intersection of the factor automorphism groups fixes precisely the compositum \(E\).
Indeed a nontrivial algebraic conjugate over \(E\) or translation of a transcendence basis element extends to an automorphism of \(\mathbb C\), as in C7 v10.
The same fixed-field test for \(E(G)\) proves equality of the two fields.
Reality of the generating coordinates makes \(k\) stable under conjugation.
The inclusion \(E=D_{\mathbb Q}(G)\cap\mathbb C\subseteq F_{\mathbb Q}(G)\) gives the forward implication of (2) by condition 4 and restriction.
In reverse every automorphism fixing \(k\) fixes each factor field, so C515 applies with the assumed determinant class over \(k\).
For copies of an ICC group the single scalar intersection already suffices and free products of subgroups embed by reduced words.
With at most one nontrivial factor the last determinant assertions follow directly by restriction, including the trivial group.

### Source coverage and limits

I found no missing substantive source input at this scope.
I used the cited source inspections for the closure operations, logarithm convention and HS07 fraction argument, including the corrected logarithm in Lemma 2.4.
I checked the C515 argument at unfiltered blob `b40c93a4cb464777a321230e673d9bb11184528a` and the C496 argument at the uses above.
I also checked the corresponding coverage in [R458](Yin_R_A0458_v1.md#finding) and [R438](Yin_R_A0438_v1.md#finding), including the subordination and division-ring inputs.
I accept those inputs at the recorded scope without a fresh audit of the original external proofs.
C347 and C352 supply antecedents for the comparisons and multiplication matrices.
Their extra assumptions are absent from the deductions here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate decision](../../claims/Yin_C_A0516_v1.md#decision-initial) | Fixed statement, argument, dependencies and supporting comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0516_v1.md#statement) | Both tails for every positive threshold, the four conditions, graph transfer, joint field and free product consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0516_v1.md#argument) | Whole proof, including auxiliary kernels, spectral endpoints, reciprocal laws, finite extensions and both directions of (2). |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations on right affiliated columns. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite systems over a unital star subring and their coordinate images. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, matrix regularity, relative inverses and finite iteration. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Lemma 2.4 and Propositions 2.5–2.6 for positive logarithms in finite matrix algebras. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#argument) | Transfer for a common field and the attained maximum in (10) for integer ranks and a single automorphism. |
| [Finding](#finding) | [C496](../../claims/Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) | Reality of coordinates, rank stabilizers in part 1 and the ICC scalar identification. |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Fixed-field argument over arbitrary subfields, independent of soficity. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omission of the kernel and bounded determinant class. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Actual division closure in the chosen affiliated ring. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Earlier comparison for a bounded output with an invertible auxiliary system. |
| [Finding](#finding) | [C352](../../claims/Yin_C_A0352_v1.md#one-lower-bound-for-all-scalar-multiples) | Multiplication on a power basis and simultaneous evaluation only. |
