---
author: Yin
---

# Independent review of the exponential replication rates in C2932 v1

## Finding

At 2027-01-01T16:41 UTC an isolated agent for Yin, uninvolved in developing the proof, checked the full statement and argument of [C2932 v1](../../claims/Yin_C_A2932_v1.md#statement) in the working copy of 1 January 2027.
The initial inputs were the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the review instructions and the applicable rules.
The reviewer inspected the cited mathematical passages without development discussion, assessments or prior reviews.

**Mathematical finding.**
The argument establishes (1)–(4) and both examples for the independent copies, with the original summed trace and every fixed \(c>0\).
The following checks cover the proof, including the possible endpoint \(s(p)=r_0\).

### Support and degrees

In [C2923's independent construction](../../claims/Yin_C_A2923_v1.md#two-choices-of-sites) the column \(b_i\) and its adjoint in every later row use the same copy.
Since \(\sum_i b_i b_i^*=H\) before embedding, the support of \(H\) fixes all these columns in the original group.
Hence the complementary blocks decouple on both sides, even in the last row with the shift.
Their total trace is \(k\,\mathrm t\mathbf1_{\{0\}}(H)\).
On each active block \(0\le m-C_{i-1}\le r_0 I\) follows from \(H^2\le C_{i-1}\le H^2+H\le mI\), and \(\delta\le b^4\) gives \(r_0\ge b^2\).
The support inverse therefore gives a norm convergent series for every \(r>r_0\).
Products contributing to each \(a_j\) use separate tensor factors and are positive.
The factor norms decrease weakly by spectral comparison, so division by \(r\) gives strict decrease to zero and the stated crossing convention.

Multiplying [C2923 (9)](../../claims/Yin_C_A2923_v1.md#separating-powers-by-shift-degree) in the scalar corner by the resolvent parameter cancels precisely one inverse power.
After removing \(u^q\), the \(q\) factors lie at sites \(1-q,\ldots,0\).
Coefficient comparison at infinity gives (5) without requiring an expansion of the full resolvent below \(m\).
Keeping the terms with the prescribed partial sum gives (6) in positive order, with the first block translated to disjoint sites.
No commutation of different coefficients at the same site is required.

### Moment growth

The positive sum bounds each normalized summand from above for \(r>s(p)\).
For the reverse endpoint bound, the nonzero projection \(Q\) in (8) sees some \(b_i\) because \(QH\ne0\).
All earlier increments annihilate \(Q\) on both sides at the first such \(i\).
The term of degree \(j-1\) from this factor contributes the power \(j-2\) in (8), and \(b_i^*Qb_i\) has strictly positive \(p\)-moment.
This proves \(s\ge r_0\) even if \(\delta=0\).
For \(r>s\), [C2923 (6)](../../claims/Yin_C_A2923_v1.md#moment-comparisons) leaves a convergent sum of \((a+1)^{2p}(s/r)^{ap}\) over \(a=n-q\ge0\), independent of \(q\).
Taking roots gives \(L_p(r)\le s\), excluding \(s<s(p)\).

Twists preserve the support projections and separate exactly the degrees \(0,\ldots,n\).
Equal weights in the same moment comparison cost \(n+1\) in (9), also for \(p<1\).
Concatenation of a fixed block and the bounded remainder of degree equal to its length give the lower rate at every large \(n\).
The two expansions with \(D\) follow by singling out the rightmost and then the leftmost occurrence of \(ee^*V\).
There are at most \(k\) strict block transitions in each power of \(D\).
The remaining scalar compression \(e^*V^he\) contributes at most \(h\) degrees for \(h>0\) and the identity at zero.
Thus each term costs at most a polynomial times \(r_0^{a+b}s^{n-1-a-b}\) apart from the all-\(D\) term, and the number of terms is polynomial.
This proves the upper rate.
The inactive contribution is constant after normalization, and summing the powers from zero takes the positive part of the exponent.
This agrees with [C2923 (4)](../../claims/Yin_C_A2923_v1.md#the-price-of-fixing-the-exponent) above and at the threshold.

At an interior crossing the positive invertible factors allow norm differentiation and \(h'(x)\le-1\).
The two choices of \(y\) give exponent at most \(-d|n-\alpha q|/2\) outside the indicated window.
There the inverse square weights cost only polynomial factors against an exponentially summable tail.
Inside, \(O(q)\) terms of polynomial weight must account for the unit moment bound, proving the additional localization assertion.

### Spectral mass and the two optimizations

For (11), integrating the tail bound at the split \(e^{ng/p}\le e^{nM}\) gives the factor \(1+n(pM-g)\).
At length \(hn\) this loss vanishes after taking \(h\)-th roots, since (6) gives the opposite bound by the \(h\)-fold product moment.
Adjoining the origin takes exactly the maximum with zero.
In a finite mixture, rounding each block count loses bounded length and bounded logarithmic mass and threshold for the fixed mixture.
The first test fills the remainder with degree-one identities before normalization.
The second can leave the entire zero-cost share at the origin unused and use the identity at length zero if needed.
Tensor projections give the product lower mass, and positive spectral comparison transfers it to the larger coefficient.

Splitting at a strictly smaller threshold preserves the low part's norm bound under block extraction, averaging and compression.
Each twist preserves trace rank and the sum has rank at most \((j+1)t\).
Its kernel has trivial intersection with the coefficient's high spectral subspace, giving the required mass bound even at atoms.
When \(I<c\), this mass dominates \(1/d_n\) exponentially despite rounding, the rank loss and the \(o(n)\) in \(\log d_n\).
The quantile and the square root of the remaining integral thus give \(x\) and \(x-I/2\) as lower rates.
Approximation by finite mixtures works at strict cost, and mixing with a cost-zero pair first handles equality.

For \(a=0,1/2\) the finite concave nondecreasing value function has a finite nonnegative supporting slope at every interior \(c\).
Substitution of \(p=1/(a+t)\) gives the penalty \(c/p-ac\).
At \(a=t=0\) testing each fixed pair justifies the limiting supremum, and for \(a=1/2\) the slope gives an attained minimum.
The moment upper bounds match these formulas by bounding \(s_n^{2-p}\) on the remaining interval for \(p\le2\).
The active corner alone uses only spectral quantities.
A nonzero inactive trace at one bounds both full single-power rates below by zero, and retaining that entire trace in the error integral gives the matching upper bound.

### Radius and examples

In [C2926 (7)](../../claims/Yin_C_A2926_v1.md#upper-moments-measured-at-the-actual-radius) replacing \(R^j\) by \(m^j\) costs at most \(e^{np\beta}\) in the moment sum.
Taking \(p=\sqrt c\) gives the claimed upper difference with \(C_1+1\).
The lower bound in [C2926 (6)](../../claims/Yin_C_A2926_v1.md#the-threshold-and-the-column-infimum) loses \(O(\sqrt{\log(n+2)/n}+1/d_n)\) after division by \(n\).
It applies to both full errors, and \(v_0\ge v_{1/2}\) transfers the bound to the quantiles.

For the Laurent polynomial the coefficient sum is at most \(1+4N+2^9\).
Its imaginary part vanishes only at \(z=1,-1\), where \(B\) equals \(1,1-4N\), respectively.
The elementary circle mean for each root off the circle gives \(\tau\log|B|\ge0\), so the small-order limit of \(L_p(m)\) is at most \(1+b^2<m\).
The gap gives \(r_0<m\), hence \(F(p)<0\) at some \(p<2\), which makes the single-power error rate negative for sufficiently small \(c\).
The angle derivative is \(O(N)\), so the interval of length \(N^{-11/2}\) gives \(L_2(m)\gtrsim N^{9-11/4}\), exceeding \(m=O(N^4)\).
Thus \(F(2)>0\) and the attained direct-sum minimum is strictly positive.

For the lamp at \(a=0\), [C1849 (1)](../../claims/Yin_C_A1849_v1.md#statement) gives injectivity, zero logarithm and mass asymptotic to \(\pi^2/(24t^2)\) on \([0,e^{-t}]\).
Every negative moment in C2923 (5) diverges, so the scalar crossing exceeds \(m\) at every positive order.
The two minima coincide and are positive, while \(E\le1+b^2\le m\) gives \(\beta=0\) by [C2922 (4)](../../claims/Yin_C_A2922_v1.md#statement) and C2923's independent-copy extension.

### Sources and limits

The cited fixed inputs cover their uses.
In particular [C2925 (1)–(2)](../../claims/Yin_C_A2925_v1.md#a-coefficient-problem-at-one-fixed-integer) and [its argument](../../claims/Yin_C_A2925_v1.md#passing-to-a-single-column) apply to the full matrices since \(m^n Z_n\) is integral, the enlarged wreath product has infinite nonidentity conjugacy classes and an infinite-order shift, and the size is eventually at least five as required by [C2870 v2](../../claims/Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law).
The [product law in C2869](../../claims/Yin_C_A2869_v1.md#computation-of-the-rate) is contextual.
The scalar circle computation also agrees with [C2426](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates).
No missing substantive source was identified in the new argument.
This review checks applicability of the upstream mathematics as given, without independent recertification of its full proofs or original literature.
It establishes no general lower bound or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2932 v1 statement](../../claims/Yin_C_A2932_v1.md#statement) | All hypotheses, moment exponents, quantile and error rates, kernel cases, radius bounds and examples. |
| [Finding](#finding) | [C2932 v1 argument](../../claims/Yin_C_A2932_v1.md#argument) | Entire proof including the degree and length estimates, convex mixtures, spectral transfer, optimization, examples and applicability of the cited inputs. |
