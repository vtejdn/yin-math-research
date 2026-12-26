---
author: Yin
---

# Relative derivatives for signed arrays and repeated strict types

<a id="statement"></a>
## A joint limit for signed off-diagonal entries

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider
\[
           M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
                        \qquad R=D_{\rm out}-C Q^\dagger B .
\]
Use the [joint flag, independent Hermitian arrays and free hypotheses](Yin_C_F0628_v1.md#statement).
Thus \(Q(s)\) is injective at the free standard semicirculars, (L-off) and (D-trunc) hold, and we allow arbitrary couplings over sizes.
The strict factors of \(M_z\) may have arbitrary fixed multiplicities.
Use the finite extension of the level field for the flag.
After deterministic simultaneous diagonal unitary conjugation on the sites assume
\[
                (W_j^\circ)^{\mathsf T}=\sigma_j W_j^\circ
\]
almost surely on all active letters, with signs \(\sigma_j=\pm1\), where the circle removes the diagonal.
Take \(\sigma_0=1\) for the drift.
Assume that almost surely at most \(o(n)\) sites have a nonzero diagonal entry for any negative-sign active letter.
One may use a deterministic subsequence for these hypotheses.

Assume first that every strict diagonal factor of \(M_z\) and \(Q^*\) carries a nonzero noise coefficient.
Then almost surely
\[
                  \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}.    \tag{1}
\]
Use algebraic multiplicities, eigenvalue weights \(1/(mn)\) for output order \(m\), normalized free channel trace and affiliated inverse.
In particular the mean measures converge weakly.
Centered potentials converge almost surely in every finite local power and in all positive finite moments of the disk norm errors, centering each potential by its unit disk mean.
No equality between the kernel and cokernel spaces or their supports is required.
There is no exclusion of any signed transpose equivalence between the strict factors, or assumption that the entire pencil has such an equivalence.
We give a [weaker action hypothesis](#actions), including a version with marks outside the denominator.
One can use the [three groups alone](#unprojected) for that test.

The proof establishes relative first derivative estimates for [polynomials with the same argument in a row and a column](Yin_C_F0654_v1.md#statement).
The derivative in the available direction is a sum when the signed transpose partner occurs.
The two terms have to be kept together through the estimate.

<a id="argument"></a>
<a id="physical"></a>
## The physical system and its common projection

Use the [three groups in upper triangular order](Yin_C_F0628_v1.md#actions), with \(Q^*,M_z,Q^*\) on the diagonal, and write \(H\) for that unbordered pencil.
For \(q\) the denominator order and \(p'=\sum_a m_a p_a\), where \(a\) ranges over the nonconstant types and \(p_a\) is the order of one copy, use the additional summand \(N_0'\) consisting of \(p'q\) copies of
\[
                          Q\oplus Q^*\oplus\bar Q\oplus Q^{\mathsf T}
\]
with evaluated adjoints, conjugates and transposes.
The physical pencil is \(H\oplus N_0'\oplus N_0'\), of fixed order \(d\).
When there are no nonconstant types the empty joint comparison gives (1) without further work.

Use [the signed square construction](Yin_C_F0645_v1.md#square) on the active positions, with the [slots for several types](Yin_C_F0649_v1.md#slots).
More precisely use the signed ordinary sites \(O\), reserved sites \(A_{\rm res}\) and \(O_1=O\setminus A_{\rm res}\) of the signed square.
Put \(k=\dim\ker Q\) and on \(O_1\) let \(V_0\) be the sum of all the individual physical channel images of \(\ker Q,\ker Q^*\) and their conjugates after restriction, of dimension \(v_0\).
Use the oblique projection \(\mathcal R\) onto \(V_0^\perp\) along the first \(v_0\) columns of an independent circular Gaussian list of variance \(1/n\), repeated in all \(p'\) positions.
Draw all full lists before restriction.
In (37) of the slot equations take \(Q_1=N_0'\) and use as extractor \(\mathcal E\) the sum of the four corresponding individual channels for each index pair.
Take \(P_Y=\mathcal R,\ P_X=\overline{\mathcal R}\), with \(d_X=d_Y=p'v_0,\ d_1=4p'q k\).
Use the signed square convention for the other full Gaussian lists with the indicated prefixes.
The image spaces of the two kernels of \(Q_1\) are both \(V_0^{p'}\) after extraction and restriction.
Thus the elimination and transversality proof there applies verbatim, including use of one list and its conjugate, with polynomial projection norms eventually almost surely.
All new counts \(k,v_0\) are \(o(m_n)\) for the small-set threshold \(m_n\) in the ordinary construction.
Here and below the Gaussian lists for opposite orientations are identified only as explicitly indicated.
Under the first hypothesis all strict factors of this physical pencil carry noise, since adjoints, conjugation, transposition and changes of signs preserve this property.

Write \(A_j\) for the unbordered physical coefficients, with the adjoint, barred and transposed blocks represented using the signs where needed.
This representation holds on the whole ordinary square and crossing rectangles.
The actual coefficients at the omitted negative-sign diagonal exceptions are retained on the full square.
The difference from using the signs there has rank \(o(n)\).
Use
\[
                        N_j=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T})
\]
with the coordinate conventions of [the simultaneous channel construction](Yin_C_F0653_v1.md#signed), including the triangular changes preserving the two orientations and the separate summands.
In the following equations use the changed coordinates in the physical part of the square and correspondingly transform the extra maps.
For the three original groups choose the changes before inserting the active slots as in the multi-type construction.
Let \(L\) be the full square, \(Z'=L^{-1}\), \(\Delta=\det L\).
At regular levels it is invertible except on a finite set over each size and member under consideration.
In fact the square splits in the elimination order into the two auxiliary systems and the bordered three groups, whose determinant before the changes is a nonzero constant times the characteristic determinant.
Every entry of \(\Delta Z'\) and \(\Delta\) has polynomial expression degree \(O(n)\) in fixed field generators after clearing fixed poles by column expansion.

Denote the original bordered three-group inverse in its changed coordinates by \(G\).
Write \(I\) for zero extension from \(O_1\), \(J\) for the real coordinate inclusion of the nonconstant positions in the changed middle group, and \(J_f,J_g^{\mathsf T}\) for the raw column and row slots of (37) and its extraction in those coordinates.
The initial matrix on the sum of the physical copies on \(O_1\) is
\[
             X=J_g^{\mathsf T} Z' J_f
                =\mathcal R^{\mathsf T} I^* J^* G J I \mathcal R .    \tag{2}
\]
For \(f,g\) in those copies let \(X_f,Y_g\) be the physical components of \(Z'J_f f,(Z')^{\mathsf T}J_g g\).
The active coordinates in the three-group part, restricted by \(\mathcal R^{\mathsf T} I^*\), give \(X f,X^{\mathsf T}g\) respectively.
This uses the transpose elimination in (37) as well.
At common labels \((k,v_0)\), all the slots and their dimensions are fixed.
The projections in (2) may still change at each member.
Further compression by a common real isometry off the omitted and reserved sites, \(V_0\) and its unreduced kernel images gives precisely the completed inverse in the [middle calculation](Yin_C_F0628_v1.md#middle).

<a id="actions"></a>
## Prescribing a pair of responses on the same axes

Use the [combined input algebra and stable noise ideal](Yin_C_F0643_v1.md#actions) for \(N\) and its space \(\mathcal T(N)\) of maps from output to input, formed by multiplying the amplified stable ideal on the right by the inverse of an invertible substitution and taking auxiliary blocks.
Use a common substitution over the finite level extension, which exists by the [signed two-orientation argument](Yin_C_F0645_v1.md#lifts).
For a type \(a\), write \(c=\bar a\) for the signed transpose partner, allowing a missing group of multiplicity zero.
Use the diagonal tuples
\[
                        M_j^c=\tau_a\sigma_j(M_j^a)^{\mathsf T}
\]
with \(\tau_a=1\) for different partners and \(\tau_a=\pm1\) for a fixed point.
Active sets agree on the two partners.
We need just one marked letter \(*\) active on each such orbit for which
\[
            N_*\sum_{j>0} K_j N_j=N_*,
                     \qquad K_j\in\mathcal T(N).                     \tag{3}
\]
These choices can vary by orbit.
The sufficient hypothesis in the statement implies this test by [the left multiples argument](Yin_C_F0643_v1.md#actions) on the combined tuple.
Indeed all simple factors then have a nonzero noise and this property passes to their signed transposes.
Their common noise kernels vanish by strict expansion, and on the simple quotients one can choose the left multiples giving identity.
The lift has unit diagonal on the whole flag and can be inverted by a finite geometric sum.
The normalized generators and the stable ideal are preserved as needed by these left multiplications.
This is the argument for the [paired matching test (4)](Yin_C_F0645_v1.md#matching) with the fixed list of nonconstant types in place of its single one.

For example, (3) also holds when the mark is absent from \(Q\) and
\[
                   \operatorname{rank} M_*=
                       \sum_a m_a\operatorname{rank}M^a_* .          \tag{4}
\]
The right side counts only the nonconstant types in the original flag.
The full \(N_*\) then has twice this rank.
Choose for each active type in the combined pencil identical coordinate sets for a full-rank minor on each of its diagonal copies, including the opposite orientation.
The actual minor on the selected rows and columns of \(N_*\) is invertible by triangularity with the reversed order on the second summand.
To invert it as a map between those coordinate spaces, start with the inverses of the diagonal minors.
These form a map in \(\mathcal T(N)\) supported there by (S4) of the simultaneous channel construction, including the factor \(\tau_a\) on the second group.
Its product with \(N_*\) on the selected input coordinates has identity diagonal.
Undo this product by a finite geometric sum in the normalized input corner, with its coordinate selectors available by (S4).
The resulting map \(K_*\) in \(\mathcal T(N)\) inverts the selected minor.
By the rank equality \(N_* K_* N_*=N_*\).
Take the remaining maps zero.

For the prescriptions take the [single-list proof on identity drives](Yin_C_F0643_v1.md#prescription) on the whole combined physical tuple.
On a group of primary axes of color \(j\) use the row differences \(d_l\) from a primary site to leaves \(l\) and the reverse differences \(\bar d_l\), with \(d_l=\sigma_j\bar d_l\).
Thus the pair of identity-drive columns on the physical part of the actual matrix is
\[
                    Z' \sum_l\bar d_l I_l,\qquad
                  (Z')^{\mathsf T}\sum_l\bar d_l\pi_l^{\mathsf T},
\]
using site inclusions \(I_l\) and extractions \(\pi_l\) for all \(d\) physical channels.
The transpose equations use exactly the same ordinary letters since their signs are in \(N\).
The [full and masked Gaussian ranges](Yin_C_F0631_v1.md#gaussian) on the two sides can be used together as in the paired prescription.
Indeed the omitted ranges from the letters agree after conjugation up to the signs.
The projection list on one side and the conjugate of the opposite list coincide, and the other supplementary lists on the two sides are independent after the transpose as in the signed square.
Use a distinct list just once, taking the full prefixes in the site tests.
The remaining ordinary equations differ from the unbordered ones only by combinations of these columns, with arbitrary coefficients.
The nullity of the fully signed tuple is \(o(n)\) by the diagonal rank estimates and the \(o(n)\) exceptional diagonal changes, as in the signed square.

Consequently any \(K=(K_+,K_-)\in\mathcal T(N)\) can be prescribed jointly on these two columns at the secondary center \(i\), with cost \(\exp(C(\log n)^3)\|K\|\) outside an arbitrarily small fixed site fraction on regular compact sets.
Use the fixed identity drives with polynomial least stretch, the common linear conditions and the bounded deletions of that proof.
Take \(4d^2\) axes beyond those restrictions, increasing by any fixed required margin.
For the level extension [the finite field parameter argument](Yin_C_F0647_v1.md#prescription) gives the same estimates.
This use is the single-list case on the combined tuple.
It needs no comparison of independently prescribed transposed types.
All estimates can be taken simultaneously for every permitted common subspace at its own member, with its own exceptional sites.
Take the finite unions over the required applied basis elements and deletions at smaller fixed tolerances.

<a id="polynomials"></a>
## The common polynomial and the first directions

Fix one of the polynomials of (2) in the derivative criterion for transposed pairs.
Fix an orbit and its marked letter \(*\), setting \(A=A_*,\ \sigma=\sigma_*\).
For \(a\) one member, \(c=\bar a,\ \tau=\tau_a\), use the insertion
\[
           V_a(u,w)=[I_{m_a}\otimes u w^{\mathsf T}]_a+
                             \tau[I_{m_c}\otimes w u^{\mathsf T}]_c   \tag{5}
\]
with both terms in the same slot for a fixed point and an empty term absent.
We allow also \(a\) to be the missing member.
We will obtain
\[
        \max_\xi |D p_X(\xi)[X V_a(u,w) X]|
                   \le e^{300g}\|p\|_X,\qquad g=n/(\log n)^6          \tag{6}
\]
for unrestricted unit-ball \(u\) and for \(w\) in the final physical unit ball after the common exclusion.
Use a bounded list of polynomials and the same almost sure and area conventions as in (1) with level-independent exceptional spaces.
The notation \(D\) differentiates in \(X\) only.
Here \(\xi\) in (6) ranges over the original whole probe balls with the prescribed identifications, and a polynomial has fixed complex coefficients.
A further common exclusion preserves (6).
Interchanging \(a,c\) in the proof gives the other endpoint by \(V_c(w,u)=\tau V_a(u,w)\).

Apply the [separate homogeneous parts and polarization](Yin_C_F0648_v1.md#polarization) in each free physical column variable.
Here a variable can occur in either a row or a column, with ordinary transpose for the row.
There are no conjugates of the column entries.
Thus Fourier extraction on the unit circles for the groups and multilinear polarization give a bounded sum of tests, each with a norm bounded by a fixed multiple of the original norm.
Each resulting test of positive degree uses \(2s\) independent column groups for a fixed \(s\) and is a sum of products of \(s\) pairings
\[
                  N_\nu=g_\nu^{\mathsf T} X f_\nu,\qquad
                   p_\nu=\frac{\partial p}{\partial N_\nu}.
\]
In each pairing insert one of the physical variables into a single copy for \(f_\nu\) and another into a single copy for \(g_\nu\).
A group can change from one role to the other between products.
Every monomial uses each group precisely once.
Use separate labels \(\nu\) for the factor occurrences if needed.
The coefficient \(p_\nu\) uses only the other groups in that product, with its scalar coefficient included.
An empty or constant test requires no proof.

For one probe tuple \(\omega\) take as these groups independent circular Gaussian columns of variance \(1/n\), drawn on full sites then restricted.
Treat them as columns in both orientations, using each independent list just once in a combined visibility test.
For the derivative estimates at the primary sites take all the columns \(X_{f_\nu},Y_{g_\nu}\), allowing repetitions.
Use one list of first primary sites with axes in all active colors at each site, and a disjoint list of second primary sites using the marked color.
Take
\[
        h_1=2d\,s_0,\qquad
        h_2=\max(1,s_0(m_a+m_c))
\]
sites respectively, where \(s_0\) is the number of pairings, counting the two groups of a fixed point separately in \(m_a+m_c\).
Use the total physical width \(d(h_1+h_2)\) in [the several-center mixed derivative](Yin_C_F0647_v1.md#mixed), with the first and second variables zero on each other's unused slots.
The secondary injection and extraction have coefficient \(A\).
All first and second group sizes per site and color are fixed by the same count rule, taking the first large enough for the common first conditions, one further row and the prescription count, then the second large enough for the common second conditions, all allowed deletions and that count.

At a primary cube take \(F\) equal to the incremented determinant divided by the base determinant.
Use \(F^s\) and the polynomial of the normalized cofactors
\[
                     F^s p((N_\nu)_\nu)=p((F N_\nu)_\nu)
\]
with the incremented pairings.
Impose the common first equations for **each** occurrence and the matching equations (13) of the mixed calculation for every column and row.
The [weighted mixed derivative proof](Yin_C_F0648_v1.md#determinant) and [polynomial calculation](Yin_C_F0648_v1.md#polynomials) apply to this single pair of polynomials.
In fact the small matrices for the first Boolean calculation are included for every pairing, each second derivative list has a bounded number of entries for each fixed second direction and the low rank and column choices are made for the two polynomials together.
The equations and deletions have the indicated bounds since all the pairing lists are fixed before the axis counts.
The first derivative in the first direction of every entry and of \(F\) vanishes at the base.
Thus the ordered mixed cancellation uses precisely the coefficients \(p_\nu\) at that member, summed before estimating the absolute value.
Repeated use of a variable in different roles across products changes none of these fixed-probe identities.

Use the [primary site representation](Yin_C_F0643_v1.md#sites) for the stack
\[
                    S_i=(X_{f_\nu}(i),Y_{g_\nu}(i))_\nu
\]
on the first list, at the base member.
This stack has height \(h_1\) and each entry times \(\Delta\) has polynomial expression degree \(O(n)\).
Thus outside the small exceptional fraction on the comparison sites it is a linear combination of the selected stacks with common coefficients \(c_{il}\) of modulus at most \(e^{g/100}\).
Here and below the choices over a disk are specified in the selection argument.
On the first axes of each color \(j\) at the \(l\)-th of these sites prescribe \(c_{il}K_j\) on the combined identity drives, with all other groups zero for this prescription.
Impose the common first equations and any one further row of the axis coordinates on each individual group.
The sign relation changes the transposed primary row weight to the same drive weight times \(\sigma_j\), giving exactly the two blocks of \(N_j\).
After summation over \(l,j\), (3) therefore gives
\[
                  A X_{f_\nu}(i),\qquad
                        \sigma A^{\mathsf T}Y_{g_\nu}(i)
\]
on the two sides simultaneously, as in [the first matching calculation](Yin_C_F0645_v1.md#matching).
Cancel \(\sigma\) in the second equation.
This proves all the desired matching equations with first coordinate \(\xi_0=1\), at cost at most \(e^{g/30}\).

Take \(K_i(z)\) to be the kernel on the first variables \((\xi_0,x)\) of the common first conditions and all these matching equations homogenized by \(\xi_0\).
The extra row is absent from the kernel.
On all but the tolerated fraction for each \(\ell=(1,\ell')\) it follows that
\[
              \sup_{\xi\in K_i(z),\,\|\xi\|\le1}|\ell\xi|
                                                   \ge e^{-g/20},     \tag{7}
\]
imposing \(\ell' x=0\) in the construction.
This notation for \(\xi\) in (7) concerns the first axes only.
All the kernel equations use the base and the fixed lists of finitely many polynomial choices, without the \(c_{il}\) and independently of the changed secondary leaves.

<a id="second"></a>
## The second directions and the simultaneous rows

Fix a nonzero entry \((M^a_*)_{ji}\) over the level field, suppressing the finitely many levels of loss of this condition.
The partner has the corresponding nonzero entry \((M^c_*)_{ij}\).
Use \(C_{b,l}\) and \(D_{b,l}=C_{b,l}^{\mathsf T}\) for the plus inclusion and extraction of all copies of coordinate \(l\) in type \(b\).
For a primary site \(h\) and a secondary leaf \(e\) define the following lists of columns, one for each pairing, at the base.
\[
 \begin{split}
       P_{\nu,h}^+&=D_{c,i} A X_{f_\nu}(h),&
       P_{\nu,h}^-&=D_{a,i}\sigma A^{\mathsf T}Y_{g_\nu}(h),\\
       L_{\nu,e}^+&=D_{a,j} A X_{f_\nu}(e),&
       L_{\nu,e}^-&=D_{c,j}\sigma A^{\mathsf T}Y_{g_\nu}(e).
 \end{split}                                                         \tag{8}
\]
Use the pure maps of [the combined construction (S4)](Yin_C_F0653_v1.md#signed) on class \(c\).
At the alternative member prescribe, on the second axes at \(h\) alone,
\[
                     (C_{c,j}D_{c,i},\tau C_{a,j}D_{a,i})
\]
with the common second conditions and every permitted deletion.
By [the two terms of the mixed derivative](Yin_C_F0653_v1.md#mixed), the coefficient of \(\xi_0\) in the leaf expression after taking out the forward edge weight is
\[
           \sum_\nu p_\nu
              \left(\tau(P_{\nu,h}^-)^{\mathsf T} L_{\nu,e}^+
                            +(L_{\nu,e}^-)^{\mathsf T} P_{\nu,h}^+\right).       \tag{9}
\]
In fact the two prescribed matrices in the ordered subtraction are \(\sigma A(\tau C_{a,j}D_{a,i})^{\mathsf T} A\) and \(A C_{c,j}D_{c,i} A\).
The second also uses the reverse weight \(\sigma\) in units of the forward one.
This gives (9), including for an absent group, without assuming any symmetry of the inverse.
The remaining coefficients are linear in the first-axis variables, with only the base data and these prescribed matrices as in [the signed leaf calculation](Yin_C_F0641_v1.md#observation).
All coefficients and kernel equations are polynomial expressions of degree \(O(n)\) after clearing common denominators, since each \(p_\nu\) uses only bounded products of cofactors divided by the corresponding powers of \(\Delta\).
A prescription at the alternative is used only to realize these matrices at the required cost.
Thus the whole leaf column can be specified from the base, for each \(h\) and the bounded discrete choices of the common equations.

Let \(P_h\) be the row concatenating the transposes of all \(P_{\nu,h}^+,P_{\nu,h}^-\).
The corresponding projected-coordinate row \(P^\mu\), for each standard coordinate \(e_\mu\) of one physical copy of type \(a\), is formed in that order from
\[
  \widehat P_\nu^+ =
        R_c(e_\mu)(X f_\nu)_c,\qquad
  \widehat P_\nu^- =
        \tau R_a(e_\mu)(X^{\mathsf T}g_\nu)_a,\qquad
                   R_b(v)=I_{m_b}\otimes v^{\mathsf T}.              \tag{10}
\]
At the retained levels \(P^\mu\) is a combination of the \(P_h\) at the \(h_2\) selected second sites with sum of absolute coefficients at most \(e^{g/40}\), simultaneously over all \(\mu\).

Here are the details for this assertion.
The observation \(P_h\) is the class \(c\) row of (8) on the combined tuple in the two orientations.
Use [the recovery multipliers (S9)–(S10)](Yin_C_F0653_v1.md#recovery).
In the minimal trace argument for any combination \(P_h\lambda\) they give both that observation itself and, for every other channel coordinate of this class, the same combination with the signed coordinate extraction on the solutions.
The sign multiplier on the second group is \(\tau\).
Projection by the common \(\mathcal R^{\mathsf T}\) of polynomial norm then gives (10) on this same combination.
This calculation has no requirement of separate recovery of the two parts of the sum.

Apply [the relative site estimate (10)](Yin_C_F0647_v1.md#pivots) by its minimal trace proof on this combined tuple.
The ordinary forces have the Gaussian spans of the supplementary slots, with the original omitted columns, together with the masked independent physical probe columns.
Both orientations use the same scalar letter arrays on \(O\).
Repetitions of a probe in the two roles just use the same masked list with arbitrary coefficients.
Thus [the two-range estimate](Yin_C_F0623_v1.md#spread) applies with the full and masked columns specified above.
The number of independent columns used in the test at a size can include all the \(\lceil(\log n)^{22}\rceil\) tuples needed below, within the original stage widths.
The final quotient has stacked noises bounded below on regular compact sets after the finite exclusions, and all maps for the recovered rows are fixed on it by the multipliers just identified.
Consequently for any \(\lambda\), outside an arbitrarily small fraction of available sites depending on that \(\lambda\),
\[
             |P_h\lambda|\ge e^{-2(\log n)^3}
                           \max_\mu |P^\mu\lambda| .                  \tag{11}
\]
The exponents include the polynomial loss of the oblique projection.
This reasoning applies on the simultaneous site event before choosing a successful pair of primary lists.
Apply the same spanning argument as for \(S_i\) to \(P_h^{\mathsf T}\), in the pool off the first sites.
It gives combinations with coefficients at most \(e^{g/100}\) at all but the tolerated fraction.
For every \(\lambda\) at least one such site obeys (11).
Thus \(P^\mu\) as a functional of \(\lambda\) is bounded by \(e^{g/50}\) times the norm of the selected list applied to \(\lambda\).
Factoring through the image of that list proves the claim at cost \(e^{g/40}\).

<a id="selection"></a>
## Selection and relative normalization

We give details of passing from the mixed expressions to the observation bound.
Use the [signed primary and secondary cuts](Yin_C_F0645_v1.md#selection) with both lists of sites above and the [secondary argument for fixed rows](Yin_C_F0647_v1.md#secondary).
Take \(w_0=n^{1-1/1000}\) and the bounded-overlap disk grid there.
For a multilinear test with \(2s\) groups use \(\sigma_p\) equal to the maximum of a positive deterministic \(\epsilon_n\) and all moduli of the polynomial coefficients of \(p_X\) in the independent probe groups.
These coefficients use the actual variable identifications in the polarization.
Each is the evaluation on one coordinate in each group.
Use heights
\[
           H_0=\log\sup_{8D}|\Delta|^s,\qquad
           H_1=\log\sup_{8D}|\Delta|^s\sigma_p,\qquad t=H_1-H_0 .
\]
They are logarithms of maxima of polynomial lists of level expression degree \(O(n)\).
At a specified point \(z_*\in D\) use the two height deficits of at most \(w_0\) and the minor deficit tests of the primary site representation for both stacks \(S_i,P_h^{\mathsf T}\), before choosing a common pool.
In particular at each order \(l\) allow at most a small fixed multiple of \(n^l\) deficient nonzero minors, excluding rank loss at the point.
Use also the same dimension, transversality, Gaussian norm, availability, ordinary and simultaneous site tests including (11).
The integrated deficit costs tend to zero almost surely after summing over the grid and the later polylogarithmic number of probe tuples, by [the submean estimate (4)](Yin_C_F0500_v1.md#oscillation), with the same fixed powers of \(n\) saved as in the signed selection.
The fixed field interpretation does not change those costs.

For each fixed small \(\epsilon>0\), use the disk goal for (9) simultaneously for every second primary site, with its own observation lists.
More precisely on the retained levels we require some selected second sites with the row representation of (10) of cost \(e^{g/40}\).
For each such site we require a pair \(J',V'\), consisting of at least \(\eta n\) observation sites in \(O_1\) and a subspace of dimension at most \(n^{2/100}\) on them, from a list of at most \(n^{3/100}\) fixed pairs per disk and test.
The norm of the observation (9) on \(J'\) projected off \(V'\) must be at most \(e^{t+20g}\), and \(e^t\le e^{2g}\sigma_p\).
For this goal the sites can be fixed over the disk.
Each individual pair is drawn from the discrete menus of the prescribed-coordinate argument below.
The allowed loss of relative area is \(\epsilon\).
The probability of disk failure together with the preceding good tests at \(z_*\) and simultaneous tests on the compact set is at most \(n^{-6}\).

Indeed use the four nearly equal intervals of the [several-center construction](Yin_C_F0643_v1.md#selection).
Use all needed colors on the first primary cut and the marked color on the second primary cut and the secondary cut.
The independent representations use a common slowly diverging intensity \(b_n\le\log n\).
The cut eligibility and degree bounds there leave \(n/5\) or more common centers with marked degrees between \(b_n/50\) and \(2b_n\) on each needed cut, with the same \(o(n^{-6})\) cost under the size tests.
Take the initial tolerated losses small enough for all the cuts and for the secondary comparison.
If disk failure and goodness have larger probability than claimed, choose both site lists by averaging from the two successive span selections, the second excluding the first sites.
Their cost is at most \(n^{h_1+h_2}\) in reciprocal probability times a fixed constant.
All sites of a fixed list use the same test member.
Pay also \(O(n^2)\) for fixing \(k,v_0\), so every retained corner and alternative uses the same slot matrices.
Choose the primary packet length after these fixed costs and the fixed total axis count as in the several-center construction.
Only groups in the same list at one site and color are combined.
Freeze the secondary rows of the primary sites.
The required primary degree is at most \(2d(h_1+h_2)s\), since a change is supported on those physical stars even when the kernels move.
The simultaneous maximum selection on the corners applies to \(\Delta^s\) and the full coefficient list multiplied by \(\Delta^s\), including \(\epsilon_n\Delta^s\).
By the same grouping and pigeonhole argument this leaves a fixed base and grouping on an event of probability at least \(n^{-B'}\) in the secondary product, for a fixed \(B'\).
The constants in the powers of \(n\) need only the finite dimensions and counts.

At each retained member, outside relative area \(O(w_0/g)\), the two normalized primary polynomials are bounded by \(M_0=e^{2g}\) and \(M_1=e^{t+2g}\), respectively, with \(e^t\le e^{2g}\sigma_p\).
This follows from the [height calculation for polynomial probes](Yin_C_F0648_v1.md#polynomials), using the maximum over the coefficients of the identified polynomial before expanding at the probe of polynomial norm.
The relative derivative cost \(M_1+|p_X(\omega)|M_0\) is at most \(e^{t+5g}\).
Both span selections work on the same portions after another \(O(w_0/g)\) loss.

Use the [single-packet estimate](Yin_C_F0497_v1.md#statement) with exponent above \(B'+4\) on this secondary product and the [prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) with the resulting packet length \(k'\).
Use \(1/(10^5k')\) for the mark fraction, \(1/100\) for both small exponents, the whole first-axis count plus one for the kernel dimension parameter, and \(6\) for the logarithm exponent in \(g\).
Increase the fixed constant in the level degree bound \(C_1 n\) to include the \(s\) cofactor powers.
All polynomial choices are fixed lists as just shown, with the same menus of weighted changes in the marked color as there.
After the lengths and the constants in the prescribed-coordinate estimate are fixed, take the total missing fraction from the common pool, the first span comparison and the first prescriptions smaller than the center tolerance in that estimate.
This gives the first test by (7), with the exceptional centers allowed to depend on each row.
Take a positive label at each alternative for the availability of the indicated unweighted second prescription for all the \(h_2\) sites separately with all required deletions, at cost \(e^{g/100}\) off relative area \(\epsilon_2\), with \(4\epsilon_2<\epsilon/2\).
Use the common second conditions at that alternative.
The label uses no weight or kernel from another member.
Integration at sufficiently small site tolerance leaves fewer than \(n/100\) negative centers.
At least \(n/6\) positive centers then have the required degrees.

By the two quoted estimates one can choose a base supporting the prescribed-coordinate implication and at least \(4 n b_n/(10^5 k')\) distinguished marks with two positive alternatives and one common pool of size at most \(n^{1/100}\).
For each second site the leaf column in (9) with its other coefficients gives residual at most \(e^{t+6g}\) on the unit ball of \(K_i(z)\) for either passing alternative.
Subtract the two bounds as estimates on a difference of linear functionals, and divide by the distinguished weight, at cost at most \(6n\).
This gives the second test at threshold \(e^{t+9g}\) simultaneously on the kernels.
For each distinguished mark the additional exceptional relative area is at most \(2\epsilon_2\).
Thus at least half the marks pass off relative area \(4\epsilon_2+O(w_0/g)\).
The prescribed-coordinate implication with parameter \(-t-9g\) now gives the required observation bound on \(O(n^{2/100})\) families up to a further vanishing relative area.
Use all the \(h_2\) lists on the same good set by intersection, taking the union of their pair lists.
This contradicts disk failure and proves the claimed probability bound.

Use \(k_n=\lceil(\log n)^{22}\rceil\) independent probe tuples, and put \(l_n=\lceil(\log n)^9\rceil\).
Integrate the disk bound over \(z_*\), sum with the grid areas and use Markov at area \(n^{-2}\) with a union over the \(k_n\) tests.
As in [the transfer to many probes](Yin_C_F0647_v1.md#transfer) this excludes disks of total area tending to zero almost surely.
On each remaining disk at least half the tuples work simultaneously off relative area \(2\epsilon\) by averaging.
All constraints on ordinary columns and transversality are imposed as simultaneous good tests and not as conditional estimates after choosing a successful tuple.

<a id="transfer"></a>
## Recovering the two orientations as one scalar combination

For a fixed level and a tuple \(F'\) of physical inputs, arranged like the \(2s\) groups of \(\omega\), use \(f_\nu',g_\nu'\) for the corresponding embedded vectors.
Use the entries \(L_{\nu,e}^{\pm}(F')\) of (8) with these columns.
For a fixed tuple of row weights \(\Theta=(\Theta_\nu^+,\Theta_\nu^-)_\nu\), define
\[
  \begin{split}
      (\mathcal L_\Theta F')_e
         &=\sum_\nu\left(\Theta_\nu^+ L_{\nu,e}^+(F')
                          +\Theta_\nu^- L_{\nu,e}^-(F')\right),
                                               \qquad e\in O_1,\\
      \mathcal Y_\Theta F'
         &=\sum_\nu\left((\Theta_\nu^+\otimes I)(X f_\nu')_a
                          +\tau(\Theta_\nu^-\otimes I)
                                          (X^{\mathsf T}g_\nu')_c\right).
  \end{split}                                                         \tag{12}
\]
Both maps are complex linear on a space of dimension \(O(n)\).
In particular no conjugation is applied to a group entering the second summand.
For every successful tuple and second site \(h\) use the weights
\[
       \Theta_{\nu,h}^+=\sigma_p^{-1}\tau p_\nu(P_{\nu,h}^-)^{\mathsf T},
            \qquad
       \Theta_{\nu,h}^-=\sigma_p^{-1} p_\nu(P_{\nu,h}^+)^{\mathsf T}.
\]
Equation (9) gives
\[
                  \|\pi_{(V')^\perp}\pi_{J'}\mathcal L_{\Theta_h}
                                      \omega\|\le e^{22g}             \tag{13}
\]
for the corresponding pair at that level.

Apply [the weighted operator estimate](Yin_C_F0648_v1.md#weights) with all \(2s\) groups together on the input side.
The required Gaussian estimate is on this single vector of independent columns.
The [uniform filter bound](Yin_C_F0639_v1.md#transfer) at a level gives
\[
            s_{l_n}^\downarrow(\pi_{(V')^\perp}\pi_{J'}
                             \mathcal L_{\Theta_h})\le e^{40g}       \tag{14}
\]
whenever (13) holds, except on probability \(O(n^{-20})\).
Indeed the number of real weight parameters is at most \(2s_0(m_a+m_c)\).
The exceptional probability before the union is at most \(\exp((8s_0(m_a+m_c)-l_n/2)g)\).
The individual observation pairs are in a list of cardinality \(\exp(O(n\log n))\) specified before these tuples by the prescribed-coordinate construction.
The level, initial data and supplementary Gaussian lists are frozen before applying the implication, and no success event is conditioned upon.

Here are the changes in the [sparse forcing and output recovery](Yin_C_F0647_v1.md#forcing) following (14).
Apply it to the combined unbordered tuple \(N\) on \(m_a+m_c\) copies.
In the first \(m_a\) copies take the combinations of the plus solutions \(X_{f_\nu'}\) weighted by the respective entries of \(\Theta_\nu^+\), with the other orientation zero.
Use the second group of copies for the combinations of \(Y_{g_\nu'}\) on the opposite orientation weighted by \(\Theta_\nu^-\).
For a fixed point of the involution both groups are used.
Use as fixed scalar row the sum over copy indices of the corresponding entry of the class \(a\) observation \(\mathbf D_{a,j}N_*\) in (S9)–(S10) of the combined construction.
Its value is \(\mathcal L_\Theta F'\).
The stable multipliers recover this row itself and the signed coordinate rows in the same combination, giving \(\mathcal Y_\Theta F'\) after the common extraction.
This is precisely the fixed scalar row version of the recovery calculation, with sign \(\tau\) on the second group.
In particular successive removal of common kernels of the noises introduces no raw forcing term into the observation.

On \(O\) the last quotient equations have a sitewise channel map of \(F'\) on the right, modulo the omitted ranges and the full and masked supplementary Gaussian columns in both orientations.
Indeed the raw inputs in the square are inserted on the middle and on the auxiliary equation through the sitewise extractor, and the remaining slot effects are combinations of those supplementary columns.
The same is true on transposition using the common lists described at (2).
No member of \(F'\) is among the omitted columns.
The channel map can have arbitrarily large coefficients before this estimate.
For completeness, on a subspace of codimension at most \(H_n=l_n+\dim V'\) the observation on \(J'\) itself has norm at most \(e^{40g}\|F'\|\), by (14) and killing the component in \(V'\).
Use the [sparse input step](Yin_C_F0639_v1.md#forcing) on vectors supported on \(H_n+1\) sites in \(O_1\).
The extra sites miss the reserved interval and are \(o(m_n)\), so the recurrence bounds the quotient solution on that subspace by \(e^{41g}\|F'\|\).
Choose such sites with least stretch of projection off the omitted ranges at least \(e^{-o(g)}\) by the coordinate minor estimate there, since \(H_n\log n=o(g)\).
In each input coordinate there is a unit column on these sites in that subspace.
Projecting the equation bounds the norm of the sitewise channel map by \(e^{42g}\), using polynomial bounds on the ordinary letters.
All of this concerns one linear operator on the independent group coordinates, even when the same group contributes to both sides of (12).

Apply [the reconstruction of the final coordinates](Yin_C_F0622_v1.md#reconstruct) with the combined omitted and Gaussian columns as in the original forcing argument.
The extracted output rows use the same physical projection of polynomial norm.
Thus for the corresponding fixed spaces
\[
  \operatorname{dist}(\mathcal Y_\Theta F',E(J',V')^{p_a})
             \le e^{60g}\left(\|F'\|+
                  \|\pi_{(V')^\perp}\pi_{J'}\mathcal L_\Theta F'\|\right)
                                                                    \tag{15}
\]
whenever the singular bound (14) holds for these weights.
Each space uses a common part of arbitrarily small dimension fraction and \(O(n^{1/10}\dim V')\) additional dimensions.
They can be chosen for each individual menu pair before drawing the \(k_n\) tuples.
As in that proof the ordinary column conditions for recovery use no tested probe in the omitted ranges, although the earlier uniform site tests for (11) use the full probe lists.
The same fixed spaces suffice for all \(\Theta\).

<a id="interpolation"></a>
## Passing to all probe coordinates without separating the two roles

For every \(\omega\) use the weights \(\Theta^\mu(\omega)\) defined by the formula for \(\Theta_h\) with the signed projected rows from (10) in place of \(P_h^\pm\).
They are polynomials of degree \(2s-1\) in the independent Gaussian groups, each component missing the group that supplies the corresponding leaf column in (12).
In fact \(p_\nu\) uses the \(2s-2\) groups outside the occurrence and the primary factor supplies the other group of that occurrence.
Thus every scalar variable has degree at most one.
Set \(E_j\) equal to the sum of the spaces for the \(h_2\) selected observations of successful tuple \(j\), using its list at the level.
For every \(\mu\), writing \(P_E^\perp\) for the repeated projection off \(E\), (10) and (13)–(15) give
\[
  \begin{split}
      s_{1+h_2 l_n}^\downarrow
            (P_{E_j}^\perp\mathcal Y_{\Theta^\mu(\omega_j)})&\le e^{110g},\\
        \|P_{E_j}^\perp\mathcal Y_{\Theta^\mu(\omega_j)}\omega_j\|
                                                &\le e^{110g}.        \tag{16}
  \end{split}
\]
Indeed the coefficients expressing the projected row on the selected rows work on both primary groups and for every occurrence simultaneously.
The powers in (16) absorb their cost \(e^{g/40}\).
For the first inequality intersect the small singular subspaces of (14) and apply (15).
For the second use (13) on the tuple itself.
Take \(E_*\) to be the sum of the common and selected spaces for all tuples, levels and disks of the grid.
For each tuple and disk the selected spaces come from the \(O(n^{3/100})\) pairs on its fixed list.
The total dimension after the common part is at most \(O(k_n n^{1/100+3/100+1/10+2/100})=o(n)\).

Apply [the two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) to (16).
For clarity, the first vector polynomial is \(\Theta^\mu(\omega)\), with a fixed number of entries \(t_0=s_0(m_a+m_c)\).
Every coefficient is a combination of values on the successful half of the tuples with sum of absolute coefficients at most \(e^{2g}\).
Use a maximum-volume basis of those values at further cost at most \(t_0\) and sum the corresponding \(E_j\)'s into \(E_\circ\).
For each coefficient \(\vartheta\) the resulting operator \(P_{E_\circ}^\perp\mathcal Y_\vartheta\) then has norm at most \(e^{115g}\) after removing at most \(t_0 h_2 l_n\) leading singular directions, by (16).
For every possible \(E_\circ\) use a maximum-volume basis of the coefficient vectors to take the leading output spaces simultaneously, of total dimension at most \(t_0^2 h_2 l_n\).
Their sum \(L'\) can be fixed before the tuples for each such \(E_\circ\) and \(\mu\), with at most \(\exp(C n\log n)\) choices in all.
The norm outside \(L'\) is at most \(e^{116g}\) for each coefficient on the actual choice, by column replacement.

The second recovery uses the vector polynomial
\[
                   \pi_{L'} P_{E_\circ}^\perp
                                       \mathcal Y_{\Theta^\mu(\omega)}\omega .
\]
This polynomial is homogeneous of degree \(2s\) and multilinear in the groups, precisely because the missing group in each weight is used by its leaf term.
This property holds for the sum over occurrences even when a group alternates between roles.
The coefficient span has dimension \(O(l_n)\).
Thus both recoveries have the square-free Gaussian small-ball estimate there with the same mesh costs, since the tuple is a single list of independent complex coordinates.
Both hold simultaneously over all the choices and successful subsets off failure \(O(n^{-20})\) at each level.
Each projected coefficient is a combination of values with sum of absolute coefficients at most \(e^{2g}\).
After further projection off \(E_*\), those values are bounded by (16) and the norm estimate off \(L'\), using polynomial probe norms.
The same norm estimate controls the discarded part of each coefficient.
It follows that every coefficient of \(P_{E_*}^\perp\mathcal Y_{\Theta^\mu(\omega)}\omega\) has norm at most \(e^{125g}\).
This argument uses no independence of the final \(E_*\) from the drawn tuples.

Take a common real physical complement by adding all conjugate exclusions.
For unit \(w\) in this complement on the single-copy channels the recovered expression is
\[
  w^{\mathsf T}\mathcal Y_{\Theta^\mu(\omega)}\omega
      =\sigma_p^{-1}\sum_\nu p_\nu
              g_\nu^{\mathsf T} X V_a(e_\mu,w) X f_\nu
      =\sigma_p^{-1} Dp_X(\omega)[X V_a(e_\mu,w)X] .
\]
This is (S18) of the combined construction applied to (9), with the first sign \(\tau\) canceled by the sign in (10), and the second sign \(\tau\) coming from the output in (12).
The component list on a missing group is empty.
There are polynomially many coefficients and coordinates \(\mu\), so expansion on the unit balls and on \(u\) gives (6) at first with \(\max(\epsilon_n,\|p\|_X)\) on the right, with exponent \(200g\) for the multilinear form.
The pointwise exceptional probabilities are summable after integration and Markov at area \(n^{-2}\).

Use [the removal of the positive threshold](Yin_C_F0648_v1.md#polynomials) on the original norm after undoing polarization.
Indeed the menu pairs and all recovery spaces for them can be chosen independently of \(\epsilon_n\).
All sums of the allowed counts and their conjugates still form a finite family at each size, including a fixed additional initial exclusion and the cutoff spaces on the same extension.
The intermediate \(L'\)'s have no part in this family.
For each fixed size the expected area where the norm lies in \((0,\epsilon_n]\), or where the maximum derivative for some member of that family lies in \((0,e^{300g}\epsilon_n]\), tends to zero as the threshold decreases to zero.
Use a deterministic threshold so this expected area is at most \(n^{-4}\), taking a finite union for the requested list.
The bound with the threshold, which after polarization costs at most \(e^{250g}\), now implies (6) off vanishing area, also when the norm is zero.
Take finite sums of spaces over the forms and types and use the [ordinary exhaustion](Yin_C_F0647_v1.md#assembly) in the dimension and area tolerances.
This proves (6).

<a id="conclusion"></a>
## Application to the compressed completed inverse

Use the [singular index estimates in the chosen bases](Yin_C_F0653_v1.md#cutoffs) on the original completed inverse.
Take the initial exclusion of the [constrained determinant comparison](Yin_C_F0651_v1.md#statement) in those bases.
The only use of the designated noise alignment in that comparison is through the two singular index estimates.
The polynomial expansion and the singular coordinate argument use just triangularity and the prescribed transpose constraints on the diagonal squares.
Use real common coordinates after adding the kernel images and their conjugates, the omitted and reserved axes and the exceptional spaces in (6) and their conjugates.
Discard at most one more real physical dimension to give even remaining site dimension.
All the hypotheses on the diagonal squares hold there by the exact signs on the ordinary part and (S2) of the simultaneous channel construction.
In particular a self-paired type gives its signed constraint, two distinct partners occurring together give the transpose relation with \(\tau=1\), and a type without a partner gives a free perturbation on that singleton.

Take the fixed finite list for [the determinant criterion for transposed pairs](Yin_C_F0654_v1.md#statement) at the common rank of that comparison.
Equation (2) gives the required compression by a common real isometry from these final spaces into the initial ones.
Use [the nonvanishing calculation](Yin_C_F0654_v1.md#nonzero) on this compression.
It uses only the rank estimate for the constant types, the ordinary products and the indicated constraints, all unaffected by the changed off-diagonal entries of the flag.
Thus (6) bounds the logarithm of the constrained maximum by \(O(n/(\log n)^6)\) off vanishing area almost surely on bounded disks simultaneously on regular sheets.
The constrained comparison gives (1), first on the extension and then on the original samples.
The [centered kernel estimate](Yin_C_F0510_v1.md#centering) and bounded convergence give the centered and mean assertions.

<a id="unprojected"></a>
## Using only the three physical groups

There is a second choice for (2) and (6).
Delete the additional summands and all their auxiliary positions, so the physical coefficients are just those of \(H\), \(L\) is the bordered three-group system in the same choice of bases for this tuple, \(Z'=G\), and
\[
                        X=I^*J^*G J I .
\]
Use \(\mathcal R=I_{O_1}\) and slot maps \(J_f=J_g=J I\) in the preceding proof.
For this version require (3) for this smaller tuple on the two orientations.
It gives (1) on its own.

Indeed use the [same initial inverse calculation](Yin_C_F0647_v1.md#probes) after the final orthogonal compression.
On that complement the original source and test projections would both be the identity on the tested vectors.
The kernel terms in the middle calculation therefore still vanish there.
Before this compression no equality with a completed inverse is used.
The rank and nonvanishing needed at the last step follow on the compressed space, as before.
At fixed \(k\) the only supplementary columns are the two transverse border lists, and the slot maps are independent of all primary and secondary changes at equal labels.
There is just the label \(k\) to retain.
In the tests leading to (11) use the ordinary equations with the same masked probe columns and the two border lists, and omit the projection step in (10).
The direct physical equation for the stacked probes in (12) now has as forcing just the sitewise input maps, up to the omitted columns and border spans.
Those spans are fixed before the tuples.
Thus (13)–(16) use the same maps and spaces with the unused auxiliary groups omitted.
All remaining polynomial estimates, both singular index bounds on the final compression, and the determinant test in the proof of (1) apply with these choices.
This proves the claim without any assumption that the initial kernels stay fixed when the letters in \(Q\) are changed.

## Current assessment

[Selected decision](#decision-signed-reviewed)

## Assessment history

### Decision signed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:39 |
| status | open |
| reason | The linked single-list prescriptions propose a polynomial derivative estimate with shared probe variables in all orientations. Combined with the constrained determinant test this would give convergence at arbitrary fixed multiplicities under the stated action test. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed arrays](#statement) | Almost sure weak convergence, means and centered potentials for arbitrary fixed multiplicities under the given noise or action condition. |
| argument | [Physical system](#argument) | Whole proof for both choices of initial inverse including the contribution of the two orientations and the norm comparison. |
| support | [Common actions](#actions) | Condition (3), sufficient mark rank and identity drives with the opposite orientation. |
| support | [Polynomials](#polynomials) | Relative estimate (6) at the initial inverse with repeated variables and the first matching on the full solutions. |
| support | [Second prescription](#second) | Matched leaf observations and primary coordinates. |
| support | [Selection](#selection) | Common sets of sites, height and packet comparisons. |
| support | [Recovery](#transfer) | Weighted observations and arbitrary sitewise forces on the combined tuple. |
| support | [Interpolation](#interpolation) | Recovering independent coordinates and removing each threshold. |
| support | [Final comparison](#conclusion) | Fixed common rank with the prescribed transpose constraints. |
| support | [Three groups](#unprojected) | Alternative test on the smaller system without projection summands. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the full-sequence prescription. |
| dependency | [joint flag, independent Hermitian arrays and free hypotheses](Yin_C_F0628_v1.md#statement) | Original hypotheses and the normalized free law for the realization. |
| dependency | [the determinant criterion for transposed pairs](Yin_C_F0654_v1.md#statement) | First derivative tests with repeated arguments and linked insertions. |
| dependency | [three groups in upper triangular order](Yin_C_F0628_v1.md#actions) | Order of the three groups and their triangular changes. |
| dependency | [the signed square construction](Yin_C_F0645_v1.md#square) | Four denominator summands and the common projection on the signed sample. |
| dependency | [slots for several types](Yin_C_F0649_v1.md#slots) | Multi-type slot equations and extraction of the physical solutions. |
| dependency | [the combined construction (S4)](Yin_C_F0653_v1.md#signed) | Linked maps for the signed transpose classes, including missing partners. |
| dependency | [middle calculation](Yin_C_F0628_v1.md#middle) | Agreement with the completed inverse after the kernel exclusions. |
| dependency | [the left multiples argument](Yin_C_F0643_v1.md#actions) | Linear spans of the normalized noise actions, including the case where every diagonal carries noise. |
| dependency | [signed two-orientation argument](Yin_C_F0645_v1.md#lifts) | Common substitution and the two equations with the same scalar drives. |
| dependency | [the first matching calculation](Yin_C_F0645_v1.md#matching) | Matching the first directions on the combined solutions. |
| dependency | [single-list proof on identity drives](Yin_C_F0643_v1.md#prescription) | Arbitrary stable targets on a single list of equations. |
| dependency | [full and masked Gaussian ranges](Yin_C_F0631_v1.md#gaussian) | Permitted Gaussian columns for the slot and site tests. |
| dependency | [the finite field parameter argument](Yin_C_F0647_v1.md#prescription) | Finite field extension in the single-list count. |
| dependency | [separate homogeneous parts and polarization](Yin_C_F0648_v1.md#polarization) | Multilinearization with the actual physical group identifications. |
| dependency | [the several-center mixed derivative](Yin_C_F0647_v1.md#mixed) | First conditions, matching and ordering of the derivative estimates. |
| dependency | [weighted mixed derivative proof](Yin_C_F0648_v1.md#determinant) | Determinant powers, weighted comparison and fixed counts for all pairings. |
| dependency | [the removal of the positive threshold](Yin_C_F0648_v1.md#polynomials) | Bounds on the probe coefficient lists before expanding at the probe, including zero cases. |
| dependency | [primary site representation](Yin_C_F0643_v1.md#sites) | Bounded coefficients on a large set for a stack of solution entries. |
| dependency | [the two terms of the mixed derivative](Yin_C_F0653_v1.md#mixed) | The signs of the primary and leaf observations and the resulting paired insertion. |
| dependency | [the signed leaf calculation](Yin_C_F0641_v1.md#observation) | Coefficients of the full leaf column before the prescriptions. |
| dependency | [the recovery multipliers (S9)–(S10)](Yin_C_F0653_v1.md#recovery) | Stable multipliers for one common combination across both orientations. |
| dependency | [the relative site estimate (10)](Yin_C_F0647_v1.md#pivots) | Minimal trace proof of the relative observation estimate. |
| dependency | [the two-range estimate](Yin_C_F0623_v1.md#spread) | Site estimate on the final quotient with supplementary Gaussian columns. |
| dependency | [signed primary and secondary cuts](Yin_C_F0645_v1.md#selection) | Events and selection with one set of marks for both orientations. |
| dependency | [secondary argument for fixed rows](Yin_C_F0647_v1.md#secondary) | Two alternatives in every packet and the fixed observation pairs. |
| dependency | [the submean estimate (4)](Yin_C_F0500_v1.md#oscillation) | Integrated logarithmic deficits over disks. |
| dependency | [several-center construction](Yin_C_F0643_v1.md#selection) | Positive cubes with fixed groups on multiple primary centers. |
| dependency | [single-packet estimate](Yin_C_F0497_v1.md#statement) | One packet of marked alternatives with a common pool. |
| dependency | [prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | From the two tests to a scalar estimate off small subspaces. |
| dependency | [the transfer to many probes](Yin_C_F0647_v1.md#transfer) | Summation of the area and probability bounds over probes. |
| dependency | [the weighted operator estimate](Yin_C_F0648_v1.md#weights) | Common bounds over all choices of the weights at a level. |
| dependency | [uniform filter bound](Yin_C_F0639_v1.md#transfer) | Singular estimate from one Gaussian vector with a fixed number of weight parameters. |
| dependency | [sparse forcing and output recovery](Yin_C_F0647_v1.md#forcing) | Bounding the channel force on the quotient and the dimensions of the projected output spaces. |
| dependency | [sparse input step](Yin_C_F0639_v1.md#forcing) | Use of a vector with few nonzero coordinates to estimate the full sitewise map. |
| dependency | [the reconstruction of the final coordinates](Yin_C_F0622_v1.md#reconstruct) | Common reconstruction and additional dimensions per observation space. |
| dependency | [the two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | First and second coefficient recoveries on the actual successful subset. |
| dependency | [ordinary exhaustion](Yin_C_F0647_v1.md#assembly) | Taking common exclusions and passing to vanishing area and dimension losses. |
| dependency | [singular index estimates in the chosen bases](Yin_C_F0653_v1.md#cutoffs) | Both singular index estimates without adjusting the designated coefficient on the copies. |
| dependency | [constrained determinant comparison](Yin_C_F0651_v1.md#statement) | Common determinant preserving the chosen transpose constraints. |
| dependency | [the nonvanishing calculation](Yin_C_F0654_v1.md#nonzero) | Positive test norms and passage to the final determinant on the real compression. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Mean and moment assertions for the centered potentials. |
| dependency | [same initial inverse calculation](Yin_C_F0647_v1.md#probes) | The smaller variant on the initial active positions after final compression. |

### Decision signed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:48 |
| status | proved |
| reason | The independent review verifies the common direction calculation for the two prescribed stacks, the disk and probe selections with shared variables, and both forms of the initial inverse. The paired polynomial derivatives therefore give the full constrained determinant estimate under the stated action hypothesis, including all fixed multiplicities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed arrays](#statement) | Almost sure weak convergence, means and centered potentials for arbitrary fixed multiplicities under the given noise or action condition. |
| argument | [Physical system](#argument) | Whole proof for both choices of initial inverse including the contribution of the two orientations and the norm comparison. |
| support | [Common actions](#actions) | Condition (3), sufficient mark rank and identity drives with the opposite orientation. |
| support | [Polynomials](#polynomials) | Relative estimate (6) at the initial inverse with repeated variables and the first matching on the full solutions. |
| support | [Second prescription](#second) | Matched leaf observations and primary coordinates. |
| support | [Selection](#selection) | Common sets of sites, height and packet comparisons. |
| support | [Recovery](#transfer) | Weighted observations and arbitrary sitewise forces on the combined tuple. |
| support | [Interpolation](#interpolation) | Recovering independent coordinates and removing each threshold. |
| support | [Final comparison](#conclusion) | Fixed common rank with the prescribed transpose constraints. |
| support | [Three groups](#unprojected) | Alternative test on the smaller system without projection summands. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the full-sequence prescription. |
| dependency | [joint flag, independent Hermitian arrays and free hypotheses](Yin_C_F0628_v1.md#statement) | Original hypotheses and the normalized free law for the realization. |
| dependency | [the determinant criterion for transposed pairs](Yin_C_F0654_v1.md#statement) | First derivative tests with repeated arguments and linked insertions. |
| dependency | [three groups in upper triangular order](Yin_C_F0628_v1.md#actions) | Order of the three groups and their triangular changes. |
| dependency | [the signed square construction](Yin_C_F0645_v1.md#square) | Four denominator summands and the common projection on the signed sample. |
| dependency | [slots for several types](Yin_C_F0649_v1.md#slots) | Multi-type slot equations and extraction of the physical solutions. |
| dependency | [the combined construction (S4)](Yin_C_F0653_v1.md#signed) | Linked maps for the signed transpose classes, including missing partners. |
| dependency | [middle calculation](Yin_C_F0628_v1.md#middle) | Agreement with the completed inverse after the kernel exclusions. |
| dependency | [the left multiples argument](Yin_C_F0643_v1.md#actions) | Linear spans of the normalized noise actions, including the case where every diagonal carries noise. |
| dependency | [signed two-orientation argument](Yin_C_F0645_v1.md#lifts) | Common substitution and the two equations with the same scalar drives. |
| dependency | [the first matching calculation](Yin_C_F0645_v1.md#matching) | Matching the first directions on the combined solutions. |
| dependency | [single-list proof on identity drives](Yin_C_F0643_v1.md#prescription) | Arbitrary stable targets on a single list of equations. |
| dependency | [full and masked Gaussian ranges](Yin_C_F0631_v1.md#gaussian) | Permitted Gaussian columns for the slot and site tests. |
| dependency | [the finite field parameter argument](Yin_C_F0647_v1.md#prescription) | Finite field extension in the single-list count. |
| dependency | [separate homogeneous parts and polarization](Yin_C_F0648_v1.md#polarization) | Multilinearization with the actual physical group identifications. |
| dependency | [the several-center mixed derivative](Yin_C_F0647_v1.md#mixed) | First conditions, matching and ordering of the derivative estimates. |
| dependency | [weighted mixed derivative proof](Yin_C_F0648_v1.md#determinant) | Determinant powers, weighted comparison and fixed counts for all pairings. |
| dependency | [the removal of the positive threshold](Yin_C_F0648_v1.md#polynomials) | Bounds on the probe coefficient lists before expanding at the probe, including zero cases. |
| dependency | [primary site representation](Yin_C_F0643_v1.md#sites) | Bounded coefficients on a large set for a stack of solution entries. |
| dependency | [the two terms of the mixed derivative](Yin_C_F0653_v1.md#mixed) | The signs of the primary and leaf observations and the resulting paired insertion. |
| dependency | [the signed leaf calculation](Yin_C_F0641_v1.md#observation) | Coefficients of the full leaf column before the prescriptions. |
| dependency | [the recovery multipliers (S9)–(S10)](Yin_C_F0653_v1.md#recovery) | Stable multipliers for one common combination across both orientations. |
| dependency | [the relative site estimate (10)](Yin_C_F0647_v1.md#pivots) | Minimal trace proof of the relative observation estimate. |
| dependency | [the two-range estimate](Yin_C_F0623_v1.md#spread) | Site estimate on the final quotient with supplementary Gaussian columns. |
| dependency | [signed primary and secondary cuts](Yin_C_F0645_v1.md#selection) | Events and selection with one set of marks for both orientations. |
| dependency | [secondary argument for fixed rows](Yin_C_F0647_v1.md#secondary) | Two alternatives in every packet and the fixed observation pairs. |
| dependency | [the submean estimate (4)](Yin_C_F0500_v1.md#oscillation) | Integrated logarithmic deficits over disks. |
| dependency | [several-center construction](Yin_C_F0643_v1.md#selection) | Positive cubes with fixed groups on multiple primary centers. |
| dependency | [single-packet estimate](Yin_C_F0497_v1.md#statement) | One packet of marked alternatives with a common pool. |
| dependency | [prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | From the two tests to a scalar estimate off small subspaces. |
| dependency | [the transfer to many probes](Yin_C_F0647_v1.md#transfer) | Summation of the area and probability bounds over probes. |
| dependency | [the weighted operator estimate](Yin_C_F0648_v1.md#weights) | Common bounds over all choices of the weights at a level. |
| dependency | [uniform filter bound](Yin_C_F0639_v1.md#transfer) | Singular estimate from one Gaussian vector with a fixed number of weight parameters. |
| dependency | [sparse forcing and output recovery](Yin_C_F0647_v1.md#forcing) | Bounding the channel force on the quotient and the dimensions of the projected output spaces. |
| dependency | [sparse input step](Yin_C_F0639_v1.md#forcing) | Use of a vector with few nonzero coordinates to estimate the full sitewise map. |
| dependency | [the reconstruction of the final coordinates](Yin_C_F0622_v1.md#reconstruct) | Common reconstruction and additional dimensions per observation space. |
| dependency | [the two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | First and second coefficient recoveries on the actual successful subset. |
| dependency | [ordinary exhaustion](Yin_C_F0647_v1.md#assembly) | Taking common exclusions and passing to vanishing area and dimension losses. |
| dependency | [singular index estimates in the chosen bases](Yin_C_F0653_v1.md#cutoffs) | Both singular index estimates without adjusting the designated coefficient on the copies. |
| dependency | [constrained determinant comparison](Yin_C_F0651_v1.md#statement) | Common determinant preserving the chosen transpose constraints. |
| dependency | [the nonvanishing calculation](Yin_C_F0654_v1.md#nonzero) | Positive test norms and passage to the final determinant on the real compression. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Mean and moment assertions for the centered potentials. |
| dependency | [same initial inverse calculation](Yin_C_F0647_v1.md#probes) | The smaller variant on the initial active positions after final compression. |
| review | [Independent review](../audits/reviews/Yin_R_F0659_v1.md#finding) | Independent review of joint convergence under exact off-diagonal signs and the two common action conditions. |
