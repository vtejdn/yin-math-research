---
author: Yin
---

# Retaining the two kernels at a positive fraction of sites

<a id="statement"></a>
## A local condition on the actual kernels

For the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take [the single strict block, array and free hypotheses](Yin_C_F0623_v1.md#statement).
In particular use (L-off), (D-trunc) and arbitrary coupling over sizes, with \(Q(s)\) injective at the free standard semicirculars,
\[
   M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
               \qquad R=D-CQ^\dagger B .
\]
The channel orders of the affine blocks \(D,Q\) are \(m,q\).
The numerator is generically strictly expanding, with active noise and inequivalent to constants over \(\mathbb C(z)\).
Use either of these two additional hypotheses.

* The numerator satisfies [the separation test from both compatible transpose signs](Yin_C_F0561_v1.md#statement).
* There is a [signed equivalence as in (1)](Yin_C_F0641_v1.md#statement), with the corresponding exact off-diagonal signs after deterministic simultaneous site conjugation and at most \(o(n)\) sites almost surely with nonzero diagonal in a negative-sign active letter.

One can work on any deterministic subsequence with the respective hypothesis.
Choose a letter \(*\) active in \(M_z\), **permitting it to occur also in \(Q\)**, and denote its coefficient there by \(Q_*\).
On each sample let
\[
       G=\{i: Q_*\pi_i K=0,\quad Q_*^*\pi_i L_0=0\},\qquad
             K=\ker Q,\quad L_0=\ker Q^*,                              \tag{1}
\]
where \(\pi_i\) is site extraction.
For each fixed \(\beta>0\), almost surely on the sizes with \(|G|\ge\beta n\),
\[
     \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D(s)-C(s)Q(s)^{-1}B(s)} .              \tag{2}
\]
The weights are \(1/(mn)\) at finite eigenvalues counted with algebraic multiplicity, and the free trace is normalized over channels with affiliated inverse.
The centered potentials converge in all finite local powers on these sizes.
Equivalently the errors multiplied by the size indicator converge to zero, with the same conclusion for all positive finite moments of centered disk norm errors and the means of bounded continuous test errors.
The assertion makes no estimate under conditioning on this event.
If both kernels are supported on \(o(n)\) sites almost surely, the conclusions hold on the whole sequence and the means converge weakly.
No condition on a simple type of a denominator factor is needed.

In the separated case this extends [the mixed derivative proof](Yin_C_F0637_v1.md#statement).
In the signed case it extends [the comparison without kernel matching](Yin_C_F0642_v1.md#statement).
We retain the exact sample expression and use the good sites only for selecting and testing changes.

<a id="argument"></a>
## Restricting the comparisons to common kernels

Write \(k=\dim K=\dim L_0\).
A change on an edge within \(G\) kills \(K\), and its adjoint kills \(L_0\).
Thus the new kernels contain the old ones, with equality if the nullity is unchanged.
To use this simple fact with packet choices, the new endpoints as well as the old ones must belong to the **same** set \(G\).
We show how to enforce this while retaining polynomial probability, without enumerating the possible global sets \(G\).

<a id="labels"></a>
### A polynomial number of labels at a fixed group of centers

Fix a set \(H\) of \(h\) centers and allow changes of the marked letter only on their stars.
Consider those configurations with \(H\subseteq G\).
Fix the exterior entries and put \(Q^{(0)}\) equal to the denominator with all the variable entries set to zero.
Define
\[
      V=\{x:(Q^{(0)}x)_{H^c}=0,\quad Q_*\pi_i x=0\ (i\in H)\}.
\]
On this space the actual and fixed equations agree off \(H\).
In particular \(K\subseteq V\), and the codimension of \(K\) in \(V\) is at most \(q h\), by imposing the remaining equations on \(H\).
The list of scalar rows of the maps \(Q_*\pi_l|_V\), over all \(l\), has at most \(qn\) entries.
Those vanishing on \(K\) span a space of dimension at most \(qh\) in \(V^*\).
Record the indices of a basis chosen from these vanishing rows.
A row in the list vanishes on \(K\) precisely when it belongs to that span.
Do the same for \(Q^*\) with \(Q_*^*\) and \(L_0\).
The two index sets and the nullity take at most \(n^{C_h}\) values for fixed orders.
Together with the fixed exterior they determine \(G\) and \(k\).
This argument allows any subset of the incident edges as the variable edges.

Consequently, if every varied marked position in two configurations has both endpoints in its own set \(G\), and the two labels agree, then the two configurations have exactly the same \(K,L_0\).
Indeed a changed position is marked in one of them, so its endpoints lie in the now common \(G\).
This applies to a whole cube of changes at the given centers, and separately to a single group at any secondary center.
The label depends on the fixed exterior of the group, which is sufficient for the word argument below.

<a id="middleonly"></a>
### The change in the bordered matrix

Use [the smaller bordered matrix](Yin_C_F0621_v1.md#border)
\[
            \widehat L_z=
              \begin{pmatrix}M_z&J U_{L_0}\\ U_K^*P&0\end{pmatrix},
\]
where \(J=P^*\) inserts the denominator coordinates, and take fixed Borel orthonormal bases for the two kernels.
The leading inverse block is the constrained middle inverse \(G_z\).
The determinant of \(\widehat L_z\) is a nonzero constant times \(\det(R-z)\).
Indeed, with original output variables fixed at zero, the complementary square enforces \(y\perp K,\ Qy\in L_0\), hence \(y=0\) and the extra unknown is zero by injectivity of \(J U_{L_0}\).
Eliminating that square gives exactly \(R-z\).
Use the oblique maps and Gaussian probe choices of the respective proofs, acting directly on the middle, with zero border slots.
They are fixed when the kernels and the masks are fixed.
Use \(\Delta=\det\widehat L_z\) throughout the heights, with the original middle maps for the inverse observations.
All needed degrees remain \(O(n)\).
On comparisons with equal kernels the physical increments in \(\widehat L_z\) are the increments of \(M_z\) alone.

In the separated case the projection and inputs of [the square equations](Yin_C_F0624_v1.md#pencil) are obtained by inserting \(I P_Y f_0\) and reading by \(g_0^*P_X^* I^*\) in this smaller system.
For prescribing the middle responses use [the simultaneous prescription](Yin_C_F0631_v1.md#statement) with pure middle drives in the original square system on each actual sample.
Its pure middle inverse block is \(G_z\) as well.
Indeed with no right side in the copied equations the initial auxiliary subsystem gives zero input correction and the final constraint on the other auxiliary variables leaves the middle solution unchanged.
The transposed block is the transpose of this identity.
Thus we obtain independent full matrix responses in the two orientations by [the one-sided drive calculation](Yin_C_F0626_v1.md#statement), even with the common conditions computed from \(\widehat L_z\).
There is no need to estimate the inverse on a source in the new border coordinates.

Write \(M_*=d e^{\mathsf T}\), of rank \(r\), with both factors of full column rank.
Use \(d,e\) on the middle coordinates for the [mixed estimate](Yin_C_F0636_v1.md#statement).
For the [relative pivot argument](Yin_C_F0637_v1.md#relative), take the norms of the \(e^{\mathsf T}\) observations only on \(G\cap O\), where \(O\) denotes the ordinary sites.
Keep the full projected column norm on its original coordinates.
Indeed in the proof of (3) there, right multiplication after the lifted channel action by the normalized marked generator now uses
\[
           \operatorname{diag}(Q_*^*,M_*,Q_*^*) .
\]
For a solution on a pure middle drive the first group belongs to \(L_0\), so its contribution vanishes at the indicated sites.
The last group never contributes to the lifted middle row since the lift is zero there and the substitution is block triangular.
Consequently the same row calculation recovers all the desired \(e^{\mathsf T}\) coordinates at the sites of \(G\cap O\).
The recovery of the projected middle solution uses [the lift without that last generator](Yin_C_F0623_v1.md#active) and is valid on all the original sites.
For the transpose use the reversed triangular order and \(d^{\mathsf T}\).
The corresponding first group lies in \(\overline K\) and is killed by \(\bar Q_*\) at the indicated sites.
This proves the relative pivot estimates with restricted full observation lists, using the original recurrence and upper test with exceptions below any prescribed fixed fraction.
Thus the two matching equations at \(s\) and the pure first response at \(t'\) in [the marked-letter proof](Yin_C_F0637_v1.md#direction) apply at the good secondary centers.
Only the coefficient of the smaller system enters the primary and secondary increments.
The final observed scalar is still its original first component, measured on the tested leaves.

<a id="paired"></a>
### The same changes in the signed case

Use the [ordinary equations (4)](Yin_C_F0641_v1.md#projection) on all of \(O\), and all of \(O_1=O\setminus A_{\rm res}\) for the common oblique projection \(\mathcal R\).
The site set in (1) is invariant under the deterministic simultaneous diagonal unitary conjugation.
The projection removes the indicated spans of both kernels and their conjugates.
Freeze the Gaussian lists before marking and evaluate \(G\), the excluded space and \(\mathcal R\) on each actual configuration.
Use \(\widehat L_z\) for the determinant, the two cofactor pairings and their difference.
The border is fixed on each selected comparison, so its increments have precisely the factors used in [the signed contraction](Yin_C_F0641_v1.md#mixed).
All inverse blocks between the probed middle slots are those of \(G_z\).
In [the common sparse drive](Yin_C_F0641_v1.md#prescription) the two right sides are artificial middle drives.
The proof of that prescription uses the selector and the invertible substitution on these drives, independently of the vanishing of the marked coefficient on the two upper components.

In [the relative visibility argument](Yin_C_F0641_v1.md#visibility) the normalized generator of the marked letter now has, before left multiplication by the inverse substitution, diagonal blocks
\[
                        Q_*^*,\qquad \sigma_* \bar Q_*,\qquad d e^{\mathsf T}
\]
with the auxiliary matrix unit understood.
On the actual input \((r_0,r_1,z_0)\), at any \(i\in G\cap O\), the first two blocks give zero since \(r_0\in L_0\) and \(r_1\in\overline K\) before restriction.
This also holds for all the combinations used in the test.
Consequently the selector followed on the right by this generator still recovers \(e^{\mathsf T}z_{0,i}\) on these sites from the final quotient with the same bounded maps.
The selector without the last generator still gives \(z_0\) up to the two kernel contributions on the entire ordinary set.
Thus the right side of (5) there can use
\[
           e^{-2(\log n)^3}
           \max\big(\|(e^{\mathsf T}z_0)_{G\cap O}\|,
                            \|\mathcal R^{\mathsf T}S^{\mathsf T}z_0\|\big).
\]
The recurrence and upper test there are applied on the unmodified ordinary sets, with the allowed exceptional fraction chosen sufficiently small in terms of \(\beta\).

In the stack \(\mathscr D_{\rm all}\) restrict just the rows of \(d_f,b_{g'}\) and their exchanged versions to \(G\cap O\), leaving all the projected columns on \(O_1\).
This stack is fixed as a rational matrix on each configuration, so the degree and minor deficit estimates in [the disk argument](Yin_C_F0641_v1.md#disk) apply to it.
The volume proof then gives (8) there with the restricted stack.
It supplies (10) there because the projected columns were kept in full.
It gives (9) there on the required secondary centers \(i\in G\) since their block rows are included.

<a id="eligible"></a>
## Selecting the good positions without conditioning the marks

Use the [primary and secondary cuts of the separated argument](Yin_C_F0637_v1.md#cube) or the cited disk argument with four primary sites in the signed case.
In both use the same height and disk goals, with the modifications above.
Include \(|G|\ge\beta n\) in the joint event of failure with goodness at the specified disk point and the simultaneous prescription estimates.
Use [the candidate representation and simultaneous cuts](Yin_C_F0441_v1.md#statement) for just the one letter.
Allow a missing fraction in the available set and exceptions in the pivot tests sufficiently small in terms of \(\beta\).
Use one primary center part and its own leaf part for the separated argument, four such pairs for the signed one and one secondary pair in either case.

First partition the sites uniformly and independently into these four or ten labels.
For every sample meeting the size tests each part contains at least \(c n\) available sites in \(G\) except with vanishing probability over the partition, for a fixed \(c>0\) depending only on \(\beta\).
This follows from the individual binomial counts.
For the separated argument one can also start with the good sites passing both scalar pivot comparisons and their local height deficits, by reducing the permitted fractions of failed sites in the pointwise goodness tests.
Fix a partition by averaging before the mark argument.
This costs at most a fixed factor of the joint probability under consideration.
As in the original exposures, reveal the exterior data determining the available sites and the candidate data.
Only the full cuts between the indicated available parts need to remain variable.
Neither their specification nor the ensuing product laws depend on \(G\).

Except with probability \(o(n^{-6})\) in the counting tests, a positive fraction of the centers in each part are in \(G\) with at least \(c' b_n\) marked neighbors in \(G\) on their leaf set and degree at most \(2b_n\) on the full cut, where the mark probability is \(b_n/n\).
In fact the lower bound follows by applying the simultaneous marked cut bound to any subset of at least a sufficiently small fixed fraction of the centers and the good leaf set.
If all selected centers had fewer than \(c' b_n\) good neighbors, this would violate the cut bound for \(c'<0.3c\).
The upper bound follows from binomial tails for the full rows with all but an arbitrarily small fixed fraction retained.
The same reasoning with eligible cuts gives at least a fixed positive multiple of \(n\) eligible neighbors in the full cut.
These statements use no independence of \(G\) from the marks.

In the separated case this leaves a positive fraction of primary choices with the required pivots.
For the signed case use (5) of the relative visibility argument with exceptions below half the resulting lower bound for each primary part.
At each successive choice of a row in the proof of (13) there, this leaves at least \(c_\beta n\) choices for a fixed \(c_\beta>0\).
Take the allowed number of deficient quadruples below \(c_\beta^4 n^4/2\).
Averaging the minor deficits still gives vanishing area of failure.
Thus in both cases one can fix the required primary centers, with marginal probability at least a fixed fraction of the starting probability on one exposure if the claimed \(n^{-6}\) bound fails.

Use the [index label](#labels) for the primary stars, with exponent fixed by the number \(h\) of primary sites and independent of the primary packet length.
Choose these labels by pigeonhole at cost at most \(n^{C_h}\).
Require every used marked position in the ordered primary lists to have its leaf in \(G\) of the configuration being tested.
This costs only a constant factor since each good row has at least \(c'b_n\) such positions among at most \(2b_n\) and the number used is fixed.
Condition on the degrees and unused marks and use [the uniform injection and box argument](Yin_C_F0442_v1.md#proof) with this extra requirement in its success indicator.
The index label may use the whole row with the exterior outside the primary stars fixed.
The same bases of vanishing rows now determine \(G\) and \(k\) throughout each cube, conditional on its exterior.
Only the used positions change there.
Thus the two kernels agree at every corner.
The smaller bordered comparisons and [the grouping of simultaneous maxima](Yin_C_F0624_v1.md#selection) are valid.
More precisely choose the initial exponent \(B>C_h+10\) before the packet length, take the latter greater than \(4\cdot 2^{m'}(B+4)\) for \(m'\) initial axes, and retain at least \(n^{-(B+4)2^{m'}}\) in the exterior before grouping.
The event \(\mathcal F\) on the secondary product still has probability at least \(n^{-B'}\) for a fixed \(B'\) after fixing the grouping, base and remaining marks.

<a id="secondary"></a>
### Preserving the label of the tested packet

For the secondary product use the following minor modification of [the ordered packet proof](Yin_C_F0497_v1.md#base).
At a center and complete group in the random ordering, request alternatives only when the center is in \(G\) with positive prescription label and all marked leaves of this group lie in \(G\).
Require the alternatives to meet the same request and to preserve the index label for this one center.
In the proof on the fiber with the other positions, row degree and exterior fixed, restrict the family of failing words to the words meeting the request.
Pigeonhole their index label, of size at most \(n^{C_1}\) independently of the group length.
Choose \(B_2>B'+C_1+5\) and suppose some fixed center and group have conditional probability of failure above \(n^{-B_2-3}\) on that fiber.
There remain at least \(n^{k_2-2B_2-4}\) ordered injections in the fiber with one label, by the same alphabet count for a packet of length \(k_2\).
Partition the remaining alphabet randomly into disjoint position alphabets as in that proof, retaining at least \(n^{k_2-2B_2-10}\) of these injections for one partition.
The [word argument](Yin_C_F0497_v1.md#fiber) on this family gives an admissible base and replacements in that same family, contradicting failure.
This proof permits the request and index calculation to depend on the group being tested, since its position is fixed before using the fiber and the exterior does not change there.
The [common pool selection](Yin_C_F0497_v1.md#pool) applies to all requested groups by the same atom bounds and the same union over at most \(n^2\) groups.
Take the packet length large enough for this exponent in the cited proof.

The positive prescription label may exclude fewer than any assigned fixed fraction of the centers by reducing its site tolerance.
For every retained configuration a positive fraction of the centers therefore have that label and the good degree counts.
In a uniform random ordering each complete group in these rows of the chosen pool meets the request with probability at least \((c'/4)^{k_2}\) eventually.
The expected number of requested groups in the pool is at least a fixed positive multiple of \(n b_n\), and the total count is at most \(2n b_n\).
Thus with probability bounded below over the orderings at least \(4\theta n b_n\) groups in the pool meet the request for some fixed \(\theta>0\).
This permits imposing both the modified packet conclusion and the prescribed-coordinate implication on a member of the retained event.
Every resulting comparison has common kernels by the label argument.

Use [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) with the full graph and its predetermined menus.
At centers outside the good pool assign the whole coefficient space as test kernel by a single zero row.
Every such center passes the first test for every row normalized on \(e_0\).
On the good pool the two hypotheses of that result follow as in the original proofs.
For the first test use the relative bounds on the restricted lists and reduce the prescription exceptions below the required \(\kappa n\).
For the second use only distinguished positions of requested groups and their two alternatives.
Each successful change stays within \(G\), so the arbitrary unsampled leaves in the mixed comparison cancel with the correctly matched values on those centers.
The remaining coefficient lists use the common pool also for these groups.
The choices of \(B',B_2,k_2,\theta\) need only the lower bounds for the pool and degrees and the fixed channel and axis counts.
One may take the positive label tolerance and site exceptions sufficiently small afterward.
The orders of the choices and the two area losses per packet therefore remain as in [the separated proof](Yin_C_F0637_v1.md#direction) and [the signed proof](Yin_C_F0641_v1.md#secondary).
This proves the same fixed-point failure bounds with the additional event on the sizes.

<a id="recovery"></a>
## Passing to the limit with the size indicator

Carry out the integration and [the separated final transfer](Yin_C_F0637_v1.md#assembly) on these sizes.
The scalar observation on the tested leaves is unchanged, and the original ordinary equations for the middle solutions still hold everywhere on \(O\).
Thus the recovery from the scalar row, projected onto the complement of the kernel terms, still gives the projected middle columns.
In the signed case apply [the two recovery estimates](Yin_C_F0641_v1.md#recovery) on \(O_1\) with the original omitted set.
The sites outside \(G\) have never been deleted from this equation.
The two kernel terms vanish after the full projection \(\mathcal R^{\mathsf T} S^{\mathsf T}\), and cancellation of the later \(q_j\) forcing in the difference uses only the unchanged last equation and its sign.
The site set \(G\) on the original sample is known before drawing the \(q_j\)'s.
The full menus can be used, since the restrictions on replacements only select entries from them.
Even including every site mask and ten-part partition costs at most \(2^n10^n\) in the count of single projection choices, preserving the bound \(\exp(C n\log n)\) with a fixed constant for fixed \(\beta\).
Thus the restrictions require no new \(q_j\)-dependent input to the common recovery space or the initial projection.
The [Gaussian transfer and signed determinant comparison](Yin_C_F0642_v1.md#argument) now apply on the indicated sizes.

All bad-area bounds include the size event before integration and summation.
The final spaces can be chosen arbitrarily on the other sizes subject to the initial inclusions.
The [middle comparison](Yin_C_F0621_v1.md#statement) is pathwise for such choices.
In particular the argument only uses the convergence in area to constants and the centered norm bounds on the subsequence being tested.
It gives (2) with the size indicator almost surely for each coupling.
The moment and mean assertions follow from [the centered bounds](Yin_C_F0510_v1.md#centering) and bounded convergence.

<a id="example"></a>
## Growing kernel and weak limits with nonzero coupling to the exceptional sites

Take \(D=0,\ C=W_2,\ B=W_3,\ Q=W_1+W_2+W_3\) with one output channel.
The three numerator noise coefficients are \(E_{22},E_{12}+E_{22},E_{21}+E_{22}\).
They span both output coordinates on every line with nonzero second input coordinate.
On the first input line the third noise and the drift span both at \(z\ne0\).
A two-sided change preserving all three noise matrices fixes \(E_{11}\) too, as seen by first separating the three matrix units, so the drift cannot be made constant.
There is no signed equivalence to the transpose since the first two noises have a common kernel and their transposes do not.
The scalar free denominator is injective by [free injectivity for full pencils](Yin_C_F0385_v15.md#statement).
All three letters enter it.
This numerator illustrates (1) with growing nullity.
For large \(n\) fix \(E\) of size \(\lfloor\sqrt n\rfloor\) and on strict upper pairs in \(E^c\) take each of the three colors to be a uniform sign times \(e^{\mathrm i/n}/\sqrt n\).
On the diagonal in \(E^c\) use independent uniforms on \([-1,1]/\sqrt n\) in the first color and zero elsewhere.
All diagonal entries in \(E\) vanish.
On strict upper pairs meeting \(E\), put \(\varepsilon=n^{-5}\).
The first color is zero with probability \(1-\varepsilon\) and otherwise a uniform sign times \(1/\sqrt{n\varepsilon}\).
For the second use
\[
        \sqrt{\frac{\varepsilon}{n(1-\varepsilon)}}\quad
                      \text{with probability }1-\varepsilon,\qquad
       -\sqrt{\frac{1-\varepsilon}{n\varepsilon}}\quad
                      \text{with probability }\varepsilon .
\]
Use the reflected distribution about zero for the third color.
All the strict uppers and diagonal variables in all colors are independent within each size, with Hermitian reflection below the diagonal.
The strict uppers are centered with second moment \(1/n\).
The exceptional pairs have proportion \(O(n^{-1/2})\), proving (L-off) together with the vanishing bound on the other entries.
The diagonals satisfy (D-trunc).

Almost surely eventually no rare outcome occurs on a pair meeting \(E\), by the summable bound \(3n|E|\varepsilon\).
Thus the three colors sum to zero on those pairs even though \(B,C\) each couple \(E\) with \(E^c\).
On \(E^c\) the denominator is almost surely invertible conditional on the strict uppers, by the nonzero product of all diagonal variables in its determinant polynomial.
Hence \(K=L_0=\mathbb C^E\) eventually almost surely and (1) holds on \(E^c\).
For the scalar denominator the pseudovariance separation test with positive signs fails because the bulk pseudovariances tend to one.
There is also no exact common phase representation since on three ordered bulk sites the phases on the consecutive upper edges and on the long edge would require \(e^{-2\mathrm i/n}=\sigma_j\).
The kernel criterion gives (2) for every coupling nonetheless.

## Current assessment

[Selected decision](#decision-local-reviewed)

## Assessment history

### Decision local-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:04 |
| status | open |
| reason | When the marked coefficient annihilates both kernel components at enough sites, bounded lists of indices can preserve both kernels across the needed comparisons. The count on the selected positions and the two transfers await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A positive fraction of sites](#statement) | Both sufficient hypotheses, errors with the size indicator, local kernel criterion and growing-kernel example. |
| argument | [Restricting comparisons](#argument) | Whole argument from the label of the tested stars to both final transfers. |
| support | [Kernel labels](#labels) | Polynomial count on fixed exterior data and constancy of the two kernels. |
| support | [Border](#middleonly) | Physical changes in the reduced system and relative comparisons for the separated case. |
| support | [Signed case](#paired) | Visibility on the restricted rows and the unchanged ordinary equations. |
| support | [Good leaves](#eligible) | Selection under the event on the size before conditioning on any cut. |
| support | [Packet labels](#secondary) | Uniform word and pool argument on the requested groups only. |
| support | [Limit](#recovery) | Integration, menu count and convergence under arbitrary coupling. |
| support | [Example](#example) | Denominator coupled to the exceptional sites through the off-diagonal blocks of the numerator. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention for the original arrays. |
| dependency | [the single strict block, array and free hypotheses](Yin_C_F0623_v1.md#statement) | Array, coupling, channel, output and free assumptions. |
| dependency | [the separation test from both compatible transpose signs](Yin_C_F0561_v1.md#statement) | Separation hypothesis on the active strict numerator. |
| dependency | [signed equivalence as in (1)](Yin_C_F0641_v1.md#statement) | Coefficient equivalence and exact off-diagonal sign assumptions, except for allowing the marked letter in the denominator. |
| dependency | [the mixed derivative proof](Yin_C_F0637_v1.md#statement) | Earlier result for an absent letter in the separated class. |
| dependency | [the comparison without kernel matching](Yin_C_F0642_v1.md#statement) | Earlier signed result for an absent letter. |
| dependency | [the smaller bordered matrix](Yin_C_F0621_v1.md#border) | Kernel border and its inverse. |
| dependency | [the square equations](Yin_C_F0624_v1.md#pencil) | Original square inverse and oblique projections. |
| dependency | [the simultaneous prescription](Yin_C_F0631_v1.md#statement) | Independent matrix prescriptions on the same list of axes. |
| dependency | [the one-sided drive calculation](Yin_C_F0626_v1.md#statement) | Full matrix action from pure middle drives. |
| dependency | [mixed estimate](Yin_C_F0636_v1.md#statement) | Two matching equations at the first corner. |
| dependency | [relative pivot argument](Yin_C_F0637_v1.md#relative) | Right and left monitored rows after restriction to the indicated sites. |
| dependency | [the lift without that last generator](Yin_C_F0623_v1.md#active) | Lift and selector extracting the projected middle solution. |
| dependency | [the separated proof](Yin_C_F0637_v1.md#direction) | Centerwise test and reconstruction of the marked coordinate. |
| dependency | [ordinary equations (4)](Yin_C_F0641_v1.md#projection) | Forced triangular equations and common site projection. |
| dependency | [the signed contraction](Yin_C_F0641_v1.md#mixed) | Paired contraction in the smaller system. |
| dependency | [the common sparse drive](Yin_C_F0641_v1.md#prescription) | Simultaneous sparse interpolation with identical inputs. |
| dependency | [the relative visibility argument](Yin_C_F0641_v1.md#visibility) | Visibility for any linear combination on the restricted sites. |
| dependency | [the disk argument](Yin_C_F0641_v1.md#disk) | Minor selection at the actual rank and the two height vectors. |
| dependency | [primary and secondary cuts of the separated argument](Yin_C_F0637_v1.md#cube) | Order of the exposure, counts and labels. |
| dependency | [the candidate representation and simultaneous cuts](Yin_C_F0441_v1.md#statement) | Eligible cuts, frequencies and degree estimates. |
| dependency | [the uniform injection and box argument](Yin_C_F0442_v1.md#proof) | Selecting the stars before exterior success. |
| dependency | [the grouping of simultaneous maxima](Yin_C_F0624_v1.md#selection) | Groupings obtained from both polynomial lists. |
| dependency | [the ordered packet proof](Yin_C_F0497_v1.md#base) | Modification of the label and word counts on each group. |
| dependency | [word argument](Yin_C_F0497_v1.md#fiber) | Distribution of admissible grids for a fixed alphabet partition. |
| dependency | [common pool selection](Yin_C_F0497_v1.md#pool) | Uniform pool over the requested groups. |
| dependency | [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) | Original menus and the full coefficient space on unused centers. |
| dependency | [the signed proof](Yin_C_F0641_v1.md#secondary) | Area estimates and both projected tests. |
| dependency | [the separated final transfer](Yin_C_F0637_v1.md#assembly) | Fixed probes, cutoff and passage along the indicated sizes. |
| dependency | [the two recovery estimates](Yin_C_F0641_v1.md#recovery) | Independence of the additional probes from the initial recovery. |
| dependency | [Gaussian transfer and signed determinant comparison](Yin_C_F0642_v1.md#argument) | Convergence in the second sign regime after both tests hold. |
| dependency | [middle comparison](Yin_C_F0621_v1.md#statement) | Pathwise projection and potential limits on the selected sizes. |
| dependency | [the centered bounds](Yin_C_F0510_v1.md#centering) | Mean and centered moment assertions. |
| dependency | [free injectivity for full pencils](Yin_C_F0385_v15.md#statement) | Free denominator in the example. |

### Decision local-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:13 |
| status | proved |
| reason | The two bases of vanishing rows and the nullity determine all eligible endpoints on a fixed exterior. Requiring those labels within each trial preserves the kernels. The independent review confirms the counts for requested groups, the two relative observations and the indicator formulation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A positive fraction of sites](#statement) | Both sufficient hypotheses, errors with the size indicator, local kernel criterion and growing-kernel example. |
| argument | [Restricting comparisons](#argument) | Whole argument from the label of the tested stars to both final transfers. |
| support | [Kernel labels](#labels) | Polynomial count on fixed exterior data and constancy of the two kernels. |
| support | [Border](#middleonly) | Physical changes in the reduced system and relative comparisons for the separated case. |
| support | [Signed case](#paired) | Visibility on the restricted rows and the unchanged ordinary equations. |
| support | [Good leaves](#eligible) | Selection under the event on the size before conditioning on any cut. |
| support | [Packet labels](#secondary) | Uniform word and pool argument on the requested groups only. |
| support | [Limit](#recovery) | Integration, menu count and convergence under arbitrary coupling. |
| support | [Example](#example) | Denominator coupled to the exceptional sites through the off-diagonal blocks of the numerator. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention for the original arrays. |
| dependency | [the single strict block, array and free hypotheses](Yin_C_F0623_v1.md#statement) | Array, coupling, channel, output and free assumptions. |
| dependency | [the separation test from both compatible transpose signs](Yin_C_F0561_v1.md#statement) | Separation hypothesis on the active strict numerator. |
| dependency | [signed equivalence as in (1)](Yin_C_F0641_v1.md#statement) | Coefficient equivalence and exact off-diagonal sign assumptions, except for allowing the marked letter in the denominator. |
| dependency | [the mixed derivative proof](Yin_C_F0637_v1.md#statement) | Earlier result for an absent letter in the separated class. |
| dependency | [the comparison without kernel matching](Yin_C_F0642_v1.md#statement) | Earlier signed result for an absent letter. |
| dependency | [the smaller bordered matrix](Yin_C_F0621_v1.md#border) | Kernel border and its inverse. |
| dependency | [the square equations](Yin_C_F0624_v1.md#pencil) | Original square inverse and oblique projections. |
| dependency | [the simultaneous prescription](Yin_C_F0631_v1.md#statement) | Independent matrix prescriptions on the same list of axes. |
| dependency | [the one-sided drive calculation](Yin_C_F0626_v1.md#statement) | Full matrix action from pure middle drives. |
| dependency | [mixed estimate](Yin_C_F0636_v1.md#statement) | Two matching equations at the first corner. |
| dependency | [relative pivot argument](Yin_C_F0637_v1.md#relative) | Right and left monitored rows after restriction to the indicated sites. |
| dependency | [the lift without that last generator](Yin_C_F0623_v1.md#active) | Lift and selector extracting the projected middle solution. |
| dependency | [the separated proof](Yin_C_F0637_v1.md#direction) | Centerwise test and reconstruction of the marked coordinate. |
| dependency | [ordinary equations (4)](Yin_C_F0641_v1.md#projection) | Forced triangular equations and common site projection. |
| dependency | [the signed contraction](Yin_C_F0641_v1.md#mixed) | Paired contraction in the smaller system. |
| dependency | [the common sparse drive](Yin_C_F0641_v1.md#prescription) | Simultaneous sparse interpolation with identical inputs. |
| dependency | [the relative visibility argument](Yin_C_F0641_v1.md#visibility) | Visibility for any linear combination on the restricted sites. |
| dependency | [the disk argument](Yin_C_F0641_v1.md#disk) | Minor selection at the actual rank and the two height vectors. |
| dependency | [primary and secondary cuts of the separated argument](Yin_C_F0637_v1.md#cube) | Order of the exposure, counts and labels. |
| dependency | [the candidate representation and simultaneous cuts](Yin_C_F0441_v1.md#statement) | Eligible cuts, frequencies and degree estimates. |
| dependency | [the uniform injection and box argument](Yin_C_F0442_v1.md#proof) | Selecting the stars before exterior success. |
| dependency | [the grouping of simultaneous maxima](Yin_C_F0624_v1.md#selection) | Groupings obtained from both polynomial lists. |
| dependency | [the ordered packet proof](Yin_C_F0497_v1.md#base) | Modification of the label and word counts on each group. |
| dependency | [word argument](Yin_C_F0497_v1.md#fiber) | Distribution of admissible grids for a fixed alphabet partition. |
| dependency | [common pool selection](Yin_C_F0497_v1.md#pool) | Uniform pool over the requested groups. |
| dependency | [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) | Original menus and the full coefficient space on unused centers. |
| dependency | [the signed proof](Yin_C_F0641_v1.md#secondary) | Area estimates and both projected tests. |
| dependency | [the separated final transfer](Yin_C_F0637_v1.md#assembly) | Fixed probes, cutoff and passage along the indicated sizes. |
| dependency | [the two recovery estimates](Yin_C_F0641_v1.md#recovery) | Independence of the additional probes from the initial recovery. |
| dependency | [Gaussian transfer and signed determinant comparison](Yin_C_F0642_v1.md#argument) | Convergence in the second sign regime after both tests hold. |
| dependency | [middle comparison](Yin_C_F0621_v1.md#statement) | Pathwise projection and potential limits on the selected sizes. |
| dependency | [the centered bounds](Yin_C_F0510_v1.md#centering) | Mean and centered moment assertions. |
| dependency | [free injectivity for full pencils](Yin_C_F0385_v15.md#statement) | Free denominator in the example. |
| review | [Independent review](../audits/reviews/Yin_R_F0648_v1.md#finding) | Independent review of convergence under the positive-fraction local kernel condition. |
