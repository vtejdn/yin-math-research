---
author: Yin
---

# Independent review of traces in a complex division closure

## Computable traces

At 2026-12-13T06:15 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A0446_v1.md#statement) and [argument](../../claims/Yin_C_A0446_v1.md#argument) of the [worktree candidate dated 2026-12-13T06:06](../../claims/Yin_C_A0446_v1.md#decision-computable-traces).
I was a separate reviewing agent with no role in developing or repairing the proof.
I received the fixed claim, the assignment and the research objective without drafts, development discussion, author defenses or an earlier finding on this claim.
I reconstructed the argument and reported my initial findings before consulting the reviews of its inputs.
All three assertions and the conditional obstruction to complete deletion hold.
The proof gives the existence of an algorithm for each fixed input.
It supplies no uniform passage from an arbitrary complex formula to an index for a trace algorithm.

### Algebraic and effective closedness

I checked [the interpolation argument](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) at the scope of its [independent review](Yin_R_A0164_v1.md#rank-strata-at-fixed-support).
The family to which it applies is \(T(z)\), polynomial in commuting complex coordinates with bounded operator coefficients.
Conjugation enters only in computing the real approximants.
On an irreducible component, any violation of the rank bound persists on an ordinary neighborhood by cutting the initial support at a positive singular-value threshold.
One may thus test the violation at a smooth point.
There, multiplication by the matrix is injective on polynomial sections with values in its initial space, since the first nonzero homogeneous Taylor term remains nonzero.
Evaluation at a basis of point functionals from the dense subset transfers this injection into the sum of the closed image spaces.
For degree increment \(l\) the resulting bound is \(H_n\operatorname{rk}T(z_0)\le H_{n+l}r\) with the unnormalized matrix trace.
The ratio \(H_{n+l}/H_n\) tends to one, excluding the violation even when the image is not closed.
A sublevel is dense in each component of its Zariski closure after the other components are removed.
This proves closedness at each real threshold, including when coefficients vanish.

For any nonempty algebraic \(Y\) in the claim, choose a smooth point of each component outside the others.
Both exclusions remove proper closed subsets of that component.
A nonzero minor of the coordinate projection on the tangent space gives a chart by permuting the original coordinates.
In particular, there is no need to change coordinates by a matrix with possibly noncomputable entries.
A small product neighborhood excludes other components and all other sheets.
Choose the closed rational value box with the value at the chosen point in its interior, then a closed rational base box whose graph lies inside that value box by continuity.
All these choices concern existence, including the choice of a component and the dimension.

For rational base input, intersection of an enumerated open box with the slice is obtained by strict rational comparisons.
The resulting exclusions cover precisely the complement of the section in the value box \(C\).
Dovetail finite prefixes, including the empty prefix, with rational open boxes of the required small diameter.
Testing coverage of \(C\) includes all lower-dimensional faces in the finite subdivision.
For a small box containing the unique point the uncovered portion of \(C\) is compact and disjoint from the section, so a finite prefix suffices.
Conversely any successful small box must contain the point, which proves the error bound for its center.
The argument gives one algorithm for every rational base input in the chosen open box and every precision.
A point component gives a repeated point, and a chart without value coordinates needs only the base inputs.
The empty set needs no sequence.
Ordinary density in each graph gives Zariski density in the component, since the complement of any proper algebraic subset is dense there in the ordinary topology.
Interleaving finitely many sequences uses only finite chart data.

For each bounded rational parameter box, the matrix norm is at most the sum of the coefficient modulus bounds by the triangle inequality applied to matrix units times group unitaries.
Choose \(D\) rational strictly above the square of this sum.
The positive contractions in (3) raised to successive powers decrease strongly to the kernel projection, giving the increasing trace estimates by normality.
The group trace selects the identity words, decidable in \(X\).
On any fixed finite power the resulting polynomial in real coordinates admits interval enclosures shrinking to the value at each point as the boxes shrink.
Thus an actual strict excess above \(q\) is certified on some open rational subbox containing that point.
Using all such subboxes avoids missing subdivision boundaries.
Every rank above \(q\) gives a strict excess for some finite power, and each certificate implies rank above \(q\).
This proves effective closedness without a rate of spectral convergence.
I used [the earlier trace estimate](Yin_R_A0337_v1.md#powers) only for the spectral and finite word calculations.

### Individual ranks and traces

A coefficient automorphism maps any polynomial zero set onto that of the transformed polynomials.
It therefore preserves the closure of the dense family of points it fixes, regardless of its action on conjugation.
Rational thresholds separate all ranks.
There are countably many oracle programs for a fixed \(X\), and conjugation and the field operations preserve computability, with inversion using a strict positive modulus bound for the given nonzero denominator.
These are exactly the field hypotheses of the [reviewed countable test](Yin_R_A0172_v1.md#countable-coefficient-test).
It transports rank and rational identities by block matrices, so compatibility of the automorphism with adjoints is unnecessary.
No assertion about a computable enumeration of this field or restriction to rational coefficients for general \(G\) follows.

For fixed support and size, a strictly decreasing sequence of realized ranks would give strictly nested algebraic sublevels, the earlier matrix witnessing strictness at every step.
This is the [descending chain argument](../../claims/Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) checked in [the review of C248 v2](Yin_R_A0201_v2.md#all-real-nullities).
If no rational \(q>r\) worked, one could repeatedly choose a rational bound between \(r\) and the last larger realized rank and obtain a still smaller rank above \(r\).
The resulting contradiction proves the required right gap, including the case of a maximum where any larger bound suffices.
It imposes no gap on approach from below.

The chosen sublevel has maximum \(r\).
If the supremum along its computed dense sequence were smaller, a rational intermediate threshold would yield a closed sublevel containing that sequence and omitting a maximizer.
For each point and each power compute rational lower estimates of (3) to increasing precision and take running maxima over these three indices.
The supremum is \(r\) even if no computed point attains it.
The single bound \(q\) and the finite chart data are fixed for the entire computation.
This establishes lower semicomputability without encoding the original coefficients or extracting algebraic equations.

The block recursion in [C429](../../claims/Yin_C_A0429_v1.md#rational-expressions-and-fixed-points) uses direct sums, triangular products and bordered inversions at actual units.
For (4), left elimination of \(C\) by \(-CL^{-1}\) and right elimination of \(B\) by \(-L^{-1}B\) yield \(\operatorname{diag}(Y,L)\).
Both factors are units in the affiliated algebra, so the subtracted rank is exactly \(l\).
No relation among the coefficients of the bordered matrix needs to be imposed on its whole parameter family.
For a projection in size \(n\), the two lower algorithms give intervals \([a_j,n-b_j]\) for its trace whose lengths tend to zero.
Hence waiting for the required precision always terminates, also for the zero and identity projections.

For a fixed square matrix over \(k_XG\) the finitely many coefficient algorithms supply interval bounds and a norm bound on each box of the pencil.
Large parameter modulus gives invertibility, so each rational sublevel below full rank is a proper algebraic subset of the complex line and therefore finite.
Faithfulness puts each point eigenvalue in one such sublevel, even for a nonnormal matrix.
A rational isolating box and the singleton argument give its computability.
This does not treat the whole spectrum or enumerate the eigenvalues uniformly.

### Projection recovery and the original group

For necessity in (1), use the projection result on the actual overgroup with the same oracle.
As in the [subgroup review](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), left convolution acts in copies on right cosets, preserving supports, affiliated inverses and trace at the identity.
Thus the included projection has trace \(\nu(A)\).
No word test in this argument reads the constants of its formula.

For sufficiency I checked the extension of [assertion 4 of C429](Yin_R_A0371_v1.md#recovery-in-overgroups) beyond its rational inputs.
The bounded transform applies \(s\mapsto s/(1+s)\) to \(A^*A\), keeping the original kernel for unbounded and rectangular matrices.
Each initial column block of an affiliated unit is injective, making its Gram matrix a unit.
Successive scalar Schur pivots of the full Gram matrix are therefore units, giving the inverse entries in the same division closure by multiplying the Gram inverse by the adjoint.
This is the [Gram argument](../../claims/Yin_C_A0132_v1.md#argument) for either adjoint-stable coefficient field.

Appending a fresh cyclic row changes nullity \(r\) to \(\max(0,r-1)\) by the [two-row identity](Yin_R_A0020_v13.md#whole-finding).
Indeed, for nonzero common kernel the expected support over the trivial edge is a nonzero scalar matrix projection.
The new row restricted to that projection has rank one by a nonzero Laurent polynomial.
The dimension formula then bounds the common nullity above by the old nullity minus one, matching the elementary lower bound from adding a row.
For integer nullity \(c\), the \(c\) rows define a bijection from the affiliated kernel onto the free column module of size \(c\), since the range projection has full trace.
For the bounded selfadjoint block \(S\) and row matrix \(V\), subtracting a kernel column \(k\) with \(Vk=Va\) makes \(a-k\) solve
\[
  (S^*S+V^*V)(a-k)=S^*Sa.
\]
Thus \(S(S^*S+V^*V)^{-1}S^*\) fixes the image and kills the kernel, proving the [projection formula](Yin_R_A0162_v2.md#one-free-product) by complementation.
This covers both \(c=0\) with no rows and the opposite endpoint of full nullity.

In the fractional case the integer part \(b\) is fixed for this input.
After \(b\) rows, one more row \(V\) on the resulting matrix \(W\) gives the unit \(B:=W^*W+V^*V\).
Eliminating either diagonal of the matrix with rows \((B,V^*)\) and \((V,1)\) gives the positive contraction \(1-VB^{-1}V^*\) of nullity \(t\), as in [C248 v2](Yin_R_A0201_v2.md#all-real-nullities).
Independent product copies give \(\delta=t^k\) by intersection of the kernels of positive summands.
The interval for \(m\) grows unboundedly in length, so interleaving strict tests finds suitable \(k,m\).
For (10) of C429 the normalized initial remainder is in \((0,1)\).
The test at \(1/2\) with error at most \(1/8\) selects one only at remainder at least \(3/8>\delta\) and zero only at remainder at most \(5/8<1-\delta\).
The updates stay in \([0,1]\), including ties, and the discarded term after \(h\) digits is at most \(\delta(1-\delta)^h\).
This gives a single \(X\)-decidable set \(I\) without any equality test on computable reals.

The independent lamp weights vanish with probability \(\delta\) at each site.
An interval with \(j\) open edges begins with probability \(\delta^2(1-\delta)^j\).
The two endpoint conditions leave four auxiliary coordinates and one further coordinate exactly when \(j\in I\), since the array commutator is trivial then and otherwise the central generator minus the identity is injective.
This also covers \(j=0\).
Summing over the positions of the origin gives the entire block dimension once, hence \(4\delta+\delta^2\sum_{j\in I}(1-\delta)^j=(1-t)/m\).
The \(m\) supplementary Gram blocks raise total nullity to \(b+1\).
In this final application each new cyclic generator must be free from the whole preceding block, including all earlier rows.
The original block can share its group with the supplementary construction, with \(G\) embedded in the first factor of the origin lamp.
Its projection is the original diagonal block of the recovered projection.

Finite array multiplication uses finitely many membership tests in \(\mathbb N_0\setminus I\), treating negative indices as outside that set.
Finite products, finitely supported lamps and free normal forms use only the available word algorithms.
These constructions preserve finite generation and torsion-freeness by the shift generators, torsion-free bases and quotients, and free product normal form.
None evaluates the complex constants algorithmically.
All operator expressions preserve the original coefficient field, including \(\mathbb Q\) for rational input.
No common overgroup for all inputs is asserted.

I checked the unrestricted equation for each \(u\) with the same two fraction representations throughout.
The original [C131 finding](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
The subsequent [independent check](Yin_R_A0172_v2.md#whole-finding) covers the needed equivalence.
Epicity gives the balanced tensor equality for the regular closure, and the dominion property gives the converse.
Telescoping the generator relations and clearing the two outer denominators gives the finite-rank equation after negating the tuple.
Reversing the calculation and cancelling the same units gives the tensor equality.
Thus complete deletion forces equality of the two closures.
By [matrix regularity](Yin_R_A0341_v4.md#regular-graph-filtrations) the kernel projection belongs to this closure, also for rectangular input by padding.
Its trace is computable with \(X=B_G\).
A single rational group-ring nullity noncomputable in that oracle on a torsion-free group would violate both deletion there and integrality.
The argument supplies neither such an example nor descent of a projection from an overgroup.

### Source coverage and limits

I found the evidence sufficient for the uses above.
The initial dependency description groups the descending chain condition with C128.
C128 supplies closedness, while C248 v2 explicitly applies Noetherianity to its sublevels.
I checked [Stacks, Lemma 10.31.3](https://stacks.math.columbia.edu/tag/00FO) for the finite polynomial ring over \(\mathbb C\).
Ascending chains of vanishing ideals stabilize, giving the descending chain condition and finite irreducible decomposition by splitting any minimal counterexample.
For the interpolation dimension ratio I checked [Proposition 10.58.7](https://stacks.math.columbia.edu/tag/00K1) on the homogeneous coordinate ring of the projective closure as a module over itself.
It is Noetherian and generated in degree one, with degree-zero field \(\mathbb C\), so dimension gives an eventual numerical polynomial, positive since constants homogenize in every degree.

For the complex coordinate charts I checked [Stacks, Lemma 33.25.8](https://stacks.math.columbia.edu/tag/0B8X) on the reduced components over the perfect field \(\mathbb C\) and the local equation argument in [Lemma 10.140.2](https://stacks.math.columbia.edu/tag/00TS).
At a smooth complex point the \(s-d\) local equations can be chosen with independent linear parts in the given ambient coordinates.
The corresponding complex minor is invertible also as a real linear map.
The [real implicit function theorem](../literature/dO14/Yin_U001.md#do14-u001) gives the graph, whose derivative is complex linear by differentiating these equations.
The neighborhood may be chosen in the original coordinates without storing a translation by the smooth point.
I verified [Milne, Chapter 15, revision of 4 November 2024, Proposition 15.2, p. 2](https://www.jmilne.org/math/CourseNotes/AG15.pdf#page=2) as used in [C30](../../claims/Yin_C_A0030_v1.md#components-and-exact-support).
The dense Zariski open complement of a proper closed subset of a component is constructible, so its ordinary closure is the component.
The sequence of rational slices itself need not be constructible.

The singleton step is a relative version of [Galatolo, Hoyrup and Rojas, arXiv:0903.2385v2, p. 9, Proposition 2.6.1(1),(3) and Remarks 2.6.1(1)](https://arxiv.org/pdf/0903.2385v2#page=9).
I checked these statements and the corresponding proof steps.
A closed rational box is recursively compact, and removing the enumerated open set leaves a recursively compact singleton.
The finite-cover proof in the claim establishes the required uniformity relative to \(X\) directly.
This citation identifies the known computation, without attributing the algebraic density conclusion to that paper.

I used the existing inspections of [BBL21, arXiv v2, pp. 6–8](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) and [JZ19 on relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [epic envelopes](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
For the former the expected joint projection after adding the complementary support has full support in a finite-dimensional algebra, hence a bounded inverse as required.
The latter applies inside the actual positive definite affiliated ring.
I accept these external results at the indicated statements and interfaces, without a new full proof audit of the sources.
The sofic comparisons elsewhere in C159 and C429 are unnecessary here.
This finding concerns the fixed claim only and gives no completion verdict on any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Computable traces](#computable-traces) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Computable traces](#computable-traces) | [Statement](../../claims/Yin_C_A0446_v1.md#statement) | All assertions, coefficient fields, group classes, point eigenvalues, oracle quantifiers and the conditional obstruction. |
| [Computable traces](#computable-traces) | [Argument](../../claims/Yin_C_A0446_v1.md#argument) | Whole proof including (1)–(4), effectiveness, rank comparisons, both directions of recovery and limits. |
| [Computable traces](#computable-traces) | [Rank sublevels](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Complex polynomial families, closedness at each rank bound, interpolation and smooth neighborhoods. |
| [Computable traces](#computable-traces) | [Complex components](../../claims/Yin_C_A0030_v1.md#components-and-exact-support) | Ordinary density of Zariski open dense subsets of complex components, with Milne’s comparison restricted to constructible sets. |
| [Computable traces](#computable-traces) | [Descending chains](../../claims/Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) | Strict sublevel inclusions for decreasing realized ranks at fixed sizes and supports. |
| [Computable traces](#computable-traces) | [Noetherianity](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Stacks, Lemma 10.31.3 for finite polynomial rings over the complex field. |
| [Computable traces](#computable-traces) | [Implicit functions](../literature/dO14/Yin_U001.md#do14-u001) | Theorem 5 for the real and imaginary parts of the local polynomial equations. |
| [Computable traces](#computable-traces) | [Countable field](../../claims/Yin_C_A0159_v1.md#decision-countable-coefficient-test) | The test for a countable conjugation-stable field controlling complex ranks. |
| [Computable traces](#computable-traces) | [Trace approximation](../../claims/Yin_C_A0395_v1.md#rank-approximation-on-promised-expressions) | Spectral powers, finite word tests and complementary ranks. |
| [Computable traces](#computable-traces) | [Recovery](../../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Block realization (5), projection formula (9), digit rule (10) and the construction in assertion 4. |
| [Computable traces](#computable-traces) | [Gram elimination](../../claims/Yin_C_A0132_v1.md#argument) | Affiliated inverse entries in the original scalar division closure. |
| [Computable traces](#computable-traces) | [Projection formula](../../claims/Yin_C_A0124_v2.md#a-single-gram-inverse) | Integer nullity and actual range projection for the bounded selfadjoint block. |
| [Computable traces](#computable-traces) | [Free row and compression](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Successive dimension loss and a bounded positive scalar with the residual nullity. |
| [Computable traces](#computable-traces) | [Array group](../../claims/Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) | Finite array operations, commutators, generators and torsion-freeness. |
| [Computable traces](#computable-traces) | [Lamp intervals](../../claims/Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) | Positive weights, endpoint dimensions and the trace formula including all four free coordinates. |
| [Computable traces](#computable-traces) | [Two rows](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Bounded vertex matrices over a trivial edge and the support of the common kernel. |
| [Computable traces](#computable-traces) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Actual operators, preservation of kernels, trace and inverses. |
| [Computable traces](#computable-traces) | [Unrestricted witnesses](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The existential equation for each affiliated element and equality of the two closures. |
| [Computable traces](#computable-traces) | [Matrix regularity](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Kernel projections in the regular closure with inherited positive definite involution. |
| [Computable traces](#computable-traces) | [Original integrality question](../../tasks/Yin_T_A0001_v1.md#contract) | The scope of the conditional refutation for one rational group-ring matrix. |
| [Computable traces](#computable-traces) | [Original deletion question](../../tasks/Yin_T_A0003_v3.md#contract) | The unrestricted equation with all witnesses for the same affiliated input. |
