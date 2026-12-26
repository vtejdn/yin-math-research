---
author: Yin
---

# All small singular directions in separated and exactly symmetric blocks

<a id="statement"></a>
## Centered determinant comparison at every noise rank

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc) in an arbitrary coupling across sizes.
Let
\[
                        M=I_n\otimes A_0+\sum_{j=1}^g W_j\otimes A_j
\]
be strictly expanding of channel order \(q\) over the fixed algebraic extension of \(\mathbb C(z)\).
Keep the active colors \(A_j\ne0,\ j\ge1\), and mark one of least rank \(r\ge1\).
We prove the comparison under either of the following hypotheses.

* Use [separation from both types of compatible signed transpose](Yin_C_F0561_v1.md#statement), on a deterministic subsequence if desired.
  This includes the case with no compatible signed transpose.
* Use the [exact symmetric ordinary setting](Yin_C_F0567_v1.md#statement).
  In fixed channel coordinates the marked coefficient is \(\operatorname{diag}(B,0)\), with \(B\) invertible of order \(r\), and the marked input has the indicated exact reflection sign in site coordinates.
  Impose \(L^{\mathsf T}=L\) on the ordinary Schur complement over the field, including the scalar principal change used for [approximation of the true inverse](Yin_C_F0509_v1.md#ordinary).
  This condition may be imposed on the realized sizes.
  In particular it holds for a symmetric full pencil in these coordinates.

Then almost surely on the indicated sizes where \(M\) is invertible over the field, there are real \(c_n\) common to all disks and sheets such that
\[
              \frac1n\log|\det M|-c_n \longrightarrow q\,l(M(s)) .      \tag{1}
\]
Here \(s\) is a free standard semicircular tuple and \(l\) is the free logarithmic determinant with normalized channel trace.
Convergence holds in every finite local \(L^v,\ v\ge1\), in planar area with maximum absolute error over the sheets.
The ordinary principal approximation uses the usual choice ensuring the requisite field inverses on the sizes of interest almost surely eventually.
The proof gives the full one-sided projection bound at **every** fixed index \(1\le a\le r\) on the corresponding ordinary sizes.

Thus these blocks have zero cutoff in the [affine Brown criterion](Yin_C_F0510_v1.md#statement).
In particular, for a matrix polynomial whose nonconstant noisy strict numerator blocks all satisfy the separated hypothesis, the empirical measures converge weakly almost surely to the free Brown measure, with the corresponding centered local potential limits.
We give the precise realization use below.
The [full planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) also permits approximate signed alignment and arbitrary diagonal errors, which are outside the two hypotheses in general.

<a id="argument"></a>
## Descending through the singular indices

In the separated case normalize the marked coefficient by fixed channel changes to \(\operatorname{diag}(I_r,0)\), writing \(B=I_r\).
As in the [normalization of the disk test](Yin_C_F0562_v1.md#disk), the signed transpose test is invariant, and the factors in the two determinants cancel.
In the symmetric case stay in the indicated coordinates.
Exclude finitely many base points at each fixed stage, including any needed for boundedness of \(B,B^{-1}\) on the compact charts.

Use the [ordinary projection setup](Yin_C_F0540_v1.md#ordinary) with ordinary sites \(O\), omitted set \(T_0\), changed omitted matrix \(H\), Schur complement \(L\) of order \(N=q|O|\) and
\[
       b=\log n,\quad h=\lceil400 q^2 b\rceil,\quad
          L^{-1}=\sum_{i=1}^{N}s_i^{-1} y_i\widetilde y_i^{\mathsf T},
                  \quad s_1\le\cdots\le s_N,\qquad \ell_i=\log^-s_i .
\]
These are paired right singular bases for \(L,L^{\mathsf T}\), selected Borel.
For the ordinary estimates use the prescribed scalar principal change on sizes with \(H,L\) invertible over the field.
For every \(\delta>0\) and arbitrarily small fixed dimension allowance as a fraction of \(n\), we claim that almost surely there are level-independent ordinary removed spaces within the allowance, with complementary projections \(P,\widetilde P\), such that
\[
 \max\left(\|P|_{\operatorname{span}(y_1,\ldots,y_a)}\|,
    \|\widetilde P|_{\operatorname{span}(\widetilde y_1,\ldots,\widetilde y_a)}\|\right)
                               \le e^{-\ell_a+\delta n}                 \tag{2}
\]
off vanishing area on fixed compact regular regions on every sheet.
For fixed finitely many indices and charts take sums of the spaces.
Statement (2) also holds for arbitrary paired bases by using the last tied index, as explained below.

For \(r<i\le h\) use the ordinary projections just cited with exponent \(2n/b^2\) in place of \(\delta n\), together with the [tail bound](Yin_C_F0502_v1.md#statement) \(\ell_{h+1}=O(b^2)\).
For a general invertible marked block in the symmetric case the [calculation with \(B\)](Yin_C_F0569_v1.md#second) applies here in order \(r\).
Indeed the reflected term in the [star equation](Yin_C_F0540_v1.md#stars) is zero on the kernel of the observed \(r\)-row block, and after the transpose witness adjugate the vector sum is multiplied by \(B\).
Its bounded inverse removes this factor, or the transpose factor in the other orientation.
The disjoint forces retain minimum stretch at least \(c/n\), with a fixed constant on the chart.
The degree bounds use the original minors.

Induct downwards from \(a=r\) to \(a=1\).
Fix a small \(\alpha>0\) with \(120\alpha<\delta\), a relative area allowance \(0<\omega<1/10\), a regular chart with room for its enlargements and one branch.
Use (2) with exponent \(\alpha n\) at each index \(a<i\le r\), as well as the preceding projections and tail.
Call the points passing all these tests qualified.
Choose the initial spaces by the [Borel disk convention](Yin_C_F0566_v1.md#argument) with slack, using half the exponent allowance in the induction inputs.
They lose vanishing area.
On qualified points the projected inverse sum from \(a+1\) on, projecting only on its output side in either orientation, has norm at most \(e^{\alpha n+o(n)}\).
All initial spaces remain in use when adding new removals.

<a id="disk"></a>
## Two sets of axes and one cofactor

Use the [exterior grid](Yin_C_F0542_v1.md#disk), with \(w=n^{1-1/1000},\ g_0=n/b^6,\ D\) of radius \(n^{-1/200}\), \(D_1=n^{1/2500}D,\ D^+=n^{1/2500}D_1\).
Let \(v_j\) be the log supremum over \(D^+\) of the largest absolute minor of order \(N-j\) times \(|\det H|\).
Require good points in \(D\), with the inverses defined and these heights attained within \(w\) for \(0\le j\le r+1\), on a fraction at least \(1-b^{-60}\).
On such points the positive parts of the signed differences
\[
                        t=v_a-v_{a-1},\qquad u=v_{a+1}-v_a
\]
approximate \(\ell_a,\ell_{a+1}\) within \(3w\), using the exterior powers and the polynomial number of complementary minors.
We seek an improvement only on disks with
\[
                                 t\ge u^++100\alpha n .                \tag{3}
\]
On the others the induction bound at \(a+1\) already gives (2) with \(101\alpha n+O(w)\) in place of \(\delta n\).
On (3) the leading \(a\)-planes at good points are unique.
Require level-independent additional removals of at most \(n^{1/4}\) dimensions per disk per orientation beyond the initial spaces and the common axes of the [two ordinary estimates](Yin_C_F0523_v1.md#statement), giving
\[
 \max\left(\|P|_{\operatorname{span}(y_1,\ldots,y_a)}\|,
    \|\widetilde P|_{\operatorname{span}(\widetilde y_1,\ldots,\widetilde y_a)}\|\right)
                               \le e^{-t+10\alpha n}                   \tag{4}
\]
on the qualified good points off relative area \(\omega\) of the disk.
The common axes are counted once per chart at arbitrarily small fixed dimension allowance.
Use rational complex spans in this requirement since the proof gives slack in the norm and area tests.
The condition and its failure are Borel on the original member by the same disk convention.

Write \(k=r-a,\ R=\{a+1,\ldots,r\}\).
For an \(r\)-square matrix \(S\) put \(p_0(S)=\det S_{RR}\), with empty determinant one.
For \(1\le j\le a\) use the principal polynomial
\[
           P_j(S)=\det S_{R\cup\{j\},R\cup\{j\}},\qquad
           H_j(S)=p_0(S)e_j-\iota_R\operatorname{adj}(S_{RR})S_{Rj}.
\]
The second term is zero when \(R\) is empty, and \(\iota_R\) is coordinate insertion.
For the trace derivative \(DP_j(S)[Z]=\operatorname{Tr}(\mathcal E_j(S)Z)\) the column \(\mathcal E_j(S)e_j\) equals \(H_j(S)\) by the cofactor expansion, and the transpose row gives \(H_j(S^{\mathsf T})\).
In particular \(\mathcal E_j(S)\) is symmetric for symmetric \(S\).
The vector \(S H_j(S)\) is zero on \(R\).
On the other rows its entries are signed order-\((k+1)\) minors, since the appended row can be any such row.

Take \(d=2k+1\) and \(c=2r^2\) in the separated case or \(c=r^2\) in the symmetric case.
Fix
\[
                  p\ge(2c+1)d .
\]
On \(p\) Boolean axes \(x\) let \(V_d\) denote functions of degree at most \(d\) with the square-free coefficient basis.
For a list \(Q\) of \(c\) affine forms in \(x\), let
\[
                       \mathcal W(Q)=\sum_{b'=1}^c Q_{b'} V_{d-1}.
\]
Use the [polynomial row construction](Yin_C_F0566_v1.md#directions) with \(c,d\) in place of four and three to get a column \(\mathcal A(Q)\) of length \(\dim V_d\), homogeneous of fixed positive degree \(d_1\) in the coefficients of the forms.
It annihilates \(\mathcal W(Q)\) by transpose pairing and every unit functional on this column has polynomial coefficient norm bounded below by a fixed positive number.
Indeed the [Boolean multiplication argument](Yin_C_F0564_v1.md#argument) separates any fixed nonzero vector of \(V_d\) from a maximal-rank product space using \(2d\) axes per form and at most \(d\) more.
The augmented maximal minors give the rows, and distinct powers of two coefficient variables combine them with disjoint supports as in the cited construction.

Use \(m\) further Boolean axes \(y\).
For \(a_0=k+1\) take the deletion bound \(M_*\) of the [cofactor derivative estimate](Yin_C_F0570_v1.md#response).
Fix \(m\) so large that
\[
                         m-M_*\ge (p+2a_0)r^2+c .                       \tag{5}
\]
The retained observed axes \(x\) are the same in every comparison.
Only the auxiliary axes \(y\) can be among the deletions of that estimate.

<a id="primary"></a>
## Passing to comparable exterior heights

At a specified \(z_*\in D\) suppose the event of (3) and failure of (4), with \(z_*\) good and the following member hypotheses, has probability greater than \(n^{-6}\) along a subsequence.
We use the [central exposure and grouping](Yin_C_F0566_v1.md#primary) with the following choices and tests.
All tests are imposed on the realized array.

Take an initial \(m'=(m+p)L_1\) axes, with fixed \(L_1\) large enough for the grouping below.
Use the [primary and exterior graph parameters](Yin_C_F0566_v1.md#choices) for \(m'\), with primary length \(k_1>4\cdot2^{m'}(8+4)\), source bound \(1+2m' k_1\), exterior exponent \(B_2>12\cdot2^{m'}+10\) and center fraction \(1/2\).
Use the [ordered packet selection](Yin_C_F0523_v1.md#selection) with constant scores and equality of a two-valued label, and the same eligible cut requirements.
Use the [marked observation test](Yin_C_F0522_v1.md#statement) for dimension \(\dim V_d,\ A=6,\ \xi=\lambda=1/100,\ \gamma=1/2500\) in its notation.
Use both orientations with their prescribed menus, consisting of the possible signed differences on the pool divided by the distinguished weight, for the fixed packet length.
Use a fixed smaller positive mark fraction than the one supplied by selection, and the resulting \(\kappa,\eta\) in the direction and recovery requirements.
All constants precede the large size limit.

Use the [single-frame polynomial tests](Yin_C_F0539_v1.md#statement) and, only in the separated case, the joint tests of the separation hypothesis.
Impose the ordinary size, force and recovery requirements including \(n-|V_0|<n/100\) for the available site set \(V_0\).
At \(z_*\) use the full principal deletion bound at rank \(r\), from [the separated estimate](Yin_C_F0563_v2.md#statement) or the exact symmetric estimate.
Require also the separate leading exterior tests of order \(a\) in the first \(a\) channels, in both orientations, with fewer than \(n/100\) exceptional sites in each of these tests.
These exterior coordinates have modulus at least \(e^{-b^3}\) on passing sites by the polynomial tests on the first \(a\) singular columns, whose residuals are sufficiently small by (3).
Use the frame tests for the directions below off relative area \(\omega/10\) in \(D\) and those for the auxiliary coordinates on a fraction at least \(0.99\) of the [annulus measure](Yin_C_F0492_v1.md#statement) between \(D_1,D^+\).
They use fixed degrees, widths, source counts and site losses specified here and below.

Intersect with the [eligible and marked cuts](Yin_C_F0441_v1.md#statement) at the finitely many fixed fractions, losing exponentially small probability.
Freeze the other colors, diagonals and candidates, then the marks meeting the initial interval and the omitted sites in the required order, then those outside the product within \(V_0\), as in the central exposure.
The principal correction and the ordinary sites are fixed on the product.
Some exposure retains probability at least \(n^{-8}\).
Designate all ordered marks within \(V_0\) starting at a site passing the stated principal and two leading tests.
The cuts give a fixed positive multiple of \(n b_n\) designated marks, with the original mark probability \(b_n/n\).
The [successful cube lemma](Yin_C_F0442_v1.md#statement) gives one primary site and fixed choices of its entire marked star on \(2^{m'}\) corners, all meeting the event and those site tests at that primary site on an exterior event of probability at least \(n^{-12\cdot2^{m'}}\) in the product off the site.
In particular the symmetric argument uses symmetry on all these members without conditioning the product law on symmetry.

Move the first \(r\) channels of the primary site to the front, and write
\[
  L=\begin{pmatrix}A_*&b_1\\c_1&D_*\end{pmatrix},\qquad
  f=-D_*^{-1}c_1,\quad g=-b_1D_*^{-1},\quad S=A_*+b_1 f .
\]
Here \(A_*,b_1,c_1\) are common across exterior members, with \(A_*\) constant and the borders affine in the primary variables.
The changes on distinct axes have disjoint nonempty supports among available leaves, with the original scalar weight bounds and active block \(B\).
Within each exterior member the deleted matrix \(D_*\) is common to all corners and is invertible at \(z_*\).

Use a superscript \(\nu\) for heights of an individual corner.
At \(z_*\) the common \(\log|\det H\det D_*|\) is within \(O_r(w)\) of \(v_r^\nu\), by the principal bound and the upper bound by the largest complementary minor.
We have also
\[
 \log\big(|\det H\det D_*|\, |p_0(S(\nu))|\big)=v_a^\nu+O_r(w).        \tag{6}
\]
Indeed retaining \(R\) around the deletion gives the principal minor complementary to the first \(a\) channels of the primary site.
In the \(a\)-th exterior power of the inverse the leading term at that coordinate has modulus at least \(e^{-2b^3}\prod_{i\le a}s_i^{-1}\).
The operator norm of the remaining terms is at most \((s_a/s_{a+1})\prod_{i\le a}s_i^{-1}\).
The ratio is at most \(e^{-100\alpha n+O(w)}\) by (3), so Jacobi's complementary minor identity gives (6).
The same reasoning bounds the largest absolute order-\(k\) minor of \(S(\nu)\) times \(|\det H\det D_*|\) from above by \(e^{v_a^\nu}\), using the corresponding bordered determinants.

Group the primary axes so that \(|p_0(S)|\) at every retained corner is comparable to its maximum on the original cube at \(z_*\), up to constants depending on \(m'\).
It has Boolean degree at most \(2k\).
With \(d_2=\sum_{i=0}^{2k}\binom{m'}i\), orthonormal sign monomials bound its squared supremum by \(d_2\) times its mean square.
Thus a fraction at least \(1/(2d_2)\) has modulus at least \(1/\sqrt{2d_2}\) times its maximum.
The [box inequality](Yin_C_F0442_v1.md#box) gives probability at least \((1/(2d_2))^{2^{m+p}}\) that two uniform independent strings per group of \(L_1\) axes supply only such corners.
Coincidences cost at most \((m+p)2^{-L_1}\), smaller for fixed \(L_1\) sufficiently large since \(d_2\) grows at most polynomially.
This includes \(k=0\).
Choose a base maximizing \(v_{a-1}^\nu\) on the retained cube, reversing the necessary variables.
Fix the grouping and base across exterior members by finite pigeonholing, retaining probability at least \(n^{-12\cdot2^{m'}-1}\).
Write the final axes as \(x,y\) as above.
The positive differences still have disjoint nonempty supports.
Each remaining member has, using the heights of its own base,
\[
           v_r^\nu=v_r+O_r(w),\qquad v_a^\nu=v_a+O_r(w),\qquad
                                    v_{a-1}^\nu\le v_{a-1}.
\]

Put \(\lambda=v_r-v_a\) and \(d_*=e^{-v_r}\det H\det D_*\).
On \(D^+\) we now have
\[
 \begin{split}
    |d_*|,\quad \|d_* f\|_c,\quad \|d_*g\|_c,\quad
      e^\lambda\|d_*\wedge^k S\|_\square,\quad
      e^{t+\lambda}\|d_*\wedge^{k+1} S\|_\square
                                           &\le e^{O_r(w)},\\
    |d_*(z_*)|,\quad e^\lambda|d_* p_0(S(0,0))|(z_*)&\ge e^{-O_r(w)} .
 \end{split}                                                          \tag{7}
\]
The lower bounds are at \(z_*\) only.
Use \(\wedge^0 S=1\), corner suprema and the coefficient norms of the affine borders after inversion.
Indeed at corners each entry in the response bounds uses a complementary minor at index \(r\) by Cramer's rule, and the exterior entries use the bordered minors at indices \(a,a-1\).
All scaled entries and minors are polynomials of degree \(O(n)\) in fixed generators on the chart by the [bordered determinant formula](Yin_C_F0504_v1.md#heights).
One uses \(d_*\) only once per minor, including for large \(k\).

<a id="surjection"></a>
## Prescribing every required matrix direction at a second center

Fix one exterior member and a passing annulus parameter.
Here the member needs only the indicated frame tests and
\[
                               |d_*|\ge e^{-g_0} .
\]
The latter holds on all but \(o(1)\) of the annulus law by (7) and the annulus estimate applied to \(d_*\), since \(z_*\in D_1\) and \(w=o(g_0)\).
The affine response coefficients then have norm \(e^{o(n)}\) or smaller with a deterministic upper bound uniform in the passing data.
At an available exterior site \(i\) let \(\pi_i\) extract its first \(r\) channels and set
\[
                          F_i=\pi_i f,\qquad G_i=g\pi_i^{\mathsf T}.
\]
Use superscript \(+\) for the linear parts in \(y\) as in the derivative estimate.
We need the right inverse there for \((G_i^+,F_i^+)\) in the separated case or \(F_i^+\) alone in the symmetric case.

For this member form \(\Gamma\) from \(S\) by that estimate.
This is the same list at **all** second centers \(i\).
For each deletion of at most \(M_*\) positive \(y\) axes choose \(c\) orthonormal directions in the remaining coordinates in \(\ker\Gamma\), possible by (5).
Make the choices Borel, for instance by projecting the coordinate axes and using Gram–Schmidt with fixed ties.
Use the determinant of the \(c\) observed columns on these directions, after listing the entries in the required slot or slots.
As a polynomial in the raw positive coefficients it is homogeneous of degree \(c\) with coefficient norm bounded below.
In fact the \(c\) directions extend to a unitary, and after the corresponding substitution the determinant on the first \(c\) variables per row is nonzero.
The change and its inverse are uniformly bounded on the fixed-degree coefficient space.

To apply the site tests, pad the \(r\) columns for each positive \(y\) difference of \(f\) with zero central rows and do the same for \(g^{\mathsf T}\) in the other orientation.
Their images by \(L(0,0)\) or its transpose vanish off the primary site and the changed leaves.
Each list of \(mr\) columns has minimum stretch at least \(n^{-6}\) eventually.
Indeed the residuals off the primary site are the disjoint column or transposed row forces, of minimum stretch at least \(c'/n\) for some \(c'>0\), so use the ordinary force test.
After orthonormalization of the lists separately, the coefficient lower bound for each of the preceding polynomials costs at most a fixed power of \(n\), by the [inverse substitution argument](Yin_C_F0564_v1.md#test).
In the separated case all coefficients in the two lists are distinct formal variables of the joint test.
For the symmetric case only the first list is used.

The corresponding site theorem thus gives determinant modulus at least \(e^{-2b^3}\) at all but an arbitrarily small fixed fraction of sites, for each deletion.
Choose these fractions to sum to less than \(1/100\) over the fixed finite number of deletions.
The cofactors, bounded by \(e^{o(n)}\), give right inverse cost \(e^{o(n)}\) on the required subspace for every deletion at all these simultaneous passing sites.
This verifies the quantitative surjections, even though \(\Gamma\) can depend on the evaluation and on the entire member.

Assign a regular label at \(i\) to this member if the indicated parameter tests and surjections there hold on annulus mass at least \(3/4\).
Otherwise assign the exceptional label.
The required mass \(0.99\) for the frame tests, the bound for \(d_*\) and the site losses just established imply by averaging that at least \(n/2\) available exterior sites are regular per member for large \(n\).
The label is Borel by the construction and annulus integration.
There is no need to continue the chosen subspaces of \(\ker\Gamma\) analytically.

Apply the ordered selection on the remaining product with these equal-label comparisons.
Take the set of regular centers of the base member and the fixed packet exponent \(B_2\).
The exceptional probability is smaller than the retained exterior event, so there is a member \(s\) with both alternatives at the supplied marks satisfying the same regular label at their respective centers.
Here include the marked observation tests in choosing \(s\), for both orientations and all bipartitions.
Their added exceptional probability is at most \(\exp(O(n)-c_0 n b_n)\) for some \(c_0>0\), by a union bound, so the combined exceptions are still smaller than the retained probability.
We use this member for both orientations.
The only event selections are the original cuts, member tests and fixed primary choices described above.
In particular the exterior comparison does not fix a value of any function of an unexposed mark by a fresh independence assumption.

<a id="comparison"></a>
## A linear bound at the height of the desired direction

For an alternative \(s'\) at center \(i\), write \(D_{s'}-D_s=\pi_i^{\mathsf T}u_0+v_0\pi_i\) for the actual deleted matrix change, where \(u_0,v_0\) use the row and column weights respectively with block \(B\).
Use superscript \(0\) for restriction to \(y=0\) and omit the member subscript for \(s\).
The list \(Q_i\) consists of all entries of \(F_i^0,G_i^0\) in the separated case, and those of \(F_i^0\) in the symmetric case.
Apply (4) of the cofactor derivative estimate with these two members and \(P_j\).
On common passing parameters, of mass at least \(1/2\), the required right inverse for \(s'\) was just proved.
In the symmetric case the borders and deleted matrices are symmetric in the indicated sense at both members, and \(v_0=u_0^{\mathsf T}\), so the signed version applies with sign \(+1\).
Using the designated column and row of the gradient gives simultaneously
\[
 \begin{split}
 \operatorname{dist}_\square\big(u_0 f^0 H_j(S^0),\mathcal W(Q_i)\big),\quad
 \operatorname{dist}_\square\big(v_0^{\mathsf T}(g^0)^{\mathsf T}
                    H_j((S^0)^{\mathsf T}),\mathcal W(Q_i)\big)
                   &\le e^{-t-\lambda+o(n)}\qquad (1\le j\le a).
 \end{split}                                                          \tag{8}
\]
Indeed (7) and \(|d_*|\ge e^{-g_0}\) on \(s\) bound the entire original corner maximum of \(P_j(S)\) by this quantity.
All scales on the right are those of \(s\).
The quotient subspace uses \(s\) only, and the observed \(x\) axes were fixed before making any exterior comparison.
This is why the two alternatives can use different deletions on the other axes.

<a id="recovery"></a>
## Recovering the entire leading plane at full precision

Fix \(j\le a\).
At exterior leaves \(l\) use the vector \(Y_l\) of the Boolean coefficients through degree \(d\) of
\[
           \left[e^\lambda (d_*F_l^0(x))\,(d_* H_j(S^0(x)))\right]_1
\]
with zero data at unused sites.
At exterior centers take \(\mathfrak a_i=\mathcal A(d_* Q_i)\).
These functions of the spectral variable are polynomials of degree \(O(n)\) in the generators, of supremum at most \(e^{O_r(w)}\) on \(D^+\) by (7), with constants also depending on fixed test choices.
Indeed \(H_j\) uses only order-\(k\) minors, and Boolean coefficients are fixed linear combinations of corner evaluations.
For each alternative at \(i\), on its passing parameters (8) gives
\[
                \left|\mathfrak a_i^{\mathsf T}
                                \sum_l (u_0)_l Y_l\right|\le e^{-t+o(n)} .  \tag{9}
\]
Here \((u_0)_l\) is the scalar row weight.
To obtain (9) first remove the common invertible block acting on the vector of row sums by \(B^{-1}\), which is bounded on the chart.
The direction annihilates the approximant in \(\mathcal W(Q_i)\) for each entry.
The remaining error is multiplied by \(e^\lambda d_*^2\) and a vector of norm at most \(e^{O_r(w)}\), proving (9).

By annulus transfer (9) holds with the same type of bound in supremum on \(D_1\) for each alternative.
Subtract these bounds for the same direction at the same center, then divide by the distinguished weight, losing a factor at most \(3n\).
The remaining terms use one of the prescribed menus on the common pool of size at most \(n^{1/100}\).
Consequently the marked observation test can be used at exponent \(t-\alpha n\).
The weights after removing \(B\) are independent of the spectral variable.
No member-dependent numerical right inverse is used on the enlarged disk.

We verify the direction condition of this test.
For the constant coefficient of \(f^0\) pad with \(I_r\) on the central rows and for its \(p\) first differences pad with zero.
Use the corresponding list for \((g^0)^{\mathsf T}\) when the two lists occur.
For \(L=L(0,0)\) or its transpose, all residuals vanish off the primary site and the indicated sources.
Each list of \(r(p+1)\) columns has minimum stretch at least \(n^{-6}\).
Indeed a unit combination has either a central component of norm at least \(1/\sqrt2\) or off-center forces of combined norm at least \(c''/n\), so use the ordinary force test.
These are the [padded observation bounds](Yin_C_F0542_v1.md#recovery).
The single list suffices for symmetric matrices, where \(G_i=F_i^{\mathsf T}\).
By (7) and submean at \(z_*\) on a disk of three times the radius of \(D\),
\[
                        |d_*|\ge e^{-g_0/(100(d_1+2))}
\]
on \(D\) off relative area \(O_{d_1}(w/g_0)\).
Every unit functional on \(\mathfrak a_i\), evaluated in the normalized frame variables, thus has polynomial coefficient norm bounded below by \(c_1(|d_*|n^{-6})^{d_1}\) for some \(c_1>0\).
Use the joint polynomial test in the separated case and the single-frame test in the symmetric case, with site losses below \(\kappa/2\) and width \(r(p+1)\) in each used orientation.
This gives the required lower bound \(e^{-g_0/2}\) off fewer than \(\kappa n\) sites for each functional, allowing for the primary site.
Also \(\|Y_l\|_D\le e^{g_0}\) eventually.
These arguments apply to the transpose with \(B^{\mathsf T}\), the actual reversed scalar weights, the same direction and the analogous leaf observations.

The zero coefficient gives the observation on each leaf of the actual column
\[
            Z_j=e^\lambda d_*^2
                 \binom{I_r}{f(0,0)} H_j(S(0,0)) .
\]
Assemble these into \(Z=(Z_1,\ldots,Z_a)\).
Its first \(a\) central rows are \(e^\lambda d_*^2 p_0(S(0,0)) I_a\), so the minimum stretch is at least \(e^{-g_0}\) off relative area \(O_r(w/g_0)\), again by (7) and submean.
The residual under \(L\) is supported on the central block and uses \(e^\lambda d_*^2\) times order-\((k+1)\) minors, or zero.
Therefore
\[
                                  \|L Z\|\le e^{-t+O_r(w)}.
\]

Apply the [recovery from the zero coefficient](Yin_C_F0566_v1.md#recovery) to these columns.
For each column and orientation there are \(O(n^{2/100})\) families, each with a fixed set of at least \(\eta n\) leaves and a fixed space of dimension at most \(n^{2/100}\) on those leaves.
The zero coefficient has Euclidean distance at most \(e^{-t+\alpha n+10g_0}\) there.
The ordinary recovery inequality with the full residual just computed gives
\[
                            \|PZ\|\le e^{-t+\alpha n+O_r(g_0)}
\]
after including the common recovery axes and at most \(n^{1/4}\) additional dimensions per disk.
Indeed summing the dimensions costs \(O_r(n^{2/100+1/10+2/100})\) for the fixed number of columns.
The same reasoning applies to the transpose.

Write \(Z=Z_1'+Z_2'\) by orthogonal projection onto the leading \(a\)-plane and its complement.
At good points
\[
                   \|Z_2'\|\le e^{-t+u^++O_r(w)}
\]
by the residual and \(s_{a+1}\).
Hence \(Z_1'\) has minimum stretch at least \(e^{-g_0}/2\) by (3) on the retained points.
On qualified good points,
\[
           P Z_2'=\left(\sum_{i>a}s_i^{-1}P y_i\widetilde y_i^{\mathsf T}\right)LZ,
                     \qquad \|PZ_2'\|\le e^{-t+\alpha n+o(n)}
\]
by induction.
Lifting by \(Z_1'\) therefore bounds \(P\) on the entire leading plane by \(e^{-t+3\alpha n}\).
Together with its transpose counterpart this gives (4) with slack.
Within the qualified good points the relative loss is at most \(\omega/5+O_r(n^{-\rho}+w/g_0)\) for some \(\rho>0\) by the imposed variable-point tests, the marked observation test and the finite submean bounds.
The spaces may now be approximated by rational spans at each fixed size.
This contradicts failure at every corner, proving the claimed \(n^{-6}\) bound at a specified point.

<a id="area"></a>
## Closing the induction and the comparison

Apply the [disk and annulus summation](Yin_C_F0566_v1.md#area).
Indeed integrating the probability estimate over \(z_*\), applying Markov's inequality at half the area and summing over \(O(n^{1/100})\) disks and all sizes excludes larger tested failures almost surely eventually.
The principal deletion and leading tests cost vanishing area, using the latter only at good points on (3).
The [height and area bounds](Yin_C_F0542_v1.md#area) and the frame tests give the stated disk fractions off disks of vanishing total area.
For the annulus requirement the sum of disk areas times the annulus probabilities of a common exceptional set is bounded by a constant times its area, by bounded overlap at each annulus radius after density weighting.
All widths, degrees and source counts were fixed before this passage.
The force, recovery and ordinary size hypotheses hold eventually on the fixed charts.
It follows that off disks of vanishing total area the specified-point hypotheses occupy more than half of each disk on (3).
This rules out failure of (4) there.

The added dimensions over a chart cost \(O(n^{1/100+1/4})=o(n)\) apart from the initial spaces and the common axes.
The qualification losses have vanishing area by induction, and the remaining relative area cost \(O(\omega)\) can be sent to zero in countable stages with the fixed dimension allowance.
Use (4) and the complementary disk bound to obtain (2) at \(a\).
If \(s_a\) is tied with a later singular value, the last tied index through \(h\) covers the entire group, and if the tie continues past \(h\) the tail bound suffices.
This proves the assertion for arbitrary paired bases.
Together with the initial projection bounds this closes the induction.

Send the dimension and exponent allowances down to zero on countable chart exhaustions.
At each stage include the spaces for every index and each retained sheet, counting the common axes once per chart per orientation.
Advancing sufficiently slowly on each path gives spaces of dimension \(o(n)\).
In area the normalized positive log of the ordinary inverse projected on its output side alone now tends to zero, in both orientations, by summing the estimates through \(h\) and using the tail.
Use the [true inverse and channel transfer](Yin_C_F0540_v1.md#projection) with the prescribed principal correction approximating the true ordinary inverse within one off vanishing area.
Include the omitted axes, conjugate the second removed space for the input restriction, and enlarge by both spaces from the [comparison at cutoff \(r\)](Yin_C_F0540_v1.md#statement).
These operations give a compressed true inverse whose normalized positive log norm tends to zero in area.
Its first \(r\) positive singular logarithms therefore sum to \(o(n)\) in area.
The prescribed minor term in that comparison can be replaced by a single scalar.
This proves (1) in area and hence in all stated norms by the [centered algebraic norm estimate](Yin_C_F0506_v1.md#statement) and its [fixed exponent criterion](Yin_C_F0506_v1.md#limit).

<a id="assembly"></a>
## Exact and projective consequences

Use the [block assembly](Yin_C_F0526_v1.md#assembly) for \(R=D-CQ^{-1}B\) with injective free denominator, allowing an absent denominator.
In a strict flag of the numerator one may use (1) for any qualifying block together with the other proved alternatives there and [unrestricted rank one](Yin_C_F0560_v1.md#assembly).
For (1) in the exact symmetric case restrict to sizes satisfying that condition for the given block.
The scalar replacements use the same disks and sheets, so along common qualifying sizes the projective root probabilities in degree \(mn\) of the nonzero numerator converge weakly almost surely on the sphere to the free Brown probability, with missing roots at infinity.
Here \(m\) denotes the output order.
Along exact sizes this gives the empirical weak limit on the plane.
The centered local potential limits are those in the assembly, including all finite local powers.
An everywhere exact matrix polynomial realization meeting the tests through all sizes gives the almost-sure and mean weak limits through all sizes.
The result for uncentered potentials still requires the corresponding control of the scalar part.

For blocks using separation this test persists under every deterministic sequence of positive normalized Gaussian input perturbations by the [convex combination of phase distances](Yin_C_F0566_v1.md#assembly).
Consequently when every block uses this test or one of the earlier alternatives established also for the perturbed arrays, the assembly gives the perturbed and first nonzero homogeneous Taylor conclusions with the same conventions.
No persistence of exact symmetry under Gaussian perturbation is asserted.

## Current assessment

[Selected decision](#decision-planes-reviewed)

## Assessment history

### Decision planes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:24 |
| status | open |
| reason | The auxiliary-coordinate surjections give linear precision for every cofactor order. The proposed descending projection argument and its realization consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All indices](#statement) | Strict comparison and full projected exponents under either hypothesis. This includes the realization consequences below. |
| support | [Application](#assembly) | Exact, nonzero projective and perturbation conclusions under the indicated block tests. |
| argument | [Descending induction](#argument) | Whole proof including both choices of coordinates and all disk tests. |
| support | [Cofactors](#disk) | Disk criterion, gradient and two groups of coordinates. |
| support | [Primary event](#primary) | Member hypotheses, exterior scales and common pivot. |
| support | [Auxiliary directions](#surjection) | Uniform right inverses after all permitted deletions. |
| support | [Response](#comparison) | Quotient bound at the height of the desired direction. |
| support | [Leading plane](#recovery) | Unforced columns, observations and the projected remainder. |
| support | [All sheets](#area) | Integration, induction and determinant comparison. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent Hermitian inputs. |
| dependency | [separation from both types of compatible signed transpose](Yin_C_F0561_v1.md#statement) | Compatible signed patterns, joint frame estimate and its area version. |
| dependency | [exact symmetric ordinary setting](Yin_C_F0567_v1.md#statement) | Exact sign, symmetric correction and principal deletion test. |
| dependency | [approximation of the true inverse](Yin_C_F0509_v1.md#ordinary) | Prescribed scalar principal changes and field inverses. |
| dependency | [affine Brown criterion](Yin_C_F0510_v1.md#statement) | Block criterion and event conventions. |
| support | [full planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [normalization of the disk test](Yin_C_F0562_v1.md#disk) | Fixed changes of channel coordinates. |
| dependency | [ordinary projection setup](Yin_C_F0540_v1.md#ordinary) | One-sided estimates beyond the least noise rank. |
| dependency | [tail bound](Yin_C_F0502_v1.md#statement) | Ordinary tail and size hypotheses. |
| dependency | [calculation with \(B\)](Yin_C_F0569_v1.md#second) | Fixed invertible active block in the star calculation. |
| dependency | [star equation](Yin_C_F0540_v1.md#stars) | Elimination of the reflected term. |
| dependency | [Borel disk convention](Yin_C_F0566_v1.md#argument) | Qualified disk and measurable choices. |
| dependency | [exterior grid](Yin_C_F0542_v1.md#disk) | Heights and scales. |
| dependency | [two ordinary estimates](Yin_C_F0523_v1.md#statement) | Force and recovery on the ordinary sites. |
| dependency | [polynomial row construction](Yin_C_F0566_v1.md#directions) | A single direction for all coefficients. |
| dependency | [Boolean multiplication argument](Yin_C_F0564_v1.md#argument) | Separating a nonzero polynomial from the product space. |
| dependency | [cofactor derivative estimate](Yin_C_F0570_v1.md#response) | Quantitative derivatives in both response settings. |
| dependency | [central exposure and grouping](Yin_C_F0566_v1.md#primary) | Conditioning, height bounds and grouping. |
| dependency | [primary and exterior graph parameters](Yin_C_F0566_v1.md#choices) | Ordering of constants and observation menus. |
| dependency | [ordered packet selection](Yin_C_F0523_v1.md#selection) | Two choices per mark on the exterior product. |
| dependency | [marked observation test](Yin_C_F0522_v1.md#statement) | Direction tests and fixed spaces from observations. |
| dependency | [single-frame polynomial tests](Yin_C_F0539_v1.md#statement) | Single orientation, leading exterior determinants and symmetric tests. |
| dependency | [the separated estimate](Yin_C_F0563_v2.md#statement) | Principal comparison on almost all sites. |
| dependency | [annulus measure](Yin_C_F0492_v1.md#statement) | Annulus bounds, transfer and area conventions. |
| dependency | [eligible and marked cuts](Yin_C_F0441_v1.md#statement) | Exposure and cuts on eligible edges. |
| dependency | [successful cube lemma](Yin_C_F0442_v1.md#statement) | Simultaneous success at a primary star. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Grouping axes by pairs of strings. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Degree bounds and scaled minors. |
| dependency | [inverse substitution argument](Yin_C_F0564_v1.md#test) | Normalization of the primary differences. |
| dependency | [padded observation bounds](Yin_C_F0542_v1.md#recovery) | Lower stretch for the unforced and forced columns. |
| dependency | [recovery from the zero coefficient](Yin_C_F0566_v1.md#recovery) | Graph recovery and dimension count. |
| dependency | [disk and annulus summation](Yin_C_F0566_v1.md#area) | Passing from one evaluation to disks. |
| dependency | [height and area bounds](Yin_C_F0542_v1.md#area) | Height fractions and area tests. |
| dependency | [true inverse and channel transfer](Yin_C_F0540_v1.md#projection) | True inverse approximation and channel changes. |
| dependency | [comparison at cutoff \(r\)](Yin_C_F0540_v1.md#statement) | Base determinant relation with scalar replacement. |
| dependency | [centered algebraic norm estimate](Yin_C_F0506_v1.md#statement) | Fixed field potential bound. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade to all finite local powers. |
| dependency | [block assembly](Yin_C_F0526_v1.md#assembly) | Exact and projective assembly, including Taylor. |
| dependency | [unrestricted rank one](Yin_C_F0560_v1.md#assembly) | Other qualified strict alternatives. |
| dependency | [convex combination of phase distances](Yin_C_F0566_v1.md#assembly) | Stability of separation under the normalized positive perturbations. |

### Decision planes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:34 |
| status | proved |
| reason | The separate auxiliary coordinates supply the required surjections after every permitted deletion, uniformly at the passing sites of one member. The unforced cofactor columns span the desired leading plane after projecting its complement at the induction rate. Independent review confirms both cases, the probability choices, transfer and realization limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All indices](#statement) | Strict comparison and full projected exponents under either hypothesis. This includes the realization consequences below. |
| support | [Application](#assembly) | Exact, nonzero projective and perturbation conclusions under the indicated block tests. |
| argument | [Descending induction](#argument) | Whole proof including both choices of coordinates and all disk tests. |
| support | [Cofactors](#disk) | Disk criterion, gradient and two groups of coordinates. |
| support | [Primary event](#primary) | Member hypotheses, exterior scales and common pivot. |
| support | [Auxiliary directions](#surjection) | Uniform right inverses after all permitted deletions. |
| support | [Response](#comparison) | Quotient bound at the height of the desired direction. |
| support | [Leading plane](#recovery) | Unforced columns, observations and the projected remainder. |
| support | [All sheets](#area) | Integration, induction and determinant comparison. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent Hermitian inputs. |
| dependency | [separation from both types of compatible signed transpose](Yin_C_F0561_v1.md#statement) | Compatible signed patterns, joint frame estimate and its area version. |
| dependency | [exact symmetric ordinary setting](Yin_C_F0567_v1.md#statement) | Exact sign, symmetric correction and principal deletion test. |
| dependency | [approximation of the true inverse](Yin_C_F0509_v1.md#ordinary) | Prescribed scalar principal changes and field inverses. |
| dependency | [affine Brown criterion](Yin_C_F0510_v1.md#statement) | Block criterion and event conventions. |
| support | [full planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [normalization of the disk test](Yin_C_F0562_v1.md#disk) | Fixed changes of channel coordinates. |
| dependency | [ordinary projection setup](Yin_C_F0540_v1.md#ordinary) | One-sided estimates beyond the least noise rank. |
| dependency | [tail bound](Yin_C_F0502_v1.md#statement) | Ordinary tail and size hypotheses. |
| dependency | [calculation with \(B\)](Yin_C_F0569_v1.md#second) | Fixed invertible active block in the star calculation. |
| dependency | [star equation](Yin_C_F0540_v1.md#stars) | Elimination of the reflected term. |
| dependency | [Borel disk convention](Yin_C_F0566_v1.md#argument) | Qualified disk and measurable choices. |
| dependency | [exterior grid](Yin_C_F0542_v1.md#disk) | Heights and scales. |
| dependency | [two ordinary estimates](Yin_C_F0523_v1.md#statement) | Force and recovery on the ordinary sites. |
| dependency | [polynomial row construction](Yin_C_F0566_v1.md#directions) | A single direction for all coefficients. |
| dependency | [Boolean multiplication argument](Yin_C_F0564_v1.md#argument) | Separating a nonzero polynomial from the product space. |
| dependency | [cofactor derivative estimate](Yin_C_F0570_v1.md#response) | Quantitative derivatives in both response settings. |
| dependency | [central exposure and grouping](Yin_C_F0566_v1.md#primary) | Conditioning, height bounds and grouping. |
| dependency | [primary and exterior graph parameters](Yin_C_F0566_v1.md#choices) | Ordering of constants and observation menus. |
| dependency | [ordered packet selection](Yin_C_F0523_v1.md#selection) | Two choices per mark on the exterior product. |
| dependency | [marked observation test](Yin_C_F0522_v1.md#statement) | Direction tests and fixed spaces from observations. |
| dependency | [single-frame polynomial tests](Yin_C_F0539_v1.md#statement) | Single orientation, leading exterior determinants and symmetric tests. |
| dependency | [the separated estimate](Yin_C_F0563_v2.md#statement) | Principal comparison on almost all sites. |
| dependency | [annulus measure](Yin_C_F0492_v1.md#statement) | Annulus bounds, transfer and area conventions. |
| dependency | [eligible and marked cuts](Yin_C_F0441_v1.md#statement) | Exposure and cuts on eligible edges. |
| dependency | [successful cube lemma](Yin_C_F0442_v1.md#statement) | Simultaneous success at a primary star. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Grouping axes by pairs of strings. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Degree bounds and scaled minors. |
| dependency | [inverse substitution argument](Yin_C_F0564_v1.md#test) | Normalization of the primary differences. |
| dependency | [padded observation bounds](Yin_C_F0542_v1.md#recovery) | Lower stretch for the unforced and forced columns. |
| dependency | [recovery from the zero coefficient](Yin_C_F0566_v1.md#recovery) | Graph recovery and dimension count. |
| dependency | [disk and annulus summation](Yin_C_F0566_v1.md#area) | Passing from one evaluation to disks. |
| dependency | [height and area bounds](Yin_C_F0542_v1.md#area) | Height fractions and area tests. |
| dependency | [true inverse and channel transfer](Yin_C_F0540_v1.md#projection) | True inverse approximation and channel changes. |
| dependency | [comparison at cutoff \(r\)](Yin_C_F0540_v1.md#statement) | Base determinant relation with scalar replacement. |
| dependency | [centered algebraic norm estimate](Yin_C_F0506_v1.md#statement) | Fixed field potential bound. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade to all finite local powers. |
| dependency | [block assembly](Yin_C_F0526_v1.md#assembly) | Exact and projective assembly, including Taylor. |
| dependency | [unrestricted rank one](Yin_C_F0560_v1.md#assembly) | Other qualified strict alternatives. |
| dependency | [convex combination of phase distances](Yin_C_F0566_v1.md#assembly) | Stability of separation under the normalized positive perturbations. |
| review | [Independent review](../audits/reviews/Yin_R_F0574_v1.md#finding) | Independent review of every leading-plane estimate and the centered comparison under separation or exact ordinary symmetry. |
