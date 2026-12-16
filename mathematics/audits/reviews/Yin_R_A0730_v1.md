---
author: Yin
---

# Common traces and ranks for central characters on a determinant level

## Finding

At 2026-12-16T12:37 UTC I independently reviewed for Yin the complete [C777 v1 proposal](../../claims/Yin_C_A0777_v1.md#decision-initial), with Git blob hash `bb551154d0e773706d426b50af52a9d740a7c449`.
I took no part in developing or repairing it.
Working in a separate context, I formed my initial findings from the fixed mathematics, the necessary inputs and the applicable requirements.
I reported those findings before consulting earlier project reviews.
I received no proposer discussion or author defense.

The proof establishes parts 1–4 at every stated determinant level.
In particular the two sets of admissible orders can be prescribed simultaneously, including distinct sets for ordinary and faithful traces.
The equivalences for ranks concern existence.
They do not classify the values of every rank on the entire joint algebra.
The obstruction in the concrete weak closure applies even when the norm closure has a faithful common trace.

### The group and the concrete weak closure

I checked the interfaces with [C765](../../claims/Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) and [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation), using [R717](Yin_R_A0717_v1.md#finding) and [R708](Yin_R_A0708_v1.md#finding) for their underlying constructions.
The level maps onto its embedded quotient and contains the full infinite central kernel, so taking the preimage gives exactly the group needed for restriction of the bounded section.
Normalizing it changes its cocycle by a bounded coboundary.
The finite Kazhdan test is for the single full determinant component.
The restricted factorization has \(m_h>0\) and \(n_h\ge32m_h\).
In any finite image, order \(a\ge2\) of the central element would give rank at least \(n_h|J|/2>m_h|J|\), since invariants on each permutation cycle are exactly the constants in every characteristic.
Finite generation makes Malcev's theorem applicable to each linear image.
For a projective system on a subgroup of finite index, the multiplier gives exactly the multiplication law on the preimage, and induction preserves the central scalar on every coset.
This excludes every nontrivial scalar.

The degrees \(2j\) of the powers of the label in C765 give infinitely many label values.
The independent classes used there lie in the abelianization over \(\mathbb Q\) of the ambient free kernel.
In a reduced word written in syllables, a monomial with one letter per syllable and consecutive letters distinct must take a linear term from every syllable.
Its coefficient is the nonzero product of the signed exponents.
For substitution of the selected kernel elements the first nonzero homogeneous term survives because the corresponding tensor power of the map of linear terms is injective.
Every such calculation uses only finitely many letters.
This gives the required free lists within the component.

For finite fiber size each evaluation of the fiber-preserving algebra is a homomorphism into a matrix algebra, continuous in the weak operator topology.
Supports in its kernel are closed under finite joins and their increasing supremum belongs to the kernel.
This supremum acts on both sides as the unit there and is fixed by all inner automorphisms.
The complementary central summands are finite dimensional and cover \(1\) since the evaluations separate points.
Their minimal central projections agree or are orthogonal, giving at most countably many blocks.
On a finite orbit the sum of the block spaces is preserved by \(X\mapsto U_g X V_g^*\), since left multiplication by \(U_gV_g^*\) preserves each block.
The prohibited multiplier is precisely \((\lambda/\mu)^c\).
Each remaining orbit admits the stated matching with two copies.
For each copy the partial translations over all orbits have orthogonal initial projections summing to \(1\) and orthogonal final projections, so their strong sum is an isometry.
Across the two copies the final projections partition \(1\).
This uses no scalar restriction on the weights and no height bound.

### Common traces and the rank test

Products of relative phases recover every ratio character, and (3) makes the diagonal algebra stable under conjugation by the chosen shifts.
Only inverse translation labels contribute to the diagonal of a product.
For \(V_g a,V_g^* b\) the two diagonal coefficients are \(\operatorname{Ad}V_g(a)b\) and \(\operatorname{Ad}V_g^*(b)a\), with the same invariant average.
The diagonal of a positive operator determines the squared norms of its square root on the basis.
Thus the expectation is faithful and an invariant state produces a common trace with the claimed faithfulness.

For finite \(d\), interpolation gives every cylinder projection already algebraically, and compactness makes every clopen set a finite union of cylinders.
For orthogonal projections \(P,P'\), the row \(R=(P,P')\) has \(RR^*=P+P'\) and \(R^*R=\operatorname{diag}(P,P')\).
The identity \(RR^*R=R\) gives the two rank comparisons by multiplication alone, without assuming invariance of rank under adjoints.
This proves finite additivity.
Conjugation gives invariance, and positive weight on every nonempty cylinder suffices for faithfulness by continuity.

