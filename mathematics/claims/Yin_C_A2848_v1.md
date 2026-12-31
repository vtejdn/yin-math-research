---
author: Yin
---

# Rank errors of relators in arbitrary unitary tuples

The upper comparison with a locally indicable group can tolerate small positive ranks of the relator differences.
The tuples being tested can be arbitrary unitaries in a finite tracial algebra.
No trace bounds on the images of nonidentity words are needed.

I obtained the estimates on 31 December 2026 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The logarithmic comparison here concerns the tuple after **adding** the model group as an independent coordinate.
To go back to the original tuple we use just a one-sided inequality for ranks of word matrices.

## Statement

### Adding the model

Let \(V\) be a locally indicable group with generating tuple \(v\) of length \(d\).
Thus every nontrivial finitely generated subgroup maps onto the integers.
Take \(d\) arbitrary unitaries \(a_i\) in a von Neumann algebra \(D\) with a faithful normal tracial state.
Use left convolution of \(V\), product trace and sums on matrix diagonals.
Write
\[
             b_i=a_i\otimes\lambda_V(v_i),\qquad
             \alpha_R=\max_{\substack{|w|\le R\\w(v)=1}}
                                      r(w(a)-I),
\]
where \(r\) is the trace of the range projection and words may use inverses.

Fix a rectangular expression \(X(z)\) in the \(d\) letters, integers and finitely many complex parameters, using arithmetic, blocks, adjoints and relative inverses in the affiliated algebra.
For each evaluation let \(J^\pm_u\) integrate \(\min(u,\log^\pm x)\) over positive singular values omitting the kernel, with \(0<u<\infty\).
Let \(H(z)=1+\log\max(1,\|(z,\bar z)\|_\infty)+\sum_{p\in\mathcal B,\ p(z,\bar z)\ne0}|\log|p(z,\bar z)||\), with norm zero on no parameters.

1. For a computable positive integer \(C\) and computable finite list \(\mathcal B\) of nonzero integral polynomials depending only on the template, the following holds.
   For each rational \(\epsilon>0\) there are a computable positive integer \(R\) and computable rational \(\gamma>0\), independent of \(V\), such that \(\alpha_R\le\gamma\) gives
   \[
        \begin{split}
          |r(X(z,b))-r(X(z,v))|&\le\epsilon,\\
          J^+_u(X(z,b))+J^-_u(X(z,b))&\le C H(z)+u\epsilon .          \tag{1}
        \end{split}
   \]
   Here \(v\) denotes regular evaluation.
