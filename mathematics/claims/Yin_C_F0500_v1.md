---
author: Yin
---

# Selecting fixed observation sets for a short list of algebraic directions

<a id="statement"></a>
## One observation set on each small disk

Use the [regular charts and polynomial degree convention](Yin_C_F0492_v1.md#statement).
Take any disk \(D\) with \(2D\) inside the chart on one branch.
Write \(g=n/(\log n)^A\) for fixed \(A>0\).
Fix an integer \(d\ge1\) and constants \(0<\eta<1,\ \xi>0,\ \lambda>0\) and
\[
                 0<\sigma<\lambda/(8(d^2+d+1)) .
\]
Use \(n\) vector functions \(Y_l\) and a list of \(N\le n^\sigma\) vector functions \(v_a\), all valued in \(\mathbb C^d\), of degree at most \(C n\) in the indicated sense, for fixed \(C\).
Use one set \(U\subseteq[n]\) of size at most \(n^\xi\) and arbitrary real \(t\).
For each leaf \(l\) take a sublist \(I_l\).
For each \(a\in I_l\) require fixed complex coefficients \(c_{lav}\) with
\[
         \sup_D\left|v_a(z)^{\mathsf T}
              \left(Y_l(z)-\sum_{v\in U} c_{lav}Y_v(z)\right)\right|
                                               \le e^{-t+g}.           \tag{1}
\]
These are the short lists in the [direction sampling result](Yin_C_F0499_v1.md#statement).
Its additional standard columns satisfy (1) as well when \(\sup_D\|Y_l\|\le e^g\).

Let \(\Omega\) consist of those points \(z\in D\) where some unit vector \(x\in\mathbb C^d\) satisfies the following condition at at least \(\eta n\) leaves \(l\).
There is a matrix \(H_l\) of \(d\) ordered columns from \(I_l\) with
\[
           H_l(z)\text{ invertible},\qquad
                       \|H_l(z)^{-1}x\|\le e^g .                        \tag{2}
\]
Use a deterministic square grid of disks \(D'\) of radius \(n^{-\lambda}\) times the radius of \(D\), and step one quarter of this new radius, keeping disks meeting \(D\).
Thus the count is \(O(n^{2\lambda})\) with bounded overlap.

For all large \(n\), on some of these disks one can fix the following data separately per disk.

* There is a set \(J\) of at least \(\eta n\) leaves and a space \(V\subseteq\mathbb C^J\) of dimension at most \(d N^d |U|\).
* There is a nonzero polynomial expression \(P\) with values in \(\mathbb C^d\), of degree \(O_d(C n)\), with the following property on the disk at all points of \(D\cap D'\) except on a subset of relative area at most \(n^{-\lambda/10}\) measured against \(D'\).
  We have \(P(z)\ne0\), and with \(y=P(z)/\|P(z)\|\),
\[
       \operatorname{dist}\left(
              (y^{\mathsf T} Y_l(z))_{l\in J},V\right)\le e^{-t+8g}.   \tag{3}
\]

The selected disks with their stated properties cover \(\Omega\) up to relative area \(O(n^{-\lambda/10})\) measured against \(D\).
The set \(J\) is chosen among leaves where (2) held at one common point of \(\Omega\), so a fixed restriction of eligible leaves may be used throughout.
Neither \(J\) nor \(V\) varies with the evaluation point on that disk.
This allows [partial scalar recovery](Yin_C_F0495_v1.md#statement) on each family and summation of their spaces.
The result is independent of any bound on the conditioning of the bases in (2).

<a id="oscillation"></a>
## A local estimate for arbitrary normed targets

For a nonzero function \(F\) with polynomial expression of degree \(k\) into any finite-dimensional normed space let \(u=\log\|F\|\).
It is subharmonic, by supporting linear functionals and the scalar submean inequality.
For \(0<r<1/100\) and radius \(R\) of \(D\), we claim
\[
 \frac1{|D|}\int_D
    \left(\sup_{|w-z|\le r R}u(w)-u(z)\right)d^2z
                                      \le C'(1+k)\sqrt r .             \tag{4}
\]
Here the constant is independent of \(F,D\) and the norm or dimension.
By the [arbitrary subdisk deficit](Yin_C_F0492_v1.md#deficit), after subtracting the supremum on \(2D\), \(u\le0\) has normalized absolute integral \(O(1+k)\) there.
Rescale \(D\) to the unit disk and set \(s=\sqrt r\).
For \(|z|\le3/2\) and \(|w-z|\le r\), the disk of radius \(s\) at \(w\) contains the disk of radius \(s-r\) at \(z\).
Submean and the sign give
\[
               u(w)\le (1-s)^2 (A_{s-r}u)(z),
\]
where \(A_a\) takes the mean over a disk of radius \(a\).
Choose a nonnegative fixed Lipschitz cutoff \(\phi\) equal to one on \(D\) and supported on \(\tfrac32 D\).
Integrating the upper bound minus \(u(z)\) against \(\phi\) bounds the desired integral by
\[
                     \int_{2D}u\big((1-s)^2 A_{s-r}\phi-\phi\big).
\]
The parenthesis is \(O(s)\) uniformly, proving (4).
Zeros may be ignored in these integrals.

Consequently, for any family of at most \(n^{\lambda/8}\) such functions of degrees \(O(n)\), after ignoring identically zero members, on all but \(O(n^{-\lambda/4})\) relative area of \(D\) we have
\[
             \log\|F(z)\|\ge
           \sup_{|w-z|\le 3 n^{-\lambda} R}\log\|F(w)\|-g               \tag{5}
\]
for every member simultaneously.
Indeed (4) and Markov give a total cost \(O(n^{-3\lambda/8}(\log n)^A)\).
Call such points regular for the family.
The sum of the areas of grid disks on which the nonregular points in \(D\) occupy more than \(n^{-\lambda/10}\) of the disk is \(O(n^{-3\lambda/20})|D|\), by bounded overlap.
For any remaining disk, at a regular point in \(D\cap D'\) every nonzero member is within a factor \(e^g\) of its supremum on that entire small disk.

<a id="formulas"></a>
## Comparing a fixed collection of inverse formulas

Let \(H\) range over all \(N^d\) ordered matrices from the list.
Take all matrices \(G\) with \(d\) rows, each row a chosen row of some \(\operatorname{adj}H\).
Use as possible \(P\) the columns of \(\operatorname{adj}G\).
For (5) take the family of all
\[
                 \det H,\qquad P,\qquad (\operatorname{adj}H) P .
\]
The count is at most \(C_d N^{d^2+d}\), which fits the bound by the choice of \(\sigma\), and degrees are \(O_d(C n)\).
If \(N<d\) the premise at a point is impossible and no disks are needed.

Keep each remaining grid disk with some regular \(z_*\in\Omega\), using this family.
There choose \(x,J\) and matrices \(H_l\) realizing (2).
Write \(B_l=H_l(z_*)^{-1}\).
Choose \(d\) rows of the stack of the \(B_l\), \(l\in J\), with largest absolute determinant and form \(B\) of these rows.
As in the [common inverse column argument](Yin_C_F0498_v1.md#direction), every row in the stack is a combination with coefficients of modulus at most one and \(\|Bx\|\le\sqrt d\,e^g\).
Some column \(w\) of \(B^{-1}\) has norm at least \(e^{-g}/d\).
It satisfies \(\|B_l w\|\le\sqrt d\) for all \(l\in J\).
Replace each chosen row of \(B\) by the corresponding row of \(\operatorname{adj} H_l\) to define \(G(z)\).
At \(z_*\) this just rescales the rows of \(B\) by nonzero factors.
The corresponding column \(P\) of \(\operatorname{adj}G\) is a nonzero scalar multiple of \(w\) there, so
\[
               \frac{\|(\operatorname{adj}H_l)P\|}
                    {|\det H_l|\,\|P\|}(z_*)
                                \le d^{3/2} e^g\qquad(l\in J).
\]
At every other regular point of \(D\cap D'\), both denominator factors remain nonzero.
By (5) the ratio is at most \(d^{3/2}e^{4g}\).
Thus the same \(H_l\) work with the new normalized \(y\), up to this bound.

<a id="space"></a>
## Grouping leaves by their chosen bases

Group \(J\) by the ordered list of indices in \(H_l\), using at most \(N^d\) groups.
On each group \(J_0\) use the span of the vectors
\[
                     (c_{lav})_{l\in J_0}
                       \quad(a\text{ in its basis},\ v\in U)
\]
and take their direct sum over the groups for \(V\).
The coefficient column \(H_l(z)^{-1} y\) is common on each group.
Multiplying (1) by its coordinates and summing therefore gives approximations to \(y^{\mathsf T}Y_l\) lying jointly in \(V\), with error at most \(d^2 e^{-t+5g}\) per leaf by Cauchy–Schwarz.
Taking the Euclidean norm over all leaves proves (3) for large \(n\).
The nonregular points and the discarded disks have the stated total area bound by (5).
This proves the covering assertion and the result.

## Current assessment

[Selected decision](#decision-bases-reviewed)

## Assessment history

### Decision bases-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:33 |
| status | open |
| reason | A local oscillation bound controls a short list of basis formulas on the same small disks, allowing the leaves to be fixed before evaluation. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Algebraic directions](#statement) | Fixed observation sets and subspaces on a controlled cover. |
| argument | [Subdisk comparison](#oscillation) | Proof beginning with the averaged upper oscillation for arbitrary target norms. |
| support | [Inverse formulas](#formulas) | Common inverse column expressed using adjugates. |
| support | [Fixed subspaces](#space) | Group coefficients, dimensions and losses. |
| dependency | [Regular charts and polynomial degree convention](Yin_C_F0492_v1.md#statement) | Regular charts and degrees. |
| dependency | [Direction sampling result](Yin_C_F0499_v1.md#statement) | Intended source of short lists. |
| dependency | [Partial scalar recovery](Yin_C_F0495_v1.md#statement) | Subsequent use only. |
| dependency | [Arbitrary subdisk deficit](Yin_C_F0492_v1.md#deficit) | Uniform mean deficit on a subdisk. |
| dependency | [Common inverse column argument](Yin_C_F0498_v1.md#direction) | Inverse column method. |

### Decision bases-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:37 |
| status | proved |
| reason | The same estimates hold for all the required adjugate formulas on the retained disks. Independent inspection verified the covering and the grouped coefficient spaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Algebraic directions](#statement) | Fixed observation sets and subspaces on a controlled cover. |
| argument | [Subdisk comparison](#oscillation) | Proof beginning with the averaged upper oscillation for arbitrary target norms. |
| support | [Inverse formulas](#formulas) | Common inverse column expressed using adjugates. |
| support | [Fixed subspaces](#space) | Group coefficients, dimensions and losses. |
| dependency | [Regular charts and polynomial degree convention](Yin_C_F0492_v1.md#statement) | Regular charts and degrees. |
| dependency | [Direction sampling result](Yin_C_F0499_v1.md#statement) | Intended source of short lists. |
| dependency | [Partial scalar recovery](Yin_C_F0495_v1.md#statement) | Subsequent use only. |
| dependency | [Arbitrary subdisk deficit](Yin_C_F0492_v1.md#deficit) | Uniform mean deficit on a subdisk. |
| dependency | [Common inverse column argument](Yin_C_F0498_v1.md#direction) | Inverse column method. |
| review | [Independent review](../audits/reviews/Yin_R_F0504_v1.md#finding) | Full deterministic argument, including arbitrary heights, stable bases and the fixed subspace. |
