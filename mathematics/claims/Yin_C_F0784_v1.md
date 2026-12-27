---
author: Yin
---

# Gaussian probes when the initial site sets can use the probe draws

<a id="statement"></a>
## Earlier and current masks

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the ordered derivative tests](Yin_C_F0781_v1.md#statement) on coordinate subspaces.
The endpoints of a current insertion use the current subspace, and the argument groups can use both current and earlier subspaces.
The chosen masks may need to take account of the Gaussian columns already in the physical equations.
Here we show how to avoid having to select the masks independently of those probes.

Condition on arbitrary data independent of the probe draws.
Use a bounded list of masks, each an arbitrary diagonal coordinate projection on \(n\) sites, with at most \(k\) independent vector arguments of dimension at most \(C n\) in each test, allowing a fixed number of channel copies.
Take
\[
           g_0=n/(\log n)^6,\qquad
                      M=\lceil(\log n)^7\rceil .
\]
For each mask choice allow \(\exp(C_1 n)\) prescribed scalar multilinear polynomials of positive degree at most \(k\), homogeneous of degree one in each of their used argument groups.
Use each argument with its own mask, using the same mask on all occurrences of that argument.
The coefficients on the masked domains can be arbitrary functions of the conditioned data and the masks.
Take \(M\) independent tuples of independent centered circular Gaussian arguments of covariance \(I/n\), with the masks applied when evaluating.

With probability tending to one, simultaneously for every choice of masks and **each** polynomial \(P\) of positive maximum coefficient modulus \(s_P\) on those domains, more than half of the tuples satisfy
\[
                         |P(\Omega)|> e^{-g_0}s_P .                  \tag{1}
\]
Every tuple can also be required to have all its unmasked norms at most \(n\).
There is no assertion that one tuple works for the entire exponential family at once.

We give [the consequence for a single failed relative test](#relative) and verify [use in the first-power observations](#readings).
In particular, for a fixed number of distinct probe masks, the first-power and weighted direction estimates permit the current mask for some argument groups and different earlier masks for the rest.
The [support calculation](#support) allows all \(M\) tuples in the translations of a fresh test on a complementary square under the conditions there.
It does not prove a choice of omission for an arbitrary equation.

<a id="argument"></a>
## One frequent success per polynomial

At fixed masks choose a monomial of modulus \(s_P>0\) in the scalar coordinates that remain, collecting coefficients with all variable identifications in force.
For \(d\) used argument groups the [single-tuple coefficient estimate](Yin_C_F0720_v1.md#probe) gives
\[
         \Pr\{|P(\Omega)|\le e^{-g_0}s_P\}\le d n e^{-2g_0/d}.
\]
Indeed the coefficient of a chosen coordinate in one group has a monomial of the same modulus in the remaining groups.
Apply induction there at threshold \(e^{-(d-1)g_0/d}s_P\).
Off the resulting exceptional set, conditional on all other coordinates, the remaining Gaussian coordinate has to belong to a disk of radius at most \(e^{-g_0/d}\).
Its density is at most \(n/\pi\).
For \(d=1\) use the same disk calculation with the nonzero constant coefficient directly.

At least \(M/2\) failures for a fixed polynomial cost at most
\(2^M(k n e^{-2g_0/k})^{M/2}\).
Here \(M g_0\ge n\log n\), so the assertion follows by taking the union over the exponential list and over the bounded number of masks, with \(2^n\) choices per mask.
The unmasked norm bounds hold by the exponential moment of the squared Gaussian norm, or just by the second moment and \(M=o(n)\).
This proves (1).

<a id="relative"></a>
## Reduction to a positive event on one tuple

For a fixed application take the paired insertion directions of the ordered derivative tests, with the original \(X\) and channel coefficients given before the probes, or specified for each mask choice before the probes.
Use the relative threshold \(e^{400 g_0}\).
If the relative comparison fails, reduce to one polarized multilinear part and a pair of inserted site units.
More precisely decompose into the boundedly many multihomogeneous parts in the arguments.
On the original product of balls the norm of each part is bounded by the total norm by integrating independent unit scalar rotations.
Polarization by using independent copies within each group costs only a degree-dependent constant.
Indeed extract the product of the scalar variables after replacing a vector of degree \(d\) by the sum of \(d\) unit vectors with scalar multipliers of modulus \(1/d\), and divide by \(d!\).
This gives a bound \(d^d/d!\) per argument.
The resulting multilinear form recovers the part on the diagonal, and polarization commutes with the derivative in \(X\).
The degrees in (4) and (5) of the ordered tests are bounded and all endpoints of the preceding insertions are included as separate arguments in this operation.

Expand the two current endpoints in their coordinate bases and use the triangle inequality.
A relative failure therefore implies that for one part with largest unprobed coefficient modulus \(\sigma_*\), one polynomial given by the derivative at a pair of current site units has maximum coefficient modulus
\[
                       s_P>e^{300g_0}\sigma_* .                      \tag{2}
\]
Indeed the derivative has at most \((C n)^k\) scalar coefficients and the endpoint expansion costs at most \(n^2\), while \(\sigma_*\) is bounded by a fixed multiple of the original norm.
This argument includes a zero original norm, when a nonzero derivative still gives (2).
It applies as well after a decomposition into a fixed number of prescribed summands.
There are only polynomially many derivatives for each fixed choice of masks and bounded list of parts.

Suppose along a subsequence a failure occurs with probability bounded below for masks chosen by any rule using the conditioned data and even **all** the Gaussian tuples.
Select a witnessing derivative as in (2) before an additional uniform draw of a tuple index.
By (1), with probability bounded below, the indexed tuple has
\[
                         |P(\Omega)|>e^{299g_0}\sigma_* ,
\]
where the inequality follows from (2) even at \(\sigma_*=0\).
A bounded list of choices of parts and directions can be reduced to a fixed one on a subsequence.
The endpoint units may still vary and may instead be tested simultaneously in the eventual upper estimate.
The index can be kept as an extra independent variable in any subsequent averaging over boxes.
If the initial masks and coefficient formulas are fixed throughout such a box, all probes at that index use exactly the same arguments on its corners.
This implication of a positive event uses no postselection independence of the masks and the tuples.

<a id="readings"></a>
## Using only the indexed tuple in the observations

Use [the first-power hypotheses](Yin_C_F0766_v1.md#statement) with a fixed number of solution and probe columns.
Change the common mask on the additional Gaussian probes to a fixed number of masks, one per independent argument, allowing copies and fixed profile multipliers as in that test.
The statements for [the rational predictions](Yin_C_F0774_v1.md#statement) and [the weighted direction](Yin_C_F0772_v1.md#statement) continue to hold under their respective hypotheses with this modification.

To check the change, at fixed masks the prescribed probe columns enter the projected and interpolation estimates as old columns, each formed from an independent argument, with the original multiplier list and the same number of columns.
The [full equations](Yin_C_F0758_v1.md#regular) still have exactly these additional source spaces.
In [the projected comparison and cap test](Yin_C_F0766_v1.md#steps) take the union over at most \(2^{c n}\) masks for a fixed \(c\), increasing the arbitrary fixed exponential rate for the projected test and the copy count for the cap test before decreasing the small fraction there.
The estimates in that proof for fixed masks use only fixed prescribed columns independent of the tested rectangle.
No new channel variables are needed.
In the first-power interpolation, including the rational prediction argument, the masks likewise specify old coefficients at fixed choices.
Their cost adds just \(c n\log2\) to the log of the menu size, after the observation and rank tolerances have been prescribed.
This does not change the direction argument after the first-power comparison, which makes no further use of the probe law.
The upper event thus obtained is simultaneous over all the masks for a single tuple with its original law.

For (1) there are many tuples.
Only the independently indexed tuple is needed for these last assertions.
Its marginal is precisely the required tuple, independent of the original arrays and the independent unmasked border lists.
The bound just proved already holds over all choices of masks and over the other specified choices in the original estimates.
Consequently the probability of failure at that index tends to zero **before** intersecting with any failure in (2).
No union over the \(M\) tuple estimates is necessary.
As in the original statements any use on incidence menus, or of other data entering a specified prediction, still has to meet the hypotheses of those estimates.

<a id="support"></a>
## All probe columns as old translations on a complementary square

Here are precise sufficient conditions for counting the whole bank in [a conditional test of the form (80)](Yin_C_F0770_v1.md#statement), including [the two-orientation test](Yin_C_F0780_v1.md#rectangle).
Condition on every unmasked probe draw before the fresh rectangle.
The probes were independent of the entries.
For a fixed fresh support \(F\), let \(\pi=\pi_{F^c}\).
Use a bounded list of site matrices \(A_t\) whose restrictions \(\pi A_t\pi\) are in the span of a bounded list prescribed before that rectangle.
The coefficients in the span may be arbitrary.
Suppose the additional probe terms after restricting the equation are linear combinations of
\[
                        \pi A_t\pi\, Z D g,                          \tag{3}
\]
where \(D\) is a prescribed diagonal profile from a fixed finite list and \(g\) is any scalar channel of any unmasked probe in the bank.
For a fixed number of earlier masks \(Z\) and a common current mask specified off \(F\), all these terms belong to a prescribed space of dimension \(O(M)\).
Indeed take the images of the individual columns under the bounded list spanning the complementary restrictions and sum their spans.
The same is true with a bounded number of fixed profile lists for the different groups.

In the short-range [argument with disjoint violations](Yin_C_F0764_v1.md#choice), the final \(F\) contains each previous temporary omission.
If the current mask during selection is a fixed coordinate mask with the temporary omission deleted, (3) uses exactly the same columns as the fixed mask for every such violation.
The earlier masks are fixed during this selection.
The combined translation still has dimension \(O(M)=o(n)\).
All choices of the fixed and earlier masks can be included in the union for (80) by increasing its prescribed exponential rate by a fixed constant.
Thus the eventual selection may use all the probe draws and the actual earlier masks.
If the earlier masks use some tested entries, use this union on the original conditional experiment for each fixed choice, without conditioning on that earlier selection.
The same argument permits an already selected mask in a later single-violation test.

These assertions only concern the indicated complementary restrictions.
For example, the intermediate columns \(A_t\mathbb C^F\) of a matrix depending on the fresh entries need not be old.
In using (3) they must already have been accounted for, as in [the restoration calculation](Yin_C_F0770_v1.md#restore).
Likewise the choice of a mask using the probes cannot change the conditioned coefficient data of (1) except through the menu specified in advance.

## Current assessment

[Selected decision](#decision-masked-bank-reviewed)

## Assessment history

### Decision masked-bank-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:33 |
| status | open |
| reason | Using a polylogarithmic number of independent probes permits selecting a mask from their draws. The argument retains one independently indexed tuple in the observations. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Gaussian tuples and masks](#statement) | A majority estimate for each masked polynomial, with an independent uniform index after choosing the witness. |
| argument | [Simultaneity](#argument) | Multilinear coefficients and a union over all possible masks. |
| argument | [Derivative failure](#relative) | Polarization and retention of a positive event on the indexed tuple. |
| argument | [First-power observations](#readings) | A bounded number of earlier and current masks in the fixed-size tuple. |
| argument | [Fresh rectangles](#support) | Counting the bank only on the indicated complementary square. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the ordered derivative tests](Yin_C_F0781_v1.md#statement) | Domains for earlier and current arguments. |
| dependency | [single-tuple coefficient estimate](Yin_C_F0720_v1.md#probe) | Induction on independent Gaussian groups. |
| dependency | [the first-power hypotheses](Yin_C_F0766_v1.md#statement) | Full observations including fixed probes. |
| dependency | [the rational predictions](Yin_C_F0774_v1.md#statement) | Menu rate for bounded local rational predictions. |
| dependency | [the weighted direction](Yin_C_F0772_v1.md#statement) | Passage to weighted physical comparisons. |
| dependency | [full equations](Yin_C_F0758_v1.md#regular) | Old source spaces with the independent border lists. |
| dependency | [the projected comparison and cap test](Yin_C_F0766_v1.md#steps) | Union over masks in the projected comparisons. |
| dependency | [a conditional test of the form (80)](Yin_C_F0770_v1.md#statement) | Prescribed translation costs in the fresh test. |
| dependency | [the two-orientation test](Yin_C_F0780_v1.md#rectangle) | Reflected entries in the same test. |
| dependency | [argument with disjoint violations](Yin_C_F0764_v1.md#choice) | Final union of supports containing earlier temporary omissions. |
| dependency | [the restoration calculation](Yin_C_F0770_v1.md#restore) | Restriction at intermediate sites. |

### Decision masked-bank-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:39 |
| status | proved |
| reason | Independent review verifies the simultaneous Gaussian test, retention of the unprobed part scale, marginal observation at the independent index and the complementary translation count. I adopt only those assertions under their specified restrictions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Gaussian tuples and masks](#statement) | A majority estimate for each masked polynomial, with an independent uniform index after choosing the witness. |
| argument | [Simultaneity](#argument) | Multilinear coefficients and a union over all possible masks. |
| argument | [Derivative failure](#relative) | Polarization and retention of a positive event on the indexed tuple. |
| argument | [First-power observations](#readings) | A bounded number of earlier and current masks in the fixed-size tuple. |
| argument | [Fresh rectangles](#support) | Counting the bank only on the indicated complementary square. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the ordered derivative tests](Yin_C_F0781_v1.md#statement) | Domains for earlier and current arguments. |
| dependency | [single-tuple coefficient estimate](Yin_C_F0720_v1.md#probe) | Induction on independent Gaussian groups. |
| dependency | [the first-power hypotheses](Yin_C_F0766_v1.md#statement) | Full observations including fixed probes. |
| dependency | [the rational predictions](Yin_C_F0774_v1.md#statement) | Menu rate for bounded local rational predictions. |
| dependency | [the weighted direction](Yin_C_F0772_v1.md#statement) | Passage to weighted physical comparisons. |
| dependency | [full equations](Yin_C_F0758_v1.md#regular) | Old source spaces with the independent border lists. |
| dependency | [the projected comparison and cap test](Yin_C_F0766_v1.md#steps) | Union over masks in the projected comparisons. |
| dependency | [a conditional test of the form (80)](Yin_C_F0770_v1.md#statement) | Prescribed translation costs in the fresh test. |
| dependency | [the two-orientation test](Yin_C_F0780_v1.md#rectangle) | Reflected entries in the same test. |
| dependency | [argument with disjoint violations](Yin_C_F0764_v1.md#choice) | Final union of supports containing earlier temporary omissions. |
| dependency | [the restoration calculation](Yin_C_F0770_v1.md#restore) | Restriction at intermediate sites. |
| review | [Independent review](../audits/reviews/Yin_R_F0788_v1.md#finding) | Independent review of Gaussian probes with masks chosen from the draws. |
