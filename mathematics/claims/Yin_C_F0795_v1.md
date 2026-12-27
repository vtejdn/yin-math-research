---
author: Yin
---

# Response prescriptions with arbitrary directions at the first noise

<a id="statement"></a>
## Prescribing a response at an available center

In [the singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the physical row test](Yin_C_F0794_v1.md#statement) for arbitrary strict flags, (L-off), (D-trunc) and a prescribed regular level.
Keep the actual two orientations, \(D_1\subset D_0\), \(j,\mathfrak c,J_{\mathfrak c},H\), the common target leaf \(\lambda\), packet representation (1) with unit \(\kappa\), the numerical terminals \(\mathcal T_\lambda\) and [the maps (3)–(9)](Yin_C_F0794_v1.md#directions) of that test.
Use the [available sparse supports](Yin_C_F0793_v1.md#statement), unmasked borders, original solutions and all change tests there, including [supplementary eligibility (14)](Yin_C_F0794_v1.md#supplement) between \(D_1\) and \(D_1^c\).
All probabilities below concern the member at its original law.
The correction of the physical images on and off the regular square was developed for Yin on 2026-12-27.

Use the width and homogeneous rows of [the overlapping response prescription](Yin_C_F0776_v1.md#statement).
More explicitly, let \(d\) be the physical order, \(d_*=2d^2\), and \(X_i\) the \(d_*\)-by-\(b\) matrix of the vectorized pairs of identity responses at site \(i\), one column per axis.
Take a fixed bound \(c_0\) on the number of common homogeneous rows and axis deletions, with
\[
                            b\ge 3d_*+c_0+1.
\]
At a secondary center \(i\) with two assigned leaves \(l,u\) allow additional homogeneous conditions that are linear combinations of rows of \(X_l,X_u\).
For a target pair \(K_i^{\rm new}\) the requirement is
\[
           X_i y=[K_i^{\rm new}]_\kappa,\qquad
                  \|y\|\le e^{C h},\qquad h=(\log n)^3,              \tag{1}
\]
on the common kernel of the stipulated conditions.
Pairs on the right are vectorized in the same order as \(X_i\).
Each target is tested separately.

For any small prescribed absolute fractional loss of centers we give a subset of \(D_1\) and a conflict relation with boundedly many partners per site.
Use the finite lists in (5) of the physical row test.
Assume the **joint** list for this class contains at least one index with a nonzero diagonal block on an active copy at some \(r\in D_1\).
Other indices can have zero diagonal on every copy.
There are [targets on the retained centers](#targets) for these indices with the following properties.

* The \(K_i^{\rm new}\) are uniformly bounded, have constant plus component in \(i\) and on the active diagonal copies differ from \(K_i^\circ\) by \(o(1)\) uniformly.
  They may have nonvanishing off-diagonal corrections.
  The product \(K_i^{\rm new}N_{j,\lambda p}\) has a paired expression of polynomial cost from input \(p\) to input \(i\) for any \(p\in D_0\).
* The retained centers, conflicts and scalar data of the targets are specified without the remaining marked bits, using the indicated actual other letters, fixed base and preliminary data.
  The targets can use the selection of \(\lambda\) and its terminal, and do not depend on the primary center after removing \(\kappa\).
  The bounded-dimensional list of their minus entries may serve as a common profile in [the secondary angular comparison](Yin_C_F0789_v1.md#statement).
* With probability tending to one, without additional leaves (1) holds off an arbitrarily small prescribed fraction of sites on the retained set.
  With the additional leaves the **mean failure in the reverse distribution** of [the sparse two-leaf comparison](Yin_C_F0773_v2.md#primary) on the allowed pools and good centers is below any prescribed positive tolerance.
  Use nonconflicting triples, excluding center-leaf conflicts in advance.
  The additional cost for conflicts between leaves is \(O(1/b_n)\) at the sampling degree \(b_n\to\infty\).

The probability assertions are simultaneous over the indicated bounded primary supports and choices, the finite lists of target indices, and the common homogeneous rows.
Use the same fixed positive bounds on the good degree and symbol fractions in the reverse comparison.
One can choose the site and rank losses for the retained centers before the much smaller reverse tolerance, and before increasing the fixed number of axes and packet lengths.
Take the fixed exponent constant \(C\) after all the tolerances.
This statement asserts a prescription on the original samples in that distribution, with no bound conditional on a successful exchange.

<a id="argument"></a>
<a id="split"></a>
## Splitting the physical directions on the regular square

For the marked letter take the auxiliary values in the sparse comparison.
On the other letters take the actual values.
Use these base values on \(D_1\times D_1\).
For changes between \(D_1\) and the outside, take the base to agree with every value frozen by the supplementary eligibility test, using auxiliary values where changes are still allowed.
At all other fixed outside positions one can use their sampled values.
This defines a physical base operator \(\mathcal A^{\rm b}\) in both orientations without using any of the surviving marked bits.
The split on \(D_1\) uses the [physical identity (2)](Yin_C_F0788_v1.md#statement) on the original auxiliary square restricted to this smaller square.

Write \(V_v=W_v^\circ-C_v,\ Z'_v=\sigma_v(W_v^\circ)^{\mathsf T}-\sigma_v C_v\) there, and \(\Delta_v=Z'_v-H_v V_v H_v^{-1}\), \(H_v=\operatorname{diag}h_v\).
In the base operator subtract the drift \(N_0(i)\) and the first directions \(V_v(i,r)N'_{v,ir}\).
The remaining noise map has zero plus component and minus entries
\[
             \sum_v\left(\Delta_v(i,r)+
              (h_v(i)\bar h_v(r)-q'_{ir,v})V_v(i,r)\right)B_v
                            \qquad(i,r\in D_1).                      \tag{2}
\]
We can take \(D_0\) off the sublinear diagonal reassignment sites, so no additional diagonal terms occur here.
Use [the coefficient coordinates of the fit](Yin_C_F0756_v1.md#coordinates) with [the positive rank allowances](Yin_C_F0772_v1.md#allowance).

First separate the letters \(v\in J_{\mathfrak c}\) with \(t_v^{\rm fit}>n^{-2}\).
Their contribution to (2) on \(K_r\) can be used directly as a tested pure direction.
Indeed (7) of the row test applies with \(\omega_v K_r^-\), and \(1/\omega_v\le n^2\).
There is no required change of \(q'\) in these letters.
They were separate identity coordinates of the fit.
For the remaining letters use
\[
           \Delta_v(i,r)=
             \left(\sum_\nu P_{\nu v}Y_\nu(i,r)
                              +\mathcal L_v(i,r)\right)\bar h_v(r).
\]
Keep the low rank term as a pure minus map \(\mathcal L\) in (2).
It is a fixed sum of site matrices \(L_\nu\) times channel matrices with the sum of ranks of the site matrices bounded by \(C_2\zeta n+o(n)\), for a sufficiently small prescribed \(\zeta>0\).
Here and below the fixed factors multiplying rank losses use just the channel list sizes.
Call the rest of (2) after these separations \(\mathcal D'\), extending both maps by zero off the square.

The terms of \(\mathcal D'_{ir}\) with \(Y_\nu(i,r)\) are scalar multiples of the pure markers
\[
                    \Gamma_{\nu,ir}=
                        \left(0,\sum_v P_{\nu v}\bar h_v(r) B_v\right).
\]
No marker mixes an excluded identity coordinate with a retained coordinate.
The coefficient of \(V_v(i,r)\) is a multiple of \( (0,\omega_v B_v)\) of modulus at most \(C_3 n\) by [the fitted bound (4)](Yin_C_F0794_v1.md#directions), with zero term if \(\omega_v=0\).
In particular all these expansions have polynomial cost on the ordinary norm events.
The squared Hilbert–Schmidt norms of the site letters and the identity-coordinate differences are \(O(n)\) with probability tending to one by [the sparse sampling bounds](Yin_C_F0773_v2.md#sampling) at the original and auxiliary marginals.
For the other \(Y_\nu\)'s we have a fixed operator norm bound.
Use the actual difference of the two units in (2), of modulus at most two, to bound its squared sums against \(V_v\).
Thus the squared Hilbert–Schmidt norm of \(\mathcal D'\) is \(O(n)\).
In particular all its row blocks have bounded Hilbert–Schmidt norm off a prescribed small fraction of sites, with a bound depending on that fraction.

On the diagonal copies of \(\mathfrak c\) its operator norm on channel and site space tends to zero.
Every remaining identity coordinate is for a noise zero on that class.
The other rows of \(P\) tend to zero in norm and their \(Y_\nu\)'s are bounded in operator norm.
The last difference in (2) vanishes in every letter nonzero on the class.
On the other active classes it is \(K_r\) that has zero diagonal.
These observations concern diagonal blocks of products, with the given triangular flags.

For the actual member the change on \(D_1\times D_1\) from the auxiliary marked values uses \(N'_{j,ir}=N_{j,ir}\) and the additional minus coefficient \(\sigma_j\bar d-h_j(i)\bar h_j(r)d\) times \(B_j\).
It is bounded in that marker by [the two-endpoint test (1)](Yin_C_F0792_v1.md#statement).
On \(K_r\) this is again a tested direction by the protected occurrence of \(j\) in \(H\).
It enters neither \(\mathcal D'\) nor \(\mathcal L\).

<a id="targets"></a>
## The column operator and the initial restrictions

Write \(v_r=[K_r]_\kappa\) on \(D_1\) and use zero elsewhere.
Let \(\mathcal F_0\) have local blocks \(F'_{r,a_0a_0}\) on \(D_1\) for any fixed auxiliary index \(a_0\), zero elsewhere.
As in (5) of [the overlapping column construction](Yin_C_F0776_v1.md#columns) put
\[
         (v s)_r=v_r s_r,\qquad
          \mathcal B s=v s-\mathcal F_0\mathcal D' v s
                                    \quad(s\in\mathbb C^n).           \tag{3}
\]
We have \(\|\mathcal B\|\le C_4(1+\sqrt n)\), which suffices for corrections at the exponential precision below.
First impose
\[
        \mathcal L v s=0,\qquad
                     (\mathcal A^{\rm b}\mathcal B s)_{D_1^c}=0 .     \tag{4}
\]
Use the separated coefficient lists for **all** the restrictions before specializing \(\lambda,H,\kappa\).
Here is the dimension calculation.

Take as \(d_t(r)\) the entries of the \(F'_{r,ab}\) and those entries times \(q'_{ro,k}\), extended by zero off \(D_1\), with all required indices and orientations.
On the plus part one needs no unit factor.
Then \(v_r\) is a linear combination of these scalar functions with common vector coefficients.
Intersect the kernels of \(L_\nu\operatorname{diag}(d_t)\).
This imposes the first restriction at codimension \(O(\zeta n)+o(n)\).
For the second, apply \(\mathcal A^{\rm b}\) to (3) on each profile and each common unit coordinate of the vectorized channel space, then keep just the rows in \(D_1^c\).
These are at most \(C_5 |D_1^c|\) scalar equations in all.
There is just one site column of \(d_*\) entries at a time in this calculation.
The number of axes, support sizes and eventual number of common homogeneous rows are absent from this bound.
Call the resulting subspace \(\mathcal M\), requiring also \(s=0\) off \(D_1\).

At site \(i\) use the row space \(V_i^{\rm row}\) spanned by \(e_i^{\mathsf T}\) and the rows in \(r\) of each scalar entry of \(\mathcal D'_{ir}\) multiplied by every \(d_t(r)\).
It contains the rows of \(\mathcal B_i\) for every choice above, and has fixed dimension bound \(s_0\).
On its restriction to \(\mathcal M\) use [the contraction with the initial rank payment (6)](Yin_C_F0776_v1.md#loss).
This gives a common positive contraction \(R\) into \(\mathcal M\) and projections \(P_i\) onto the adjoint columns of \(V_i^{\rm row}R\) satisfying
\[
      \operatorname{Tr}(I-R^2)\le\operatorname{codim}\mathcal M
                                        +2s_0 n/L,\qquad
                          \sum_i P_i\preceq L I .                    \tag{5}
\]
Take \(L\) sufficiently large and the initial rank and domain losses sufficiently small.
Keep the centers \(i\in D_1\) with \((R^2)_{ii}\ge1/2\) and the row bound on \(\mathcal D'\) above.
The loss can be made below the stated fraction.
Forbid distinct partners with \(\|P_iP_l\|>1/8\), of which there are at most \(64s_0 L\) for each site by [the small support comparison](Yin_C_F0765_v1.md#supports).

Set
\[
 \begin{split}
        [K_i^{\rm new}]_\kappa
                       &=\mathcal B_i R^2 e_i/(R^2)_{ii},\\
        K_i^{\rm new}
                       &=K_i-F'_{i,a_0a_0}
                             \sum_{r\in D_1}\frac{(R^2)_{ri}}{(R^2)_{ii}}
                                                    \mathcal D'_{ir} K_r .
 \end{split}                                                         \tag{6}
\]
The minus scaling factors out since all the second terms are pure minus.
Cauchy–Schwarz, the row bound and the contraction bound give bounded norm.
The plus component is constant on the retained sites.
On the active diagonal copies the sum tends to zero in norm by the operator bound on the selected class and the vanishing of the other diagonal blocks of \(K_r\).
All scalar data for (5) were specified on the base.
This gives the required independence from the primary center and the surviving bits.
The assignments (3) and (6) are linear in \(H\) with the same \(R\).
For instance if the initial words contain three displayed ordinary occurrences of \(N_j\), keep the list enlarged by
\[
                   (0,\omega_j H^-),\qquad(\omega_j H^+,0).
\]
Use the pure generator at one displayed occurrence for the former, then subtract it from \(\omega_j H\) for the latter.
Use occurrences to the right of a retained initial left factor \(e\), so the left support is preserved, and keep the two remaining ordinary occurrences.
Both actions have zero diagonal outside the selected class by their numerical values.
They satisfy the same row test.
The resulting extra targets are respectively the pure minus and pure plus parts of \(\omega_j K_i^{\rm new}\), including any case in which they have zero active diagonal.

<a id="paths"></a>
### The endpoint for products of the target

In \(K_i\) the part with the original \(F^\circ_{i,ab}N_{k,io}H\) is followed by \(\mathcal T_\lambda\).
After adjoining \(N_{j,\lambda p}\) on the right, [the sparse terminal conversion](Yin_C_F0793_v1.md#paths) gives the required paired path.
The other terms of \(K_i\) have a first pure crossing in the resolvent calculation of [the local inverse comparison](Yin_C_F0794_v1.md#local).
The same is true of the correction in (6), by the marker decomposition above.
For example in \(F'_{i,a_0a_0}\mathcal D'_{ir}\) use the ordinary paired \(F^\circ\) and its resolvent correction up to the first marker.
Every later individual factor can be used at the current site after the marker.
Where a crossing is needed into \(r\) or from \(o\), use the ordinary crossing with its second unit compensated, expanding any pure linear combination of noises separately.
Finally in \(\mathcal T_\lambda N_{j,\lambda p}\) each pure term uses its own terminal endpoint followed by a crossing from \(p\) with the required unit adjustment.
All expansions have fixed lengths and polynomial cost.
The site sums cost at most an additional fixed power of \(n\) and can be reduced to bounded count by maximum volume in the fixed channel dimension, with the same polynomial cost.
This proves the path assertion only after adjoining the specified noise.
Uniform boundedness of the **matrix value** of (6) used the row bounds before these conversions.

<a id="images"></a>
## Images of the allowed corrections in the actual equations

We construct bounded lists of derivative directions in each receiver row on each axis.
These lists will be used in the old variables of the interpolation.
For now permit all the indicated site indices.
Use the same factor \(\kappa\) on the minus component throughout.

For \(i\in D_1\) take the three families (6) of [the first direction test](Yin_C_F0794_v1.md#directions).
They include the action of the first ordinary directions on \(K_r\).
They also give the local drift on \(K_i\), since
\[
           N_0(i)F'_{i,ab}=\delta_{ab} I-
                    \sum_{v,t}(U_v(i))_{at}N'_{v,ii}F'_{i,tb}.      \tag{7}
\]
The identity term preceding \(N'_{k,io}H\mathcal T_\lambda\) uses the last of those three families.
In particular the diagonal value of a completed unit is kept in (7).
At all receivers include the pure directions (7) of that test as needed below.
This includes the separated large coordinates of (2) acting on \(K_r\) and the marked changes on the regular square.
For \(s\in\mathcal M\), on that square the contributions of the physical operator applied to \(v s\) are now tested except for \(\mathcal D' v s\), since \(\mathcal L v s=0\).

Apply the drift to the negative term of (3).
By (7) it gives at \(i\in D_1\)
\[
       -(\mathcal D' v s)_i+
          \sum_{v,t}(U_v(i))_{a_0t}
                         N'_{v,ii}F'_{i,t a_0}(\mathcal D' v s)_i .   \tag{8}
\]
The first term cancels the preceding discrepancy.
The remaining terms are tested pure directions.
In detail, for each first marker in \(\mathcal D'_{ir}\) insert \(F'_{i,t a_0}\) on its left and \(F'_{r,ab}N'_{k,ro}H\) on its right.
Use the resolvent conversion on the left before the marker and the individual conversions on the right, as in the path calculation.
This gives a pure paired prefix from input \(o\) to input \(i\) before the numerical terminal.
Use the pure direction test with \(B_v\), multiplying by the unit \(q'_{ii,v}\).
The other noise terms of the physical operator on \(-\mathcal F_0\mathcal D' v s\) use the same test from any source \(r'\in D_1\), now with the actual signed transpose entries \(Z'_v(i,r')\) after extracting the drift.
The first unit is immaterial on that pure input.
No further application of the rank decomposition is required.

At \(i\notin D_1\) the entire base image of (3) vanishes by (4).
Only the surviving changes from inputs \(r\in D_1\) can contribute.
On \(K_r^\circ\) each such direction is tested by (9) of the row test, using (14) there with the ratio in row \(i\).
On \(K_r-K_r^\circ\) and on the negative term in (3) use the pure directions just described, at the appropriate source.
The first scalar coefficients are the actual complex increments in the two orientations.
In particular no fitted bound for the unit at the outside receiver has been used.
For these receivers include also the whole auxiliary list (8) of the row test with the completed phases \(\widetilde q_{ir,v}\).
This last list can be used even at a row with no eligible changes.

All these image formulas concern the original equations for independent changes of each response axis by \(\mathcal B s\).
They hold with scalar coefficients at most \(n^{C_6}\|s\|\) in the indicated directions.
Indeed the row expansions before the site sums have polynomial cost, the first differences with weight \(\omega_v\) used their specified bounds, and all letter entries used in the sums have polynomial magnitude on the original norm events.
The outside base image vanishes exactly, so no large original exceptional diagonal entry is needed in these bounds.
Any reassigned diagonal rows and the \(o(n)\) failed internal counts in the first direction test can be discarded in the interpolation.
There is no fixed fractional deletion of outside receivers.

<a id="lists"></a>
## Uniformity of the direction lists in the interpolation

For each retained receiver the list is nonempty in the sense of containing a nonzero direction on each axis.
Use the whole finite list for the specified class, primary support and center in testing the directions, even when (1) is sought for a single target with zero active diagonal.
All these tests follow from the same observation on \(X_i\) and the same packet representation, which included all the terminal labels.
For at least one index at some \(r\in D_1\) the prescribed \(K_r\) is nonzero on an active diagonal copy, as is \(K_r^\circ\) on that copy.
The noises on it have joint kernel zero.
Thus for some \(v\) the first family of (6), or (8) at an outside receiver, is nonzero, since the units in those formulas have modulus one.
This argument uses the auxiliary family at the outside receiver independently of its allowed changes.

To reduce the lists to bounded size use the following prescription at the fixed regular level.
Take the rows of separated scalar coefficients, before multiplying by \(H,\mathcal T_\lambda,\kappa\) and any other common channel factors.
For the first families these are entries of local inverse blocks and the indicated numerical units, including their required products.
For an outside receiver use in (9) of the row test **all** \(r\in D_1,q\in\mathbb T\) passing the numerical (14), regardless of whether a candidate was selected.
Use an empty list for the latter test if this set is empty.
For the pure lists separate the marker first, leaving the entries of \(Y_\nu\), the actual entries of the letters and the coordinates of \(s\) in the coefficients of the image expansions, outside the list.
For example, one can take
\[
      \left(0,\ B_v(F'_{r',t a_0})^-
                     \Gamma_{\nu,r'r}^- K_r^-\right)
\]
for the corresponding term with \(r',r\in D_1\), along with the same formula using \(\omega_w B_w\) for the other first markers.
The matrices in these directions use deterministic scalar lists of the indices and common factors.
The compensated coefficients and any sum over sites in (8) are inserted only at the witness.
In particular the entries of \(\mathcal D'\) and \(R\) are not required as new scalar parameters.

On each of these finitely many families choose an independent basis of maximum volume, or within a factor two of maximum, in the scalar row space.
Every row has coefficients of modulus at most two on it.
The closures and boundedness needed here also follow directly for the unit choices from the closed inequalities (14).
A zero space needs no basis.
This construction preserves all the bounds on the physical image coefficients up to fixed factors.
It yields a bounded number of directions on each axis at each receiver.
Their dependence on the common channel entries, including the bounded number of entries of \(H,\mathcal T_\lambda\) and \(\kappa\), is polynomial of bounded degree with deterministic coefficients.
Numerical site factors chosen at the level are coefficients in this count.
The construction has used no choices of fresh incident indices from the realized graph.

<a id="count"></a>
## Independent equations at failed assignments

We verify the hypotheses for the [correction and table count with overlapping supports](Yin_C_F0776_v1.md#dual), including the points where the present rows or their sizes differ.
At a retained receiver let a functional have maximum absolute evaluation \(M_0>0\) on the bounded lists, over all axes on that row.
In (2) of the physical row test take \(\theta=M_0 e^{-C_7 h}\) for a sufficiently large fixed \(C_7\).
By contraposition a fixed positive fraction of the fresh columns then have an increment with evaluation larger than \(M_0 e^{-C_7 h}/(2n)\).
A functional with \(M_0=0\) needs no such bound.
This applies to the actual paired internal increments on the full response stacks.
The internal experiment uses the [two-candidate kernel](Yin_C_F0772_v1.md#kernel), with its Bernoulli selectors and independent records before testing the equations.

Thus [the common sample and span argument](Yin_C_F0631_v1.md#pilot) works row by row with these lists in place of its tested space.
In detail, after the sufficiently small prescribed deletions at a qualifying row, every functional vanishing on its remaining fresh vectors vanishes on the whole indicated list.
Consequently the list lies in the stabilized span at that row.
When using the fresh subsample choose its positive fraction after the rank margins below, then require a correspondingly smaller positive count of qualifying columns in it.
The sampling and finite-dimensional functional test of [the fresh rectangle](Yin_C_F0631_v1.md#fresh) give these lower counts simultaneously on the retained rows.
One can exclude a sufficiently small fixed fraction of prescribed assigned sites, the bounded support and the sublinear initial omissions first.
The common sample, stabilization and projected graph comparisons of [the adaptive table estimate](Yin_C_F0631_v1.md#tables) now apply with the tested lists just constructed.
In particular the allowed small changes in the old variables are those preserving the graph annihilators with row changes in these derivative directions at the required precision.

Here is the rank gain.
As in [the dual test](Yin_C_F0696_v1.md#correction), failure of (1) at \(i\) gives rows with
\[
       \rho_i[K_i^{\rm new}]_\kappa=1,\qquad
       \|\rho_i X_i+\alpha_i X_l+\beta_i X_u-t_i C_{\rm hom}\|
                                                       <e^{-C h}.    \tag{10}
\]
The common and deleted rows are \(C_{\rm hom}\) of height at most \(c_0\).
Indeed separate the target from the image of the allowed ball, normalize to value one and subtract the component along the homogeneous rows.
The two leaf terms can use arbitrary rows of the two assigned matrices.
In the test with no leaves omit these terms.

Suppose a fixed positive fraction of disjoint nonconflicting failures have been obtained, passing to one common deletion pattern and retaining a sufficiently small positive fraction.
On these \(M\) triples use
\[
                 f_i=(\rho_i\mathcal B_i+\alpha_i\mathcal B_l+
                                             \beta_i\mathcal B_u)R .
\]
By (6) the first term has norm at least \(1/2\) by evaluating on \(R e_i\).
The conflict bound gives \(\|f_i\|\ge1/3\).
Normalize the second relation of (10) by this norm, keeping a bound \(3e^{-Ch}\) and needing no separate bound on the row parameters.
The [disjoint triple estimate](Yin_C_F0765_v1.md#supports) with (5) gives at least \(M/(4L)\) singular values of the matrix of normalized rows at least \(1/\sqrt2\).
Require \(\mathcal B R w\) to vanish on the fresh sites, and if needed on further sublinear omissions.
This costs only \(d_*\) equations per such site in \(w\).
The restrictions in (4) have **already** been imposed on the range of \(R\).
Choosing the fresh fraction sufficiently small leaves at least \(M/(8L)\) indicated singular values.
By the maximum-volume conclusion there, for \(m'\) a sufficiently small fixed positive multiple of \(n\), we have \(m'\) normalized rows on the restricted variables with a right inverse costing at most \(2n\).

Use that inverse separately on each axis to correct the selected scalar residuals exactly with changes \(\mathcal B R w\).
The cost in \(\|w\|\) is at most \(6 n^{3/2} e^{-C h}\) per axis.
Both \(\|\mathcal B\|\) and the image coefficients from (7)–(8) and the outside calculation are polynomially bounded.
Increase \(C\) after the derivative tolerances so these corrections meet the precision of the table.
The complementary equations on all retained rows are unchanged because the images lie in the stated stabilized spans, and the fresh variables are held fixed.
The same right inverse gives rank \(m'b\) for the corrected equations on the kernel of all those complementary equations, with the rows in (10) held fixed.
This use of the derivative lists concerns the true physical operator in the old variables.
Neither \(\mathcal A^{\rm b}\) nor a restricted rank approximation replaces that operator in the interpolation.

We can now apply [the bilinear count](Yin_C_F0776_v1.md#bilinear).
The original complementary equations and rank losses are the ones in [the graph rank computation](Yin_C_F0631_v1.md#rank), using the sublinear physical nullity and the actual unmasked border translations.
Choose independent equations attaining its required lower rank.
At the exact point the Jacobian rank of these and the selected scalar equations increases by \(m'b\).
Keep the \(C_{\rm hom}\) entries as a fixed number of common variables.
The new main variables are only the \(3d_*+c_0\) row entries per selected triple, or fewer in the absence of leaves.
The new equations are bilinear.
The bounded number of common channel parameters of the derivative lists uses the fixed group in the table count.
After clearing the graph denominators the added polynomials obey the degree bounds there.
In particular no variable for \(\mathcal B,R,\mathcal M\) or any right inverse is used.
Their role at the witness was to give the existence and rank of the corrections.
The [differential estimate (48)](Yin_C_F0765_v1.md#jacobian) therefore saves at least
\[
                          (b-3d_*-c_0)m'\ge m'
\]
in the coefficient of the logarithm of the interpolation degree.
The [weighted lower bound on the evaluation rank](Yin_C_F0696_v1.md#interpolation) applies since the projected changes just verified have the required precision on this same list and on the same good rows.
Taking the degree large for the fixed positive saving and then the fresh fraction small gives the relaxed interpolation bound at any prescribed fixed exponential rate, as in the bilinear count.

<a id="weights"></a>
## Reverse weights and the order of the choices

Use [the reverse averaging argument](Yin_C_F0776_v1.md#weights) with its original-law order of testing.
For clarity we detail why its hypotheses hold with the present eligibility rules.

* Impose the preparations, physical direction tests, physical nullity and original and auxiliary norm estimates on their respective marginal samples.
  The event of any loss here need only have probability tending to zero.
  The response inverse supplies a numerical witness for the implications on that member.
* For good secondary centers each ordered reverse choice has weight at most \(C_8/b_n^2\) times the two original selection indicators.
  Excluding conflicts of the center with the leaves and imposing the additional eligibility rules preserves this upper bound with the stipulated good degree and symbol fractions.
  The conflict of the two leaves costs \(O(1/b_n)\) by the same count.
  By the maximum degree \(4b_n\), the sum over centers of the probabilities for a fixed leaf is bounded.
  Thus if the mean failure exceeds a fixed tolerance, the collision estimate of the sparse comparison gives a positive probability of a positive fraction of failed nonconflicting disjoint triples by drawing independently at the centers.
* At prescribed assignments hold the \(2M\) indicated records fixed and keep their sites outside the fresh sample.
  A bounded number of prescribed primary records can likewise be held fixed.
  All other upper laws remain the original independent ones before testing the relaxed event, including at the exceptional inputs.
  The internal draw there has its prescribed law.
  The fixed records may appear in the old equations.
  In the conditional upper bound we retain only the table conditions, complementary equations and exact scalar equations of the required ranks.
  We have verified that their direction lists use numerical coefficients, including the filled units, and a bounded number of free channel parameters.
  We do not condition the fresh experiment on availability, the eligibility of unused edges, the auxiliary matrices, the packet representation, the norm bounds or the outcome of an omission test.
  The [sublinear physical nullity](Yin_C_F0626_v1.md#variables) is used as a rank condition at the witness.
* Multiply the conditional bound by the probabilities of the \(2M\) initial selections on their distinct pairs.
  Summing their weights over at most \(n^{2M}\) assignments costs at most
  \[
               n^{2M}(C_8/b_n^2)^M (b_n/n)^{2M}=C_8^M .
  \]
  The subsets, pool choices, finitely many direction types and bounded primary choices add at most a fixed exponential cost.
  The interpolation bound absorbs all of these.
  Without extra leaves use the same test on the subset of failed centers without the weights.

This proves both failure estimates.
First choose the target loss of centers, then \(L\) and the site and rank allowances for (5).
These use the bounded dimensions of the scalar lists, independently of the later width and packet lengths.
Take the fixed axis width and sparse support bound, and the corresponding conflict threshold for the force comparison.
After the desired reverse tolerance is specified, take the missed fraction in the row test and the smaller fractions for disjoint assignments, rank losses of the interpolation and fresh sampling.
The order of (4) before this last step is what permits that reverse tolerance to be arbitrarily small at the given loss of centers.

## Current assessment

[Selected decision](#decision-physical-responses-reviewed)

## Assessment history

### Decision physical-responses-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:11 |
| status | open |
| reason | The proposed correction accounts for the auxiliary exterior image before the reverse tolerance and retains the tested directions for the actual changes. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed values](#statement) | Physical identity responses with arbitrary phases, a joint list of targets, support and reverse distributions and the order of losses. |
| argument | [Physical split](#argument) | Pure terms on the regular square and the diagonal norms on the specified class. |
| argument | [Initial restrictions](#targets) | Common solution space before the reverse tolerance, row contractions, targets and companions. |
| argument | [Products](#paths) | Conversion with the right noise at the indicated endpoint. |
| argument | [Physical images](#images) | Cancellation of the discrepancy and actual changes on the outside rows. |
| argument | [Derivative directions](#lists) | Nonempty joint lists and a bounded description before the interpolation. |
| argument | [Rank gain](#count) | Old equations, dual corrections on disjoint triples and the count with arbitrary exponential rate. |
| argument | [Weighting](#weights) | Conditional bound at prescribed records and original-law averaging over allowed assignments. |
| support | [the singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations on general Wigner arrays. |
| dependency | [the physical row test](Yin_C_F0794_v1.md#statement) | Full physical responses, protected prefixes and primary packet representation. |
| dependency | [the first direction test](Yin_C_F0794_v1.md#directions) | First directions in both orientations, interior and exterior units and pure directions on arbitrary receivers. |
| dependency | [available sparse supports](Yin_C_F0793_v1.md#statement) | Nonconflicting supports with the same numerical terminals. |
| dependency | [supplementary eligibility (14)](Yin_C_F0794_v1.md#supplement) | Actual exterior changes subject to the deterministic test and frozen base convention. |
| dependency | [the overlapping response prescription](Yin_C_F0776_v1.md#statement) | Width, deletion and homogeneous conditions and two-leaf prescription format. |
| dependency | [the secondary angular comparison](Yin_C_F0789_v1.md#statement) | Common rows available for secondary angular representation. |
| dependency | [the sparse two-leaf comparison](Yin_C_F0773_v2.md#primary) | Reverse assignments at good degree and symbol counts and their collision estimates. |
| dependency | [physical identity (2)](Yin_C_F0788_v1.md#statement) | Original coupled noises, site phases and residual before restriction. |
| dependency | [the coefficient coordinates of the fit](Yin_C_F0756_v1.md#coordinates) | Identity coordinates and common low-rank and bounded terms of the other groups. |
| dependency | [the positive rank allowances](Yin_C_F0772_v1.md#allowance) | Fixed output losses with vanishing small coordinate matrix. |
| dependency | [the sparse sampling bounds](Yin_C_F0773_v2.md#sampling) | Norm and degree bounds at original and auxiliary marginals. |
| dependency | [the two-endpoint test (1)](Yin_C_F0792_v1.md#statement) | Difference from the prescribed site ratio on every allowed change within the regular square. |
| dependency | [the overlapping column construction](Yin_C_F0776_v1.md#columns) | Form of the correction column and sitewise scaling. |
| dependency | [the contraction with the initial rank payment (6)](Yin_C_F0776_v1.md#loss) | Projection onto initial restrictions before choosing the common contraction. |
| dependency | [disjoint triple estimate](Yin_C_F0765_v1.md#supports) | Conflict bound, disjoint rows and selection of a minor. |
| dependency | [the sparse terminal conversion](Yin_C_F0793_v1.md#paths) | Conversion on multiplication by a final ordinary noise. |
| dependency | [the local inverse comparison](Yin_C_F0794_v1.md#local) | Resolvent decomposition of the altered local inverse. |
| dependency | [correction and table count with overlapping supports](Yin_C_F0776_v1.md#dual) | Existence of exact equations at the independent corrections, with the modified coefficient bound checked here. |
| dependency | [two-candidate kernel](Yin_C_F0772_v1.md#kernel) | Marginal internal draws, independent records and lower magnitude cutoff. |
| dependency | [the common sample and span argument](Yin_C_F0631_v1.md#pilot) | Common bounded sample and stabilized row spans. |
| dependency | [the fresh rectangle](Yin_C_F0631_v1.md#fresh) | Sampling the tested columns for the two orientations and the qualifying counts. |
| dependency | [the adaptive table estimate](Yin_C_F0631_v1.md#tables) | Row directions, graph coefficients and permitted degrees. |
| dependency | [the dual test](Yin_C_F0696_v1.md#correction) | Separation on the common kernel and dual homogeneous residual. |
| dependency | [the bilinear count](Yin_C_F0776_v1.md#bilinear) | Counting the corrected scalar equations after clearing. |
| dependency | [the graph rank computation](Yin_C_F0631_v1.md#rank) | Rank on old inputs for the exact complementary equations. |
| dependency | [differential estimate (48)](Yin_C_F0765_v1.md#jacobian) | Jacobian saving in the coefficient of the logarithm of the degree. |
| dependency | [weighted lower bound on the evaluation rank](Yin_C_F0696_v1.md#interpolation) | Lower count for the evaluation table at small permitted changes. |
| dependency | [the reverse averaging argument](Yin_C_F0776_v1.md#weights) | Relaxed event before any conditioning on the tested member and its good choices. |
| dependency | [sublinear physical nullity](Yin_C_F0626_v1.md#variables) | Physical nullity used at the witness, with the bordered translations. |

### Decision physical-responses-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:19 |
| status | proved |
| reason | The independent review verifies the initial restrictions, bounded targets with vanishing active diagonal errors, the true images on all receiver types, the interpolation count and original-law reverse weighting. The average over good centers is normalized by n and the path assertion requires the stated right crossing. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed values](#statement) | Physical identity responses with arbitrary phases, a joint list of targets, support and reverse distributions and the order of losses. |
| argument | [Physical split](#argument) | Pure terms on the regular square and the diagonal norms on the specified class. |
| argument | [Initial restrictions](#targets) | Common solution space before the reverse tolerance, row contractions, targets and companions. |
| argument | [Products](#paths) | Conversion with the right noise at the indicated endpoint. |
| argument | [Physical images](#images) | Cancellation of the discrepancy and actual changes on the outside rows. |
| argument | [Derivative directions](#lists) | Nonempty joint lists and a bounded description before the interpolation. |
| argument | [Rank gain](#count) | Old equations, dual corrections on disjoint triples and the count with arbitrary exponential rate. |
| argument | [Weighting](#weights) | Conditional bound at prescribed records and original-law averaging over allowed assignments. |
| support | [the singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations on general Wigner arrays. |
| dependency | [the physical row test](Yin_C_F0794_v1.md#statement) | Full physical responses, protected prefixes and primary packet representation. |
| dependency | [the first direction test](Yin_C_F0794_v1.md#directions) | First directions in both orientations, interior and exterior units and pure directions on arbitrary receivers. |
| dependency | [available sparse supports](Yin_C_F0793_v1.md#statement) | Nonconflicting supports with the same numerical terminals. |
| dependency | [supplementary eligibility (14)](Yin_C_F0794_v1.md#supplement) | Actual exterior changes subject to the deterministic test and frozen base convention. |
| dependency | [the overlapping response prescription](Yin_C_F0776_v1.md#statement) | Width, deletion and homogeneous conditions and two-leaf prescription format. |
| dependency | [the secondary angular comparison](Yin_C_F0789_v1.md#statement) | Common rows available for secondary angular representation. |
| dependency | [the sparse two-leaf comparison](Yin_C_F0773_v2.md#primary) | Reverse assignments at good degree and symbol counts and their collision estimates. |
| dependency | [physical identity (2)](Yin_C_F0788_v1.md#statement) | Original coupled noises, site phases and residual before restriction. |
| dependency | [the coefficient coordinates of the fit](Yin_C_F0756_v1.md#coordinates) | Identity coordinates and common low-rank and bounded terms of the other groups. |
| dependency | [the positive rank allowances](Yin_C_F0772_v1.md#allowance) | Fixed output losses with vanishing small coordinate matrix. |
| dependency | [the sparse sampling bounds](Yin_C_F0773_v2.md#sampling) | Norm and degree bounds at original and auxiliary marginals. |
| dependency | [the two-endpoint test (1)](Yin_C_F0792_v1.md#statement) | Difference from the prescribed site ratio on every allowed change within the regular square. |
| dependency | [the overlapping column construction](Yin_C_F0776_v1.md#columns) | Form of the correction column and sitewise scaling. |
| dependency | [the contraction with the initial rank payment (6)](Yin_C_F0776_v1.md#loss) | Projection onto initial restrictions before choosing the common contraction. |
| dependency | [disjoint triple estimate](Yin_C_F0765_v1.md#supports) | Conflict bound, disjoint rows and selection of a minor. |
| dependency | [the sparse terminal conversion](Yin_C_F0793_v1.md#paths) | Conversion on multiplication by a final ordinary noise. |
| dependency | [the local inverse comparison](Yin_C_F0794_v1.md#local) | Resolvent decomposition of the altered local inverse. |
| dependency | [correction and table count with overlapping supports](Yin_C_F0776_v1.md#dual) | Existence of exact equations at the independent corrections, with the modified coefficient bound checked here. |
| dependency | [two-candidate kernel](Yin_C_F0772_v1.md#kernel) | Marginal internal draws, independent records and lower magnitude cutoff. |
| dependency | [the common sample and span argument](Yin_C_F0631_v1.md#pilot) | Common bounded sample and stabilized row spans. |
| dependency | [the fresh rectangle](Yin_C_F0631_v1.md#fresh) | Sampling the tested columns for the two orientations and the qualifying counts. |
| dependency | [the adaptive table estimate](Yin_C_F0631_v1.md#tables) | Row directions, graph coefficients and permitted degrees. |
| dependency | [the dual test](Yin_C_F0696_v1.md#correction) | Separation on the common kernel and dual homogeneous residual. |
| dependency | [the bilinear count](Yin_C_F0776_v1.md#bilinear) | Counting the corrected scalar equations after clearing. |
| dependency | [the graph rank computation](Yin_C_F0631_v1.md#rank) | Rank on old inputs for the exact complementary equations. |
| dependency | [differential estimate (48)](Yin_C_F0765_v1.md#jacobian) | Jacobian saving in the coefficient of the logarithm of the degree. |
| dependency | [weighted lower bound on the evaluation rank](Yin_C_F0696_v1.md#interpolation) | Lower count for the evaluation table at small permitted changes. |
| dependency | [the reverse averaging argument](Yin_C_F0776_v1.md#weights) | Relaxed event before any conditioning on the tested member and its good choices. |
| dependency | [sublinear physical nullity](Yin_C_F0626_v1.md#variables) | Physical nullity used at the witness, with the bordered translations. |
| review | [Independent review](../audits/reviews/Yin_R_F0799_v1.md#finding) | Independent review of physical response targets, overlapping restrictions and reverse weights for arbitrary directions. |
