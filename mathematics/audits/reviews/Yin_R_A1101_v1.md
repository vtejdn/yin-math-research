---
author: Yin
---
# Independent review of the finite coefficient calculation for order measures

## Finding

At 2026-12-21T20:05 UTC I found that the [argument of C1150 v1](../../claims/Yin_C_A1150_v1.md#argument) establishes its entire [statement](../../claims/Yin_C_A1150_v1.md#statement), including all five equivalent conditions.
I inspected the working file with Git content hash 51671435313023efdea97f2ae68282be757a55aa for Yin as a separate reviewing agent with no role in proof development or repair.
I received the fixed proposal, scope, applicable rules and access to the mathematical inputs without proposer discussion or defense.
I formed my findings from the mathematics before consulting the proposed assessment and the reviews of the inputs.
This review makes no Task completion judgment.

### The two filtrations

The infinite-order ideal is prime and omits the constants other than zero, so \(1\le H_\ell\le H_{\ell+d}\).
At each value the cumulative coordinate rows span the annihilator of the next filtration space.
On the output this identity persists after pullback by multiplication, even when some pulled-back rows vanish.
The common change of input coordinates on the right and the cumulative row spans thus preserve the ranks before and after each group of tied rows of one kind.
On the preceding kernel, the kernel of the next block is exactly the kernel of the enlarged stack.
The split dimension difference gives its increment.
Moving an output earlier past an input enlarges the available kernel, and resolving a tie this way takes the value on the right.
The identity rows give total increment \(nH_\ell\).

Multiplication of a discarded relation preserves the monomial order, giving the lower set used in (1).
For a tuple \(u\) of sum \(j\) the sum of incoming probabilities from its possible parents is \(\sum_i(u_i+1)/(j+1)=(j+k+1)/(j+1)\), independent of \(u\).
Decreasing the slack coordinate preserves membership as well.
The retained fractions therefore decrease weakly, giving the binomial ratio.
The product estimate on its reciprocal and the total increment bound give (2), including zero error for \(d=0\).

### Moving the graph

In C1148 the refined residue field is \(\mathbb C\), so distinct refined values give a basis by successive cancellation.
The refinement keeps all strict comparisons of original values.
The discrete approximations impose the ratios of the ordered representatives even at ties, and the two logarithmic errors leave a separation factor at most \(e^{-L/(2N_j)}\) with \(L/N_j\ge j\).
This verifies the extra ratio limit in (6) along the sequence realizing all the scalar tests.
The subexponential growth condition holds there.

For fixed affiliated coefficients the hypotheses of C1146 hold at every positive multiple of the scale.
The [graph isometry](../../claims/Yin_C_A0837_v1.md#graph-coordinates) gives trace \(n\) and output trace integrand \(y^2/(1+y^2)\).
For \(0<\epsilon<t\) the two errors outside the interval of width \(2\epsilon\) about \(t\) are at most \(e^{-2\epsilon L_s}\), also for singular values above one or equal to zero.
Taking continuity endpoints and then shrinking to a nonatom justifies the two compression limits.

Splitting supplies a fixed lift of each projection through the block restricted to the preceding kernel.
After division by the leading scalar, later terms of the same kind vanish by the ratio limit, and later terms of the other kind have strictly positive relative logarithmic order.
The errors from the quotient still have infinite order after the finite shift and division.
Thus each column converges in measure to the claimed coordinate column.
Left multiplication by a varying contraction preserves convergence to zero by the defining projection neighborhoods in FK86.
The finite join factors on the right through the individual columns by a fixed affiliated matrix, so continuity gives (7).
For these contractive errors the squared \(L^2\) norm is bounded by the column count times the squared cutoff plus the singular mass above it.
This proves the required trace convergence.

The joins dominate the mean ranks on their respective sides.
The mean input rank is \(n-D_\ell/H_\ell\), so the input compression gives the upper bound in (1).
The output mean gives its lower bound.
Continuity from above extends both inequalities to ties, atoms and zero, and increasing finite thresholds recover exactly the finite mass.
Integration gives the positive-part assertion since a single endpoint has zero length.
The lattice in C1145 puts the mass on the grid of step \(1/h\), so an upper error strictly below that step gives (4).

### The gap and the degree

In (9) faithfulness turns equality of nested kernel dimensions into equality of the kernels.
This propagates by taking preimages.
A strict drop yields the indicated independent copies since \(a^b\) is injective on the chosen summand.
Their sum splits already over the regular ring, so its shift extends to an endomorphism of one right coordinate.
The operations in C417 preserve the rank identity on passage to the closure.

On the central support of a putative nonzero \(J\) in (10), the ranks of \(b\) copies are bounded strictly below one on every cut.
C1139 gives the embedding and faithfulness leaves a nonzero complement.
Overlapping central supports then give a common nonzero summand, whose copies and the extra summand contradict the shift bound.
Applying the gap to the unmatched pieces on the two comparison cuts proves the asserted equivalence test.

A central projection of \(E\) reduces every represented coefficient and its adjoint.
Consequently the finite-scale laws split with the trace weights, and weak convergence gives the same split in the limit.
A global nonatom remains a nonatom on every nonzero cut.
On each cut (8) bounds the sum of the two join ranks by \(n\), and its deficit by \(D_\ell(1/H_\ell-1/H_{\ell+d})\) using the cut rank in \(D_\ell\).
Comparison gives a complement in \(n\) coordinates, and the strict gap forces its vanishing.
Both upper bounds in (8) must then be equalities.
The ordering is constant off the differences, justifying the right limits in (3).

Agreement through degree \(\ell+d\) identifies the quotient spaces, multiplication and both flags, hence the same bounding interval on every cut even with different refinements.
The gap gives equal output ranks at positive common continuity points outside the differences.
These points are dense and the total masses agree, so the measures coincide even at infinity.
At \(\ell=(knb-1)d\) the quantity in the strict test is at most \(knbd/(knbd+1)\).
The constant gives difference zero, and independence bounds the number of distinct finite values by the displayed binomial coefficient.
For the Jordan example the unit minor has size \(nb-1\), allowing the empty minor, and the determinant has order \(nbd\).
The last pivot therefore has this order with trace weight \(1/b\).

### The three converse tests

Projection off the earlier summands preserves the isomorphism class of each new independent summand.
The discarded half embeds in the retained half, so doubling the remainder accommodates the entire original corner.
If the remainder had index bound \(b'\), a chain of length \(2b'+1\) in its double would give equivalent pieces of cut rank at most \(2/(2b'+1)<1/b'\), contradicting (10) in the remainder.
Thus successive sizes can be chosen after the preceding traces are known.
The diagonal projections are orthogonal, and the ranks of all tails are bounded by the sums of their corner traces, regardless of the norms of the off-diagonal matrix units.

On a shift of size \(h_j\) the rank of the \(m\)-th power in its corner is \((h_j-m)_+\epsilon_j\).
The successive tails in C1145 (6) therefore give mass \(\epsilon_j\) at \(h_j\).
An unbounded sequence of sizes rules out condition 3.

For \(X\) the unit pivots substitute \(u_v=z^v u_0\) in the first equation.
The remaining scalar has order \(s_{j+1}\) at the infinite series.
The changes are integral and invertible on each finite part.
C1136 (4) applies at height \(t\) with valuation divided by \(t\) in the regular realization of C1145, giving each diagonal projection its trace weight.
The tail trace bounds the change of rank at each height, so the finite calculations determine the whole limiting measure.
All the mass occurs at finite orders, yet each corner adds at least one to the first moment.
This violates condition 4 at a full-rank parameter.

For any fixed total degree \(l\), eventually \(s_{j+1}>l s_j\).
A polynomial relation would therefore vanish at infinitely many distinct truncations over \(\mathbb C(T)\), which is impossible for a nonzero polynomial.
The finite-dimensional space of tests through degree \(l\) has only finitely many distinct finite orders.
Truncation with the first omitted exponent above all of them preserves every such test while killing the pivot on the last retained corner.
Its positive mass at infinity violates condition 5 for this single expression at every proposed degree.
Conversely (5) gives finite support and finite determination under the index bound, and full rank excludes the only possible infinite order.
The counterexamples use rank closure and make no assertion about integral group-ring determinants.

### Sources and limits

I checked the relevant arguments against [R1096](Yin_R_A1096_v1.md#finding), [R1099](Yin_R_A1099_v1.md#finding), [R1098](Yin_R_A1098_v1.md#finding), [R1090](Yin_R_A1090_v1.md#finding) and [R1087](Yin_R_A1087_v1.md#finding).
Restoring each initial selector and omitting the later decision in memory reproduced all five recorded input hashes.
I also checked the indicated uses against [R979](Yin_R_A0979_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations), [R930](Yin_R_A0930_v1.md#finding) and [R362](Yin_R_A0362_v1.md#central-rank-tests).
C972 takes one large projected system after ordering evaluations.
C420 uses the index of the group ring's star-regular closure, which (9) identifies with the same bound after rank closure.
These are comparisons.

For the growth inequality I checked [Boij and Smith, Theorem 2.1, arXiv v1, p. 4](../../literature/pdf/BS15b--arxiv-v1.pdf#page=4), identified in the [source notes for C972](../literature/BS15b/readme.md#yin).
The graded ring with degree \(j\) part \(P_j u^j\) is a cyclic quotient of the polynomial ring in \(k+1\) variables via \(u,z_1u,\ldots,z_ku\).
Iteration of the normalized Hilbert function inequality gives precisely the product in (1).
This is attribution for an estimate proved locally.
I used the recorded inspection of Fack and Kosaki, §§1.2 and 1.4–1.5, pp. 271–272, for measure topology in finite matrix amplifications.
I found no unresolved source issue at these uses and made no new full audit of either external proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1150_v1.md#statement) | All hypotheses, (1)–(5), endpoints, support, sharpness and five equivalent conditions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1150_v1.md#argument) | Whole proof including (6)–(10), all central cuts and both constructions in disjoint corners. |
| [Finding](#finding) | [C1145](../../claims/Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Height ranks, measure, endpoints, lattice, invertible changes and power tails. |
| [Finding](#finding) | [C1148](../../claims/Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Refinement and simultaneous polynomial realization with separation of tied terms. |
| [Finding](#finding) | [C1146](../../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Weak limits at fixed coefficients and on normalized cuts. |
| [Finding](#finding) | [C1139](../../claims/Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Projection calculus and central comparison across sizes and in corners. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring) | Splitting of finitely generated column submodules and rectangular maps. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, supports, relative inverses and closure. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite-tracial affiliated operations and projection neighborhoods in measure. |
| [Finding](#finding) | [C1136](../../claims/Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Scalar times idempotent at rescaled height in the regular realization. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Comparison with the single projected system for ordered scalar evaluations. |
| [Finding](#finding) | [C420](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Scope of the nilpotence assumption for groups. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#graph-coordinates) | Graph isometry for a rectangular affiliated operator and trace of its output compression. |
| [Finding](#finding) | [BS15b](../literature/BS15b/readme.md#yin) | Theorem 2.1 on p. 4 of arXiv v1 for the growth bound, attribution only. |
