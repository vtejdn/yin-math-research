---
author: Yin
---

# Recovering the product, the minimal generated cover and the Bloch tests

On 29 December 2026 UTC I tested [the analytic comparison in A0009 v6](../tasks/Yin_T_A0009_v6.md#completion-criteria) on [S116](../strategies/Yin_S_A0116.md#route).
In a unital operator algebra we can discard the pair comparison if we retain the entire normalized family of probes on the scalar vector space.
For a \(C^*\)-algebra we can go further and keep only the first two levels, even without the original vector space.
The two reconstruction arguments have different hypotheses on their arrows.

## Statement

### Generated covers

Use the central actions, sections and matrix balls of [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) and [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes), with the latter's unital operator algebra conditions.
In particular \(F_n\) consists of the characters in the polar \(K_{n,n}\) taking the values of one fourth of the real part of the normalized trace on scalar matrices, modulo the integers.
View \(F_n\) as linear maps into \(M_n(\mathbb C)\) using C2353 (4).

The following assertions hold after keeping just the complex vector space of sections \(V\), the unit and all \(F_n\).

1. They reconstruct the minimal generated \(C^*\)-cover, meaning a unital complete linear isometry \(\iota:V\to\mathcal E\) generating a \(C^*\)-algebra such that every other such cover maps onto \(\mathcal E\) by a unique unital \(*\)-homomorphism agreeing on \(V\).
   The kernel in any cover is the largest closed two-sided ideal whose quotient still gives a complete isometry on \(V\), the Shilov ideal.
   The original product is the unique operator algebra product for these data and is recovered by
   \[
                    \iota(ab)=\iota(a)\iota(b).
   \tag{1}
   \]
   The resulting \(C^*_{\rm env}(\mathcal A)\) is intrinsic up to unique isomorphism over \(V\).
   It is natural for unital surjective complete linear isometries.
   Arbitrary unital completely contractive homomorphisms need not extend to homomorphisms of the envelopes preserving adjoints.
2. Write
   \[
       V_{\rm h}=\{a\in V\mid \varphi(a)\in\mathbb R\text{ for every }\varphi\in F_1\}.
   \]
   The condition \(V=V_{\rm h}+\mathrm i V_{\rm h}\) is equivalent to being a selfadjoint algebra in a unital completely isometric algebra realization, and then in every such realization.
   The sum is direct over the reals and the compatible involution is \(h+\mathrm i k\mapsto h-\mathrm i k\).
   Alternatively, with an involution already given by a scalar-compatible reversal, the analytic requirement at size one is the complete algebra norm with \(\|a^*a\|=\|a\|^2\).
   This condition forces the unique compatible operator algebra matrix norms and the canonical positive cones in the algebra and all its matrix algebras.

### Two levels and the two categories of arrows

On this unital \(C^*\) specialization, \(F_1=S(\mathcal A)\) and \(F_n\) consists exactly of the unital \(n\)-positive complex-linear maps into \(M_n(\mathbb C)\), equivalently the unital completely positive maps into that algebra.
In particular define directly from (3)–(4) of C2353
\[
  K=F_1,\qquad
  \mathcal G=\{\gamma_x\mid x\in F_2\},\qquad
  \gamma_x(\rho)(a)=\operatorname{Tr}_2(\rho\Phi_x(a)),
             \quad \rho\in B^3=S(M_2(\mathbb C)).
 \tag{2}
\]
Here \(\operatorname{Tr}_2\) is unnormalized, density matrices have trace one and \(K,\mathcal G\) carry the pointwise topologies.
For \(a\in\mathcal A\), let \(\widehat a(\varphi)=\varphi(a)\).
Then the least affine majorant in the Bloch tests and the polarized product satisfy
\[
        \mathcal Q_{\mathcal G}(\widehat a)=\widehat{a^*a},
        \qquad
        \frac14\sum_{k=0}^3 \mathrm i^k
              \mathcal Q_{\mathcal G}(\widehat b+\mathrm i^k\widehat a^*)
                          =\widehat{ab}.
 \tag{3}
\]
The right side is the same product as in (1) and the two-character comparison of [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction).

Use precisely the intrinsic axioms (G1), (G2), (G3a) and (G3b) of [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) for the reduced data.
They give the exact image of (2) up to isomorphism.
From those data one recovers the full enriched space, including its compact envelope, its comparison and all its polar balls.
This is an equivalence of the two presentations of the spectrum for each of the following choices of arrows, both contravariant to the indicated complex-linear maps of algebras.

* For **unital \(2\)-positive maps** use continuous additive maps \(f:Y\to X\) preserving the unit test and intertwining the central complex action, sending each of \(F_1,F_2\) into the corresponding set entrywise.
  In (2) these are exactly continuous affine maps carrying the source probes to target probes by composition.
* For **unital \(*\)-homomorphisms** add the comparison inclusion of C2346 (1).
  In (2) this is exactly preservation of the quadratic envelope under pullback.
  The inclusion already forces multiplicativity, and no separate test on higher levels is necessary.

The orientation persists on \(M_2(\mathbb C)\).
In particular transpose on its state space cannot be admitted as a probe-preserving map for the given complex action, and it is essential to retain more than the bare convex set of states.

## Argument

### Constructing a maximal dilation on the recovered vector space

Formula (5) of C2353 recovers every matrix norm of \(V\).
We give the dilation argument for the cover to make explicit which information from these norms is used.
Compare the Dritschel–McCullough theorem as stated in [DK25](../audits/literature/DK25/readme.md#maximal-dilations), Theorem 5.1.3, and Hamana's theorem for operator algebras in [Pau02](../audits/literature/Pau02/readme.md#matrix-tests-and-the-generated-envelope), Theorem 15.16.
All covers below are generated as closed unital involutive algebras, and can be represented concretely by the faithful representation theorem for \(C^*\)-algebras, [Con90](../audits/literature/Con90/readme.md#yin), Theorem VIII.5.17.

Start with the unital complete linear isometry into the direct sum of all finite probes.
For any unital completely contractive linear map \(v:V\to\mathcal B(H)\), a dilation \(w\) acts on a Hilbert space containing \(H\), belongs to the same class and compresses to \(v\).
Call \(v\) maximal when \(H\) reduces every \(w(a)\) in every such dilation.
A totally ordered chain of dilations admits an upper bound on the completion of the increasing union of Hilbert spaces.
Indeed for each \(a\), the matrix coefficients of vectors already present persist and are bounded by \(\|a\|\) times the two vector norms.
They define an operator on the completion.
Linearity, unitality and the estimates at every matrix size follow by testing finitely many vectors in a common stage and then taking limits.

For fixed \(a\), \(\xi\in H\) and a choice of \(w(a)\) or \(w(a)^*\), the norm of the resulting vector increases weakly under further dilation and is bounded by \(\|a\|\|\xi\|\).
Choose a dilation within a prescribed \(\delta>0\) of its supremum over all dilations.
This uses only a set of possible choices up to identifying the Hilbert spaces.
For the tested vector we can compress any dilation to \(H\) plus the span of that one output without changing its norm.
Spaces obtained by adjoining at most one dimension suffice at this step.

Well-order all such tests from the starting space, enlarge at each test with tolerance \(1\), and use the union construction at limit ordinals.
Repeat with all vectors of the enlarged space and tolerance \(1/2\), and continue with tolerance \(1/m\) in pass \(m\).
Let \(v_\infty\) be the limit on the completion.
In any further dilation each test on a vector from a finite pass admits no increase in norm, since it is included in every later pass and each earlier supremum bounds the later dilations.
Compression keeps the projected component, so the perpendicular component must vanish.
This holds for both choices of adjoint and extends by density to the completion.
Thus \(v_\infty\) is maximal.
It remains a complete isometry at every size by compression to the original space.

### Extension and the quotient property

Let \(i:V\to\mathcal C\) be any generating unital complete linear isometry, and put \(H=H_\infty\), the Hilbert space of \(v_\infty\).
The map \(i(a)\mapsto v_\infty(a)\) extends to a unital completely positive map \(\Psi:\mathcal C\to\mathcal B(H)\).
Here are details, comparable to [Pau02](../audits/literature/Pau02/readme.md#yin), Theorems 6.3–6.4 and 7.5.
For each nonzero finite-dimensional \(D\subset H\) its compression into \(\mathcal B(D)\) is a unital complete contraction.
Apply the normalized functional proof of C2353 (7) on \(i(V)\), which uses only matrix norms and scalar matrix operations in this extension step.
Specifically, form the unit-norm functional on \(M_{\dim D}(i(V))\), extend it by Hahn–Banach to \(M_{\dim D}(\mathcal C)\) and use (4) there to obtain the unital completely positive extension into \(\mathcal B(D)\).
It is contractive by the same coefficient estimate.
Embed the result back in \(\mathcal B(H)\) by setting it zero on \(D^\perp\).
Take a subnet along increasing finite-dimensional subspaces converging on all operator coefficients for all inputs.
Such a subnet exists by compactness of the product of the closed bounded scalar disks.
The uniform bounds give bounded operators in the limit, and linearity and complete positivity pass to the limit by finite coefficient tests.
Each finite collection of vectors is eventually in \(D\), so the limit is unital and agrees with \(v_\infty\) on \(i(V)\).

For clarity, dilate \(\Psi\) by using on the algebraic tensor product \(\mathcal C\otimes H\) the form
\[
        \langle a\otimes\xi,b\otimes\eta\rangle
                      =\langle \xi,\Psi(a^*b)\eta\rangle .
\]
This is the Stinespring construction, [Pau02](../audits/literature/Pau02/readme.md#yin), Theorem 4.1.
It is positive semidefinite by complete positivity on Gram matrices.
Left multiplication by \(c\) has norm at most \(\|c\|\) by applying the same test to the matrices with entries \(a_i^*(\|c\|^2 1-c^*c)a_j\).
It therefore gives a unital \(*\)-representation on the completion after dividing by null vectors.
The vectors \(1\otimes\xi\) embed \(H\) isometrically and compress this representation to \(\Psi\).
Its restriction along \(i\) dilates \(v_\infty\), so \(H\) reduces every represented \(i(a)\).
Since \(i(V)\) generates \(\mathcal C\), \(H\) reduces the entire representation.
This makes \(\Psi\) a \(*\)-homomorphism.

Its range is exactly \(\mathcal E=C^*(v_\infty(V))\), since images of \(*\)-homomorphisms between \(C^*\)-algebras are closed.
We use the elementary \(C^*\) facts on closed range, faithful representations and isometry from [Con90](../audits/literature/Con90/readme.md#yin), Theorems VIII.4.8 and VIII.5.17, including their application to matrices.
The quotient map is unique because the generators determine it.
The same reasoning between any two minimal covers gives inverse maps, since the composites fix generators.
The kernel of the quotient onto \(\mathcal E\) preserves the norms on \(V\) after passage to the quotient.
Any other ideal with this property gives another cover and therefore lies in the kernel.

There is at least one cover where the map on \(V\) is an algebra homomorphism, by the representation theorem of C2353.
Passing from that cover to \(\mathcal E\) proves (1) with \(\iota=v_\infty\).
Thus the product is unique, even though multiplication was absent from the construction of the minimal cover.
Precomposing by a unital surjective complete linear isometry merely changes the identification of \(V\), proving naturality and multiplicativity of such isometries.
For the limit on arrows, take the upper triangular algebra in \(M_2(\mathbb C)\) and the homomorphism retaining just its first diagonal entry.
This is completely contractive by compression.
Its source envelope is \(M_2(\mathbb C)\), since this is a generated cover with no nonzero proper ideal, and its target envelope is \(\mathbb C\).
There is no unital \(*\)-homomorphism between them in that direction.

### The selfadjoint specialization

In any completely isometric unital algebra realization every unit vector functional belongs to \(F_1\).
Thus membership of \(a\) in \(V_{\rm h}\) forces its operator to be selfadjoint by polarization.
Conversely a unital contractive functional takes real values on selfadjoint elements by the extension and positivity argument of C2353, or just the test on \(1+\mathrm i t a\).
Consequently \(V_{\rm h}\) is exactly the real selfadjoint part of the realization.
Its complex span is all of \(V\) precisely when the image is closed under adjoints.
The formula for the involution and the direct sum assertion follow.
This is the concrete operator algebra case of the Vidav–Palmer test, for which see the introduction and Section 1 of [Rod80](../audits/literature/Rod80/readme.md).

If we start with a specified involution and the size-one \(C^*\)-conditions, the definition in C1281 v2 applies.
A faithful Hilbert space representation gives all the matrix norms.
They are independent of the faithful representation since amplifying it is still injective and preserves adjoints, and injective \(*\)-homomorphisms of \(C^*\)-algebras are isometric.
Equivalently the two concrete closed images are related by a unital algebraic \(*\)-isomorphism, hence so are their matrix algebras.
Any operator algebra realization preserving just this size-one norm and the unit already respects the involution.
Indeed each vector functional composed with it is a unital contractive functional on the \(C^*\)-algebra, hence positive by the argument on \(1+\mathrm i t a\) and on positive contractions in C2353.
By polarization selfadjoint elements have selfadjoint images.
Thus any already specified operator algebra matrix norms extending this norm must coincide with the canonical ones.
The matrix positive cones are the squares, equivalently positive operators in a faithful realization, by positive square roots in a closed unital selfadjoint algebra.
These uses of positivity and square roots are the usual \(C^*\) functional calculus, [Con90](../audits/literature/Con90/readme.md#yin), Chapter VIII, Sections 1–3.

A map into \(M_n(\mathbb C)\) given by \(F_n\) is completely positive by the extension argument of C2353.
Conversely unital \(n\)-positivity into \(M_n(\mathbb C)\) implies complete positivity by the two-vector compression proof there, using the same scalar compression on input and output for a positive matrix.
Positivity implies preservation of adjoints since a selfadjoint element is a difference of positives.
The block test
\[
     \|A\|\le1\quad\Longleftrightarrow\quad
     \begin{pmatrix} I&A\\ A^*&I\end{pmatrix}\ge0
\]
follows by eliminating the upper left block.
Applying complete positivity and unitality to this test proves complete contractivity.
This identifies all the normalized sets.
In size one it identifies them also with the normalized paths of C2351, using (2) of C2353, since a positive unital functional is completely positive by scalar compression.

### Reduction to two sizes

The identification of \(B^3\) in (2) uses the ordinary trace pairing in size two.
Every linear functional has a unique representing matrix for this pairing by testing matrix units, and positivity and normalization give precisely a positive semidefinite matrix of trace one by testing rank-one projections and the identity.
Thus the domain of every probe in (2) is itself a first normalized set.
By (4) of C2353 the value in (2) can be computed without supplying a new class of maps, as
\[
           2\sum_{i,j=1}^2 \rho_{ji}\,\varphi_x(E_{ij}a).
\]
The six Pauli boundary values and the center in C1281 v2, Lemma 1 recover \(\Phi_x(a)\).
They give the inverse topology on the family of probes as well.

It follows that the extracted pair is exactly the one in Theorem 1 of C1281 v2.
In particular its continuous complex affine functions are precisely the \(\widehat a\), its norm is the supremum of the norms of the two-dimensional pullbacks, and its least majorant is (3).
The mechanics of the last assertion can be seen in a faithful representation.
The block Gram inequality
\[
          \begin{pmatrix}1&a\\a^*&a^*a\end{pmatrix}\ge0
\]
gives the upper bound after applying a probe and eliminating \(I_2\).
A candidate real upper bound \(\widehat h\) must dominate it in every vector state by compressing to the span of \(\xi,a\xi\) for each unit \(\xi\).
Such compression is unital completely positive by inspection, and a one-dimensional span can be padded to size two by a state.
The compression retains \(\|a\xi\|^2\) in the first column test.
This gives \(h\ge a^*a\).
Expanding the four terms in (3) gives \(ab\) in the displayed order.

Conversely, from a pair satisfying all four indicated axioms, take its continuous complex affine functions, the pointwise conjugation, the probe norm and the polarized envelope product.
Theorem 2 of C1281 v2 gives a unital \(C^*\)-algebra with its full probe family, with point evaluation identifying the given compact convex set with its states.
Theorem 1 gives the inverse on algebras.
Take the compact dual of the discrete additive group of this recovered algebra with the unit and comparison of C2346, the scalar action and reversal of C2351, then the polar balls of its canonical matrix norms by C2353.
This recovers the original structure whenever the pair came from one, because the evaluation \(*\)-isomorphism is unital, complex-linear and isometric at all sizes.
These operations give the asserted intrinsic converse.
No copy of the input algebra is needed in the reduced data.

### Why the two arrow tests differ

A continuous additive map of compact envelopes preserving \(\epsilon\) and intertwining the central action is dual to a unital complex-linear map \(h:\mathcal A\to\mathcal B\), by the character and scalar arguments of C2346 and C2351 before imposing multiplicativity.
An element of \(F_n\) is sent entrywise by \(f\) to the character on arrays obtained by composing with \(h\) in each entry.
By testing all real multiples, the slopes in (2) of C2353 identify preservation of \(F_n\) exactly with precomposition of its matrix maps by \(h\) staying in the prescribed family.
This argument needs no continuity of \(h\) in advance.

A unital \(2\)-positive \(h\) preserves the two sets, by composing positive maps at size one and \(2\)-positive maps at size two and using the target matrix size test.
Conversely preservation gives a continuous affine map on the state spaces carrying all the probes in (2) to probes.
Its pullback of \(\widehat a\) is exactly \(\widehat{h(a)}\).
By Theorem 2 of C1281 v2 this is equivalent to unital \(2\)-positivity, and every such affine map arises uniquely in this way.
Thus the given description is full and faithful, and the same theorem and (3) identify preservation of the envelope with the \(*\)-homomorphisms.
Indeed the comparison inclusion is equivalent to multiplicativity by C2346, and the adjoint is already preserved by positivity.
Every unital \(*\)-homomorphism is completely positive by applying it entrywise to squares, hence preserves every \(F_n\).
On both categories the formulas for coefficients of a composite prove naturality of the evaluation identifications.

Finally transpose on \(M_2(\mathbb C)\) is a complex-linear positive unital map, so its dual is an affine homeomorphism of the state space.
It fails \(2\)-positivity, since transposing each entry of the positive block matrix \((E_{ij})_{i,j=1}^2\) gives the flip with eigenvalue \(-1\) on the antisymmetric tensor.
In particular composing the probe of the identity with this state-space map fails the probe test.
There are also probe-preserving maps failing the comparison inclusion, such as a vector state on \(M_2(\mathbb C)\) mapping to the scalars.
It is completely positive but cannot be a unital homomorphism by simplicity.
Thus the two arrow choices retain different information even in size two.

## Current assessment

[Selected decision](#decision-reviewed-bloch-and-generated-cover)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:07 |
| status | open |
| reason | The cover construction and the return to two levels await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimal cover, product, intrinsic selfadjointness, two-level reduction and the separate arrow tests. |
| argument | [Argument](#argument) | Maximal dilation, extension, selfadjoint span, compression, reassembly and arrow examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Compact duality and the comparison criterion for multiplicativity. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central and involutive enrichments and normalized paths. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Polar norms, representation theorem, normalized maps, matrix compression and norm recovery. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Lemma 1 and Theorems 1 and 2 including the axioms for the reduced data, affine representation and both categories. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach, positive calculus, isometry, closed range and faithful representations as specified above. |
| support | [Pau02](../audits/literature/Pau02/readme.md#matrix-tests-and-the-generated-envelope) | Attribution for dilations, extensions and envelopes, with the required arguments given here. |
| support | [DK25](../audits/literature/DK25/readme.md#maximal-dilations) | Maximal dilation theorem for comparison. |
| support | [Rod80](../audits/literature/Rod80/readme.md) | Attribution of the Hermitian span test. |

### Decision reviewed-bloch-and-generated-cover

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:14 |
| status | proved |
| reason | I accept the proof of the quotient property, product recovery, selfadjoint recognition and the two-level equivalences. The complex involution conjugates scalars and the normalized paths are the state paths of C2351 (3). The two categories retain their distinct arrow tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimal cover, product, intrinsic selfadjointness, two-level reduction and the separate arrow tests. |
| argument | [Argument](#argument) | Maximal dilation, extension, selfadjoint span, compression, reassembly and arrow examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Compact duality and the comparison criterion for multiplicativity. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central and involutive enrichments and normalized paths. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Polar norms, representation theorem, normalized maps, matrix compression and norm recovery. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Lemma 1 and Theorems 1 and 2 including the axioms for the reduced data, affine representation and both categories. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach, positive calculus, isometry, closed range and faithful representations as specified above. |
| support | [Pau02](../audits/literature/Pau02/readme.md#matrix-tests-and-the-generated-envelope) | Attribution for dilations, extensions and envelopes, with the required arguments given here. |
| support | [DK25](../audits/literature/DK25/readme.md#maximal-dilations) | Maximal dilation theorem for comparison. |
| support | [Rod80](../audits/literature/Rod80/readme.md) | Attribution of the Hermitian span test. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Product compactness in the extension argument, Theorem 37.3. |
| review | [R2326](../audits/reviews/Yin_R_A2326_v1.md#finding) | Independent verification of the full statement and argument, including the use of earlier proofs for the specialization and the scope of the two kinds of arrow. |
