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
| priority | Seek fixed size on torsion-free groups and bounded support in the unrestricted case, using the size of the loss relative to the cost of each elimination. |
| parent | [Yin_S_A0013](Yin_S_A0013.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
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

For integral lifts of a one-sided inverse, look at powers of the difference between the identity and the forward product.
The [coset calculation of C581](../claims/Yin_C_A0581_v1.md#reduction-modulo-an-integer) rules out confinement to a virtually cyclic subgroup for any such power if the reverse product fails after reduction.
The [larger subgroups of C582](../claims/Yin_C_A0582_v1.md#several-subgroups-in-an-arbitrary-ambient-group) include sofic groups and groups with a torsion-free abelian normal subgroup and bi-ordered quotient.
There the restriction is on the intersections between the chosen larger subgroups after conjugating the original subgroup by the outer labels.
It remains to handle infinite intersections of infinite index when no such larger subgroup is available.

The [commuting equations in C583](../claims/Yin_C_A0583_v1.md#decision-reviewed-coset-equations) now rule out every virtually nilpotent support subgroup for the powers of the forward error.
For the [reverse error and lifted right inverse in C584](../claims/Yin_C_A0584_v1.md#one-sided-inverses-at-increasing-precision), at least one of the specified counts grows linearly with precision even on cosets of subgroups satisfying the original determinant bound.
The [same calculation on spectral cuts](../claims/Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets) forces many crossings for any efficient circuit producing enough small positive singular values in the simultaneous prime test.

## Comparing the two evaluations

For the closure of rational expressions under inverses with invertible reduction, [C587](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) gives a homomorphism from the values in the completion at a prime onto their analytic values under the original determinant bound.
A kernel element with nonzero residue must have at least two support elements in each occupied fibre over the quotient by the sofic radical.
The bound on either of the indicated wreath products gives injectivity.
The problem is whether the original bound or its version on all direct powers already forces this.
In the alternative, determine how small one can keep the norm and number of group labels in the fixed-size witnesses of C587 (3).

The [single-group estimate in C591 v2](../claims/Yin_C_A0591_v2.md#a-bound-for-one-group) bounds the extra nullity by the logarithmic determinant of a weakly invertible lift divided by the logarithm of the prime.
It implies injectivity for two nonzero terms at infinite relative order.
The [forest selection](../claims/Yin_C_A0591_v2.md#simultaneous-selection-on-a-finite-support) gives stable finiteness in every positive characteristic from the determinant bound on direct powers.
The general exponent uses the union of supports.
The sharper bound for individual entries assumes a largest normal torsion locally \(p\)-indicable subgroup.
The [first version](../audits/reviews/Yin_R_A0538_v1.md#the-missing-implication) gave no justification for existence of that largest subgroup.

An obstruction to reduction for a single group must therefore contend with products of differences on independent coordinates.
Test which of these comparisons can be implemented in the same group.
For the original finiteness question, a negative logarithm on one of the finite powers still requires a separate amplification to give an infinite loss.

The [character tests in C592](../claims/Yin_C_A0592_v1.md#decision-reviewed-finite-orbits) further restrict the coefficients on the finite residual of the remaining normal subgroup under the finite conjugacy hypothesis.
The [matrix obstruction of C594](../claims/Yin_C_A0594_v1.md#decision-reviewed-arbitrary-action) works even for nonnormal finite subgroups of a locally finite normal subgroup and requires no orbit bound.
In the [finite lattices of C595](../claims/Yin_C_A0595_v1.md#decision-reviewed-finite-lattices) the denominator loss for a subgroup character depends only on the index.
For a rational expression the support at a given precision also has a growth bound from the finite lists in that expression.
Test whether this prevents vanishing of every character sum on a product of two Prüfer groups.

## Singular lifts and simultaneous diagonal copies

The [estimate of C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) works on the original group.
It adds rank losses at relatively prime moduli even when the common lift is singular.
For polynomial matrices the costs add at distinct integer arguments with multiplicities, without a coprimality requirement.
In particular a two-term residue in the evaluation kernel can only occur at two with relative order two.
It remains to exclude that case on the original group alone.

The [support bound of C597](../claims/Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier) rules out the obstruction from two independent Prüfer groups.
For a locally finite normal subgroup the [common products of C600](../claims/Yin_C_A0600_v1.md#decision-reviewed-diagonal-products) permit restriction to a perfect subgroup.
The [twisted trace in C601](../claims/Yin_C_A0601_v1.md#decision-reviewed-twisted-traces) handles even that subgroup by taking commutators with a maximal abelian normal subgroup at each precision.
The costs of the two character selections are independent of this finite subgroup.
The next test concerns elements of arbitrarily large finite order in a finitely generated subgroup outside the locally finite part.

## Trace loss for layered matrices

The [two cyclic coordinates of C599](../claims/Yin_C_A0599_v1.md#decision-reviewed-cyclic-coordinates) remove a factor of order \(\log\log n\) from the general cost of C482.
The revised test of determinant class for three terms per row and column has cost \(O(n\log^2(2+n))\).
A bounded number of layers brings this down to \(O(n\log(2+n))\).
The remaining difficulty in attaining the latter bound for general permutations is how to perform a different conditional translation at each step without reading all bits of the address at each layer.

The [selection among several translations in C616](../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations) uses the inner cyclic coordinate to add the candidate terms and one conjugation to select the required term for each input.
Grouping consecutive binary switches reduces the general cost to \(O(n\log^2 n/\log\log n)\).
For a direct representation by these lists the [count in C617](../claims/Yin_C_A0617_v1.md#decision-reviewed-three-permutations) gives a matching lower bound even with common relabelings, extra coordinates and small errors in rank and squared tracial \(L^2\)-norm.
Try to compare the positive singular values without preserving the positions of all three matchings.

## Relations over the completion at a prime

The [full comparison of C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) removes the restriction on torsion from C601.
When an excluded label generates a normal closure containing an infinite finitely generated torsion locally \(p\)-indicable group, the restricted Burnside theorem supplies elements of increasing order inside that fixed subgroup.
Using only right multipliers for its long products preserves the lost rank.
The singular comparison from C598 applies after multiplying on both sides to impose the same support on the two spaces.

The denominator and reduction conclusions of C582 therefore hold for all moduli under the bound on finite direct powers.
A single group without that hypothesis still has the simultaneous rank estimate of C598.
Investigate the residues of higher precision in this estimate, beginning with an element of order two at the prime two.

The [coefficient rings of C604](../claims/Yin_C_A0604_v1.md#decision-reviewed-higher-precision) retain the original determinant bound on all matrices after a restriction to the sofic radical.
This gives stable finiteness when the radical is locally finite.
For the remaining involution the subgroup of the radical acting by maps with finitely many commutators on the detected elementary abelian group must have an infinite finitely generated subgroup.
The case of trivial conjugation still requires a separate argument.

The [two sign sums of C614](../claims/Yin_C_A0614_v1.md#the-two-projections-for-an-involution) impose an intrinsic growth bound on that finitely generated subgroup even when the conjugation is trivial.
Slow growth inside the radical suffices for stable finiteness.
The stronger relative growth condition, using balls in the ambient group, gives injectivity of the comparison at all primes.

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
