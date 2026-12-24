---
author: Yin
---
# Extremal small singular counts on free subspaces and bounded graphs

## Finding

At 2026-12-24T08:47 UTC I independently checked the entire [C1615 v1 submission](../../claims/Yin_C_A1615_v1.md#decision-initial) dated 08:45 UTC.
I found the proof of (1)–(3) and the uniform consequences complete under the stated hypotheses.
I was an isolated reviewing agent with no part in developing the proof.
I read the fixed submission and its mathematical inputs, then checked the applicable portions of [R1573](Yin_R_A1573_v1.md#finding) and [R1569](Yin_R_A1569_v1.md#finding) for the cited earlier results.
I received no development discussion, defense or previous finding on this submission.

### Threshold comparison and source scope

Each stack has two bounded measurements whose Grams belong to the respective amplified free algebras.
The entries of each centered matrix are centered over the base, so every term in an entry of an alternating centered product has zero expectation.
Thus C1613 (2) applies with input trace mass \(N\) or \(n+k\), spectral bound \(N\) or \(d\), and measurement norm bound \(\max(\|A\|,1)\) or \(\max(\|A\|,1+M)\), respectively.
This gives exactly the stated exponents and errors.

I checked the finite spectrum estimate in C1613 with the inverse identities in [C1287 (3)](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs).
For the two positive Grams, [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) takes the norm limit at fixed \(s>0\) of the conditional resolvent, whose limiting modulus is bounded below by \((\|Z^*Z\|+s)^{-1}I\).
This justifies inversion after normalizing the trace and yields the common inverse expectation.
I used the existing [source inspection of Belinschi, Bercovici and Liu, arXiv v2, p. 8, (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) for interior subordination without rechecking its analytic foundations.
In C1613 an empty open interval gives \(U=0\) even with atoms at its ends.
In (5) the contraction \(F\) bounds \(\mathrm t(FL)\) by the trace of the range of \(D_0(W-R)\), and the two-norm error controls the difference of the square roots of \(\mathrm t(WL)\) and \(\mathrm t(FL)\).
With input mass \(h\) and measurement bound \(L_0\), summing costs at most \(4h(1+L_0)t\) since \(\sqrt{\alpha/\beta}=t^2\).
The discarded inverse trace and the regularization each cost at most \(ht^2\).
I found no missing source input.
C1609 (2) concerns a logarithmic infimum over all bounded substitutions with no common norm constraint and serves only as a comparison.

### Restrictions and neighboring dimensions

For projections \(E,H\), the restriction of \(1-H\) to \(E\) has kernel \(E\wedge H\) in that corner and range dimension at most \(\mathrm t(1-H)\) by polar decomposition.
This proves the intersection bounds with summed traces, including the comparisons of low singular subspaces with complementary strict upper subspaces.
In particular the low count inside rank \(j\) is \(p_{AQ}(t)-N+j\).
The restriction to \(P\) gives a subspace for the stack with the same bound, while \((I-P)Q\) is isometric on \(Q\wedge(I-P)\) of dimension at least \((j-r)_+\).
For nested trials of ranks \(i\le j\), the increase in upper count lies in \([0,j-i]\) by inclusion and intersection of the larger upper space with the smaller trial.
Hence \(\min(j,r)-r_t(AQ)\) can only improve by extension up to the floor or restriction down to the ceiling.

For fractional \(r\), the one-coordinate addition preserves the entire low space at the floor.
Removal at the ceiling costs at most \(\lceil r\rceil-r\) by intersection, exactly the penalty in the test.
The stated supply of projections suffices in either construction.
For integral \(r\), including \(0,N\), the trial itself realizes the lower bound.

### Graph and limits

The graph embedding is bounded below by one, so polar decomposition preserves the input dimension and the stack has the required low norm on its image.
For a unit vector \((x,y)\) in \(W_2\), the bound \(\|y-Yx\|\ge\sqrt{1-\alpha^2}-M\alpha\) exceeds \(t\) since \(1+M'=(1+M)(1+2t)\).
On \(W_1\) the inverse of the first coordinate on its range is a base matrix of norm at most \(1/\alpha\).
Its second coordinate has norm at most \(\sqrt{\alpha^{-2}-1}=M'\).
Extension by zero and radial contraction give a base trial of norm at most \(M\) with error at most \(2t(1+M)\), also for \(M=0\) or \(W_1=0\).
The intersection with the low space of \(AW\) retains dimension at least \(d_t(W)\).
The first coordinate is bounded below there, so its image is closed and has the same dimension.
On this image the norm estimate is \(t/\alpha+2t(1+M)\|X_1\|\le Ct\), as claimed.

On the original upper space above \(t+\epsilon\), the perturbed matrix still has a strict lower bound above the perturbed threshold when the two changes sum to less than \(\epsilon\) in norm.
Normality as \(\epsilon\downarrow0\) gives upper semicontinuity of the low count, and compactness of each base test set gives attainment and convergence of the maxima at zero.
The constructed projections and the inclusion of base graphs therefore give actual maximizers at zero.
For \(u=t^{2d+2}\) with \(0<t<\min(1/4,1/C)\), (3) gives uniform decay of order \(u^{\min(a,1)/(2d+2)}\), with \(N\) replacing \(d\) in (1).
For either exponent \(\gamma>0\) and any moment order \(b>0\), the logarithmic layers at \(u=e^{-v}\) are bounded at large \(v\) by a constant times \(v^{b-1}e^{-\gamma v}\).
The total input trace controls the remaining integral.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1615 statement](../../claims/Yin_C_A1615_v1.md#statement) | Both settings, (1)–(3), endpoints, zero counts and uniform power and logarithmic moment assertions. |
| [Finding](#finding) | [C1615 argument](../../claims/Yin_C_A1615_v1.md#argument) | Full proof including amplification, compact limits, both rank constructions, graph projection and contraction, constants and integration. |
| [Finding](#finding) | [C1613 decision](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Finite spectrum estimate (2) for the two amplified measurements in each application. |
| [Finding](#finding) | [C1609 decision](../../claims/Yin_C_A1609_v1.md#decision-reviewed-free-graphs) | Comparison only with the unrestricted logarithmic infimum in (2). |
