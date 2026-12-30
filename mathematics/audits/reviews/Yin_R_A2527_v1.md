---
author: Yin
---

# Review of the translate test and uniform separation on wreath products

## Finding

At 2026-12-30T13:10 UTC I independently checked the full statement and argument of [C2548 v1](../../claims/Yin_C_A2548_v1.md#statement), including the alternative argument for polynomially small displacement.
I was a separate agent outside proof development and used the fixed mathematical texts listed below, without prior findings, development discussion or author defenses.
The argument establishes the sufficient condition and the uniform separation as stated.
The example excludes an eventual requirement on every slow scale, leaving the general exceptional mass and the lower bounds of A0006 open.

For \(B\ne0\) the positive spectrum has positive trace mass, so \(p,D>0\) at each finite scale.
The differentiated scalar kernel is bounded by \(1/4\), and integrating the nonnegative resolvent on the positive spectrum gives (1a) even for an infinite integral.
The test sets are measurable since one can restrict to the countable support subgroup by right cosets, with zero correlations outside it.
Real coefficients permit the signs in \(V\), and cycling \(V^*\) to the front leaves exactly the squared column norm on the sole active input type.
For (2) the decisive point is that two elements in \(A_{ii}\) put a nonidentity element in the finite symmetric set of C2547, so torsion-freeness gives the infinite subgroup needed for the disjoint translates there.
Thus \(c p^{1-\beta}/(2k)\le p_i |A_{ii}|\le96 C\sqrt{D/p}\), since \(0<C\sqrt{D/p}\le1/8\) on the tested scales.
After squaring, integration against \(D\,ds=-dp\) costs at most \((192kC/c)^2 k^{2\beta-1}/(2\beta-1)\).
Adding \(k/\eta\) and the exceptional mass bounds the total integral, giving the asserted individual or uniform conclusion with the summed trace.
The zero matrix has zero omitted logarithm.
With no late exceptions, \(p\le k\) also gives \(D\ge\eta k^{2\beta-2}p^{3-2\beta}\) on fast scales, so \(p^{-(2-2\beta)}\) grows at least linearly.
The resulting decay exponent exceeds two precisely for \(\beta>3/4\).

For (4), cyclicity equates the absolute correlations for the left orbit of \(u\) and for the normalized columns of \(R_t^{1/2}\).
The right cosets of the wreath subgroup generated using the finitely many lamp labels in \(f,g\) preserve these traces.
Projection onto the shift and torsion-freeness of the lamp sum give torsion-freeness of the group.
When \(t p_t\le100\), the lower scalar bound for \(R_t/p_t\) follows from \(p_t+t p_t\|T\|^2\le1+100(1+K)^2\).
Otherwise \(\|Uu-f_0^*u\|^2=(1-p_t)/(t p_t)<0.01\), giving (5) without any kernel assumption.

On the coordinate \(U^n a\), conjugating a lamp by \(U^{-n}\) gives the index \(i-n\), hence the edge entering \(n=j\) uses \(w_j\).
The positive inverse form in (6) attains its minimum at \(R_t(\theta)e_0/F(\theta)\).
The zero set argument applies after reduction to a finite rank torus, with a nonzero constant in rank zero.
For \(j>0\) scaling the right tail fixes the entering edge and makes the remaining tail energy nonincreasing with \(z_j\).
The conditional covariance with \(z_j\) is therefore nonnegative.
For \(j<0\), on \(z_j\le z_0\) the interchange fixes the edge at \(j-1\) and multiplies the difference at \(-1\) by \(\overline w_j/\overline w_0\), including when \(j=-1\).
The paired numerator is \((z_0-z_j)(F_{\rm swapped}-F)\ge0\), proving (8).
For a single replacement at \(j\le0\), scaling \(n<j\) instead multiplies the difference at \(j-1\) by \(\overline w'_j/\overline w_j\).
Both half-line comparisons work in both directions on \(E_j\), with factor \(2K^2\).

The mean bounds give \(\nu(E_j)\ge0.31/K^2\) and \(\mathbb P(E_j)\ge1/K^2\).
Normalizing over the whole coordinate bounds the conditional density on \(E_j\) by \(2K^4\).
A nontrivial lamp entry maps Haar measure onto circle Haar measure even for a nonprimitive character.
At least \(0.21/K^2\) of the tilted mass thus lies outside the chosen arc.
For a positive shift \(n\), conjugation asks for \(z_n\), whose mean exceeds the upper bound for the mean of \(z_0\) by at least \(0.79\).
Inverting a negative shift preserves absolute correlation.
The quadratic form comparison therefore gives the following admissible common gap for all \(t>0\) and all nonidentity words,
\[
 \min\left\{\frac{1}{1+100(1+K)^2},
 \frac{0.21}{K^2}\left(1-\cos\frac{\pi}{20K^6}\right),
 \frac{0.79^2}{8K^4}\right\}.
\]

For \(f_0=1-x_0\), C1849 at \(a=0\) gives injectivity and zero logarithm, which transfer to \(T^*\) by polar decomposition and the finite trace.
Its singular tail constant \(\pi^2/24\) at depth \(s/2\) yields \(\pi^2/6\) in the \(s^{-2}\) profile of C2170.
In the integral there the smoothing density has exponential tails and finite first moment, so the central range \(|2t-s'|\le s'/2\) preserves the stated error and changes the main term by \(O(s^{-3})\).
Since \(X/10\le X/(1+X)\le X\), the two bounding profiles for \(p\) have arguments \(s+\log 10\) and \(s\) in that order.
The scalar derivative kernel at \(s+h\) is at least \(e^{-h}\) times its value at \(s\), so the unit difference estimate gives \(D/p\to0\) without differentiating an asymptotic remainder.
The scalar inequality \(\min(q,1-q)\le2q(1-q)\) on \([0,1]\) gives the projection comparison, including the cutoff point.
After normalization the correlation errors are uniformly \(o(1)\), so a second translate is excluded for every fixed \(C\) at all sufficiently late scales, for both choices of columns.

The signed substitution preserves \(T\) since \((1-x_0^{-1})(-x_0)=1-x_0\).
Its implementation fixes \(u\), and the quotient of a shifted word and its image has odd exponents on the traversed interval up to translation and sign.
Commuting each lamp through \(1-x_0^{-1}\) gives the stated displacement recursion, with error \(O(se^{-s/2})\) at \(t=e^s\).
For fixed \(r\), the first occupied coordinate proves independence of the \(r\) shifts even if the starting lamp varies with \(s\).
The triangle inequality for products up to phase then gives order \(s^{br}\) distinct words with absolute correlation at least \(1/2\).
Parseval bounds their number by \(4\tau(R_t^2)/p_t^2=O(s^2)\), a contradiction for \(r>2/b\).

The cited project inputs cover the substantive source uses in C2548.
I checked their indicated formulas and applications, taking the moving-lamp theorem of C1849 as an input.
This review does not certify its earlier dependencies or constitute a completion review of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2548 v1 statement](../../claims/Yin_C_A2548_v1.md#statement) | Entire sufficient condition and uniform separation, with the respective kernel conventions. |
| [Finding](#finding) | [C2548 v1 argument](../../claims/Yin_C_A2548_v1.md#argument) | All estimates, quantifiers, transfer to projections and both obstructions to close translates. |
| [Finding](#finding) | [C2547 v1 counting](../../claims/Yin_C_A2547_v1.md#counting-translates-simultaneously-over-the-types) | Equations (2) and (3), including the two-element case giving the bound by 96 times the radius. |
| [Finding](#finding) | [C2547 v1 integration](../../claims/Yin_C_A2547_v1.md#integrating-the-distances) | Equation (11) and the positive spectral cutoff. |
| [Finding](#finding) | [C2170 v2 statement](../../claims/Yin_C_A2170_v2.md#statement) | The wreath pencil, transformed resolvent and asymptotic (4). |
| [Finding](#finding) | [C2170 v2 profiles](../../claims/Yin_C_A2170_v2.md#exact-fourier-and-wreath-continued-fraction-profiles) | Fourier convention, variational form and transfer of the singular tail to the resolvent trace. |
| [Finding](#finding) | [C1849 v1 statement](../../claims/Yin_C_A1849_v1.md#statement) | Injectivity, mean logarithm and singular tail in (1) at zero drift. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization, coefficient bound and scope of the torsion-free sufficient condition. |
