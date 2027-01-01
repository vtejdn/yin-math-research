---
author: Yin
---

# Uniform approximation of the exterior Brown radius in C2926 v1

## Finding

At 2027-01-01T15:30 UTC an isolated agent for Yin independently checked the full statement and argument of [C2926 v1](../../claims/Yin_C_A2926_v1.md#statement).
The agent had no role in developing the proof and received the fixed mathematics, the A0006 v2 contract and the applicable rules without previous findings or development dialogue.
I find the proof valid for both site conventions and both choices of blocks in the column estimate.
The result gives an equivalent test at a common integer and leaves the existence of that integer over all torsion-free inputs open.

### Radius and moments

The diagonal projection in C2922 (3) has norm one, and expanding the remaining entries bounds their total absolute coefficient sum computably in \(k,b\), also when the rows are permuted or assigned separate sites.
Thus \(m\le R\le m+C_0\).
In estimates independent of the prescribed vector one can always use the bound obtained directly by expansion.
When \(R=m\), C2922 gives \(\Phi(0+)=\log E\le\log m\), with zero contribution from the kernel.
When \(R>m\), the crossing gives \(\Phi(R-m)=\log R\) even if \(E=\infty\).

For \(w>w_0=R-m\), the quotient inside the difference of the two logarithms is
\[
  1+\frac{(w-w_0)x}{(w_0+x^2)(w+x^2+x)}\qquad (x>0).
\]
The bound by \(z/(1+z)\) for \(\log(1+z)\) gives the first comparison in C2926.
The second follows from \(x(w_0+x^2+x)\le(1+x)(w+x^2)\), and at zero both sides vanish.
For \(w=w_0+k^2(1+b^2)p+1/n\) the resulting decrease dominates \(k^2p\,\mathrm t h_w(H)^2\).
This is the entire quadratic error in C2925 since \(kp/(2\sqrt w)\le1\).
Thus \(\Lambda_{kp}(w)\le R\), which suffices for C2923 (8) on the circle of radius \(m+w\), including the independent factors by probability trace comparison.

The inner sampling radius \(m+w/2\) gives \(w/(2(m+w))\ge1/(2n(m+1))\).
With \((n+2)^3\) samples the exponential decay in C2923 (13) therefore absorbs the factor \((A(1+2n)^h)^{n+1}\) beyond a computable index.
The remaining factors in (15) are polynomial uniformly for \(j\le n\) and \(0<p\le1\), apart from \(((m+w)/R)^{jp}\), whose logarithm is at most \((k^2(1+b^2)np^2+p)/R\).
The norm bound handles the finite initial range, proving (7).
For \(s<n\), C2925 (7) now costs at most \(n\beta+O(s/p+np)\) in the logarithm with \(p=\sqrt{s/n}\).
For \(s=n\) the zero approximation costs \(O(n)\).

### Mass at finite powers

The circular average of each triangular logarithm is \(k\log t\) because \(mI-C_{i-1}\) has spectrum in \([0,m]\).
Subtracting \(l\log t\) from the circular mean of the potential therefore leaves exactly the mean of \(F_+\), equal to \(G(t)\) in summed trace.
The circle identity allows mass on the circle, since the angular logarithmic singularity is integrable.
For \(0<\delta\le1\) and \(\beta>\delta\), both \(z_0-r\) and \(R-z_0\) are at least \(m\delta/2\).
The disk of radius \(a=m\delta/4\) lies strictly in the harmonicity domain of \(F\), and monotonicity on the positive ray gives \(F(z_0)\ge\delta/2\).
Its integral of \(F_+\) is at least \(\pi a^2\delta/2\), while that on the surrounding annulus is at most \(4\pi z_0aG(r)\).
This gives precisely \(c_0\delta^2\) as a lower bound for \(G(r)\).

Applying C1505 (6) to \(T/r\) with trace \(\mathrm t/l\) and multiplying by \(l\) gives \(jG(r)\) as a lower bound for the positive logarithm integral.
Above the truncation \(2j\delta\), the logarithm relative to \(R^j\) exceeds \(j\delta\).
Integrating the tail from (7) at \(p=\delta/(2C_1)\) costs at most
\[
  (2C_1/\delta)(j+2)^{C_1}\exp(-j\delta^2/(4C_1)).
\]
For \(n/2\le j\le n\) and \(\delta\ge A\sqrt{\log(n+2)/n}\) this is bounded by \(2C_1(n+2)^{C_1+1/2-A^2/(8C_1)}\).
A computable increase of \(A\) makes it at most \(c_0j\delta^2/2\).
Dividing the remaining integral by \(2j\delta\) proves (9) with the strict spectral cut and \(c_1=c_0/4\).
For the enlarged \(\delta\) in the column argument, removing \(1/d\) trace units leaves at least \(c_1\delta/2\) from the final block in either convention.
Its logarithm costs \(O(\log(n+2))\).
When \(\delta>1\) or \(\beta\le\delta\), the uniform bound on \(\beta\) gives \(n\beta=O(n\delta)\), so nonnegativity suffices.

### Scalar recursion and vector

For \(M_j\ge0\), Cauchy–Schwarz on the \(l\) coordinate images under \(M_j^{1/2}\) gives the diagonal domination in (10).
Each diagonal compression has upper tail at most that of \(M_j\) in summed trace and is bounded above by \(W_j\).
Intersecting their lower spectral spaces proves the other comparison, with the displayed factor \(l\).
In particular (9) supplies at least \(c_1\delta/l\) scalar trace above \(r^{2j}/l\).
Different conjugates \(v^{n-j}Jv^{-(n-j)}\) are free by reduced words, and separate trace square norm approximation extends vanishing of alternating centered moments to their spectral projections.
At \(\delta=A\sqrt{\log(n+2)/n}\le1\) and \(\beta>\delta\), taking \(q=\lceil4l/(c_1\delta)\rceil\le n/2\) gives total trace at least four for the last \(q\) projections.
C1342 (6) allows unequal traces and bounds their sum below by the identity.
Their weights are at least \(m^{2n}e^{2(n-q)(\beta-\delta)}/l\).
Here \(q=O(1/\delta)\), so \(q\le n/2\) eventually with computable cutoff and the logarithmic loss is \(O(n\delta+q\beta+1)\).
The term \(W_0=l\) supplies the lower bound \(lm^{2n}\) in every exceptional case.

For the upper bound the sum of the exceptional scalar traces is at most \(l(n+2)^{2C_1-C_2}\) for \(n\ge2\) by (7).
The intersection of the remaining spaces thus has trace at least half for suitable \(C_2\).
A compression bound there suffices by intersection with the strict upper spectral space of \(S_n\), without invariance.
With the strict margin on \(E\), C2925 (9) applies at \(w=\log(n+2)/n\) and \(p=c/\log(e/w)\).
Then \(npw\le\log(n+2)\) and \(p\log(n+2)\) is bounded below by a positive constant, so a multiple of \(\log^2(n+2)\) suffices for \(L\).
The norm bound covers \(n=1\).

With half the mass through \(t\le U_n\), the inverse trace is at least \(1/(2t)\).
The polynomial weight satisfies \(f(x)/f(t)\le e^{-(x-t)/m^{2n}}\) for \(t\le x\le U_n\) by the ceiling in \(h_n\).
The denominator is at least \(f(t)/2\), so the excess of the quotient over \(t\) is at most \(2m^{2n}/e\).
All three quantities dominate the spectral minimum.
This proves (3) and (4), including the nonnegative lower bound in (4).
The \(l\) diagonal compressions give \(\|W_j\|\le l\|T\|^{2j}\), whence summing the weighted terms gives \(S_n\le U_n\).
Since \(2U_n-S_n\ge U_n\), its integer power applied to the identity vector is nonzero.
The numerator and denominator are positive integers obtainable by collecting finite products given word equality.
Each conjugated term has length at most \(2j+2(n-j)\), and \(h_n\le 1+l(n+1)(1+C_0/m)^{2n}\) gives the claimed eventual length bound without controlling the number of terms.

### Quantifiers and sources

Dividing (3) by \(n\) gives convergence to \(2\beta\) after subtracting \(2\log m\), uniformly at fixed \(k,b,m\).
Thus pointwise vanishing of the liminf at that same \(m\) gives uniform convergence to zero, including \(E=m\).
The reverse bound is \(\mathcal P_G(B)\ge-\tfrac12\log m\), and a lower bound \(-F\) permits any allowed integer \(m\ge(1+b^2)^k e^{2F}\).
These implications preserve the original group or family of inputs, with the zero matrix handled separately.
The preliminary enlargement for a trivial group, direct powers, the wreath product and the extra free product all preserve torsion-freeness by coordinate projection, the shift quotient and cyclic reduction.

I found no missing source for the new steps.
The cited C2922, C2923, C2925, C1505 and C1342 passages supply the inputs used above.
In particular the column identity uses the first-coordinate approximation of [C2870 v2 (1)](../../claims/Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law) after clearing \(m^n\), with \(N\ge5\) and the nontrivial wreath base of C2925.
The positive logarithm comparison in [C927 (3)](../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) and the [circle calculation in C2426](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates) apply also to the bounded operators and circle averages here.
[C1693](../../claims/Yin_C_A1693_v1.md#statement) and [C1950](../../claims/Yin_C_A1950_v1.md#conditional-resolvents) describe an alternative considered in the introduction and supply no premise.
This review checks applicability of the upstream mathematics as given, without independently auditing its complete proofs or the original literature.
It supplies no completion finding for A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2926 v1 statement](../../claims/Yin_C_A2926_v1.md#statement) | All estimates, constructions and threshold quantifiers. |
| [Finding](#finding) | [C2926 v1 argument](../../claims/Yin_C_A2926_v1.md#argument) | Whole proof for both site conventions and both choices of blocks. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted zeros, trace normalization and individual and family scope. |
| [Finding](#finding) | [C2922 v1 statement](../../claims/Yin_C_A2922_v1.md#statement) | Construction, threshold and crossing in (1)–(4). |
| [Finding](#finding) | [C2922 v1 exterior potential](../../claims/Yin_C_A2922_v1.md#the-outer-radius) | Formula (8) and the positive ray. |
| [Finding](#finding) | [C2923 v1 statement](../../claims/Yin_C_A2923_v1.md#two-choices-of-sites) | Both assignments of the coefficients. |
| [Finding](#finding) | [C2923 v1 argument](../../claims/Yin_C_A2923_v1.md#argument) | Circle bounds, degree sampling and compression estimates. |
| [Finding](#finding) | [C2925 v1 statement](../../claims/Yin_C_A2925_v1.md#statement) | Matrix and group conventions, column identity and allowed multiplicities. |
| [Finding](#finding) | [C2925 v1 argument](../../claims/Yin_C_A2925_v1.md#argument) | Column inequality, pivot logarithms, moving circle and strict margin. |
| [Finding](#finding) | [C1505 v1 logarithmic inequality](../../claims/Yin_C_A1505_v1.md#a-decreasing-determinant-increment) | Equation (6) for the normalized matrix trace at each finite power. |
| [Finding](#finding) | [C1342 v1 projection bound](../../claims/Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) | Equation (6) for a finite free family of total trace at least four. |