Conversely (5) uses the summed matrix trace and computes the support trace in the trace representation by monotone convergence.
The resolvent identity exchanges the two products of a rectangular matrix and its adjoint.
For a nonzero left factor \(B\) the order estimate reduces the product bound to changing \(\varepsilon\) to \(\varepsilon/\|B\|^2\), and the zero case is immediate.
Invertible rescaling of the two block axes preserves rank for \(t>0\).
Lower semicontinuity gives the rank at the block diagonal limit as a lower bound for the original rank.
This checks the triangular axiom with the correct direction.
Restriction to each twist recovers the regular rank, and a faithful trace detects every nonzero positive resolvent expression.

The central generator vanishes in the finitely generated abelianization since finite quotients separate points there.
If \(d>2C\) or \(d\) is infinite, a ratio subgroup element of order greater than \(2C\) or of infinite order separates the integer interval \([-C,C]\).
This recovers the level projections for every central translate and removes the scalar weights, meeting the hypotheses of the [rectangular inverse of C761](../../claims/Yin_C_A0761_v1.md#an-integer-identity-and-a-rectangular-inverse).
The inverse forces incompatible ranks of identity matrices.
The argument needs no injectivity at order \(2C\).
Restriction from all \(d\)-th roots to all roots of a divisor preserves either trace property, and the cylinder description transfers it to any set with that ratio order.
A single character gives order one.

### Prescribing the two sets

Subtracting \(b(f)\) from the new cocycle leaves \(H_x(f)\) and merely rescales each generator.
The cocycle identity gives both \(T_gT_x=T_{gx}\) and \(I_{a,x}(T_gq)=I_{a,xg}(q)\).
In the free \(u,v\) graph the alternate \(u\)-edges form a perfect matching.
Deleting them leaves trees of degree three, where orienting towards an end gives one parent and two children at each vertex.
The ordered child maps have disjoint images covering the vertices, so arbitrary unitary scalar weights work.
The ray shift fixes the complement of the ray and misses exactly its first point.

In each coloring test, the \(2^{m-1}\) options are distinct even when the nonzero step is a zero divisor modulo \(f\).
The probability that they all have one color is \(2^{1-2^{m-1}}\), whose product with the test count bound \(m f^{m+1}\) tends to zero for each fixed \(f\).
The finitely many prescriptions can therefore use distinct free generators.
Every undirected edge receives exactly one increment in one vector, and its reverse value is determined when extending from a root.
This allows dependence among coordinates of a vector without imposing any further path constraint.

For \(d\in D_{\rm t}\), every imposed constraint comes from a ray bit by divisor closure.
Allowed residue vectors exist because reduction modulo \(f_i\mid d\) is onto.
Any finite pattern in \(Y_d\) is realized with positive probability by fixing the relevant finitely many root values and entire vectors along paths, including the path used to normalize at \(1\).
Right translation reindexes the vectors with unchanged laws.
Conditional on them, each new root value before normalization uses a distinct old uniform root plus a determined shift.
This verifies invariance and full support on \(Y_d\).

At each finite stage only finitely many label values have been used.
For \(f\in K\), the condition that \(\beta(f)\beta(t)\) avoid these and the identity excludes only finitely many values of \(\beta(t)\).
Prescribing (10) on the whole selected components is consistent because \(f\mapsto ft\) is bijective.
At \(ft\) the cocycle terms in the increment reduce to
\[
                 c(a,ft)-c(af,t)+c(f,t)=c(a,f).
\]
Thus all the forced colors agree with (8) since the new components miss \(R\).
Also \(q_0(t)\equiv0\pmod d\), so normalization preserves the requested pattern.

At a vertex only the parent can already have a value among its neighbors.
For each unfrozen outgoing coordinate, the interval of \(2L\) consecutive integers contains two representatives differing by \(d\), even at \(d=L\).
If \(f_i\nmid d\), this gives a common nonzero step modulo \(f_i\) and at most one frozen coordinate.
Choices made along incoming edges at this vertex freeze at most one coordinate later at each new vertex.
Consequently all constraints hold on each selected tree.
The same argument with \(d=1\) works on the unused trees, including the tree rooted at \(1\) with value zero, even when \(L=1\).
This proves (9) and gives the claimed interval for \(b=-q_0\) and bound \(C+3L\) for the new cocycle.

For \(d\in D_{\rm f}\) no prescribed modulus divides \(d\), giving the whole configuration space.
For other admitted orders the invariant average still gives a trace but the recovered ray projection yields a proper isometry and excludes faithfulness.
Every remaining order through \(J\) has all the child labels encoded.
Above \(J\), including infinite order of the ratio subgroup, interpolation separates the at most \(2(C+2L)+1=J\) consecutive values of \(H_x(a)\), so the prescription at \(J>L\) suffices.
This yields the two isometries already in the algebraic joint algebra.

### All phases and the quantitative bounds

Without a bound, countability allows disjoint translates realizing every normalized finite integer pattern.
Consequently each finite character sum has its full supremum norm on the orbit.
The independent interval averages kill each nonconstant character by one geometric sum, and extend by contractivity.
The linear part of (6) is invertible and preserves the class of finite-coordinate characters under pullback, giving invariance of the average.
For a positive function of norm \(M>0\), total boundedness of its translates follows by uniform approximation by finite sums.
At every point a translate exceeds \(2M/3\), so a finite \(M/3\)-net of translates has sum bounded below by \(M/3\).
This proves faithfulness even with all phases at once.

On the trace Hilbert space, after removing the null ideal, conjugation by the projective \(W_g\) is an ordinary unitary representation on Hilbert–Schmidt operators.
A nonzero fixed operator would give a positive eigenvalue of its compact modulus with a finite-dimensional invariant eigenspace, contradicting part 1.
In a surviving block of size \(r_i\) and weight \(t_i\), summing the products of normalized matrix units with their adjoints gives \(r_i^2/t_i\) times the block unit.
This cancels the squared block weight of \(R_B\) from [C760 (22)](../../claims/Yin_C_A0760_v1.md#compact-operators-from-the-finite-dimensional-invariant-algebras).
The projection \(b\) of \(a\) onto \(B\) gives the compression of left multiplication because \(yx^*\in B\) for \(x,y\in B\).
The mixed term in the squared commutator norm is therefore \(\tau(a^*b)=\|b\|_2^2\).
Since conjugation by \(V_g\) preserves block weights, the displacement squared is exactly \(2\|a-b\|_2^2\) for \(a=U_gV_g^*\).
The Kazhdan test gives (1) for systems in any unital tracial \(C^*\)-algebra under its stated invariance hypothesis.

For a bounded section and an algebraic rank, the constructed trace agrees with that rank on cylinder projections.
The diagonal difference from a scalar has an inverse on its support in the same finite-coordinate algebra.
For \(g\) selected by (1) with \(B=\mathbb C1\) and every \(|\alpha|=1\), the squared pointwise difference is at most four times its support projection.
Thus \(\rho(U_g^\lambda-\alpha U_g^\mu)\ge(\kappa/\sqrt2)^2/4\).
All other scalars give rank one, which suffices since \(\kappa\le2\) by the regular representation of the infinite \(Q\).
This proves (2) without assuming a faithful trace or a continuous rank.

For a fixed group element the change of section is diagonal conjugation by \(\lambda^{-b(x)}\), as the scalar from the newly named lift cancels.
This conjugation depends on the character.
Neither a violation of the [kernel dimension lattice](../../tasks/Yin_T_A0005_v1.md#contract) in one fiber nor a [logarithmic estimate near zero](../../tasks/Yin_T_A0006_v2.md#contract) follows.

### Inputs and attribution

I used [Nic13](../literature/Nic13/Yin_U001.md#nic13-u001) for finitely generated linear groups over any field and [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) for the rectangular rank axioms at their recorded scopes.
I checked the height and character interfaces of C761 and the block computation of C760 against [R713](Yin_R_A0713_v1.md#finding) and [R712](Yin_R_A0712_v1.md#finding).
I did not repeat the full upstream audits.

Three established steps proved locally in the proposal have the following source identifications.
For the Magnus coefficient use [Wade, Proposition 4.4 and Lemma 4.7](../literature/Wad15/Yin_U001.md#wad15-u001) on a finite graph with no edges, with the last index and remainder as corrected there.
For the weakly closed kernels of the evaluations use [Blackadar, III.1.1.13](../literature/Bla06/Yin_U002.md#exact-source-interfaces).
I also checked [Jiang and Li, arXiv v2, §2.4, (1)–(3) and Proposition 2.4, pp. 8–9](../../literature/pdf/JL21--arxiv-v2.pdf#page=8).
For any tracial state on a unital \(C^*\)-algebra they take the summed trace of the projection onto the closure of the range in the trace representation.
This agrees with (5) by support approximation and equality of the ranks of a matrix and its adjoint.
These attributions supply no additional proof hypotheses.
I found no unresolved mathematical or source input for the four assertions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C777 v1 proposal](../../claims/Yin_C_A0777_v1.md#decision-initial) | Complete proposal and direct input uses at the stated hash. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0777_v1.md#setting-and-conclusions) | All four parts, determinant levels, sections, orders, fiber size, trace and rank extensions and constants. |
| [Finding](#finding) | [Group](../../claims/Yin_C_A0777_v1.md#the-group-and-its-finite-images) | Restriction, finite images, induction, label image and free generators. |
| [Finding](#finding) | [Weak closure](../../claims/Yin_C_A0777_v1.md#the-joint-von-neumann-algebra) | Fiber evaluations, block orbits and strong sums with arbitrary allowed matrix weights. |
| [Finding](#finding) | [Diagonals](../../claims/Yin_C_A0777_v1.md#the-diagonal-test-for-common-traces-and-ranks) | Both implications, faithfulness, rank axioms, (3)–(5), threshold and divisors. |
| [Finding](#finding) | [Change of section](../../claims/Yin_C_A0777_v1.md#prescribing-both-sets-of-orders) | Original lifts, normalization, action (6) and increments. |
| [Finding](#finding) | [Projections](../../claims/Yin_C_A0777_v1.md#two-types-of-diagonal-projections) | Tree matching and ray defect with scalar weights. |
| [Finding](#finding) | [Encoding](../../claims/Yin_C_A0777_v1.md#encoding-one-bit-at-each-vertex) | Union bound, one frozen coordinate, free labels and prescription (7). |
| [Finding](#finding) | [Distributions](../../claims/Yin_C_A0777_v1.md#invariant-distributions-for-the-admitted-orders) | Allowed vectors (8), support and invariance including normalization. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_A0777_v1.md#realizing-all-the-distributions-with-one-bounded-change) | Entire components, simultaneous (9)–(10), integer lift and bounds including the endpoints. |
| [Finding](#finding) | [Alternatives](../../claims/Yin_C_A0777_v1.md#checking-the-three-alternatives) | All orders, trace restrictions and algebraic obstructions. |
| [Finding](#finding) | [All phases](../../claims/Yin_C_A0777_v1.md#a-common-trace-for-all-phases-without-a-height-bound) | Integer patterns, uniform norm, invariant averaging and faithfulness. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_A0777_v1.md#a-gap-in-every-tracial-comparison) | General tracial systems in (1), bounded algebraic comparison in (2), support projections and constants. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0777_v1.md#scope-of-the-comparison) | Character-dependent conjugation and limits for single twists and logarithms. |
| [Finding](#finding) | [C765 level](../../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) | Embedding over the same central generator and width of the factorization over the finite field. |
| [Finding](#finding) | [C765 test](../../claims/Yin_C_A0765_v1.md#property-t-and-finite-covers) | Kazhdan test for the full component. |
| [Finding](#finding) | [C765 kernel](../../claims/Yin_C_A0765_v1.md#independence-in-the-free-kernel) | Independent classes and label of infinite order on every level. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Infinite central generator, bounded section and ambient free kernel. |
| [Finding](#finding) | [C761 heights](../../claims/Yin_C_A0761_v1.md#an-integer-identity-and-a-rectangular-inverse) | Commutator condition, recovered generators and contradiction to normalized rank. |
| [Finding](#finding) | [C761 characters](../../claims/Yin_C_A0761_v1.md#two-different-central-characters) | Regular vector trace, phases and interpolation. |
| [Finding](#finding) | [C760 blocks](../../claims/Yin_C_A0760_v1.md#compact-operators-from-the-finite-dimensional-invariant-algebras) | Weighted finite-rank operator and norm in (22). |
| [Finding](#finding) | [Nic13](../literature/Nic13/Yin_U001.md#nic13-u001) | Malcev's theorem for the linear image of the finitely generated group. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Sylvester matrix rank and rectangular block conventions. |
| [Finding](#finding) | [Wade](../literature/Wad15/Yin_U001.md#wad15-u001) | Magnus map and corrected square-free coefficient in the free case. |
| [Finding](#finding) | [Blackadar](../literature/Bla06/Yin_U002.md#exact-source-interfaces) | Central projection of a weakly closed ideal in III.1.1.13. |
| [Finding](#finding) | [Jiang and Li](../../literature/pdf/JL21--arxiv-v2.pdf#page=8) | Section 2.4, (1)–(3) and Proposition 2.4 for rank from a tracial state. |
