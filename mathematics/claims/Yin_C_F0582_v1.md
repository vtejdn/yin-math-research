---
author: Yin
---

# Projecting the small singular directions up to the precision of a transpose relation

<a id="statement"></a>
## A signed defect with a prescribed rank allowance

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and arbitrary coupling across sizes.
Let
\[
                         M=I_n\otimes A_0+\sum_j W_j\otimes A_j
\]
be strictly expanding of channel order \(q\) over the fixed algebraic extension of \(\mathbb C(z)\).
Assume noise is present, and mark one coefficient of least active rank \(r\ge2\).
Use fixed channel coordinates in which that coefficient is \(\operatorname{diag}(B,0)\), with \(B\) invertible of order \(r\).
All channel changes are over the field.
One can also work after a deterministic simultaneous diagonal unitary conjugation of the inputs at each size.

Take a sign \(\tau=\pm1\), a fixed complex basis \(b_1,\ldots,b_d\) of the span of all channel entries including the drift, and a deterministic rank allowance \(j_n=o(n)\).
Put
\[
 M-\tau M^{\mathsf T}=\sum_{\nu=1}^d b_\nu F_\nu,\qquad
                  \epsilon_n=\max_\nu s_{j_n+1}^\downarrow(F_\nu),
                   \qquad \lambda_n=\log^-\epsilon_n,                 \tag{1}
\]
where the \(F_\nu\) are numerical matrices, the order is decreasing and \(\log^-0=+\infty\).

