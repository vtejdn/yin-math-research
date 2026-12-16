---
author: Yin
---

# A diagonal test for ordinary potentials of rational and polynomial evaluations

<a id="statement"></a>
## The difference of the two diagonal terms

Use the [affine realization](Yin_C_F0517_v1.md#statement)
\[
    R=D-CQ^{-1}B,\qquad
    L_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},
                 \qquad \mu=\mu^{\rm Br}_{R(s)}
\]
with injective free denominator.
Use [the independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and arbitrary coupling across sizes.
Choose the strict flag for \(L_z\) over a finite extension and the numerical one for \(Q\).
In **each noisy diagonal block of either flag** impose the [full determinant hypotheses](Yin_C_F0518_v1.md#strict), including the column lower bound for a set with both joint kernels zero and the direction tests with \(a_n=o(n/\log n)\) for one active color.
No diagonal moment is required.

Take the two nonnegative [one-site functions](Yin_C_F0520_v1.md#statement) \(F_{L_z},F_Q\), with \(z\) the variable in the first test, so these functions only depend on the diagonal vector \(y\).
Use zero and determinant one for the absent denominator.
Define
\[
    f(y)=(F_{L_z}(y)-F_Q(y))^+,\qquad
    y_i=(W_{j,ii})_j,\qquad u_i=\frac{f(y_i)}{mn},\qquad S_n=\sum_i u_i.
\]
Almost surely \(Q(W)\) is eventually invertible.
For the exact empirical eigenvalue probabilities \(\nu_n\) the following hold almost surely, with ordinary and centered potentials denoted by \(U,V\) respectively and \(\ell(\nu)=\int\log^+|w|\,d\nu(w)\).
\[
 \begin{split}
       \nu_n&\Longrightarrow\mu,\\
       U_{\nu_n}-U_\mu&=S_n+o(1),\qquad
       \ell(\nu_n)-\ell(\mu)=S_n+o(1).                                  \tag{1}
 \end{split}
\]
The functional error tends to zero simultaneously in every finite \(L^v_{\rm loc}\), \(1\le v<\infty\).
Use the point mass at zero on failures if a full sequence is needed.
Weak convergence also holds for the means, and the centered potential errors tend to zero in every positive finite absolute moment of each disk norm.

Convergence of the ordinary potentials to \(U_\mu\) in any one or all of these norms, equivalently convergence of \(\ell(\nu_n)\) to \(\ell(\mu)\), has the following necessary and sufficient conditions.

* For almost-sure convergence in the given coupling require \(S_n\to0\) almost surely.
* For almost-sure convergence under every coupling require summability of \(\mathbb P\{S_n>\varepsilon\}\) for each \(\varepsilon>0\).
* For convergence in probability require
\[
                         \sum_i\mathbb E\min(u_i,1)\to0 .               \tag{2}
\]

Here any single disk used has positive finite radius.
This concerns the [potential and test function problem](../tasks/Yin_T_F0012_v4.md#axis-c-modes).
In general (1) gives no moment bound on an inverse denominator.

<a id="polynomial"></a>
## Matrix polynomials and positive moments

For a matrix polynomial \(P\) take its [word-chain realization](Yin_C_F0394_v1.md#planar).
The denominator always has determinant one.
One can omit all hypotheses on its flag, set \(F_Q=0\), and use only the numerator hypotheses.
Then for **every** \(0<p<\infty\), convergence of the ordinary potentials in \(p\)-th absolute mean of any one or all the disk norm errors is equivalent to (2) and
\[
                       \sum_i\mathbb E[u_i^p\mathbf1_{\{u_i>1\}}]\to0 . \tag{3}
\]
This also characterizes convergence of the scalar log moment in \(p\)-th absolute mean.

For these polynomials let \(\pi\) be orthogonal projection in the real color space onto the orthogonal complement of the [invariant directions](Yin_C_F0520_v1.md#invisible) of the numerator.
In the scalar case its kernel consists exactly of \(v\) with \(P(x+v h)=P(x)\) as a free polynomial.
For every vanishing criterion above one can use
\[
                              \widetilde u_i=n^{-1}\log^+\|\pi y_i\|    \tag{4}
\]
in place of \(u_i\), with the sum changed accordingly.
This substitution concerns convergence to zero, not the numerical size of the offset in (1).
For example \(P(x_1,x_2)=x_1 x_2\) has offset \(n^{-1}\sum_i(\log^+|W_{1,ii}|+\log^+|W_{2,ii}|)+o(1)\), as proved below, while (4) uses only the vector norm.

<a id="projection"></a>
## Truncating only what the determinant sees

All the preceding assertions persist if in place of (D-trunc) one assumes just
\[
                  \frac1n\sum_i\mathbb E\min(1,\|\pi y_i\|^2)\to0,       \tag{5}
\]
where for general realizations \(\ker\pi=\mathcal N_{L_z}\cap\mathcal N_Q\), using the whole space for an absent denominator.
Here \(\mathcal N\) denotes the invariant directions as above.
Use (5) with the same entry independence and off-diagonal conditions.
The corresponding relaxation applies also to [the numerical logarithms and root moment criteria](Yin_C_F0519_v1.md#column), with the invariant directions of that numerical pencil, keeping its nonshrunk case and all off-diagonal hypotheses.
In the numerical case the formula for \(u_i\) there must be retained for the exponential root moment test.

<a id="ratio"></a>
## The numerator dominates the denominator up to a bounded error

First work with (D-trunc).
For an arbitrary finite input with a one-site change by \(y\), the coefficient at \(z^{mn}\) in the numerator determinant is, up to sign, the denominator determinant.
By interpolation in \(z\) the one-site polynomial space of \(Q\) is contained in that of \(L_z\).
Thus [the growth comparison (1)](Yin_C_F0520_v1.md#statement) and finite-dimensional basis comparison give
\[
                             F_Q(y)\le F_{L_z}(y)+C .                  \tag{6}
\]
Both vanish on a fixed neighborhood of zero, directly by boundedness of the finitely many tested matrices.
Taking positive part in \(f\) therefore costs \(o(1)\) in the normalized sum, by (D-trunc) and independent bounded concentration for the fraction of diagonal vectors outside that neighborhood.

Use [the numerical formula (2)](Yin_C_F0519_v1.md#column) for \(Q\) of size \(h\), which is nonshrunk by free injectivity.
This ensures eventual exactness and gives
\[
   \frac1n\log|\det Q(W)|=h\,l(Q(s))+\frac1n\sum_i F_Q(y_i)+o(1)
\]
with normalized free log determinant \(l\).
For the absent case use zeros.
For the polynomial realization use zeros as well because the denominator has unit triangular structure, also in the free Schur identity.
Apply the [full determinant formula (5)](Yin_C_F0518_v1.md#strict) to the noisy blocks in the numerator.
The [finite and free identities](Yin_C_F0510_v1.md#comparison) cancel the common basis terms and noiseless contributions.
Subtracting the denominator formula and using (6) now gives the ordinary potential formula (1).

The [almost-sure weak theorem](Yin_C_F0517_v1.md#statement) gives the weak and centered conclusions and hence convergence of the means for bounded continuous tests.
Subtracting the centered potential error on one disk from the ordinary error gives the scalar formula.
The free positive log moment is finite.
For a positive radius disk, the norm of a scalar is its modulus times the area to the power \(1/v\).
Thus (1), both Borel–Cantelli lemmas and the [Laplace product test](Yin_C_F0465_v1.md#modes) for independent nonnegative \(u_i\) prove the first criteria.
Independent sizes are available for the necessity of summability.

<a id="moments"></a>
## Unbounded diagonal laws for polynomials

In the polynomial case the [independent sum calculation](Yin_C_F0465_v1.md#modes) gives \(\mathbb E S_n^p\to0\) exactly under (2) and (3).
We give both transfers since the error in (1) is initially only almost sure.

Fix a closed positive radius disk inside a regular chart of the numerator flag and a single sheet there.
At every level there and in each noisy block the contribution of
\(A_i=\sum_j W_{j,ii}B_{\alpha j}\)
satisfies
\[
        J(A_i)\le
        \max_{\omega\in E_\alpha}
                 J\left(\sum_j W_{j,ii}B_{\alpha j}(\omega)\right)+C .
\]
Indeed each exterior entry belongs to the fixed finite-dimensional product span, and the maximum norm at the separating evaluations controls the supremum on the compact sheet by equivalence of norms.
Use the [row scaling argument](Yin_C_F0519_v1.md#upper) on each block at this level.
The coefficients are bounded uniformly on the compact sheet and the one-site basis determinants are bounded above and away from zero.
The polynomial denominator has determinant one.
Consequently there is a constant \(C\) such that almost everywhere on this disk
\[
       U_{\nu_n}\le S_n+C+\frac Cn\sum_i
                \log\left(1+\sum_j\sum_{l\ne i}|W_{j,il}|^2\right) .
\]
The average of the logarithms has uniformly bounded positive moments of every fixed order by Jensen at orders at least one, since all powers of \(\log(1+x)\) are bounded by fixed multiples of \(1+x\) for \(x\ge0\) and the row sums have bounded expectations.
By averaging on the disk and using the [bounded centered kernel](Yin_C_F0393_v1.md#kernel) in its \(L^1\) norm, this bounds \(\ell(\nu_n)\) by \(S_n\) plus a variable uniformly bounded in each such moment.
Under (2) and (3) we get convergence in probability and asymptotic uniform integrability of the \(p\)-th powers of \(\ell(\nu_n)\).
This proves the desired convergence in mean for the scalar, and hence for each norm by the centered conclusion.
The reverse implication between scalar and norm convergence in mean follows by subtracting the centered error on one disk, also for \(p<1\) by subadditivity of the \(p\)-th power.

For necessity of (3), convergence in mean implies (2).
As in the [one-site replacement argument](Yin_C_F0519_v1.md#lower), the probability that
\[
                    |\ell(\nu_n)-\ell(\mu)-S_n|>1/2
\]
tends to zero uniformly when the diagonal vector at any one site is replaced by any deterministic vector.
Indeed (1) holds along every sequence of such replacements, since they preserve all entry hypotheses and cost at most \(1/n\) per color in (D-trunc).
Thus the conditional failure probability given \(y_i\) is at most \(\delta_n\to0\) uniformly in \(i\).
On \(u_i>1\), except on this failure, \(|\ell(\nu_n)-\ell(\mu)|\ge u_i/2\).
To obtain disjoint events also require \(u_j\le1\) for all other sites, costing conditionally at most \(\sum_j\mathbb P\{u_j>1\}=o(1)\) by (2) and independence.
Hence for all large \(n\)
\[
 \mathbb E|\ell(\nu_n)-\ell(\mu)|^p
               \ge 2^{-p-1}\sum_i\mathbb E[u_i^p\mathbf1_{\{u_i>1\}}].
\]
This proves necessity.

<a id="remove"></a>
## Removing invisible coordinates without losing independence

We now assume only (5) on the diagonals.
For each site replace just coordinate \(j\) of \(y_i\) by an independent copy, obtaining \(y_i'\) of the same law by independence across colors.
Put \(r(v)=\min(1,\|v\|^2)\), also for scalars.
Then
\[
         \mathbb E r(\pi e_j(y_{i,j}-y'_{i,j}))
                                     \le4\mathbb E r(\pi y_i).
\]
If \(\pi e_j\ne0\), choose a deterministic real \(c_{i,j}\) by averaging the copy so that
\(\mathbb E r(y_{i,j}-c_{i,j})\le C\mathbb E r(\pi y_i)\)
for a fixed \(C\), using the usual twice-the-mean bound and selecting an almost-sure zero in the zero case.
If \(\pi e_j=0\), discard that input diagonal coordinate by setting it to zero and use \(c_{i,j}=0\).
This discarding has no effect on the projection, determinant tests or the diagonal functions.
Call the resulting vector \(y_i^0\).
Summing over the fixed number of coordinates gives
\[
      \mathbb E r(y_i^0-c_i)\le C'\mathbb E r(\pi y_i),
                \qquad r(\pi c_i)\le C''\mathbb E r(\pi y_i).
\]
The vector \(y_i^0-(I-\pi)c_i\) therefore satisfies (D-trunc) sitewise after averaging, by (5).
The retained variables have only been translated by constants, preserving independence.
The difference from the original vector at each site is in the common invariant space.
Using [invariance for all Hermitian changes](Yin_C_F0520_v1.md#invisible) with the site projections one at a time, the two finite determinants and hence the domain and exact characteristic polynomial are unchanged.
The formulas for the \(F\)'s are unchanged by definition.
For a word-chain polynomial the denominator is constant in determinant and the same argument uses just the numerator.
For a numerical determinant use the one corresponding invariant space.
This proves the relaxation.

In the polynomial case, by separation and equivalence of norms in the finite-dimensional quotient, for fixed \(c,C>0\) and a fixed positive integer \(b_0\),
\[
               \log^+(c\|\pi y\|)\le F_{L_z}(y)
                           \le b_0\log^+(C\|\pi y\|).
\]
Indeed the maximum of the operator norms of the finitely many linear combinations at the tested points has kernel precisely \(\ker\pi\).
If there are no noisy blocks both sides vanish.
Outside a fixed neighborhood of zero in the projected space the two sums formed from \(u_i\) and (4) thus bound each other up to fixed multiples and a constant times the fraction of such sites.
Inside a sufficiently small neighborhood the summands vanish.
The exceptional fraction tends to zero almost surely under every coupling by (5) and independent bounded concentration, and in all positive moments by boundedness.
Consequently both versions of the sum vanish in exactly the same modes.
For (2) and (3) use again the independent sum test, including the equivalence with vanishing moments of the sum.

Finally for \(x_1x_2\), in the determinant
\[
          \det((X_1+y_1 e_{11})(X_2+y_2 e_{11})-zI)
\]
each parameter separately has degree at most one since its change has rank at most one.
Size one already spans \(1,y_1,y_2,y_1y_2\) by varying the two entries and level.
The one-site growth comparison therefore gives \(F_{L_z}(y)=\log^+|y_1|+\log^+|y_2|+O(1)\), with exact zero for both expressions near zero.
Here the invariant space is zero, so the normalized sum of the differences tends to zero by (5) and the same count bound.

## Current assessment

[Selected decision](#decision-ordinary-reviewed)

## Assessment history

### Decision ordinary-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:14 |
| status | open |
| reason | The leading coefficient of the characteristic determinant compares the two diagonal functions. For polynomials, uniform replacement of one diagonal vector and an off-diagonal upper bound give both directions of the moment test. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary logarithms](#statement) | Rational realization, scalar offset, weak laws and vanishing criteria. |
| argument | [Two determinant comparisons](#ratio) | Full proof starting with the leading coefficient and the two flags. |
| support | [Polynomial tests](#polynomial) | Moment and invariant direction criteria including the product example. |
| support | [Projected truncation](#projection) | Relaxation on the diagonals including the numerical test. |
| support | [Disk norms](#moments) | Upper bounds on a regular disk and uniform conditional lower tests. |
| support | [Invisible directions](#remove) | Independent recentering, norm equivalence and the one-site example. |
| dependency | [Affine realization](Yin_C_F0517_v1.md#statement) | Realization and weak and centered conclusions. |
| support | [The independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) | Entry model. |
| dependency | [Full determinant hypotheses](Yin_C_F0518_v1.md#strict) | Hypotheses on strict blocks and their scalar terms. |
| dependency | [One-site functions](Yin_C_F0520_v1.md#statement) | Finite span and growth comparison for one-site changes. |
| support | [Potential and test function problem](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Scope of the convergence modes. |
| dependency | [Word-chain realization](Yin_C_F0394_v1.md#planar) | Word chains and determinant-one auxiliary block. |
| dependency | [Invariant directions](Yin_C_F0520_v1.md#invisible) | Characterization and scalar free identity. |
| dependency | [The numerical logarithms and root moment criteria](Yin_C_F0519_v1.md#column) | Denominator formula and corresponding numerical tests. |
| dependency | [Finite and free identities](Yin_C_F0510_v1.md#comparison) | Factorization, free normalizations and finite Schur identity. |
| dependency | [Laplace product test](Yin_C_F0465_v1.md#modes) | Independent nonnegative sum tests for all positive moments. |
| dependency | [Row scaling argument](Yin_C_F0519_v1.md#upper) | Row normalization by positive diagonal singular logarithms. |
| dependency | [Bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Uniform bound on centered potential norms. |
| dependency | [One-site replacement argument](Yin_C_F0519_v1.md#lower) | Conditional estimate by deterministic replacement. |

### Decision ordinary-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:20 |
| status | proved |
| reason | Interpolation compares the two determinant families. Independent review confirmed the potential formula, the joint moment test and independent recentering in the invariant directions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary logarithms](#statement) | Rational realization, scalar offset, weak laws and vanishing criteria. |
| argument | [Two determinant comparisons](#ratio) | Full proof starting with the leading coefficient and the two flags. |
| support | [Polynomial tests](#polynomial) | Moment and invariant direction criteria including the product example. |
| support | [Projected truncation](#projection) | Relaxation on the diagonals including the numerical test. |
| support | [Disk norms](#moments) | Upper bounds on a regular disk and uniform conditional lower tests. |
| support | [Invisible directions](#remove) | Independent recentering, norm equivalence and the one-site example. |
| dependency | [Affine realization](Yin_C_F0517_v1.md#statement) | Realization and weak and centered conclusions. |
| support | [The independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) | Entry model. |
| dependency | [Full determinant hypotheses](Yin_C_F0518_v1.md#strict) | Hypotheses on strict blocks and their scalar terms. |
| dependency | [One-site functions](Yin_C_F0520_v1.md#statement) | Finite span and growth comparison for one-site changes. |
| support | [Potential and test function problem](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Scope of the convergence modes. |
| dependency | [Word-chain realization](Yin_C_F0394_v1.md#planar) | Word chains and determinant-one auxiliary block. |
| dependency | [Invariant directions](Yin_C_F0520_v1.md#invisible) | Characterization and scalar free identity. |
| dependency | [The numerical logarithms and root moment criteria](Yin_C_F0519_v1.md#column) | Denominator formula and corresponding numerical tests. |
| dependency | [Finite and free identities](Yin_C_F0510_v1.md#comparison) | Factorization, free normalizations and finite Schur identity. |
| dependency | [Laplace product test](Yin_C_F0465_v1.md#modes) | Independent nonnegative sum tests for all positive moments. |
| dependency | [Row scaling argument](Yin_C_F0519_v1.md#upper) | Row normalization by positive diagonal singular logarithms. |
| dependency | [Bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Uniform bound on centered potential norms. |
| dependency | [One-site replacement argument](Yin_C_F0519_v1.md#lower) | Conditional estimate by deterministic replacement. |
| review | [Independent review](../audits/reviews/Yin_R_F0525_v1.md#finding) | All results under the specified block assumptions, including the polynomial example and projected diagonal condition. |
