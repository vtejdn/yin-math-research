---
author: Yin
---

# Independent review of the stationary quadratic law and the finite parameter restriction

## Finding

At 2026-12-29T01:30 UTC I found the full statement and argument of [C2218 v1](../../claims/Yin_C_A2218_v1.md#decision-initial) valid at their stated scope.
I reviewed the fixed proposal for Yin as a separate agent who took no part in its development.
I read the statement and proof, then the cited comparisons and the determinant contract, without development discussions, author defenses or prior findings.

**Law and determinant.**
Symmetry puts both extreme points in the support and determines the law from that of the square, including any mass at zero.
The excluded point mass accounts for the case \(a=0\).
For \(0<a<1\) the upper endpoint forces \(c>1\) while the lower endpoint forces \(c<1\).
At \(a=1\) the lower endpoint gives exactly \(c\le1/4\).
The squared angular derivative is largest at \(c=1/4\) for each interior \(x\), where cancellation gives \((1-x)/(3-x)\).
Continuity therefore gives the uniform contraction even at the endpoint with zero radicand.
The nested intervals from fair signs yield the unique stationary law by coupling arbitrary terminal values under the same prefix.
At each depth the separated intervals give the clopen partitions for \(c<1/4\).
At equality they cover the interval and at most two contain any given point, so the mass bound tends to zero there too.

The two logarithmic estimates after \(N\) initial plus signs bound \(-\log u\) above and below by positive multiples of \(2^N\) for \(N\ge1\).
The threshold for \(1-X\le e^{-t}\) is \(-\log u\ge t+\log2\), giving the two-sided tail by the geometric law of \(N\).
Its integral diverges while the positive part of \(\log(1-X)\) is bounded.
Faithfulness identifies the support with the spectrum, giving the asserted projection traces after multiplying by \(k\).
It also turns zero mass at \(1\) into injectivity of \(I-T\).
For a realization with rational entries, a positive common denominator \(d\) gives the omitted-zero logarithm \(k(\log d+\mathbb E\log(1-X))=-\infty\) for \(d(I-T)\).
This single integral matrix violates both [A0006 bounds](../../tasks/Yin_T_A0006_v2.md#contract), including the template bound by marking its finitely generated support subgroup.

**Moments and elimination.**
Equating the moments of \((1-X)^2\) and \(q(X^2-1)\) and using symmetry to remove odd powers of \(X\) gives (4), with all divisors nonzero for \(q\le-4\).
At a primitive \(l\)-th root of unity for an odd prime \(l\), the earlier divisors each contribute one factor of \(\pi\), so the loss at degree \(j<l\) is at most \(j\) factors.
The translated cyclotomic polynomial satisfies Eisenstein's criterion at \(l\), and \(l\) is a unit times \(\pi^{l-1}\) locally.
For \(1\le j\le l-2\), neither \(j\) nor \(2j\) is a multiple of \(l\), so the binomial coefficients supply enough factors for a zero residue.
The final coefficient \(-2l^2\) supplies more than \(l-1\) factors.
The residue \(-2\) thus proves a genuine pole, also for \(l=3\).

In (7) the common matrix denominator works for every polynomial in the generators.
One integer specialization avoiding its zero set works simultaneously for the scalar entries in the base field because these are independent of the transcendence basis.
This proves both the finite set of possible denominator primes for rational moments and the finite set of possible finite poles over \(\mathbb Q(q)\).
For rational entries the direct trace expansion introduces only entry denominators and \(k\).
Each group trace is among the stated word sums, even after padding the list of labels by zero matrices.
A common zero over an extension field would put every \(M_l\) in the same finitely generated algebra regardless of the choice of word subset at each prime, contradicting the distinct poles.
The maximal ideal argument therefore guarantees termination of the finite identity search.
Clearing denominators before specialization keeps a nonzero polynomial on the left, and \(q=-1/c\) preserves nonvanishing as a rational function.
Only the selected trace agreements at bounded size and support are needed.

**Prime test.**
Integrality through degree \(i\) gives a reduced functional annihilating the image of \(L\) while preserving \(1\).
For \(2\le r\le(p-1)/2\), \(A-qB\) is invertible on \(V_{r-2}\) with zero top diagonal at degree \(r-1\), giving the unique monic kernel vector.
The factors \((x\pm1)^{2p}=y^p+1\pm2x^p\) yield the stated Frobenius expansion.
The odd part multiplied by \(x^p\) is even and has \(y\)-degree at most \(p-2\).
Thus only multiples of \(h\) can contribute a new low-degree direction, and \(2qBh\) is already in the lower image since \(q\ne1\).
This proves both inclusions in (6) even if the added direction is redundant.

**Inputs and limits.**
The two comparisons below supply motivation only.
The argument assumes neither an infinite operator chain nor a one-sided comparison.
I found no missing substantive proof input at these interfaces and conducted no external source audit or Task completion review.
The proof gives neither infinitely many detecting primes nor a decision on realizability at \(c=1/8\) with unrestricted support.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2218_v1.md#statement) | All hypotheses and conclusions, including partial trace data and the conditional exclusion at infinitely many primes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2218_v1.md#argument) | Whole proof from stationary measure through the finite field reduction. |
| [Finding](#finding) | [Scalar comparison](../../claims/Yin_C_A2074_v1.md#why-a-scalar-selfadjoint-substitute-fails) | The sign model at one eighth and the stronger chain requirements. |
| [Finding](#finding) | [One-sided tests](../../claims/Yin_C_A2173_v1.md#two-tests-at-the-upper-endpoint) | Equal laws and the separate operator comparison used for motivation. |
| [Finding](#finding) | [Determinant contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, omitted zero and the implications of one integral divergent example. |
