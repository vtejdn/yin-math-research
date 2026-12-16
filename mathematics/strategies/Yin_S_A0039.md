---
author: Yin
---
# Detecting rare character values with a fixed rational expression

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Seek an individual divergent matrix and unbounded losses at fixed complexity, including the torsion-free case for the infinite-order phase test. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Compare failure of deletion with the Fourier coefficient of a commuting projection and the resulting determinant obstruction. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Restrict fixed-expression rare-character and interval-ratio searches beyond fixed-right-factor cyclic sums (C764), semidirect products C_p^2 rtimes Gamma or block-Folner auxiliary systems (D114), and polylogarithmic-cycle adaptive bit-clock queries (D145) to non-solvable centralizer embeddings with nonamenable auxiliary intersections. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S25](Yin_S_A0025.md#one-target-at-all-powers-of-a-prime) | The cost of evaluating the large integral residual prompted a change to measuring a projection without putting the entire list of lamps in its formula. |

## Current question

For \(A=(C_p)^n\) and \(u=n/p\to0\) with \(u\log p\to\infty\), can one fixed rational regular expression on a varying discrete overgroup of \(A\) produce projections \(F\) satisfying
\[
             \theta=\tau(F\wedge Q_1)\ge c u,\qquad
             \tau(F)-\theta=o(u),
\]
where \(Q_1\) detects exactly one zero coordinate on the character group?
The expression must use only the permitted operations and a bounded list of group labels, as in [C649](../claims/Yin_C_A0649_v1.md#statement).
Even a meet of positive relative size need not suffice without the bound on the remainder.

## Inputs and obstruction

On 15 December 2026 the [two copies of the projection](../claims/Yin_C_A0649_v1.md#the-two-amalgamations-and-one-integral-matrix) gave a mechanism for obtaining both negative answers in the unrestricted case.
The fixed input size is retained while singular values of order \(p^{-1/2}\) contribute on trace of order \(u\).
The relevant loss is \(u\log p\).
The [independent review](../audits/reviews/Yin_R_A0600_v1.md#finding) includes the passage from this fixed template to an individual injective Gram matrix.
The construction uses finite subgroups of increasing order.
It would leave the torsion-free questions open.

The [distance estimate](../claims/Yin_C_A0649_v1.md#distance-from-differences-of-vertex-values) rules out a short list of monomial translations which becomes sparse after changing the representatives at the vertices.
Even dense translations must pass a [local expansion test](../claims/Yin_C_A0649_v1.md#a-local-expansion-requirement-even-for-dense-labels).
The [finite calibration](../claims/Yin_C_A0649_v1.md#a-calibration-and-the-remaining-question) shows why the two tests do not produce the projection.
There is no established case satisfying the asymptotic hypotheses.

## Next step and decision conditions

Try a marked quotient acting on the characters with a fixed nonsofic kernel.
In a given extension, compare the kernel equations at labels differing in precisely one character coordinate.
A construction must give the lower estimate on the meet and the upper estimate off it on the same sequence.
A negative test should bound the meet for dense data even when the marked limit is nonamenable, or show that the extra kernel can be removed from both estimates.
Changing the number of terms in the expression with \(p\) would lose the conclusion.

## Short intervals of character ratios

A second version works with \(A=C_p^2=\langle x,z\rangle\) and the event \(Q\) that \(z\ne1\) and \(x=z^i\) for \(0\le i<k\) on the character space.
Set \(u=k/p\to0\) with \(u\log p\to\infty\).
By [C672](../claims/Yin_C_A0672_v1.md#decision-reviewed-character-intervals) it suffices to have
\[
           \tau(F\wedge Q)\ge c u,\qquad \tau F\le C u
\]
for fixed \(c>0\) and \(C<\infty\), with no smallness requirement on their ratio.
The [frequency estimate](../claims/Yin_C_A0672_v1.md#small-singular-values-at-many-frequencies) finds many small singular values for each of many slopes.
The full minors of the prime Fourier matrix prevent the counted directions from being lost to the exact kernel.
The [review](../audits/reviews/Yin_R_A0623_v1.md#finding) covers the conversion to one injective matrix conditional on this hypothesis.

The [tests of C674](../claims/Yin_C_A0674_v1.md#decision-reviewed-detection-tests) require \(A\) to lie in the commutator subgroup and the labels to expand all small sets in every quotient retaining any part of \(A\).
Their [proof on actions](../claims/Yin_C_A0674_v1.md#actions-on-sets) permits an arbitrary kernel, with a second moment of the compressed character projection controlling the intersection.
These tests apply to arbitrary subsets of \(k\) slopes.
The [independent review](../audits/reviews/Yin_R_A0625_v1.md#finding) includes the version with independent character coordinates.

Try a presentation with \(A\) already in the commutator subgroup and with no small orbits detected by the quotient tests.
Check whether the same labels yield a sharp change of dimension when the relation \(x=z^i\) crosses an endpoint.
A family allowing a bounded number of extra intervals would still have to give the meet on the specified interval.
No detector satisfying the two estimates has been obtained.
The unreviewed [character-ratio kernel draft](../drafts/Yin_D_A0114.md#statement) rules out all semidirect products \(C_p^2\rtimes\Gamma\) for bounded-term direct kernels and blockwise Følner auxiliary systems (even with expanding external labels) and forces [a nullity jump on centralizers or their line quotients](../drafts/Yin_D_A0114.md#a-jump-on-centralizers-or-their-central-quotients) whenever concentration occurs over a fixed finite scalar alphabet.
A separate test for computing many character values is to bound the trace cost of implementing a diagonal projection on a binary character space, using the determinant of its compression against a second basis.

## Binary coordinates and arbitrary abelian groups of prime power order

On 15 December 2026 [C682](../claims/Yin_C_A0682_v1.md#decision-reviewed-character-loss) and its [review](../audits/reviews/Yin_R_A0633_v1.md#finding) gave an optimal loss for one comparison between coordinate subspaces in a finite Fourier matrix.
For a product of cyclic groups of orders \(p^{m_i}\) it is comparable, after division by the group order and averaging over the primitive central characters, to
\(\sqrt{\sum_i m_i^2}\log p\).
The ordering of the rows and columns uses the [cyclic elementary divisors](../literature/pdf/KW01--author.pdf#page=21).
The calculation at a prescribed rank allows rectangular submatrices with nontrivial kernel.

For \(d\) bits the useful projection on the negative central summand selects strings with strictly fewer than half their bits set.
An approximation in rank within \(1/65536\) of the auxiliary trace \(\delta\) is enough.
The [exterior power estimate](../claims/Yin_C_A0682_v1.md#a-positive-fraction-of-small-singular-values) prevents a small number of singular values from accounting for the whole loss.
Either such an approximation or an exact list of free labels as in (5) there would suffice if \(\delta\sqrt d\) were unbounded.
A single cyclic coordinate of order \(2^d\) instead needs \(\delta d\) unbounded in the exact version.
These conditions are necessary limits on any attempt to implement the [lists in S25](Yin_S_A0025.md#trace-loss-for-layered-matrices) under universal determinant class.

Test whether the binary weight comparison can be evaluated more cheaply than a list of independent output labels.
In using an auxiliary group, check both the error in rank and the trace of the auxiliary projection before taking the product.
The cost of realizing such a projection in a rational expression is unresolved.
In the same working draft, [affine-subspace Fourier estimates](../drafts/Yin_D_A0114.md#the-binary-majority-projection) exclude fixed rational expressions with small Følner quotients modulo an abelian normal subgroup on the binary majority projection, and [blockwise grid-support bounds on prime-power abelian groups](../drafts/Yin_D_A0114.md#exact-graphs-on-all-the-prime-power-groups) require an auxiliary block subgroup \(H_j\) and input translate meeting \(A\) in at least \(c\sqrt D\) elements.

## Absolute phases and individual divergence

A different source of intervals became available on 15 December 2026.
Suppose a projection over the complex rank closure commutes with an infinite-order element and its trace paired with the inverse of that element is nonzero.
The [two nested arcs in C694](../claims/Yin_C_A0694_v1.md#two-nested-arcs-from-a-finite-expression) then require only finitely many operations on the original data after passage to overgroups.
On the integer Heisenberg group the first arc supplies a long interval of a slow rotation and the second allows a polynomial with many vanishing derivatives to give small positive singular values.
The [review](../audits/reviews/Yin_R_A0645_v1.md#finding) includes the exclusion of the exact kernel and the integral Gram matrix with divergent negative logarithmic integral.
The assumption on the Fourier coefficient remains open.
The argument also works within torsion-free groups and does not construct an interval of ratios for the original finite test.

The [cyclic subgroup question in S44](Yin_S_A0044.md#question-and-criterion) examines what remains when all such coefficients vanish.
If a function of one group element occurs in the rank closure, intervals of positions can still force a large loss whenever they detect an exact rank and contain a sufficiently large space of approximate kernel vectors.
The cost of selecting the positions enters before comparing with the lower bound on singular counts.
For a general measurable function that rate is unknown.

## Intervals for powers of one function

The [rectangular array in S44](Yin_S_A0044.md#concentration-and-the-cost-of-the-last-row) supplies a different required width.
For periods \(q\), a length \(n\) and a number \(d\) of powers as in [C706 (1)](../claims/Yin_C_A0706_v1.md#statement), one needs an interval of relative size comparable to \(1/d\).
The allowable rank loss of the selecting expression is a sufficiently small fixed multiple of \(1/d\).
The criterion uses an orbit of projections under a group element.
It does not require the positions to be eigenspaces of another group element.
This distinction matters because on a cyclic group of characters a proposed selection can itself force large logarithmic loss.
At the original interval of ratios, first ask which kernel systems can place an excessive fraction of their trace on the interval even before imposing that the matrix coefficients be algebraic.

## An obstruction from the marked limit of the expression

For a cyclic sequence of \(q\) orthogonal projections conjugate by \(h\), use \(Q\) for the first \(n\), \(E\) for their total sum and \(u=n/q\).
By [C720 (1)](../claims/Yin_C_A0720_v1.md#decision-reviewed-sparse-intervals) each Fourier coefficient of \(Q-uE\) is at most \(4u(q/n^2)^{1/3}\) in absolute value.
Consecutive conjugates change a coefficient by at most \(2/q\).
A large coefficient would therefore require many other large coefficients on its orbit, exceeding the squared trace norm.
This works for projections in any group von Neumann algebra, including cycles not given by a finite group of characters.

The approximation required for [C706 (7)](../claims/Yin_C_A0706_v1.md#cost-of-the-interval-projection) cannot have an amenable marked limit on the labels of its expression.
Under individual determinant class for all groups, a fixed matrix kernel with algebraic coefficients cannot do this at all.
For a coordinate image given by \(T x+D y=0\) the [same test](../claims/Yin_C_A0720_v1.md#coordinate-images) requires a part of \(\ker D^*\) of dimension at least \(399\alpha/400\) orthogonal to the finitely supported solutions in every marked limit.
The [review](../audits/reviews/Yin_R_A0671_v1.md#finding) also verifies the restriction on the norms of lifts.
The split graph construction below uses a coordinate image and so is compatible with this restriction.
In particular the bounds on powers of a fixed Gram operator cannot just be applied to an unbounded relative inverse.

## An exact expression for a sparse set of binary characters

On 16 December 2026 the [construction of C732 v2](../claims/Yin_C_A0732_v2.md#decision-reviewed-sparse-sets) gave a fixed rational regular expression for any prescribed subset of at most \(N^{1-\eta}\) of the \(N\) characters of an elementary abelian two-group, for fixed \(\eta>0\).
The overgroup and the group labels can vary.
Two systems of equations identify vectors at the vertices of a coloured graph.
Split a selected vertex into two, assigning one colour to each, and keep the labels determined by a fixed number of binary coordinates.
Graphical small cancellation makes the two vertices distinct in the presented group.
The two solutions agree elsewhere, and the closed sum of the two output images in a free product fills the selected coordinate.
The passage to a coordinate image is essential for the comparison with C720.

The [first review](../audits/reviews/Yin_R_A0683_v1.md#finding) found a missing mass hypothesis in a separate terminal estimate.
The [second review](../audits/reviews/Yin_R_A0683_v2.md#finding) checks the correction and the entire construction.
The estimate normalized by \(n/q\) needs no lower bound on orbit mass.
To normalize it by the trace of the interval itself one needs positive mass uniformly, as in the actual application.

This suffices for the [rationality question in S44](Yin_S_A0044.md#descent-without-the-extra-interval-hypothesis).
It leaves the original ratio test of C672 open.
A polynomial saving in the size of a character space is too expensive for that test, where the desired relative mass times the logarithm of the prime must diverge.
For a direct counterexample to determinant class, look for a pair of operations with greater logarithmic loss on the sparse part or a construction that permits a much denser selection.
In infinite-order cyclic directions [C764](../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) also rules out unbounded trace compression from bounded linear combinations with fixed affiliated right factors, while the unreviewed [torsion-free half-projection selection draft](../drafts/Yin_D_A0145.md#what-survives-in-the-torsion-free-construction) pairs direct graphical-\(C(6)\) selection on free orbits with [adaptive decision-tree and fixed-bit obstructions](../drafts/Yin_D_A0145.md#an-obstruction-for-adaptive-observations-of-the-clock) on bit-permutation clocks.

## Selecting the position through commutation

The [torsion-free argument of C737](../claims/Yin_C_A0737_v1.md#keeping-one-term-in-the-row-of-powers) gives another way of using a small subset of a long cycle.
Only one iterate of a fixed initial event has to fail to commute with the acting letter.
The other iterates are allowed in the input, since [their total output rank](Yin_S_A0044.md#torsion-free-descent-by-keeping-a-single-iterate) can be bounded after multiplying the rows.
For the ratio test of C672 the corresponding question is whether unwanted terms can all be forced into ranges of dimension small compared to the mass times the logarithmic gain.
The exact expression for a sparse set of binary characters and this estimate have different hypotheses.
