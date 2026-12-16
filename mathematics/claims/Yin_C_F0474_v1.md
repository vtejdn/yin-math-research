---
author: Yin
---

# Half precision for an isolated first singular direction at arbitrary height

<a id="statement"></a>
## Common spaces with a prescribed small area loss

Use the [unrestricted additive model, ordinary sites and grid](Yin_C_F0472_v1.md#statement), with \(w=n/b^{40},\ b=\log n\), on \(D_R\).
Fix \(a>0,\ 0<\tau<a/10,\ \omega>0\) and sufficiently small \(0<\eta<10^{-4}\).
In addition to the disk omissions of that result discard disks of total area at most \(C_0\omega\) for an absolute overlap constant.
Consider every remaining disk with
\[
       t=v_1-v_0,\qquad h_2=(v_2-v_1)^+,\qquad t\ge 2h_2+an .           \tag{1}
\]
Almost surely for all sufficiently large sizes there are spaces \(U,\widetilde U\) in \(\mathbb C^O\) of dimension at most \(25\eta n\) each, fixed over these disks.
On a set of relative area at least \(1-2/b\) in each such disk, the first unit right singular directions \(y,\widetilde y\) of \(S,S^{\mathsf T}\) are simple and have
\[
     \operatorname{dist}(y,U),\quad\operatorname{dist}(\widetilde y,\widetilde U)
                              \le e^{-\ell_1/2+\tau n}.                \tag{2}
\]
The proof implements [ordering on a cube](../ledger/Yin_L_F0080_v11.md#ordered) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="proof"></a>
## A failure event with member-dependent data

Condition on \(B_n=A+L\), with \(\|A\|\le n,\ J^+(A)\le M_0 n\) for fixed \(M_0>1+\ell_\nu\), along any deterministic sequence with \(\operatorname{rank}L=o(n)\).
Use the [ordinary estimates for this splitting](Yin_C_F0460_v1.md#sites) including the [normalization and force tests](Yin_C_F0450_v1.md#statement) at radius \(R+2\).
We use their single-size failure bounds for fixed tests, with fixed constants at each specified tolerance.

Take [independent marks](Yin_C_F0441_v1.md#statement) for \(Z\) and deterministic minimizing phases \(p^{(n)}\) for its energy.
Use the [phase exclusion](Yin_C_F0458_v2.md#statement) at radius \(R+2\).
Its deletion allowance \(\delta_0\) is independent of the bounded drift norm by the [choice from the rectangle estimate](Yin_C_F0458_v2.md#proof).
Use a fixed singular cutoff \(C\) with \(M_0/\log C<\delta_0/2\), moving the part of \(A\) above \(C\) to \(L\) only in the phase exclusion.
The remaining drift is bounded by \(C\), the new remainder has rank at most \(\delta_0 n\) eventually, and all matrix and site data for our other estimates are unchanged.
For the cap \(K_0\) of the exclusion take twice the upper coordinate constant of the ordinary normalization at \(\kappa_0<\min(1/100,\delta_0/10)\), or one if larger.
The exclusion has a bad set of area at most \(\omega\), fixed before the noise.
Discard disks where it covers at least a quarter of the disk.
This costs at most \(C_0\omega\) by bounded overlap.

For a remaining deterministic disk consider the tests of the [single-disk failure argument](Yin_C_F0454_v1.md#proof).
Require \(\|Z\|\le n^2\), (1), and \(0\le v_j-F_j\le w\) for \(j=0,1,2\) on relative area at least \(1-b^{-60}\), using the member's own suprema on \(D^+\).
Call the latter points good, omitting the two spectra.
At each,
\[
  |\ell_1-t|,\ |\ell_2-h_2|\le2w,\qquad s_1/s_2\le e^{-t+h_2+4w}.
\]
Require enough ordinary sites for the indicated singular values.
For each orientation test for a space
\[
          \mathbb C^E+V,\quad E\supset T,\quad |E|\le4\eta n,\quad
                \dim V\le n^{1/10}
\]
at distance at most \(e^{-t/2+\tau n/2}\) from its first unit direction extended by zero, on good points of relative area at least \(1-1/b\) of the whole disk.
Use rational complex spanning columns for \(V\), available if we prove this with slack for an arbitrary space by continuity of projections.
These are Borel tests by continuous polynomial suprema, Borel singular bases and area integration.

We claim that the probability of the required data with failure in either test is below \(n^{-5}\) eventually.
Otherwise pass to a subsequence and fix \(z_0\in D\) outside the bad set at each size by averaging, retaining probability at least \(n^{-5}/2\) with this point good.
At \(z_0\) call a site in \(O\) regular if
\[
                     |y_i|,\ |\widetilde y_i|\ge e^{-b^4}.
\]
Restrict to the site size estimates and all but \(o(n)\) sites regular, retaining probability at least \(n^{-6}\).
Indeed apply the one-vector bounds at each fixed small tolerance to both vectors using \(s_1\le e^{-t+2w}\), then decrease tolerances in sufficiently slow steps with failure at most \(n^{-10}\).
Write \(\mathcal F\) for this event.

<a id="cube"></a>
## Choosing the corner of smallest loss

For any event \(\mathcal A\subset\mathcal F\) of probability at least \(n^{-8}\), fix \(0<s<1\) and
\[
           0<\delta<\min(a,\tau)/100,\qquad
               u=s/2,\quad 0<\eta'<\min(\eta,u/1000).
\]
Use the [ordered implication](Yin_C_F0471_v1.md#statement) with \(u,\eta'\), powers \(1/50,1/50\) and allowed parameter loss \(1/200\).
Take its \(m_0,\lambda,\varepsilon\), then
\[
   m'\ge\max(m_0,1000),\quad B_0=10,\quad k>4\cdot2^{m'}(B_0+4),\quad
    r_*=1+2m'k,\qquad B_*=(B_0+4)2^{m'}
\]
with integral choices.
Impose the ordinary tests for residual support at most \(r_*\) and tolerance \(\kappa\) below \(\min(10^{-4},\varepsilon/20)\), and mark estimates for \(\lambda\) and any further fixed finite list of cut fractions.
This leaves mass at least \(n^{-9}\).

Suppose we can designate at least \(c b_n n\) ordered marks within \(V_0\) on this intersection, for fixed \(c>0\), each with a regular initial site.
As in [central selection](Yin_C_F0454_v1.md#selection) fix the candidates, then marks touching the initial interval \(D_0\), then \(T\), then all others outside \(V_0\)'s induced graph.
The reserved sets are chosen before the relevant exposure, so the interior starts with its product law and fixed \(H,K\).
Choose data leaving mass at least \(n^{-B_0}\) by averaging.
The [cube retaining designations](Yin_C_F0442_v1.md#statement) supplies a central \(j\) with fixed choices of its marked neighbors indexed by \(x\in\{0,1\}^{m'}\).
On an event of probability at least \(n^{-B_*}\) in the original exterior product law on \(V_*=V_0\setminus\{j\}\), every corner meets the intersection conditions, with all changed marks present at that corner designated there.
In particular \(j\) is regular at every corner.

For each exterior member choose a corner minimizing \(t\) over its cube, breaking ties by an ordering.
Restrict to one choice retaining probability at least \(2^{-m'} n^{-B_*}\), and switch the ends of the corresponding axes so the minimum occurs at \(0\).
Write \(t,h_2\) henceforth for the values at this base in each cube.
The other corners have their own \(t_x\ge t,\ h_{2,x}\), satisfying \(t_x\ge2h_{2,x}+an\).
All remain in the failure event.

<a id="scale"></a>
## One scale over the regular part of an exterior star

Write on \(O\) at each corner
\[
       S(x)=\begin{pmatrix} A_j & b(x)\\ c(x)&Y\end{pmatrix},\qquad
       b(x)=b_0+\sum_{p=1}^{m'}x_p b_p,\quad
       c(x)=c_0+\sum_{p=1}^{m'}x_p c_p .
\]
The central scalar and the row and column forms are common across all exterior members.
As in central selection the increments have disjoint supports \(J_p=J_p^0\sqcup J_p^1\subset V_*\) across axes.
These have at most \(2k\) sites per axis, with both parts nonempty.
On \(J_p^0\) the row and column increments are \(-d_{jl},-d_{lj}\), and on \(J_p^1\) the positive versions, for the mark weights \(d_{jl},d_{lj}\).
Use \(H'=Y^{-1},\ f=-H'c,\ g=-bH',\ s(x)=A_j-bH'c\), writing superscripts \(0,p\) on the responses for the constant and linear coefficients.
The symbol \(s(x)\) here denotes the Schur scalar.

At \(z_0\) for each corner the scaled adjugate has expansion
\[
 e^{-v_{1,x}}\det H\operatorname{adj}S(x)
   = c_x y(x)\widetilde y(x)^{\mathsf T}+O(e^{-t_x+h_{2,x}+4w}),\qquad
                               e^{-w}\le |c_x|\le1 .
\]
The leading norm and the ratio to the next follow from \(F_1\) and the singular gap, respectively.
Consequently the central entry has modulus at least \(e^{-2w}\) by regularity of \(j\).
Since the unscaled central minor is the same at every corner,
\[
         v_{1,x}-2w\le\log|\det H(z_0)\det Y(z_0)|\le v_{1,x}.
\]
In particular \(H'\) exists at \(z_0\), and the heights \(v_{1,x}\) have range at most \(2w\) on the cube.

In an exterior fiber agreeing off the star of \(i\in V_*\), restrict further to cubes regular at \(i\) at their bases.
At the base the analogous principal minor deleting \(i\) is common throughout this restricted fiber and its log modulus after multiplication by \(|\det H|\) lies between \(v_1-2w\) and \(v_1\).
So the base \(v_1\)'s there have range at most \(2w\).
We may take
\[
                     B=e^{-v_{1,*}}\det H,\qquad d=B\det Y
\]
with \(v_{1,*}\) any one of these base heights for the whole restricted fiber.

With this choice, or with the base's own \(v_1\) for an individual cube, all its corners satisfy on \(D^+\)
\[
  |d|,\ \|B\operatorname{adj} S(x)\|\le e^{4w},\qquad
                     |B\det S(x)|\le e^{-t+4w}.
\]
Also \(\|B\operatorname{adj}Y\|\le e^{h_2+4w}\) using the base \(F_2\) and bounding entries, and \(|d(z_0)|\ge e^{-4w}\).
All these scaled minors are polynomials of degree at most \(n\) by bordering with \(T\).
At \(z_0\) this gives \(\|H'\|\le e^{h_2+8w}\) and \(|s(x)|\le e^{-t+8w}\).
The central column and row expansion divided by the central entry give
\[
      f_i(x)=y_i(x)/y_j(x)+O(e^{-t/2-an/2+o(n)}),\quad
      g_i(x)=\widetilde y_i(x)/\widetilde y_j(x)+O(e^{-t/2-an/2+o(n)}).
                                                                         \tag{3}
\]
Indeed \(-t_x+h_{2,x}\le-t/2-an/2\), with the coordinate inversions at \(j\) costing \(e^{O(b^4)}\).
In particular the two responses have norms at most \(e^{o(n)}\), and at regular sites in that corner their moduli are at least \(e^{-o(n)}\).

<a id="matching"></a>
## Few usable sites without enumerating the heights

At the base call \(i\ne j\) usable when it is regular and passes (2) of the [ordered response tests](Yin_C_F0473_v1.md#statement) with \(H'\) for the lower inverse.
We claim that the selected exterior event has a member with fewer than \(sn\) usable sites.

If all members have at least \(sn\) usable sites, order them at each star by the base score \(t\).
In the regular part of each exterior fiber use the common scale just constructed, with
\[
                   D_1=n^{1/800}D,\qquad D^+=n^{1/800}D_1 .
\]
Apply the ordered response tests there with the point \(z_0\) and \(\gamma=1/800\).
The only changing entries within a fiber are the exterior row and column increments of the noise, constant in \(z\), zero at the diagonal and of polynomial norm.
Moreover \(dH'_{ii}\) is a scaled cofactor bounded by \(e^{h_2+4w}\) using the base, and \(h_2\le(t-an)/2\).
All remaining bounds follow from the scale estimates, including (3) at the base and regularity at \(i\).
The scaled polynomial \(dH'_{ii}\) is common across the fiber.
The labels therefore meet the ordered implication with \(e_n=o(1)\) uniformly, since all displayed bounds are uniform.
Give irregular members a separate label, permitting comparisons between them, and forbid comparisons across the two parts.

Use the ordered certificates on the exterior product law for both orientations with exponent \(B_*+2\), valid for the reversed weights as well.
The cut and size prerequisites pass to \(V_*\).
One member of the chosen exterior event has both certificates since \(2n^{-B_*-2}<2^{-m'}n^{-B_*}\) for large \(n\).
Choose \(\lfloor un\rfloor\) usable sources in \(V_*\), possible since \(|V_*|=n-o(n)\).
Each supplied alternative at such a source has at least the base score of this member and satisfies both response inequalities off at most twelve axes.
This selection uses the labels only as witnesses for the bound on nonpermitted comparisons.
In particular the exception sets for (3) of the response tests are fixed on \(D_1\).

For this member take \(B=e^{-v_1}\det H\) at its own base for all source tests.
Changing the scale from any restricted fiber costs at most \(e^{4w}\) in the two quadratic inequalities.
As in the [exterior cube calculation](Yin_C_F0454_v1.md#exterior) form
\[
               p_0=\binom d{d f^0},\qquad
               p_q=\binom 0{d f^q}\quad(1\le q\le m').
\]
These are polynomial columns of degree at most \(n\), bounded in norm by \(2e^{4w}\) on \(D^+\) by corner subtraction.
With \(S=S(0)\) we have
\[
         S p_0=(B\det S)e_j,\qquad
              (Sp_q)_{O\setminus\{j\}}=-d c_q.
\]

On the [inner annulus law](Yin_C_F0469_v1.md#statement) for \(D,D_1\), and in normalized area on \(D\), the requirement \(|d|\ge e^{-l}\), \(l=n/b^{25}\), costs \(O(w/l)\) mass by the submean part of that result.
It holds also at \(z_0\).
Remove the finite spectra from the measured sets.
For \(P_q=[p_0,p_q]\) every combination has residual supported on \(\{j\}\cup J_q\subset V_0\).
The ordinary force bound gives
\[
       \|\alpha p_0+\beta p_q\|
        \ge |d|\max\{|\alpha|,n^{-3}\|c_q\||\beta|\}
\]
by the central coordinate and the residual outside it.
Thus \(s_{\min}(P_q)\ge e^{-o(n)}\) there, using the polynomial lower bound on the nonzero increments.
The ordinary normalization gives row vectors \((P_q C_q)_i\) satisfying the graph hypotheses on \(V_*\) for every \(q\), with both change of basis bounds \(e^{o(n)}\).
Indeed the upper and lower norm exceptions cost at most \(2\kappa n\) at the specified tolerance, the directional exceptions at most \(\kappa n\) per direction, and the all-site bound is \(e^{2b^3}\).
The tests hold also at \(z_0\).

For a supplied move at a chosen source subtract the first response tests for the two alternatives from the actual member.
The two exterior row increments relative to the member differ precisely by the weighted move.
Divide by the distinguished weight as in the [wedge computation](Yin_C_F0445_v1.md#wedges).
Except for at most 24 indices \(q\), the resulting input wedge for \(P_q\) is at most \(e^{-t/2+2\delta n+o(n)}\) throughout \(D_1\).
The determinant of the basis change costs \(e^{o(n)}\) on the inner test set.

Use the [polynomial consequence](Yin_C_F0471_v1.md#columns) with threshold \(t/2-3\delta n\), in range by (1).
It gives the required form of space at distance at most \(e^{-t/2+3\delta n+o(n)}\) from \(p_0\) throughout \(D\), after extending the columns by zero on \(T\).
On good points of \(D\) with the lower \(d\) bound the unit normalization of \(p_0\) has distance at most \(e^{-t+h_2+o(n)}\) from the first line, since \(\|p_0\|\ge |d|\) and the residual can be divided by \(s_2\).
Its projection onto that line therefore differs in norm from one by at most the same error.
These points have relative area at least \(1-1/b\), and \(3\delta<\tau/2\) gives slack for the single-disk test.
Apply the second response tests with \(g^{\mathsf T},b_q^{\mathsf T}\) and reversed weights for the transpose, using the other certificate.
This proves both tests at this same member's base and contradicts failure, proving the claim of few usable sites.

<a id="pairs"></a>
## Applying the selection to designated pairs

Fix \(\delta\) as above independently of \(s\).
At \(z_0\) call an ordered pair \(j\ne i\) in \(O\) large if
\[
         e^{-v_1}|\det H\det S_{\widehat j\widehat i,\widehat j\widehat i}|
                                                             >e^{-\delta n/2} .
                                                                         \tag{4}
\]
Use each configuration's own \(v_1\) in this test.
The [two designations](Yin_C_F0454_v1.md#pairs) apply as follows.

* For any fixed \(0<\rho<1\), if the subevent of \(\mathcal F\) having at least \(\rho n^2\) large pairs has probability at least \(n^{-8}\) on a subsequence, use this as \(\mathcal A\) with \(s=\rho/10\).
  At least \(\rho n/3\) regular sites in \(V_0\) have at least \(\rho n/3\) regular large partners there.
  Designate every mark from these sites within \(V_0\), imposing cuts at \(\rho/20\) for the positive proportion.
  At the selected base each such large partner of the selected \(j\) satisfies \(|H'_{ii}|\ge e^{-\delta n/2-4w}\) by (4) divided by the central cofactor at the base.
  This contradicts the selection.
  Thus by decreasing \(\rho\) slowly we have a subevent \(\mathcal F'\) of probability at least \(n^{-6}-n^{-8}\) with \(o(n^2)\) large pairs uniformly.
  There is a set \(G_0\) in each member consisting of \(n-o(n)\) regular sites with at most \(o(n)\) large partners each, by the square root bound on the fraction.
* Set \(R_i=\widetilde y_i/y_i\) on regular sites, one elsewhere.
  For any fixed \(0<\beta<1\) suppose that on a subevent of \(\mathcal F'\) of probability at least \(n^{-8}\) there are at least \(\beta b_n n\) ordered marks \(j\to l\) with
\[
                        \left|1+\frac{R_l d_{lj}}{R_j d_{jl}}\right|>\beta . \tag{5}
\]
  Impose also the mark tests at \(\beta/40\), and designate just these marks with endpoints in \(V_0\cap G_0\), still at least \(\beta b_n n/2\) by the incident bound.
  Use the selection with \(s=10^{-5}\).

We check the contradiction for this last cube, since this is where control of its inverse at every corner could depend on the order of the heights.
Use the [three-corner cancellation argument](Yin_C_F0454_v1.md#change), working throughout at \(z_0\).
At the selected base any unit combination in the coefficients of \(f^0,\ldots,f^{m'}\) has modulus at least \(e^{-o(n)}\) on at least \(0.9n\) sites.
Adjoin a central one to \(f^0\) and zeros to the other columns, and use the force bound as above with all disjoint \(c_p\) to obtain at least inverse polynomial norm.
The ordinary one-vector bound gives the asserted count after removing \(j\).
Similarly any unit combination of \(H'e_l,\ l\in J_p\), for one fixed group has this property, by adjoining central zero and using the unit force on those positions off \(j\).

By nonusability, outside at most \(s n+o(n)\) sites the diagonal of \(H'\) is less than \(e^{-\delta n}\) in modulus and at most 12 axes have response separation at least \(e^{-t/2+\delta n}\) in test (2) of the ordered response result.
Choose three distinct axes \(p,q,q'\) each losing at most \(0.02n\) further sites to separation, possible since \(m'\ge1000\).
Using only these axes, restrict to sites \(i\) where all the preceding smallness tests hold and all eight corners are regular at \(i\).
There remain at least \(0.92n\) sites and
\[
        g_i(x)=P_i f_i(x)+O(e^{-t/2+\delta n+o(n)}),\qquad
                    P_i=g_i^0/f_i^0,\qquad |P_i|^{\pm1}\le e^{o(n)} .
\]
For \(l\in J_p^d\) fix axis \(p\) at \(d\), using \((q,q')=(0,0),(1,0),(0,1)\).
At each of the three corners \(l\) belongs to \(G_0\) by designation.
Drop the positions themselves and the \(o(n)\) large partners of every such \(l\) at the indicated corners.
For all remaining \(i\) the two-site identity in the cancellation argument gives
\[
 \begin{split}
   \det S(x)_{\widehat i\widehat l,\widehat i\widehat l}/\det Y
       ={}&s(x)(H'_{ii}H'_{ll}-H'_{il}H'_{li})\\
       &+H'_{ii} f_l g_l+H'_{ll} f_i g_i-H'_{il} f_l g_i-H'_{li} f_i g_l .
 \end{split}
\]
The left side has modulus at most \(e^{-\delta n/2+2w}\) by the failure of (4) using that corner's own \(v_{1,x}\) and the central lower bound.
The terms with \(s(x)\) cost \(e^{-t+2h_2+o(n)}\), and the substitution for \(g_i\) costs \(e^{-t/2+\delta n+h_2+o(n)}\), both at most \(e^{-an/3}\) by (1) at the base.
Here the first bound uses \(t_x\ge t\), and both use the inverse estimate at the base since \(Y\) is common.
Dividing by \(P_i f_i\) costs \(e^{o(n)}\), so
\[
             H'_{ll} f_i=H'_{il}f_l+(H'_{li}/P_i)g_l
                                     +O(e^{-\delta n/2+o(n)}).
\]
A unit combination of the three equations annihilating \(f_l,g_l\) retains a coefficient vector of norm bounded below for \(f_i\), since the sum of the three weights and the last two weights occur as coefficients.
By visibility on \(0.9n\) sites, \(|H'_{ll}|\le e^{-\delta n/2+o(n)}\).
Using the first corner for each \(l\), set \(R'_l=g_l/f_l\) there.
Thus \(H'_{li}/P_i=-H'_{il}/R'_l+O(e^{-\delta n/2+o(n)})\).

Substitute this into \(g_i^p-P_i f_i^p\) using the polynomially bounded increments, obtaining
\[
          \sum_{l\in J_p}H'_{il}\left((c_p)_l+(b_p)_l/R'_l\right)
                                   =O(e^{-\delta n/2+o(n)}).
\]
The estimate holds on at least \(0.9n\) sites, so visibility of the inverse columns bounds the coefficient norm by \(e^{-\delta n/2+o(n)}\).
For \(l\in J_p^0\), \(R'_l=R_l/R_j+O(e^{-t/2-an/2+o(n)})\) by (3) at the base.
Multiply by \(R'_l\), of modulus at most \(e^{o(n)}\), and divide by \(d_{jl}\).
Since \(|d_{lj}/d_{jl}|=1\) this contradicts the designation (5) at the base.

<a id="phase"></a>
## Phase exclusion and removal of varying axes

We can now select a configuration from \(\mathcal F'\) at each size of the violating subsequence as in the [phase selection](Yin_C_F0454_v1.md#phase).
Let \(\beta\) tend to zero in steps and impose increasing finite lists of rational cut fractions, including the estimates for phases.
At each step the discarded probability for (5) is below \(n^{-8}\) eventually, and all fixed mark tests, the cap chosen for the exclusion and the exclusion when its energy hypothesis holds cost \(o(n^{-8})\) together.
The [marked ratio conclusion](Yin_C_F0441_v1.md#ratios) gives minimizing energy tending to zero and
\[
            |\mu_n R_i-p_i^{(n)}|=o(1)
                       \quad\text{off }o(n)\text{ sites},
                   \qquad |\mu_n|\le e^{o(n)} .
\]
The modulus bound uses a median and regularity.

Trim \(y\) at the specified cap and remove irregular sites, ratio exceptions and \(T\), leaving \(I\) missing at most \(\delta_0 n\) sites.
Its norm \(c=\|y_I\|\) is at least half the trimmed norm, hence at least \(e^{-b^3}/2\), since removing another \(o(n)\) sites at the cap costs a vanishing fraction of squared norm.
Lift \(y,\widetilde y\) by the eliminated coordinates using \(H^{-1}\) and the transposed version, so the full residuals have norms at most \(e^{-t+2w}\).
Scale the lifts by \(1/c,\mu_n/c\) respectively.
On \(I\) they meet the required cap and their difference after the phase adjustment has norm \(o(1)\) by the uniform ratio bound there.
Both full residuals have norms \(o(1)\).
Since \(z_0\) is outside the prescribed bad set this contradicts the phase exclusion.

This proves the probability estimate along every deterministic sequence of allowed data with rank fraction tending to zero.
It is therefore uniform on some fixed small rank fraction for all sufficiently large sizes, by selecting a violating subsequence through fractions tending to zero otherwise.
There is no height list in the estimate.
Sum over the \(O_R(n^{1/100})\) deterministic disks and use the eventual rank, log and norm prerequisites to get the single-disk spaces almost surely in any coupling.
For each direction lift it on its passing subset, with distance unchanged since \(E\supset T\), and residual bounded by \(e^{-t+2w}\).
By [removal of varying exceptions](Yin_C_F0457_v1.md#statement), assertion 3 with \(\theta=10\eta\), use at most \(20\eta n\) common axes and in total \(O_R(n^{1/100+\log_4 3+1/10})=o(n)\) further dimensions per orientation.
The loss \(e^{O(b^2)}\) and \(|\ell_1-t|\le2w\) fit the slack from \(\tau/2\) to \(\tau\).
Sum and project to \(O\), then intersect the two passing subsets.
This proves (2).

## Current assessment

[Selected decision](#decision-corner-reviewed)

## Assessment history

### Decision corner-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:07 |
| status | open |
| reason | The minimum corner controls the errors on the cube. Principal minors permit a common normalization on each regular star, so the two annular comparisons and the phase contradiction apply at arbitrary height. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Half precision](#statement) | Single pair of small spaces, allowed area loss and both orientations at isolated disks. |
| argument | [Single disk](#proof) | Exclusion parameters, probability bound to prove and the common point. |
| support | [Cube minimum](#cube) | Order of choices, designation cube and mass after fixing its minimum. |
| support | [Fiber scale](#scale) | Comparing principal minors across corners and base heights across regular stars. |
| support | [Usable rows](#matching) | Two annulus laws, simultaneous graph application and tests in both orientations. |
| support | [Two designations](#pairs) | Few large pairs, elimination with three corners and actual marked ratios. |
| support | [Final contradiction](#phase) | Uniformity of the exclusion, summability and common axes. |
| dependency | [Unrestricted additive model, ordinary sites and grid](Yin_C_F0472_v1.md#statement) | Model, raw heights, tail splitting and disk approximations. |
| dependency | [Ordering on a cube](../ledger/Yin_L_F0080_v11.md#ordered) | Exploratory motivation. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated limit question. |
| dependency | [Ordinary estimates for this splitting](Yin_C_F0460_v1.md#sites) | Bounded choices of separate drift cutoffs and ordinary tests. |
| dependency | [Normalization and force tests](Yin_C_F0450_v1.md#statement) | Force, capped coordinates and normalization of pairs. |
| dependency | [Independent marks](Yin_C_F0441_v1.md#statement) | Candidate representation, eligibility and marked cuts. |
| dependency | [Phase exclusion](Yin_C_F0458_v2.md#statement) | Exclusion at small energy and allowed bad area. |
| dependency | [Choice from the rectangle estimate](Yin_C_F0458_v2.md#proof) | Independence of the deletion tolerance from the drift norm. |
| dependency | [Single-disk failure argument](Yin_C_F0454_v1.md#proof) | Earlier single-disk test and Borel conventions. |
| dependency | [Ordered implication](Yin_C_F0471_v1.md#statement) | Simultaneous comparison and exceptions in the product law. |
| dependency | [Central selection](Yin_C_F0454_v1.md#selection) | Exposure procedure and retained marks. |
| dependency | [Cube retaining designations](Yin_C_F0442_v1.md#statement) | Lower probability for all corners and the disjoint groups. |
| dependency | [Ordered response tests](Yin_C_F0473_v1.md#statement) | Outer matching, exceptional axes, response tests and order. |
| dependency | [Exterior cube calculation](Yin_C_F0454_v1.md#exterior) | Column formulas from the central cofactor. |
| dependency | [Inner annulus law](Yin_C_F0469_v1.md#statement) | Submean for the pivot. |
| dependency | [Wedge computation](Yin_C_F0445_v1.md#wedges) | Weighted wedge from the two alternatives. |
| dependency | [Polynomial consequence](Yin_C_F0471_v1.md#columns) | Inner annulus recovery on the whole disk. |
| dependency | [Two designations](Yin_C_F0454_v1.md#pairs) | Selection from large partners and then from the marked violations. |
| dependency | [Three-corner cancellation argument](Yin_C_F0454_v1.md#change) | Two-site determinant and cancellation for a group. |
| dependency | [Phase selection](Yin_C_F0454_v1.md#phase) | Cap, slow choices and scaled lifts. |
| dependency | [Marked ratio conclusion](Yin_C_F0441_v1.md#ratios) | Conversion to deterministic phase data. |
| dependency | [Removal of varying exceptions](Yin_C_F0457_v1.md#statement) | Elimination of variable axes with fixed constants and sublinear total dimension. |

### Decision corner-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:12 |
| status | proved |
| reason | The minimal base controls all corners and common principal deletions control the scale over each regular fiber. The independent inspection confirms both directions and the phase exclusion with no height ceiling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Half precision](#statement) | Single pair of small spaces, allowed area loss and both orientations at isolated disks. |
| argument | [Single disk](#proof) | Exclusion parameters, probability bound to prove and the common point. |
| support | [Cube minimum](#cube) | Order of choices, designation cube and mass after fixing its minimum. |
| support | [Fiber scale](#scale) | Comparing principal minors across corners and base heights across regular stars. |
| support | [Usable rows](#matching) | Two annulus laws, simultaneous graph application and tests in both orientations. |
| support | [Two designations](#pairs) | Few large pairs, elimination with three corners and actual marked ratios. |
| support | [Final contradiction](#phase) | Uniformity of the exclusion, summability and common axes. |
| dependency | [Unrestricted additive model, ordinary sites and grid](Yin_C_F0472_v1.md#statement) | Model, raw heights, tail splitting and disk approximations. |
| dependency | [Ordering on a cube](../ledger/Yin_L_F0080_v11.md#ordered) | Exploratory motivation. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated limit question. |
| dependency | [Ordinary estimates for this splitting](Yin_C_F0460_v1.md#sites) | Bounded choices of separate drift cutoffs and ordinary tests. |
| dependency | [Normalization and force tests](Yin_C_F0450_v1.md#statement) | Force, capped coordinates and normalization of pairs. |
| dependency | [Independent marks](Yin_C_F0441_v1.md#statement) | Candidate representation, eligibility and marked cuts. |
| dependency | [Phase exclusion](Yin_C_F0458_v2.md#statement) | Exclusion at small energy and allowed bad area. |
| dependency | [Choice from the rectangle estimate](Yin_C_F0458_v2.md#proof) | Independence of the deletion tolerance from the drift norm. |
| dependency | [Single-disk failure argument](Yin_C_F0454_v1.md#proof) | Earlier single-disk test and Borel conventions. |
| dependency | [Ordered implication](Yin_C_F0471_v1.md#statement) | Simultaneous comparison and exceptions in the product law. |
| dependency | [Central selection](Yin_C_F0454_v1.md#selection) | Exposure procedure and retained marks. |
| dependency | [Cube retaining designations](Yin_C_F0442_v1.md#statement) | Lower probability for all corners and the disjoint groups. |
| dependency | [Ordered response tests](Yin_C_F0473_v1.md#statement) | Outer matching, exceptional axes, response tests and order. |
| dependency | [Exterior cube calculation](Yin_C_F0454_v1.md#exterior) | Column formulas from the central cofactor. |
| dependency | [Inner annulus law](Yin_C_F0469_v1.md#statement) | Submean for the pivot. |
| dependency | [Wedge computation](Yin_C_F0445_v1.md#wedges) | Weighted wedge from the two alternatives. |
| dependency | [Polynomial consequence](Yin_C_F0471_v1.md#columns) | Inner annulus recovery on the whole disk. |
| dependency | [Two designations](Yin_C_F0454_v1.md#pairs) | Selection from large partners and then from the marked violations. |
| dependency | [Three-corner cancellation argument](Yin_C_F0454_v1.md#change) | Two-site determinant and cancellation for a group. |
| dependency | [Phase selection](Yin_C_F0454_v1.md#phase) | Cap, slow choices and scaled lifts. |
| dependency | [Marked ratio conclusion](Yin_C_F0441_v1.md#ratios) | Conversion to deterministic phase data. |
| dependency | [Removal of varying exceptions](Yin_C_F0457_v1.md#statement) | Elimination of variable axes with fixed constants and sublinear total dimension. |
| review | [Independent review](../audits/reviews/Yin_R_F0478_v1.md#finding) | All stages from the deterministic disk through the ordered cube, two annular tests, marked cancellation and common spaces. |
