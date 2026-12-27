---
author: Yin
---

# Comparing the two observations on the first noise power

<a id="statement"></a>
## Ranks and scalar readings at almost all columns

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [affine realization and original samples](Yin_C_F0762_v1.md#statement), including free injectivity of \(Q\), with **arbitrary** [strict flags on the three groups](Yin_C_F0628_v1.md#actions).
In particular one or more constant layers may have zero noise.
Use independent Hermitian entries in the [array model](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc).
Within each upper pair its real and imaginary parts may be arbitrarily dependent.
This claim is about the equations on one size and a prescribed regular level.

Use the [fixed signed coordinates](Yin_C_F0653_v1.md#signed) \(A_j,\ 0\le j\le g\), of the physical three-group pencil, with \(A_0\) the drift.
Use \(B_j=\sigma_j A_j^{\mathsf T}\), \(\sigma_0=1,\ \sigma_j\in\{-1,1\}\) fixed at each size.
The two pencils are \(A(W),B(Z)\), where \(Z_j=\sigma_j W_j^{\mathsf T}\).
The second square is the ordinary transpose of the first.
Keep the [normalization and auxiliary substitution](Yin_C_F0653_v1.md#flip) on the paired tuple.
Use regular compact sets on each sheet in a fixed finite extension of the spectral level field.
Exclude the finitely many singularities for the indicated bases, flags, normalized modules, substitutions and linear right inverses.
The sign list can be fixed on a subsequence.

Use the first ordinary set \(O_0=T_0^c\) and Gaussian lists with the conventions of [the individual comparison](Yin_C_F0683_v1.md#transport).
Take any fixed number of solutions on either side.
On \(O_0\) allow arbitrary forces supported at a bounded number of sites, modulo the respective omitted columns and the independent transverse Gaussian columns with deterministic sublinear upper widths.
Also allow a fixed number of independent probe columns with deterministic bounded diagonal multipliers from fixed finite lists and a common arbitrary coordinate mask.
The unmasked Gaussian lists are independent of the arrays.
We can use [the full equations and the additional lists](Yin_C_F0758_v1.md#regular) with no projection onto active layers in the physical systems.
In particular the assertion applies to solutions on the full sites, simply restricting their equations to \(O_0\) and including their omitted columns.
Use arbitrary coefficients in the prescribed spaces separately in each channel, and no size bound on the solutions or the forces.
The probes may be omitted in the sparse application.
Stack the solutions as \(x_l,y_l\), with channel maps repeated on the stacks.
For arbitrary complex linear rows \(\rho,\upsilon\) on the two stacks put
\[
           s_l(C)=\rho C x_l,\qquad y_l'(E)=\upsilon E y_l,
                   \qquad h=(\log n)^3.
\]
Use \(p_i\) from a polynomial list of deterministic unit phase lists.
When the prediction below is zero we also allow the [incident phase lists](Yin_C_F0762_v1.md#transfer) specified by the records at one site, with a polynomial number of specifications before seeing the records.

On \(J_0\subset O_0\) with \(|J_0|\ge(1-\eta)n\), suppose
\[
    \operatorname{dist}\left((s_i(I)+p_i y'_i(I))_{i\in J_0},Z_0\right)
                                                     \le\theta .       \tag{7}
\]
Here \(\theta>0\), and \(Z_0=0\) or it is a [prediction space from the incident records](Yin_C_F0755_v1.md#menu) restricted to \(J_0\).
Use the indicated fixed bounds for the prediction dimension and fixed exponential rates for the menus, with independent specifications and exposures at \(o(n)\) prescribed centers as there.
All exposures in this argument concern the specified choices, with unions over the possible sets.
No conditional independence of unexposed entries is inferred after choosing a successful witness.

Use the [internal candidates](Yin_C_F0631_v1.md#fresh) in all letters at the fixed choices of intensity described below.
In the row at \(i\) let \(d_{il,j}\) denote the increment in that order and put
\[
       q_{il,j}=\sigma_j\bar d_{il,j}/d_{il,j}
               \quad(i\ne l,\ |d_{il,j}|\ge 1/(2n)),
\]
using one at other positions, including equality.
The intensities may be combined by using one common experiment at the largest intensity in the [fixed-tolerance construction](Yin_C_F0688_v1.md#interpolation).
In particular the \(q_{il,j}\)'s from a given experiment are used together in its single-column comparison.
We do not replace them by the phases from the distribution.

For every fixed positive tolerance on the rank loss divided by \(n\), on the fraction of excluded columns \(l\) and on the fraction of excluded sites \(i\) per remaining column, there exists a sufficiently small fixed \(\eta>0\) such that [the three conclusions (9)](#first) hold with probability tending to one.
They are simultaneous on the described forces, solutions, rows, observation sets and predictions, with the fixed bounds and the same experiment at that tolerance.
The constant multiplying \(h\) can be taken fixed for the indicated tests, and the error is linear in \(\theta\).
The missed fraction can be chosen independently of the fixed prediction dimension and the fixed rate of the menu, increasing the interpolation degree afterwards.
The first ordinary omission and any exposed centers have sublinear size and cost no fixed fraction.
No common choice of the excluded columns over all solutions is asserted.
A development agent for Yin obtained the first-power argument on 2026-12-27.

<a id="argument"></a>
## The individual systems and their observation

Use the [individual spaces and their first two noise powers](Yin_C_F0688_v1.md#algebra).
In particular \(\mathscr R,\mathscr T,\mathscr Q\) denote the input, terminal and forward spaces of the unprimed tuple.
Use primes on the spaces of the other orientation.
For the \(k\)-th noise power \(\mathscr J_k\) of \(\mathscr R\) write \(\mathscr Q_k\) for the corresponding output space, and \(P_{k,j} C=A_j C\) from \(\mathscr J_k\) to \(\mathscr Q_k\).
For \(f\in(\mathscr R')^*\) put \((V_j f)(T)=f(T B_j)\), \(t f=f(I)\).
All stars on these spaces denote complex linear duals.
The facts used are
\[
 \begin{split}
   &\mathscr Q_1=\operatorname{span}_{j>0}\{A_j\}+\mathscr Q_2,
       \qquad \mathscr Q_2=\sum_{j>0} A_j\mathscr J_1,\\
   &\mathscr R'=\mathbb C I+\sum_{j>0}\mathscr T' B_j .
 \end{split}
\]
The last equality gives a joint lower bound for \(t,V_j,\ j>0\), including the observation.
Use the inverse repairs at \(1/n\) of \(P_k(W),P'_k(Z),V(Z)\), denoted by \(G_k,G'_k,G_V\).
They cost sublinear rank by the [singular law argument](Yin_C_F0631_v1.md#observability), since all these systems have invertible substitutions.
This argument and the localized source estimate there use no restriction on the multiplicities of the simple factors.
Every simple type occurring here comes from the fixed full tuple by the [normalized left and right module calculation](Yin_C_F0683_v1.md#regular), with the first two powers in place of its full left module.

<a id="first"></a>
## The site maps at a typical column

Fix a desired arbitrarily small exceptional fraction of \(l\)'s and a desired arbitrarily small rank fraction in each of the next conclusions.
In the next calculations \(\doteq\) permits the prescribed rank loss times \(n\) and norm error \(\theta e^{C h}\).
One takes the preceding rank fractions sufficiently small before any fixed number of rank additions.
The tolerances successively required as inputs can all be met by decreasing \(\eta\).
For each retained \(l\) the [first power comparison (12)–(13)](Yin_C_F0688_v1.md#first) gives site-diagonal maps
\[
       R_i:\mathscr J_1\longrightarrow(\mathscr R')^*,
       \qquad D_i:\mathscr Q_1\longrightarrow(\mathscr T')^*
\]
depending on \(l\), with
\[
 \begin{split}
        V(Z)R&\doteq D P_1(W),\\
        p_i t R_i(C)&=s_l(C)+O(\theta e^{C h}),\\
        (D_i A_j)(T)&=-q_{il,j}\,y_l'(T B_j)+O(\theta e^{C h})
                                                   \qquad (j>0).
 \end{split}                                                       \tag{9}
\]
The last two assertions hold off an arbitrarily small fixed fraction of \(i\)'s, on unit arguments in the fixed bases.
In particular the order is \(q_{il,j}\), whether \(i<l\) or \(i>l\).

<a id="steps"></a>
## Changing the observed set and the predictions

Here are details on applying these variations with (7).
They concern the proof **before** its comparison with a common signed middle type.

* The [individual estimate (6) on the first power](Yin_C_F0688_v1.md#second) uses only a fixed observation fraction for the individual trace system.
  Its space of noise rows is exactly \(\mathscr J_1\).
  Retain the full equations and allow the prescribed independent columns as translations.
  For a fixed mask the terms on these columns are old in the projected estimate, with dimension \(o(n)\).
  In the cap test take the union over all masks by increasing the copy count in [the linear row test](Yin_C_F0700_v1.md#cap), then decreasing the fixed fraction of large coordinates in its pattern count.
  The projected estimate has the same arbitrary fixed exponential rate by its [projected row argument](Yin_C_F0700_v1.md#statement), before taking the union over the \(2^n\) masks.
  The same bounds suffice when the independent probes are absent.
  The maximum volume argument of (6) therefore gives its simultaneous assertion for the individual columns.
  That calculation uses no equality between the two orientations.
* Write \(\mathsf p=\operatorname{diag}(p_i)\).
  For the [one-sided source variation (7)](Yin_C_F0688_v1.md#second) use the output count from \(\mathscr Q_2=\sum A_j\mathscr J_1\).
  In the [projection on the old variables](Yin_C_F0631_v1.md#transport) adjoin the coordinate axes on \(J_0^c\) and \(Z_0\) extended by zero.
  In its inclusion (5) the extra dimension is at most \(\eta n+\dim Z_0\).
  Keep the full \(tG_V\) in that inclusion.
  Thus the missed sites are charged in rank here, and all later localizations still have the observation on the full square.
  In particular the [localized lower bound (3)](Yin_C_F0631_v1.md#observability) uses the noises together with \(t\), even on those sites.
  The interpolation before localization applies on source sets with the exposed menu centers removed, losing only \(o(n)\) rows and columns.
  It gives \(s_l G_2\doteq\mathsf p\,tG_V D_2\) for a site-diagonal \(D_2\) on \(\mathscr Q_2\).
* The [simultaneous variation at one column (8)](Yin_C_F0688_v1.md#pair) gives
  \[
            s_l G_1 A_j+\mathsf p\, y_l' G'_1 B_j
                                  \operatorname{diag}_i(q_{il,j})
                                                      \doteq0 .
  \]
  At a row \(i\) its derivative in the tested column has components \(A_jx_l\) and \(q_{il,j}B_jy_l\).
  The normalization by the physical increment in that row is valid off the \(o(n^2)\) failed candidate positions of the [internal experiment](Yin_C_F0631_v1.md#fresh).
  For an arbitrary upper law use the [successive row bases](Yin_C_F0688_v1.md#count) with the actual coefficients of this one experiment.
  For each \(i\) use the normalized directions
  \[
       (A_j x_k,q_{ik,j} B_j y_k)
  \]
  at all remaining passing columns \(k\) of that letter.
  They have bounded dimension, independent of the size.
  Each of the disjoint bases there represents the direction at a retained column \(l\) with coefficients of modulus at most one.
  Counting the removed columns and failed cutoffs over all rows gives its (10) with any prescribed loss at a typical column.
  Excluding the bounded supports, exposed centers and a possible additional incident site costs sublinear size in each row.
  The case of the zero pair at \(l\) still gives the relation modulo the ranks of the inverse repairs by the intertwining identity.
  For a fixed \(l\) expose its incident records in the variation so that all the ratios in this direction are old.
  The [exact correction](Yin_C_F0688_v1.md#variation) uses just the two physical systems, the complementary ranks, and this one prescribed direction per row.
  Its rank and norm charges do not require a matching of middle types or any assertion about signs on the remaining pairs.
  In that proof the rank is first tested at a prescribed positive fraction \(\nu\).
  Discarding \(J_0^c\) in the observed variation costs at most \(\eta n\) in that rank.
  Use the successful prediction coefficients on \(J_0\) as \(\dim Z_0\) additional old scalar variables in the exact corrected equations of the [interpolation count](Yin_C_F0688_v1.md#interpolation).
  Surjectivity onto the selected scalar rows is unchanged since these coefficients can be held fixed in the correction.
  The old variables added for the independent columns and the losses from removing the exposed menu centers before forming the rectangle are \(o(n)\).
  Taking \(\eta\) below a sufficiently small multiple of \(\nu\) leaves a positive linear saving in the old variables.
  For the one-sided and simultaneous variations take the interpolation degree after the prescribed exponential rate for all set choices and fixed menus, and the small fresh fraction after that degree, as in the two counts.
  The rank tolerances precede these choices.
  The menu at fixed exposed centers uses only records incident to them, so the remaining unordered pairs used in the count keep their original laws.
  This uses a union over choices before any selection of a positive section.
* Complete the basis of \(\mathscr Q_2\) by single \(A_j\)'s as in [the assembly on the first power](Yin_C_F0688_v1.md#first).
  The map \(C\mapsto[E\mapsto y_l'(E C)]\) from \(\mathscr J_1'\) intertwines the primed system into \(V\), with the corresponding output map.
  Neither map needs to be injective.
  It replaces the primed term by \(\mathsf p\,t G_V(V_j y_l')\operatorname{diag}_i(q_{il,j})\) modulo the inverse repair ranks.
  The same restriction argument identifies the unprimed second power in the first power.
  Use \(D_2\) on the original basis and \(-q_{il,j}V_j y_l'\) on the added elements.
  This gives \(s_lG_1\doteq\mathsf p\,tG_V D\), and localization on finitely many cells gives the last line of (9) also for the other \(j\)'s.
  The [transfer on inputs](Yin_C_F0631_v1.md#inputs) gives the first two lines.
  In taking fixed rank tolerances one uses the tight singular bounds at each preceding required rank tolerance, cutting any additional large directions first at a fixed constant for that tolerance.
  For example \(D/\|s_l|_{\mathscr J_1}\|\) has such bounds from the full observed inverse on the finitely many cells when the denominator exceeds \(\theta e^{8192h}\).
  Below this threshold use the zero replacement there.
  The [linear precision of the filter](Yin_C_F0671_v1.md#transport) applies after normalizing the larger row, with the same threshold \(e^{5000h}\theta/\|s_l|_{\mathscr J_1}\|\) as in the assembly.
  Thus only \(\theta e^{C h}\) is lost on restoring its size.
  The initial fixed exponential form of the threshold in those variations is immaterial by common rescaling of the two rows, since (7) uses a linear subspace.

All choices involving incident centers can be made in the estimate for a fixed prescribed set of centers before using the union over their locations.
For one extra incident phase site exclude it from the fresh sets and the tested columns, and make all its records old as in the one-site argument cited above.
There is no need to test a prescribed column that is itself such a center.
For fixed masks and locations all other prescribed columns, including the independent Gaussian lists, use only their own records or independent data.
These restrictions are followed by the stated unions.

The individual source and input comparisons use the actual diagonal on ordinary sites.
As in [the conditional diagonal reduction](Yin_C_F0722_v1.md#diagonal), one can fix a further path with average truncated square tending to zero, reassign \(o(n)\) initial sites in the tests only, and include them in the omission.
If the average of the summed truncated squares is \(a_n\), the union of the sites above \(a_n^{1/4}+1/n\) in any letter has size at most \(n\sqrt{a_n}\) for large sizes.
The actual retained diagonal terms are bounded and enter all old equations exactly, with no error proportional to a possibly unbounded solution.
Both the inverse repair and full rank comparisons on the original square may charge the reassigned axes in rank.
The finite physical solution is never replaced by one on the modified matrices.
The pathwise estimates return the convergence of failure probabilities by bounded convergence on further subsequences.

Only the joint lower bound with \(t\) has been used on the primed system.
Formula (9) makes no assertion at \(C=I\) when the identity is outside \(\mathscr J_1\).
In particular boundedness or reconstruction of a scalar observation at every site requires another argument.

## Current assessment

[Selected decision](#decision-first-power-reviewed)

## Assessment history

### Decision first-power-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:36 |
| status | open |
| reason | The variation keeps the physical direction of the last letter, and the two comparisons take place on the first noise power. The step uses the full observed inverse for localization after charging the missing coordinates in rank. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [First-power comparison](#statement) | All flags, original entries, prescribed tolerances and the actual ratios of the internal experiment. |
| argument | [Systems](#argument) | First two powers and the linear dual with the observation. |
| argument | [Site maps](#first) | The three relations (9), their exceptional sets and linear precision. |
| argument | [Restricted observations](#steps) | Individual comparison, one-column variation, predictions and the conditional diagonal. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [affine realization and original samples](Yin_C_F0762_v1.md#statement) | Realization and sampling rule only. |
| dependency | [strict flags on the three groups](Yin_C_F0628_v1.md#actions) | Flag and middle group conventions. |
| support | [array model](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization and (L-off). |
| dependency | [fixed signed coordinates](Yin_C_F0653_v1.md#signed) | Channel coordinates on all groups. |
| dependency | [normalization and auxiliary substitution](Yin_C_F0653_v1.md#flip) | Auxiliary reversals and bases. |
| dependency | [the individual comparison](Yin_C_F0683_v1.md#transport) | First omission, Gaussian lists and scale conventions only. |
| dependency | [the full equations and the additional lists](Yin_C_F0758_v1.md#regular) | Preparations and extra independent lists only. |
| dependency | [incident phase lists](Yin_C_F0762_v1.md#transfer) | One additional site excluded from the fresh sets. |
| dependency | [prediction space from the incident records](Yin_C_F0755_v1.md#menu) | Menu dimensions and exposure of the records. |
| dependency | [internal experiment](Yin_C_F0631_v1.md#fresh) | Actual ratios and the magnitude test. |
| dependency | [interpolation count](Yin_C_F0688_v1.md#interpolation) | Finite tolerance intensities, exact linear constraints and savings in the polynomial count. |
| dependency | [individual spaces and their first two noise powers](Yin_C_F0688_v1.md#algebra) | Powers of the individual ideal, the source systems and the observation. |
| dependency | [localized lower bound (3)](Yin_C_F0631_v1.md#observability) | Localized inversion using both the observation and the noises. |
| dependency | [normalized left and right module calculation](Yin_C_F0683_v1.md#regular) | Simple types and regular restrictions, without a single-type conclusion. |
| dependency | [the assembly on the first power](Yin_C_F0688_v1.md#first) | The assembly (12)–(13) on the first power, inverse repairs and threshold choices. |
| dependency | [one-sided source variation (7)](Yin_C_F0688_v1.md#second) | Individual first-power estimate and the source comparison on the second power. |
| dependency | [the linear row test](Yin_C_F0700_v1.md#cap) | Uniformity over masks using the copied rows. |
| dependency | [projected row argument](Yin_C_F0700_v1.md#statement) | Projected estimate at fixed exponential rates. |
| dependency | [projection on the old variables](Yin_C_F0631_v1.md#transport) | Old source projection and the missing coordinates in its codimension. |
| dependency | [simultaneous variation at one column (8)](Yin_C_F0688_v1.md#pair) | Variation (8) at a single column. |
| dependency | [successive row bases](Yin_C_F0688_v1.md#count) | Disjoint bases for the prescribed varied direction. |
| dependency | [exact correction](Yin_C_F0688_v1.md#variation) | Correction in the physical systems with the given direction. |
| dependency | [transfer on inputs](Yin_C_F0631_v1.md#inputs) | Input filter after localization. |
| dependency | [linear precision of the filter](Yin_C_F0671_v1.md#transport) | Thresholds in the normalized input estimate. |
| dependency | [the conditional diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Restriction of tests to ordinary diagonals and subsequence argument. |

### Decision first-power-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:43 |
| status | proved |
| reason | The independent review verifies the actual two orientations, the simultaneous observation and interpolation counts and the absolute precision on the first noise power. The minimal trace representation supplies strict dimension growth on the kernel of the observation for the localized inverse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [First-power comparison](#statement) | All flags, original entries, prescribed tolerances and the actual ratios of the internal experiment. |
| argument | [Systems](#argument) | First two powers and the linear dual with the observation. |
| argument | [Site maps](#first) | The three relations (9), their exceptional sets and linear precision. |
| argument | [Restricted observations](#steps) | Individual comparison, one-column variation, predictions and the conditional diagonal. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [affine realization and original samples](Yin_C_F0762_v1.md#statement) | Realization and sampling rule only. |
| dependency | [strict flags on the three groups](Yin_C_F0628_v1.md#actions) | Flag and middle group conventions. |
| support | [array model](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization and (L-off). |
| dependency | [fixed signed coordinates](Yin_C_F0653_v1.md#signed) | Channel coordinates on all groups. |
| dependency | [normalization and auxiliary substitution](Yin_C_F0653_v1.md#flip) | Auxiliary reversals and bases. |
| dependency | [the individual comparison](Yin_C_F0683_v1.md#transport) | First omission, Gaussian lists and scale conventions only. |
| dependency | [the full equations and the additional lists](Yin_C_F0758_v1.md#regular) | Preparations and extra independent lists only. |
| dependency | [incident phase lists](Yin_C_F0762_v1.md#transfer) | One additional site excluded from the fresh sets. |
| dependency | [prediction space from the incident records](Yin_C_F0755_v1.md#menu) | Menu dimensions and exposure of the records. |
| dependency | [internal experiment](Yin_C_F0631_v1.md#fresh) | Actual ratios and the magnitude test. |
| dependency | [interpolation count](Yin_C_F0688_v1.md#interpolation) | Finite tolerance intensities, exact linear constraints and savings in the polynomial count. |
| dependency | [individual spaces and their first two noise powers](Yin_C_F0688_v1.md#algebra) | Powers of the individual ideal, the source systems and the observation. |
| dependency | [localized lower bound (3)](Yin_C_F0631_v1.md#observability) | Localized inversion using both the observation and the noises. |
| dependency | [normalized left and right module calculation](Yin_C_F0683_v1.md#regular) | Simple types and regular restrictions, without a single-type conclusion. |
| dependency | [the assembly on the first power](Yin_C_F0688_v1.md#first) | The assembly (12)–(13) on the first power, inverse repairs and threshold choices. |
| dependency | [one-sided source variation (7)](Yin_C_F0688_v1.md#second) | Individual first-power estimate and the source comparison on the second power. |
| dependency | [the linear row test](Yin_C_F0700_v1.md#cap) | Uniformity over masks using the copied rows. |
| dependency | [projected row argument](Yin_C_F0700_v1.md#statement) | Projected estimate at fixed exponential rates. |
| dependency | [projection on the old variables](Yin_C_F0631_v1.md#transport) | Old source projection and the missing coordinates in its codimension. |
| dependency | [simultaneous variation at one column (8)](Yin_C_F0688_v1.md#pair) | Variation (8) at a single column. |
| dependency | [successive row bases](Yin_C_F0688_v1.md#count) | Disjoint bases for the prescribed varied direction. |
| dependency | [exact correction](Yin_C_F0688_v1.md#variation) | Correction in the physical systems with the given direction. |
| dependency | [transfer on inputs](Yin_C_F0631_v1.md#inputs) | Input filter after localization. |
| dependency | [linear precision of the filter](Yin_C_F0671_v1.md#transport) | Thresholds in the normalized input estimate. |
| dependency | [the conditional diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Restriction of tests to ordinary diagonals and subsequence argument. |
| review | [Independent review](../audits/reviews/Yin_R_F0770_v1.md#finding) | Independent review of first-power comparisons at arbitrary strict flags with missing observations. |
