---
author: Yin
---

# Almost sure convergence from a mixed derivative at a letter outside the denominator

We treat the [Moore–Penrose convention on singular sizes](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="statement"></a>
## A separated numerator with a marked letter outside the denominator

Use the [arrays and single-block hypotheses](Yin_C_F0623_v1.md#statement), including (L-off), (D-trunc) and arbitrary coupling across sizes.
Write
\[
             M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
                      \qquad R=D-CQ^\dagger B .
\]
Thus \(Q(s)\) is injective at the free standard semicirculars, and \(M_z\) is generically strictly expanding with active noise and inequivalent to a constant tuple under separate basis changes over \(\mathbb C(z)\).
Take [separation from both compatible signed transpose types](Yin_C_F0561_v1.md#statement), allowing a deterministic subsequence with that separation.
Assume some letter \(j_*\) has coefficient zero in \(Q\) and nonzero coefficient in \(M_z\), of any rank \(r_*\ge1\).
Then on the indicated sizes almost surely
\[
             \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D(s)-C(s)Q(s)^{-1}B(s)},              \tag{1}
\]
including all singular samples, with eigenvalue weights \(1/(mn)\) for output order \(m\), normalized free channel trace and affiliated inverse.
In particular the means converge weakly and the centered logarithmic potentials converge in all finite local powers almost surely and in all positive finite moments of the disk norm errors.
The marked entries can have arbitrary atoms and two-point laws.

The [positive-return argument](Yin_C_F0633_v1.md#argument) first treats convergence in probability without requiring a marked letter outside the denominator.
Here we use the same square systems, heights and final transfer from finitely many columns.
We replace the return estimate by [the mixed derivative](Yin_C_F0636_v1.md#statement).
It leaves only responses of the primary drives at the new center.
In particular the extra rows involving the changed leaves are absent.
The [prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) then recovers exactly the desired column.

<a id="argument"></a>
<a id="relative"></a>
## Comparing the two pivot coordinates with their own norms

Use [the square projection system](Yin_C_F0624_v1.md#pencil) and [the one-column notation](Yin_C_F0633_v1.md#probes).
Write \(p_0=m+q\) here for the channel order of \(M_z\), \(D_0\) for the physical order, \(L=\mathscr L_z,\ Z=L^{-1},\ \Delta=\det L\).
Use \(I_h,\pi_h\) for the physical inclusion and extraction.
The [factorization of the physical coefficient](Yin_C_F0636_v1.md#directions) is
\[
        A=\mathcal H_{j_*}=d e^{\mathsf T},\qquad
                   E_h=I_h d,\quad R_h=e^{\mathsf T}\pi_h ,
\]
where \(d,e\) are constant matrices of full column rank \(r_*\), supported on the middle channels.
Take the fixed Gaussian probes \(f=J_f f_0,\ g=g_0^*J_g^*\) of the one-column argument, with \(f_0,g_0\) independent of all the preceding data.
Before selecting any marks put
\[
                 \gamma_h=g Z E_h,\qquad \delta_h=R_h Z f .
\]
Use the Euclidean norms on the rows and columns of length \(r_*\).
Write \(\gamma_O,\delta_O\) for the two concatenated lists on the ordinary sites \(O\), without removing the reserved interval \(A_{\rm res}\) from these norms.
The probes are supported on \(O_1=O\setminus A_{\rm res}\) in the source space.

For every sufficiently small fixed \(\eta_0>0\), on regular compact sets with the finite exclusions for this fraction, almost surely eventually at every nonsingular level, at all but \(\eta_0 n\) available sites,
\[
 \begin{split}
      \|\gamma_h\|&\ge e^{-(\log n)^3}
           \max\big(\|\gamma_O\|,\|g_0^*\mathcal B\|\big),\\
      \|\delta_h\|&\ge e^{-(\log n)^3}
           \max\big(\|\delta_O\|,\|\mathcal B f_0\|\big),               \tag{2}\\
      \mathcal B&=J_g^* Z J_f=P_X^* I^*G_z I P_Y .
 \end{split}
\]
The two norms on each right side have different uses.
The projected norm will make the derivative large.
The full scalar norm will control the cost of matching the two responses at a second center.

Here are the details on the right, with the transpose using \(d^{\mathsf T}\) on the other side.
In fact take any fixed row \(\rho\) of \(e^{\mathsf T}\).
Use [the trace on the physical copies and its quotient](Yin_C_F0623_v1.md#active) with that observation row.
Choose the lift \(v\) with \(\rho v\ne0\), possible since the middle component of \(v\) is arbitrary.
By (10) there the final quotient coordinates give the middle vector plus a fixed channel image of the first component in \(\ker Q^*\), multiplied by \(\rho v\).
After projection that kernel contribution vanishes.
The coordinate source argument of [the oblique estimate](Yin_C_F0625_v1.md#oblique) therefore gives a lower bound \(n^{-C}\|\mathcal B f_0\|\) on the norm of the final quotient on \(O\).

In this case **all rows of \(e^{\mathsf T}\)** are also observed in that final quotient.
To see this use the amplified substitution \(U\) and its normalized algebra in the trace calculation.
In this paragraph \(\rho\) acts on a single physical copy.
For each standard row \(b_j^{\mathsf T}\) in dimension \(r_*\), and fixed auxiliary indices \(r,s\), we can take an algebra element \(D'\) with
\[
           (\rho\otimes e_r^{\mathsf T})
                       D' U^{-1}(d\otimes e_s)=b_j^{\mathsf T}.        \tag{3}
\]
Indeed \(U^{-1}(d\otimes e_s)\) has first component zero and linearly independent middle columns since the middle substitution is invertible.
Here \(e_r,e_s\) denote auxiliary coordinate vectors.
Use a lifted arbitrary middle action \(\iota C_0\pi\) from the trace calculation to send those columns to prescribed vectors with the desired row evaluations.
These choices are over the field with only finitely many further level exclusions.
Consequently
\[
      (\rho\otimes e_r^{\mathsf T})D'
                      U^{-1}(A\otimes E_{sr})
                =(b_j^{\mathsf T}e^{\mathsf T})\otimes e_r^{\mathsf T}.
\]
In this calculation the elements \(D'\) can already be chosen with arbitrarily many noise generators per word.
For the trace formulation multiply the trace in auxiliary coordinate \(r\) on each copy by the displayed operator.
Inserting \(\rho_l\mathbf x\) in copy \(l\), where \(\rho_l\) is the corresponding coefficient of the scalar observation and \(\mathbf x\) is the physical solution, gives precisely the \(j\)-th observed component at the indicated auxiliary coordinate.
Each word survives to the final quotient by the successive-kernel argument there.
This gives a bounded channel map to the entire observed column on regular compacts.
For the transposed system \(e,d\) exchange roles and the corresponding triangular calculation uses the reversed order of the auxiliary channels.

Hence the squared tail at zero of the final coordinates is bounded below by \(n^{-C'}\) times the square of the maximum claimed in (2).
Use [the visibility recurrence (15) and upper test (18)](Yin_C_F0623_v1.md#spread) with the Gaussian extensions of [the joint prescription](Yin_C_F0631_v1.md#gaussian).
The two additional probe columns can be included as further masked Gaussian columns on \(O_1\) in the two ranges and as free omitted columns in the vector test.
In fact the first range sees only the unmasked columns, the second loses only the reserved rows, and for (18) the first omitted sites supply the independent extra columns after removing the reserved sites as well.
Iteration from zero loses at most \(e^{O((\log n)^2)}\).
Failure of the right-hand observation bound at a fixed positive fraction of sites with a nonzero maximum would give an upper estimate at the end of the recurrence of \(C n e^{-2(\log n)^3}\) times its square by (18), an impossibility.
Use conjugate column ranges for the left system.
This proves (2), allowing the two exception fractions to sum to \(\eta_0\).

<a id="heights"></a>
## A point for a uniform probability test

Use the [height disks and heights](Yin_C_F0633_v1.md#probes) for a fixed chart, with
\[
  w=n^{1-1/1000},\quad g_1=n/(\log n)^6,\qquad
  v_0=\log\sup_{8D}|\Delta|,\quad
  v_1=\log\sup_{8D}\|\Delta\mathcal B\|_{\max},\quad t=v_1-v_0 .
\]
Use grid radius \(n^{-1/200}\), step one quarter of that radius and a fixed larger disk in the chart.
The chart can avoid the fixed finite exclusions for (2) at \(\eta_0=1/100\).
Call \(z_*\in D\) good if the height comparisons and the polynomial norm, dimension and transversality tests of that argument hold, and both
\[
          \|\Delta g_0^*\mathcal B\|,\ \|\Delta\mathcal B f_0\|
                                     \ \ge e^{v_1-2w}
\]
hold there.
Require at most \(w\) deficit in log norm at the point from the \(8D\) supremum for the two full vectors \(\Delta\gamma_O,\Delta\delta_O\), too.
Also require (2) at all but \(n/100\) available sites at the point, and the following two deficits to be at most \(w\) at all but \(n/100\) sites each.
For each nonzero function \(\Delta\gamma_h,\Delta\delta_h\) compare the log modulus at the point to the log supremum modulus on \(8D\), ignoring the identically zero functions in these deficit tests.

Almost surely the areas failing goodness summed over the disks tend to zero.
Indeed use [the local oscillation bound (4)](Yin_C_F0500_v1.md#oscillation), since all the functions including the two height vectors have degree \(O(n)\).
The integrated deficit per function is \(O(n^{1-1/400})\), so its ratio to \(w\) tends to zero, also on averaging over the sites and using bounded overlap.
At a point passing the heights use the largest entry for each Gaussian lower bound conditionally on the previous data.
The failure probability is at most \(2n e^{-2w}\) by one complex Gaussian coordinate each.
Integrate before any marking selection and use summability.

Fix a sufficiently small desired relative area loss \(0<\epsilon<1\).
We seek at most \(n^{3/100}\) families on \(D\), each with one fixed set \(J'\subseteq O_1\) of at least \(\eta n\) leaves and a fixed subspace \(V\subseteq\mathbb C^{J'}\) of dimension at most \(n^{2/100}\), satisfying
\[
           \operatorname{dist}\Big(\big((\delta_j(z))_1\big)_{j\in J'},V\Big)
                                          \le e^{20g_1}                 \tag{4}
\]
on the family.
Require the union to cover \(D\) outside relative area at most \(\epsilon\).
The first coordinate in each \(\delta_j\) is fixed in advance.
The constant \(\eta>0\) will be chosen before imposing the last regular chart restrictions.
The event of failure is measurable.
For example test the area where all the distances after clearing the common determinant strictly exceed their corresponding bounds.
This is lower semicontinuous in polynomial coefficients and subspace projections by Fatou's lemma.
Use compact Grassmannians and the finite choices of the sets, taking the ranks and degrees at the given size.

At every specified \(z_*\in D\) we claim a bound \(n^{-6}\) on the probability of failure of (4) together with goodness and the simultaneous prescription tests specified below, for all large sizes.
Those tests hold eventually almost surely on the original samples.
This suffices for (4) on all grid disks apart from disks of total area tending to zero almost surely.
In fact integrate the bound over each disk, use bounded overlap and summability, and discard disks on which fewer than half the points are good.
The total area of the discarded disks tends to zero by the preceding estimates.
This proof never needs a summable failure probability for the simultaneous site tests themselves.

<a id="cube"></a>
## Marked comparisons at one initial member

Take the [independent candidate representation](Yin_C_F0441_v1.md#statement) for \(j_*\) with mark probability \(b_n/n\).
Keep the [primary and secondary cuts](Yin_C_F0633_v1.md#primary) with the same exposure order on \(V_0\).
Use \(p\) first axes and \(b\) second axes large enough in that order for the physical application of the mixed derivative.
These integers are fixed independently of \(n\) and of \(\epsilon\).
Use \(m'=(p+b)L_1\) initial primary axes with fixed \(L_1\) large enough for [the simultaneous grouping](Yin_C_F0624_v1.md#selection).
Use [the successful cube](Yin_C_F0442_v1.md#statement) at exponent eight with \(k>4\cdot 2^{m'}(8+4)\) marks per packet.
The support bound for all the primary differences can be fixed after this choice.
Marking changes on the cuts leave \(Q\), both kernels, the source projections and the three dimensions fixed.

If the claimed bound is violated for some large size, impose the eligible cut, marked incidence and degree bounds there, losing \(o(n^{-6})\).
In particular all but \(n/100\) retained centers of each cut have degree between \(b_n/50\) and \(2b_n\).
For this degree count the binomial tail on the independent rows gives failure at most \(e^{-c n b_n}\) for large \(n\).
One exposure leaves probability at least \(n^{-8}\) in the two cut products.
Designate the primary marks at sites passing (2) and both individual deficits at \(z_*\).
There are at least \(10^{-3}n b_n\) designated marks by the counts in the primary cut.
The successful cube gives one primary site \(h\) and fixed primary corners, with common exterior probability at least \(n^{-12\cdot 2^{m'}}\) in the product off the site.
All corners meet the event and those site tests at \(h\).
Group the primary axes and choose the base at \(z_*\) with the full coordinate lists of \(\mathcal B\).
By a finite pigeonhole and fixing remaining marks off the secondary cut, the grouping and base are common on an event \(\mathcal F\) in the secondary product of probability at least \(n^{-12\cdot 2^{m'}-1}\).
Split the resulting \(p+b\) axes into \(x,y\) as prescribed.

At every member of \(\mathcal F\) the heights of all primary corners satisfy (3) of [the height argument](Yin_C_F0633_v1.md#primary) with the heights of the base on the right.
Use \(F,P\) of the mixed derivative normalized at this base, and
\[
                        \gamma=\gamma_h,\qquad\delta=\delta_h .
\]
By the submean argument there, outside relative area \(O(w/g_1)\),
\[
 \begin{split}
       M_0&\le e^{2g_1},\quad M_1\le e^{t+2g_1},\\
       \|\gamma\|,\ \|\delta\|&\ge e^{t-2g_1},\qquad
       \|\gamma_O\|\le e^{2g_1}\|\gamma\|,\quad
                       \|\delta_O\|\le e^{2g_1}\|\delta\| .             \tag{5}
 \end{split}
\]
More precisely for the last two estimates one may use \(e^{g_1/100}\).
At \(z_*\) each pivot times \(\Delta\) dominates the corresponding full norm times \(|\Delta|\) up to \(e^{(\log n)^3}\) by (2).
That vector norm is within \(e^w\) of its supremum by construction.
The two individual deficits let us lower bound the pivots times \(\Delta\) by their values at \(z_*\) times \(e^{-g_1/200}\) off relative area \(O(w/g_1)\), by submean.
As \(w=o(g_1)\), this proves the sharper ratios.
The lower bounds relative to \(t\) use the two probe comparisons at \(z_*\) and the upper bound \(|\Delta|\le e^{v_0}\).

Use the [ordered packet theorem](Yin_C_F0497_v1.md#statement) with exponent \(B_2>12\cdot 2^{m'}+4\), one part of one packet, \(\xi=1/100\), constant scores and the two labels below.
Use the resulting packet length \(k_2\), and set \(\theta=1/(10^5 k_2)\).
Use the prescribed-coordinate estimate at this \(\theta\), dimension \(1+p\), \(A=6,\ \xi=\lambda=1/100\) in its notation.
Its fixed list size includes all the polynomial choices for the first group in the mixed derivative calculation, as well as the two matching equations at a center.
Its menus contain all the signed changes on at most \(2k_2\) other eligible edges divided by the distinguished weight, with the sign needed for subtraction.
The menu size is at most \(n^{C k_2}\) with a fixed sufficiently large \(C\).
Take the two resulting constants \(\kappa,\eta\).
These choices precede the further finite exclusions for the site and recovery estimates.
The menus are prescribed before the secondary marks.

At each member \(t'\) form the common forms on \(y\) from the mixed derivative.
At a regular point require that each of the prescriptions \((a,c)=(E_{l1},0)\), \(1\le l\le r_*\), can be realized with \(\|y\|\le e^{g_1/100}\) after **any** permitted deletion of these axes.
Include on the original samples the [simultaneous response estimate](Yin_C_F0631_v1.md#statement) in its physical application above with a sufficiently small fixed site tolerance \(\epsilon_1\).
Thus the requirement holds off fewer than \(\epsilon_1 n\) sites for each level on each actual member in \(\mathcal F\).
Use the estimate simultaneously over all allowed common conditions and primary lists.
These have bounded supports on available leaves, scalar least stretch at least \(1/(3n)\) by disjointness and the nonzero weights, and the extra ranges of the fixed Gaussian version.
The number of permitted deletion patterns is bounded independently of \(n\), so use a proportionately smaller site tolerance for their intersection.

Give a center at \(t'\) a positive label when this test holds on relative area at least \(1-\epsilon_2\) in \(D\), counting singular levels as failures.
The parameters \(\epsilon_2,\epsilon_1\) are sufficiently small in that order, with \(\epsilon_1<\epsilon_2/100\).
Then fewer than \(n/100\) centers have negative label, by integration.
All the point tests and labels are measurable by the Borel common forms of the derivative lemma and rank tests, or by integrating over the finite rank strata.
No conditions depending on a proposed alternative are in this label.

The ordered packet theorem leaves some member \(s\in\mathcal F\) with both alternatives in \(\mathcal F\) at each complete packet, preserving the label.
Require also the uniform event of the prescribed-coordinate estimate.
Its exceptional probability is exponentially small in \(n b_n\) on this secondary product.
At \(s\) at least \(n/6\) positive centers have degrees in the displayed range, and each has at least \(b_n/(100 k_2)\) complete packets.
Thus at least \(4\theta n b_n\) distinct distinguished marks have such pairs of positive alternatives.
There is one pool \(U\) of at most \(n^{1/100}\) leaves, and all choices are fixed across the disk.
The roles of the two systems are distinct.
For the \(y\) prescription at each alternative only its own positive label is used.
For the \(x\) prescription below only the original member is used.

<a id="direction"></a>
## Recovering the marked coordinate without choosing the exchanged leaves in advance

Use the kernels \(K_i(z)\) of the [two equations at \(s\)](Yin_C_F0636_v1.md#statement) with the common conditions \(\Gamma_s x=0\) on \(x\).
For the two positive corner bounds determining those forms use the fixed disk constants \(e^{2g_1},e^{t+2g_1}\) from (5).
Keep the entire polynomial list in that result and choose a working matrix at each point, common to all the centers.
The resulting kernels depend on \(i\) but on neither alternative.
There are no \(x\) deletions.
For every row \(\ell\) normalized by \(\ell e_0=1\), apply the \(x\) prescription with one additional condition on \(x\) given by the last \(p\) coordinates of \(\ell\).
Use the original sample test with tolerance below \(\kappa/2\), for each such row before counting exceptions.
Then off the exceptional area for (5), [the estimate (7)](Yin_C_F0636_v1.md#directions) gives
\[
         \#\left\{i:\sup_{\xi\in K_i(z),\,\|\xi\|\le1}
                                    |\ell\xi|<e^{-g_1/20}\right\}
                                        <\kappa n .                   \tag{6}
\]
The count here is over the retained secondary centers, all in \(V_0\).
The constants \(K,H\) in that estimate are bounded by \(e^{g_1/100}\) using the explicit response precision and the sharper ratios.
The quantifier over rows is valid even though the exceptional centers can differ from one row to another.

The first component of the vector on each leaf \(j\) is to be \((\delta_j)_1\).
Use
\[
       Y_j(z)=\big((\delta_j)_1,\ -(R_j Z_s\beta_{1}\delta)_1,\ldots,
                                   -(R_j Z_s\beta_p\delta)_1\big)^{\mathsf T}
\]
on \(O_1\) and zero elsewhere, with \(\beta_a\) the column part of the \(a\)-th first axis.
These have common denominator \(\Delta^2\) and numerators of degree \(O(n)\).
The kernels in (6) also use polynomial rows of this degree after clearing the denominator.
There are no upper bounds needed on these data.

At each alternative and passing point write \(\gamma[l]\) for the \(l\)-th entry of the row \(\gamma=\gamma_h\), choose \(l\) maximizing \(|\gamma[l]|\) and take a direction \(y\) with \((a,c)=(E_{l1},0)\), respecting the deletions required by the mixed estimate.
With \(m\) there bounded by \(e^{t+5g_1}\) and \(|\gamma[l]|\ge e^{t-2g_1}/\sqrt{r_*}\), (2) of the mixed derivative gives
\[
                      \left|\sum_j d_{ij}\xi^{\mathsf T}Y_j\right|
                                  \le e^{8g_1}
                      \qquad(\xi\in K_i(z),\ \|\xi\|\le1)              \tag{7}
\]
where \(d_{ij}\) here includes the sign of the edge increment for that change.
The estimates apply to the entire kernel at once.
This is the reason for taking the second derivative on separate axes.

At each distinguished mark subtract the two bounds as estimates on the difference of the functionals and divide by the weight of the distinguished position.
The resulting bound is \(e^{9g_1}\) and all remaining positions are in the common pool.
The test (7) for this difference costs at most \(2\epsilon_2\) relative area in addition to the common exceptional area in (5).
Consequently outside relative area \(4\epsilon_2+O(w/g_1)\), at least half the distinguished marks have these estimates, by Markov on their number.
They give the second hypothesis of the prescribed-coordinate estimate with \(t=-9g_1\) in its notation.
Its first hypothesis is (6).
Thus the estimate there gives (4), with exponent \(19g_1\), on at most \(O(n^{2/100})\) families up to a further vanishing relative area.
Choose \(4\epsilon_2<\epsilon/2\) to contradict the defining failure.
All additional regular exclusions can be fixed after the fractions have been chosen.
This proves the claimed probability bound.

<a id="assembly"></a>
## Passing to the full weak limit

Use \(r=2D_0\) independent right probes as in [the final projection estimate](Yin_C_F0633_v1.md#sketch).
For the \(r\) probes repeat (4) and take all their families.
The area excluded by the probability test tends to zero almost surely for each fixed \(\epsilon\), in addition to the \(O(r\epsilon)\) loss in the union of the disks on a fixed compact chart.
Use the [same scalar reconstruction](Yin_C_F0622_v1.md#reconstruct) with the first row of \(e^{\mathsf T}\), now applied to \(\mathbf x\) without the scalar \(\phi\) of the probability proof.
Indeed the \((\delta_j)_1\) on the observed sites are exactly the trace observation from that row.
As in (2), its lifted coordinate gives the middle column after projection and division by a fixed nonzero constant.
The masked Gaussian columns are allowed omitted source columns.
The additional dimensions beyond the common space of arbitrarily small dimension fraction total at most
\[
           O\big(r n^{1/100+3/100+2/100+1/10}\big)=o(n)
\]
using the dimension exponent \(1/10\).
The recovery error for each column after this projection is at most \(e^{21g_1}\).
The columns see the full operator norm up to polynomial factors and the error (8) there by (9) there.
For the almost sure version the failure for the Gaussian inverse in (9) is summable also after integrating on a fixed disk and applying Markov with area threshold \(n^{-2}\).
The bound on the Gaussian norm holds eventually almost surely, by the Gaussian tail bound or Markov for its fourth power.

Apply the last kernel enlargements on the two sides.
The first \(r\) positive inverse logarithms after division by \(n\) tend uniformly to zero on the retained sets by the bound just proved and (8) of the probe argument.
Use the [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) and the [logarithmic cutoff (2)](Yin_C_F0623_v1.md#statement) for the remaining sum.
For each fixed desired area and dimension loss take a bounded region up to small fixed neighborhoods of the finite exclusions.
One can first choose \(\epsilon\) and the dimension loss, then the further finite exclusions for the site, prescription and reconstruction estimates.
Indeed the mark fraction, the prescribed-coordinate fractions and the area fraction lost on each disk are independent of the chart cover.
On a bounded disk one uses a single grid with bounded overlap, keeping those grid disks whose enlargements are in the regular region, since the functions here are rational.
The number of disks and total area constants for this grid depend only on the outer radius.
The finite exclusions can cost arbitrarily small further area.

On the common almost sure event take increasingly large regions with area and dimension loss decreasing to zero by stages, choosing the stages pathwise.
All exceptional spaces can depend on the array and supplementary variables, independently of the level.
The [full middle comparison](Yin_C_F0621_v1.md#statement) permits exactly these choices.
The normalized sum of inverse logarithms vanishes in local area measure.
As in the final projection estimate, the [centered bounds and fixed exponent criterion](Yin_C_F0506_v1.md#limit) give the vanishing local oscillation required in the middle comparison.
This proves (1) on the Gaussian extension and thus on the original samples.
The mean and centered conclusions follow by [the centered kernel argument](Yin_C_F0510_v1.md#centering) and the deterministic bounds on its disk norms.

## Current assessment

[Selected decision](#decision-absent-reviewed)

## Assessment history

### Decision absent-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:55 |
| status | open |
| reason | Almost sure convergence through all sizes with a separated numerator and one marked letter absent from the denominator awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A marked letter](#statement) | Almost sure convergence through all sizes with the stated signed separation and one active letter absent from the denominator, allowing any nonzero channel rank. |
| argument | [Relative pivots](#argument) | Whole proof, from cyclicity of observed rows through the full weak limit and the centered conclusions. |
| support | [Uniform point test](#heights) | Comparison of each pivot with the projected output and the full observed norm. |
| support | [Two groups of axes](#cube) | Exposure, grouping, ordered packet choices and uniform tests on individual members. |
| support | [Prescribed leaf coordinate](#direction) | Verification of both hypotheses of the marked subspace implication. |
| support | [Full sequence](#assembly) | Finite probes, exceptional dimensions and common almost sure event. |
| support | [Moore–Penrose convention on singular sizes](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of a singular denominator. |
| dependency | [logarithmic cutoff (2)](Yin_C_F0623_v1.md#statement) | Input, nonconstant strict block assumption and the logarithmic cutoff. |
| dependency | [separation from both compatible signed transpose types](Yin_C_F0561_v1.md#statement) | Two-sign separation on the active colors. |
| dependency | [positive-return argument](Yin_C_F0633_v1.md#argument) | Basic comparison and proof in probability for the same model. |
| dependency | [two equations at \(s\)](Yin_C_F0636_v1.md#statement) | Finite polynomial choices, two matching equations at the first member and the mixed estimate at a second member. |
| dependency | [prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Simultaneous recovery on the disks at arbitrary signed logarithmic thresholds. |
| dependency | [the square projection system](Yin_C_F0624_v1.md#pencil) | Fixed probes, physical changes and the projected solution. |
| dependency | [height disks and heights](Yin_C_F0633_v1.md#probes) | Heights and notation on a disk with the chosen external probes. |
| dependency | [the estimate (7)](Yin_C_F0636_v1.md#directions) | First-coordinate inequality and factorization for the marked letter. |
| dependency | [the trace on the physical copies and its quotient](Yin_C_F0623_v1.md#active) | Lifted middle component, trace with copies and the normalized word algebra. |
| dependency | [the oblique estimate](Yin_C_F0625_v1.md#oblique) | Coordinate version of visibility. |
| dependency | [the visibility recurrence (15) and upper test (18)](Yin_C_F0623_v1.md#spread) | Tail recurrence and scalar vector estimate with omitted columns. |
| dependency | [the joint prescription](Yin_C_F0631_v1.md#gaussian) | Ordinary and Gaussian sources and sparse forcing. |
| dependency | [the local oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Integrated upper deficit at the shrinking radii. |
| dependency | [independent candidate representation](Yin_C_F0441_v1.md#statement) | Candidate weights and both cuts. |
| dependency | [the height argument](Yin_C_F0633_v1.md#primary) | Exposure order, two ratios and the submean argument. |
| dependency | [the simultaneous grouping](Yin_C_F0624_v1.md#selection) | Grouping into the two lists with determinant and cofactor maxima. |
| dependency | [the successful cube](Yin_C_F0442_v1.md#statement) | Primary star with all designated corners. |
| dependency | [ordered packet theorem](Yin_C_F0497_v1.md#statement) | One packet, equal labels and a common set of leaves. |
| dependency | [simultaneous response estimate](Yin_C_F0631_v1.md#statement) | Independent choices of the two responses on each primary list under signed separation. |
| dependency | [the final projection estimate](Yin_C_F0633_v1.md#sketch) | A fixed number of fresh independent columns tested before the final projection. |
| dependency | [same scalar reconstruction](Yin_C_F0622_v1.md#reconstruct) | Trace row and its projected quotient on all families. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | The bounded number of leading terms after enlarging the output spaces. |
| dependency | [full middle comparison](Yin_C_F0621_v1.md#statement) | Pathwise comparison and further projection rules. |
| dependency | [centered bounds and fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Passage from area convergence to the required oscillation. |
| dependency | [the centered kernel argument](Yin_C_F0510_v1.md#centering) | Kernel continuity and boundedness on disks. |

### Decision absent-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:05 |
| status | proved |
| reason | The mixed estimate cancels both unknown responses at the changed leaves. Joint prescriptions on each group of primary axes, uniform relative bounds for the pivots and a test of a prescribed coordinate then give a summable failure estimate. The independent review confirms passage to arbitrary couplings and the scalar first-coordinate interpretation of (4), whose missing index is now explicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A marked letter](#statement) | Almost sure convergence through all sizes with the stated signed separation and one active letter absent from the denominator, allowing any nonzero channel rank. |
| argument | [Relative pivots](#argument) | Whole proof, from cyclicity of observed rows through the full weak limit and the centered conclusions. |
| support | [Uniform point test](#heights) | Comparison of each pivot with the projected output and the full observed norm. |
| support | [Two groups of axes](#cube) | Exposure, grouping, ordered packet choices and uniform tests on individual members. |
| support | [Prescribed leaf coordinate](#direction) | Verification of both hypotheses of the marked subspace implication. |
| support | [Full sequence](#assembly) | Finite probes, exceptional dimensions and common almost sure event. |
| support | [Moore–Penrose convention on singular sizes](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of a singular denominator. |
| dependency | [logarithmic cutoff (2)](Yin_C_F0623_v1.md#statement) | Input, nonconstant strict block assumption and the logarithmic cutoff. |
| dependency | [separation from both compatible signed transpose types](Yin_C_F0561_v1.md#statement) | Two-sign separation on the active colors. |
| dependency | [positive-return argument](Yin_C_F0633_v1.md#argument) | Basic comparison and proof in probability for the same model. |
| dependency | [two equations at \(s\)](Yin_C_F0636_v1.md#statement) | Finite polynomial choices, two matching equations at the first member and the mixed estimate at a second member. |
| dependency | [prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Simultaneous recovery on the disks at arbitrary signed logarithmic thresholds. |
| dependency | [the square projection system](Yin_C_F0624_v1.md#pencil) | Fixed probes, physical changes and the projected solution. |
| dependency | [height disks and heights](Yin_C_F0633_v1.md#probes) | Heights and notation on a disk with the chosen external probes. |
| dependency | [the estimate (7)](Yin_C_F0636_v1.md#directions) | First-coordinate inequality and factorization for the marked letter. |
| dependency | [the trace on the physical copies and its quotient](Yin_C_F0623_v1.md#active) | Lifted middle component, trace with copies and the normalized word algebra. |
| dependency | [the oblique estimate](Yin_C_F0625_v1.md#oblique) | Coordinate version of visibility. |
| dependency | [the visibility recurrence (15) and upper test (18)](Yin_C_F0623_v1.md#spread) | Tail recurrence and scalar vector estimate with omitted columns. |
| dependency | [the joint prescription](Yin_C_F0631_v1.md#gaussian) | Ordinary and Gaussian sources and sparse forcing. |
| dependency | [the local oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Integrated upper deficit at the shrinking radii. |
| dependency | [independent candidate representation](Yin_C_F0441_v1.md#statement) | Candidate weights and both cuts. |
| dependency | [the height argument](Yin_C_F0633_v1.md#primary) | Exposure order, two ratios and the submean argument. |
| dependency | [the simultaneous grouping](Yin_C_F0624_v1.md#selection) | Grouping into the two lists with determinant and cofactor maxima. |
| dependency | [the successful cube](Yin_C_F0442_v1.md#statement) | Primary star with all designated corners. |
| dependency | [ordered packet theorem](Yin_C_F0497_v1.md#statement) | One packet, equal labels and a common set of leaves. |
| dependency | [simultaneous response estimate](Yin_C_F0631_v1.md#statement) | Independent choices of the two responses on each primary list under signed separation. |
| dependency | [the final projection estimate](Yin_C_F0633_v1.md#sketch) | A fixed number of fresh independent columns tested before the final projection. |
| dependency | [same scalar reconstruction](Yin_C_F0622_v1.md#reconstruct) | Trace row and its projected quotient on all families. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | The bounded number of leading terms after enlarging the output spaces. |
| dependency | [full middle comparison](Yin_C_F0621_v1.md#statement) | Pathwise comparison and further projection rules. |
| dependency | [centered bounds and fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Passage from area convergence to the required oscillation. |
| dependency | [the centered kernel argument](Yin_C_F0510_v1.md#centering) | Kernel continuity and boundedness on disks. |
| review | [Independent review](../audits/reviews/Yin_R_F0641_v1.md#finding) | Independent review of almost sure convergence with a marked letter of any rank outside the denominator. |
