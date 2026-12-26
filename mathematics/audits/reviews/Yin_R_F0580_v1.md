---
author: Yin
---

# Independent review of the eigenvalues prescribed by an arrowhead block

## Finding

Reviewed on 2026-12-26T09:06 UTC for Yin.
I reviewed the full statement and argument of [C F0577 v1](../../claims/Yin_C_F0577_v1.md#statement), including the [lower moment assertions](../../claims/Yin_C_F0577_v1.md#lower), as an isolated agent outside proof development.
This was an initial review of the fixed candidate, its specified mathematical inputs and the applicable rules.
I received no proof-development discussion, defense or earlier review of this candidate.

**Verdict**

The characterizations for both products and the simultaneous radial counterexample hold as stated.
I found no mathematical gap.
The positive conclusions use the assumed almost-sure weak convergence under the given coupling.
The negative conclusions supply independent-size models with that weak convergence.
These results cover two polynomials and the indicated modes of the unbounded test question.
They leave the classification for other polynomials and the broader Task unresolved.

### Visible variables and positive conclusions

In the respective color spaces \(\mathbb R^2\) and \(\mathbb R^3\), the coefficients of \(hx_2\) and \(x_1h\) after translation are \(v_1,v_2\) for \(P\) and \(v_1,v_2+\mathrm i v_3\) for \(Q\).
Thus the visible projections are the identities.
For \(P\), eliminating the two different diagonal blocks gives the same characteristic polynomial for \(AB\) and \(BA=(AB)^*\), including at zero by polynomial identity.
This proves conjugation invariance with algebraic multiplicities, which passes to the weak limit by testing against bounded continuous functions.
Both the finite measures and the Brown limit have compact support, so replacing \(f\) by \(F_P\) is legitimate even for unbounded \(f\).
On every path of weak convergence the bounded continuous \(F_S\) therefore work simultaneously.
The absolute integral errors are bounded by \(2\|F_S\|_\infty\), giving convergence of each positive error moment.

### Spectrum and size of the prescribed entries

In \(AC\) the two entries connecting the center to leaf \(j\) are \(t b_j\) and \(s_j b_j\).
For \(Q\), the two real symmetric inputs reconstruct the complex symmetric \(C\) entry by entry, so the product of those connecting entries is \(t s_j b_j^2\) even for nonreal \(b_j\).
The leaf diagonal is \(d_j\).
Consequently the characteristic polynomial has value \(-t s_j b_j^2D'(d_j)=H(d_j)\) at each node, and its coefficient of \(z^k\) is \(-a-\sum_j d_j\).
The two monic polynomials agree since their difference has degree at most \(k-1\) and \(k\) distinct zeros.
A root at a node simply gives \(b_j=0\).
For \(P\) the two roots have equal multiplicity, coalescing into multiplicity \(k+1\) for real \(w\).
For \(Q\) all \(k+1\) eigenvalues equal \(w\).
No diagonalizability is required.

The factorials in \(|D'(d_j)|^{-1}\) give the bound \(2^{k-1}k^{k-1}/(k-1)!\le e^{O(k)}\).
Since \(k=o(n)\) and \(|H(d_j)|\le(1+e^L)^{k+1}\), the squared moduli of the \(b_j\) are at most \(\exp(-(1-o(1))nL)\) uniformly over the allowed targets.
Also \(|a/t|\le(k+1)(1+e^L)e^{-nL}=o(n^{-10})\).

### Entry laws and events

For a normalized strict upper target \(v\), the conditional correction mean \(c=-(1-r)v/r\) cancels the usual atom in expectation.
The contribution \((1-r)v^2+rc^2=(1-r)v^2/r\le n^{-14}\) leaves a positive remainder of the required \(1/n\).
The two correction atoms contribute exactly this remainder through their conditional variance multiplied by \(r\).
Thus every raw upper second absolute moment is one, including on links with \(v=0\).
The signed spike is centered by symmetry, and the two-point diagonal distributions are centered by \((1-r)v+rc=0\).
All targets are deterministic, so the separate entry draws preserve independence.
The exceptional fraction \(O((k+1)/n)\) and the Gaussian second moment tail suffice for (L-off), and only \(k+1\) sites can contribute to (D-trunc).

The ordinary block diagonals cost \(O((k+1)(1+r\log^2 n)/n)\) in the averaged second log moment, by bounding the vector norm by the largest coordinate times the square root of the number of colors.
The center spike adds \(O(q(nL)^2/n)=O((\log n)^{-1/2})\).
Concavity on the product of the uniform site law and the probability law gives all smaller positive orders.
The \(O(n^2r)\) correction probabilities are summable, whereas the independent positive spike events have divergent probability sum \(\sum_n q/2\).
Almost surely the block is eventually isolated and realizes \(H\) on infinitely many sizes.

### Complement and growth quantifiers

With \(m_n=n-k-1\), the inequality \(k_{n+4}-k_n<4/h_n+2<4\) ensures eventually distinct increasing complementary dimensions within each residue class, even if \(h_n\) jumps.
Scaling by \(\sqrt{n/m_n}\) gives circular Gaussian raw uppers of second absolute moment one and the admissible constant zero diagonal law.
Filling missing dimensions on an extension gives the fixed-law theorem on each class.
Its subsequence conclusion depends only on the original entries, and all four conclusions hold on one event.
Undoing the scaling multiplies product eigenvalues by \(m_n/n\to1\).

At the original scale, the quadratic form variance is \((1-\sum_i|u_i|^4)/n\).
The stated net bound is summable since \(2\log 9<8\).
The resulting eventual product radii \(64\) and \(128\) also ensure compact support of the weak limits.
A compact cutoff and uniform continuity therefore give convergence of the weighted complementary integrals for every continuous \(f\) on that event.
The isolated block costs at most \((k+1)\|f\|_\infty/n\) for bounded tests, even when its center is negative or zero.

For a fixed unbounded \(|F_S|\), the disk maxima increase without bound.
The chosen \(h_n\) is eventually positive and nondecreasing, with \(n/h_n\to\infty\).
Rounding gives \((k+1)/n\sim 1/h_n\), and the spike contribution has magnitude asymptotic to \(M_n/h_n\ge\sqrt{M_n}\), irrespective of sign.
This array may depend on \(f\).
For the radial tests, the single deterministic choice \(w_n=e^L,\ h_n=\log\log n\) gives \(L^\alpha/h_n\to\infty\) for every fixed \(\alpha>0\) on the same spike subsequence.
No intersection over exponents is needed.

For \(0<p<1\) the modified centered first diagonal costs \(O((nL+6\log n)^p/n)=o(1)\).
The prescribed block then occurs eventually almost surely, so the absolute error tends to infinity.
This rules out convergence in probability and gives divergence of every positive absolute error moment by Fatou's lemma.
Nonnegativity gives the same conclusion for radial integrals against the mean measures.

### Source scope

I verified the projection and fixed-law interfaces below, including the original diagonal convention.
I used the proved fixed-law result at its stated scope without a fresh audit of its underlying proof chain.
The earlier cycle has \(2(k-1)\) moving entries of modulus \(n^{-1/2}\) in a complete traversal, giving the quoted factor \(n^{-(k-1)}\).
That comparison and the earlier second-moment restrictions supply context only.
I found no unresolved source dependency in this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Almost-sure guarantees](../../claims/Yin_C_F0577_v1.md#statement) | Both products, the weak premise, all indicated diagonal log orders, individual tests and simultaneous radial failure. |
| [Finding](#finding) | [Lower moments](../../claims/Yin_C_F0577_v1.md#lower) | Statement and proof for probability, positive absolute error moments and radial mean failures. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0577_v1.md#argument) | Whole proof, including symmetry, the common weak event and all construction steps below. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0577_v1.md#interpolation) | Actual characteristic polynomial, multiplicities and uniform entry bounds. |
| [Finding](#finding) | [Entry laws](../../claims/Yin_C_F0577_v1.md#laws) | Independence, centering, normalization, tails and occurrence probabilities. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_F0577_v1.md#weak) | Scaling, subsequences, norm control, full weak convergence and growth quantifiers. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_F0575_v1.md#remaining) | Earlier question about small positive exponents. |
| [Finding](#finding) | [Cycle](../../claims/Yin_C_F0575_v1.md#cycle) | Comparison with the earlier factor of \(n^{-(k-1)}\) in the product around the cycle. |
| [Finding](#finding) | [Unbounded tests](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Scope of individual and simultaneous tests and mean measures. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, raw normalization, (L-off), (D-trunc) and coupling. |
| [Finding](#finding) | [Visible projection](../../claims/Yin_C_F0521_v1.md#polynomial) | Scalar translation criterion for the two polynomials. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0186_v47.md#statement) | Almost-sure weak convergence for rescaled Gaussian complements in each residue class. |
| [Finding](#finding) | [Fixed-law model](../../tasks/Yin_T_F0012_v3.md#contract) | Constant zero diagonals, unit second absolute moment upper law and common weak event. |
