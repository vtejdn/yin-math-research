---
author: Yin
---

# Approximation at smaller regular rank and the slope of the archimedean tensor price

On 1 January 2027 UTC a strategic investigation for Yin examined what happens to [the height inequality for approximations of tensor powers](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) when ordinary rank is replaced by regular rank.
This arose on [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The proposed extension fails even on sparse invertible pencils on one torsion-free group.
Its optimal precision is the difference of the logarithms of two means of the positive singular values.
At any one prescribed exponential saving, qualitative uniform boundedness instead tests continuity of ranks.

## Statement

### The comparison being tested

The source conventions are those of the December 2026 preprints.
The calculations below do not assume the source proofs.

* In [Arithmetic tensor geometry, the rank bound with two errors](../literature/pdf/Ope26j.pdf#page=6), the original tensor is a product of shared indices.
  Each cut contains ordinary identity blocks, and the proof uses the divisibility of a nonzero minor.
* [Adelic comparison for tensors and Hodge filtrations, Theorem A.1](../literature/pdf/Ope26k.pdf#page=6) uses a totally imaginary number field.
  At an infinite place, put the two indices of an ordinary matrix a unit distance apart.
  Its local price at scale \(\lambda>0\) is
  \[
       (1+\lambda/2)\log\sum_{s_i>0}s_i^{\lambda/(1+\lambda/2)}
  \]
  for its singular values \(s_i\).
  Indeed, unitary maps and their inverses are contractions, so one can pass to a singular value decomposition and apply the stated direct sum rule to the scalar blocks.
  The simultaneous finite-place law and the two-index formula in terms of elementary divisors already occur in [Simultaneous adelic comparison and arithmetic tensor geometry, Theorem 1.3 and the paragraph on rank and height](../literature/pdf/Ope26v.pdf#page=3).
* [The arithmetic tensor curve I, Section 2](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13) treats extensions of a prescribed admissible Euclidean price.
  Take a nonzero rational matrix \(T\), use the number field \(\mathbb Q(i)\) with its unique infinite place, and test that place alone.
  Its weight is one.
  For two sites at distance one the price is the logarithm of ordinary rank.
  If for arbitrarily large \(m\) one can save at least \(m\delta\) in price on \(T^{\otimes m}\) while making the relative Frobenius error at most \(e^{-ma}\), with \(\delta,a>0\) fixed, the asserted bound is \(a\le h(T)\).
  For an integral array with positive content \(g\), the common greatest divisor of its entries, this height is \(\log\|T\|_2-\log g\), where the norm is the Euclidean norm of all its entries.

### Precision at a prescribed saving

Take \(0\ne T\in M_k(\mathbb ZG)\) with \(G\) discrete.
Write \(\mathrm t\) for the canonical group trace summed on matrix diagonals, in every size and on every direct power of \(G\).
Use the positive singular values of left convolution and put
\[
 R=\mathrm t\mathbf1_{(0,\infty)}(|T|),\qquad
 A=\|T\|_2=(\mathrm t|T|^2)^{1/2},\qquad
 \mu(E)=R^{-1}\mathrm t\mathbf1_E(|T|)\quad(E\subset(0,\infty)).
\]
Here \(E\) is Borel, \(0<R\le k\), \(A\) is the Euclidean norm of all coefficients and \(\mu\) is a probability.
All logarithms are natural.
Set \(\psi(p)=\log\int s^p\,d\mu(s)\) for \(p\ge0\), so that
\(\psi(0)=0\), \(\psi(2)=2\log A-\log R\) and
\(\int\log s\,d\mu(s)=\mathcal P_G(T)/R\).

Fix \(\delta>0\).
Let \(\beta_\delta(T)\) be the supremum of \(a\ge0\) for which at arbitrarily large integers \(m\) there is a bounded convolution matrix \(D\in M_{k^m}(\mathcal N(G^m))\) with
\[
  \operatorname{rk}_{G^m}D\le R^m e^{-m\delta},\qquad
  \|T^{\otimes m}-D\|_2\le A^m e^{-ma}.                             \tag{1}
\]
The rank is the summed trace of the initial support.
The zero choice gives \(a=0\).
Use \(\beta_\delta^{\rm fin}\) when \(D\) must have finite support and coefficients in \(\mathbb Q(i)\).
Write \(\beta,\beta^{\rm fin}\) for the corresponding suprema over all \(\delta>0\).
The proposed extension of the height bound uses the content of all integer coefficients of \(T\).

For every \(\delta>0\),
\[
 \begin{aligned}
 \beta_\delta(T)
 &=\tfrac12\psi(2)-
    \min_{0<p\le2}\left\{\frac{\psi(p)}p+
                  \delta\left(\frac1p-\frac12\right)\right\},\\
 \beta(T)&=\log A-\tfrac12\log R-\frac{\mathcal P_G(T)}R .
 \end{aligned}                                                       \tag{2}
\]
The first quantity is finite even when the second is infinite.
In terms of the infinite-place formula above, substitute the positive regular spectral measure for the counting measure and write
\[
 J_\lambda=(1+\lambda/2)\log \mathrm t |T|^{\lambda/(1+\lambda/2)},\qquad
 g_\lambda=\log R+\lambda\log A-J_\lambda .
\]
Then \(\beta_\delta=\sup_{\lambda>0}(g_\lambda-\delta)/\lambda\) and \(\beta=\lim_{\lambda\downarrow0}g_\lambda/\lambda\).
Indeed \(1/p-1/2=1/\lambda\) for \(p=\lambda/(1+\lambda/2)\), with \(p=2\) taken by a limit.
Thus each prescribed saving tests a family of scales, and their supremum gives the slope of the gap at zero.

For finite support on groups with infinite nonidentity conjugacy classes, the criterion (3) below is exact.
The height counterexample works even with denominators restricted to powers of any one prime.
Over all torsion-free inputs, finiteness of \(\beta^{\rm fin}\) and uniform bounds on it in size and total absolute coefficient sum are respectively equivalent to the two lower bounds of A0006.
For one fixed \(\delta>0\), qualitative uniform bounds on either \(\beta_\delta\) or \(\beta_\delta^{\rm fin}\) at every bounded complexity are equivalent to continuous rank for each integral template on the torsion-free marked spaces.
The final two subsections quantify the effects of approaching zero saving and restricting denominators.

## Argument

### Computation of the rate

The expression for the exponent comes from the classical Hoeffding bound for two product laws.
For comparison see Jakšić, Ogata, Pillet and Seiringer, [Proposition 2.2, (2.4)](../literature/pdf/JOPS12--arxiv-v2.pdf#page=7), [the commutative formula](../literature/pdf/JOPS12--arxiv-v2.pdf#page=35) and [Theorem 6.6](../literature/pdf/JOPS12--arxiv-v2.pdf#page=40).
At a spectral cut the two one-copy laws are \(\mu\) and \(s^2 e^{-\psi(2)}d\mu(s)\).
The first counts rank and the second counts squared error on the discarded set.
With these laws in the order \(\nu,\omega\) of that paper, the function in (W1) is
\[
 e(u)=\psi(2(1-u))-(1-u)\psi(2).
\]
Here \(0\le u\le1\), and continuity at the endpoints follows by bounded convergence.
When the positive singular value varies, this function is strictly convex by strict Hölder and differentiable inside, giving the strict inequality between the endpoint derivatives.
The substitution \(p=2(1-u)\) gives \(-2\beta_\delta\) in (2.4) at \(r=\delta\).
The source uses a strict asymptotic constraint on tests, as seen on p. 38 and in the remark on p. 41.
Here we give the calculation for (1), including its non-strict constraint, arbitrary convolution approximations and the constant case.
We use the same change of probability as in [C2483](Yin_C_A2483_v1.md#vectors-on-one-class-of-rows), without a restriction on the frequencies of row types.

Write \(Y=T^{\otimes m}\).
The positive singular spectrum of \(Y\) has mass \(R^m\) and conditional law that of the product of \(m\) independent samples from \(\mu\).
Indeed \(|Y|=|T|^{\otimes m}\) and the summed regular trace is the tensor product of the summed traces.
This keeps every nonzero singular value and excludes exactly the products with a zero factor.

For \(0<p\le2\) take \(x=(\psi(p)+\delta)/p\) and \(D=Y\mathbf1_{(e^{mx},\infty)}(|Y|)\).
By the \(p\)-moment its rank is at most \(R^m e^{-m\delta}\).
On the discarded interval, \(s^2\le s^p e^{m(2-p)x}\), whence
\[
 \|Y-D\|_2^2\le R^m \exp\{m(\psi(p)+(2-p)x)\}.
\]
After division by \(A^{2m}\) this proves the lower bound on \(\beta_\delta\) in (2).

Conversely, tilt \(\mu\) by the density \(s^p e^{-\psi(p)}\).
The mean and variance of \(\log s\) under this law are \(x_p=\psi'(p)\) and \(\psi''(p)\).
Differentiation is valid because \(s\) is bounded above and the power at zero dominates the first two powers of the logarithm locally uniformly in \(p>0\).
Put \(I_p=px_p-\psi(p)\).
For \(\eta>0\), the interval
\[
              [e^{m(x_p-\eta)},e^{m(x_p+\eta)}]
\]
has probability tending to one for the product of the tilted samples by Chebyshev's inequality.
Changing back, its spectral projection \(\pi\) for \(|Y|\) has trace at least \(R^m(1-o(1)) e^{-m(I_p+p\eta)}\).

If \(I_p<\delta\), choose \(\eta\) with \(I_p+p\eta<\delta\).
On the intersection of the range of \(\pi\) with \(\ker D\), the error agrees with \(Y\) and is bounded below in norm by the lower endpoint of the interval.
The intersection has trace at least \(\mathrm t\pi-\operatorname{rk}D\), by restricting \(D\) to the range of \(\pi\).
Consequently along every sequence satisfying the rank bound,
\[
 \liminf_m m^{-1}\log\|Y-D\|_2
   \ \ge\ \tfrac12\log R+x_p-I_p/2
\]
after \(\eta\downarrow0\).
This also holds for noncommuting \(D\).

The expression minimized in (2) tends to \(+\infty\) as \(p\downarrow0\) since \(\psi(p)\rightarrow0\).
Its derivative is \((I_p-\delta)/p^2\).
We have \(I_p\rightarrow0\) as \(p\downarrow0\), by dominated convergence applied to \(p(\log s)s^p\), and \(I_p'=p\psi''(p)>0\) unless \(s\) is constant.
For an interior minimum approach the root \(I_p=\delta\) from below.
Then \(x_p-I_p/2\) tends to the minimum.
If the minimum is at \(2\), approach \(2\) from below, obtaining \(x_2-I_2/2=\psi(2)/2\), also for constant \(s\).
This proves the reverse inequality.
The supremum of affine functions of \(\delta\) in (2) makes \(\beta_\delta\) convex, and it is finite and hence continuous on \((0,\infty)\).

Taking the supremum over \(\delta>0\) leaves \(\tfrac12\psi(2)-\inf_{p>0,\,p\le2}\psi(p)/p\).
By convexity this infimum is the right derivative at zero.
It equals \(\int\log s\,d\mu\) even if this is \(-\infty\), by monotone convergence of \((1-s^p)/p\) on \(s<1\) and bounded convergence on \(s\ge1\).
This proves the second identity in (2) and the asserted limit for \(g_\lambda/\lambda\).

### Finite support and small positive ranks

Suppose \(G\) has infinite conjugacy classes away from the identity.
For fixed \(\delta>0\), consider the following condition at one finite power.
There exist \(j\ge1\) and a finite matrix \(C\) over \(\mathbb Q(i)[G^j]\) with
\[
           0<\operatorname{rk} C\le R^j e^{-j\delta}.                \tag{3}
\]
If (3) fails, the only admissible finite-support \(D\) in (1) is zero, so \(\beta_\delta^{\rm fin}=0\).
If (3) holds, then \(\beta_\delta^{\rm fin}=\beta_\delta\).

To see this take \(m\) through multiples of \(j\), put \(b_m=R^m e^{-m\delta}\) and \(c_m=(\operatorname{rk} C)^{m/j}\).
Let \(K\) be the direct sum of \(\lfloor b_m/c_m\rfloor\) copies of \(C^{\otimes m/j}\).
Then \(b_m/2\le\operatorname{rk} K\le b_m\).
Use the spectral construction above at \(\delta'>\delta\), obtaining \(D_0\) of rank strictly below \(b_m/2\) for large \(m\).

We can write \(D_0=U K V\) with bounded rectangular convolution matrices.
In fact, choose \(u>0\) so that \(\mathbf1_{[u,\infty)}(|K|)\) has trace greater than \(\operatorname{rk}D_0\).
Every \(G^m\) has infinite conjugacy classes away from the identity, so each central element of its group von Neumann algebra has square-summable Fourier coefficients constant on conjugacy classes and is scalar.
Use [comparison in a finite factor](../audits/literature/AP18/Yin_U004.md#statement-and-use) after placing the two column spaces in a common matrix algebra, where normalization divides both traces by the same integer.
There is a partial isometry \(V\) from the initial support of \(D_0\) into this spectral projection of \(|K|\).
Writing \(K=W|K|\), let \(f(s)=1/s\) for \(s\ge u\) and zero otherwise.
Then \(U=D_0 V^* f(|K|)W^*\) gives \(UKV=D_0 V^*V=D_0\).

Approximate \(U\) in \(\|\cdot\|_2\) by a finite group-ring matrix \(U'\) over \(\mathbb Q(i)\), then approximate \(V\) by \(V'\) in the same way.
This is possible by density in the coefficient Hilbert spaces, and
\[
 \|UKV-U'KV'\|_2
 \le\|U-U'\|_2\|KV\|+\|U'K\|\|V-V'\|_2 .
\]
Thus we can make the added error smaller than any prescribed positive number for each \(m\).
The rank of \(U'KV'\) is at most \(\operatorname{rk}K\) by factorization, so any positive exponent strictly below \(\beta_{\delta'}\) is available under (3).
Let \(\delta'\downarrow\delta\) to conclude.
The construction gives no bound on denominators, support or the size of the intermediate matrices.

In particular \(\beta^{\rm fin}=\beta\) if for some \(j\) a finite matrix over \(\mathbb Q(i)[G^j]\) has positive rank strictly below \(R^j\), since (3) then holds for all small enough positive \(\delta\).
Otherwise \(\beta^{\rm fin}=0\).
For \(R>1\) the identity of size one suffices.
For \(R=1\) and integral ranks on all powers, the finite-support test at this input is vacuous.
For example \(T=2+g\) over the infinite cyclic group has nonconstant absolute value under Fourier transform, so \(\beta>0\) by strict Jensen, while every nonzero Laurent polynomial matrix on a direct power has rank at least one.
Indeed a nonzero entry vanishes on a Haar null set by induction on the number of variables, so \(\beta^{\rm fin}=0\) in this example even without the factor assumption.

For \(0<R<1\), one cannot round a decaying rank allowance up to one.
Instead, embed \(G\) in the first factor of \((G\times G)*\mathbb F_2\), and take \(C=T\otimes T\) on the two copies inside this one group.
Its rank is \(R^2<R\), so (3) holds at \(j=1\) for all sufficiently small \(\delta\).
The enlarged group has infinite conjugacy classes away from the identity and remains torsion-free if \(G\) was, by the [free product argument in C496](Yin_C_A0496_v1.md#consequences-for-torsion-free-determinant-class).
Indeed a cyclically reduced word of syllable length greater than one has powers of unbounded length.
For any nonidentity element take a free generator whose cyclic factor does not contain it.
Conjugating by increasing powers of that generator gives infinitely many reduced words.
Neither observation requires finite generation.
Subgroup inclusions preserve the regular spectral measure by right coset decomposition.
This step changes the group on which the approximants are allowed.

### Testing the proposed height bound

For an injective \(T\), the conjectural \(\beta^{\rm fin}\le h(T)\) would force
\[
             \mathcal P_G(T)/k\ \ge\ \log g-\tfrac12\log k           \tag{4}
\]
whenever the factor and rank conditions above hold.

The height can be logarithmic in the size on one fixed group.
By [C1222 (2)–(4)](Yin_C_A1222_v1.md#consequences), on one fixed finitely presented torsion-free group \(J\) there are boundedly invertible integral pencils at arbitrarily large sizes \(k\) with at most three terms per row, \(\|T\|_{\ell^1}\le3k\) and
\(\mathcal P_J(T)/k\le-k^\gamma\) for some \(\gamma>0\).
Use \(J*\mathbb F_2\) once for the whole family.
Then
\[
       h(T)\le\log(3k),\qquad
       \beta^{\rm fin}(T)\ge k^\gamma-\tfrac12\log k
\]
since \(A\ge1\).
For large \(k\) this violates (4), whatever the positive content.
The matrix size grows here, and every displayed example has finite logarithm.
This excludes even an upper bound polynomial in \(\log(2+k+\|T\|_{\ell^1})\) for the precision.
It gives no failure of either torsion-free question of A0006.

### Which weaker bounds remain

Set \(L=\|T\|_{\ell^1}\ge1\).
Since \(1\le A^2\le R\|T\|^2\le RL^2\), we have \(R\ge L^{-2}\).
A lower bound \(\mathcal P_G(T)\ge-F(k,L)\), with \(F\ge0\), gives
\[
             \beta^{\rm fin}(T)\le\beta(T)\le 2\log L+L^2 F(k,L).
\]
Conversely, test the direct sum \(T'\) of \(d=2L^2\) copies of \(T\) over \(G*\mathbb F_2\).
This multiplies \(R\) and \(\mathcal P\) by \(d\), and \(A\) by \(\sqrt d\).
It leaves \(\mu,\psi,\beta_\delta,\beta\) unchanged.
Since \(dR\ge2\), (3) gives \(\beta^{\rm fin}(T')=\beta(T)\).
Consequently a bound \(C(k,L)\ge0\) for the finite-support supremum on all torsion-free inputs yields
\[
       \mathcal P_G(T)\ge-k\bigl(C(dk,dL)+\tfrac12\log k\bigr).
\]
The two implications preserve explicit bounds when given.
They also preserve qualitative uniformity at fixed complexity, using finite maxima if the coefficient norm is only bounded above.
For individual finiteness use the single finite constant for \(T'\).
The zero matrix has logarithm zero by convention.

Thus, over the whole torsion-free class and all sizes, allowing an unspecified bound for each input or a bound depending only on \(k,L\) reproduces the respective original question.
For bounded convolution approximations, (2) gives the individual equivalence already on the original input.
With finite support, the change to \(T'\) matters.
These results use the regular trace and retain the mass near zero, with a different approximation criterion from the ordered integer cuts and common inverse of [C2526](Yin_C_A2526_v1.md#correcting-the-matrix).

### Holding the saving fixed

Fix just one \(\delta>0\) for the whole torsion-free class.
Qualitative boundedness of \(\beta_\delta\) at each pair of bounds on size and coefficient sum is equivalent to continuity of the regular rank of every square integral template on every torsion-free marked space.
The same is true for \(\beta_\delta^{\rm fin}\), since in the preceding direct sum argument one can choose an integer \(d>e^\delta L^2\) and use (3) with \(C\) the identity of size one.
This is the rank test in [C1209](Yin_C_A1209_v1.md#three-criteria) expressed using a fixed loss in the exponent of the allowed rank.

Indeed, at bounded complexity one needs only finitely many templates by assigning a marked generator to each distinct group label and passing to the support subgroup.
On each such compact marked space, the spectral measures vary weakly continuously.
Indeed the moments of the square depend on finitely many word tests as in [C447](Yin_C_A0447_v1.md#word-tests-and-traces), and polynomials approximate continuous functions on the common bounded spectral interval.
The space of markings is the closed subset of normal subgroups of a fixed free group satisfying the torsion-free implications for every word and every power, in the compact product of binary membership tests.
The nonzero locus is clopen since \(A^2\) is an integer and continuous.
If ranks are continuous, \(\psi(p)\) is continuous there for every \(p>0\).
For a common norm bound \(M\ge1\), the continuous functions
\(\exp(\psi(p)-p\log M)\) increase to one as \(p\downarrow0\).
Convergence is uniform by compactness, so \(\psi(p)>-\delta/2\) uniformly for small \(p>0\).
The expression minimized in (2) is then bounded below near zero and on the remaining compact interval.
This gives the required bound.

If rank continuity fails, pass to a subsequence of evaluations \(T_i\) on markings \(G_i\) converging to an evaluation \(T_0\) on \(G_0\) such that \(R_i\rightarrow R_*>R_0\), where \(R_i\) is the rank of \(T_i\).
The direction follows from lower semicontinuity of the mass of the open positive half-line.
The limiting evaluation is nonzero by the clopen observation.
Take a fixed integer \(b\) so large that \(b\log(R_0/R_*)<-\delta\) and use \(T_i^{\otimes b}\) on \(G_i^b\).
Its size and coefficient sum are still bounded independently of \(i\).
For each \(p>0\), its conditional log moment converges to
\[
            b\bigl(\psi_0(p)+\log(R_0/R_*)\bigr).
\]
As \(p\downarrow0\) this limit is strictly below \(-\delta\).
Hence for arbitrarily small fixed \(p>0\) and all sufficiently large \(i\) the log moment is below \(-\delta-\epsilon\) for one fixed \(\epsilon>0\).
The term of order two stays bounded, so the first formula in (2) forces unbounded \(\beta_\delta\).
This finishes the equivalence.
The argument supplies no effective modulus from qualitative continuity.

### How much error remains at one saving

For the bounded convolution test there is a uniform fractional comparison on all inputs with \(\beta<\infty\).
Let \(I_2=2\psi'(2)-\psi(2)\) as above.
The formula for the minimizing \(p\) gives \(\beta_\delta=0\) whenever \(\delta\ge I_2\).
Also \(I_2\le\log(kL^2)\), since \(\psi'(2)\le\log L\) and \(A\ge1\).
Extend the convex function \(\delta\mapsto\beta_\delta\) to zero by its finite limit \(\beta\).
For \(H=\max(1,\log(kL^2))\), comparison with its chord on \([0,H]\) gives
\[
           \min(1,\delta/H)\,\beta\le
                      \beta-\beta_\delta\le\beta .
\]
When \(\beta=\infty\), the difference is infinite for every \(\delta>0\).
Thus the loss in passing from the slope to any fixed positive saving already tests both bounds at bounded complexity, with explicit constants.

There is also an exact criterion for uniform recovery by decreasing the saving.
Take any compact family of marked torsion-free groups and a fixed template nonzero at every point.
Suppose rank is continuous on the family.
Then
\[
  \sup_G\bigl(\beta(T_G)-\beta_\delta(T_G)\bigr)\longrightarrow0
                    \quad(\delta\downarrow0)
\]
if and only if the omitted-zero logarithm of this template is finite and continuous there.
Indeed, for each fixed \(\delta\), the uniform small-\(p\) estimate above keeps all minimizers away from zero.
On the remaining compact interval the objective is jointly continuous in \(p\) and the marking, by weak continuity, positive rank and uniform continuity of the powers on a bounded spectral interval.
Hence the minima are continuous.
The assertion follows from (2) and monotone convergence of continuous functions to a continuous limit on a compact space in one direction, and uniform convergence in the other.
This concerns recovery on a family and does not infer a rate from pointwise finiteness.

### What a restriction on denominators buys

The allowable prime set by itself gives no improvement.
In (3) one may multiply \(C\) by a positive integer to clear its denominators without changing rank.
For any one prime \(\ell\), use the dense subring \(\mathbb Z[i,1/\ell]\) of \(\mathbb C\) to approximate \(U,V\).
The resulting \(D\) in (1) then uses this prime alone.

For the direct sums on the enlarged groups with \(dR>e^\delta\), even \(\mathbb Z[1/\ell]\) suffices.
Use any slightly larger \(\delta'\) with \(dR>e^{\delta'}\).
The identity of size one gives (3) at that saving.
Conjugate the coefficients of an approximation at \(\delta'\) and average the result with the original approximation.
This gives the real parts, so the denominators are still powers of \(\ell\).
Coefficient conjugation acts by conjugating both Hilbert spaces, preserving regular rank.
The error cannot increase because the target is real.
Rank grows by at most a factor of two, absorbed by \(e^{m(\delta'-\delta)}\) for large \(m\).
Continuity of \(\beta_\delta\) at positive savings gives the same supremum.
The same argument applies to the counterexample family over the enlarged group for \(0<\delta<\log k\), taking \(d=1\).
In particular, one prescribed prime and real coefficients suffice both for the failure of the proposed height bound and for the two equivalences with the torsion-free questions.

Let \(q\) be a positive integer clearing all denominators of \(D\).
The rank of \(Y-D\) is at least \(R^m(1-e^{-m\delta})\) by subadditivity of regular rank.
The number of nonzero matrix rows is at least that rank, since each coordinate projection has trace one.
Each nonzero row of \(q(Y-D)\) has squared coefficient norm at least one.
Consequently (1) gives
\[
 a\le\log A-\tfrac12\log R+\frac{\log q}{m}
                  -\frac{\log(1-e^{-m\delta})}{2m}.                 \tag{5}
\]
In particular for \(a\) approaching a finite positive \(\beta(T)\), the lower bound on \(\liminf_m m^{-1}\log q\) approaches \(-\mathcal P_G(T)/R\), taking \(m\) to infinity for each fixed saving first.

For [S49](../strategies/Yin_S_A0049.md#route) an extra estimate must survive \(\delta\downarrow0\) and allow at least the loss exhibited by C1222.
Imposing a common finite upper bound on the denominator exponent makes a bound on precision automatic by (5).
The missing step is to deduce a bound for unrestricted approximations from independent arithmetic information on the original convolution.
The choice of a prime and the factorization through \(K\) supply no such estimate.

## Current assessment

[Selected decision](#decision-reviewed-approximation-rates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:05 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact approximation exponents, the distinction between fixed and vanishing rank savings, finite support, arithmetic constraints and the torsion-free height counterexample. |
| argument | [Argument](#argument) | Change of measure, comparison in a finite factor, rank continuity on marked spaces, and denominators. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The sparse invertible pencils and the bound on their mean logarithm in (2)–(4). |
| dependency | [AP18, Yin U004](../audits/literature/AP18/Yin_U004.md#statement-and-use) | Comparison of projections in a finite factor. |
| support | [C496](Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) | Free product enlargement, justified again for this application. |
| support | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Word tests for moments on marked spaces. |
| support | [C1209](Yin_C_A1209_v1.md#decision-reviewed-marked-states) | Rank continuity criterion and comparison with finite logarithmic costs. |
| support | [C2483](Yin_C_A2483_v1.md#decision-reviewed-earlier-errors) | Change of probability on tensor powers. |
| support | [C2526](Yin_C_A2526_v1.md#decision-reviewed-correction-rates) | Ordered cuts and correction rates as a separate criterion. |
| support | [Ope26j](../literature/pdf/Ope26j.pdf#page=6) | Theorem 2.1 concerning products of shared indices. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 for the width in the two-site comparison. |
| support | [Ope26v](../literature/pdf/Ope26v.pdf#page=3) | Theorem 1.3 and the calculation at a finite place. |
| support | [Ope26af](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) | Theorem 2.2 for ordinary finite arrays. |
| support | [JOPS12](../literature/pdf/JOPS12--arxiv-v2.pdf#page=40) | Classical specialization of the Hoeffding exponent for comparison. The present rank exponent is proved directly. |

### Decision reviewed-approximation-rates

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:10 |
| status | proved |
| reason | The rate at one fixed saving and the limiting slope have distinct uniformity requirements. The proposed height comparison fails on sparse invertible pencils of growing size, even with one allowed prime in the denominators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact approximation exponents, the distinction between fixed and vanishing rank savings, finite support, arithmetic constraints and the torsion-free height counterexample. |
| argument | [Argument](#argument) | Change of measure, comparison in a finite factor, rank continuity on marked spaces, and denominators. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The sparse invertible pencils and the bound on their mean logarithm in (2)–(4). |
| dependency | [AP18, Yin U004](../audits/literature/AP18/Yin_U004.md#statement-and-use) | Comparison of projections in a finite factor. |
| support | [C496](Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) | Free product enlargement, justified again for this application. |
| support | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Word tests for moments on marked spaces. |
| support | [C1209](Yin_C_A1209_v1.md#decision-reviewed-marked-states) | Rank continuity criterion and comparison with finite logarithmic costs. |
| support | [C2483](Yin_C_A2483_v1.md#decision-reviewed-earlier-errors) | Change of probability on tensor powers. |
| support | [C2526](Yin_C_A2526_v1.md#decision-reviewed-correction-rates) | Ordered cuts and correction rates as a separate criterion. |
| support | [Ope26j](../literature/pdf/Ope26j.pdf#page=6) | Theorem 2.1 concerning products of shared indices. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 for the width in the two-site comparison. |
| support | [Ope26v](../literature/pdf/Ope26v.pdf#page=3) | Theorem 1.3 and the calculation at a finite place. |
| support | [Ope26af](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) | Theorem 2.2 for ordinary finite arrays. |
| support | [JOPS12](../literature/pdf/JOPS12--arxiv-v2.pdf#page=40) | Classical specialization of the Hoeffding exponent for comparison. The present rank exponent is proved directly. |
| review | [R2858](../audits/reviews/Yin_R_A2858_v1.md#finding) | All rate identities, endpoints, finite support, rank continuity, complexity bounds and source comparisons. The sparse pencil and factor comparison results were used as stated. |
