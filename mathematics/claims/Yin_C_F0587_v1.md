---
author: Yin
---

# Full projection from the second index for both signs and the centered comparison for the positive sign

<a id="statement"></a>
## A nearly signed input with no lower bound on its error

Use the [signed preparation](Yin_C_F0586_v1.md#statement) for the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and arbitrary coupling across sizes.
In particular \(K_0,\ldots,K_g\) are strictly expanding over the fixed algebraic extension of \(\mathbb C(z)\), all retained noises are active and
\[
  K_0^{\mathsf T}=\tau K_0,\qquad K_j^{\mathsf T}=\tau\sigma_j K_j,\qquad
       \sum_j\mathbb E\|W_j^\circ-\sigma_j(W_j^\circ)^{\mathsf T}\|_{\rm HS}^2=o(n)
\]
for fixed signs \(\tau,\sigma_j\), with circles suppressing diagonals.
Use a marked color of least active rank \(r\ge2\) with its coefficient supported on the first \(r\) channels and invertible on them.
Take \(M=I_n\otimes K_0+\sum_j W_j\otimes K_j\) in the gauge used in that preparation and write \(q\) for the channel order.
Use the [principal approximation](Yin_C_F0509_v1.md#ordinary) with **original** omitted sites \(T_0\), changed omitted matrix \(H\), ordinary sites \(O=T_0^c\) and Schur complement \(L\) of order \(N=q|O|\).
The principal change can also be chosen for the [exterior square](Yin_C_F0546_v1.md#finish).
For the projection estimates it suffices to use any of the prescribed deterministic principal changes on the sizes where both \(H,L\) are invertible over the field.

Use the second ordinary sites \(O'\), initial interval \(A\), output space \(\mathcal E\), field matrix \(G\) and numerical scale \(\varepsilon\) of the signed preparation, and put
\[
        \Omega=O'\setminus A,\qquad \zeta=\min(1,\varepsilon),\qquad
               L'=G^{-1}L,\qquad C=(L')^{-1}=L^{-1}G .
\]
Channel matrices are repeated over sites.
The choice of stages with the necessary original size bounds and site fractions is detailed below.
It can include subsequent fixed choices after the same packet width, as in that preparation.
In particular the estimates for both signs concern one such choice through the whole descending induction.
No rate of decay of the mean distance or of the two truncation errors is assumed.

Write
\[
           L^{-1}=\sum_{i=1}^{N}s_i^{-1}y_i\widetilde y_i^{\mathsf T},
      \qquad s_1\le\cdots\le s_N,\qquad \ell_i=\log^-s_i ,
\]
using paired orthonormal bases.
Write \(\Pi_a,\widetilde\Pi_a\) for the projections onto the first \(a\) members on the respective sides.
For each fixed \(\delta>0\) and arbitrarily small dimension allowance as a fraction of \(n\), almost surely there are level-independent ordinary removed spaces within that allowance, with orthogonal complementary projections \(P,\widetilde P\), for which
\[
        \max(\|P\Pi_a\|,\|\widetilde P\widetilde\Pi_a\|)
                               \le e^{-\ell_a+\delta n}
                                         \quad(2\le a\le r).            \tag{1}
\]
The assertions are on compact regular regions on each sheet off vanishing base area, with the usual finite exclusions.

At the first index, for \(\tau=1\),
\[
             \max(\|P y_1\|,\|\widetilde P\widetilde y_1\|)
                                         \le e^{-\ell_1/2+\delta n}.   \tag{2}
\]
For \(\tau=-1\) use the [ordinary height disks](Yin_C_F0546_v1.md#argument) below, with \(v_i\) the heights of the **original** minors.
On each such disk \(D\), write
\[
  \begin{split}
      &t=v_1-v_0,\qquad u=(v_2-v_1)^+,\qquad
                   Z=e^{-v_1}\det H\,(\operatorname{adj}L)G,\\
      &\chi=\|(Z-Z^{\mathsf T})_{\Omega,\Omega}\|_{D^+},\qquad
          d_*=\log^+(e^t\chi),\qquad a_*=\log^+(e^t\zeta),\\
      &m_-=\min(t/2,\max(u,d_*,a_*)).
  \end{split}                                                          \tag{3}
\]
Use \(\log^+0=0\) and a supremum of operator norm on the enlarged disk.
Then in the same area convention, using the disks covering the chart, we have
\[
             \max(\|P y_1\|,\|\widetilde P\widetilde y_1\|)
                                            \le e^{-m_-+\delta n}.     \tag{4}
\]
One may use \(\varepsilon\) itself in \(a_*\), since for \(\varepsilon\ge1,\ t>0\) the minimum already gives \(t/2\).
Use Borel paired bases in ties.
One may take the sum of the two removed spaces, include all their images by channel matrix units and remove also \(O\setminus\Omega\), with an arbitrarily small dimension allowance.
This gives the same bounds up to bounded factors on the transformed columns \(y_i,G^{\mathsf T}\widetilde y_i\).

Consequently for \(\tau=1\), on field-invertible sizes of \(M\), almost surely there are real \(c_n\) common to all disks and sheets such that
\[
                         \frac1n\log|\det M|-c_n
                                   \longrightarrow q\,l(M(s)).         \tag{5}
\]
Use free standard semicirculars \(s\), the normalized free channel trace and convergence in every finite local \(L^v,\ v\ge1\), taking the maximum absolute error over the sheets.
For either sign the [projected determinant comparison](Yin_C_F0540_v1.md#statement) in its equation (1) holds at cutoff one with both enlarged inclusions.
This removes the numerical premises from the [capped comparison](Yin_C_F0582_v1.md#statement) for the corresponding conclusions in the present signed coordinates.
The negative sign may still require an estimate of the symmetric part of a deleted inverse in the [signed test](Yin_C_F0544_v1.md#statement).
This is a step in the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## Original heights and the four disk tests

Use [the initial projections above the least rank](Yin_C_F0540_v1.md#ordinary), with the [ordinary tail](Yin_C_F0502_v1.md#statement), on the original ordinary matrix.
The marked coefficient can have the invertible block \(B_0\) in place of identity by the [block argument](Yin_C_F0571_v1.md#argument).
With \(b=\log n,\ h_*= \lceil400 q^2 b\rceil\) we therefore have initial projections within any fixed dimension allowance satisfying
\[
 e^{\ell_i}\max(\|P\Pi_i\|,\|\widetilde P\widetilde\Pi_i\|)
                    \le e^{2n/b^2}\quad(r<i\le h_*),
           \qquad \ell_{h_*+1}\le O(b^2)
\]
off vanishing area.
All added removals in a chart retain the earlier spaces.
These initial estimates and the original ordinary recovery tests can use the full original graph, independently of any later thinning.
Only their conclusions are used here.

Fix a compact chart, \(0<\alpha<\delta/1000\) and a small relative area allowance \(0<\omega<1/10\).
Use \(w=n^{1-1/1000},\ g_0=n/b^6\), a bounded-overlap grid of \(O(n^{1/100})\) disks \(D\) of radius \(n^{-1/200}\), \(D_1=n^{1/2500}D,\ D^+=n^{1/2500}D_1\).
We use only disks with the required enlargements in a larger regular patch.
Induct from \(a=r\) down to one.
Call a point qualified if it satisfies the initial estimates and the conclusions for \(a<i\le r\) with exponent allowance \(\alpha n\).
Use the [disk convention](Yin_C_F0571_v1.md#disk) with Borel single-member choices, rational spans and stricter induction allowances before using them here.
Each step will work for all fixed tolerances.
Qualification costs vanishing area.

With \(R=2r\), let \(v_i\) for \(0\le i\le R+1\) be the log supremum over \(D^+\) of the maximum modulus of the order-\((N-i)\) minors of \(L\) multiplied by \(|\det H|\).
Require good points in \(D\) with the necessary field inverses defined, with these heights attained within \(w\) in the logarithm and, for \(a=1\), the nonzero supremum \(\chi\) of (3) attained within \(2w\).
Indeed the latter uses one extra polynomial vector after clearing a fixed-degree common denominator bounded above and away from zero.
Use the [bordered heights](Yin_C_F0524_v1.md#heights) and [oscillation bound](Yin_C_F0500_v1.md#oscillation), which allow sample-dependent coefficients and target dimension.
Off disks of vanishing total area at least \(1-b^{-60}\) of each disk is good, as in the [angle height calculation](Yin_C_F0582_v1.md#disk).

At the current \(a\) put \(t=v_a-v_{a-1},\ u=(v_{a+1}-v_a)^+\), agreeing with (3) at \(a=1\).
On good points \(t^+,u\) approximate \(\ell_a,\ell_{a+1}\) to within \(3w\).
Test only
\[
 t\ge\begin{cases}
           u+100\alpha n,&a\ge2,\\
           2u+100\alpha n,&a=1 .
      \end{cases}                                                       \tag{6}
\]
Otherwise the next estimate in the induction or the trivial bound gives the step with loss at most \(110\alpha n\) in the exponent.
For \(a=1\) this uses \(m_-\le t/2\) and \(\ell_1/2\le u+50\alpha n+O(w)\) off (6).

At \(a\ge2\) use the **two distinct coordinates** test with target \(m=t\).
At \(a=1\) use \(m=t/2\) for the positive sign and \(m=m_-\) for the negative sign.
Let \(v=t/2\) for the positive sign and \(v=u\) for the negative sign.
Split this step as follows.

* If \(\max(d_*,a_*)\le v+20\alpha n\) and \(\tau=-1\), use the projection at index two.
  Indeed \(m_-\le u+20\alpha n\).
* If \(\max(d_*,a_*)\le v+20\alpha n\) and \(\tau=1\), use the **sum** test.
  Both \(\varepsilon\) and \(\chi\) are at most \(e^{-t/2+20\alpha n}\), since this bound is below one on (6).
* In the remaining cases with \(d_*>a_*+20\alpha n\) use the **angle** test.
  Here \(d_*>\max(u,a_*)+20\alpha n\), so
\[
              \chi=e^{-t+d_*},\qquad
                   e^{-t+u}+\varepsilon\le2e^{-20\alpha n}\chi .        \tag{7}
\]
  Indeed \(\chi\le e^{O(\log n)}\) by its definition, so \(a_*\) cannot be \(t\).
  The target satisfies \(m\le d_*\).
* In all other cases use the **independent values** test.
  We have \(a_*>v\), \(\zeta=e^{-t+a_*}>0,\ \chi\le e^{20\alpha n}\zeta\), and \(m\le a_*+20\alpha n\).

For each disk needing a test we seek the two projected \(a\)-plane bounds with exponent \(-m+150\alpha n\), off relative area \(\omega\) among qualified good points, measuring losses against \(|D|\).
Use common axes of the [two recovery inequalities](Yin_C_F0523_v1.md#statement) once per chart and additional level-independent spaces of at most \(n^{1/4}\) dimensions per disk per orientation.
The gap gives unique leading \(a\)-planes on these good points.
We prove the assertion with slack and hence with rational choices.

<a id="choices"></a>
## Widths, fractions and stages

Throughout the trial \(R=2r,\ k=R-a,\ J=\{a+1,\ldots,R\}\) in the central rows and columns.
The common active slots are the first \(r\).
We use the [observed row theorem](Yin_C_F0585_v1.md#statement) with two lists of \(r\)-by-\(R\) affine matrices of observations and \(r\) changing slots.
The common quadratic vector consists of the \(R^2\) entries of the central matrix.
The cofactor gradient will have polynomial degree \(2k\) in these entries, with optional column multipliers of degree \(k\).
Use \(d=3k\) in that theorem and hence the space of Boolean coefficients through degree \(6k+1\).
The number of input coefficients for the row is at most \(4rR\), since at most two observed columns are combined.
Use the [mark fraction before the widths](Yin_C_F0585_v1.md#fractions) with center fraction \(1/2\), pool exponent \(1/100\) and required mark fraction \(1/2000\).
Use the [marked observation test](Yin_C_F0522_v1.md#statement) with its \(A=6,\ \xi=\lambda=1/100,\ \gamma=1/2500\) and this mark fraction.
The direction loss \(\kappa\) can be taken independently of the resulting dimension and menu exponent, and the recovered leaf fraction can likewise be taken from the incidence bound alone.
Allow a factor two decrease in that leaf fraction for discarding unused positions.

Choose the site loss \(\eta\) in the [prescription theorem](Yin_C_F0586_v1.md#test) small enough that \(C_0\eta<\kappa/16\) in the row theorem and \(2\eta<1/100\), simultaneously for all the finitely many indices.
One may decrease it further for subsequent uses.
The width \(h\) of the prescription theorem is now given at each stage.
Take the observed axis count \(p\ge C_0(h+C_0)\).
For the [rectangular derivative](Yin_C_F0574_v1.md#change), use matrix degree \(k+1\), observed count \(p\) and deletion bound \(M_*\) of the [Boolean first derivative](Yin_C_F0570_v1.md#statement) with \(R^2\) quadratics, \((p+1)R^2+8rR\) linear forms, no initial deletions and weighted degree \(2k+2\).
Use \(2(M_*+1)\) disjoint groups of auxiliary axes, each with at least \(h+(p+2k+2)R^2\) axes.
Thus every group retains at least \(h\) directions after the common exclusions fixed by the alternative member.
At each parameter we test the prescriptions on these subspaces.
Fewer than \(2\eta n\) available sites fail on at least half the groups.
At every remaining site a passing group avoids any deletion of \(M_*\) axes.
The number of groups need not be known when fixing \(\eta\).

Take \(m_0\) primary axes large enough to retain \(p\) observed and the indicated auxiliary axes after [grouping the heights](Yin_C_F0572_v1.md#heights).
Use the [source restriction on the primary cube](Yin_C_F0586_v1.md#sites) with \(B_1=8\), packet length \(k'>4\cdot2^{m_0}(8+6)\), and a total source allowance at least \(3+2k'm_0\).
Use the ordered selection after the three stars are fixed with probability exponent greater than \(14\cdot2^{m_0}+12\).
Include all these choices for every index at the stage and take the largest required original count bounds.
The number of trial axes, fixed powers in probability bounds, constants of the marked test, and counts of corners and polynomials may all depend on the stage.
All are chosen before the original [stage starts](Yin_C_F0586_v1.md#schedule).
The two groups of leaf menus are those for actual forward and reverse increments in the [graph choices](Yin_C_F0566_v1.md#choices).
Their bounds are polynomial in \(n\) with exponent fixed at the stage.

We specify the uniformity convention for the rest of the proof.
Fixed powers and constants of these purely finite choices can all be absorbed by taking the original starts sufficiently late.
In particular we require all fixed-stage factors multiplying \(w/g_0,\ b^{-60}\), the oscillation errors and the marked observation area errors to give vanishing quantities, and the dimension bounds below to fit in \(n^{1/4}\).
Choose the starts also for all original fixed-count tests, including nonprincipal deletion, visibility on the original sites, the force tests, recovery, all mark estimates and the original signed input estimates on the indicated patches.
Use successively more patches and smaller fixed allowances on a countable exhaustion.
No rate on the size of the second erasure is required.

The **subsequent** tests with unspecified convergence rates from the second preparation are the following.
They are all imposed as tests of each individual member.

* Use the new available set with at least \(0.99n\) sites, the fixed enlarged polynomial tests from the prescription theorem and degree two at width two for the angle designation.
  Use (2)–(3) of that preparation, including \(u_n\le\varepsilon\), and uniform compact bounds on \(G,G^{-1}\) and their denominator clearings.
* Use the prescriptions at the stated fixed site loss, with a deterministic cost \(e^{o(n)}\) in (5) there.
  At a passing parameter these are simultaneous for all lists and subspaces under the hypotheses.
  The total exceptional area in the chart is \(o(1)\).
  We require them off a sufficiently small fixed relative area of a tested disk.
  The needed relative loss will depend on \(\omega\) only through the fine-disk averaging below.
  At the specified point the extra enlarged frame test for the angle uses a fixed site loss independent of \(m_0\).

These last area and probability requirements are each used once per member for all the new lists.
We never multiply the exceptional area of the enlarged tests by the number of corners.
In the row estimate the cost of the new prescriptions enters to a power at most two, and in the derivative it enters linearly.
The new \(o(n)\) logarithmic costs therefore only have to tend to zero after division by \(n\), regardless of the growing widths.
All uses of \(\lesssim\) below allow deterministic factors \(e^{o(n)}\) with this convention.
When testing arrays at a specified point, the primary event is defined on a single sample.
If needed replace strict numerical bounds by slightly weaker ones with Borel choices of the witness spaces.
Rank tests, choices of directions and polynomial subspaces are Borel by the constructions in the cited results, and parameter fractions use their measurable area integrals.

<a id="trial"></a>
## Three sites and one fixed graph

Fix a specified point \(z_*\in D\).
Suppose the probability of failure of the required estimate on the disk together with its hypotheses, (6), the good point at \(z_*\) and the extra member tests is greater than \(n^{-6}\).
We may restrict to one of the indicated cases at constant cost.
Require at \(z_*\) the [nonprincipal deletion result](Yin_C_F0579_v1.md#different) for the original \(L\) with its original correction ranges.
Use three distinct sites \(i_0,i_1,i_2\) in order.
The first contributes its first \(r\) coordinates as both rows and columns, and the next two contribute their first \(r\) coordinates as extra rows and extra columns, respectively.
Write \(I_\mathrm{row},I_\mathrm{col}\) for the two ordered lists.
The designation requires a passing deletion of order \(R\).
This requirement is available outside an arbitrarily small fixed fraction of triples before any restriction to available sites.

Also designate at \(i_0\) the first \(a\) rows on the leading \(a\) columns of the original singular bases, with the second list of columns multiplied by \(G^{\mathsf T}\).
Use determinants of modulus at least \(e^{-2b^3}\) for both restrictions.
These follow from the [single-frame tests](Yin_C_F0539_v1.md#statement) for \(L,L^{\mathsf T}\).
In fact the residuals of the leading columns are below \(e^{-b^4}\) on (6).
The first \(a\) rows of \(G^{\mathsf T}\) have minimum row stretch bounded below on the patch.
Thus the determinant remains a homogeneous polynomial of degree \(a\) with coefficient norm bounded below, by inverse substitution or by testing a bounded right inverse.
All of this concerns a single member.
These first minors supply the leading pivot lower bounds below.

In the angle test designate also
\[
           |(Z-Z^{\mathsf T})_{(i_0,2),(i_0,1)}|(z_*)
                                              \ge e^{-C w}\chi         \tag{8}
\]
with a sufficiently large fixed \(C\).
To see this write the leading term of \(Z\) at \(z_*\) as
\[
          e^{-v_1}(\det H\det L)s_1^{-1}
                      y_1(G^{\mathsf T}\widetilde y_1)^{\mathsf T}.
\]
The coefficient has modulus between \(e^{-O(w)}\) and \(e^{O(w)}\), and the rest has norm at most \(e^{-t+u+O(w)}\).
By the height test for \(\chi\), (7) and the [skew rank-one identity](Yin_C_F0582_v1.md#disk), the wedge of these two columns restricted to \(\Omega\) has norm at least \(e^{-O(w)}\chi\).
The wedge on \(O'\) therefore has at least this norm as well.
On \(O'\) the two columns satisfy the equation for \(N_{O',O'}\) modulo \(\mathcal E\) to errors at most \(e^{-t+O(w)}+C n^4\varepsilon\).
Indeed the original corrections and all input columns from \(O\setminus O'\) disappear in that space.
For the second column use first \((L')^{\mathsf T}G^{\mathsf T}\widetilde y_1=L^{\mathsf T}\widetilde y_1\) and then the signed error (2) of the preparation.
The combined minimum stretch is at least \(e^{-O(w)}\chi\), since the columns are bounded.
After orthonormalization and multiplication of the equation by \(G\), (7) makes the residual below \(e^{-b^4}\).
The enlarged degree-two test on the first two active rows gives a determinant above \(e^{-b^3}\) for the normalized frame off an arbitrarily small fixed fraction of sites.
Multiplying back, and absorbing the smaller remainder of \(Z\) using (7), proves (8).
This argument is needed only at \(z_*\), for the member's own value of \(\chi\).

Together take fewer than \(10^{-3}n^3\) excluded available triples, using small enough site and triple fractions.
Use the retained marks of (3) of the preparation.
After the cut estimates and the permitted exposure there is a remaining product with event probability at least \(n^{-8}\), as in the [specified-point trial](Yin_C_F0582_v1.md#primary).
Use the three sites and the primary changes with the additional source restrictions in the prescription theorem.
They give a cube of \(2^{m_0}\) corners changing only the common star, all satisfying the event and the designations on a common exterior event of product probability at least \(n^{-14\cdot2^{m_0}}\).
The available set, the original correction through \(T_0\), \(G\), the second erasure and \(\mathcal E\) are fixed before the retained product.
Fixing the three stars now leaves the original product law for marks off these stars, on which that exterior event is tested.
No conditioning on success of the single-member tests is used to infer independence.

<a id="heights"></a>
## Polynomial bounds after the channel change

In the two orders of coordinates write
\[
 L'=\begin{pmatrix} A_*&b_*\\c_*&D_*\end{pmatrix},\qquad
 f=-D_*^{-1}c_*,\quad g=-b_*D_*^{-1},\quad S=A_*+b_* f,\qquad
          X=\binom{I_R}{f},\quad Y=\binom{I_R}{g^{\mathsf T}} .
\]
Return the two lifts to their respective ambient orders.
Only the first \(r\) slots change in the borders, which are affine in the primary variables and fixed over the exterior members.
The other slots have zero positive differences in both lifts.
The common deleted matrix is independent of the primary variables because the marked coefficient of \(N\) has support precisely in the active square.
The marked block \(B\) and its inverse are bounded on the patch.

Let \(\Delta_G\) be a common polynomial denominator for \(G\), uniformly bounded above and away from zero there, and take
\[
                 \mathcal H=\det H\,(\det G)^{|O|}\Delta_G^{R+1}.
\]
For \(0\le i\le R+1\), every minor of \(L'\) of order \(N-i\) multiplied by \(\mathcal H\) is a polynomial of degree \(O(n)\) in the generators, of modulus at most \(e^{v_i+O_r(\log n)}\) on \(D^+\) for its own corner.
Indeed by Jacobi's identity, up to sign it is \(\det H\det L\) times a complementary order-\(i\) minor of \(L^{-1}G\) times \(\Delta_G^{R+1}\).
Expand in \(G\) first, using at most polynomially many terms and bounded \(i\).
The remaining minors of \(L^{-1}\) cancel \(\det L\) into complementary minors of \(L\), and the [bordered determinant formula](Yin_C_F0504_v1.md#heights) applies with the original \(H\).
This also proves the polynomial identities at the exceptional singular evaluations by continuation.
The calculation avoids a separate height cost of order \(n\) for the repeated channel factor.

In particular the deleted determinant has full order-\(R\) height at \(z_*\).
For the complementary minor the columns of \(G\) on \(I_\mathrm{row}\) remain on those same axes, since each deleted row site uses its **entire** active block.
Thus its modulus after the change differs from the original one by the bounded factor \(|\det G_{\rm act}|^2\) with bounded reciprocal, in addition to the clearing factor.
This proves invertibility of \(D_*\) there and
\[
                 \log|\mathcal H\det D_*|(z_*)=v_R^\nu+O_r(w)
\]
for every corner \(\nu\).

At \(z_*\) the same comparison with the corresponding \(v_{R-i}^\nu\) holds for the largest order-\(i\) minor of \(S^\nu\) multiplied by \(|\mathcal H\det D_*|\).
Indeed \(S^{-1}\) is the corresponding compression of \(L^{-1}G\), so its decreasing singular values are at most \(C/s_i\).
The [intermediate exterior height proof](Yin_C_F0572_v1.md#heights) applies with this fixed factor in each of at most \(R\) places, using the full deleted height just proved.
The upper bound follows from restoration of the minor.
Group on each of these \(R\) positive orders at \(z_*\), using the same fixed-degree box argument there.
This argument applies to the present central matrix since its entries are still quadratic in the primary variables and \(\mathcal H\det D_*\) is common to the corners.
After the grouping all \(v_i^\nu,\ 0\le i\le R\) agree with their respective base values up to \(O_r(w)\).
Each new axis still uses a disjoint nonempty set of changed leaves.

Reverse axes to place a corner with **largest** \(\zeta\) at zero, and retain the groupings and this convention by finite pigeonholing over exterior members.
The exterior probability remains at least \(n^{-14\cdot2^{m_0}-1}\).
We need no size lower bound on \(\zeta\), and \(\zeta^\nu\le\zeta\) for each other corner of this member.
Use unsuperscripted heights and scales for the zero corner of each member.
Write \(x\) for the observed axes and \(y\) for the auxiliary ones.

Define
\[
  p_*(S)=\det S_{J,J},\qquad q_{lj}(S)=\det S_{(J,l),(J,j)},\qquad
             H_j(S)=p_*(S)e_j-\iota_J\operatorname{adj}(S_{J,J})S_{J,j}
\]
for \(j,l\le a\), where \(\iota_J\) is coordinate insertion.
By restoring \(J\), the absolute value of \(\mathcal H\det D_*\,p_*(S^\nu)\) at \(z_*\) has logarithm \(v_a^\nu+O_r(w)\).
Indeed this is the comparison with the order-\(a\) principal minor of \(L^{-1}G\) in the first \(a\) coordinates of the primary site.
Its leading exterior term contains both designated determinants.
The remaining exterior terms relative to the leading exterior singular value of the original inverse have norm at most a fixed multiple of \(s_a/s_{a+1}\) by multiplication with \(\wedge^a G\).
The gap (6) makes these terms negligible.
This argument works for a partial active block, where \(G\) need not preserve its first \(a\) axes.

Put
\[
                       \rho=v_R-v_a,\qquad
                  d_0=e^{-v_R}\mathcal H\det D_* .
\]
Then everywhere on \(D^+\) we have
\[
  |d_0|,\quad \|d_0 X\|_c,\quad \|d_0 Y\|_c,\quad
      e^\rho\|d_0\wedge^k S\|_\square,\quad
       e^{\rho+t}\|d_0\wedge^{k+1}S\|_\square
                                                \le e^{O_r(w)},        \tag{9}
\]
using affine coefficient norms and maxima on corners.
The scaled expressions are polynomials of degree \(O(n)\).
Use the minor formulas above, including the border replacements for Cramer's rule, and the comparability of \(v_R,v_a,v_{a-1}\).
At \(z_*\),
\[
             |d_0|,\qquad \min_\nu e^\rho|d_0 p_*(S^\nu)|
                                                    \ge e^{-O_r(w)} .   \tag{10}
\]

<a id="lifts"></a>
## The active difference and the two lifted columns

By submean at \(z_*\), on \(D\) off vanishing relative area all the lower bounds in (10) hold with \(e^{-g_0}\) on the right.
Indeed center a disk at \(z_*\) of radius three times the radius of \(D\) and use (9) on it.
Each loss is \(O_r(w/g_0)\), and there are only fixed-stage counts of polynomials.
In what follows take \(S_x=S(x,0)\), \(p_x=p_*(S_x)\),
\[
    h_j(x)=H_j(S_x)/p_x,\qquad
    h'_l(x)=H_l(S_x^{\mathsf T})/p_x,\qquad
      U_j=X(x,0)h_j(x),\qquad V_l=Y(x,0)h'_l(x).
\]
On these retained points the vectors and all their factors have norms \(\lesssim1\).
Their first \(a\) coordinates are \(e_j,e_l\), respectively.
Each residual \(L'(x,0)U_j,\ L'(x,0)^{\mathsf T}V_l\) has norm at most \(e^{-t+o(n)}\).
Indeed the entries of \(S_x H_j(S_x)\) are order-\((k+1)\) minors or zeros, so use (9) and the pivot lower bound.
The change back to \(L(x,0)\) uses \(U_j\) and \(G^{-\mathsf T}V_l\) and preserves the residual bound.

When \(a=1\) abbreviate these four vectors by \(h,h',U,V\).
At that corner let \(e_i\) denote the primary pivot coordinate in the ambient space and \(C^\nu\) its inverse in the changed coordinates.
Since the first coordinate equals one and the residual is on this coordinate only,
\[
 U=C^\nu e_i/C^\nu_{ii},\qquad
 V=(C^\nu)^{\mathsf T}e_i/C^\nu_{ii}.
\]
Thus for the corresponding \(Z^\nu\) of (3),
\[
            \beta^\nu=Z^\nu_{ii},\qquad
     \beta^\nu (U-V)_\Omega
                    =\big((Z^\nu-(Z^\nu)^{\mathsf T})e_i\big)_\Omega .
                                                                         \tag{11}
\]
The scalar \(\beta^\nu\) has upper bound \(e^{O_r(w)}\) on \(D^+\) and reciprocal \(\lesssim1\) at the retained points, by the pivot restoration with \(a=1\).
The factors \(e^{v_1-v_1^\nu}\) and \(\Delta_G^{R+1}\) in that comparison and their reciprocals cost at most \(e^{O_r(w)}\).
Hence \(\|(U-V)_\Omega\|\lesssim\chi^\nu\).

In the angle case at **each** corner the entry in (8) is bounded above by \(\chi^\nu\) on \(D^+\) and has its designated lower bound at \(z_*\).
It is a polynomial after the bounded denominator clearing.
Apply the same submean estimate after division by this corner's \(\chi^\nu>0\).
Thus apart from an additional vanishing relative area, (11) gives
\[
           |h_2-h'_2|\gtrsim\chi^\nu,\qquad
                   \|(U-V)_\Omega\|\lesssim |h_2-h'_2| .               \tag{12}
\]
Here subscripts on \(h,h'\) refer to entries.
No comparison of \(\chi^\nu\) with \(\chi\) at other corners is needed.
In the independent values case \(\chi^\nu\le e^{20\alpha n}\zeta^\nu\le e^{20\alpha n}\zeta\).
In the sum case \(\chi^\nu\le e^{-t/2+20\alpha n+O_r(w)}\).
All three estimates use the same test category on the whole event, fixed before the cube.
Only a submean calculation for a bounded-degree entry with its **own** supremum is needed at each angle corner after the trial.
In particular the enlarged visibility exceptional fractions in the angle designation are independent of the number of corners.

<a id="derivative"></a>
## The linear prescriptions used at an exterior center

Use the zero corner as the unforced matrix at an exterior member.
In both the \(x\) and \(y\) groups take the coefficient lists of the positive differences of \(X,Y\), on the first \(r\) columns, padded with zero on the respective central coordinates.
Apply the prescription theorem on the original ordinary sites with the chosen group as its axes.
The following verification holds whenever \(|d_0|\ge e^{-g_0}\).

By (9) the norms of the lists are at most \(e^{2g_0}\) eventually.
Their images under \(L'(0,0)\) or its transpose are supported on the three sites and the changed leaves.
Away from the three sites the forces are minus the changes in the corresponding lower border or transposed upper border.
Each group has separate minimum stretch at least \(c/n\) on these leaf forces, using disjoint supports, the increment lower bound and \(B,B^{-1}\).
The [original force test](Yin_C_F0523_v1.md#statement) therefore gives minimum stretch at least \(n^{-6}\) on the coefficient columns themselves, using the bounded channel conversion in each orientation.
The original corrections for \(L,L^{\mathsf T}\) have precisely the two column ranges allowed by that theorem as upper spaces.
They retain these inclusions after the change of channels.
On restriction to \(O'\) the extra input columns and the corrections disappear modulo \(\mathcal E\).
The leaf forces after multiplying the transposed ones by \(\tau\) differ by at most \(C u_n\) per edge because \(B^{\mathsf T}=\tau\sigma_d B\).
All leaf and central sites together satisfy the projection condition by construction, and \(u_n\le\varepsilon\) is imposed on the member.
The total force discrepancy is therefore at most \(e^{20g_0}\varepsilon\).
These facts verify every list and source hypothesis, also when the disjoint packets combine several of the original axes.

For each exterior member use its auxiliary axes \(y\) on the subspaces of the derivative test in the choices above.
The successful site and group counts impose the prescriptions for this member at every required center outside \(2\eta n\) exceptions at a passing parameter.
As in the [finer disk selection](Yin_C_F0582_v1.md#fine), take the bounded-overlap grid of fine disks \(E\) of radius \(n^{-1/100}\) times that of \(D\), retaining \(E^+=n^{2/2500}E\subseteq D\).
They number \(O(n^{2/100})\) and leave only a boundary strip of vanishing relative area.
Use \(E_1=n^{1/2500}E\) and the annulus law between \(E_1,E^+\).

For a member retain a fine disk when its parameter hypotheses for the auxiliary lists, including \(|d_0|\ge e^{-g_0}\) and all the prescription implications, hold on annulus mass at least \(0.99\).
The weighted overlap bound there makes the sum of areas of the other fine disks less than \(\omega |D|/20\) by choosing the initial relative area losses small enough.
This uses the one common set of passing parameters for all lists on this member and the submean bound for \(d_0\).
Label a center regular on this member if the disk is retained and these hypotheses and successful group counts at the center hold on mass at least \(3/4\).
Otherwise label it exceptional.
By averaging, at least \(n/2\) available exterior centers are regular on each retained disk.
Use score \(\zeta\) of the member's zero corner at all centers and permit equal labels.

Apply ordered selection separately on the fine disks.
The simultaneous exceptions, including the marked observation tests in both orientations on every bipartition, have total probability at most
\[
           O(n^{2/100-B_2})+\exp(O(n)-c n b_n),\qquad
                                  B_2>14\cdot2^{m_0}+12 ,
\]
where the positive constant can use the fixed choices at this stage.
This is less than the exterior event probability with our choice of starts.
All menus were prescribed from candidates.
Take a member \(s\) passing all selections.
For each of its retained disks and each supplied mark there are two alternatives \(s'\), with \(\zeta'\ge\zeta\), having a common set of passing parameters with \(s\) of mass at least \(1/2\) for the corresponding center.
These sets can differ between the two alternatives.
Only restrictions on members of the original product were used.

<a id="observation"></a>
## The actual errors and their weights

Use \(X^0=X(x,0)\), \(Y^0=Y(x,0)\) at \(s\).
For \(a\ge2\) take each ordered pair of distinct \(j,l\le a\).
At \(a=1\) use \(j=l=1\).
At each observed corner take the polynomial in a matrix \(W\)
\[
 \begin{split}
       P_x(W)&=e^{2\rho}\big(p_x q_{lj}(W)-q_{lj}(S_x)p_*(W)\big),\\
       A_x&=e^{2\rho}H_j(S_x)H_l(S_x^{\mathsf T})^{\mathsf T}.
 \end{split}
\]
By the [rank-one gradient identity](Yin_C_F0576_v1.md#columns),
\(DP_x(S_x)[Z_0]=\operatorname{Tr}(A_x Z_0)\).
On a passing annulus parameter for one alternative, (9) gives
\[
             \max_{x,y}|P_x(S(x,y))|\le e^{-t+o(n)} .
\]
This test uses just the base.
All unscaled response coefficients and the gradient at the base are \(\lesssim1\), and the alternative response coefficients are likewise bounded by its own \(d_0\) test.

At the exterior center write \(D_{s'}-D_s=\iota u_0+v_0\pi\) for the actual change of the deleted matrix, with insertion and restriction for the first \(r\) coordinates.
Extend the weights by zero to the ambient orders.
They use only the original coordinates away from the three fixed sites.
Use the [two resolvent identities and derivative estimate](Yin_C_F0570_v1.md#response) with the rectangular sizes above.
We record the linear tests explicitly.
Use \(F_i=\pi_i X^0,\ G_i=\pi_i Y^0\) on the first \(r\) rows at site \(i\), with the corresponding notation for other members or for the positive auxiliary differences.
The second list is in the column orientation.
For arbitrary \(r\)-by-\(r\) matrices \(Q_1,Q_2\), prescribe the two auxiliary positive outputs at the alternative as \(Q_1,Q_2\) on the active slots.
All other positive slots vanish.
Use assignments of norm at most \(K'\) for the auxiliary argument, with \(K'\ge1\).

Take both resolutions of the inverse difference, using the alternative response on the factor with the changed argument.
For the auxiliary direction the four terms in the derivative of the central difference are
\[
          Q_2^{\mathsf T}u_0 X^0+
              V_{s'}^+ F_i+G_i^{\mathsf T}U_{s'}^+
                               +(Y^0)^{\mathsf T}v_0 Q_1 ,              \tag{13}
\]
padding \(Q_1,Q_2\) by zero columns to order \(R\).
Here \(V_{s'}^+\) is the alternative positive row response times \(v_0\), and \(U_{s'}^+\) is \(u_0\) times the alternative positive column response.
Both are independent of \(x\) and have norm \(\lesssim K'\).
Before differentiating use the square-free expansion of the alternative central matrix and the **unreduced** difference, imposing the excluded linear forms from the alternative alone.
The linear term of its own central matrix is then zero.
The other deletions are common to all \(x,P_x\), since the coefficient lists of the affine borders in \(y\) are the same.
Thus the trace against \(A_x\) of (13) has modulus \(\lesssim e^{-t}K'\) simultaneously in \(x\).
These are the [rectangular change identities](Yin_C_F0576_v1.md#change) used before any replacement of \(v_0\).

Set
\[
       \mathcal X=d_0 X^0,\quad\mathcal Y=d_0 Y^0,\quad
          \mathcal A=d_0^2 A_x,\qquad
       J_X=\mathcal X\mathcal A,\qquad J_Y=\mathcal Y\mathcal A^{\mathsf T}.
\]
After multiplication by \(d_0^3\), the first and fourth traces give the bilinear entry pairings of \(Q_2,Q_1\) against \(u_0 J_X,\ v_0^{\mathsf T}J_Y\), respectively.
The other two traces are linear combinations of the entries of \(\pi_i J_X,\pi_i J_Y\) with coefficients of norm \(\lesssim K'\).
In particular these coefficients are independent of \(x\).
Equivalently the sum of the desired pairings is
\[
                   T_i c+z,\qquad
               \|c\|\lesssim K',\qquad \|z\|\lesssim e^{-t}K',           \tag{14}
\]
in Boolean coefficients.
Here \(T_i\) is the map in the row theorem with affine lists \(\pi_i\mathcal X,\pi_i\mathcal Y\) and factors \(\mathcal A,\mathcal A^{\mathsf T}\), as in its [cofactor application](Yin_C_F0585_v1.md#cofactor).
Minus signs are included in \(c\).
We also allow two pairings multiplied by bounded polynomials in \(S_x\) as specified next, with separate coefficient slots as there.
All such upper bounds on multipliers at passing parameters mean \(\lesssim1\).

<a id="columns"></a>
## Which observations to keep

Use
\[
           b_0(x)=e^\rho d_0 p_x,\qquad
                  J_X=d_0 b_0^2 U_j (h'_l)^{\mathsf T},\qquad
                  J_Y=d_0 b_0^2 V_l h_j^{\mathsf T} .
\]
The following choices give a column on leaves and the orientation of its scalar weights.
All the pairs of columns in a single choice use the same \(T_i\) for both alternatives.
Write \(e_{\rm reg}=e^{-t}\) for the regularizing parameter of the row theorem except where indicated.

1. For the two distinct coordinates use the **same** matrix unit in \(Q_1,Q_2\) at cost \(K'\lesssim1\).
   Vary the row of this unit to get the whole vector of \(r\) tested entries.
   Column \(l\) gives \(u_0 J_X e_l\) alone, and column \(j\) gives \(v_0^{\mathsf T}J_Y e_j\) alone.
   Indeed the other term at each of these columns vanishes identically.
   Use the respective columns \(J_X e_l,J_Y e_j\).
2. In the angle test again prescribe the same units at cost \(K'\lesssim1\).
   Multiply column two by \(b_0(x)\) and subtract \(b_0(x)h_2(x)\) times column one.
   The two scalar multipliers are polynomials of degree \(k\) in \(S_x\) with the denominators already cleared, by (9).
   The \(Y\) term vanishes identically, leaving \(u_0\) applied to
\[
                           d_0 b_0^3 U (h'_2-h_2).
\]
   Use \(b_0(x)h'_2(x)\) instead in the subtraction to retain \(v_0^{\mathsf T}\) applied to \(d_0 b_0^3 V(h_2-h'_2)\).
   These cancellations hold at every observed corner by polynomial continuation.
   In particular the weights of the two orientations need no comparison in this test.
3. In the independent values test use a matrix unit in one of \(Q_1,Q_2\) and zero in the other, and then interchange the two.
   By \(\zeta'\ge\zeta\) and (4) of the prescription theorem we can take \(K'\lesssim1/\zeta\).
   Use column one of \(J_X\) and of \(J_Y\) separately, with their own weights.
4. In the sum test take \(e_{\rm reg}=e^{-t/2}\).
   Use the same unit in both lists and column one, with \(K'\lesssim1\).
   The retained changes give
\[
           \|v_0^{\mathsf T}-u_0\|\le C k_2 u_n
                                            \lesssim e^{-t/2+20\alpha n}
\]
   on the ambient leaf coordinates, where \(k_2\) is the fixed-stage packet bound for an exterior step.
   Indeed the two blocks use \(B\) and \(B^{\mathsf T}=\sigma_d B\), and \(u_n\le\varepsilon\) at the base.
   Use \(u_0\) applied to \((J_X+J_Y)e_1\) and add \(e^{-t/2+20\alpha n+o(n)}\) to the error in (14).

In each case the indicated leaf vectors, before multiplication by the actual weights, are polynomials in the generators, of degree \(O(n)\) and norm at most \(e^{O_r(w)}\) on \(D^+\) by (9).
In particular the angular terms use the polynomial combinations just given to express their values.
The factor \(b_0(0)\) and its inverse have subexponential cost at retained points.

<a id="directions"></a>
## Directions for the full polynomial quotient

Apply the row theorem to the base member with sites in the available exterior set away from the three primary sites.
All its lists and multipliers are now the **actual** scaled polynomials at this member.
The cofactor matrix \(\mathcal A=b_0^2 h_j(h'_l)^{\mathsf T}\) has degree \(2k\) in \(S_x\) at each parameter, and all column multipliers have degree at most \(k\).
The parameter set for the lower bound consists of the retained points of (10)–(12) passing the prescription tests.
Its complement costs arbitrarily small fixed relative area plus \(o(1)\).
The simultaneous prescriptions apply on the \(x\) axes of the two lists scaled by \(d_0\), since the cost of \(1/d_0\) is subexponential at these points.
This supplies (1) of the row theorem with \(\zeta\) of the base.

For the other test of that theorem, when \(j\ne l\) the distinct active entries control the coefficients separately.
For \(a=1\) use the following direct consequences of (11)–(12) on every observed corner,
\[
   \|\pi_i\mathcal X h-\pi_i\mathcal Y h'\|
       \lesssim |h_2-h'_2|+e^{20\alpha n}(\zeta+e_{\rm reg}) .
\]
Indeed in the angle test the first term suffices.
In the independent values and sum tests use the respective bounds on \(\chi^\nu\) at all corners.
Here the site rows are in \(\Omega\), exactly the region on which (11) is available.

Consequently the corner bound (2) there holds with
\(K\le e^{20\alpha n+o(n)}\), also for the two angular multipliers.
For this precise loss, if \(z_1 h,z_2 h'\) are the two scalar multiples at a row of the approximant, the active sum controls \(z_1+z_2\) by its first coordinate.
Subtracting the common multiple of \(h\) controls \(z_2(h_2-h'_2)\) with subexponential cost.
The weighted separate term controls \(\zeta z_2\), and \(|z_2|\lesssim\|c\|\) using the bounds on the factorizations and the multipliers.
The only extra factor \(e^{20\alpha n}\) therefore enters linearly.
One may use \(K=e^{21\alpha n}\) for the two tests together eventually.

On each retained fine disk \(E\) the [scalar row conclusion](Yin_C_F0585_v1.md#analytic) gives rows \(a_i^{\mathsf T}\), applied to the Boolean coefficient lists through degree \(6k+1\), satisfying the marked direction condition off vanishing total relative area.
Use all the fixed choices before contraction, with a separate row family for each choice of the map \(T_i\).
The chart for this application contains \(2D\), and the row theorem normalizes separately at each site.
Assign zero directions at unused centers, of which the count in \([n]\) outside the available exterior set is \(o(n)\).
Use the theorem with direction loss \(\kappa/2\) there.
For the [marked test](Yin_C_F0522_v1.md#statement) restrict to the center side of the chosen bipartition.
The absolute upper bound on the number of bad centers for each unit functional persists on every subset.
The construction of the analytic rows and the direction count take place before restricting to marks selected by the ordered comparison.
At all passing annulus parameters on \(E^+\), (4) of the row theorem gives
\[
       |a_i^{\mathsf T}(T_i c+z)|
                            \lesssim e^{42\alpha n}
                                           (\|z\|+e_{\rm reg}\|c\|).    \tag{15}
\]
The bound at the annuli uses no lower hypothesis there.
There is no multiplication of the loss in \(K\) by the dimension of the Boolean coefficient space.

<a id="transfer"></a>
## Separate scalar weights and leaf recovery

Remove the common block from each vector of \(r\) tested entries on the annulus parameters.
Use \(B^{-1}\) for the row changes and \((B^{\mathsf T})^{-1}\) for the column changes, with the first choice in the sum test.
These are bounded changes.
For the original orientation use the first channel at each leaf.
For the transpose use the first row of \(G^{-\mathsf T}\), applied to the vector in the changed coordinates.
Since \(G^{-1}\) preserves the active subspace, that row uses only active coordinates, and it is the same at every leaf.
In the sum case use both readings separately.
Multiply the latter reading by a common denominator of bounded degree with modulus bounded above and away from zero on the compact patch.
These operations are independent of \(x\) and commute with applying the row.
They restore the original channel required by each recovery inequality at zero, up to the bounded scalar clearing.

For each choice let \(\mathcal Y_l^{\rm obs}\) denote the Boolean coefficient column of the selected scalar at leaf \(l\).
Use zeros at unused sites.
These expressions have degree \(O(n)\) in the generators, and supremum at most \(e^{g_0}\) on \(E\).
Writing \(w_l\) for the actual scalar weight in the chosen orientation, (14) and (15) give
\[
             \Big|a_i^{\mathsf T}\sum_l w_l\mathcal Y_l^{\rm obs}\Big|
                                 \lesssim e^{42\alpha n} e^{-\sigma},
            \quad
     \sigma=\begin{cases}
           t &\text{for two distinct coordinates or angle},\\
           a_* &\text{for independent values},\\
           t/2-20\alpha n &\text{for the sum}.
          \end{cases}                                                  \tag{16}
\]
Indeed in the independent test \(e^{-t}/\zeta=e^{-a_*}\), and in the sum test we included the mismatch in the error.
For the two angular multipliers use (14) with the two sets of independent coefficient slots and the same polynomial multipliers on the errors.
These multipliers are bounded by (9) on all corners.
In every case (16) concerns the same base functions and the same row for the two alternatives.

By [annulus transfer](Yin_C_F0492_v1.md#statement) the estimate passes to \(E_1\) for each alternative separately, with further cost \(e^{o(n)}\).
Subtract the two bounds and divide by the distinguished scalar weight, with reciprocal modulus at most \(3n\).
The remaining scalar weights belong to the prescribed menu on the common pool of at most \(n^{1/100}\) leaves.
They are independent of the spectral variable, including in the angular case where the two orientations were separated before the transfer.
Thus the marked observation test applies at exponent \(\sigma-45\alpha n\).
Its direction count and marked pair assumptions are exactly the estimates just established on this bipartition.

Outside vanishing area relative to \(D\) the retained points of the direction condition on these fine disks are now covered, per disk and choice, by \(O(n^{2/100})\) families.
On each family the zero coefficient on a fixed positive fraction of leaves has distance at most
\[
                             e^{-\sigma+45\alpha n+10g_0}
\]
to a fixed linear space of dimension at most \(n^{2/100}\).
Remove any unused sites outside the available exterior set at a cost of \(o(n)\) leaves, by restricting the prediction space.
There is no need to intersect the leaf sets of two different observations.

At the zero corner divide by \(d_0 b_0(0)^2\) for the two distinct coordinates, independent values and sum, also removing the denominator clearing where used.
These factors and their reciprocals cost \(\lesssim1\).
In the angle test divide by \(d_0 b_0(0)^3(h'_2(0)-h_2(0))\) or its negative, at cost \(\lesssim e^{t-d_*}\) by (12) **at the zero corner**.
In the sum case replace half the sum by the desired individual column on the retained leaves using (11), with error \(\lesssim e^{-t/2+20\alpha n}\).
This use of the sum occurs only in the leaf observations.
The full residual estimates are applied to the two original columns separately.
All pointwise divisions preserve the reference spaces since they are linear.
In particular, at zero we obtain the first-channel observations of
\[
                        U_j(0),\qquad G^{-\mathsf T} V_l(0)
\]
in their respective orientations at error at most \(e^{-m+70\alpha n+o(n)}\).
For the angle test this uses \(d_*\ge m\), and for independent values it uses \(a_*\ge m-20\alpha n\).

Use the original recovery inequalities with the actual residuals for \(L,L^{\mathsf T}\), bounded by \(e^{-t+o(n)}\).
They yield both projected column bounds with the same error up to subexponential cost.
Each family uses \(O(n^{1/10+2/100})\) added dimensions.
There are \(O(n^{2/100})\) families per fine disk, \(O(n^{2/100})\) fine disks per original disk and a fixed number of choices depending only on \(r\).
This fits the stated dimension budget since the total exponent is \(16/100\).
All constants from this count and all powers in the area losses of the marked test are fixed at each stage before the starts.
In particular its relative area \(O(n^{-c})\) per fine disk, with possibly stage-dependent \(c>0\), sums with the areas as weights to \(o(|D|)\).

<a id="area"></a>
## The descending planes on the original sites

At zero assemble the \(a\) lifted columns in the original coordinates in each orientation.
For \(a\ge2\) take each index with one different partner.
The matrices have minimum stretch bounded below by a fixed positive number on the patch.
Indeed the first \(a\) rows give identity before the inverse transpose channel change, which has bounded inverse.
For the first orientation write the column matrix \(Z_0\) as \(Z_1+Z_2\) by orthogonal projection onto the leading \(a\)-plane and its complement.
The residual gives
\[
             \|Z_2\|\le e^{-t+u+o(n)},\qquad
                   PZ_2=\left(\sum_{i>a}s_i^{-1} P y_i
                                           \widetilde y_i^{\mathsf T}\right)LZ_0 .
\]
On (6) the first bound makes \(Z_1\) a frame of the plane with a bounded right inverse onto that plane.
On qualified good points the second identity gives
\[
                                \|PZ_2\|\le e^{-t+\alpha n+o(n)}
\]
by the induction through \(r\), the initial projections through \(h_*\) and the tail.
Subtracting this from the projected columns and lifting by \(Z_1\) bounds \(\|P\Pi_a\|\) by \(e^{-m+75\alpha n}\).
Apply the same proof to the second assembled columns with the original \(L^{\mathsf T}\) and \(\widetilde P\).

The lost relative area among qualified good points is below \(\omega/2\) for large sizes.
Indeed the fixed area allowances for the member tests, the losses on fine disks under weighted overlap and the boundary strip can be kept below \(\omega/4\) in all.
The other losses come from submean at the fixed-stage corners, analytic row normalization and marked sampling, all vanishing by the indicated order of choices.
Approximating the extra spaces by rational spans at each fixed size preserves the test with the stated slack.
This contradicts failure at every corner, and proves the \(n^{-6}\) bound on the joint tested failure at \(z_*\).

Use the [disk summation proof](Yin_C_F0582_v1.md#area).
Integrate over the specified point, apply Markov's inequality at half the area and sum over sizes and the \(O(n^{1/100})\) disks.
Almost surely eventually no disk has tested failure on more than half of its area.
The original site, size and force requirements, and those of the second preparation including \(u_n\le\varepsilon\), hold eventually.
The remaining point and member tests, including deletion, designation, and the fixed relative fraction requirements, leave more than half the disk for the specified point outside disks of vanishing total area.
This follows by bounded overlap from their vanishing area losses on the chart.
The new tests on the second erasure are used here at fixed fractions, with no bound on their decay rate.
It follows that the disk estimates hold as required on the retained disks.
Take the sum of the \(O(n^{1/100})\) new spaces and the common axes once per chart in each orientation.
The extra sum has dimension \(o(n)\).
The qualifications cost vanishing area, and the remaining relative loss can be sent to zero in countable stages in \(\omega\).
Using the complementary estimates outside (6) and the first case following it gives the induction step.
Ties are covered by the last tied index, or the tail if the tie passes \(h_*\).
This proves (1), (2), (4) and the assertion about the enlarged removed spaces, since the rank cost of the channel images is at most \(q^2\) per unit of dimension.

<a id="comparison"></a>
## Passing to the determinant

Exhaust regular patches on all sheets with both the exponent and dimension allowances tending to zero.
Advance the approximation stages sufficiently slowly on each path to obtain spaces of total dimension \(o(n)\).
The sum of terms starting at index two in \(P L^{-1}\widetilde P^{\mathsf T}\) has normalized positive log norm tending to zero in area.
This follows even with a single projection by (1), the higher initial estimates and the original tail.
When \(\tau=1\), the first term has norm at most \(e^{2\delta n}\) at a passing stage by (2).
For the other sign that term has rank at most one.

Use [the principal approximation and channel transfer](Yin_C_F0540_v1.md#projection), retaining the two additional spaces of the comparison at cutoff \(r\), the omitted axes and the conjugate of the second ordinary space for input restriction.
The true inverse on the ordinary coordinates is approximated to error one off vanishing area on field-invertible sizes.
Further allowed enlargements preserve the bounds.
Consequently in the projected comparison \(J_r/n\) can be replaced by \(J_1/n\) for either sign, since their difference is bounded by \(r-1\) times the normalized positive log of the second decreasing singular value.
For \(\tau=1\) the whole \(J_r/n\) tends to zero in area.
By the [exterior estimate](Yin_C_F0508_v1.md#statement) and [fixed exponent criterion](Yin_C_F0506_v1.md#limit) these removals are valid in every stated local norm with sheet maximum.
The level-independent scalar replacement of the prescribed minors proves (5).
The negative sign estimate (4) concerns the leading columns themselves and remains available before this last transfer.

## Current assessment

[Selected decision](#decision-planes-reviewed)

## Assessment history

### Decision planes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:35 |
| status | open |
| reason | Exact common values and multipliers depending on the observed variables separate the two actual leaf weights. The proposed descending projections remove the accuracy premise for the positive sign and leave a specific leading estimate for the negative sign. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Full projection](#statement) | Both signs, the one-sided rates from the second index, both leading estimates, the cutoff and centered comparison, stages and coupling. |
| argument | [Disk tests](#argument) | Whole proof starting with the original inverse, the heights and the split into four cases. |
| support | [Choices](#choices) | Site losses, widths, original stage starts and later erasures. |
| support | [Trial](#trial) | Angular designation, triple and exposure. |
| support | [Heights](#heights) | Clearing the channel denominators, grouping and restoration of the partial active block. |
| support | [Lifts](#lifts) | Full residuals, active component of the angle and retained area. |
| support | [Prescriptions](#derivative) | Positive columns and selection of the alternative members on finer disks. |
| support | [Derivative](#observation) | Unreduced changes, four terms and the actual error lists. |
| support | [Weights](#columns) | Exact cancellation in the two coordinates and the three tests of the first column. |
| support | [Directions](#directions) | Corner comparison and analytic rows with the indicated losses. |
| support | [Transfer](#transfer) | Both orientations, scalar observations and level-independent recovery. |
| support | [Planes](#area) | Complement estimates, descent, probabilities and area. |
| support | [Comparison](#comparison) | Two inclusions, true inverse and norm limit. |
| dependency | [signed preparation](Yin_C_F0586_v1.md#statement) | Signs, normalization, channel change, erased and retained sites. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input model and independence. |
| dependency | [principal approximation](Yin_C_F0509_v1.md#ordinary) | Original choice and approximation outside vanishing area. |
| dependency | [exterior square](Yin_C_F0546_v1.md#finish) | Optional stronger simultaneous principal approximation. |
| dependency | [ordinary height disks](Yin_C_F0546_v1.md#argument) | Grid and original height conventions. |
| dependency | [projected determinant comparison](Yin_C_F0540_v1.md#statement) | Comparison at cutoff equal to the least active rank. |
| dependency | [capped comparison](Yin_C_F0582_v1.md#statement) | Scope of the earlier accuracy bound. |
| dependency | [signed test](Yin_C_F0544_v1.md#statement) | Remaining negative-sign test. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar question. |
| dependency | [the initial projections above the least rank](Yin_C_F0540_v1.md#ordinary) | Initial projections from the next index. |
| dependency | [ordinary tail](Yin_C_F0502_v1.md#statement) | Logarithmic tail of the original inverse. |
| dependency | [block argument](Yin_C_F0571_v1.md#argument) | Marked block and its inverse. |
| dependency | [disk convention](Yin_C_F0571_v1.md#disk) | Borel single-member disk requirements and induction. |
| dependency | [bordered heights](Yin_C_F0524_v1.md#heights) | Original complementary heights. |
| dependency | [oscillation bound](Yin_C_F0500_v1.md#oscillation) | Additional target and volume estimates. |
| dependency | [skew rank-one identity](Yin_C_F0582_v1.md#disk) | Leading two-column area. |
| dependency | [original force test](Yin_C_F0523_v1.md#statement) | Original force and recovery under the two equations. |
| dependency | [observed row theorem](Yin_C_F0585_v1.md#statement) | Linear tests, determinant scales and direction hypothesis. |
| dependency | [mark fraction before the widths](Yin_C_F0585_v1.md#fractions) | Distinguished count fixed before widths. |
| dependency | [marked test](Yin_C_F0522_v1.md#statement) | Graph with analytic observations. |
| dependency | [prescription theorem](Yin_C_F0586_v1.md#test) | Both types of prescribed outputs on all common subspaces. |
| dependency | [rectangular derivative](Yin_C_F0574_v1.md#change) | Rectangular counts and exclusions. |
| dependency | [Boolean first derivative](Yin_C_F0570_v1.md#statement) | Uniform exclusions for all the observed corners. |
| dependency | [intermediate exterior height proof](Yin_C_F0572_v1.md#heights) | Height grouping, singular comparisons and disjointness. |
| dependency | [source restriction on the primary cube](Yin_C_F0586_v1.md#sites) | Projection bound on the axes, collision counts and disjoint groups. |
| dependency | [stage starts](Yin_C_F0586_v1.md#schedule) | Width and source schedule before the enlarged erasure. |
| dependency | [graph choices](Yin_C_F0566_v1.md#choices) | Two sets of ordered menus. |
| dependency | [nonprincipal deletion result](Yin_C_F0579_v1.md#different) | Full exterior height of the original deleted square. |
| dependency | [single-frame tests](Yin_C_F0539_v1.md#statement) | Separate designated leading determinants. |
| dependency | [specified-point trial](Yin_C_F0582_v1.md#primary) | Initial cuts, freezing and designation with member tests. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Polynomial realization for arbitrary complementary orders. |
| dependency | [finer disk selection](Yin_C_F0582_v1.md#fine) | Weighted overlap, labels, fine disks and ordered choices. |
| dependency | [rank-one gradient identity](Yin_C_F0576_v1.md#columns) | Rank-one derivative with a prescribed coefficient. |
| dependency | [two resolvent identities and derivative estimate](Yin_C_F0570_v1.md#response) | Unreduced quadratic difference, both orders and simultaneous derivative. |
| dependency | [rectangular change identities](Yin_C_F0576_v1.md#change) | Trace pairing before comparing the two leaf weights. |
| dependency | [cofactor application](Yin_C_F0585_v1.md#cofactor) | Changing column multipliers and corner comparison. |
| dependency | [scalar row conclusion](Yin_C_F0585_v1.md#analytic) | Actual upper bound and direction condition on fine disks. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Supremum on the inner enlargement. |
| dependency | [disk summation proof](Yin_C_F0582_v1.md#area) | Summation of joint failures on the disk grid. |
| dependency | [the principal approximation and channel transfer](Yin_C_F0540_v1.md#projection) | Enlargements and original inverse approximation. |
| dependency | [exterior estimate](Yin_C_F0508_v1.md#statement) | Positive log sums and scalar normalization. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | From area to all finite local powers with all sheets. |

### Decision planes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:46 |
| status | proved |
| reason | The two active coordinate choices and the angular multipliers give the requisite bounds for the actual weights. The independent review confirms the full second and later projections, the positive comparison and the stated first negative estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Full projection](#statement) | Both signs, the one-sided rates from the second index, both leading estimates, the cutoff and centered comparison, stages and coupling. |
| argument | [Disk tests](#argument) | Whole proof starting with the original inverse, the heights and the split into four cases. |
| support | [Choices](#choices) | Site losses, widths, original stage starts and later erasures. |
| support | [Trial](#trial) | Angular designation, triple and exposure. |
| support | [Heights](#heights) | Clearing the channel denominators, grouping and restoration of the partial active block. |
| support | [Lifts](#lifts) | Full residuals, active component of the angle and retained area. |
| support | [Prescriptions](#derivative) | Positive columns and selection of the alternative members on finer disks. |
| support | [Derivative](#observation) | Unreduced changes, four terms and the actual error lists. |
| support | [Weights](#columns) | Exact cancellation in the two coordinates and the three tests of the first column. |
| support | [Directions](#directions) | Corner comparison and analytic rows with the indicated losses. |
| support | [Transfer](#transfer) | Both orientations, scalar observations and level-independent recovery. |
| support | [Planes](#area) | Complement estimates, descent, probabilities and area. |
| support | [Comparison](#comparison) | Two inclusions, true inverse and norm limit. |
| dependency | [signed preparation](Yin_C_F0586_v1.md#statement) | Signs, normalization, channel change, erased and retained sites. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input model and independence. |
| dependency | [principal approximation](Yin_C_F0509_v1.md#ordinary) | Original choice and approximation outside vanishing area. |
| dependency | [exterior square](Yin_C_F0546_v1.md#finish) | Optional stronger simultaneous principal approximation. |
| dependency | [ordinary height disks](Yin_C_F0546_v1.md#argument) | Grid and original height conventions. |
| dependency | [projected determinant comparison](Yin_C_F0540_v1.md#statement) | Comparison at cutoff equal to the least active rank. |
| dependency | [capped comparison](Yin_C_F0582_v1.md#statement) | Scope of the earlier accuracy bound. |
| dependency | [signed test](Yin_C_F0544_v1.md#statement) | Remaining negative-sign test. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar question. |
| dependency | [the initial projections above the least rank](Yin_C_F0540_v1.md#ordinary) | Initial projections from the next index. |
| dependency | [ordinary tail](Yin_C_F0502_v1.md#statement) | Logarithmic tail of the original inverse. |
| dependency | [block argument](Yin_C_F0571_v1.md#argument) | Marked block and its inverse. |
| dependency | [disk convention](Yin_C_F0571_v1.md#disk) | Borel single-member disk requirements and induction. |
| dependency | [bordered heights](Yin_C_F0524_v1.md#heights) | Original complementary heights. |
| dependency | [oscillation bound](Yin_C_F0500_v1.md#oscillation) | Additional target and volume estimates. |
| dependency | [skew rank-one identity](Yin_C_F0582_v1.md#disk) | Leading two-column area. |
| dependency | [original force test](Yin_C_F0523_v1.md#statement) | Original force and recovery under the two equations. |
| dependency | [observed row theorem](Yin_C_F0585_v1.md#statement) | Linear tests, determinant scales and direction hypothesis. |
| dependency | [mark fraction before the widths](Yin_C_F0585_v1.md#fractions) | Distinguished count fixed before widths. |
| dependency | [marked test](Yin_C_F0522_v1.md#statement) | Graph with analytic observations. |
| dependency | [prescription theorem](Yin_C_F0586_v1.md#test) | Both types of prescribed outputs on all common subspaces. |
| dependency | [rectangular derivative](Yin_C_F0574_v1.md#change) | Rectangular counts and exclusions. |
| dependency | [Boolean first derivative](Yin_C_F0570_v1.md#statement) | Uniform exclusions for all the observed corners. |
| dependency | [intermediate exterior height proof](Yin_C_F0572_v1.md#heights) | Height grouping, singular comparisons and disjointness. |
| dependency | [source restriction on the primary cube](Yin_C_F0586_v1.md#sites) | Projection bound on the axes, collision counts and disjoint groups. |
| dependency | [stage starts](Yin_C_F0586_v1.md#schedule) | Width and source schedule before the enlarged erasure. |
| dependency | [graph choices](Yin_C_F0566_v1.md#choices) | Two sets of ordered menus. |
| dependency | [nonprincipal deletion result](Yin_C_F0579_v1.md#different) | Full exterior height of the original deleted square. |
| dependency | [single-frame tests](Yin_C_F0539_v1.md#statement) | Separate designated leading determinants. |
| dependency | [specified-point trial](Yin_C_F0582_v1.md#primary) | Initial cuts, freezing and designation with member tests. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Polynomial realization for arbitrary complementary orders. |
| dependency | [finer disk selection](Yin_C_F0582_v1.md#fine) | Weighted overlap, labels, fine disks and ordered choices. |
| dependency | [rank-one gradient identity](Yin_C_F0576_v1.md#columns) | Rank-one derivative with a prescribed coefficient. |
| dependency | [two resolvent identities and derivative estimate](Yin_C_F0570_v1.md#response) | Unreduced quadratic difference, both orders and simultaneous derivative. |
| dependency | [rectangular change identities](Yin_C_F0576_v1.md#change) | Trace pairing before comparing the two leaf weights. |
| dependency | [cofactor application](Yin_C_F0585_v1.md#cofactor) | Changing column multipliers and corner comparison. |
| dependency | [scalar row conclusion](Yin_C_F0585_v1.md#analytic) | Actual upper bound and direction condition on fine disks. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Supremum on the inner enlargement. |
| dependency | [disk summation proof](Yin_C_F0582_v1.md#area) | Summation of joint failures on the disk grid. |
| dependency | [the principal approximation and channel transfer](Yin_C_F0540_v1.md#projection) | Enlargements and original inverse approximation. |
| dependency | [exterior estimate](Yin_C_F0508_v1.md#statement) | Positive log sums and scalar normalization. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | From area to all finite local powers with all sheets. |
| review | [Independent review](../audits/reviews/Yin_R_F0590_v1.md#finding) | Independent review of the descending projections with exact common observations and the positive signed limit. |
