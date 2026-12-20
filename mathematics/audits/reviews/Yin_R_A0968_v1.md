---
author: Yin
---
# Fixed unitary laws and prescribed commutation in C1010

## Finding

At 2026-12-20T19:07 UTC a separate agent for Yin independently checked the full [statement](../../claims/Yin_C_A1010_v1.md#statement) and [argument](../../claims/Yin_C_A1010_v1.md#argument) of the [initial revision of C1010](../../claims/Yin_C_A1010_v1.md#decision-initial) dated 2026-12-20T19:03 UTC.
The reviewer had no part in developing the proof.
This initial review used the fixed claim, the applicable rules and instructions, the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope and the mathematical inputs below, without proposer discussion, defenses or prior findings on C1010.

**Mathematical finding.**
The argument establishes both criteria and the factor consequence with the coefficient list fixed before choosing the dense set.
I found no missing implication.
I checked the parts of [C1009](../../claims/Yin_C_A1009_v1.md#the-criterion) used here directly from its argument and confirmed that the [subsequent decision](../../claims/Yin_C_A1009_v1.md#decision-reviewed-conjugations) selects the same input.
This review is limited to C1010 and its uses of that argument, with A0009 completion outside its scope.

### The comparison rank and the linear tests

The identity transports in [C1003](../../claims/Yin_C_A1003_v1.md#the-ambient-rank-comparison) give exactly the presented ring and bound every internal evaluation, including matrices with inverse letters and affiliated coefficients.
For the comparison tree one can take each leaf to be the spatial product of \(B_i\) with the Haar circle.
Each dyadic arc of level \(l\) then has expectation \(2^{-l}I\) onto its edge.
By [C1007, (1)](../../claims/Yin_C_A1007_v1.md#conditional-atoms) every central equality event has trace zero, so [C1008](../../claims/Yin_C_A1008_v1.md#data-and-comparison) gives that same greatest rank.
This use of Haar independence includes independence of the edge.

For \(d\ne0\) in \(D_i\) centered over \(B_i\), the cross term \(\tau(d^*x_i^*d x_i)\) vanishes by the [reduced path rule](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph).
The squared norm of the commutator is \(2\tau(d^*d)>0\) there and zero internally.
Once \(B_i=D_i\), every central unitary \(z\) gives a full-rank \(x_i-z\) on this tree.
In the prescribed class the kernel is conjugate to that of \(s_i-z\).
Under property 2 its trace must vanish, and faithfulness kills the projection.
The complement of the [active projection](../../claims/Yin_C_A1009_v1.md#the-active-corners) is central in \(Q_i\), with \(s_i\) central there.
Extending this piece by the identity gives a unitary in \(Z(Q_i)\subseteq Z(D_i)\), so the complement is zero.
An abelian central summand would lie in that complement.

### The quadratic obstruction

Under the [corner convention of Pop14, §1.5](../literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence), \(r=w^*w\ne0\) commutes with the image of the homomorphism.
That image commutes with \(a,x_j\), which suffices for (3) even if \(r\) does not commute with them.
For \(i\ne j\), \(a=I\) always gives \(ar\ne0\) and there is no condition \(qa=0\).
For \(i=j\), the deduction of (2) from the embedding assumes that \(Q_i\) has no nonzero abelian central summand.
If the original source projection is noncentral, a nonzero off-diagonal block across it gives equivalent orthogonal subprojections on opposite sides by polar decomposition.
If central, its nonabelian summand admits a noncentral projection to which the same argument applies.
In either case the cut \(q\) on the source side preserves a nonzero intertwiner since the original final projection commutes with the source corner and represents it faithfully.
With \(r\) recomputed after the cut, either \(a=I-q\) works or \(r\le q\) and the indicated partial isometry with initial projection \(q\) works.

For the two ordered products \(L,R\) of [C1009's calculation](../../claims/Yin_C_A1009_v1.md#a-quadratic-obstruction-even-on-a-single-leaf), the indices in \(R^*L\) alternate between distinct leaves when \(i\ne j\), even for equal edge algebras.
For \(i=j\) its separators are \(wa^*,aw^*,wa^*\), centered since \(\tau(dwa^*)=\tau(a^*dq w)=0\) for \(d\in D_i\).
Thus the products are orthogonal.
In \(L^*L\) the centered part of \(ww^*\) likewise gives a reduced word, and \(x_i^*E_{D_i}(ww^*)x_i=E_{D_i}(ww^*)\).
The remaining pair at \(j\) gives the displayed squared norm in C1010.
By [C981](../../claims/Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) the support of \(E_{D_i}(ww^*)\) contains \(ww^*\), so its compression by \(w\) has support \(r\).
Multiplying on the left by \(a\) and on the right by \(a^*\) gives the same nonzero support as \(ara^*\).
Their expectations onto \(D_j\) therefore have the same nonzero support, giving strictly positive trace of their product.
This tests just two positive occurrences, also when the letter repeats.

### Simultaneous equality and the two domains

With all active projections equal to \(I\), the ordered pairs in (1) exclude every corner embedding for the block diagonal algebra of C1009.
A nonzero block of an intertwiner would give a forbidden pair by taking its polar part and restricting to the central support of its range representation.
In [the block trace argument](../../claims/Yin_C_A1009_v1.md#realizing-the-trace-in-the-limit) the off-diagonal separators and the centered diagonal ones have zero diagonal commutant expectation.
The closing coefficient is an unrestricted endpoint in [C1004](../../claims/Yin_C_A1004_v1.md#prescribed-support) at full support.
The normalized block trace divides the desired trace by \(g\).
Approximation of bounded Gram moments gives the lower bound on the supremum by lower semicontinuity of the mass on \((0,\infty)\).
The [full affiliated edge comparison](../../claims/Yin_C_A0987_v1.md#two-ranks-on-one-presentation) applies since conjugation preserves the leaf rank and fixes its edge.
Truncation costs at most the sum of discarded ranks over occurrences on either side.
Taking the singleton leaf lists \(s_i\) gives the required words, and C1008, (2) identifies their reduced ranks with the Haar ranks since the conditional masses all vanish.

For unrestricted values the diagonal nonembedding permits the [halving construction](../../claims/Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence).
Pairing with \(d\in D_i\) gives equal weights for equivalent pieces by cyclicity.
The nested dyadic sums of left endpoints times their projections converge in norm with tail at most \(2^{-l}\) from level \(l\), and their weighted Riemann sums give the conditional Haar law after exponentiation.
C1007 thus verifies the middle condition for a choice of classes, giving the full-group suprema by inclusion and greatestness.

For density in the full groups I checked the [product argument](../../claims/Yin_C_A1009_v1.md#simultaneous-attainment) separately from density of conjugators.
In [C975](../../claims/Yin_C_A0975_v1.md#removing-at-most-one-direction-per-parameter), each selfadjoint direction \((He+eH)/2\) stays in its own \(Q_i\) and costs at most \(2\tau(e)\) in ambient rank.
For each compact parameter ball with witness margin \(\eta>0\), \(p\) scalar slots and occurrence bound \(C\), the directions can have rank at most \(\delta\) with \(2Cp\delta<\eta\).
The countable intersection over templates, balls and rational thresholds covers all scalar parameters.
Cayley substitution works in each \(Q_i\), and the unitary conditions are open in both topologies with a common norm dense set.
For conjugators the same reasoning includes the fixed \(s_i\) in the countable alphabet.
The [regular coefficient systems](../../claims/Yin_C_A0975_v1.md#from-polynomial-to-regular-coefficients) add constant kernel dimensions and rank approximation is uniform in the tuple.
No single tuple for all possible initial lists is needed.
Conversely each matrix needs only a finite list, yielding \(4\Rightarrow1\Rightarrow2\).

The [graphs on affiliated columns](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) compute output dimensions by subtracting the witness kernel dimensions.
Testing differences therefore gives the stated isomorphisms fixing \(E\), extending in both directions by [rank completeness](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor).
In a \(\mathrm{II}_1\) factor with \(Q_i=M\) the edge is scalar and every nonzero corner is nonabelian.
Scalar diffuseness suffices, and norm density permits arbitrarily small perturbations of the identity conjugators while preserving each law.

**Sources.**
I found no missing source at the uses checked.
I relied on the recorded Pop14 convention and accepted inputs of C1004, including [the projection comparison in AP18](../literature/AP18/readme.md#corners-and-projections-in-finite-algebras), and on the [finite measure topology in FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) used with the affiliated rank arguments.
I checked their recorded scopes without re-auditing the original external proofs.
The arbitrary-corner lemmas flagged in the Pop14 audit are unnecessary here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1010_v1.md#statement) | All four properties for prescribed classes, the factor consequence, the obstruction (2), the restricted hypothesis for necessity on whole groups and existence of suitable laws. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1010_v1.md#argument) | All three obstructions, Haar comparison, both index cases, block reduction, choice of laws, simultaneous equality on both products in both topologies and both closure identifications. |
