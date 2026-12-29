---
author: Yin
---

# Joint laws on intervals and circles from integer traces

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract), with an application to the rank question of [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
Commuting integral matrices with small real spectra admit a finite description by tori even if nothing is assumed about approximation of the group.
A signed choice of the two preimages of each real coordinate gives bounded integer Fourier coefficients.
The extra restriction from the group ring is invariance along sufficiently large primes in every fixed direction.
In the selfadjoint case the same calculation with weak operator limits puts the individual spectral projections for this description in the complex group ring.

## Statement

Let \(G\) be any discrete group and \(k\ge1\).
Use the regular trace summed on matrix diagonals, denoted by \(\mathrm t\).
Use \(M_k(\mathcal N(G))\) as the coefficient algebra, so that one variable stands for a whole \(k\)-by-\(k\) matrix and a scalar acts by a multiple of \(I_k\).
All block operations below refer to outer matrices over this algebra.
Consider commuting matrices
\[
  X_1,\ldots,X_s,\ U_1,\ldots,U_b\in M_k(\mathbb ZG),\qquad d=s+b\ge1 .
\]
Require the \(U_j\) to have inverses in this ring, with one exception allowed below.
Assume the joint Brown measure of the entire tuple \(\nu\), scaled to mass \(k\), is supported on \([-2,2]^s\times\mathbb T^b\).
For \(b=1\) one may drop the inverse requirement.
For \(z\in\mathbb T^d\), put
\[
 \pi(z)=(z_1+z_1^{-1},\ldots,z_s+z_s^{-1},z_{s+1},\ldots,z_d).
\]
Lift \(\nu\) by summing over the \(2^s\) preimages, counting the two coincident choices at each endpoint.
Call the resulting measure \(\mu\), of mass \(D=2^s k\).

**1.** There is a finite decomposition
\[
       \mu=\sum_{L,\chi} w_{L,\chi}\, m_{L,\chi},\qquad w_{L,\chi}>0,
       \qquad
       T_{L,\chi}=\{z:z^n=\chi(n)\ (n\in L)\}.                         \tag{1}
\]
Here \(L\le\mathbb Z^d\) has torsion-free quotient, \(\chi:L\to\mathbb T\) has finite image and \(m_{L,\chi}\) is Haar probability on the translate \(T_{L,\chi}\) of a connected subtorus.
The pairs are distinct and the decomposition is unique.
For each \(L\) the sum of its weights is an integer.
Weights agree under all cyclotomic conjugations of \(\chi\) and under inversion of any subset of the first \(s\) coordinates, acting on the translates.
For torsion-free \(G\) each order \(|\chi(L)|\) divides
\[
                          M=\operatorname{lcm}(1,2,\ldots,2D).            \tag{2}
\]

**2.** For a rectangular matrix \(F\) of integral polynomials in the displayed variables put
\[
       A=F(X,U),\qquad r_F=\int\operatorname{rank}F(x,u)\,d\nu(x,u).
\]
One may use negative powers on the circle coordinates with the stipulated integral inverses.
Then
\[
 \operatorname{rk} A\ge r_F,\qquad
 \operatorname{rk} A=r_F\quad\Longrightarrow\quad
 \mathcal P(A)=\int_{(0,\infty)}\log t\,d\mathrm t(\mathbf1_{[0,t]}(|A|))\ge0.     \tag{3}
\]
Here \(\operatorname{rk}\) is the trace of the initial support.
For square \(F\) the logarithm including zeros is nonnegative if the ordinary determinant of \(F\circ\pi\) is nonzero as a function on each translate.
Otherwise that logarithm is \(-\infty\), even if \(A\) is injective.

**3.** Suppose now that the \(X_i\) are selfadjoint of norm at most two and the \(U_j\) are unitary.
The measure \(\nu\) is the joint spectral measure, and equality of ranks in (3) always holds.
Group the translates in (1) into orbits under the coordinate inversions above.
Each orbit defines a spectral projection in \(M_k(\mathbb CG)\) by assigning the orbit of the translate of a generic lift to the spectral point.
This is well defined almost everywhere.
In particular the kernel projection of any scalar complex polynomial in the tuple belongs to \(M_k(\mathbb CG)\).

If \(G\) is torsion-free, every such orbit has positive integer trace and the individual \(w_{L,\chi}\) are integers.
Every rectangular matrix expression in the tuple with complex scalars, arithmetic, blocks, adjoints and generalized inverses has integer rank.
Here the inverse between supports is extended by zero, and operations take place in the affiliated algebra.

One may instead allow extra letters from an independent free basis on \(G\times F_e\), using the basis letters times \(I_k\), with inversions restricted to genuine affiliated inverses of square matrices.
For torsion-free \(G\) the ranks of defined expressions are again integers.
Still assuming torsion-freeness, at fixed \(k,s,b\), expression and complex constants there are \(C,\beta>0\) independent of the group and the tuple such that every defined output \(Y\) satisfies
\[
 \mathrm t(\mathbf1_{(0,t]}(|Y|))+\mathrm t(\mathbf1_{[1/t,\infty)}(|Y|))
                         \le C t^\beta\qquad(0<t\le1).                   \tag{4}
\]
The exponent is computable and \(C\) is computable for fixed algebraic constants.

## Argument

### Arithmetic of directional moments

Write \(C_n(z+z^{-1})=z^n+z^{-n}\), so \(C_0=2,\ C_1(t)=t\),
\(C_{n+2}=t C_{n+1}-C_n\) and \(C_{-n}=C_n\).
For \(n\in\mathbb Z^d\) set \(m_n=\int z^n\,d\mu\).
For exponents permitted by the inverse requirements,
\[
           m_n=\mathrm t\left(\prod_i C_{n_i}(X_i)
                                \prod_j U_j^{n_{s+j}}\right)\in\mathbb Z. \tag{5}
\]
Indeed [C1511 (1)](Yin_C_A1511_v1.md#statement) gives the Brown law of the substitution and [C927](Yin_C_A0927_v1.md#matrices-and-bounded-traces) gives its first moment.
Apply them with normalized trace before multiplying by \(k\).
In the exceptional case change \(n\) to \(-n\) if necessary and take complex conjugates.

For a fixed direction, changing its sign as needed, \(m_{an}\) for \(a\ge1\) is the trace of the \(a\)-th power of a single integral matrix.
Use one auxiliary two-dimensional factor per interval coordinate and on it the matrix
\[
               V_i=\begin{pmatrix}X_i&-I\\I&0\end{pmatrix}.
\]
It has integral inverse and the sum of the two diagonal blocks of \(V_i^j\) is \(C_j(X_i)\) by the recurrence.
The \(V_i\) commute on the combined factors since their coefficients commute.
Take \(\prod_i V_i^{n_i}\prod_j U_j^{n_{s+j}}\), with the original \(U_j\) acting identically on the auxiliary factors.
Successive partial traces give the assertion.

For this fixed matrix the cyclic rotation count of [C2208](Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) gives \(m_{pn}\equiv m_n\pmod p\) for every sufficiently large prime \(p\).
In length \(p\) the nonconstant lists of edges come in orbits of size \(p\).
Among the finitely many constant lists only the diagonal labels \(g\) with \(g^p=1\) count, and eventually only \(g=1\) qualifies.
The integer edge weights satisfy \(c^p\equiv c\pmod p\).
As \(|m_n|\le D\), we have
\[
           m_{pn}=m_n\quad\text{for all sufficiently large primes
                                  depending on }n.                       \tag{6}
\]
For torsion-free \(G\) the full prime power count there gives
\[
                 m_{pan}-m_{an}\in p^{1+v_p(a)}\mathbb Z
                          \quad(a\ge1,\ p\text{ prime}).
\]
Consequently \(m_{an}=m_{\gcd(a,M)n}\) by removing one prime factor at a time whenever its current prime power exceeds \(2D\).

### What positivity and integrality force on a circle

Here is a direct proof of the Fourier assertion we need.
For context, polynomial interpolation on a finite range of Fourier coefficients converts the level sets into Fourier supports of convolution idempotents.
Compare [Rud59, Theorem 4.2, p. 204](../literature/pdf/Rud59.pdf#page=11) on their coset rings and the [circle argument on p. 205](../literature/pdf/Rud59.pdf#page=12) attributed there to Helson.
We use positivity to get a discrete set of squared norms in a Hilbert space, and (6) to eliminate the remaining nonconstant density.

Fix \(n\), and push \(\mu\) to the circle by \(z\mapsto z^n\).
Write this measure as \(\alpha+\beta\) with \(\alpha\) atomic and \(\beta\) atomless, and write hats for moments with positive exponent convention.
Then
\[
               \frac1N\sum_{j=1}^N|\widehat\beta(j)|^2\longrightarrow0.
\]
Indeed the averaged characters \((z/w)^j\) converge in Cesàro mean to the diagonal indicator and the diagonal has product measure zero.

For every \(\epsilon>0\) the positive shifts \(a\) satisfying
\[
           \sup_j|\widehat\alpha(j+a)-\widehat\alpha(j)|<\epsilon
\]
have bounded gaps.
Keep finitely many atoms up to a sufficiently small tail.
The nonnegative powers of their tuple have a finite net consisting of powers, with accuracy as small as desired.
Subtracting the exponent of an approximating net point from each large exponent gives a return close to the identity within bounded distance of that exponent.
For each fixed \(j\), choose such shifts with \(|\widehat\beta(j+a)|<\epsilon\) by the square mean bound.
Thus \(\widehat\alpha(j)\) is arbitrarily close to an integer, hence an integer.
Both measures have integer moments, and taking \(\epsilon<1\) gives a positive period \(h\) of \(\widehat\alpha\).
This concentrates \(\alpha\) on the \(h\)-th roots by integrating \(|z^h-1|^2\).
Use \(h=1\) if there are no atoms.

We next show that \(\widehat\beta\) is finitely supported.
Use the weak closure of the powers \(z^j\), \(j\in\mathbb Z\), in \(L^2(\beta)\).
It is compact and metrizable in the weak topology, by boundedness and separability.
All pairwise inner products on it are integers, by taking successive limits in each argument separately.
Let \(K\) be the intersection over \(N\ge1\) of the weak closures for \(|j|\ge N\).
It is invariant under multiplication by every power.
If the moments do not vanish eventually, a weak limit along unbounded absolute exponents can have nonzero pairing with \(1\), by integrality and boundedness.
Choose a nonzero \(v\in K\) of least squared norm, which is a positive integer.

If \(v\,d\beta\) has infinitely many nonzero moments, the same argument gives a subsequence \(z^{a_i}v\) with \(|a_i|\to\infty\) converging weakly to a nonzero \(w\in K\).
Weak lower semicontinuity and minimality give \(\|w\|=\|v\|\), so the convergence is strong.
Squared distances are integers, forcing eventual equality.
Two different exponents then force \(v\) to be supported on a finite set, impossible for an atomless measure.
Thus \(v\,d\beta\) has finite Fourier support and is a trigonometric polynomial times Haar measure, by uniqueness of moments.
But \(v\) vanishes on the absolutely continuous part of \(\beta\), being a weak limit of powers with absolute exponent tending to infinity.
Indeed, testing on that part integrates against an \(L^1\) density, where the moments decay by approximation with trigonometric polynomials, as in the [Riemann–Lebesgue lemma](../audits/literature/Tao09/readme.md).
The measure \(v\,d\beta\) is therefore also singular, a contradiction.

Choose infinitely many primes in a fixed unit residue \(u\) modulo \(h\) by the pigeonhole principle.
For every fixed nonzero integer \(j\), (6) in direction \(jn\) along those primes and eventual vanishing of \(\widehat\beta\) give
\[
                         m_{jn}=\widehat\alpha(uj).
\]
For all large \(j\) this equals \(\widehat\alpha(j)\), so periodicity gives \(\widehat\alpha(uj)=\widehat\alpha(j)\) for every \(j\).
Consequently \(\beta\) is constant times Haar measure.
Now (6) for \(1\le j\le h\) gives \(\widehat\alpha(pj)=\widehat\alpha(j)\) for all integers \(j\) and every sufficiently large prime \(p\).
Every unit residue modulo \(h\) is a product of such primes modulo \(h\).
Indeed one can choose a positive representative congruent to one at the finitely many excluded primes not dividing \(h\), by the Chinese remainder theorem.
Thus all unit power maps preserve \(\alpha\), giving equal masses on the primitive roots of each order.

In the torsion-free case the moments with \(j\ge1\) are periodic with period \(M\) by (2) and the prime power calculation.
The same period holds on all of \(\widehat\alpha\) by its existing periodicity and agreement on the positive integers.
Every atom is therefore an \(M\)-th root.

### Reconstructing the tori

For \(z\in\mathbb T^d\) define
\[
 L(z)=\{v:z^v\text{ is a root of unity}\},\qquad E_v=\{z:v\in L(z)\}.
\]
Each \(L(z)\) is a subgroup of \(\mathbb Z^d\) with torsion-free quotient.
Such subgroups have bases extending to a basis of \(\mathbb Z^d\), by the [primitive lattice argument in C692](Yin_C_A0692_v1.md#a-subspace-and-its-quotient).
In particular there are only countably many.

For every bounded measurable \(f\), and also for \(f\in L^1(\mu)\), the circle calculation gives
\[
          \lim_{a\to\infty}\int f(z)z^{a!v}\,d\mu
                            =\int_{E_v}f\,d\mu .                          \tag{7}
\]
On \(E_v\) use dominated convergence.
Off \(E_v\) the pushforward of \(f\,d\mu\) by this character has an integrable density relative to Haar measure by absolute continuity, so its moments decay.
It follows that the restriction of \(\mu\) to \(E_v\) still has integer moments by using \(f(z)=z^n\).
Iterating (7) with earlier indicators included and taking differences gives this for finite Boolean combinations of the \(E_v\).
Passing to decreasing intersections shows that the mass of each stratum \(L(z)=L\) is an integer.
Only finitely many strata can have positive mass, and these carry the entire measure.
For such an \(L\) the values of \(z^v\) at its basis vectors on the stratum belong almost surely to finite lists of roots by the circle result.
This leaves only finitely many characters \(\chi\) defined by \(z^v=\chi(v)\) on \(L\), with the bound (2) when applicable.

Assign each pair the mass of its stratum with these specified values.
In the extended lattice basis, \(T_{L,\chi}\) has some coordinates fixed at roots and the others free.
A Haar point on it has \(L(z)=L\) almost surely since every character outside \(L\) has Haar distribution and the lattice is countable.
For each \(n\), the moment \(m_n\) receives zero contribution from outside \(E_n\) by the circle result.
On \(E_n\) the contribution is the sum of \(w_{L,\chi}\chi(n)\) over the pairs with \(n\in L\).
These are exactly the moments of (1).
Uniqueness of Fourier coefficients proves (1), and the almost sure identification of the pair proves uniqueness of its weights.

Choose a common multiple \(m\) of the orders of the finitely many characters.
For every unit \(u\) modulo \(m\), replacing \(\chi\) with \(\chi^u\) in (1) preserves the moments, by unit invariance of the atomic part in each direction.
This gives the cyclotomic invariance, and coordinate inversions preserve \(\mu\) by construction.

### Logarithms on the translates

Parametrize each translate in the extended basis by a torus of dimension \(d-\operatorname{rank}L\).
The original coordinates are monomials times roots of unity of order dividing \(m\).
Thus the minors of \(F\circ\pi\) are Laurent polynomials with coefficients in \(\mathbb Z[\zeta_m]\) for a primitive \(m\)-th root \(\zeta_m\).
A nonzero Laurent polynomial vanishes only on a Haar null set, by induction in the variables using a nonzero coefficient and the one-variable root bound.
Hence the rank is almost everywhere the largest size \(r\) of a nonzero minor.
On all cyclotomic conjugates with the same basis one can choose the same minor, since applying any automorphism of the cyclotomic field preserves nonvanishing.
Use \(1\) if \(r=0\).

For clarity, all unit powers act as field automorphisms here.
If a primitive root and its \(p\)-th power for a prime \(p\nmid m\) had different monic minimal polynomials \(f,g\), these integral factors of \(x^m-1\) would satisfy \(f(x)\mid g(x^p)\).
Reduction modulo \(p\) would give a shared factor of the reductions of \(f,g\), impossible since \(x^m-1\) is square-free there.
Factoring a positive unit representative into primes proves the assertion.

Multiply the chosen minor polynomials over all field automorphisms, with repetitions of translates allowed.
The product is nonzero with integer coefficients by invariance and algebraic integrality.
The Haar integral of its logarithmic modulus is nonnegative.
Indeed in one variable the mean of \(\log|z-a|\) is \(\log^+|a|\) by the logarithmic series inside the disk and factoring out \(a\) outside.
For \(|a|=1\) take the radial limit, dominated near the only singularity by a constant plus the absolute logarithm of angular distance.
After clearing Laurent powers, successive integration thus bounds the mean below by the log modulus of a nonzero leading coefficient obtained by taking one variable at a time.
The logarithms are bounded above throughout each compact torus, so this also proves integrability.

Almost everywhere the product of the positive singular values dominates the absolute value of the chosen minor by taking the \(r\)-th exterior power.
Sum the logarithms over conjugates and divide out the constant repetitions.
The common weight on each orbit and \(\pi_*\mu=2^s\nu\) now give
\[
          \int\sum_{\sigma_j(F(x,u))>0}\log \sigma_j(F(x,u))\,d\nu\ge0,
\]
where \(\sigma_j\) are ordinary singular values.
This proves (3) and the square assertion by [C1511 (1) and (2)](Yin_C_A1511_v1.md#statement), again rescaling the trace.

### Projections from integer matrices

Under the assumptions in part 3, the joint Brown measure is the joint spectral measure.
Indeed the individual Brown measures are their spectral measures by spectral calculus in the logarithmic formula.
These are the marginals by [C1511 (1)](Yin_C_A1511_v1.md#statement), and the joint moments in ordinary powers of the \(X_i\) and Laurent powers of the \(U_j\) agree by the same first moment argument as in (5).
These functions determine measures on the compact product.
Evaluation of matrices and their support projections is now pointwise, giving equality of ranks in (3).

Let \(\Gamma\) be the group of the \(2^s\) sign choices, acting by the corresponding coordinate inversions.
For almost every spectral point, all its lifts belong to the full measure set where the pairs from (1) are identified.
They give precisely one \(\Gamma\)-orbit of pairs, possibly with repetitions.
Consider the functions
\[
             \sum_{\delta\in\Gamma}(\delta z)^n
                    \mathbf1_{\{v\in L(\delta z)\}},\qquad \pi(z)=(x,u). \tag{8}
\]
As spectral functions they are weak operator limits of the integral matrices on the right in (5) before tracing, with exponent \(n+a!v\).
In fact the latter spectral functions are the sums of \((\delta z)^{n+a!v}\), uniformly bounded by \(2^s\).
Any vector pairing against the spectral resolution has an integrable density relative to \(\nu\) since the trace is faithful.
Lift this density by \(\pi\) and apply (7) to obtain the claimed limit.
Every matrix group coefficient is therefore an integer, being the limit of such coefficients.
Square summability makes the support finite.

For a fixed occurring \(L_0\) choose \(v\in L_0\) lying in none of the finitely many occurring \(L\) that fail to contain \(L_0\).
Their rational spans intersect the span of \(L_0\) in proper subspaces by primitivity, and a finite union of proper subspaces over an infinite field does not cover the space, as seen by multiplying linear forms.
Clear denominators, taking \(v=0\) when \(L_0=0\).
Then (8), for \(n\in L_0\), sums the character values at \(n\) exactly for the lifts whose lattice contains \(L_0\).
Average these sums with weights \(\overline{\chi_0(n)}\) over \(L_0/mL_0\), using any representatives.
By finite character orthogonality the result counts the lifts with lattice containing \(L_0\) and character restricting to \(\chi_0\).
Descending on the lattice rank, subtract the already obtained counts for strictly larger lattices with this restriction.
Thus the count for the exact pair belongs to \(M_k(\mathbb CG)\).
Summing over a sign orbit and dividing by \(2^s\) gives the projection asserted in part 3.
A scalar polynomial vanishes either identically or almost nowhere on each translate and agrees under signs, proving the kernel assertion.

When \(G\) is torsion-free, [Ope26g, Corollary 1.2(i)](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001), with the [support proof checked in R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem), identifies the trace of each such projection with its augmented rank.
It is a positive integer.
The weight of a translate in an orbit of size \(l\) is \(2^s/l\) times this trace, also an integer.

On each translate all generalized inverse expressions have rational entries almost everywhere in the torus variables.
Indeed adjunction conjugates coefficients and inverts the variables.
For a matrix \(B\) with rational entries, the limit of \((B^*B+tI)^{-1}B^*\) at \(t\downarrow0\) is its generalized inverse.
In each entry take the first nonzero coefficient in \(t\) of numerator and denominator after clearing fractions, ignoring identically zero numerators.
These coefficients are nonzero almost everywhere and their orders decide the finite limit.
Thus the rank is constant almost everywhere by minors and agrees across a sign orbit.
Summation against integer orbit traces proves the rank assertion.

### Independent free letters

With the free letters present, the joint spectral representation of the original tuple tensored with the regular representation of \(F_e\) computes all traces by integration over \(\nu\).
For affiliated inverses, injectivity is equivalent to zero kernel almost everywhere by spectral calculus and faithfulness, and the same regularized inverse formula computes the inverse fiberwise.
On a translate, evaluating the expression therefore uses \(F_e\) together with the monomials from an abelian group \(\mathbb Z^{d-\operatorname{rank}L}\), by the ordinary Fourier representation on its dual torus.
Each of the \(d\) original torus coordinates is one abelian letter times a root of unity.
For the first \(s\) take this unitary plus its adjoint.
The trace computed with probability on that translate and with the ordinary free group trace is exactly the trace in [C1746](Yin_C_A1746_v1.md#statement) for the resulting expression.
That result gives integer rank and (4) for this trace.
The ranks agree on sign orbits by the change of variables, so the weights used in summing the ranks are the integer orbit traces.
By (2) there is a computable finite list of possible scalar phases.
Use the least exponent and \(k\) times the largest constant over this list for (4), with the computability stated in C1746.

## Current assessment

[Selected decision](#decision-reviewed-torus-laws)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:51 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint Brown laws, rank and logarithm comparison, spectral projections, integer ranks and uniform tails. |
| argument | [Argument](#argument) | Power traces, the circle argument, reconstruction, minors, weak limits and free letters. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Matrix and scalar polynomial and inverse substitution for joint Brown laws, rank and logarithms. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | First complex moment of a bounded operator. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Cyclic counting for integral matrices at prime powers on torsion-free groups. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Extension of a primitive lattice basis only. |
| dependency | [Ope26g U001](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) on traces of idempotents over a torsion-free group. |
| dependency | [R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Scope of the support theorem proof check. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Rank and uniform tails of expressions with free and central letters. |
| support | [Rud59](../literature/pdf/Rud59.pdf#page=11) | Classical idempotent comparison and attribution, Theorem 4.2 and pp. 204–205. |
| support | [Tao09](../audits/literature/Tao09/readme.md) | Attribution for decay of moments of integrable densities. |

### Decision reviewed-torus-laws

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:54 |
| status | proved |
| reason | The directional limits reconstruct the Haar translates and their projections. Conjugate minors give the logarithmic sign under the stated rank equality. I accept all three parts after R2402, including the distinction between generalized inverses in the tuple and genuine inverses with free letters. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint Brown laws, rank and logarithm comparison, spectral projections, integer ranks and uniform tails. |
| argument | [Argument](#argument) | Power traces, the circle argument, reconstruction, minors, weak limits and free letters. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Matrix and scalar polynomial and inverse substitution for joint Brown laws, rank and logarithms. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | First complex moment of a bounded operator. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Cyclic counting for integral matrices at prime powers on torsion-free groups. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Extension of a primitive lattice basis only. |
| dependency | [Ope26g U001](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) on traces of idempotents over a torsion-free group. |
| dependency | [R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Scope of the support theorem proof check. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Rank and uniform tails of expressions with free and central letters. |
| support | [Rud59](../literature/pdf/Rud59.pdf#page=11) | Classical idempotent comparison and attribution, Theorem 4.2 and pp. 204–205. |
| support | [Tao09](../audits/literature/Tao09/readme.md) | Attribution for decay of moments of integrable densities. |
| review | [R2402](../audits/reviews/Yin_R_A2402_v1.md#finding) | Independent review of the entire proof including the inverse conventions and declared input interfaces. |
