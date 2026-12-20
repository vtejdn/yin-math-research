---
author: Yin
---

# Uniform comparison of orbital averages and simultaneous choice of bases

## Finding

At 2026-12-20T15:03 UTC I independently checked both conclusions and the full argument of [C969 in its initial revision of 2026-12-20T15:00 UTC](../../claims/Yin_C_A0969_v1.md#decision-initial).
I was a separate agent outside proof development.
For this initial review I received the fixed claim, its named inputs, the applicable rules and the human requirements, and read the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) only for scope.
I saw no proposer discussion, defense or earlier review of this claim.

**Mathematical finding.**
The argument establishes (1) for arbitrary Borel probabilities at fixed \(d,g\) satisfying the stated trace tests and establishes the simultaneous empirical choice when \(N_j\to\infty\).
It includes reducible tuples, repeated list positions, common zeros and moving coefficients.
I found no missing implication.
This review does not establish a comparison for increasing block size or completion of the Task.

**Invariant polynomials.**
Conjugating a scalar entry replaces it by the transposed entry of the adjoint matrix.
Using independent matrices in those adjoint slots thus makes the integrated polynomial holomorphic in all \(2g\) matrices.
For a simultaneous conjugation by \(V^*(\cdot)V\), left translation \(U\mapsto VU\) preserves the integral.
After clearing a determinant power, the identity for general changes of basis is polynomial in the change of basis matrix.
The Cayley substitution clears to a polynomial vanishing on the Hermitian real form, whose real basis is also a complex basis of the full matrix space.
The inverse \(T=-i(W-I)(W+I)^{-1}\) gives the identity on the dense open set where the substitution is invertible.
Procesi therefore applies before specialization to adjoints.
Taking a maximum over the representations of the finitely many averaged monomials controls both word length and degree in traces.
Normalizing the traces only rescales coefficients.

**Orbital zeros and uniformity.**
The zero convention gives a bounded Borel integrand.
If \(a=0\), continuity, nonnegativity and full Haar support force \(A=B=0\) everywhere on the orbit.
Otherwise \(S=A/a\) belongs to the closed nonnegative integral-one subset of the space of restrictions of degree at most \(4l\).
Each matrix entry has degree two in \(U,\bar U\), and the \(L^1\) norm on restrictions is a genuine norm, so this subset is compact in uniform norm.
For each fixed \(U\) the translated Cayley chart is dense in the unitary group.
A nonzero restriction pulled back by this chart has a nonzero polynomial numerator in real coordinates and nowhere vanishing denominator there.
The polynomial null-set argument and integration over independent \(T,U\) give Haar measure zero for its zeros by left invariance.
If \(S_n\to S\) uniformly and \(\delta_n\downarrow0\), then \(\{S_n\le\delta_n\}\subseteq\{S\le\delta_n+\|S_n-S\|_\infty\}\).
The right side has measure tending to zero, which verifies the compactness argument for (2).

The geometric approximation has mean error at most \(\sup_S\Pr(S\le\delta)+(1-\delta/M)^k\) for \(0<\delta<M\).
Its expansion uses \(\int RS^r\,dU\), bounded by \(M^{r+1}\) and represented by the stated trace quotients with vanishing numerator at \(a=0\).
Thus no moment of an unbounded tuple is taken against either outer probability.
I checked the difference quotient in C968 directly from its assumed test (2).
For \(|z|\le C\) the expansion of \(|1+tz|^2/(1+|1+tz|^2)\) has linear term \(t\operatorname{Re}z/2\) and a uniform quadratic remainder.
At a zero denominator both original test terms vanish, and rotation by \(-i\) gives the imaginary part.
Taking the limit in \(j\) before \(t\downarrow0\) justifies comparison for each fixed quotient bound.
This step requires neither irreducibility nor the rest of the equivalence in C968.
For fixed \(k\) only finitely many such comparisons are needed with coefficients depending on \(M,k\).
The outer signed measure costs at most twice the mean error, which can be made arbitrarily small by choosing \(\delta\) first and then \(k\).

**Empirical choices.**
For \(\eta>0\) the tests and their individual Haar means are continuous in all coefficients and \(\eta\) by bounded convergence.
The supremum over this separable parameter space is measurable by countable restriction.
For each pair \(p,q\), passage to \(\eta=0\) recovers the zero convention also in the Haar mean.
This bounds every unregularized discrepancy by the same measurable supremum pointwise, without interchanging a supremum and a limit.
Conditional expectation over the copy bounds the centered supremum by the mean supremum of differences.
Swapping entire pairs of evaluations independently gives the sign representation simultaneously for every test, even with different \(Z_i\).