Use the ordinary sites specified below and the [principal approximation](Yin_C_F0509_v1.md#ordinary), with changed omitted block \(H\), ordinary Schur complement \(L\) of order \(N=q|O|\) on the ordinary sites \(O\), and
\[
         L^{-1}=\sum_{i=1}^{N}s_i^{-1}y_i\widetilde y_i^{\mathsf T},
       \quad s_1\le\cdots\le s_N,\qquad \ell_i=\log^-s_i,\qquad
                           m_i=\min(\ell_i,\lambda_n).
\]
Use sizes with \(H,L\) invertible over the field, and their regular evaluations.
For each fixed \(\delta>0\) and arbitrarily small dimension allowance as a fraction of \(n\), almost surely there are ordinary level-independent removed spaces within the allowance, with orthogonal complementary projections \(P,\widetilde P\), such that
\[
 \max\left(\|P|_{\operatorname{span}(y_1,\ldots,y_a)}\|,
     \|\widetilde P|_{\operatorname{span}(\widetilde y_1,\ldots,\widetilde y_a)}\|\right)
                          \le e^{-m_a+\delta n}
                                \qquad (2\le a\le r).                  \tag{2}
\]
At the first index we have
\[
            \max(\|P y_1\|,\|\widetilde P\widetilde y_1\|)
                                    \le e^{-m_1/2+\delta n}             \tag{3}
\]
for \(\tau=1\).
For \(\tau=-1\) this last estimate holds on points satisfying either
\[
           \ell_1\le2\ell_2+\delta n,\qquad\text{or}\qquad
              \|y_1\wedge\widetilde y_1\|\ge e^{-m_1/2+\delta n}.        \tag{4}
\]
Use Borel paired bases in ties.
All these estimates hold on each fixed compact regular region on every sheet off vanishing base area, allowing the usual finite exclusions.

For the comparison on field-invertible sizes of \(M\), the following in particular holds almost surely.

* For \(\tau=1\), if \((\ell_1-\lambda_n)^+/n\to0\) in area with the same conventions, then there are real \(c_n\) common to all disks and sheets with
\[
               n^{-1}\log|\det M|-c_n\longrightarrow q\,l(M(s))          \tag{5}
\]
  in every finite local \(L^v,\ v\ge1\), taking the maximum absolute error over the sheets.
  Use the free standard semicircular tuple \(s\) and normalized free channel trace in \(l\).
* For either sign, if \((\ell_2-\lambda_n)^+/n\to0\) in area, then the limit in (1) of the [projected determinant comparison](Yin_C_F0540_v1.md#statement) holds at cutoff one with both additional inclusions.

Use either implication also along subsequences on the path satisfying its premise.
For \(\operatorname{rank}(M-\tau M^{\mathsf T})\le h_n=o(n)\) over the field, with \(h_n\) prescribed deterministically, both numerical premises hold with \(j_n=d h_n\).
In particular (5) holds on all such sizes for the positive sign, including when a correction through exceptional sites destroys the ordinary symmetry.
The same conclusion allows any fixed finite menu of the indicated changes of coordinates.
On the low-rank event one can omit the assumed marked block form by the argument below.
This extends the [exact symmetric comparison](Yin_C_F0574_v1.md#statement) and leaves the sign cancellation at a close leading pair for \(\tau=-1\) and the large numerical error regime open in the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## Preparation of the ordinary sites and the marks

Use the [numerical preparation](Yin_C_F0545_v1.md#statement) for \(M-\tau M^{\mathsf T}\), now with arbitrary marked rank.
We specify the adaptations.
The \(F_\nu\) have transpose sign \(-\tau\).
Take the deterministic lower \(n^{-4}\)-quantile \(u_n\) of \(\epsilon_n\) as in the [independent switch proof](Yin_C_F0545_v1.md#argument).
Thus \(\mathbb P(\epsilon_n<u_n)\le n^{-4}\).
The matching argument there is unchanged because changing an upper block and its signed transpose on a disjoint pair contributes the same singular values for either sign.
Consequently off a deterministic set \(I\) of \(o(n)\) sites the sum over unordered pairs of probabilities that two independent copies differ in some coefficient block by more than \(2u_n\) is \(o(n)\).

In the [fixed-center argument](Yin_C_F0545_v1.md#centers) complete the fixed centers with signed transposes, and keep the original diagonal blocks outside \(I\).
Write \(P_*\) for the endpoints of failed center tests off \(I\).
A deterministic size bound \(p_n=o(n)\) holds for \(P_*\) outside failures smaller than every inverse polynomial.
On \(|P_*|\le p_n\) the discrepancy off \(I\) consists of a matrix supported on \(P_*\) and a matrix of norm at most \(2nu_n\) for each coefficient.
As there let \(\mathcal L\) be the span of the channel components of the first \(j_n+q p_n\) left singular vectors of those fixed-center matrices and their conjugates.
It is specified before the off-diagonal entries and has dimension \(o(n)\).
Use the same [enlarged site estimates](Yin_C_F0545_v1.md#sites), including \(I\) in the omitted set \(T\), with initial interval \(A\), ordinary sites \(O=T^c\) and
\[
  \mathcal J=\sum_j\operatorname{ran}W_{j,O,T},\qquad
  \mathcal E=\left(\pi_O(\mathcal L+\mathbb C^{P_*})+
                    \mathcal J+\overline{\mathcal J}\right)\otimes\mathbb C^q .
\]
Here \(\pi_O\) restricts to \(O\).
The site argument there uses the deterministic dimension bound on \(\mathcal L\), the endpoint bound with \(P_*\cap A\) determined before the remaining ordinary product, and the two old output ranges.
It does not use a symmetry of the fixed centers.
It supplies the [polynomial site test modulo the enlarged space](Yin_C_F0545_v1.md#visibility) for the original equations, with the original residual bound \(e^{-b^4}\), \(b=\log n\).
Writing \(M_0=M_{O,O}\), on the size and quantile tests we have on each compact regular patch
\[
              \|\pi_{\mathcal E^\perp}(M_0-\tau M_0^{\mathsf T})\|
                                                  \le C n\epsilon_n .  \tag{6}
\]
Indeed the compression of the defect coefficients off \(I\) gives the same upper bound \(\epsilon_n+2nu_n\) at decreasing index \(j_n+q p_n+1\) of the fixed-center matrices.
Their leading columns, the failed endpoints and the correction through \(T\) are covered by \(\mathcal E\).
The principal correction in \(L\) keeps the two original ordinary ranges.
In particular its range and transpose range lie in \(\mathcal E\).

For the [marks](Yin_C_F0441_v1.md#statement) on the marked input keep only pairs away from \(I\) for which both candidates pass the fixed-center test in all coefficients.
The expected number of lost eligible pairs off \(I\) is at most \(n/b_n\) times the preceding \(o(n)\) sum, since each candidate has weight at least \(b_n/n\).
Here \(b_n/n\) is the original mark probability.
The independent cut bounds after this thinning and the upper count bounds hold by the fixed-center proof.
The two possible choices on a retained pair change every defect coefficient block by at most \(4u_n\).
In particular on a fixed compact chart each such change in \(M\) satisfies the signed transpose relation up to \(C u_n\) in norm, for every marked rank.
On the size and quantile event its cost is at most \(C\epsilon_n\).

Use the usual order of exposure for the original sites and principal change.
Expose the other inputs, candidates and nonretained marks as needed to fix \(P_*,\mathcal E\).
Neither value of a retained mark can cause a failed center test, so this preserves the independent product on the remaining eligible pairs.
Starting with the [ordinary available sites and force test](Yin_C_F0523_v1.md#proof), remove \(o(n)\) more sites so that on any bounded required number of their coordinate blocks projection onto \(\mathcal E\) has norm at most \(1/2\).
Use the trace bound on this fixed space of dimension \(o(n)\) with a sufficiently slowly increasing source count.
Expose all marks outside the remaining available sites.
For every fixed primary cube and its exterior comparisons involving a bounded number of switches, changes in \(\epsilon_n\) cost at most \(C u_n\) by (1) and the singular value Lipschitz bound.
This conclusion applies before taking logarithms and also at zero.
All later probability tests use the unconditioned retained product and impose the quantile bound on each member.

On the specified rank event choose \(d\) fixed regular evaluations whose basis evaluation rows are independent.
The evaluations have rank at most \(h_n\) by the minors, so each \(F_\nu\) has rank at most \(d h_n\).
Thus \(\epsilon_n=0\) there.
For the asserted coordinate relaxation apply this preparation to the unnormalized marked coefficient \(C\) first.
Almost surely eventually on the event, \(u_n=0\) and there is a retained pair.
Its two candidates with nonzero scalar difference \(w\) satisfy \(w C=\tau\bar w C^{\mathsf T}\).
Thus \(C\) is symmetric or alternating.
Congruence puts its radical last, giving the specified invertible block by the [marked coordinate argument](Yin_C_F0574_v1.md#argument).
It preserves the field rank of the defect.
Use the preparation anew in those fixed coordinates for (2)–(5).

<a id="disk"></a>
## Capping the exponents and measuring the first angle

Use the [ordinary projection estimates](Yin_C_F0540_v1.md#ordinary) above \(r\), including the [ordinary tail](Yin_C_F0502_v1.md#statement).
These use the original ranges and the initial site construction, which the enlarged preparation retains.
In the star calculation the fixed \(B\) acts immediately before the leaf sum and is removed by \(B^{-1}\) after using the transpose witness, as in the [all-index argument](Yin_C_F0571_v1.md#argument).
In particular for \(h=\lceil400 q^2 b\rceil\) we start with level-independent projections in both orientations such that
\[
 e^{\ell_i}\|P|_{\operatorname{span}(y_1,\ldots,y_i)}\|\le e^{2n/b^2}
                  \quad(r<i\le h),\qquad \ell_{h+1}=O(b^2)
\]
and the transposed bounds, off vanishing area.
They can use an arbitrarily small dimension allowance as a fraction of \(n\).
The available site subsets for the new experiments need not be used for these initial projections.

Induct downwards from \(a=r\) to \(a=1\).
Fix a chart on a regular sheet, \(0<\alpha<\delta/500\) and a small area allowance \(0<\omega<1/10\).
Require the estimates for \(a<i\le r\) at exponent \(\alpha n\) in place of \(\delta n\) together with the preceding initial estimates.
Call points passing these tests qualified.
As in the [Borel disk requirement](Yin_C_F0571_v1.md#disk), use single-member choices with slack, starting with stricter induction allowances, and use rational complex spans for additional removals.
The qualification losses have vanishing area.
Throughout this step use the enlarged complementary projections after any further removals.

Use \(w=n^{1-1/1000},\ g_0=n/b^6,\ D\) of radius \(n^{-1/200}\), \(D_1=n^{1/2500}D,\ D^+=n^{1/2500}D_1\).
Write \(v_i\) for the log supremum over \(D^+\) of the largest order-\((N-i)\) minor modulus times \(|\det H|\), through \(i=2r+1\).
Use one further log supremum
\[
                   v_\angle=\log\sup_{D^+}
             \|\det H(\operatorname{adj} L-\operatorname{adj} L^{\mathsf T})\| ,
\]
using \(-\infty\) for zero.
The [bordered heights](Yin_C_F0524_v1.md#heights) give polynomials in the generators of degree \(O(n)\) for these expressions before taking norms and logarithms.
Thus the [oscillation estimate](Yin_C_F0500_v1.md#oscillation) applies to the extra height in exactly the same grid, also for the varying target dimension.
Require good points in \(D\), with all finite heights attained to within \(w\) and all necessary inverses defined, on at least \(1-b^{-60}\) of its area.
Except for disks of vanishing total area this holds almost surely by the original grid argument.

Set
\[
 t=v_a-v_{a-1},\qquad u=(v_{a+1}-v_a)^+,\qquad
                   m_*=\min(t,\lambda_n) .
\]
On good points \(t^+,u\) approximate \(\ell_a,\ell_{a+1}\) to within \(3w\).
Test only disks with
\[
   m_*\ge100\alpha n,\qquad
   t\ge\begin{cases}
           u+100\alpha n,&a\ge2,\\
           2u+100\alpha n,&a=1 .
        \end{cases}                                                    \tag{7}
\]
Otherwise (2) or (3) follows at qualified good points up to \(110\alpha n\) in the exponent, using the trivial bound or the bound at \(a+1\) and taking the minimum with \(\lambda_n\).

At \(a=1\) write \(\chi=\|y_1\wedge\widetilde y_1\|\).
At every good point on (7) the rank-one term and the remainder in the inverse give
\[
 \begin{split}
        \chi&\le e^{v_\angle-v_1+O(w)}+2 e^{-t+u+O(w)},\\
        e^{v_\angle-v_1-O(w)}&\le C \chi+2 e^{-t+u+O(w)} .
 \end{split}                                                          \tag{8}
\]
Indeed the norm of \(y_1\widetilde y_1^{\mathsf T}-\widetilde y_1 y_1^{\mathsf T}\) is \(\chi\), by a unitary change taking the first vector to a coordinate vector.
The cofactors have scale \(|\det H\det L|s_1^{-1}=e^{v_1+O(w)}\).
Call the angle large on this disk when \(v_\angle-v_1\ge-m_*/2\).
For a smaller angle, (8) and (7) give \(\chi\le e^{-m_1/2+O(w)}\) at good points, excluding the second condition in (4).
To cover also the first alternative of (4) throughout, one may impose the induction allowance at \(a=2\) of \(\alpha n\), giving
\[
        -m_2+\alpha n\le -m_1/2+\delta n/2+\alpha n
                    \qquad(\ell_1\le 2\ell_2+\delta n).
\]
Thus for \(\tau=-1,\ a=1\) test only large angles on (7).

On the disks requiring a test, seek (2) with exponent \(-m_*+10\alpha n\), or (3) with exponent \(-m_*/2+10\alpha n\), off relative area \(\omega\) among qualified good points.
Use common axes of the [two recovery estimates](Yin_C_F0523_v1.md#statement) at arbitrarily small dimension allowance once per chart and additional level-independent spaces of at most \(n^{1/4}\) dimensions per disk per orientation.
The gap gives unique leading \(a\)-planes where these tests are used.

<a id="angle"></a>
## A test on the first two active rows

We describe additional single-member tests when \(a=1\).
At a point satisfying the good height and gap conditions for that member, if
\(\chi\ge e^{-3m_*/4}\), use the isometry of the joint span of the two first right lines.
Its residual under \(M_0\) modulo \(\mathcal E\) has norm
\[
                        O\big((s_1+n\epsilon_n)/\chi\big)
                                          \le e^{-b^4}
\]
eventually on (7).
Indeed the two-column matrix with unit columns has minimum stretch at least \(\chi/\sqrt2\), and (6) transfers the transposed residual.
Thus the enlarged polynomial test gives
\[
            \|(\pi_2 y_1)\wedge(\pi_2\widetilde y_1)\|
                                              \ge e^{-b^3}\chi          \tag{9}
\]
outside any required small fraction of sites, where \(\pi_2\) uses that site's first two marked rows.
This uses the determinant of their restrictions on the isometry, then multiplication back by the two-column change of coordinates.
When the angular premise fails no joint test is required.
The availability of (9) is a Borel test at the indicated points with the same area convention as the enlarged polynomial test.

Use \(R=2r,\ k=R-a,\ J=\{a+1,\ldots,R\}\).
At the primary center the first \(r\) slots will change, and the other \(r\) will be fixed auxiliary slots.
For \(a\ge2\) choose all ordered \(j,l\le a\) with \(j\ne l\), and at \(a=1\) use \(j=l=1\).
For a central Schur matrix \(S\) of order \(R\) take
\[
 p(S)=\det S_{J,J},\qquad q_{lj}(S)=\det S_{(J,l),(J,j)},\qquad
                   H_j(S)=p(S)e_j-\iota_J\operatorname{adj}(S_{JJ})S_{J,j}.
\]
Thus \(S H_j(S)\) has only order-\((k+1)\) minors or zeros as entries.
As before \(\iota_J\) is coordinate insertion.
Use the [rank-one gradient](Yin_C_F0576_v1.md#columns) at each corner.
Its degree in the observed Boolean coordinates is at most \(4k\), and the degree in the matrix argument in that test is \(k+1\).

<a id="primary"></a>
## Three sites and two sets of variables

We specify the exposure for the disk failure argument.
Take \(p_1\ge 4k+(2rR+1)(4k+1)\) observed axes and \(m\) auxiliary axes, both fixed.
The comparison below will prescribe the \(r^2\) changing positions of two rectangular observations.
With the [Boolean derivative test](Yin_C_F0570_v1.md#statement) for \(R^2\) quadratic coefficients, \((p_1+1)R^2+8rR\) linear forms and weighted degree \(2k+2\), require
\[
              m-M_*\ge(p_1+2k+2)R^2+2r^2 ,
\]
where \(M_*\) is its deletion bound with no initial deletions.
This leaves the indicated \(2r^2\) dimensions after the exclusions of the [rectangular change](Yin_C_F0574_v1.md#change).

Fix an initial number \(m'\) large enough for two successive groupings if \(a=1\) and one otherwise, ending at \(p_1+m\) axes.
Use the [nonprincipal trial](Yin_C_F0579_v1.md#trial) with the mark probability and retained cuts above.
A primary site \(i_0\) contributes its first \(r\) coordinates as both rows and columns.
Delete additionally \(r\) rows at \(i_1\) and \(r\) columns at \(i_2\), their first marked coordinates, where the three sites are distinct.
For primary packet length \(k_1>4\cdot 2^{m'}(8+4)\), include source counts through \(3+2k_1 m'\) in the force, projection and polynomial tests.
All tests below concern fixed widths, degrees and site fractions, so take their finite union with those needed for the nonprincipal input.
Use the [two ordered alternatives](Yin_C_F0523_v1.md#selection) with center fraction \(1/2\) after removing the three stars, and exponent larger than \(12\cdot2^{m'}+12\).
Use the [marked observation test](Yin_C_F0522_v1.md#statement) with dimension \(\dim V_{4k+1}\) on \(p_1\) axes, \(A=6,\ \xi=\lambda=1/100,\ \gamma=1/2500\) in its notation.
Use both orientations, with a fixed smaller positive mark fraction and the original polynomial menus of the chosen packet length as in the [graph choices](Yin_C_F0566_v1.md#choices).
Write \(\kappa,\eta_0\) for the resulting visibility and recovery fractions.

At a specified \(z_*\in D\) suppose failure of the required disk assertion together with (7), the good point and member tests has probability greater than \(n^{-6}\).
The tests include the preparation, quantile and size requirements, unexpanded force and recovery, norm bound \(\|M_0\|\le n^3\) on the chart, and at least \(0.99n\) available sites.
At \(z_*\) use the [nonprincipal deletion bound](Yin_C_F0579_v1.md#different) with the original correction ranges.
Use also the two separate leading exterior determinants on the first \(a\) active rows at \(i_0\), of moduli at least \(e^{-b^3}\), and (9) where required.
The leading tests follow off arbitrarily small fractions by their small residuals.
Use the enlarged polynomial tests on \(D\) outside an arbitrarily small fixed relative area to be chosen after all fixed cube and graph sizes.
They include (9) at the varying points as applicable.
By averaging, designation of \(i_0\) can include that (9) when applicable holds there apart from an arbitrarily small prescribed relative area of \(D\).
Choose that area so its sum over \(2^{m'}\) corners is below \(\omega/50\).
Use sufficiently small site and area losses so all the requirements on triples leave fewer than \(10^{-3}n^3\) exclusions among available ordered distinct triples.

After the retained cuts, freezing leaves probability at least \(n^{-8}\) on some remaining product, by the exposure just proved.
The nonprincipal trial then gives fixed choices at the three stars, varying only the common one on \(2^{m'}\) corners.
Every corner satisfies all member and designation tests on a common exterior event of product probability at least \(n^{-12\cdot2^{m'}}\).
In particular restricting the nonprincipal test to the available sites only decreases its exceptional count.
This use of the unrestricted test needs no new comparison after conditioning on retained marks.
All three sites and the primary changes are held fixed in the exterior experiments.

<a id="heights"></a>
## Angular grouping and polynomial weights

At each exterior member the deleted matrix \(D_*\) is common to the corners and is invertible at \(z_*\).
The central block and affine borders are common over exterior members.
Use \(S\) for the corresponding \(R\)-square Schur matrix.
Use \(X,Y\) for the two lifts with the central identities as in the [common observation formula](Yin_C_F0576_v1.md#change), embedded in the ambient order by their respective deleted columns and rows.
Write \(v_i^\nu\) for the heights of a corner \(\nu\).
At \(z_*\),
\[
 \log|\det H\det D_*|=v_R^\nu+O_r(w),\qquad
       \log\big(|\det H\det D_*|\, |p(S^\nu)|\big)=v_a^\nu+O_r(w).
\]
The first follows from the passing deletion, and the second from restoring \(J\).
Indeed the \(a\)-fold principal cofactor at the common site has the two designated leading determinants as factors relative to the main exterior term, whereas the relative remainder costs at most \(s_a/s_{a+1}\) by (7).
This is the [principal pivot calculation](Yin_C_F0571_v1.md#primary) with the two different auxiliary slots of the present trial.

Group axes at \(z_*\) first on \(|p(S^\nu)|\) so that every retained value is within a fixed factor of its maximum.
For \(a=1\) group again on the modulus of
\[
               B(S)=e_2^{\mathsf T}\big(H_1(S)-H_1(S^{\mathsf T})\big).
\]
The zero polynomial needs no test and admits any distinct group strings.
Both scalar quantities before taking moduli have Boolean degree at most \(2k\).
The sign monomial and box proof for the principal pivot gives these groupings with dimensions chosen backwards from \(p_1+m\), since the counts of monomials grow polynomially in each initial dimension for fixed degree.
Previous comparability persists on any smaller cube.
Reverse axes to put a maximizer of \(v_{a-1}^\nu\) at zero.
Fix these finite choices over the exterior event by pigeonholing at a cost at most another power of \(n\).
The axes of the resulting cube are \(x,y\) in the two groups.
Throughout the rest of the proof use \(t,u,m_*,\epsilon_n,\lambda_n\) and the unsuperscripted heights of that zero corner for the individual exterior member.
Then \(v_R^\nu=v_R+O_r(w)\), \(v_a^\nu=v_a+O_r(w)\), \(t^\nu\ge t-O_r(w)\) and \(\epsilon_n^\nu\le C\epsilon_n\) by the retained switches.
In particular \(m_*^\nu\ge m_*-O_r(w)\).

Put
\[
              \rho=v_R-v_a,\qquad d_*=e^{-v_R}\det H\det D_* .
\]
On \(D^+\) we have
\[
 \begin{split}
     |d_*|,\quad\|d_*X\|_c,\quad\|d_*Y\|_c,\quad
      e^\rho\|d_*\wedge^k S\|_\square,\quad
      e^{t+\rho}\|d_*\wedge^{k+1} S\|_\square
                                                     &\le e^{O_r(w)},\\
        |d_*(z_*)|,\quad \min_\nu e^\rho|d_* p(S^\nu)|(z_*)
                                                     &\ge e^{-O_r(w)} .
 \end{split}                                                          \tag{10}
\]
As before the second line is required only at \(z_*\).
These are the [scaled minor bounds](Yin_C_F0571_v1.md#primary), with both complementary orders allowed by the [bordered determinant formula](Yin_C_F0504_v1.md#heights).
Use single differences for the affine coefficients.
The indicated scaled polynomials have degree \(O(n)\) in fixed generators, including the factor \(d_*\) only once per minor.

Hereafter use \(\lesssim\) for factors \(e^{o(n)}\) uniform at each fixed stage, allowing \(e^{C g_0}\).
By (10) and submean at \(z_*\), on \(D\) off relative area \(O_r(w/g_0)\), \(|d_*|,\ e^\rho|d_* p(S^\nu)|\ge e^{-g_0}\) at every corner.
Thus there for each observed corner \(\nu=(x,0)\) the normalized vectors
\[
     h_j=H_j(S^\nu)/p(S^\nu),\qquad
     h'_l=H_l((S^\nu)^{\mathsf T})/p(S^\nu)
\]
have norms \(\lesssim1\), and their lifts \(X^\nu h_j,Y^\nu h'_l\) have norms \(\lesssim1\) and residuals under \(L^\nu,(L^\nu)^{\mathsf T}\) bounded by \(e^{-t+o(n)}\), respectively.
Each residual is on the respective central coordinates.
Each lift equals its normalized vector on the respective deleted slots and has its designated coordinate one.
At the common active slots both orderings agree.

<a id="angles"></a>
## Comparing the lifted and the observed angles

Take \(a=1\) and retain the good points of every corner and the points passing (9) wherever required at \(i_0\).
The additional loss is at most \(\omega/50+O_r(b^{-60})\).
Use \(h,h'\) in this paragraph for \(h_1,h'_1\) at an individual corner and \(U=X^\nu h,\ V=Y^\nu h'\).
In this case the residual bound at that corner improves to \(\lesssim e^{-t^\nu}\).
Indeed the sole remaining minor is \(\det S^\nu\), and the residual after normalization has modulus \(|\det S^\nu/p(S^\nu)|\).
Use that corner's own height \(v_0^\nu\) in (10), and \(v_1^\nu=v_1+O_r(w)\).
Consequently \(U,V\) differ from multiples of the corresponding unit leading vectors by at most
\[
                        e^{-t^\nu+u^\nu+o(n)}
                         \le e^{-t^\nu/2-50\alpha n+o(n)} .
\]
This follows by dividing their residuals by the second singular value of the **same corner**.
The multipliers are bounded above and below up to subexponential factors by the norm bounds and the first coordinate one.
The estimates apply also at \(z_*\) since the designation there includes (9) and the bounds of (10) hold there.

If \(\chi^\nu<e^{-3m_*^\nu/4}\), normalization by the first coordinate gives
\[
                         \|U-V\|\lesssim e^{-m_*/2}.
\]
Indeed two unit columns of wedge norm \(\chi^\nu\) differ up to phase by at most \(\sqrt2\chi^\nu\), and their first coordinates after the indicated approximations have moduli bounded below up to subexponential factors.
Otherwise (9) gives minimum stretch at least \(e^{-b^3}\) for restriction to the first two active rows on the joint two-plane.
Applying this to the difference after removing both errors gives, in all cases,
\[
                 \|U-V\|\lesssim
               \|\pi_{\rm act}(h-h')\|+e^{-m_*/2},                    \tag{11}
\]
where \(\pi_{\rm act}\) takes the first \(r\) slots.
For a small angle of the base in the sense of (8), the base itself has \(\|U-V\|\lesssim e^{-m_*/2}\) by (8) and the same normalization.
For a large angle of the base, (8) gives \(\chi(0,z_*)\gtrsim e^{-m_*/2}\).
Consequently (9) on that base gives
\[
                  |e_2^{\mathsf T}(h-h')|\gtrsim e^{-m_*/2}
                                                        \quad(z=z_*).
\]
Indeed the determinant of the restricted lifted pair is this difference up to sign, and the approximation errors just bounded are negligible.
The grouping of \(B\) and of \(p\) gives the same lower bound at \(z_*\) for every retained corner.

This lower bound persists at the retained variable points, at subexponential cost.
To see this use at each corner the **upper** bound from (8) for \(\chi^\nu\) at \(z_*\).
The difference of the two first-coordinate normalized lifts there is at most
\(\lesssim\chi^\nu+e^{-t^\nu/2-50\alpha n+o(n)}\).
Thus the lower bound forces \(e^{v_\angle^\nu-v_1^\nu}\gtrsim e^{-m_*/2}\).
At each variable good point of this same corner, (8) in the other direction gives \(\chi^\nu\gtrsim e^{-m_*/2}\).
This exceeds \(e^{-3m_*^\nu/4}\) eventually because of (7).
Use (9) and the determinant again.
In particular throughout the large-angle case we have
\[
     |e_2^{\mathsf T}(h-h')|\gtrsim e^{-m_*/2},\qquad
             \|U-V\|\lesssim\|\pi_{\rm act}(h-h')\|                    \tag{12}
\]
at all the retained corners and points.
This use of the separate angle height avoids any coefficient loss proportional to \(m_*/n\) when the exponent is arbitrarily large.

<a id="regularization"></a>
## Using the actual columns in the analytic observation

For an exterior member let
\[
                        \beta=e^{-m_*+2\alpha n}.
\]
This is constant across the spectral disk and belongs to \((0,1)\) by (7).
Use the [regularized common prescription](Yin_C_F0580_v1.md#statement) with \(\epsilon=\beta,\ \xi=\alpha/10\) in its notation.
Its test constant \(\xi\) is independent of the graph exponents.
For a corner \(\nu=(x,0)\), abbreviate \(S_x=S^\nu\), and take the matrix polynomial
\[
     P_x(W)= e^{2\rho}
                \big(p(S_x) q_{lj}(W)-q_{lj}(S_x)p(W)\big) .
\]
The trace gradient at \(W=S_x\) is
\[
                         A(x)=e^{2\rho}H_j(S_x) H_l(S_x^{\mathsf T})^{\mathsf T}.
\]
Use the superscript \(0\) on the lifts for their restriction to \(y=0\).
The scaled lists and gradient used for observations are
\[
              \mathcal X=d_* X^0,\qquad
              \mathcal Y=d_* Y^0,\qquad
              \mathcal A=d_*^2 A,\qquad
                 \mathcal Z=\mathcal X\mathcal A+\tau\mathcal Y\mathcal A^{\mathsf T}.
                                                                         \tag{13}
\]
They are polynomials of degree \(O(n)\) in the generators, bounded above by \(e^{O_r(w)}\) on \(D^+\) by (10).
The gradient formula uses the rank-one identity even at singular pivots by polynomial continuation.
It is enough to use it where \(D_*\) is invertible to obtain the scaled polynomial.
The Boolean degree of \(\mathcal Z\) in the observed axes is at most \(4k+1\).

At the good variable points retained above, the [source equation test](Yin_C_F0580_v1.md#forces) applies to \(\mathcal X,\mathcal Y\).
Indeed the norm of the unscaled lists is \(\lesssim1\) by the lower bound on \(|d_*|\).
All central coordinates of the residuals are allowed.
The positive differences away from the three primary sites have disjoint leaf supports on the marked input, of minimum stretch at least \(c/n\) on the \(r\) active slots, and vanish in the other \(r\) slots.
After converting the transpose by \(\tau\), their discrepancies are bounded by \(C u_n\), since each packet has fixed size.
The error bound (6) and these discrepancies are at most \(e^{-5\xi n}\beta\) for large \(n\), because \(u_n\le\epsilon_n\le e^{-m_*}\) on (7).
The scalar \(d_*\) and its inverse cost \(\lesssim1\).
Thus the truncated isometry has the required residual for the enlarged polynomial test.
Use widths up to \(2R(p_1+1)\), all positive ranks thereof and the fixed degree of the observation row, with site losses below \(\kappa/2\).
A truncation of rank zero is excluded by the positive prescriptions.

For \(a\ge2\) take \(\eta=0\) in (4) of that regularized test.
The two different active coordinates \(j,l\) give its comparison by the [active cofactor consequence](Yin_C_F0580_v1.md#application).
When \(a=1\) and the angle is large, use (12) to take \(\eta=0\) as well.
For the remaining case use (11) and \(\eta=\sqrt\beta\).
All uses are at the good variable points, where \(e^\rho |p(S^\nu)|\), \(|d_*|\) and their inverses cost \(\lesssim1\).

For each choice of \(j,l\), use the row \(\mathfrak a_i\) and the volume \(\Gamma\) in that test with (13) and regularizing block \(\beta I_{2rR}\).
The row functions are polynomials of degree \(O(n)\) in the generators.
They use only the actual lists.
In particular the tags use two positive changes of the first active slot.
The bound at each unit functional on the row, away from its site exceptions, is
\[
             |\mathfrak a_i^{\mathsf T}P_0|\gtrsim \Gamma\,\zeta,
                  \qquad
             \zeta=
                 \begin{cases}
                   \sqrt\beta,&a=1\ \text{and the angle is small},\\
                   1,&\text{otherwise}.
                 \end{cases}                                          \tag{14}
\]
We will use a quantitative version of the subexponential convention for this lower bound.
Each loss here may be taken to be at most \(e^{g_0/100}\) in total, after decreasing the constants in the submean thresholds.
Indeed the force and frame bounds use polynomial factors in \(n\), \(e^{O_r(b^4+w)}\), the reciprocals in (10), and the bounds on the normalized columns and on the restriction in (9).
For (11)–(12), the angle height comparison and the exponential slack there cost at most \(e^{O_r(b^4+w)}\) times fixed powers of these same reciprocals.
The regularized estimate uses fixed powers of the input costs and site factors \(e^{b^3}\), with its errors \(e^{-\xi n}\) absorbing all these costs.
In the submean bounds starting at (10) use \(e^{-\gamma_0 g_0}\) as the lower threshold with a sufficiently small fixed \(\gamma_0>0\), after choosing all fixed degrees and powers.
This affects only the constant in the relative loss \(O_r(w/g_0)\).
The site losses may vary with \(P_0\), as allowed in the marked test.

<a id="fine"></a>
## Finer disks and the alternative member

For each coarse disk \(D\) take a bounded-overlap grid of finer disks \(E\) of radius \(n^{-1/100}\) times its radius.
Use \(E_1=n^{1/2500}E,\ E^+=n^{1/2500}E_1\) and retain only those with \(E^+\subset D\).
They cover \(D\) up to a boundary strip of relative area \(o(1)\), and number \(O(n^{2/100})\).
Use the annulus law between \(E_1,E^+\).

For a member and one of these disks, use the unscaled lifts on the **auxiliary** axes.
At parameters with \(|d_*|\ge e^{-g_0}\), the upper bounds for the response coefficients are at most \(e^{g_0+O_r(w)}\).
Use the same source test as above with its own \(\beta\).
For this test the positive columns alone are used.
The [regularized difference estimate](Yin_C_F0580_v1.md#argument) on the resulting truncated isometry supplies a common value on the \(r^2\) active entries at every tested center, up to \(e^{o(n)}\beta\) in the second list.
Its subspaces are determined by the excluded forms from \(S\) of this member and by a deletion of at most \(M_*\) auxiliary axes as in the rectangular derivative.
These are the same subspaces for all exterior centers.
They have the prescribed dimension by the choice of \(m\).
Use the enlarged polynomial tests through width \(2mR\) and degrees through \(2r^2\), with losses summing to less than \(1/100\) over all deletions at a passing parameter.
All the numerical costs before the site tests are bounded by deterministic \(e^{o(n)}\) factors uniformly, using the bounded chart, fixed dimensions and the displayed lower threshold on \(d_*\).

For each member all but disks \(E\) of arbitrarily small total area relative to \(D\) have the parameter tests, including \(|d_*|\ge e^{-g_0}\), on annulus mass at least \(0.99\).
Indeed the latter test fails on relative area \(O_r(w/g_0)\) in \(D\) by (10).
The enlarged polynomial tests are imposed as single-member tests on \(D\) with arbitrarily small fixed area loss.
Averaging over the finer annuli costs only a constant factor in the area, by [the weighted overlap argument](Yin_C_F0566_v1.md#area) applied on \(D\).
Choose the initial area threshold to make the total area of the discarded \(E\)'s less than \(\omega |D|/50\) eventually.
Call the remaining fine disks available for the member.

For each \(E\) give a center the regular label on a member if the fine disk is available there and the parameter and prescription tests at this center hold on annulus mass at least \(3/4\).
Otherwise give the exceptional label.
Averaging leaves at least \(n/2\) regular available centers on each available fine disk, by the site counts above.
Use Borel ranks, orthogonal projections and normalized maximizing minors as in the regularized test, and the original area integrals for all labels.
Give each member score \(m_*\) at all centers.
Apply the ordered selection with equality of the two labels, for each fine disk separately.
This equality is an allowed comparison by using the labels themselves.
The union of exceptional probabilities is at most \(O(n^{2/100-B_2})\) where \(B_2>12\cdot2^{m'}+12\).
Include also the marked observation tests for every bipartition and both orientations, with additional cost at most \(\exp(O(n)-c n b_n)\) for fixed \(c>0\), since the menus were prescribed from candidates.
The total is smaller than the retained exterior event probability.
We thus obtain one member \(s\) with all needed selections, even though its available fine disks depend on the member.
Every supplied mark on each such disk has two alternatives \(s'\) at its center with \(m_*'\ge m_*\), so \(\beta'\le\beta\).
At that comparison center each alternative passes on common annulus mass at least \(1/2\) with \(s\), allowing different parameters for the two alternatives.

For a fixed \(E\) let \(G_E=\sup_{E^+}\Gamma\) at the base \(s\).
The volume \(\Gamma\) is the norm of a polynomial in the fixed field generators with target the space of exterior polynomials on the ambient rows, using supremum over their unit ball.
Its degree in the generators is \(O(n)\).
This follows from (13) and the [ambient supremum identity](Yin_C_F0576_v1.md#statement).
It is positive by the regularizing block.
Use the local oscillation estimate on \(D\) with relative radius \(3n^{-1/100+2/2500}\).
Markov's inequality gives, off relative area \(o(1)\) of \(D\), for each containing \(E\),
\[
                             G_E\le e^{g_0/100}\Gamma .
\]
This choice of scale uses the actual member and spectral disk, whereas \(\beta,\zeta\) are the same on the entire coarse disk.
The [marked direction condition](Yin_C_F0522_v1.md#statement) for
\[
                               a_i=\mathfrak a_i/(G_E\zeta)
\]
therefore follows from (14), since every unit functional has modulus greater than \(e^{-g_0/2}\) off fewer than \(\kappa n\) sites at the retained points.
The three primary sites can be counted in the loss.
No upper bound on this normalized direction is needed by that test.

<a id="transfer"></a>
## Passing the cofactor estimates to scalar observations

Use the base \(s\) and a supplied mark of a fine disk \(E\).
At a common passing parameter for one alternative use \(S_s=S\) and \(P_x(W)\) of the regularization step.
By (10) the bound on \(|P_x(S_s(x,y))|\) over all \(x,y\) is at most \(e^{-t+o(n)}\le e^{o(n)}\beta\).
All unscaled responses and changing weights cost \(\lesssim1\), as do the gradient entries.
The alternative gives (3) of the regularized test with error \(\lesssim\beta'\le e^{o(n)}\beta\) and subexponential inverse cost.
The inactive columns in its positive auxiliary differences vanish exactly.
Crucially the changed row \(u_0\) and column \(v_0\) use the original ambient slots off the three primary sites, so
\[
                        \|v_0-\tau u_0^{\mathsf T}\|\le C u_n
                                                          \lesssim\beta .
\]
Apply the cofactor consequence to each active column of \(\mathcal Z\), using there the common scaling factors \(d_*\) and \(d_*^2\).
Then (5) of that test gives for each such column \(j'\) and output row
\[
              |\mathfrak a_i^{\mathsf T}(u_0\mathcal Z)_{b',j'}|
                                                     \lesssim\beta\Gamma . \tag{15}
\]
As usual the left side pairs Boolean coefficients on the \(x\) axes.
For this upper estimate the comparison (4) of the regularized test is unnecessary.
Indeed its algebraic representation by \(T(\pi_i)c+e\) uses only the derivative bound and common prescription, and its upper bound (5) is direct from the exterior product.
All angular comparisons were needed only for the lower bound on directions at variable points in the small disk.

For each choice of \(j,l\) take the following column combinations, constant in \(x\) and polynomial in the spectral variable.
Write \(h_0=e^\rho d_* H_1(S(0,0))\) and \(h'_0=e^\rho d_* H_1(S(0,0)^{\mathsf T})\) when \(a=1\).
Here \(S(0,0)^{\mathsf T}\) denotes the transpose at the zero corner.

* For \(a\ge2\) take \(e_l\) and \(e_j\).
* For a large angle at \(a=1\) take
\[
                 h_0(1)e_2-h_0(2)e_1,\qquad
                   h'_0(1)e_2-h'_0(2)e_1 .
\]
  These vectors have norms \(\le e^{O_r(w)}\) on \(D^+\) by (10).
* For a small angle at \(a=1\), where we test only \(\tau=1\), take \(e_1\).

Write the chosen combination as \(c_*\), and for each exterior leaf \(l'\) let \(Y_{l'}\) be the column of Boolean coefficients through degree \(4k+1\) of the first channel at \(l'\) of \(\mathcal Z(x)c_*\).
Use zeros at unused sites.
These are polynomials of degree \(O(n)\) in fixed generators with \(\|Y_{l'}\|_D\le e^{O_r(w)}\).
In (15) remove \(B\) by its bounded inverse on the vector of row sums.
The row weights of \(u_0\) are the original level-independent scalar increments times \(B\) on the first \(r\) channels of the leaves.
This uses the **same row weights** even for terms of (13) from the transposed lift because the replacement of \(v_0\) has already been paid for.
Since \(\Gamma\le G_E\) on the sampled annuli, this gives
\[
            \left|a_i^{\mathsf T}\sum_{l'}(u_0)_{l'}Y_{l'}\right|
                                                    \lesssim \beta/\zeta
\]
on the indicated mass, using \((u_0)_{l'}\) for the scalar weight.
By [annulus transfer](Yin_C_F0492_v1.md#statement) the same bound, up to \(e^{o(n)}\), holds on \(E_1\) for each alternative.
All functions transferred are polynomials of degree \(O(n)\) with arbitrary coefficients.
Only constants on \(E\) were used in the normalizations.
Subtract the alternatives on \(E_1\), divide by the distinguished scalar weight of reciprocal modulus at most \(3n\), and use the prescribed signed pool menu.
This proves the observation hypothesis at exponent
\[
                         \log(\zeta/\beta)-\alpha n .
\]

<a id="recovery"></a>
## Unforced columns and both orientations

Apply the marked observation test for each combination separately.
As in the [zero coefficient proof](Yin_C_F0571_v1.md#recovery), outside relative area \(O(n^{-\gamma_1})\) per fine disk for some \(\gamma_1>0\), it gives \(O(n^{2/100})\) families of points for each choice, covering the retained points of the direction condition.
On a family there is a fixed set of at least \(\eta_0 n\) leaves and a fixed space of dimension at most \(n^{2/100}\).
The first-channel observations of the zero coefficient on these leaves are at distance at most
\[
                            (\beta/\zeta)e^{\alpha n+10g_0}            \tag{16}
\]
from that space.
No equality of families or leaf sets for two different combinations is required.

At the zero corner write \(U_j=X(0,0)h_j\), \(V_l=Y(0,0)h'_l\) with the normalized vectors of the angular argument or of (10).
Put \(c_0=e^\rho d_* p(S(0,0))\), of modulus and reciprocal \(\lesssim1\) on the retained points.
The matrix at that corner equals
\[
              \mathcal Z(0)= d_* c_0^2
                         (U_j(h'_l)^{\mathsf T}+\tau V_l h_j^{\mathsf T}) .
\]
For \(a\ge2\) the two selected combinations isolate \(U_j\) and \(\tau V_l\) up to the factor \(d_* c_0^2\).
For \(a=1\) and large angle the two combinations isolate the individual columns up to signs and a factor of modulus
\[
                    |d_* c_0^3|\,
                             |e_2^{\mathsf T}(h_1-h'_1)|
                                                  \gtrsim e^{-m_*/2}
\]
by (12).
For the small angle with positive sign the first combination observes \(U_1+V_1\) up to \(d_* c_0^2\).
Their difference has norm \(\lesssim e^{-m_*/2}\) by (8) and the lift estimates.
Thus in this case division by the factor and by two gives each of the two individual observations up to this additional error.
The pointwise divisions affect the distances by their indicated costs only, since the prediction spaces are linear.

Use \(\beta=e^{-m_*+2\alpha n}\) and (16).
The errors on the selected leaf sets for each actual column are at most
\[
                         e^{-m_*+3\alpha n+o(n)}\quad (a\ge2),
          \qquad e^{-m_*/2+3\alpha n+o(n)}\quad (a=1).
\]
Each column is now used in its own orientation, where its residual has norm at most \(e^{-t+o(n)}\).
The ordinary recovery inequality with the **original** output range therefore gives the same two projected bounds up to \(e^{o(n)}\).
No recovery with \(\mathcal E\) as output error is required.
For each family this costs \(O(n^{1/10+2/100})\) dimensions.
There are \(O(n^{2/100})\) families per fine disk, \(O(n^{2/100})\) fine disks per coarse disk, and fixed numbers of choices of columns.
The sum fits within \(n^{1/4}\) additional dimensions per orientation.
The common recovery axes are used only once per chart.

<a id="area"></a>
## Projecting the planes and passing to the comparison

At the zero corner assemble the \(a\) columns \(U_j\) in \(Z\), and separately the \(a\) columns \(V_l\) for the other orientation.
For each orientation the first \(a\) active rows form the identity, so the minimum stretch is at least one.
For the first write \(Z=Z_1+Z_2\) by orthogonal projection onto the leading \(a\)-plane and its complement.
On good points
\[
                        \|Z_2\|\le e^{-t+u+o(n)}
\]
by the residual and \(s_{a+1}\).
On (7) the projected columns \(Z_1\) thus span the plane with minimum stretch at least \(1/2\).
At qualified good points, use the induction on the part left over, giving
\[
 \begin{split}
      P Z_2&=\left(\sum_{i>a}s_i^{-1}P y_i\widetilde y_i^{\mathsf T}\right)LZ ,\\
 \|PZ_2\|&\le e^{-t+\alpha n+o(n)}\max(1,e^{u-\lambda_n})
                       \le e^{-m_*+\alpha n+o(n)} .
 \end{split}
\]
Indeed each projected term through \(r\) costs at most \(e^{\ell_i-m_i+\alpha n}\), and \(\ell_i\le u+3w\) for \(i>a\).
For \(r<i\le h\) use the initial estimates, and above \(h\) use the unprojected norm of the tail.
The last inequality follows from \(t\ge u\).
Combining this with the bound on \(PZ\) and lifting by \(Z_1\) gives the desired disk estimate with \(5\alpha n\) in place of \(10\alpha n\), using half of \(m_*\) at the first index.
The calculation for the other orientation is identical with the paired bases interchanged.

The relative area losses within qualified good points are less than \(\omega/2\) for large \(n\).
Indeed the imposed corner and base tests, unavailable fine disks and extra site losses use arbitrarily small fixed fractions as specified above.
The submean and height losses are \(O_r(w/g_0+b^{-60})\), and the oscillation and boundary losses are \(o(1)\).
The marked observation losses on the fine disks sum to \(o(|D|)\) by bounded overlap and the fixed number of combinations.
Approximate the added spaces by rational complex spans using the slack and the same dimensions.
This contradicts failure at every corner, proving the bound \(n^{-6}\) for the tested joint failure at a specified point.

Apply the [disk summation](Yin_C_F0571_v1.md#area).
Integrate over \(z_*\), use Markov's inequality at half the disk area and sum over \(O(n^{1/100})\) disks and all sizes.
Almost surely eventually no disk has tested failure on more than half of its area.
The size, quantile, mark, force and recovery requirements hold eventually.
The polynomial tests and the nonprincipal deletion bound hold off vanishing area, for all fixed parameters used here.
They give the required relative area tests on all but disks of vanishing total area by bounded overlap, together with the height tests already imposed.
In particular the hypotheses at the specified point hold on more than half of each remaining tested disk.
Thus the disk estimate holds there.

Include all the new spaces, at a total cost of \(O(n^{1/100+1/4})=o(n)\) dimensions per chart in addition to the initial spaces and common axes.
The qualification losses vanish by induction.
Send \(\omega\) to zero in countable stages with the fixed dimension allowance.
Use (7), the complementary disk estimates and the bounds following (8) to obtain the asserted step for each \(\delta>0\).
The descending induction uses the full exponent only at indices at least two.
In ties the estimate at the last tied index covers the entire group, using the ordinary tail if the tie passes \(h\).
This proves (2)–(4).

Take a countable exhaustion of the regular patches on all sheets, with the dimension and exponent allowances tending to zero.
Advance stages sufficiently slowly on each path to obtain spaces of total dimension \(o(n)\).
In \(P L^{-1}\widetilde P^{\mathsf T}\), the sum starting at \(i=2\) now has normalized positive log norm bounded by
\[
                        (\ell_2-\lambda_n)^+/n+o(1)
\]
in area, by (2) with even a single projection and the initial bounds.
The omitted term has rank at most one.
For \(\tau=1\) its norm is at most \(e^{\ell_1-m_1+2\delta n}\) at a passing stage by (3) on the two sides.
Thus the respective premises give a vanishing normalized positive log in area at decreasing index two, or at index one for the positive sign under its stronger premise.

Use the [principal approximation and channel transfer](Yin_C_F0540_v1.md#projection) on the field-invertible sizes.
Passing from the approximate ordinary inverse to the true restriction costs at most one off vanishing area, and the omitted axes are removed on both sides.
Conjugate the second removed space for the input restriction and include the channel images as there.
Include also both ordinary spaces from the comparison at \(r\).
Further allowed enlargements only decrease the singular values.
If a single-size Borel choice is desired, include the two-sided normalized statistic at the required index in the truncated maximum of the [measurable selection](Yin_C_F0540_v1.md#measurable), keeping the previous statistics and weights.
Continuity in the projection variables and the countable approximation remain valid on the sizes in use.

Consequently, in that comparison \(J_r/n\) can be replaced by \(J_1/n\) under the second-index premise, since their difference is bounded by \(r-1\) times the normalized statistic at index two.
It can be removed entirely under the first-index premise for \(\tau=1\).
These differences tend to zero in area and hence in every stated norm by the [exterior estimate](Yin_C_F0508_v1.md#statement) and [fixed exponent criterion](Yin_C_F0506_v1.md#limit).
The scalar replacement for the prescribed minor is common to all disks and sheets.
This proves the two implications including (5).
Only finitely many spaces or scalar choices are needed per size for a finite menu, by taking sums of spaces or selecting the scalar from a qualifying case.

## Current assessment

[Selected decision](#decision-signed-reviewed)

## Assessment history

### Decision signed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:50 |
| status | open |
| reason | The signed numerical preparation and the regularized common values give a proposed projection at the precision of the transpose relation. Independent mathematical review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed projections](#statement) | All capped estimates, both conditional comparisons and the prescribed rank case, with their coupling, sheet and subsequence conventions. |
| argument | [Preparation](#argument) | Whole proof starting with the signed coefficient experiment, rank allowance, ordinary sites and retained marks. |
| support | [Exponents](#disk) | Downward induction, failure tests and the first angle height. |
| support | [Two active coordinates](#angle) | Joint visibility at the leading pair and the choice of cofactors. |
| support | [Trial](#primary) | Order of exposure, dimensions and exceptional probabilities. |
| support | [Heights](#heights) | Grouping, common exponents, unnormalized minors and residuals. |
| support | [Angular estimates](#angles) | Both alternatives on the observed cube. |
| support | [Regularization](#regularization) | Signed source tests and the lower direction bound. |
| support | [Fine disks](#fine) | Common prescribed values, ordered selection and row normalization. |
| support | [Transfer](#transfer) | Scalar analytic observations and annular comparisons. |
| support | [Recovery](#recovery) | Separating columns, dimensions and errors. |
| support | [Conclusion](#area) | Projected complement, probability summation, subsequences and true inverse. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input laws, normalizations and independence. |
| dependency | [principal approximation](Yin_C_F0509_v1.md#ordinary) | Frozen correction and approximation of the true inverse. |
| dependency | [projected determinant comparison](Yin_C_F0540_v1.md#statement) | Projected limit at the least active rank and its inclusions. |
| dependency | [exact symmetric comparison](Yin_C_F0574_v1.md#statement) | Scope of the earlier exact signed result. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Axis A and the remaining unmodified array question. |
| dependency | [numerical preparation](Yin_C_F0545_v1.md#statement) | Numerical output space and original exposure. |
| dependency | [independent switch proof](Yin_C_F0545_v1.md#argument) | Disjoint paired switches at a deterministic quantile. |
| dependency | [fixed-center argument](Yin_C_F0545_v1.md#centers) | Endpoint and deterministic range bounds. |
| dependency | [enlarged site estimates](Yin_C_F0545_v1.md#sites) | Site choices and original estimates. |
| dependency | [polynomial site test modulo the enlarged space](Yin_C_F0545_v1.md#visibility) | Polynomial test after enlarging the range. |
| dependency | [marks](Yin_C_F0441_v1.md#statement) | Eligible pairs, increments and counts. |
| dependency | [ordinary available sites and force test](Yin_C_F0523_v1.md#proof) | Available sites, prescribed forces and correction ranges. |
| dependency | [marked coordinate argument](Yin_C_F0574_v1.md#argument) | Fixed congruence at exact rank defect. |
| dependency | [ordinary projection estimates](Yin_C_F0540_v1.md#ordinary) | Initial projection estimates above the marked rank. |
| dependency | [ordinary tail](Yin_C_F0502_v1.md#statement) | Tail above logarithmic order. |
| dependency | [all-index argument](Yin_C_F0571_v1.md#argument) | Placement of the marked channel block. |
| dependency | [Borel disk requirement](Yin_C_F0571_v1.md#disk) | Choice of disk test and measurable slack. |
| dependency | [bordered heights](Yin_C_F0524_v1.md#heights) | Degree and interpretation of the heights. |
| dependency | [oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Area control with variable target dimensions. |
| dependency | [two recovery estimates](Yin_C_F0523_v1.md#statement) | Ordinary recovery on fixed leaf sets. |
| dependency | [rank-one gradient](Yin_C_F0576_v1.md#columns) | Gradient of the ratio of two complementary minors. |
| dependency | [Boolean derivative test](Yin_C_F0570_v1.md#statement) | Boolean derivative and common deletions. |
| dependency | [rectangular change](Yin_C_F0574_v1.md#change) | Number of forms for the rectangular derivative. |
| dependency | [nonprincipal trial](Yin_C_F0579_v1.md#trial) | Simultaneous choices with two frozen auxiliary stars. |
| dependency | [two ordered alternatives](Yin_C_F0523_v1.md#selection) | Score ordering, regular labels and packet changes. |
| dependency | [marked direction condition](Yin_C_F0522_v1.md#statement) | Graph bound with inherited menus and varying directions. |
| dependency | [graph choices](Yin_C_F0566_v1.md#choices) | Fixed packet lengths and menus. |
| dependency | [nonprincipal deletion bound](Yin_C_F0579_v1.md#different) | Large-height deletion for almost every triple. |
| dependency | [common observation formula](Yin_C_F0576_v1.md#change) | Two lifts, both resolvent identities and the changing weights. |
| dependency | [scaled minor bounds](Yin_C_F0571_v1.md#primary) | Complementary pivots, cube groupings and polynomial scales. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Degree control for distinct row and column coordinates. |
| dependency | [regularized common prescription](Yin_C_F0580_v1.md#statement) | Approximate common values and normalized lower test on the actual lists. |
| dependency | [source equation test](Yin_C_F0580_v1.md#forces) | Truncation using common prescribed forces. |
| dependency | [active cofactor consequence](Yin_C_F0580_v1.md#application) | Trace gradient with inactive slots and actual signed row. |
| dependency | [regularized difference estimate](Yin_C_F0580_v1.md#argument) | Common unit prescriptions on the auxiliary subspaces. |
| dependency | [the weighted overlap argument](Yin_C_F0566_v1.md#area) | Mass loss averaged over the finer annuli. |
| dependency | [ambient supremum identity](Yin_C_F0576_v1.md#statement) | Polynomial representation of the volume and the tags. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Transfer with constants fixed on each disk. |
| dependency | [zero coefficient proof](Yin_C_F0571_v1.md#recovery) | Point families, original recovery and prediction error. |
| dependency | [disk summation](Yin_C_F0571_v1.md#area) | Specified-point probability, disk summation and countable allowances. |
| dependency | [principal approximation and channel transfer](Yin_C_F0540_v1.md#projection) | Passage through the true inverse and channel images. |
| dependency | [measurable selection](Yin_C_F0540_v1.md#measurable) | Optional single-size minimization including both projections. |
| dependency | [exterior estimate](Yin_C_F0508_v1.md#statement) | Exponential bounds for the difference of the two cutoffs. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Norm upgrade from area on all sheets. |

### Decision signed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:02 |
| status | proved |
| reason | The enlarged output space and the two frozen auxiliary stars preserve the precision of the transpose test through the descending projections. Independent review confirms both conditional comparisons with both new inclusions for the cutoff at one and with the stated restriction at the first negative direction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed projections](#statement) | All capped estimates, both conditional comparisons and the prescribed rank case, with their coupling, sheet and subsequence conventions. |
| argument | [Preparation](#argument) | Whole proof starting with the signed coefficient experiment, rank allowance, ordinary sites and retained marks. |
| support | [Exponents](#disk) | Downward induction, failure tests and the first angle height. |
| support | [Two active coordinates](#angle) | Joint visibility at the leading pair and the choice of cofactors. |
| support | [Trial](#primary) | Order of exposure, dimensions and exceptional probabilities. |
| support | [Heights](#heights) | Grouping, common exponents, unnormalized minors and residuals. |
| support | [Angular estimates](#angles) | Both alternatives on the observed cube. |
| support | [Regularization](#regularization) | Signed source tests and the lower direction bound. |
| support | [Fine disks](#fine) | Common prescribed values, ordered selection and row normalization. |
| support | [Transfer](#transfer) | Scalar analytic observations and annular comparisons. |
| support | [Recovery](#recovery) | Separating columns, dimensions and errors. |
| support | [Conclusion](#area) | Projected complement, probability summation, subsequences and true inverse. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input laws, normalizations and independence. |
| dependency | [principal approximation](Yin_C_F0509_v1.md#ordinary) | Frozen correction and approximation of the true inverse. |
| dependency | [projected determinant comparison](Yin_C_F0540_v1.md#statement) | Projected limit at the least active rank and its inclusions. |
| dependency | [exact symmetric comparison](Yin_C_F0574_v1.md#statement) | Scope of the earlier exact signed result. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Axis A and the remaining unmodified array question. |
| dependency | [numerical preparation](Yin_C_F0545_v1.md#statement) | Numerical output space and original exposure. |
| dependency | [independent switch proof](Yin_C_F0545_v1.md#argument) | Disjoint paired switches at a deterministic quantile. |
| dependency | [fixed-center argument](Yin_C_F0545_v1.md#centers) | Endpoint and deterministic range bounds. |
| dependency | [enlarged site estimates](Yin_C_F0545_v1.md#sites) | Site choices and original estimates. |
| dependency | [polynomial site test modulo the enlarged space](Yin_C_F0545_v1.md#visibility) | Polynomial test after enlarging the range. |
| dependency | [marks](Yin_C_F0441_v1.md#statement) | Eligible pairs, increments and counts. |
| dependency | [ordinary available sites and force test](Yin_C_F0523_v1.md#proof) | Available sites, prescribed forces and correction ranges. |
| dependency | [marked coordinate argument](Yin_C_F0574_v1.md#argument) | Fixed congruence at exact rank defect. |
| dependency | [ordinary projection estimates](Yin_C_F0540_v1.md#ordinary) | Initial projection estimates above the marked rank. |
| dependency | [ordinary tail](Yin_C_F0502_v1.md#statement) | Tail above logarithmic order. |
| dependency | [all-index argument](Yin_C_F0571_v1.md#argument) | Placement of the marked channel block. |
| dependency | [Borel disk requirement](Yin_C_F0571_v1.md#disk) | Choice of disk test and measurable slack. |
| dependency | [bordered heights](Yin_C_F0524_v1.md#heights) | Degree and interpretation of the heights. |
| dependency | [oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Area control with variable target dimensions. |
| dependency | [two recovery estimates](Yin_C_F0523_v1.md#statement) | Ordinary recovery on fixed leaf sets. |
| dependency | [rank-one gradient](Yin_C_F0576_v1.md#columns) | Gradient of the ratio of two complementary minors. |
| dependency | [Boolean derivative test](Yin_C_F0570_v1.md#statement) | Boolean derivative and common deletions. |
| dependency | [rectangular change](Yin_C_F0574_v1.md#change) | Number of forms for the rectangular derivative. |
| dependency | [nonprincipal trial](Yin_C_F0579_v1.md#trial) | Simultaneous choices with two frozen auxiliary stars. |
| dependency | [two ordered alternatives](Yin_C_F0523_v1.md#selection) | Score ordering, regular labels and packet changes. |
| dependency | [marked direction condition](Yin_C_F0522_v1.md#statement) | Graph bound with inherited menus and varying directions. |
| dependency | [graph choices](Yin_C_F0566_v1.md#choices) | Fixed packet lengths and menus. |
| dependency | [nonprincipal deletion bound](Yin_C_F0579_v1.md#different) | Large-height deletion for almost every triple. |
| dependency | [common observation formula](Yin_C_F0576_v1.md#change) | Two lifts, both resolvent identities and the changing weights. |
| dependency | [scaled minor bounds](Yin_C_F0571_v1.md#primary) | Complementary pivots, cube groupings and polynomial scales. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Degree control for distinct row and column coordinates. |
| dependency | [regularized common prescription](Yin_C_F0580_v1.md#statement) | Approximate common values and normalized lower test on the actual lists. |
| dependency | [source equation test](Yin_C_F0580_v1.md#forces) | Truncation using common prescribed forces. |
| dependency | [active cofactor consequence](Yin_C_F0580_v1.md#application) | Trace gradient with inactive slots and actual signed row. |
| dependency | [regularized difference estimate](Yin_C_F0580_v1.md#argument) | Common unit prescriptions on the auxiliary subspaces. |
| dependency | [the weighted overlap argument](Yin_C_F0566_v1.md#area) | Mass loss averaged over the finer annuli. |
| dependency | [ambient supremum identity](Yin_C_F0576_v1.md#statement) | Polynomial representation of the volume and the tags. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Transfer with constants fixed on each disk. |
| dependency | [zero coefficient proof](Yin_C_F0571_v1.md#recovery) | Point families, original recovery and prediction error. |
| dependency | [disk summation](Yin_C_F0571_v1.md#area) | Specified-point probability, disk summation and countable allowances. |
| dependency | [principal approximation and channel transfer](Yin_C_F0540_v1.md#projection) | Passage through the true inverse and channel images. |
| dependency | [measurable selection](Yin_C_F0540_v1.md#measurable) | Optional single-size minimization including both projections. |
| dependency | [exterior estimate](Yin_C_F0508_v1.md#statement) | Exponential bounds for the difference of the two cutoffs. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Norm upgrade from area on all sheets. |
| review | [Independent review](../audits/reviews/Yin_R_F0585_v1.md#finding) | Independent review of the projections under an approximate signed transpose relation and both conditional comparisons. |
