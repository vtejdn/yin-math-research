---
author: Yin
---
# Independent review of the logarithmic power in mixtures of wreath depths

## Finding

At 2026-12-22T04:39 UTC I found that the [argument of C1226 v1](../../claims/Yin_C_A1226_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1226_v1.md#statement) at Git blob `9417e3b73149d55ac1fb32f0467871188a2affc6`.
The comparison gives both bounds uniformly on the stated compact intervals, and the moment criterion includes divergence at \(\theta=-1-\kappa(a)\) for \(p=1+a\).
The mixture is a law, with no assertion of a single group-ring realization or of Task completion.

I reviewed the proof for Yin in a separate Codex context with no role in development or repair.
I received the fixed input, scope and applicable requirements without development discussions or author defenses.
I formed my initial findings from the statement, argument and mathematical inputs before reading the assessment decisions and earlier reviews.

### Coarse estimates and the walk

The groups, lamps and trace coincide with [C1223](../../claims/Yin_C_A1223_v1.md#a-single-group-and-varying-depth).
I checked the [scalar reduction and centering](../../claims/Yin_C_A1220_v1.md#reduction-to-independent-scalar-weights) and [power tests](../../claims/Yin_C_A1220_v1.md#tests-by-powers) underlying C1223 (9)–(10).
Commutation between distinct lamps allows removal of the polar factors even for nonnormal lamps.
The [initial Haar logarithm](../../claims/Yin_C_A1216_v1.md#an-independent-weight-with-small-drift) has mean zero and finite positive variance, and [C1220 (7)](../../claims/Yin_C_A1220_v1.md#integral-examples-of-each-depth) gives nondegeneracy at every fixed positive depth.
Centering gives \(k_{n,t}=\mathbb E R_n(q)\) by equality of the two expected overshoots.
The smoothing cost uses \(1+\mathbb E W_{n+1}=O(\log(n+3))\).
Scaling \(y=qz\) gives \(J_b=t^{-b}L_{n,b}(q)\) also at \(q=0\) by the prescribed zero value.
The positive increment costs at most \(B_n^{1+b}t^{-b}\), so both directions of (7) hold.

In [C1223 (12)](../../claims/Yin_C_A1223_v1.md#upper-estimates-by-powers) the polynomial errors are summable after division by \(G_b^{j+1}\) uniformly on compact \(b\)-intervals since \(\min G_b>1\) there.
For [C1223 (18)](../../claims/Yin_C_A1223_v1.md#lower-comparison-across-successive-depths) one [contact interval](../../claims/Yin_C_A1223_v1.md#choosing-the-comparison-functions) contains the entire compact set of desired slopes in its interior.
The same function, amplitude and \(j_0\) then work throughout.
For \(m=n-j_0\) the maximizing slope at \(nv/m\) remains in that interval.
The derivative of \(m I(nv/m)\) in \(m\) is \(-\Lambda(a_*(nv/m))\), uniformly bounded there.
This gives an \(O(1)\) change in the exponent, and the amplitude in (18) dominates \(n^{-1/2}\).
Thus (4)–(5) have the required uniformity.

### Truncation and the two comparisons

Testing at \(u=a_*(v)\) cancels \(Q^u\) against the power bound for \(R_n(tQz)\) when \(Q>0\).
For \(0\le x\le\epsilon n\) monotonicity on \(Q\le e^{-x}\) gives (8) since \(I'\) stays positive on the enlarged compact interval.
On \(L<X\le\epsilon n\) the remaining factor \(e^{2n^{-1/4}X}\) absorbs at most half the exponential decay in (8) for large \(n\).
For \(X>\epsilon n\) testing the bound at \(b\) instead costs \(e^{O(\sqrt n)}\) against exponentially small probability, including the case \(Q=0\) where \(J_b=0\).
The small-\(z\) integrals decay as \(e^{-(1-u)L}\) or with the correspondingly perturbed exponent.
All these exponents stay uniformly positive, so one \(C_0\) suffices for (9) and the beta truncations.

Near the boundary \(f=2\) makes (5) sufficient on both sides.
At an interior failure the depth shift, the upper comparison's change \(t_0\mapsto t_0-2\log t_0\) and all spatial shifts by at most \(2L\) preserve the comparison interval at depth \(n\).
The upper comparison gives (13) directly, while lower failure bounds \(r_{n+1}(t)\) below by \(R_{n+1}(t)\).
Equation (12) then gives (13) independently of both normalization constants.
The positive minima of \(v-I(v)\) and \(uv-I(v)=\Lambda(u)\) make the smoothing and positive-increment errors exponentially small after division by \(r_n(t)\).

At \(w=0\) the first two derivatives of \(\log r_n(te^{-w})\) are \(a=u+P'(v)\log n/n\) and \(-1/(nD)+O(\log n/n^2)\).
The shift of \(a\) contributes \(vP'(v)\log n/n\) to \(\Lambda(a)\), canceling precisely the corresponding term in the depth difference.
This verifies (11)–(12), including the signed \(n^{-5/4}\) increment in (14).
At \(b=a\) the normalized integral has the stated beta density.
For upper failure the test gives an upper bound on \(k\), and for lower failure it gives a lower bound, as in (15).

At \(b=a-h\) the retained factor \(e^{hX}\) is uniformly bounded on the restriction.
Combining the same test with (14) gives a lower bound on the restricted exponential moment for upper failure and an upper bound for lower failure.
The beta product in (16) reduces to
\[
        \frac{\Gamma(1+a)\Gamma(1-a-h)}
             {\Gamma(1-a)\Gamma(1+a-h)} .
\]
Its logarithm has derivatives \(\Lambda'(a)\) and \(\Lambda''(a)-2g''(1+a)\) at zero.
Adding the two signs of \(h\) and dividing the difference from two by \(h^2\) costs \(O(n^{-1/2}\log^4 n)\) from the test and Taylor remainders together.
The missing constant \(2\Pr(E^c)\) is negligible at this scale.
Thus (15) bounds the signed expression in (14) above by
\(-f(v)/n+O(n^{-3/2}\log^4 n)\), incompatible with (14).
The threshold is independent of \(C_\pm\), so (5) initializes the induction after that threshold.

### Tails and moments

On a slightly larger compact interval the change of the polynomial exponent at \(Mt\) costs \(O(\log M\log n/n)\) in the logarithm.
The strict positive lower bound on \(I'\) therefore permits one fixed \(M\) with \(R_n(Mt)\le R_n(t)/2\) for all large \(n\).
The backward bound at \(t/2\) and the forward difference then give (1) even with atoms.

In (17) completing the square costs a bounded factor \(\exp(O(\log^2 n/n))\), and the lower estimate holds across a window of width comparable to \(\sqrt n\) in \(s\).
The slopes \(a\pm\delta\) stay in a compact subinterval of \((0,1)\) for a common small \(\delta>0\).
Their exterior bounds are integrable with exponentially small integral, including the entire negative half-line.
Integration at fixed \(W_n\) gives \(W_n^{1+a}/(a(1+a))\) before the prefactor, yielding (2).

Since \(G_a>1\), every stated polynomial tilt is normalizable.
For fixed large \(s\), the same window contains order \(\sqrt s\) integer depths, and the Gaussian upper estimate sums to the same order after removing the common factor \(s^{\theta-\beta(a)}\).
Outside \(s/n\in V\) the separation \(|s-nv_a|\ge c(s+n)\) absorbs every fixed polynomial weight, with (4) covering depth zero and all finite changes of weights.
The fixed-factor tail comparison applies again because \(\log(Mt)/\log t\to1\).
At \(p=1+a\) the remaining integral in \(s\) has power \(\theta+\kappa(a)\), with convergence precisely below \(-1\).

### Input and source scope

I checked the cited portions of C1223 v1 at Git blob `b1b9a32b4f3588fa1c76c25048f1afe779067482` and compared the coverage of [R1175](Yin_R_A1175_v1.md#finding) and [R1172](Yin_R_A1172_v1.md#finding).
Removing the appended decision and restoring the initial selector reproduced the C1223 blob inspected in R1175.
The [slit integral](../../claims/Yin_C_F0261_v2.md#a-positive-scale-average-of-the-signed-resolvent-test) applies at \(p=1-a\).
In C1226 the integrals defining \(n^x B(x,n)\) and their first two derivatives admit a common integrable bound on compact positive \(x\)-intervals, using the endpoint powers times \(e^{-y/2}(1+|\log y|^2)\).
The resulting series for \(g''\) is positive and strictly decreasing, which gives both strict exponent bounds.

For attribution I checked the online [NIST DLMF](https://dlmf.nist.gov/) release 1.2.9, [5.2.1–2](https://dlmf.nist.gov/5.2#E1), [5.5.1](https://dlmf.nist.gov/5.5#E1), [5.5.3](https://dlmf.nist.gov/5.5#E3), [5.12.1](https://dlmf.nist.gov/5.12#E1) and [5.15.1](https://dlmf.nist.gov/5.15#E1).
All gamma and beta arguments used here are positive, and the reflection parameter lies strictly between zero and one.
The digamma definition identifies the series with the trigamma function \(g''\).
These formula checks cover the standard identities derived locally.
I found no missing proof input and did not audit the reference's derivations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1226_v1.md#statement) | All hypotheses, both strict exponent bounds, (1)–(3), comparable probabilities and the full moment criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1226_v1.md#argument) | Whole argument including uniform coarse bounds, truncation at zero, both signs of the curvature comparison, induction, tail recovery, integration and depth summation. |
| [Finding](#finding) | [C1223](../../claims/Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) | Construction and centering, (9)–(10), (12), (18) with the second choice of comparison function, and the beta and gamma calculations. |
