---
author: Yin
---

# Centered determinants for exact transpose forms of arbitrary active rank

<a id="statement"></a>
## Symmetric and alternating sizes

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling of sizes.
Use a noisy strictly expanding pencil of channel order \(q\) over the fixed algebraic extension of \(\mathbb C(z)\),
\[
                         M=I_n\otimes C_0+\sum_j W_j\otimes C_j .
\]
Allow any fixed invertible channel changes on the two sides over the field, and a deterministic simultaneous diagonal unitary conjugation of the inputs at each size.
In these coordinates consider the event
\[
                        M^{\mathsf T}=\tau M,\qquad
                   \det M\ne0\ \text{over the field},\qquad \tau=\pm1.
\]
There is no requirement that this event have probability bounded below.
Almost surely on these sizes,
\[
                     \frac1n\log|\det M|-c_n\longrightarrow q\,l(M(s))
\]
for real \(c_n\) common to all disks and sheets, in all finite \(L^v_{\rm loc}\), \(v\ge1\), in the plane with maximum absolute error over the sheets.
The notation uses the free standard semicircular tuple \(s\) and normalized free channel trace in the logarithmic determinant.
This holds also in the original coordinates and for a fixed finite menu of such deterministic tests.
In particular these blocks can be used with zero cutoff in the [exact and nonzero projective comparison](Yin_C_F0571_v1.md#assembly) along common qualifying sizes.
This is a result for the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It does not imply preservation of exact transpose identities under positive Gaussian input perturbations.

<a id="argument"></a>
## Normalizing the marked coefficient

Work separately for each test in the finite menu.
The diagonal conjugation preserves the entry assumptions and all full determinants.
The fixed channel changes preserve strict expansion and change the two logarithms of the comparison by identical quantities at regular evaluations by multiplicativity.
Keep the notation \(M\) after these changes and mark a color of least active rank \(r\).
Almost surely eventually on the event in question its coefficient is symmetric or alternating.
Indeed use the [two-candidate mark law](Yin_C_F0441_v1.md#statement) for that color.
Two successful values on one eligible edge imply \(\bar d C=\tau d C^{\mathsf T}\) at their nonzero scalar difference \(d\) for the marked coefficient \(C\).
Transposition twice forces one of the two symmetries.
Otherwise at most one mark choice per eligible edge can succeed after freezing the candidates and other inputs.
The probability is summable by the order \(n^2\) eligible edges and common mark probability \(b_n/n\) with \(b_n\to\infty\), as in the [ordinary parity argument](Yin_C_F0572_v1.md#ordinary).
Thus one fixed channel congruence puts \(C\) in the form \(\operatorname{diag}(B,0)\), with \(B\) invertible of order \(r\).
Use compact regular regions with the usual finite exclusions including those needed for boundedness of \(B,B^{-1}\).

When \(\tau=1\) use the [comparison for symmetric ordinary matrices](Yin_C_F0571_v1.md#statement).
Here the scalar principal change preserves symmetry.
We check the relaxation from an exact reflection sign for the whole marked input to symmetry on the successful members.
In the [single-frame elimination](Yin_C_F0567_v1.md#argument) the separate force bounds use only the two nonzero scalar weights and \(B\) or \(B^{\mathsf T}\).
The bordered transpose identities there use symmetry on every successful corner.
In the [linear response comparison](Yin_C_F0571_v1.md#comparison) the row and column of the deleted matrix change are transposes because the two successful matrices are symmetric and the star change has zero center diagonal.
All marks still use the original product law before the event restriction.
The proof of [the projection beyond the marked rank](Yin_C_F0540_v1.md#ordinary) needs no reflection sign, since it eliminates the reflected term on an observed kernel.
These are the only sign uses, so the exact full identity suffices.

For the rest of the proof take \(\tau=-1\) and \(R=2r\).
Use the [paired principal deletions](Yin_C_F0572_v1.md#statement) and the ordinary parity argument.
Write \(T',O'\) for the adjusted omitted and ordinary sites, \(H\) for the changed omitted block, \(M'\) for the changed full pencil and \(L\) for the ordinary Schur complement.
In particular \(q|T'|\) is even and the change \(\delta_n J_*\) uses a direct sum of standard two by two nonsingular skew blocks.
Both \(M'\) and \(L\) are alternating at successful members, with the required inverses and approximation on all sheets as in that argument.
Use the ordinary force, recovery, frame, tail and projection estimates with these choices.
The positive singular values in each ordered pair are equal by [alternating singular pairing](Yin_C_F0511_v1.md#pairing).
The estimate beyond \(r\) is available in particular beyond \(R\).
We prove the full projection estimate at every even index through \(R\), which covers the preceding odd indices as well.

<a id="change"></a>
## Rectangular observations and their derivatives

Use the [two-star primary cube](Yin_C_F0572_v1.md#primary) with \(R\) central coordinates.
Writing \(D_*\) for the corresponding deleted matrix, use the common central block \(A_*\), affine border row and column \(b_*,c_*\), and
\[
           f=-D_*^{-1}c_*,\quad g=-b_*D_*^{-1},\quad S=A_*+b_* f .
\]
Use the [Boolean cofactor derivative estimate](Yin_C_F0570_v1.md#response) with the following rectangular sizes.
At an exterior center \(i\) let \(\pi_i\) extract its \(r\) active channels and \(\iota_i=\pi_i^{\mathsf T}\).
For two members \(s,t'\) changing that star, write
\[
                    D_{t'}-D_s=\iota_i u_0+v_0\pi_i .
\]
The two full alternating identities imply \(v_0=-u_0^{\mathsf T}\) by subtraction.
For each member \(a\) put \(F_a=\pi_i f_a,\ G_a=g_a\iota_i,\ U_a=u_0 f_a,\ V_a=g_a v_0\).
Thus \(F_a,U_a\) are \(r\)-by-\(R\) and \(G_a,V_a\) are \(R\)-by-\(r\).
The border identities on all corners give \(G_a=F_a^{\mathsf T}\) and \(V_a=-U_a^{\mathsf T}\), also for the affine extensions.

Use \(p\) observed axes and \(m\) auxiliary axes, with superscript \(0\) denoting restriction to the observed axes and \(+\) the linear part in the auxiliary axes.
For a polynomial \(P\) of degree \(a_0\ge1\) on the \(R\)-square matrices use \(DP(S_s^0)[Z]=\operatorname{Tr}(A Z)\) and assume \(A^{\mathsf T}=-A\).
With \(V_j\) denoting functions of degree at most \(j\) on the observed Boolean cube, put \(\mathcal W_s=\sum_{d,e} (F_s^0)_{de} V_{2a_0-2}\).
If the prescribed right inverses for \(F_{t'}^+\) on the kernel of the excluded forms after every allowed deletion cost at most \(K\), then
\[
         \operatorname{dist}_\square(U_s^0 A,\mathcal W_s)
                     \le C_{p,m,r,a_0} K\,\|P(S_s)\|_\square .          \tag{1}
\]
On the left use entrywise distances in the observed axes.
On the right use all corners of both groups of axes.
Indeed the two orders of the resolvent identity used there give, in the derivative of the difference and modulo the quotient terms, the trace pairing with
\[
                       (F_{t'}^+)^{\mathsf T} U_s^0+V_s^0 F_{t'}^+ .
\]
The two traces agree by the sign of \(A\).
Thus the same proof with \(R^2\) quadratic coefficients, \((p+1)R^2+8rR\) scalar linear arguments and weighted degree \(2a_0\) gives (1).
The excluded forms, at most \((p+2a_0)R^2\), depend on \(S_{t'}\) alone.

<a id="signed"></a>
## The signed derivative and the choice of a principal pivot

We record the pivot identity for both exact signs to display the change from the ordinary cofactor.

Write \(\kappa=1\) for the symmetric case and \(\kappa=2\) for the alternating case.
In this identity take \(R\) divisible by \(\kappa\) and \(d\) a positive multiple of \(\kappa\) at most \(R\).
In this section \(d\) denotes the size of the leading singular plane.
Use an ordered principal set \(I\) of size \(R-d\).
For a principal set \(J\) of size divisible by \(\kappa\), let \(\Phi_J(S)\) be the determinant of \(S_{JJ}\) in the symmetric case and the Pfaffian of \(S_{JJ}\) in the alternating case.
Use one on the empty set.
For derivatives on unrestricted matrices first take the symmetric or alternating part.
The resulting trace gradient has transpose sign \(\tau\).

For clarity the Pfaffian is the coefficient of the ordered volume form in the \(k\)-th exterior power of the alternating two-form divided by \(k!\), in size \(2k\).
Its transformation by congruence multiplies it by the determinant of the change of basis.
Direct sums in successive blocks give products.
Splitting off a nonzero paired entry by simultaneous row and column operations reduces the form to two by two skew blocks and a possible zero block, proving that the square of the Pfaffian is the determinant.
Differentiating this identity at an invertible skew matrix \(T\) gives the padded trace gradient \(\tfrac12\operatorname{Pf}(T)T^{-1}\) on the chosen set.
The identity for the matrix of cofactors extends as a polynomial through singular matrices.
Each entry of twice the gradient is zero or a signed Pfaffian on the complementary two-index deletion inside that set, by expanding the exterior power along the differentiated entry.

For each \(j\notin I\) use a column \(H_j\) of a gradient as follows.

* In the symmetric case take column \(j\) for \(\Phi_{I,j}\), with \(j\) appended at the end.
* In the alternating case choose any \(k\notin I\cup\{j\}\), and take minus twice column \(k\) for \(\Phi_{I,j,k}\) in that order.

For \(E_I\) the coordinate inclusion, both choices satisfy
\[
                H_j=\Phi_I(S)\big(e_j-E_I S_{II}^{-1} S_{I,j}\big)    \tag{2}
\]
on the invertible pivot set.
In the alternating calculation the final two by two Schur complement has upper right entry \(c=S_{jk}-S_{j,I}S_{II}^{-1}S_{I,k}\).
Its Pfaffian is \(c\), by the triangular congruence of determinant one eliminating the off-diagonal blocks.
Column \(k\) of its inverse is \((-1/c,0)^{\mathsf T}\), yielding the stated minus sign.
The symmetric case follows from the one by one Schur complement.
In either case \(H_j\) is polynomial, so its entries on \(I^c\) equal those of \(\Phi_I e_j\) everywhere.
The entries of \(S H_j\) vanish on \(I\) and have, up to sign, the form \(\det S_{(I,l),(I,j)}\) in the symmetric case or \(\Phi_{I,j,l}\) in the alternating case for \(l\notin I\).
In the alternating case the entry at \(j\) vanishes.
These statements follow from (2) by the same eliminations and polynomial continuation.
The entries of \(H_j\) have degree \(\nu=(R-d)/\kappa\) in \(S\).
<a id="pairs"></a>
## The two-site response test

Use \(\kappa=2\) in all that follows.
The bound on the number of sources uses \(2+4km'\) for an initial \(m'\)-cube with packets of length \(k\), with an additional site allowed if using the extension to the original sites in the parity argument.
Both changed stars have nonempty disjoint changes on each axis, so the complementary rows of every positive difference have minimum stretch at least \(c/n\) on all \(R=2r\) input coordinates.
Grouping by pairs of distinct binary strings preserves this since the supports are disjoint between axes as well.
For the derivative test pad the \(mR\) columns on \(m\) positive auxiliary axes with zero central rows.
For recovery pad the \(R(p+1)\) columns on \(p\) observed axes by the central identity on the constant group and zero elsewhere.
The [two-center force calculation](Yin_C_F0572_v1.md#primary) applies to both lists.
At an exterior center one extracts just its \(r\) active rows in either list.
The surjection is onto the \(rR\) entries of \(F_t^+\).
In particular for a polynomial of degree \(a_0\) the auxiliary count may be taken to satisfy
\[
               m-M_*\ge (p+2a_0)R^2+rR .                              \tag{3}
\]
Here \(M_*\) is the deletion bound in the Boolean derivative argument with \(h=R^2,\ l=(p+1)R^2+8rR,\ k=0,\ d=2a_0\) in its notation.
The center test concerns one site, so the [ordinary homogeneous polynomial test](Yin_C_F0539_v1.md#statement) on the list suffices.
Only the designation of the two primary sites uses the [two-site test](Yin_C_F0572_v1.md#tests).
The score and label selection on the remaining product off both primary sites uses [the cut and exposure argument](Yin_C_F0572_v1.md#primary).

<a id="planes"></a>
## Recovering the leading planes with one rate

Use the [two sets of axes and disk convention](Yin_C_F0571_v1.md#disk), with the following changes to allow for pairs.
Write \(N=q|O'|\), \(b=\log n\), \(h=\lceil400 q^2 b\rceil\).
Use increasing singular values \(s_j\) of \(L\) and \(\ell_j=\log^-s_j\) away from the finite-size singular evaluations.
The height \(v_j\) on a disk is the logarithm of the maximum modulus of the order-\((N-j)\) minors times \(|\det H|\) on its enlarged disk \(D^+\).

Use the [ordinary heights and good disks](Yin_C_F0540_v1.md#columns) through index \(R+2\) with the actual changed principal block \(H\).
Keep the same \(D,D_1,D^+,w=n^{1-1/1000},g_0=n/b^6\).
For \(d=\kappa,2\kappa,\ldots,R\) set
\[
        t=(v_d-v_{d-\kappa})/\kappa,\qquad
        u=((v_{d+\kappa}-v_d)/\kappa)^+ .
\]
At good points \(t^+,u\) approximate \(\ell_d,\ell_{d+1}\) up to \(3w\), using the [paired singular values](Yin_C_F0511_v1.md#pairing) in the alternating case.
Fix \(\alpha>0\) small and consider the disks with
\[
                            t\ge u+100\alpha n .                        \tag{4}
\]
On these disks seek a \(d\)-plane with residual and complementary projection on every unit vector at most \(e^{-t+\alpha n}\).
The plane may vary with the point.
Here and below the residual refers to the image by \(L\).
The removed spaces use the common recovery axes and \(n^{1/4}\) additional level-independent dimensions per disk.
Use rational complex spans with slack, or test existence of the varying plane by minimizing over its compact Grassmannian.
Allow any fixed small relative area loss \(\omega\) among the good points.

At the specified point \(z_*\in D\) in the [disk failure experiment](Yin_C_F0566_v1.md#primary), include the principal deletion test and the determinant test on the first \(d\) leading right singular vectors in the first \(d\) coordinates of the central list, using the two primary sites.
The two leading planes of \(L,L^{\mathsf T}\) agree, since \(L^{\mathsf T}=-L\) and there is a gap on (4).
The two coordinate determinants therefore agree in modulus.
Use the separate site tests at \(z_*\), on all but relative area \(\omega/10\) in \(D\), and on at least \(0.99\) of the annulus mass for the finite choices below.
Make the exceptional pair fractions small enough for the preceding selection.
For a failure probability greater than \(n^{-6}\) the same freezing and cube construction gives all corners with one common pair of centers on exterior probability at least \(n^{-12\cdot 2^{m'}}\) with frozen event exponent eight.
All changes avoid the primary central sites in the remaining product.

At every corner use its own heights \(v_j^x\).
Put \(I\) equal to the last \(R-d\) central coordinates.
Writing \(D_*\) for the common deleted matrix at one exterior member, the estimates at \(z_*\) are
\[
 \log|\det H\det D_*|=v_R^x+O_R(w),\qquad
 \log\big(|\det H\det D_*|\,|\Phi_I(S(x))|^\kappa\big)
                                                =v_d^x+O_R(w).          \tag{5}
\]
For the first equality the largest complementary minor at index \(R\) is at most \(|\det L|\prod_{j\le R}\max(1,s_j^{-1})\), and the chosen deletion is one such minor.
For the second use the determinant after restoring \(I\) in the central block.
Its leading complementary exterior term dominates at the indicated coordinate by (4) and the two leading determinant bounds.
The error divided by the full exterior norm is at most \(s_d/s_{d+1}\) and the leading coordinate has modulus at least \(e^{-O(b^3)}\).
The full exterior norm and its largest matrix entry are within fixed powers of \(n\) since \(d\) is fixed.
When \(d=R\) the second equality coincides with the first.

Use the [grouping by a polynomial maximum](Yin_C_F0566_v1.md#primary) on \(\Phi_I\) of Boolean degree at most \(2\nu\).
Use the sign monomials through that degree instead of through degree two.
The resulting dimension is polynomial in \(m'\), so choosing the original group length sufficiently large again makes the coincidence probability smaller than the box lower bound.
This includes the constant case \(\nu=0\).
Reverse axes to put a maximizer of \(v_{d-\kappa}^x\) on the retained cube at zero.
By finite pigeonholing the choices can be fixed across exterior members at a cost at most another power \(n\).
For each member use heights without superscript at its resulting base.
Then
\[
             v_R^x=v_R+O_R(w),\qquad v_d^x=v_d+O_R(w),\qquad
                               v_{d-\kappa}^x\le v_{d-\kappa}.
\]

Put \(a=(v_d-v_R)/\kappa\) and \(d_*=e^{-v_R}\det H\det D_*\).
On \(D^+\) we have
\[
 \begin{split}
      |d_*|+\|d_* f\|_c
        + e^{-a}\max_{x,j}|d_*|^{1/\kappa}\|H_j(S(x))\| &\le e^{O_R(w)},\\
      e^{t-a}\max_{x,j}|d_*|^{1/\kappa}
        \big(|\Phi_{I,j,\ldots}(S(x))|+\|S(x) H_j(S(x))\|\big)
                                                               &\le e^{O_R(w)} .
 \end{split}                                                         \tag{6}
\]
Here \(\Phi_{I,j,\ldots}\) uses the additional coordinate \(k\) chosen in the definition of \(H_j\).
The first bound uses single differences of the response cofactors and the complementary minors of order \(N-d\), where \(N\) is the order of \(L\).
The second uses (2) and the minors of order \(N-d+\kappa\).
Use the modulus of the square in the Pfaffian case.
Only integer powers of the polynomial \(d_*\) will appear in the actual observations.
At \(z_*\) both \(|d_*|\) and \(e^{-a}|\Phi_I(S(0))|\) are at least \(e^{-O_R(w)}\) by (5).

<a id="weights"></a>
## Polynomial weights for the Pfaffian observations

The powers \(1/2\) in (6) concern absolute values on the nonsingular set.
The following two polynomial constructions give the required analytic functions.

First, even if only \(L\) is known to be alternating, \(d_* S\) and \(d_* f\) are polynomial in the fixed field generators by bordered minors.
Thus for \(\kappa=2\) and \(\nu=(R-d)/2\) each entry of
\[
              d_*^{\nu+1} f H_j(S),\qquad
              d_*^{\nu+1} H_j(S),\qquad
              d_*^{\nu+1} S H_j(S)
\]
is polynomial of degree \(O_R(n)\) by homogeneity.
These expressions also extend across singular evaluations of \(H,D_*\).
On invertible evaluations the first upper bound in (6) pays for \(f\) with one factor of \(|d_*|\) and for \(H_j\) with at most half a factor.
When \(\nu\ge1\) the remaining nonnegative power is bounded by \(e^{O_R(w)}\).
When \(\nu=0\) the column \(H_j\) is constant.
For \(S H_j\) use the second bound in (6), and for the central lower bound use (5) at \(z_*\).
The same bounds hold on the whole disk by continuity wherever an upper bound is asserted.
No square root is needed in this construction.

Second, when \(M'\) itself is alternating there is an exact formula using smaller powers.
Order its coordinates with the omitted sites first, then the ordinary complement of the \(R\) central coordinates, then the \(R\) central coordinates.
Let \(\mathcal D\) be the principal matrix on the first two groups, \(\mathcal C\) their columns to the last group, and set
\[
               p_*=e^{-v_R/2}\operatorname{Pf}\mathcal D .
\]
Then \(\det\mathcal D=\det H\det D_*\), hence \(p_*^2=d_*\), with a single polynomial expression fixed by this order on every sheet.
For an ordered even set \(J\) of central indices,
\[
              p_*\Phi_J(S)
       =e^{-v_R/2}\operatorname{Pf} M'_{(\mathcal D,J),(\mathcal D,J)}
\]
where \(\mathcal D\) in the index means its ordered coordinates.
Indeed eliminating \(\mathcal D\) gives the same Schur complement as eliminating \(H\) then \(D_*\), and is a triangular congruence of determinant one.
The entries of \(p_* f\) are also polynomial bordered Pfaffians.
For an ordinary noncentral coordinate \(l\) and central coordinate \(j\), replace row and column \(l\) of \(\mathcal D\) by those for coordinate \(j\), preserving its position in the order.
This is the congruence of \(\mathcal D\) by the identity with column \(l\) replaced by \(\mathcal D^{-1}\mathcal C e_j\).
The new diagonal entry is zero, and the replacing column agrees away from \(l\) by multiplication.
Its determinant multiplier is \((\mathcal D^{-1}\mathcal C)_{lj}=-f_{lj}\), by the two-step elimination.
Thus the scaled replacement Pfaffian is \(-p_* f_{lj}\).
Its modulus squared is bounded by \(e^{O_R(w)}\) on \(D^+\) because the corresponding principal determinant contains all of \(H\) and \(N-R\) ordinary rows and columns, and the height \(v_R^x\) is within \(O_R(w)\) of \(v_R\).
This bound for corner values also bounds the affine coefficients of \(p_* f\) by single differences.
The Pfaffian identities give polynomial extensions across poles by equality on the nonsingular set.

One may therefore replace \(d_*^{\nu+1}\) throughout the recovered vector, its observations and residual by \(d_*\) when \(M'\) is alternating.
For example \(d_* f H_j=(p_*f)(p_*H_j)\), and \(p_* H_j\) consists of signed scaled principal Pfaffians.
The residual uses \(p_* S H_j\) of the next Pfaffian order with one extra \(p_*\).
The common direction may still use \(d_*F_i^0\).
The replacement does not require analytic choices of a branch of a square root.
We use the first construction below to make the weaker analytic requirement explicit.

<a id="recovery"></a>
## Observations on the fixed axes

For the two groups of positive axes take \(p=2(2\nu+1)rR+(2\nu+1)\) observed axes and enough auxiliary axes for the response test above with \(a_0=\nu+1\).
First fix those widths and the derivative deletion count, then the original grouping length, primary packets and the exterior ordered exponent larger than \(12\cdot 2^{m'}+10\).
Use the [marked observation test](Yin_C_F0522_v1.md#statement) with dimension \(\dim V_{2\nu+1}\) on the observed axes, \(A=6,\ \xi=\lambda=1/100,\ \gamma=1/2500\) and the same polynomial menus of fixed packet size as in [the original choices](Yin_C_F0566_v1.md#choices).
Use its fractions to set the single-frame, force and recovery tests, including the combined source counts for two central sites if used.
Here \(m'=(m+p)L_1\), with \(m\) the auxiliary count, \(L_1\) the grouping length from the box estimate, and primary packet length greater than \(4(8+4)2^{m'}\).
Impose the original cuts including fraction \(1/1000\) for the two-center trial and every smaller fixed fraction required for the exterior order.
The [ordered selection](Yin_C_F0523_v1.md#selection) allows a fixed number of central sites removed, since all size and cut arguments there use the remaining set of size at least \(0.9n\) and the corresponding eligible cuts.
Use the [regular labels and surjection proof](Yin_C_F0571_v1.md#surjection) with all scores zero and \(rR\) rows in the determinant of observations from the auxiliary list.
For each deletion choose \(rR\) orthonormal directions on the prescribed kernel using (3), independently of the exterior center.
The raw vectorized polynomial determinant on these directions is one at the assignment given by the adjoint of the matrix of directions.
Thus its coefficient norm is bounded below, and after the padded frame normalization this costs at most a fixed power of \(n\) by minimum stretch.
The separate site test at each good parameter gives determinant modulus at least \(e^{-2b^3}\) outside fractions summing to less than \(1/100\) over all deletions.
The cofactors cost at most \(e^{O_R(g_0+w)}\) under the lower bound on \(|d_*|\) below.
By the annulus lower bound and (5) the base has \(|d_*|\ge e^{-g_0}\) except on mass \(o(1)\).
Impose this condition also when testing availability of the right inverse at the alternative.
For each member label a site regular if all tests pass there on mass at least \(3/4\).
The \(0.99\) input mass and averaging leave at least \(n/2\) available regular sites per member.
Use equal labels, so at each supplied mark both alternatives have common passing mass at least \(1/2\) with the base \(s\), separately for each alternative.
On that mass apply (1) and (6) to the Pfaffian with the ordered extra pair \(j,k\), taking minus twice column \(k\) of the result.
We get
\[
         \operatorname{dist}_\square\big(U_s^0 H_j(S_s^0),\mathcal W_s\big)
                                             \le e^{a-t+O_R(g_0)}       \tag{7}
\]
simultaneously for all the \(j\) in (2).
Indeed the inverse cost is a fixed power of \(n\), of \(e^{b^3}\) and of the response upper bound \(e^{g_0+O_R(w)}\).
Use the actual active block inverse to remove that block from the row sums in (7).
No comparison between the heights of the two members was used.

Use the [one direction per center](Yin_C_F0566_v1.md#directions) constructed from \(d_* F_i^0\) with \(rR\) scalar forms.
For each \(j\), the data at a leaf \(l\) are the Boolean coefficients through degree \(2\nu+1\) on the observed axes of
\[
                 [\,e^{-a}d_*^{\nu+1} F_l^0 H_j(S_s^0)\,]_1 .
\]
They are polynomial in the field generators of degree \(O_R(n)\), by the bordered minor formulas for \(d_* f,d_* S\).
They have supremum \(e^{O_R(w)}\) by (6) when \(\nu\ge1\), since the combined power needed on \(f\) and \(H_j\) is \(1+1/\kappa\le\nu+1\).
For \(\nu=0\) the column \(H_j\) is constant and the same bound follows directly.
The observation direction is common at each center for both alternatives.
As in [the recovery proof](Yin_C_F0566_v1.md#recovery), its direction condition follows off relative area \(O_R(w/g_0)\) from submean on \(d_*\) and the single-frame tests of the padded columns, taking the submean threshold with the fixed degree of the direction polynomial.
Apply [annulus transfer](Yin_C_F0492_v1.md#statement) to (7) after weighting by this direction and the indicated scalings.
The loss in the exponent is \(o(n)\), uniformly at the fixed choices.
Subtract the alternatives and divide by the distinguished scalar weight as in that proof.
The marked observation test now applies at exponent \(t-o(n)\).

The zero coefficients are the first channels of
\[
                 Z_j=e^{-a}d_*^{\nu+1}\binom{I_R}{f(0)}
                                           H_j(S_s(0)),\qquad j\notin I .
\]
Their joint minimum stretch is at least \(e^{-g_0}\) off relative area \(O_R(w/g_0)\) by the central rows in \(I^c\) and submean on the common scalar \(e^{-a}d_*^{\nu+1}\Phi_I(S_s(0))\), bounded above by (6) and below at \(z_*\).
Their residuals under \(L\) have norms at most \(e^{-t+O_R(w)}\) by the second bound of (6), and are supported at the central coordinates.
The same [scalar recovery](Yin_C_F0523_v1.md#statement) gives projected norms at most \(e^{-t+o(n)}\) on good points off relative area \(\omega/10+O_R(n^{-\rho}+w/g_0)\).
For each of the fixed \(d\) columns there are \(O(n^{2/100})\) families of points, each costing at most \(C n^{12/100}\) additional dimensions.
Their sum fits the \(n^{1/4}\) allowance.
Consequently the plane of the \(Z_j\) has residual and projected norm at most \(e^{-t+o(n)}\).
The slack in the disk requirement accommodates the annulus transfer loss and rational approximations.
The comparison was on a single exterior event of polynomial probability, larger than the sum of the fixed ordered-selection exceptions and the marked observation exceptions even after including all bipartitions by a union bound, so the assumed failure probability is impossible.

Apply the [disk integration argument](Yin_C_F0566_v1.md#area) including the annulus average and the finite union over \(d\).
When (4) holds, the projection of the recovered plane onto the first \(d\) singular directions has minimum stretch at least \(1/2\), since the off-plane component costs at most \(e^{-t+u+\alpha n+O(w)}\).
In the [descending estimate](Yin_C_F0540_v1.md#projection) start above \(R\) with the projection from \(r+1\), then descend by steps of \(\kappa\).
For \(c_j=e^{\ell_j}\|P\pi_j\|\) using the first \(j\) right singular columns and the enlarged complementary projection \(P\), the lift of cost two gives
\[
            c_d\le 2 e^{\alpha n+O(w)}
                      \left(1+e^{\ell_{h+1}}+\sum_{j>d}^h c_j\right)
\]
on (4) by applying the projected tail to its residual.
In the alternating case \(c_{d+1}\le c_{d+2}\) by equal singular values on the next pair.
Off (4) use \(c_d\le e^{100\alpha n+O(w)}c_{d+\kappa}\) by the height bounds.
This yields one-sided projected inverse norm at most \(e^{O_R(\alpha n)+o(n)}\).
Because \(L^{\mathsf T}=-L\), its inverse and the transposed inverse differ by a sign, so the same output projection works for both.
Sending \(\alpha,\omega\) and dimension allowances to zero on compact exhaustions gives \(e^{o(n)}\) in area with removed dimension \(o(n)\).
Pass to the true inverse by the ordinary approximation and include \(T'\).
The [comparison at cutoff \(r\)](Yin_C_F0540_v1.md#statement), including the original omitted set and both original additional spaces, now has vanishing normalized projected logarithms in area.
Its scalar replacement and the [fixed exponent criterion](Yin_C_F0506_v1.md#limit) give the claimed centered local norms.
This argument uses signs on the actual field-invertible sizes and does not provide sign preservation under added Gaussian noise.

## Current assessment

[Selected decision](#decision-forms-reviewed)

## Assessment history

### Decision forms-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:45 |
| status | open |
| reason | The rank of a Pfaffian derivative is tested through a specific column, with the same analytic observations for every comparison. The transfer to the true inverse and the two exact sign assertions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed sizes](#statement) | Both transpose signs at every active rank on the indicated field-invertible sizes. |
| argument | [Coordinates](#argument) | Whole argument including the successful-member sign test. |
| support | [Two sizes of blocks](#change) | Rectangular version of the derivative estimate. |
| support | [Pfaffian derivative](#signed) | Principal polynomial gradient and its column identity. |
| support | [Paired centers](#pairs) | Padded lists and widths. |
| support | [Leading even planes](#planes) | Disk tests, selection and heights. |
| support | [Polynomial weights](#weights) | Two analytic expressions for the responses and residuals. |
| support | [Full recovery](#recovery) | Two alternatives, annulus transfer, pair descent and scalar replacement. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry hypotheses. |
| dependency | [exact and nonzero projective comparison](Yin_C_F0571_v1.md#assembly) | Use in the common-size assembly. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [two-candidate mark law](Yin_C_F0441_v1.md#statement) | Exclusion of a marked coefficient of neither type. |
| dependency | [ordinary parity argument](Yin_C_F0572_v1.md#ordinary) | Alternating correction and transfer of all ordinary tests. |
| dependency | [comparison for symmetric ordinary matrices](Yin_C_F0571_v1.md#statement) | Positive sign including the scalar change. |
| dependency | [single-frame elimination](Yin_C_F0567_v1.md#argument) | Sign uses in the symmetric deletion proof. |
| dependency | [linear response comparison](Yin_C_F0571_v1.md#comparison) | Sign uses in the symmetric derivative test. |
| dependency | [the projection beyond the marked rank](Yin_C_F0540_v1.md#ordinary) | Projection with a general active block. |
| dependency | [paired principal deletions](Yin_C_F0572_v1.md#statement) | Order twice the active rank. |
| dependency | [paired singular values](Yin_C_F0511_v1.md#pairing) | Pairing at every regular evaluation. |
| dependency | [the cut and exposure argument](Yin_C_F0572_v1.md#primary) | Common two-star product and remaining exterior selection. |
| dependency | [Boolean cofactor derivative estimate](Yin_C_F0570_v1.md#response) | Signed derivative applied with rectangular observations. |
| dependency | [ordinary homogeneous polynomial test](Yin_C_F0539_v1.md#statement) | Derivative and direction tests on ordinary frames. |
| dependency | [two-site test](Yin_C_F0572_v1.md#tests) | Paired exterior coordinates. |
| dependency | [two sets of axes and disk convention](Yin_C_F0571_v1.md#disk) | Disk tests and area budgets. |
| dependency | [ordinary heights and good disks](Yin_C_F0540_v1.md#columns) | Height conventions. |
| dependency | [grouping by a polynomial maximum](Yin_C_F0566_v1.md#primary) | Subcube of comparable principal Pfaffians. |
| dependency | [marked observation test](Yin_C_F0522_v1.md#statement) | Simultaneous families of observation spaces. |
| dependency | [the original choices](Yin_C_F0566_v1.md#choices) | Constants, packet counts and menus. |
| dependency | [ordered selection](Yin_C_F0523_v1.md#selection) | Choice of two comparisons. |
| dependency | [regular labels and surjection proof](Yin_C_F0571_v1.md#surjection) | Single-frame determinant and equal labels. |
| dependency | [one direction per center](Yin_C_F0566_v1.md#directions) | One polynomial direction for the quotient. |
| dependency | [the recovery proof](Yin_C_F0566_v1.md#recovery) | Direction visibility and scalar observations. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Transfer of weighted observations. |
| dependency | [scalar recovery](Yin_C_F0523_v1.md#statement) | Output spaces from the leaf sets. |
| dependency | [disk integration argument](Yin_C_F0566_v1.md#area) | Probability estimates and summation. |
| dependency | [descending estimate](Yin_C_F0540_v1.md#projection) | Projected inverse expansion from the next index. |
| dependency | [comparison at cutoff \(r\)](Yin_C_F0540_v1.md#statement) | Fixed cutoff and prescribed scalar term. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade to all finite local powers. |

### Decision forms-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:54 |
| status | proved |
| reason | The reflection identities are needed on successful changes. At an alternating block the paired principal tests and the Pfaffian derivative recover the leading planes two indices at a time with polynomial weights. Independent review confirms both signs and the transfer on the stated field-invertible sizes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed sizes](#statement) | Both transpose signs at every active rank on the indicated field-invertible sizes. |
| argument | [Coordinates](#argument) | Whole argument including the successful-member sign test. |
| support | [Two sizes of blocks](#change) | Rectangular version of the derivative estimate. |
| support | [Pfaffian derivative](#signed) | Principal polynomial gradient and its column identity. |
| support | [Paired centers](#pairs) | Padded lists and widths. |
| support | [Leading even planes](#planes) | Disk tests, selection and heights. |
| support | [Polynomial weights](#weights) | Two analytic expressions for the responses and residuals. |
| support | [Full recovery](#recovery) | Two alternatives, annulus transfer, pair descent and scalar replacement. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry hypotheses. |
| dependency | [exact and nonzero projective comparison](Yin_C_F0571_v1.md#assembly) | Use in the common-size assembly. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [two-candidate mark law](Yin_C_F0441_v1.md#statement) | Exclusion of a marked coefficient of neither type. |
| dependency | [ordinary parity argument](Yin_C_F0572_v1.md#ordinary) | Alternating correction and transfer of all ordinary tests. |
| dependency | [comparison for symmetric ordinary matrices](Yin_C_F0571_v1.md#statement) | Positive sign including the scalar change. |
| dependency | [single-frame elimination](Yin_C_F0567_v1.md#argument) | Sign uses in the symmetric deletion proof. |
| dependency | [linear response comparison](Yin_C_F0571_v1.md#comparison) | Sign uses in the symmetric derivative test. |
| dependency | [the projection beyond the marked rank](Yin_C_F0540_v1.md#ordinary) | Projection with a general active block. |
| dependency | [paired principal deletions](Yin_C_F0572_v1.md#statement) | Order twice the active rank. |
| dependency | [paired singular values](Yin_C_F0511_v1.md#pairing) | Pairing at every regular evaluation. |
| dependency | [the cut and exposure argument](Yin_C_F0572_v1.md#primary) | Common two-star product and remaining exterior selection. |
| dependency | [Boolean cofactor derivative estimate](Yin_C_F0570_v1.md#response) | Signed derivative applied with rectangular observations. |
| dependency | [ordinary homogeneous polynomial test](Yin_C_F0539_v1.md#statement) | Derivative and direction tests on ordinary frames. |
| dependency | [two-site test](Yin_C_F0572_v1.md#tests) | Paired exterior coordinates. |
| dependency | [two sets of axes and disk convention](Yin_C_F0571_v1.md#disk) | Disk tests and area budgets. |
| dependency | [ordinary heights and good disks](Yin_C_F0540_v1.md#columns) | Height conventions. |
| dependency | [grouping by a polynomial maximum](Yin_C_F0566_v1.md#primary) | Subcube of comparable principal Pfaffians. |
| dependency | [marked observation test](Yin_C_F0522_v1.md#statement) | Simultaneous families of observation spaces. |
| dependency | [the original choices](Yin_C_F0566_v1.md#choices) | Constants, packet counts and menus. |
| dependency | [ordered selection](Yin_C_F0523_v1.md#selection) | Choice of two comparisons. |
| dependency | [regular labels and surjection proof](Yin_C_F0571_v1.md#surjection) | Single-frame determinant and equal labels. |
| dependency | [one direction per center](Yin_C_F0566_v1.md#directions) | One polynomial direction for the quotient. |
| dependency | [the recovery proof](Yin_C_F0566_v1.md#recovery) | Direction visibility and scalar observations. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Transfer of weighted observations. |
| dependency | [scalar recovery](Yin_C_F0523_v1.md#statement) | Output spaces from the leaf sets. |
| dependency | [disk integration argument](Yin_C_F0566_v1.md#area) | Probability estimates and summation. |
| dependency | [descending estimate](Yin_C_F0540_v1.md#projection) | Projected inverse expansion from the next index. |
| dependency | [comparison at cutoff \(r\)](Yin_C_F0540_v1.md#statement) | Fixed cutoff and prescribed scalar term. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade to all finite local powers. |
| review | [Independent review](../audits/reviews/Yin_R_F0577_v1.md#finding) | Independent review of the centered comparison on exact symmetric and alternating sizes at every active rank. |
