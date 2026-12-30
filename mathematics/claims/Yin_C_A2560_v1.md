---
author: Yin
---

# An arbitrarily slow loss in the integral column tests with group translations

A strategy delegate for Yin developed a model with a scalar polynomial ring on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route).
I extended the tests to coefficients in integral group rings, arbitrary kernels with a residual, and all column counts.
The question for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) is how closely an energy estimate must track the logarithm of the energy to give a uniform lower bound.

## Statement

Let \(\Gamma\) be any torsion-free discrete group satisfying \(\mathcal P_\Gamma(C)\ge0\) for integral square matrices, omitting zero from the singular spectrum.
Use the ring
\[
           \mathcal R=\mathbb Z\Gamma[X],\qquad X=X^* \text{ central},
\]
with its regular group action and \(X\) acting independently by multiplication on a compact real interval.
Use the regular trace followed by integration in \(X\), denoted by \(\tau\), and its diagonal sum \(\mathrm t_j\) on \(j\) coordinates.
Take all matrices and test columns over \(\mathcal R\).

Fix **any** nondecreasing unbounded function \(\psi:[0,\infty)\to[0,\infty)\).
There is a sequence of atomless laws of \(X\), the same for all these \(\Gamma\), with the following properties.
The scalar \(X\) is positive with bounded inverse for each law, has uniformly bounded norm, and
\[
                           \tau\log X\longrightarrow-\infty .        \tag{1}
\]
Nevertheless for every \(h\ge1,\ c\ge1,\ 1\le r\le h\), for all \(h\)-by-\(r\) matrices \(z\), one has
\[
              \mathrm t_r\log(I+z^*z)
                   \le r\log(1+E)+\psi(E)+O_{h,c}(1)                 \tag{2}
\]
uniformly over this sequence and the groups.
Here \(E=\mathrm t_r Q/r\) or \(E=\|Q\|\), with either of the following choices.

* \(Q=z^*Az\) for every positive injective \(h\)-square \(A\) of norm at most \(c\).
* \(Q=c^{-2}(Bz)^*(Bz)+(z-B^*w)^*(z-B^*w)\) for every \(h\)-square \(B\) of norm at most \(c\), of any rank, with arbitrary \(h\)-by-\(r\) matrices \(w\).

