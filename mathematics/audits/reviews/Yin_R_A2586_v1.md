---
author: Yin
---

# Independent review of the linear common denominator test for unitary traces

## Finding

At 2026-12-30T20:42 UTC I found the full [statement](../../claims/Yin_C_A2606_v1.md#statement) and [argument](../../claims/Yin_C_A2606_v1.md#argument) of C2606 v1 correct, including the uniformity in (1), the signed limit and the application to C2207.
I performed this initial review as a separate agent outside proof development, with the fixed mathematical texts, the specified source passages and edition note, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules.
I consulted no earlier review findings or development discussion.
The determinant uses the summed trace and omits the zero singular values as in the contract.
The sufficient conditions concern the stated rational unitaries and give no general resolution for integral group-ring matrices.

### Prime averages and source verification

I checked Cuny, Eisner and Farkas, arXiv:1701.00101v6, [p. 1](../../literature/pdf/CEF19--arxiv-v6.pdf#page=1), [p. 3](../../literature/pdf/CEF19--arxiv-v6.pdf#page=3) and [pp. 17–19](../../literature/pdf/CEF19--arxiv-v6.pdf#page=17), against the [edition note](../literature/CEF19/readme.md#yin).
I accept Lemma 4.1 and (10) for the nonconstant polynomial \(P(x)=x\), and the prime number theorem invoked on p. 18, including modulus one.
The warning on p. 1 concerns a different return-time example.
The equal-weight average over the first \(\pi(R)\) primes is exactly the required average.
I found no missing substantive source for this use and did not re-audit the underlying analytic number theory proofs.

At order \(q\), reduction of units onto those modulo \(q/\gcd(q,m)\) is surjective by lifting on each prime power and has equal fibers, including when the target modulus is one.
At infinite order the \(m\)-th power still has infinite order.
The scalar limits thus give (6) by bounded convergence.
Products of \(j\) circle variables give the higher moments with total mass \(k^j\), finite for each fixed \(j\).
Reality of the traces and compact support then give a unique limiting law for \(x_p\) by polynomial approximation.
Restricting to \(p\le tR\) multiplies the limiting integral by \(t\), since \(\pi(tR)/\pi(R)\to t\) for each fixed \(0<t\le1\).
Approximation in the second coordinate gives (7) even when the first marginal has atoms.

### Uniformity and denominator conditions

The excluded primes are finite under the weaker group hypothesis.
Rotation preserves the identity of the ordered group product by conjugation.
Only constant paths can survive modulo \(p\), and their common label must be the identity.
Frobenius on the reduced rational coefficients gives (8) with the full diagonal sum.
For a covered prime \(D d_m x_p\) is both integral and in \(p\mathbb Z_{(p)}\), hence in \(p\mathbb Z\), even if \(p\mid D\).

Any failure of uniformity would give cutoffs and choices \(D_R\) with the counted fraction bounded away from zero.
After taking \(D_R/R\to c\), the nonzero integer quotients \(j=D_R d_m x_p/p\) with \(p/R\ge\epsilon\) lie in a fixed finite set.
For \(c=0\) they are eventually impossible.
Otherwise the residual \(|d_m c x_p-jp/R|\) is at most \(2kd_m|c-D_R/R|\).
The limiting lines have finite vertical sections and therefore zero product measure.
Closed neighborhoods and (7) leave at most the fraction \(\epsilon\) in the limit, a contradiction as \(\epsilon\downarrow0\).
Consequently the minimum in (2) differs from the unequal-trace fraction by \(o(1)\), since \(D=d_m\) eventually covers all equal traces.
The mean in (6) converges along every subsequence, so the first inequality of (3) uses exactly the lower limit for each \(m\).

The simultaneous denominator works at \(R=N/m\) with \(C=C_0m\).
With one prime in the entry denominators all reduced trace denominators are powers of that prime, so their maximum is their least common multiple.
For varying \(d_{mp}\), the density assumption gives \(|d_{mp}d_m x_p|<p\) off a set of relative density zero, forcing equality of the traces directly by (8).

### Spectral and logarithmic conclusions

For (4), zero padding preserves the positive singular values.
On a primitive orbit the lowest nonzero coefficient of \(\prod_\zeta\det(xI+P(\zeta)^*P(\zeta))\) is a positive integer by symmetry and integrality of the cyclotomic coefficients.
It equals the squared product of the positive singular values across the orbit, with the empty product equal to one at rank zero.
For Haar measure a nonzero maximal minor bounds the logarithmic sum from below almost everywhere by the logarithm of its modulus.
The circle mean after factorization is nonnegative, including roots on the circle by integrability of the logarithmic singularity.
For fixed \(P\) the positive parts are uniformly bounded, hence the orbit and Haar bounds also control the negative parts in the mixture.
This gives the finite comparison integral in (3) by taking \(P(z)=1-z\).
For (5) order one is omitted, and the chord bound requires \(q\ge4/\delta\) for any contributing primitive orbit.
The two arc counts have total normalized error at most \(2\cdot4^{\omega(q)}/q=O_\alpha(q^{-\alpha})\), since only finitely many primes violate \(4\le p^{1-\alpha}\).
The main term and Haar contribution are \(O(\delta)\) per unit mass, giving the asserted uniform bound after mixing.

The two atoms at one cancel before radial passage.
Off one the stated bounds give domination in the finite case, and Fatou applied to \(\log 2-\log|1-rz|\) forces the integral to tend to minus infinity in the divergent case.
Thus the signed series tends to the comparison integral minus \(\mathcal P(I-U)\), possibly positive infinity.
The absolute estimate follows when the weighted sum is finite.
If all \(\eta_m\) vanish, equality of positive moments gives equality of all Fourier coefficients by conjugation and equality of masses, as required for (4) and (5).

For [C2207 v1, (1)–(3)](../../claims/Yin_C_A2207_v1.md#a-single-sequence) the product with \(\mathbb Z^4\) preserves torsion-freeness and the full matrix size supplies the mass.
Strict decrease at every prime multiple forces the minimum to tend to one.
The limiting trace equals the atom at one, so (6) identifies the rest of the comparison measure with a multiple of Haar measure by Fourier uniqueness.
Its omitted logarithm is zero, and monotone convergence of the nonnegative series gives exactly the cost in C2207 (3).
In the introductory comparison, [C2209 v1, (1)–(3)](../../claims/Yin_C_A2209_v1.md#four-phases-and-the-usual-sum-trace) allows \(Y=1024U\), giving the exponential factor \(1024^j\) with divergent logarithm for \(I-U\).
I checked these two interfaces at the stated uses without undertaking a new review of their upstream constructions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2606_v1.md#statement) | All hypotheses, quantifiers, (1)–(5), denominator criteria and the conclusion for the C2207 unitaries. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2606_v1.md#argument) | Whole proof including (6)–(8), the prime limits, uniformity, matrix and logarithmic estimates, and the direct source and Claim interfaces. |
