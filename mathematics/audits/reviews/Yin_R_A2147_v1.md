---
author: Yin
---
# Independent review of commutation from three conditional moments

## Finding

At 2026-12-28T10:33 UTC I independently checked the full [C2182 v1 proposal](../../claims/Yin_C_A2182_v1.md#decision-initial) for Yin.
I worked in an isolated agent context and took no part in developing the argument.
I read the fixed statement and proof, then the two declared Claim inputs, without development dialogue, author defenses or prior review reports.
The argument establishes the single-step conclusions and both exclusions for repeated Gram steps.

The average of the two lower bounds gives \(B\ge aI\), so completing the square with \(B^{-1}\) is legitimate even if \(Y\) has kernel.
At \(z=Tv\) both tested factors give \(Cv\).
For arbitrary \(z\) the sum of their squared norms is at least \(2\|Cv\|^2/L^2\) by the displayed decomposition of \(2Cv\).
The averaging factor thus gives precisely (3), without using normality.

The three even terms besides \(B^3\) in the averaged cube are \(BO^2,OBO,O^2B\).
The first two moment identities already give \([B,O^2]=0\).
On \(w(C)\ge\delta>0\), both \(V\) and \(B\) preserve the corner, and \(VBV=u(C)/w(C)\ge aI\) there.
Inverting yields \(w^2/u\) for \(OB^{-1}O\), with the bound \(w/a\) giving continuity across the zero set where \(O\) vanishes.

Conjugating (3) by \(B^{-1/2}\) gives (5) with \(c_1=a/(dL^4)\) and \(c_2=d/a\).
Thus \(v(0)=b(0)\ge a\), forcing \(w(0),u(0)>0\).
The bounds along any positive spectral sequence tending to zero force the analytic germ of \(h\) to start with a positive quadratic term.
Its derivative is positive just to the right of zero, and \(h(x)\ge c_1r^2\) for \(x\in S\) outside any such interval \([0,r)\).
Since \(P\) commutes with \(I-P^2\) and \(B\) commutes with \(h(C)\), the local inverse gives commutation of \(O\) with all spectral projections of \(C\) sufficiently near zero.
This yields \(u=wb\) there by continuity on the spectrum.
The cleared analytic identity extends on the common connected interval even across possible denominator zeros off \(S\).
Cancellation on \(w(C)\ge\delta\) now gives \(VBV=B\) on the support in the limit, and the kernel reduces \(B\).
Hence \(B\) commutes with \(O\), giving both commutators in (2).

For infinite strings the Gram bounds apply in the combined support subgroup by right cosets, and positivity, injectivity and divergent logarithm force positive spectrum accumulating at zero.
The sign kernel contains the support of \(I-T_j^2\), as every product of two occupied labels is even.
The joint spectrum of \(B,O^2\) is the image of that of \(X_j\) under \((b,w)\).
Each such point lifts to the joint spectrum of the commuting \(B,O\), so the two values come from \(Y\) and its isospectral sign transform, including a repeated value at \(w=0\).
Their power averages are polynomials in \(b,w\), giving precisely the equal weights and rationality required by C2181 (1).
That exclusion uses no nesting of the kernels.

In arbitrarily long runs each fixed limiting step eventually lies in the interior, so the unconstrained terminal matrix causes no endpoint assumption.
The signs stabilize on the combined labels and respect every limiting relation.
With fixed degrees, coefficient arrays, signs and bounded word equalities determine the two cleared identities for each moment.
One coprime witness per realized pattern suffices because \(UP_0+VQ=1\) gives the two-sided inverse \(U(C)M+V(C)\) of \(Q(C)\) using \([M,C]=0\).
This preserves regularity without taking a limit of scalar coefficients and contradicts the tail exclusion.

The cited project inputs cover the nonlocal steps at the indicated interfaces.
I found no missing substantive source in C2182.
This review does not independently certify the underlying Claims, their external sources or the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2182 statement](../../claims/Yin_C_A2182_v1.md#statement) | All single-step hypotheses and conclusions, the combined support sign, tail exclusion and uniform run bound. |
| [Finding](#finding) | [C2182 argument](../../claims/Yin_C_A2182_v1.md#argument) | Whole argument from the signed forms through spectral recovery, continuation, conditional laws and marked extraction. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Gram data and bounds, infinite-string spectral conclusions and extraction used in C2182. |
| [Finding](#finding) | [C2181](../../claims/Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Spectrum at zero, two-point law, tail exclusion and bounded-degree witness argument as applied in C2182. |
