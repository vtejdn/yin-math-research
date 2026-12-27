---
author: Yin
---

# Algebraically specified phases on the observed sites

<a id="statement"></a>
## Enlarging the phase lists

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the first-power comparisons](Yin_C_F0766_v1.md#statement), including [rational predictions](Yin_C_F0774_v1.md#statement).
Keep their physical hypotheses, finite bounds, accuracy \(\theta>0\), \(h=(\log n)^3\), and the observed set \(J_0\).
Use the scalar observation
\[
           \|(s_i(I)+p_i y'_i(I)-z_i)_{i\in J_0}\|\le\theta .
\]
We allow the following additional freedom for the unit phase list \(p\), specified on the **whole** set of sites including the missed ones.

* For each fixed discrete choice take \(O(\log n)\) additional real scalar parameters, with no bound on their values.
  Every \(p_i\) is a rational function of these parameters with degrees at most polynomial in \(n\), nonzero denominator and modulus one at the witness.
  Allow likewise the fixed channel parameters and their conjugates as in the prediction estimate.
  All degrees here and below refer to both numerators and denominators.
* The menu has \(\exp(O(n))\) discrete choices.
  Use only independent specifications and the incident records of a prescribed set of \(o(n)\) sites for its coefficients, with the same exposure and location conventions as for rational predictions.
  The real parameters can depend on the tested member.
  The prediction \(z\) may also use these \(O(\log n)\) parameters with polynomial degree in \(n\) in them.
  It retains bounded degree in the **other** sublinear group of prediction variables and the original local nonvanishing denominators.
  In particular the \(p_i\)'s cannot use this other group as free parameters.
* One may keep the [fixed finite list of probe masks](Yin_C_F0784_v1.md#readings).
  We use only the single tuple in that observation, with the uniformity over the masks there.

Then the three relations (9) of the first-power comparisons and [the weighted direction conclusion](Yin_C_F0772_v1.md#statement) hold with their stated probability and precision conventions, allowing the additional root exceptions for the new lists.
The missed observation tolerance may still precede the fixed menu rate and degree bounds.
For the weighted conclusion one may also prescribe a deterministic domain \(D\) of at least \(c n\) roots for fixed \(c>0\), independent of the upper entries and level, on which the list equals a fixed original profile \(1\) or \(\bar h_j\) times a common unit.
For any prescribed small fractional loss there is a further deterministic subset of \(D\), missing at most that fraction of \(n\), on which the usual prescribed-root conclusion holds.
For this use [the profile extension below](#roots) is made on \(D\).
No assumption on the phase values off \(D\) is made beyond the preceding list conditions.

This extension concerns unit phases whose formula uses few common coordinates.
It does not permit arbitrary fitted phases at every site.
The argument treats the logarithmic number of coordinates in the same degree group as the fixed parameters, with its own count for the precision of the input filter.

<a id="argument"></a>
## The two source experiments

Fix each choice of incident sites and expose its records.
Keep them out of the fresh rectangles as in [the source variations with predictions](Yin_C_F0774_v1.md#sources).
Their \(o(n)\) rows and columns have the indicated old variable and rank costs.
All assertions for these fixed locations are obtained before the unions over the locations and other menu choices.

Use the unit diagonal \(\mathsf p=\operatorname{diag}(p_i)\).
In [the one-sided transfer of sources](Yin_C_F0631_v1.md#transport) the space of other observations, before adjoining the missed axes, is multiplied by \(\mathsf p\).
The missed coordinate space is invariant under that multiplication.
The orthogonal projection used in (4) of the prediction proof is therefore
\[
                     E_H=\mathsf p E_H^0\mathsf p^* ,                \tag{1}
\]
where \(E_H^0\) is obtained with the other observations unweighted.
The projection in (1) is evaluated at the actual parameters.
Equivalently apply \(E_H^0\) to \(\mathsf p^*(s-a)\), with \(s\) the column of the unprimed observations and \(a\) the column of predicted values, extended by zero off \(J_0\).
The resulting inequality has the same threshold.
The derivative in the old variables differs by a left diagonal unitary from that with \(E_H\), and it suffices to keep (1) itself.
The physical variations, ranks, singular values and exact corrections are calculated holding these parameters and \(a\) fixed.
The extra diagonal entries multiply only the observation.
They change no direction in the individual fresh-column test, which uses the unprimed equation and the fixed restrictions on its input.

In [the simultaneous variation](Yin_C_F0688_v1.md#variation) the same parameters enter the scalar observation rows directly.
The ratio of the two physical increments in each direction at the tested column is a separate datum from the internal experiment, exposed at that column.
Its value is unchanged.
In particular the direction lists and [the fresh interpolation tables](Yin_C_F0631_v1.md#tables) still use just their original bounded channel parameters and the specified fresh variables.
No extra parameters are needed to define their directions.
Both variations use the original old equations together with the scalar observation rows and [the independent prediction equations (3)](Yin_C_F0774_v1.md#argument).
For each prescribed rank test the new phase values are held fixed in the old-variable Jacobian just as the prediction variables are.
Independence of the differentials with respect to the old physical variables followed by the predicted coordinates is unchanged.

<a id="count"></a>
## Cost of the parameters

There are \(O(n)\) denominators for the phases and their conjugates.
Their product has degree polynomial in \(n\) in the enlarged group of \(O(\log n)\) scalars.
It is nonzero at the actual witness.
Use that group for the extra parameters and, as usual, treat any needed conjugate copies independently over the complex numbers in the polynomial count.
Multiplication by this product and the old rank-stratum denominators gives the same bounded degrees in the main group as before, including in (1).
The variable predicted coordinates still use one equation per site.
Do not globally clear any denominators involving the other sublinear group in these equations.
The nonsingular blocks for the individual prediction variables persist.

In [the count after imposing the exact equations](Yin_C_F0774_v1.md#count), applying [the Jacobian restriction estimate (48)](Yin_C_F0765_v1.md#jacobian) with the same power cutoff adds at most a polynomial degree in \(n\) in the enlarged group at fixed interpolation degree \(L\).
The number of monomials in \(r=O(\log n)\) variables of degree at most \(n^{C_L}\) is at most \((1+n^{C_L})^r\), with logarithm \(O_L((\log n)^2)\).
The main and fresh group counts are unchanged.
Thus the same linear saving in the exponent of \(L\) pays any fixed exponential menu rate by taking \(L\) large and then the fresh fraction small.
This is also the order in [the first-power argument](Yin_C_F0766_v1.md#steps).
The physical complementary and corrected equations enter with exactly the original degrees in all fresh variables.
The only new coefficient dependence in them is in the cleared scalar observation formulas.
This proves the two source comparisons with the same rank and norm loss conventions.

<a id="filter"></a>
## Prescribing the input transfer independently of a rectangle

We check the further uniformity needed to go from the source comparisons to the site maps.
In [the assembly on the first power](Yin_C_F0688_v1.md#first) the completion of a basis by single noises, the intertwining identities and the localization arguments use the actual multipliers of modulus one.
For example multiplication by \(\mathsf p^*\) preserves the rank of the discarded part and the norm of the error when isolating a site-diagonal difference.
The estimates for the normalized large row and the zero-small-row case use no finite enumeration of the numerical values of the phases.

Use [the input filter and disjoint cuts](Yin_C_F0631_v1.md#inputs) with [the linear precision calculation](Yin_C_F0671_v1.md#transport).
In the notation of the input filter its matrix is
\[
  \widehat R_H=(F^*F+u_0 I)^{-1} F^* s U_P,\qquad
                        F=\mathsf p\,t U_V .
\]
Here \(u_0\) denotes the positive regularization at the normalized precision of that calculation.
All entries of the new filter are rational in the enlarged coefficient group at polynomial degrees in \(n\).
One can even use \(F^*F=(tU_V)^*(tU_V)\) at the unit values.
The formula for the disjoint cut projects off the undesired part of the first Schur complement on the right, removing the arbitrary site diagonal from its coefficients.
At fixed locations of the exposed incident data omit their sites from the cell tests or from the disjoint row and column selections, paying \(o(n)\) in ranks.
The remaining rectangle is disjoint from these records.
The matrix families multiplying the physical entries there and the translates have coefficients specified independently of that rectangle for each fixed menu.
Their numerical parameter values are allowed to depend on the entries by the following uniform count.

As in [the independent rectangle bound (13)](Yin_C_F0583_v1.md#random) apply the two filters giving polynomially bounded products, with precision mesh \(e^{-2h}\) as in the linear calculation.
Rank strata can be taken from the leading nonzero degrees of regularized inverses in a bounded number of matrix operations, with polynomially many rank choices.
By the adjugate formula the resulting degrees in the enlarged group are still polynomial in \(n\).
The mesh signs require \(n^{O(1)}e^{O(h)}\) real polynomial tests in \(O(\log n)\) real variables, clearing nonzero denominators by squared moduli.
The [sign count](Yin_C_F0773_v2.md#signs) including equality gives a logarithmic cost
\[
                      O((\log n)(h+\log n))=o(n).
\]
On each realized pattern use a representative of the bounded products.
The filters and inequalities can be restricted to the prescribed strata and unit conditions, or counted on the rational expressions with nonzero denominators and the prescribed output bounds.
The representative is taken before exposing the independent rectangle.
As in that bound the independent row distances have failure probability \(2^n o(1)^{c_1 n}\) for a fixed positive fraction \(c_1\).
This absorbs the mesh count, all masks, set choices and all menus of fixed exponential rate.
The mesh cost in operator norm and the volume comparison are the original ones, since the mesh size itself did not change.
In particular no additional power of the threshold \(\theta\) has been taken.

This proves the input comparison and the three site relations.
The weighted estimate then uses the actual values of the phase lists in [the movement on the given domains](Yin_C_F0772_v1.md#move).
The empirical test at the last site is already simultaneous for all coefficients of its fixed-dimensional spaces and retains that property when the coefficients include the new root value.

<a id="roots"></a>
## Prescribing a root on a subdomain

Take the stated domain \(D\) with the original profile there.
In [the root extension](Yin_C_F0772_v1.md#profiles), keep the root occurrence distinct from the intermediate and last occurrences.
The preliminary errors on the root occur at at most an arbitrarily small fixed fraction of all \(n\) sites for each typical input.
Restrict the root occurrence to \(D\) and use the original list of monomials with the specified multiplier on that set.
The common unit multiplying the profile enters only as a coefficient.
The [profile extension estimate](Yin_C_F0757_v1.md#profiles) applies on \(D\) with the same bound on the number of functions and with the exceptional count taken below a sufficiently small fixed multiple of \(n\).
The resulting deterministic loss is bounded by the dimension of that list times the allowed count.
The inverse determinants used in clearing and undoing the profiles are bounded away from zero on the regular compact sets.
For intermediate and final occurrences keep the original extensions and the weighted last-site test, then specialize indices as in that proof.
This gives the stated prescribed-root conclusion.
In particular no site outside \(D\) was removed from the original scalar observation when making the restriction for the root.

## Current assessment

[Selected decision](#decision-phase-menu-reviewed)

## Assessment history

### Decision phase-menu-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:42 |
| status | open |
| reason | The logarithmic parameter group enters both the monomial count and the finer mesh on the independent rectangle. Their costs and the root restriction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Enlarged unit phase lists](#statement) | Logarithmically many additional rational parameters and the separate regular root domain. |
| argument | [Sources](#argument) | One-sided and joint variations with the phase data held fixed at the witness. |
| argument | [Polynomial cost](#count) | Monomial rank bound including the enlarged parameter group. |
| argument | [Independent rectangle](#filter) | Uniformity in the input filter at its linear precision. |
| argument | [Root domain](#roots) | Site extension on the prescribed subset of the original observation. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the first-power comparisons](Yin_C_F0766_v1.md#statement) | Original array, equations and comparison. |
| dependency | [rational predictions](Yin_C_F0774_v1.md#statement) | Physical variable groups and degree conventions. |
| dependency | [fixed finite list of probe masks](Yin_C_F0784_v1.md#readings) | Different masks in the current and preceding arguments. |
| dependency | [the weighted direction conclusion](Yin_C_F0772_v1.md#statement) | Weighted measure and output tolerances. |
| dependency | [the source variations with predictions](Yin_C_F0774_v1.md#sources) | Order of exposure and the two physical variations. |
| dependency | [the one-sided transfer of sources](Yin_C_F0631_v1.md#transport) | Projected old source variables. |
| dependency | [the simultaneous variation](Yin_C_F0688_v1.md#variation) | Simultaneous correction at the tested column. |
| dependency | [the fresh interpolation tables](Yin_C_F0631_v1.md#tables) | Physical directions in the fixed projection tables. |
| dependency | [the independent prediction equations (3)](Yin_C_F0774_v1.md#argument) | Independent equations for prediction variables. |
| dependency | [the count after imposing the exact equations](Yin_C_F0774_v1.md#count) | Original degree and rank count. |
| dependency | [the Jacobian restriction estimate (48)](Yin_C_F0765_v1.md#jacobian) | Differentials of the selected equations. |
| dependency | [the first-power argument](Yin_C_F0766_v1.md#steps) | Use in the first power with missed sites. |
| dependency | [the assembly on the first power](Yin_C_F0688_v1.md#first) | Intertwiners and localization at the actual phase values. |
| dependency | [the input filter and disjoint cuts](Yin_C_F0631_v1.md#inputs) | Rational filter after the Schur lifts. |
| dependency | [the linear precision calculation](Yin_C_F0671_v1.md#transport) | Precision scale on disjoint cuts. |
| dependency | [the independent rectangle bound (13)](Yin_C_F0583_v1.md#random) | Two bounded products and the independent row estimate. |
| dependency | [sign count](Yin_C_F0773_v2.md#signs) | Rational mesh growth including boundary signs. |
| dependency | [the movement on the given domains](Yin_C_F0772_v1.md#move) | Movement with the observed unit multiplier. |
| dependency | [the root extension](Yin_C_F0772_v1.md#profiles) | Extension at actual roots and typical columns. |
| dependency | [profile extension estimate](Yin_C_F0757_v1.md#profiles) | Removing sites on the restricted domain. |

### Decision phase-menu-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:49 |
| status | proved |
| reason | Independent review verifies the additional variables in the source and input transfers, including the filtered rectangle mesh and the prescribed profile domain. I adopt exactly this extension with the stated exposure restrictions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Enlarged unit phase lists](#statement) | Logarithmically many additional rational parameters and the separate regular root domain. |
| argument | [Sources](#argument) | One-sided and joint variations with the phase data held fixed at the witness. |
| argument | [Polynomial cost](#count) | Monomial rank bound including the enlarged parameter group. |
| argument | [Independent rectangle](#filter) | Uniformity in the input filter at its linear precision. |
| argument | [Root domain](#roots) | Site extension on the prescribed subset of the original observation. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the first-power comparisons](Yin_C_F0766_v1.md#statement) | Original array, equations and comparison. |
| dependency | [rational predictions](Yin_C_F0774_v1.md#statement) | Physical variable groups and degree conventions. |
| dependency | [fixed finite list of probe masks](Yin_C_F0784_v1.md#readings) | Different masks in the current and preceding arguments. |
| dependency | [the weighted direction conclusion](Yin_C_F0772_v1.md#statement) | Weighted measure and output tolerances. |
| dependency | [the source variations with predictions](Yin_C_F0774_v1.md#sources) | Order of exposure and the two physical variations. |
| dependency | [the one-sided transfer of sources](Yin_C_F0631_v1.md#transport) | Projected old source variables. |
| dependency | [the simultaneous variation](Yin_C_F0688_v1.md#variation) | Simultaneous correction at the tested column. |
| dependency | [the fresh interpolation tables](Yin_C_F0631_v1.md#tables) | Physical directions in the fixed projection tables. |
| dependency | [the independent prediction equations (3)](Yin_C_F0774_v1.md#argument) | Independent equations for prediction variables. |
| dependency | [the count after imposing the exact equations](Yin_C_F0774_v1.md#count) | Original degree and rank count. |
| dependency | [the Jacobian restriction estimate (48)](Yin_C_F0765_v1.md#jacobian) | Differentials of the selected equations. |
| dependency | [the first-power argument](Yin_C_F0766_v1.md#steps) | Use in the first power with missed sites. |
| dependency | [the assembly on the first power](Yin_C_F0688_v1.md#first) | Intertwiners and localization at the actual phase values. |
| dependency | [the input filter and disjoint cuts](Yin_C_F0631_v1.md#inputs) | Rational filter after the Schur lifts. |
| dependency | [the linear precision calculation](Yin_C_F0671_v1.md#transport) | Precision scale on disjoint cuts. |
| dependency | [the independent rectangle bound (13)](Yin_C_F0583_v1.md#random) | Two bounded products and the independent row estimate. |
| dependency | [sign count](Yin_C_F0773_v2.md#signs) | Rational mesh growth including boundary signs. |
| dependency | [the movement on the given domains](Yin_C_F0772_v1.md#move) | Movement with the observed unit multiplier. |
| dependency | [the root extension](Yin_C_F0772_v1.md#profiles) | Extension at actual roots and typical columns. |
| dependency | [profile extension estimate](Yin_C_F0757_v1.md#profiles) | Removing sites on the restricted domain. |
| review | [Independent review](../audits/reviews/Yin_R_F0789_v1.md#finding) | Independent review of algebraic unit phases in the first-power comparisons. |
