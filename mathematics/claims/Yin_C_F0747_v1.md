---
author: Yin
---

# Prescribing a response from observations in several parts of the site order

<a id="statement"></a>
## Reduction to one terminal estimate for identity drives

For the [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the ordered equations with a small diagonal](Yin_C_F0744_v1.md#statement) on the indicated conditional subsequences at a prescribed regular level.
Take arbitrary strict flags and the [selectors and middle maps](Yin_C_F0746_v1.md#statement).
In particular \(F,e\) are at \(c\), \(N_j^\sigma=a_j^\sigma(N_j+\sigma b_j N_j R)\), and \(D_i\) includes all the diagonal variations.
Use a preliminary normalization \(M_0\) with fixed small irregular allowance, and \(c\) regular at that scale.
The targets are the finite list of [corrected middle maps (6)](Yin_C_F0746_v1.md#middle) at sites \(i\) with bounded preliminary coordinates.
We consider a fixed bound on these coordinates.
One may also take bounded linear combinations with a fixed number of summands, with the increased cost below.

Use the [ordered prescription convention](Yin_C_F0718_v1.md#responses), with \(d\) the whole doubled channel order, \(q_0=d^2,\ b\ge q_0+s_0+m_0+s_1,\ D'=b q_0\).
Use \(b\) scalar axes with the \(d\) solution columns of each identity drive.
Denote by \(x_l\) the stacked column of their \(b\) individual \(d\)-square values at site \(l\), vectorized in a fixed order.
For a matrix \(H\), write \(\mathbb H\) for the repeated left action and \([H]_p\) for insertion of \(H\) in axis \(p\) alone.
Thus \(X_l^\natural y\) is the linear combination of the \(b\) matrices with coefficients \(y\in\mathbb C^b\).

Take \(O=T^c,\ |T|=o(n)\).
Use translations on \(O\) from a prescribed independent subspace and both triangular columns of the omitted sites, including any fixed number of prescribed independent diagonal multiples of these spaces.
The subspace dimension is \(o(n)\).
The independent data can include the diagonals.
Use deterministic sublinear upper schedules, bounded support for each axis and the admissible right sides of the ordered equations.
As there, require full homogeneous nullity \(o(n)\) on a deterministic upper schedule.
All these restrictions on witnesses apply simultaneously.
The argument uses no conditioning on how \(T\) is chosen.
A fixed exponential number of choices of independent specifications is allowed as in the ordered equations.

Take the same \(s_0\) common homogeneous conditions, \(m_0\) allowed deletions and \(s_1\) additional rows on \(y\) testing \(X_l^\natural y\) at a bounded number of other sites \(l\in L_i\).
Keep the [support menus and old coefficient convention](Yin_C_F0696_v1.md#statement).
For an assignment, the additional rows used at a selected subset need to be old in the experiment below, where the designated sites and all their \(L_i\)'s avoid the selected cross columns.
This permits the full records at their marked pairs.
We remove the restriction to a middle interval on all these positions.

For every fixed \(\eta,\xi>0\) with \(\xi<1\), the following implication holds with probability tending to one.
The hypothesis is the following estimate with any fixed \(C\).
For every row \(\mu\) on the stacked space and every \(J\subset O\) missing at most \(\xi n\) of \(O\), require
\[
    \max_{p,u,v}|\mu [e F_{uv}]_p|
        \le e^{C(\log n)^{5/2}}\,
                          \|(\mu x_l)_{l\in J}\|_2 .                   \tag{1}
\]
It suffices to assume (1) on the actual identity solution list in question.
There is no sign, variation marker or varying center in its target.

Then for each admissible set of data, off fewer than \(\eta n\) of the tested ordinary sites, each target \(K(i)\) has
\[
           X_i^\natural y=K(i),\qquad \|y\|\le e^{128 h},
                          \qquad h=(\log n)^3,                       \tag{2}
\]
with all imposed conditions, for every allowed deletion there.
The cost for the bounded sums is \(e^{129h}\).
The conclusion includes the [averaged version for two secondary leaves](Yin_C_F0718_v1.md#reverse) in probability, using (1) with sufficiently small \(\xi\) for each desired tolerance.
The solution list and common equations on that member must be fixed before choosing the secondary row and exchange.
This reduction leaves (1) to be proved for the chosen drive supports.

<a id="argument"></a>
<a id="parts"></a>
## Independent sign columns outside a short interval

First take \(\tau>0\) sufficiently small compared with \(\eta\) and the bounded cardinalities of the additional supports, so that one can select \(\lfloor\tau n\rfloor\) sites from any \(\eta n/2\) failures without meeting the union of their own additional supports.
Indeed the graph of incidences on each induced set has average degree at most twice the support bound.
Choose \(\delta>0\) small compared with \(\eta\) and \(\tau/D'\).
The constants \(\tau,\delta\) are independent of all later counts.

Take a further normalization \(M_1\) at sufficiently small irregular allowance.
By [the comparison of normalizations and the sign estimate (9)](Yin_C_F0745_v1.md#three-scales), \(M_1 M_0^{-1}\) and the coordinates of the old reference relative to the new center are bounded.
Use the \(M_1\) masks \((\alpha_l,\beta_l)\) rebased at \(c\), of length \(r+1\).
Except at fewer than \(\delta n\) sites \(i\), the rows
\[
                        (\alpha_l,\beta_l,\alpha_l[i,l])              \tag{3}
\]
have Gram matrix bounded below by \(c_1 n I\).
Here \([i,l]=1\) if \(l>i\), \(-1\) if \(l<i\), with zero at equality.
This reverses the sign of the last column in the cited test.
Cut the site order into a fixed number of intervals so short that removing any one of them preserves at least half the lower bound whenever it holds.
For each interval \(I_a\) with at least one such good \(i\), use all \(l\notin I_a\) and denote the common sign there by \(\sigma_a(l)\).
Discard from the output test the intervals with no good site.
They have total length less than \(\delta n\).
No site is deleted from the equations for this construction.

Partition each interval further into finitely many sets by small bins of the bounded masks.
There is a fixed \(\zeta>0\) such that, retaining just the sets of size at least \(\zeta n\) outside \(I_a\), one can take **any one** site in each such set and the resulting rows (3) have least singular value bounded below by a fixed positive constant.
Indeed replacing all masks in a bin by any of them changes the normalized Gram matrix in operator norm by at most a constant times the bin diameter.
Discarding bins below the cutoff then costs at most a constant times the number of bins times \(\zeta\).
The retained single rows without weights give at least the weighted Gram lower bound since the normalized sizes are at most one.
These choices are independent of the interpolation degree.
Call the retained sets cells.

<a id="fresh"></a>
## The coefficient images needed for each row interval

For the unmarked list \(V\) of [expressions (5)](Yin_C_F0746_v1.md#middle) use the insertion operators at the \(M_1\) scale, using a direction index \(h'\) below to distinguish it from the exponent \(h\).
Let \(\mathcal U_0\) consist of all images
\[
           [N_j^\sigma V]_p,\qquad
           [N_j^\sigma\partial_{h'}V]_p
\]
for the fixed lists, signs, colors and axes.
All noise and drift images of the corrections in individual axes are bounded combinations of this list by (2) of the terminal construction.
Indeed the preliminary directions are bounded combinations of the new ones, and the corrected sites have bounded preliminary coordinates.
In particular the list length and the number of row intervals are fixed before the choice of a small cross set.

Fix \(0<\lambda<1\), to be chosen sufficiently small after the interpolation degree.
Use any subset \(U_0\subset O\) of at most \(\lambda n\) sites containing at least \(\lambda\zeta n/4\) sites of every cell.
With high probability the following holds for every tested interval, every such \(U_0\) and every row \(f\) on the stacked space.
At least \(\lambda\zeta n/8\) sites of \(U_0\setminus I_a\) satisfy
\[
  \max_j |f\mathbb N_j^{\sigma_a(l)} x_l|
                  \ \ge\ e^{-2h}\max_{u\in\mathcal U_0}|f u|.          \tag{4}
\]
As in (2), we consider only solutions satisfying (1).
Its missed fraction can be fixed independently of \(\lambda\).

Suppose the maximum on the right before scaling is \(H>0\) and the count fails.
There is an observation set of size at least \(\lambda\zeta n/8\) in each relevant cell where every indicated value is smaller.
In one such set with sign \(\sigma\), use [the repeated prefix estimate](Yin_C_F0744_v1.md#first) on the row \(f\mathbb N_j^\sigma\).
For this test take another normalization \(M_2\) with irregular fraction small enough for this observation size and the scale comparison with \(M_1\).
We may use the same physical coordinates throughout.
Indeed changing the final triangular coordinates is a fixed bounded invertible change on inputs and outputs, carrying every substituted input product by similarity and preserving the permitted support and translation spaces.
Take the resulting shift \(s=t_l\) from this observation set.
It has bounded \(M_2(s-c)\), even when \(M_1(s-c)\) is very large.

By [the expansion ending in (10)](Yin_C_F0746_v1.md#prefix), every \(V-\partial_{s-c}V\) is a bounded sum of those prefixes followed by \(e F_{uv}\).
For each prefix apply (1) with the testing row further multiplied by that prefix, using its nearly full observation from the first transfer with \(Z=0\).
The missed fraction in that estimate can be chosen below \(\xi\).
The factors \(\sqrt n\) from converting the norms, the fixed word counts and all losses \(e^{C'(\log n)^{5/2}}\) together are at most \(e^h\) for large \(n\).
This gives
\[
           |f[N_j^\sigma(V-\partial_{s-c}V)]_p|\le e^{-h}H .           \tag{5}
\]
Only the forward implications on the original samples have been used.
For example (1) can depend on the solution list without adding any conditioning in the table experiment below.

Fix \(j,V,p\).
Write
\[
       x=f[N_j V]_p,\qquad y=f[b_j N_j R V]_p,\qquad
       z_{h'}=f[N_j\partial_{h'}V]_p.
\]
Divide (5) by \(a_j^\sigma\) and multiply by \(\alpha_l\) at the chosen site of this cell.
By the exact affine relation for \(\partial_{s-c}\) and [the two-sign cancellation (8)](Yin_C_F0746_v1.md#middle) we obtain
\[
       |\alpha_l x+\sigma\alpha_l y-\beta_l\cdot z|
         \ \le\ C_2 e^{-h}H+C_3\max_{h'}\|\tau_{h'}\|\,H .           \tag{6}
\]
Here the directions are those of \(M_1\).
Indeed the extra marked term uses \(b_j N_j R\partial_{h'}V\), and every unmarked \(N_j\) is a bounded combination of both orders.
For \(r=0\) the variation term is absent.
Use one such row per cell, allowed to depend on this test.
By (3) and its single-site consequence, \(|x|+|y|+\|z\|=o(H)\) uniformly over the finite lists.
Together with the same bound on the extra marked term this gives \(H=o(H)\), a contradiction.
This proves (4).
The small choice for \(\xi\) need only furnish (1) on an almost full set.
More precisely any given positive fixed \(\xi\) works, by taking the repeated-prefix missed fraction sufficiently small after fixing \(\xi\).
The resulting size thresholds can depend on that choice.

<a id="rectangle"></a>
## Separate spans using the same columns

Suppose there are at least \(\eta n\) failing tested sites, with an assignment of additional supports and with specified failing targets and allowed deletions there.
One can take \(U_0\) as above avoiding the sparse sources while losing fewer than \(\eta n/4\) failing sites by requiring that the site and its additional supports all lie outside \(U_0\).
Indeed sample each remaining ordinary site with probability \(\lambda/2\) after excluding the bounded sparse supports.
The size conditions hold with probability tending to one.
The expected number of failing sites lost is \(O(\lambda n)\) by the support bound, and we take \(\lambda\) sufficiently small.
This is a deterministic existence argument for each witness.
Exclude also the untested intervals and sparse sources.
Select \(S_1\) of \(\lfloor\tau n\rfloor\) remaining failing sites avoiding the union of their own \(L_i\)'s as above.

For each tested interval take the span \(W_a\) of
\[
        \mathbb N_j^{\sigma_a(l)}x_l,\qquad
                  l\in U_0\setminus I_a,\quad 1\le j\le g .
\]
If a nonzero functional on any current span has nonzero values on the indicated vectors at fewer than \(\gamma' n\) sites, discard these sites from the **common** set of columns.
Recompute all the spans and repeat.
Each step drops at least one of the dimensions and none increases.
Take \(\gamma'>0\) so small that fewer than \(\lambda\zeta n/16\) sites are discarded in total.
Write \(U\) for the remaining set and \(W_a\) for the remaining spaces of dimensions \(r_a\).
By (4) they all contain \(\mathcal U_0\).
The list has a nonzero vector since a failing target is nonzero.
Indeed the substitution \(D_i\otimes I+\sum N_j\otimes U_j\) is invertible by the uniformly small change from \(c\), and its coefficient images of that target are in the indicated span.

Choose on each \(W_a\) a coordinate projection \(\pi_a\) isomorphic onto \(r_a\) coordinates.
By termination and (4) the [two counts (9)](Yin_C_F0626_v1.md#fresh) hold for the projected vectors and projected images in that interval with a fixed positive fraction and threshold \(e^{-2h}/2\).
A functional on the projected space acts on the original list by composition with \(\pi_a\).

Use output rows \(i\in O\setminus U\) of each tested \(I_a\), of counts \(n_a\).
For fixed sets and supports expose all records outside the pairs of these rows with \(U\setminus I_a\), with \(a\) specified by the row.
The fresh contribution for that row is precisely
\[
           \sum_{j=1}^g\sum_{l\in U\setminus I_a}
                X_{j,il}\mathbb N_j^{\sigma_a(l)}x_l,                 \tag{7}
\]
with the same column parameters throughout each interval.
Rows have independent fresh records, since the reflected positions are on omitted rows.
Records between \(i\) and \(U\cap I_a\) are old.
The \(x_l\)'s for these columns are parameters, also used in (7) for other intervals.
There is no conditioning on how the sets, solutions, projected lists or ranks were obtained.

Use [the correction (4)–(5)](Yin_C_F0696_v1.md#correction) at each site of \(S_1\).
Correct the \(b\) scalar coordinates along its nonzero target \(K(i)\) by less than \(e^{-128h}\) each, normalizing the separating row to one on that target.
It then gives an exact relation with the common, deletion and additional rows.
The sites used in those additional rows have not changed.
The error on each output row is a combination of the entries of \(\mathcal U_0\) with coefficients at most \(e^{-64h}\), by the image bounds and the polynomial norm bound on the arrays.
Take this last bound as a separate success event before the fixed-set experiments, using second moments.
The complementary equations, projecting on each interval with kernel \(W_a\), are exact by containment of the list.
In particular they do not depend on any of the designated coordinates even before imposing the separating-row equations.

<a id="count"></a>
## The variable count with missing output rows

Use the old inputs on **all** of \(O\setminus U\), including those on untested intervals.
The complementary equations have rank in those inputs at least
\[
             \sum_a (D'-r_a)n_a-D'(|T|+|U|)-o(n).
\]
Indeed the projection of the full output onto these complementary rows is onto, and deleting the indicated input columns costs at most their number, as in [the full nullity calculation](Yin_C_F0696_v1.md#count).
Before elimination use a basis starting with \(K(i)\) at each corrected site, completed by coordinate vectors.
Eliminate independent old variables there and then the \(b\) coordinates per corrected site by the separating-row equations.
As in that calculation, the other sites in the additional rows are independent of the designated coordinates before the latter elimination.
The separating row and the scalar multipliers cost at most \(q_0-1+s_0+m_0+s_1\) variables per corrected site.
Consequently the remaining old variable count outside the fixed common parameters and the cross inputs is at most
\[
       \sum_a r_a n_a + D'(\delta n+|T|+|U|)-|S_1|+o(n)
                    \ \le\ \sum_a r_a n_a-\tfrac34\tau n .            \tag{8}
\]
Take \(\delta,\lambda\) sufficiently small here.
The translations cost \(o(n)\) variables.
The dependence of \(K(i)\) on \(i\) is affine in the prescribed shift, with only a fixed number of common matrix coefficients, and the same is true of the drift.
The term involving \(x_l,\ l\in U\cap I_a\), uses exposed entries and is linear in those cross inputs on the right of the complementary equations.
In particular those inputs do not occur in the elimination determinant.
After clearing common denominators, the old variables outside the fixed common parameters have bounded degree, and the cross inputs also have bounded degree in the resulting projected evaluations.
This follows directly by first solving a linear system with matrix depending only on the common parameters and old records, then substituting the additional rows and multiplying by their multipliers.
Any old denominators of the additional rows are cleared as in the same variable count.
The matrices for the separate projections and all target coefficients are common parameters.
Their degrees after this elimination are \(O(n)\).

Apply [weighted interpolation with variable lists](Yin_C_F0696_v1.md#interpolation) for each row interval, using a common degree \(L\) and \(M_a=\binom{L+r_a}{r_a}\) copies of each row there.
Here are the changes in the estimates.
Fix the desired conditional exponent \(A_*\) before choosing \(L\), to absorb fixed set, assignment and support costs.
The [uniform table estimate](Yin_C_F0626_v1.md#adaptive) at exponent \(A_*+3\) permits fewer than \(\epsilon n\) bad rows in total by dividing the tolerance among the fixed number of intervals.
It applies on each prescribed row set since the proof selects a fixed number of bad rows proportional to \(n\), and is vacuous when the row set is smaller.
Use the logarithmic precision of the weighted interpolation above.
The permitted cross size is chosen after \(L\) but before the fixed positive count fractions.
If the desired probability bound fails, the expected number of successful words is at least \(e^{-A_* n}\prod_a M_a^{n_a}\).
After discarding bad tables, fixing the good rows and discrete choices and packing words separated on at least \(\epsilon n\) good rows, the logarithm of the number retained is at least
\[
           \sum_a n_a\log M_a-3\epsilon n\max_a\log M_a-O(n).
\]
The product of the row polynomials on these good rows has full evaluation rank by the same weighted estimate, with the projected errors at most \(e^{-64h}\) in list coefficients.
For the upper rank bound the first group in (8) has degree at most \(C L n\).
The cross inputs, the projected lists for the separate intervals and their conjugates use at most \(C'\lambda n+O(1)\) variables of degree at most \(C_L n\), including their contribution through the old same-interval terms.
The remaining fixed parameters have degree \(O_L(n^2)\).
The logarithmic monomial count is therefore at most
\[
           \left(\sum_a r_a n_a-\tfrac34\tau n\right)\log L
                                          +O(n)+O_L(\log n).
\]
The constants in \(O(n)\) are independent of \(L\), taking \(\lambda\) sufficiently small after \(L\) to make the cost of the cross variables at most \(n\).
Taking \(3\epsilon D'<\tau/4\) and then \(L\) sufficiently large gives a contradiction since \(\log M_a\ge r_a\log L-\log(r_a!)\).
This gives (2) with the fixed exponential menus after returning to the original experiment.
A bounded sum is obtained with the same constraints by linearity since the exceptional set includes any failure from the finite list.

<a id="reverse"></a>
## Assignments sampled on the original member

For the averaged assertion use the [two-leaf sampling argument](Yin_C_F0718_v1.md#reverse) with its mark probabilities and positive eligibility and degree bounds.
For clarity, impose the preliminary high probability events, including the first transfers used for (4), on the original member once.
At a violation above a fixed tolerance sample one exchange per eligible row there.
With probability bounded below one detects a fixed positive fraction of failing rows for the chosen witness.
Use that fraction in place of \(\eta\) above.
The cross set can be chosen **after** this sampling.
We need the realized assignments only for the selected failing sites \(S_1\).
Their two leaves and each selected site avoid \(U\), by the existence argument for \(U_0\).
Thus the required mark at each such site and the records needed for the additional equations are old.
The conditional assignment weight for the specified choices, summed over all unspecified ones, is at most \((C/(n b_n))^{|S_1|}\) times the indicator of the required marks.
When applying the fixed-set bound drop all the preliminary success conditions beyond the relaxed witness, retaining these old mark indicators.
Integrating them costs \((b_n/n)^{|S_1|}\) by independence at distinct prescribed pairs.
Even \(n^2\) possible assignments per selected row therefore cost only a fixed exponential in total.
All choices of sets, including \(U\), have fixed exponential cost, absorbed in \(A_*\).
This proves the claimed implication in probability.

## Current assessment

[Selected decision](#decision-dispersed-response-reviewed)

## Assessment history

### Decision dispersed-response-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:23 |
| status | open |
| reason | The proposed reduction uses one column set and different spans on the row intervals, assuming (1) on the actual identity solution list. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed responses](#statement) | Conditional on the nearly full estimate for the actual identity solution list, with arbitrary positions in the site order. |
| argument | [Sign and mask counts](#argument) | Short intervals, finite cells and robust choices of shift values. |
| argument | [Directed observations](#fresh) | Recovering the marked and unmarked images needed on each row interval. |
| argument | [Common columns](#rectangle) | Separate spans, corrections and independent records. |
| argument | [Interpolation](#count) | Old and cross variables, projection ranks and the number of row copies. |
| argument | [Reverse average](#reverse) | Avoiding the selected supports by a common set of columns. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations for the fixed realization. |
| dependency | [the ordered equations with a small diagonal](Yin_C_F0744_v1.md#statement) | The arrays, prescribed level and simultaneous solution conditions. |
| dependency | [selectors and middle maps](Yin_C_F0746_v1.md#statement) | Terminal generators, both signs and the choice of selectors. |
| dependency | [the two-sign cancellation (8)](Yin_C_F0746_v1.md#middle) | Affine middle correction, drift images and cancellation of the two signs. |
| dependency | [ordered prescription convention](Yin_C_F0718_v1.md#responses) | A common axis parameter, full nullity, homogeneous conditions and support sizes. |
| dependency | [support menus and old coefficient convention](Yin_C_F0696_v1.md#statement) | Allowable old records and bounded-degree common parameters. |
| dependency | [two-leaf sampling argument](Yin_C_F0718_v1.md#reverse) | Two distinct cuts and the conditional weight of the specified exchanges. |
| dependency | [the comparison of normalizations and the sign estimate (9)](Yin_C_F0745_v1.md#three-scales) | Change to two further scales and separation of the sign outside few intervals. |
| dependency | [the repeated prefix estimate](Yin_C_F0744_v1.md#first) | Uniform recovery through the repeated color with a possible internal marker. |
| dependency | [the expansion ending in (10)](Yin_C_F0746_v1.md#prefix) | Conversion of the first factor to the chosen shift while retaining the last selector. |
| dependency | [two counts (9)](Yin_C_F0626_v1.md#fresh) | Linear independence and size conditions for the interpolation nodes. |
| dependency | [the correction (4)–(5)](Yin_C_F0696_v1.md#correction) | Exact separating row after a small change along one listed target. |
| dependency | [the full nullity calculation](Yin_C_F0696_v1.md#count) | Loss from deleting inputs and allowing additional equations. |
| dependency | [weighted interpolation with variable lists](Yin_C_F0696_v1.md#interpolation) | Polynomials at logarithmic precision and the monomial count. |
| dependency | [uniform table estimate](Yin_C_F0626_v1.md#adaptive) | Uniformity over the projected cross and target lists. |

### Decision dispersed-response-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:29 |
| status | proved |
| reason | The independent review verifies the sign estimate at the selected shifts, the rank loss on untested intervals and the sampling of supports before choosing the common columns. The conclusion requires (1) on the actual identity solution list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed responses](#statement) | Conditional on the nearly full estimate for the actual identity solution list, with arbitrary positions in the site order. |
| argument | [Sign and mask counts](#argument) | Short intervals, finite cells and robust choices of shift values. |
| argument | [Directed observations](#fresh) | Recovering the marked and unmarked images needed on each row interval. |
| argument | [Common columns](#rectangle) | Separate spans, corrections and independent records. |
| argument | [Interpolation](#count) | Old and cross variables, projection ranks and the number of row copies. |
| argument | [Reverse average](#reverse) | Avoiding the selected supports by a common set of columns. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations for the fixed realization. |
| dependency | [the ordered equations with a small diagonal](Yin_C_F0744_v1.md#statement) | The arrays, prescribed level and simultaneous solution conditions. |
| dependency | [selectors and middle maps](Yin_C_F0746_v1.md#statement) | Terminal generators, both signs and the choice of selectors. |
| dependency | [the two-sign cancellation (8)](Yin_C_F0746_v1.md#middle) | Affine middle correction, drift images and cancellation of the two signs. |
| dependency | [ordered prescription convention](Yin_C_F0718_v1.md#responses) | A common axis parameter, full nullity, homogeneous conditions and support sizes. |
| dependency | [support menus and old coefficient convention](Yin_C_F0696_v1.md#statement) | Allowable old records and bounded-degree common parameters. |
| dependency | [two-leaf sampling argument](Yin_C_F0718_v1.md#reverse) | Two distinct cuts and the conditional weight of the specified exchanges. |
| dependency | [the comparison of normalizations and the sign estimate (9)](Yin_C_F0745_v1.md#three-scales) | Change to two further scales and separation of the sign outside few intervals. |
| dependency | [the repeated prefix estimate](Yin_C_F0744_v1.md#first) | Uniform recovery through the repeated color with a possible internal marker. |
| dependency | [the expansion ending in (10)](Yin_C_F0746_v1.md#prefix) | Conversion of the first factor to the chosen shift while retaining the last selector. |
| dependency | [two counts (9)](Yin_C_F0626_v1.md#fresh) | Linear independence and size conditions for the interpolation nodes. |
| dependency | [the correction (4)–(5)](Yin_C_F0696_v1.md#correction) | Exact separating row after a small change along one listed target. |
| dependency | [the full nullity calculation](Yin_C_F0696_v1.md#count) | Loss from deleting inputs and allowing additional equations. |
| dependency | [weighted interpolation with variable lists](Yin_C_F0696_v1.md#interpolation) | Polynomials at logarithmic precision and the monomial count. |
| dependency | [uniform table estimate](Yin_C_F0626_v1.md#adaptive) | Uniformity over the projected cross and target lists. |
| review | [Independent review](../audits/reviews/Yin_R_F0751_v1.md#finding) | Independent review of the conditional prescription and reverse average for arbitrary positions in the order. |
