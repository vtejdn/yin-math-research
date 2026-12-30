---
author: Yin
---

# Polynomial laws at the second moment threshold that cannot be approximated by group matrices

A strategy delegate for Yin developed this test of the full group basis on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route).
I checked the construction and used the bounded second moment obstruction in [C2563](Yin_C_A2563_v1.md#statement).
It concerns the gap between the exact integral column test of [C2559](Yin_C_A2559_v1.md#statement) and the one with unbounded error.

## Statement

Fix any nondecreasing unbounded function \(\psi:[0,\infty)\to[0,\infty)\).
There are fixed positive integers \(k,a,R\) and a positive definite integral \(k\)-square matrix \(X_0\) over the infinite cyclic group with the following properties.
For each \(j\ge8\) there are two atomless positive measures \(\mu\) on \([0,R]\) of mass \(k\), agreeing through moment \(j\) with the summed regular law of \(X_0\).
Both have
\[
         \int x\,d\mu=ka,\qquad
         \int(x-a)^2\,d\mu=2k.
\]
For the first choice the logarithmic integrals of \(x\) and \(|x-a|\) are finite and both at most \(k\log R-j+1\), with \(x\) bounded away from zero on the support.
For the second choice both integrals are \(-\infty\).

In the polynomial model \(\mathbb Z\Gamma[X]\) of [C2560](Yin_C_A2560_v1.md#statement), use multiplication by \(x\) with the chosen law and the **summed** trace of mass \(k\).
The group \(\Gamma\) can be any torsion-free discrete group satisfying the nonnegative omitted logarithm bound on all square integral group matrices.
The formal determinant series is integral for every matrix, and the Gram pairings have a simultaneous integer realization respecting the group translations.
One can prescribe even the coefficient vectors of \(1,X\) to be the genuine ones for \(I_k,X_0\).
The two column tests, with either energy, satisfy (6) below with error \(\psi(E)+O_{h,c}(1)\), uniformly in \(j\), the choice of law and \(\Gamma\).

Nevertheless, for the second choice and for all sufficiently large \(j\) with the first choice, the probability \(\mu/k\) is excluded even as a weak limit of laws of selfadjoint integral group matrices on torsion-free groups with bounded normalized second moments.
The same is true of the image of \(\mu/k\) under \(x\mapsto |x-a|\) for singular probability laws of square integral group matrices.
Orders need not stay bounded in either exclusion.

## Argument

### A cyclic law at equality with two separated intervals

The comparison with [C2560](Yin_C_A2560_v1.md#decision-reviewed-polynomial-model) needs a large distance of monic polynomials from lower degrees even while the centered second moment is exactly two.
A single wide arcsine interval would cost too much in that moment.
Two narrow intervals far apart suffice if we work with a fixed summed trace.

Fix \(L=2^{160}\), \(a=2L+4\) and \(R=4L\).
On one center put \(g+g^{-1}\) for the generator of the infinite cyclic group.
Attach \(L^2\) ordinary paths, otherwise disjoint, to that center, each edge having weight one.
The numbers of new vertices on these paths are \(p_i-1\) for distinct odd primes \(p_i\le L^3\).
There are enough such primes since for \(2M=L^3\) the binomial coefficient \(\binom{2M}M\ge4^M/(2M+1)\) has at most \(2M\) as its factor from any one prime.
Indeed the exponent at \(p\) is the sum of \(\lfloor2M/p^j\rfloor-2\lfloor M/p^j\rfloor\) over \(j\ge1\), each term at most one.
Thus the number of primes through \(2M\) is at least \((M\log4-\log(2M+1))/\log(2M)>L^2+1\).
Let \(Y_0\) be the resulting adjacency matrix, \(k=1+\sum_i(p_i-1)\) its order and \(X_0=aI+Y_0\).
The star consisting of the first edge of each path has norm \(L\) by its two-dimensional restriction to the center and the normalized sum of its neighbors.
The remaining operator has norm at most two by the absolute row sums.
The summed law \(\mu_0\) of \(X_0\) thus lies in \([L+2,3L+6]\) and
\[
               \mu_0(\mathbb R)=k,\qquad
               \int(x-a)\,d\mu_0=0,\qquad
               \int(x-a)^2\,d\mu_0=2k.                             \tag{1}
\]
The last equality counts the two orientations of the \(k-1\) ordinary edges and the two terms at the center.

After cyclic Fourier transformation the center of \(Y_0\) has diagonal \(t=2\cos\theta\) with uniform angle.
The separate path matrices \(A_i\) have simple eigenvalues \(2\cos(l\pi/p_i)\), \(1\le l<p_i\), with nonzero first coordinate by the sine vectors \((\sin(jl\pi/p_i))_{1\le j<p_i}\).
The eigenvalue lists are disjoint by primality.
An eigenvector of the full matrix with center value zero would thus lie on just one path, in contradiction with the center equation.
With a nonzero center value no path eigenvalue is possible, by taking the inner product of that path equation with its eigenvector.
All eigenvalues \(y\) therefore obey
\[
                  t=s(y)=y-\sum_i\langle e_1,(y-A_i)^{-1}e_1\rangle.
\]
Conversely this equation off the poles gives an eigenvector by solving outward from the center.
For fixed \(y\) at most one \(t\) works, so \(\mu_0\) is atomless.

The function \(s\) is odd by alternating signs on each path.
It has a unique zero \(\omega>2\) on the upper exterior interval, with \(L\le\omega\le L+2\).
Indeed its derivative is \(1+\sum_i\|(y-A_i)^{-1}e_1\|^2\), the resolvents at \(L\) have first diagonal at least \(1/L\) by the geometric series, and those at \(L+2\) have norm at most \(1/L\).
On \(|y-\omega|\le1/4\) the derivative is between one and three by the same norm estimate with denominator \(y-2\).
Here \(|s(y)|<1\), so the density of \(\mu_0\) at \(a+y\) is at least \(1/(2\pi)\) by change of variables from the arcsine density of \(t\).
The same holds around \(-\omega\).

Put \(b=\omega/8\).
For \(n=2m\) or \(2m+1\), take the signed measure \(\eta_n\) obtained from independent uniform signs and \(\theta\) uniform on \([0,\pi]\) by
\[
        y=\pm\sqrt{\omega^2+2b\cos\theta},\qquad x=a+y,
        \qquad H_m=2\sin((m+1)\theta)\sin\theta ,
\]
using weight \(H_m\) for even \(n\) and \(H_m\omega/y\) for odd \(n\).
These measures are supported on the two indicated intervals since
\(\big||y|-\omega\big|\le 2b/(|y|+\omega)<1/4\).
Their absolute densities are bounded by three since \(|dy/d\theta|=b\sin\theta/|y|\).
In particular \(|\eta_n|\le20\mu_0\) and \(\|\eta_n\|_{\rm TV}\le3\).
They annihilate all degrees below \(n\) and satisfy
\[
       \int x^n\,d\eta_n=d_n,\qquad d_{2m}=b^m,\quad
                      d_{2m+1}=\omega b^m.                          \tag{2}
\]
Indeed use powers of \(y\), average out the wrong parity and use \(H_m=\cos(m\theta)-\cos((m+2)\theta)\) on powers of \(\omega^2+2b\cos\theta\).
At degree \(m\) the cosine integral is \(b^m\), including \(m=0\).

### Laws with the same second moment and arbitrarily bad logarithms

For each \(j\ge8\) take either \(J=\{j,\ldots,2j-1\}\) or \(J=\{j,j+1,\ldots\}\).
The following construction gives atomless measures \(\mu\) of mass \(k\) on \([0,R]\) with the moments of \(\mu_0\) through \(j\).
In the finite case the lower support endpoint is positive and
\[
        \int\log x\,d\mu,\quad \int\log|x-a|\,d\mu
                         \ \le\ k\log R-j+1 .                      \tag{3}
\]
Both logarithms are finite in this case.
In the infinite case both are \(-\infty\), still without a kernel.
In particular [C2563 (3)](Yin_C_A2563_v1.md#statement) excludes the probability law \(\mu/k\) for the infinite case and for all sufficiently large finite cases.
Even growing orders cannot approximate any one of these excluded laws by selfadjoint integral group matrices on torsion-free groups with bounded normalized second moments, since the centered second moment of the limit would be two with a negative integral of \(\log x\).
The singular version likewise excludes the law of \(|x-a|\) for general square integral matrices under the same boundedness requirement, using its second moment two and negative logarithm.

Choose \(E_i\) strictly increasing to infinity with \(\psi(E_i)\ge i^2\).
For \(i\in J\) choose integers \(N_i\ge4\) sufficiently large, allowed to depend on \(j\), with
\[
          \rho_i=\frac1{\log N_i}\le\frac{2^{-i}}{1+\log(1+E_i)},
          \qquad M=\sum_{i\in J}\rho_i.
\]
Write \(U_i\) for uniform probability on \([1/N_i,2/N_i]\), \(V_i\) for its translate by \(a\).
Set
\[
       \mu_*=(1-2M/k)\mu_0+\sum_{n\ge1}\alpha_n\eta_n,\qquad
       \mu=\mu_*+\sum_{i\in J}\rho_i(U_i+V_i).                     \tag{4}
\]
The triangular system (2) determines \(\alpha_1,\ldots,\alpha_j\) to match the initial moments.
We can make their total absolute value below \(1/200\) since all right sides for the corrections tend to zero with \(M\), uniformly at each fixed \(j\).
The initial moments have the form \(\int x^n\,d\mu_0=\sum_{l\mid n}l a_l\) with integral \(a_l\) by [C1894 (5)](Yin_C_A1894_v1.md#a-trace-restriction-from-torsion-freeness) on \(X_0\).
For \(n>j\), after fixing proper divisors choose the nearest value in \(\sum_{l\mid n,\ l<n}l a_l+n\mathbb Z\) to the current moment.
Equation (2) attains it with \(|\alpha_n|\le n/(2d_n)\).
The sum of these bounds for \(n>j\) is below \(1/200\) since \(d_n\ge b^{n/2}\) and \(b\ge2^{157}\).
Consequently \(\mu_0/2\le\mu_*\le2\mu_0\) and (4) has the claimed mass, atomlessness and moment congruences.
For (3) each interval of the relevant kind costs at least \(1-\rho_i\log2\) in the negative logarithm.
The positive part costs at most \(k\log R\).
For the finite case the base integral of \(\log|x-a|\) is finite by the [Laurent calculation](Yin_C_A1762_v1.md#logarithm-of-a-symbol) on \(Y_0\), since its law is atomless.

### The trace, integrality and translations

Use the ring \(\mathbb Z\Gamma[X]\) with \(X\) central selfadjoint acting by the coordinate \(x\) on (4).
As in [C2560](Yin_C_A2560_v1.md#statement), take any torsion-free discrete \(\Gamma\) satisfying the omitted determinant sign for all integral square group matrices.
Use \(\tau\) for the product of regular trace and integration against \(\mu\), and \(\mathrm t_r\) for its sum on \(r\) diagonal entries.
Here \(\tau(1)=k\), as for the original \(k\)-square matrix \(X_0\).
The arithmetic assertions below use this trace throughout.
In particular they do not assert integrality after division by \(k\).

All mixed moments through degree \(j\) in \(X\) agree with substitution of \(X_0\) over the direct product \(\Gamma\times\mathbb Z\), acting with the same group coefficients on every type.
For every square \(T\) over the ring,
\[
                \exp\left(-\sum_{n\ge1}\mathrm t(T^n)u^n/n\right)
                                 \in 1+u\mathbb Z[[u]] .
\]
Indeed use [the primitive cycle calculation in C2560](Yin_C_A2560_v1.md#moment-conditions) with our moment congruences.
For a constant scalar cycle product the exponent of its linear factor in the cycle variable is now \(k\).
All matrix ranks over the complex polynomial ring are \(k\) times the generic ranks over \(\Gamma\) by [C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) and atomlessness.
This gives integer ranks whenever they hold for the coefficient group, for example on the free group used in C2560.

### Fixing the actual identity and generator coordinates

All Gram pairings are simultaneously realized in integer coordinates equivariantly for the regular translations of \(\Gamma\).
We can prescribe the coefficient vectors of the identity and \(X\) to equal exactly those of \(I_k\) and \(X_0\) in the cyclic model, using coordinates indexed by matrix positions and cyclic labels.
Only their additive isometry and the action of \(\Gamma\) are asserted.
For the scalar construction let \(r_n\) be the distance in \(L^2(\mu)\) from \(y^n=(x-a)^n\) to all smaller degrees, \(r_0=\sqrt{k}\).
Then
\[
     \sqrt{k/2}\le r_n\le \sqrt{k}R^n,\qquad
     r_n\ge d_n/16.                                                 \tag{5}
\]
For the first lower bound use \(\mu\ge\mu_0/2\).
In the regular graph of \(Y_0\) each starting vertex has a vertex at distance \(n\), reached by a unique shortest path, since the graph is a line with finite paths attached.
The coefficient there in a monic degree \(n\) polynomial of \(X_0\) is one, giving squared norm at least \(k\) in the summed trace.
For \(n\le4\) this gives \(r_n\ge\sqrt{k}\) since the moments through eight agree.
For the second lower bound use (2) and Cauchy–Schwarz, since \(|\eta_n|\le40\mu\) and its total variation is at most three.

Use the coefficient vectors of \(I_k,Y_0\) for \(1,y\).
They consist of ones on disjoint sets of \(k,2k\) coordinates.
For \(i\ge2\) adapt the [integer blocks of C2560](Yin_C_A2560_v1.md#simultaneous-integer-coordinates).
With \(H_i=\lfloor\log_2 r_i\rfloor\), give \(y^i\) a fresh block of \(4(H_i+1)\) coordinates, reserving the successive powers of two from \(1\) to \(2^{H_i-3}\).
At step \(n\) start in the old coordinates with the image of the orthogonal projection of \(y^n\) onto the preceding span.
Round on the two initial sets preserving their respective sums, which are integral by the required pairings.
This is possible with floors and ceilings since the sum of the fractional parts on each set is an integer.
On the other old coordinates round to nearest integers.
Correct the pairings with \(y^i\) in order \(2\le i<n\).
If the current distance from the projection is \(D\), the error vector is orthogonal to the span through degree \(i-1\), so the current integral discrepancy is at most \(D r_i\).
Using an integer quotient by \(2^{H_i-3}>r_i/16\) rounded towards zero and signed binary digits of the remainder on the reserved coordinates in block \(i\) increases the distance by at most \(16D+\sqrt{H_i+1}\) and changes no earlier pairing.

We check that the final error satisfies \(D^2\le r_n^2/2\).
For \(n=2,3,4\) use the vanishing of the odd moments of \(y\) through seven, since the tree in the regular representation of \(Y_0\) is bipartite.
At two the projection is exactly the constant two.
At three the projection is a multiple of \(y\), so the only error lies on the second initial set and is orthogonal to the degree two vector.
For a constant on \(s\) coordinates with integral total, the sum-preserving rounding has squared error \(s u(1-u)\le s/4\) for fractional part \(u\).
This gives the required bound \(k/2\) at three.
At four the projection is a linear combination of \(1\) and \(y^2-2\), the latter supported just on block two.
The error on the first initial set costs at most \(k/4\) in square and does not affect the pairing with \(y^2\).
The error on block two after correcting that pairing has norm at most \(18\sqrt{H_2+1}\) by the same correction rule applied on that block.
The degree three vector has disjoint support from these sets.
Since \(L^2\le k\le L^5\) and \(H_i\le800+162i\), this proves the bound at four.

For \(n\ge5\) the starting error is at most \(\sqrt{3k}+\sqrt{n(801+162n)}\) by the old dimensions.
The recursion gives \(D\le4n17^n\sqrt{k}\le d_n/32\).
For the last inequality check \(n=5,6\) using \(\sqrt{k}\le2^{400}\), \(d_5\ge2^{474}\), \(d_6\ge2^{471}\), and then use \(d_{n+2}=b d_n\) with \(b\ge2^{157}\).
This proves the error bound by (5).

After correction the error is orthogonal to the projection.
The required remaining squared norm is the integer \(r_n^2-D^2\), since the full moment of order \(2n\) in \(y\) and the old integer coordinates have integral squared norms.
It exceeds the reserved cost, which is less than \(r_n^2/48\).
Fill the remainder by base four digits, each specifying at most three copies of the corresponding power of two, using at most \(3(H_n+1)\) more entries.
The designated unit coordinates give a triangular minor of determinant one for every initial segment.
Take independent coordinate copies indexed by \(\Gamma\), with translations permuting the copies.

### Both column tests

Take \(h\ge1,\ c\ge1,\ 1\le r\le h\) and the two energies \(Q\) of [C2560 (2)](Yin_C_A2560_v1.md#statement) for \(h\)-by-\(r\) integral polynomial columns \(z,w\).
For \(h\)-square matrices over the same ring take \(Q=z^*Az\) for positive injective \(A\) of norm at most \(c\), or
\[
                Q=c^{-2}(Bz)^*(Bz)+(z-B^*w)^*(z-B^*w)
\]
for any \(B\) of norm at most \(c\), including arbitrary kernels.
With \(E=\mathrm t_r Q/(kr)\) or \(E=\|Q\|\), the estimate in summed trace is
\[
               \mathrm t_r\log(I+z^*z)
                 \le kr\log(1+E)+\psi(E)+O_{h,c}(1) .                \tag{6}
\]
The large fixed \(k,L\) enter the constant.
It is uniform in \(j\), the choice of finite or infinite \(J\), \(\Gamma\) and the polynomials.

We record the changes needed in the [product argument of C2560](Yin_C_A2560_v1.md#uniform-bounds-on-the-degree-of-the-measured-product).
Use \(T=Cy\) with \(C=A,\ y=z\) or
\[
              C=\begin{pmatrix}B&0\\I&-B^\#\end{pmatrix},
                  \qquad y=\binom{z}{w} ,
\]
where \(B^\#\) takes adjoints of the coefficients only.
Use \(\|\cdot\|_{2,\Gamma}\) for the Hilbert norm under the summed group trace at just one parameter.
Then
\[
                   \int\|T(x)\|_{2,\Gamma}^2\,d\mu(x)\le krc^2 E
\]
by \(A^2\le cA\) or the formula for the residual.
An integral matrix polynomial of degree \(n\) has squared norm after integration at least \(r_n^2\), by selecting one scalar leading coefficient at one group label.
Thus (5) bounds \(\deg C\) in terms of \(h,c\) and \(\deg T=O_{h,c}(1+\log(1+E))\), counting the zero polynomial separately.
Interpolation on one fixed interval of positive density for \(\mu_0\) gives uniform operator bounds on the coefficients of \(C\).
Indeed its norm is at most \(2c+1\) on the support by continuity.

Use the functions \(\ell(\xi)\) and \(V(\xi)\) of the [real interval estimates](Yin_C_A2560_v1.md#negative-logarithms-on-real-intervals) and [product comparison (6)](Yin_C_A2560_v1.md#comparison-with-the-product-energy) in C2560.
Here \(\ell\) is the group logarithm of \(C(\xi)\) at generic rank and \(-\infty\) at lower rank, and \(V\) is the summed group trace of \(\log(I+z(\xi)^*z(\xi))\).
Those arguments before integration in the parameter use the coefficient and degree bounds for \(C\), generic ranks, the determinant sign for \(\Gamma\times\mathbb Z\) and a fixed disk containing the support with a neighborhood of radius one.
All hold here, with generic injectivity in the first case following from atomlessness and injectivity in the joint trace.
They give subharmonicity of \(V\) and, off a countable set on \(|\xi|\le R+1\),
\[
      V(\xi)+2\ell(\xi)\le O_{h,c}(1)
                         +r\log(1+\|T(\xi)\|_{2,\Gamma}^2/r).
                                                                    \tag{7}
\]
The same real interval estimates give an integral of \(\ell^-\) at most \(O_{h,c}(1+\log N_i)\) on each of \(U_i,V_i\), and a uniform bound on the mean of \(\ell^-\) on each circle of radius one centered in \([0,R]\).
On \(\mu_*\) the integral is \(O_{h,c}(1)\) as well.
In fact \(C(X_0)\) is an integral matrix over \(\Gamma\times\mathbb Z\) of norm at most \(2c+1\).
Its nonnegative omitted logarithm by [C1515](Yin_C_A1515_v1.md#integrality-of-the-sections) is \(\int\ell\,d\mu_0\) by the cyclic decomposition and atomlessness, using bounded positive parts and monotone truncation for negative parts.
Use \(\mu_*\le2\mu_0\).

For comparison on the extra intervals we need only a crude pointwise bound on \(V\).
On a fixed real interval of length \(l>0\) with density bounded below, divide into \(m+1\) equal pieces for \(m=\deg T\).
In the middle half of each piece choose a node where \(\|T\|_{2,\Gamma}^2\le O_{h,c}((m+1)E)\) by the integral bound.
For node number \(s\) starting at zero, the product of its distances to the other nodes is at least
\[
                (l/(2(m+1)))^m\,s!\,(m-s)! .
\]
On the disk of (7) the Lagrange numerator is bounded by \((2R+1)^m\).
Summing the interpolation bounds and using \(\sum_s 1/(s!(m-s)!)=2^m/m!\) and \(m!\ge(m/e)^m\) for \(m\ge1\) gives
\[
            \log(1+\|T(\xi)\|_{2,\Gamma}^2)
                                   \le O_{h,c}(1+\log(1+E)).
\]
The constant and zero cases satisfy the same bound directly.
Apply the submean inequality for \(V\) on the circles of radius one using (7).
This yields \(V(x)\le O_{h,c}(1+\log(1+E))\) for every \(x\) in the real support.

Subtract \(r\log(1+\|T(x)\|_{2,\Gamma}^2/r)\) from \(V(x)\).
On the base use (7), and on each extra interval take the smaller of the integrated bound from (7) and the pointwise bound just proved.
The total error is at most
\[
              O_{h,c}\left(1+\sum_{i\in J}\rho_i
                        \min\{\log N_i,\log(1+E)\}\right)
                  \le O_{h,c}(1+\sqrt{\psi(E)}).
\]
Indeed indices with \(E\ge E_i\) number at most \(\sqrt{\psi(E)}\) and each costs at most one.
All others cost at most \(2^{-i}\) each.
Integrate the subtracted term by Jensen on the probability \(\mu/k\), obtaining at most \(kr\log(1+c^2 E)\).
Absorbing a fixed multiple of \(\sqrt{\psi(E)}\) into \(\psi(E)+O_{h,c}(1)\) proves (6).

### Scope of the test

The family has a fixed order in the comparison group model and a fixed scalar coefficient cost for \(X\) at radius \(R\).
The integer Gram and series assertions hold with the same summed trace as in that group model.
Equation (6) is the column comparison in the polynomial algebra, with \(r\) columns there corresponding to \(kr\) ordinary columns upon actual substitution of \(X_0\).
There is no assertion about adding arbitrary matrix units to this algebra.
The exclusions use the full integral group basis of [C2563](Yin_C_A2563_v1.md#the-equality-case), even with negative coefficients and without an order assumption.
In contrast, the polynomial variable \(X\) is outside the additive span of the integral unitaries as in C2560, since the degree of \(U^*U\) is twice the degree of a nonzero polynomial \(U\).
This gives a model excluded by a group-specific constraint, without a counterexample to the two torsion-free assertions of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).

## Current assessment

[Selected decision](#decision-reviewed-threshold-models)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All claims for the two laws, including the prescribed coordinates, column tests and exclusions from weak limits. |
| argument | [Argument](#argument) | The whole construction and its links to the cyclic model, determinant series, column tests and group restrictions. |
| dependency | [C2563](Yin_C_A2563_v1.md#decision-reviewed-forests) | Weak limit obstruction for both regular selfadjoint and singular laws at equality. |
| dependency | [C2560](Yin_C_A2560_v1.md#decision-reviewed-polynomial-model) | Cycle expansion, integer coordinate construction, subharmonic estimates and comparison of the two product energies. |
| dependency | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | Divisibility of the traces of powers of the cyclic group matrix. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank with countably many exceptional parameters. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Determinant sign for the direct product with an infinite cyclic group. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Logarithm of the Laurent matrix symbol. |
| support | [C2559](Yin_C_A2559_v1.md#decision-reviewed-graph-energies) | Exact comparison on integral group matrices motivating the column tests. |

### Decision reviewed-threshold-models

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:33 |
| status | proved |
| reason | R2543 checked the two interval construction, both logarithmic losses, the prescribed coordinate pairings, the uniform column comparison and both exclusions. The construction is in the polynomial algebra and respects the indicated summed trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All claims for the two laws, including the prescribed coordinates, column tests and exclusions from weak limits. |
| argument | [Argument](#argument) | The whole construction and its links to the cyclic model, determinant series, column tests and group restrictions. |
| dependency | [C2563](Yin_C_A2563_v1.md#decision-reviewed-forests) | Weak limit obstruction for both regular selfadjoint and singular laws at equality. |
| dependency | [C2560](Yin_C_A2560_v1.md#decision-reviewed-polynomial-model) | Cycle expansion, integer coordinate construction, subharmonic estimates and comparison of the two product energies. |
| dependency | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | Divisibility of the traces of powers of the cyclic group matrix. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank with countably many exceptional parameters. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Determinant sign for the direct product with an infinite cyclic group. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Logarithm of the Laurent matrix symbol. |
| support | [C2559](Yin_C_A2559_v1.md#decision-reviewed-graph-energies) | Exact comparison on integral group matrices motivating the column tests. |
| review | [R2543](../audits/reviews/Yin_R_A2543_v1.md#finding) | All statements, including the arithmetic tests, both families of measures and the exclusions from weak limits. |
