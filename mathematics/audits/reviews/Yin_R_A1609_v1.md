---
author: Yin
---
# Independent review of the entry order, column distances and logarithmic tails

## Finding

At 2026-12-24T12:08 UTC I found the full [proposal](../../claims/Yin_C_A1649_v1.md#decision-initial) correct, including the comparison for divergent logarithms.
I reviewed the statement and argument in an isolated agent context for Yin, with no role in their development.
I received the fixed proposal through its initial decision, its mathematical prerequisites at the cited scope and the applicable rules.
I used no development discussions, defenses or prior findings on the proposal.

### Entry times and projection

The column marginals of C1642 at dimension \(d(x)\) have kernel \(K_x\) by the [finite graph law](../../claims/Yin_C_A1633_v1.md#finite-scale).
All uses of a single cut apply to any increasing coupling with these conditional marginals.
In particular the entropy uses the [original conditioning and independent priorities](../../claims/Yin_C_A1631_v1.md#law-order-and-pattern-matrix), without revealing the entry process.
Continuity at a fixed time makes the two rational limits agree almost surely on the countable set of sites.
At the two ends the finite inclusion probabilities give the empty law and the support projection law.
The root sum of the entry probabilities through \(x\) is \(\int (1+e^{s-x})^{-1}\,d\rho(s)\), so the finite entries have mass \(r\) and the stated logistic law.

For a selected column let \(\delta\) be its distance from the closed span of the other columns selected at a finite cut.
Optimizing the inverse form for \(e^{x/2}T\) over the modulus \(u\) of the specified coordinate gives \(\sup_{u\ge0}(2u-e^x\delta^2u^2)=e^{-x}/\delta^2\), with infinity at zero.
An infimum over the other coordinates suffices even if the distance is unattained by a finite combination.
C1643 gives finiteness simultaneously at rational cuts, and a rational cut above an entry contains all its predecessors, including earlier sites in a tie.
Thus each residual is nonzero.
The normalized residuals give a measurable covariant partial isometry by countable approximation and orthogonality.
Their projection through \(x\) is dominated by the range projection of \(TE(x)\) and has the same trace \(d(x)\) by injectivity on \(E(x)\).
Faithfulness gives equality, so C1643 (3) for the scaled operator yields (1).
At the endpoint the same trace argument inside the closed range of \(T\) gives completeness without requiring a first site in the order.

For the first bound of (2), \(\|w_i\|\ge\delta\) at the cut gives the required upper bound from the scaled inverse trace.
For the second, each later column has the full cut in its past.
Thus C1643 (5) bounds the expected root sum of the later squared distances by \(e^{-x}d(x)\).

### Entropy and tails

C1630 (7) permits a total order dependent on the operator for an injective stack.
The first stack is injective by C1643, and the extra columns are orthonormal in a separate summand.
Consequently the finite-cut integral of \(C\) is \(-2\mathcal P(TE(x))\), finite and equal to \(xd(x)-\Psi(x)+h(x)\) by C1642 (4).
Integrating the logistic distribution function gives the corresponding integral of \(Z\) as \(xd(x)-\Psi(x)\).
This checks the sign and factor of two in the first identity of (3).

The common lower bound for \(C,s\) and equal total masses give the stated difference of positive parts for \(D\).
In the second stack the set \(C_i<x\) lies in the final selection, where C1632 gives injectivity.
Removing predecessors can only increase the scaled distances, giving the lower bound on the stack logarithm.
For the upper bound, the restricted output Gram operator is dominated by \(e^xTT^*\).
At each positive threshold its high spectral space meets the complementary low space of the latter operator trivially, so its high count is no larger.
Integrating the comparison for the positive logarithm proves \(D\ge0\).
This step needs no operator monotonicity of the positive part of the logarithm.

The difference \((x-C)_+-\mathbf1_{\{Z\le x\}}(x-C)\) is precisely the crossing integrand, also when \(C=x\).
The two parts of (2) bound the crossing mass with \(|C-x|>t\) by \((n-d(x))e^{-t}+d(x)e^{-t}\).
This integrable bound gives finiteness and convergence of \(W(x)\) to zero since both coordinates are finite on \(\nu\).
The spectral remainder is bounded by \(\log 2\) per unit mass and tends pointwise to zero.
C1642 (2) gives entropy convergence as \(d(x)\uparrow r\), proving the endpoint identity without a subtraction of divergent logarithms.
For injective \(T\) the final sample is deterministic, and at \(r=0\) the samples and both measures vanish.

As a check on the endpoint with a kernel, take \(T=(1,1)\) over the trivial group.
The final sample chooses either column with probability \(1/2\), so \(C=0\) while the spectral mass lies at \(s=-\log 2\).
Then \(D(x)=(x+\log 2)_+-(x)_+\) tends to the final entropy \(\log 2\).

For \(\alpha>1\) the divided difference \(q\) is nonincreasing, with total drop \(\alpha r^{\alpha-1}\).
Continuity of \(D\) gives the displayed integration by parts even at jumps of the tails.
The coefficient \(q(x)\) and the mass of \(d(-q)\) through \(x\) sum to that total drop.
Thus \(0\le D\le n\log2\) gives exactly (4), and the measure integral converges while \(q(x)D(x)\to0\).
For \(\alpha=1\) the primitive is \(D\) itself.
Subtracting the value at zero bounds the absolute difference on each positive truncation by the same constant, uniformly for fixed \(\alpha\) and dimensions since \(r\le n\).

### Sources and limits

The cited project results cover the substantive inputs at the scopes below.
I found no missing source for a further substantive step.
I checked those interfaces and the local deductions, without a new audit of the full prerequisite chains, a novelty search or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1649_v1.md#statement) | All hypotheses, the increasing family example, basis, conditional projection, joint law estimates, entropy, endpoint cases and power comparisons. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1649_v1.md#argument) | Entire proof of (1) through (4), including both stacks, crossing bounds, convergence and uniformity. |
| [Finding](#finding) | [C1630](../../claims/Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Formula (7) for a jointly stationary order and upper spectral comparison under restriction. |
| [Finding](#finding) | [C1632](../../claims/Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | One-sided injectivity in (2) at the support projection law. |
| [Finding](#finding) | [C1642](../../claims/Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) | Increasing selections, column entropy continuity in (2) and the finite column identity (4). |
| [Finding](#finding) | [C1643](../../claims/Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Inverse forms, injectivity, conditional mean projection and trace estimates (3) through (5) under scaling. |
