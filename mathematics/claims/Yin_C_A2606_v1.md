---
author: Yin
---

# Linear common denominators for traces of prime powers of a unitary

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the unitary test of [C2207](Yin_C_A2207_v1.md#statement).
Prime congruences with a fixed exponential clearing factor are compatible with divergent logarithms in the examples with torsion of [C2209](Yin_C_A2209_v1.md#statement).
Here the denominators are measured on the traces themselves.
A common denominator through primes up to \(R\) may grow linearly in \(R\), and can be chosen afresh at each cutoff.

## Statement

Let \(G\) be a torsion-free discrete group and \(U\) a unitary in \(M_k(\mathbb QG)\) in the left regular representation, \(k\ge1\).
In fact it suffices that only finitely many primes occur as orders of elements of \(G\).
Use the regular trace \(\mathrm t\) summed over matrix diagonals and let \(\mu\) be the spectral measure of \(U\) of total mass \(k\) on the unit circle.
Write
\[
  a_m=\mathrm t(U^m)=\int z^m\,d\mu(z),\qquad
           d_m=\min\{d\in\mathbb N_{\ge1}:d a_m\in\mathbb Z\},
                       \qquad m\ge1 .
\]
The \(a_m\) are rational and \(\mu\) is invariant under complex conjugation since its moments are real.
Use \(\mathcal P\) for the integral of the natural logarithm on strictly positive singular values, with the summed trace also on any further matrix indices.

For fixed \(m\) and \(C>0\), uniformly in integers \(1\le D\le CR\), we have
\[
   \frac{\#\{p\le R:\ p\ {\rm prime},\ D a_{mp}\in\mathbb Z,\
                                      a_{mp}\ne a_m\}}{\pi(R)}
                             \longrightarrow0 .                       \tag{1}
\]
Here \(\pi(R)\) counts the primes up to \(R\).
In particular
\[
 \begin{split}
 \eta_m&=\liminf_{R\to\infty}
       \min_{1\le D\le CR,\ D\in\mathbb Z}
       \frac{\#\{p\le R:\ p\ {\rm prime},\ D a_{mp}\notin\mathbb Z\}}
            {\pi(R)}\\
       &=\liminf_{R\to\infty}
        \frac{\#\{p\le R:\ p\ {\rm prime},\ a_{mp}\ne a_m\}}{\pi(R)}
                                                                    \tag{2}
 \end{split}
\]
is independent of \(C\).
The constants and subsequences for taking the lower limits can depend on \(m\).

Let \(\mu^\#\) assign the mass of all points of each finite order \(q\) equally to the primitive \(q\)-th roots of unity and distribute the remaining mass according to Haar probability on the circle.
Put \(a_m^\#=\int z^m\,d\mu^\#(z)\).
Then
\[
 \begin{split}
     |a_m-a_m^\#|&\le2k\eta_m,\\
     \mathcal P(I-U)&=\int_{z\ne1}\log|1-z|\,d\mu^\#(z)
           -\lim_{r\uparrow1}\sum_{m\ge1}\frac{r^m}{m}(a_m-a_m^\#)\\
           &\ge -2k\sum_{m\ge1}\eta_m/m .                             \tag{3}
 \end{split}
\]
The first term on the right of the equality is between zero and \(k\log 2\).
The limit exists, allowing positive infinity.
Thus a bound on the weighted sum of the uncovered proportions suffices for a uniform lower bound at fixed size.

If \(\eta_m=0\) for every \(m\), then \(\mu=\mu^\#\).
In particular all integral Laurent **matrix** polynomials \(P\) satisfy
\[
                            \mathcal P(P(U))\ge0 .                    \tag{4}
\]
For every \(0<\alpha<1\) and \(0<\delta\le1\) we also have
\[
          \mathrm t\mathbf1_{(0,\delta]}(|I-U|)
                                     \le C_\alpha k\delta^\alpha .    \tag{5}
\]
These conclusions apply if \(\liminf_{N\to\infty}\operatorname{lcm}(d_1,\ldots,d_N)/N<\infty\).
They apply in particular when the denominator of the entries of \(U\) is a power of one prime and \(d_n=O(n)\).
Another sufficient condition is \(d_{mp}/p\to0\) in relative density over the primes for each \(m\), allowing different denominators at each prime.

For the specified unitaries of C2207 on torsion-free groups, the minimum in (2) tends to one even at fixed \(m\).
Thus the sufficient summability condition in (3) cannot itself settle those tests.
Instead the **signed** limit there recovers the actual determinant cost.
No rank integrality or determinant hypothesis on \(G\) enters these estimates.

## Argument

### Prime averages

We use [Cuny, Eisner and Farkas, arXiv v6, Lemma 4.1 and (10), pp. 17–18](../literature/pdf/CEF19--arxiv-v6.pdf#page=17) with the linear polynomial \(P(x)=x\), using the [definition of the average on p. 3](../literature/pdf/CEF19--arxiv-v6.pdf#page=3).
For \(z\) on the circle, the average of \(z^p\) over primes \(p\le R\) tends to zero if \(z\) has infinite order, and otherwise tends to the mean of \(z^a\) over the units \(a\) modulo the order.
This includes the value one for \(z=1\).
We also use \(\pi(tR)/\pi(R)\to t\) for fixed \(0<t\le1\), by the ordinary prime number theorem, the modulus one case of the theorem used on p. 18.
For the exact scope see the [source check](../audits/literature/CEF19/readme.md#yin).

It follows that
\[
              \lim_{R\to\infty}\frac1{\pi(R)}
                        \sum_{p\le R}a_{mp}=a_m^\# ,                  \tag{6}
\]
summing over primes throughout.
Indeed use \(z^m\) in the scalar limit and integrate by dominated convergence.
For \(z\) of order \(q\), the units modulo \(q\) map onto the units modulo \(q/\gcd(q,m)\) with equal fibers.
One can lift a unit using the prime power components, putting one at any missing prime.
Thus the scalar limit is the mean of the \(m\)-th powers of the primitive \(q\)-th roots.

For fixed \(m\), write \(x_p=a_{mp}-a_m\in[-2k,2k]\).
Every nonnegative integral moment of \(x_p\) has a limit in these averages.
Indeed \(a_{mp}^j\) is the integral of \((z_1\cdots z_j)^{mp}\) against \(j\) copies of \(\mu\), and the same scalar limit applies.
Consequently the empirical probability laws of \(x_p\) converge weakly to a probability \(\nu\) on this compact interval, by polynomial approximation and weak compactness.
Moreover
\[
    \frac1{\pi(R)}\sum_{p\le R}\delta_{(x_p,p/R)}
                        \ \longrightarrow\ \nu\otimes dy              \tag{7}
\]
weakly, with \(dy\) Lebesgue probability on \([0,1]\).
For a continuous test in \(x_p\), restricting the sum to \(p/R\le t\) gives \(t\) times the limiting integral by applying convergence at \(tR\).
Differences of such restrictions and uniform approximation by functions constant on narrow intervals in the second coordinate prove (7).

### Covered primes

Outside a fixed finite set of primes we have
\[
                            x_p\in p\mathbb Z_{(p)},                  \tag{8}
\]
where the denominator in \(\mathbb Z_{(p)}\) is coprime to \(p\).
Exclude primes dividing a common denominator of \(U\) and primes that are orders of elements of \(G\).
Expand the trace of the product of \(p\) copies of \(U^m\) as a sum over closed paths of matrix indices and group labels whose ordered product is the identity.
Rotation preserves the identity condition and the product of the scalar coefficients.
Nonconstant rotation orbits have size \(p\).
For a constant orbit the matrix index is constant and the label satisfies \(g^p=e\), so the label is the identity.
The surviving sum modulo \(p\) is the sum of the \(p\)-th powers of the diagonal identity coefficients of \(U^m\), congruent to \(a_m\) by Frobenius in the prime field.

If \(D a_{mp}\) is integral then \(D d_m x_p\in p\mathbb Z\) at such a prime.
To check (1) consider any sequence of cutoffs tending to infinity with arbitrary choices \(D=D_R\) in the indicated range.
Pass to a subsequence on which \(D_R/R\to c\in[0,C]\).
Fix \(\epsilon>0\).
For the counted primes with \(p/R\ge\epsilon\) we must have
\[
                d_m(D_R/R)x_p=j(p/R),\qquad
                   1\le |j|\le 2k d_m C/\epsilon,\quad j\in\mathbb Z.
\]
We have dropped finitely many exceptional primes here.
If \(c=0\) the displayed equality is eventually impossible.
Otherwise these pairs approach the finite union of lines \(d_m c x=jy\).
This union has zero measure under the product law in (7), since at fixed \(x\) only finitely many \(y\) occur.
Apply the weak convergence upper bound to closed neighborhoods, then decrease their widths to zero.
Thus the upper limiting fraction is at most \(\epsilon\), by the prime number theorem for the discarded range.
Taking \(\epsilon\) to zero proves (1), since every sequence has a subsequence of this kind.
All primes with \(a_{mp}=a_m\) are covered by \(D=d_m\) for large \(R\).
This and (1) prove (2).
By (6) the average of \(x_p\) tends to \(a_m^\#-a_m\), and \(|x_p|\le 2k\mathbf 1_{\{a_{mp}\ne a_m\}}\).
This gives the first line of (3) with the lower limit.

If the simultaneous denominator through \(N\) is at most \(C_0 N\) along an unbounded sequence, use \(R=N/m\) and \(C=C_0m\) at fixed \(m\).
This gives \(\eta_m=0\).
For denominators supported at a single prime the simultaneous trace denominator is just the largest of the individual ones.
Under the alternative density condition use \(D=d_{mp}\) at each prime in (8).
Then \(2k d_m d_{mp}<p\) outside a set of relative density zero and therefore \(x_p=0\) there.

### The comparison measure

Here we prove (4) and (5) for any \(\mu=\mu^\#\), independently of the conditions on denominators.
For a square integral Laurent matrix polynomial \(P\), the logarithmic integral for \(P(U)\) integrates the sum of the logs of the positive singular values of \(P(z)\) against \(\mu\), by the spectral theorem.
The same reasoning works for rectangular matrices by padding with zeros.
For each order \(q\), form
\[
                  \prod_{\operatorname{ord}(\zeta)=q}
                 \det(xI+P(\zeta)^*P(\zeta)).
\]
This polynomial in \(x\) has integer coefficients.
In fact \(\bar\zeta=\zeta^{-1}=\zeta^{q-1}\), and the coefficients are symmetric integral polynomials in the primitive roots.
Their elementary symmetric functions are integers, by dividing \(X^q-1\) by the monic factors for the proper divisors inductively.
The coefficient of the lowest nonvanishing power of \(x\) is the product of the squares of all positive singular values across the whole orbit, hence at least one.
This proves the inequality on each uniform law on primitive roots.

For Haar measure, the zero matrix needs no argument.
Otherwise fix a nonzero minor of largest size \(h\) as a Laurent polynomial.
The rank is \(h\) except at finitely many points.
The product of the positive singular values there dominates the absolute value of this minor, by taking the norm on the \(h\)-th exterior power.
After a monomial shift, the nonzero integral minor has leading coefficient of modulus at least one.
Its logarithmic integral is nonnegative by factorization and the circle mean of \(\log|z-a|\), equal to \(\log\max(1,|a|)\).
For \(|a|<1\) this mean follows by the power series, for \(|a|>1\) by factoring out \(a\), and at equality by radial passage using the integrable logarithm of distance on the circle.
The positive parts are uniformly bounded for fixed \(P\), so integration over the mixture proves (4).
In particular its application to \(1-z\) bounds the first term in (3) from below by zero, and the bound above is immediate.

For (5), Haar mass in the arc is \(O(\delta)\) by the chord bound.
At order \(q=1\) the origin of the singular spectrum is omitted.
For order \(q\ge2\), the closest primitive root to one has distance \(2\sin(\pi/q)\ge4/q\).
Hence it suffices to treat \(q\ge4/\delta\).
On each of the two arcs adjacent to one, inclusion and exclusion over the prime divisors of \(q\) gives the arc length as a fraction of the circumference times \(\varphi(q)\), with error at most \(2^{\omega(q)}\).
Indeed each divisor in the count of coprime residues costs at most one in rounding.
Here \(\varphi\) is Euler's totient and \(\omega\) counts distinct prime divisors.
Now \(\varphi(q)\ge q2^{-\omega(q)}\) and \(4^{\omega(q)}\le C_\alpha q^{1-\alpha}\), since \(4\le p^{1-\alpha}\) except at finitely many primes.
The normalized error is \(O_\alpha(q^{-\alpha})\), proving (5) after mixing.

### The signed logarithmic comparison

The two measures have the same atom at one.
For \(0<r<1\), subtract their integrals of \(\log|1-rz|\), using the absolutely convergent real part of the logarithmic series.
The atoms at one cancel exactly.
Off one, for \(1/2<r<1\), we have
\[
        \log|1-z|+\tfrac12\log r\le\log|1-rz|\le\log2
\]
by \(|1-rz|^2=(1-r)^2+r|1-z|^2\).
Pass to the limit by dominated convergence when the integral is finite and by the upper Fatou inequality if it is minus infinity.
The comparison measure has finite integral as just proved.
This yields the equality and existence assertion in (3).
The first line gives the lower bound by absolute summation when its right hand sum is finite, and otherwise the lower bound is automatic.
If every \(\eta_m=0\), the two measures agree by uniqueness of the Fourier coefficients, so (4) and (5) apply.

For the unitary in [C2207 (1)–(3)](Yin_C_A2207_v1.md#a-single-sequence), take \(k\) here to be its full order.
Every \(a_{mp}<a_m\), so (1) forces the minimum in (2) to converge to one.
Here (6) gives \(a_m^\#=\mu(\{1\})\) for every \(m\ge1\) since all positive power traces converge to this atom.
Thus \(\mu^\#\) is just this atom and the remaining mass on Haar, and its omitted logarithmic integral for \(1-z\) is zero.
The signed comparison in (3) recovers the nonnegative series for \(-\mathcal P(I-U)\) of C2207.

## Current assessment

[Selected decision](#decision-reviewed-prime-coverage)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:40 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform coverage by a linear common denominator, signed logarithmic formula, sufficient conditions for the cyclotomic and Haar law and the C2207 specialization. |
| argument | [Argument](#argument) | Prime averaging at fixed powers, rotation of the trace, weak product limit, orbit determinants, primitive point counts and radial passage. |
| dependency | [CEF19](../audits/literature/CEF19/readme.md#yin) | The equal-weight linear scalar average over primes and the ordinary prime number theorem. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Strict inequality on multiples and the limit in the stated application only. |
| support | [C2209](Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions) | Motivation for separating cleared congruences from actual denominators. |

### Decision reviewed-prime-coverage

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:44 |
| status | proved |
| reason | I accept the proof after checking R2586. The limiting product law controls the whole choice of the denominator, even at atoms of its first marginal. The radial comparison subtracts the common atom before taking the limit. The strict trace case has no positive proportion of covered primes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform coverage by a linear common denominator, signed logarithmic formula, sufficient conditions for the cyclotomic and Haar law and the C2207 specialization. |
| argument | [Argument](#argument) | Prime averaging at fixed powers, rotation of the trace, weak product limit, orbit determinants, primitive point counts and radial passage. |
| dependency | [CEF19](../audits/literature/CEF19/readme.md#yin) | The equal-weight linear scalar average over primes and the ordinary prime number theorem. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Strict inequality on multiples and the limit in the stated application only. |
| support | [C2209](Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions) | Motivation for separating cleared congruences from actual denominators. |
| review | [R2586](../audits/reviews/Yin_R_A2586_v1.md#finding) | Independent full review of (1)–(8), the sufficient conditions and the C2207 specialization, including the precise prime average used from CEF19. |
