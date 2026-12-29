---
author: Yin
---

# Common exposed faces for ranks and traces of two unitaries

## Finding

On 2026-12-29T21:17 UTC an isolated agent outside proof development independently reviewed the entire statement and argument of [C2458 v1](../../claims/Yin_C_A2458_v1.md#statement).
This initial review used the fixed Claim, the comparison in the Task contract and the necessary proofs and sources, without development dialogue, drafts, strategy records or previous verdicts on this Claim.
The working copies of C2458 and C2455 had Git blob names `e743545cc7305d6344f57dd8f1bab0edb12e883d` and `a7dd9a644cbbb9966a94bacead190c47390046a8` respectively.

**Verdict.** The proof establishes the simultaneous realization and quotient assertions for every nonempty metrizable Choquet simplex, including a singleton.
It also proves that some such simplices require infinitely many equations.
Exposure here means minimization of a continuous affine function on the compact convex space.
The proof uses countable sums and makes no assertion of exposure by a finite linear combination of rank coordinates.
The comparison concerns the scalar rank and trace spectra in [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract).
It supplies no completion verdict on reconstruction or the module axioms.

### The coefficient algebras and the two generators

In the sequential part of C2455 an equality across the lower and upper lists gives an interpolant immediately.
Otherwise the pointwise maximum of the lower bounds and minimum of the upper bounds after shifting still have a positive gap.
They are respectively convex and concave, so [Edwards, property (S) and Theorem 4, pp. 125–126](../../literature/pdf/Edw67.pdf#page=5) apply.
Approximation within a third of the original gap gives strict interpolation in the countable dense rational subspace.
Finite refinement then supplies both multiplicity operations.
In particular the multiplicities \(b_j,a_i\) on the weight \(h_{ij}/(a_i b_j)\) give the same coefficient \(a_i b_j\) on the two sides of the relation being killed.
Every relation eventually vanishes, and every positive element enters the limit cone.
Thus each nonzero primitive weight dominates a positive rational multiple of the unit and its block reaches every block at a later stage.
This proves simplicity, and separation on finite lists identifies the normalized states with point evaluations on \(K\).
Ordinary block ranks and complex traces use precisely these weights on minimal diagonal units.
The same embeddings work over all fields, so extending rational scalars to any \(k\subseteq\mathbb C\) preserves the entire algebraic diagram.

In characteristic zero the signed permutations recover each diagonal unit by dividing a sign difference by two, and permutations transport it within its block.
The even entries \(-1\) leave room for every generator.
I checked the weighted flip of C2428 with the unitary slots of C2444.
The long cycle of length \(35\) transports a conjugate of the marker, and the short cycle contributes the identity after \(35\) steps.
The marker polynomial therefore isolates the short position, with the order bound \(35^2\).
The constant paths recover the outer matrix units, \((1+V_2^2)/2\) selects the identity block, and the shift and sign recover the inner matrix units.
Reading the rotation entries recovers the data and all three tail inputs over \(\mathbb Q\).
In particular the first extraction suffices to form \(S^0\).

The constant row and column in C2446 survive substitution of the \(a_i\), since the variable entries involve single inputs or their adjoints.
Every word acts by finite sums on each eventually constant column.
Taking a common depth past the nonconstant parts of every intermediate string makes its action identical on all continuations of that prefix, with unchanged tail.
This justifies extraction of a nonzero constant coefficient from an ideal by the prefix units, hence simplicity of \(B_k\).
The representation detects equality by entries since it is isometric on the dense finite stages.
On finitely many words the rational equations on their entries have finite row rank and base change preserves their solution space.
Clearing denominators gives the common integral kernel list, including (1).

The recovered matrix units decompose any unital star representation into the same blocks.
The varying off-diagonal entries in the unitary rotations multiply the maximum terminal error by \(3/5\) at each step, including a change of terminal rotation.
The bound \(2(3/5)^m\) therefore holds before assuming continuity.
Contractivity on finite stages passes to each polynomial by truncation, giving the full universal norm.
Quotient by any proper closed ideal of \(D\) is injective on its dense simple algebra and isometric on every finite stage.
This gives simplicity of the AF completion, and its unital matrix units of unbounded sizes preclude finite dimensional solutions.

### The obstruction to regularity

In the outer column carrying \(V_2\), choose the second column of the variable pair and the second block column of its internal rotation.
The difference acts there by \(\lambda(y-y')\), with orthogonal outputs for distinct such coordinates and the complementary columns.
Thus the indicated compressions of \(X_i^*X_i\) in (4) are reducing blocks.
Choosing the recursive slot \(m-1\) times and then the coefficient slot yields the eigenvalue \(4\lambda^{2m}\) on a nonzero prefix subspace for each even \(m\ge2\).
The corresponding unit vectors are orthogonal to the kernel and their images under \(X\) tend to zero.
An inner inverse \(Y\) would make \(XY\) a bounded idempotent onto the range of \(X\), hence that range closed.
The inverse mapping theorem on the orthogonal complement of the kernel contradicts these vectors.
The same rational \(X\) works for every \(B_k\).

### Ranks, traces and joint limits

The [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) bound the rank of an entrywise error by the sum of its entry ranks.
They give descent through the kernel and faithfulness on the simple quotient.
Splitting each prefix by matrix units gives the unfolded rank divided by \(q^m\).
The flip error vanishes off the \((q-1)^m\) prefixes omitting \(c\), so telescoping gives (5) uniformly in the rank, independently of the norm estimate.
This proves uniqueness over \(R_k\).
The trace on \(A\) extends uniquely by normalized matrix traces on the prefixes, hence its support rank supplies existence.

For either closure in C2422, the trace of \(\min(1,nL^*L)\) by functional calculus, summed on the matrix diagonal, is continuous in moments by uniform polynomial approximation on a common bounded interval.
The supremum gives the support rank and proves \(r_\tau\le r\) even for limits of nets.
For a pair in \(J_0\) each \(h_i\) therefore has support of trace zero and vanishes in the tracial representation.
Comparison on complementary idempotents of the coefficient stages forces equality there since their ranks sum to one.
This gives equality on arbitrary matrices by the block formulas and (5).

Conversely, for block dimensions \(d_j\) and trace masses \(w_j\) at any fixed truncation, multiplicities \(\lfloor Nw_j/d_j\rfloor\) give normalized masses tending to \(w_j\) as \(N\to\infty\).
Choose \(N\) separately at each depth for total error below \(1/m\).
Each block satisfies (1), word traces have modulus at most one, and normalized ranks of \(p\)-by-\(n\) matrices are at most \(\min(p,n)\).
Consequently one sequence per trace works for all fields and all fixed matrices, with no countability assumption on the coefficients.
Both projections are continuous affine bijections from compact spaces onto Hausdorff spaces, and restriction agrees with the same trace rank.
The trivial pair is excluded, and the bounded nonnegative tests in (2) after the stated normalization yield uniformly convergent exposing sums.

A nontrivial central projection would decompose an extreme trace into two different traces, distinguished on the weakly dense image by normality.
The resulting factor is hyperfinite by the increasing finite stages and of type \(\mathrm{II}_1\) by the dimension obstruction.
For the separate integral quotient, all of \(R_{\mathbb Q}\) can be enumerated as ring generators.
In the integral construction of C2441 the same constant-column argument contracts nonzero ideals nontrivially.
Compression to the constant tails with the truncated factors on the right of each error bounds the rank of a kernel element by \(C_f((q-1)/q)^m\).
The limiting rank thus descends and recovers every coefficient by finite extraction, verifying both simplicity and the full rank correspondence in this convention.

### Finite lists and source checks

The nonsingleton components of the compact metric spaces are the clopen stars, with their valences recovered by deleting the unique branch points.
Their probability spaces recover these compact spaces as extreme boundaries.
This gives uncountably many affine types even among metrizable simplices.
For each fixed finite word pattern the rational relation ideals of coefficient tuples are countable in number by the Hilbert basis theorem.
Equal ideals identify the generated countable fields, and transcendence bases over either field have continuum cardinality since passing to an algebraic extension of an infinite field preserves its cardinality.
The resulting field isomorphism extends to the two algebraic closures \(\mathbb C\).
Its action permutes the rank coordinates homeomorphically and affinely.
This last count concerns only ranks, since the automorphism need not respect conjugation.

I verified the source statements at their uses and found no unresolved premise.
The following locators supplement the Claim's source references.
I accepted the foundational results at statement level without a full review of their proofs.

* [Conway VIII.4.8](../../literature/pdf/Con90.pdf#page=262) concerns star homomorphisms of \(C^*\)-algebras, here applied to the finite stages.
  The lower bound for an operator with closed range follows from [III.12.5](../../literature/pdf/Con90.pdf#page=106).
* [Anantharaman and Popa, Proposition 2.2.4](../../literature/pdf/AP18.pdf#page=40), [§2.6](../../literature/pdf/AP18.pdf#page=51), [Corollary 2.4.14](../../literature/pdf/AP18.pdf#page=46) and [Definitions 11.1.1–2](../../literature/pdf/AP18.pdf#page=179) give the support, representation, factor and approximation conventions.
  [Ioana, Spaas and Vigdorovich, p. 2 before Theorem A](../../literature/pdf/ISV25--arxiv-v2.pdf#page=2) recall the extreme trace criterion for unital \(C^*\)-algebras.
* For the compact metric examples I checked [Riesz representation](../../literature/pdf/BHV08--draft-2007.pdf#page=322), [weak-star compactness](../../literature/pdf/Con90.pdf#page=145) and [Hahn–Jordan decomposition](../../literature/pdf/Con90.pdf#page=393).
  The latter gives the lattice order on signed measures with probability base, as in the simplex description [before Theorem 5.1 of Goodearl and Handelman](../../literature/pdf/GH86.pdf#page=22).
* For the finite tuple argument I checked Hungerford [VIII.4.9](../../literature/pdf/Hun74.pdf#page=417) over \(\mathbb Q\), [VI.1.3–7](../../literature/pdf/Hun74.pdf#page=338) on transcendence bases, [V.3.4–9](../../literature/pdf/Hun74.pdf#page=285) on algebraic closures and extension of isomorphisms, and [V.3.19](../../literature/pdf/Hun74.pdf#page=292) for \(\mathbb C\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2458 statement](../../claims/Yin_C_A2458_v1.md#statement) | All quantifiers, faces, field restrictions, quotient properties, finite models and finite-list limitations. |
| [Finding](#finding) | [C2458 argument](../../claims/Yin_C_A2458_v1.md#argument) | Whole proof including rational extraction, the two estimates, reducing blocks, joint limits and the count of types. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Comparison of scalar ranks and tracial observations only. |
| [Finding](#finding) | [C2455](../../claims/Yin_C_A2455_v1.md#decision-reviewed-simultaneous-realization) | Sequential realization, simultaneous block maps, simplicity, field extension and all trace ranks. |
| [Finding](#finding) | [C2422](../../claims/Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Two compact convex closures, summed trace convention and support rank lower bound. |
| [Finding](#finding) | [C2428](../../claims/Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Weighted permutation construction in both conventions, orders, matrix units, quotient descent and amplification. |
| [Finding](#finding) | [C2441](../../claims/Yin_C_A2441_v1.md#decision-reviewed-countable-centralizer) | Prefix extraction and the integral quotient with preservation of simplicity and all ranks. |
| [Finding](#finding) | [C2444](../../claims/Yin_C_A2444_v1.md#decision-reviewed-one-square) | Unitary slots and recursion, generation, rational extraction and norm contraction. |
| [Finding](#finding) | [C2446](../../claims/Yin_C_A2446_v1.md#decision-reviewed-simultaneous-compression) | Free unitary construction, stabilization of rows and columns, truncation and bounded representations. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Representations, norm bounds and the additional operator and measure locators above. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#yin-edition) | Supports, tracial GNS construction, type and hyperfiniteness. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=322) | Positive functionals on continuous functions of the compact spaces. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#yin-edition) | Noetherian polynomial rings and field isomorphisms at the passages above. |
| [Finding](#finding) | [Edw67](../../literature/pdf/Edw67.pdf#page=5) | Separation on a Choquet simplex used for strict interpolation in C2455. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Rectangular Sylvester rank axioms and normalization. |
| [Finding](#finding) | [ISV25](../../literature/pdf/ISV25--arxiv-v2.pdf#page=2) | Attribution for the criterion relating extreme traces and factors. |
| [Finding](#finding) | [GH86](../../literature/pdf/GH86.pdf#page=22) | Attribution for the probability simplex and its extreme boundary. |
