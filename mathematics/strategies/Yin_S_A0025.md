---
author: Yin
---
# Combining prime factorizations while controlling the size and coefficients of a single operator

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide how far simultaneous modular factorizations can lower the determinant at fixed size, at bounded coefficient norm and on a single integral matrix, separately for torsion-free groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Seek fixed size on torsion-free groups and bounded support in the unrestricted case via multi-prime simultaneous rank-loss compression, linear-circuit complexity, four-corner nonabelian Fourier-intertwiner tensor prices, and fixed-base dyadic Hadamard-butterfly cross-term bounds (L109); single-prime p-adic completed rational evaluation and direct-power permanence proceed in Yin_S_A0037. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0013](Yin_S_A0013.md#route) | Promoted from a substrategy of Yin_S_A0013 to an independent root route for multi-prime simultaneous compression and linear-circuit complexity, while single-prime p-adic completion and direct-power radical character tests merge into Yin_S_A0037. |
| feedback | [Yin_S_A0024](Yin_S_A0024.md#current-question) | Testing the dimensional constant in the proposed lower bound led to combining compression over different prime fields. |
| feedback | [Yin_S_A0023](Yin_S_A0023.md#current-question-and-mechanism) | A spectral mass at a rational value with a large denominator can be used if the cost of realizing it at many scales is sufficiently low. |

## Current question

Suppose a common target on \(t\) coordinates factors modulo \(p\) through \(d_p\) coordinates, for many distinct primes \(p\).
If \(q\) is their product, a diagonal pivot \(p I_{d_p}\) at each prime allows the Schur complement to divide the target by \(q\).
The positive contribution of these pivots to the logarithm is \(\sum_p d_p\log p\).
The [common involution and integral lift](../claims/Yin_C_A0478_v1.md#combining-the-congruences) specify the actual congruences, including the sign and factor \(q/p\).

## Inputs and obstruction

With torsion the [prime field construction](../claims/Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression) and the [scalar construction](../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) give polynomial loss as a function of the coefficient norm on one finitely presented group.
The scalar is invertible over the rational group ring.
The coefficient norm grows, so the construction cannot yet be used as a single divergent logarithm.
The [torsion-free factorizations](../claims/Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) and [tensor powers of a relator matrix](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) give polynomial loss per coordinate for growing dimensions.
An eigenvalue of small absolute value has normalized multiplicity tending to one.
The total coefficient norm is unbounded on this family.
The finite matrix units used in the scalar construction are unavailable by the same method.

## Next step and decision conditions

The [triangular calculation of L102](../ledger/Yin_L_A0102_v1.md#a-triangular-choice-of-the-desired-output) eliminates all but one of the target coordinates at an acceptable logarithmic cost, leaving the prime pivots.
The [interval count](../ledger/Yin_L_A0102_v1.md#a-limitation-of-triangular-submatrices) rules out a fixed-size remainder by selection of a triangular minor in the original basis.
The [link count](../ledger/Yin_L_A0102_v1.md#a-common-right-factor-for-the-marked-line-blocks) also limits a specific way of sharing inputs in the marked-line construction.
Both are exploratory restrictions on the method.

For all groups allowing torsion, [C482](../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) reduces a divergent example to the cost of a linear circuit.
For a circuit with \(s\) gates and \(k\) inputs and outputs put \(n=2k+3s\).
It suffices to make the negative part of the logarithm divided by \(n\log^2(2+n)\log\log(4+n)\) unbounded.
The [independent labels in L103](../ledger/Yin_L_A0103_v1.md#independent-degrees-in-the-support) obstruct the direct implementation in the original group.
For the [version using local averages](../ledger/Yin_L_A0103_v1.md#a-target-without-the-stable-letters), [C485](../claims/Yin_C_A0485_v1.md#decision-reviewed-necessary-cancellations) shows how many products outside the line groups must cancel for a circuit to pass this test, even when it uses an overgroup.
The [integral factors in L104](../ledger/Yin_L_A0104_v1.md#gate-costs-and-support) reduce the cost but do not reach the required range.
The [fixed projection argument](../ledger/Yin_L_A0104_v1.md#bounded-support-on-a-fixed-projection) also obstructs raising a rational denominator without increasing the support when retaining a common eigenspace.
Test circuits with genuinely varying spectral subspaces or a different way of producing a string of small singular values.

For the torsion-free construction, test integral changes of basis before eliminating any pivot.
A fixed-size counterexample to the logarithmic bound would need logarithmic coefficient cost of smaller order than the total negative logarithm.
This is a different cost test from the circuit criterion, which presently uses torsion.
If a transfer forces a fractional analytic dimension, send that obstruction back to the [shared rank question](Yin_S_A0013.md#route).

Under failure of complex strong Atiyah, [C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) also gives the circuit test on the torsion-free class.
For the same \(n\), a sufficient condition for divergence there is an unbounded ratio to \(n\log^2(2+n)(1+\log\log(4+n))^4\).
The extra logarithmic cost comes from the probability of the two cycles used to read the instructions.

With the same projection hypothesis the [two counts of C500](../claims/Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss) compress a dense integral matrix to a fixed size, at a cost in trace bounded by a power of the logarithm of its original size.
On one two-generator torsion-free group this gives polynomial loss up to logarithmic factors in the coefficient norm.
A fixed-size logarithmic lower bound on each such group would therefore imply complex strong Atiyah.
The [path estimates of C501](../claims/Yin_C_A0501_v1.md#decision-reviewed-path-ranks) restrict the use of independent free labels to reduce the norm further.
The shorter products there give only the two sums of permutation operators.
For an unconditional construction, compare triangular elimination with a common right factor having left inverses modulo all the selected primes.
The [augmentation bound of C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination) now rules out reduction to fixed size even by stable integral changes of basis on the full matrices of L102 and C480, with an arbitrary lower right block.
For the original C480 matrix reduction at two already requires retaining at least the entire target size.
This leaves open new matrices with different pivots, a new compression modulo the primes or representations other than integral equivalence.
The [cyclic inverse estimates of C510](../claims/Yin_C_A0510_v1.md#decision-reviewed-cyclic-pivots) test the alternative of generating large denominators from cyclic groups of growing order.
With a bounded number of terms and bounded Laurent widths a sparse nonintegral remainder comes only from bounded orders.
For a fixed list of primitive invertible polynomials the separate quantitative estimate also applies to a dense remainder.
These obstructions concern the prescribed coefficient identities and leave the general spectral problem open.

The [initial logarithmic integral in C524](../claims/Yin_C_A0524_v1.md#decision-reviewed-initial-logarithms) bounds even approximate concentration using only the number of terms in each row.
For the local averages in C485, retaining the indicated large eigenspace up to the stated errors requires at least a constant times \(tN^{3/2}\) expanded terms.
This estimate permits arbitrary changes of labels and leaves gate reuse open.
Test whether keeping a fixed smaller positive proportion instead can reduce the gate cost below the threshold.
The [cyclic cut in C530](../claims/Yin_C_A0530_v1.md#decision-reviewed-jet-and-shift) bounds the available proportion when the zero-degree matrix has a controlled initial logarithmic integral.
The prime erasure bound there also prevents a gain for circuits on the direct product with only \(O(\log N)\) prime coordinates per gate on average.
The open circuit question allows labels using many prime coordinates and overgroups without separate erasures.

## Modular factorizations with many rows

The [rank increase in C564](../claims/Yin_C_A0564_v1.md#decision-reviewed-modular-products) gives a square Gram matrix of fixed size if the right matrix has a fixed number of columns.
The two row counts can grow.
The link count there rules out a positive increase through bounded intermediate dimension at polynomial support costs and exponential modulus when all product graphs have no four-cycle and one side also has no eight-cycle.
For the weaker exclusion of four-cycles it gives a restriction on the surviving rows and columns even for signed coefficients.
Test a growing intermediate dimension with a fixed number of columns and enough shared product labels to keep a positive increase of rank.
In parallel, test randomized sparse \(\{0,\pm 1\}\) rectangular factorizations modulo composite \(q\) whose archimedean top singular values stay \(O(1)\) (controlling \(L_+(B)\)) while tracking how the absence of four-cycles and eight-cycles imposes a Kesten–McKay-type spectral-edge damping barrier against near-zero singular-value accumulation at bounded row \(\ell^1\)-norm.

## Fourier coefficients of a specified output

Even one of the controlled bit operations in C482 has small individual Fourier coefficients.
The [table bounds of C570 v2](../claims/Yin_C_A0570_v2.md#decision-reviewed-active-labels) would force a jump in a fixed nullity if such an operation were realized by a fixed system on an input projection of trace bounded below.
The [zero address in v1](../audits/reviews/Yin_R_A0515_v1.md#the-scalar-test-and-its-missing-hypothesis) is excluded from the separate inference of nonintegral rank for a single scalar implementation.
The [distance bounds in C573](../claims/Yin_C_A0573_v1.md#decision-reviewed-fourier-loss) still detect sufficiently slow decay of the total trace.
For one fixed system, sufficiently large weighted distances to the Fourier supports force an individual failure on the same group.
The question of a linear cost in the unrestricted transfer of singular values remains open.

The [variational comparison in C574](../claims/Yin_C_A0574_v1.md#decision-reviewed-variational-fourier) permits arbitrary auxiliary equations over a subgroup.
An exact restricted output supported on one translate of a second subgroup forces a corresponding double coset among the input labels.
This is also a quantitative restriction on an approximate output.

## Powers of the error in a modular inverse

On spectral cuts, the [coset logarithm estimate of C584](../claims/Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets) forces linearly many crossings for any efficient linear circuit producing small positive singular values in the simultaneous prime test.
Single-prime modular-inverse error-power coset bounds ([C581](../claims/Yin_C_A0581_v1.md#reduction-modulo-an-integer), [C582](../claims/Yin_C_A0582_v1.md#several-subgroups-in-an-arbitrary-ambient-group), [C583](../claims/Yin_C_A0583_v1.md#decision-reviewed-coset-equations), and [C584](../claims/Yin_C_A0584_v1.md#one-sided-inverses-at-increasing-precision)) and dual-weight Witt-vector carry filtrations ([L109](../ledger/Yin_L_A0109_v1.md#dual-weight-witt-vector-carry-filtration-for-p-adic-modular-inverses)) are consolidated in [Yin_S_A0037](Yin_S_A0037.md#route).

## Comparing the two evaluations

Single-prime \(p\)-adic-to-analytic rational evaluation homomorphisms, direct-power forest selections, and finite-residual character obstructions ([C587](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations), [C591 v2](../claims/Yin_C_A0591_v2.md#statement), [C592](../claims/Yin_C_A0592_v1.md#decision-reviewed-finite-orbits), [C594](../claims/Yin_C_A0594_v1.md#decision-reviewed-arbitrary-action), and [C595](../claims/Yin_C_A0595_v1.md#decision-reviewed-finite-lattices)) now proceed in [Yin_S_A0037](Yin_S_A0037.md#route).
This route retains only simultaneous multi-modulus rank-loss aggregation on a fixed integral lift and its interaction with linear-circuit gate budgets.

## Singular lifts and simultaneous diagonal copies

The [estimate of C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) works on the original group.
It adds rank losses at relatively prime moduli even when the common lift is singular.
For polynomial matrices the costs add at distinct integer arguments with multiplicities, without a coprimality requirement.
In particular a two-term residue in the evaluation kernel can only occur at two with relative order two.
To avoid coefficient explosion across distinct primes when combining placewise factorizations into a single low-\(\ell^1\)-norm operator, test fixed-base Gaussian-integer placewise splittings and dyadic Hadamard-butterfly cross-term decoupling ([L109](../ledger/Yin_L_A0109_v1.md#fixed-base-placewise-splittings-and-dyadic-hadamard-butterfly-cross-terms)).
Prüfer-group and locally-finite normal-subgroup character tests ([C597](../claims/Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier), [C600](../claims/Yin_C_A0600_v1.md#decision-reviewed-diagonal-products), and [C601](../claims/Yin_C_A0601_v1.md#decision-reviewed-twisted-traces)) are managed in [Yin_S_A0037](Yin_S_A0037.md#route).

## Trace loss for layered matrices

The [two cyclic coordinates of C599](../claims/Yin_C_A0599_v1.md#decision-reviewed-cyclic-coordinates) remove a factor of order \(\log\log n\) from the general cost of C482.
The revised test of determinant class for three terms per row and column has cost \(O(n\log^2(2+n))\).
A bounded number of layers brings this down to \(O(n\log(2+n))\).
The remaining difficulty in attaining the latter bound for general permutations is how to perform a different conditional translation at each step without reading all bits of the address at each layer.

The [selection among several translations in C616](../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations) uses the inner cyclic coordinate to add the candidate terms and one conjugation to select the required term for each input.
Grouping consecutive binary switches reduces the general cost to \(O(n\log^2 n/\log\log n)\).
For a direct representation by these lists the [count in C617](../claims/Yin_C_A0617_v1.md#decision-reviewed-three-permutations) gives a matching lower bound even with common relabelings, extra coordinates and small errors in rank and squared tracial \(L^2\)-norm.
Try to compare the positive singular values without preserving the positions of all three matchings, testing the four-corner rectangle tensor price \(P_{U_Q}(L,W)\) for nonabelian Fourier intertwiners ([L109](../ledger/Yin_L_A0109_v1.md#four-corner-rectangle-tensor-prices-for-nonabelian-fourier-intertwiners)) across the logarithmic gap between C616 and C617.

## Relations over the completion at a prime

Under determinant bounds on finite direct powers, [C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) extends injectivity of single-prime completed rational evaluation to arbitrary torsion, while [C604](../claims/Yin_C_A0604_v1.md#decision-reviewed-higher-precision) and [C614](../claims/Yin_C_A0614_v1.md#the-two-projections-for-an-involution) restrict single-group higher-precision residues on the sofic radical; all ongoing single-prime completion and direct-power permanence work proceeds in [Yin_S_A0037](Yin_S_A0037.md#route).
On a single group without direct-power assumptions, this route retains the simultaneous multi-modulus rank-loss estimate of [C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) for multi-prime compression.

## A common row at several moduli

The [formula of C605](../claims/Yin_C_A0605_v1.md#decision-reviewed-common-row) needs a left factor at each modulus for one common pair of group polynomials.
The finite quotient and left multiple tests limit independent choices for the different moduli.
The frequency bound there also rules out many disjoint choices of alphabets in a signed cancellation construction satisfying the specified strict spectral conditions.
Test unequal weights on the two sides of the product, keeping the right factor small enough for the norm bound.

## A shorter lift using distinct products

The [geometry of C607](../claims/Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) gives an output size of order \(p^7\) and an intermediate size of order \(p^6\) for the central binomial.
The choice of directions permits Euclidean triangles at the limiting link angles.
Each output entry uses at most \(O(p^6)\) different product labels, even before cancellation.
The [binary expansion and independent lifts in C608](../claims/Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) use this last bound to control the coefficient norm across primes.

On one finitely presented torsion-free group the loss per coordinate at coefficient budget \(x\) can be at least of order \((x\sqrt{\log x})^{1/22}\), with growing matrix size.
For a scalar on one finitely presented group allowing torsion the corresponding exponent is \(1/29\).
For a torsion-free group the fixed-size transfer in C608 still requires failure of complex strong Atiyah.
The repeated use of different line labels is a cost to address when seeking a bounded template.

## Restrictions on changes of weights

For the full projective lists in [C609](../claims/Yin_C_A0609_v1.md#decision-reviewed-weighted-lines) every weight in the rank-one identity is the same and is annihilated by the gcd there.
For the two specified lists of Mghirbi and Douglas this rules out gaining a second digit by changing the weights.
More generally, under the frequency, width and divisibility assumptions in [C610](../claims/Yin_C_A0610_v1.md#decision-reviewed-balanced-composite), an alphabet of size \(m\) permits a modulus at most \((1+o(1))\sqrt m\).
This bound is sharp for incidence matrices.
The group-ring application requires the stated coverage and distinctness assumptions.

In the geometry of C607 the [integer vector count of C613](../claims/Yin_C_A0613_v1.md#decision-reviewed-integer-vector-counts) limits lifting on just one side while leaving the other completely free.
When \(\log q\) is of order \(X\) for the varying geometries there, the required number of polynomially bounded integer vectors has order \(X^7/\log X\), counting separately for each geometry.
Investigate whether group relations between different products can reduce the cost after the interpolation, without having to shorten these lists.

## One target at all powers of a prime

On 15 December 2026 [C642](../claims/Yin_C_A0642_v1.md#decision-reviewed-all-precisions) established a different use of the two factors from C607.
For \(c=1-s\) central, \(c I_t=UV+pD\) gives a factorization of \(c^a I_t\) through the same \(b<t\) columns modulo \(p^a\).
A binomial expansion and then one HNN extension give the fixed target \(c I_t\) at all precisions.
The [kernel calculation](../claims/Yin_C_A0642_v1.md#the-residual-and-its-positive-singular-values) gives a lower bound \(t-b\) on the mass of positive singular values below or at \(2p^{-a}\), for an integral residual with a fixed number of rows.

The issue for [C616](../claims/Yin_C_A0616_v1.md#statement) is the cost of computing that integral residual.
The [path argument](../claims/Yin_C_A0642_v1.md#exponential-support-required-before-signed-cancellations) and [right inverse argument](../claims/Yin_C_A0642_v1.md#signed-lifts-when-the-fixed-right-factor-has-a-bounded-right-inverse) give linear lower bounds on gate counts for specific lifts.
The [independent review](../audits/reviews/Yin_R_A0593_v1.md#support-and-signed-cancellations) also checks the alternative with a square-summable right inverse and tail exponent greater than two.
Test a right factor without the indicated decay or vary both factors.
A successful circuit has to satisfy the small-order condition in C642, including its logarithmic terms, or use a transfer with a genuinely smaller loss.
Increasing only the modulus is insufficient.

The [separate test in S39](Yin_S_A0039.md#current-question) uses a projection in two different groups to produce small singular values without evaluating this residual.
It needs a fixed formula detecting rare character values and permits torsion.
The central multiplier construction here retains the torsion-free question.

## First returns with a torsion-free coefficient group

Under failure of complex strong Atiyah, [C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) improves the torsion-free loss to \(O(n\log^2(2+n))\) at the original singular threshold.
An infinite-order shift across \(b\) sites has a fixed expression for the event that the first site alone is marked.
On the sector with \(k\) marks, the first return followed by a shift back by \(b\) has \(k\)-th power equal to the shift by \(b(1-k)\).
A fixed vector on the marked subspace therefore requires \(k=1\).
Applying this twice supplies a starting projection of trace at least \(1/(4b)\) for any period.

During a product in the inner coordinate the other coordinate can move backwards, so the step at which it first hits zero records its initial position.
Finally the square of the positive contraction implementing the similarity of the bit flips is a rational expression.
Multiplying on the right by that square leaves a contraction on each side of the desired matrix and retains its positive counts.
The [review](../audits/reviews/Yin_R_A0686_v1.md#finding) checks the correction and both size conventions.
For \(t\) layers of individual bit translations the loss is at most \(16D t\max(d,t)\) with \(D=2^d\), where \(d\) bits suffice for the data.
The row of \(b\) powers in [S44](Yin_S_A0044.md#descent-without-the-extra-interval-hypothesis) uses just the one period and costs at most \(4b\).

## The starting position of a row

The [two independent periods in C737](../claims/Yin_C_A0737_v1.md#keeping-one-term-in-the-row-of-powers) avoid the extra cost of selecting a single starting position for a long procedure.
The initial events enter at all positions of one clock.
Only the prefix of a prescribed length sees the carry in a second tree, and at all other lengths the event commutes with the operator used by the row of powers.
This yields the [torsion-free variant of abelian descent](Yin_S_A0044.md#torsion-free-descent-by-keeping-a-single-iterate).
The rank bound on the unwanted terms uses their actual ranges after cutting down to the output of the first clock.

## Sharp spectral cost with growing complexity

On 16 December 2026 the [common central generator in S48](Yin_S_A0048.md#a-common-word-and-the-product-question) made it possible to use all the required primes without a separate product of input groups for each precision.
[C761](../claims/Yin_C_A0761_v1.md#decision-reviewed-congruences-and-cuts) gives positive integral tests above a prescribed lower bound.
[C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests) attains
\[
  \log\delta\le\mathcal P(K)/t\le\log\delta+O_m(N^{-m}),
       \qquad e^{-N/2}\le\delta\le1,\qquad K\equiv I_t\bmod r
\]
for each fixed positive integer \(m\), all sufficiently large even \(N\) and \(1\le r\le e^{N/10}\), at coefficient cost polynomial in \(N,r\).
The torsion-free example uses a growing matrix size on one finitely presented group.
A scalar suffices on one two-generated finitely presented group with all finite subgroups of exponent dividing four and class at most two, with unbounded orders.
The [review](../audits/reviews/Yin_R_A0714_v1.md#finding) covers the extra modulus needed for the scalar, including the trace of the unused projection.
For both groups every finite power has stably finite group algebra over every field.

This gives the elementary lower bound up to the stated error.
Increasing the order of accuracy leaves both the growing coefficient cost and the torsion-free matrix size issue in place.
For a single divergent matrix the linear loss in \(N\) has to survive the loss from realizing the operations in a fixed expression.
Keep this construction as a test of that cost and suspend further improvements in accuracy alone.

## A restriction on computing the residual

[C764](../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) closes the fixed-right-factor alternative for one proposed compression of [the integral residual](#one-target-at-all-powers-of-a-prime).
For a fixed nonzero matrix \(P\) over the affiliated ring of a fixed subgroup, the denominator \(q\) in
\[
                          TP=q^{-1}(1-b)P
\]
is bounded when \(b\) has infinite order and \(T\) uses a bounded number of integer multiples of translated functions from a fixed finite list on moving infinite cyclic groups.
This remains true up to a sufficiently small error in rank.
The [review](../audits/reviews/Yin_R_A0716_v1.md#finding) checks arbitrary finite almost everywhere functions, including the inverse used in geometric sums.
In particular longer geometric sums on one variable do not evade the obstruction.

For that approach retain only tests that change the right factor or that genuinely multiply functions of different directions.
The bounded number of summands in a linear combination and the common right coefficients enter both the Fourier argument and compactness.
No lower bound for the rest of the nonzero spectrum follows from the uniform positive tail count.
