---
author: Yin
---

# Extension of monotone semiring homomorphisms

<a id="vra22-u001"></a>
## Polynomial growth and the subsemiring condition

This inspection on 15 December 2026 UTC concerns the [published text](readme.md#yin), pp. 211, 213, 217 and 220–223, and comparison with pp. 2, 4 and 13 of the preprint.
The application is the [second proof in C650](../../../claims/Yin_C_A0650_v1.md#an-alternative-proof-by-extension-of-semiring-homomorphisms).

Use a commutative semiring \(S\) with \(0\) absorbing for multiplication.
The compatible preorder satisfies \(0\preceq1\) and respects both operations.
By [Definitions 1–2 on p. 213](../../../literature/pdf/Vra22--published.pdf#page=5), polynomial growth requires an element \(u\succeq1\) such that for every **nonzero** \(s\) some power \(u^k\) dominates \(s\) and satisfies \(u^ks\succeq1\).
The quantifier on [preprint p. 4](../../../literature/pdf/Vra22--arxiv-v1.pdf#page=4) lacks the exclusion of zero.
The [published version](../../../literature/pdf/Vra22--published.pdf#page=5) makes that exclusion explicit.
The introductory convention for multiplication on the same page prints \(0a=a\).
The usual rule \(0a=0\) is necessary here, since the printed equality at \(a=1\) and the multiplicative identity would give \(0=1\).
The comparison is with the ordinary nonnegative real semiring.
[Definition 5 on p. 217](../../../literature/pdf/Vra22--published.pdf#page=9) takes its spectral points to be monotone additive and multiplicative maps preserving zero and one.

For a subsemiring \(S_0\) with induced preorder, assume that for every \(s\ne0\) in \(S\) there exist \(r,q\in S_0\) with \(1\preceq rs\preceq q\).
[Proposition 3, p. 222](../../../literature/pdf/Vra22--published.pdf#page=14), corresponding to [Proposition 3.9 of the preprint](../../../literature/pdf/Vra22--arxiv-v1.pdf#page=13), gives surjectivity of restriction of spectral points.
The proof forces the prescribed subsemiring comparisons and invokes the spectral theorem in that new preorder.
For C650 use the subsemirings of zero and classes of the form \(1+x\), with \(x\) respectively a projective or arbitrary matrix class.
The integer \(2\) is already a power universal element in the smaller semiring, and \(r=1\) and the column bound for \(q\) work.

### Equations used in the extension

In [Lemma 12 on pp. 220–221](../../../literature/pdf/Vra22--published.pdf#page=12) the function \(f\) only has domain \(S_0\).
After (38), if \(sx=0\), use \(0\preceq sy\) to deduce \(a\preceq_{R_1} b\) before applying \(f\).
One need not evaluate \(f(sy)\).
For (41) multiply (39) by \(r\) and use the two bounds on \(rs\), retaining the comparison \(\preceq_{R_1}\).
Both endpoints are now in \(S_0\), so the induction hypothesis gives (42).

In [Lemma 13(i), p. 223](../../../literature/pdf/Vra22--published.pdf#page=15) the product of the two integer upper bounds is \(n_1n_2\).
In part (ii), writing \(F(x)=f(1+x)-1\) gives \(F(0)=0\), and (50) must use \(f(1+x)-1\le f(1+y)-1\).
The addition and multiplication assertions follow from the semiring identities with the units restored, as also checked in C650.
This step is independent of the proof of Proposition 3.

With the preceding conventions and the local calculations, the published extension result is accepted for the indicated use.
The full source proof, in particular the general asymptotic spectral theorem, has not been independently audited here.
The first proof in C650 is independent of this source.
