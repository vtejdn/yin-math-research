---
author: Yin
---

# Independent review of the two-generator embedding in C2704

## Finding

At 2026-12-31T08:23 UTC an isolated agent outside the proof development independently checked the full statement and argument of C2704 v1.
The initial inputs were the mathematical text, the specified dependency passages and the A0006 v2 contract.
No earlier verdict, development discussion or author response was supplied or used.

**Mathematical finding.**
The argument establishes the stated embedding, uniform estimates, algorithmic assertions and product equivalence.
There is one local counting slip for inner pinches, detailed below.
It does not affect the weight estimate or any conclusion.

### Generation and embeddings

For the fixed nonhalting instance of C2588 the abelianization is finitely generated abelian and hence sofic, so it is trivial.
Thus enumeration with the fixed word algorithm finds the required commutator expressions independently of the input.
C2703 supplies fixed bounds on both the number of conjugates and the lengths of their conjugators, including for repeated or trivial marks.
In its construction the input letters use the two entries corresponding to \(g_i u\) and \(u\), with the latter inverted.
No choice here tests a relation of the input.

For a positive difference of powers of two the valuation at two determines the smaller power and then the difference determines the larger.
Reversing the pair gives the negative differences.
The first block has diameter less than \(R\), while every pair involving another designated site has cyclic distance at least \(R\), including across zero.
The two reading orders act by signs, and the final padding gives the same \(m=O(n+1)\) on both sides.
The reversed inverse list cancels the entire string following \(h\) in precisely that order.
Repeated values and identity entries cannot introduce extra overlaps.
Aligning each ordered pair therefore gives its commutator at a single site.
Conjugation there by a translated array or its inverse acts by the corresponding single entry or inverse.
The bounds from C2703 thus give all coordinate generators with a bounded number of translates.

Both \(\ell_i\) are coprime to \(m\), so the return product at each site is a cyclic rotation of the product at zero.
The reduced powers of \(p q\) have unbounded syllable length.
Centrality of \(y_i\), the equation \(r\ell_i+sm=0\) and the return product to power \(r\) therefore give an injective edge map on each side.
The swap is a basis permutation.
The tree presentation and reduced loop criterion give both inclusions, and cyclic reduction puts torsion in a vertex.
C2703, the free products, finite powers and projection to the infinite shift give torsion-freeness whenever the input has it.
Substitution of the swap gives exactly the two words for \(f_i\) in the claim, so each translated array costs \(O(m)\) letters and the upper bound follows.
In a target killing all copies of \(H\), normal generation kills the base.
Multiplying the second resulting power equality on the right by the inverse of the first gives \(a=b\) without any commutation assumption, and the first equality then kills both.

### Length and effective reduction

The two distinguished syllables and their inverses are distinct by the free factors and torsion-freeness.
Inverse cancellations contribute zero, a single merger costs at most three and conjugation costs at most six.
Shifts preserve the average.
For an edge element the error after division by \(8m\) is at most \((3m+3)/(8m)<1/2\), including for negative powers.
Thus rounding recovers the first exponent exactly and the shift recovers the second.
On arbitrary elements the rounding errors contribute at most \(3/2\) to the defect in addition to \(3/8\).
Since \(\ell_i/m\le 1+1/m\), the sum of absolute values has bounded additive error independent of \(n\), and transfers preserve it exactly.

The phrase “at most \(2l\) crossings inside or bounding it” is too strong for a general inner interval.
Between two consecutive \(b\) letters the return and next departure can pinch around an identity label with \(l=0\).
At most \(2l\) crossings belong to excursions for enclosed letters, with at most two further boundary crossings.
This gives the same linear bound for \(l\ge1\), and an empty interval transfers zero weight.
When all crossings disappear, each outermost pinch begins with a departure and ends with a return, so both bounding crossings already belong to enclosed excursions.
These intervals are disjoint and the total transferred weight there is \(O(N)\).
The reduced path must end without crossings for an element of \(Q\), since multiplying by the inverse vertex label otherwise leaves a nonempty reduced identity loop.
At site zero each occurrence of \(f_1^{\pm1}\) contributes at most one entry.
Projection kills the only entries of potentially unbounded length, \(h^{\pm1}\), and fixes \(Q\).
C2703 (1) then gives the lower bound with no factor of \(m\).

