---
author: Yin
---

# Removing the singular index equal to the noise rank by a second set of star changes

<a id="statement"></a>
## The residual cutoff for rank at least two

Use the [strict pencil, ordinary sites, allowed projections and logarithms](Yin_C_F0540_v1.md#statement) there, under the original independent Hermitian array conditions (L-off) and (D-trunc) with arbitrary dependence across sizes.
Let \(r\ge2\) be the least rank of an active noise coefficient of this block over the fixed algebraic extension of \(\mathbb C(z)\).
Work on its invertible sizes over that field.
Almost surely there are level-independent ordinary spaces of dimension sum \(o(n)\), selectable from the single-size data, such that with **both** extra inclusions in the indicated orientations one has
\[
           \frac{\log|\det M|+J_{r-1}(C)}n-\beta_{X,Y}
                                     \longrightarrow q\,l(M(s)).       \tag{1}
\]
Here \(C=\pi_{X^\perp}M^{-1}|_{Y^\perp}\), the two spaces contain the omitted site axes and obey the same dimension and exterior degree bounds, and the prescribed minor term and all-sheet local norm conventions are unchanged.
In particular its replacement by a real constant per size still holds.

In the [affine Brown criterion](Yin_C_F0510_v1.md#statement) this permits the cutoff
\[
                          p_\alpha=\max(1,r_\alpha-1)
\]
in each noisy strict block, taking both extra inclusions and using [the previous comparison](Yin_C_F0540_v1.md#statement) at rank one.
There is a choice using only the given arrays for which summability in (2) of that criterion is equivalent to almost-sure weak convergence along the indicated exact or nonzero projective sizes in every coupling.
The deterministic input-noise and Taylor versions there have the same replacement.
For rank two this leaves only one projected inverse logarithm.
The result does not address the remaining indices, including index one in general, in the [full almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="gap"></a>
## The estimate on an isolated group of directions

Normalize the selected coefficient to \(A_d=\operatorname{diag}(I_r,0)\).
Use the [ordinary matrix and notation](Yin_C_F0540_v1.md#ordinary)
\[
 \begin{split}
      H&=M_{T,T}+\delta_n I,\qquad
      L=M_{O,O}-M_{O,T}H^{-1}M_{T,O},\\
      \ell_i&=\log^-s_i(L),\qquad s_1\le\cdots\le s_N,\qquad
            L^{-1}=\sum_i s_i^{-1}y_i\widetilde y_i^{\mathsf T}
 \end{split}
\]
with \(N=q|O|,\ O=T^c\), paired orthonormal singular bases and any prescribed deterministic scalar change.
In this step require \(H,L\) invertible over the field.
Fix \(a>0,\ 0<\tau<a/10\).
Almost surely there are ordinary spaces \(V,\widetilde V\) of total dimension \(o(n)\), independent of the level, such that in area on bounded disks on all sheets, except on sets of area \(o(1)\), whenever
\[
                      \ell_r\ge 2\ell_{r+1}+2an                         \tag{2}
\]
we have
\[
 \max\{\|(1-\pi_V)|_{\operatorname{span}(y_1,\ldots,y_r)}\|,
     \|(1-\pi_{\widetilde V})|_{\operatorname{span}(\widetilde y_1,\ldots,\widetilde y_r)}\|\}
                                  \le e^{-\ell_r/2+\tau n}.            \tag{3}
\]
Only the boundary of this group has a gap assumption.

<a id="argument"></a>
<a id="disk"></a>
## Failure on a disk with one point specified

Use the [regular grid and exterior heights](Yin_C_F0540_v1.md#columns) at \(r-1,r,r+1\), in one fixed regular chart on one sheet.
Thus with \(b=\log n\),
\[
 \begin{split}
       &D_1=n^\gamma D,\quad D^+=n^\gamma D_1,\quad
          \gamma=1/2500,\quad g=n/b^6,\quad w=n^{1-1/1000},\\
       &H^{\rm ext}_j=\log\max_{|I|=|J|=N-j}|(\det H)\det L_{I,J}|,\qquad
         v_j=\sup_{D^+} H^{\rm ext}_j,\qquad t=v_r-v_{r-1},\quad
                           u=(v_{r+1}-v_r)^+ .
 \end{split}
\]
Use the extended bordered minors.
Good points have the inverses defined and \(0\le v_j-H^{\rm ext}_j\le w\) for the indicated indices.
Almost surely on the sizes in use, except on grid disks of total area \(o(1)\), these points occupy relative area at least \(1-b^{-60}\).
On them \(|\ell_r-t^+|,|\ell_{r+1}-u|\le3w\).
Consequently it suffices to study disks with this good fraction and
\[
                              t\ge 2u+an .                             \tag{4}
\]

Fix an area budget \(0<\omega<1/10\) and a small positive dimension fraction for the common recovery axes.
In the two orientations use the [ordinary tests and force bound](Yin_C_F0523_v1.md#statement) and their set of available sites \(\mathcal V\subset O\setminus A\), of size \(n-o(n)\).
Here \(A\) is the initial interval in the site construction.
Use one common set of ordinary scalar recovery axes \(S\) per orientation and chart, with the fraction specified above and the observation threshold chosen below.
Say the disk fails if in at least one orientation no space of the form
\[
                (\mathbb C^q)^S+V',\qquad \dim V'\le n^{1/4}
\]
captures the whole leading \(r\)-plane with projection error at most \(e^{-t/2+\tau n/2}\) on good points of relative area at least \(1-\omega\) of \(D\).
Use rational complex spans for \(V'\), sufficient by the slack proved below.

Take \(z_*\in D\) deterministic.
Use the event that the size, field and disk requirements hold, the disk fails, \(z_*\) is good, and the following array tests hold.

* Use the ordinary tests, including the force bound on the fixed source counts below.
* Use the [polynomial site estimates](Yin_C_F0539_v1.md#statement) at \(z_*\) and simultaneously outside a relative area at most \(\omega/10\) on \(D\), for the finitely many fixed widths, degrees, source counts and fractions below.
  Use the version allowing unrestricted corrections in the prescribed output range in each orientation.

These are tests of the realized array.
Take all free fractions small enough for each required estimate, using the minimum for a finite list.
The orders of the choices are specified below and independent of \(n\).
The tests are Borel by the [site measurability proof](Yin_C_F0539_v1.md#area), the ordinary test conventions and integration, using Borel singular bases.
Force estimates can use the sufficient norm and projection tests of the [site construction](Yin_C_F0523_v1.md#proof).
We will show that this event has probability at most \(n^{-6}\) for all large \(n\), uniformly in the disks and specified points.
The integration at the end uses the almost-sure area conclusion of the polynomial site estimates separately.

<a id="central"></a>
## A common central deletion

Use the [independent marks and cuts](Yin_C_F0441_v1.md#statement) for color \(d\) alone.
Suppose the probability bound fails along a sequence.
The single-size laws are preserved in this construction.
Intersect with the eligible and marked cuts at fraction \(1/100\) and at the smaller fixed fractions needed for ordered selection, losing exponentially small probability.
Reveal the other colors, candidates and diagonals, then the marks touching \(A\), then those touching \(T\), and all other marks outside pairs within \(\mathcal V\).
As in the [ordered exposure](Yin_C_F0540_v1.md#stars) these sets are known before the corresponding exposures.
The principal block, both blocks through \(T\), and the correction in \(L\) stay fixed.
Choose data leaving probability at least \(n^{-8}\) under the remaining product law.

The [successful cube lemma](Yin_C_F0442_v1.md#statement) will be used twice.
Let
\[
                       l_0=4r^3,\qquad m=21r^2+2l_0+1 .
\]
First apply it with \(B=8\), \(m\) axes and a sufficiently large fixed packet length \(k_1\).
Designate all outgoing marks in \(\mathcal V\) from sites \(j\) where the first \(r\) rows of both leading \(r\)-frames at \(z_*\) have determinants of modulus at least \(e^{-b^3}\).
By (4), the residuals are sufficiently small for the site test with width and degree \(r\) and no sources.
The test at fraction \(1/100\) and the marked cut give a fixed positive fraction of \(n b_n\) designated marks.
Here \(b_n/n\) is the independent mark probability.
We get one fixed central site \(j\) and fixed choices of its entire marked star at the \(2^m\) corners, all successful on an event of exterior marks of probability at least \(n^{-B_1}\), \(B_1=12\cdot 2^m\).
In particular \(j\) has the determinant lower bounds at every corner.
Restrict to a common minimizing corner of \(t\), losing a factor at most \(2^m\), and reverse axes to make it the zero corner.
Write \(t\) for this minimum, used as the score of that exterior member.
The exterior event now has probability at least \(n^{-B_1-1}\) for large \(n\).
The background law for it consists of independent marks on \(\mathcal V\setminus\{j\}\).

Delete only the first \(r\) coordinates at \(j\), retaining every other channel.
For each exterior member the corner pencils have the form
\[
  L(x)=\begin{pmatrix}A_*&b(x)\\c(x)&D_*\end{pmatrix},\qquad
  f=-D_*^{-1}c,\qquad g_*=-b D_*^{-1},\qquad S(x)=A_*-b(x)D_*^{-1}c(x).
                                                                         \tag{5}
\]
Use \(x_0=1,\ x_p\in\{0,1\}\) for \(1\le p\le m\), and regard \(b,c,f,g_*\) as homogeneous linear forms in all \(m+1\) coordinates.
Use superscripts \(0,p\) for their coefficient matrices.
The corner differences \(b^p,c^p\), \(p>0\), use disjoint sets of sites over \(p\), each nonempty with at most \(2k_1\) sites in \(\mathcal V\setminus\{j\}\).
At each used site the blocks are scalar multiples of \(I_r\) on the first \(r\) channels with modulus between \(1/(3n)\) and \(2n^2\).
The central row and column data and \(A_*\) are common across the exterior members.
For \(i\ne j\) write \(\iota_i,\pi_i\) for insertion and extraction of the first \(r\) coordinates and set
\[
                         F_i(x)=\pi_i f(x),\qquad G_i(x)=g_*(x)\iota_i .
\]

At \(z_*\) for every corner the determinant of \(D_*\) times \(\det H\) has log modulus within \(O_r(w)\) of the corner height \(v_r\).
Indeed the matrix of complementary minors of order \(N-r\), after multiplication by \(\det H\), is up to fixed signed coordinate changes the \(r\)-th exterior inverse times \(\det H\det L(x)\).
Its leading norm is between \(e^{v_r-w}\) and \(\binom Nr e^{v_r}\).
The next singular term has relative norm \(s_r/s_{r+1}\le e^{-an+6w}\) by (4).
The two leading determinant coordinates at \(j\) have moduli at least \(e^{-b^3}\).
Hence the principal complementary minor has the claimed lower bound, and the upper bound follows from the height.
This proves invertibility at \(z_*\), and all the corner heights \(v_r\) for one member differ by \(O_r(w)\) since their central deletion is unchanged.

With the base height use the scalar
\[
                          d_*=e^{-v_r}(\det H)\det D_* .
\]
On \(D^+\) we have
\[
  |d_*|,\quad \|d_* f\|,\quad\|d_*g_*\|\ \le e^{O_r(w)},\qquad
              \|d_* S(x)\|\le e^{-t+O_r(w)}\quad\text{at each corner},\qquad
                            |d_*(z_*)|\ge e^{-O_r(w)} .                 \tag{6}
\]
For the linear forms use coefficient norms.
Cramer's rule at corners uses minors of order \(N-r\), and the Schur entries use bordered minors of order \(N-r+1\), hence the last bound on \(S\) uses the minimum score and all the corner heights.
Taking corner differences gives the coefficient bounds.
All scaled entries in (6) at corners and the scaled linear coefficients are polynomial expressions of degree \(O(n)\) by the [bordered determinant formula](Yin_C_F0504_v1.md#heights).
No norm of the entire deleted inverse occurs.

<a id="separation"></a>
## Separating the two orientations at the specified point

All estimates through the second cube are at \(z_*\).
On the positive axes the flattened \(c\) and \(b^{\mathsf T}\) have minimum stretch at least \(1/(3n)\) by the disjoint supports.
Use the [sparse force argument](Yin_C_F0541_v2.md#use) for the corresponding first test in each orientation.
In particular, for any fixed \(r^2\) of those axes the determinant of the list of their value matrices at a site, viewed as \(r^2\) vectors in \(M_r\), is at least \(e^{-o(n)}\) in modulus except on an arbitrarily small fixed fraction of sites, for both \(F_i,G_i\).
This determinant is a nonzero homogeneous polynomial of degree \(r^2\) in the flattened block entries, also after transposing the matrices.
Likewise each individual value matrix has determinant at least \(e^{-o(n)}\) by the degree-\(r\) test.
Use the simultaneous fixed tests for the finitely many choices, with fractions so small that fewer than \(n/100\) sites in total are lost per member.
Call the other sites in \(\mathcal V\setminus\{j\}\) regular.
All upper bounds are \(e^{o(n)}\) by (6).
In particular the [rational coordinates \(I\)](Yin_C_F0541_v2.md#coordinates) of the matrix forms are defined with subexponential conditioning on each ordered sublist of positive axes of size \(m-l_0\), in the natural order.

Fix
\[
                   0<\delta<\min(a,\tau)/100,\qquad
                   \mathcal H=\{H'\subseteq[ m ]:|H'|=m-l_0\},
                   \qquad \alpha=1/(100|\mathcal H|).
\]
Here \([m]=\{1,\ldots,m\}\) indexes only positive axes.
Call a regular site close for a list \(H'\) if
\[
                \| I(F_i|_{H'})-I(G_i|_{H'})\|\le e^{-\delta n/2}.     \tag{7}
\]
The restrictions set all other variables, including \(x_0\), to zero.
For each \(H'\), the exterior subevent with at least \(\alpha n\) close sites has probability less than \(n^{-B_1-3}\) for large \(n\).

To prove this, if that probability bound fails, apply the successful cube lemma to this subevent of the original exterior product law with \(B=B_1+3\), a new fixed number \(m_2\) of axes such that \(\alpha 2^{m_2}/2>16\), and a sufficiently large fixed packet length \(k_2\).
Designate every marked edge of the exterior graph from a regular site.
The mark cut for every successful corner supplies the required positive fraction, since the deleted central site and the irregular sites leave at least \(0.9n\) vertices.
The lemma gives one star at a site \(k\ne j\) with all \(2^{m_2}\) exterior configurations in the subevent, and \(k\) regular at every configuration.
Here we need only existence of the remaining data.
At least \(\alpha n/2\) sites are close for \(H'\) on at least \(\alpha 2^{m_2}/2\) of the configurations, by counting incidences.
Any more than sixteen vertices of a binary cube have affine span of dimension at least five, since on an affine space of dimension \(d\) some \(d\) coordinate functions are jointly injective.
For each such site choose six affinely independent corners at which it is close.
By pigeonholing the ordered six corners there is a fixed choice with at least \(c n\) common sites, for fixed \(c>0\) depending only on \(m_2,\alpha\), also after removing \(j,k\) for large \(n\).

Index those six exterior configurations by \(s=0,\ldots,5\).
Their central deleted matrices have
\[
               D_s=D_0+\iota_k U_s+V_s\pi_k .
\]
Here \(U_s,V_s\) use the row and column differences of the secondary stars, so \(U_s=V_s^*\).
The stacked columns \([\iota_k,V_1,\ldots,V_5]\) have minimum stretch at least \(c'/n\) for a fixed \(c'>0\).
Indeed the secondary axis increments use disjoint nonempty supports with each block a scalar weight times \(I_r\), and the five difference vectors of corner indicators have full column rank in a fixed finite set of matrices.
The insertion at \(k\) has disjoint support from all increments.
The changes in \(D_s\) do not touch \(j\), so the forms \(b,c\) in (5) remain common, including on the sublist \(H'\).
All required support sizes are bounded by \(2k_1 m+2k_2m_2+3\) sites outside \(A\).

Apply the [five-change exclusion](Yin_C_F0541_v2.md#experiment) with exactly these \(D_s\), with \(b,c\) restricted to \(H'\) and with at most \(c/4\) for its exceptional fraction.
The dimension is at least \(21r^2\).
The forms at \(k\) are surjective at cost \(e^{o(n)}\) by regularity, and the response norms are \(e^{o(n)}\) by (6).
Both polynomial tests follow from the sparse force argument at exterior member zero and its zero primary corner.
For the first test use the \(r|H'|\) columns from the primary increments, and for the second use the \(6r\) columns just verified with the homogeneous degree in (4) of the exclusion.
Use the ordinary force test on all their residual supports.
Equation (7) gives the two-sided multiplications with error \(e^{-\delta n/2+o(n)}\) simultaneously on the common sites by the rational coordinate test.
This contradicts the exclusion.
It proves the probability bound for each list.

<a id="labels"></a>
## Ordering the exterior changes

Removing those close-site subevents leaves probability at least \(n^{-B_1-2}\).
Each remaining member has at least \(0.8n\) regular sites with (7) false on **every** list.
Use the following auxiliary labels at the specified point.
For each center and list, partition the real and imaginary coordinates of the invariant vectors into half-open cubes of side \(e^{-3\delta n/4}\) with a uniform random offset.
Independently assign two colors with equal probabilities to the cells needed by the finite family.
Use independent choices for the different lists and centers.
Say a site passes if it is regular, every \(I(F_i|_{H'})\) lies in a cell of the first color, every \(I(G_i|_{H'})\) in one of the second, and all these points are at distance at least \(e^{-\delta n}\) from their cell boundaries.
At the indicated \(0.8n\) sites the two cells for each list must differ, since their diameter is less than \(e^{-\delta n/2}\).
The probability of any boundary failure is \(o(1)\) by the ratio of the two scales and the fixed number of coordinates.
Thus the expected fraction passing is bounded below by a fixed positive number.
For some fixed sufficiently small \(s>0\), some choice of these labels gives probability at least \(n^{-B_1-3}\) of remaining members with at least \(sn\) passing centers, by averaging and the bound of one on a fraction.
The constant \(s\) can be fixed from \(r,m\) alone.

Apply the [ordered selection](Yin_C_F0523_v1.md#selection) on the exterior product with this \(s\), exponent \(B_1+5\), score the minimum \(t\), and binary label pass or fail at each center, requiring equal labels.
One can use the entire remaining event in this selection and restrict to the indicated members afterward.
Thus there is a member with at least \(2\theta n b_n\) ordered marks from passing centers to leaves across one bipartition, carrying two alternatives per mark in the event of score at least \(t\).
The alternatives pass at that center.
In particular for **each** list and each alternative, the distance between the base \(F_i\) invariant and the alternative \(G_i\) invariant is at least \(e^{-\delta n}\), and likewise exchanging \(F,G\).
This use of the labels imposes no conditioning on a successful random offset in the product law.

Require also the [marked graph observation theorem](Yin_C_F0522_v1.md#statement) for the exterior marks in both orientations, with \(d_{\rm obs}=r^2+1,\ A=6,\ \xi=\lambda=1/100\) and enlargement exponent \(\gamma\).
Take the fraction of marks in that test sufficiently small for the further fixed pigeonholing below.
The menu contains every difference on the common pool in (3) of the ordered selection after division by the distinguished weight, for both row and column orientations.
Its size per eligible pair is polynomial in \(n\), since the packet size is fixed, and the menu precedes the exterior marks.
One can union over bipartitions by the exponential failure bound there.
Thus the cost of the marked graph failures is negligible compared with the probability retained above, so one member can be chosen satisfying all requirements.

For clarity on the order of constants, \(m,l_0,\alpha,m_2,s\) depend just on \(r\).
The first probability exponent fixes the first cube and then \(B_1\), which suffices for the secondary cube and the ordered selection.
Their packet sizes are fixed before the observation theorem and the ordinary tests.
The fixed common fraction \(c\) in the pigeonholing of six corners determines the small fractions for the five-change test.
The observation theorem fixes the fractions \(\kappa,\eta>0\) used below for the directions and the scalar recovery.
All source counts, widths, degrees and site fractions, integer enlargements of them if necessary, can thus be included at the start without any growth with \(n\).
The selection uses each exterior graph on \(\mathcal V\setminus\{j\}\), with the original eligible cut estimates at the stipulated fixed fractions.
All the hypotheses on area and pointwise site tests concern members of events, without subtracting any polynomial probability cost for failure of such tests.

<a id="division"></a>
## Obtaining linear tests despite arbitrary inverse heights

Fix a selected comparison at center \(i\) with an alternative denoted by primes.
The only difference in the deleted matrix is \(\iota_i u_0+v_0\pi_i\), with row and column changes independent of the level, of polynomial norm and supported on the marked channels.
The linear forms \(b,c\) in (5) remain fixed.
For the moment work at a regular point where the needed inverses exist.
The inverse identity gives
\[
           S'(x)-S(x)
             = G'_i(x)\,u_0 f(x) +g_*'(x)v_0\, F_i(x)
                                  \quad\text{at every corner}.         \tag{8}
\]
Here primes always refer to the alternative, so \(g_*'\) is its row response.

Sample a point on the [annuli for \(D_1,D^+\)](Yin_C_F0492_v1.md#statement).
With probability \(1-o(1)\) the following hold for this comparison, uniformly in the data.

* Both \(|d_*|,|d_*'|\) are at least \(e^{-o(n)}\).
  The response forms are bounded by \(e^{o(n)}\), and both corner Schur matrices have norms at most \(e^{-t+o(n)}\), by (6) and ordering.
* The four forms \(F_i,G_i,F'_i,G'_i\) on each list have all the required basis and first-matrix bounds with cost \(e^{o(n)}\).
  Both cross distances of their invariants on each list are at least \(e^{-\delta n-o(n)}\).

Indeed apply (2) of the annulus estimate at the lower bounds at \(z_*\in D\subset D_1\) for the two scalar factors and the determinants of the **scaled** response matrices and bases.
For each cross distance take a coordinate difference furnishing the lower bound up to a fixed factor at \(z_*\).
Write it over a common denominator by the determinant formulas in the rational coordinates.
The invariants can be computed directly on the scaled matrices, since a common nonzero scalar does not change them.
All denominators are at least \(e^{-o(n)}\) at \(z_*\), and bounded above by \(e^{o(n)}\) throughout \(D^+\) by (6).
Thus the numerators have the required lower bound at \(z_*\).
Apply the same annulus estimate to them.
Only a bounded number of polynomial expressions of degree \(O(n)\) is involved for each comparison.
We do not require one sampled point to work for all comparisons.

At such a point view (8) on the full \(m+1\) coordinates.
By the [matrix corner reduction and kernel alternative](Yin_C_F0541_v2.md#argument) we may delete at most \(l_0\) positive axes so that (1) there holds, retaining \(x_0\).
Pad the deletion to \(l_0\), leaving some \(H'\in\mathcal H\).
The variables of that test are
\[
                       F=F_i,\quad G=G'_i,\quad
                       U=u_0 f,\quad V=g_*'v_0 .
\]
They satisfy all the size and surjectivity bounds, even using just the positive axes for surjectivity.
The two-sided multiplication alternative with error \(e^{-2\delta n+o(n)}\) would give invariant distance at most \(e^{-2\delta n+o(n)}\) on \(H'\), contradicting the cross distance.
Thus
\[
               \|(u_0 f)|_{\ker F_i}\|\le e^{-t/2+\delta n}            \tag{9}
\]
on the retained coordinate space.
For the other orientation use (8) with the two members exchanged and transpose the identity.
The small map to test is now \(v_0^{\mathsf T}g_*^{\mathsf T}\) on the kernel of \(G_i^{\mathsf T}\), up to a sign.
A two-sided multiplication relating \(F'_i{}^{\mathsf T}\) to \(G_i^{\mathsf T}\) would transpose back to one relating \(F'_i\) to \(G_i\) and violate the other cross distance.
This proves the second test, allowing a different list of deleted axes.

For the first test consider **all** choices of \(r^2\) retained positive axes together with axis zero.
Write \(J'\) for one such list of \(r^2+1\) coordinates, in order starting at zero.
Take as \(a_i(z)\) the signed vector of maximal minors of the \(r^2\)-by-\((r^2+1)\) matrix of the vectorized coefficients of \(d_* F_i\) on \(J'\).
This is a fixed expression in the base.
It annihilates that coefficient map, hence lies in the kernel in (9) wherever \(d_*\ne0\), extending by zero on unselected axes.
At the sampled point its norm is at most \(e^{o(n)}\), so
\[
                           \|u_0(d_* f)(a_i)\|\le e^{-t/2+\delta n+o(n)} .
\]
The left side uses a polynomial expression of degree \(O(n)\) in the generators, as does its transpose counterpart.
Since the number of deletion choices is fixed, some pair of deletion lists works on a subset of annulus probability bounded below by a fixed positive constant, simultaneously for every smaller \(J'\) of the respective retained axes.
By (1) of the annulus estimate the same bounds hold in supremum on \(D_1\), with a further \(o(n)\) in the exponent.
This step is uniform at arbitrarily large \(t\).

<a id="recovery"></a>
## Recovering the unforced response in both orientations

For each marked pair the two alternatives retain at least \(m-2l_0\) common positive axes for the first orientation.
Choose \(r^2\) of these together with zero, and similarly for the second orientation.
A fixed pair of choices applies to at least a fraction \(\binom m{r^2}^{-2}\) of the ordered marks, which specifies the earlier reduction of the fraction in the observation theorem.
Take these fixed lists.
Use a single column index \(b_0\) between one and \(r\) and put
\[
           Y_l=\big((d_* F_l^p)_{1,b_0}\big)_{p\in J'} .
\]
Here \(F_l^p\) denotes the coefficient at the primary axis \(p\), including the constant corner for \(p=0\).
Use zeros at unneeded sites.
Subtract the two bounds for \(u_0(d_* f)(a_i)\) and divide by the distinguished weight, losing a factor at most \(3n\).
The ordered differences with scalar weights \(d_{il}\) in the first \(r\) channels give
\[
     \sup_{D_1}\left|a_i^{\mathsf T}
          \left(Y_l+\sum_{v\ne l}\beta_v(d_{iv}/d_{il})Y_v\right)\right|
                                      \le e^{-t/2+2\delta n}.          \tag{10}
\]
The support off the distinguished leaf lies in one common pool of size at most \(n^{1/100}\).
This is a test with one direction per center across the selected pairs.
Use the column differences with reversed weights for the transpose.

We check the hypothesis on those directions throughout the relevant part of \(D\).
By (6) and submean at \(z_*\), up to relative area \(O_r(w/g)\) on \(D\) we have
\[
                           |d_*|\ge e^{-g/(100(r^2+1))}.
\]
Adjoin the missing central coordinates to form the \(r^2+1\) blocks of \(r\) columns each
\[
             Z^0=d_*\binom{I_r}{f^0},\qquad
             Z^p=d_*\binom{0}{f^p}\quad(p\in J',\ p>0).
\]
For \(L=L(0)\) the full residual of \(Z^0\) has norm at most \(e^{-t+O_r(w)}\).
For \(Z^p\) the residual away from \(j\) is \(-d_* c^p\) in the undeleted coordinates.
All residuals have the required bounded support, including \(j\).
The minimum stretch of the entire column list is at least \(|d_*|n^{-6}\) eventually.
Indeed the central coordinates bound the norm from below by \(|d_*|\) times the norm of the coefficients at zero.
Away from \(j\) the force of the other columns bounds the residual there from below by \(|d_*|/(3n)\) times their combined coefficient norm by disjointness.
Use the ordinary force bound to convert the latter to a norm bound with additional factor \(n^{-4}\).

Each unit functional on the \(a_i\)'s is a homogeneous polynomial of degree \(r^2\) on this block list, of coefficient norm at least one, since the distinct deleted columns in the determinant give disjoint monomials in the vectorized entries.
Orthonormalizing the entire padded list costs at most \((|d_*|n^{-6})^{-1}\) in inverse substitution before taking this fixed power, as in the [sparse force test](Yin_C_F0541_v2.md#use).
The isometry still has zero residual outside the source sites.
The polynomial estimate thus makes the functional larger than \(e^{-g/2}\) in modulus off fewer than \(\kappa n\) sites, using its fraction \(\kappa/2\), the displayed bound on \(|d_*|\) and \(e^{-b^3}\) for the normalized polynomial.
The marked observation theorem requires this precisely at the points retained for recovery, allowing the exceptional sites to vary with the functional.
The rank and determinant tests used in choosing the members at \(z_*\) need not hold on the whole disk.

By (6) the \(Y_l\)'s have sup norm at most \(e^g\) on \(D\).
The [marked observation theorem](Yin_C_F0522_v1.md#statement) therefore gives, outside relative area \(O(n^{-\rho})\) for some \(\rho>0\), \(O(n^{2/100})\) families of points, each with a fixed set of at least \(\eta n\) leaves and a fixed space of dimension at most \(n^{2/100}\).
All coordinates of \(Y_l\) on those leaves are approximated by this space to error \(e^{-t/2+2\delta n+10g}\) in Euclidean norm.
Use only the coordinate at zero and the [ordinary recovery estimate (2)](Yin_C_F0523_v1.md#statement), with the first channel and the full residual of the corresponding column of \(Z^0\).
This gives distance at most \(e^{-t/2+2\delta n+12g}\) from the common axes plus a space of dimension at most \(C n^{12/100}\) per family.
Taking the sum over families and the \(r\) column choices costs at most \(n^{3/20}\) additional dimensions eventually.
The transpose argument uses the columns of the padded \(d_*(g_*^p)^{\mathsf T}\), the forces \((b^p)^{\mathsf T}\) and the transpose at the zero corner, with its own recovery axes and the other fixed list.
The needed transposed forces have disjoint support and the same lower bound.
This step uses only the first force test of the two orientations.

At good points the distance of each unforced column to the leading \(r\)-plane in its orientation is at most \(e^{-t+u+O_r(w)}\) by its residual and \(s_{r+1}\).
This is at most \(e^{-t/2-an/2+O_r(w)}\) by (4).
Since the unforced matrix has minimum stretch at least \(|d_*|\), its projection onto the leading plane has minimum stretch at least \(|d_*|/2\) eventually there.
Every unit vector of that plane can therefore be lifted to a combination of unforced columns with coefficient norm at most \(2/|d_*|\).
The space estimates give both plane errors strictly below \(e^{-t/2+\tau n/2}\) with exponential slack, hence also for rational approximants of the extra spaces.
The discarded relative area is at most
\[
                   b^{-60}+\omega/10+O_r(w/g+n^{-\rho})<\omega .
\]
This contradicts failure at the minimum corner of the chosen exterior member and proves the \(n^{-6}\) probability estimate.

<a id="area"></a>
## One pair of spaces and the shortened residual

Integration in \(z_*\) gives expected relative area at most \(n^{-6}\) per disk for the event tested there.
By Markov at \(1/2\) and summation over \(O(n^{1/100})\) disks and all sizes, almost surely eventually no failing disk with all the other requirements has that event on more than half of its points.
On every eligible disk the good fraction and the polynomial tests on relative area \(1-\omega/10\) would give more than half, since all other requirements are disk or size tests.
Almost surely eventually the ordinary tests hold, and disks failing the required fraction of the polynomial site tests have total area \(o(1)\) by their area conclusion, bounded overlap and the fixed budget \(\omega\).
Thus the eligible disks have the two spaces except for the stated vanishing disk cost.

Take the sum of all the extra spaces in each orientation at cost \(O(n^{1/100+1/4})=o(n)\) per chart and retain the common recovery axes just once.
The remaining area cost is \(O(\omega)+o(1)\) on each fixed chart.
The replacement of \(t\) by \(\ell_r\) in (3) is absorbed by the available slack using (4) and the good-point comparison.
Countable stages exhausting the plane on regular charts, reducing the coordinate and area budgets to zero and proceeding sufficiently slowly on each path prove (3).
The finite base exclusions and the chart costs may be handled separately at each stage by omitting neighborhoods of arbitrarily small area and using a finite cover of the rest.

Enlarge both spaces by those of the [full projections from \(r+1\)](Yin_C_F0540_v1.md#ordinary).
In the absence of (2) its bound (4) gives
\[
            \log^+s_r^\downarrow(P L^{-1}\widetilde P^{\mathsf T})
                                               \le2an+3n/b^2 ,
\]
where \(P=1-\pi_V,\ \widetilde P=1-\pi_{\widetilde V}\).
When (2) holds drop the first \(r-1\) singular summands.
The term at \(r\) then has norm at most \(e^{2\tau n}\) by (3), and the sum of the remaining terms has norm at most \(h e^{n/b^2}+e^{O(b^2)}\), by the projection and tail estimates there with \(h=\lceil400q^2 b\rceil\).
Let \(a\downarrow0\) by countable stages with \(\tau=a/20\).
We obtain a vanishing normalized positive log at index \(r\) in area with both projections and retain the one-sided estimates beyond \(r\).

Return to the full inverse by the [auxiliary change and channel transfer](Yin_C_F0540_v1.md#projection), taking images by all channel matrix units in each of the two spaces and conjugating the transpose space as there.
The inverse restriction error of at most one and bounded channel factors on each compact region preserve the vanishing normalized log.
In the original coordinates we therefore have (11) there together with
\[
       n^{-1}\log^+s_r^\downarrow
         \big(\pi_{V^\perp}(M^{-1})_{O,O}\pi_{W^\perp}\big)\to0
\]
in area measure on every disk over the sheets.
Use the [single-size measurable choice](Yin_C_F0540_v1.md#measurable) with this third statistic included in the truncated maximum.
Both the existence and the continuity and measurability proof there remain valid, since this is another singular value under the same two projections.
For every further allowed enlargement the positive logs only decrease.
Now [the shorter comparison argument](Yin_C_F0540_v1.md#criterion) applies, bounding \(J_h-J_{r-1}\) by the earlier \(J_h-J_r\) and this one further logarithm, with the same passage from area to all disk norms.
It gives (1) and the asserted affine, summability and input-noise conclusions at the new cutoff.

## Current assessment

[Selected decision](#decision-twostars-reviewed)

## Assessment history

### Decision twostars-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:34 |
| status | open |
| reason | A second cube excludes simultaneous two-sided multiplications at many sites for ranks at least two. The resulting ordered comparisons would remove the last rank-sized group at half precision in both orientations. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shorter cutoff](#statement) | Both inclusions, all local norms, measurable spaces and affine criteria. |
| argument | [Disk failure](#argument) | Tests and budgets used at the specified point. |
| support | [Gap estimate](#gap) | All first \(r\) directions with no further internal separation. |
| support | [Central deletion](#central) | First cube, cofactor scales and matrix Schur bound. |
| support | [Second cube](#separation) | Common sites, independent changes, both sparse force lists and separation of the matrix forms. |
| support | [Ordering](#labels) | Finite partitions of the rational coordinates and alternatives with both cross distances. |
| support | [Linear tests](#division) | Homogeneous corner identities, annulus transfer and maximal minors. |
| support | [Unforced plane](#recovery) | Both orientations, partial observations, ordinary force bound and projection error. |
| support | [Area and criterion](#area) | Summability, projections and the two-sided cutoff. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified arrays and scope. |
| dependency | [Previous cutoff](Yin_C_F0540_v1.md#statement) | Notation and rank-one conclusion. |
| dependency | [Projection at larger indices](Yin_C_F0540_v1.md#ordinary) | Gapless estimate, ordinary inverse tail and larger singular indices. |
| dependency | [Grid](Yin_C_F0540_v1.md#columns) | Exterior heights on all sheets. |
| dependency | [Exposure](Yin_C_F0540_v1.md#stars) | Independent mark law with fixed correction. |
| dependency | [Projection transfer](Yin_C_F0540_v1.md#projection) | Original channel coordinates and auxiliary principal change. |
| dependency | [Measurable choice](Yin_C_F0540_v1.md#measurable) | Single-size selection by integrated singular values. |
| dependency | [Norm upgrade](Yin_C_F0540_v1.md#criterion) | All disk norms, summability and input-noise versions. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Size events, scalar centering and Taylor conventions. |
| dependency | [Ordinary tests](Yin_C_F0523_v1.md#statement) | Force bound and linear recovery of a column. |
| dependency | [Borel tests](Yin_C_F0523_v1.md#proof) | Available sites and measurable axes. |
| dependency | [Polynomial observations](Yin_C_F0539_v1.md#statement) | Determinants of local blocks and of vectorized coefficient lists. |
| dependency | [Observation measurability](Yin_C_F0539_v1.md#area) | Varying points and allowed ranges. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Product representation and ordered cuts. |
| dependency | [Successful cube](Yin_C_F0442_v1.md#statement) | Both successive cubes with designated marks. |
| dependency | [Bordered minors](Yin_C_F0504_v1.md#heights) | Degree and holomorphic extensions. |
| dependency | [Sparse forces](Yin_C_F0541_v2.md#use) | Primary and secondary forces with the separate transpose condition. |
| dependency | [Invariant coordinates](Yin_C_F0541_v2.md#coordinates) | Two-sided comparison at exponential scales. |
| dependency | [Five changes](Yin_C_F0541_v2.md#experiment) | Uniform exclusion for six common configurations. |
| dependency | [Kernel alternative](Yin_C_F0541_v2.md#argument) | Corner reduction and half precision. |
| dependency | [Ordered differences](Yin_C_F0523_v1.md#selection) | Common pool and alternatives at a score threshold. |
| dependency | [Graph observations](Yin_C_F0522_v1.md#statement) | Recovering all entries against a single direction per center. |
| dependency | [Annulus estimates](Yin_C_F0492_v1.md#statement) | Uniform lower tests and transfer back to the disk. |

### Decision twostars-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:40 |
| status | proved |
| reason | The independent review verifies the secondary cube, both force lists, both orientations of the ordered comparison, and the half-precision recovery. The residual cutoff is one below the least active rank if that rank is at least two. Both extra inclusions are required in this improvement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shorter cutoff](#statement) | Both inclusions, all local norms, measurable spaces and affine criteria. |
| argument | [Disk failure](#argument) | Tests and budgets used at the specified point. |
| support | [Gap estimate](#gap) | All first \(r\) directions with no further internal separation. |
| support | [Central deletion](#central) | First cube, cofactor scales and matrix Schur bound. |
| support | [Second cube](#separation) | Common sites, independent changes, both sparse force lists and separation of the matrix forms. |
| support | [Ordering](#labels) | Finite partitions of the rational coordinates and alternatives with both cross distances. |
| support | [Linear tests](#division) | Homogeneous corner identities, annulus transfer and maximal minors. |
| support | [Unforced plane](#recovery) | Both orientations, partial observations, ordinary force bound and projection error. |
| support | [Area and criterion](#area) | Summability, projections and the two-sided cutoff. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified arrays and scope. |
| dependency | [Previous cutoff](Yin_C_F0540_v1.md#statement) | Notation and rank-one conclusion. |
| dependency | [Projection at larger indices](Yin_C_F0540_v1.md#ordinary) | Gapless estimate, ordinary inverse tail and larger singular indices. |
| dependency | [Grid](Yin_C_F0540_v1.md#columns) | Exterior heights on all sheets. |
| dependency | [Exposure](Yin_C_F0540_v1.md#stars) | Independent mark law with fixed correction. |
| dependency | [Projection transfer](Yin_C_F0540_v1.md#projection) | Original channel coordinates and auxiliary principal change. |
| dependency | [Measurable choice](Yin_C_F0540_v1.md#measurable) | Single-size selection by integrated singular values. |
| dependency | [Norm upgrade](Yin_C_F0540_v1.md#criterion) | All disk norms, summability and input-noise versions. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Size events, scalar centering and Taylor conventions. |
| dependency | [Ordinary tests](Yin_C_F0523_v1.md#statement) | Force bound and linear recovery of a column. |
| dependency | [Borel tests](Yin_C_F0523_v1.md#proof) | Available sites and measurable axes. |
| dependency | [Polynomial observations](Yin_C_F0539_v1.md#statement) | Determinants of local blocks and of vectorized coefficient lists. |
| dependency | [Observation measurability](Yin_C_F0539_v1.md#area) | Varying points and allowed ranges. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Product representation and ordered cuts. |
| dependency | [Successful cube](Yin_C_F0442_v1.md#statement) | Both successive cubes with designated marks. |
| dependency | [Bordered minors](Yin_C_F0504_v1.md#heights) | Degree and holomorphic extensions. |
| dependency | [Sparse forces](Yin_C_F0541_v2.md#use) | Primary and secondary forces with the separate transpose condition. |
| dependency | [Invariant coordinates](Yin_C_F0541_v2.md#coordinates) | Two-sided comparison at exponential scales. |
| dependency | [Five changes](Yin_C_F0541_v2.md#experiment) | Uniform exclusion for six common configurations. |
| dependency | [Kernel alternative](Yin_C_F0541_v2.md#argument) | Corner reduction and half precision. |
| dependency | [Ordered differences](Yin_C_F0523_v1.md#selection) | Common pool and alternatives at a score threshold. |
| dependency | [Graph observations](Yin_C_F0522_v1.md#statement) | Recovering all entries against a single direction per center. |
| dependency | [Annulus estimates](Yin_C_F0492_v1.md#statement) | Uniform lower tests and transfer back to the disk. |
| review | [Independent review](../audits/reviews/Yin_R_F0545_v1.md#twostars) | Independent review of the two star changes, index removal at rank at least two and the affine criterion. |
