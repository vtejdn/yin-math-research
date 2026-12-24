---
author: Yin
---

# Uniform powers through free products over a finite-dimensional algebra

In a free stack the trials attaining the largest deficit can move with the threshold, and the rank of a single measurement on them can drop.
Taking a minimum of lower semicontinuous estimates for the upper counts handles these two issues together.
The resulting power estimate can be used again in a subsequent free product.

I obtained the transfer on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [C1613](Yin_C_A1613_v1.md#a-base-of-finite-dimension) with [C1750](Yin_C_A1750_v1.md#statement).

## Statement

### Input estimates

Use a nonempty family of tuples \(x\) of the same length in finite von Neumann algebras with faithful normal tracial states and a common known norm bound on all entries.
For a fixed finite rectangular matrix of words with scalar coefficients
\[
                            A(u,x)=\sum_j u_j A_j(x)
\]
each \(A_j\) is a matrix unit times a word in the tuple and its adjoints, including the empty word.
Use arbitrary complex parameters \(u_j\), identified with pairs of real variables.
Allow repeated words and use the summed trace convention for \(r_t\) and \(r\) of [C1750](Yin_C_A1750_v1.md#statement).

The input assumption for each such list is a partition of the family into finitely many nonempty parts on each of which the following data are available.

* The rank is a finite-valued semialgebraic function \(\rho(u)\) independent of the member of that part.
* There is a nonnegative lower semicontinuous semialgebraic \(R(u,t)\) with \(R(u,0)=\rho(u)\) and \(R(u,t)\le r_t(A(u,x))\) for all \(t\ge0\) on that part.

The partition may depend on the list.
Equivalently one may give the rank and a uniform bound of [C1750 (2)](Yin_C_A1750_v1.md#statement) there, using the norm bound to control changes of coefficients.
One may freely restrict to smaller nonempty subfamilies.
Polynomial dependence on real parameters with real algebraic constants can be used in the estimates by substitution in the coefficient slots.

### Transfer

Take finitely many such families, each tuple including matrix units for the same unital finite-dimensional algebra
\[
                         \mathcal B=\bigoplus_j M_{b_j}(\mathbb C)
\]
with a fixed faithful tracial state.
In each common realization require that the copies of \(\mathcal B\) coincide with matching matrix units and that the generated algebras are free over \(\mathcal B\) for the trace preserving expectation.
In the scalar case no actual unit needs to be listed.
Use any nonempty family of such joint realizations.

The combined tuples satisfy the input estimates for every list.
The partition required for a list uses only a finite refinement by partitions for specified lists in the individual families.
All estimates can be computed given the input estimates with real algebraic data, algebraic norm bounds and algebraic block trace weights.
If a part of the refinement is empty no assertion is required on it and unused parts may be retained by the algorithm.
If all factor ranks and the traces of the minimal base projections belong to \(D^{-1}\mathbb Z\) with \(D\) a fixed positive integer, all output ranks belong to the same group.

In particular, on each resulting part and for every fixed matrix of words the positive small singular mass is bounded by a constant times a positive power, uniformly on any compact set of scalar coefficients of constant **output** rank.
The exponent does not depend on that compact set.
For effectiveness one only needs data for the individual families and the specified inputs, without information on which subspaces attain a maximum.
There is no requirement of constant ranks for individual measurements on the trial subspaces.

## Argument

### A stack and its lower bound

Let \(Z\) be a vertical stack of \(m\ge2\) matrices \(Y_i\) acting on \(N\ge1\) common input coordinates.
Each measurement uses only the \(i\)-th tuple with coefficients polynomial in scalar parameters \(u\) in real coordinates.
A zero measurement in a copy of the base can be appended if there is only one factor.
Matrix amplification preserves freeness over the amplified base by expanding each centered entry, so the Grams are free over \(M_N(\mathcal B)\).
Put
\[
           b=N\sum_j b_j,\qquad
           B(u)=2N(1+m(1+M(u))),
\]
where \(M(u)\) is a continuous semialgebraic upper bound for the norms of the measurements.
It can be taken from the sum of absolute coefficients times the bounds for their words.

Let \(\mathcal W\) consist of all projections in \(M_N(\mathcal B)\).
It is a compact semialgebraic set in the coordinates of the matrix units, and its trace function \(\mathrm t W\) is linear with finite range on that set.
For each \(i\) use the input data for \(Y_i W\) with these coordinates treated as additional scalar parameters.
This is legitimate since right multiplication by each base matrix unit just appends a letter.
Fix one part of the resulting common refinement and write \(R_i(u,W,t)\) for these estimates.

For \(0\le q<1\) put
\[
    L(u,q)=\min_{W\in\mathcal W}
                \left(N-\mathrm t W+\sum_{i=1}^m R_i(u,W,q)\right).
\]
The minimum is attained by compactness and lower semicontinuity.
It is lower semicontinuous in \(u,q\) by choosing minimizers along a converging sequence of parameters and extracting a converging subsequence of those projections along a liminf.
It is semialgebraic by [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients).
At zero its range is finite by the finite ranges of all the summands.

Every selfadjoint matrix over the amplified base has at most \(b\) distinct spectral values.
Thus [C1613 (2)](Yin_C_A1613_v1.md#a-base-of-finite-dimension), subtracting the low count from \(N\), gives
\[
         r_{q^{2b+2}}(Z)\ge L(u,q)-B(u)q\quad(0<q<1),
                        \qquad r(Z)=L(u,0).                          \tag{1}
\]
The rank equality uses the exact zero threshold part of that result and \(R_i(u,W,0)=r(Y_iW)\).
The displayed minimum is taken over all projections, allowing any dimension pattern in the blocks.
For \(0\le t<1\) take the larger of zero and the right side of the inequality with \(q=t^{1/(2b+2)}\).
For \(t\ge1\) take zero.
This is the desired lower semicontinuous \(R_Z\), including at one by nonnegativity.
The rank formula proves the denominator assertion for the stack.

### Auxiliary equations for arbitrary products

For a target matrix \(A(u,x)\) on \(n\) inputs form a separate chain of variables for each nonempty word in each position.
Begin with the indicated original input coordinate.
For each letter read from right to left introduce an output variable for this step and the equation that it equals this letter times the preceding variable.
Assign this equation to the factor containing that letter.
Add the scalar linear output equations summing the final coordinates with their coefficients and any constant terms, assigning these rows to one factor.
This gives a stack as above with \(N\) equal to \(n\) plus the number of auxiliary variables.

For any input vector \(\xi\), successive multiplication gives its unique extension \(J\xi\) satisfying the chain equations.
The map \(J\) is bounded in each realization and bounded below by one since the original coordinates are included.
Its image is closed and polar decomposition preserves the dimensions of all input projection spaces transported by \(J\).
Moreover
\[
                  \|ZJ\xi\|=\|A\xi\|,\qquad \ker Z=J(\ker A).
\]
On the spectral space of \(|A|\) through \(t\), the extended vectors therefore satisfy \(\|ZJ\xi\|\le t\|J\xi\|\).
Comparison of dimensions with the upper spectral space of \(|Z|\) gives
\[
                 r_t(A)\ge r_t(Z)-(N-n),\qquad r(A)=r(Z)-(N-n).
\]
Consequently \(\max(0,R_Z-(N-n))\) is an admissible lower bound with equality at zero for \(A\).
All lists, including those for multiplication by \(W\), were fixed before making any specialization.
Trivial zero input or output sizes just use the zero function.

Finally for a list of words one may bound \(\|A(u,x)-A(v,x)\|\) by a fixed constant times \(\sum_j|u_j-v_j|\) from the common norm bound.
[C1750](Yin_C_A1750_v1.md#statement) now gives the stated uniform powers and the conversions between inputs.
Only the supplied algebraic operations, scalar real elimination and the indicated power searches are used.

## Current assessment

[Selected decision](#decision-reviewed-free-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:23 |
| status | open |
| reason | Uniformity at rank changes in individual trials and the transfer for word matrices await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer of the rank and lower singular count estimates through a free product over a fixed finite-dimensional algebra, including denominators, uniformity and effectivity. |
| argument | [Argument](#argument) | Minimization over base projections, the finite spectrum estimate for a stack, and exact preservation of nullity by chain equations. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Estimate (2) and exact zero-threshold formula for a finite-dimensional base. |
| dependency | [C1750](Yin_C_A1750_v1.md#decision-initial) | Conversion between lower counts and weighted powers, including compact sets of constant rank. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective minimization on the compact semialgebraic set of base projections. |

### Decision reviewed-free-products

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:26 |
| status | proved |
| reason | I accept the transfer. R1711 verified the compact minimum, matrix amplification and graph comparison, and C1750 has been accepted after R1710. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer of the rank and lower singular count estimates through a free product over a fixed finite-dimensional algebra, including denominators, uniformity and effectivity. |
| argument | [Argument](#argument) | Minimization over base projections, the finite spectrum estimate for a stack, and exact preservation of nullity by chain equations. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Estimate (2) and exact zero-threshold formula for a finite-dimensional base. |
| dependency | [C1750](Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Conversion between lower counts and weighted powers, including compact sets of constant rank. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective minimization on the compact semialgebraic set of base projections. |
| review | [R1711](../audits/reviews/Yin_R_A1711_v1.md#finding) | Independent inspection of the transfer, uniformity in the measurement ranks, denominators and effectivity. |
