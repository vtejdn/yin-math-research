---
author: Yin
---

# Exact tests on infinite sets of calculated words in the matching groups

Allow **every** word of length up to a small positive multiple of the girth parameter, together with a fixed number of arbitrary elements of the sampled group.
From them form products and inverses and take arbitrary integer powers, including nested powers, with a fixed bound on the number of operations per output.
We obtain one lift of this entire set preserving the needed products, with no bound on the number of different short words used across the set.
In particular arbitrary finite sums in the set need not have bounded support counts.

We use this to rule out zero products over every field on these sets, even in characteristic two.
For a complex matrix we can test the actual support of its kernel projection or even of **one** regularized inverse.
These tests give exact conclusions with no bound on the matrix size.
The latter test recovers the full singular law and gives the nonnegative sign for integral input.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The key use of [C2130](Yin_C_A2130_v1.md#uniform-bound) is that the subsystem size over the free group is uniform even with different group constants in each equation.
For the tests on square summable coefficients we use [C2131](Yin_C_A2131_v1.md#statement) and [C2132](Yin_C_A2132_v1.md#statement).

## Statement

Take the events of [C2128](Yin_C_A2128_v1.md#statement) in the original matching law, with quotient \(\pi:F\to G\) at size \(n\), and \(L=\lfloor c_0\log n\rfloor\).
Fix \(d,k\ge0\).
There is a constant \(\theta>0\) such that throughout these events for all sufficiently large \(n\), the following hold simultaneously for **every** \(g\in G^d\).
In particular they hold with probability tending to one.
No restriction is imposed on the lengths of the entries of \(g\).

Let \(S\) consist of all group elements calculated by at most \(k\) operations from the entries of \(g\) and the images of **all** the words in the ball of radius \(\theta L\) in \(F\).
Allow multiplication, inversion and any integer power as in C2130, with reuse of earlier outputs.
The choices of inputs, operations and exponents can be different for every element of \(S\).
No bound on expanded length is imposed.

### Simultaneous products

There is a lift \(u\in F^d\) of \(g\) such that evaluation of the same calculations on \(u\) and the original words gives a well-defined section \(\sigma:S\to F\).
In addition every product of at most three elements of \(S\) or their inverses, including the empty product, has the same equality tests against every other such product after replacing the elements by their images under \(\sigma\).
For the product test alone one may replace three by any fixed bound with a corresponding choice of \(\theta\).

Over **every** field there is no product of two nonzero scalar group-ring elements supported in \(S\) that is zero.
If the product has just one group label, each factor has just one.
This includes pairs with product the identity.
On the complex regular representation a nonzero scalar group-ring element supported in \(S\) has no nonzero square summable kernel vector supported in \(S\).

### Matrices of unrestricted finite sizes

Take a finite \(a\)-by-\(b\) matrix \(A\) over \(\mathbb CG\) supported in \(S\).
Replace its labels by their images under \(\sigma\) to obtain \(\widetilde A\) over \(\mathbb CF\).
Use left convolution, regular trace summed on matrix diagonals, and \(D_G\) the division closure of \(\mathbb CG\) in the affiliated algebra.
Put \(E=\pi_{\ker A}\), \(R(t)=(I+tA^*A)^{-1}\) and write \(\mathcal P\) for the omitted-zero logarithm.

1. If \(E\) has Fourier support in \(S\), then
   \[
                   \operatorname{rk}_G A
                      =\operatorname{rk}_F\widetilde A\in\mathbb Z .
                                                                    \tag{1}
   \]
   The relative inverse \(A^\dagger\) and its two support projections have entries in \(D_G\).
   The same conclusions hold if each finite set of nonzero Fourier positions of \(E\), together with the support of \(A\), lies in such a set \(S\), allowing a different tuple \(g\) of length \(d\) for each finite test and one resulting lift for (1).
2. Let \(K\) be generated over the rationals by the real and imaginary parts of the coefficients of \(A\).
   Suppose \(R(t)\) has Fourier support in \(S\) for **one** \(t>0\) transcendental over \(K\), or for infinitely many positive \(t\).
   Then (1) and the rationality conclusions hold and the singular laws are exactly equal, including the mass at zero.
   In particular
   \[
                       \mathcal P_G(A)=\mathcal P_F(\widetilde A)
                                           >-\infty,                 \tag{2}
   \]
   with nonnegative value for integral \(A\).
3. For integral \(A\), any measurable upper bound \(f(s)\) for
   \[
       \inf_{\operatorname{supp} Y\subseteq S}
        \left(\|Y-R(e^{2s})\|_2^2+
                e^{2s}\|A(Y-R(e^{2s}))\|_2^2\right)                 \tag{3}
   \]
   gives \(\mathcal P_G(A)\ge-\int_{\mathbb R} f(s)\,ds\).
   One can use just finitely supported \(Y\).
   A finite integral also forces (1) and the rationality conclusions.

At one transcendental \(t\), the same finite-set relaxation as in part 1 holds for the test of part 2.
In each relaxation one needs a **common** tuple for all the positions being tested across the columns, including the labels of \(A\).
The resulting lift of the labels of \(A\) can be taken from one of the finite tests.

There is an extra freedom if all labels of \(A\) use the short words alone with the indicated operation bound.
In that case \(\widetilde A\) is fixed by the original calculations and needs no arbitrary inputs.
In all three tests allow a **different tuple \(g\)** of length \(d\) in the support restriction for each column, also at each separate choice of \(t,s\) or approximating matrix.
One tuple must serve a whole column at that test.
Under this hypothesis one can make these choices separately even for each finite subset of a column support in parts 1 and 2, including at infinitely many parameters.
There is no bound on the number of columns.
These are tests for the individual matrix, with no conclusion that every kernel or regularized inverse on the sampled group has the stated kind of support.

## Argument

### All the short words as constants

Fix a product bound \(p\ge3\).
For a tuple \(g\) and a radius \(l\), take all the true equations expressing equality of two such products on its calculated set.
Consider them over \(F\) with the \(d\) entries as variables and each short word as its **actual constant** in \(F\).
The bound on operations is fixed, for example \(2p(k+2)+3\), by performing all calculations separately and multiplying one product by the inverse of the other.
All exponent choices are allowed.

By [C2130, part 1 of the uniform bound](Yin_C_A2130_v1.md#uniform-bound) a subsystem of a fixed bounded number of these equations has the same solutions over \(F\).
In particular only boundedly many short words are needed for this subsystem, uniformly in the size of the original ball.
For \(l=o(L)\), encode the selected calculations by [the ordinary equations of C2130](Yin_C_A2130_v1.md#witnesses-to-consecutive-strict-decreases).
Use [C2129 (1)](Yin_C_A2129_v1.md#statement) for these equations, retaining the selected short words.
The equations are solvable on the given data downstairs.
There are only finitely many abstract patterns, counting commutation or triviality at power steps and the choices of short input slots.
Thus they admit lifts with these short words prescribed.
All values computed upstairs are correct on the lifted inputs by the cyclic centralizer argument of C2130.
The chosen \(u\) therefore solves the selected subsystem and hence all the true equations over \(F\).
False equations cannot become true because of projection.

If no positive \(\theta\) sufficed, for each integer \(j\ge1\) take a failure at radius \(\lfloor L/j\rfloor\) at successively increasing admissible sizes in the events.
This contradicts the preceding argument along this sequence, since the ratios of the radii to \(L\) tend to zero.
Thus a fixed positive multiple works throughout a tail of the events.
Equality tests with just one output on each side show that \(\sigma\) is independent of the description of any single element, and the empty product ensures \(\sigma(e)=e\).
No common choice of lift for different \(g\) is needed.

### Products and supports

For two finite sums supported in \(S\) use the same coefficients at their lifted labels.
The product has precisely the same pattern of equal group positions and thus the same nonzero coefficients up to placement.
Use the [two-sided order of the free group from C568](Yin_C_A0568_v1.md#scope-of-the-action-hypothesis).
For any finite ordered basis the same Magnus argument sends its letters to \(1+X_j\) in integral series in noncommuting variables.
A reduced nonempty product of nonzero powers of successively different letters has a nonzero coefficient at the word taking one variable from each successive syllable, namely the product of the exponents.
No syllable can be skipped in producing that many runs.
Comparison by the first differing coefficient in degree and then lexicographic order is preserved on either side since all group images have constant term one.
For nonempty finite supports the product of the least labels and the product of the greatest labels are each attained just once.
These coefficients survive over every field and the labels are different unless both factors have singleton supports.

For square summable coefficients supported on \(S\), each column under multiplication by the lifted matrix has exactly the same collision rule by the two-factor comparison.
Thus the [site test of C2131 (1)](Yin_C_A2131_v1.md#the-closed-walks) holds on these supports.
This gives the assertion for a scalar kernel because a nonzero scalar over the free group is injective by [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
It gives part 1 by C2131 (3) and part 3 by C2131 (4)–(6), since (3) here restricts the allowed supports and hence can only increase the cost.
For part 2 choose the full expansion of \(\widetilde A^*\widetilde A\).
Each product in the test [C2132 (1)](Yin_C_A2132_v1.md#the-test-downstairs) uses at most three labels or their inverses, with the input site included.
Thus the test passes at every indicated parameter.
C2132 proves the assertions including the sign since \(\widetilde A\) retains the original coefficients.

### Finite subsets and the column choices

For the version of part 1 in which the tuple can change at each finite test, use one formal variable for the lift of each distinct label in \(A\).
Every closed walk of C2131 in a column support of \(E\) gives a group equation on these variables, by requiring its multiplier to be trivial.
The entire collection of such equations has a finite subsystem equivalent over \(F\), by [C2125, part 1](Yin_C_A2125_v1.md#statement).
Here the lengths of those walks need no bound.
Take one finite test containing all the sites traversed in that subsystem as well as the labels of \(A\).
The resulting lift of the labels solves those equations and hence all of them.
C2131 now gives (1) with this lift.
For part 2 at a single transcendental parameter do the same for the closed walks of C2132 on the columns of \(R(t)\), substituting the words for the full Gram expansion in the formal variables.
The same reasoning finds one lift passing (1) of C2132, so the entire law transfers.
If the selected subsystem is empty it suffices to cover the labels of \(A\).

When \(A\) uses only calculations on the short words, these labels have the same lifts for **every** tuple by the product assertion.
Thus each finite walk can be tested using its own tuple, with no change in any multiplier in the closed walk tests.
At infinitely many parameters the same \(\widetilde A\) is then used in C2132, as required for its polynomial exclusion.
In (3) the column supports of any one approximant satisfy the C2131 test separately, with the same lift of \(A\).
This permits both the changes of tuple and the changes of scale in that assertion.

For example, even if a fixed nonzero scalar polynomial on the original letters has a square summable kernel vector, the latter cannot be supported on a bounded number of cosets of cyclic groups, with any generators and representatives chosen after sampling, on the events for those bounds.
Indeed take these elements as additional entries and use just a power and a product.
The same obstruction holds for finite scalar zero products over the field of two elements with the first factor on the original letters.
These restrictions are compatible with the characteristic-two examples in the [original matching law](Yin_C_A2114_v1.md#inputs-and-scale), which do not give the asserted description of the second factor.

## Current assessment

[Selected decision](#decision-reviewed-calculated-supports)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:34 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common positive radius ratio and section, products over every field, the scalar kernel exclusion and (1)–(3) with the finite restrictions and separate column choices. |
| argument | [Argument](#argument) | Uniform subsystem over the free group, short coefficients, positive radius, lifting of expressions and arbitrary finite sums, all support tests, finite walk selection and examples. |
| dependency | [C2128](Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Original law and simultaneous events. |
| dependency | [C2130](Yin_C_A2130_v1.md#decision-reviewed-uniform-subsystems) | The uniform bound with different actual constants at each equation and the encoding of bounded calculations. |
| dependency | [C2129](Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | All solutions of fixed ordinary systems lifting with short inputs prescribed exactly. |
| dependency | [C568](Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) | Magnus argument for a two-sided order, reproduced for the given alphabet. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Closed walk test, kernel transport and variational estimates including the integrability criterion. |
| dependency | [C2132](Yin_C_A2132_v1.md#decision-reviewed-resolvent-support) | The full Gram expansion test and conclusions for one transcendental or infinitely many parameters. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Nonzero scalars on the free group are injective. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Equational noetherianity of the free group to select a finite subset of closed walks. |
| support | [C2114](Yin_C_A2114_v1.md#inputs-and-scale) | Context of the characteristic-two examples on the same events. |

### Decision reviewed-calculated-supports

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:40 |
| status | proved |
| reason | I accept the simultaneous lift on the whole indicated ball with arbitrary additional inputs and all the tests on infinite supports. When using separate tuples in different columns the matrix labels must already be computed on the short words alone. None of the support hypotheses is assumed for an unrestricted matrix. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common positive radius ratio and section, products over every field, the scalar kernel exclusion and (1)–(3) with the finite restrictions and separate column choices. |
| argument | [Argument](#argument) | Uniform subsystem over the free group, short coefficients, positive radius, lifting of expressions and arbitrary finite sums, all support tests, finite walk selection and examples. |
| dependency | [C2128](Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Original law and simultaneous events. |
| dependency | [C2130](Yin_C_A2130_v1.md#decision-reviewed-uniform-subsystems) | The uniform bound with different actual constants at each equation and the encoding of bounded calculations. |
| dependency | [C2129](Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | All solutions of fixed ordinary systems lifting with short inputs prescribed exactly. |
| dependency | [C568](Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) | Magnus argument for a two-sided order, reproduced for the given alphabet. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Closed walk test, kernel transport and variational estimates including the integrability criterion. |
| dependency | [C2132](Yin_C_A2132_v1.md#decision-reviewed-resolvent-support) | The full Gram expansion test and conclusions for one transcendental or infinitely many parameters. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Nonzero scalars on the free group are injective. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Equational noetherianity of the free group to select a finite subset of closed walks. |
| support | [C2114](Yin_C_A2114_v1.md#inputs-and-scale) | Context of the characteristic-two examples on the same events. |
| review | [R2102](../audits/reviews/Yin_R_A2102_v1.md#finding) | Independent review of the positive radius, every product and support assertion, including generic parameters and finite sets of positions. |
