---
author: Yin
---
# Independent review of the reversible column operations in C1319 v1

## Finding

At 2026-12-22T22:23 UTC I independently checked the full [statement](../../claims/Yin_C_A1319_v1.md#statement) and [argument](../../claims/Yin_C_A1319_v1.md#argument) in the working revision registered on 22 December 2026 at 22:19 UTC.
This finding includes the subsequent wording clarification that the coefficient sum of squares divided by \(n\) equals \(|X|_2^2\).
I verified that only this wording changed and that the displayed definition and all its uses agree.
I was the initial reviewing agent in a separate context and took no part in proof development.
I read the claim, its mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) at the relevant scope before comparing the applicable findings on the supporting claims.
I received no prior verdict on C1319, development dialogue or defense.

The proof establishes (1)–(3) with the stated simultaneous prefix bounds.
It characterizes vanishing for a fixed matrix and supplies no decision on the lower bounds in the Task.

### The two stacks

The left action of a subgroup \(H\) on each right coset \(Hx\) becomes its own regular action under \(\delta_{hx}\mapsto\delta_h\).
Direct sums preserve the norm and spectral projections, and the identity coset gives the original trace.
This checks both uses of the subgroup argument, for \(G\) and for the subgroup of the conjugates.

Replacing zero in the spectral law of \(A^*A\) by one gives injective \(T\) and \(\mathrm t\log T=2\mathcal P_G(A)\), even for a divergent negative integral.
For \(s\ge0\), subtracting \(\log(T+e^{-2s})\) from a common scalar upper bound permits monotone convergence.
This includes \(A=0\), where \(T=I\) and \(d(\infty)=1\).
Duplication doubles both the summed logarithm and the input count.
For injective \(A\) the extra row of \(F\) vanishes.

Write \(\sigma=\mathrm t/n\).
Each letter has ordinary determinant one for \(\sigma\), by unitarity or cancellation of the two logarithms.
For finite \(s\), multiplicativity gives
\[
  \sigma\log\bigl(U^*(T+e^{-2s})U\bigr)=2\log d(s).
\]
Scalar Jensen for the spectral probability measure bounds the squared root mean square below by \(d(s)^2\), and the operator norm dominates the root mean square.
Since \(\pi(U-A^*W)=\pi U\), the second Gram matrix equals the first plus \(K^*K\) for \(K=(I-\pi)(U-A^*W)\).
Passing to infinity for each fixed trial gives the lower bounds without interchanging an infimum and a limit.

### Approximation by words

An inverse prefix is the inverse endpoint times an original prefix.
Complete factors have norm \(1+o(1)\), so in sums, inverses and the four factors of the commutator only one unfinished factor costs \(2+o(1)\).
At scale \(\sqrt h\), subtracting the products of the two increments in opposite orders gives \(h[Z_1,Z_2]+o(h)\).
Rescaling and inversion give all real multiples.

The monic recurrence for the sum of reciprocal powers precludes a root of unity since \(6/5\) is a nonintegral rational.
Small nonzero angle differences and their multiples give the required \(h^2\) accuracy with unitary prefixes.
In the conjugated rotation the intermediate prefix norm is two and the endpoint is near \(I\).
The identity \(4DJD^{-1}-J=15E_{ij}\) and \(J\) give both matrix units, including for \(n=2\).
Coordinate translations realize every group element by the marking and preserve the prefix bound.
The diagonal bracket \(E_{ii}ab-E_{jj}ba\) minus the diagonal difference for \(ba\) gives \(E_{ii}(ab-ba)\).
Taking \(a=gw^{-1}\) and \(b=w\) gives the claimed conjugacy difference.

After cyclic reduction at most two of the four signed free letters are forbidden.
The first letters of nonzero powers of \(bc^{-1}\) belong to \(\{b,c\}\), and the last letters belong to \(\{b^{-1},c^{-1}\}\).
These choices prevent cancellation with either orientation of every nonidentity power of the reduced element, also when \(b=c^{-1}\).
An element reduced to one \(G\)-syllable contributes only nonidentity \(G\)-syllables in the reduced alternating product.
Between successive distinct conjugate factors the power of \(w\) has nonzero exponent, giving the asserted free product even with a finite cyclic factor.
The ranges of \(g_j(I-Q_j)\) lie in the mutually orthogonal spaces \(Q_j\ell^2\), and the other sum is bounded on \(\xi\) by \(\sum_j\|Q_j\xi\|\le\sqrt l\,\|\xi\|\).
Thus the mean costs at most \(2/\sqrt l\), which removes the conjugate term in norm.