In particular for \(r=1\) even the choice \(\psi(E)=\epsilon\log(1+E)\) for any fixed \(\epsilon>0\) permits (1).
With this last choice of error the first test gives the version with a fixed multiplicative constant in [C2558 (5)](Yin_C_A2558_v1.md#the-energy-of-an-integral-column).
One can use the fixed coefficient cost \(\sum_m\|P_m\|_{\ell^1} R^m\) for \(\sum_m P_m X^m\), with \(R=4\cdot 2^{40}+1\), in place of the norm bound.
In the second test \(c\) is still the specified bound in the formula for \(Q\).

All Gram pairings for the additive group of \(\mathcal R\) are simultaneously realized in integer coordinates with the ordinary dot product and the regular translations in \(\Gamma\).
Each square matrix has integral formal determinant series as in (3) below.
If all ranks for complex group matrices on \(\Gamma\) are integers, this remains true for complex polynomial matrices with these group coefficients in the model.
For example one may take the free group on two generators by [C393](Yin_C_A0393_v1.md#statement) with trivial acting group and one site, and [C2535](Yin_C_A2535_v1.md#conclusions) for the sign.
For each fixed finite list of mixed moments, all sufficiently late terms agree exactly with evaluation at \(X_0=2b+b(g+g^{-1})\) for an independent infinite cyclic generator \(g\) and \(b=2^{40}\).

The group translations can therefore be noncommuting and arbitrary in all the columns and matrices of the tests.
The additional real variable is essential to this construction.
This is a separation for the specified tracial rings, leaving the implication for torsion-free **group rings themselves** open.

## Argument

### Moment conditions

Adapt [the correction in C1894](Yin_C_A1894_v1.md#a-choice-of-the-moments) to the interval \([\delta,4b+\delta]\) with \(\delta=1/N,\ N\ge2\) an integer.
Use \(0<\rho\le1/4\).
Take the sum of \(\rho\) times uniform probability on \([\delta,2\delta]\) and the image under \(X=\delta+2b+2b\cos\theta\) of
\[
       \left(1-\rho+\sum_{j\ge1}\alpha_j\cos(j\theta)\right)
                        \frac{d\theta}{2\pi}.
\]
We require that the angular density relative to uniform probability be between \(1/2\) and \(2\).
In particular the law has full support and the operator norm of a continuous group algebra valued polynomial is its supremum on the whole interval.

Inductively choose integers \(a_j\) so that
\[
      \tau(X^n)=\sum_{j\mid n}j a_j,\qquad
      \exp\left(-\sum_{n\ge1}\frac{\mathrm t(T^n)}n u^n\right)
                    \in1+u\mathbb Z[[u]]                             \tag{3}
\]
for \(n\ge1\) in the moment identity and every square \(T\) over \(\mathcal R\) in the series identity.
Indeed the coefficient of \(\alpha_n\) in the moment of degree \(n\) is \(b^n\) by the highest Fourier frequency, and all later coefficients contribute zero.
With \(\alpha_n=0\) temporarily, subtract the contributions of proper divisors on the right, divide by \(n\) and round to the nearest integer to choose \(a_n\).
Correct the difference by \(\alpha_n\), costing at most \(n/(2 b^n)\) in absolute value.
The sum of these bounds is below \(1/8\).
We allow an initial segment chosen differently to enforce prescribed moments, of total absolute cost below \(1/8\).

For the second assertion of (3) use the [primitive cycles in C1894](Yin_C_A1894_v1.md#a-trace-restriction-from-torsion-freeness).
The product on each primitive cycle is an integer times \(g' X^j\) for \(g'\in\Gamma,\ j\ge0\).
If \(g'\ne1\) no repetition has nonzero trace by torsion-freeness.
Otherwise the constant case gives a linear factor in the cycle variable and for \(j>0\) one uses
\[
              \tau(X^{jq})=\sum_{l\mid q}l
                   \sum_{i/\gcd(i,j)=l}(i/l)a_i .
\]
This follows by grouping the divisors \(i\) of \(jq\), and the inner coefficients are integers.
Thus the same product of integral powers of linear factors in powers of the cycle variable gives the asserted integrality.
Every matrix rank in the model is the generic rank in the scalar variable by [C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) since exceptions are countable and the law is atomless.
This proves the assertion about integer ranks.

### Simultaneous integer coordinates

First use only the scalar polynomials.
We adapt [the integer realization in C1894](Yin_C_A1894_v1.md#simultaneous-realization-in-standard-integer-coordinates).
For \(n\ge1\) the function \(2b^n\cos(n\theta)\) is a real monic polynomial of degree \(n\) in \(X\) by the cosine recurrence.
Starting with this polynomial, add multiples of the corresponding monic polynomials of lower positive degrees and finally of \(1\), in descending order, to round each coefficient to an integer.
All the added multipliers have modulus at most \(1/2\).
This gives a monic integral basis \(p_n\), with \(p_0=1\), having norm at most \(3b^n\) on the interval.
The distance in trace Hilbert norm of \(p_n\) to the lower degrees is at least \(b^n\), since the top two Fourier coefficients have modulus \(b^n\) and the angular density is at least \(1/2\).

Put \(r_n=b^n,\ h_n=40n\).
Represent \(p_0\) by one unit coordinate.
At step \(n\ge1\) reserve a new disjoint block of \(4(h_n+1)\) integer coordinates, using the entries \(1,2,4,\ldots,2^{h_n-3}\) in successive powers of two there.
Earlier basis vectors vanish on this block.
In the old coordinates start with the orthogonal projection of \(p_n\) onto the preceding span, transported by the existing isometry.
Round coordinatewise at distance at most \(10n\), since the old dimension is at most \(200n^2\).
The pairing with \(p_0\) remains exact by integrality.
Proceed through \(1\le i<n\).
If the current distance from the projection is \(D\), the integer discrepancy in the pairing with \(p_i\) is at most \(3r_i D\).
Correct it on the reserved powers in block \(i\) using an integer quotient by \(r_i/8\) and signed binary digits of the remainder.
This changes no earlier pairing and adds at most \(24D+\sqrt{h_i}\) to the distance.
Consequently the final distance is at most \(20n\,25^{n}\le r_n/100\).
The remaining squared norm before filling block \(n\) is an integer at least \(r_n^2-6r_n^2/100-r_n^2/10000\), by the lower bound on distance to the preceding span.
It is at most \(9r_n^2\).
The reserved powers cost less than \(r_n^2/48\).
Use the base four digits of the remaining integer, each digit specifying that many copies of the corresponding power of two.
At most \(3(h_n+2)\) additional coordinates suffice and the reserved powers used \(h_n-2\).
The designated unit entries in the successive blocks give a triangular minor of determinant one, proving primitivity.
Take a separate such copy at each label of \(\Gamma\).
This gives an additive isometry into the finite integer sequences indexed by the product of \(\Gamma\) with the coordinate set, intertwining the regular translations on the first index.
The same minors show primitivity on any finite set of labels with an initial degree segment at each label.

### Uniform bounds on the degree of the measured product

We will obtain the stronger estimate
\[
  \mathrm t_r\log(I+z^*z)
   \le r\log(1+E)+O_{h,c}\big(1+\rho\min\{\log N,\log\log(3+E)\}\big) \tag{4}
\]
under just the angular density bounds above.
It suffices to use the trace energy.
When taking a trace at a single scalar parameter we indicate that parameter by the argument of the matrix and use only the group trace there.

Let \(C\) and \(y\) be the following matrices over \(\mathcal R\), of compatible sizes, and put \(T=Cy\).
In the first case take \(C=A,\ y=z\).
In the second let \(B^\#\) denote the polynomial with the adjoint taken on coefficients alone and put
\[
                C=\begin{pmatrix} B&0\\ I&-B^\#\end{pmatrix},
                \qquad y=\binom{z}{w}.
\]
Thus \(C(\xi)\) remains holomorphic for complex \(\xi\).
On the real line we have \(B^\#(x)=B(x)^*\).
In the first case \(A^2\le cA\), and in the second case the two components of \(T\) are the terms in the energy before division of the first by \(c\).
Consequently
\[
                 \|T\|_2^2=\mathrm t_r(T^*T)\le r c^2 E .             \tag{5}
\]
Here the trace includes integration in \(X\).

If an integral group matrix polynomial \(D(X)\ne0\) has degree \(l\), the highest Fourier coefficient of \(D(\delta+2b+2b\cos\theta)\) is \(b^l D_l\).
The trace square norm of the nonzero integral matrix \(D_l\) is at least one.
Parseval and the density lower bound therefore give \(\|D\|_2^2\ge b^{2l}/2\) in the joint trace.
In particular \(C\) has degree at most \(d=O_{h,c}(1)\) since its norm on the interval is at most \(2c+1\).
Interpolation at \(d+1\) fixed distinct points of the common interval \([1,4b]\) gives operator bounds in terms of \(h,c\) on every coefficient.
These bounds also bound their total absolute coefficient sums by integrality and Parseval.
If \(T\ne0\), its degree \(m\) satisfies \(m\ll_{h,c}1+\log(1+E)\) by (5).
For \(T=0\) set \(m=0\).
No estimate on the degree of \(z\) or \(w\) is needed.

### Negative logarithms on real intervals

Use \(\ell(\xi)=\mathcal P_\Gamma(C(\xi))\) at the maximum rank in the complex parameter and set \(\ell=-\infty\) at lower rank.
By C22 lower rank occurs on a countable set.
The [analytic curve calculation of C852](Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve) makes \(\ell\) subharmonic or identically minus infinity.
Its unit circle average is nonnegative.
Indeed substitute the independent infinite cyclic generator, use the [passage of the determinant bound to that product in C1515](Yin_C_A1515_v1.md#integrality-of-the-sections), and decompose the regular action of the cyclic factor over the circle.
The omitted logarithm integrates fiberwise by boundedness of the positive part and monotone convergence of clipped negative parts.
The exceptional set has measure zero.
Thus \(\ell\) is subharmonic and some point on the unit circle has \(\ell\ge-1\).
The coefficient bounds give
\[
                 \ell(\xi)\le C_{h,c}+2hd\log^+|\xi|.
\]
It follows that the area integral of \(\ell^-=\max(0,-\ell)\) on any fixed disk is uniformly bounded in terms of that disk and \(h,c\).
Enclose the disk in one of bounded radius centered at the indicated point, integrate the submean inequality in radius and use the upper bound there.

We record two consequences for means.
On concentric circles in an annulus the mean of a subharmonic function is convex in the logarithm of the radius.
Indeed rotational averaging gives a radial subharmonic function and comparison between two radii with the harmonic interpolant linear in log radius gives convexity.
One may first use smooth subharmonic functions and pass to decreasing limits, here available by [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means), also after composition with a holomorphic map.
If at infinity the function is bounded above by a constant plus \(2hd\) times log radius, the slopes are at most \(2hd\).

* For any center \(x\in[0,R]\) some radius between two and three has mean at least \(-O_{h,c}(1)\) by the area estimate.
  The mean on the circle about \(x\) of radius \(0<s\le1\) is therefore at least \(-O_{h,c}(1+|\log s|)\).
* For any interval \([a-2l,a+2l]\subset[0,R]\), \(l>0\), apply the same convexity to \(\ell(a+l(\zeta+\zeta^{-1}))\) on the punctured plane.
  It has the same upper slope bound at infinity.
  Choose \(M=4R\).
  The map \(v\mapsto a+v+l^2/v\) is injective on \(M\le|v|\le2M\), since distinct preimages have product \(l^2\).
  Its derivative has modulus at least \(1-l^2/M^2\).
  The area estimate and change of variables thus yield some radius in \([M/l,2M/l]\) for \(\zeta=v/l\) with mean at least \(-O_{h,c}(1)\).
  The mean at radius one is at least \(-O_{h,c}(1+|\log l|)\).
  The same upper bound on the real interval now gives an integral of \(\ell^-\) at most \(O_{h,c}(1+|\log l|)\) against the law of \(a+2l\cos\theta\) with uniform angle.
  This estimate holds for uniform probability on the interval as well, since the latter density is at most \(\pi/2\) times the former.

Thus the angular part of the law of \(X\) integrates \(\ell^-\) at cost \(O_{h,c}(1)\) and uniform probability on \([\delta,2\delta]\) at cost \(O_{h,c}(1+\log N)\).

### Comparison with the product energy

On the complex plane set
\[
           V(\xi)=\mathrm t_r\log(I+z(\xi)^*z(\xi)).
\]
It is subharmonic by C852 applied to the holomorphic column matrix obtained by stacking \(I_r\) and \(z(\xi)\).
We claim, except for a countable set, on \(|\xi|\le R+1\),
\[
 V(\xi)+2\ell(\xi)
      \le O_{h,c}(1)+r\log\left(1+\|T(\xi)\|_2^2/r\right).           \tag{6}
\]

Let \(p,q\) be the initial and final projections of \(C(\xi)\).
In the first case \(p=I\) outside a countable set, by joint injectivity and C22.
In the second, the kernel of \(C(\xi)\) has zero first component outside a countable set.
Indeed the ranks of \(B B^\#\) and \(B^\#\) agree at every real parameter, hence at all generic complex parameters by C22.
Thus their nested kernels coincide there by faithfulness.
An element \(\binom{\eta}{\nu}\) in the kernel of \(C(\xi)\) satisfies \(\eta=B^\#(\xi)\nu\) and \(B(\xi) B^\#(\xi)\nu=0\), so \(\eta=0\).
Consequently \(z(\xi)^*z(\xi)\le y(\xi)^*p y(\xi)\) in both cases.

Suppressing the parameter in the next calculation, use the polar isometry of \(C\) to identify the two support corners.
Then
\[
  2\ell+\mathrm t_r\log(I+y^*p y)
                =\mathrm t_q\log(CC^*+TT^*).
\]
Here \(\mathrm t_q\) is the restricted summed trace on the range projection.
Indeed \(CC^*+TT^*=C(p+p y y^*p)C^*\), so [bounded multiplicativity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) and equality of the nonzero singular spectra give the formula, even for divergent logarithms.
The zero corner is interpreted with trace zero.
There is a uniform \(C_0\ge1\) bounding \(\|C(\xi)\|\) on the disk by the degree and coefficient estimates.
Replace \(CC^*\) by \(C_0^2 q\) on the right, factor out that scalar and move the remaining logarithm to the \(r\) input coordinates.
Scalar Jensen in the normalized trace gives (6).

Integrate (6) on the real interval using (5) and scalar Jensen in the parameter.
The preceding bounds on \(\ell^-\) give
\[
             \mathrm t_r\log(I+z^*z)
                 \le r\log(1+E)+O_{h,c}(1+\rho\log N).                \tag{7}
\]
To improve this for smaller energies let \(x\in[\delta,4b+\delta]\) and take the circle of radius \(s=(m+1)^{-2}\) about \(x\).
On that circle write \(\xi=\delta+2b+b(y_0+y_0^{-1})\) with \(|y_0|\ge1\).
At \(x\) the two roots \(\omega_1,\omega_2\) lie on the unit circle.
Thus
\[
          (|y_0|-1)^2\le |(y_0-\omega_1)(y_0-\omega_2)|
                            =s|y_0|/b.
\]
It follows that \(|y_0|\le1+C/(m+1)\) with an absolute constant \(C\).
In the Laurent expansion of \(T(\delta+2b+b(y_0+y_0^{-1}))\), the sum of the squared trace Hilbert norms of the coefficients is at most \(2r c^2 E\) by angular Parseval, (5) and the density lower bound.
Each of the \(2m+1\) powers used here has uniformly bounded modulus.
Cauchy–Schwarz gives
\[
                      \|T(\xi)\|_2^2\ll_{h,c}(m+1)E .
\]
Apply the submean inequality to \(V\), then (6) on this circle and the circle lower bound for \(\ell\).
This gives, at every \(x\) in the interval,
\[
                 V(x)\le r\log(1+E)+O_{h,c}(1+\log\log(3+E)).
\]
Use this last bound on the short uniform component of mass \(\rho\).
For the angular component use (6) and Jensen as before, with energy at most \(rc^2 E/(1-\rho)\) after normalization to probability.
The sum gives an error of \(O_{h,c}(1+\rho\log\log(3+E))\).
Taking the better of this and (7) proves (4).
Since the right side is nondecreasing in \(E\), the norm choice works too.

### The size of the error for one fixed mass

At fixed \(\rho=1/4\) use the ordinary rounding choice in (3).
Then \(\tau\log X\le\tfrac14\log(2/N)+\tfrac34\log R\) tends to minus infinity.
The \(O(1+\log\log(3+E))\) upper bound for the error has the right order in this family, even with no group variables.
Take \(A=X^2\), \(h=r=1\) and the integral scalar
\[
         z=R^{N-1}\sum_{j=0}^{N-1}(1-X/R)^j .
\]
Then \(Xz=R^N(1-(1-X/R)^N)\), so \(E\asymp R^{2N}\) by restricting also to \(X\ge2b\), a set of mass at least \(1/4\).
The sum is at least one everywhere and at least \(N(1-2/R)\) on \([1/N,2/N]\), by the elementary power bound \((1-u)^j\ge1-ju\).
It follows that
\[
            \tau\log(1+z^*z)-\log(1+E)
                        \ge \tfrac12\log N-O(1).
\]
Here \(1-X/R\) is nonnegative, and the set with \(X\ge2b\) has at least the stated mass by the angular density lower bound.
This realizes an error of order at least \(\log\log(3+E)\) with integral trials.

### Choosing the error and the moment agreement together

For each \(j\ge1\) choose \(E_j\) with \(\psi(E_j)\ge j^2\) and then an integer \(N_j\) sufficiently large that
\[
        \rho_j=j/\log N_j\le1/4,\qquad
        \rho_j\log\log(3+E_j)\le1 .
\]
Take \(\delta_j=1/N_j\).
The term multiplied by \(\rho_j\) in (4) contributes at most one for \(E\le E_j\), and at most \(j\le\sqrt{\psi(E)}\) otherwise.
Absorb a fixed multiple of \(\sqrt{\psi(E)}\) in \(\psi(E)+O_{h,c}(1)\) to obtain (2).
At the same time \(\tau\log X\le-j+O(1)\).

When choosing \(N_j\) we may make the first \(j\) moments agree with those of \(X_0\).
The target moments already have the first identity in (3) by [C1894 (5)](Yin_C_A1894_v1.md#a-trace-restriction-from-torsion-freeness) on the infinite cyclic group.
Solve the triangular moment equations through \(j\) for the corresponding \(\alpha_n\), keeping just the identity in (3) on this prefix.
At \(\delta=\rho=0\) the solution is zero by cyclic Fourier integration.
For each fixed \(j\) the diagonal coefficients \(b^n\) are nonzero and the other coefficients and right sides depend continuously on \(\delta,\rho\), with the shrinking uniform interval understood by integration over \([\delta,2\delta]\) after scaling.
Thus, increasing \(N_j\), the first \(j\) coefficients have sum of absolute values less than \(1/8\).
Use the original rounding rule for all later indices, costing less than \(1/8\) more.
Both density bounds used above persist.
Product with the regular trace on the same \(\Gamma\) gives the claimed eventual mixed moment equalities.
The construction is independent of \(\Gamma\).

Finally an element \(U\in\mathcal R\) unitary in this model has degree zero in \(X\).
Indeed the leading coefficient of \(U^*U\) at twice a positive degree would be \(U_m^*U_m\ne0\) in the faithful regular representation, and a polynomial identity on the interval implies a coefficient identity.
Within \(\mathbb Z\Gamma\) any such unitary is a signed group element by its squared norm at the identity.
Thus the unitaries in the ring do not additively span \(X\).
The model retains actual group translations on one factor and lacks a group basis for the entire integral algebra.
It cannot serve as a torsion-free group counterexample.

## Current assessment

[Selected decision](#decision-reviewed-polynomial-model)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:46 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A family of integral tracial models with divergent losses, arbitrary increasing unbounded allowance in the energy tests, translation, rank, Gram and moment properties, uniformity and scope. |
| argument | [Argument](#argument) | Moment correction, simultaneous integer coordinates, generic rank and logarithmic means on intervals, both energy tests through (7), the fixed mass rate and the sequence with prescribed allowance. |
| support | [C2558](Yin_C_A2558_v1.md#decision-reviewed-integral-column) | Comparison with the non-normalized column test and its fixed multiplicative constant. |
| dependency | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | The arithmetic moment correction, primitive cycle expansion including (5) for the cyclic model, and simultaneous integer embedding adapted here. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Countability of the exceptional parameters for matrix polynomials. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Subharmonicity at minimum nullity and the decreasing regularizations, used on the measured polynomial and the augmented column. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | The determinant sign for the direct product with an infinite cyclic group. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded multiplicativity on the support corner, permitting a divergent logarithm. |
| dependency | [C393](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Free group instance of integer ranks and soficity. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | The integral determinant sign for that instance via the sofic case. |

### Decision reviewed-polynomial-model

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:51 |
| status | proved |
| reason | I checked the same sequence of laws works for all the group extensions and test sizes, including the singular case, and verified the coefficient of the logarithmic energy in both estimates. I accept R2539. The separation requires a central variable outside the additive span of the group unitaries. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A family of integral tracial models with divergent losses, arbitrary increasing unbounded allowance in the energy tests, translation, rank, Gram and moment properties, uniformity and scope. |
| argument | [Argument](#argument) | Moment correction, simultaneous integer coordinates, generic rank and logarithmic means on intervals, both energy tests through (7), the fixed mass rate and the sequence with prescribed allowance. |
| support | [C2558](Yin_C_A2558_v1.md#decision-reviewed-integral-column) | Comparison with the non-normalized column test and its fixed multiplicative constant. |
| dependency | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | The arithmetic moment correction, primitive cycle expansion including (5) for the cyclic model, and simultaneous integer embedding adapted here. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Countability of the exceptional parameters for matrix polynomials. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Subharmonicity at minimum nullity and the decreasing regularizations, used on the measured polynomial and the augmented column. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | The determinant sign for the direct product with an infinite cyclic group. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded multiplicativity on the support corner, permitting a divergent logarithm. |
| dependency | [C393](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Free group instance of integer ranks and soficity. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | The integral determinant sign for that instance via the sofic case. |
| review | [R2539](../audits/reviews/Yin_R_A2539_v1.md#finding) | Independent check of the construction, integer coordinates, generic kernels, both analytic bounds and the comparison with genuine group rings. |
