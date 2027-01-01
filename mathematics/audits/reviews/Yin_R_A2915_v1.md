---
author: Yin
---

# One-column approximation of ordinary powers in C2925 v1

## Finding

At 2027-01-01T15:20 UTC an isolated agent who had no part in developing the proof independently checked the entire statement and argument of C2925 v1 for Yin.
The reviewer received the fixed mathematical text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the indicated mathematical dependencies, without development discussions, assessments or prior reviews of this claim.
I find the proof valid for both site conventions and both choices of \(Z_n\), including the threshold \(E=m\).

### The infimum and the radius

For either base group, first enlarging a trivial original group as prescribed preserves the original and induced wreath product laws by right coset decomposition.
The resulting nontrivial base ensures infinite conjugacy classes off the identity.
Shifting a nonempty finite support gives infinitely many supports, and conjugating a nonzero shift \(q\) with a lamp far from the original support adds two sites \(i,i+q\) that can be chosen in disjoint pairs.
The shift itself has infinite order.
The groups remain torsion-free for torsion-free inputs by projection to the shift quotient and then to the sites.

The initial support of \(Y\) has summed trace at most one even when \(Y\) has a kernel.
For \(Z^*Z\) the decreasing rearrangement is \(s_n(t/d)^2\), so the cutoff at one trace unit saves at most \(d\int_0^{1/d}s_n(t)^2\,dt\), including at an atom or a zero cutoff.
In [C2870 v2 (1)](../../claims/Yin_C_A2870_v2.md#statement) take the integral input \(m^n Z_n\), whose blocks have factors \(m^{n-j}\), with the prescribed \(d\) and \(N\ge5\).
The [word approximation](../../claims/Yin_C_A2870_v2.md#approximation-up-to-a-diagonal-orthogonal-matrix) approaches this saving after division by \(m^{2n}\), already in the first column and at fixed multiplicity.
For that column \(v\), clearing a dyadic denominator gives the group-ring equality \(V^*V=4^h\).
The projection \(vv^*\) saves exactly \(\|Zv\|_2^2\), and right multiplication by \(v^*\) preserves the column Hilbert norm.
Thus dyadic approximation of the finitely supported rational \(Zv\) preserves the infimum, proving (2).
Bounding \(s_n^{2-p}\) on the remaining interval by \((d^{1/p}\|Z_n\|_p)^{2-p}\) proves (7) for \(0<p<2\), with \(p=2\) immediate.

By [C2922 (2), (4)](../../claims/Yin_C_A2922_v1.md#statement) and [C2923](../../claims/Yin_C_A2923_v1.md#two-choices-of-sites), each \(r>\max(m,\rho)\) has \(\Phi(r-m)<\log r\).
The [fixed-circle argument](../../claims/Yin_C_A2923_v1.md#variable-exponents-and-the-polynomial-test) supplies a fixed positive \(p\le1\) before taking \(n\) to infinity.
For \(r'>r\) a geometric sum with ratio \((r'/m)^p>1\) bounds the block moments up to a fixed factor, and the factor from (7) costs \(o(n)\) in logarithm.
Conversely [C1505](../../claims/Yin_C_A1505_v1.md#statement) applies to bounded \(T\) with trace divided by \(k^2+1\).
Restoring summed trace, [weak convergence](../../claims/Yin_C_A1505_v1.md#a-unit-preserving-the-limiting-metric) gives a positive eventual lower bound on mass above each \(m<a<\rho\) by openness, even at a radial atom.
The block \(A_n\) alone supplies this mass above \((a/m)^n\), of which deleting \(1/d_n\) leaves a fixed positive amount.
This proves (3) and excludes polynomial moments at \(1/\sqrt n\) when \(\rho>m\).

### Bounds and quantifiers

The ratio defining the difference \(h_0(x)-h_w(x)\) for \(x>0\) is \(1+w/[x(x^2+x+w)]\) before taking logarithms.
The stated lower bound and \(h_w^2\le1/(w+x^2)\) give (8), also true at zero by definition.
The [compression comparison](../../claims/Yin_C_A2923_v1.md#the-fixed-exponent-and-a-single-torsion-free-example) uses upper spectral tails, so monotonicity of the scalar function \((\log x)^2\) on \([1,\infty)\) suffices.
Polar decomposition identifies the full trace of \((\log F)^2\) with \(\mathrm t h_w(H)^2\).
In (5), \(kp\log g_i\le\sqrt p/(2\sqrt{1+b^2})\le1\).
The scalar probability traces therefore cost at most \(k^2p\,\mathrm t h_w(H)^2\) beyond the [telescoping logarithm](../../claims/Yin_C_A2922_v1.md#telescoping-the-positive-increments).
Inequality (8) absorbs this cost for finite \(E\), and (5) is vacuous for infinite \(E\).

In [C2923 (8)](../../claims/Yin_C_A2923_v1.md#moment-comparisons) the independent case uses \(\Lambda_p\le\Lambda_{kp}\).
For [the sampling estimate](../../claims/Yin_C_A2923_v1.md#extracting-a-growth-rate-without-convexity-of-the-moment), every power \(j\le n\) and shift degree at most \(j\) admit the same \((n+2)^3\) samples.
The logarithmic error bound has a negative term at most \(-n^2/(2(m+1))\) dominating \((n+1)(\log A+h\log(1+2n))\) beyond a computable threshold.
In the moment estimate before taking any \(p\)-th root, the polynomial losses are uniform in \(0<p\le1\), including the sum of at most \(n+1\) blocks.
The coefficient bound handles all smaller \(n\).
Thus (9) holds, and its exponent at the proposed \(w\) equals \(k^2(1+b^2)np^2/m+p/m\), giving (6) and polynomial growth at \(p=1/\sqrt n\).

When \(s=n\) the zero approximation costs \(O(n)\) in positive logarithm.
Otherwise \(s=\log d+\log(n+2)>1\), so (7) and (6) give the first bound by \(s/p=np=\sqrt{ns}\).
For the second, \(w=s/n\) is admissible and \(c=\varepsilon/[k(1+\log(1+b^2))]\) suffices since \(\varepsilon\le-\log(1-\varepsilon)\).
The exponential derivative bound gives the claimed circle estimate and (7), (9) cost \(O(s/p+nw)\).
Increasing the constants by one leaves positive room to approach the infimum at every \(n,d\).
No support or denominator bound follows.

A lower bound \(-F\) gives \(E\le(1+b^2)^k e^{2F}\), so even the stronger hypothesis holds on increasing \(m\) sufficiently.
Conversely either rate for \(d=n+2\) is sublinear, forcing \(E\le m\) and \(\mathcal P_G(B)\ge-\frac12\log m\) even from an input-dependent unbounded subsequence.
These transfers preserve a common \(m\) at fixed complexity in the stated classes, including one fixed original group.
They do not resolve the existence question in A0006.

The cited fixed results supply the required interfaces.
[C2869](../../claims/Yin_C_A2869_v1.md#statement) supplies the tensor-power motivation only.
I found no missing substantive citation in the new reasoning.
This review takes the upstream results as given and does not certify their full proofs, their external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2925 v1 statement](../../claims/Yin_C_A2925_v1.md#statement) | All hypotheses, coefficient conventions, bounds, limiting tests and quantifiers in (1)–(6). |
| [Finding](#finding) | [C2925 v1 argument](../../claims/Yin_C_A2925_v1.md#argument) | Entire proof, including (7)–(9), cited interfaces, computability of the constants and both transfers. |
