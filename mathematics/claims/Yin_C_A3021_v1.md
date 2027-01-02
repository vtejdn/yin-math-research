---
author: Yin
---

# Two endpoint masses from bounded inverses and a comparison with a rounded projection

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I examined on 2 January 2027 UTC how the two atoms of [C1396](Yin_C_A1396_v1.md#two-atoms-with-almost-all-the-mass) can be used without introducing a singular auxiliary system.
First take the free row on a small spectral interval instead of only on the kernel.
In a subsequent linear system we can then add a row at each use of the contraction, retaining the solutions on its two endpoint spaces.

## Statement

### Two endpoint masses

Use regular left convolution, the canonical group trace \(\tau\), and its sum \(\mathrm t\) on matrix diagonals.
A bounded inverse in a rational expression means an inverse of a square matrix which is boundedly invertible in the corresponding operator algebra.
The coefficients are rational and adjoints are allowed.

In each of the following classes, failure of integral regular ranks for complex group-ring matrices is equivalent to the following condition.

* In the class of finitely generated torsion-free groups, for every \(0<\theta<1/2\) some group admits a positive contraction \(f\) given by a rational expression with bounded inverses over its rational group ring, with
  \[
                 \tau\mathbf1_{\{0\}}(f)=\tau\mathbf1_{\{1\}}(f)
                                                     =\theta .        \tag{1}
  \]
* In the class of finitely presented torsion-free groups, the same property is required for some \(\theta<1/2\) arbitrarily close to \(1/2\).

In the first class, a countable list of such \(\theta\)'s is possible on one group under failure.
There is no assertion of a computable rank or of a bounded rational expression for the endpoint projections.

### At each occurrence in a system

Use finitely many copies \(f_i\) of such a fixed contraction in a common group, or any finite list of positive contractions given by expressions of this kind.
There is no commutation hypothesis.
Put \(p_i=\mathbf1_{[1/2,1]}(f_i)\).
Let \(H(p)\) be a rectangular matrix given by rational expressions in fixed group labels and the \(p_i\), with bounded inverses at this evaluation.
Assume it is bounded below.
The following construction uses a fixed integral Gram matrix template \(Y\) on the group labels and those defining the \(f_i\).
It does not require the \(p_i\) as coefficients.

Form the auxiliary system for \(H(p)\) with separate variables for intermediate operations and separate equations \(w=p_i z\) for the projection uses, as specified below.
A lift of \(u\) is the original input together with the unique intermediate variables solving the auxiliary equations.
Then \(Y\) is boundedly invertible.
Suppose \(L\) is a closed subspace invariant under right translations on the inputs of \(H(p)\), on which for some \(t\ge0\)
\[
           \|H(p)u\|\le t\|u\|,\qquad
           f_i(1-f_i)z=0\quad\text{for each projection use in the lift}.   \tag{2}
\]
For \(b_Y(a)=\mathrm t\mathbf1_{(0,a]}(|Y|)\) one has
\[
                              b_Y(C t^2)\ge\dim_G L                 \tag{3}
\]
with a positive integer \(C\) depending only on the formal expressions.
The template and \(C\) are independent of the lower bounds for \(H(p)\) and for the matrices inverted along the way.
They are uniform when only the group labels vary with all hypotheses retained.
One may also use this assertion for \(t=0\) with zero right side.

## Argument

### Bounded inverses in the two scalar reductions

First suppose a bounded rectangular \(T\) over the group von Neumann algebra has nullity \(\theta<1\).
Choose \(a>0\) with
\[
           E=\mathbf1_{[0,a]}(|T|),\qquad \mathrm t(E)<1 .
\]
This is possible by continuity of the finite trace on decreasing projections.
By [C780 (6)](Yin_C_A0780_v1.md#comparing-two-subspaces-with-free-letters) with ordinary trace and the identity on one output, there is a row \(V\) of sums of free letters with a strictly positive lower norm bound on \(E\).
Use \(N\) new letters per entry with \(N(1-\mathrm t(E))>1\) and take the free product with their free group.
Thus
\[
             D=T^*T+V^*V
\]
is boundedly invertible.
Indeed unit vectors along which its quadratic form tends to zero have \((I-E)\)-component tending to zero, by the bound \(a\).
Their images by \(V\) tend to zero although their \(E\)-components have norms tending to one.
This contradicts the row bound.
Consequently
\[
                     x=1-VD^{-1}V^*
\]
is a positive contraction of nullity \(\theta\), as in [C248 v2 (9)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar).
The matrix with diagonal \(D,1\) and off-diagonal \(V^*,V\) has Schur complements \(x,T^*T\), respectively.
The two eliminations by bounded invertible congruences prove positivity and equality of nullities, and the formula gives \(x\le1\).

Now take \(\theta<1/2\) and \(x'=w x w^{-1}\) for a new free generator \(w\).
The positive operator \(B=x^*x+(x')^*x'\) is boundedly invertible.
In fact the spectral projection of \(|x|\) above a sufficiently small positive \(b\) has trace \(p>1/2\).
It and its \(w\)-conjugate are free, by free product normal form.
By [C1342 (6)](Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) their sum is at least \((\sqrt{2p}-1)^2 I\).
This gives the lower bound \(b^2(\sqrt{2p}-1)^2 I\) on \(B\).
Use [C429 (1)](Yin_C_A0429_v1.md#halving-an-unknown-nullity),
\[
                             f=x B^{-1}x^* .
\]
This is the first diagonal block of the projection onto the range of the column \((x,x')^{\mathsf T}\).
It has kernel \(\ker x^*\), and its one-eigenspace is the first coordinate of the intersection of that range with the first coordinate space, namely \(x\ker x'\).
The column is bounded below, so this last image is closed and has trace \(\theta\).
This proves (1).

In the finitely generated case use the positive integral matrices of [C248 v2](Yin_C_A0248_v2.md#statement) for \(T\).
The countable simultaneous assertion there gives the initial group for any countable list.
Two extra free generators suffice for all the rows in the first step, using as many distinct conjugates of the second by powers of the first as needed, as in [C773](Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters).
Use a third for \(w\).
Subgroup inclusions preserve spectral bounds and nullities by right coset decomposition.

For the finite presentation assertion use [C1394 (2)](Yin_C_A1394_v1.md#common-dimensions-and-group-operations) with \(k=1\).
It gives an integral matrix with nullity \(\alpha\in(0,1)\) on a finitely presented torsion-free group.
Use the first step above to obtain a scalar \(x\) of that nullity by bounded inverses.
The sum of \(l\) independent copies on the direct product has nullity \(\alpha^l\) since the kernel is the product of the kernel projections.
Take \(m\) diagonal copies of the sum with \(m\alpha^l<1/2\) arbitrarily close to \(1/2\), possible since \(\alpha^l\to0\).
Use this bounded matrix for \(T\) in the two steps.
Finite products and free products preserve finite presentation and torsion-freeness.
The argument only needs existence of the finite choices.

Conversely, an expression as in (1) is the Schur complement of a matrix over the rational group ring with boundedly invertible auxiliary pivot.
Elimination preserves the nullity and clearing denominators preserves it too.
This gives a noninteger nullity for an integral matrix on the very same group.

### Keeping a lower norm bound

Use [the system construction of C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
Push adjoints to the leaves.
Use each projection as a multiplication gate on a named input variable, introducing copies as needed.
Compute sums in parallel, products with a new intermediate coordinate, and inverses by prescribing the output and solving for the old input.
Use separate gates for repeated expressions.
The auxiliary pivot is boundedly invertible by induction.
The product step adds an identity pivot, and at inversion the new pivot is the old whole system with boundedly invertible auxiliary pivot and boundedly invertible Schur complement.
This proves also the assertion about linearization used in the converse above.

Call the full rectangular system \(D(p)\), with the original output and all residual equations.
Block elimination by bounded invertible row and column operations reduces it to \(H(p)\) and the auxiliary pivot.
It is therefore bounded below.
Replace \(p_i\) by \(f_i\) in each gate row and add a separate row \(f_i(1-f_i)z\) for the corresponding operand.
Write \(D_1\) for the enlarged system.
For every \(0\le a\le1\),
\[
                     |a-\mathbf1_{[1/2,1]}(a)|\le 2a(1-a).
\]
Spectral calculus and summation of squares over the individual rows give
\[
                       \|D(p)\xi\|\le\sqrt5\,\|D_1\xi\|.
\]
In fact the norm of the change in the old rows is at most twice the norm of the new rows.
This estimate uses the operand where that particular projection acts, without commuting it past any coefficient.
It does not require invertibility of any of the original expressions after substituting \(f_i\) for \(p_i\).

Only the individual expressions for \(f_i\) now need linearization.
Their inverse gates are boundedly invertible by hypothesis.
Using the same construction again gives a rational group-ring system \(D_2\) bounded below by the block elimination argument.
Let \(q\ge1\) clear the formal denominators and set \(Y=q^2 D_2^*D_2\).
This is an integral Gram matrix boundedly invertible in the regular representation.

Lift the vectors of \(L\) first through the original system, then through the separate expressions defining the contractions.
By (2) the change in each old equation is zero and every new row is zero.
Thus the output of \(D_2\) is just \(H(p)u\) with zero additional coordinates.
The lift is bounded for this evaluation and has a contractive coordinate left inverse, so its image is closed of unchanged dimension.
On this image \(q D_2\) has norm at most \(qt\).
Applying the [spectral subspace comparison of C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) and squaring gives (3) with \(C=q^2\).

## Current assessment

[Selected decision](#decision-reviewed-bounded-gates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:35 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two endpoint masses arbitrarily close to one half using only bounded inverses under failure of the respective rank assertions. Integral Gram systems with a lower norm bound from rounding at each projection use. |
| argument | [Argument](#argument) | A free row on a spectral interval and a lower bound for two free projections, followed by two linearizations with individual quadratic errors at every projection operand. |
| dependency | [C780](Yin_C_A0780_v1.md#decision-reviewed-small-nullities) | Lower bound comparing a spectral projection to a single output using free letters. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Lower bound for the sum of free projections when their trace sum exceeds one. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Countable integral realization of nullities under failure and the contraction from a free row. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Nonintegral nullity less than one for integral inputs, with finite presentation in the corresponding failure case. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | The two endpoint dimensions of the first block of the column projection. |
| support | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Adaptation of two endpoint masses in the circuit construction. |
| dependency | [C773](Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) | Simultaneous use of two free generators for arbitrarily many row entries. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Auxiliary equations for a rational expression with boundedly invertible gates. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison. |

### Decision reviewed-bounded-gates

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:40 |
| status | proved |
| reason | The free row has a positive lower bound on a spectral interval and the second sum has a gap by the strict trace excess. The two reductions thus use bounded inverses. The comparison charges each projection operand and preserves the lifted space under the stated endpoint condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two endpoint masses arbitrarily close to one half using only bounded inverses under failure of the respective rank assertions. Integral Gram systems with a lower norm bound from rounding at each projection use. |
| argument | [Argument](#argument) | A free row on a spectral interval and a lower bound for two free projections, followed by two linearizations with individual quadratic errors at every projection operand. |
| dependency | [C780](Yin_C_A0780_v1.md#decision-reviewed-small-nullities) | Lower bound comparing a spectral projection to a single output using free letters. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Lower bound for the sum of free projections when their trace sum exceeds one. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Countable integral realization of nullities under failure and the contraction from a free row. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Nonintegral nullity less than one for integral inputs, with finite presentation in the corresponding failure case. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | The two endpoint dimensions of the first block of the column projection. |
| support | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Adaptation of two endpoint masses in the circuit construction. |
| dependency | [C773](Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) | Simultaneous use of two free generators for arbitrarily many row entries. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Auxiliary equations for a rational expression with boundedly invertible gates. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison. |
| review | [R3015](../audits/reviews/Yin_R_A3015_v1.md#finding) | Independent review of both equivalences, the simultaneous occurrence of countable lists, bounded gates and the integral comparison with every operand checked. |
