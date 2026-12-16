---
author: Yin
---

# Independent review of rationality on abelian subgroups in torsion-free extensions

## Finding

At 2026-12-16T02:57 UTC I concluded for Yin that the full argument of [C737 v1](../../claims/Yin_C_A0737_v1.md#decision-initial), Git blob `accd576c177f32cd154ff817d91c8f54bb998446`, establishes the stated implications.
I worked in a separate context with no role in development or repair.
I received the fixed input and scope in isolation from development dialogue, drafts, defenses and prior review conclusions.
I formed and reported my initial findings from the candidate, the three contracts and the supporting mathematics before comparing the independent findings linked below and inspecting the primary passages.
The intersections, filtration and finite list conclusions use both hypotheses.
Only the graph conclusions discharge the hypothesis of failure of complex strong Atiyah.
This is a proof review of the conditional results, with no Task completion assessment.

### The interval and its iterates

Failure in [A0001](../../tasks/Yin_T_A0001_v1.md#contract) permits a single choice of a rational half projection before \(L,k,d\) are chosen.
The selected index in [C414 (4) with R356](Yin_R_A0356_v1.md#fixed-word-problem) exists even for a complex witness of irrational nullity, as used in [C491 with R433](Yin_R_A0433_v1.md#finding).
Restricted sums of the torsion-free site groups are torsion-free and their site traces factor on each finite set.
Projection to the free group excludes torsion in the semidirect product, even when the action has a kernel.

With the shift convention of [C529 with R472](Yin_R_A0472_v1.md#the-first-return), a first visit at \(a>0\) contributes \(S_i^a\) to \(V_i\) on that event.
Thus the middle \(c\) in \(cV_i^* c V_i c\) tests \(10\) at \(a\).
Conditioning on the common \(10\), the probability of this outcome at the first visit is \(\sum_{a\ge1}2^{1-a}/4=1/2\).
Distinct lines use disjoint positive pairs, and swapping all these pairs on one line complements its bit without changing the first visit.
The indicated physical permutations therefore implement the stated images of events without any commutation requirement on the shift letters.

In the cycle of \(k\) second-tree bits the conjugate tests commute and repeat after \(k\) steps.
By [C735 with R686](Yin_R_A0686_v1.md#first-returns-and-the-row), on a marked pattern with \(s\) ones equality of the return with the \(k\)-step shift forces invariance under the power \(k(1-s)\).
Only \(s=1\) survives since the letter has infinite order.
The flip gives precisely \(\pi_0\), including at \(k=1\).
The \(k\)-step shift itself is one group label.
Each prescribed \(T_e\) is injective on the listed indices with countably infinite complements on both sides.
It sends the initial part \(b_*=e\) onto \(b_{\varnothing}=e\).
These two initial parts partition \(c\), as do the final parts, proving both unitary identities.
On that part the new path starts with \(e\) followed by the old path and the second tree is transported unchanged.
Since \(\pi_j\) commutes with the initial parts the mixed terms vanish, proving (3) at every iterate.

The carry into the next digit exactly when all earlier digits are one gives \(w'_j=r(w_j)\) inductively.
Only the tree based at \(1^L\) changes its internal digits, so exactly at level \(L\) a wrap of the low word advances the higher word.
For \(L=0\) the low word is empty and the higher word always advances.
Each path reads fresh bits, and conditional on the low word the higher one is uniform.
This gives the \(q\) equal pieces of trace \(1/(4q)\), advanced in the positive direction, with high word zero on exactly the first \(n\).
The degree map on the free letter \(h\) separates every nonzero power from the site algebra, including every nonzero multiple of \(q\).
Thus the mixed traces in (2) vanish, and every other \(\pi_j\) is invariant as required.

### The two periods

Right cosets preserve the trace and affiliated operations under each inclusion.
The direct product with \(N\) makes \(c\) and every \(\pi_j\) for \(j\ne L\) commute with all of \(A\), hence with \(f\) by bounded functional calculus after amalgamation.
The argument uses no such commutation for \(\pi_L\).
The first period gives \(1/(4d)\le\beta\le1/d\).
In the backward shift the cut kills the step landing at \(F_{d-1}\), so exactly the inputs at \(F_b\) reach \(F_0\) at step \(b\) for \(0\le b<d\), including the singleton case.
On the complement \(F_0\) annihilates the result.
Orthogonality gives
\[
 R\pi_LR^*=F_0\sum_{b=0}^{d-1}f^b\pi_L(f^*)^b=F_0T_LT_L^*.
\]
Polar decomposition with summed matrix trace gives (5) for \(j=L\).
For \(j\ne L\), the range of \(RU^j\pi_0\) lies in the range of \(F_0\pi_j\), of trace \(\beta/(4\cdot2^k)\).
This bounds the rank using just one output position, independently of the number of powers in the row.

The second sector reduces the shift, data and relative inverse in (6).
In the forward expansion a start at \(i\) survives \(j\) steps exactly for \(i+j<M\), giving (7) with every start allowed.
At \(j=L\) the shift is isometric on these \(M-L\) pieces.
The independent trace multiplier is \((M-L)\tau(E_0)\beta\ge1/(32d)\) since \(M=2(L+1)\).
The remaining sum costs rank at most \(M\beta/(4\cdot2^k)\).
Intersecting the low singular subspace with the difference kernel and then subtracting the changed zero atom costs at most twice that rank, giving (4) at the same closed upper endpoint.
Any affiliated value on the complementary sector only adds nonnegative mass.
All varying powers used as labels in (6) are group elements, and the geometric expansion is used solely to estimate this fixed expression.

### The two alternatives in a primitive direction

I checked [C705 with R656](Yin_R_A0656_v1.md#finding) for both coefficient conclusions and finite generation.
A failure of the complex intersection equality restricts to a finitely generated free abelian subgroup and then yields a nonrational element in the actual regular closure over \(\overline{\mathbb Q}\) on a triple amalgam times a finite-rank free abelian group.
Both operations stay in the class.
A real component is recovered from its Cayley transform \(z\) by \(i(1+z)/(1-z)\) since it is finite almost everywhere.
Thus testing these unitaries suffices, including for originally unbounded inputs.
At rank zero the intermediate complex rationality test concerns scalars only.

For the specified sequence \(nd=q/16\) and the adjacent cross degree bound is \(6q/16<q\).
Divisibility and both little-oh conditions of C706 hold.
By [C699 with R650](Yin_R_A0650_v1.md#the-subgroup-gap), every required amalgam has the field property on the abelian subgroup under individual determinant class.
The extracted coefficients over \(N\times\langle h^q\rangle\) therefore place all rotations \(f(\omega h,\theta)\) with \(\omega^{q_i}=1\) for some \(i\) in one field.
I used [C706 with R657](Yin_R_A0657_v1.md#extra-torus-and-common-degree) for the rotation and concentration arguments.
A nonzero minor over the invariant field has full support, giving independence on almost every joint fiber for that period.
In case of dependence on a tail, each chosen irreducible relation divides the next by the resultant degree bound.
The normalized translates of a fixed earlier relation number at most \(d_i\), forcing its coefficients to be fixed by subgroups of orders at least \(q_i/d_i\).
The bounded injective transform of each coefficient thus has only frequency zero in \(h\).
This gives a positive-degree relation in \(f\) over the invariant field with \(h\) adjoined, since \(h\) is transcendental over the part in \(U_N\) by the root bound on almost every slice.

In the independent case, the subsequence is common to the parameter slices and precedes the choice of \(B\).
For fixed \(B>0\) the normalized conditional counts have lower limit at least \(\gamma/100\) almost everywhere.
Only the measurable counts enter Fatou's lemma, so the averaged bound \(\gamma/200\) holds eventually without uniform choices of compact sets.
On \(c\), products of position projections and shifts reduce to linear combinations of \(P_i h^j\).
Their normalized traces agree with those of the shift with Haar wrap by (2), and the independent \(N\) coordinate retains Haar probability.
The trace representation thus gives the same functional calculus and normalized evaluation \(q^{-1/2}\xi^a f(\xi,\theta)^b\) on the \(nd\) input columns.
The corner weight gives \(b_{T_L}(e^{-Bd})\ge\gamma/800\).
As \(M/2^k\to0\), (4) leaves at least \(\gamma/(51200d)\).
Integration from \(e^{-Bd}\) to one gives the asserted lower bound linear in \(B\).

By [C516 with R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons) the output selector appended to the graph equations preserves at least the positive count at threshold \(u\), including for unbounded intermediate expressions.
The equation kernel contains the entire kernel of the stack, so nonunique auxiliary lifts do not change the comparison after removal of zero.
The number field calculation in [C698 with R649](Yin_R_A0649_v1.md#group-realizations-and-cost) uses one fixed change of basis to the embeddings and one common denominator.
Its threshold dilation \(C\ge1\) costs at most \(\log C\) of the scalar input integral.
Bounded sizes and coefficient sums give bounded circuit sizes, contradicting [C735 with R686](Yin_R_A0686_v1.md#circuits-and-determinant-class) as \(B\) is arbitrary.

In the dependent case separability and full support of nonzero coefficients leave a nonzero leading coefficient and discriminant as polynomials on almost every slice.
The measurable selection of local holomorphic branches then permits the Taylor approximation of C698 on disjoint compact sets of total measure at least one half, even for a linear equation.
The period equations of [C552 with R495](Yin_R_A0495_v1.md#from-the-graph-equations-to-finite-rank) need only the fields just checked.
The last column of the complementary expected support gives the basis coefficients, and dependence of \(2(\lfloor Q/2\rfloor+1)>Q\) terms gives the rational equation.
A Bézout identity and full support keep the same reduced degree \(d_Q\) on almost every fiber.
If \(d_Q<Q/4\) eventually then \(d_Q+d_{2Q}<3Q/4\).
Independence of the first \(Q\) powers over functions of \(h^Q,\theta\) forces the cross product to vanish.
Monic normalization and [C548 with R491](Yin_R_A0491_v1.md#loss-on-the-intervals-and-passage-to-the-common-divisor) give a fixed pair with coefficients in \(U_N\) by Fourier support.

Otherwise the chosen interval has length \(Q/4\) and proportion \(1/4\).
The products in the cross multiplication have degree at most \(Q/2+Q/4-1<Q\).
Hence there is no wrap, and any nonzero common multiplier would give one of the two vectors degree at least \(Q/4\), impossible even at equality.
This proves injectivity on the selected input.
By C698 (4)–(5) the normalized positive count through \(e^{-(\log Q)^3}\) is eventually at least \((1/2)(1/4)/40=1/320\) on almost every slice after averaging in the wrap variable.
Fatou and the weight \(1/4\) give \(1/2560\) eventually in the group.
Here \(L=\log_2 Q-2\), so direct composition for \(Q_*\) joins only \(O(\log Q)\) fixed graphs, with no relative inverse of a growing expression.
The same scalar comparison yields an integral system of that order in both size and total coefficient sum.
Its negative integral is at least \(((\log Q)^3-\log C)/2560\) for large \(Q\).
Termwise row computation and C735 bound it by \(O(\log Q(1+\log\log Q)^2)\), excluding this alternative.

Coordinate directions now suffice for [C419 with R361](Yin_R_A0361_v1.md#random-rows-and-joint-rationality) as used in C552.
With a common degree bound \(m\), interpolation at \(2m+1\) admissible points forces a cross product of degree at most \(2m\) to vanish.
Induction in the other variables gives joint rationality.
C705 (2) returns both intersections with the asserted fields of coefficients.

### Filtrations and graph consequences

The intrinsic complex rank closure of \(A\) is \(\operatorname{Frac}(\mathbb C A)\), since each nonzero denominator has full support on its finitely generated support subgroup and distinct fractions are at distance one.
The intersection in the countable amalgam over \(A\) gives [C417 (2) with R359](Yin_R_A0359_v1.md#graphs-copies-and-the-kernel-test).
For each virtually abelian stage, [C716 with R667](Yin_R_A0667_v1.md#compression-and-the-two-implications) compresses the maximizer from the coset representation using an abelian subgroup of finite index.
The marked continuity from C491 permits [C734 part 1 with R685](Yin_R_A0685_v1.md#the-comparison-and-its-consequences) on the directed system of finitely generated subgroups, with arbitrary cardinality.
This uses neither a determinant sign nor the all-group hypothesis of C734 part 2.
[C709 with R660](Yin_R_A0660_v1.md#compactness-and-rational-functions) now gives a finite list of quotients in the recorded elements at each fixed expression and rank error strictly below \(1/2\).
The recorded elements may vary.

A finite subgroup of \(J_0\) preserves the finite hull of a vertex orbit and fixes its center, fixing both endpoints in the edge case since the action has no inversions.
It is thus conjugate into a torsion-free vertex group and is trivial.
If complex strong Atiyah holds throughout this class, all the nullity groups equal \(\mathbb Z\) and the actual division closure on \(J_0\) is a skew field by L1.
It is closed under adjoint, and its nonzero elements have relative inverse equal to their inverse.
Thus it equals the regular closure.
If strong Atiyah fails, the comparison just proved holds at every incidence.
Each edge inherits the rank grid of an incident vertex, making its regular closure rank closed.
[C694 with R645](Yin_R_A0645_v1.md#consequences-and-limits) gives the vertex closure equalities under individual determinant class.
C417 (5) therefore applies to the actual regular rings, including loops and infinite graphs without a common denominator.
The sum uses finite sums of vertex nullities and their additive inverses.
Integer ranks and integer nullities are equivalent by subtraction from the column size.

C131 v1 initially had a self-review.
I checked the required equivalence directly and compared the independent checks in R645 and [R667](Yin_R_A0667_v1.md#graphs-and-denominators).
Epicity gives the tensor equality on the regular closure, and the dominion of that regular ring in the affiliated algebra gives the converse.
Balancing on generators and inverses, clearing the two outer legs and negating the balancing tuple gives the sign \(sP_e b-aP_e t\).
Conversely finite-rank tensors have both legs in \(L^2\), hence in the affiliated algebra, and cancellation of the two outer units after balancing recovers the equality for the same \(u\).
This gives the existential criterion at every finite marking, including unbounded \(u\).
A failure of a graph implication under its structural hypotheses thus contradicts universal individual determinant class in the torsion-free class.
The unconditional part of [C461 with R403](Yin_R_A0403_v1.md#exact-matching-for-determinant-class) supplies an injective positive integral Gram matrix of determinant zero.
Indeed the supplement makes total nullity equal the original input size and the new rows remove precisely that dimension, retaining at least the original punctured singular count through \(v\) for \(0<v\le1\).
Restricting to the subgroup generated by the supports of the integral factor preserves the Gram form and trace, possibly on a different group from \(J_0\).

### Sources and scope of reuse

I found no unresolved substantive source input or attribution gap for these implications.
I matched the fifteen candidate hashes recorded for C491, C516, C529, C545, C548, C552, C694, C698, C699, C705, C706, C709, C716, C734 and C735 by restoring the initial selectors and omitting later decisions with the applicable line endings in memory.
I compared the other fixed arguments with the indicated version and section bindings.
I used prior findings only on the unchanged inputs described here.
I reused the [source checks of R657](Yin_R_A0657_v1.md#source-coverage) for polynomial factorization, the resultant and localization, and [those of R649](Yin_R_A0649_v1.md#source-coverage) for affiliated calculus, the variational bound and branch approximation.
I checked the following primary passages for statements and applicability, without a new full audit of their proofs.

* In [Tao's preliminary edition, p. 110](../../literature/pdf/Tao11--author-preliminary.pdf#page=126), Corollary 1.4.47 applies to both sequences of nonnegative conditional counts.
  [Theorem 1.7.15 and Corollary 1.7.17, pp. 200–202](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) apply to the product Haar probabilities using Borel representatives, with only countably many periods needed for the conull slices.
* [Diekert and Weiß, arXiv v3, pp. 23–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), Proposition 3.7, Corollary 3.9, Example 3.11, Remark 3.13(ii) and §3.3 give vertex injection, preservation of reduced paths and the tree action.
  The amalgams in the proof remain torsion-free by cyclic reduction, including countably many factors since each word involves only finitely many.
* [Jaikin-Zapirain, pp. 477–480](../../literature/pdf/JZ19.pdf#page=14), Propositions 3.2, 3.4 and 4.2, and [Proposition 6.1, pp. 491–492](../../literature/pdf/JZ19.pdf#page=28) give relative inverses in the proper regular ring, finite iteration, the dominion and the multiplication isomorphism used above.
  The inherited positive definite involution also gives proper matrix involutions.
* [Lück and Linnell, arXiv v3, Definition 2.2 and Theorem 2.3(3), p. 10](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) apply to the torsion-free \(J_0\) with \(F=\mathbb C\).
  Taking adjoints takes the row kernel of right multiplication to the column kernel for the adjoint matrix, preserving the summed projection trace.
  Group inversion exchanges left and right regular conventions and fixes the trace vector.
  The sentence before the inclusion diagram on [p. 9](../../literature/pdf/LL18--arxiv-v3.pdf#page=9) and [journal p. 42](../../literature/pdf/LL18--journal.pdf#page=11) lists the two closure symbols in reversed order.
  The inclusion diagram and Theorem 2.3(3) itself identify \(D\) as division closure and the source's \(R\) as rational closure.
  The equality with the project's regular closure follows separately by relative inversion as above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0737_v1.md#decision-initial) | Fixed proposal and all selected mathematical inputs at the stated blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0737_v1.md#statement) | Both coefficient fields, filtration and finite list assertions, graph hypotheses, conclusions and obstruction. |
| [Finding](#finding) | [Interval](../../claims/Yin_C_A0737_v1.md#an-interval-at-one-iterate) | All parameters, fixed expressions, traces, invariance and (1)–(2). |
| [Finding](#finding) | [Signed permutations](../../claims/Yin_C_A0737_v1.md#signed-permutations-of-independent-bits) | The physical action, independence on the common corner, first returns and torsion-freeness. |
| [Finding](#finding) | [Trees](../../claims/Yin_C_A0737_v1.md#two-trees-and-a-unitary) | The initial event, permutation extensions, unitarity, covariance and (3). |
| [Finding](#finding) | [Clock](../../claims/Yin_C_A0737_v1.md#the-infinite-order-clock) | Both carry operations, orbit orientation, endpoint levels and all mixed traces. |
| [Finding](#finding) | [Row and proof](../../claims/Yin_C_A0737_v1.md#keeping-one-term-in-the-row-of-powers) | Exact statement and argument for (4)–(7), two independent periods, all starts, rank loss, thresholds and expression size. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_A0737_v1.md#descent-within-the-torsion-free-class) | Both alternatives, degree bounds, singular counts, integral estimates, interpolation, coefficients and filtrations. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_A0737_v1.md#graphs-without-a-failure-hypothesis) | Both cases, denominators, actual rings, unrestricted equation and injective Gram implication. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#argument) | Half projection, subgroup operations and complex rank continuity under the two hypotheses. |
| [Finding](#finding) | [C529](../../claims/Yin_C_A0529_v1.md#a-common-corner-and-first-returns) | Equations (4)–(5) on lines of pairs sharing the origin. |
| [Finding](#finding) | [C735](../../claims/Yin_C_A0735_v1.md#one-position-per-period) | First return identity, trace bounds and backward row with an algebraic coefficient field. |
| [Finding](#finding) | [C735 bounds](../../claims/Yin_C_A0735_v1.md#statement) | Torsion-free circuit estimate for bounded and logarithmically growing sizes. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#conditional-trace-of-the-meet) | Amalgam normal form and torsion-free inclusions. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) | Rank perturbation at the same threshold and graph transfer (13) with fixed scalar dilation. |
| [Finding](#finding) | [C698 orbit](../../claims/Yin_C_A0698_v1.md#intervals-in-group-extensions) | Trace model of the cyclic shift with Haar wrap. |
| [Finding](#finding) | [C698 separation](../../claims/Yin_C_A0698_v1.md#a-function-in-the-cyclic-intersection) | Polynomial separation for one interval with the new length. |
| [Finding](#finding) | [C698 counts](../../claims/Yin_C_A0698_v1.md#small-singular-values-on-many-directions) | Equations (4)–(5) with the cubic logarithmic scale and quarter interval, including the holomorphic approximation. |
| [Finding](#finding) | [C705](../../claims/Yin_C_A0705_v1.md#a-uniform-support-bound) | Finite generation and both reductions in (1)–(2). |
| [Finding](#finding) | [C706](../../claims/Yin_C_A0706_v1.md#independence-along-a-subsequence) | Rotation field and the resultant comparison for the selected nested periods. |
| [Finding](#finding) | [C706 estimates](../../claims/Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph) | Equations (3)–(5), normalized positive count for each fixed rate. |
| [Finding](#finding) | [C706 directions](../../claims/Yin_C_A0706_v1.md#conditional-descent-for-torsion-free-abelian-subgroups) | Extra torus, two alternatives, branches and averaging only. |
| [Finding](#finding) | [C699](../../claims/Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | Field property on the torsion-free abelian subgroup of each enlarged group. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | First bound in (1) and finite systems with relative inverse gates. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#directional-rationality) | Period equation, reduced degrees and separate to joint rationality. |
| [Finding](#finding) | [C552 intrinsic field](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Fraction field equals the complex rank closure of the abelian subgroup. |
| [Finding](#finding) | [C548](../../claims/Yin_C_A0548_v1.md#passing-between-periods) | Comparison of reduced pairs on successive dyadic periods. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Countable copies, finite rank gap and actual ring conclusions in (5). |
| [Finding](#finding) | [C716](../../claims/Yin_C_A0716_v1.md#an-isometric-column-on-the-cosets) | Unconditional finite-index comparison. |
| [Finding](#finding) | [C716 tree](../../claims/Yin_C_A0716_v1.md#edge-rings-and-the-resulting-ranks) | Finite subgroup fixed point argument. |
| [Finding](#finding) | [C734](../../claims/Yin_C_A0734_v1.md#statement) | Part 1 for directed unions in the torsion-free class. |
| [Finding](#finding) | [C709](../../claims/Yin_C_A0709_v1.md#statement) | Part 2 at fixed expression and rank error strictly below one half. |
| [Finding](#finding) | [L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Skew field criterion in the positive Atiyah case. |
| [Finding](#finding) | [C694](../../claims/Yin_C_A0694_v1.md#consequences-for-complete-deletion) | Individual determinant class and finite vertex denominator give equality of actual closures. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Both directions of the unrestricted test on arbitrary affiliated inputs at a finite marking. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#statement) | Exact nullity supplement and the unconditional torsion-free reduction. |
| [Finding](#finding) | [Tao](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) | Corollary 1.4.47 for the two lower limits. |
| [Finding](#finding) | [Tao on products](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 and Corollary 1.7.17 for integration and null slices. |
| [Finding](#finding) | [LL18](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) | Theorem 2.3(3) with complex coefficients and comparison of conventions. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Complex coefficients, torsion-free class, failure hypothesis and complementary case. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Same affiliated input and existential witnesses on the indicated graph groups. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Universal individual finiteness on the torsion-free class and the omitted-zero convention. |