Together with the scalar diagonal differences this gives the entire real trace-zero space after closure, since subtraction of \(\sigma(Z)I\) is continuous.
For fixed approximant \(Z\), the one-step error from \(e^{Z/k}\) is \(o(1/k)\).
Telescoping over at most \(k\) steps costs \(k\,o(1/k)\) times a bounded factor.
Uniform approximation of the exponential paths and the separate unfinished word on the right yield (4) and convergence of the endpoints.

### The upper bounds and the infinite word

The geometric sum in (5) gives \(I-A^*W_l=Y_l\).
Spectrally \(Y_l^2\downarrow\pi\), so \(T_l\ge T\).
Removing \(V\) by bounded invertible multiplicativity leaves a scalar logarithmic integral in \(A^*A\) with fixed positive cutoff.
Bounded convergence therefore gives \(d_l\downarrow d(s)\).
The matrix \(\log B_l=(\log d_l)I-\frac12\log Z_l\) has trace zero and is approximable by real polynomials in the real group ring matrix \(Z_l\).
The second Gram matrix at the ideal endpoint is \(B_l Z_l B_l=d_l^2 I\).
Comparison with \(T\) bounds both endpoint norms as claimed.

The spectral measure of \(B_l^2\) at \(C^*\xi\) has mass \(\|C^*\xi\|^2\) and first moment \(\|B_l C^*\xi\|^2\).
Its moment of order \(t\) is bounded by the mass to power \(1-t\) times the first moment to power \(t\), with zero vectors and endpoints immediate.
For \(C=FV,V\), (4) hence bounds every \(\|CU_j\|\) by
\[
 (2+\eta)\bigl(\max\{\|C\|,\|CB_l\|\}+\eta\|C\|\bigr).
\]
Choosing \(l\) first at fixed \(s,V\) and then \(\eta\) small absorbs both errors in (2), including the factor \(e^s\).
The actual rational endpoint uses \(W_l VU\), so its stack converges in norm by continuity at fixed \(l\).
Dropping the last row gives the upper bounds at infinity.
Approximating finitely many coefficients by dyadics controls operator norm by their total absolute error.
For a fixed prefix, \(|(Y_l-\pi)U_j|_2\le\|U_j\|\,|Y_l-\pi|_2\to0\) by bounded spectral convergence.
This suffices for the individual squared infimum.

Injectivity and invertibility give \(r=\|FV\|>0\).
Each appended segment is nonempty because its endpoint has norm at most \(r/2\) after \(FV\).
The \(3r\) bound on the segment tends to zero geometrically over successive segments, proving convergence along all prefixes.
The root mean square converse follows from (1).
Since \(\|U_j^{\pm1}\|\le2^{k_j}\), bounded \(k_j\) would give \(|FU_j|_2\ge 2^{-k_j}|F|_2\).
For \(s\ge1\) the integrand \(\log(x+e^{-2s})/s\) lies between \(-2\) and \(\log(\|T\|+1)\) on the spectral interval and tends to zero away from zero.
There is no atom at zero, so \(\log d(s)=o(s)\).
At \(s=2k_j\log 2\) the loss in the squared estimate is \(4^{-k_j}=o(d(s)^2)\) whenever \(k_j\to\infty\).
Taking logarithms yields (3) for every such word.

### Sources and limits

I checked the kernel and subgroup arguments directly and compared the corresponding scopes of [R1154](Yin_R_A1154_v1.md#finding) and [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
The latter includes the opening [C169 observation](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors).
No division-ring conclusion enters.
The retained FK52 proof uses trace cyclicity and the derivative of the traced logarithm for invertible products, which apply to this finite algebra with the [normalized determinant convention](../literature/MS24/Yin_U001.md#determinant-convention).
The inspected AP18 passages supply bounded spectral calculus with the normal trace.
I accept these source inputs at the recorded scopes without a new audit of the original proofs.
[BL07, Lemma 3.1](../literature/BL07/readme.md#unaudited-discovery-overview) is a comparison over positive bounded trials and supplies no word or prefix assertion.
I found no missing source input for the deductions and made no assessment of priority.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1319_v1.md#statement) | Both norms and both stacks for all parameters, arbitrary starting words, all prefixes, residual infima, convergence and (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1319_v1.md#argument) | Whole proof including Lie generation, conjugate averaging, path approximation, regularization, infinite concatenation and rate. |
| [Finding](#finding) | [C1203 v1](../../claims/Yin_C_A1203_v1.md#compression-of-the-squared-norm) | Equations (8)–(9) for the kernel correction and residual bound. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right coset copies of regular representations and trace and spectral preservation. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary determinant multiplicativity for bounded invertible factors with normalized trace. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#central-spectral-variables) | Bounded spectral calculus, projections and integration against spectral measures. |
