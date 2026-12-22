---
author: Yin
---
# The logarithmic spectral tail on the integral Heisenberg group

The spectral mass of \(1-M(a-b)\) at singular values below \(e^{-t}\) has a leading term of order \(t^{-2}\) for every \(M>1/2\).
Every denominator of a rational rotation can contribute to the leading constant.
The formula also works at \(M=1\), where the mean logarithm of the shift weight vanishes.
It gives exactly the same leading constant for the approach of the quadratic observation to full rank.

I studied the infinite group for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), after computing the separate loss in the [finite quotients](Yin_C_A1205_v1.md#statement).
For related spectral mass of order \(|\log\epsilon|^{-2}\) under a functional central limit hypothesis and on a semidirect product by a hyperbolic matrix, see [KV17, Theorems 3.10 and 4.2](../audits/literature/KV17/readme.md#unaudited-discovery-overview).
Here the dynamics on the central fibers are rotations.
The proof counts gains of disjoint intervals using all the minors of a triangular inverse.
It then localizes the integral near rational rotation numbers.
For the determinant itself compare [Den11, Theorem 11(a)](../literature/pdf/Den11--arxiv-v2.pdf#page=20), and for the use of maxima in bidiagonal systems see [C855](Yin_C_A0855_v1.md#an-integrable-comparison).

## Statement

### A weight on a circle

Take the integral Heisenberg group with generators \(a,b,z\) and relations \(ab=zba\), \(z\) central.
Use its group trace \(\tau\).
Set \(R=a^{-1}b\), so \(a R a^{-1}=z R\).
Write \(\mathbb T=\mathbb R/\mathbb Z\) with probability Lebesgue measure, \(e(x)=\exp(2\pi\mathrm i x)\).
Take a bounded measurable weight \(f\) on the unit circle and put
\[
             X=1-a f(R),\qquad h(x)=\log|f(e(x))|,\qquad
             \lambda=\int_{\mathbb T} h .
\]
Assume \(h\in L^2(\mathbb T)\).
When \(\lambda=0\) assume in addition that \(f\) is a Laurent polynomial.
Define \(\epsilon=-1\) if \(\lambda>0\) and \(\epsilon=1\) otherwise.
For \(d\ge1\) take the profile
\[
             g_d(y)=\frac{\epsilon}{d}
                   \sum_{j=0}^{d-1}h((y+j)/d) .
\]
It has nonpositive mean.

For a real integrable circle function \(g\) of nonpositive mean, let
\[
       L(g,v)=\sup\sum_{I}\left(\int_I g-v\right),\qquad v\ge0,
\]
over finite families of disjoint arcs of the unit circle, allowing the empty family and ignoring endpoints.
Let \(\phi\) be Euler's totient with \(\phi(1)=1\).
Then
\[
                 c_f=2\sum_{d\ge1}\frac{\phi(d)}d
                                  \int_0^\infty L(g_d,v)\,dv          \tag{1}
\]
is finite.
It is positive exactly when \(|f|>1\) and \(|f|<1\) both occur on sets of positive measure.

### Three asymptotics

The operator \(X\) is injective and \(\tau\log|X|=\lambda_+\), where \(s_+=\max(0,s)\).
For \(t\rightarrow\infty\) the following three expressions all tend to \(c_f\).
\[
 \begin{split}
        &t\left(\tfrac12\tau\log(X^*X+e^{-2t})-\lambda_+\right),\\
        &t^2\left(1-\tfrac12 F(e^t X\mid\varnothing)\right),\\
        &t^2\,\tau(\mathbf1_{[0,e^{-t}]}(|X|)).
 \end{split}                                                       \tag{2}
\]
Here \(F\) is the tracial quadratic point of [C1078](Yin_C_A1078_v1.md#what-the-points-are).

For \(f(u)=M(1-u)\), \(M>1/2\) real, one has \(X=1-M(a-b)\), \(\lambda=\log M\) and
\[
     c_f=\sum_{d\ge1}\frac{\phi(d)}{d^3}
             \left(\int_0^1
                \big(\epsilon\log(M^d|1-e(y)|)\big)_+\,dy\right)^2
                  >0 .                                             \tag{3}
\]
In this case the negative logarithm \((-\log|X|)_+\) has finite moment of order \(p>0\) exactly for \(p<2\).
In particular no positive power of \(|X|^{-1}\) is integrable.

## Argument

### Disjoint intervals in a triangular inverse

The pair \(R,z\) has Haar law on the two-torus, since every nonidentity monomial has trace zero by the three Heisenberg coordinates.
Products of functions of this pair and powers of \(a\) have trace zero at every nonzero total power of \(a\).
Indeed the homomorphism to \(\mathbb Z\) sending \(a,b\) to one annihilates both \(R,z\), and the corresponding circle action preserves trace.

Let \(N\ge1\).
On coordinates \(0,\ldots,N\) let \(X_N\) be the identity minus the forward shift with weights
\[
                        f(e(x-j\beta)),\quad 0\le j<N ,
\]
where \(x,\beta\) are independent uniform on \(\mathbb T\).
For fixed \(t>0\) put \(J(t)=\tfrac12\tau\log(X^*X+e^{-2t})\).
Then
\[
                   J(t)=\lim_{N\rightarrow\infty}
                \frac{1}{2N}\int\log\det(X_N^*X_N+e^{-2t}I)\,dx\,d\beta .
                                                                    \tag{4}
\]
For a fixed power of the squared matrix, diagonal entries away from the endpoints sum the closed paths of the bilateral system.
The shift conjugates multiplication by \(e(x-j\beta)\) to multiplication by \(e(\beta)e(x-j\beta)\).
Thus moving all shifts to one side gives exactly the Heisenberg multiplication rule.
Closed paths give the zero power of \(a\), and integration gives its trace by the joint Haar law.
These arguments apply to bounded measurable weights by the conjugation rule for spectral calculus.
The bounded number of boundary terms divided by \(N\) tends to zero.
Uniform polynomial approximation on a common compact interval for the squared singular values proves (4), since the regularization is fixed.

For real \(Z\in L^1(\mathbb T)\), write \(K_N(Z,t;x,\beta)\) for the maximum over families of disjoint nonempty intervals in the integer set \(\{0,\ldots,N-1\}\) of
\[
                    \sum_{I}\left(\sum_{j\in I} Z(x-j\beta)-t\right).
\]
The empty trial gives zero.
Put
\[
             k_t(Z,\beta)=\lim_{N\rightarrow\infty}
                        \frac1N\int K_N(Z,t;x,\beta)\,dx .
\]
This limit exists and
\[
          0\le k_t(Z,\beta)-\frac1N\int K_N(Z,t;x,\beta)\,dx
                                                          \le t/N.   \tag{5}
\]
Concatenation gives superadditivity after integration in \(x\), and cutting an optimizer at one boundary costs at most one extra penalty.
Comparing a long interval with complete blocks of length \(N\) and a remainder gives (5) and existence by letting \(N\) grow.
Also \(k_t\le\int Z_+\) and \(k_t\) changes by at most \(\|Z-\widetilde Z\|_1\) on replacing \(Z\) by \(\widetilde Z\).
The same bounds hold for the finite averages.

The inverse of \(X_N\) has entry at \(i,j\) equal to the weight product along \([j,i)\) for \(i\ge j\), zero otherwise.
For almost every \(x\) no weight vanishes.
The inverse is then diagonally similar to the lower triangular matrix of ones on and below the diagonal.
A minor with increasing columns \(j_l\) and increasing rows \(i_l\) of this last matrix is one precisely for
\[
                 j_1\le i_1<j_2\le i_2<\cdots<j_b\le i_b
\]
and is zero otherwise, by successive row differences.
Undoing the similarity multiplies the nonzero minors by the products on the indicated intervals.

Since \(\det X_N=1\), expanding the determinant in (4) by the minors of the inverse gives the sum of
\[
                 \exp\left(2\sum_{l=1}^b
                         \left(\sum_{j_l\le j<i_l} h(x-j\beta)-t\right)\right)
\]
over these choices, including the empty one.
Indeed factor off \(X_N^*,X_N\) and apply Cauchy–Binet to the identity plus the regularizing multiple of the inverse times its adjoint.
The largest term is \(\exp(2K_N(h,t;x,\beta))\).
Empty intervals do not help, and adjacent intervals can be merged to save one penalty.
For \(0<u<t\) bound the sum above by
\[
               \exp(2K_N(h,t-u;x,\beta))
                        \sum_{b=0}^{N+1}\binom{N+1}b^2 e^{-2bu}
              \le \exp(2K_N(h,t-u;x,\beta))(1+e^{-u})^{2N+2}.
\]
Taking the complement of an interval family changes the number of components by at most one.
It follows that \(K_N(h,t)\) differs from \(\sum_{j=0}^{N-1}h(x-j\beta)+K_N(-h,t)\) by at most \(t\).
Consequently for \(Z=\epsilon h\), writing \(k_t(\beta)=k_t(Z,\beta)\), (4) and (5) give
\[
                \int k_t\,d\beta
                  \ \le\ J(t)-\lambda_+
                  \ \le\ \int k_{t-u}\,d\beta+\log(1+e^{-u}).        \tag{6}
\]

### Rotation numbers close to one rational

Let \(a_0/d\) be reduced modulo one, using \(0/1\) for zero.
For fixed \(w\ne0\) we claim
\[
           k_t(a_0/d+w/t)\longrightarrow L(g_d,d|w|).               \tag{7}
\]
Consider first the maximum on a segment of length \(N=\lfloor Ht\rfloor\) for fixed \(H>0\).
After division by \(t\), and integration in \(x\), it converges to the corresponding integrated maximum on \([0,H]\) with score
\[
                 \sum_I\left(\int_I g_d(d x-d w s)\,ds-1\right).
                                                                    \tag{8}
\]
In this continuous version take the supremum over finite disjoint intervals.
It is measurable since one can take rational endpoints and the two boundary points.

For continuous \(Z\), the partial sums divided by \(t\) converge uniformly in the endpoint \(s\) and starting point \(x\) to the primitive in (8).
Indeed in a block of \(d\) successive steps the drift varies by at most \(d|w|/t\), while the rational part visits each translate by \(j/d\) once.
The block averages therefore give Riemann sums for the asserted integral, with a negligible final partial block.
The number of profitable intervals is bounded by the total positive variation of the scaled primitive, at most \((H+1)\|Z\|_\infty\), since each uses at least one unit of gain.
Uniform convergence thus bounds the upper limit of the maxima, and rounding the endpoints of any fixed finite family to the grid gives the lower limit.
For \(L^1\) functions approximate \(Z\) in \(L^1\) by continuous functions.
The change in either integrated maximum is bounded by \((H+1)\) times the approximation error, by integrating the sum of absolute errors.
This proves the finite-segment assertion.

The periodic function in (8) runs through one period in time \(1/(d|w|)\).
The maximum per unit time as \(H\rightarrow\infty\) equals \(L(g_d,d|w|)\).
Here are details allowing intervals to cross periods.
In coordinates of period one the penalty becomes \(v=d|w|\), and orientation and translation do not change the arc problem.
Replicating any finite arc family on successive periods gives the lower bound up to the two end effects.
For the upper bound take \(l\) complete periods and a union of \(b\) trial intervals.
Average its indicator over the \(l\) periods and view the result as a step function \(0\le h_0\le1\) on the circle.
Its total variation on the circle is at most \(2b/l\).
Indeed the jumps at the seams add after projection with absolute value at most the sum of their original absolute values, counting the two outside endpoints against zero.
Integrating the indicators of \(\{h_0>s\}\) for \(0<s<1\) gives \(h_0\).
The integral of their total variations equals the variation of \(h_0\), by summing across the finitely many jumps.
Each proper nonempty level set has twice as many jumps as components, ignoring isolated endpoints.
The full circle contributes nonpositive mean at zero variation.
Hence the average score is at most \(L(g_d,v)\).
An incomplete period contributes only bounded positive integral and can be split off at the cost of one additional penalty.
This proves the periodic limit, uniformly in the starting point for fixed \(d,w\).
Now (5) with \(N=\lfloor Ht\rfloor\) has error tending to \(1/H\) in the upper bound.
Letting \(H\) grow proves (7).

### Concentration near finitely many rationals

Given integers \(D\ge1\) and \(R_0>0\), let \(U_t(D,R_0)\) be the union of the circle intervals of radius \(R_0/t\) about rationals of denominator at most \(D\).
We prove
\[
           \sup_{t\ge1}t\int k_t\,d\beta<\infty,\qquad
           \inf_{D,R_0}\limsup_{t\rightarrow\infty}
               t\int_{\mathbb T\setminus U_t(D,R_0)} k_t\,d\beta=0.  \tag{9}
\]
The two signs of the mean and the zero mean require different estimates.

#### Nonzero mean

Put \(\lambda_0=|\lambda|>0\).
The mean of \(Z\) is \(-\lambda_0\).
If \(h\) has positive mean then \(Z\ge-B\), while for negative mean \(Z\le B\), for some \(B\ge1\) by boundedness of \(f\).
Take \(l=\lfloor t/(4B)\rfloor\) for large \(t\), and use a grid of blocks of length \(l\) on a segment whose length is a multiple of \(l\).
In both cases
\[
              k_t(\beta)\le\frac1l\int_{\mathbb T}
                    \left(\sum_{j=0}^{l-1} Z(x-j\beta)\right)_+dx.   \tag{10}
\]

Indeed when \(Z\ge-B\), take a maximizing family with the fewest intervals.
Any gap between consecutive intervals has sum strictly below \(-t\), since otherwise merging would be as good.
Hence the gaps have length greater than \(t/B\).
Round each interval **outwards** to whole grid blocks.
The intervals remain disjoint and the loss in their unpenalized sums is at most \(2Bl\) per interval.
When \(Z\le B\), every profitable interval has length greater than \(t/B\).
Round **inwards** to whole blocks, again losing at most \(2Bl\).
In each case this loss is covered by the removed penalty.
Sum the positive parts of all grid block sums, integrate in \(x\) and take the limit along multiples of \(l\), giving (10).

For \(H_0=Z+\lambda_0\) the functions \(H_0(x-j\beta)\) for distinct \(j\) are orthogonal on the two-torus by their distinct nonconstant Fourier frequencies.
Their sum has squared norm \(l\|H_0\|_2^2\).
Use \((s-a)_+\le s^2/(4a)\) for \(a>0\) in (10), with \(a=l\lambda_0\), to obtain the first bound of (9).
For the second, approximate \(H_0\) by a real trigonometric polynomial of zero mean and degree \(D\).
Outside \(U_t(D,R_0)\), for every \(1\le k\le D\), the absolute sum of the exponentials of frequency \(k\) along the block is at most
\[
                   \min(l,1/(2\|k\beta\|_{\mathbb T})),
\]
where the denominator uses distance to the nearest integer.
The geometric sum gives this bound, using \(|\sin\pi u|\ge2\|u\|_{\mathbb T}\).
Thus for the fixed polynomial and sufficiently large \(R_0\) its contribution is at most \(l\lambda_0/2\) there.
Apply the same square bound to the remaining sum with \(a=l\lambda_0/2\).
The resulting upper bound for the second scaled integral is a fixed constant times the squared \(L^2\) error of the polynomial, which can be arbitrarily small.

#### Zero mean

Here \(Z=h\) for a nonzero Laurent polynomial \(f\).
By factoring the polynomial and using its zero mean logarithm, write \(Z\) as a finite sum of
\(\log|1-\xi e(\pm x)|\), \(|\xi|\le1\).
Indeed the factors outside the circle give constants and factors of this form, as do the ones inside.
Each displayed logarithm has mean zero by the convergent logarithm series inside the disk and on its boundary by the doubling identity for \(\log|1-e(x)|\).
The latter is integrable and its mean equals twice its mean by factoring \(1-e(2x)\).
Thus all constant terms cancel.
If there are no such factors then \(Z=0\) and (9) holds.

Let \(b\ge1\) be the number of factors.
For \(0<\rho<1,\ |u|\le1\), one has
\[
            \log|1-u|\le\log|1-\rho u|-\tfrac12\log\rho ,
\]
since \(|1-\rho u|^2-\rho|1-u|^2=(1-\rho)(1-\rho|u|^2)\).
For a dyadic length \(l\) use \(\rho=\exp(-t/(2bl))\).
Every sum over at most \(2l\) successive steps, at any starting point, is at most
\[
        t/2+Z_l(\beta),\qquad
        Z_l(\beta)=b\sum_{k\ge1}\frac{\rho^k}{k}
                    \min(2l,1/(2\|k\beta\|_{\mathbb T})).
\]
This follows from the absolutely convergent logarithm series of the contracted factors.
Take \(B\ge1\) an upper bound for \(Z\).
Any profitable interval has length greater than \(t/B\).
Grouping the intervals by lengths in \([l,2l)\), their number in a segment of length \(N\) in each group is at most \(N/l\).
Hence
\[
                k_t(\beta)\le
                    \sum_{l\ {\rm dyadic},\ l\ge t/(2B)}
                               l^{-1}(Z_l(\beta)-t/2)_+.            \tag{11}
\]

Fix \(1<p<2\).
By integration on the circle the \(p\)-norm of the minimum in \(Z_l\) is at most \(C_p l^{1-1/p}\), uniformly in \(k\).
The sum of the weights without \(b\) is \(-\log(1-\rho)\le C_b(1+\log^+(l/t))\).
The \(p\)-norm triangle inequality and \((s-a)_+\le s^p a^{1-p}\) for \(s\ge0,\ a>0\) show that the contribution of length \(l\) to \(t\int k_t\) is at most
\[
                       C_{b,p}(l/t)^{p-2}(1+\log^+(l/t))^p .
\]
This is summable over the indicated dyadic lengths uniformly in \(t\), with arbitrarily small total for \(l/t\) sufficiently large.
For the remaining bounded range of \(l/t\), there are a bounded number of lengths and \(\rho\) is bounded away from one.
The sum of the weights at \(k>D\) tends uniformly to zero as \(D\) grows.
Outside \(U_t(D,R_0)\), choose \(R_0\) large enough for the first \(D\) terms to be at most \(t/4\), by the geometric sum bound.
Apply the \(p\)-norm estimate to the tail with threshold \(t/4\).
This gives an arbitrarily small remaining scaled integral and proves (9).

### Summing the profiles

For fixed \(D,R_0\) the intervals forming \(U_t(D,R_0)\), using reduced fractions, are disjoint for all large \(t\).
On each use the change of variables \(\beta=a_0/d+w/t\).
By (7), the bound \(k_t\le\int Z_+\) and dominated convergence,
\[
       \lim_{t\rightarrow\infty}t\int_{U_t(D,R_0)} k_t\,d\beta
           =2\sum_{d\le D}\frac{\phi(d)}d
                                \int_0^{d R_0} L(g_d,v)\,dv .
\]
These sums increase to (1), which is finite by (9).
The complement estimate in (9) gives \(t\int k_t\rightarrow c_f\).
In (6) take \(u=\sqrt t\) for \(t>1\).
It follows that \(t(J(t)-\lambda_+)\rightarrow c_f\).
By monotone convergence of the logarithms from above this implies \(\tau\log|X|=\lambda_+\), including injectivity.

By scalar spectral integration,
\[
                  -J'(t)=\tau((1+e^{2t}X^*X)^{-1})
                         =1-\tfrac12 F(e^t X\mid\varnothing).
\]
The right side is decreasing.
For \(0<\delta<1\), bound it below and above by its averages on \([t,(1+\delta)t]\) and \([(1-\delta)t,t]\), respectively.
After multiplication by \(t^2\) their limits are \(c_f/(1+\delta)\) and \(c_f/(1-\delta)\).
Letting \(\delta\downarrow0\) proves the second limit.
Writing \(b(t)=\tau(\mathbf1_{[0,e^{-t}]}(|X|))\), comparison of the integrands gives
\[
           -J'(t+\sqrt t)-e^{-2\sqrt t}\le b(t)
                          \le(1+e^{-2\sqrt t})(-J'(t-\sqrt t)).
\]
This proves the last limit.

If \(Z\le0\) almost everywhere, every arc trial is nonpositive.
If \(\{Z>0\}\) has positive measure, some interval has strictly positive integral.
Otherwise integration of each nonnegative step function on intervals against \(Z\) would give a nonpositive value, and continuous approximation of the positive set in the finite measure \(|Z|\,dx\) would give a contradiction.
This one arc in the \(d=1\) term gives strict positivity of (1).
By the choice of sign this is exactly the two-set condition in the statement.

For \(f(u)=M(1-u)\) the circle logarithm is square integrable and has mean \(\log M\) by the doubling calculation.
Factoring over the \(d\)-th roots gives
\[
                   g_d(y)=\frac{\epsilon}{d}
                                   \log(M^d|1-e(y)|).
\]
The positive part is supported on a single arc or is zero.
Thus \(L(g_d,v)=(\int (g_d)_+-v)_+\), since the single arc realizes the total possible positive integral with the least nonzero penalty.
This gives (3).
At \(M>1/2\) both sets have positive measure.
Integrating the tail in (2) against \(p t^{p-1}\) proves the moment assertion, and any positive power of the inverse dominates every logarithmic power at zero.

## Current assessment

[Selected decision](#decision-reviewed-rotation-tail)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:00 |
| status | open |
| reason | I submit the spectral asymptotic, its constant and the moment threshold, including the zero-mean Laurent polynomial case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weights, rational profiles, three equivalent leading constants, determinant and moments. |
| argument | [Argument](#argument) | Triangular minors, periodic optimization, localization at nonzero and zero drift, spectral comparison and positivity. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Normalization and represented formula for the quadratic point in the second limit. |

### Decision reviewed-rotation-tail

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:08 |
| status | proved |
| reason | I accept the interval comparison and the localization at rational rotations in both drift regimes. The integrated estimate gives the three limits by monotone comparison, and the explicit nonzero constants give the sharp moment tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weights, rational profiles, three equivalent leading constants, determinant and moments. |
| argument | [Argument](#argument) | Triangular minors, periodic optimization, localization at nonzero and zero drift, spectral comparison and positivity. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Normalization and represented formula for the quadratic point in the second limit. |
| review | [R1157](../audits/reviews/Yin_R_A1157_v1.md#finding) | Full statement, proof, normalization of the quadratic observation and stated source comparisons. |
