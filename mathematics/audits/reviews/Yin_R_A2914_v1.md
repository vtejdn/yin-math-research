---
author: Yin
---

# Decreasing orders and logarithmic spectral windows

## Finding

On 2027-01-01T15:10 UTC a separate agent for Yin, uninvolved in proof development, independently checked the full statement and argument of C2924 v1.
The initial review used the fixed mathematics, the A0006 v2 contract and the cited mathematical inputs below, without development discussions, assessments or earlier findings.
I confirm the conclusions, with one local error in the order of the adjoints in the repeated scalar calculation.

### The repeated scalar factor

In the paragraph after (6), the formula for the common factor and the identity \(F(w)=gI_k\) require \(H_0=B_0B_0^*\) in the definition of \(g\).
Indeed each row uses a distinct coordinate untouched by earlier increments, even after a permutation.
Writing \(K_0=B_0B_0^*\), the actual factor is
\[
  1+B_0(w+(B_0^*B_0)^2)^{-1}B_0^*
       =1+K_0(w+K_0^2)^{-1}.
\]
The equality follows by moving \(B_0\) through the resolvent using \(B_0(B_0^*B_0)=K_0B_0\).
The right Gram operator printed there can give a different operator.
For example, take \(B_0=(1+s)U\) with an order-two lamp \(s\) at zero and the shift \(U\) in \((\mathbb Z/2)\wr\mathbb Z\).
The two Gram operators are \(2(1+s)\) and \(2(1+U^*sU)\), and applying \(x/(w+x^2)\) divides each by \(w+16\).
They remain distinct.

This local correction leaves the proof and its estimates intact.
With the actual factor \(g\), the common site gives \(a=g^k\) and \(F=gI_k\), so (5) controls \(\|g\|_{kp}^k\) and yields (6) at \(kp\).
Polar decomposition gives identical positive spectral laws for the two Gram operators, and their zero masses agree by equality of the total traces.
Thus the spectral calculation still uses \(H=B^*B\) for the full input, with no normality or injectivity hypothesis.

### From polynomial growth to the two bounds

The positive log integral of \(H\) is at most \(2k\log b\), and its negative part away from zero has integral \(\int Y\,d\mu_B\).
Their difference is \(2\mathcal P_G(B)\).
For a real coefficient bound one may use \(\lfloor b\rfloor\) in C2922 and C2923 by integrality.
The ratio conditions give \(c/t_n\le p_n=O(t_n^{-\eta})\) and decreasing orders.
Consequently \(\log n/(np_n)\to0\), so (2) forces the radius bound by C2923 (3) for each input.
The common \(m\) then gives the uniform first moment by the exterior test of C2922 (4) and C2923.
The zero spectral subspace contributes zero to the limiting logarithmic increment.

