---
author: Yin
---

# Selecting a common omission from violations on the original equations

<a id="statement"></a>
## A criterion for several systems and changing inputs

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider finitely many systems of inequalities on the physical solutions.
The coefficients in a solution can change when a site is omitted, as can the mask of the right-hand side.
The calculation below permits these changes when each individual violation can be tested again on the final support, **retaining the original solution**.
The order of the violations, use of complementary equations and long-range implication were developed for Yin on 2026-12-27.

Use the [conditional rectangle with restoring columns](Yin_C_F0770_v1.md#statement), including [both physical orientations](Yin_C_F0780_v1.md#rectangle) and [the integrated direction version](Yin_C_F0786_v1.md#rectangle).
We use \(h_0\) for the rectangle scale in those results.
Use their fixed bounds on the number of letters, the dimension of each coefficient space and of the combined incidence directions, and the number and degrees of parameters of the restoring columns.
Take \(m\to\infty,\ m=o(n)\), with \(n\gamma_n^2=o(m)\) and \(o(mn)\) bad triples as there.
All changes and mask selections below are taken on given data before a specified product of remaining bits.
In the short test we consider **each possible** choice on this product.
In the long test we consider the sampled member only.
For instance one can use [the sparse product of differences](Yin_C_F0783_v2.md#sampling), including prescribed values on the candidate edges.
Those entries need no variance lower bound.
The independent positions must still satisfy the stated rectangle hypotheses under their laws before using the tested data.

Each system has a specified input domain \(I\subset[n]\).
Start with any allowed initial omission \(T_0\) of size at most \(m\).
At a temporary \(T\supset T_0\), test admissible witnesses of the system, possibly depending on the member, \(T\) and earlier masks.
Each witness assigns scalar costs \(v_p\ge0\) on \(I\setminus T\) and a scalar error \(e\ge0\).
Let \(J_k\) be a set of \(k\) largest costs with fixed tie breaking, and \(v_{(k)}\) its smallest cost.
Use just \(k\le |I\setminus T|\).
The desired inequality with a sufficiently small fixed \(c>0\) is
\[
           c k v_{(k)}^2
               \le\sum_{p\in I\setminus(T\cup J_k)} v_p^2+n e^2 .     \tag{1}
\]
Consider \(1\le k\le m\) in the short test and \(m<k\le\xi n\) in the long test, for a sufficiently small fixed \(\xi>0\).
The witness classes can have requirements depending on earlier systems' estimates at that witness.
In particular one can admit a physical solution in the second system only if it meets certain stable bounds off \(T\).
The tests must have measurable selections, for example by [the real quantifier convention](Yin_C_F0583_v1.md#convention).
If the witnesses depend on additional preliminary events, include the required properties in the tests or prove the stated implications when those events hold.

Here is a sufficient criterion for success.

* In the short selection, if there is a violation of (1) at \(T\), adjoin its \(J_k\) to \(T\).
  At a first crossing of at least \(m\) added sites, take one system accounting for a largest sum of the \(k\)'s.
  Let \(T_{\rm f}\) be the entire union, including the initial omission and all the other systems' additions.
  Require [the common representation below](#representation) for these violations of the selected system at the support \(F=T_{\rm f}\cap I\), with scale \(h_0=m\).
  One can test a specified larger support instead if it contains every selected \(J_k\) and has size at most \(6m\).
* At a single long violation for any \(T\supset T_0\) of size at most \(2m\), require the same representation with \(F=(T\cup J_k)\cap I\), \(h_0=k\), or with the analogous larger support of size at most \(6k\).
  Here the tested change values on the support can be the sampled offsets.
* In both requirements the conditional tests of the representation have their original fresh-entry laws.
  All discrete choices **in those conditional tests** together cost at most \(\exp(C_1 n)\) for a fixed \(C_1\).
  Fix these choices before testing a rectangle.
  The representation can be required only on additional high probability events, provided that on these events its existence implies the indicated conditional test with no further conditioning.
  In particular for the short test this implication must apply to the entire selected group, even if the violating members are different.

Then with probability tending to one there is a stopping omission \(T\) of size at most \(2m\) chosen without the remaining bits, with (1) in the short test.
It has (1) also on the sampled member in the long test.
This assertion is for a short selection with the given pre-bit data, including any earlier masks and any permitted auxiliary sample.
The [tail consequence](#tail) applies on each successful member to its admissible witnesses.
We give [sufficient restoration conditions](#restoration) and [a translation convention](#translations) for this criterion.
No physical reading on a particular matrix family is assumed to follow just from its rank bounds.

<a id="argument"></a>
<a id="representation"></a>
## An equation on the final support

Normalize each selected violation by \(v_{(k)}>0\) in its own witness, so the \(k\) designated sites have costs at least one.
The sum of squared exterior costs and \(n e^2\) is then below \(c k\).
This only specifies the numerical normalization used for the representation.
At the common \(F\) require, for each such normalized witness \(s\), a bounded number of equations indexed by \(a\),
\[
 \begin{split}
 Y_{sa}
    &=\sum_{p\in F,j}\big[
       T^{1}_{sa,pj}(\pi_{F^c} W_j e_p+d^1_{pj})
        +T^{2}_{sa,pj}(\pi_{F^c} Z_j e_p+d^2_{pj})\big]
           =U z_{sa}+y_{sa},\\
 &\hspace{12mm} y_{sa}\in\mathcal N,\qquad
                   \sum_{s,a}\|z_{sa}\|^2\le C c h_0 .               \tag{2}
 \end{split}
\]
An arbitrarily small extra allowance in the squared bound is permitted.
Here \(W,Z\) are the two physical orientations of the common fresh inputs, including the zero choices of any prescribed changes when those changes are placed in offsets.
One may use a single orientation.
The matrices \(T^1,T^2\) are arbitrary, possibly different for every witness, in the **same prescribed** spaces for each \(p,j\) satisfying the combined direction bounds of the rectangle test.
The offsets \(d^1,d^2\) and \(\mathcal N\) are also common, prescribed before the rectangle.
Require the dimension bound there on \(\mathcal N\).
Use one common \(U\) of its permitted form including the identity columns.
Require a common \(K_0\) with the operator and Hilbert–Schmidt bounds there.
In particular the numerical values of the allowed parameters of \(U\) and \(K_0\) can be selected at the witness with the entire rectangle known.

At a fixed positive multiple of \(h_0\) distinct designated sites require a direction of Euclidean norm one in the coordinates \((s,a)\) and a letter whose linear combination of the corresponding maps
\[
        K_0(T^{1}_{sa,pj}
                +T^{2}_{sa,pj}\operatorname{diag}_i q_{ip,j})         \tag{3}
\]
has a fixed positive fraction of singular values above a fixed positive constant.
The direction can depend on the site.
Use the prescribed phase of the two-orientation test or a fixed positive measure of direction lists for that column as in the integrated test, allowing a mixture of these choices across sites.
For a single orientation use the corresponding unpaired count.
All other terms at each such site may be arbitrarily large.
The fixed constants of these conditions are independent of \(c,\xi\) once these latter tolerances are sufficiently small.

<a id="selection"></a>
## Selection and the sampled member

In the short run the added supports are disjoint, with sizes \(k\le m\).
At a first crossing their total size is between \(m\) and \(2m\), and \(|T_{\rm f}|\le3m\).
Thus the selected system has at least \(m\) divided by the fixed number of systems in total designated sites.
The long case has \(k\) designated sites directly.
In particular requiring a signal on a fixed positive fraction of the designated sites suffices in both cases.

Use independent standard circular Gaussian multipliers on the equations in (2), and add them with these multipliers.
By [the singular count after Gaussian addition](Yin_C_F0786_v1.md#gaussian), with probability at least a fixed \(p>0\) the resulting maps supply the rectangle singular count on a fixed positive fraction of the scale \(h_0\), with decreased fixed thresholds.
This is applied separately to the indicated maps at each designated site, without assuming independence between sites.
For a single orientation the same subtraction of two independent possible scalar coefficients proves the count.
The expected squared norm of the resulting restoration vector is \(\sum_{s,a}\|z_{sa}\|^2\).
Use the conditional rectangle test at a rate exceeding \(C_1+2\), with the decreased signal constants.
Choose \(\xi\), the dimension allowances and its restoration threshold \(u\) accordingly and then \(c\) so small that Markov's inequality gives failure probability below \(p/2\) at \(u^2 h_0\) in the squared norm.
This permits also the small extra allowance in (2).
There exists a combination giving both conclusions.
The linear spaces for the maps contain the combined maps, and the same offsets and translation space are still in force.
Thus one event of the form (80) occurs.

The probability tends to zero after the stated union.
One need not enumerate histories of violating solutions or assignment lists in that count, since every crossing implies the existence of the single combined witness.
Only the prescribed spaces and other specifications of that rectangle test are counted.
This is the [short selection by disjoint additions](Yin_C_F0764_v1.md#choice) with the equations re-formed at the entire final support.
The short procedure must therefore stop before \(m\) additions in the count of sites, except with vanishing probability.
Use the first allowed stopping set under the selection convention, with a dummy choice on failure.
This uses no remaining bit because the short tests concerned all allowed choices of those bits and only the stated pre-bit data.
The same proof excludes long violations on the sampled member for all the required supports.
It uses the original law before conditioning on success of the short selection.

<a id="tail"></a>
## From most sites to every remaining site

For a successful member and an admissible witness suppose all but at most \(\lfloor\xi n\rfloor\) costs outside \(T\) on the input domain are at most \(e_1\).
Then
\[
                        \max_{p\in I\setminus T}v_p
                                     \le n^{O(1)}(e+e_1).            \tag{4}
\]
Indeed start at \(k=\min(|I\setminus T|,\lfloor\xi n\rfloor)\).
The squared tail below the largest \(k\) terms, plus \(n e^2\), is at most \(n(e_1^2+e^2)\).
Adding one term at a time by (1) costs at most \(1+1/(c k)\) at each index \(k\) down to one.
The product is bounded by \(\exp((1+\log n)/c)\).
The empty domain requires no test.
One may first use (4) on a stable system and then on another for which those stable bounds were part of the witness conditions.
This last implication only uses admissibility at the stopping set on the sampled member.

<a id="restoration"></a>
## A common representation for exterior inputs

We give details for verifying the right side of (2) in one useful case.
Use a bounded number of families of full site matrices \(A_\nu\) of bounded list lengths.
Their restrictions \(A_\nu^0=\pi A_\nu\pi,\ \pi=\pi_{F^c}\), are in prescribed fixed finite lists of matrices before sampling the rectangle, with coefficients polynomial of bounded degree in a fixed number of parameters common across the group of violations.
More general fixed row restrictions within \(\pi\) can be included as part of the full matrices.
Write \(A(w)=\sum w_\nu A_\nu\).
Use one bounded matrix \(K\) on the sample and a common nonnegative quadratic form \(v(w)^2\) per family such that
\[
                            |K A(w)|_2\le C v(w),\qquad
                   |M|_2=\|M\|_{\rm HS}/\sqrt n .
\]
This need only hold at the witness, before taking the linear combinations, for the full coefficient space.
Assume the indicator of success of these properties is used only as specified in the criterion.

Apart from a raw error of total squared norm \(O(c h_0)\) and prescribed translations, allow sums over exterior inputs of terms
\[
                A^0(w_p)(Z^0+E_s)e_p .                              \tag{5}
\]
Use any subcollection of the exterior inputs, with zero weights on unused sites.
The \(w_p\)'s depend on the equation \((s,a)\) and on the family.
The sum of their squared costs \(v(w_p)^2\) over all these indices and inputs is at most \(C c h_0\).
Here \(Z^0\) is a prescribed matrix on the complementary square with \(\|Z^0\|_{\rm HS}^2\le C n\).
Use boundedly many such choices.
One may impose the norm bound at the witness.
The \(E_s\)'s have bounded operator norm and may vary across violations, using one matrix for the sum within an equation and family.
Any raw error bound here concerns the actual uncontracted output.

As in [the restoration by common columns](Yin_C_F0770_v1.md#restore), truncate the singular values of \(Z^0\) above a sufficiently large fixed \(L\) to zero, writing \(Z'\) for the result.
Charge the images of the first \(\lceil C n/L^2\rceil\) left singular vectors under the **prescribed** lists in \(\mathcal N\).
This choice can be made without the norm event.
Use a common positive ridge \(\lambda'\) on the matrix of \(v^2\) and denote the columns of the inverse square root of that regularized matrix by \(a_\nu\).
Then \(v(a_\nu)\le1\), and
\[
             w_p=\sum_\nu a_\nu t_{\nu p},\qquad
                    \sum_\nu |t_{\nu p}|^2
                                    =v(w_p)^2+\lambda'\|w_p\|^2 .
\]
The ridge can be taken arbitrarily small at the finite group of witnesses, so the sum of all the extra costs fits the allowed additional error in (2).
For each family use the common blocks
\[
                   A^0(a_\nu) Z',\qquad A^0(a_\nu)
\]
in \(U\), besides identity.
Allow the entries of the finitely many \(a_\nu\)'s themselves as parameters.
The blocks have the specified degree and number of columns.
The restoring coefficients of the first blocks are \(t_\nu=(t_{\nu p})_p\), and of the second blocks \(E_s t_\nu\).
These coefficients have the required sum of squared norms.
A bounded raw residual goes into the identity columns.
Take \(K_0=\pi_{(K\mathbb C^F)^\perp}K\), so
\(\|K_0 A^0(a_\nu)\|_{\rm HS}\le\|K A(a_\nu)\|_{\rm HS}\le C\sqrt n\).
Consequently \(\|K_0 U\|_{\rm HS}^2=O_L(n)\).
The incurred output projection and the input restrictions cost at most \(2|F|\) in singular counts on maps with both restrictions.
Other previously prescribed coordinate restrictions are charged separately if needed.

There is no need to specify \(L\) before the surviving fraction of singular values is known.
First reserve a fixed small fraction of that rank for the other translations.
Then choose \(L\) large so the images of the discarded singular vectors fit the remaining rank allowance.
In the comparison of \(K_0\) with \((U U^*)^{-1/2}\) in the projected row proof, one can reserve a further fixed fraction of this same rank, using a larger norm cutoff depending on \(L\).
The singular threshold may decrease while the rank fraction remains fixed.
For the clipped sums in that proof divide the tested matrices by the new threshold and multiply back after the incidence count.
The allowable codimensions therefore depend on the fraction alone, as in the restoration argument.
Then take the small disk tolerance sufficiently small.
The same reasoning applies to the integrated count by first taking its fixed fraction and probability thresholds.

<a id="translations"></a>
## Translations shared by the violations

The full conditional space \(\mathcal N\) can include any prescribed small fractional dimension allowed by the rectangle test.
Here are some conventions for additional terms, subject to the same total dimension bound.

* For the short group one may need to remove possible changes on columns in \(F\).
  When each such column has at most \(a_n\) possible changed positions and \(a_n m=o(n)\), add their neighbor axes and their images by the **prescribed complementary** matrix lists.
  This costs \(O(a_n m)=o(n)\) dimensions.
  In the long range use the sampled values as the common offsets, prescribed at the conditional exposure.
* A bounded number of additional supports of bounded size per violation contributes \(O(m)\) axes at a short crossing and \(O(1)\) at a long violation.
  Their images under the same fixed number of complementary matrices have these same orders.
  Only their union is used in the test.
  The fixed bound on the number of such sites per violation can thus be imposed after choosing the small fractional dimension and endpoint allowances.
* For the [bank of probe columns](Yin_C_F0784_v1.md#support) use a fixed number of earlier masks and a current coordinate mask with the temporary omission deleted.
  On the complement of the final \(F\) within the system domain, all current masks agree with the prescribed one.
  Thus all the scalar profiles of these columns, and their images under the prescribed complementary matrices, cost \(o(n)\) dimensions as there, even when the size of the whole bank grows as \(\lceil(\log n)^7\rceil\).
  Any additional rows outside the input domain in this application must be discarded or separately accounted for.
* When the permitted matrix lists themselves multiply further random inputs, it is the complementary restrictions in (5) that must be prescribed in the conditional experiment.
  For intermediate columns in \(F\) one must reapply the original equations so those inputs are among the tested terms on the left of (2) or have another justified representation.
  Moving an arbitrary image of a fresh column into a presumed old space is not justified by a bound on dimension alone.

All support choices above can be drawn from a bounded number of subsets of \([n]\), including the possible earlier masks.
If so their union costs only \(\exp(O(n))\) in the prescribed test count even when the selected subsets are adapted to the data.
Any further parameters or discrete choices must still satisfy the stated conditions.

## Current assessment

[Selected decision](#decision-common-violations-reviewed)

## Assessment history

### Decision common-violations-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:04 |
| status | open |
| reason | The final-support criterion combines several systems of violations using the same conditional test. Independent review is pending for the restoration with differing changes and the resulting implication. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion for one omission](#statement) | Short selection with several systems, long estimate on the sampled member and the scope of the common representation hypothesis. |
| argument | [Final support](#argument) | Required joint data and signals for the restored equations. |
| argument | [Selection](#selection) | Common coefficients in the Gaussian sum and the union of conditional tests. |
| argument | [Tails](#tail) | From most to all retained inputs on an admissible witness. |
| argument | [Changing exterior inputs](#restoration) | One numerical form and a common representation with differing changes. |
| argument | [Translations](#translations) | Dimension and costs of the complementary terms at the final set. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [conditional rectangle with restoring columns](Yin_C_F0770_v1.md#statement) | Fresh test, old coefficient spaces, and restoration bounds. |
| dependency | [both physical orientations](Yin_C_F0780_v1.md#rectangle) | Test for columns with a common physical entry and its reflection. |
| dependency | [the integrated direction version](Yin_C_F0786_v1.md#rectangle) | Optional integrated signal premise. |
| dependency | [the sparse product of differences](Yin_C_F0783_v2.md#sampling) | Scales of the conditional law and possible changes. |
| dependency | [the real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurable choice by rank tests. |
| dependency | [the singular count after Gaussian addition](Yin_C_F0786_v1.md#gaussian) | Signal count in the presence of arbitrary other summands. |
| dependency | [short selection by disjoint additions](Yin_C_F0764_v1.md#choice) | Selection by disjoint witnesses. |
| dependency | [the restoration by common columns](Yin_C_F0770_v1.md#restore) | Projection and limits for the common normalized columns. |
| dependency | [bank of probe columns](Yin_C_F0784_v1.md#support) | Earlier and current probe masks through the whole run. |

### Decision common-violations-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:09 |
| status | proved |
| reason | Independent review verifies the common representation criterion, the summation over violations from several systems and the separate short and sampled long tests. I adopt the conditional result only, with the original solution required on the final support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion for one omission](#statement) | Short selection with several systems, long estimate on the sampled member and the scope of the common representation hypothesis. |
| argument | [Final support](#argument) | Required joint data and signals for the restored equations. |
| argument | [Selection](#selection) | Common coefficients in the Gaussian sum and the union of conditional tests. |
| argument | [Tails](#tail) | From most to all retained inputs on an admissible witness. |
| argument | [Changing exterior inputs](#restoration) | One numerical form and a common representation with differing changes. |
| argument | [Translations](#translations) | Dimension and costs of the complementary terms at the final set. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [conditional rectangle with restoring columns](Yin_C_F0770_v1.md#statement) | Fresh test, old coefficient spaces, and restoration bounds. |
| dependency | [both physical orientations](Yin_C_F0780_v1.md#rectangle) | Test for columns with a common physical entry and its reflection. |
| dependency | [the integrated direction version](Yin_C_F0786_v1.md#rectangle) | Optional integrated signal premise. |
| dependency | [the sparse product of differences](Yin_C_F0783_v2.md#sampling) | Scales of the conditional law and possible changes. |
| dependency | [the real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurable choice by rank tests. |
| dependency | [the singular count after Gaussian addition](Yin_C_F0786_v1.md#gaussian) | Signal count in the presence of arbitrary other summands. |
| dependency | [short selection by disjoint additions](Yin_C_F0764_v1.md#choice) | Selection by disjoint witnesses. |
| dependency | [the restoration by common columns](Yin_C_F0770_v1.md#restore) | Projection and limits for the common normalized columns. |
| dependency | [bank of probe columns](Yin_C_F0784_v1.md#support) | Earlier and current probe masks through the whole run. |
| review | [Independent review](../audits/reviews/Yin_R_F0794_v1.md#finding) | Independent review of common omissions from violations on the original equations. |
