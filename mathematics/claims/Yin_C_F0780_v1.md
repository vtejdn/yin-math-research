---
author: Yin
---

# Linear angular predictions and testing both orientations of a physical column

<a id="statement"></a>
## Direction laws and common predictions

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the weighted direction law](Yin_C_F0772_v1.md#statement) for the actual strict upper entries on the matrix scale.
We give a way to choose the predicted coefficient for the last letter without imposing a common line of support.
The prediction must work on a succession of fixed-dimensional scalar spaces with no lower bound on their conditioning.
It must also give a valid direction in [the conditional test with restoration](Yin_C_F0770_v1.md#statement).
A development agent for Yin obtained the angular projection and two-orientation calculations on 2026-12-27.
We give the following joint form.

For a good ordered pair \(i,p\) in letter \(j\), let \(d\) be the difference of two independent copies in that order.
Use the probability \(\pi_{ip,j}\) induced on \(q(d)=\sigma_j\bar d/d\) by weighting with
\[
        |d|^2 {\bf1}_{1/n\le |d|\le 2\gamma_n}
\]
and dividing by its expectation, at least \(c/n\) with \(c>0\) fixed.
Here \(\sigma_j\in\{1,-1\}\).
Use conjugate values on reversal.
Take a unit \(q^0_{ip,j}\) minimizing the radius of a closed disk about it containing at least \(3/4\) of this measure.
On excluded pairs use any deterministic conjugate choices.
The following assertions hold.

* Let \(\mathscr F\) be a deterministic space of scalar lists on the \(n\) sites, of fixed bounded dimension, including constants.
  For any fixed \(\zeta_0>0\) we can choose \(0\le b_i\le1\) with \(\sum_i(1-b_i^2)\le\zeta_0 n\).
  Put \(\mathscr L=\operatorname{diag}(b)\mathscr F\).
  For each \(p,j\) successively adjoin to \(\mathscr L\) any bounded number of lists \(q^0_{\cdot p,j} f\).
  Each step can use all earlier numerical choices.
  There are linear projections \(\mathcal P_{p,j}\) back to \(\mathscr L\) extending the earlier choices at each step.
  With fixed \(\alpha>0,\ C<\infty\) common to all these steps, on their respective domains,
  \[
       |g_i|\le u\text{ off at most }\alpha n\text{ sites}
           \quad\Longrightarrow\quad
                    \|\mathcal P_{p,j}g\|_\infty\le C u .             \tag{1}
  \]
  The constants depend only on \(\zeta_0\) and the dimension and step bounds.
  Write \(m_{p,j}(f)=\mathcal P_{p,j}(q^0_{\cdot p,j}f)\).
* For any \(a\in\mathscr L\) and \(f\) with the indicated domain membership, if
  \[
        \sum_i\pi_{ip,j}\{q: |a_i+q f_i|>u\}\le\epsilon n ,
  \]
  and the bad positions in the column number at most \(\epsilon n\), then
  \(\|a+m_{p,j}(f)\|_\infty\le 6 C u\) for \(5\epsilon\le\alpha\).
  Here the sum can omit the bad positions.
  Also, for \(z\in\mathscr L\) and any linear combination of centered lists,
  \[
        g=z+\sum_\nu c_\nu
                  (q^0_{\cdot p,j} f_\nu-m_{p,j}(f_\nu)),
  \]
  with the same projection, the following spread holds.
  If \(0\le a'_i\le1\) and fewer than \(\alpha n/2\) of the \(a'_i\)'s are below \(1/2\), then
  \[
       \#\{i: |a'_i g_i|\ge\|z\|_\infty/(4C)\}
                       \ge\alpha n/2\qquad(z\ne0).                  \tag{2}
  \]
* In the conditional test allow two matrix maps per letter on the same physical column and its signed reflection.
  The singular count hypothesis can use the deterministic direction \(q^0_{\cdot p,j}\), as [specified below](#rectangle).
  This holds also on the indicated unselected laws of sparse sampling.
  On the regular part of [the joint fit](Yin_C_F0762_v1.md#fit), \(m_{p,j}\) admits [a comparison with the site phases](#fit) at the fitted scale.

All assertions involving previous choices of lists are deterministic once the profiles are prescribed.
The probability estimate on a rectangle requires its usual exposure conditions.
No assertion identifies the actual signed reflection with its predicted value.

<a id="argument"></a>
<a id="projection"></a>
## Projecting onto the weighted profiles

We first verify an estimate for any space \(V\) of lists of dimension at most \(k\ge1\).
Use [the left matrix restriction (1)–(2)](Yin_C_F0763_v1.md#statement) on the space of diagonal matrices with entries from \(V\), with initial projection identity and \(0<\eta<1\).
Set \(b_i=\|K e_i\|\) using the contraction there.
Then \(\sum_i(1-b_i^2)\le k\eta n\) and for \(f\in V\),
\[
         \max_i b_i^2 |f_i|^2\le
                        (\eta n)^{-1}\sum_i b_i^2 |f_i|^2 .          \tag{3}
\]
This follows by testing the operator norm of \(K\operatorname{diag}f\) at coordinate vectors and computing its squared Hilbert–Schmidt norm.
Consequently if \(|b_i f_i|\le u\) off \(\eta n/2\) sites then
\[
           \|bf\|_\infty\le\sqrt{2/\eta}\,u,\qquad
                       n^{-1}\sum b_i^2|f_i|^2\le 2u^2 .
\]
Indeed the missing sites contribute at most half the total by (3).
Apply this first with \(V=\mathscr F\) and \(\eta\) sufficiently small for the stated loss.
Thus the identity on the resulting \(\mathscr L\) satisfies (1) at fixed constants.

Suppose a functional \(\Lambda\) on \(V\) satisfies the implication in (1) with \(|\Lambda(g)|\) as output, and \(V\subset V'\) with \(\dim V'\le k'\).
Apply (3) anew on \(V'\) with parameter \(\eta'\) so small that \(k'\eta'<\alpha/8\), writing \(b'_i\) for the new weights.
Use
\[
                    \|g\|_w^2=n^{-1}\sum_i(b'_i)^2 |g_i|^2 .
\]
Fewer than \(\alpha n/4\) sites have \((b'_i)^2<1/2\).
Outside those and at most another \(\alpha n/2\) sites one has \(|g_i|\le 2\|g\|_w/\sqrt\alpha\), by the squared sum.
Consequently \(|\Lambda(g)|\le 2C\|g\|_w/\sqrt\alpha\) on \(V\), including the null space there.
Pass to the quotient by the null space on \(V'\) and extend by orthogonal projection onto the image of \(V\).
The estimate after (3) on \(V'\) now proves (1) for the extended functional with new fixed constants, taking \(\alpha'=\eta'/2\).

Take a maximum-volume basis of the evaluation rows on \(\mathscr L\) in any basis of that space, using the actual dimension.
Each evaluation is a combination of the selected ones with moduli at most one by the determinant replacement formula.
Use the zero map if the dimension is zero.
Extend the selected evaluations by the preceding argument and interpolate with the same coefficients.
This gives a linear map into \(\mathscr L\) agreeing with the earlier projection on the entire earlier domain.
The extra sup norm factor is at most \(\dim\mathscr L\) per step.
Iteration proves the first assertion.
In particular the functions interpolating the selected values have sup norm at most one.
The coefficients in the expansion of a list \(z\in\mathscr L\) on them have moduli at most \(\|z\|_\infty\).

<a id="direction"></a>
## The prescribed value of the last phase

The disk minimizer exists by compactness, since a convergent sequence of centers and radii with the required mass gives that mass in every fixed enlargement of the limiting disk.
Use the [direction validation argument](Yin_C_F0674_v1.md#sites) in the following elementary form.
For complex numbers \(A,B\), at least \(1/4\) of the measure satisfies
\[
              |A+q B|\ge |A+q^0_{ip,j} B|/6 .                       \tag{4}
\]
Indeed for \(B\ne0\) put \(r=|A+q^0_{ip,j}B|/|B|\).
If \(r>0\) and a set of mass greater than \(3/4\) fails (4), it has diameter at most \(r/3\).
Every point of that set is an admissible center at that radius.
The minimizing disk thus has radius at most \(r/3\) and meets this set.
The triangle inequality gives \(r\le r/3+r/6\), a contradiction.
For \(r=0\) or \(B=0\) the assertion is immediate.

It follows that \(|a_i+q^0_{ip,j} f_i|\le6u\) off at most \(5\epsilon n\) sites under the weighted premise.
Apply (1), which fixes \(a\).
For (2), the projection of \(g\) is exactly \(z\).
If \(|g_i|\le\|z\|_\infty/(2C)\) off at most \(\alpha n\) sites, then (1) would give \(\|z\|_\infty\le\|z\|_\infty/2\).
Remove also the sites with \(a'_i<1/2\) to obtain the count.
It persists under limits of the weighted lists at fixed size whenever the numerical \(z\) and the displayed weighted combinations converge, by closedness of the lower threshold at any given nonzero limiting \(z\).

<a id="rectangle"></a>
## A rectangle on the actual entries

In (80) of the conditional test keep its scale \(h\), set \(F\), matrix \(U\), translation, dimension bounds and independence assumptions.
Use \(W_j,\ Z_j=\sigma_j W_j^{\mathsf T}\), and let \(Y\) there be the sum of
\[
       T_{pj}^{(1)}(\pi_{F^c} W_j e_p+a_{pj}^{(1)})
       +T_{pj}^{(2)}(\pi_{F^c} Z_j e_p+a_{pj}^{(2)})
\]
over \(p\in F,j\).
Take the joint span of the two allowed coefficient spaces on each \(e_i\) over all \(p,j\) for the dimension bound on \(V_i\).
Keep the hypotheses for the untested entries and the offsets.
For the good incidences use the weighted lower bound above and \(n\gamma_n^2=o(h)\) with the original scale assumptions, allowing the same \(o(mn)\) bad triples there for \(m\le h\).
The estimate holds if the conditional law on each independent good position dominates a fixed positive multiple of the corresponding law defining \(\pi_{ip,j}\).
For example this holds on unselected entries under [the sparse sampling rule](Yin_C_F0773_v2.md#sampling).
Prescribed entries still count as bad.
Use the singular count there for
\[
                  K_0(T_{pj}^{(1)}+
                        T_{pj}^{(2)}\operatorname{diag}_i q^0_{ip,j})
                                                                     \tag{5}
\]
for the required fraction of \(p\)'s with at least one such \(j\) each.
Then the same conclusion for (80) holds with any prescribed fixed exponential rate, choosing the fixed constants accordingly.

Indeed the [row selection](Yin_C_F0770_v1.md#adaptive-rows) uses (5) with the combined \(V_i\), in particular the columns of the sum in (5) before \(K_0\) belong to \(V_i\) at index \(i\).
The passage to \(H=(U U^*)^{-1/2}\), clipping of singular values and random choice of rows use just this bound.
At a good incidence the coefficients in the energy bound (82) use \(A+q^0_{ip,j}B\), where \(A=r_i^* T^{(1)}_{pj} e_i,\ B=r_i^* T^{(2)}_{pj} e_i\).
The actual difference of the two terms in that row is \(d(A+q(d)B)\), taken as zero when \(d=0\).
For radius \(R>0\) the contribution to [the concentration estimate for a linear sum](Yin_C_F0419_v1.md#direction) satisfies
\[
    \mathbb E\frac{|d(A+q(d)B)|^2}{R^2+|d(A+q(d)B)|^2}
       \ \ge\ \frac{c'\min(1,|A+q^0_{ip,j}B|^2)}
                            {n(R^2+4\gamma_n^2)} .
\]
In fact domination for the two copies costs the square of the lower density constant.
Use (4) on the weighted set and replace the factor \(|A+q(d)B|\) there by the smaller \(\min(1,|A+q^0_{ip,j}B|)/6\), by monotonicity.
The squared difference mass of this set is at least \(c/(4n)\).
Summing on a row with (82) gives the same small disk bound up to fixed constants.

The [reduction of the restoration vector](Yin_C_F0770_v1.md#adaptive-round) is unchanged.
For [the common count of passing inequalities](Yin_C_F0770_v1.md#adaptive-count) take each copy of an entry and its signed reflection together.
After the copies are fixed the real inequalities are still affine in the matrix coefficients and the retained coordinates of the restoration vector.
There are at most twice as many coefficient parameters for the two orientations.
The projection uses the same fixed bound on the joint spaces, so the rational and square root description of the rows and the sign count apply with adjusted fixed constants.
The row variables on different retained rows of this disjoint rectangle are still independent.
Thus the same order of the number of copies, support and row fractions, and small disk tolerance proves the assertion.
There has been no independence assumption between the two entries of a reflected pair.

<a id="fit"></a>
## Comparison with the fitted site phases

Use the weighted reading and [the fixed positive allowances of the fit](Yin_C_F0772_v1.md#allowance), with \(\omega_j=\min(t_j,1)\) for the corresponding cutoffs \(t_j\).
Let \(h_j(i)\) be its prescribed unit phases.
Choose the fitting erasures and the deterministic loss for regular sites sufficiently small, taking the constants in (1) from the dimension bounds first.
The functions generating \(\mathscr F\) may themselves be specified after fitting, as (3) and the extension constants use only the dimension bounds.
For any prescribed small fractional loss there is a deterministic \(D_0\) inside the regular sites missing at most that fraction, such that for every \(p\in D_0\)
\[
      |q^0_{ip,j}-h_j(i)\bar h_j(p)|\le C_1\min(1,n\omega_j)          \tag{6}
\]
off at most \(\alpha n\) receiving sites \(i\).
The loss in receiving sites may instead be any smaller fixed positive fraction given before choosing the erasure allowance.

Indeed off the deterministic erasure the total probabilities of failure of the endpoint tests in [the separate matching calculation](Yin_C_F0756_v1.md#matching) are \(O(n)\) by the allowances, using the actual complex entry version in the joint fit.
A failed endpoint in the independent pair of copies thus contributes at most \(O(n^2\gamma_n^2)=o(n^2)\) in summed weighted mass, since the densities for the weights are at most \(C n\gamma_n^2\) on good pairs.
By the tail assumptions there are only \(o(n^2)\) other bad ordered positions.
Consequently off the erasure and a further \(o(n^2)\) exceptions at least \(3/4\) of each weighted measure comes from two passing endpoints.
For such endpoints the difference satisfies
\[
           |\sigma_j\bar d\, h_j(p)-h_j(i)d|\le 2t_j
\]
by subtracting their approximations to the same representative.
The lower cutoff on \(|d|\) gives distance at most \(\min(2,2nt_j)\) to the indicated unit site ratio.
The minimizing disk has radius at most that distance bound and meets the disk at the site ratio.
This proves (6) by removing \(o(n)\) further columns and counting the erasure as well.
The sign and gauge choice of the fit need not have used these minimizing disks.
The argument also applies when \(t_j=0\).

For every bounded initial list \(f=b f^0\) with \(h_j f^0\in\mathscr F\) and with \(q^0_{\cdot p,j} f\) in the enlarged domain, the predicted list has the form
\[
           m_{p,j}(f)(i)=h_j(i)\bar h_j(p) f_i+\delta_{ip,j}(f),
      \quad
           \sup_i|\delta_{ip,j}(f)|
                 \le C C_1\|f\|_\infty\min(1,n\omega_j)
                          \qquad(p\in D_0).
\]
In fact the first term lies in \(\mathscr L\), so apply (1) to the difference using (6).
This last decomposition is a bound on a numerical list.
The two matrices in the random column test above still act on the actual physical entries.

## Current assessment

[Selected decision](#decision-angular-prediction-reviewed)

## Assessment history

### Decision angular-prediction-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:16 |
| status | open |
| reason | The numerical phase is used in the validation test for the two physical orientations. The projected list and the fitted site comparison await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Predictions and actual columns](#statement) | Successive linear projections, angular spread, the two-orientation test and the fitted prediction. |
| argument | [Weighted projection](#argument) | One family of weights and compatible extensions. |
| argument | [Disk choice](#direction) | Comparison to the difference law for every linear combination and spread of the centered lists. |
| argument | [Physical rectangle](#rectangle) | Conditional small disk estimate and simultaneous use of both orientations. |
| argument | [Site phases](#fit) | Comparison with the fit under its fixed allowances. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the weighted direction law](Yin_C_F0772_v1.md#statement) | Weighted measures, assumptions and regular-site conventions. |
| dependency | [the conditional test with restoration](Yin_C_F0770_v1.md#statement) | Input hypotheses, scales and conditional conclusion for (80). |
| dependency | [the joint fit](Yin_C_F0762_v1.md#fit) | Actual strict upper laws in the joint approximation. |
| dependency | [the left matrix restriction (1)–(2)](Yin_C_F0763_v1.md#statement) | Applied to the diagonal matrix space with no initial rank loss. |
| dependency | [direction validation argument](Yin_C_F0674_v1.md#sites) | Validation by a prescribed phase of a difference law. |
| dependency | [the sparse sampling rule](Yin_C_F0773_v2.md#sampling) | Domination at positions left independent in the sparse product. |
| dependency | [row selection](Yin_C_F0770_v1.md#adaptive-rows) | Many incidences for the prescribed combination. |
| dependency | [the concentration estimate for a linear sum](Yin_C_F0419_v1.md#direction) | Bound for the small disk probabilities from independent differences. |
| dependency | [reduction of the restoration vector](Yin_C_F0770_v1.md#adaptive-round) | The sparse replacement of the restoration vector. |
| dependency | [the common count of passing inequalities](Yin_C_F0770_v1.md#adaptive-count) | Uniform count at bounded parameter dimensions. |
| dependency | [the fixed positive allowances of the fit](Yin_C_F0772_v1.md#allowance) | Deterministic erasure and linear total failure probability at fixed rank allowances. |
| dependency | [the separate matching calculation](Yin_C_F0756_v1.md#matching) | Common representatives and subtraction on a change. |

### Decision angular-prediction-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:22 |
| status | proved |
| reason | Independent review verifies the projection extension, the weighted validation on the actual reflected pair including both copies, the conditional parameter count, and the fitted comparison at zero and positive scales. I adopt the result with the stated domination and exposure conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Predictions and actual columns](#statement) | Successive linear projections, angular spread, the two-orientation test and the fitted prediction. |
| argument | [Weighted projection](#argument) | One family of weights and compatible extensions. |
| argument | [Disk choice](#direction) | Comparison to the difference law for every linear combination and spread of the centered lists. |
| argument | [Physical rectangle](#rectangle) | Conditional small disk estimate and simultaneous use of both orientations. |
| argument | [Site phases](#fit) | Comparison with the fit under its fixed allowances. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the weighted direction law](Yin_C_F0772_v1.md#statement) | Weighted measures, assumptions and regular-site conventions. |
| dependency | [the conditional test with restoration](Yin_C_F0770_v1.md#statement) | Input hypotheses, scales and conditional conclusion for (80). |
| dependency | [the joint fit](Yin_C_F0762_v1.md#fit) | Actual strict upper laws in the joint approximation. |
| dependency | [the left matrix restriction (1)–(2)](Yin_C_F0763_v1.md#statement) | Applied to the diagonal matrix space with no initial rank loss. |
| dependency | [direction validation argument](Yin_C_F0674_v1.md#sites) | Validation by a prescribed phase of a difference law. |
| dependency | [the sparse sampling rule](Yin_C_F0773_v2.md#sampling) | Domination at positions left independent in the sparse product. |
| dependency | [row selection](Yin_C_F0770_v1.md#adaptive-rows) | Many incidences for the prescribed combination. |
| dependency | [the concentration estimate for a linear sum](Yin_C_F0419_v1.md#direction) | Bound for the small disk probabilities from independent differences. |
| dependency | [reduction of the restoration vector](Yin_C_F0770_v1.md#adaptive-round) | The sparse replacement of the restoration vector. |
| dependency | [the common count of passing inequalities](Yin_C_F0770_v1.md#adaptive-count) | Uniform count at bounded parameter dimensions. |
| dependency | [the fixed positive allowances of the fit](Yin_C_F0772_v1.md#allowance) | Deterministic erasure and linear total failure probability at fixed rank allowances. |
| dependency | [the separate matching calculation](Yin_C_F0756_v1.md#matching) | Common representatives and subtraction on a change. |
| review | [Independent review](../audits/reviews/Yin_R_F0784_v1.md#finding) | Independent review of angular prediction and simultaneous testing on physical columns and their signed reflections. |