At a grid level \(s\) the sign of \(B-s(A+\eta)\) is a quadratic test in the real coefficient variables and \(\eta\).
The lift to monomials of degree at most two has fixed dimension \(D\).
In C959 at most \(D\) independent equations specify the affine intersection responsible for all equalities, and the remaining strict signs have the region bound on that intersection.
This yields at most \(C_\rho(1+N)^{2D}\) patterns at fixed \(d,g,l,\rho\).
For each fixed double sample the quantized differences have modulus at most one.
The product of the sign moment generating functions is at most \(\exp(Nt^2/2)\) for their unnormalized sum, as in C962.
The two tails at \(t=u\) and the union bound cost at most \(2C_\rho(1+N)^{2D}\exp(-Nu^2/2)\).
This estimate is pointwise in the samples for the conditional average over finitely many sign vectors, so choosing measurable representatives of the grid patterns is unnecessary.
The quantization error is at most \(2\rho\).
Taking \(N\to\infty\) before \(u,\rho\downarrow0\) gives uniform decay of the expected discrepancy.
A choice with total discrepancy at most twice its expectation exists also when that expectation is zero.
The degree classes are nested, so increasing the degree at thresholds where the expected errors tend to zero works for both lists at every fixed degree.
Adding (1) at each such fixed degree gives exactly the scalar test of C959 on the entries and their conjugates.

**Source check.**
I checked [Procesi's setting on p. 310](../../literature/pdf/Pro76--journal.pdf#page=5) and [Theorem 1.3 on p. 313](../../literature/pdf/Pro76--journal.pdf#page=8) against the cited source record.
I accept the theorem for simultaneous general linear conjugation over \(\mathbb C\) at statement and applicability depth without a full review of its original proof.
For the locally proved strict region bound I checked [Baldi and Vershynin, Lemma 2.2(1), p. 7](../../literature/pdf/BV19--arxiv-v3.pdf#page=7) for at least as many hyperplanes as dimensions and [Stanley, Lemma 2.1, p. 404](../../literature/pdf/Sta07--PCMI.pdf#page=16) for deletion and restriction.
For fewer hyperplanes the binomial sum already counts all binary strings.
The [proof of Lemma 4.1, pp. 10–11](../../literature/pdf/BCH24--arxiv-v2.pdf#page=10) uses independent copies and row swaps as indicated by C_F0398.
The present proof supplies the symmetrization directly and uses no row estimate from that lemma.
I found no outstanding source issue at these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C969 statement](../../claims/Yin_C_A0969_v1.md#statement) | Both conclusions with the fixed sizes, degree quantifiers, unrestricted coefficients, probability hypotheses and empirical length condition. |
| [Finding](#finding) | [C969 argument](../../claims/Yin_C_A0969_v1.md#argument) | Whole argument from formal invariance to the single sequence of empirical choices, including zeros, uniform approximation and measurability. |
| [Finding](#finding) | [C968 trace tests](../../claims/Yin_C_A0968_v1.md#trace-polynomials-on-one-block-size) | Normalized trace coordinates and test (2) assumed at the fixed size on all tuples. |
| [Finding](#finding) | [C968 bounded quotients](../../claims/Yin_C_A0968_v1.md#bounded-quotients) | Direct check of the uniform implication from (2) with common zeros. |
| [Finding](#finding) | [Procesi](../literature/Pro76/readme.md#yin) | Theorem 1.3 on the independent formal matrices before specialization. |
| [Finding](#finding) | [C959 scalar comparison](../../claims/Yin_C_A0959_v1.md#two-polynomial-values) | Condition (1) with conjugate coordinates. |
| [Finding](#finding) | [C959 sign count](../../claims/Yin_C_A0959_v1.md#a-uniform-finite-net-for-varying-coefficients) | Affine region count with equalities after a fixed quadratic lift. |
| [Finding](#finding) | [C962 exponential moment](../../claims/Yin_C_A0962_v1.md#balancing-all-pencils) | Independent signs with coefficient bound one and both tails. |
| [Finding](#finding) | [C_F0398 symmetrization](../../claims/Yin_C_F0398_v1.md#spread) | Independent copies and swaps as methodological support. |
