---
author: Yin
---
# Singular value quantiles as monomials and as quotients of polynomial norms

Consider a polynomial family of operators and vary its complex scalar coefficients.
Away from a closed set of trace levels determined by the matrix ranks, each singular value quantile is comparable to a monomial after blowups.
Even in the original coordinates it is comparable to a quotient of two maxima of polynomial magnitudes.
At an excluded level the same matrix ranks and the same individual laws can allow a continuum of decay exponents for one fixed matrix.

I developed this use of [C1157](Yin_C_A1157_v1.md#statement) for Yin on 21 December 2026 UTC to study the rank lattices in [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract) and the distinction from the logarithmic integral in [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

### Trace levels determined by ranks on curves

Let \(R\) be a unital complex star algebra represented by affiliated operators in a finite von Neumann algebra with a faithful normal tracial state.
Use summed traces on matrices and denote trace rank by \(r\).
Take an \(m\)-by-\(n\) polynomial matrix \(Z(z)\) over \(R\) in \(p\) commuting scalar variables, with \(m,n,p\ge1\).
Write \(\sigma_z\) for the singular value measure of mass \(n\), including zeros.
For \(0<\delta<n\) use the increasing quantile
\[
             Q_\delta(z)=\inf\{s\ge0:\sigma_z([0,s])\ge\delta\}.
\]

For each polynomial curve \(z=x(T)\) over \(\mathbb C\), write \(Z(x(T))=\sum_j A_j T^j\) and put
\[
   B_l(x)=(A_{i-j})_{0\le i,j<l},\qquad r(B_0)=0,
   \qquad
   \mathcal B=\overline{\{n-r(B_l(x))+r(B_{l-1}(x)):l\ge1,\ x\}} .  \tag{1}
\]
Missing coefficients are zero.
The set \(\mathcal B\) equals the closure of the numbers \(n-\mu_{r,Z,\alpha}([0,t])\) at all nonnegative real semivaluations on complex polynomials trivial on nonzero constants and all \(t\ge0\), using [C1151](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point).
It contains the generic nullity \(\beta=n-r_{\mathbb C(z)}(Z)\), with the greatest extension to the rational function field.
If \(r\) takes values in \(h^{-1}\mathbb Z\), \(h\) a positive integer, so does \(\mathcal B\).

Suppose
\[
                              \delta\notin\mathcal B .
\]
When \(\delta<\beta\) one has \(Q_\delta=0\) everywhere.
The following conclusions concern \(\delta>\beta\).

### Local monomials and polynomials in the original parameters

For every compact set of parameters, on an open neighborhood \(U\) of it there is a proper modification \(\pi\) obtained by smooth blowups, with a finite cover of \(\pi^{-1}(U)\) by coordinate neighborhoods in the ambient smooth variety, on which
\[
               Q_\delta(\pi(y))\asymp \prod_{j=1}^p |y_j|^{a_j},
                       \qquad a_j\in\mathbb Z_{\ge0}.              \tag{2}
\]
Use \(0^0=1\).
The comparison is by two fixed positive constants, including on the coordinate divisors.
Exponents can depend on the neighborhood.

There are also two nonempty finite families of nonzero complex polynomials \(P_i,H_j\) such that on \(U\)
\[
                     Q_\delta(z)\asymp
                       \frac{\max_i|P_i(z)|}{\max_j|H_j(z)|}.       \tag{3}
\]
At points where the denominator vanishes use the upper limit from the open set where it is nonzero.
The polynomials, charts and exponents can be kept for any other affiliated realization inducing the same ranks, allowing the two comparison constants to change.

For a marked group \(G\) satisfying \(D(G)\), the nonnegative omitted-zero integral logarithmic determinant bound, and an integer word matrix polynomial, one can take **integer polynomials** in (3).
The same formulas (2)–(3) with the same constants hold for all marked groups \(H\) satisfying \(D(H)\) in some neighborhood of \(G\), with no common rank denominator assumed for the neighbors.
For \(\delta<\beta\) the zero conclusion also persists there on \(U\).
In particular these conclusions apply near a group with integral ranks at every noninteger trace level.

### Volume and local integrability

In (2) one may take
\[
              |\operatorname{Jac}_{\mathbb C}\pi(y)|
                          \asymp\prod_j |y_j|^{b_j},
                           \qquad b_j\in\mathbb Z_{\ge0}.
\]
Fix a parameter \(z_0\).
Use finitely many charts centered over it, covering the fiber.
If \(Q_\delta(z_0)>0\), the quantile is bounded below by a positive constant near \(z_0\).
If \(Q_\delta(z_0)=0\), set
\[
  \lambda=\min_{\text{charts},\,a_j>0}\frac{2(b_j+1)}{a_j},
 \qquad
  l=\max_{\text{charts}}\#\{j:a_j>0,\ 2(b_j+1)=\lambda a_j\}.
\]
For every sufficiently small open ball \(V\) about \(z_0\), with ordinary real \(2p\)-dimensional volume,
\[
   \left|\{z\in V:Q_\delta(z)<s\}\right|
                \asymp s^\lambda(1+|\log s|)^{l-1}
                           \qquad(s\downarrow0).                   \tag{4}
\]
The constants may depend on \(V\).
Thus the critical exponent for local integrability of \(Q_\delta^{-q}\) is the positive rational number \(\lambda\), with divergence at equality.
This is a statement about one quantile as a function of the parameters.
It gives no estimate on the integral over trace levels approaching \(\mathcal B\).

### An excluded integer level

Even for a fixed three-by-three linear matrix over a commutative polynomial algebra with two bounded selfadjoint generators, all ranks integral and both marginal distributions fixed, the exponent
\[
                    \frac{\log Q_1(z)}{\log|z|}
\]
can converge to any prescribed number in \((1,2)\) or have cluster set \([1,2]\) as \(0<|z|\rightarrow0\).
The ranks of all matrices over the algebra are identical in these examples.

## Argument

### Reading the trace levels from curves

Write \(\mu_\alpha=\mu_{r,Z,\alpha}\).
For a polynomial curve the [one-variable formula of C1151](Yin_C_A1151_v1.md#realizing-the-parameters-and-a-single-variable) at order one gives
\[
                 \mu_\alpha([0,l-1])=r(B_l)-r(B_{l-1}).
\]
Here \(\alpha\) is induced by evaluation on that curve.
Conversely take any \(\alpha,t\) in the statement.
At any desired accuracy use [C1155 (1)](Yin_C_A1155_v1.md#a-distribution-on-cuts) and transfer the corresponding finite polynomial spaces and their order comparisons to one power series curve over a residue field \(L\) as in C1155.
Choose a nonnegative real threshold selecting the same initial part of the finitely many basis differences.
The mass through it for this curve differs from the original mass by at most the width in C1155.
After extending the constants to \(L\), truncate the curve above the threshold and use the same one-variable formula with \(r_L\), taking \(l\) the next strictly larger integer.
Truncation preserves the ranks at heights in a right neighborhood of the threshold by C1151.
The residue field in this transfer is algebraically closed.

The two finite ranks over \(L\) can be approached simultaneously with complex curve coefficients.
Indeed use [C1152 (2)](Yin_C_A1152_v1.md#passing-to-an-ultraproduct-of-residue-fields) on their block sum and on each separately, on the complex zero set of the equations true at the coefficient tuple.
It is enough to approach the two ranks simultaneously to arbitrary accuracy, which already follows by taking the supremum for the sum.
This proves the closure assertion.
The generic nullity follows by taking the trivial valuation on the rational function field.
It is a lower bound for all specialized nullities by C1152 (2), proving the claim below \(\beta\).

### Quantile comparison

Set \(g=\operatorname{dist}(\delta,\mathcal B\cup\{0,n\})>0\).
For a real parameter \(\alpha\) use the image of \(\mu_\alpha\) under \(u\mapsto e^{-u}\), including \(e^{-\infty}=0\).
Both strict and weak initial masses on the magnitude axis are at distance at least \(g\) from \(\delta\), by (1) and passage to limits.
Thus replacing the distribution of orders by a finite table of uniform error less than \(g/4\) on cuts gives **the same** \(\delta\)-quantile on the magnitude axis.
This follows by comparing which initial masses are at least \(\delta\).

Take the finite lists in [C1157](Yin_C_A1157_v1.md#two-kinds-of-data) at error \(g/4\), including also the polynomial list of such a table.
For the group assertion use its integer and word tests and require agreement with \(G\) on the indicated words.
Use the actual representation at \(L=1\) and a bounded region of complex parameters.
Whenever at some \(z,\alpha\) the listed log magnitudes and orders differ by at most a fixed \(b\ge b_0\) after clipping as in C1157 (1) at a threshold \(t\), the two inequalities of C1157 hold there.
In particular if \(Q>0\) is the magnitude quantile of \(\mu_\alpha\) and the comparisons hold at all thresholds, then
\[
                     e^{-Cb}Q\le Q_\delta(z)\le e^{Cb}Q.            \tag{5}
\]
Indeed at \(t=-\log Q\) the order mass through \(t\) is at least \(n-\delta+g\).
For \(t<-\log Q\) it is at most \(n-\delta-g\).
Apply the first comparison at \(-\log Q\) and the reverse one at \(t-Cb\), then take \(t\) up to \(-\log Q\).
When \(Q=0\), the second argument at every finite threshold gives \(Q_\delta(z)=0\).
If \(\delta<\beta\), compare with the trivial orders at the same evaluated complex tuple, taking \(b\) sufficiently large for that tuple.
The word set is independent of \(b\), giving the zero conclusion for the nearby groups as well.

### Monomials on a modification

Assume now \(\delta>\beta\).
Discard identically zero polynomial tests, remembering their answers, and include \(1\).
Write the remaining list as \(f_1,\ldots,f_N\).
Use [Włodarczyk, Theorem 1.0.1](../audits/literature/Wlo05/readme.md#yin) to principalize the product of the principal ideals \((f_i)\) and the two-generator ideals \((f_i,f_j)\) on affine \(p\)-space.
Locally on the resulting smooth variety each factor of this product is principal.
Indeed for ideals with product \((a)\ne0\) in a local domain, write \(a\) as a sum of products.
After division by \(a\) some summand is a unit.
Thus \(a\) is generated up to a unit by a product of one element from each ideal.
Varying each factor in turn and cancelling shows it generates its own ideal.

The total product is a monomial ideal with one generator in local parameters for the normal crossings divisor.
Since each parameter generates a prime ideal, each \(f_i\circ\pi\) is a monomial times a unit.
The complex Jacobian has the same form by the successive blowup charts.
In adapted coordinates the blowup of a coordinate center of codimension \(c\) has determinant a unit times the exceptional coordinate to power \(c-1\).
The centers have normal crossings with the previous exceptional divisors, so the assertion follows by multiplication.
Choose small complex coordinate polydiscs with coordinates of modulus less than one and the finitely many unit factors bounded above and away from zero.
Properness gives a finite such cover over a neighborhood \(U\) of the compact set, which we can take bounded.
We can also take all chart images bounded.
For the local assertion at a single point take charts centered on the fiber and shrink \(U\), since a proper map takes closed sets to closed sets.

On one chart let \(M\) be the matrix of nonnegative integer exponents of the \(f_i\circ\pi\).
The rows of \(M\) are pairwise comparable coordinatewise.
Indeed one of two generators of a principal ideal in a local ring must generate it, so one of the corresponding functions divides the other.
For any strictly positive weight vector \(w\in\mathbb R^p\), use the order on the completed local ring given by least monomial weight.
It is multiplicative by multiplication of the lowest weight polynomials, which have only finitely many terms.
The induced semivaluation on the original polynomials has no nonzero polynomial of infinite order, since the map is birational and the completion of the smooth local ring is injective.
Its values on the list are \(Mw\).
Its mass at infinity is exactly \(\beta\) by [C1151 (2)](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point).

The outcome of every table comparison is independent of \(w>0\).
Thus the magnitude quantile is positive and equals
\[
                            \exp(-h M w)                           \tag{6}
\]
for a fixed integral row \(h\) taking a difference of two entries on the list.
Here we include in the comparisons all products needed to order the finitely many candidate positions from the table before principalization.
Since \(h M w\ge0\) for every \(w>0\), the vector \(a=hM\) is nonnegative.

For a point with all coordinates nonzero put \(w_j=-\log|y_j|\).
The order and log magnitude data differ by a bounded amount by the unit bounds.
Thus (5) gives (2).
For zero coordinates replace their weights by a common number \(s\) tending to infinity.
At every fixed threshold, after clipping as in C1157, each comparison of data holds for all large \(s\), with the same \(b\).
In fact the test either has an unchanged monomial value or tends to zero in magnitude and vanishes at the point.
If \(a\) vanishes in all those coordinates, (6) is unchanged and the two threshold arguments in (5) still apply, one threshold at a time.
Otherwise (6) tends to zero, and at every fixed threshold the model order mass is eventually at most \(n-\delta-g\).
The reverse bound in C1157 forces \(Q_\delta(\pi(y))=0\).
This proves (2) also on the divisor.

### Removing the coordinates of the modification

Each chart gives a cone \(D=M\mathbb R_{\ge0}^p\) in \(\mathbb R^N\) and a linear form \(h\) on it from (6).
These forms agree on overlaps.
Indeed express a common \(x\) as \(Mw\) and \(M'w'\) with nonnegative weights.
Use strictly positive weights \(s w+\mathbf 1\) and \(s w'+\mathbf 1\) in the two charts.
Their orders on the list differ by a bounded amount independent of \(s\).
Apply (1) of C1157 to these two valued parameters.
The same quantile argument as in (5) bounds the difference of the two log quantiles independently of \(s\).
Divide by \(s\) and let \(s\rightarrow\infty\).

The resulting function on the finite union of cones extends to a maximum of minima of integral linear forms on the whole space.
Here are details.
By eliminating variables in the system \(x=Mw,\ w\ge0\), each cone \(D\) is defined by finitely many integral linear inequalities \(v(x)\le0\).
Elimination just compares each lower bound with each upper bound for the eliminated variable, then clears positive denominators.
Put \(d_D(x)=\max(0,\max_v v(x))\), interpreted as zero if there are no inequalities.
For any two pieces \((D,h),(D',h')\),
\[
                       (h-h')x\le K d_D(x)\qquad(x\in D')
\]
for a common large integer \(K\).
In fact the left side is bounded above where \(x\in D'\) and \(d_D(x)\le1\).
If unbounded there, the projection of this finite linear system to \(t=(h-h')x\) would admit arbitrarily large positive \(t\).
Eliminate the \(x\)'s as above, keeping \(t\).
The system with all constant right sides set to zero has the same projected left sides, since the elimination uses only nonnegative linear combinations and retains constant rows.
There can be no positive coefficient of \(t\) bounding it from above.
Thus \(t=1\) is feasible in the homogeneous system, contradicting agreement on \(D\cap D'\).
Rescaling gives the inequality when \(d_D(x)>0\), and agreement gives it when \(d_D(x)=0\).

Consequently
\[
                  H(x)=\max_{(D,h)}\big(hx-K d_D(x)\big)
\]
is an extension of the specified form and is Lipschitz.
Away from all test zeros, \(x_i=-\log|f_i(z)|\) differs from a chart vector \(Mw\) by a bounded amount, using any positive weights for coordinates not entering a monomial.
Thus \(Q_\delta(z)\asymp e^{-H(x)}\).
Exponentiating a negative minimum of integral forms gives a maximum of Laurent monomial magnitudes in the \(f_i\).
A minimum of positive numbers \(u_1,\ldots,u_s\) is their product divided by the maximum of the products omitting a single factor.
Products of maxima are maxima of products.
Clear all negative powers by common monomials, giving the ratio in (3).
One may multiply numerator and denominator by the product of all tests so the quotient is used directly only off their zeros.

To extend the comparison from this open set, use properness to take a convergent subsequence of lifts of any sequence approaching the point.
In a chart about the limiting lift, (2) compares with a continuous monomial up to fixed constants.
It gives the required upper bound on the upper limit.
Conversely approach any lift in its chart by points off the divisors to get the lower bound.
This proves (3).
Only products of tests were used, so integer coefficients remain available for groups.
The charts and tests use just the rank and the fixed matrix.
For another realization the same lists in C1157 work since they were chosen from the order tables alone.
The word condition in the group case is the fixed one in C1157, applied with the valued data of \(G\) when the represented data come from \(H\).

### The volume calculation

The quantile is measurable.
The represented matrix varies continuously in measure by the sum estimates for fixed coefficients in [C1146](Yin_C_A1146_v1.md#tail-comparisons-and-quadratic-observation).
The same estimates in both directions give weak continuity of its singular value law, whence measurability by testing at rational thresholds.

The change of variables is the ordinary one on a log resolution, as in [Mustaţă, Theorems 1.1–1.2](../audits/literature/Mus12/readme.md#yin) for the corresponding calculation with ideals.
Outside proper algebraic subsets of measure zero the modification is an isomorphism.
Pull back real volume with the **square** of the complex Jacobian magnitude.
For the upper bound cover the preimage by the finitely many centered charts, bounding each contribution on its whole small polydisc.
For the lower bound one may use any still smaller polydisc about a chosen center with image inside \(V\).
If the quantile is positive at \(z_0\) all \(a_j\) in the centered charts vanish by (2), giving the local lower bound.
Otherwise each such chart has some \(a_j>0\).

Write the \(j\)-th radial coordinate in a polydisc of radii \(R_j\) as \(R_j e^{-t_j}\).
The volume calculation in each chart reduces, up to multiplicative constants, to
\[
   \int_{\substack{t_j\ge0\\\sum_j a_j t_j>|\log s|+O(1)}}
                 e^{-\sum_j2(b_j+1)t_j}\,dt .
\]
Coordinates with zero \(a_j\) give constant factors.
After rescaling the others by \(a_j\), let \(\lambda'\) be the least decay rate on the chart, with multiplicity \(l'\).
The variables of this least rate alone give a tail comparable at \(u\ge0\) to \(e^{-\lambda'u}(1+u)^{l'-1}\), by the simplex volume formula and integration.
Adding the faster variables keeps this comparison.
Indeed the lower bound follows by restricting them to a bounded cube, and for the upper bound shifting the threshold down by their sum \(v\) costs at most a constant times \(e^{\lambda'v}\), integrable against their densities.
Selecting the slowest chart decay, then the largest multiplicity at that rate, gives (4).
Integrating the tail proves the critical exponent assertion.

### A boundary between two units of mass

Use \(R=\mathbb C[X,Y]\) with both generators selfadjoint.
On the unit square give the coordinate multipliers the joint density
\[
                             w((X-Y)\bmod 1)
\]
where \(w\) is a positive almost everywhere probability density on \((0,1)\), symmetric about \(1/2\).
Both marginal laws are uniform.
All polynomial matrix ranks are generic complex ranks, by the nonvanishing almost everywhere of any nonzero polynomial minor.
This last fact follows by induction using Fubini.
In particular all these ranks are integers and independent of \(w\).

Take
\[
                     Z(z)=\begin{pmatrix}
                          X&z&0\\ z&0&0\\0&0&z(X-Y)
                           \end{pmatrix}.
\]
Put \(\rho=|z|>0\).
The two singular values from the first block are
\[
               \frac{\sqrt{X^2+4\rho^2}\pm X}{2}
\]
by removing the phase with diagonal unitaries.
The larger is at least \(\rho\).
For \(0<s<\rho\) the smaller is at most \(s\) exactly when \(X\ge\rho^2/s-s\).
Let \(F(u)=\Pr(|X-Y|\le u)\).
The threshold for accumulated mass one is the unique \(s\in(0,\rho)\) solving
\[
                           \rho^2/s-s=F(s/\rho).
\]
Indeed the left side decreases from infinity to zero, the right side increases strictly from zero to one, and at their intersection the left side is less than one.
Write \(s=\rho e^{-t}\), so
\[
                     \rho=\frac{F(e^{-t})}{e^t-e^{-t}}.            \tag{7}
\]
Here \(t\rightarrow\infty\) ranges continuously as \(\rho\downarrow0\).
The excluded level \(1\) belongs to (1), for example by taking \(x(T)=T\) and \(l=2\).
Over the rational function field in \(X,Y\), the two-by-two block has a unit pivot and a remaining entry of order two, and the third entry has order one.

For \(0<u<1/2\),
\[
                  F(u)=2\int_0^u (1-v) w(v)\,dv
                         \asymp \int_0^u w(v)\,dv .
\]
Let \(\psi\) be continuous, strictly increasing to infinity and piecewise linear with positive slopes and locally finite breakpoints on \([0,\infty)\).
On \((0,1/2)\) take \(w\) proportional to the derivative of \(\exp(-\psi(-\log v))\), then reflect and normalize.
It follows from (7) that
\[
          \frac{\log Q_1(z)}{\log|z|}
                        =1+\frac{t}{t+\psi(t)+O(1)} .
\]
Taking \(\psi(t)=ct\), \(c>0\), gives all the asserted individual limits.
For the cluster assertion take \(t_1=2,\ t_{j+1}=t_j^6\), prescribe \(\psi(t_j)=t_j^2\) for odd \(j\) and \(\psi(t_j)=\sqrt{t_j}\) for even \(j\), and interpolate linearly starting at zero.
These values increase strictly and the cluster set is exactly \([1,2]\) by continuity.

## Current assessment

[Selected decision](#decision-reviewed-quantile-geometry)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:00 |
| status | open |
| reason | Independent inspection is needed for the closed set of trace levels, the two monomial comparisons, the volume formula and the boundary examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four parts, including change of realization, the marked neighborhood and (1)–(4). |
| argument | [Argument](#argument) | Whole proof, including (5)–(7), simultaneous approximation of two ranks, descent of local monomials and all boundary assertions. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Rank on curves and Toeplitz increments, height comparison and generic nullity. |
| dependency | [C1152](Yin_C_A1152_v1.md#decision-reviewed-moving-exact-points) | Generic rank as a supremum over complex specializations. |
| dependency | [C1155](Yin_C_A1155_v1.md#decision-reviewed-ordered-groups) | Transfer of filtered polynomial spaces to a curve, order bounds, change of constants and finite tables. |
| dependency | [C1157](Yin_C_A1157_v1.md#decision-reviewed-all-scales) | All-scale comparison with clipping, lists independent of realization and uniform integer tests on a marked neighborhood. |
| dependency | [Wlo05](../audits/literature/Wlo05/readme.md#yin) | Theorem 1.0.1 on principalization of the product ideal with smooth centers and simple normal crossings. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Sum and tail inequalities to verify measurability for affiliated coefficients. |
| support | [Mus12](../audits/literature/Mus12/readme.md#yin) | The classical change of variables proof for integrability of powers of sums of squares in Theorems 1.1–1.2. |

### Decision reviewed-quantile-geometry

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:07 |
| status | proved |
| reason | The independent inspection confirms (1)–(7), the local critical exponent and the excluded-level examples. Principalization is used at the level of its stated conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four parts, including change of realization, the marked neighborhood and (1)–(4). |
| argument | [Argument](#argument) | Whole proof, including (5)–(7), simultaneous approximation of two ranks, descent of local monomials and all boundary assertions. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Rank on curves and Toeplitz increments, height comparison and generic nullity. |
| dependency | [C1152](Yin_C_A1152_v1.md#decision-reviewed-moving-exact-points) | Generic rank as a supremum over complex specializations. |
| dependency | [C1155](Yin_C_A1155_v1.md#decision-reviewed-ordered-groups) | Transfer of filtered polynomial spaces to a curve, order bounds, change of constants and finite tables. |
| dependency | [C1157](Yin_C_A1157_v1.md#decision-reviewed-all-scales) | All-scale comparison with clipping, lists independent of realization and uniform integer tests on a marked neighborhood. |
| dependency | [Wlo05](../audits/literature/Wlo05/readme.md#yin) | Theorem 1.0.1 on principalization of the product ideal with smooth centers and simple normal crossings. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Sum and tail inequalities to verify measurability for affiliated coefficients. |
| support | [Mus12](../audits/literature/Mus12/readme.md#yin) | The classical change of variables proof for integrability of powers of sums of squares in Theorems 1.1–1.2. |
| review | [R1110](../audits/reviews/Yin_R_A1110_v1.md#finding) | Whole argument, (1)–(7), marked neighborhoods, boundary behavior and all sources. |
