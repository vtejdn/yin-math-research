---
author: Yin
---

# Finite rank tests for logarithmic estimates on arbitrary marked groups

The fixed logarithmic comparison below does not require a rank hypothesis on the whole group.
It allows a prescribed loss of spectral mass with finite rank tests on a subgroup with finite abelianization.
There is also an exact version.
One can determine the radius for its tests using only the smallest positive increment in a **fixed** finite list of one-row rank tests on the input group.
The list is chosen before any radius or accuracy used to make this last error disappear.

I developed this argument on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [the one-row test of C1588](Yin_C_A1588_v1.md#two-lists) with [finite realization from C1591](Yin_C_A1591_v1.md#realizing-a-finite-part-of-the-labels-and-degrees).
Compare [C1592](Yin_C_A1592_v1.md#statement) for a radius independent of the marking under its global assumptions.

## Statement

### Two finite lists independent of the accuracy

Use the marking \(G=\langle s\rangle\) of length \(d\), the ball \(W_l\), the flagged words \(L_l\), the subgroup \(P_l\) and a fixed expression \(X\) of [C1591](Yin_C_A1591_v1.md#subgroups-in-word-balls).
There is no nilpotence assumption.
Use arbitrary discrete groups, arbitrary complex values of the parameters \(z\), ordinary ranks \(r\) and the [clipped integrals \(J_u^\pm\) of C1585](Yin_C_A1585_v1.md#two-evaluations-of-an-expression), with sum traces and zero omitted.
Word matrices use coefficients in \(\mathbb Z[z,\bar z]\).

Fix a positive integer \(D\) and write \(\operatorname{dist}_D\) for distance to \(D^{-1}\mathbb Z\).
From \(d,X,D\) compute a positive integer \(C\), a finite list \(\mathcal T\) of word matrices and a finite list \(\mathcal A\) of pairs of word matrices \((Y,Z)\), where \(Z\) is obtained from \(Y\) by adding one row.
Put
\[
           \sigma=\min\big(\{1\}\cup
               \{r(Z)-r(Y):(Y,Z)\in\mathcal A,\ r(Z)>r(Y)\}\big), \tag{1}
\]
where the second set consists of the strictly positive differences at the given marking and parameters.
Use all the pairs in (1), with no subgroup restriction.

Given any rational \(0<\eta<1\), compute a radius \(l\), a finite list \(\mathcal R\) of word matrices and a rational \(\alpha>0\).
Use a test from \(\mathcal R\) or \(\mathcal T\) when all words in its presentation belong to \(L_l\).
Thus these tests are evaluated on the single subgroup \(P_l\) of finite abelianization.
If
\[
                 \operatorname{dist}_D(r(R))\le\alpha
                                   \quad(R\in\mathcal R\ {\rm used}), \tag{2}
\]
then
\[
 \boxed{\begin{split}
        \operatorname{dist}_D(r(X))&<\eta,\\
        J^+_u(X)+J^-_u(X)&\le
           C\left(1+\sum_{T\in\mathcal T\ {\rm used}}J^-_u(T)\right)
                                +\eta u\qquad (0<u<\infty).
 \end{split}}                                                       \tag{3}
\]
The rule giving these data does not use (1).
Only the selection by \(L_l\) among the fixed logarithmic tests can depend on the accuracy.
In particular removing up to \(\eta\) units of the largest absolute logarithms gives the bound by the first term at infinity.

### An exact conclusion with a radius chosen from one-row tests

When \(\eta\le\sigma\) one can replace \(\eta\) on the right in both estimates of (3) by
\[
           C\beta,\qquad
           \beta=\max\big(\{0\}\cup
              \{\operatorname{dist}_D(r(R)): R\in\mathcal R\ {\rm used}\}\big),
\]
using a non-strict bound in the rank estimate.
In particular exact agreement on these finitely many ranks yields
\[
    r(X)\in D^{-1}\mathbb Z,\qquad
    J^+_u(X)+J^-_u(X)\le
              C\left(1+\sum_{T\in\mathcal T\ {\rm used}}J^-_u(T)\right)
                                      \quad(0<u\le\infty).           \tag{4}
\]
The rule can also supply \(r(X)\) as an integer linear combination of the used ranks and one when \(\beta=0\) and \(\eta\le\sigma\).
It uses the subgroup flags and exact rank comparisons on the used tests.
For \(D=1\) on these exact inputs it can supply entry formulas for \(X\) using only scalar inversions of units, arithmetic and adjoints.
A rational positive lower bound for \(\sigma\) suffices to choose the radius.
No ability to compute such a bound from an arbitrary group presentation is asserted.

Thus if a sequence of markings has exact grid agreement eventually on the used rank lists for every fixed \(\eta\), but grid failure on \(X\) at every site, one fixed pair from \(\mathcal A\) has strictly positive increment tending to zero on a subsequence.
The same conclusion holds if at every site and every \(l\) the integral bound in (4) fails at some depth, using the fixed list \(\mathcal T\) and the words \(L_l\).
For this assertion at a smaller \(l\) a word outside \(W_l\) is not in \(L_l\).
The positive increment is the trace of a scalar projection given by a fixed regular expression.
This obstruction can be read on the original group even for torsion-free markings.

## Argument

### Finite implications without assuming a global quotient

Use the proof of [C1588](Yin_C_A1588_v1.md#what-the-kernel-already-determines) with \(\delta=1/(2D)\) and one modification.
In the ordered tables [of C1587](Yin_C_A1587_v1.md#ranks-and-upper-integrals-in-one-ordered-space), omit the quantitative separation condition for distinct labels of the quotient, retaining it at distinct degrees of every tuple.
For \(D=1\) instead use \(\delta=3/4\) to retain the entry formulas.

We justify the same finite implications in this modified system.
In the first space of C1588 pass to the quotient by zero standard rank.
The resulting real rank is faithful, the kernel expression ring there has gap \(\delta\), and the degree comparisons descend by taking standard parts.
In particular the shortest relation argument of [C1591](Yin_C_A1591_v1.md#finite-requirements-on-quotient-labels) gives independence over the kernel ring at distinct labels.
Indeed multiply on the right to put one of the labels at the identity, take the tuple of translated words and group by degree.
A coefficient on a degree class may use expressions over the trivial labels and words of degree zero, which have representatives of that form before taking the quotient.
Separation at distinct degrees forces all these coefficients to vanish, contradicting minimality since at least two classes occur.
All subsequent steps through [C1588 (5)–(7)](Yin_C_A1588_v1.md#what-the-kernel-already-determines) now use just the retained conditions.
In particular the orbit division rings are determined over the crossed product by maximality on subgroups and Hughes uniqueness.
In the second space of C1588 the quotient by ranks bounded by a multiple of the second error is the same ring as the standard rank quotient by the alternatives there.
It already has the required independence.
Thus the [logarithmic estimate and selection there](Yin_C_A1588_v1.md#allowing-an-additional-error) go through, using degree separation and the circle estimates in each division corner.

Use [the finite extraction with one row in C1588](Yin_C_A1588_v1.md#one-row-on-the-whole-group) on these two modified spaces.
This gives a constant \(C_0\ge1\), a fixed list \(\mathcal T\), a fixed selection rule with finitely many possible pairs \(\mathcal A\), and formulas \(f\) with sum of absolute coefficients at most some integer \(M\).
The selected \(f\) is an integer linear combination of ranks on valid word matrices and one.
The fixed data give
\[
 \begin{split}
        |r(X)-f|&\le C_0(e+q),\\
        J^+_u(X)+J^-_u(X)&\le
           C_0\left(1+\sum_{T\ {\rm valid}}J^-_u(T)+u(e+q)\right)
 \end{split}                                                        \tag{5}
\]
on the required finite comparisons, where \(q\) is the selected rank increment on the whole group.
Here validity uses the assigned trivial labels, which will imply use in our lists.
For \(D=1\) keep the simultaneous entry and inversion defect estimates in that selection.
For each rational \(\xi>0\) the extra finite requirements and a positive tolerance \(\varepsilon_\xi\) give \(q<\xi\) when \(0\le e\le\varepsilon_\xi\) and on all designated valid kernel pairs
\[
                        r(B)-r(A)\in[0,e]\cup[\delta,\infty).        \tag{6}
\]
This notation uses an appended block of rows in \(B\).
The pairs represent scalar expression ranks by the graph construction there.
All lists and the required finite portions of the table conditions are computable by the same finite searches.

### Choosing the radius and accuracy

Take \(C=2C_0+M+1\), \(\xi=\eta/(3C)\).
Include in \(\mathcal R\) both matrices of every required pair and every word matrix whose rank can enter \(f\) or any selection comparison.
Take rational \(\alpha>0\) with
\[
           2\alpha\le\varepsilon_\xi,\qquad
           2\alpha<1/D-\delta,\qquad C\alpha<\eta/3 .
\]
Use [the finite realization of C1591](Yin_C_A1591_v1.md#realizing-a-finite-part-of-the-labels-and-degrees) starting at zero, including all the validity checks, and take \(l\) to be its computable upper radius enlarged to include all displayed test words.
Every valid word is in \(L_j\) for the chosen \(j\le l\).
Thus the valid tests are used, and on (2) we can take \(e=2\beta\).
Indeed each required difference lies within \(2\beta\) of the grid and is nonnegative.
If it is below \(\delta\), only zero on the grid is possible within this tolerance.
This proves (6).

To fill the remaining finite conditions use the actual ranks, operations and costs with the original trace.
For the tuple comparisons the chosen cyclic maps on \(\langle P_j,v(s)\rangle\) kill \(P_j\).
Hence all required degree, graph, compression and circle comparisons hold just as in [C1592](Yin_C_A1592_v1.md#fixing-central-projections-before-the-tuple-directions) with the single part one.
This uses no global gap since only (6) is required on the original kernel ranks.
The additional whole-group alternatives needed for the second space are furnished by the selection of \(q\) and its proof in C1588.
All other conditions involve only finitely many quotient comparisons.
In particular no assumption that \(P_j\) is normal is used.

The selected \(f\) is within \(M\beta\) of the grid, so (5) with \(q<\xi\) proves (3), enlarging the valid sum to all used tests.
The [trimming identity of C1587](Yin_C_A1587_v1.md#deducing-the-two-variants) gives the mass assertion.
When \(\eta\le\sigma\), the strict inequality \(q<\xi<\sigma\) forces \(q=0\) by (1).
Now (5) gives the stated \(C\beta\) bounds, and at \(\beta=0\) we obtain (4) by monotone convergence, the rank formula and the entry formulas when applicable.
All selections are based on flags and comparisons of ranks on valid tests, which are included among the used tests.
The extra comparison with \(\sigma\) is needed only for the guarantee of exactness.

If \(\sigma\) did not tend to zero in either sequence assertion, some subsequence would have a common positive rational lower bound.
Taking a fixed \(\eta\) no larger than this bound gives (4) eventually, a contradiction.
For a further subsequence one fixed pair realizes the positive minimum below one.
Writing the added row as \(a\), the difference is the trace of the scalar left support of \(a(I-Y^\dagger Y)\), by [the support computation of C1590](Yin_C_A1590_v1.md#consequences-of-the-gap).
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-one-row-radius)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T06:10 |
| status | open |
| reason | The two modified spaces, the order of finite choices and the two sequence conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two fixed lists, approximate and exact comparisons, entry formulas and the obstruction for sequences. |
| argument | [Argument](#argument) | Removing the label comparison from both spaces, finite realization, tolerance choices and exactness from positive increments. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Ordered rank and cost requirements, graph comparisons and trimming. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | The two spaces, rank gap and uniqueness, finite extraction and the single added row. |
| dependency | [C1591](Yin_C_A1591_v1.md#decision-reviewed-central-word-ball) | The shortest relation argument and finite label and degree realization with flags. |
| dependency | [C1592](Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) | Arithmetic, rank and cost checks for the original trace. |
| dependency | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Left support computing the rank increment. |

### Decision reviewed-one-row-radius

| Field | Value |
| --- | --- |
| date | 2026-12-24T06:14 |
| status | proved |
| reason | I accept the proof. Separation at tuple degrees suffices to obtain independence in each quotient used for selection. This fixes the possible one-row increments before the tolerance and its radius are chosen, so a lower bound for their positive values eliminates the extra loss. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two fixed lists, approximate and exact comparisons, entry formulas and the obstruction for sequences. |
| argument | [Argument](#argument) | Removing the label comparison from both spaces, finite realization, tolerance choices and exactness from positive increments. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Ordered rank and cost requirements, graph comparisons and trimming. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | The two spaces, rank gap and uniqueness, finite extraction and the single added row. |
| dependency | [C1591](Yin_C_A1591_v1.md#decision-reviewed-central-word-ball) | The shortest relation argument and finite label and degree realization with flags. |
| dependency | [C1592](Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) | Arithmetic, rank and cost checks for the original trace. |
| dependency | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Left support computing the rank increment. |
| review | [R1553](../audits/reviews/Yin_R_A1553_v1.md#finding) | Independent inspection of both spaces, the selection and realization, the errors and the two sequence conclusions. |
