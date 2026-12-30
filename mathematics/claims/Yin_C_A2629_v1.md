---
author: Yin
---

# Testing the logarithm on one cyclic orbit of finite integral columns

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
[C2628 v2](Yin_C_A2628_v2.md#statement) bounds the normalized Gram matrices for pairs of real regularizations on a conjugate of the original subgroup.
I use narrow spectral intervals instead.
One cyclic orbit in that same conjugate suffices, with a different linear combination of its translates allowed for every interval.

## Statement

### A finite quantity

Let \(A\in M_k(\mathbb ZG)\) be injective for any discrete group \(G\).
Use left convolution, regular trace \(\tau\) summed over matrix diagonals as \(\mathrm t\), and \(\mathcal P\) for the integral of the logarithm on the positive singular spectrum.
Let \(K\) be the smallest power of two at least \(2k\).
First put
\[
           A_0=A\oplus I_{K-k},\qquad X=(1-w)A_0
\]
over \(G\times\langle w\rangle\) with \(w\) a new infinite cyclic generator.
Apply [C2601](Yin_C_A2601_v1.md#statement) to this \(K\)-square input \(X\) without any further padding.
In the notation of C2628 v2, use
\[
 \begin{split}
       H&=G\times\langle w\rangle\times\langle v\rangle,\qquad
       \Gamma=H*F_{3K},\\
       D&=|XU|^2,\qquad Z=\sqrt K XUV,\qquad M=Z^*Z,\qquad
       g=s_{11}^{-1} w s_{11}.
 \end{split}
\]
Here \(v\) is the independent cyclic letter in \(U\), and \(s_{11}\) is the first of the three letters in the first entry of \(V\).
In particular \(g\) has infinite order.
Fix the integer
\[
                      L=36K^2(\|A\|_{\ell^1}+K)^2 ,
\]
where \(\ell^1\) sums all absolute coefficients.

For a finite column \(z\) on \(\Gamma\), let \(\|z\|_2\) be its Euclidean coefficient norm.
For each right orbit \(x\langle g\rangle\) choose a representative \(x\).
Take the single circle maximum
\[
    U_g(z)=\max_{\theta\in\mathbb R}
       \left(\sum_{i,x}
              \left|\sum_l z_i(xg^l)e^{il\theta}\right|^2
       \right)^{1/2},                                                \tag{1}
\]
where \(i\) ranges over the output coordinates and \(x\) over the representatives.

For every even integer \(n\ge4\), use \(h=n(L+1),\ d=2^{8h}L^{2h}\).
Take the \(2K\)-row integral columns \(z_j\) of (9) below, for \(1\le j<n/2\).
They are the first columns of stacks of two explicit integer polynomials in \(M\), of degree less than \(2h\).
Their coefficient sums are at most \(d(9^h+1)(1+nL+j)\).
Put
\[
     S_n=\frac1{d^2}\sum_j\|z_j\|_2 U_g(z_j),\qquad
     B(y)=\frac1K\mathrm t\log\big((M+1/2)(M+y)^{-1}\big).
\]
Then
\[
        \boxed{\quad\frac{B(1/n)-12}{30}
                  \le S_n\le9(B(1/n)+16),\qquad
           \frac1{d^2}\sum_j\|z_j\|_2^2\le 24.\quad}                  \tag{2}
\]
For the test of boundedness one can replace each maximum by the maximum over \(128h^2\) equally spaced angles at a loss of at most a factor of two.
Thus at each \(n\) the computation requires only finitely many group word equalities and finite scalar operations for the grid test, with no assumption that the word problem is decidable.

### Scope and a limitation of stronger tests

Boundedness of \(S_n\) is equivalent to \(\mathcal P_G(A)>-\infty\).
Across the torsion-free class, testing this boundedness for each injective input suffices for individual finiteness on all integral matrices.
A uniform bound on \(S_n\) for injective inputs at each fixed \(k,\|A\|_{\ell^1}\) and all \(n\) is equivalent to the corresponding uniform lower bound on that class.
The comparisons preserve explicit bounds.
The new group \(\Gamma\) is torsion-free when \(G\) is.
The estimates do not assume nonnegativity of the determinant logarithm.

For one **fixed** torsion-free example with \(\mathcal P_G(A)=0\), \(S_n\) is bounded but for all sufficiently large even \(n\)
\[
          \max_j\frac{U_g(z_j)}{\|z_j\|_2}\ \ge c\log n,\qquad
          \frac1{d^2}\sum_j U_g(z_j)^2\ \ge c\log\log n              \tag{3}
\]
for a constant \(c>0\).
Thus bounding the squared maxima before applying Cauchy–Schwarz would be too strong even for this one input.
I do not obtain a general bound on the weighted sum in (2).

## Argument

### One orbit in the receiving space

The product trace gives the law of \(|X|\) as the product of independent \(|1-w|\) and \(|A_0|\) with normalized matrix trace for the latter.
The first factor has no kernel and mean logarithm zero by the [circle calculation in C2449](Yin_C_A2449_v1.md#rows-and-a-variational-bound).
Thus \(X\) is injective and \(\mathcal P(X)=\mathcal P(A)\), allowing negative infinity.
By C2601 (1), \(Z\) is injective, \(\|Z\|_{\ell^1}\le6K(\|A\|_{\ell^1}+K)\), and \(\|M\|_{\ell^1}\le L\).
Use the normalized law \(\mu\) of \(M\).
For \(z=-x+iy,\ y>0\) put
\[
  m=\int(t+z)^{-1}\,d\mu(t),\quad b=-\Im m,\quad
  s=zm,\quad u=(z+2/m)/(9K),\quad
  W_{x,y}=y((M-x)^2+y^2)^{-1}.
\]
The scalar \(b>0\) is the common diagonal of \(W_{x,y}\) by [C2628 v2](Yin_C_A2628_v2.md#finite-integral-columns-at-different-scales).
Use (7) and (8) of [that claim](Yin_C_A2628_v2.md#complex-shifts-and-arbitrary-spectral-weights).
In particular
\[
     |s-2|\le2,\qquad
     \tau_D|u(D+u)^{-1}|^2\le (|2+s|^2/2)-2\le4\Re s,                \tag{4}
\]
where \(\tau_D\) denotes the normalized trace on the receiving space.

Let \(J\) include the orbit with inputs \((1,g^l)\), \(l\in\mathbb Z\).
Right translation by \(s_{11}^{-1}\) carries these to the inputs \((1,s_{11}^{-1}w^l)\).
They lie in the first incoming family of C2628 v2 at the output \(H\).
Right translation commutes with \(M\).
Write
\[
           \mathcal R(x,y)=\sqrt{b\,\|J^*W_{x,y}J\|}.
\]
On \(0<y\le x\le1/2\) I claim
\[
     \frac{|m|-\sqrt2 b}{\sqrt6}\le\mathcal R(x,y)
                             \le\sqrt{3/2}\,|m|.                       \tag{5}
\]
Indeed by the one-family case of (7) of C2628 v2, the compressed operator is unitarily equivalent to
\[
     \frac1{9K}\left(2\frac{\Im u}{|u|^2}I+
                 (\Im u)\,J_0^*|D+u|^{-2}J_0\right),                 \tag{6}
\]
where \(J_0\) includes the vectors \((1,w^l)\) on the receiving space.
Here
\[
 \frac{2b}{|m|^2}\le9K\Im u=y+\frac{2b}{|m|^2}\le\frac{3b}{|m|^2},
\]
using \(y|m|^2\le b\) by Cauchy–Schwarz.
Bounding the parenthesis in (6) by \(3I/\Im u\) proves the upper bound.

For continuous \(f\), \(J_0^* f(D)J_0\) on the circle acts by the multiplier
\[
               \frac1K\mathrm t_G
                    f\big(|1-e^{i\theta}|^2 A_0^*A_0\big).           \tag{7}
\]
Here \(\mathrm t_G\) sums the group trace on the \(K\) coordinates.
Indeed \(f(D)=U^* f(X^*X)U\).
Conjugation by the diagonal powers of \(v\) gives nonzero \(v\)-exponent to the off-diagonal entries before mixing.
Those entries vanish on compression to the powers of \(w\).
The remaining ones are averaged with weights \(1/K\) by the numerical unitary.
Compression removes every nonidentity \(G\)-coefficient, and Fourier transformation in \(w\) gives (7), first for polynomials and then by uniform approximation.

When \(-\Re u\in[0,4]\), choose \(|1-e^{i\theta}|^2=-\Re u\).
Since \(A_0\) has at least \(K/2\) identity coordinates from padding, the continuous multiplier for \(f(t)=|t+u|^{-2}\) reaches at least \(1/(2(\Im u)^2)\).
This gives \(\mathcal R\ge |m|/\sqrt6\).
The case \(-\Re u\ge4\) cannot occur.
Otherwise \(|u|\ge4\), and on the padded part \(D\) in its spectral representation takes values in \([0,4]\).
Thus the second moment in (4) is at least \(1/8\), giving \(|s|\ge1/32\).
But then
\[
          |u|\le\frac{|z|}{9K}(1+2/|s|)
              \le\frac{65\sqrt2}{18K}<4
\]
since \(K\ge2\).
Finally if \(\Re u>0\), then \(\Re m>0\).
The inequality \(\Re(zm)\ge0\) implies \(\Re m\le yb/x\le b\), so \(|m|\le\sqrt2 b\).
This completes (5).

### An integral of the scalar transform

Use the normalized spectral measure \(\mu\) of \(M\).
We give the scalar comparison for any probability on a bounded positive interval, possibly including zero, whose transform satisfies the bound in (4).
For \(a=1/2,\ 0<y<a\) let
\[
           B(y)=\int\log\frac{t+a}{t+y}\,d\mu(t).
\]
In integrals over \(y\le x\le a\) evaluate \(m\) at \(-x+iy\).
Then
\[
 B(y)-6\le\int_y^a |m|\,dx\le B(y)+6+3\pi .                           \tag{8}
\]
Indeed \(\int_y^a b\,dx\le\pi\) by integrating \(y/((t-x)^2+y^2)\).
The inequality \(\Re(zm)\ge0\) gives \(\Re m\le yb/x\le b\).
Consequently
\[
                       -\Re m\le |m|\le -\Re m+3b .
\]
Integrating the real part explicitly gives
\[
                 \int_y^a -\Re m\,dx
                   =\int \log\frac{|t-a+iy|}{|t-y+iy|}\,d\mu(t).
\]
The ratio \(|t-y+iy|/(t+y)\) lies between \(1/\sqrt5\) and \(\sqrt2\) by squaring.
The numerator \(|t-a+iy|\) is at most \(\sqrt2(t+a)\), and
\[
          \frac{t+a}{|t-a+iy|}\le3\max(1,a/|t-a|).
\]
For \(r>0\), on \(|t-a|\le r\) the Poisson kernel without its factor \(1/\pi\) at center \(a\) and height \(r\) is at least \(1/(2r)\).
By \(|zm|\le4\) this gives mass at most \(8r/a\).
Integration of \(\min(1,8e^{-v})\) for \(v\ge0\) bounds the mean of \(\log^+(a/|t-a|)\) by \(1+\log8\).
The total error is at most \(\log3+1+\log8+\tfrac12\log5<6\).
This proves (8).

### Integral columns for the scalar kernels

Use \(n\ge4\) even, \(h=n(L+1)\), \(1\le j<n/2\), and
\[
 P_j(t)=1+(nt-j)^2,\quad
 X_j(t)=1-\frac{2(nt-j)^2}{h^2},\quad
 Y=1+\frac{2}{h^2},\quad
 Q_j(t)=\frac{1-T_h(X_j(t))/T_h(Y)}{P_j(t)} .
\]
Here \(T_h\) is the Chebyshev polynomial of the first kind.
This is the [residual calculation of C349](Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) at the endpoints \(1,\sqrt{1+h^2}\), applied to \(P_j\).
On \(0\le t\le L\), \(|X_j(t)|\le1\) and \(T_h(Y)\ge3\).
For the latter bound put \(Y=\cosh r\) and use \(\cosh(hr)-1\ge h^2(\cosh r-1)\) by the power series.

Since \(Y-X_j=2P_j/h^2\), \(Q_j\) is a rational-coefficient polynomial of degree at most \(2h-2\).
Use \(t/L\) as polynomial variable.
The sums of the absolute coefficients of \(X_j\) and of the constant \(Y\) are at most three, and that of \(T_h\) in its own variable is at most \(3^h\) by the recurrence.
The quotient of a difference of powers of degree \(l\) by \(Y-X_j\) has sum at most \(l3^{l-1}\).
Applying this to \((T_h(Y)-T_h(X_j))/(Y-X_j)\) and multiplying by \(2/(h^2T_h(Y))\) shows that the sum for \(Q_j\) is at most \(9^h\).

Round each coefficient of \(Q_j\) in \(t/L\) to the nearest multiple of \(2^{-8h}\), resolving ties upwards.
Call the result \(\widehat Q_j\) and set
\[
                 d=2^{8h}L^{2h},\qquad R_j=d\widehat Q_j\in\mathbb Z[t] .
\]
On \([0,L]\) this rounding changes \(P_j Q_j\) by at most \(2h(1+h^2)2^{-8h}<1/6\) for \(h\ge2\).
Since \(2/3\le P_j Q_j\le4/3\),
\[
                 \tfrac12\le P_j R_j/d\le\tfrac32 .
\]
Take the column
\[
                z_j=\binom{R_j(M)}{(nM-jI)R_j(M)}\iota_1 ,             \tag{9}
\]
where \(\iota_1\) includes the first input copy.
The full stacked matrix before selecting this column has a Gram matrix which, divided by \(d^2\), lies between \(\tfrac14P_j(M)^{-1}\) and \(\tfrac94P_j(M)^{-1}\).
The column uses at most \(2h-1\) successive factors from \(M\).
Its coefficient sum is at most \(d(9^h+1)(1+nL+j)\) by expanding in \(M/L\) and applying to the unit column, using \(\|M\|_{\ell^1}\le L\).
Thus the logarithms of this bound and of \(d\) grow at most linearly in \(n\) at fixed \(L\).

For any such finite column \(z\), right translating by the powers of \(g\) acts separately on the right orbits \(x\langle g\rangle\) of each output copy.
For a finite scalar list \((a_l)\), the image under \(z\) of \(\sum_l a_l\delta_{g^l}\) has Fourier series on these orbits obtained by multiplying each of the series in (1) by \(\sum_l a_l e^{il\theta}\).
Integration of the squared lengths and density of trigonometric polynomials show that the operator norm of this restriction is exactly \(U_g(z)\).
In particular \(U_g(z)^2\) is the norm of the compressed Gram matrix on that orbit.
Representatives affect each series only by a unit-modulus factor.

One can also use a finite grid.
The homomorphism counting the exponent of \(w\) sends \(g\) to one and takes every term of \(M\) to \(0,1\) or \(-1\).
Choose representatives with exponent zero by multiplying each occupied label on the right by the inverse of the corresponding power of \(g\).
Two labels lie in the same orbit exactly when these representatives agree.
For (9) all frequencies are then between \(-2h\) and \(2h\).
Each vector Fourier coefficient has length at most \(U_g(z_j)\), by integration, so the derivative of the vector series has norm at most \((4h^2+2h)U_g(z_j)\).
Using \(128h^2\) equally spaced angles approximates its maximum from below within a factor of two by the nearest grid point.

### Summing the intervals

Set \(y=1/n,\ a=1/2\), and use \(x\) in the \(j\)-th interval \([jy,(j+1)y]\).
The positive operators \(W_{x,y}\) and \(W_{jy,y}=nP_j(M)^{-1}\) compare in both directions within a factor three by the scalar inequality \(1+(v+t)^2\le3(1+v^2)\) for \(|t|\le1\).
Use the Gram comparison after (9) first at one unit input and then on the orbit of \(g\).
For \(a_j=\|z_j\|_2/d,\ u_j=U_g(z_j)/d\), this gives
\[
  \frac1{12}\int_{jy}^{(j+1)y}b\,dx\le a_j^2
                         \le\frac{27}4\int_{jy}^{(j+1)y}b\,dx,\qquad
  \frac1{12}\int_{jy}^{(j+1)y}\mathcal R\,dx\le a_j u_j
                         \le\frac{27}4\int_{jy}^{(j+1)y}\mathcal R\,dx.
                                                                    \tag{10}
\]
Indeed the respective bounds hold pointwise for the integrands multiplied by \(y\), taking the geometric mean of the two comparisons for the second assertion.
In particular \(\sum_j a_j^2\le27\pi/4<24\).
By (5), (8) and \(\int_y^a b\,dx\le\pi\),
\[
 \frac{B(y)-6-\sqrt2\pi}{12\sqrt6}\le S_n
                      \le\frac{27}4\sqrt{3/2}\,(B(y)+6+3\pi).
\]
Using \(S_n\ge0\) as well gives (2).

The increasing limit as \(y\downarrow0\) is
\[
 \lim_{y\downarrow0}B(y)
       =\frac{\mathrm t\log(M+1/2)}K-\frac2K\mathcal P_G(A)
                         -\log K-2\ell_3,\qquad 0\le\ell_3\le\log3 .
\]
This follows from spectral integration and [C2601 (1)](Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest).
The first term lies between \(-\log2\) and \(\log(L+1/2)\).
This proves the individual and uniform comparisons for injective inputs.
All extensions used preserve torsion-freeness by direct and free products.
The [injective reduction in C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions) gives the assertions for the full class, with the maximum over smaller ranks at the bounded-complexity step.
The calculation for each injective input is valid without assuming rank integrality on its ambient group.

### Why the squares of the maxima do not suffice

Take the scalar \(A=1-(1-x_0)U_0\) on \(\mathbb Z\wr\mathbb Z\) with shift \(U_0\) and origin lamp \(x_0\).
The group is torsion-free by projection to the shift.
By [C1849 (1)](Yin_C_A1849_v1.md#statement) at drift zero it is injective with zero logarithm and
\[
             \tau\mathbf1_{[0,e^{-T}]}(A^*A)\asymp T^{-2}
                         \quad(T\longrightarrow\infty).
\]
Here and below the notation means upper and lower bounds by fixed positive multiples for all sufficiently large arguments.

For \(D\) the same estimate holds in normalized trace.
Indeed the identity padding leaves the order of the tail unchanged, and the factor \(|1-w|^2\) is at most four.
For the upper bound split at \(|1-w|^2\le e^{-T/2}\), an event of probability \(O(e^{-T/4})\), and otherwise use the tail before multiplication at \(e^{-T/2}\).
Consequently \(p_D(t)=\tau_D(t/(D+t))\) satisfies \(p_D(e^{-T})\asymp T^{-2}\), bounding below on \([0,e^{-T}]\) and above by splitting at \(e^{-T/2}\).

Put \(p(t)=\int t/(\lambda+t)\,d\mu(\lambda)\).
For \(t=e^{-T}\), (7) of C2628 v2 gives
\[
              p(t)=p_D\!\left(\frac{t(1+2/p(t))}{9K}\right).
\]
The argument is at least \(t/(3K)\).
By that lower bound and monotonicity \(p(t)\ge c_1 T^{-2}\), so the argument is at most \(C t T^2\).
It follows that \(p(e^{-T})\asymp T^{-2}\) and
\[
                          \mu([0,e^{-T}])\asymp T^{-2} .             \tag{11}
\]
Indeed the mass lies between \(p(e^{-2T})-e^{-T}\) and \(2p(e^{-T})\).

Take \(T\) running through powers of two above a sufficiently large fixed constant and with \(2T\le\tfrac12\log n\).
Set
\[
           r=\lceil ne^{-2T}\rceil/n,\qquad
           R=\lceil ne^{-T}\rceil/n .
\]
Then \([r,R]\) is a union of mesh intervals of (10), and the interiors for distinct choices are disjoint.
The endpoints are within factors two of the indicated exponentials.
For \(y=1/n\),
\[
         \int_r^R b\,dx\le C T^{-2},\qquad
         \int_r^R |m|\,dx\ge c_2/T .                                  \tag{12}
\]
For the first inequality, spectral values \(t\le2R\) cost at most \(\pi\mu([0,2R])\), and the remaining kernels integrate to at most \(4yR/t^2\) each.
This is bounded by an absolute multiple of \(R/(t+R)\) there.
For the second inequality bound below by the integral of \(-\Re m\), which is the mean of
\[
                     \log\frac{|t-R+iy|}{|t-r+iy|}.
\]
On \(0\le t\le r\) this is at least \(T/2\) for large \(T\) because the numerator is at least \(R-r\) and the denominator at most \(\sqrt2 r\).
This gives a contribution of at least \(c_3/T\) by (11).
On \(t>2R\) the negative part is at most \(\log(t/(t-R))\le2R/t\), of mean \(O(T^{-2})\) there.
On \(r<t\le2R\) the negative part is at most \(\log 3+\log^+(R/|t-R|)\).
The measure of this interval is at most \(C T^{-2}\), and the same Poisson bound as in the proof of (8) gives \(\mu(|t-R|\le R e^{-v})\le8e^{-v}\).
Integrating the smaller of the two bounds for \(v\ge0\) costs \(O(T^{-2}\log T)\).
This proves (12).

For each such block of indices (5), (10) and (12) now yield
\[
                  \sum a_j u_j\ge c_4/T,\qquad
                  \sum a_j^2\le C T^{-2}.
\]
All \(a_j\) are positive by (10).
The maximum of \(u_j/a_j\) is at least a constant times \(T\), and \(\sum u_j^2\) is bounded below by a positive constant by Cauchy–Schwarz.
Taking the largest permitted \(T\) for the first bound and summing the second over all the blocks proves (3).

## Current assessment

[Selected decision](#decision-reviewed-cyclic-window)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One cyclic orbit of explicit integral columns gives equivalent individual and uniform tests, with a fixed torsion-free example separating the weighted sum from the squared maxima. |
| argument | [Argument](#argument) | Complex shifts and the circle multiplier, comparison with a logarithmic integral, rounding, discretization at every even resolution and the disjoint scales of the example. |
| dependency | [C2628 v2](Yin_C_A2628_v2.md#decision-reviewed-exceptional-orbit) | Equal diagonal transforms, incoming family compression at complex shifts, and the estimate (8) and its second moment calculation. |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | Forest construction and identity (1), including coefficient costs and logarithm normalization. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Circle logarithm for the independent central binomial. |
| dependency | [C349](Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) | Chebyshev residual on the interval of squared endpoints. |
| dependency | [C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Class-wide passage to injective inputs. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Integral torsion-free example at drift zero including (1) with its positive leading constant. |

### Decision reviewed-cyclic-window

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:35 |
| status | proved |
| reason | The one-family compression and padding give both directions at every interval. The fixed example has bounded weighted sums and divergent sums of squared maxima, so the two tests are separated even for an injective scalar with zero logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One cyclic orbit of explicit integral columns gives equivalent individual and uniform tests, with a fixed torsion-free example separating the weighted sum from the squared maxima. |
| argument | [Argument](#argument) | Complex shifts and the circle multiplier, comparison with a logarithmic integral, rounding, discretization at every even resolution and the disjoint scales of the example. |
| dependency | [C2628 v2](Yin_C_A2628_v2.md#decision-reviewed-exceptional-orbit) | Equal diagonal transforms, incoming family compression at complex shifts, and the estimate (8) and its second moment calculation. |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | Forest construction and identity (1), including coefficient costs and logarithm normalization. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Circle logarithm for the independent central binomial. |
| dependency | [C349](Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) | Chebyshev residual on the interval of squared endpoints. |
| dependency | [C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Class-wide passage to injective inputs. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Integral torsion-free example at drift zero including (1) with its positive leading constant. |
| review | [R2611](../audits/reviews/Yin_R_A2611_v1.md#finding) | Isolated independent review of the entire comparison, including the grid, both uniform implications and the example. |
