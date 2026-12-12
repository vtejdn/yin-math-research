---
author: Yin
---

# Independent review of Hankel operators in free group crossed products

## Hankel crossings

At 2026-12-12T23:30 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-12T23:26](../../claims/Yin_C_A0406_v1.md#decision-hankel-crossings).
I was the separate reviewing agent and took no part in developing or repairing the proof.
I received the candidate, the review scope and the human research objective, without drafts, development dialogue or author defenses.
I reconstructed the argument and reported my initial findings before consulting prior project reviews.
I then compared the unchanged inputs with the independent findings cited below and checked the sources at the indicated scope.

The [whole argument](../../claims/Yin_C_A0406_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0406_v1.md#statement), including the converse for each countable group with infinite nonidentity conjugacy classes and the equivalence after quantification over lamp groups.
I found no unresolved mathematical dependency or source discrepancy in this use.
The equivalence leaves the universal assertion in [A0001](../../tasks/Yin_T_A0001_v1.md#contract) undecided.
The test for the smaller group closures retains its coefficient hypotheses.

### Central projections and finite matrices

In the right coordinates, a bounded intertwiner on one copy acts on \(M\) by multiplication by the image \(a\) of the identity vector.
Testing on \(\mathbf 1_{(r,\infty)}(|a|)\) for \(r\) above the operator norm shows that this projection vanishes.
Thus each entry belongs to \(M\), and the algebra on a countable sum has center given by constant diagonal copies of \(Z(M)\).
All support comparisons here take place in that algebra, with extra summands as necessary.
In particular \(e\) in (2) need not be central in the crossed product.

Polar decomposition identifies the initial and final modules after every central cut.
Consequently finite \(M\)-rank passes to adjoints, bounded module compositions and finite sums, using the addition map from the direct sum for a sum of ranges.
For the embedding test let \(q\) be the projection onto \(h\) extra copies.
The strong limit along a chain of orthogonal extensions is a partial isometry since the increments have orthogonal initial and final spaces.
For a maximal match the remaining projections \(p',q'\) have disjoint central supports, since a nonzero operator between their corners supplies another polar partial isometry.
Taking \(e\) to be the central support of \(p'\) gives
\[
   \operatorname{tr}(ep)=\operatorname{tr}(eq)+\operatorname{tr}(p')
                        \le h\tau(e)=\operatorname{tr}(eq).
\]
The right side is finite, so faithfulness forces \(p'=0\).
This also explains the need for all central cuts.
For instance a module with multiplicity \(n\) on central atoms of weights \(2^{-n}\), \(n\ge1\), has finite scalar dimension and fails every uniform bound.

For fixed input columns the initial supports increase as rows are added, since the kernels decrease to the full kernel.
After taking that limit the final supports increase as columns are added, with supremum the full range projection.
Normality and equality of the two support traces on each cut prove sufficiency of (2).
Compression proves necessity.
The finite alphabet permits a common bound for the letters and a finite embedding for the closed sum of their ranges.
The bound for one letter need not be the size used for this sum.

### Graphs and the necessary bounds

Each coefficient from \(M\) preserves the word summands, and left translation by one letter changes a terminal letter only on the identity or the inverse letter.
The product rule therefore covers \(A\).
With \(k=\pi_{\ker Y}\), the two maps \((1-k)P_s k\) and \(Y(1-k)P_s k\) have exactly the same kernel.
The second equals \(-(P_sY-YP_s)k\).
This transfers the bound through the initial projection even for nonclosed range.
Taking the adjoint controls the opposite block, and applying the calculation to \(Y^*\) controls the final projection of \(Y\).

I checked the change from the [scalar commutator proof](Yin_R_A0336_v3.md#whole-proof-finding) and the [finite systems argument](Yin_R_A0172_v2.md#whole-finding) to the present right modules.
In \(U\)-columns the equation \(y=b^*v\) places \(y\) in the initial support module of \(b\), since that module is the image of \(b^*\).
The other equation \(b^*(by-x)=0\) forces \(by\) to be the final support applied to \(x\).
These two equations determine \(y=b^{[-1]}x\) uniquely regardless of the choice of auxiliary column.
Composition, addition and the simultaneous adjoint construction thus encode every entry in finitely many equations over \(A\).
If \(k\) is the kernel projection of the system, the visible coordinates of \(kU^l\) are the affiliated graph.
The isometry \(\binom{I}{T}(I+T^*T)^{-1/2}\) has that same affiliated image since the right factor is a unit.
Its Hilbert space range is the graph of the closed operator, since the range of the right factor on Hilbert space is \(\operatorname{Dom}T\).
Taking left supports therefore gives \(Q_T\) as the closed range projection of the visible rows of \(k\).
The preceding commutator calculation applies twice.
For bounded \(T\), the inverse of \((Q_T)_{11}\) is bounded and the inverse rule gives test 3 for \((Q_T)_{21}(Q_T)_{11}^{-1}=T\).
The compression to (1) then gives test 2.

### Semilinear deletion and realization

For reduced \(gw\), right multiplication sends \(u_{gw}\xi\) to \(u_g\alpha_w(\xi)\) when the multiplier is \(u_{w^{-1}}\).
Thus the entry in (5) is left multiplication by
\(\alpha_w\alpha_{gw}^{-1}(c_{gw})=\alpha_g^{-1}(c_{gw})\).
The input twist cancels the automorphism on the vector.
If \(s\) begins \(w\), an incomplete cancellation leaves \(s^{-1}\) as the terminal letter and a complete one leaves a prefix without this ending.
This proves (6) on each whole input summand, extending the [scalar cancellation calculation](Yin_R_A0346_v1.md#one-tree-defect).
All columns of (1) on its input cone occur in this way.

Successive deletions give \(D_sD_w=D_{sw}\) for reduced \(sw\) and zero otherwise.
Since \(\alpha_{sw}=\alpha_s\alpha_w\), this gives exactly \(D_sV_w=V_{sw}\alpha_s\) in the reduced case.
The closed span \(\mathcal K\) is invariant.
Inserting \(W^*W=\pi_{\mathcal K}\) between successive deletions on this space changes nothing.
Hence (8) gives \(A_s\alpha_s(WV_w)=WV_{sw}\) on reduced concatenations and zero on the others.
The same calculation on \(W^*\) gives \(A_s\alpha_s(A_{s^{-1}})=0\) since \(D_sD_{s^{-1}}=0\).
Taking \(w=s^{-1}\) gives the second zero product.
Induction now yields \(B_w=WV_w\) and \(CB_w=J_1^*V_w=c_w\).
Every product with any adjacent cancellation vanishes before group reduction.
This construction works for any isometric embedding of \(\mathcal K\), including one of least size.
If \(\mathcal K=0\) only the constant coefficient survives, also covering the empty basis.

For \(\eta\in L^2(M)^h\), summing the squared norms of \(WD_sW^*\eta\) costs at most \(\|\eta\|^2\) by the orthogonal initial cones.
Iterating on the \(h\) unit columns, fixed by all twists, sums the squared \(L^2\)-norms of the coefficients at length \(n\).
The surviving words are distinct, giving \(\|Z^n\|_2^2\le h\).
Consequently the mean of the first \(r\) powers has squared norm at most \(h/r\).
If \(p=\pi_{\ker(I-Z)}\), then \(Z^np=p\) for every \(n\).
Right multiplication by \(p\) contracts the \(L^2\)-norm, so \(\|p\|_2^2\le h/r\) for every \(r\).
Thus \(p=0\) and finiteness gives the affiliated inverse.

Each term \(\operatorname{tr}(H_s^*H_s)\) is at most \(\|T\|^2\) times the trace of the initial support.
In the sum of the nonnegative column contributions, each \(c_g\) occurs with unchanged squared \(L^2\)-norm once for every nonempty suffix of \(g\).
This proves (9), which by isometry is \(\sum_{n\ge0}\|Z^nB\|_2^2\).
The different lengths are orthogonal, so the series converges in trace \(L^2\).
Multiplication by the bounded \(I-Z\) telescopes with remainder tending to zero there.
The resulting equation identifies the sum in the affiliated algebra and proves (3)–(4) without a bounded inverse assumption.

For any square affiliated unit \(L\) over an adjoint-closed division closure, its first \(j\) columns \(L_j\) have zero kernel on affiliated columns.
If \(L_j^*L_j v=0\), positive definiteness gives \(L_jv=0\), so every leading Gram block is an affiliated unit.
Eliminating the preceding block makes each next scalar Schur pivot a unit, whose inverse stays in the closure.
Reversing the elimination gives \(L^{-1}=(L^*L)^{-1}L^*\) over the closure.
This checks the two Gram arguments at their actual generality.
Thus the realization gives bounded membership in \(\mathscr D\subseteq\mathscr R\).
For arbitrary affiliated \(T\), the same bounded result on \(Q_T\) and the affiliated inverse of \((Q_T)_{11}=(I+T^*T)^{-1}\) recover \(T\) entrywise.
Together with graph necessity this proves both the graph test and equality of the closures.

### Descent

Invariance of \(E\) puts all finite blocks of (5) over \(E\).
Positive definiteness is inherited from \(L^0(M)\), so matrix regularity and uniqueness of relative inverses give the actual support projections over \(E\), also for a rectangle by adjoining zero blocks.
For fixed columns every strict increase of a finite-row initial support costs at least \(\delta\) in trace, while the column count bounds that trace.
Thus a finite row set attains the full initial support.
For two nested column lists take the union of sufficient row sets.
On these same rows the two final projections are ordered over \(E\) and their traces equal the respective full image dimensions.
Strict growth of the full images forces positive trace difference by faithfulness, hence a difference at least \(\delta\).
The finite bound for \(\mathcal K\) now gives a finite list with dense image by countable exhaustion.

For this \(Y\), its polar partial isometry \(W^*\) has initial projection \(p\) and final projection \(\pi_{\mathcal K}\).
The matrix \(D=|Y|+I-p\) commutes with \(p\) and is an affiliated unit.
Writing \(L=(JW^*)D\) gives \(LD^{-1}WV_w=JV_w\).
All factors in this last calculation are finite matrices after the bounded compositions \(JW^*\) and \(WV_w\) have been taken.
Since \(pD^{-1}WV_w=D^{-1}WV_w\) and \(L^{[-1]}L=p\), (10) follows.
The right side lies over \(E\), with no requirement that \(D\) or \(W\) have entries there.

In a column block indexed by \(w\) the identity \(A_s\alpha_s(D)=WD_sY\alpha_s^{-1}\) gives \(WV_{sw}\) or zero.
Thus (10) handles both the transformed transitions and the inputs, and \(CD=J_1^*Y\) handles the output.
The twist on \(D\) comes from \(u_sD=\alpha_s(D)u_s\).
Conjugation preserves both zero products and the actual inverse of the pencil, to which the affiliated Gram calculation applies.
The argument makes no \(L^2\) estimate after conjugation by \(D^{-1}\).

### Group assertions and the converse

The [coordinate dimension formula](Yin_R_A0341_v4.md#regular-graph-filtrations) at the identity projection expresses each projection trace over \(R_H\) as a group-ring nullity minus that of the auxiliary restriction.
It gives the required gap in every size without countability.
Group automorphisms preserve both closures, and [right coset replication](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) preserves supports and actual inverses.
Thus the descended generators lie in \(R_G\), and in \(D_G\) when \(D_H=R_H\).
In the other direction \(R_G\subseteq\mathscr R\) gives the tests.
For affiliated inputs the coefficient assumption is on the bounded graph projection, and recovery uses the same inverse of its first diagonal block.

In the cyclic case \(z^{i+j}f_{i+j}z^{-i}=z^j\alpha_i(f_{i+j})\), agreeing with the [ordered block](Yin_R_A0345_v1.md#cyclic-tests) after omitting the zero input.
Moving height zero changes only one row and one column.
For the trivial action with orthogonal initial and final supports the shift by \(i\) gives exactly \(|i|\) mutually orthogonal copies across the appropriate cut.
Adding the two directional estimates gives the [first moment test](Yin_R_A0344_v1.md#tree-tests) with at most twice the common bound.

For the converse, constant Fourier coefficients on infinite conjugacy classes must vanish by square summability, so \(M\) is a factor.
If nonzero scalar projections in \(E=R_H\) had a uniform trace lower bound, successive orthogonal splitting of principal ideals would terminate.
Every nonzero proper subideal contains a nonzero principal subideal and therefore supplies such a split.
The endomorphism ring of the resulting finite direct sum of simple right ideals is a product of matrix rings over division rings.
The central idempotents are projections since for a central idempotent \(a\), \(a(1-a^*)\) has zero adjoint square and hence vanishes.
They commute with the group and are scalar, leaving just one block \(M_b(L)\).
Over the division ring each amplified idempotent is similar to a diagonal idempotent by separating image and kernel.
Permutation and additivity give each elementary diagonal idempotent rank \(1/b\), also in amplifications with the unnormalized trace.
Affiliated rank invariance then forces a common denominator for all group-ring kernel projections.
Its failure therefore supplies arbitrarily small nonzero scalar projections.

For a nonzero complement \(e\) and such a projection \(p\), the factor property implies \(eMp\ne0\).
Weak density gives \(egp\ne0\) for some group element, whose final support in \(E\) is below \(e\) and has trace at most \(\tau(p)\).
Induction is possible since the selected traces have sum less than \(1/6\).
In (11) orthogonality on both sides gives strong convergence to a partial isometry and the weighted sum is at most
\(\frac18\sum_{i\ge1}i4^{1-i}=2/9\).
Thus \(h=1\) works, and every trace \(t_i\) exceeds the sum of its successors.
Distinct subsets give distinct initial projection traces.

The [fixed-group countability argument](Yin_R_A0201_v2.md#all-real-nullities) applies to \(H\times\mathbb Z\) with complex coefficients.
For each fixed size and finite support, rank sublevels are Zariski closed by the [interpolation result](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) applied before taking adjoints.
Noetherianity excludes a strictly decreasing sequence of realized ranks, so disjoint intervals to the next rank count all but a possible maximum.
There are countably many supports and sizes, and the additive group generated by these nullities remains countable.
The coordinate formula therefore excludes regular-closure membership of \(T_I^*T_I\), hence of \(T_I\), for all but countably many \(I\) in this one group.
This proves the reverse implication even for the restricted scalar test.

For nontrivial \(J\), the finite nonempty support of a base element has infinitely many translates.
Conjugating an element of nonzero shift \(k\) by a lamp at \(n\) changes sites \(n,n+k\), which can be chosen in infinitely many disjoint pairs off the original support.
Thus \(J\wr\mathbb Z\) satisfies the conjugacy hypothesis and is countable.
Integrality on the finite powers gives it on the restricted base by finite support and then on the wreath product by the [cyclic extension argument](Yin_R_A0201_v4.md#fixed-nilpotent-kernel).
Conversely failure on a power gives a projection of trace \(0<t<1\) in its regular closure by the [fixed-group criterion](Yin_R_A0344_v1.md#tree-tests), since otherwise the regular closure is a division ring and elimination forces integral ranks.
Products over disjoint blocks of sites give projections of traces \(t^n\) in the same \(R_H\), excluding every common denominator.
For trivial \(J\), Laurent matrix rank is constant off the finite zero set of a nonzero maximal minor, with the zero matrix immediate.
This gives integrality on \(\mathbb Z\) directly.
Finally all finite powers stay torsion-free and the first power recovers each finitely generated group.
Restriction to the subgroup generated by a matrix support preserves nullity, giving the full quantifiers of A0001.

### Source coverage and limits

I checked the original Anantharaman–Popa draft, printed p. 38, including Lemma 2.4.7 and the maximal matching proof of Theorem 2.4.8 for an arbitrary von Neumann algebra.
I also checked Imina and Saito, printed pp. 75–77, where the left Hankel operator takes nonnegative inputs to negative outputs.
Only that convention is used.
The inspected Duchamp–Reutenauer and Berstel–Reutenauer units concern scalar coefficients and finite alphabets.
They motivate residual spaces and supply no analytic inverse or descent theorem here.

I used the recorded source inspections for affiliated operations, support and rank calculus, regularity, the tensor criterion and the locally indicable extension theorem at the scopes below.
In the last application the kernel is the torsion-free restricted base and the quotient is infinite cyclic.
I did not re-audit the underlying external proofs.
For the [graph comparison](Yin_R_A0340_v1.md#whole-finding), take one vertex and a loop per free generator with both incidence groups equal to \(H\).
Full affiliated coefficients contain every expected support, and bounded fractions generate those coefficients by actual inversion.
This recovers the larger closures in the group case.
For the unrestricted equation I checked the [independent verification](Yin_R_A0172_v2.md#whole-finding) beyond the original self-review.
The regular closure is the tensor equalizer by the epic and dominion assertions.
Clearing outer denominators for both tensor legs and the same input turns the generator balancing differences into finite-rank commutators, and cancellation of those units reverses the passage.
This identifies the regular closure on a finite marking and leaves [complete deletion](../../tasks/Yin_T_A0003_v3.md#contract) open in general.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Hankel crossings](#hankel-crossings) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Hankel crossings](#hankel-crossings) | [Statement](../../claims/Yin_C_A0406_v1.md#statement) | Both bounded tests, central inequalities, affiliated graphs, equality of closures, both realizations and all three group assertions. |
| [Hankel crossings](#hankel-crossings) | [Argument](../../claims/Yin_C_A0406_v1.md#argument) | Whole proof (1)–(11), domains, semilinear identities, summability, descent, converse, quantifiers and comparisons. |
| [Hankel crossings](#hankel-crossings) | [Comparison](../../literature/pdf/AP18.pdf#page=44) | Lemma 2.4.7 and Theorem 2.4.8 in the amplified algebra. |
| [Hankel crossings](#hankel-crossings) | [Finite systems](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations and coordinate images on affiliated columns. |
| [Hankel crossings](#hankel-crossings) | [Projection commutators](../../claims/Yin_C_A0394_v3.md#regular-closure-and-finite-systems) | Kernel and final projection calculation lifted to module rank. |
| [Hankel crossings](#hankel-crossings) | [Word deletion](../../claims/Yin_C_A0404_v1.md#columns-of-the-bounded-defect) | Complete suffix cancellation with twists checked here. |
| [Hankel crossings](#hankel-crossings) | [Affiliated matrices](../literature/MSY23/Yin_U004.md#msy23-u004) | Closed products, polar supports, injectivity, similarity and unnormalized rank. |
| [Hankel crossings](#hankel-crossings) | [Relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, matrix regularity, support projections and closure generation. |
| [Hankel crossings](#hankel-crossings) | [Gram elimination](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Bounded unit pencil and scalar Schur pivots. |
| [Hankel crossings](#hankel-crossings) | [Affiliated pivots](../../claims/Yin_C_A0132_v1.md#argument) | Inversion over adjoint-closed division closures with unbounded coefficients. |
| [Hankel crossings](#hankel-crossings) | [Rank groups](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Formula (8) at the identity and finite splitting with the scalar gap examined here. |
| [Hankel crossings](#hankel-crossings) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace, supports and both inverse operations. |
| [Hankel crossings](#hankel-crossings) | [Countability](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Complex matrix nullities on one fixed countable group. |
| [Hankel crossings](#hankel-crossings) | [Wreath product](../../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) | Integral ranks from all finite direct powers of one lamp group. |
| [Hankel crossings](#hankel-crossings) | [Cyclic extension](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 with torsion-free base and locally indicable quotient. |
| [Hankel crossings](#hankel-crossings) | [Fixed-group test](../../claims/Yin_C_A0402_v1.md#decision-reviewed-tree-tests) | Scalar projection at a failing power and the orthogonal first moment comparison. |
| [Hankel crossings](#hankel-crossings) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular-closure detection with common witnesses on a finite marking. |
| [Hankel crossings](#hankel-crossings) | [Equalizer](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Propositions 4.2 and 6.1 for the regular closure. |
| [Hankel crossings](#hankel-crossings) | [Bounded fractions](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Actual scalar inverse generation and simultaneous clearing on the outer legs. |
| [Hankel crossings](#hankel-crossings) | [Cyclic blocks](../../claims/Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable) | Ordered right coordinates and boundary at zero. |
| [Hankel crossings](#hankel-crossings) | [Half-axis convention](../../literature/pdf/IS94.pdf#page=3) | Definition on pp. 75–77 only. |
| [Hankel crossings](#hankel-crossings) | [Finite residuals](../literature/BR10/Yin_U001.md#exact-input) | Scalar stable spaces and formal realizations as motivation. |
| [Hankel crossings](#hankel-crossings) | [Tree residuals](../literature/DR97/Yin_U002.md#dr97-u002) | Scalar free group column argument as motivation. |
| [Hankel crossings](#hankel-crossings) | [Graph localization](../../claims/Yin_C_A0398_v1.md#applications) | Comparison for full affiliated coefficients at the vertex and loops. |
