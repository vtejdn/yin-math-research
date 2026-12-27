---
author: Yin
---

# First directions at a receiving row under the physical law

<a id="statement"></a>
## The row test and the response columns

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the physical sparse reading (B)](Yin_C_F0793_v1.md#statement) for all strict flags under (L-off) and (D-trunc).
Keep its regular set \(D_0\), marked letter \(j\), actual letters, auxiliary member, signs, fitted parameters and \(h=(\log n)^3\).
Take a fixed regular level.
We give the directions forced by a small evaluation on most fresh columns of the original response matrices.
The use of completed phases in this row test and the extension to rows outside the regular set were developed for Yin on 2026-12-27.

Use the [local substitution with constant plus component](Yin_C_F0788_v1.md#substitution), writing \(F^\circ_{r,ab}\) for its inverse blocks, \(U_v(r)=U_v-c_v(r)I\) for the shifted auxiliary matrices and \(d_r\) for the determinant.
Use [the physical crossings and pure markers](Yin_C_F0758_v1.md#paths).
Let \(H=eH\) be a bounded input action at the anchor \(o\) from a fixed list of paired words.
It has zero diagonal outside a specified combined active class \(\mathfrak c\) as in [the active class decomposition](Yin_C_F0777_v1.md#classes).
Write \(J_{\mathfrak c}\) for the letters with nonzero noise on this class, and take \(j\in J_{\mathfrak c}\).
Assume each word for \(H\) has at the anchor an ordinary occurrence of each \(N_v\) with \(v\in J_{\mathfrak c}\), including two separate occurrences of \(N_j\).
Local terminal and selector factors may be expanded as sums of words.
This hypothesis concerns the displayed occurrences kept in each product.
In particular one can form \((0,\omega_v H^-)\) for every such \(v\) using (17) of the crossing formula.

Use a primary center \(h_*\), a fixed number of axes and the two identity response matrices per axis, as in [the grouped response test](Yin_C_F0769_v1.md#response).
The two physical equations are on the full sites with their unmasked border translations.
Write \(x_r,y_r\) for these matrices stacked over the axes at \(r\).
The leaf supports are disjoint between axes, and their union consists of available nonconflicting sites for (B).
For a changed leaf \(l\) write \(d_l^{\rm ch}\) for the signed increment in row \(h_*\), column \(l\).
The drives at \(l\) on its axis are the identity times \(\overline{d_l^{\rm ch}}\) and \(\sigma_j d_l^{\rm ch}\), respectively.
Use the [actual weighted candidates](Yin_C_F0783_v2.md#sampling) so that \(|d_l^{\rm ch}|\ge1/n\).
Let \(q_{l h_*,j}=\sigma_j d_l^{\rm ch}/\overline{d_l^{\rm ch}}\).
At a regular primary center \(h_*\in D_1\) use the fitted comparison for every change between regular sites in [the sparse construction](Yin_C_F0792_v1.md#statement).
Here \(D_1\subset D_0\) is the common set [chosen below](#fill).
Regard centers outside \(D_1\) as exceptional for the packet comparison.

Take the [primary representations](Yin_C_F0789_v1.md#statement) on the rows consisting of the entries of all \(\mathcal T_{\beta,l}^-\), with the constant coordinate.
Precisely, let \(\lambda\) be an available primary leaf target common to the axes and take a unit \(\kappa\) such that
\[
  \left(1,\,\kappa(\mathcal T^-_{\beta,\lambda})_\beta\right)
           \ \in\ C_0 H_{\rm abs}
              \left\{\left(1,\,
                    \eta_l(\mathcal T^-_{\beta,l})_\beta\right):
                            l\text{ changed on this axis}\right\}     \tag{1}
\]
on each axis.
Here \(H_{\rm abs}\) denotes sums with coefficient moduli at most one, \(C_0\) is fixed, and \(\eta_l=h_j(l)\bar h_j(h_*)\) at a regular center, \(q_{l h_*,j}\) otherwise.
Use \(\kappa=h_j(\lambda)\bar h_j(h_*)\) in the regular case.
The plus entries at all these leaves coincide.
The constant coordinate in (1) retains their exact coefficient.
It suffices to assume (1) on the actual member under test.

Use [the internal two-candidate experiment](Yin_C_F0772_v1.md#kernel) on all letters.
This is the experiment for the fresh row directions, distinct from the primary and secondary sampling.
Use the common sampled physical array, adjoining the other records by their conditional laws if needed.
At row \(i\) denote the internal increments by \(d_{ir,v}\), with unit \(q^{\rm int}_{ir,v}=\sigma_v\bar d_{ir,v}/d_{ir,v}\) on good positions.
For a row functional \((\lambda_+,\lambda_-)\) on the pair of stacks, assume in each letter \(v\)
\[
 \left|\lambda_+(d_{ir,v} A_v x_r)
          +\lambda_-(\sigma_v\bar d_{ir,v} B_v y_r)\right|
                  \le\theta/(2n)
            \quad\text{off at most }\delta n\text{ sites }r.         \tag{2}
\]
Use any \(\theta>0\), with a sufficiently small fixed \(\delta>0\).
For an axis \(t\) let \(\Lambda_t\) denote restriction of the functional to that axis, and write
\[
             [M]_\kappa=(M^+,\kappa M^-),\qquad
             \mathcal T_\lambda=\mathcal T_{\beta,\lambda}
\]
for each member of the terminal list.
A small evaluation means at most \(\theta e^{C_1h}\) with the fixed bounds and tolerances.

<a id="directions"></a>
### Consequences at a receiver

With probability tending to one, apart from \(o(n)\) receivers \(i\), the following implications hold simultaneously for all the indicated tests.
Only the failures of the good-position counts need be excluded from this set of receivers.
The exception of \(o(n)\) rows can be taken from the numerical bad positions of the internal experiment.
Choose \(D_1\) independent of the upper entries and level, missing an arbitrarily small further fixed fraction of \(D_0\), and take the anchor in \(D_1\).
Define
\[
  K^\circ_r=F^\circ_{r,ab}N_{k,ro}H\mathcal T_\lambda,\qquad
                   r\in D_0,\quad k>0.                               \tag{3}
\]
For \(i,r\in D_1\) there are numerical units \(q'_{ir,v}\), allowed to depend on level, such that
\[
 \begin{split}
       q'_{ir,v}&=h_v(i)\bar h_v(r) \qquad(v\in J_{\mathfrak c}),\\
       |q'_{ir,v}-h_v(i)\bar h_v(r)|&\le C_2 n\omega_v
                                                        \quad(v>0).
 \end{split}                                                         \tag{4}
\]
With \(N'_{v,ir}=(A_v,q'_{ir,v}B_v)\), put
\[
 \begin{split}
       F'_r&=\left(N_0(r)\otimes I+
                   \sum_{v>0}N'_{v,rr}\otimes U_v(r)\right)^{-1},\\
       K_r&=F'_{r,ab}N'_{k,ro}H\mathcal T_\lambda
                                              \qquad(r\in D_1).
 \end{split}                                                         \tag{5}
\]
The following maps have small evaluation by every \(\Lambda_t\) under (2).

1. For \(i\in D_1\) use
   \[
                   [N'_{v,ir} K_r^\circ]_\kappa,\qquad
                   [N'_{v,ir} K_r]_\kappa,\qquad
                   [N'_{v,io}H\mathcal T_\lambda]_\kappa
                                  \quad(r\in D_1,\ v>0).              \tag{6}
   \]
2. At every retained receiver the [pure directions](#pure) with a first pure marker in the paired prefix are also small.
   Specifically these are
   \[
      \left(0, B_v(P_{ro}\mathcal T_\lambda)^-\right)
          \quad(v>0,\ r\in D_1),                                      \tag{7}
   \]
   for pure paired input paths \(P_{ro}\) with the stipulated fixed lengths and polynomial cost and a pure marker in each term.
   We include their indicated individual continuations after that marker.
   For \(v_0\in J_{\mathfrak c}\) this allows multiplying the minus component of (3) or (5) by \(\omega_{v_0}\) before testing it with **any** \(B_v\).
   Multiplying a pure direction by a unit leaves its absolute evaluation unchanged.
3. For \(i\notin D_1\) there are numerical units \(\widetilde q_{ir,v}\) giving the same small estimate on
   \[
              [(A_v,\widetilde q_{ir,v}B_v)K^\circ_r]_\kappa
                              \qquad(r\in D_1,\ v>0).                 \tag{8}
   \]
   For the mark \(j\) use also the [supplementary eligibility test](#supplement) below.
   For **every** \(r\in D_1,\ q\in\mathbb T\) passing that numerical test one has a small evaluation on
   \[
                       [(A_j,q B_j)K^\circ_r]_\kappa .                \tag{9}
   \]
   This includes actual surviving changes in that order.
   The test can be made with an arbitrarily small prescribed loss of good positions at each such receiver where a fixed positive conditional probability is required.

All statements include the choices of the auxiliary blocks and terminal indices in the fixed lists.
The \(K_r\) are bounded with a constant plus component on \(D_1\).
They have the same diagonal blocks on the active classes as (3).
The statements concern row functionals and actual full solutions.
They do not yet prescribe the value of a response on a chosen set of axes.

<a id="argument"></a>
<a id="incident"></a>
## Using a root phase from the internal draw

Off \(o(n)\) receivers, for each letter all but \(o(n)\) roots are good positions for the internal experiment.
There \(|d_{ir,v}|\ge1/(2n)\).
Divide (2) by \(d_{ir,v}\) on these positions.
With rows \(\lambda_+ A_v,\lambda_- B_v\) on the stacks, meaning composition on each axis, this is [the first-power observation (7)](Yin_C_F0766_v1.md#statement) with incident list \(p_r=q^{\rm int}_{ir,v}\), zero prediction and Euclidean tolerance \(\sqrt n\,\theta\).
Use the intersections with the required initial sets, losing only their additional sublinear omissions.
The incident records can be exposed at that single site in the tests with this list.
No hypothesis of independence between its phases and the actual solution is needed.

Use (B) at each changed leaf for the indicated incident observation.
By [the root counts](Yin_C_F0791_v1.md#roots), we can take the exceptional fraction of roots in \(D_0\) as small as required, by taking \(\delta\) sufficiently small.
Here and below the bound on that fraction is for each fixed test that satisfies (2).
It may depend in its actual exceptional roots on the tested functional and the solution.
For each such test one takes the common good roots for the finite lists in that test.
Roots are counted after using the uniform estimate in the intermediate sites.
The omission and the terminal list in (B) were chosen before any of these measurements.

The hypothesis on the prefix \(P_{ro}\) in (B) holds in particular for (3) before \(\mathcal T_\lambda\), since a displayed \(N_j\) in \(H\) may be replaced by its pure companion.
For a pure path the companion is just the path multiplied by \(\omega_j\).
On each axis \(t\), and each of its changed leaves \(l\), the sparse forces on all other axes vanish at \(l\).
Division by \(\overline{d_l^{\rm ch}}\) therefore gives
\[
 \left|\Lambda_t\left(A_v(P_{ro}\mathcal T_{\beta,l})^+,\,
           q^{\rm int}_{ir,v} q_{l h_*,j}
                                B_v(P_{ro}\mathcal T_{\beta,l})^-\right)\right|
                    \le \theta e^{C_3 h}.                            \tag{10}
\]
This notation means evaluation on one pair of matrices.
The constant absorbs \(\sqrt n\) and the loss of at most \(n\) in the division.
All such factors are allowed throughout with an increase of the exponent constant.

At a regular primary center, change \(q_{l h_*,j}\) in (10) to \(h_j(l)\bar h_j(h_*)\).
Indeed the error in the unit is at most \(C n\omega_j\) by the fit on both candidates and the lower bound on \(|d_l^{\rm ch}|\).
The estimate on \((0,\omega_j P^-_{ro})\) in (10) controls that error, also when the weight is zero.
If a pure companion of another occurrence has been inserted already, the second occurrence of \(N_j\) remains available, or one uses the fact that the path is already pure.
At an exceptional center keep the actual ratio.
Use (1), the common plus entries and the bounded number of leaves to conclude that
\[
        \left|\Lambda_t\big([(A_v,q^{\rm int}_{ir,v} B_v)
                                     P_{ro}\mathcal T_\lambda]_\kappa\big)\right|
                                   \le \theta e^{C_4 h}               \tag{11}
\]
off the stated small fraction of roots.
This replacement only takes linear combinations of readings on the actual leaf forces.
In particular it assigns no force at \(\lambda\) by changing the endpoint of a terminal.

<a id="pure"></a>
## Pure prefixes and numerical profiles of a root

For a path in (7) the phase \(q^{\rm int}_{ir,v}\kappa\) drops out in absolute value in (11).
Consider first one original word, with its marker and with all site occurrences after the first crossing prescribed.
The root \(r\) on the left of the word ranges over \(D_0\).
To allow a word with all occurrences at \(o\), take the first crossing, possibly the marker, as the one separating this variable root from the prescribed sites.
On specializing \(r=o\) the word recovers its original value.
As in [the extension at a site occurrence](Yin_C_F0772_v1.md#profiles), multiplying by a fixed power of the local determinant puts its scalar entries in a fixed-dimensional list of monomials of shifts and site phases at \(r\).
The remaining sites, measuring row and terminal matrix enter the common coefficients.
Apply [the profile extension](Yin_C_F0757_v1.md#profiles) on \(D_0\).
This gives a common smaller set with an arbitrarily small further fixed loss, with (7) at every root in that set, taking the root exceptions in (11) sufficiently small first relative to the extension tolerance.
The profile list is numerical and independent of level after clearing.
Here and in the following extensions take the intersection of the required large sets for the final \(D_1\).
Specialize any other occurrences to the root and take linear combinations only **after** this step on the original words.
This permits polynomial cost in the coefficients even if these have arbitrary dependence on the selected sites.
An individual continuation after the first pure marker can use the [individual substitution and crossing conversions](Yin_C_F0791_v1.md#pure).
In each case the indicated paired path has to reach the input of \(\mathcal T_\lambda\) at \(o\).
For a crossing from \(o\) an individual minus noise after a marker has this property by compensating its unit factor.
This proves (7) and the companion assertion there for \(K_r^\circ\).

For (3) the evaluations in (11), with \(q^{\rm int}_{ir,v}\) replaced by a variable \(q\), have the form
\[
                               a+q f_r .                             \tag{12}
\]
Indeed \(F_{r,ab}^{\circ,+}\) is constant and the only dependence in the minus component is in entries of \(F_{r,ab}^{\circ,-}\) times \(h_k(r)\).
The same observation holds if a bounded local paired input action at \(o\) is inserted on the left of \(H\).
Keep all those scalar profiles, constants, and the functions \(h_v(r)\).
After multiplying by \(d_r\), the lists in (12) are in deterministic spaces of bounded dimension independent of level.
We use the actual unmultiplied form whenever the constant plus value matters.

<a id="validation"></a>
## From the actual increment to the angular measure

Fix a receiver \(i\) passing the numerical counts.
Apply [the two-sample validation (12)](Yin_C_F0772_v1.md#weighted) to (12) along its row, keeping the receiver fixed.
Indeed for fixed \(i,v\) the internal ratios in that row are independent across the good positions.
Reflection of an unordered pair conjugates the ratio, and the same direction comparison (5) for its probability law holds in this order.
Use the indicator of \(D_0\) in the two scalar lists and set them to zero elsewhere.
Multiplication by \(d_r\) and its inverse costs fixed factors.
The validation is uniform over the coefficients, which include the functional, \(\kappa\), the terminal entries and every other common coefficient in (3).
The exponential estimate survives a union over all \(i,v\).
It is applied to the original internal experiment without conditioning on a successful packet or any witness.

Thus for any fixed sufficiently small \(\epsilon'>0\), taking the missed fraction in (11) sufficiently small, we have
\[
       \sum_{r\in D_0}\pi_{ir,v}
                     \{q: |a+q f_r|>\theta e^{C_5 h}\}
                                                   \le\epsilon'n.    \tag{13}
\]
Here \(\pi_{ir,v}\) is the truncated squared difference law in the indicated order.
Explicitly, first choose the constant in [the internal comparison (5)](Yin_C_F0772_v1.md#kernel) large enough for its additive tail term, then take the tolerance in the validation small for its multiplicative factor and absorb \(o(n)\) bad positions.
By [the scalar disk comparison (4)](Yin_C_F0780_v1.md#direction), at least one quarter of that measure has modulus at least \(|a+q^0_{ir,v}f_r|/6\).
Hence
\[
                 |a+q^0_{ir,v}f_r|\le 6\theta e^{C_5 h}
\]
except at most \(4\epsilon'n\) roots in \(D_0\), with the original negligible exclusions included by a small enlargement of \(\epsilon'\).

<a id="fill"></a>
## One regular set and filled units

On \(D_0\) use [the simultaneous completion (1)](Yin_C_F0787_v1.md#statement) with the profile list of (12) just described, applied to \(\bar q^0_{ir,v}\) as a function of \(r\).
In fact the inequality is first multiplied by \(\bar q^0_{ir,v}\), giving \(|\bar q^0_{ir,v}a+f_r|\).
The extension needed for the products of profiles can use \(|d_r|^2\) as common clearing with the corresponding numerator spaces.
By [the level-independent product extension](Yin_C_F0787_v1.md#fit), its large set is independent of level.
The completion itself may be chosen at that level.
Use the conjugate of the completed unit for \(\widetilde q_{ir,v}\).
It works simultaneously for the readings in (12), on the same set of roots for every receiver and letter.
This proves (8).

At \(i\in D_0\) use [the comparison with the fitted phases (6)](Yin_C_F0780_v1.md#fit) in the reflected order on \(r\).
It gives
\[
              |q^0_{ir,v}-h_v(i)\bar h_v(r)|\le C_6 n\omega_v
\]
off a sufficiently small further fraction of \(D_0\).
Since \(h_v(r)\) is included in the scalar list, the completion also gives this inequality with \(\widetilde q_{ir,v}\) and an enlarged constant at every retained root.
For \(v\notin J_{\mathfrak c}\) take \(q'=\widetilde q\).
For \(v\in J_{\mathfrak c}\) take \(q'_{ir,v}=h_v(i)\bar h_v(r)\).
In this case (7) for the pure companion of the occurrence of \(N_v\) in \(H\) controls \(\omega_v f_r\) at all retained roots.
The difference from the completed phase is therefore absorbed in the error, also when \(\omega_v=0\).
This proves (4) and the first assertion of (6), including the version with a further local action at \(o\) before \(H\).

The regular set \(D_1\) is the common set of roots from these product and ordinary extensions on \(D_0\).
It can also be intersected with any prescribed further deterministic regular sets of sufficiently small loss.
The bounds on the list dimensions are fixed before the choice of these losses.
Choose the completion tolerance small enough for its prescribed root loss, then the comparison and validation losses below that tolerance on \(D_0\).
The comparison loss uses only the corresponding upper allowances on the fitting erasures.
The further root losses for (11) can be made smaller after fixing these choices, as in [the order of the scalar tests](Yin_C_F0792_v1.md#order).
In particular no estimate on the total number of omitted sites outside \(D_0\) relative to this last root tolerance was used.
All the root profiles used for choosing \(D_1\) precede the choice of \(o\), since the dependence on \(o\) lies in the arbitrary common coefficients.
One can select \(o\) in the intersection with the large sets for the numerical anchor bounds.

<a id="local"></a>
## Local inversion and the unshifted input at the anchor

For \(r\in D_1\) the inverses in (5) exist with bounded norm by the least-degree construction of the substitution, which allows arbitrary unit factors in the second noises.
The plus blocks of \(F'_r\) still coincide with the constant ones.
Use the resolvent identity for \(F'_r-F^\circ_r\), with \(F^\circ_r\) on the left of the difference of the pencils and \(F'_r\) on its right.
In
\[
  F'_{r,ab}N'_{k,ro}-F^\circ_{r,ab}N_{k,ro}
   =(F'_{r,ab}-F^\circ_{r,ab})N'_{k,ro}
                      +F^\circ_{r,ab}(N'_{k,ro}-N_{k,ro})
\]
every first difference is pure, with factor a scalar of modulus at most \(C_2 n\omega_v\) times \(B_v\) for the corresponding \(v\).
Use (17) at that occurrence, with zero expression if \(\omega_v=0\).
On its right one may use the individual blocks of \(F'_r\) with bounded coefficient cost.
Indeed multiply the difference of the two local pencils by \(F^\circ_r\) and invert identity plus the resulting endomorphism by its characteristic polynomial.
Its norm and its inverse norm are bounded, so the scalar coefficients are bounded.
All further occurrences are local individual products except for the indicated crossing from \(o\), which is realized by the ordinary noise with a compensating unit on the minus side.
This gives a pure prefix in (7) for each term of \((K_r-K_r^\circ)\) before the terminal.
The same reasoning applies to \((0,\omega_{v_0}K_r^-)\) using also the occurrence in \(H\).
This proves the assertion in (7) for (5) and the second estimate of (6), without assuming \(q'_{rr,v}=1\).

On the selected class these differences vanish on the diagonal since \(q'\) is the site ratio for all its nonzero noises.
On every other active class \(H\) already vanishes on the diagonal.
Thus the diagonal assertion for \(K_r\) follows.
All norms in (5) are bounded before any conversion to pure expressions.

For the last estimate of (6) use \(H=eH\).
By [the noisy terminal identity](Yin_C_F0767_v1.md#noisy), using the original substitution at \(o\), \(e\) is a bounded sum of positive words in \(F^\circ_{o,ab}N_k\).
If the initial reference blocks use another substitution, each inverse conversion starts with a block of \(F^\circ_o\) and has a finite expansion in such normalized products by the same resolvent and polynomial argument.
Thus one can write \(e\) as a bounded sum of \(F^\circ_{o,ab}N_k U\), with \(U\) local input words.
Use (3) with \(U H\) in place of \(H\), retaining the indicated occurrences in \(H\).
Evaluate the extended bound at \(r=o\), where \(N_{k,oo}=N_k\).
Summing gives the last bound of (6), even if \(o\) was an exceptional root in (11).

<a id="supplement"></a>
## Supplementary eligibility at an exterior receiver

For \(i\notin D_1\) use the following numerical test, in the order \(i,r\).
On \(D_0\) take the separated profiles of \(d_r(a+q f_r)\) for the mark \(j\) in (12), including all cleared monomials of the determinant and adjugate before common channel coefficients.
Extend those profiles by zero elsewhere.
Write \(x_{ri}(q)^*u\) for the scalar row applied to arbitrary common coefficients \(u\).
Use the law \(\pi_{ir,j}\) in this order, conjugating the opposite-order law.
By [the integrated size (1)](Yin_C_F0786_v1.md#statement) take the seminorm \(w_i\) for these rows at a fixed small \(\alpha>0\).
For \(r\in D_1\) require
\[
                          |x_{ri}(q)^*u|\le2w_i(u)
                                       \quad\text{for every }u .      \tag{14}
\]
Choose \(\epsilon'\) in (13) below \(\alpha/2\).
Then (13) for the actual coefficients implies \(w_i(u)\le C_7\theta e^{C_5 h}\) by the clipped integral bound, with the upper bound on \(|d_r|\) included in \(C_7\).
Use (14) and divide by \(d_r\) at \(r\in D_1\) to prove (9).
The conclusion includes the case \(w_i(u)=0\).
In particular it holds for the whole numerical set in (14) before any choice of candidate values.

The [change eligibility estimate](Yin_C_F0786_v1.md#changes) bounds the sum of rejections by \(2d'\alpha n\) at each such \(i\) on good positions, where \(d'\) is the fixed scalar dimension.
Sum the rejections including any other fixed tests on that pair and make the clipping parameters sufficiently small.
This gives conditional probability of acceptance at least \(1/2\) except on an arbitrarily small fixed fraction at each exceptional input, apart from the initial bad positions.
The original subquadratic exceptions can be charged separately.
Here the eligibility loss is on the population of positions with too little conditional probability.
It need not be a vanishing fraction of actual selected positions.

The conditions (14) concern changes between \(D_1\) and \(D_1^c\).
At \(i\in D_0\setminus D_1\) they can be applied as a further restriction after the sparse omission, fixing disallowed bits to their sampled values.
For (B) retain the original auxiliary array in its estimates, since the surviving product only shrinks.
For a subsequent comparison of physical equations outside \(D_1\) use the sampled values at the newly frozen positions as the base there.
This distinction keeps the remaining changes subject to (14) while leaving the estimates on \(D_0\) intact.
It uses no exposure of the bits still being varied.

## Current assessment

[Selected decision](#decision-first-directions-reviewed)

## Assessment history

### Decision first-directions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:02 |
| status | open |
| reason | The proposed row implication completes the first directions on a common root set and tests all eligible exterior changes. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [First directions](#statement) | Paired physical responses, candidate law and fresh test with incident multiplier. |
| support | [The tested lists](#directions) | Filled directions, protected pure products and supplemental changes at each receiver. |
| argument | [Incident test](#argument) | Actual scalar drives, disjoint supports and representation at one common leaf. |
| argument | [Pure tests](#pure) | Deterministic extension at the first site after removal of unit factors. |
| argument | [Validation](#validation) | Passing from the actual internal sample in a row to the weighted direction law. |
| argument | [Completion](#fill) | Simultaneous unit choices on a smaller regular root set, with the fitted estimate. |
| argument | [Inversion](#local) | Diagonal identity, resolvent conversions with a pure first marker and anchor specialization. |
| argument | [Exterior receivers](#supplement) | Additional numerical test independent of the realized candidates. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations under arbitrary laws. |
| dependency | [the physical sparse reading (B)](Yin_C_F0793_v1.md#statement) | Available supports, uniform sparse force reading, prefixes and root qualifications. |
| dependency | [local substitution with constant plus component](Yin_C_F0788_v1.md#substitution) | Constant plus component, determinant bounds and invertibility for arbitrary units. |
| dependency | [the physical crossings and pure markers](Yin_C_F0758_v1.md#paths) | Paired expressions of individual weighted markers on every regular pair. |
| dependency | [the active class decomposition](Yin_C_F0777_v1.md#classes) | Combined simple classes, with the indicated active diagonal copies. |
| dependency | [the grouped response test](Yin_C_F0769_v1.md#response) | Two identity drives on each of a fixed number of axes from a primary center. |
| dependency | [actual weighted candidates](Yin_C_F0783_v2.md#sampling) | Signed ratios and the absolute lower bound on the actual increments. |
| dependency | [the sparse construction](Yin_C_F0792_v1.md#statement) | Joint fit at both candidates for every allowed interior change. |
| dependency | [primary representations](Yin_C_F0789_v1.md#statement) | Form of the assumed primary packet representation on ordinary and exceptional inputs. |
| dependency | [the internal comparison (5)](Yin_C_F0772_v1.md#kernel) | Internal increment law, lower cutoff and domination of the weighted direction measure. |
| dependency | [the first-power observation (7)](Yin_C_F0766_v1.md#statement) | Unpredicted observation with one incident list and admissible forces. |
| dependency | [the root counts](Yin_C_F0791_v1.md#roots) | Additional root losses and their dependence on the observation and the solution. |
| dependency | [the extension at a site occurrence](Yin_C_F0772_v1.md#profiles) | Fixed scalar monomials at a variable first root after clearing. |
| dependency | [the profile extension](Yin_C_F0757_v1.md#profiles) | Common good sites for the ordinary scalar extensions. |
| dependency | [individual substitution and crossing conversions](Yin_C_F0791_v1.md#pure) | Individual factors after a pure crossing and their endpoint conventions. |
| dependency | [the two-sample validation (12)](Yin_C_F0772_v1.md#weighted) | Uniform implication over scalar coefficient lists, applied with a row fixed. |
| dependency | [the scalar disk comparison (4)](Yin_C_F0780_v1.md#direction) | Mass lower bound for testing the numerical disk center. |
| dependency | [the simultaneous completion (1)](Yin_C_F0787_v1.md#statement) | Uniform implication after filling unit generators. |
| dependency | [the level-independent product extension](Yin_C_F0787_v1.md#fit) | Conjugated convention, fitted profiles and common deterministic extension sites. |
| dependency | [the comparison with the fitted phases (6)](Yin_C_F0780_v1.md#fit) | Small fraction of failures per regular row, by reflection. |
| dependency | [the order of the scalar tests](Yin_C_F0792_v1.md#order) | Prescribing smaller observation tolerances with the given fixed comparison data. |
| dependency | [the noisy terminal identity](Yin_C_F0767_v1.md#noisy) | Expansion of the anchor idempotent on positive noise words. |
| dependency | [the integrated size (1)](Yin_C_F0786_v1.md#statement) | Clipped integral and upper bound on the seminorm using the weighted exceptional mass. |
| dependency | [change eligibility estimate](Yin_C_F0786_v1.md#changes) | Uniform inequalities for every coefficient vector and loss at an outside label. |

### Decision first-directions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:10 |
| status | proved |
| reason | The independent review verifies the physical drives, validation for fixed receivers, completion at common roots, local inverse products and supplemental test. Initial root exceptions are counted for each observation. The exterior eligibility statement is conditional on preliminary selection and retains the separate losses for freezes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [First directions](#statement) | Paired physical responses, candidate law and fresh test with incident multiplier. |
| support | [The tested lists](#directions) | Filled directions, protected pure products and supplemental changes at each receiver. |
| argument | [Incident test](#argument) | Actual scalar drives, disjoint supports and representation at one common leaf. |
| argument | [Pure tests](#pure) | Deterministic extension at the first site after removal of unit factors. |
| argument | [Validation](#validation) | Passing from the actual internal sample in a row to the weighted direction law. |
| argument | [Completion](#fill) | Simultaneous unit choices on a smaller regular root set, with the fitted estimate. |
| argument | [Inversion](#local) | Diagonal identity, resolvent conversions with a pure first marker and anchor specialization. |
| argument | [Exterior receivers](#supplement) | Additional numerical test independent of the realized candidates. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations under arbitrary laws. |
| dependency | [the physical sparse reading (B)](Yin_C_F0793_v1.md#statement) | Available supports, uniform sparse force reading, prefixes and root qualifications. |
| dependency | [local substitution with constant plus component](Yin_C_F0788_v1.md#substitution) | Constant plus component, determinant bounds and invertibility for arbitrary units. |
| dependency | [the physical crossings and pure markers](Yin_C_F0758_v1.md#paths) | Paired expressions of individual weighted markers on every regular pair. |
| dependency | [the active class decomposition](Yin_C_F0777_v1.md#classes) | Combined simple classes, with the indicated active diagonal copies. |
| dependency | [the grouped response test](Yin_C_F0769_v1.md#response) | Two identity drives on each of a fixed number of axes from a primary center. |
| dependency | [actual weighted candidates](Yin_C_F0783_v2.md#sampling) | Signed ratios and the absolute lower bound on the actual increments. |
| dependency | [the sparse construction](Yin_C_F0792_v1.md#statement) | Joint fit at both candidates for every allowed interior change. |
| dependency | [primary representations](Yin_C_F0789_v1.md#statement) | Form of the assumed primary packet representation on ordinary and exceptional inputs. |
| dependency | [the internal comparison (5)](Yin_C_F0772_v1.md#kernel) | Internal increment law, lower cutoff and domination of the weighted direction measure. |
| dependency | [the first-power observation (7)](Yin_C_F0766_v1.md#statement) | Unpredicted observation with one incident list and admissible forces. |
| dependency | [the root counts](Yin_C_F0791_v1.md#roots) | Additional root losses and their dependence on the observation and the solution. |
| dependency | [the extension at a site occurrence](Yin_C_F0772_v1.md#profiles) | Fixed scalar monomials at a variable first root after clearing. |
| dependency | [the profile extension](Yin_C_F0757_v1.md#profiles) | Common good sites for the ordinary scalar extensions. |
| dependency | [individual substitution and crossing conversions](Yin_C_F0791_v1.md#pure) | Individual factors after a pure crossing and their endpoint conventions. |
| dependency | [the two-sample validation (12)](Yin_C_F0772_v1.md#weighted) | Uniform implication over scalar coefficient lists, applied with a row fixed. |
| dependency | [the scalar disk comparison (4)](Yin_C_F0780_v1.md#direction) | Mass lower bound for testing the numerical disk center. |
| dependency | [the simultaneous completion (1)](Yin_C_F0787_v1.md#statement) | Uniform implication after filling unit generators. |
| dependency | [the level-independent product extension](Yin_C_F0787_v1.md#fit) | Conjugated convention, fitted profiles and common deterministic extension sites. |
| dependency | [the comparison with the fitted phases (6)](Yin_C_F0780_v1.md#fit) | Small fraction of failures per regular row, by reflection. |
| dependency | [the order of the scalar tests](Yin_C_F0792_v1.md#order) | Prescribing smaller observation tolerances with the given fixed comparison data. |
| dependency | [the noisy terminal identity](Yin_C_F0767_v1.md#noisy) | Expansion of the anchor idempotent on positive noise words. |
| dependency | [the integrated size (1)](Yin_C_F0786_v1.md#statement) | Clipped integral and upper bound on the seminorm using the weighted exceptional mass. |
| dependency | [change eligibility estimate](Yin_C_F0786_v1.md#changes) | Uniform inequalities for every coefficient vector and loss at an outside label. |
| review | [Independent review](../audits/reviews/Yin_R_F0798_v1.md#finding) | Independent review of first directions for the two physical responses and the exterior eligibility test. |
