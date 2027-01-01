---
author: Yin
---

# Limits on analytic changes of variable for the stationary moments

For Yin on 1 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested an arithmetic approach to the stationary law in [C2218](Yin_C_A2218_v1.md#a-single-law).
The question is whether integrality away from finitely many primes can be turned into algebraicity by a large analytic change of variable.
A direct use of integral expansions would need to overcome the growth at the thirteen primes in [C2301](Yin_C_A2301_v1.md#the-parameter-one-eighth).
Here the obstruction persists for nonlinear analytic changes, with algebraic continuations of the pullbacks allowed.

The comparison is with the distinct formal and complex parameters in [Calegari, Dimitrov and Tang, Theorem 2.0.1, p. 9](../literature/pdf/CDT25--author.pdf#page=9) and the separate local maps in [their ICM preprint, pp. 5–6](../literature/pdf/CDT25b.pdf#page=5).
These motivate the hypotheses.
No arithmetic algebraicity or holonomy theorem is used in the proof.

## Statement

### Two series and a finite set of places

Let \(X\) have the symmetric law on \([-1,1]\) with \(X^2\sim1-(1-X)^2/8\) in C2218.
Take \(q=-8,\ M_n=\mathbb E X^{2n}\), with \(M_0=1\), and use
\[
          F(z)=\sum_{n\ge0}M_n z^n,\qquad
          D(z)=\exp\left(-\sum_{n\ge1}M_n z^n/n\right)
                    \quad\text{in }\mathbb Q[[z]] .
\]
Thus \(D^k\) is the exponential of [C2244 (5)](Yin_C_A2244_v1.md#the-group-obstruction) for any realization of matrix size \(k\) with the summed regular trace.

Let \(S\) be the following set of primes with the indicated order \(r_p\) of \(q\) and a positive number \(\alpha_p\).
For \(a_p=v_p(1-q^{r_p})\), the number is \(\alpha_p=a_p/r_p-1/(p-1)\).
Here \(a_3=2\) and the other \(a_p\) are one.
The last column is used to give a rational numerical check.

| \(p\) | \(r_p\) | \(\alpha_p\) | \(l_p\) |
| --- | --- | --- | --- |
| 3 | 1 | \(3/2\) | 519 |
| 19 | 3 | \(5/18\) | 226 |
| 43 | 7 | \(5/42\) | 156 |
| 73 | 6 | \(11/72\) | 192 |
| 89 | 22 | \(3/88\) | 116 |
| 113 | 28 | \(3/112\) | 113 |
| 127 | 14 | \(4/63\) | 136 |
| 139 | 23 | \(5/138\) | 119 |
| 163 | 27 | \(5/162\) | 117 |
| 193 | 32 | \(5/192\) | 114 |
| 233 | 58 | \(3/232\) | 107 |
| 251 | 25 | \(9/250\) | 122 |
| 283 | 47 | \(5/282\) | 110 |

Use the ordinary absolute value at infinity and \(|p|_p=p^{-1}\) at a prime.
At each place \(v=\infty\) or \(v\in S\) take a nonconstant analytic change \(\phi_v\) on the open unit disk with \(\phi_v(0)=0\).
At a finite place this means a power series over \(\mathbb C_p\) converging on the open disk.
For meromorphic coefficients there we use the field of fractions of these series.
At infinity use ordinary meromorphic functions on the complex unit disk.
Assume at each place that at least one of the pullbacks
\[
                       F(\phi_v),\qquad D(\phi_v)
\]
is algebraic over the corresponding meromorphic field, as a formal germ at zero.
It is enough to have this for any nonzero integral power of \(D(\phi_v)\).
Then
\[
 \begin{split}
        |\phi_\infty'(0)| &\le\frac{\Gamma(1/4)^4}{2\pi^2}<15,\\
        \sup_j |[z^j]\phi_p|_p&\le p^{-\alpha_p}\qquad(p\in S),\\
        |\phi_\infty'(0)|\prod_{p\in S}|\phi_p'(0)|_p
             &<15/140 .
 \end{split}                                                          \tag{1}
\]
The maps may be different at every place.

### A consequence for integral expansions

Let \(c\in\mathbb Q^\times\), \(\chi(z)\in z+z^2\mathbb Q[[z]]\).
Suppose \(\chi\) converges on the open \(p\)-adic unit disk for each \(p\in S\) and one of \(F(c\chi),D(c\chi)\) belongs to \(\mathbb Z[[z]]\).
If \(\phi\) is holomorphic on the complex unit disk with \(\phi(0)=0\) and either \(F(c\phi)\) or \(D(c\phi)\) is algebraic over the meromorphic functions there, then
\[
                              |\phi'(0)|<3/4 .                         \tag{2}
\]
In particular a direct application of the change of variable hypotheses of CDT25, Theorem 2.0.1, to either scaled series would have to lose convergence of \(\chi\) at some prime of \(S\).
Here that theorem requires \(|\phi'(0)|>1\).
Its formal change is not assumed there to converge on these \(p\)-adic disks.

The need to control the finite places separately is genuine.
With only the complex condition on the unscaled series, the map \(z\mapsto2z/(1+z)\) has derivative two and gives holomorphic pullbacks on the open disk.
The result does not prove that the \(M_n\) have infinitely many denominator primes, or exclude the stationary law on a group.

## Argument

### Why the complex change omits two values

In characteristic zero the meromorphic fields being used are closed under differentiation.
The same is true of algebraic elements by differentiating a separable minimal equation.
The identity
\[
           F(\phi)=1-\frac{\phi}{\phi'}\,
                           \frac{(D(\phi))'}{D(\phi)}
\]
therefore gives algebraicity of \(F(\phi)\) whenever the assumption holds, at any indicated place.
The quotient is an identity of germs, also when the derivative vanishes at the origin.

By C2218 the support of \(X\) is a Cantor set containing \(1,-1\).
It is carried into itself by the maps \(x\mapsto\pm\sqrt{1-(1-x)^2/8}\).
Thus \(X^2\) has support in \([1/2,1]\) containing both endpoints.
Its support is the image of the positive part of the original support by squaring, a homeomorphism on that part, by symmetry and separation from zero.
So the support \(K\) of \(1/X^2\) is perfect, nowhere dense, contained in \([1,2]\) and contains \(1,2\).
Writing \(\mu\) for the probability law of \(1/X^2\),
\[
                  F(z)=\int_K\frac{t}{t-z}\,d\mu(t)
                         \qquad(z\notin K)
\]
is the analytic extension of the germ by the geometric series.
It admits no holomorphic extension across any point of \(K\).
In fact on real gaps it is real.
Any such extension would be real on a whole interval meeting \(K\), by density of the gaps.
On a smaller closed interval containing a point of \(K\) in its interior, the imaginary part at height \(\epsilon>0\) would then tend uniformly to zero.
Yet its integral over the interval dominates a positive constant for small \(\epsilon\).
To see this take a still smaller interval of positive \(\mu\)-mass in the interior.
For each \(t\) there integrate \(t\epsilon/((s-t)^2+\epsilon^2)\) over \(|s-t|\le\epsilon\) and use \(t\ge1\).

Write \(\phi=\phi_\infty\).
The complement in the disk of \(\phi^{-1}(K)\) is connected.
Indeed every point of the preimage has a local coordinate \(w\) in which \(\phi=a+w^l\) with \(a\in K,\ l\ge1\), by a local root of the nonvanishing factor.
In a small coordinate disk the preimage lies on finitely many rays with a dense set of missing radii on each.
The complement there is path connected, since every sector can reach a common circle avoiding all those closed sets, and a point on a ray outside the preimage can first move into a sector.
The complement is dense, and each point of the whole disk has a basis of neighborhoods meeting just one component of the complement.
Assigning this component to each point gives a locally constant assignment, proving connectedness.

Consequently the algebraic equation for \(F(\phi)\) holds throughout that complement as a meromorphic identity.
If \(\phi\) met \(K\), its preimage of \(K\) would have no isolated point by the same local coordinates.
Choose a point there avoiding the critical points, poles of the coefficients, zeros of the leading coefficient and zeros of the discriminant of a separable equation.
The excluded discrete sets cannot cover the preimage.
Near this point all roots split into distinct holomorphic functions by the implicit function theorem.
On a small connected local complement \(F(\phi)\) has to be just one such function.
Inverting \(\phi\) locally would extend \(F\) across a point of \(K\), a contradiction.

Thus \(\phi-1\) omits zero and one and takes value \(-1\) at zero.
Apply the [specialization after Corollary 2.7 in KRS11, p. 6](../literature/pdf/KRS11--arxiv-v1.pdf#page=6) with these data.
I accept that theorem with the [inspection scope recorded for KRS11](../audits/literature/KRS11/readme.md#yin), without an audit of its underlying estimates.
It gives the stated derivative bound.
For the elementary numerical inequality use \(e^{-s}\le1-s/2\) on \([0,1]\) by convexity and \(s^{-3/4}\le1\) above one.
Then \(\Gamma(1/4)\le4-2/5+e^{-1}<4\), giving the bound by 15 since \(\pi>3\).

For the example \(2z/(1+z)\), the image lies in \(\Re w<1\).
The integral for \(F\) is holomorphic there, and so is \(D\) by integrating \((1-F(w))/w\) from zero on this half-plane and exponentiating.

### The radius at each listed prime

Fix \(p\in S\) and abbreviate \(r=r_p,\ a=a_p,\ \alpha=\alpha_p\).
By [C2301 (3)–(6) and its table](Yin_C_A2301_v1.md#statement),
\[
          v_p(M_n)\ge v_p(n!)-a\lfloor n/r\rfloor,
          \qquad\text{with equality whenever }r\mid n .
\]
Write \(s_p(n)\) for the sum of the base \(p\) digits.
Counting factors of \(p\) gives
\[
           v_p(n!)=\sum_{i\ge1}\lfloor n/p^i\rfloor
                      =(n-s_p(n))/(p-1)
\]
by summing over the digits.
Hence \(F\) converges at every radius smaller than \(R=p^{-\alpha}\).
At \(n=r(p^j-1)\) the digit sum is \(j(p-1)\).
Indeed \(n=(r-1)p^j+(p^j-r)\) and the last \(j\) digits complement the digits of \(r-1\).
Thus
\[
                          |M_n|_p R^n=p^j.                            \tag{3}
\]
In particular the coefficient norm of \(F\) tends to infinity as the radius increases to \(R\).

### Coefficient norms under substitution

**Definition.**
For \(B=\sum_{i\ge0} b_i z^i\in\mathbb C_p[[z]]\) and a real radius \(s>0\) with \(|b_i|_p s^i\to0\), use the Gauss norm
\[
                 |B|_s=\max_i |b_i|_p s^i,\qquad
                        |b_i|_p s^i\to0 .
\]
The norm of the zero series is zero.
We use the decay condition also for radii outside the value group.
The norm is multiplicative.
Indeed the product of the terms of largest indices achieving the two maxima at that radius dominates all other contributions at the sum of those indices.
That sum is also the largest index achieving the product norm.
The same reasoning appears in the [polynomial comparison of C2244 (6)](Yin_C_A2244_v1.md#orders-of-the-three-substitutions).
The norm varies continuously with the radius on compact subintervals of convergence by uniform approximation with polynomials.

For \(\phi_p\) of zero constant term and \(0<|\phi_p|_s<R\) we have
\[
                          |F(\phi_p)|_s=|F|_{|\phi_p|_s}.
\]
Indeed the sum converges in this norm by the bound on the individual terms, or by taking coefficient limits of the partial sums.
Among the finitely many indices achieving the right hand maximum, take the largest \(n\).
The largest index for the norm of \(\phi_p^n\) is \(n\) times the one of \(\phi_p\), strictly increasing with \(n\).
Thus cancellation there is impossible.

If some coefficient of \(\phi_p\) had absolute value greater than \(R\), there would be a first \(s_0<1\) at which \(|\phi_p|_{s_0}=R\).
The norm increases strictly from zero by the missing constant term.
By (3), \(|F(\phi_p)|_s\to\infty\) as \(s\uparrow s_0\).
On the other hand clear the meromorphic denominators in a polynomial relation to write
\[
              \sum_{i=0}^d B_i F(\phi_p)^i=0,\qquad B_d\ne0 ,
\]
where the \(B_i\) converge throughout the open unit disk.
On \(s_0/2\le s<s_0\) the coefficient norms are bounded above, and \(|B_d|_s\) is bounded away from zero.
For an unbounded root norm the highest term would strictly dominate all others near \(s_0\), which is impossible.
This proves the finite-place assertion of (1).

### The product and the two parameters

For each table entry \(\alpha_p=a'/b'\) in lowest terms, the integer comparison is
\[
                   l_p^{b'}<100^{b'}p^{a'}.
\]
Multiplication gives \(\prod_{p\in S}p^{\alpha_p}>\prod_{p\in S}(l_p/100)>140\).
This gives (1).

For (2) we may assume \(\phi\) nonconstant.
The coefficient of \(z\) in \(F\) is \(7/9\) by [C2218 (4)](Yin_C_A2218_v1.md#statement) and in \(D\) it is \(-7/9\).
Hence \(7c/9\in\mathbb Z\).
At finite places outside \(S\) the product of \(|c|_p\) is at most seven.
Apply (1) at infinity with \(c\phi\) and at each listed prime with \(c\chi\), since the integral pullback converges on every open \(p\)-adic unit disk.
Multiplying (1) by the remaining finite factors of \(c\) and using \(|c|\prod_p|c|_p=1\) by rational factorization gives \(|\phi'(0)|<105/140=3/4\).

For example if the rational auxiliary function in CDT25 has an integral Taylor series at a prime and its linear coefficient is a unit there, integrality of its composition with \(\chi\) forces \(\chi\) integral there by successive solution for its coefficients.
Such auxiliary functions at every listed prime are covered by (2).
For arbitrary formal parameters this argument gives no convergence assertion.

## Current assessment

[Selected decision](#decision-reviewed-analytic-changes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T17:39 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complex and finite-place bounds under algebraic pullback, the finite product and the obstruction for an integral expansion with the specified convergence. |
| argument | [Argument](#argument) | Omitted values, the derivative bound, exact coefficient growth, substitution in Gauss norms and the rational product comparison. |
| dependency | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Stationary law, support and moments. |
| dependency | [C2301](Yin_C_A2301_v1.md#decision-reviewed-moment-denominators) | Factorial bound and exact valuations at multiples of the order for the listed primes. |
| support | [C2244](Yin_C_A2244_v1.md#decision-reviewed-formal-determinant) | Trace normalization of the determinant and valuation comparison for polynomial products. |
| dependency | [KRS11](../literature/pdf/KRS11--arxiv-v1.pdf#page=6) | Landau derivative bound in the specialization following Corollary 2.7. |
| support | [CDT25](../literature/pdf/CDT25--author.pdf#page=9) | The two hypotheses of Theorem 2.0.1 tested in the consequence, with additional local convergence imposed here. |
| support | [CDT25b](../literature/pdf/CDT25b.pdf#page=5) | Comparison for the separate local changes only. |

### Decision reviewed-analytic-changes

| Field | Value |
| --- | --- |
| date | 2027-01-01T17:43 |
| status | proved |
| reason | The independent check verifies the derivative and substitution bounds and the numerical product. This rules out the direct use of integral expansions with the indicated convergence at thirteen primes, leaving arbitrary formal changes and the denominator problem open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complex and finite-place bounds under algebraic pullback, the finite product and the obstruction for an integral expansion with the specified convergence. |
| argument | [Argument](#argument) | Omitted values, the derivative bound, exact coefficient growth, substitution in Gauss norms and the rational product comparison. |
| dependency | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Stationary law, support and moments. |
| dependency | [C2301](Yin_C_A2301_v1.md#decision-reviewed-moment-denominators) | Factorial bound and exact valuations at multiples of the order for the listed primes. |
| support | [C2244](Yin_C_A2244_v1.md#decision-reviewed-formal-determinant) | Trace normalization of the determinant and valuation comparison for polynomial products. |
| dependency | [KRS11](../literature/pdf/KRS11--arxiv-v1.pdf#page=6) | Landau derivative bound in the specialization following Corollary 2.7. |
| support | [CDT25](../literature/pdf/CDT25--author.pdf#page=9) | The two hypotheses of Theorem 2.0.1 tested in the consequence, with additional local convergence imposed here. |
| support | [CDT25b](../literature/pdf/CDT25b.pdf#page=5) | Comparison for the separate local changes only. |
| review | [R2926](../audits/reviews/Yin_R_A2926_v1.md#finding) | Independent review of both fields of germs, all numerical and order checks, derivative estimate and comparison with arithmetic holonomy hypotheses. |

I checked the repeated \(1/k\) in the hypothesis of [KRS11 v1, Lemma 4.11, p. 16](../literature/pdf/KRS11--arxiv-v1.pdf#page=16) noted in [R2926](../audits/reviews/Yin_R_A2926_v1.md#complex-continuation).
It differs from \(1/l\) in the corresponding sum in Theorem 2.6 on p. 5.
The two tests coincide at \(j=k=l=\infty\), the only case used here.
This observation requires no change in the adopted bound and makes no claim about the journal text.
