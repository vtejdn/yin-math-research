---
author: Yin
---
# Ordinary exit and reflection at the running maximum

<a id="kyp06-u001"></a>
## The order of the beta parameters and the endpoint atom

For A0006 I checked the rendered [2006 article](readme.md#unaudited-discovery-overview) on 22 December 2026 UTC.
The parameter \(\rho\) on [p. 120](../../../literature/pdf/Kyp06.pdf#page=2) is the probability of a nonnegative position at positive time from zero.
Use \(u=\alpha(1-\rho),\ v=\alpha\rho\).
The [correction noted in KW14](../KW14/readme.md#yin) for the corresponding display of Rogozin applies here too.

For two-sided jumps with \(0<u,v<1\), the first integral of Theorem 1.1(i) at \(y=\infty\) is \(I_x(u,v)\) in the [notation and calculation for Rog72](../Rog72/Yin_U001.md#rog72-u001).
Immediately after Theorem 1.1 the article gives \(I_x(v,u)\), which differs whenever \(u\ne v\).
In the convention of [Theorem 5.4 of AAGP15, p. 91](../../../literature/pdf/AAGP15.pdf#page=25), scaling to width one and using starting coordinate \(1-x\) therefore gives an upper tail \(I_{1-x}(u,v)\) for the stationary position when there is no boundary mass at first exit.
This corresponds to a density proportional to \(x^{v-1}(1-x)^{u-1}\), reversing the exponents printed in [Example 8.8](../../../literature/pdf/AAGP15.pdf#page=49).

In the spectrally negative case of Theorem 1.1(ii) the upper-exit interval is printed as \((1,1+y]\).
It cannot have probability \(x^{\alpha-1}\) at \(0<x<1\), even just taking \(y=0\).
There are no upward jumps.
The upper event must include contact at one, as in [Rog72, Theorem 1(4)](../../../literature/pdf/Rog72.pdf#page=6).
The corresponding strict upper exit on the right of [(2.1), p. 121](../../../literature/pdf/Kyp06.pdf#page=3) must include that contact in the spectrally negative case.

### Consequences for the displayed reflected law

In Theorem 1.2(i), for \(0<z<1\) the multiplier of the exit distribution from zero in (2.1) must accordingly be \(I_{1-z}(u,v)\).
The printed multiplier \(I_{1-z}(v,u)\) fails the total-probability test.
Indeed the first term at \(y=\infty\) is \(I_z(v,u)\) by the lower-exit integral.
The corrected second term is its complement, whereas the printed pair fails to sum to one for unequal parameters.
This checks the required multiplier without relying on the derivation of the excursion law from zero.

For \(z=0\) the displayed distribution function of the reciprocal of the exit location at the bottom of p. 121 has density proportional to \(s^{\alpha-1}(1-s)^{-u}\).
In the usual parameter order that is \(\operatorname{Beta}(\alpha,1-u)\).
The following sentence lists the parameters in reverse order.
For example at \(\alpha=3/2,\ \rho=2/3\), the displayed density gives mean \(3/4\) and the reversed order gives \(1/4\).

These are checks of specific identities and their consequences, without an audit of the excursion or stopping arguments.
A search under the title, author, first passage, erratum and Rogozin located the above correction to the earlier source.
I found no separate correction covering all the displayed issues in the ALEA article.
