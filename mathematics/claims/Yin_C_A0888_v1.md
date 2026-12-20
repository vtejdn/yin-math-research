---
author: Yin
---

# Initial order and constant of the logarithm under free unitary perturbations

At positive times the kernel is the free kernel in dimension.
At the original tuple the dimension may be larger.
The difference by itself is insufficient to identify the leading logarithm in time.
A finite sequence of coefficient matrices gives the order and a single injective column gives the remaining constant.
When the two kernel dimensions agree the constant is exactly the original omitted-zero logarithm.

## Statement

### A finite order calculation

Take the analytic models \(U_i(z)\) of [C887](Yin_C_A0887_v1.md#statement), all Brownian or all angular, in separate factors free from any initial unitaries \(v_i\) in a tracial von Neumann algebra with a faithful normal tracial state.
For a fixed \(m\)-by-\(n\) complex matrix \(A\) of Laurent polynomials in \(d\) noncommuting letters put
\[
             L(z)=A(U_1(z)v_1,\ldots,U_d(z)v_d).
\]
Use inverses for negative letters even when \(z\) is nonreal.
Write \(\beta\) for the kernel dimension at free Haar generators, \(\nu_0=\nu(L(0))\), and use summed traces.
Use the truncated Taylor nullities \(b_j\), \(b_0=0\), increments \(d_j=b_j-b_{j-1}\), \(j\ge1\), and columns \(C_{\alpha,\lambda}\) of [C886](Yin_C_A0886_v1.md#a-finite-construction) for \(L\).

For an affine pencil put \(N=2^{n-1}\).
For general \(A\) put \(N=2^{n'-1}\) using the input width \(n'\) of any fixed affine suffix linearization as in [C885](Yin_C_A0885_v1.md#consequences-for-matrices).
There is a radius \(r_0>0\) independent of the initial marks such that for \(0<|z|\le r_0\) the nullity is \(\beta\) and \(P(L(z))\) is finite.
One has
\[
 \begin{split}
       &d_1=\nu_0\ge d_2\ge\cdots\ge d_{N+1}=\beta,
                            \qquad d_j=\beta\quad(j>N),\\
       &J=\sup_{j\ge0}(b_j-j\beta)=b_N-N\beta,\qquad
                   \nu_0-\beta\le J\le N(\nu_0-\beta).               \tag{1}
 \end{split}
\]
For \(C=C_{N+1/2,1}\), a bounded injective column obtained using coefficients through order \(N\),
\[
 \begin{split}
       \lim_{z\to0}\frac{P(L(z))}{\log|z|}&=J,\\
       \lim_{z\to0}\big(P(L(z))-J\log|z|\big)&=P(C)
                                                   \in[-\infty,\infty). \tag{2}
 \end{split}
\]
The Riesz measure of the potential with generic kernel subtracted has mass exactly \(J\) at zero, even when \(P(C)=-\infty\).
In Brownian time \(t>0\), (2) holds for the actual one-time evaluations with \(\log|z|\) replaced by \(\tfrac12\log t\).
For the angular path on the positive ray use \(\log h\).

For any collection of initial tracial unitary tuples, with \(A\) and the model fixed, the following uniform bounds are equivalent:
\[
       \inf_v P(C(v))>-\infty,\qquad
       \inf_{v,\ 0<|z|\le r_0}
           \{P(L_v(z))-J(v)\log|z|\}>-\infty .                       \tag{3}
\]
One may restrict the second test to positive real parameters.

### Matched kernels

If \(\nu_0=\beta\) then \(J=0\) and
\[
                            P(C)=P(L(0)).                           \tag{4}
\]
For any collection of tuples all satisfying this matching hypothesis, assume \(P(L_v(0))\) finite at each tuple.
Then uniform convergence to the initial value along the positive ray is equivalent to uniform logarithmic integrability on the punctured spectrum:
\[
 \begin{split}
    \lim_{h\downarrow0}\sup_v|P(L_v(h))-P(L_v(0))|=0\\
     \Longleftrightarrow\qquad
    \lim_{\delta\downarrow0}\sup_v
          \int_{(0,\delta)}|\log s|\,d\mu_{L_v(0)}(s)=0.              \tag{5}
 \end{split}
\]
Here \(\mu\) denotes the input singular measure.
If the right side holds, convergence in (5) is uniform also in the approach angle.

The coefficient of the logarithm in (2) can depend on higher orders.
For \(A(x)=\left(\begin{smallmatrix}x-I&I\\0&x-I\end{smallmatrix}\right)\) at \(v=I\) one has \(\beta=0,\ \nu_0=1,\ J=2\).
Replacing \(A\) by \(\operatorname{diag}(x-I,I)\) gives the same two nullities and \(J=1\).

## Argument

### Comparing two regularizations

Shrink \(r_0\le1/2\) so (1) of C887 holds and the analytic variables and their inverses are uniformly bounded on a larger disk.
These bounds are uniform in the initial marks by the product construction and \(\|v_i^{\pm1}\|=1\).
Use [C884](Yin_C_A0884_v1.md#decision-reviewed-dual-power-estimate) at each nonzero \(z\) on this disk.
The bounded dual norm there can be taken to be \(C'/|z|\).
For a word matrix apply the same suffix elimination as in C885.
The diagonal occurrences in the added triangular block are now units with both norms uniformly bounded.
The same comparison through two bounded multipliers and their inverses therefore gives
\[
       \nu(L(z))=\beta,\qquad
       \mu_{L(z)}((0,s])\le C_A |z|^{-1} s^{1/N}.                    \tag{6}
\]
For the rank identity compare the same affine pencil after linearization at free Haar generators.
The initial rank cannot exceed that one by the coefficient projection bound of [C883](Yin_C_A0883_v1.md#dimension-difference), using the same elimination there.
The zero pencil is immediate.

Integration as in [C884](Yin_C_A0884_v1.md#integration-and-the-two-inverse-squares) gives finiteness of \(P\) and
\[
  0\le F_{h^\alpha}(L(z))-\beta\alpha\log h-P(L(z))
                         \le C_A h^{\alpha/N-1},
                          \qquad h=|z|,\quad \alpha>0.              \tag{7}
\]
The constants are independent of the tuple and of \(\alpha\).
Fix any \(\alpha>N\).
The right side tends to zero, so by the [truncated slopes of C832](Yin_C_A0832_v1.md#all-finite-orders) on the real ray, the limit of \(P(L(h))/\log h\) equals
\[
            b(\alpha)-\alpha\beta,\qquad
            b(\alpha)=b_k+(\alpha-k)d_{k+1},
                         \quad k=\lfloor\alpha\rfloor .
\]
This is the same limit for **every** \(\alpha>N\), forcing every slope \(d_j-\beta\) with \(j>N\) to vanish.
The other slopes are nonnegative by the decreasing increments in C832.
This proves (1).

Set \(\alpha=N+1/2\).
Equations (7) and (2) of [C886](Yin_C_A0886_v1.md#statement) give the constant in (2).
For the ratio through every direction, use the actual divided column \(C(z)\) in the proof of C886.
It has
\[
 \begin{split}
      P(C(z))&=F_{h^\alpha}(L(z))-b(\alpha)\log h,\\
       |C(z)|&\ge h^\alpha I,\qquad
             \|C(z)-C\|\le C_A h^{1/2} .                            \tag{8}
 \end{split}
\]
The last norm bound is uniform in \(v\).
Indeed the Taylor coefficient bounds of \(L\) on a fixed larger disk are uniform by the Cauchy formula.
Each division replaces a coefficient \(B_{j,l}\) by
\(B_{j,l}(I-p_j)+B_{j,l+1}p_j\), using projections of norm at most one.
The fixed finite number of steps therefore retains uniform bounds on a smaller disk.
The lower blocks in C886 are products of contractions for \(h\le1\).
These same facts bound \(\|C\|\) uniformly.

Since \(C\) is injective, the quantity \(M(h)\) in (4) of C886 for \(\theta=1/2\) satisfies \(M(h)/\log h\to0\).
Indeed the negative part divided by \(|\log h|\) is bounded by \(1/2\) and tends pointwise to zero away from the zero atom, which is absent.
The positive part is bounded before division.
Consequently \(P(C(z))/\log h\to0\) uniformly in the angle by (4) there.
Equations (7)–(8) give both limits in (2).
By [C852](Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve) the generic kernel subtracted potential is subharmonic since it is finite off the origin on this disk.
Its mass at zero is the limit of the circular mean divided by \(\log h\).
The uniform angular ratio just proved gives \(J\).
The transfer to real Brownian time uses only the individual time laws of C887.

For (3) apply the lower bound (4) of C886 to (8), using \(M(h)\ge P(C)\), with uniform constants.
Subtract the bounded error in (7).
This proves sufficiency.
Necessity follows for each tuple from the second limit of (2) even if only real parameters are tested.

### No change in nullity

Suppose now that \(\nu_0=\beta\).
Use the increasing singular quantiles \(v_z(u)\) of \(L(z)\) on \((0,n)\), writing \(v_0(u)\) at the initial tuple.
The parameter \(u\) is a trace coordinate.
We have \(|v_z-v_0|\le C_A h\) by the quantile bound in C886 and the norm expansion.
On \((\beta,n)\) the quantiles are positive almost everywhere.
On \((0,\beta)\) they vanish almost everywhere at both endpoints.
Taking \(\alpha=N+1/2\) in (7), the regularized quantity with the kernel removed is therefore
\[
                \int_\beta^n \log\sqrt{v_z(u)^2+h^{2\alpha}}\,du .
\]
For a constant \(C'_A\) and \(w=\max(v_0,h)\), the integrand lies between
\(\alpha\log w-C'_A\) and \(\log w+C'_A\).
This follows from the two cases in the [singular quantile proof of C886](Yin_C_A0886_v1.md#singular-quantiles-at-a-lower-cutoff), since the regularized quantile is at least \(h^\alpha\) and differs from \(v_0\) by at most \((C_A+1)h\).
It tends to \(\log v_0\) almost everywhere on this interval.
For finite \(P(L(0))\) use dominated convergence as in C886.
For a divergent logarithm the integrated upper bound tends to \(-\infty\).
Together with (7) and \(J=0\), this proves (4).

If the right side of (5) holds, the two inequalities just proved control the contribution on \(0<v_0<\delta\) in absolute value by a constant times the integral of \(1+|\log v_0|\) there.
The measure of this set tends uniformly to zero as well.
On \(v_0\ge\delta\) convergence is uniform in the tuple and angle by the norm bound.
This proves sufficiency.

### Necessity of uniform integrability

Suppose the left side in (5) holds and the right side fails.
There is a sequence of initial tuples with a fixed positive lower bound on the tail integrals at some \(\delta_l\downarrow0\).
Their initial logarithms are uniformly bounded below by the uniform convergence and the lower bound for any fixed sufficiently small \(h>0\) from (6), integrating the tail capped at \(n\).
Pass to a subsequence with convergent joint star moments of the initial marks by diagonal compactness of bounded scalar sequences.
The limit is a tracial unitary tuple in a faithful normal tracial representation by [the GNS argument of C844](Yin_C_A0844_v1.md#which-germs-occur).
The uniform bounds for the generators follow here from the unitary relations.

At zero, singular measures converge weakly by moments and common bounded support.
Their limit has atom at zero at least \(\beta\) by the closed-set inequality.
The negative logarithmic integrals off zero are uniformly bounded since the positive parts are uniformly bounded.
Thus the masses in \((0,s)\) are uniformly \(O(1/|\log s|)\) for small \(s\).
The open-set inequality on \([0,s)\) in the nonnegative half-line gives at most \(\beta\) for the limiting atom.
So the new tuple is also matched.

At any fixed sufficiently small real \(h>0\), the perturbed moments converge to those for the new tuple, since the free product mixed moments follow recursively by centering alternating blocks.
Their singular laws have the same kernel mass and uniform power bound (6), giving convergence of \(P(L_v(h))\) by integration or uniform approximation by the regularized values in (7).
For the latter method use the same estimate with an independent regularizer \(\epsilon\), namely \(C_A h^{-1}\epsilon^{1/N}\).
The limit at each fixed \(h\) is at least the uniform lower bound for the initial logarithms minus their uniform perturbation error.
Sending \(h\) to zero shows first that the logarithm at the new tuple is finite by (4).
The difference between its initial logarithm and those of the sequence is now controlled by the uniform perturbation error, the difference at fixed \(h\), and the individual perturbation error at the new tuple.
First let the sequence index tend to infinity, then send \(h\) to zero.
Thus the initial logarithms converge as well.
Weak convergence with matched zero mass and convergence of the finite logarithms imply uniform logarithmic integrability along this subsequence.
Indeed the integrals of \(\min(\log^-(s),R)\) away from zero converge by assigning value \(R\) at zero and subtracting the identical atom contribution.
Subtract them from the converging negative logarithmic integrals and let \(R\) increase.
This controls the integrals on \(0<s<e^{-2R}\) by twice the excess over the cutoff.
The finitely many early terms have the same tail property individually.
This contradicts the choice of sequence, proving (5).

### A double zero

In the two examples the free Haar coordinate minus the identity has zero kernel and at the initial mark the nullity is one.
In the first case swap the columns and use bounded triangular elimination to obtain \(\operatorname{diag}(I,-(U(z)-I)^2)\).
The same elimination works modulo each \(z^j\), with unit triangular multipliers and an input permutation, hence preserves the truncated nullities.
The first coefficient of \(U(z)-I\) is \(i H\) for a diffuse semicircular or uniform variable \(H\).
It is injective.
Thus the square vanishes to order two and its order two coefficient is injective.
In a truncated kernel the earliest coefficient before the final two positions must vanish by this injectivity, and the final two are free when present.
It follows that \(b_j=\min(j,2)\).
In the diagonal example the same reasoning gives \(b_j=\min(j,1)\).
This proves the two claims about \(J\).

## Current assessment

[Selected decision](#decision-reviewed-initial-expansion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:02 |
| status | open |
| reason | Check the finite stabilization index, all-direction residual and both uniform tests for the two analytic models. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every fixed Laurent matrix, arbitrary starting unitaries, the generic rank and logarithmic coefficient, the residual column, Riesz mass, matched case and tests uniform over a family. |
| argument | [Argument](#argument) | Power tail and jets at two scales, the divided column estimate, limiting tracial laws, angle uniformity, weak convergence off zero and the two examples. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Entire models, law on the real axis and punctured complex dual bound. |
| dependency | [C884](Yin_C_A0884_v1.md#decision-reviewed-dual-power-estimate) | Affine tail and integrated regularization estimates. |
| dependency | [C885](Yin_C_A0885_v1.md#consequences-for-matrices) | Suffix elimination and comparison of tails, applied to bounded units with uniform inverse bounds. |
| dependency | [C883](Yin_C_A0883_v1.md#dimension-difference) | Upper bound on the initial rank. |
| dependency | [C832](Yin_C_A0832_v1.md#all-finite-orders) | Finite order slopes and decreasing increments. |
| dependency | [C886](Yin_C_A0886_v1.md#decision-reviewed-jet-constant) | Full constant, ordered projections, bounds on the divided column and quantile comparison. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Generic potential and Riesz atom by the circular mean. |
| dependency | [C844](Yin_C_A0844_v1.md#which-germs-occur) | Tracial realization of subsequential limits of marked laws. |

### Decision reviewed-initial-expansion

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:07 |
| status | proved |
| reason | The dual norm and the finite-scale rank slopes force stabilization. The divided column gives the exact remaining constant including negative infinity. Equality with the original omitted logarithm and the uniform integrability characterization use matched kernel dimensions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every fixed Laurent matrix, arbitrary starting unitaries, the generic rank and logarithmic coefficient, the residual column, Riesz mass, matched case and tests uniform over a family. |
| argument | [Argument](#argument) | Power tail and jets at two scales, the divided column estimate, limiting tracial laws, angle uniformity, weak convergence off zero and the two examples. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Entire models, law on the real axis and punctured complex dual bound. |
| dependency | [C884](Yin_C_A0884_v1.md#decision-reviewed-dual-power-estimate) | Affine tail and integrated regularization estimates. |
| dependency | [C885](Yin_C_A0885_v1.md#consequences-for-matrices) | Suffix elimination and comparison of tails, applied to bounded units with uniform inverse bounds. |
| dependency | [C883](Yin_C_A0883_v1.md#dimension-difference) | Upper bound on the initial rank. |
| dependency | [C832](Yin_C_A0832_v1.md#all-finite-orders) | Finite order slopes and decreasing increments. |
| dependency | [C886](Yin_C_A0886_v1.md#decision-reviewed-jet-constant) | Full constant, ordered projections, bounds on the divided column and quantile comparison. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Generic potential and Riesz atom by the circular mean. |
| dependency | [C844](Yin_C_A0844_v1.md#which-germs-occur) | Tracial realization of subsequential limits of marked laws. |
| review | [R845](../audits/reviews/Yin_R_A0845_v1.md#finding) | Independent full check of both paths, the operator-norm estimates, the two limit orders, any initial nullity in (1) through (3), the matched family in (4) and (5), and the S35 interpretation. |
