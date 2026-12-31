---
author: Yin
---

# Uniformity below one unit of small positive spectrum

For A0006 v2 on S49, [C2731](Yin_C_A2731_v1.md#three-consequences-which-also-suffice) gives three conditions from the bound on one coordinate of a uniformly surjective system.
The first two alone suffice for individual finiteness on every torsion-free group.
They characterize a local boundedness assertion that also applies to singular matrices.
For expectations of kernel projections they locate precisely when loss can escape if the rank of the defining equation is unchanged.

## Statement

### Marked groups and low mass

Use discrete torsion-free groups, left convolution, regular probability trace summed over the matrix diagonals, and
\[
  \nu(X)=\mathrm t\mathbf1_{\{0\}}(|X|),\quad
  b_X(u)=\mathrm t\mathbf1_{(0,u]}(|X|),\quad
  L_-(X)=\int_0^1 b_X(u)\frac{du}{u}.
\]
Rank means trace of the range projection.
For integral group-ring matrices of positive rectangular dimensions bound the complexity by bounding the dimensions and the sum of absolute coefficients across the entries.
Use markings of arbitrary fixed finite length and convergence by eventual agreement on each word equality, passing to the generated subgroups.

The following assertions are equivalent.

1. For each fixed \(s>0\) and \(0<\eta<1\), there is a uniform finite bound on \(L_-(X)\) at each bounded complexity subject to
   \[
                                 b_X(s)\le1-\eta .                     \tag{1}
   \]
   It is equivalent to require it just for injective squares on the fixed finitely presented torsion-free \(U\) of C2731 containing all finitely presented torsion-free groups.
2. For every fixed integral rectangular word matrix \(X\) and every torsion-free marking, \(L_-(X)\) is bounded on some neighborhood **among markings where \(X\) has the same rank as at the center**.
3. Both of the following hold.
   * For all torsion-free groups the ranks of complex group-ring matrices are integers.
   * For every fixed integral square word matrix on a converging sequence of tuples in \(U\), if the matrix is injective at every index and at the limiting marking, the negative logarithmic integrals along the sequence are bounded.

These assertions follow from the single-coordinate condition of C2731 (1).
Each implies individual finiteness in A0006 over every torsion-free group.
The uniform question on this class is equivalent to assertion 1 together with continuity of ranks of fixed integral word matrices on the torsion-free marked spaces.

Under assertion 1, on a convergent sequence for a fixed integral rectangular \(X\), boundedness of \(L_-(X_i)\) is equivalent to eventual equality of the ranks with that of \(X_\infty\) at the limit.
Whenever equality fails infinitely often, take a subsequence of constant rank different from the limiting rank.
Then
\[
   j=\operatorname{rk}X_i-\operatorname{rk}X_\infty\ge1,\qquad
   \liminf_i b_{X_i}(u)\ge j\quad(u>0),\qquad L_-(X_i)\to\infty .         \tag{2}
\]
In particular a divergence of losses without any such rank change would disprove even the single-coordinate condition.

### Varying subgroups

Continue under assertion 1.
For each marked group \(G_i\) take \(H_i\le G_i\), and assume also convergence of membership of every word to membership in \(H_\infty\le G_\infty\).
Let \(A,J\) be fixed integral word matrices with equal input size, with \(k\ge1\) rows in \(J\).
Take
\[
                    P_i=\pi_{\ker A_i},\qquad
                    B_i=E_{H_i}(J_i P_i J_i^*)
\]
with trace preserving subgroup expectation, including at the limit.
If the ranks of \(A_i\) eventually agree with the rank of \(A_\infty\), then the same boundedness equivalence and (2) hold with \(B\) in place of \(X\).
Moreover only the rank of one further word matrix needs to be checked, the matrix \(T_k\) of [C2711 (1)](Yin_C_A2711_v1.md#a-finite-comparison) over the amalgam at the current marking.

There is no assumption of a uniform bound above one unit of low mass in these conclusions.
Whether the equivalent assertions hold remains open.

## Argument

### The two directions of semicontinuity

On a convergent sequence, the singular measures of each fixed word matrix converge weakly.
All Gram moments converge by finite word tests, and the supports have a common bound by the coefficient sum.
Hence
\[
  \nu(X_\infty)\ge\limsup_i\nu(X_i),\qquad
  L_-(X_\infty)\le\liminf_i L_-(X_i).                                 \tag{3}
\]
For the first inequality approximate the indicator of zero by continuous functions from above.
For the second, the nonnegative function \(\log^-t\) for \(t>0\) with value zero at \(t=0\) is lower semicontinuous.
For example one can approximate it from below by the increasing continuous functions \(\min(it,\log^-t)\) with value zero at zero.

For every \(u>0\), the lower limit of the masses of \([0,u]\) is at least \(\nu(X_\infty)\), by continuous functions supported below \(u\) and equal to one at zero.
Subtracting the common nullity on a constant-rank subsequence gives the count inequality in (2).
Once ranks are integers, (3) makes the difference of distinct ranks positive there.
For \(0<u<1\), \(L_-(X_i)\ge b_{X_i}(u)\log(1/u)\), proving divergence.
These arguments require only weak convergence at fixed matrix dimensions.

### Starting with just injective inputs on the fixed group

Suppose first that assertion 1 holds just for injective squares on \(U\).
Each individual such square has \(b_X(s)\to0\) as \(s\downarrow0\), so has finite negative logarithmic integral.
Exactly the argument in [C2731 after (6)](Yin_C_A2731_v1.md#a-noninteger-rank-in-a-limiting-group) applies.
For clarity, [C1397, part 3](Yin_C_A1397_v1.md#statement) first excludes failure of complex strong Atiyah on finitely presented torsion-free groups.
A remaining failure anywhere in the class would supply an integral square of nullity strictly between zero and one on a finitely generated torsion-free marking by [C1603 (2)](Yin_C_A1603_v1.md#two-scopes).
Approximate this marking by tuples in \(U\), using [C1398](Yin_C_A1398_v1.md#an-injective-sequence-on-the-universal-group).
At a positive continuity point sufficiently close to zero the limiting singular mass including zero is strictly less than one.
The corresponding masses are then uniformly below one eventually.
The approximants have integer nullities, so are eventually injective.
They meet (1) with a fixed margin but their losses diverge by the count argument for (2) with the positive fractional difference of ranks.
This contradiction proves integer ranks on the full class.
For a sequence injective also at its limit, a continuity point with limiting mass less than \(1/2\) now gives the required bound in assertion 3 by (1), with individual finiteness for the finitely many exceptions.

### From the fixed group to the same rank

Suppose assertion 3 holds.
The bound for sequences of injective squares with injective limit extends from tuples in \(U\) to arbitrary torsion-free marked groups.
Indeed, a failure would give a sequence with each loss greater than its index, allowing repeated terms and infinite losses.
For its \(i\)-th marking take an approximation by tuples in \(U\) as above.
The approximants are eventually injective by (3) and integer ranks.
Their losses are eventually greater than \(i\) by (3).
Choose one also agreeing on all word tests of length through \(i\), using reduced words tested against the identity.
These choices converge to the same limiting marking, contradicting assertion 3.
In particular constant sequences give finiteness for every individual injective square.

For a fixed rectangular \(X\) converging at the same rank \(r>0\), choose at the limit an injective \(r\)-square submatrix \(Y\) by the [argument in C1397](Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question).
It uses only integer rank, now available on the full class.
Retain columns increasing the trace of the range, each increase being one, then do the same for rows by taking adjoints.
A discarded column or row stays redundant after enlarging the retained list.
On the sequence \(Y\) is eventually injective by (3) and integer ranks.
As input inclusion is isometric and output compression is contractive, the mass above \(u>0\) for \(Y_i\) is at most that for \(X_i\).
The positive masses have the same total \(r\), so \(b_{X_i}(u)\le b_{Y_i}(u)\) and \(L_-(X_i)\le L_-(Y_i)\) there.
For every individual matrix apply the same minor selection at that matrix.
This also covers the initial exceptions, and rank zero always has zero loss.
The result gives assertion 2 since failure of local boundedness would give a sequence of the same rank, agreeing with the center on increasing balls, with unbounded losses.

### Recovering the uniform bound under the cutoff

Assume assertion 2.
It gives individual finiteness at each marking, hence at all integral inputs by restricting to their finitely generated support subgroups and using right cosets.
This forces integer ranks for complex matrices on every torsion-free group by [C1114](Yin_C_A1114_v1.md#statement), whose conditional example otherwise gives an injective integral matrix with divergent negative logarithm.

If (1) allowed unbounded loss at fixed complexity, assign one variable to each signed group term, repeating terms according to their multiplicities.
Take a sequence of losses tending to infinity with a common pattern, constant rank and a convergent marking by finite pattern selection and diagonal extraction on word tests.
The limit is torsion-free by passing each implication from a power to its root.
If the rank drops at the limit, (2) contradicts (1).
If it stays fixed, assertion 2 contradicts unboundedness.
This proves assertion 1 and completes the equivalences.

[C2731](Yin_C_A2731_v1.md#three-consequences-which-also-suffice) gives assertion 3 under its single-coordinate condition.
Under assertion 1 we have now proved both directions of the boundedness test for convergent sequences.
Any failure of rank continuity would contradict a uniform bound by (2), and if ranks are continuous they are eventually constant on each convergent sequence by integrality.
The same selection of a common pattern then gives the full uniform bound.
Here bounding \(L_-\) is equivalent to bounding the signed logarithm from below at fixed complexity since the positive part is bounded by the dimensions and coefficient sum.
Zero padding allows rectangular matrices.

### Following an expectation

At each marking form the amalgam of \(l\) copies of the group over the specified subgroup as in [C2711](Yin_C_A2711_v1.md#a-finite-comparison).
These groups are torsion-free by the [amalgam normal form in C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), since a finite-order element is conjugate into a factor.
The amalgams with fixed \(l\) converge with the copies of the original labels as markings.
Indeed one can multiply adjacent syllables from the same copy and transfer each syllable belonging to the common subgroup into a neighboring copy.
At each step the decision requires only a word equality or subgroup membership in the original marking.
A given word needs only finitely many such steps at the limit, all of which eventually give the same result.
A reduced word of length at least two is nontrivial, and a final single syllable is tested in the original group.

Use \(T_{k,i}\) for the integral matrix consisting of \(k\) diagonal copies of \(A_i\) and a final row of blocks consisting of the corresponding copies of \(J_i\).
The rank conditions through \(k+1\) copies in C2711 (2) hold by assertion 3.
It gives
\[
  \operatorname{rk}B_i=k\nu(A_i)-\nu(T_{k,i}),\qquad
  L_-(B_i)\le(\operatorname{rk}B_i)\log k+2L_-(T_{k,i}).              \tag{4}
\]
In particular the ranks of \(B_i\) are integers.
With the ranks of \(A_i\) fixed at the limiting value eventually, equality of ranks for \(B_i\) with the limiting rank eventually is equivalent to the corresponding assertion for \(T_{k,i}\).
Thus equality gives bounded losses by (4) and the proved sequence test, which also gives finiteness of any omitted initial values.

To prove necessity, take \(M\ge1\) bounding all \(\|A_i\|^2\), including at the limit, and use \(Q_{i,l}=(I-A_i^*A_i/M)^l\).
For a given \(i\) these contractions decrease to \(P_i\) and
\[
            \|Q_{i,l}-P_i\|_2^2=\mathrm t(Q_{i,2l})-\nu(A_i).
\]
Since the nullities agree eventually and for fixed \(l\) the moments converge, the upper limit in \(i\) of this error tends to zero as \(l\to\infty\).
Replacing \(P_i\) by \(Q_{i,l}\) in \(B_i\) costs at most \(\|J_i\|^2\|Q_{i,l}-P_i\|_2\) in trace Hilbert norm by contractivity of expectation.
At fixed \(l\) the resulting matrix is a finite polynomial with terms retained exactly by the subgroup membership tests, so its moments converge.
Each fixed power has trace error controlled by a constant times the trace Hilbert norm error by telescoping and the common norm bound.
Thus the spectral measures of \(B_i\) converge weakly to that of \(B_\infty\).
Now the first argument of this proof gives (2) for the expectation, finishing the assertion.

## Current assessment

[Selected decision](#decision-reviewed-local-low-mass)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:39 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalent tests below one unit, consequences for individual and uniform bounds and rank variation for expectations. |
| argument | [Argument](#argument) | Low counts, approximation on the fixed group, the simultaneous full-rank minor and the converging amalgams. |
| dependency | [C2731](Yin_C_A2731_v1.md#decision-reviewed-single-coordinate) | The one-coordinate hypothesis implies assertions 1 and 2 of its three assertions. Its argument for fractional limiting nullity is used here. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Injective reduction on the universal group and the full-rank submatrix argument. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Integral witness of fractional nullity under failure of complex strong Atiyah. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Approximation of arbitrary torsion-free markings by tuples of the universal group. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Failure of complex strong Atiyah on the class forces individual divergence. |
| dependency | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Support rank and integral comparison for the expectation, using the matrix in (1). |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms and conjugacy of torsion into vertices. |

### Decision reviewed-local-low-mass

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:43 |
| status | proved |
| reason | The same-rank minor and the fixed-group approximations give equivalent local and spectral conditions, implying individual finiteness on the whole class. The independent check confirms the expectation test with the stated rank assumption on its defining equation. The bounds here are qualitative. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalent tests below one unit, consequences for individual and uniform bounds and rank variation for expectations. |
| argument | [Argument](#argument) | Low counts, approximation on the fixed group, the simultaneous full-rank minor and the converging amalgams. |
| dependency | [C2731](Yin_C_A2731_v1.md#decision-reviewed-single-coordinate) | The one-coordinate hypothesis implies assertions 1 and 2 of its three assertions. Its argument for fractional limiting nullity is used here. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Injective reduction on the universal group and the full-rank submatrix argument. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Integral witness of fractional nullity under failure of complex strong Atiyah. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Approximation of arbitrary torsion-free markings by tuples of the universal group. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Failure of complex strong Atiyah on the class forces individual divergence. |
| dependency | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Support rank and integral comparison for the expectation, using the matrix in (1). |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms and conjugacy of torsion into vertices. |
| review | [R2718](../audits/reviews/Yin_R_A2718_v1.md#finding) | Full independent review including the weak convergence on varying subgroups and the scope of uniformity. |
