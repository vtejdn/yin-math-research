---
author: Yin
---

# Active products and grouped drives for two components with a common rotation

<a id="statement"></a>
## Recovering the active columns and prescribing the middle map

Take the [singular evaluation convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with the [component arrays and notation (1)–(2)](Yin_C_F0752_v1.md#statement).
Keep the [conditional setting, actual solutions and probes](Yin_C_F0750_v1.md#inputs) of the proof with one component and the [positions at two scales](Yin_C_F0749_v1.md#statement).
Thus each physical equation is on all sites, including the eventual omissions, with the independent translations on full columns, and the initial exceptional equations may be untested.
Its ordered noises are now \(N_\lambda^\sigma\) on the real symmetric arrays \(X_\lambda\), where \(\lambda=(j,p)\) with \(p=0,1\) present in letter \(j\).
In particular
\[
  N_\lambda^\sigma=\gamma_j^\sigma
                 (\delta_\lambda N_j+\sigma\kappa_\lambda N_j R),
      \qquad \delta_{j0}=1,\quad \kappa_{j0}=\omega_j .                \tag{1}
\]
Reserve \(R\) for the orientation sign on channels.
Use the doubled coordinates and [selectors ending in a repeated color](Yin_C_F0746_v1.md#selector).
For the new component alphabet use the input algebra \(\mathscr R\) of all ordered letters, with the normalized reference words obtained just from the primary components \((j,0)\).
Keep \(F=F(c),e=e_c\) in these same coordinates.

The following hold at a prescribed regular level, simultaneously in probability with the restrictions and menus in the respective estimates.

* The active recovery (5) and its single probe tuple version in the one-component proof hold with the new \(\mathscr R\) and the original variation markers.
  This includes \(e_s e A'\) with the same shift \(s\) for the finite list, where \(A'\) is from the active input corner with all the component noises and variation directions.
* Use \(b\) axes of identity drives with \(t=1\) or \(2\) real scalar drives per axis.
  Both drive and axis counts are fixed.
  Each of the \(t\) drives on an axis is used for a full matrix of solutions with that scalar times the identity as the sparse force.
  If \(d'\) is the doubled physical order, write \(x_i\) for the stacked column of these \(bt\) matrices of order \(d'\), with \([H]_{k,w}\) denoting insertion of \(H\) alone in axis \(k\) and drive \(w\).
  Under the support assumptions below, for every row \(\mu\) and observation set \(J\subset O\) missing at most \(\xi n\) ordinary sites, with fixed sufficiently small \(\xi>0\),
  \[
       \max_{k,w,u,v}|\mu[e F_{uv}]_{k,w}|
            \le e^{C(\log n)^{5/2}} \|(\mu x_l)_{l\in J}\|_2 .         \tag{2}
  \]
  The ordinary set \(O\) is the same in these two assertions and has sublinear complement on a sufficiently slow schedule.
* Use the [prescribed response (2)](Yin_C_F0747_v1.md#statement), including the reverse average, with \(q_0=t(d')^2\), \(b\ge q_0+s_0+m_0+s_1\) and **one** axis parameter on all \(t\) matrices of an axis.
  Take as targets the [corrected middle maps (6)](Yin_C_F0746_v1.md#middle) at the permitted sites, each in one of the \(t\) positions with zeros in the others.
  Then the conclusion of that prescription holds, with the original bound \(e^{129(\log n)^3}\) for bounded sums.
  This uses the same full nullity schedule, old records and support requirements, with the additional rows now on \(t\)-tuples of matrices.
  Use full vectors in each unordered pair record.

Use the [projection conditions on the primary pools](Yin_C_F0750_v1.md#identity) with the fixed bound on total support size increased as necessary.
Let \(a_k(i)\in\mathbb R^t\) be the vector of drive weights of axis \(k\) at \(i\).
Supports of distinct axes are disjoint and of bounded size, in the designated ordinary pools.
Use polynomial upper bounds on all weights.
For each axis assume the following two matrices of rows on its support have least stretch at least \(n^{-C}\) with a fixed \(C\).
\[
 \begin{array}{ll}
    a_k(i)^{\mathsf T}&\text{on the central pool},\\[2pt]
    a_k(i)^{\mathsf T}\otimes m_i^{\mathsf T}
                    &\text{on the union of the other primary pools}.
 \end{array}                                                          \tag{3}
\]
Here \(m_i\) is the preliminary column of \(r+1\) mask coordinates.
The hypothesis concerns the drives on the actual member of the experiment.
No bound on an inverse of a smaller physical weight is used.

<a id="argument"></a>
<a id="readings"></a>
## Readings on the intervals

Use the [initial estimate with the whole component alphabet](Yin_C_F0752_v1.md#both).
In the [column list (7)–(9)](Yin_C_F0750_v1.md#coordinates) use the ordered generators and the list
\[
           \mathscr U=\mathscr R e\mathscr R+
                                    \mathscr R\Lambda\mathscr R e\mathscr R
\]
with the same reference markers \(\Lambda_h=F(N(\tau_h)R\otimes I)\).
Write \(K_\lambda^\sigma=F(N_\lambda^\sigma\otimes I)\).
Use
\[
 \begin{split}
   X_\lambda^\sigma(l)&=(\phi_l(L[K_\lambda^\sigma]_{uv})/\gamma_j^\sigma),\\
   Z_{\lambda,h}^\sigma(l)
        &=(\phi_l(L[\Lambda_h K_\lambda^\sigma]_{uv})/\gamma_j^\sigma),\\
   Y_\lambda(l)&=\tfrac12(X_\lambda^+(l)-X_\lambda^-(l)),\\
   q_\lambda^\sigma(i,l)&=\alpha_i X_\lambda^\sigma(l)
                             -\sum_h\beta_{ih} Z_{\lambda,h}^\sigma(l).
 \end{split}                                                          \tag{4}
\]
As before these are vectors indexed by \(L\in\mathscr U\) on the finite lists and by block indices \(u,v\).
The \(X_\lambda^\sigma(l)\) in (4) are column readings and \(X_{\lambda,il}\) are scalar entries.
The notation \(Y_\lambda\) uses the inserted block of \(F(\kappa_\lambda N_jR\otimes I)\).
We will need the unscaled equations with a preceding phase difference only for **primary** differences \(Y_{j0}\), with either order of every component allowed in the intervening factors and as a terminal noise.
For an order \(s_0\) the directional substitution can use the \(N_{j0}^{s_0}\) alone.
In fact the [one-direction substitutions](Yin_C_F0726_v1.md#application) for phases \(\chi_j\) are obtained by dividing the auxiliary noise matrices by \(a_j\), which is bounded away from zero in modulus.
Use \(F^{s_0}\) for the corresponding inverse.

The [probe force estimate](Yin_C_F0750_v1.md#probes) has the identical proof.
Formula (12) there uses the same reference substitution and the same diagonal data, with \(N_j\) now recovered from primary components.
Every occurrence of an extra sign in a drift after a phase prefix cancels the preceding orientation sign.
The polynomial norm bound uses second moments of the individual components.
Use both triangles of every component for the columns from the small exceptional set.
The fixed-dimensional Gaussian tests are on independent probe groups and the actual masks, so dependence of the entry components does not change the trace or the net estimate.
Keep the same direct profiles on each strip and the unscaled tests on the central reserve as in [the initial readings](Yin_C_F0750_v1.md#known).
Call a term known at column \(l\) when bounded by a fixed constant times the maximum of the required readings there, augmenting that maximum below.
For \(l\) in the central interval \(G\), use the [two-sign cancellation with the joint maximum](Yin_C_F0752_v1.md#both).
The difference of the two \(Z\)'s is at most \(C\max_h\|\tau_h\|\) times the unmarked maximum over all labels and orders, by taking the final noise from the primary half-sum.
Thus the step Gram lower bound and absorption give all of (4) there.
For a block \(B\) outside \(G\), let \(s_0\) be the order of its columns towards \(G\), and \(o=-s_0\).
At the reference site of the central reserve the variation masks vanish and the weight and \(\alpha\) are bounded below.
It follows that each \(X_\lambda^{s_0}\) on \(B\) is known, as are the unscaled images in this same order.

<a id="regression"></a>
## One unknown difference per physical letter

We reduce both components to the primary difference before using their local equations.
Use [the insertion map \(T(v)\)](Yin_C_F0750_v1.md#regression), which inserts \(F(N(v)\otimes I)\) before the final amplified block and contracts its auxiliary index.
Write \(T_i=T(t_i-c)\), with \(\sup_i\|T_i\|\to0\).
For a column in \(B\) and fixed \(j\) suppress the column index.
Put \(X=X_{j0}^{s_0}\), \(Y=Y_{j0}\), and \(X_\lambda=X_\lambda^{s_0}\).
By (1) the unweighted final ordinary reference noise has reading \(X-s_0Y\).
Hence
\[
 \begin{split}
   Y_\lambda&=s_0(X_\lambda-\delta_\lambda X)+\delta_\lambda Y,\\
   X_\lambda^o&=-X_\lambda+2\delta_\lambda X+2o\delta_\lambda Y,\\
   Z_{\lambda,h}^o-Z_{\lambda,h}^{s_0}
           &=2o\kappa_\lambda T(\tau_h)(X-s_0Y).
 \end{split}                                                          \tag{5}
\]
The last line uses the two commuting signs before taking the contracted block.
In particular no claim of comparability between the two numerical phase weights occurs in (5).

With \(Z_{\lambda,h}=Z_{\lambda,h}^{s_0}\) this gives
\[
 \begin{split}
 q_\lambda^\sigma(i,l)
     &=A_{i\lambda}^\sigma-\sum_h\beta_{ih} Z_{\lambda,h}
                                    + C_{i\lambda}^\sigma Y,\\
 A_{i\lambda}^{s_0}&=\alpha_i X_\lambda,\qquad
 A_{i\lambda}^o=\alpha_i(-X_\lambda+2\delta_\lambda X
                                      -2o\kappa_\lambda T_i X),\\
 C_{i\lambda}^{s_0}&=0,\qquad
 C_{i\lambda}^o=2o\alpha_i(\delta_\lambda I+s_0\kappa_\lambda T_i).
 \end{split}                                                          \tag{6}
\]
Both \(A\)'s use only known terms.
Use the same weighted left inverse on the \(\beta\) columns of the reserves outside \(B\) as in (15) of the insertion calculation.
In this regression take a separate column of maps \(J_{B\lambda}\) for each component using its \(C_{i\lambda}^{\sigma_i^B}\), with \(\sigma_i^B\) the sign towards the column in \(B\).
All these maps are bounded by the fixed mask moment and row bounds.
We obtain
\[
  Z_\lambda=Z_\lambda^0+J_{B\lambda}Y,\qquad
  D_{i\lambda}^\sigma=C_{i\lambda}^\sigma-\beta_i^{\mathsf T}J_{B\lambda},
\]
with \(Z_\lambda^0\) known, and \(D_{i\lambda}^\sigma\) the coefficient of \(Y\) in the remaining internal term.
The difference for the primary component gives
\[
       D_{i,j0}^o-D_{i,j0}^{s_0}
                =2o\alpha_i(I+s_0\omega_j T_i),\qquad
         \alpha_i\|z\|\le C\max_\sigma\|D_{i,j0}^\sigma z\| .          \tag{7}
\]
This holds on the whole fixed list space.
No lower bound is needed for either \(D\) on the other component.

For the masked drift use (12) in the probe force calculation.
Its reference noises can all be taken from the normalized primary half-sums.
The terms involving only \(\alpha_i\) times ordinary extensions of \(L\) can be read by stripping the last ordered factor.
This uses (5) to express any opposite order in terms of known values and the primary \(Y\) of its own letter, with bounded coefficients.
It includes the two factors from \(B_i^2\) by canceling the signs there.
The term with \(N(d_i)\) uses the primary half-sums as well.
Hence the unknown same-site part is \(\sum_j H_{ij}Y_{j0}(i)\), with
\[
                       \|H_{ij}z\|
                   \le C\max_\sigma\|D_{i,j0}^\sigma z\|.             \tag{8}
\]
Indeed the \(q\) terms use the primary \(D\)'s directly, and (7) handles all the terms with just the factor \(\alpha_i\).
All row profiles still lie in the same [local deterministic spaces](Yin_C_F0749_v1.md#geometry), with at most degree two in the shifts multiplying the masks.

<a id="elimination"></a>
## Elimination with a primary phase prefix

Perform [the unscaled recurrence (20)–(23)](Yin_C_F0750_v1.md#difference) for \(Y_{j0}\) on a strip \(A\subset B\), or on the whole block for the identity calculation.
Use \(S'=L[\Omega_{j0}]_{uv} W_w\) with \(\Omega_{j0}=F(P_{j0}\otimes I)\), \(F_*=[F^{s_0}]_{aa}\), and \(W_w\) a word in **all** \(F_*N_\lambda^o\) with distinct component labels.
Allow arbitrary orders on the intervening factors for the known images.
The inverse identity at \(F_*\) uses just the primary \(N_{k0}^{s_0}\).
For the additional drift at a site \(l\), the two formulas needed in that recurrence are
\[
 \begin{split}
 \phi_l(S'F_*N_kR)
      &=\frac{\omega_j}{\gamma_k^{s_0}}
           \phi_l(L[K_j]_{uv} W_w F_*N_{k0}^{s_0})
                         -s_0\omega_k\phi_l(S'F_*N_k),\\
 N_k&=\tfrac12\left(N_{k0}^o/\gamma_k^o+
                          N_{k0}^{s_0}/\gamma_k^{s_0}\right),
                  \qquad K_j=F(N_j\otimes I).
 \end{split}                                                          \tag{9}
\]
To see the first identity write \(S'=\omega_j L[K_j]_{uv}W_w R\) and expand the normalized \(s_0\) term.
This cancels the last sign without ever dividing by \(\omega_j\).
The first term uses a known final order.
Any same-site unresolved term from these two diagonal additions therefore appends a primary label \((k,0)\), with multiplier
\[
           \frac{s_0\omega_k(t_l-c)_k-d_{lk}}{2\gamma_k^o}.
\]
It tends uniformly to zero.
The multiplier at a secondary component is zero.
An internal edge can append any component label in order \(o\).
When that label is repeated in \(w\), use the two-occurrence relation with the component weight retained as in [the first component-alphabet test](Yin_C_F0752_v1.md#records).
This switches the last order to \(s_0\) while leaving the primary phase prefix untouched.
All such terms are known from the unscaled tests in that direction.
Thus the depth is bounded by the number of present component labels, and the same recurrence applies with those labels on the words and edges.

For the weighted exterior calculation denote the strip weights by \(w_i^*\), to distinguish them from the phase coefficient \(\omega_j\).
Let \(Q_{j,w,\nu}^\epsilon(l)\) be the vector of final readings with prefix \(L[\Omega_{j0}]_{uv} W_w\) and final \(F_*N_\nu^\epsilon\) for any exterior label \(\nu\).
For a column \(l\) outside the strip take \(\epsilon\) to be its order towards the strip.
In the [additional readings (24)](Yin_C_F0750_v1.md#additional) use, for each \(\lambda=(j,p)\), both \(\sigma\) and every \(w,\nu\), the maximum over strip sites of
\[
                      \|w_i^* D_{i\lambda}^\sigma
                                         Q_{j,w,\nu}^\epsilon(l)\|.
\]
As well as these readings keep the direct weighted \(q_\nu^\epsilon\) and the central unscaled readings.
The additional entries are bounded on the initially controlled sites by the same finite list expansions.
Indeed in the internal edge of (19) of that calculation, the remaining unknown after (6) is now the primary \(Y_{j0}\), with multiplier \(\gamma_j^\sigma D_{i\lambda}^\sigma\) on \(X_{\lambda,A,A}^\sigma\).
For a fixed exterior column and label the coefficient \(d_{\lambda\sigma w}\) of its leading operator (26) is therefore
\[
           (-1)^{|w|+1} w_i^* \gamma_j^\sigma
                              D_{i\lambda}^\sigma Q_{j,w,\nu}^\epsilon(l).
\]
Put the term from \(H_{ij}\) entirely in \(h_{j0,w}\), setting \(h_{j1,w}=0\).
Estimate (8) gives the required separate bound for each \(h\) by the two \(d\)'s with the same label and word.
This also bounds all extra copies from the vanishing diagonal multipliers in the recurrence.
The direct coefficient uses the full exterior \(\gamma_k^\epsilon q_\nu^\epsilon\) with the strip weight, where \(\nu=(k,p')\).
The highest paths with different first component labels are distinguished by [the vector path estimate](Yin_C_F0752_v1.md#triangles).

Thus [the old spaces and iteration](Yin_C_F0750_v1.md#old) apply.
Use the word bound with the new number of letters and include both triangles of each component in the finite scalar lists.
Uncontrolled inputs of the known terms inside a strip cost only the arbitrary coordinates on the current exceptional sites and their images by bounded-length products.
In particular the unweighted readings on these sites need not be estimated.
On an exterior column retain the actual full solution, so (8) and the bounds on all extra copies apply even on the eventual omissions.
Use the [sublinear selection at fixed recovery fraction](Yin_C_F0750_v1.md#small) with exactly the same order of the constants.
This bounds all the required readings on the common ordinary set with cost \(e^{C(\log n)^{5/2}}\).
For [active recovery](Yin_C_F0750_v1.md#active) the selector word can use primary components alone, so the terminal switch uses a repeated primary label.
Every bounded enlarged corner action again has a word expansion ending in a selector with at most one remaining variation marker before it.
The needed \(e_s\) is obtained from the first transfer with the same repeated primary words.
The one-tuple argument uses only the unchanged linear probe and mask tests.
This proves the first assertion.

<a id="drives"></a>
## Recovering several scalar drives and prescribing one of them

For the unscaled equations with the primary phase prefixes use [the central sparse estimate (30)–(31)](Yin_C_F0750_v1.md#identity).
All noise images at the central drive sites are controlled as before by the unscaled images in the direction towards the central interval or the joint estimates for columns in that interval.
After the sparse projection the forces are a sum over \(w\) of the \(t\) drives at each axis times their scalar test coefficients.
By the first stretch in (3) and disjointness between axes this bounds each such coefficient with a polynomial loss.
Thus the unscaled forces in the recurrence are controlled throughout all the primary pools.

Use the whole-block argument of that sparse estimate for every noncentral pool.
The same regression (6) works for the entire block.
For each outside column the final sign in its two strips and gap is identical.
The local profile estimate on the gap therefore bounds the unweighted direct terms and every \(D_{i\lambda}^\sigma Q_{j,w,\nu}^\epsilon\) there, and also the \(H\) terms by (8).
Only the initial vertex of each exterior operator uses these profiles.
The extra multipliers act on intermediate rows as vanishing scalar diagonals.
This proves the same bound on the gap modulo the enlarged space in the whole-block calculation.
The latter uses only products of bounded length of prescribed multipliers, scalar triangles inside the block, ranges on the omitted sites and independent spaces.
Thus it is available for the two-scale projection tests with the same information restrictions.
Apply the sparse projection on each pool first.
The remaining values on the support of one axis are the masked affine tests with rows \(a_k(i)^{\mathsf T}\otimes m_i^{\mathsf T}\), absorbing the minus sign in the variation columns.
The second stretch in (3) recovers the constant coefficients **separately** for all \(t\) drives, proving (2).
It does not require the two drive entries to be separately nonzero at every site.

For the prescription, use the [first-inverse insertion and cancellation](Yin_C_F0746_v1.md#middle) on the list \(V=[F(N_\nu^\epsilon\otimes I)]_{ab}LeF_{uv}\) with \(L\in\mathscr R\).
The calculation there uses the actual terminal selector \(e\) and a positive expansion by primary letters.
It applies to the present \(\mathscr R\) because the noise images and the ordinary terms obtained by removing two signs are in this alphabet with bounded expressions.
The affine target is still given by the preliminary correction at \(t_i\).
The drift calculation there gives the coefficient images using all \(N_\lambda^\sigma V,\ N_\lambda^\sigma\partial_h V\), with the insertion at a further scale.
Here the preliminary directions are bounded combinations of the further ones.
For every \(\lambda=(j,p)\), the cancellation (8) there also gives
\[
        |f(\kappa_\lambda N_j R \,\partial_h V)|
                \le C\|\tau_h\|\max_{k,V'}|f(N_k V')|                 \tag{10}
\]
for a scalar row on a matrix, since \(|\kappa_\lambda|\le1\).

Take the [dispersed row test](Yin_C_F0747_v1.md#fresh) with all such images on each of the \(bt\) individual copies in its \(\mathcal U_0\).
Suppose the count fails with positive maximum \(H\) on this list.
Use (2) here after the repeated first prefix for the observations of each tested \(f\mathbb N_\lambda^\sigma x_l\) in the appropriate cell.
The [change of the first inverse](Yin_C_F0746_v1.md#prefix) leaves the same \(e F_{uv}\) at the end.
The other factors in that change can use both components, since a phase sign from either cancels with the internal variation marker and the last two selectors can use primary letters.
Consequently (5) in the dispersed row proof holds for every label on each copy.
Use the direction coordinates of its \(M_1\) and any one of the tested copies in the scalar row \(f\).
After division by \(\gamma_j^\sigma\) and multiplication by the site mask at the selected \(s=t_l\), this gives
\[
  \left|\alpha_l\delta_\lambda x+\sigma\alpha_l y_\lambda
                                      -\delta_\lambda \beta_l\cdot z\right|
                                    \le o(H),
 \quad
 \begin{cases}
     x=f(N_j V),\\
     y_\lambda=f(\kappa_\lambda N_j R V),\\
     z_h=f(N_j\partial_h V).
 \end{cases}
\]
Indeed (10) bounds the remaining signed term by \(o(H)\) since the primary half-sums give all the ordinary \(N_k\)'s.
Use the single-site sign Gram estimate of that proof, taking one selected site per relevant cell.
It bounds \(\delta_\lambda x,y_\lambda,\delta_\lambda z\) by \(o(H)\).
These are the combinations needed, even for \(\delta_\lambda=0\).
Together with (10) this contradicts the definition of \(H\).

Use the [separate spans on a common column set](Yin_C_F0747_v1.md#rectangle).
The correction to one target is in one of the \(t\) matrices, while each separating functional is on the full \(q_0\) coordinates.
Thus the [joint-axis count](Yin_C_F0713_v1.md#drives) gives \(b\) scalar eliminations at a corrected site at cost \(q_0-1+s_0+m_0+s_1\) additional parameters.
All its coefficient images are in every required span by the count just proved, so the complementary equations remain exact.
Take the full repeated operator on all \(bq_0\) inputs per site, with its bounded number of repetitions and sublinear nullity.
The [interpolation bound with several row groups](Yin_C_F0747_v1.md#count) now applies with the full-vector sampling and independent row copies of [the component test](Yin_C_F0752_v1.md#records).
In particular all \(t\) blocks for a site in the cross set are parameters even in that site's own interval, where their coefficients are old.
The marked records on the selected sites and leaves in the [reverse sampling](Yin_C_F0747_v1.md#reverse) are entire old pairs outside that cross set.
The mark probability and the reciprocal assignment bound are unchanged.
This proves the last assertion.

## Current assessment

[Selected decision](#decision-primary-difference-reviewed)

## Assessment history

### Decision primary-difference-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:00 |
| status | open |
| reason | The proposed estimate eliminates one primary difference per physical letter and uses the joint drive and mask rows to recover separate responses. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Active and grouped recovery](#statement) | Actual probes, several drives per axis under (3), and affine prescriptions on one drive at a time. |
| argument | [Readings](#argument) | Whole-vector preliminary estimates and unscaled images in the central interval. |
| argument | [Primary difference](#regression) | The same hidden quantity for both components and the separate drift bound. |
| argument | [Exterior estimate](#elimination) | Component labels in the recurrence, coefficient control for every word and the common omission. |
| argument | [Drives](#drives) | Least stretch, the signed affine tests, correction and interpolation. |
| support | [singular evaluation convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The fixed realization question. |
| dependency | [component arrays and notation (1)–(2)](Yin_C_F0752_v1.md#statement) | The vector laws and rotation convention. |
| dependency | [conditional setting, actual solutions and probes](Yin_C_F0750_v1.md#inputs) | Full solutions and observations with independent forces on the conditional arrays. |
| dependency | [positions at two scales](Yin_C_F0749_v1.md#statement) | Position of the reserves and drive pools. |
| dependency | [selectors ending in a repeated color](Yin_C_F0746_v1.md#selector) | The ordinary reference representation at a moving shift. |
| dependency | [prescribed response (2)](Yin_C_F0747_v1.md#statement) | Hypothesis, old record conditions and precise prescription. |
| dependency | [first-inverse insertion and cancellation](Yin_C_F0746_v1.md#middle) | Middle corrections, their images and cancellation of the two signs. |
| dependency | [the central sparse estimate (30)–(31)](Yin_C_F0750_v1.md#identity) | Projecting the central and noncentral supported forces and recovering the scalar coefficients. |
| dependency | [two-sign cancellation with the joint maximum](Yin_C_F0752_v1.md#both) | Initial control off a small fraction and comparison across component labels. |
| dependency | [column list (7)–(9)](Yin_C_F0750_v1.md#coordinates) | Unscaled phase prefixes and required products. |
| dependency | [one-direction substitutions](Yin_C_F0726_v1.md#application) | Inversion using just one component order. |
| dependency | [probe force estimate](Yin_C_F0750_v1.md#probes) | The same probe tuple on ordinary sites. |
| dependency | [the initial readings](Yin_C_F0750_v1.md#known) | Which profiles are read at the central reserve and in the other blocks. |
| dependency | [the insertion map \(T(v)\)](Yin_C_F0750_v1.md#regression) | Contraction indices and global regression. |
| dependency | [local deterministic spaces](Yin_C_F0749_v1.md#geometry) | Profile norm bounds and unweighted gap readings. |
| dependency | [the unscaled recurrence (20)–(23)](Yin_C_F0750_v1.md#difference) | Eliminating a primary difference by a bounded recurrence. |
| dependency | [the component test](Yin_C_F0752_v1.md#records) | Switching labels without dividing by the small weight and retaining whole pair records. |
| dependency | [additional readings (24)](Yin_C_F0750_v1.md#additional) | The initial multiplier on a path of the exterior operator. |
| dependency | [the vector path estimate](Yin_C_F0752_v1.md#triangles) | Weighted triangles with possible first reversal. |
| dependency | [the old spaces and iteration](Yin_C_F0750_v1.md#old) | Nested additive spaces for internal inputs. |
| dependency | [sublinear selection at fixed recovery fraction](Yin_C_F0750_v1.md#small) | Choice of a sublinear omission while keeping the initial tolerance fixed. |
| dependency | [active recovery](Yin_C_F0750_v1.md#active) | Recovery at the observed shift for a common tuple. |
| dependency | [dispersed row test](Yin_C_F0747_v1.md#fresh) | Robust sign separation from the mask coordinates in different cells. |
| dependency | [change of the first inverse](Yin_C_F0746_v1.md#prefix) | The shifted prefix with a selector retained on the right. |
| dependency | [separate spans on a common column set](Yin_C_F0747_v1.md#rectangle) | Selection of cross columns and exact complementary equations. |
| dependency | [joint-axis count](Yin_C_F0713_v1.md#drives) | Keeping the same axis parameter for two matrices. |
| dependency | [interpolation bound with several row groups](Yin_C_F0747_v1.md#count) | The counts for distinct fresh row dimensions. |
| dependency | [reverse sampling](Yin_C_F0747_v1.md#reverse) | Sampling assignments before choosing the common cross set. |

### Decision primary-difference-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:07 |
| status | proved |
| reason | The independent review verifies the reduction to one primary difference, the separate coefficient bounds in the recursion and the projection and count for several drives. The application still needs the two stated least stretches on the actual supports. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Active and grouped recovery](#statement) | Actual probes, several drives per axis under (3), and affine prescriptions on one drive at a time. |
| argument | [Readings](#argument) | Whole-vector preliminary estimates and unscaled images in the central interval. |
| argument | [Primary difference](#regression) | The same hidden quantity for both components and the separate drift bound. |
| argument | [Exterior estimate](#elimination) | Component labels in the recurrence, coefficient control for every word and the common omission. |
| argument | [Drives](#drives) | Least stretch, the signed affine tests, correction and interpolation. |
| support | [singular evaluation convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The fixed realization question. |
| dependency | [component arrays and notation (1)–(2)](Yin_C_F0752_v1.md#statement) | The vector laws and rotation convention. |
| dependency | [conditional setting, actual solutions and probes](Yin_C_F0750_v1.md#inputs) | Full solutions and observations with independent forces on the conditional arrays. |
| dependency | [positions at two scales](Yin_C_F0749_v1.md#statement) | Position of the reserves and drive pools. |
| dependency | [selectors ending in a repeated color](Yin_C_F0746_v1.md#selector) | The ordinary reference representation at a moving shift. |
| dependency | [prescribed response (2)](Yin_C_F0747_v1.md#statement) | Hypothesis, old record conditions and precise prescription. |
| dependency | [first-inverse insertion and cancellation](Yin_C_F0746_v1.md#middle) | Middle corrections, their images and cancellation of the two signs. |
| dependency | [the central sparse estimate (30)–(31)](Yin_C_F0750_v1.md#identity) | Projecting the central and noncentral supported forces and recovering the scalar coefficients. |
| dependency | [two-sign cancellation with the joint maximum](Yin_C_F0752_v1.md#both) | Initial control off a small fraction and comparison across component labels. |
| dependency | [column list (7)–(9)](Yin_C_F0750_v1.md#coordinates) | Unscaled phase prefixes and required products. |
| dependency | [one-direction substitutions](Yin_C_F0726_v1.md#application) | Inversion using just one component order. |
| dependency | [probe force estimate](Yin_C_F0750_v1.md#probes) | The same probe tuple on ordinary sites. |
| dependency | [the initial readings](Yin_C_F0750_v1.md#known) | Which profiles are read at the central reserve and in the other blocks. |
| dependency | [the insertion map \(T(v)\)](Yin_C_F0750_v1.md#regression) | Contraction indices and global regression. |
| dependency | [local deterministic spaces](Yin_C_F0749_v1.md#geometry) | Profile norm bounds and unweighted gap readings. |
| dependency | [the unscaled recurrence (20)–(23)](Yin_C_F0750_v1.md#difference) | Eliminating a primary difference by a bounded recurrence. |
| dependency | [the component test](Yin_C_F0752_v1.md#records) | Switching labels without dividing by the small weight and retaining whole pair records. |
| dependency | [additional readings (24)](Yin_C_F0750_v1.md#additional) | The initial multiplier on a path of the exterior operator. |
| dependency | [the vector path estimate](Yin_C_F0752_v1.md#triangles) | Weighted triangles with possible first reversal. |
| dependency | [the old spaces and iteration](Yin_C_F0750_v1.md#old) | Nested additive spaces for internal inputs. |
| dependency | [sublinear selection at fixed recovery fraction](Yin_C_F0750_v1.md#small) | Choice of a sublinear omission while keeping the initial tolerance fixed. |
| dependency | [active recovery](Yin_C_F0750_v1.md#active) | Recovery at the observed shift for a common tuple. |
| dependency | [dispersed row test](Yin_C_F0747_v1.md#fresh) | Robust sign separation from the mask coordinates in different cells. |
| dependency | [change of the first inverse](Yin_C_F0746_v1.md#prefix) | The shifted prefix with a selector retained on the right. |
| dependency | [separate spans on a common column set](Yin_C_F0747_v1.md#rectangle) | Selection of cross columns and exact complementary equations. |
| dependency | [joint-axis count](Yin_C_F0713_v1.md#drives) | Keeping the same axis parameter for two matrices. |
| dependency | [interpolation bound with several row groups](Yin_C_F0747_v1.md#count) | The counts for distinct fresh row dimensions. |
| dependency | [reverse sampling](Yin_C_F0747_v1.md#reverse) | Sampling assignments before choosing the common cross set. |
| review | [Independent review](../audits/reviews/Yin_R_F0757_v1.md#finding) | Independent review of active recovery and joint prescribed responses for the two component orders. |
