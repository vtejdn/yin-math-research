---
author: Yin
---

# Independent review of rational scalars from translates of one positive operator

## Finding

At 2026-12-29T15:50 UTC I independently reviewed the whole statement and argument in [C2368 v1, initial decision](../../claims/Yin_C_A2368_v1.md#decision-initial) for Yin.
I worked in a separate context and took no part in developing the proof.
I received the fixed proposal and checked its cited mathematical inputs at their points of use, without prior findings on the proposal, development dialogue or author defenses.
The proof establishes both conditional constructions, the unconditional example with torsion, the stated costs and regularity, and the two sufficient tests including (3).

### The input and the first return

The assertions use complex matrices, and the universal deletion equivalence in C2090 permits a change of group.
The half projections from C1093 and C491 belong to the respective rational closures required in the two rows.
The effective case of C2312 applies in the first row since the universal group is finitely presented, the free group acts by computable motions and the input pairs are computable.
For the factorials the bound \(m_j\log_2 m_j\) on \(\log_2 q_j\) allows exponent \(1+2\epsilon\) strictly below the threshold.
In the unrestricted case no computation of the sequence is needed.
For the order-two input the [site copies](../../claims/Yin_C_A2312_v1.md#removing-both-cuts) survive the [final embedding](../../claims/Yin_C_A2312_v1.md#groups-and-effective-choices), so the output really has torsion.

With \(C=1\) in the return calculation of C2309 v2, the event of no subsequent stop has trace zero.
Truncation on the events with a stop gives dense range of \(1-Sa(1-b_0)\), and finiteness gives zero kernel.
This justifies the actual inverse even in the division closure.
On \(b_0E_j\) the forward shift has length \(j+1\), and the previous stop identifies this length uniquely on the image.
The adjoint return therefore leaves the label \(d^{j+1}\) before the final factor \(d^{-1}\).
The flip fixes \(E_j\) and \(d\), so the two initial values of \(b_0\) give the full diagonal unitary.

### Positivity, density and group operations

Writing \(a_lc_l-c_la_l=c_la_l((c_la_l)^{-1}a_lc_l-1)\) removes a unitary on the left.
The two remaining group words freely generate in disjoint free factors.
The edge estimate gives adjacency norm at most \(2\sqrt3\), including at the root.
Applying the lower bound first to the vectors \((w_m-1)\xi\) and then to \(\xi\) gives \(A_0\ge(4-2\sqrt3)^2 I>I/4\).
Since \(\|X\|\le1\) and \(u_jF\) misses the identity, \(T\) has norm less than eight and trace zero.
The centered numerator in (5) has norm less than \(8+24=32\).

The three independent circle coordinates give densities with inverse square root endpoint singularities.
For two such densities \(f,g\), applying Hölder with three equal exponents to \(f^{1/2},g^{1/2},(fg)^{1/2}\) in the convolution integral bounds \((f*g)^3\) by \(\|f\|_{3/2}^{3/2}\|g\|_{3/2}^{3/2}(f^{3/2}*g^{3/2})\).
This bound is integrable, and the last pairing uses the dual exponents \(3,3/2\).
Translation continuity therefore gives a continuous density even at the endpoints.
Each interior value of the triple sum admits an open set of choices of the first two coordinates leaving the third in its interior.
The translates by the extreme points of the support of \(T\) already have overlapping interiors, since those points differ by less than sixteen.
Strict positivity on a neighborhood of a support point then gives strict positivity after averaging, including when \(T\) is constant.

In the free product defining \(J\), the intervening syllable between consecutive \(x\) blocks has the form \(d^{k-i}v\) with \(v\in F\).
It can disappear only for \(k=i\) and \(v=1\), which verifies freeness of the indicated list.
Thus each change at zero is invertible by the change with the inverse letter.
The [HNN normal form used in C2309](../../claims/Yin_C_A2309_v2.md#operations-and-groups) applies successively to the same embedded subgroup.
Cyclic reduction excludes new torsion, and the relators on its enumerated generators suffice for C413 in the effective row.
Conjugating a change by \(d^j\) fixes \(P,F\) and every \(u_k\) except \(u_j\).
The ensuing subgroup embeddings preserve trace, affiliated operations and the word length upper bounds in a fixed marking.

### Integer separation and cost

Right multiplication by \(g^{-1}\) gives \(S_gS_h=S_{gh}\).
Hence \(R_{gh}-R_g-S_gR_h\) cancels the entire adjoint term, leaving \((L_g-S_g)(L_h-1)Z\).
The subgroup represented by sums vanishing at \(1\) is stable under both translations.
Moving \(c\) and then \(a\) to the right of \(W\) gives \(Wa^{-1}c^{-1}\), which is also the result of moving \(ca\) in one step.
This accounts for the order of the two products in \(D_{lm}\).
The left factors \(D_{lm}^*u_j^{-1}\) now give \(A_0A_0^{-1}\) after summation.

Only a fixed number of differences and translates is used up to \(r_jE_j\).
The \(2^{j+1}\) choices of flips give all patterns once, including the two patterns for \(j=0\).
In increasing order the total length of the shift powers is at most \(2(j+1)\) per conjugating word.
Every denominator divides a factorial in the list, and \(m_j\ge2^j\) gives \(\log q_j/2^j\to\infty\).
Thus the inclusion and the contradiction to (2) both follow.

### The two obstructions

The class of \(1\) survives modulo \(pB_Y\) exactly when \(p^{-1}1\) is absent from \(B_Y\), and in that case a linear functional can take value one on this class.
C2333 applies with the maximum of the finitely many lengths and the additive group generated by \(1\) and the weights, since left translation conjugates directions and right translation changes only the endpoint.
The rational subgroup has a common denominator, excluding all but finitely many reciprocal primes.

For the copied graph systems let \(Q\) be the kernel projection before appending the last row, and let \(P\) select the common input.
On affiliated columns \(PQ\) has full image, and the kernel of \(P\) on \(Q\) is exactly \(\ker A\) since the last row there is \(q^{-1}P\).
Hence \(\mathrm t(Q)=\nu(A)+1\) and \(\|AQ\|\le q^{-1}\).
The comparison in C1093 retains at least one unit of trace after subtracting the zero singular space.
Each copy has fixed coefficient cost, and the last row costs at most \(m\).
The trace norm bound therefore gives (3) even if the negative logarithmic integral is infinite.
For actual inverses the input and output interchange leaves a square auxiliary block with zero kernel by uniqueness of the old input and then of the old variables.
The last row forces the common input to vanish, giving the asserted square injective matrix.

### Sources and limits

The cited project inputs cover the substantive uses above, including the [normal-form source](../../claims/Yin_C_A0377_v3.md#normal-form-source) and the [universal embedding source](../../claims/Yin_C_A0413_v1.md#source-scope) at their recorded scopes.
I checked the elementary convolution and tree estimates directly.
I found no missing substantive source input.
I did not re-audit the proofs of the accepted inputs or their original sources.
Whether either test holds universally remains open here, and the review does not decide either assertion or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2368_v1.md#statement) | Both rows, the torsion case, permitted sequences, density, signed costs, the two tests and (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2368_v1.md#argument) | Whole argument from the half projection through the factorial contradiction, including all seven input interfaces. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Universal half projection, subgroup inclusions, affiliated graphs and comparison after removing the kernel. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Half projection in the rational division closure under failure of A0001. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence for universal complete deletion. |
| [Finding](#finding) | [C2312](../../claims/Yin_C_A2312_v1.md#decision-reviewed-full-partition) | Full bit partition, motions, rational sequences, effective scope and site embeddings. |
| [Finding](#finding) | [C2309 v2](../../claims/Yin_C_A2309_v2.md#decision-reviewed-return-corners) | First returns with independent labels and the HNN normal form convention. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality for recursively presented torsion-free extensions. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Integral coefficient descent to scalar multiples of the identity. |
