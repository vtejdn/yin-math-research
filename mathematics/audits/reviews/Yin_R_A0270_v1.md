---
author: Yin
---

# Independent review of finite cyclic-coset primitives and the vertex intersection

Review performed at 2026-12-01T20:31 UTC for Yin.
The inspected target is the complete [Statement](../../claims/Yin_C_A0370_v1.md#statement) and [Argument](../../claims/Yin_C_A0370_v1.md#argument) of C_A0370 v1 as present at this time.
The primary reviewer did not develop this proof and read no draft or development discussion.
Initial findings were formed from the fixed statement and argument before any prior mathematical review was consulted; none was used.
A separate reviewer independently checked the induced-module, flatness, tree-sequence, operator-quotient and nonflatness portions from fixed inputs only.
That secondary read incidentally exposed the candidate's open status, but no earlier proof opinion or development context.
The primary reviewer checked the whole argument, including the cyclic operator, central-edge calibration and source comparison.
Neither reviewer repaired the candidate.

## Exact intersection with finite cyclic-coset legs

The complete argument supports the stated intersection and uniqueness theorem, its extension to arbitrary discrete amalgams with infinite cyclic edge, and the explicit limits of the method.
No mathematical correction is required for acceptance at that scope.
The theorem concerns both actual vertex-boundary decompositions with every primitive in the specified algebraic subspace.
It neither establishes the unrestricted finite-rank intersection nor computes the Tor group proposed in SP25.

### Induced modules and the two flatness statements

As a left Laurent module, the ordinary group ring is the algebraic direct sum \(\bigoplus_{Cg}\Lambda g\).
Tensoring on the left with the right module \(H_C\) therefore gives the direct sum of \(H_Cg\), with no completion.
Their disjoint right-coset supports prove injectivity of (10) and identify its image with \(X_C\).
The right group-ring action is preserved.
The corresponding right Laurent decomposition \(\bigoplus_{gC}g\Lambda\) gives \(Y_C\) as a left group-ring module, with left-coset supports.
Neither argument assumes that C is normal.

Fourier transformation makes a nonzero Laurent polynomial an almost-everywhere nonzero multiplier on \(L^2(\mathbb T)\).
Hence \(H_C\) is torsion-free over the Laurent PID on both sides.
Each finitely generated torsion-free submodule is free, and these submodules form a filtered family whose union is the entire module.
The resulting filtered colimit of free modules is flat: tensor products commute with the colimit and filtered colimits preserve exactness in modules.
This justifies the flatness step even though multiplication by a Laurent polynomial need not have closed Hilbert-space range.
Flatness here is an algebraic module property.

The associativity identification in (12) proves right flatness of \(X_C\) over \(R_0\) by restriction of an injective left-module map to \(\Lambda\).
The analogous identification proves left flatness of \(Y_C\).
This does not use or imply flatness of \(H_G\) over the group ring.

### The product-fiber sequence and tensoring on both sides

In \(R_0\otimes_{\mathbb C[K]}R_0\), basis pairs are identified by \((xk,k^{-1}y)\sim(x,y)\).
Their product remains fixed, and in the product-g fiber the resulting basis is exactly \(xK\in G/K\), with \(y=x^{-1}g\).
Consequently (13) splits as an algebraic direct sum of the claimed finite-chain sequences.
The edge boundary has the signs \((xA,-xB)\), and the last map adds the vertex coefficients.
The amalgam normal form proves that this incidence graph is connected and has no reduced cycle.
A nonzero finite edge chain has a leaf with nonzero boundary coefficient, proving the initial injection.
Finite paths to a chosen vertex express every finite zero-sum vertex chain as a boundary, and the final augmentation is onto.
This proves exactness as vector spaces and hence of the displayed bimodule sequence, whose maps are visibly bimodule-linear.

Tensoring first with the right-flat \(X_C\) preserves exactness as right \(R_0\)-modules.
Tensoring the resulting sequence with the left-flat \(Y_C\) then preserves its initial injection.
Associativity identifies the terms with the three balanced tensor products in (16).
Both flatness hypotheses have their correct side and are used on the same restricted modules throughout.
The proof does not substitute the source's sequence over an amalgam of regular closures for this group-ring sequence.

### Theta, right action, augmentation and uniqueness

The tracial pairing \((y,\xi)\mapsto\tau(y\xi)\) is a continuous bilinear pairing on the two L2 spaces and parametrizes their continuous linear functionals by \(y\mapsto y^*\) in the usual Hilbert duality.
It gives the stated tensor-to-finite-rank isomorphism, whose restriction remains injective.
The trace in (17) is well-defined by the L2--L2 product in L1, and its cyclic permutation uses only a bounded group unitary.
The resulting action is exactly \(x\otimes y\mapsto xg\otimes g^{-1}y\).
This preserves the two selected modules and is the right action used by the augmentation ideals.

The balancing difference \(xk\otimes y-x\otimes ky\) maps to \(\Theta(xk\otimes y)\cdot(1-k^{-1})\), with the inverse in the correct position.
Conversely each augmentation term is such a balancing difference up to sign and a translate.
Thus the quotients in (20) are exact identifications, and the kernel of (16) is precisely the intersection modulo the edge augmentation subspace.
This proves (6).
The argument requires the primitives in both given vertex sums to belong to \(\mathcal F_C^{\mathrm{alg}}\); membership of T in that space alone supplies neither balanced-quotient membership.

Finite geometric sums generate the cyclic augmentation ideal by \(1-b\), including negative powers, so an algebraic finite sum gives a single primitive in the same subspace.
For uniqueness among all finite-rank operators, a difference of two primitives commutes with \(R_b\).
Its nonzero finite-dimensional range would be invariant under that unitary and hence contain an eigenvector.
Right translation decomposes over the left cosets \(gC\) into bilateral shifts, none of which has an L2 eigenvector.
Thus the difference is zero.
No closure of an augmentation image is used in this existence or uniqueness argument.

The tensor legs have distinct orientations: x lies in the finite right-coset space \(X_C\), while y lies in the finite left-coset space \(Y_C\).
If a primitive is instead written with its usual Hilbert ket and bra vectors, the bra vector is \(y^*\), whose support is in finitely many right cosets.
This explains the later description in terms of primitive vectors with finite right-coset spread without replacing \(Y_C\) by a different tensor module.
The proof needs only an infinite cyclic edge and the actual amalgam embeddings, so its general extension does not require torsion-free vertices.

### Nonflatness of the full Hilbert module in the actual double

The matrix calculation (21) gives the embedded commuting \(\mathbb Z^2\) in each vertex and puts every nonzero power of \(a_j\) outside C.
An alternating word in those powers is reduced in the amalgam, so \(a_1,a_2\) form a free pair in the actual group.

The map (22) is right \(R_0\)-linear.
Left multiplication by its two coefficients preserves right cosets of their free subgroup, and the finite left-Cayley-tree edge argument gives injectivity on each coset.
Equivalently one can take adjoints of the retained right-Cayley-tree argument, using the inverse free pair.
After tensoring with \(H_G\) as a left module, (23) is the stated bounded Hilbert-space row.
Its first entry has dense range because the infinite-order translation has no fixed vector, and the adjoint entry has the same property.
Thus its regular rank is one and its kernel dimension is \(2-1=1\).
An injective algebraic module map has therefore lost injectivity after this tensor product, proving nonflatness.
Adjoints give the right-module version with the corresponding side changes.
This is a calculation over the ordinary group ring and the full Hilbert module, not over the source's regular-closure amalgam and affiliated module.

### Cyclic coefficient cancellation and failure of a Hilbert--Schmidt primitive

The two functions 1 and f and their two integral functionals are independent, so (C1) has rank exactly two.
The ordinary Hilbert--Schmidt kernel is \(f(z)-f(w)\), with normalized Haar measure.
The Fourier entries in (C3) have the correct sign and the index \(-j\) in the second term.
For each translated pair of indices, the only possible two nonzero contributions are at \(n=-j\) and \(n=-i\); both evaluate to the same Fourier coefficient with opposite signs.
They cancel also when the two indices coincide.
Hence every stated orbit coefficient sum is finite and absolutely convergent.
This supplies no interpretation of the formal infinite operator sum in an operator topology.

Conjugation by W multiplies a Hilbert--Schmidt kernel by \(z/w\).
Off the product-null diagonal, an edge primitive must therefore have exactly the quotient kernel (C6).
On the indicated upper/lower arcs the numerator is one and the denominator has modulus at most \(x+y\).
The squared kernel is bounded below by \((x+y)^{-2}\); restricting y to the interval from x to 2x gives a divergent logarithmic integral.
There is no Hilbert--Schmidt primitive, hence no finite-rank primitive.
The telescoping argument shows that this excludes membership in the entire algebraic edge augmentation subspace, not merely a chosen single-term representation.

For every finite Laurent approximation \(f_n\), the quotient (24) is a finite Laurent polynomial in both variables, including its negative powers.
It is consequently a finite-rank kernel and is an exact edge primitive for the corresponding rank-at-most-two numerator kernel.
The numerator kernels converge in L2 of the product circle and hence in Hilbert--Schmidt norm to T.
Since the limit still has finite rank but has no such primitive, the finite-rank edge augmentation image is not closed in this topology.
Compression to the reducing subspace \(\ell^2(C)\) preserves any hypothetical primitive equation, so the same exclusion holds for the embedded operator in the ambient group.
Density of the restricted spaces cannot repair this: approximating two vertex decompositions generally destroys equality of their two boundaries.

### The central-edge calibration has neither vertex membership

For the stated central-edge amalgam, the operator extends by its original edge vectors and remains the same rank-two tensor \(f\otimes1-1\otimes f\).
The orbit cancellation is the cyclic calculation on the edge; all other relevant matrix entries remain zero because right translation by b preserves those cosets.

If the first vertex membership held, its balanced Hilbert tensor would be zero, and its image in \(U(G)\otimes_{\mathbb C[A]}U(G)\) would also be zero.
Only this functorial implication is used; no injectivity of the Hilbert-to-affiliated tensor map is assumed.
Every nonzero element of the abelian vertex group ring is regularly injective by Fourier transformation on \(\mathbb Z^2\), and is an affiliated unit after subgroup inclusion.
Its fraction field therefore embeds in \(U(G)\).
Balancing over the group ring implies balancing over each inverse: applying the original relation to \(ur^{-1}\), r and \(r^{-1}v\) gives \(ur^{-1}\otimes v=u\otimes r^{-1}v\).
Thus the two balanced tensor products over the vertex ring and its fraction field agree.

The nontrivial idempotent f cannot lie in that embedded field.
Any right-linear relation between 1 and f would place f in the field after division by a nonzero coefficient, so they are right-linearly independent.
Extending them to a right basis and applying the stated right-linear functional to the first tensor factor sends \(f\otimes1-1\otimes f\) to the nonzero identity in \(U(G)\).
This contradicts the alleged zero tensor and excludes the first vertex membership.
The same calculation excludes the second.
It is an algebraic vector-space argument over a field; the functional need not be continuous and no topological tensor product is invoked.
This verifies the omitted-membership control and prevents the cyclic operator from being presented as a counterexample to the full vertex intersection.

### SP25 original and precise source-inspection scope

The local original is [SP25, arXiv:2409.12268v2, 23 March 2025](../../literature/pdf/SP25--arxiv-v2.pdf).
Its identity was checked on PDF page 1.
I read the text of PDF/printed pages 14--17 and 28--29 using local pypdf extraction with UTF-8 output.
The extractor emitted optional font-decoding warnings; a second extraction with repeated logging suppressed gave the selected text and displayed formulas used below.
This was a selected text inspection, not a rendered-page inspection or a complete proof audit of the paper.
No dependency was installed and no network source was substituted.

| Inspected original passage | Finding and limit |
| --- | --- |
| [Pages 14--15, Lemma 3.2](../../literature/pdf/SP25--arxiv-v2.pdf#page=14) | The lemma assumes finite C and uses the stated right conjugation action on all finite-rank operators. Its last membership step uses the finite average over C after the coefficient-sum calculation. The candidate describes this scope accurately. The earlier operator construction used by the lemma was not independently audited. |
| [Pages 16--17, Proposition 3.3](../../literature/pdf/SP25--arxiv-v2.pdf#page=16) | The ring is the coproduct of the vertex regular closures over the edge regular closure. The proof reduces the affiliated tensor injection through epic maps, Ore localization and the full Hilbert balanced tensor quotients, then invokes Lemma 3.2. The canonical inclusion of L2 into the affiliated algebra is explicitly stated on page 16. The cited ring-theoretic and localization results were read as source inputs rather than reproved. |
| [Pages 28--29, Conjecture 7.1](../../literature/pdf/SP25--arxiv-v2.pdf#page=28) | The conjecture concerns Tor over that regular-closure coproduct with two affiliated-module arguments, and additionally assumes that the edge regular closure is a universal localization of the edge group ring. The candidate's restricted group-ring module theorem and its Hilbert nonflatness calculation do not assert this Tor vanishing or its failure. |

The retained MSY23 source unit supplies the stated finite-trace affiliated-algebra foundations at its recorded scope; it is not treated as a fresh source audit or a theorem about the tensor injection under review.
The new module proof and the elementary cyclic and field calculations were checked directly.
The source comparison has not been broadened to all of SP25, its external homological inputs or a permanence theorem for arbitrary torsion-free groups.

### Outcome and remaining boundary

The intersection theorem is exact for the specified algebraic subspace and both actual primitive decompositions.
Its proof supplies a unique finite-rank edge primitive there, and applies to every infinite-cyclic-edge amalgam at that restricted scope.
The whole-Hilbert-module obstruction, nonclosed augmentation image and rejected central-edge calibration do not weaken that theorem and do not enlarge it to the full finite-rank space.
The unrestricted tensor injection, the source's regular-closure passage and any needed vertex-rank premises remain outside the conclusion.
No numerical computation, formal verification, full source audit, SP25 Tor counterexample or completion of A0001 is asserted.
No unresolved mathematical or source-applicability issue was found within the selected argument and the inspected source comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Exact intersection with finite cyclic-coset legs](#exact-intersection-with-finite-cyclic-coset-legs) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Exact intersection with finite cyclic-coset legs](#exact-intersection-with-finite-cyclic-coset-legs) | [Statement](../../claims/Yin_C_A0370_v1.md#statement) | Entire restricted intersection and uniqueness theorem, cyclic-edge generality, nonflatness, cyclic operator and central-edge limitations. |
| [Exact intersection with finite cyclic-coset legs](#exact-intersection-with-finite-cyclic-coset-legs) | [Argument](../../claims/Yin_C_A0370_v1.md#argument) | Whole argument including induced flat modules, product-fiber sequence, both tensor functors, Theta and augmentation, finite-rank uniqueness, all controls and the unrestricted-scope boundary. |
| [Exact intersection with finite cyclic-coset legs](#exact-intersection-with-finite-cyclic-coset-legs) | [Source comparison](../../claims/Yin_C_A0370_v1.md#source-interface-and-inspection-limits) | Checked directly against the local SP25 arXiv v2 original: identity page 1, Lemma 3.2 pp. 14--15, Proposition 3.3 pp. 16--17 and Conjecture 7.1 pp. 28--29; text inspection only, no whole-source or external-foundation audit. |
| [Exact intersection with finite cyclic-coset legs](#exact-intersection-with-finite-cyclic-coset-legs) | [Actual congruence double](../../claims/Yin_C_A0121_v1.md#statement) | Reuse of the actual torsion-free double, embedded vertices and infinite cyclic edge. |
| [Exact intersection with finite cyclic-coset legs](#exact-intersection-with-finite-cyclic-coset-legs) | [Group and edge facts](../../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Existing torsion-free and vertex-intersection interface only; no new use or source audit of the property-(T) theorem. |
| [Exact intersection with finite cyclic-coset legs](#exact-intersection-with-finite-cyclic-coset-legs) | [Free-pair finite-chain argument](../../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination) | The finite Cayley-tree injectivity mechanism and its adjoint orientation used by the full-Hilbert nonflatness control. |
| [Exact intersection with finite cyclic-coset legs](#exact-intersection-with-finite-cyclic-coset-legs) | [Finite-trace affiliated foundations](../literature/MSY23/Yin_U004.md#msy23-u004) | Retained affiliated-ring, polar-decomposition and injectivity/invertibility foundations only; canonical L2 inclusion also explicitly checked in SP25 p. 16. |