2. Take a compact marked family as in the first scope of [C2843](Yin_C_A2843_v1.md#scope-of-the-finite-tests) for C1587.
   For \(V\) in this family there are \(R,C,\mathcal B\) depending on the family and template such that **without** an accuracy test
   \[
       \begin{split}
          |r(X(z,b))-r(X(z,v))|&\le C\alpha_R,\\
          J^+_u(X(z,b))+J^-_u(X(z,b))&\le C(H(z)+u\alpha_R).          \tag{2}
       \end{split}
   \]
   The constants and lists can be computed given the effective exclusions and auxiliary group data in C2843.
   At \(\alpha_R=0\) the log estimate holds at infinity.

Each assertion holds simultaneously at all complex parameters and all indicated depths.
The family condition in part 2 concerns membership of the model, with the original local indicability assumption on \(V\) retained.

### Bounds without the added coordinate

Suppose \(X(z)=Y(z)\) is a polynomial matrix in group words with coefficients in \(\mathbb Z[z,\bar z]\).
If \(V\) satisfies [C2840 (1)](Yin_C_A2840_v1.md#comparing-with-an-independent-group-coordinate), then in the respective settings
\[
                 r(Y(z,a))\le r(Y(z,v))+\epsilon
          \quad\text{or}\quad
                 r(Y(z,a))\le r(Y(z,v))+C\alpha_R .                 \tag{3}
\]
For the first bound, with a possible increase of \(R\), it suffices that \(V\) agree through that finite length with **some** marked group having C2840 (1).
In particular this alternative holds for every \(\epsilon\) at a marked limit of such groups.
For a fixed \(V\) of this last kind and a sequence of tracial unitary tuples on which \(r(w(a)-I)\to0\) for each relator of \(V\), the positive part of the rank excess over \(V\) tends uniformly to zero in all complex parameters.
No lower rank bound or logarithmic bound on the unaugmented tuple is asserted in (3).

## Argument

### Realizing the finite comparisons

We use the finite implications in [C1588](Yin_C_A1588_v1.md#statement) for part 1 and in [C1587](Yin_C_A1587_v1.md#statement) as extended by [C2843](Yin_C_A2843_v1.md#scope-of-the-finite-tests) for part 2.
In each case take \(\delta=3/4\).
The actual realizations there were stated for group extensions.
We check the inputs to those same implications for \(b\) in \(D\bar\otimes\mathcal N(V)\), with \(V\) the quotient labels.

Use the actual ranks, equalities, relative inverses and normalized costs \(k=J_u^+/u,\ t=1/u\) on all ordinary expressions.
Words of trivial label lie in \(D\otimes1\), so kernel expressions lie in that affiliated algebra.
For each nontrivial tuple of labels choose a character of its subgroup \(U\) onto the integers.
Use the circle action given by that character on \(D\bar\otimes\mathcal N(U)\), acting trivially on \(D\).
Inclusions preserve all relative inverses and spectral measures by trace restriction, and the degree-zero algebra uses the character kernel \(W\).

Here are the needed checks for [C1582, conditions 1 through 4](Yin_C_A1582_v1.md#tables-retaining-exact-comparisons) and the extra inequalities of C1587.

* Ring and rank identities hold by the actual operations.
  For separation use orthogonality at distinct labels over \(D\), or distinct degrees over \(D\bar\otimes\mathcal N(W)\).
  Right normalization by the inverse square root on the support of the sum of the squares works as in [C1582](Yin_C_A1582_v1.md#filling-a-table-from-a-group).
  The normalized terms are bounded and the trace of the squared absolute value of their sum is the trace of that support.
* The [cyclic compression proof of C1438 (2)](Yin_C_A1438_v1.md#a-finite-compression-in-a-cyclic-quotient) applies on adjoining the fixed tensor factor \(D\).
  Indeed each level of the right multiplication calculation on rows is a left copy of the degree-zero algebra in its trace Hilbert space.
  The diagonal compression of a global right multiplication projection has the same trace in every such copy, by translation of the group coordinate.
  Thus on inputs at \(P\) and outputs at \(P+S\) the two bounds from containment of the kernel and range are unchanged.
  Removal of the excess outputs has the same dimension cost.
  Lifts \(w(b)\) differ from pure group lifts by coefficient unitaries, giving invertible block changes on the two sides.
  The common right normalization of the homogeneous components to bounded operators in that argument lies in the degree-zero algebra and preserves ranks of the full and compressed matrices.
  A trivial tuple needs no nonzero direction.
* The arithmetic and rank perturbation bounds for costs and the shifted calculation rule hold by [C1585](Yin_C_A1585_v1.md#statement), including on corners by kernel projections.
  For the kernel expression bound (6) in C1587 use the [graph argument in C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
  Its equations for a relative inverse specify the initial support and the projected output by multiplication and adjoint on affiliated columns, valid over \(D\).
  Coordinate selection from the graph equations on their kernel gives the graph projection as range support.
  The support comparisons, polar decomposition and spectral subspace inequalities of that proof use only the finite trace.
  Thus the two tail bounds hold for the same word presentations evaluated on the coefficient unitaries, giving (6) by integration.
  The rank differences for the graph presentations of the used expressions likewise follow by adjoining output rows on these same modules.

This verifies the realization apart from the stated tests and accuracy conditions.
For part 2 the additional tables are realized by further independent groups as in [C2843](Yin_C_A2843_v1.md#tables-with-additional-coordinates).
At every step the preceding algebra can be the coefficient algebra in the checks just made.
The independent group inequality is valid with these coefficients and the old expressions keep their ranks.
Thus no new tests are required.

### Comparing with scalar kernel words

For a fixed finite list of kernel tests, choose \(R\) to include the lengths of all displayed words.
Which tests are used depends only on \(V\).
In a used matrix \(T\) replace each word by one to get \(T_0\).
For \(b\) the rank of the difference from \(T_0\) is at most \(k_T\alpha_R\), where \(k_T\) counts the terms in all its entries, by subadditivity.
For the tuple \(v\) all used matrices are already the scalar matrices \(T_0\).
Consequently for any used pair from the finite lists the rank increment differs from the common scalar increment by at most \(M\alpha_R\), for a computable common integer \(M\ge1\).
This holds for every specialization, since multiplying a term by any scalar does not increase its rank.

Use \(e=M\alpha_R\) for the comparison at \(b\), and zero at \(v\).
For \(e<1/4\) each designated increment is either at most \(e\) or at least \(3/4\), and **every** comparison of a used increment to \(e\) agrees with comparison of its scalar value to zero.
Here \(M\) includes all pairs used for selection, and we take \(e\) also below the fixed positive thresholds of the rule.
The quotient answers are identical.
Thus the same integer is selected in both evaluations, since for \(\delta>1/2\) no rank values after these comparisons are needed for that integer.

On each used logarithmic test,
\[
                 J^-_u(T)\le J^-_u(T_0)+2u k_T\alpha_R .              \tag{4}
\]
Indeed changing by rank \(q\) changes each spectral count on an interval starting at zero by at most \(q\) by subspace intersection.
Removing the kernel subtracts another count differing by at most \(q\).
Integrate over the logarithmic depths.
The scalar bound \(J^-_u(T_0)\le C_T H(z)\) follows as in [C2830](Yin_C_A2830_v1.md#choosing-integral-tests), taking all the formally nonzero minors in these logarithmic tests.
At positive rank the product of the positive singular values dominates the absolute value of each nonvanishing full-rank minor.
The positive logarithms are bounded by the polynomial norm estimate.
At rank zero both integrals vanish.

### Constants

For part 1 let \(C_0\ge1\) be the constant of C1588 (2).
Given \(\epsilon\), apply C1588 (3) at a rational \(\xi>0\) with \(2C_0\xi<\min(\epsilon/2,1/2)\).
Use its enlarged finite rank list and the original fixed logarithmic list.
The latter determines the polynomials in \(H\) and a common bound \(K\ge1\) for the sum of the \(2k_T\) in (4), independently of \(\epsilon\).
Choose \(\gamma>0\) rational so small that for \(\alpha_R\le\gamma\) the chosen \(e\) is below the thresholds above, at most \(\xi\), and meets the accuracy threshold for C1588 (3).
Require also \(C_0 K\gamma\le\epsilon/2\).
The auxiliary increment in C1588 is less than \(\xi\), both at \(b\) and at \(v\).
At \(v\) the rank is integral by [C2835](Yin_C_A2835_v1.md#tests-around-integers), using \(V\) as its own model.
Since the selected integer is within \(C_0\xi<1/2\), it equals that rank.
C1588 at \(b\) now gives the rank error at most \(2C_0\xi\) and, using (4), the claimed logarithmic bound with coefficient of \(u\) at most \(C_0(2\xi+K\gamma)\).
The remaining constant and scalar polynomial list do not change with the rank accuracy.

In part 2 the zero-error selection at \(v\) gives the rank exactly by C1587 (2).
At \(b\), using (4) and the fixed lists in the same comparison gives (2) whenever \(\alpha_R\) is below a fixed positive threshold.
Above that threshold use the input width to bound the rank difference and \(u\) times that width to bound the sum of the clipped integrals.
Increase \(C\) accordingly.
At zero error use monotone convergence off the kernel.
All choices use the finite data of the specified comparisons and elementary polynomial bounds.

### Returning to \(a\)

For a polynomial matrix, [C2840 (1)](Yin_C_A2840_v1.md#comparing-with-an-independent-group-coordinate) gives \(r(Y(z,a))\le r(Y(z,b))\) directly, taking each matrix of evaluated coefficients times the word on \(a\) as one summand.
The statements of (3) follow.

For the last alternative in part 1 enlarge \(R\) to include the computable length in C2835 for \(Y\).
Use any matching group with C2840 (1) instead of \(V\).
It is locally indicable by [C2845](Yin_C_A2845_v1.md#two-comparisons).
The rank rule of C2835 gives equal ranks in the two regular models for every specialization, since the finite word tests agree.
The extra terms in the maximum defining \(\alpha_R\) can only strengthen the hypothesis and the relators tested are identical on that ball.
This proves the alternative.
For a fixed limit and a fixed accuracy, all the finitely many relator rank errors tend to zero, giving the asserted uniform convergence of the positive excess.

## Current assessment

[Selected decision](#decision-reviewed-tracial-relators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T23:38 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform rank and clipped logarithm bounds on the independent product, linear error on the indicated family, and one-sided rank bounds for unitary tuples. |
| argument | [Argument](#argument) | Realization of the finite schemes on tracial coefficients, rank perturbation of relator tests, selection of integers and scalar minor bounds. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | Arbitrary accuracy with fixed logarithmic tests and integer selection. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Linear-error rule, comparisons and normalized costs. |
| dependency | [C2843](Yin_C_A2843_v1.md#decision-reviewed-auxiliary-tables) | Enlarged quotient scope and auxiliary table requirements. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Finite conditions, realization and rank formula by the graph equations. |
| dependency | [C1438](Yin_C_A1438_v1.md#decision-reviewed-moving-corners) | Finite cyclic compression and the change of lifts. |
| dependency | [C1585](Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Rank perturbation of costs and circle calculation in corners. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph equations and support comparison for both tails. |
| dependency | [C2830](Yin_C_A2830_v1.md#decision-reviewed-local-quotient-tests) | Scalar minor estimates for the logarithmic tests. |
| dependency | [C2835](Yin_C_A2835_v1.md#decision-reviewed-one-sided-effective-test) | Rank rule at locally indicable models. |
| dependency | [C2840](Yin_C_A2840_v1.md#decision-reviewed-finite-relations) | Inequality for independent coefficients. |
| dependency | [C2845](Yin_C_A2845_v1.md#decision-reviewed-amenable-quotients) | Local indicability from that inequality. |

### Decision reviewed-tracial-relators

| Field | Value |
| --- | --- |
| date | 2026-12-31T23:42 |
| status | proved |
| reason | R2837 checks realization on the tracial coefficient algebra and the common integer selected by the binary rank comparisons, with all constants in the stated order. The upper bound before adding the independent coordinate is restricted to polynomial matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform rank and clipped logarithm bounds on the independent product, linear error on the indicated family, and one-sided rank bounds for unitary tuples. |
| argument | [Argument](#argument) | Realization of the finite schemes on tracial coefficients, rank perturbation of relator tests, selection of integers and scalar minor bounds. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | Arbitrary accuracy with fixed logarithmic tests and integer selection. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Linear-error rule, comparisons and normalized costs. |
| dependency | [C2843](Yin_C_A2843_v1.md#decision-reviewed-auxiliary-tables) | Enlarged quotient scope and auxiliary table requirements. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Finite conditions, realization and rank formula by the graph equations. |
| dependency | [C1438](Yin_C_A1438_v1.md#decision-reviewed-moving-corners) | Finite cyclic compression and the change of lifts. |
| dependency | [C1585](Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Rank perturbation of costs and circle calculation in corners. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph equations and support comparison for both tails. |
| dependency | [C2830](Yin_C_A2830_v1.md#decision-reviewed-local-quotient-tests) | Scalar minor estimates for the logarithmic tests. |
| dependency | [C2835](Yin_C_A2835_v1.md#decision-reviewed-one-sided-effective-test) | Rank rule at locally indicable models. |
| dependency | [C2840](Yin_C_A2840_v1.md#decision-reviewed-finite-relations) | Inequality for independent coefficients. |
| dependency | [C2845](Yin_C_A2845_v1.md#decision-reviewed-amenable-quotients) | Local indicability from that inequality. |
| review | [R2837](../audits/reviews/Yin_R_A2837_v1.md#finding) | Independent review of the statement and argument, using the specified inputs and their indicated passages. |