At order \(p=p_n\), normalized trace comparison for every earlier power with defined order loses at most the fixed matrix dimension when returning to summed trace.
The remaining finitely many powers have uniform norm bounds.
For each \(j\le n\), the \(j+1\) twists isolate the degree with moment loss at most \(j+1\) by C2923 (6).
Summation costs at most an additional factor \((n+1)^p\) on the sum.
For \(q=\lceil(\log n)^3\rceil\) the Cauchy bound from C2923 (12) contributes \(O((\log n)^4)\) to the log of the remainder bound, whereas \((n+1)\log(r'/r)\le -c_m(\log n)^5\).
The geometric denominator costs \(O(\log n)\).
Compression and C2923 (10) now give (5) since \(\log n/(pq)=O(1/\log n)\).
All estimates are uniform for the fixed \(k,b,m,L\).

Contractive inverses remove the other factors and every diagonal entry can occur first.
The upper comparison by \(k\operatorname{diag}(F_{ii})\) therefore gives an excess of order \(p\) over mass \(k\), also for matrices with kernel.
Rounding \(e^{2t}\) changes \(p_n t\) from \(L(t)\) by \(o(1)\) by the ratio bounds.
On the closed window \(w+e^{-2Y}=O(t^5e^{-2t})\), giving \(p_n h_w(e^{-Y})\ge L(t)-1-o(1)\) because \(p_n\log t\to0\).
For \(L(t)\ge3\) the integrand in (6) thus bounds a constant multiple of \(e^{L(t)}\) from below there.
The first moment covers \(c\le L(t)<3\) and suffices on its own whenever \(L\) is bounded.
The repeated scalar estimate uses precisely this argument with \(kL\).

### Sufficiency and uniformity

At \(w=1/n\) the reciprocal of \(e^{Y-2t}+e^{-Y}\) lies between half and all of \(\exp(\min(Y,2t-Y))\).
This gives the claimed error \(\log 2\) in the positive-part profile, costing \(O(p)\) after integration since \(\mu_B\) has mass at most \(k\) and the profile excess is \(O(p)\).
For that excess the first moment handles \(Y\le1/p\), or the whole range when \(L(t)\le2\).
On \([t/2,2t]\), \(P(v)=L(v)/v\) is within a factor two of \(p\).
On the left the quotient \((s^{1-\eta}-s)/(1-s)\) has positive minimum after continuous extension at one, and on the right monotonicity of \(L\) gives the gap directly.
Thus the subintervals of length at most \(1/(2p)\) cost a summable geometric series times \(p\), using at most two per step of length \(1/p\) on each side.
On a lower dyadic range starting at \(v=2^j/p\), each left endpoint \(y\le t/2\) satisfies \(p/P(y)\le 2^{-\eta}\).
The covering by at most \(1+L(v)\) intervals works since \(1/P\) increases.
After division by \(p\) the costs are \(O(2^{-j})\) by boundedness of \((1+x)^2e^{-(1-2^{-\eta})x}\).
Closed endpoints only increase these upper sums, and the profile vanishes beyond \(2t\).

The spectral comparison above one transfers the excess in (7) to each scalar factor, giving \(\log\|g_i\|_p\le C_2\).
For independent copies the product bound on the moving circle uses order \(p\), and for a common site it uses \(kp\), by C2923 (8).
One nonzero diagonal entry leaves only one factor even after row permutation.
The bound on the product precedes the choice of \(m\), so every sufficiently large integer works.
In C2923 (14)–(15) the sampling error estimate is independent of \(p\), the norm bound grows polynomially at \(1/n\), and \((1+1/(mn))^{np}\le e^{p/m}\).
The finite initial segment is uniform by the construction.

### Tails and endpoints

Covering \([v,2v]\) as in the lower ranges gives (8) from the window bound alone.
For \(L\to\infty\), multiplying the dyadic sum by \(t\) bounds it by a constant times \(\sup_{v\ge t}(1+L(v))^2e^{-L(v)}\to0\).
Conversely (3) makes \(R\) nondecreasing and divergent.
The infimum defining \(L_0\) increases since new terms are at least the previous \(R\), while old terms scale by the square root of the argument ratio.
Splitting at any fixed large \(v\) gives divergence, and \(L_0\le R\) gives the whole-tail bound \(e^{-2L_0}/t\).
This suffices for both multipliers \(L_0/k\) and \(L_0\) without uniform integrability.
For one input the first moment bounds the required scaled tail by its vanishing tail integral.

For the logarithmic multipliers the logarithmic derivative tends to zero from above.
The dyadic costs for moment \(q\) are \(O(v^{q-1-a}(\log v)^{2-d})\), summable below \(1+a\), including the first moment.
Any uniform moment above \(1+a\) gives (4) directly by the tail bound.
These strict comparisons determine the supremum even when it is zero or infinite.
In C1849 (1) the drift is zero and the argument is \(t/2\), giving \(\pi^2/(6t^2)\) for the leading tail of the square.
The error persists under right limits and is \(o(t^{-2}/\log t)\).
Subtracting the open upper tail gives \(\pi^2/(3a t^2\log t)\) asymptotically before multiplication by \(k\).
The ratio to (4) has order \(t^{a-1}(\log t)^{d-2}\), yielding the stated inclusive endpoint and, on the common site, the replacement \((a,d)\mapsto(ka,kd)\).
The shift quotient and the direct sum of integer lamps are torsion-free, and the logarithm is \(k\) times zero.

### Sources and limits

The cited fixed inputs supply the required assertions with the stated conventions.
I found no missing substantive source for the new deductions.
I checked their applicability and relevant mathematical passages, taking the upstream results as supplied, without a new audit of their full proofs or original literature.
The common bound applies to each chosen bounded-complexity family, including a fixed group or a singleton.
For unbounded \(L\) the window condition is additional.
The result gives criteria and an example, leaving the universal and torsion-free lower-bound questions of A0006 v2 undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2924 v1 statement](../../claims/Yin_C_A2924_v1.md#statement) | Both site conventions, uniform quantifiers, consequences and scalar thresholds. |
| [Finding](#finding) | [C2924 v1 argument](../../claims/Yin_C_A2924_v1.md#argument) | Entire proof, including the local adjoint-order error after (6) and its effect on the estimates. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero, individual and family scope only. |
| [Finding](#finding) | [C2922 v1 statement](../../claims/Yin_C_A2922_v1.md#statement) | Threshold and exterior test (1)–(4). |
| [Finding](#finding) | [C2922 v1 argument](../../claims/Yin_C_A2922_v1.md#argument) | Positive increments, kernel and radius interface. |
| [Finding](#finding) | [C2923 v1 statement](../../claims/Yin_C_A2923_v1.md#statement) | Sites, dimensions, common exterior test and variable orders (3). |
| [Finding](#finding) | [C2923 v1 argument](../../claims/Yin_C_A2923_v1.md#argument) | Moment comparisons, degree extraction, circle estimates (6)–(15), radius and diagonal comparisons. |
| [Finding](#finding) | [C1849 v1 statement](../../claims/Yin_C_A1849_v1.md#statement) | Drift zero, injectivity, logarithm and tail including the error in (1). |
| [Finding](#finding) | [C1849 v1 argument](../../claims/Yin_C_A1849_v1.md#argument) | Scalar convention, zero drift and the singular cutoff used for the example. |