Integrality of the second candidate followed by actual equality tests handles false candidates.
The same weight bound controls their sizes before a test succeeds.
There are linearly many successful transfers and rescanning all remaining crossings takes polynomially many tests.
Explicit replacements have length \(O(m(1+N))\) apiece, and each array entry uses \(O(m)\) base letters.
Coordinate multiplication concatenates and permutes these words.
Free product reduction and the algorithms of C2588 and C2703 therefore use polynomial time and polynomial query lengths relative to the input oracle.
Substituting the generator words gives the converse reduction.
For fixed \(n\) agreement on the bounded input tests reproduces all answers, including adaptive queries.
Presentations of the finitely many coordinates, the shift relations and the swap permit elimination by the specified words, also for recursively enumerated relators.

### Products and scope

With the joint hypothesis, C2703 and C2694 allow all the required free products, cyclic groups, regular finite-position wreath products and direct products together.
Keeping the integral shift as well as its residue makes the indicated map of \(D_i\) injective.
C2695 applies to the injective abelian edge maps, retaining unchanged entries.
Conversely each requested input entry can be obtained by restriction from its output, and each occurrence of \(H\) from any output since the family is nonempty.
C2586 permits these restrictions separately with repetitions.

For each countable input the two commutators of the construction in C2701 localize first at the inner zero and then at the outer zero, without any determinant premise.
The two subgroups generated there are countable, and projection to each shift preserves the torsion-free conclusion.
For any finite selection of inputs, finite products of their direct sums are again sums of the individual coordinates.
The identifications have trivial loop transport, so C2699 supplies the graph hypothesis of C2700 simultaneously.
Both applications of C2700 use the amenable integer shift and the prescribed copies at zero.
This justifies applying the finite-list result to all the resulting two-generator groups together.

Constant coefficients on a single Bernoulli action give the claimed regular sign.
Right cosets preserve the regular action and the identity coefficient in every Gram moment with the same summed trace.
Compact support determines the measure including its zero atom, hence also the omitted-zero integral even in the divergent case.
Injectivity preserves coefficient sums and matrix sizes.
These results address a restricted class and preserve witnesses under embedding.
They do not resolve either universal question in A0006 v2.

**Source scope.**
I checked the uses of the project results below at their stated interfaces, including the normal form references recorded in C377.
C2704 gives direct proofs of the split quasimorphism estimate and finite localization.
The Rolli attribution and other background comparisons were not independently checked against external sources.
This review makes no separate finding on the proofs of the upstream results or on source completeness beyond the supplied passages.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2704 statement](../../claims/Yin_C_A2704_v1.md#statement) | All quantifiers, finite and countable inputs, lengths, algorithms, product equivalence and matrix data. |
| [Finding](#finding) | [C2704 argument](../../claims/Yin_C_A2704_v1.md#argument) | Whole proof and direct interfaces, including the inner crossing count qualification. |
| [Finding](#finding) | [C377 v4 normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Convention (G5), vertex inclusions and nonempty reduced loops. |
| [Finding](#finding) | [C2586](../../claims/Yin_C_A2586_v1.md#statement) | Product action (1), separate restriction and constant coefficients. |
| [Finding](#finding) | [C2588](../../claims/Yin_C_A2588_v1.md#statement) | Fixed nonhalting group, presentations, word algorithm, torsion and sofic images. |
| [Finding](#finding) | [C2694](../../claims/Yin_C_A2694_v1.md#closure-under-graph-actions) | Simultaneous closure including regular restricted wreath products. |
| [Finding](#finding) | [C2695](../../claims/Yin_C_A2695_v1.md#simultaneous-determinant-bound) | Amalgamation with amenable edge groups. |
| [Finding](#finding) | [C2699](../../claims/Yin_C_A2699_v1.md#statement) | Direct sums with identity coordinate identifications. |
| [Finding](#finding) | [C2700](../../claims/Yin_C_A2700_v1.md#enlarging-the-vertices) | Finite product hypothesis and two successive countable subgroups with prescribed positions. |
| [Finding](#finding) | [C2701](../../claims/Yin_C_A2701_v1.md#encoding-the-copies) | Algebraic inclusions at zero and the simultaneous use of the two shifts. |
| [Finding](#finding) | [C2703](../../claims/Yin_C_A2703_v1.md#statement) | Normal generation, lengths, effective presentations, word tests, torsion and joint product condition. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Normalizations and extent of the lower bounds only. |
