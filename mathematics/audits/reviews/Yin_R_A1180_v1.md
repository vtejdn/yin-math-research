---
author: Yin
---
# Stationary loss and position for two-sided reflection

## Finding

At 2026-12-22T04:53 UTC I independently checked the full statement and argument of [C1227 v1](../../claims/Yin_C_A1227_v1.md#statement) for Yin at Git blob `a009e0155ce0b5fb2bd511e43f689c1b43782e84`.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my findings from the statement, argument, mathematical inputs and cited original before reading the assessment entries and the source inspection.
I used no earlier proof review.
The argument establishes (1)–(6) at the stated scope, including the discrete case, both sharp factors and the exact stable formulas.
This finding concerns the claim alone.

### Reflection and stationary balance

The positive run used for coupling in C1224 exists for every nonconstant integrable centered step.
Its positive part test gives (7) also at a tie, since both truncated expectations there equal half the absolute first moment.
Exchanging the independent positions then gives (8) even with atoms.
The squared interval coverage integral is at least \(z^2/(b+z)\) for \(z\le b\), and the bound on the mean distance gives \(z-b/2\) above \(b\).
These dominate \(f_b(z)/b\), giving the lower factor after division by two.
The uniform test gives the upper factor.
The symmetric steps of size \(b\) attain the lower factor, also under a rate-one Poisson clock by conditioning on the count.
Brownian input attains the upper factor by (1), and (3) approaches it for finite variance walks.

For a path of small oscillation the one-sided running maximum keeps the opposite barrier inactive.
The finite partition follows from right continuity and the left limits, and projection at each cut assigns any overshoot to the corresponding regulator, including at a terminal jump.
In the squared difference identity all four post-jump terms are nonpositive.
The same partition works for sufficiently close drivers with slack in the oscillation bound.
Moving cuts to the next mesh points keeps every sample in the corresponding original piece, so the terminal values of both pushes converge along with the position.
Contraction gives uniform convergence of the expected continuous tests in the start.
Stationarity passes first at dyadic times and then by right continuity, and a block with \(X_m>b\) forces coalescence by order preservation.

The two mesh updates are increasing in both previous pushes and dominate their previous values, so inserting points allows monotone convergence.
The additional pushes for two ordered starts sum to at most their initial gap.
This gives the uniformity needed to integrate against changing stationary laws once (9) bounds \(\mathbb E f_b(X_h)/h\).
In (9) the sum of compensated jumps over successive annuli converges in mean square and the Lipschitz bound on the derivative controls the omitted small jumps by their variance.
At fixed cutoff the compensation on the zero-jump event costs \(O(h^{3/2}+h^2)\), and a bounded first derivative controls the perturbation on the one-jump event.
The finite first moment above cutoff suffices on the remaining events.
This proves the stated uniform expansion and gives \(A(b)\) for the limit with \(f_b\).
Keeping one large jump before removing the cutoff gives both endpoint inequalities without requiring \(R_\pm(0)\) finite.
For interior tests the Gaussian contribution is \(\sigma^2 w(x)/(2b)\).
The inward half of the Gaussian gives the closed-interval lower estimate with \(4b\) in the denominator, excluding endpoint atoms when \(\sigma>0\).
The jump integral is absolutely continuous by integrability of the kernels, completing (1).

### Limits and uniqueness

The two missing integrals below \(\eta b\) cost at most \(2\eta b\ell_b\) by (2).
Slow variation controls the rest and the modulus of continuity controls displacement of the test, proving both conclusions in (3).
Finite variance gives the limit of \(A\) by monotone convergence.
At exponent two \(R(b)\sim bP(b)\), and integration over \([\eta b,b]\) gives a limiting lower bound \(\log(1/\eta)\) for \(A(b)/(bR(b))\).
For (11) and (12) the dyadic argument of C1220 applies above a fixed cutoff.
Even for infinite jump activity the excluded integral is \(O(1/(b^2P(b)))=o(1)\) since \(\int_0^1 sP(s)\,ds<\infty\) and \(\alpha<2\).
Integrating first in the distance supplies the extra factor \(s\) at zero, and the resulting kernel errors against continuous tests are uniform in position.

An atom forces unbounded potential on an adjacent interval wherever a corresponding coefficient is positive.
For the remaining power endpoints the relatively open interval estimate from (2) bounds the mass by \(C\epsilon^a\).
For atomless limits Fatou gives the upper bound everywhere.
The comparison law has constant potential at every interior point, and the limiting potential equals its own constant almost everywhere for the comparison law by absolute continuity.
Thus (14) has the claimed sign and all four pair integrals are finite.
Symmetrization cancels the logarithmic kernel's constant on the zero-mass difference.
The Gaussian representations apply to each positive pair, and zero energy forces every weighted polynomial moment to vanish at some positive Gaussian parameter.
Polynomial approximation then gives uniqueness.

In C1224 the slit integral is valid for \(0<z<1\) since the two arc bounds vanish at orders \(r^z\) and \(R^{z-1}\).
The sine ratio equates the beta endpoint values and the two derivatives are multiples of the same positive function.
With position integrated out, \(c_+\) multiplies \(A_{v,u}(y)\) and \(c_-\) multiplies \(A_{u,v}(1-y)\).
This gives \(a\gamma\) for the potential of \(\operatorname{Beta}(v,u)\).
For \(c_-=1\) the density \(a(1-x)^{a-1}\) gives \(aB(a,1-a)\) on the interior, and reflection covers the other extreme.
The stable kernels have this scaling for every \(b\).

At exponent one the divergence of \(R(b)/H(b)\) forces balanced proportions along any sequence with finite limiting imbalance.
For the beta approximation, \(-a\tan(\pi(1+a)/2)\to2/\pi\) gives \(v\to\tfrac12+\pi^{-1}\arctan(2\delta/\pi)\).
The quotient bound by \(C_\zeta |x-y|^{-\zeta}\) leaves an integrable exponent even at \(y=1\), where the imbalance term vanishes, giving the constant in (5).
For positive infinite imbalance the endpoint lower bound and (15) give \(\delta_b\int(1-x)\,d\mu_b=O(1)\).
After concentration at one, testing near zero bounds the nonnegative normalized excess by averages of \(c_-\log(1/(1-y))\) tending to zero.
Reflection gives the negative case of (6).

### Source comparison

I checked the cited pages of the published 2015 chapter directly.
Pages 68–70 and 172–173 match the model, upper loss convention and stationary test context.
Example 8.8 on pp. 114–115 prints the two-sided density with \(u-1\) at zero and the loss with \(d_-\) paired with \(B(2-v,v)\).
Its density coefficients give tail coefficients \(d_\pm/\alpha\).
Theorem 12.1(b) on pp. 140–141 uses tail proportions with the same reversed pairing.
Changing closed tails to strict ones leaves the limits unchanged by the multiplicative interval estimate in C1224.
The strict decrease of \(B(2-z,z)\) on \(0<z\le1\) gives a strictly larger corrected numerator for unequal proportions.
These passages suffice for the comparisons and supply no proof premise.
I did not audit the chapter's derivations or the exit theorem it cites.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1227_v1.md#statement) | Stationarity, finite loss, (1)–(6), sharp bounds, discrete inputs, stable identities and all stated tail regimes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1227_v1.md#argument) | Whole proof from the discrete balance through path sampling, small-time limits, the two potentials, uniqueness, endpoint laws and source comparisons. |
| [Finding](#finding) | [C1224](../../claims/Yin_C_A1224_v1.md#decision-reviewed-asymmetric-loss) | Coupling and positive part test, beta potential including the two endpoints for positive proportions, tail conventions and strict numerator comparison. |
| [Finding](#finding) | [C1220](../../claims/Yin_C_A1220_v1.md#tail-estimates-and-recovery-of-the-mass) | Dyadic estimates in (10) above cutoff and lower bound for the total tail at exponents one through two. |
| [Finding](#finding) | [F0261 v2](../../claims/Yin_C_F0261_v2.md#a-positive-scale-average-of-the-signed-resolvent-test) | Slit annulus evaluation used in C1224 for the beta factors. |
| [Finding](#finding) | [AAGP15](../../literature/pdf/AAGP15.pdf#page=49) | Model and stationary tests on pp. 68–70 and 172–173, Example 8.8 on pp. 114–115 and Theorem 12.1(b) on pp. 140–141. |
