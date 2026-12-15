---
author: Yin
---

# A single compression for the growing tail and a proposed test for the first index

<a id="tail"></a>
## Which part of the planar loss now remains

On 2026-12-15 UTC Yin's lead agent advanced the [two-column proposal](Yin_L_F0080_v7.md#goal) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
This concerns fixed complex scalar sums under (L-off), (D-trunc) and almost-sure negligibility of the *combined* positive diagonal logarithm truncated at \(\log n\).
There is no lower bound on the rate of dispersion of an individual edge.

The [second-index result](../claims/Yin_C_F0433_v1.md#decision-second-reviewed) with [independent review](../audits/reviews/Yin_R_F0437_v1.md#finding) uses a fixed disk and adjacent gap.
A fixed number of indices is then harmless.
For a growing list the gap can be much smaller than the singular logarithm under examination.
Moreover different disks could need different exceptional coordinates, and adding those coordinate spaces could cost the whole dimension.

Three changes by the lead agent resolve these issues for the tail from index two.

* The exterior inequality controls the rows of the inverse of a rectangular matrix and the projection onto its kernel at once.
  Thus [variable coordinate exceptions](../claims/Yin_C_F0434_v1.md#decision-exceptions-reviewed) decrease by a factor of four while the other dimension increases by at most three.
  The [independent review](../audits/reviews/Yin_R_F0438_v1.md#finding) covers the deterministic argument and the uniform initial-set choice.
* In [the disk estimate](../claims/Yin_C_F0435_v1.md#decision-local-reviewed), use the gap just to keep a large volume after deleting one site.
  Projecting the deleted axis off the corresponding image in an alternative configuration now gives a left vector testing the original columns at the **whole** loss scale.
  Work on a Schur complement so the ordinary coordinates suffice for normalization.
  Its holomorphic numerators are full minors containing the eliminated block.
  The lifting on the eliminated sites costs no error under the preceding exterior argument.
  The [independent review](../audits/reviews/Yin_R_F0439_v1.md#finding) includes the rates and uniform probability statement.
* The [assembled proof](../claims/Yin_C_F0436_v1.md#decision-tail-reviewed) uses a fixed mesh of small disks, dyadic levels and a lattice of determinant bounds.
  Only one lattice value per disk and index is used when discarding sets of small area.
  The [independent review](../audits/reviews/Yin_R_F0440_v1.md#finding) confirms the resulting joint count, summation and modified potential limit.

These decisions reduce the offset potential question for the stated model to the first singular logarithm.
The methods so far do not supply a second column at that index.

<a id="cube"></a>
## One central row and changes outside it

An agent-S and the lead agent proposed crossing changes at two different sites.
Write the shifted matrix at the central site \(j\) as
\[
           M=\begin{pmatrix} a&b\\ c&Y\end{pmatrix},
       \qquad H=Y^{-1},\quad y=-Hc,\quad w^{\mathsf T}=-bH .
\]
The first step would select a full cube of changes in separate groups of marks at \(j\).
The entries \(b,c\) are affine in the binary choices, with reflection built into their coefficients.
Require the same small full determinant at each vertex but a large principal determinant \(\det Y\) on most of one disk.
One can try repeated Cauchy–Schwarz on the product of the groups to keep a polynomial fraction of successful cubes.
Freezing the central data then leaves a family of external configurations on which the whole cube succeeds.
The number of axes can be a large constant, with the number of marks per group taken still larger.

A change at an external site \(i\) replaces \(Y\) by \(Y'=Y+e_i u+v e_i^{\mathsf T}\).
The change in the central Schur value is \(b(H-H')c\).
As a quadratic form on the central affine variables it has symmetric rank at most four.
If it is small on all the corners, all mixed quadratic coefficients are small.
So are all but at most four of the squares, since five large diagonal entries would contradict the rank bound by a determinant.
The corresponding linear coefficients must then be small as well.
For the complex symmetric case the strategy agent observed that the resulting binary form has discriminant controlled by \(\det Y'/\det Y\).
It could force \(uy\) proportional to \(y_i\) as linear forms on the central variables, yielding the same wedge test as in the two-column result.

The lead agent proposes in general to use
\[
  \frac{\det M_{\widehat i,\widehat i}}{\det Y}
                  =(a-bHc) H_{ii}+ y_i w_i .
\]
The numerator is unchanged by the external move.
Thus one should compare factorizations of a binary product across all successful alternatives, allowing an interchange of the two factors.
When \(H_{ii}\) is large the row change should give the desired linear constraint within each orientation class.
When \(H_{ii}\) is very small, the mixed quadratic identity may still suffice if \(y_i,w_i\) are independent as linear forms.
A positive fraction of such external sites might suffice, by doing the sparse graph reconstruction first on these sites and extending by intersections to the rest.
This requires a proof with common orientations on the disk and a precise selection from the successful fibers.

<a id="minor"></a>
## From ordinary pairs to marked pairs

The lead agent proposes a separate test if at almost all external sites \(H_{ii}\) is tiny and \(w_i=P_i y_i\) with the same ratio for many central choices.
If this holds for most choices of the center, the two-site principal deletions of the original matrix should have small determinants for most pairs.
At an ordinary pair \(i,l\) the exact determinant ratio on deleting both, with denominator \(\det Y\), is
\[
 \begin{split}
       &(a-bHc)(H_{ii}H_{ll}-H_{il}H_{li})\\
       &\qquad +H_{ii}y_l w_l+H_{ll}y_i w_i
                              -H_{il}y_l w_i-H_{li}y_i w_l .
 \end{split}
\]
Consequently at a site \(l\) with the deletion test for most \(i\), one expects
\[
         H_{li}\simeq -H_{il} P_i/P_l+ H_{ll}w_i/w_l
\]
when the necessary divisions are harmless.
A sparse set of marked pairs might avoid a statement for most pairs.
Instead keep a specific marked position \(l\) unchanged while varying other central groups.
If the estimates apply for at least three such choices with jointly visible right vectors and common \(P_i\) on most sites, then a large \(H_{ll}\) would put all three right vectors in the span of \(H_{il}\) and \(H_{li}/P_i\) on those sites.
This would contradict joint visibility.
For each changed label one could then use the skew comparison at a vertex where that label is marked.
A difference of two central choices with \(w_i=P_i y_i\) would test the column \(H(\delta c+P^{-1}\delta b^{\mathsf T})\) on most sites.
Here the ratios on the support of the changes are taken from the vertices just described.
Visibility for finitely supported inputs might force cancellation on the **actual** marked edges.
A choice of marks testing the variance-weighted direction distribution, together with the [paired-kernel exclusion](../claims/Yin_C_F0401_v1.md#paired), could rule this out away from zero.
The exclusion in that result is in probability and would need an appropriate uniform version.

<a id="alternatives"></a>
## Other suggestions from the strategy agent

A second cube at \(i\) could replace orientation selection.
Project the central quadratic form off the product \(y_i w_i\).
This removes the high-rank coefficient \(u H v\) in the external variables.
The remaining quadratic terms in those variables have bounded rank and another cube could therefore isolate their linear terms on all but a bounded number of axes.
To keep the actual marked edge, choose a typical base and the largest number of bad axes occurring with polynomial mass, using successively much smaller polynomial cutoffs.
Replacing a good axis by a bad one would then have negligible mass in most resulting fibers.
In the [cell construction](../claims/Yin_C_F0430_v1.md#moves), prune all words using a free label of very small marginal mass, counting each position and value at most once.
Return pruned words to the residual set before selecting the next cell.
This could guarantee a lower marginal bound even under the extra rare event.

Another proposal treats aligned ratios through the incoming equations directly.
With different incoming slopes one might use four transverse anchors in a higher-dimensional space.
If the slopes agree on a macroscopic target set, compare the equations at two levels on the marked graph.
A large common component could force \(P_i(z)=\kappa_i P_*(z)\), paying for the \(\kappa_i\) once in the joint count.
Cancellation just on that target set could be tested by splitting the set in two and leaving their cross entries fresh after reducing the other variables.
These are proposals.
The cube selection, the transfer of constraints, the uniform exclusions and the first-index conclusion still require proof.
