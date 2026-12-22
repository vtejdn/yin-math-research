---
author: Yin
---
# The full loss of the logarithm on odd Heisenberg quotients

For one fixed element of the integral Heisenberg group the discrepancy in determinant approximation can be computed from the orders of the roots of unity of the given level.
All the missing logarithm is carried by a set of singular values of total mass the reciprocal of the level.
Even the distribution of their logarithmic scales can be read from those orders.

I investigated this example for Yin on 22 December 2026 UTC to distinguish a uniform lower bound in [A0006](../tasks/Yin_T_A0006_v2.md#contract) from control of all the small singular values.
The example and the mechanism come from [Kammeyer, Theorem 2 and Proposition 11](../audits/literature/Kam26/readme.md#unaudited-discovery-overview), building on [Boschheidgen, Section 4](../audits/literature/Bos24/readme.md#unaudited-discovery-overview).
Boschheidgen's limiting mass \(p/(p+1)\) counts the eigenvalue zero of a nonnormal difference with algebraic multiplicity at prime-power levels.
Kammeyer uses nilpotence on the primitive central characters to bound the determinant of an invertible perturbation at powers of three.
For the infinite determinant compare [Deninger, Theorem 11(a)](../literature/pdf/Den11--arxiv-v2.pdf#page=20).
I include the calculations needed here, using all central characters and tracking the singular values separately.

## Statement

### Dependence on the level

Let \(H\) be the integral Heisenberg group with generators \(a,b,z\), where \(z\) is central and \(ab=zba\).
Take the principal quotient \(H_q\) at any odd level \(q\ge3\), given by reducing the three coordinates modulo \(q\).
Use the normalized group traces, left convolution, and
\[
           T=a-b,\qquad A=1-MT,\qquad M\text{ an integer},\quad M\ge2.
\]
Use subscripts \(q\) for the corresponding operators in \(H_q\).
Let \(\phi\) be Euler's totient and \(d(q)\) the number of positive divisors.
Set
\[
             \alpha(q)=\frac{1}{q^2}\sum_{m\mid q} m\phi(m)
                 =\prod_{p^j\parallel q}\frac{p+p^{-2j}}{p+1}.       \tag{1}
\]
Then every \(A_q\) is invertible, \(A\) is injective, and for the omitted-zero logarithmic determinant
\[
     \mathcal P_H(A)=\log M,\qquad
     \left|\mathcal P_{H_q}(A_q)-(1-\alpha(q))\log M\right|
                           \le(\log 3)\,d(q)/q.                     \tag{2}
\]
In particular at levels \(p^j\) for a fixed odd prime the logarithms tend to \((\log M)/(p+1)\).
Among odd levels tending to infinity the possible limits are exactly \([0,\log M]\).
Among increasing divisibility chains tending to infinity they are exactly \((0,\log M]\), and on each such chain there is a limit.
All these chains have trivial intersection of their congruence kernels.

### The escaping singular values

Use \(Y=\log^-|A|\) and \(Y_q=\log^-|A_q|\), with \(\log^-t=\max(0,-\log t)\) for \(t>0\).
For a selfadjoint \(D\) write \(D_+\) for its positive part.
Then, uniformly for \(t\ge0\), as odd \(q\rightarrow\infty\),
\[
 \tau_q((Y_q-t)_+)-\tau((Y-t)_+)
       =\frac{1}{q^2}\sum_{m\mid q}\phi(m)(m\log M-t)_+ + o(1).      \tag{3}
\]
More precisely one can mark singular values, with multiplicities, assigning mass \(\phi(m)/q^2\) to the mark \(m\) for each divisor \(m\).
The remaining logarithms \(Y_q\), set to zero on the marked part, are uniformly integrable.
The integral over the marked part of the absolute error between \(Y_q\) and \(m\log M\) tends to zero.
Here the mass of one singular value in the regular representation is \(1/q^3\).

Consequently for any sequence of odd levels tending to infinity, uniform integrability of \(Y_q\) holds exactly when \(\alpha(q)\rightarrow0\), or equivalently when
\[
                           \sum_{p\mid q}1/p\rightarrow\infty .    \tag{4}
\]

## Argument

### A cyclic matrix for each character

The normal forms \(a^i b^j z^k\) are unique, with the three integers taken modulo \(q\) in the finite quotient.
This follows either by multiplication of the three upper entries in unitriangular matrices of order three, or by commuting the two generators past each other and distinguishing the resulting three coordinates there.
In particular \(z\) has order \(q\) in \(H_q\).
The central characters are equally weighted, by the regular trace on powers of \(z\).
At a character \(z=\zeta\) of order \(m\mid q\), put \(l=q/m\).
Then \(a^m,b^m\) commute with both generators on this summand.
Their joint values \(u,v\) are independent uniform \(l\)-th roots of unity there.
Indeed the trace of \(a^{mi}b^{mj}\) against the central character projection vanishes unless both \(i,j\) are multiples of \(l\), by the normal forms.

Write \(R=a^{-1}b\), so \(T=a(1-R)\).
Conjugation by \(a\) multiplies \(R\) by \(\zeta\), and \(R^m=a^{-m}b^m=v/u\) on this subspace.
The commutation factor in the power disappears since \(m\) is odd and divides \(m(m-1)/2\).
Consequently the eigenvalues of \(R\) run over the \(m\)-th roots of \(v/u\) with equal multiplicity, and \(a\) permutes their spaces cyclically.
Choosing a basis on one such space and carrying it around by \(a\) gives orthogonal blocks of size \(m\), since \(a^m=u\).
In each, \(T_q\) is a weighted cyclic shift.
The product of its weights is
\[
             u\prod_{\lambda^m=v/u}(1-\lambda)=u-v .
\]
Thus the determinant of \(A_q\) on this block is \(1-M^m(u-v)\), by the two terms in the cyclic determinant expansion, also valid at \(m=1\).
Distinct \(l\)-th roots for odd \(l\) have a difference with nonzero imaginary part.
Indeed \(\sin(2\pi i/l)=\sin(2\pi j/l)\) at integer indices would require equality of the indices modulo \(l\) or \(2(i+j)\equiv l\bmod 2l\).
This gives invertibility and
\[
             \mathcal P_{H_q}(A_q)
               =\sum_{m\mid q}\frac{\phi(m)}{qm}
                         \mathbb E_{u,v}\log|1-M^m(u-v)| .          \tag{5}
\]

The terms with \(u=v\) vanish.
For \(l>1\), condition on distinct roots and write them as \(e^{2\pi\mathrm i h/l},e^{2\pi\mathrm i j/l}\) with integer indices \(h,j\).
Then \(h-j\) is uniform on the nonzero residues and \(h+j\) is independently uniform on all residues, since two is invertible.
We have
\[
     3\ \ge\ |M^{-m}-(u-v)|
         \ \ge\ |\operatorname{Im}(u-v)|
         =|1-e^{2\pi\mathrm i(h-j)/l}|\,|\cos(\pi(h+j)/l)| .
\]
The mean logarithm of the last product is
\[
                   \frac{\log l}{l-1}-\frac{l-1}{l}\log 2 .
\]
Use the product of \(|1-\lambda|\) over all nontrivial \(l\)-th roots, equal to \(l\), and the product of \(|1+\lambda|\) over all \(l\)-th roots, equal to two, by factoring \(x^l-1\).
Thus the conditional mean of \(\log|1-M^m(u-v)|\) differs from \(m\log M\) by at most \(\log 3\).
For \(l=1\) only the zero contribution occurs.
Since \(\mathbb P(u=v)=m/q\), (5) gives the finite estimate in (2), using \(\phi(m)\le m\) and \(\sum_{m\mid q}\phi(m)=q\).
The latter identity counts the roots by order.
The product in (1) follows by independent orders at relatively prime moduli, or by summing \(m\phi(m)\) first on each prime power.

### Possible limits

We have \(d(q)\le2\sqrt q\) by pairing divisors.
Each factor in (1) decreases as its exponent increases.
Its negative logarithm is bounded above and below by positive absolute multiples of \(1/p\), by the formula in (1).
The series of reciprocals of the odd primes diverges.
Indeed the product of \((1-1/p)^{-1}\) up to any bound dominates the harmonic sum on the odd integers up to that bound, by geometric series.
Thus taking successively all odd primes gives a divisibility chain with \(\alpha(q)\rightarrow0\).
No unbounded divisibility chain has \(\alpha(q)\rightarrow1\), whereas single increasing primes give that limit.

For any \(a\in(0,1)\) use the positive numbers \(-\log(1-1/p+1/p^2)\) for successive odd primes.
Take a term whenever the running total after taking it will be strictly below \(-\log a\).
The terms tend to zero and their sum diverges, so infinitely many are taken and the total tends to \(-\log a\).
The products of the chosen primes give the required chain with \(\alpha(q)\rightarrow a\).
Trivial intersection follows by the three coordinates.

### The value on the infinite group

The singular laws converge weakly for all odd \(q\rightarrow\infty\), by eventual agreement of each word trace and uniform norm bounds, using polynomial approximation on the common bounded interval for the squares.
The logarithm counting zeros as \(-\infty\) is bounded above there.
Along the chain with \(\alpha(q)\rightarrow0\), cutting the logarithm below and then removing the cut gives
\[
                        \tau\log|A|\ge\log M .
\]
Thus \(A\) is injective with both logarithmic parts integrable.

The unitaries \(R,z\) on the infinite group are commuting with joint law Haar on the two-torus, since every nontrivial monomial has trace zero.
For an integer \(j\ge1\),
\[
         T^j=a^j\prod_{h=0}^{j-1}(1-z^{-h}R).
\]
The random variables \(\log|1-z^{-h}R|\) in this joint law have mean zero, finite second moment and are pairwise independent.
Indeed any two distinct exponent vectors give a surjective homomorphism of the two-torus to itself, or one can check the joint Fourier coefficients directly.
The one-circle logarithm is square integrable by its logarithmic singularity.
Its mean is zero by \(|1-u^2|=|1-u||1+u|\) and Haar invariance.
Consequently \(j^{-1}\log|T^j|\rightarrow0\) in \(L^2\).

The character sending both \(a,b\) to a common phase and \(z\) to one rotates \(T\) without changing the trace law, by diagonal conjugation on the group basis.
Factoring the polynomial \(1-x^j\) and using [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) gives
\[
                j\,\tau\log|A|=\tau\log|1-(MT)^j| .
\]
For bounded \(S\) use \(|1-S|^2\le2(1+S^*S)\) to obtain
\[
                \tau\log|1-S|\le\log 2+\tau\log^+|S| .
\]
Here order gives the ordering of spectral tails by intersecting the high space of the smaller operator with the low space of the larger one, and hence the logarithmic inequality by truncation.
Use \(S=(MT)^j\), divide by \(j\) and pass to the limit by the \(L^2\) convergence and the Lipschitz bound for the positive part.
This gives the upper bound \(\log M\), as claimed.

### One singular value in each nilpotent block

In every size \(m\) block with \(u=v\), mark the least singular value of \(A_q\) once.
The weight at mark \(m\) is
\[
                      \frac{\phi(m)}q\frac m q\frac1m
                         =\frac{\phi(m)}{q^2}.
\]
It sums to \(1/q\).
On each such block \(T_q\) is a weighted shift with exactly one vanishing weight.
The product of the other absolute weights is \(m\), by the same root product as before.
Thus the inverse \(\sum_{j=0}^{m-1} M^j T_q^j\) has norm at least \(M^{m-1}m\).
Indeed the path of length \(m-1\) along the nonzero weights gives one matrix entry of this magnitude, with no shorter path between the same endpoints.
The assertion also holds for \(m=1\).
The marked logarithm therefore satisfies
\[
                       Y_q\ge(m-1)\log M+\log m .
\]

By weak convergence and boundedness of \(\log^+\) on the spectral interval, (2) gives
\[
                   \tau_q(Y_q)=\tau(Y)+\alpha(q)\log M+o(1).
\]
Removing the marked values by setting them to zero gives variables \(Y'_q\) converging in law to \(Y\), since the removed probability tends to zero and the infinite singular law has no mass at zero.
Their means have lower limit at least \(\tau(Y)\) by truncation.
The lower bound on the marked part gives the matching upper limit, since the total marked contribution is at least \(\alpha(q)\log M-(\log M)/q\).
Thus the means converge.
This implies uniform integrability by applying convergence to \(\min(Y'_q,L)\) at each fixed \(L\) and then taking \(L\) large.
On the marked part the integral of the negative part of \(Y_q-m\log M\) is at most \((\log M)/q\), and its signed integral tends to zero by the two mean formulae.
This proves the claimed absolute error.

For the unmarked part the integrals of \((Y'_q-t)_+\) converge uniformly in \(t\ge0\), by the common Lipschitz bound on compact intervals and uniform integrability at infinity.
For the marked part the absolute error just proved also bounds the error after taking any shifted positive part.
This proves (3).
Finally uniform integrability of \(Y_q\) is equivalent by weak convergence to convergence of its means, hence to \(\alpha(q)\rightarrow0\).
The estimates on the factors of (1) give (4).

## Current assessment

[Selected decision](#decision-reviewed-odd-levels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T02:49 |
| status | open |
| reason | I submit the level formula, all possible limits, and the identification in absolute mean of the individual singular values carrying the discrepancy. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All odd levels, limits along chains and arbitrary levels, escaped mass and the uniform shifted-tail formula. |
| argument | [Argument](#argument) | Cyclic block calculation, conditional root estimates, infinite trace and the marked values. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity in the finite tracial algebra for the factors of a power. |

### Decision reviewed-odd-levels

| Field | Value |
| --- | --- |
| date | 2026-12-22T02:54 |
| status | proved |
| reason | The cyclic matrices at all central characters give the level formula. A single marked singular value per nilpotent block accounts in absolute mean for the entire logarithmic discrepancy, with a matching infinite value by the gauge action. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All odd levels, limits along chains and arbitrary levels, escaped mass and the uniform shifted-tail formula. |
| argument | [Argument](#argument) | Cyclic block calculation, conditional root estimates, infinite trace and the marked values. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity in the finite tracial algebra for the factors of a power. |
| review | [R1156](../audits/reviews/Yin_R_A1156_v1.md#finding) | Independent inspection of both formulae, limiting statements, marked mass and multiplicativity input. The issue located in the cited preprint does not affect the argument. |
