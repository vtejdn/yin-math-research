---
author: Yin
---

# Fixed probes and a return estimate for a separated numerator

We continue the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
We use the square system and derivative from [the fixed-probe calculation](Yin_C_F0624_v1.md#statement).

<a id="statement"></a>
## The comparison in probability

Use the [array model and nonconstant strict numerator](Yin_C_F0623_v1.md#statement).
In particular with \(p=m+q\) the orders of the output and denominator are \(m,q\), and
\[
        M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
                \qquad R=D-CQ^\dagger B .
\]
The free denominator is injective.
Keep any coupling across sizes under (L-off), (D-trunc).
Assume [separation from the compatible signed transposes](Yin_C_F0561_v1.md#statement) for the active colors of \(M_z\), also allowing a deterministic subsequence on which this holds.

We will use the simultaneous prescription and its extra rows in [the two-orientation estimate](Yin_C_F0631_v1.md#statement), including the [Gaussian source version](Yin_C_F0631_v1.md#gaussian).
In particular use the conditional exponential bound for prescribed supports in its [proof with additional rows](Yin_C_F0631_v1.md#changes).
With these inputs,
\[
                 \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D(s)-C(s)Q(s)^{-1}B(s)}
                              \qquad\text{in probability},             \tag{1}
\]
counting algebraic multiplicities with weights \(1/(mn)\), with normalized channel trace and affiliated inverse on the free side.
The mean probabilities then converge weakly.
All centered disk potentials converge in probability and in all positive finite moments of every finite local \(L^v\) norm, \(v\ge1\).
The conclusion includes sizes on which there is no chance of exact invertibility.
The proof uses no rate for an event whose probability tends to zero.
Accordingly it does not yield (1) almost surely for every coupling.

<a id="argument"></a>
<a id="probes"></a>
## What has to be tested at just one column

Take the [ordinary sites](Yin_C_F0502_v1.md#ordinary), with the initial reserved interval denoted by \(A_{\rm res}\) and \(O_1=O\setminus A_{\rm res}\).
Use the [square system (1) and its inverse (2)](Yin_C_F0624_v1.md#pencil), writing
\[
    L=\mathscr L_z,\quad Z=L^{-1},\quad
    \Delta=\det L,\qquad
    \mathcal B=J_g^* Z J_f=P_X^* I^*G_z I P_Y,\qquad D_0=p+2q+2p q^2 .
\]
The maps \(I,J_f,J_g\), two oblique projections and physical channels are as there.
Use common Gaussian lists independent of the original arrays, taking prefixes of appropriate widths according to the dimension labels there.
Include the deterministic initial omitted interval and use \(V_0\subseteq O_1\) from the Gaussian source version of the prescription.
It misses \(o(n)\) sites eventually almost surely.
All required columns of the projection lists are eventually amongst the indicated prefixes almost surely, by the choice of the deterministic schedule.
The ordinary and available sites are fixed by the data on the diagonals, initial interval, edges meeting the omitted sites and supplementary Gaussian lists.
The projection norms are bounded by \(n^{C}\) eventually almost surely.
Write \(A=\mathcal H_{j_*}\) for the physical coefficient of one active color of \(M_z\).
Use the [two lifts in (12)](Yin_C_F0623_v1.md#active) with \(|w_*^{\mathsf T} A v|\) a fixed positive number.
Use compact regular regions avoiding the finite sets for the estimates.

Before choosing any primary site take independent centered circular complex Gaussian columns \(f_0,g_0\) in the \(p\) coordinates on \(O_1\), by restriction of independent full columns of variance \(1/n\), independent of the original and square-system data.
Use
\[
                        f=J_f f_0,\qquad g=g_0^*J_g^* .
\]
One such pair is enough until the [final estimate](#sketch).
With \(\mathbf x\) the physical part of \(Zf\), put
\[
                   Y_j(z)=w_*^{\mathsf T}A\mathbf x_j(z).
\]
The expressions \(\Delta,\ \Delta\mathcal B,\ \Delta Y_j\) and \(\Delta g Z I_h A v\), with \(I_h\) the physical inclusion at a site \(h\), have expression degree \(O(n)\) by the square-system calculation.
All entries of the last two products use fixed additional field factors on the regular chart.
There is no bound required on the size of \(\mathbf x\), and \(\Delta\) can be arbitrarily small.

Use the [height disks](Yin_C_F0504_v1.md#heights) \(D\) of radius \(n^{-1/200}\), step one quarter of that radius, covering one fixed bounded disk in the chart.
The notation \(D\) for such a disk will be used only after fixing the output pencil.
Put
\[
\begin{split}
   v_0&=\log\sup_{8D}|\Delta|,\qquad
   v_1=\log\sup_{8D}\|\Delta\mathcal B\|_{\max},\quad t=v_1-v_0,\\
   w&=n^{1-1/1000},\quad \phi=e^{-v_0}\Delta .
\end{split}
\]
The maximum norm is the largest modulus of the coordinate entries.
Almost surely eventually both heights are finite since \(G_z\) has rank \(pn-o(n)\) at generic levels and the projections cost \(o(n)\) ranks.
Call a point \(z_*\in D\) good for this member and disk if the three tests below hold.

* The scalar determinant and the maximum cofactor norm in the two heights are at least \(e^{v_0-w}, e^{v_1-w}\), respectively.
* At least \(0.9n\) available sites \(h\) have
\[
                 |(\Delta g Z I_h A v)(z_*)|\ge e^{v_1-4w}.
\]
  At each such site also require this modulus at least \(e^{-w}\) times its supremum on \(8D\).
* The listed Gaussian probes and projections have polynomial norm and all the dimensions and transversality requirements of the square system hold.
  Require also \(|V_0|\ge0.99n\).

The area of points failing the tests, summed over these disks, tends to zero in probability.
For the heights and the deficits of individual site functions use [local oscillation (4)](Yin_C_F0500_v1.md#oscillation), on a common enlarged chart disk.
The relative displacement tested there is \(O(n^{-1/200})\), giving integrated upper bound \(O(n^{1-1/400})\), hence \(o(1)\) after division by \(w\).
Average over the sites and use bounded overlap.
Identically zero site functions need no deficit test.
For the lower bound at an individual point of height comparison, choose a coordinate row attaining the maximum entry of \(\mathcal B\).
By the [coordinate visibility argument](Yin_C_F0625_v1.md#oblique) this row of \(J_g^* Z I_h A v\), multiplied by \(\Delta\), has modulus at least \(e^{v_1-3w}\) at all but \(n/100\) sites.
Indeed its conjugate middle vector has orthogonal projection norm at least \(e^{v_1-w}/(n^C|\Delta|)\) on the required side.
Apply (13) with the lifted pairing and \(t\) there equal to \(4w\), normalizing by that projected norm, with the coordinate source, masked Gaussian prefixes and the adjoint equations of the square system.
The use of (15)–(18) only requires the column spans, and the coordinate can be included as one exceptional site in the second range.
This gives the indicated lower bound after the polynomial losses.
Conditionally on these data and the point, the probability of missing the threshold \(e^{v_1-4w}\) for the Gaussian row \(g_0^*\) at such a site is at most \(n e^{-2w}\) by one complex Gaussian coordinate.
Integrate before any marking selection.
This proves the assertion about good points without imposing a norm bound on the auxiliary solutions.

Fix \(0<\epsilon<1\) and a tolerated probability \(0<\delta<1\).
There are \(\eta>0\) and a finite integer \(N_*\) with the following property.
For the fixed disk \(D\), allow at most \(N_*\) sets of observation data, each consisting of \(J'\subseteq O_1\) of at least \(\eta n\) leaves and a subspace \(V\subseteq\mathbb C^{J'}\) of dimension at most \(n^{1/20}\), fixed over the disk.
The goal is that outside relative area at most \(\delta\) in the disk, at each point one of these sets gives
\[
         \operatorname{dist}((\phi(z)Y_j(z))_{j\in J'},V)
                         \le e^{\epsilon n}.                           \tag{2}
\]
Use the polynomial continuation at singular points.
For every specified \(z_*\in D\), the probability of failure of this goal **and** goodness at \(z_*\) is below \(\delta\) for all sufficiently large sizes, uniformly over the disks and these points.
The constants can be fixed before taking the large size limit.
We prove this next.
The existence conditions for (2) are measurable by compactness of the Grassmannians and lower semicontinuity of the area of strict failure by Fatou's lemma, with finitely many possible discrete choices.
For this use the polynomials before division, stratifying by ranks and treating their finitely many coefficients and height scalars as parameters.

<a id="primary"></a>
## A fixed primary cube with positive exterior probability

Use the [candidate representation](Yin_C_F0441_v1.md#statement) for the one chosen color, with mark parameter \(b_n\).
Choose a constant \(b\) sufficiently large for the simultaneous prescriptions with the two sets of additional rows and the common exclusions and deletions of [the derivative lemma](Yin_C_F0624_v1.md#derivative).
Use \(b'=bL_1\) primary axes with \(L_1\) sufficiently large for [the simultaneous grouping](Yin_C_F0624_v1.md#selection).
All these numbers can be fixed before \(\delta\) is used.

Divide the site set into four fixed nearly equal intervals, and intersect each with \(V_0\).
Use the first and second as primary centers and neighbors and the third and fourth as secondary centers and leaves.
Retain eligible edges across each of these two cuts, using only centers with at least \(n/20\) eligible neighbors.
Outside failure of vanishing probability all but \(n/100\) centers on each side meet the threshold by the eligible cut estimate.
Condition on the supplementary lists, other entries, candidates and marks meeting the initial interval and then the omitted sites, in the [ordinary exposure order](Yin_C_F0504_v1.md#application).
One may then fix all marks except the retained edges on the two cuts.
These are still product marks.
In either cut, except with probability \(e^{-c' n b_n}\), fewer than \(n/100\) retained centers have degree outside \([b_n/50,2b_n]\).
This follows from the individual binomial estimates \(e^{-c'' b_n}\), independence across centers of each cut and a union over sets of centers.

Suppose the asserted failure with goodness has probability at least \(\delta\) along a sequence.
Include the cut conditions, the [averaged exchange tests](#exchange) and the eventual almost sure requirements above, losing \(o(1)\).
Also impose the [marked incidence bound](Yin_C_F0441_v1.md#statement) for the small leaf fraction used below.
By [the dimension comparison](Yin_C_F0630_v1.md#dimensions) the three dimension labels can be restricted to one residue triple modulo \(2pq^2+2q+1\) at a cost bounded independently of \(n\).
Members so restricted that differ on one star have equal labels.
One exposure leaves an event with probability bounded below by a positive constant.
In this argument start with the event on the whole sample before restricting it to one exposure.
The imposed tests on the realized array do not need to be independent of any marks.

At each member designate all primary marks starting from passing sites of the test with \(g\) at \(z_*\).
There are at least \(10^{-3}n b_n\) such ordered marks for large sizes by the counts above.
Use the [positive probability primary cube](Yin_C_F0630_v1.md#grids), fixing any data outside the primary cut and secondary cut as above.
The proof of that cube uses the second cut simply as independent exterior variables.
It gives one primary site \(h\) and fixed choices of its entire star, including \(b'\) disjoint exchanges of one mark each, with all corners satisfying the event and the test at \(h\) on an exterior event of probability bounded below.
The three dimensions agree at all corners.
The Gaussian lists and projected system slots at those labels therefore agree as well.

At \(z_*\) group axes and choose the base by the simultaneous grouping with all coordinate probes of \(\mathcal B\).
By a finite pigeonhole and fixing the remaining marks outside the secondary cut, retain a common grouping and base with exterior probability at least \(p_0>0\) on the secondary product.
This lower bound depends on the initial probability and fixed channel and cube counts only.
Denote an exterior member by \(s\), and its primary corners by \(\nu\), using no superscript for the base.
Then
\[
                     v_0^\nu\le v_0+O(w),\qquad v_1^\nu\le v_1+O(w).    \tag{3}
\]
Indeed at \(z_*\) the base determinant is maximal on that cube and the maximum entry of its cofactor list is within a fixed factor of the maximum on all corners.
All corners satisfy the two height comparisons.
Only the actual base needs the lower bounds for the next step.

Put \(g_1=n/(\log n)^4\).
Except on relative area \(O(w/g_1)\) of \(D\),
\[
         |\Delta|\ge e^{v_0-g_1},\qquad
                   |\Delta g Z I_h A v|\ge e^{v_1-2g_1}.              \tag{4}
\]
For each function use its logarithm minus its supremum logarithm on \(8D\), nonpositive there.
Its value at \(z_*\) is at least \(-w\) by goodness.
The submean inequality on the disk of twice the radius centered there bounds its absolute integral over \(D\) by \(4w |D|\).
Use also the lower bound at \(z_*\) for the second function.
By (3) and (4) the two corner suprema \(M_0,M_1\) of the derivative lemma for the actual probes are at most \(e^{2g_1},e^{t+2g_1}\), using their polynomial norms and the normalization by \(\Delta\).
At the same points \(|g Z I_h A v|\ge e^{t-2g_1}\).
This comparison does not require \(t\) to be positive.
Using \(\Delta\) in both heights allows the factors depending on the three dimensions and on the kernel positions to vary between samples.

<a id="exchange"></a>
## Using only the average over the reverse exchanges

For a fixed member \(t'\) form the common forms \(\Gamma_{t'}\) in the derivative lemma across the \(b\) primary changes at \(h\) and its inverse \(Z_{t'}\).
A parameter point here is one level of \(D\), with uniform area for the parameter law.
A proposed reverse exchange of a present and an absent mark at center \(i\) specifies two leaves and the row and column blocks of the actual increment from the resulting member \(s\) to \(t'\).
Call this exchange bad at this point if one cannot prescribe
\[
  \alpha(y) Z_{t'} I_i=(A v)w_*^{\mathsf T},\qquad
  \pi_i Z_{t'}\beta(y)=0,\qquad
  \alpha(y) Z_{t'} v_0'=0,\qquad
                 u Z_{t'}\beta(y)=0                                  \tag{5}
\]
in the common kernel with cost \(\|y\|\le e^{g_1}\) after some allowed deletion.
Here \(I_i u+v_0'\pi_i\) is the letter increment and \(I_h\alpha(y)+\beta(y)\pi_h\) the primary change.
The notation \(v_0'\) denotes the column part of the second increment only.
At the finitely many singular levels one can count a failure.

The scalar column drives of the primary changes and their conjugates have disjoint supports in \(V_0\) of bounded total size, each of norm at least \(1/(3n)\).
The simultaneous prescription therefore applies with coefficient \(A\) and its transpose as drives.
The target is (1) of that prescription and the two zero rows are its additional rows (20).
The cost is sufficient since the lifted coefficients are bounded on the regular compact set and the loss there is at most \(\exp(2^{20}(\log n)^3)\).
For the same uniform data on each member the failure fraction under one reverse exchange averaged over centers tends to zero almost surely.
Use [the weighted exchange count](Yin_C_F0630_v1.md#exchange) with the joint estimate in place of its single orientation.
In detail, if a fixed positive fraction fail, sampling one exchange independently per active center produces a fixed positive fraction of failed sites with probability bounded below.
Keep a sufficiently small fixed fraction \(\tau\) of these sites, avoid all their selected leaves in the fresh column set, and retain the original mark on one of the two edges per site.
At each such site the per-assignment weight bound is \(C/(n b_n)\) times its mark indicator.
The full records on these selected edges are available with the old data, jointly independent of the fresh entries.
For fixed assignments on the common input tests the conditional estimate for the relaxed witnesses of (20) costs \(e^{-A' n}\) for any sufficiently large fixed \(A'\).
Use the freedom to represent the entries of the fresh rectangle independently in that proof, dropping any further conditions from the original marks there.
Thus the cost from assignments including the mark probabilities is at most
\[
                \left(n^2\,\frac{C}{n b_n}\frac{b_n}{n}\right)^{\lfloor\tau n\rfloor}.
\]
It is absorbed exactly as in the one-orientation count.
The Gaussian source version permits these old columns and the unrestricted common homogeneous conditions.
These estimates apply before imposing the event under test, uniformly for the admissible data at the realized member, and hence include the primary choices made above.

Fix a sufficiently small constant \(0<\lambda<1/10\).
Require the reverse exchanges to pass (5) outside relative area \(\lambda\) each.
The fraction failing this requirement in the same average tends to zero, by integration and Markov, as in the dimension comparison.
This is the averaged requirement imposed on the event in the primary step.
Its tolerance can be fixed after the lower bound \(p_0\) is computed from \(\delta/2\), the cut counts and the cube counts.

On the retained secondary product use [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) with all eligible centers of degree in \([b_n/50,2b_n]\) positive, constant scores and the already fixed residues.
There are at least \(n/6\) positive centers per member.
It gives one member \(s\) and a single set \(U\) of \(O(\log n)\) leaves.
At least \(c n b_n\) distinct ordered marks \(i\to j\) at \(s\) have a fixed exchange removing \(j\) and inserting \(l\in U\), to a member \(t'\) with its reverse exchange passing the preceding requirement.
The constant \(c>0\) need not depend on \(\lambda\) or \(\epsilon\).
The three dimensions of the primary bases at \(s,t'\) agree by the residue test.
Thus (4) of the derivative lemma applies using (5), and the height estimates give
\[
                        |w_*^{\mathsf T}u Z_s f|\le e^{7g_1} .        \tag{6}
\]
Indeed (3) and (4) give \(M_0\le e^{g_1+O(w)}\) and \(M_1\le e^{t+g_1+O(w+\log n)}\).
Using \(|g Z_s f|\le M_1\) and the displayed pivot lower bound gives \(e^{5g_1+O_b(w+\log n)}\le e^{7g_1}\) after division.
The exceptional relative area per exchange is at most \(\lambda+O(w/g_1)\).
Writing \(d_{ij}\) for the nonzero oriented candidate difference, divide (6) by \(d_{ij}\) and multiply by \(\phi\).
It follows that
\[
              \left|\phi\left(Y_j-\frac{d_{il}}{d_{ij}}Y_l\right)\right|
                    \le e^{8g_1}                                     \tag{7}
\]
off that area for each fixed comparison, on the one original member \(s\).

<a id="transfer"></a>
## Passing to fixed sets and spaces

Each function on the left of (7) before taking modulus has expression degree \(O(n)\) in fixed generators on the chart.
The coefficient sizes may depend arbitrarily on the member.
Fix a small number \(0<\alpha<1/10\).
By the local oscillation estimate (4) applied on \(D\), the relative area where the logarithm is below its supremum within distance \(3\alpha\) times the radius by more than \(\epsilon n/4\) is at most \(C\sqrt{\alpha}/\epsilon\).
An identically zero function can be counted as always passing.
To obtain fixed observation data there is no need to have regularity on every small disk at once.
Take \(\alpha\) sufficiently small and the preceding \(\lambda\) sufficiently small that
\[
           C\sqrt{\alpha}/\epsilon+\lambda+O(w/g_1)<\delta/4
\]
for large \(n\).
By averaging over the fixed list of comparisons, except on relative area at most \(\delta/2\), at least half the list satisfy (7) and the local oscillation bound at the point.
Cover \(D\) by at most \(N_*=O(\alpha^{-2})\) disks of relative radius \(\alpha\).
In each meeting the good set fix one good point.
At least \(c n b_n/2\) comparisons there satisfy (7) on the entire smaller disk with the threshold enlarged to \(e^{\epsilon n/2}\).

By the imposed marked incidence bound these comparisons reach at least \(\eta n\) distinct original leaves for \(\eta<c/20\).
Use those leaves for \(J'\), keeping one witnessing comparison for each of them.
The map from the \(|U|\) values \((\phi Y_l)_{l\in U}\) to the indicated predictions on \(J'\) has fixed coefficients.
Its range has dimension at most \(|U|=O(\log n)\).
Thus (2) holds there with this range since \(\sqrt n e^{\epsilon n/2}\le e^{\epsilon n}\) eventually.
These data on the smaller disks give the desired area bound on \(D\).
This contradicts failure at \(s\) and proves the probability assertion.
The order of choices is consistent since \(\delta\) gives the retained probability and the mark fraction \(c\), then \(\epsilon,\delta\) give the spatial radius and the return tolerance.
The count of admissible primary axes preceded all these choices.

<a id="sketch"></a>
## Finitely many independent columns control the projected norm

Let \(r=2D_0\).
Use the [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) for the orthogonal compression of \(G_z\).
Before the last two kernel enlargements, [its proof](Yin_C_F0625_v1.md#last) makes the extra enlargement on the output side alone.
The input side at that step excludes exactly the coordinate omissions and the copies of the physical images of \(\ker Q\).
Write \(C_X\) for the corresponding remaining orthogonal output projection restricted to \(O_1\), and set
\[
                          B'=C_X\mathcal B .
\]
Indeed \(C_X P_X^*=C_X\), and \(P_Y\) maps into the orthogonal complement of those input exclusions with polynomial norm.
Thus off vanishing area, almost surely eventually
\[
                 s_{r+1}^\downarrow(B')\le\exp(2n/(\log n)^4).          \tag{8}
\]
This inference applies also with the present square Gaussian projection lists, since the orthogonal estimate precedes this factorization and the projection norm is at most polynomial.
The exceptional output space may include any fixed initial exclusions of the preceding estimates on that side.

The projection can be chosen before the fresh probe columns are drawn.
For measurability one may use rational approximations within the fixed initial coordinate spaces at each finite size, outside arbitrarily small extra area.
Indeed restrict first to compact subsets away from the finite spectrum with arbitrarily small lost area, so the matrix norm is bounded at this size.
Select the first subspace in a countable dense list in orthonormal coordinates on the complement of the initial exclusions, with a factor two slack before increasing the exponent in (8) and any prescribed positive allowance for dimension and area.
The area tests use integrals of Borel inequalities.
This argument permits decreasing deterministic allowances by stages.

Draw \(r\) independent fresh Gaussian columns \(F\) of variance \(1/n\) on \(O_1\) as in the one-column test.
For each fixed regular level at which \(B'\) is defined, conditionally on the previous data, the projection of \(F\) on the first \(r\) right singular vectors of \(B'\) in orthonormal coordinates is a square Gaussian of the same variance.
Its inverse has norm at most \(n^4\) except with probability \(O(n^{-6})\) by [the column distance estimate](Yin_C_F0624_v1.md#pencil).
The domain has dimension at least \(r\) eventually and one can complete the list of right vectors at zero.
Integration and Markov therefore give this bound off vanishing area.
Also \(\|F\|\le n\) with probability tending to one.
Thus for every orthogonal projection \(C'\) and each retained level, by matching the first \(r\) right coordinates of each unit input by a combination of \(F\),
\[
                \|C'B'\|\le n^4\|C'B'F\|
                          +(1+n^5)s_{r+1}^\downarrow(B').             \tag{9}
\]
This holds even when \(C'\) is chosen using \(F\).

Apply (2) to each column, using a fresh row probe if desired.
For a fixed disk integrate its failure with goodness against \(z_*\) uniform on that disk.
The expected total area of disks on which some column lacks (2), summed over the covering, is at most \(C r\delta+o(1)\).
Here use the bounds for points failing the tests and bounded overlap, since the total area in question is bounded.
On the other disks the additional area discarded by (2) for the columns is at most \(C r\delta\).
Outside further vanishing area the factor \(|\phi|\) is at least \(e^{-w}\) on each disk, by the first height test and local oscillation.
No independence between the probe successes on the disks is needed.

For (2) apply [the reconstruction of the final coordinates](Yin_C_F0622_v1.md#reconstruct) with the trace on \(D_0\) copies of the physical system, using the components of \(\rho=w_*^{\mathsf T}A\) as coefficients on the copies of \(\phi\mathbf x\).
The trace is precisely the observation in (2).
Omit \(T\cup A_{\rm res}=[n]\setminus O_1\) and use the independent omitted-column construction as in [the source argument for (18)](Yin_C_F0623_v1.md#spread).
It applies also to the fixed number of new Gaussian columns, taking one extra independent color per physical column group with zero coefficient in the pencil.
Their entries on \(O_1\) can be supplied by columns at the initial omitted sites.
The physical equations with projected Gaussian source have zero residual modulo the omitted ranges, since \(P_Y f_0\) is \(f_0\) plus a combination of the projected-system Gaussian columns.
There is no bound required on the coefficients multiplying these ranges.

Take the dimension exponent \(1/10\) and a common space of arbitrarily small dimension fraction in the reconstruction.
The lifted output gives \(\rho(v)(c+E_r r_0)\) by (10), where \(c,r_0\) are the middle and first components of the solution before scaling.
Here the notation for \(r_0\) distinguishes it from the integer \(r\).
Apply the fixed \(C_X\) on the middle restriction.
This kills the \(E_r r_0\) contribution because \(r_0\in\ker Q^*\), and gives exactly the corresponding column of \(B'F\) from \(c\).
Use all constant channel units to allow the fixed field coefficients in this reconstruction, as in the final projection step.
After undoing \(\phi\) and dividing by the nonzero constant \(\rho(v)\), the distance of each such column from the sum of these spaces is at most \(e^{2\epsilon n}\) for large \(n\), since the reconstruction costs \(e^{O((\log n)^2)}\).
Besides fixed multiples of the common dimension, the total cost is at most
\[
           O\big(r N_* n^{1/100+1/20+1/10}\big)=o(n) .
\]
Use for \(C'\) in (9) the projection in the output onto the complement of that sum, containing the range of this sum in \(\operatorname{ran}C_X\) by applying \(C_X\) to all the spaces.
Then \(C'C_X\) is an orthogonal projection.

Finally impose both missing kernel exclusions \(P^*\ker Q,\ J\ker Q^*\) of [the middle criterion (3)](Yin_C_F0621_v1.md#statement), on the respective sides, with \(P,J\) there the denominator extraction and injection.
Further orthogonal compression can only decrease the singular values.
On the input complement of the original exclusions \(P_Y\) acts by the identity.
Consequently (8)–(9) give an upper bound \(3\epsilon n\) on the first positive singular logarithm of the final projected middle inverse off the stated exceptions.
The first \(r\) such terms cost at most \(3r\epsilon n\).
The remaining sum divided by \(n\) vanishes in area by the fixed cutoff and the logarithmic cutoff there.

To spell out the limiting argument take any subsequence.
On larger and larger integer disks use finite covers by regular chart disks up to successively smaller area.
The positive fractions in (2) and the spatial tolerances are fixed at each step.
The number of charts can be kept under control by working on a single larger disk for the polynomial height functions after clearing the fixed denominators, and ignoring tiny neighborhoods of their zeros for the fixed lifting estimates.
For a more precise order, \(M_z\) and its lifts here are rational over \(\mathbb C(z)\).
For a given outer radius and tolerance, avoid fixed small neighborhoods of the poles of \(v,w_*\) and the exceptional points of the initial pencil and coordinate visibility with its fixed fractions.
Take a finite covering of the remaining compact set with room for the enlarged disks.
Choose \(\delta\) so small that the expected area bounds for the whole covering are as small as desired, then take the resulting \(\eta\).
If the reconstruction at this \(\eta\) needs further finite exclusions, impose them **after** (2), allowing arbitrarily small extra area.
The prescription can be used on these initial compact sets up to any further arbitrarily small fixed area loss by first deleting neighborhoods of its additional finite exceptions.
For this use (5) in the reverse test with any prescribed relative area allowance, ignoring the primary disks that meet those neighborhoods.
The probability and observation constants require only the fixed axis counts and probability tolerances, so these extra deletions do not change them.

Let all the area, dimension and logarithmic tolerances decrease to zero by choosing a further subsequence, with failure probabilities summable by Markov and the eventual estimates at each fixed step.
For instance require expected area below \(2^{-3j}\) before using threshold \(2^{-j}\) on the \(j\)-th disk.
Use one sum of the spaces for the finitely many sets then in use, choosing each common dimension fraction small enough for its fixed channel factors and the number of sets.
Along this further subsequence almost surely there are admissible spaces of sublinear total dimension for which the whole normalized sum in the middle criterion tends to zero locally in area measure.
That criterion holds pathwise for all such choices, extending them arbitrarily by the basic spaces at other sizes.
The [exponential bound on inverse minors](Yin_C_F0506_v1.md#inverse) and [the fixed exponent criterion](Yin_C_F0506_v1.md#limit) give the vanishing local \(L^1\) oscillation required there.
Equivalently apply the middle comparison first and the same centered bound to the characteristic logarithm.
This proves almost sure weak convergence on the further subsequence.
The weak limit concerns only the original arrays, proving (1) by the subsequence criterion.
Use [the centered kernel argument](Yin_C_F0510_v1.md#centering) and the deterministic disk norm bounds for the remaining assertions.

The probability lower bound on the failure event is essential to this proof.
The [counting obstruction](Yin_C_F0630_v1.md#obstruction) precludes using just the prescribed menu and averaged return estimates at arbitrarily small event probabilities.
It does not disprove almost sure convergence on the arrays.

## Current assessment

[Selected decision](#decision-probability-reviewed)

## Assessment history

### Decision probability-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:33 |
| status | open |
| reason | The assembly using reverse exchanges and a fixed number of external probes awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison in probability](#statement) | Full-sequence convergence on the stated separated arrays, including singular sizes and the centered modes. |
| argument | [Fixed probes](#argument) | Whole proof by one-column observation, positive-probability return and a fixed number of fresh columns. |
| support | [Ordered exchanges](#exchange) | The weighted rank estimate with simultaneous primary directions. |
| support | [Final projection](#sketch) | Large-index cutoff before the final kernel enlargement and transfer from Gaussian columns. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of a singular denominator. |
| dependency | [the fixed-probe calculation](Yin_C_F0624_v1.md#statement) | Realization and derivative with fixed slots. |
| dependency | [array model and nonconstant strict numerator](Yin_C_F0623_v1.md#statement) | Hypotheses and the logarithmic cutoff. |
| dependency | [separation from the compatible signed transposes](Yin_C_F0561_v1.md#statement) | Precise signed separation for the active colors. |
| dependency | [the two-orientation estimate](Yin_C_F0631_v1.md#statement) | Two targets at the same choice of primary coefficients. |
| dependency | [Gaussian source version](Yin_C_F0631_v1.md#gaussian) | Allowed ranges, masks and available sites for the projected variables. |
| dependency | [proof with additional rows](Yin_C_F0631_v1.md#changes) | Uniform conditional exponential bound for the relaxed witnesses, including both additional rows. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Choice of sites and exposure of the entries touching the first interval. |
| dependency | [the column distance estimate](Yin_C_F0624_v1.md#pencil) | Square system, coordinate probes, bounds on projection norms and Gaussian column distances. |
| dependency | [two lifts in (12)](Yin_C_F0623_v1.md#active) | The row observation and its nonzero marked pairing. |
| dependency | [height disks](Yin_C_F0504_v1.md#heights) | Choice of radii, grid and height functions. |
| dependency | [local oscillation (4)](Yin_C_F0500_v1.md#oscillation) | Averaged deficit for polynomial expressions on small disks. |
| dependency | [coordinate visibility argument](Yin_C_F0625_v1.md#oblique) | Transfer of (13) to the coordinate columns with the masked Gaussian inputs. |
| dependency | [marked incidence bound](Yin_C_F0441_v1.md#statement) | Candidate representation, cut lower bounds, individual weights and incidence bounds. |
| dependency | [the derivative lemma](Yin_C_F0624_v1.md#derivative) | Two-corner comparison (4) at a prescribed response. |
| dependency | [the simultaneous grouping](Yin_C_F0624_v1.md#selection) | Choosing the smaller cube and base retained across members. |
| dependency | [ordinary exposure order](Yin_C_F0504_v1.md#application) | Order of revelation for the available graph. |
| dependency | [the dimension comparison](Yin_C_F0630_v1.md#dimensions) | Residues for the three dimensions under a single star change. |
| dependency | [positive probability primary cube](Yin_C_F0630_v1.md#grids) | A fixed primary site and exchanges retaining positive exterior mass. |
| dependency | [the weighted exchange count](Yin_C_F0630_v1.md#exchange) | Average failures via one actual marked position and one uniform replacement. |
| dependency | [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) | Positive return and a common pool of logarithmic size. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | First fixed number of singular values to be controlled. |
| dependency | [its proof](Yin_C_F0625_v1.md#last) | Only the output needs enlargement up to (23) before imposing the two kernel spaces. |
| dependency | [the reconstruction of the final coordinates](Yin_C_F0622_v1.md#reconstruct) | Uniform level-independent recovery of the specified middle coordinates. |
| dependency | [the source argument for (18)](Yin_C_F0623_v1.md#spread) | Gaussian columns supplied by extra colors on the omitted interval. |
| dependency | [the middle criterion (3)](Yin_C_F0621_v1.md#statement) | Pathwise criterion and permitted further projections. |
| dependency | [exponential bound on inverse minors](Yin_C_F0506_v1.md#inverse) | Uniform bounds on the vector of minors after clearing the common determinant. |
| dependency | [the fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Convergence in area extended to finite local powers. |
| dependency | [the centered kernel argument](Yin_C_F0510_v1.md#centering) | Continuity and boundedness of the centered kernel and equivalence with weak convergence. |
| support | [counting obstruction](Yin_C_F0630_v1.md#obstruction) | Scope of the event-probability limitation only. |

### Decision probability-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:49 |
| status | proved |
| reason | The positive lower probability survives the primary choice and bounds the average return from below. The simultaneous extra rows then suffice under the reverse sampling, and finitely many fresh probes control the norm after the first projection. Independent inspection also verified the retained slack in (6) and identified the local notation for the omitted set, both clarified here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison in probability](#statement) | Full-sequence convergence on the stated separated arrays, including singular sizes and the centered modes. |
| argument | [Fixed probes](#argument) | Whole proof by one-column observation, positive-probability return and a fixed number of fresh columns. |
| support | [Ordered exchanges](#exchange) | The weighted rank estimate with simultaneous primary directions. |
| support | [Final projection](#sketch) | Large-index cutoff before the final kernel enlargement and transfer from Gaussian columns. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of a singular denominator. |
| dependency | [the fixed-probe calculation](Yin_C_F0624_v1.md#statement) | Realization and derivative with fixed slots. |
| dependency | [array model and nonconstant strict numerator](Yin_C_F0623_v1.md#statement) | Hypotheses and the logarithmic cutoff. |
| dependency | [separation from the compatible signed transposes](Yin_C_F0561_v1.md#statement) | Precise signed separation for the active colors. |
| dependency | [the two-orientation estimate](Yin_C_F0631_v1.md#statement) | Two targets at the same choice of primary coefficients. |
| dependency | [Gaussian source version](Yin_C_F0631_v1.md#gaussian) | Allowed ranges, masks and available sites for the projected variables. |
| dependency | [proof with additional rows](Yin_C_F0631_v1.md#changes) | Uniform conditional exponential bound for the relaxed witnesses, including both additional rows. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Choice of sites and exposure of the entries touching the first interval. |
| dependency | [the column distance estimate](Yin_C_F0624_v1.md#pencil) | Square system, coordinate probes, bounds on projection norms and Gaussian column distances. |
| dependency | [two lifts in (12)](Yin_C_F0623_v1.md#active) | The row observation and its nonzero marked pairing. |
| dependency | [height disks](Yin_C_F0504_v1.md#heights) | Choice of radii, grid and height functions. |
| dependency | [local oscillation (4)](Yin_C_F0500_v1.md#oscillation) | Averaged deficit for polynomial expressions on small disks. |
| dependency | [coordinate visibility argument](Yin_C_F0625_v1.md#oblique) | Transfer of (13) to the coordinate columns with the masked Gaussian inputs. |
| dependency | [marked incidence bound](Yin_C_F0441_v1.md#statement) | Candidate representation, cut lower bounds, individual weights and incidence bounds. |
| dependency | [the derivative lemma](Yin_C_F0624_v1.md#derivative) | Two-corner comparison (4) at a prescribed response. |
| dependency | [the simultaneous grouping](Yin_C_F0624_v1.md#selection) | Choosing the smaller cube and base retained across members. |
| dependency | [ordinary exposure order](Yin_C_F0504_v1.md#application) | Order of revelation for the available graph. |
| dependency | [the dimension comparison](Yin_C_F0630_v1.md#dimensions) | Residues for the three dimensions under a single star change. |
| dependency | [positive probability primary cube](Yin_C_F0630_v1.md#grids) | A fixed primary site and exchanges retaining positive exterior mass. |
| dependency | [the weighted exchange count](Yin_C_F0630_v1.md#exchange) | Average failures via one actual marked position and one uniform replacement. |
| dependency | [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) | Positive return and a common pool of logarithmic size. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | First fixed number of singular values to be controlled. |
| dependency | [its proof](Yin_C_F0625_v1.md#last) | Only the output needs enlargement up to (23) before imposing the two kernel spaces. |
| dependency | [the reconstruction of the final coordinates](Yin_C_F0622_v1.md#reconstruct) | Uniform level-independent recovery of the specified middle coordinates. |
| dependency | [the source argument for (18)](Yin_C_F0623_v1.md#spread) | Gaussian columns supplied by extra colors on the omitted interval. |
| dependency | [the middle criterion (3)](Yin_C_F0621_v1.md#statement) | Pathwise criterion and permitted further projections. |
| dependency | [exponential bound on inverse minors](Yin_C_F0506_v1.md#inverse) | Uniform bounds on the vector of minors after clearing the common determinant. |
| dependency | [the fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Convergence in area extended to finite local powers. |
| dependency | [the centered kernel argument](Yin_C_F0510_v1.md#centering) | Continuity and boundedness of the centered kernel and equivalence with weak convergence. |
| support | [counting obstruction](Yin_C_F0630_v1.md#obstruction) | Scope of the event-probability limitation only. |
| review | [Independent review](../audits/reviews/Yin_R_F0637_v1.md#finding) | Independent review of convergence in probability for separated single-block numerators on all singular and exact array sizes. |
