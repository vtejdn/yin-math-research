---
author: Yin
---

# First-power comparisons with predictions described by a sublinear number of parameters

<a id="statement"></a>
## Enlarging the predictions

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the first-power comparison](Yin_C_F0766_v1.md#statement) under its physical hypotheses with arbitrary strict flags.
Fix its bounds for the solution stacks, prescribed tolerances and forces, with \(h=(\log n)^3\).
For a nonzero prediction use its deterministic unit phase lists \((p_i)\).
We change the prediction in (7) of that comparison as follows, writing \(J_0\) for the observed sites.
Require the existence of a single admissible vector \(z\) satisfying
\[
        \left\|(s_i(I)+p_i y'_i(I)-z_i)_{i\in J_0}\right\|\le\theta ,
                     \qquad \theta>0 .                               \tag{1}
\]
For each prescribed choice in a menu of size \(\exp(O(n))\), let
\[
                   z_i=\frac{N_i(w)}{D_i(w)},\qquad i\in J_0,\qquad
                   D_i(w)\ne0 .                                      \tag{2}
\]
The following conditions apply.

* Use at most \(k_n=o(n)\) complex coordinates in \(w\).
  The vector \(w\) may be chosen at the tested point, with no bound on its size.
  Allow conjugate coordinates as well, keeping their independent copies in the counts.
* The degrees of \(N_i,D_i\) are bounded by a fixed constant for the entire menu.
  The coefficients, for each fixed choice, use only independent specifications and the incident records of a prescribed set of \(o(n)\) sites under the [exposure rule for the original menu](Yin_C_F0755_v1.md#menu).
  For each such set the permitted menu may itself be specified by those data.
  Allow a further fixed number of channel parameters and their conjugates as in the original comparison, with coefficients rational of degree polynomial in \(n\) in these fixed parameters on the usual rank strata.
  All sublinear sizes admit prescribed deterministic upper schedules.
* A choice of the observed set may be included in the menu.
  Neither \(N_i,D_i\) nor the parameters need to agree across different tests.
  No restriction on values off \(J_0\) is needed.

Then [all three site relations (9)](Yin_C_F0766_v1.md#first) follow with the same simultaneous probability and linear precision conclusions.
The missed observation fraction can still be chosen before the fixed exponential rate of the menu and the fixed degree bound in (2).
The conclusion for zero prediction and a list from one additional incident site is unchanged.
The same enlargement works in [the weighted direction conclusion](Yin_C_F0772_v1.md#statement), retaining its precise restrictions on exceptional roots and terminal sites.
The algebra of the prediction count was obtained by a development agent for Yin on 2026-12-27.

<a id="argument"></a>
## Exact equations for the predicted coordinates

Normalize the error by scaling both measured rows if needed.
In the intermediate count one can add a single scalar factor multiplying all numerators in (2), so common scaling presents no restriction.
After choosing a witness in (1), introduce variables \(a_i\) for the predicted coordinates.
Impose
\[
                  D_i(w) a_i-N_i(w)=0,\qquad i\in J_0 .              \tag{3}
\]
At every retained point the matrix of differentials in just the \(a_i\)'s is invertible, by the nonzero denominators.
Use only these witnesses when bounding the rank of the restrictions of polynomials.
If conjugate coordinates are involved, count their copies as independent complex variables during the rank calculation.
Conjugation at actual points can only restrict that set of evaluations.
All equations used on the measured rows involve \(a_i\) linearly before elimination.
Right sides involving the other fixed parameters can be cleared by a polynomial of degree polynomial in \(n\) on each fixed stratum.
There is no need to take a product of the \(D_i(w)\)'s or a reciprocal norm bound for any of them.

<a id="sources"></a>
## The two variations at a prescribed input site

Use the proof of [the first-power transfer with missing observations](Yin_C_F0766_v1.md#steps).
We give the changes, including the point at which the prediction is removed.

In the [one-sided source variation](Yin_C_F0631_v1.md#transport) for the second power, form \(\mathcal L_H\) and its orthogonal complement projection \(E_H\) with the missed coordinate axes, **without** adjoining a space of predictions.
Use \(\mathcal L_H\) on the primed system of the [second-power argument](Yin_C_F0688_v1.md#second), keeping the full measurement on the source sites as in that proof.
Extend \(a\) by zero off \(J_0\).
The tested inequality on the unprimed list after this projection is
\[
                  \|E_H((s_i(I))_i-a)\|\le\theta .                    \tag{4}
\]
Indeed on the complement of the missed sites (1) holds and the other observed list belongs to \(\mathcal L_H\).
This space has the same rank bound from the full observed inverse plus the charged missing axes as in the cited proof.
Its defining linear equations use no variables from \(w,a\).

When exact scalar equations are obtained by changing the old unprimed columns, hold both \(w\) and \(a\) fixed.
The linear map to the residuals of the newly imposed rows in (4) has exactly the original derivative in these columns.
In particular its test on the source variations is still the projected map \(E_H s_l G_2\), with the original prescribed support restrictions.
The singular directions and the subsequent selection of independent rows use the same thresholds.
The correction of those residuals is unchanged since the initial bound is on the difference in (4) and the prediction is held fixed.
The old complementary equations in the physical system are unaffected.
No part of the unprimed individual visibility calculation preceding this variation makes a smallness assertion about \(w\) or any predicted value.
The fixed-row observation in the individual estimate there uses the actual unprimed solution.

In the [simultaneous variation of a column](Yin_C_F0688_v1.md#variation), subtract \(a_i\) in the scalar rows chosen from \(J_0\).
Again a change of the old physical columns has the same linear effect as before.
The rank loss of discarding the missed coordinates, the physical complementary ranks and the size of the changes in the prescribed directions are unaltered.
The residual equations can be corrected while retaining the same prediction values.
The site ratios of the actual increments have already been exposed on the one tested column.
In both variations remove the prescribed incident sites from the fresh rectangles as in the first-power comparison.
At each fixed choice this costs only \(o(n)\) old columns and rows, and all unused unordered positions keep their independent laws before testing the existence of a witness.
Thus the [interpolation tables](Yin_C_F0631_v1.md#tables), including their prescribed output accuracy, are available for the same fresh variables and corrected physical inputs.

<a id="count"></a>
## Counting without eliminating the predictions

In each variation choose the independent old equations used for its rank saving.
At the exact witness their Jacobian in the old physical variables already has the required rank **holding all new variables fixed**.
This is the rank in the source variation or in [the two-orientation count](Yin_C_F0688_v1.md#interpolation), after discarding the fresh columns and using the selected independent scalar rows on the old kernel.
One may keep a subset of the complementary equations of the required rank followed by those scalar equations.
The choices of rows incur the same exponential subset cost.
Clear nonzero fixed-parameter denominators on each of the prescribed strata.
The resulting equations and (3) together have independent differentials at every point under consideration.
Indeed a dependence vanishes on all the old physical variables first, forcing the original coefficients in it to vanish.
Restriction to the \(a_i\)'s then forces the remaining coefficients to vanish.
This argument uses a common list of equations on the selected set of points.
Row choices, masks and strata are fixed before using the polynomial bound.

Apply [the restriction rank bound (48)](Yin_C_F0765_v1.md#jacobian) to these exact equations instead of performing a rational elimination of the \(a_i\)'s.
More explicitly, let \(N\) count the old main variables before the rank saving, with \(r\) independent equations chosen as above, and let \(L\ge1\) denote the interpolation degree.
The original tables use degree \(O(L n)\) in the main group, as seen in the [three groups of the rank calculation](Yin_C_F0626_v1.md#rank).
The old equations have bounded degree in that group, and coefficients in the fixed group of degree polynomial in \(n\).
The table formulas before eliminating the old variables are the original linear physical expressions in those variables, with the fixed and fresh parameters counted separately.
Include \(w\), its needed conjugate copies and the \(a_i\)'s in the main group.
Its size is now \(N+|J_0|+o(n)\), the table degree in it is still \(O(Ln)\), and the degrees of the exact equations in it are bounded independently of \(n,L\).
In particular the numerical values of the predicted coordinates are not used in the polynomial degrees.
The number of independent equations is \(r+|J_0|\).

Take the power cutoff in (48) to be \(\lceil Ln\rceil\).
The contribution of the main group and the divisor in (48) to the logarithm of the rank is at most
\[
                 (N-r+o(n))\log L+O(n) .                             \tag{5}
\]
The constant in \(O(n)\) is independent of \(L\).
It may depend on the fixed degree bound in (2).
The group for a fixed number of parameters still costs \(O_L(\log n)\).
The group of fresh columns and conjugates is still bounded by \(O(\lambda n)\) variables of degree \(O_L(n)\) in the table after multiplication, where \(\lambda\) denotes their small fraction.
This follows also directly before multiplication since the chosen complementary equations are linear in the old variables with old coefficients and the selected observation equations use the fixed channel parameters.
The same count permits an arbitrarily small fresh fraction after fixing \(L\).
As in the original two proofs, the fixed common sample can be included in the fixed group and its size chosen after the fraction, with no change in the degree in the main group.
The dimension loss is therefore the original \(N-r\) with an \(o(n)\) addition, leaving the same fixed positive saving after decreasing the preliminary tolerances if necessary.
Take the fixed probability rate for all menus, then \(L\) sufficiently large and then the fresh fraction sufficiently small.
The first-power proof uses no prediction variables in the localization and the input transfer after these two variations.
This proves the assertion, including its extension to the weighted direction law, whose new candidate kernel and last empirical test use only those three site relations.

<a id="application"></a>
## Representation by a small number of center vectors

For example take observations of the [return form (1)](Yin_C_F0755_v1.md#statement).
Suppose the number of specified center vectors and replacement values is \(o(n)\), in fixed dimensions, and each represented site uses a bounded number of them.
Allow the center vectors to be specified using arbitrary other records in the observation test.
For each fixed discrete choice include their actual coordinates and the common replacement values in \(w\).
At every represented leaf choose a nonsingular coordinate minor of its independent representing vectors.
The choice costs a bounded number of possibilities per represented site.
The representation coefficients are given by Cramer's rule with degrees bounded by the fixed dimension.
If the scalar factors at this leaf use the exposed records and bounded-degree polynomial expressions in the listed vectors, its predicted coordinate has form (2).
A bounded number of local rational factors with nonzero denominators is also allowed by multiplying just their denominators at that leaf.
The exponential menu cost still has to be proved for the discrete choices of centers, replacements and incidences.
The transfer estimate makes no assertion that the vectors in a return argument can be selected after the remaining marks are known.

## Current assessment

[Selected decision](#decision-parameters-reviewed)

## Assessment history

### Decision parameters-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:17 |
| status | open |
| reason | The proof subtracts the prediction in the measured rows and retains exact prediction equations whose independent differentials pay for the added coordinates in the two interpolation counts. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prediction estimate](#statement) | Bounded local rational degrees in sublinearly many parameters and exponential menus for both first-power and weighted direction assertions. |
| argument | [Coordinates](#argument) | Exact prediction equations and scaling. |
| argument | [Two variations](#sources) | Projection before subtracting the prediction, old columns and exact corrections at fixed predictions. |
| argument | [Polynomial restriction](#count) | Independent differentials on the actual witnesses, dimensions and order of degrees. |
| argument | [Application](#application) | Representation of a site by boundedly many center vectors and common values, with the discrete count still required. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from singular samples. |
| dependency | [the first-power comparison](Yin_C_F0766_v1.md#statement) | Physical forces, observation and uniformity. |
| dependency | [exposure rule for the original menu](Yin_C_F0755_v1.md#menu) | Original discrete menu and incident specifications. |
| dependency | [all three site relations (9)](Yin_C_F0766_v1.md#first) | The three conclusions retained here. |
| dependency | [the weighted direction conclusion](Yin_C_F0772_v1.md#statement) | Extension to the weighted law, with the same root convention. |
| dependency | [the first-power transfer with missing observations](Yin_C_F0766_v1.md#steps) | Ranks and losses in the original two variations. |
| dependency | [one-sided source variation](Yin_C_F0631_v1.md#transport) | Projection off the second observation and exact old equations. |
| dependency | [second-power argument](Yin_C_F0688_v1.md#second) | Second-power comparison. |
| dependency | [simultaneous variation of a column](Yin_C_F0688_v1.md#variation) | Exact correction at one tested column. |
| dependency | [interpolation tables](Yin_C_F0631_v1.md#tables) | Tested polynomial evaluations and fresh variables. |
| dependency | [the two-orientation count](Yin_C_F0688_v1.md#interpolation) | Old variables and prescribed rank saving. |
| dependency | [the restriction rank bound (48)](Yin_C_F0765_v1.md#jacobian) | Counting common equations without eliminating the predicted coordinates. |
| dependency | [three groups of the rank calculation](Yin_C_F0626_v1.md#rank) | Main, fixed and fresh groups and table degrees. |
| dependency | [return form (1)](Yin_C_F0755_v1.md#statement) | Example of the prediction structure. |

### Decision parameters-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:23 |
| status | proved |
| reason | The independent review verifies the physical corrections with all predicted values fixed, the joint Jacobian rank and the polynomial degrees for a sublinear family of parameters. The menu and the timing of the choices still have to be checked in each use. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prediction estimate](#statement) | Bounded local rational degrees in sublinearly many parameters and exponential menus for both first-power and weighted direction assertions. |
| argument | [Coordinates](#argument) | Exact prediction equations and scaling. |
| argument | [Two variations](#sources) | Projection before subtracting the prediction, old columns and exact corrections at fixed predictions. |
| argument | [Polynomial restriction](#count) | Independent differentials on the actual witnesses, dimensions and order of degrees. |
| argument | [Application](#application) | Representation of a site by boundedly many center vectors and common values, with the discrete count still required. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from singular samples. |
| dependency | [the first-power comparison](Yin_C_F0766_v1.md#statement) | Physical forces, observation and uniformity. |
| dependency | [exposure rule for the original menu](Yin_C_F0755_v1.md#menu) | Original discrete menu and incident specifications. |
| dependency | [all three site relations (9)](Yin_C_F0766_v1.md#first) | The three conclusions retained here. |
| dependency | [the weighted direction conclusion](Yin_C_F0772_v1.md#statement) | Extension to the weighted law, with the same root convention. |
| dependency | [the first-power transfer with missing observations](Yin_C_F0766_v1.md#steps) | Ranks and losses in the original two variations. |
| dependency | [one-sided source variation](Yin_C_F0631_v1.md#transport) | Projection off the second observation and exact old equations. |
| dependency | [second-power argument](Yin_C_F0688_v1.md#second) | Second-power comparison. |
| dependency | [simultaneous variation of a column](Yin_C_F0688_v1.md#variation) | Exact correction at one tested column. |
| dependency | [interpolation tables](Yin_C_F0631_v1.md#tables) | Tested polynomial evaluations and fresh variables. |
| dependency | [the two-orientation count](Yin_C_F0688_v1.md#interpolation) | Old variables and prescribed rank saving. |
| dependency | [the restriction rank bound (48)](Yin_C_F0765_v1.md#jacobian) | Counting common equations without eliminating the predicted coordinates. |
| dependency | [three groups of the rank calculation](Yin_C_F0626_v1.md#rank) | Main, fixed and fresh groups and table degrees. |
| dependency | [return form (1)](Yin_C_F0755_v1.md#statement) | Example of the prediction structure. |
| review | [Independent review](../audits/reviews/Yin_R_F0778_v1.md#finding) | Independent review of first-power and weighted readings with rational predictions. |
