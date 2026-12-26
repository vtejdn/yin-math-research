---
author: Yin
---

# Removing the penultimate index at every separated noise rank

<a id="statement"></a>
## One fewer projected logarithm

Use the [strict comparison and ordinary conventions](Yin_C_F0540_v1.md#statement) for Hermitian Wigner triangular arrays under (L-off), (D-trunc) and arbitrary coupling across sizes.
Let \(r\ge3\) be the least active noise rank in a strict block \(M\) of channel order \(q\) over the fixed algebraic extension of \(\mathbb C(z)\).
Assume [separation from both types of compatible signed transpose](Yin_C_F0561_v1.md#statement), on a deterministic subsequence if desired.
Then the [shortened comparison](Yin_C_F0542_v1.md#statement) holds at cutoff \(r-2\), with both extra inclusions.
Specifically, almost surely there are level-independent ordinary spaces of total dimension \(o(n)\), selectable from the single-size data, such that for every allowed pair \(X,Y\) containing the omitted axes and these respective spaces, on field-invertible sizes,
\[
 \frac{\log|\det M|+J_{r-2}(C)}n-\beta_{X,Y}
                \longrightarrow q\,l(M(s)),\qquad
       C=\pi_{X^\perp}M^{-1}|_{Y^\perp},\qquad
       J_p(C)=\sum_{j=1}^p\log^+s_j^\downarrow(C) .                    \tag{1}
\]
The exterior degrees, prescribed minor term, scalar replacement and all-sheet local \(L^v,\ 1\le v<\infty\), conventions are the same.
In the [affine Brown criterion](Yin_C_F0510_v1.md#statement) one can thus use \(r-2\) in these blocks, and zero at [separated rank two](Yin_C_F0566_v1.md#statement) and [unrestricted rank one](Yin_C_F0560_v1.md#statement), with correspondingly adjusted constants.
This applies to the indicated exact and nonzero projective sizes and their summability criteria, also to deterministic positive input-noise sequences, using the perturbed data for any Taylor comparison as there.
For rank three it leaves one logarithm.
No conclusion on this last loss is assumed in the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

The argument will approximate all first \(r-1\) directions in both orientations using the same two rates with a product bound.
Testing an individual two by two minor would not justify choosing the rates simultaneously.

<a id="argument"></a>
<a id="rectangle"></a>
## A rectangular change in an order-two determinant

We first verify a variant of the [two-error estimate](Yin_C_F0565_v1.md#statement).
In its identity \(\Delta=YU+VF\) allow \(F,U\) of size \(r\) by two and \(Y,V\) of size two by \(r\), keeping the full section tests for this pair \((F,Y)\).
Use all \(2r\) entries of \(F\) in \(\mathcal W(F)\), and let bounded counts and constants depend also on fixed \(r\).
The conclusion for \(U\operatorname{adj} S\) and its transposed application are unchanged.

Indeed (6)–(12) of the [base construction and scales](Yin_C_F0565_v1.md#scales) there depend only on the two by two matrices.
In [determinant extrapolation](Yin_C_F0565_v1.md#extension) there are now \(8r\) possible further scalar forms.
The [control of differences](Yin_C_F0565_v1.md#control) still holds.
To bound \(U\) on \(\ker F\) one can no longer choose \(Y=I_2\).
Take \(x=z+J W\) with \(F(z)=Y(z)=0\), using the given section \(J\) for the value \((0,W)\).
The cross term with \(z\) gives \(W U(z)\), so choosing matrix units controls each entry of the specified column of \(U(z)\).
For the remaining terms use injectivity of the linear map on linear functions of two by \(r\) matrices
\[
                    T\longmapsto (W\mapsto W T(W)) ,
        \qquad T(W)\in\mathbb C^r .                                    \tag{2}
\]
Indeed write \(T(W)=T_1(w_1)+T_2(w_2)\) using the two rows.
The mixed part of row one of \(W T(W)\) gives \(w_1 T_2(w_2)\) for arbitrary rows, and row two similarly gives \(w_2 T_1(w_1)\).
Both maps vanish if the product polynomial vanishes.
In fixed dimensions (2) therefore has bounded inverse on its image.
Apply it to the column of \(U(J W)\) using the coefficient bound on \(\Delta(J W)\).
This gives exactly the two column bounds there with polynomial section costs.

The [normalization and three test arguments](Yin_C_F0565_v1.md#normalization) are unchanged.
In [polarization (17)–(19)](Yin_C_F0565_v1.md#polarization), the linear part with arbitrary \(W\) now gives the rectangular matrix
\(U'(z)\operatorname{adj} L(z)D=O_*(\lambda)\) of size \(r\) by two.
Here \(D\) is the order-two diagonal scale, \(U'\) denotes the normalized response, and all notation in this paragraph is from that calculation.
For each bounded \(W\) multiply the last equation first by \(W\), then by the bounded \(\operatorname{adj}(W U'(z))\).
At the three test arguments this gives
\[
                     |\det D\,\det(W U'(z))|\lesssim\lambda
\]
using \(\|\operatorname{adj} L(z)D\|\gtrsim|\det D|\).
This is exactly the quadratic determinant term from \(\det(D W U'(z))\), since the determinant concerns only the two by two product.
The fourth-degree term is still \(\det(D W\mathcal T(W))\), where \(\mathcal T(W)=U'(J W)\).
The same orthogonal line argument gives \(D W\mathcal T(W)=O_*(\sqrt\lambda)\) in coefficient norm.
Apply \(D^{-1}\) and (2) in each column to bound \(\mathcal T\) itself.
The [return to the original cubic quotient](Yin_C_F0565_v1.md#quotient) now works entrywise for the rectangular response.
All the notation \(\lesssim,O_*\) in this argument retains polynomial dependence on the cost \(K\) of the tests at fixed dimensions.

<a id="simultaneous"></a>
## Simultaneous estimates around one entry

Use \(r\)-square matrices \(S,S',F,Y,U,V\) on a fixed Boolean cube with
\[
                         S'-S=\Delta=YU+VF .
\]
The first two matrices have degree at most two and the other four are linear in the homogeneous variables.
Let \(\epsilon>0,\ |S_{11}(e_0)|=a\), with \(\epsilon\le a\).
Assume
\[
       \|S\|_\square\lesssim a,\qquad
              \|\wedge^2 S\|_\square,\ \|\wedge^2 S'\|_\square
                                                      \lesssim a\epsilon ,
\]
where the norms on exterior powers use the numerical matrices at each corner.
Use the [entry comparison (4)](Yin_C_F0565_v1.md#statement) for all linear functionals on the full \(r\)-square matrices, both on the entire cube and on every restriction where the conclusion is used.
Use the same bounds on \(F,Y\) and the two section conditions on their full \(2r^2\) entries.
In applying this assertion we specify below the constants entering the base bounds separately from the mixed comparison costs.
The right observations we seek are
\[
        U(x)H_j(S(x)),\qquad
          H_j(S)=S_{11} e_j-S_{1j}e_1,\qquad 2\le j\le r .              \tag{3}
\]
Use the transpose of \(S\) in the other orientation.
The product space for the right observation is \(\mathcal W(F)=\sum_{a',b'} F_{a'b'}V_2\) with every entry of \(F\) used.

By row and column additions at each evaluation eliminate the off-diagonal entries in the first column and first row of \(S(e_0)\), and make its pivot positive by multiplying the entire matrix by a unit scalar.
Use the same operations on every value of \(S'\).
The numeric additions and their inverses cost \(\lesssim1\).
In \(\Delta\) absorb the left change in \(Y,V\) and the right change in \(U,F\), preserving the full section tests up to these factors.
The changes are allowed to depend on the evaluation.
If the right change is \(T=I-e_1 h^{\mathsf T}\), \(h_1=0\), then
\[
                  T H_j(S T)=H_j(S)
\]
by direct substitution.
The left row additions leave the first row fixed, and the pivot phase gives only a unit multiple.
The identical calculation for the transpose uses the two opposite changes, absorbing the overall scalar on the left in each orientation.
Hence the original observations are the ones controlled, and the product spaces are unchanged.

In the resulting coordinates consider each pair of rows \(1,i\) and columns \(1,j\), \(i,j>1\).
The base value is diagonal with entries \(a,\nu_{ij}\), where \(|\nu_{ij}|\lesssim\epsilon\) by the minor bound.
Increase \(\epsilon\) by the necessary base cost to dominate all these moduli, if needed.
In the application the chosen \(\epsilon\) already dominates them and is smaller than \(a\).
If this increase would exceed \(a\), the direct column bound in the rectangular argument at cost \(\lesssim a\) suffices for both orientations with product \(\lesssim a\epsilon\).
Use the full-cube entry comparison for these transformed entries.
The selected order-two change has the indicated rectangular form with \(Y,V\) restricted to the two rows and \(U,F\) to the two columns.
Sections for the full arrays supply sections for these entries by assigning zeros to the other entries of the desired output.

Make the [pairing interpolation](Yin_C_F0565_v1.md#argument) common to all these order-two matrices as follows.
Take maximum-volume bases of the full \(r\)-square mixed and single coefficient lists, of sizes at most \(r^2\).
For each selected order-two pairing (7) and the next two identities in that proof still apply by restriction of these same matrices.
The coordinates on the full bases give bounded representations after restriction, even when the restricted bases are dependent.
Use the union of all their product factors for the first interpolation, and then the union again after the single and constant pairings for the final interpolation.
All the \(H_{cd},H'_{cd}\) there are now combinations of the **full** coefficient matrices using one set of scalar weights each.
The same proof therefore supplies one full matrix completion \(L_0\) with the restricted pairing estimate (6) there on every pair.
It uses only a bounded number of linear arguments depending on \(r\), since the remaining middle term needs at most \(r^2\) scalar linear forms.
Take these common arguments as \(\Lambda\).
Take the union of the bounded axis deletions in the base determinant extrapolations for all pairs and likewise the union of their second deletions at a comparison.
Denote by \(M_*,L_*\) bounds depending only on \(r\) for each deletion count and for the common rank.
All the choices at the base can be used after transposition.

On any restriction avoiding the first deletion let \(b_j,c_i\) be the quantities \(b,c\) in the scale formula (12) of the two-error estimate for the pair \(i,j\).
Indeed \(b_j\) uses only entry \(1j\) of the common completion and remainder in addition to \(\epsilon\), and \(c_i\) uses only \(i1\).
Let \(b=\max_j b_j,\ c=\max_i c_i\), and set
\[
          B_R=b\min(1,\sqrt{a\epsilon/(bc)}),\qquad
          B_L=c\min(1,\sqrt{a\epsilon/(bc)}).
\]
Thus \(B_R,B_L\lesssim a,\ B_R B_L\le a\epsilon\) with only the base data used to choose them.
For every \(j\), take a row \(i\) attaining \(c\).
The second column of the restricted adjugate in the rectangular estimate gives exactly (3) after multiplication by the restricted \(U\).
Its bound is at most \(C K^C a B_R\), because \(x\min(1,\sqrt{a\epsilon/(xc)})\) is increasing in \(x>0\).
The distance to the full \(\mathcal W(F)\) can only decrease.
For the transpose take a column attaining \(b\) for each row and use the same calculation.
This proves simultaneous bounds
\[
             \operatorname{dist}_\square(U H_j(S),\mathcal W(F))
                                       \lesssim a B_R\quad(2\le j\le r) \tag{4}
\]
on every restriction passing the two deletions and the section tests, with the analogous \(B_L\) assertion and the same base scales for the opposite orientation.
Only the second deletion may need to change.
The normalizing additions, the completion and the maximizing choices of \(i,j\) need not vary regularly with the spectral parameter.

<a id="disk"></a>
## Exterior heights at the penultimate index

Use the [ordinary complement, normalization and projections](Yin_C_F0562_v1.md#statement) with the rank \(r\) coefficient normalized to \(\operatorname{diag}(I_r,0)\), and let \(H,L\) be the changed omitted matrix and the ordinary Schur complement.
Write \(N=q|O|,\ s_1\le\cdots\le s_N\) for the singular order of \(L\), \(\ell_i=\log^-s_i\) and \(y_i,\tilde y_i\) for the paired right bases of \(L,L^{\mathsf T}\).
Use the [grid and disk tests](Yin_C_F0566_v1.md#argument) on a regular chart with tolerance \(\alpha>0\), area budget \(\omega>0\), and fixed arbitrarily small dimension allowances, now with heights \(v_{r-2},v_{r-1},v_r\).
For \(b=\log n,\ h=\lceil400 q^2 b\rceil\) impose the qualification
\[
            \|P|_{\operatorname{span}(y_1,\ldots,y_r)}\|
                       \le e^{-\ell_r+\alpha n},\qquad
             e^{\ell_i}\|P y_i\|\le e^{2n/b^2}\quad(r<i\le h),
                \qquad \ell_{h+1}=O(b^2)
\]
and its transpose version.
These follow off vanishing area by the same full projections and [tail](Yin_C_F0502_v1.md#statement), including Borel choices as there.
The one-sided projected sum in the inverse expansion from \(r\) on costs at most \(e^{\alpha n+o(n)}\).
Use the same enlarged disks \(D_1,D^+\), errors \(w=n^{1-1/1000},\ g_0=n/b^6\) and good height fraction.
Set
\[
     t=v_{r-1}-v_{r-2},\qquad u=v_r-v_{r-1},\qquad
                    t\ge 2u^++100\alpha n                              \tag{5}
\]
on the disks needing new estimates.
On good points the positive parts are within \(3w\) of \(\ell_{r-1},\ell_r\).
Our disk target is the product of the two projection norms on the two leading \((r-1)\)-planes bounded by \(e^{-t+20\alpha n}\).
Require this on the qualified good points off relative area \(\omega\), with the same common recovery axes and \(n^{1/4}\) additional dimensions per disk per orientation.
The planes in the target are unique on (5).
On all other disks, the product on the paired \((r-1)\)-st summand alone times \(s_{r-1}^{-1}\) is at most \(e^{102\alpha n+O(w)}\) by the initial projections.

Use the [same member tests and central exposure](Yin_C_F0566_v1.md#primary) for failure of the new target at a specified \(z_*\in D\).
In place of the two leading entries require the two leading exterior coordinates of order \(r-1\) at the designated center, using its first \(r-1\) channels.
They have modulus at least \(e^{-b^3}\) except on the required small fractions by the [separate polynomial estimate](Yin_C_F0539_v1.md#statement) since (5) gives the residual event.
Use the [full deletion estimate](Yin_C_F0563_v2.md#statement) at index \(r\).
The remaining width and degree tests use the fixed choices specified below.
A probability greater than \(n^{-6}\) together with these tests again leaves probability at least \(n^{-8}\) after freezing, with the original eligible and marked cuts.
The same central cube lemma then gives one central site at all \(2^{m'}\) corners, on an exterior event of probability at least \(n^{-12\cdot2^{m'}}\).
Use the notation of (6) in the separated rank-two proof with \(r\) central channels.

For every corner the common deleted determinant has log modulus at \(z_*\), after multiplication by \(\det H\), within \(O_r(w)\) of \(v_r^x\).
It also bounds \(v_{r-1}^x\) from above up to that error by the full product estimate.
With one border, the maximum absolute entry of \(S(x)\) times this same absolute scaled determinant has logarithm within \(O_r(w)\) of \(v_{r-1}^x\).
Indeed the leading term of the complementary \((r-1)\)-minor matrix dominates the remaining terms at the designated principal coordinate by the exterior lower bound and \(s_{r-1}/s_r\le e^{-100\alpha n+O(w)}\).
With two borders the largest absolute order-two minor of \(S(x)\) times the scaled determinant is bounded above by \(\exp(v_{r-2}^x)\).
Each of these Schur minor identities follows by retaining just the specified rows and columns around the deletion.

Use a scalar entry of \(S\) of largest maximum over the initial cube.
The degree-two sign monomial estimate and grouping of the primary proof give \(m\) axes and a comparable norm at every retained corner.
For the entry use its own maximum as the scale, with no change in the fraction \(1/(8d_2)\) in that argument.
Choose a base maximizing \(v_{r-2}^x\) on this cube.
Fix the grouping, the base and the position of an entry of largest modulus at the base at \(z_*\) by finite pigeonholing in the exterior event.
Permute the central rows and columns in the algebraic formulas to put this entry at position \(11\), keeping the actual coordinates of the channel frames at exterior sites.
Such permutations just permute the central inputs in \(f\) and outputs in \(g\).
In (3) the \(e_j\) on the input side is in the corresponding permuted basis, and similarly for the transpose.
There remains probability at least \(n^{-12\cdot2^{m'}-1}\).
We have
\[
     v_r^x=v_r+O_r(w),\qquad v_{r-1}^x=v_{r-1}+O_r(w),\qquad
                                     v_{r-2}^x\le v_{r-2}.
\]
Putting \(d_*=e^{-v_r}\det H\det D_*\), this gives precisely the [scaled bounds](Yin_C_F0566_v1.md#primary) (8) with the following changes,
\[
   e^{t+u}\|d_* \wedge^2 S\|_\square\le e^{O_r(w)}\text{ on }D^+,\qquad
         e^u |d_* S_{11}(e_0)|\ge e^{-O_r(w)}\text{ at }z_* .           \tag{6}
\]
The remaining bounds on \(d_*,d_* f,d_*g,e^u d_*S\) hold by the same complementary minors and single differences.
The upper bounds are uniform on the larger disk and all scaled entries and minors are polynomials of degree \(O(n)\) in the fixed field generators.

<a id="members"></a>
## Activating all the order-two comparisons on one exterior member

Use the [single direction proof](Yin_C_F0566_v1.md#directions) with \(r^2\) forms in \(F\) and \(p=6r^2+3\) positive axes.
Its bounded-rank argument uses \(2\cdot 3\) coordinates for each form and three further axes to separate a prescribed nonzero Boolean cubic.
It gives a homogeneous polynomial \(A(F)\) of fixed degree annihilating the full product space \(\mathcal W(F)\), on which every unit functional has a fixed positive lower bound in coefficient norm.
Use \(d_0=\dim V_3\) on those \(p\) axes for the observation dimension.

In the [choices for common restrictions](Yin_C_F0566_v1.md#choices) use the bounds \(M_*,L_*\) above.
Take \(k\) large enough for \(L_*+2r^2\) directions, for \(4r^2+1\) axes and for the [corner comparison](Yin_C_F0564_v1.md#statement) for all \(r^2\) entries of \(S\) of weight two.
Use \(k\) also large enough for its \(p\)-subset covering argument, taking \(l_*\) with \(0.9^{l_*}<1/4\).
Take \(m\) sufficiently large for that covering, \(2k M_*/m<1/20\), and the list of all order-two minors of weight four on the whole cube, using at least \(4\binom r2^2+8r^2\cdot4\) axes for the latter.
Then choose \(m'\) and the original packet length as in the primary argument.
The source counts, exterior packet exponents, mark fractions allowing division by \(\binom mp\), menus and two original recovery tests are fixed in the same order as in that proof, with these widths.
One may take smaller site and area fractions for the finite lists of observed columns.

Use the [annulus measure and two median choices](Yin_C_F0566_v1.md#parameters), including the stipulated 0.99 member mass for the joint polynomial estimates.
At good parameters the scalar \(a=|S_{11}(e_0)|=e^{-u+o(n)}\) has the requisite lower bound by (6) and annulus sampling.
We have \(\|S\|_\square\le a e^{o(n)}\) and \(\|\wedge^2 S\|_\square\le e^{-t-u+o(n)}\).
One can take \(\epsilon=e^{-t+10g_0}\) here.
Indeed the lower bound \(e^{-g_0}\) on \(e^u|d_* S_{11}(e_0)|\) controls all the ratios of the order-two minors at the base to the pivot.
The preliminary eliminations cost at most \(e^{O(g_0)}\) by (6) and the scaled entry bounds, and the remaining base entries are precisely those ratios.
By (5) we have \(\epsilon<a\).
Thus the two common bounds in (4) satisfy (10) of that median argument, with \(u\ge-O_r(w)\).
They give thresholds \(m_R,m_L\le t\), each at least \(-o(n)\), with \(m_R+m_L\ge t-o(n)\).

In the [mixed selection](Yin_C_F0566_v1.md#mixed) use the entry and minor lists just specified, including the entry lists on all \(k\)-subsets.
Use mixed determinants on every \(2r^2\) positive axes and on \(2r^2\) orthonormal directions in the kernel of the common \(\Lambda\) on each eligible \(k\)-subset.
The joint frame lists have width \(r(m+1)\), and their disjoint forces and central coordinate give minimum stretch at least \(n^{-6}\) eventually, including after the central permutations.
Thus the same diagonal lower bounds hold, by the joint site test and the coefficient norms of the formal polynomials.
The two tests of different members have bounded rank on a fiber before imposing their mixed lower bounds, since only fixed lists and pointwise finite-dimensional data are used.
The [positive parameter mass rule](Yin_C_F0566_v1.md#packets) supplies the indicated estimates on each comparison at cost \(e^{C\xi n+o(n)}\) for arbitrarily small fixed \(\xi>0\).
The two disjoint sections exist also after any one axis is removed by the count \(4r^2+1\).
This supplies (4)'s tests before and after the pivot additions, with the cost of the additions absorbed.
The two estimates at one member use parameter sets which may be different, as in the original medians.

Use the [common list and annulus conclusion](Yin_C_F0566_v1.md#transfer) with these changes.
Specifically, at least \(0.4\) of the \(k\)-subsets at each passing parameter satisfy all the conditions for the indicated orientation, including its numerical threshold and both deletions.
The second deletion was taken for **all** the pairs around \(11\).
Thus at least \(1/4\) of the subsets work on a parameter set of uniformly positive mass for each alternative by averaging, and their covered \(p\)-subsets allow a common choice for two alternatives.
After pigeonholing over \(p\)-subsets the actual right observations at each alternative satisfy on its own positive parameter mass
\[
        \operatorname{dist}_\square\big(u_0 f H_j(S),\mathcal W(F_i)\big)
                              \le e^{-u-m_R+\alpha n}\quad(2\le j\le r).
\]
Here \(i\) is the exterior center, \(F_i=\pi_i f\), and \(u_0\) the actual row difference, by the two-star identity.
Choose \(\xi\) sufficiently small for the fixed dimensions before the packet argument.
Use the corresponding transposed observations with the actual reversed weights, \(G_i^{\mathsf T}\) and \(m_L\).
This conclusion uses only the original entries on the common \(p\)-subsets.

<a id="recovery"></a>
## Recovering the entire leading plane

Use the [cubic recovery proof](Yin_C_F0566_v1.md#recovery).
In this step write \(j\) for the column label in (3), independently of the primary site.
At a leaf \(l\) the observed data are the Boolean coefficients through degree three of
\[
                        [e^u (d_*F_l) H_j(d_* S)]_1
                                  \qquad(2\le j\le r).
\]
Use the direction \(A(d_*F_i)\) independent of \(j\).
The scaled data have suprema \(e^{O_r(w)}\) by (6) and fixed dimension.
They are polynomial in the fixed field generators of degree \(O(n)\).
In particular no choice from the numerical elimination of a first column or row has entered these formulas.
The weighted sum paired against \(A(d_*F_i)\) has modulus at most \(e^{-m_R+\alpha n+O_r(w)}\) on the indicated mass for each alternative by (4) and homogeneity.
Apply [annulus transfer](Yin_C_F0492_v1.md#statement) for each mark and each alternative to the same functions on the common axes, subtract and divide by the distinguished weight, at cost at most \(3n\).
As in that recovery the graph test has exponent \(m_R-2\alpha n\).
The direction hypothesis follows by the [separate polynomial estimate](Yin_C_F0539_v1.md#statement) for the \(r(p+1)\) columns on this list, using the bound \(|d_*|n^{-6}\) on their minimum stretch and the submean estimate on \(d_*\).
These use the original fixed source tests of the [two orientations](Yin_C_F0523_v1.md#statement).
For \(m_R\le4\alpha n\) use the trivial projection bound instead.

For the other values of \(m_R\), apply the [marked observation theorem](Yin_C_F0522_v1.md#statement) and the original recovery simultaneously at the finitely many column choices by taking the sum of spaces.
The zero coefficients are the observations of
\[
                Z_j=e^u d_*\binom{I_r}{f^0} H_j(d_*S(e_0)),
                              \qquad 2\le j\le r .
\]
These columns together have minimum stretch at least \(e^{-g_0}\) on \(D\) off relative area \(O_r(w/g_0)\), using only rows two through \(r\) of the central block and submean on \(e^u d_*^2 S_{11}(e_0)\).
The pivot lower bound is the one in (6).
The residual \(LZ_j\) is supported on the central block and has entries equal up to sign to \(e^u d_*^2\) times the order-two minors of \(S(e_0)\) on columns \(1,j\) and rows \(1,i\), or zero in row one.
Their norms are at most \(e^{-t+O_r(w)}\) by (6).
As in the cited recovery, the bounds on the observed coordinates therefore give
\[
                             \|P Z\|\le e^{-m_R+2\alpha n+O(g_0)}
\]
for the matrix \(Z\) of all the columns, including at most \(n^{1/4}\) additional dimensions per disk.
Here there are \(O(n^{2/100})\) families of points for each column with residual observation error at most \(e^{-m_R+2\alpha n+10g_0}\) on their respective leaf sets, and cost \(O(n^{12/100})\) dimensions per family.
Taking the intersection of the good sets and adding all the spaces for the fixed number of columns preserves the final dimension allowance.

On good points the component of \(Z\) off the leading \((r-1)\)-plane has norm at most \(e^{-t+u^++O_r(w)}\), by the residual and \(s_r\).
Thus the component in the plane has minimum stretch at least \(e^{-g_0}/2\) by (5).
On qualified points the projected component from index \(r\) on has norm at most \(e^{-t+\alpha n+o(n)}\), using the initial one-sided estimates on the residual.
The projection norm on the entire leading plane is consequently at most \(e^{-m_R+5\alpha n}\).
For the transpose use the primary output basis and \(H_j(d_* S^{\mathsf T})\) at the same pivot.
The same reasoning bounds the other projection norm by \(e^{-m_L+5\alpha n}\).
Their product meets the disk test with slack at the base.
The relative losses on qualified good points are at most \(\omega/5+O_r(n^{-\rho}+w/g_0)\) for some fixed \(\rho>0\), by the original simultaneous fraction choices and the finitely many submean and observation tests.
This contradicts failure at every corner, and proves the same \(n^{-6}\) probability bound for failure together with the member hypotheses at the specified point.

<a id="area"></a>
## The shortened comparison

Apply the [integration proof](Yin_C_F0566_v1.md#area) including its annulus average and the simultaneous sheet conventions.
The added tests have only fixed widths and degrees, all chosen before taking the large size limit.
Thus off disks of vanishing total area the product test holds with its indicated relative loss.
The sum of extra spaces over disks has dimension \(o(n)\) since there are \(O(n^{1/100})\) disks.
Retain the initial projections and common axes only once per chart.
Drop the first \(r-2\) paired singular summands in \(P L^{-1}\widetilde P^{\mathsf T}\).
The next summand has norm at most \(e^{20\alpha n+O(w)}\) on (5), and at most \(e^{102\alpha n+O(w)}\) off (5).
The remaining sum costs at most \(e^{\alpha n+o(n)}\).
The discarded summands have rank at most \(r-2\).
Consequently the normalized positive log at decreasing index \(r-1\) is at most \(103\alpha+o(1)\) off area \(O(\omega)+o(1)\) on a fixed chart.
Send the allowances to zero on a countable exhaustion as there.

Return to the true inverse by the [principal approximation and channel transfer](Yin_C_F0540_v1.md#projection), retaining the two leading-space inclusions of the comparison at \(r-1\).
We obtain a vanishing normalized positive log in area at index \(r-1\) with both projections.
For the [single-size measurable choice](Yin_C_F0540_v1.md#measurable) include this additional two-sided statistic with factor \(1/n\) in the truncated maximum, retaining all original terms with their weights.
This has the same continuity in the projection variables and the same countable approximation by rational subspaces.
Further enlargements only decrease this singular value.
The [exterior estimate](Yin_C_F0508_v1.md#statement) and the [fixed exponent criterion](Yin_C_F0506_v1.md#limit) apply to the difference of the two consecutive sums of logarithms, giving the new term divided by \(n\) tending to zero in all stated norms.
Subtracting it in the comparison at \(r-1\) gives (1).

In the affine application the usual sum and centering argument now applies with these replacements.
For arbitrary couplings, the single-size choices allow the same equivalence to summability by using independent sizes for necessity and the first Borel–Cantelli lemma for sufficiency.
The separation persists after any deterministic sequence of positive normalized Gaussian perturbations by the [convex combination of phase distances](Yin_C_F0566_v1.md#assembly).
This proves all the stated uses.

## Current assessment

[Selected decision](#decision-index-reviewed)

## Assessment history

### Decision index-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:55 |
| status | open |
| reason | The simultaneous estimates at all pairs of rows and columns around one pivot and the new determinant cutoff await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Penultimate cutoff](#statement) | All ranks at least three, both spaces and affine consequences under separation. |
| argument | [Rectangular responses](#argument) | Whole proof including the rectangular variant and its application. |
| support | [One pivot](#simultaneous) | Common completion, restricted pairs and one pair of rates. |
| support | [Exterior indices](#disk) | Initial projections, cube, common deletion and heights. |
| support | [Ordered changes](#members) | All entry and exterior lists and sections in one pair. |
| support | [Leading frame](#recovery) | Actual cubic observations and projection of the two planes. |
| support | [Area](#area) | Summation, transfer and cutoff in all local norms. |
| dependency | [strict comparison and ordinary conventions](Yin_C_F0540_v1.md#statement) | Strict conventions, tests and single-size choices. |
| dependency | [separation from both types of compatible signed transpose](Yin_C_F0561_v1.md#statement) | Sign separation and joint observation. |
| dependency | [shortened comparison](Yin_C_F0542_v1.md#statement) | Previous residual with both inclusions. |
| dependency | [affine Brown criterion](Yin_C_F0510_v1.md#statement) | Event, summability and Taylor criteria. |
| dependency | [separated rank two](Yin_C_F0566_v1.md#statement) | Rank-two alternative. |
| dependency | [unrestricted rank one](Yin_C_F0560_v1.md#statement) | Rank-one alternative. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar problem. |
| dependency | [entry comparison (4)](Yin_C_F0565_v1.md#statement) | Order-two error estimate and tests. |
| dependency | [base construction and scales](Yin_C_F0565_v1.md#scales) | Two angular maxima and product. |
| dependency | [determinant extrapolation](Yin_C_F0565_v1.md#extension) | Bounded determinant extrapolation. |
| dependency | [control of differences](Yin_C_F0565_v1.md#control) | Column estimate on a kernel. |
| dependency | [normalization and three test arguments](Yin_C_F0565_v1.md#normalization) | Normalized arguments and the orthogonal line. |
| dependency | [polarization (17)–(19)](Yin_C_F0565_v1.md#polarization) | Expansion against the section. |
| dependency | [return to the original cubic quotient](Yin_C_F0565_v1.md#quotient) | Quotient and transposed statement. |
| dependency | [pairing interpolation](Yin_C_F0565_v1.md#argument) | Original pairing tables, now used together on every minor. |
| dependency | [ordinary complement, normalization and projections](Yin_C_F0562_v1.md#statement) | Full one-sided estimates from the rank index. |
| dependency | [grid and disk tests](Yin_C_F0566_v1.md#argument) | Grid, qualified points and disk requirements. |
| dependency | [tail](Yin_C_F0502_v1.md#statement) | Tail and ordinary errors. |
| dependency | [scaled bounds](Yin_C_F0566_v1.md#primary) | Exposure, fixed point selection and grouped cube. |
| dependency | [separate polynomial estimate](Yin_C_F0539_v1.md#statement) | Separate frames in both orientations. |
| dependency | [full deletion estimate](Yin_C_F0563_v2.md#statement) | Principal bound at the marked rank. |
| dependency | [single direction proof](Yin_C_F0566_v1.md#directions) | Single polynomial row for Boolean observations. |
| dependency | [choices for common restrictions](Yin_C_F0566_v1.md#choices) | Common sublists and thresholds. |
| dependency | [corner comparison](Yin_C_F0564_v1.md#statement) | List counts and simultaneous scalar comparison. |
| dependency | [annulus measure and two median choices](Yin_C_F0566_v1.md#parameters) | Parameter choices and medians. |
| dependency | [mixed selection](Yin_C_F0566_v1.md#mixed) | One pair supporting all needed comparisons. |
| dependency | [positive parameter mass rule](Yin_C_F0566_v1.md#packets) | Passing tests on positive measure. |
| dependency | [common list and annulus conclusion](Yin_C_F0566_v1.md#transfer) | Restriction to common lists. |
| dependency | [cubic recovery proof](Yin_C_F0566_v1.md#recovery) | Weighted cubic observations. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Transfer of actual observations. |
| dependency | [two orientations](Yin_C_F0523_v1.md#statement) | Both force lists and recovery spaces. |
| dependency | [marked observation theorem](Yin_C_F0522_v1.md#statement) | Uniform tests for each fixed coordinate choice. |
| dependency | [integration proof](Yin_C_F0566_v1.md#area) | Integrating disk and annulus hypotheses. |
| dependency | [principal approximation and channel transfer](Yin_C_F0540_v1.md#projection) | Perturbation of omitted coordinates and transfer. |
| dependency | [single-size measurable choice](Yin_C_F0540_v1.md#measurable) | Retaining all preceding weighted statistics. |
| dependency | [exterior estimate](Yin_C_F0508_v1.md#statement) | Consecutive singular sums and degree hypotheses. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade from area to local powers. |
| dependency | [convex combination of phase distances](Yin_C_F0566_v1.md#assembly) | Persistence under deterministic noise. |

### Decision index-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:03 |
| status | proved |
| reason | The rectangular estimate uses a common quadratic completion for all rows and columns. The two maximal scales give simultaneous rates and the recovered columns span the required plane after projection to its leading directions. Independent review confirms the disk, transfer and summability steps with both inclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Penultimate cutoff](#statement) | All ranks at least three, both spaces and affine consequences under separation. |
| argument | [Rectangular responses](#argument) | Whole proof including the rectangular variant and its application. |
| support | [One pivot](#simultaneous) | Common completion, restricted pairs and one pair of rates. |
| support | [Exterior indices](#disk) | Initial projections, cube, common deletion and heights. |
| support | [Ordered changes](#members) | All entry and exterior lists and sections in one pair. |
| support | [Leading frame](#recovery) | Actual cubic observations and projection of the two planes. |
| support | [Area](#area) | Summation, transfer and cutoff in all local norms. |
| dependency | [strict comparison and ordinary conventions](Yin_C_F0540_v1.md#statement) | Strict conventions, tests and single-size choices. |
| dependency | [separation from both types of compatible signed transpose](Yin_C_F0561_v1.md#statement) | Sign separation and joint observation. |
| dependency | [shortened comparison](Yin_C_F0542_v1.md#statement) | Previous residual with both inclusions. |
| dependency | [affine Brown criterion](Yin_C_F0510_v1.md#statement) | Event, summability and Taylor criteria. |
| dependency | [separated rank two](Yin_C_F0566_v1.md#statement) | Rank-two alternative. |
| dependency | [unrestricted rank one](Yin_C_F0560_v1.md#statement) | Rank-one alternative. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar problem. |
| dependency | [entry comparison (4)](Yin_C_F0565_v1.md#statement) | Order-two error estimate and tests. |
| dependency | [base construction and scales](Yin_C_F0565_v1.md#scales) | Two angular maxima and product. |
| dependency | [determinant extrapolation](Yin_C_F0565_v1.md#extension) | Bounded determinant extrapolation. |
| dependency | [control of differences](Yin_C_F0565_v1.md#control) | Column estimate on a kernel. |
| dependency | [normalization and three test arguments](Yin_C_F0565_v1.md#normalization) | Normalized arguments and the orthogonal line. |
| dependency | [polarization (17)–(19)](Yin_C_F0565_v1.md#polarization) | Expansion against the section. |
| dependency | [return to the original cubic quotient](Yin_C_F0565_v1.md#quotient) | Quotient and transposed statement. |
| dependency | [pairing interpolation](Yin_C_F0565_v1.md#argument) | Original pairing tables, now used together on every minor. |
| dependency | [ordinary complement, normalization and projections](Yin_C_F0562_v1.md#statement) | Full one-sided estimates from the rank index. |
| dependency | [grid and disk tests](Yin_C_F0566_v1.md#argument) | Grid, qualified points and disk requirements. |
| dependency | [tail](Yin_C_F0502_v1.md#statement) | Tail and ordinary errors. |
| dependency | [scaled bounds](Yin_C_F0566_v1.md#primary) | Exposure, fixed point selection and grouped cube. |
| dependency | [separate polynomial estimate](Yin_C_F0539_v1.md#statement) | Separate frames in both orientations. |
| dependency | [full deletion estimate](Yin_C_F0563_v2.md#statement) | Principal bound at the marked rank. |
| dependency | [single direction proof](Yin_C_F0566_v1.md#directions) | Single polynomial row for Boolean observations. |
| dependency | [choices for common restrictions](Yin_C_F0566_v1.md#choices) | Common sublists and thresholds. |
| dependency | [corner comparison](Yin_C_F0564_v1.md#statement) | List counts and simultaneous scalar comparison. |
| dependency | [annulus measure and two median choices](Yin_C_F0566_v1.md#parameters) | Parameter choices and medians. |
| dependency | [mixed selection](Yin_C_F0566_v1.md#mixed) | One pair supporting all needed comparisons. |
| dependency | [positive parameter mass rule](Yin_C_F0566_v1.md#packets) | Passing tests on positive measure. |
| dependency | [common list and annulus conclusion](Yin_C_F0566_v1.md#transfer) | Restriction to common lists. |
| dependency | [cubic recovery proof](Yin_C_F0566_v1.md#recovery) | Weighted cubic observations. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Transfer of actual observations. |
| dependency | [two orientations](Yin_C_F0523_v1.md#statement) | Both force lists and recovery spaces. |
| dependency | [marked observation theorem](Yin_C_F0522_v1.md#statement) | Uniform tests for each fixed coordinate choice. |
| dependency | [integration proof](Yin_C_F0566_v1.md#area) | Integrating disk and annulus hypotheses. |
| dependency | [principal approximation and channel transfer](Yin_C_F0540_v1.md#projection) | Perturbation of omitted coordinates and transfer. |
| dependency | [single-size measurable choice](Yin_C_F0540_v1.md#measurable) | Retaining all preceding weighted statistics. |
| dependency | [exterior estimate](Yin_C_F0508_v1.md#statement) | Consecutive singular sums and degree hypotheses. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade from area to local powers. |
| dependency | [convex combination of phase distances](Yin_C_F0566_v1.md#assembly) | Persistence under deterministic noise. |
| review | [Independent review](../audits/reviews/Yin_R_F0571_v1.md#finding) | Independent review of the cutoff at r minus two for separated strict blocks of least active rank at least three. |
