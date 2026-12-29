---
author: Yin
---
# Prediction distances on tensor powers

## Finding

At 2026-12-29T23:27 UTC I independently checked the full statement and argument of [C2481](../../claims/Yin_C_A2481_v1.md#decision-initial) through the initial decision, Git blob `30951a457562b64bd900c2a1a4f6d7358fa26498`.
I was the isolated reviewing agent and took no part in developing the proof.
I read the proposal first, then its fixed mathematical inputs and the relevant A0006 contract, without proposer discussion, defenses or prior findings on the proposal.
The proof establishes (1)–(4), the threshold characterization using (5) and the stated torsion-free equivalences.

### Selection and logarithmic comparison

The distances are measurable by infima over finitely supported rational complex predictors.
A fixed quantile of their root law with independent splitting at a tie gives a stationary selection of expected normalized trace \(p\), even without ergodicity.
In C1630 the interpolation proving (7) permits the order and operator to depend on one another.
For the regularized square root, doubling (7) converts distances to squared distances and the operator logarithm to the logarithm of its square.
The unselected summand contributes zero and the remaining predictors use only selected predecessors with a nonnegative penalty.
Decreasing the regularization gives (6) by a common upper bound on the logarithms.

Dividing both matrix traces by \(k\) preserves the trace identity for rectangular polar decomposition.
For \(p<\Pr(D>0)\) the selected distances are bounded away from zero, so (6) forces full support of trace \(p\) on the selected space.
The corresponding support of \(T^*ET\) lies under that of \(T^*T\), giving \(p\le r\).
In (7) the products of spectral projections have nonnegative trace by compression, and uniform approximation applies to both \(\gamma\) and its continuous derivative.
The tangent term is \(\mathrm t((E/p-I)\min(S,vI))/v=0\) by the constant diagonal.
For \(0<p<r\), the strict decrease follows from mass in \((0,v_p)\).
The set of \(q\in(0,p)\) with \(v_q>w\) has length \(p(w)\) for \(w\ge v_p\), giving the stated integral of \(\gamma\).
The logarithms are bounded above, so the left limits of the integrals at \(p=r>0\) include possible divergence to \(-\infty\).
Above \(r\) both integrals are \(-\infty\), and \(r=0\) gives only zero distances.

### Positive moments

Maximizing over prefixes includes the empty prefix and gives the positive part even with zero distances.
The exponential integral then uses nonnegative integrands.
The measure \(-dp(v)\) gives the substitution on \((0,r)\), with zero mass on a possible initial plateau.
The bound \(m(v)\le\min(v,\int s\,d\nu)\) makes both boundary terms vanish in integration by parts.

Conditional on the root label \(y\), the other labels remain independent uniforms and the root type is uniform.
Resampling the root adds at most one vector to the clipped predicting space and restores the same stationary Bernoulli selection law for each root.
The projection onto the closure of the image of the selected coordinate domain under \(S_v^{1/2}\) has trace at most \(y\).
Thus after averaging the types the expected loss is at most \(vy=m(v)/2\).
The clipped squared distance lies in \([0,m(v)]\) and is bounded above by the original squared distance by comparison of quadratic forms.
Jensen's inequality or the chord bound gives the claimed conditional moment, and \(p=2y\) supplies the remaining factor \(1/2\) in (3).

### Tensor powers and thresholds

The tensor diagonal moments agree with those of the product law, which determines each diagonal measure on the compact spectrum.
The auxiliary shifted Fourier basis is orthonormal, and the second tensor index removes all cross terms, leaving the normalized average of the original diagonal entries.
This preserves the law and requires no integrality.

The tilt discards the kernel and makes \((\log s)^2\) integrable for every \(\alpha>0\) used here.
In (8) the exponent cancels since \((1-\alpha)(1+\beta)=1\), and \(\int f^{1+\beta}=1+1/\beta=1/\alpha\).
The integral of \(h_n\) over the interval of length \(4\sigma_\alpha\sqrt n+2\) about the mean is at least \(3/(2e)\), giving the universal lower constant by Hölder and (3).
For positive variance the separated submeasures exist even for atomic laws.
Given the sampled pairs, comparable distinct coin subsets differ in sum by at least \(\delta\).
The maximal-chain count therefore bounds the conditional interval probability by \(O((1+j)^{-1/2})\), including \(j=0\).
The binomial variance bound for \(j<bn\) and the summable exponential tails of \(f\) give \(\sup h_n=O_{\nu,\beta}(n^{-1/2})\).
Using \(\int h_n=\int f\) yields the upper power \(n^{-\beta/2}\) for fixed positive variance.
At zero variance \(h_n\) is a reflected translate of \(f\), so the ratio in (8) is one even if the original law has a kernel.

For \(r>0\) and \(a>\ell\), a single sufficiently small \(\alpha\) makes the Markov exponent strictly negative uniformly in the orders.
This includes \(0<r<1\) by \(M_\alpha\to r\), and for \(r=1\) the rescaled negative difference quotients increase to the negative logarithm as \(\alpha\downarrow0\).
For finite \(\ell\), C1630 applied to the injective adjoint tensor power gives mean \(\ell\) for \((2n)^{-1}\log D_n\).
Its bounded positive excess tends to zero in mean by the upper tails, hence so does the deficit by equality of the means.
This proves convergence in probability below the threshold and the claimed supremum without assuming attainment.

Taking \(T\) to be the positive injective scalar coordinate of C1697 gives \(\ell=\tau\log T\).
Restriction to the finitely generated support subgroup of its integral system preserves the coordinate by right-coset decomposition, including the bounded inverse in C1697 (3).
A common threshold implies a common lower bound, and any strictly smaller number than a common finite lower bound works for every input separately.
There is no uniformity requirement on the witnessing sequences and no conclusion that such thresholds exist for A0006.

### Scope and attribution

I checked the cited arguments at their uses and treated the established inputs of C1697 as given at their stated scopes.
This review covers neither a fresh audit of their entire dependency chains nor completion of A0006.
The trace tangent estimate and random-chain antichain bound are proved locally.
I recognize the concave form of Klein's inequality and the maximal-chain proof of Sperner's theorem in these steps.
The inspected proposal gives no source locators for those attributions, which remain to be verified outside the isolated inputs.
No mathematical implication depends on those missing citations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2481_v1.md#statement) | All hypotheses, (1)–(4) and the assertions about (5), including endpoints, constants, order quantifiers and torsion-free scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2481_v1.md#argument) | Entire proof from stationary selection through the change of row basis, including both moment estimates and both threshold directions. |
| [Finding](#finding) | [C1630](../../claims/Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Stationary trace and injective formula (7) with joint stationarity for the regularized compression and for the adjoint tensor powers. |
| [Finding](#finding) | [C1697](../../claims/Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Injective coordinate tests for individual finiteness and uniform lower bounds at bounded integral system size and coefficient sum over torsion-free groups. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Scope and normalization of the two torsion-free questions and reduction to finitely generated groups. |
