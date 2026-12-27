---
author: Yin
---

# Independent review of angular prediction and the two orientations of a column

## Finding

At 2026-12-27T16:19 UTC an isolated agent for Yin independently checked the full statement and argument of [the candidate dated 2026-12-27T16:16](../../claims/Yin_C_F0780_v1.md#decision-angular-prediction-candidate).
The reviewer took no part in development and received the fixed candidate, the scope of its mathematical inputs and the review questions.
The review used the cited inputs and the directly relevant definitions and source facts without prior findings or development discussion.

**Verdict.** The proof establishes all four parts at the stated scales and under the specified exposure conditions.
No mathematical gap or outstanding source issue was found in these uses.
This finding covers the interfaces listed below and leaves the broader convergence question of Axis B open.

### Compatible projections and spread

With \(P=I\) in the left restriction, testing \(K\operatorname{diag}(f)\) on \(e_i\) gives the square \(b_i^2|f_i|^2\), and their sum is its squared Hilbert–Schmidt norm.
The trace loss is \(\sum_i(1-b_i^2)\).
Thus (3) bounds the contribution of any set of at most \(\eta n/2\) sites by half the total, even if the weighting map has a nonzero kernel.

For the next domain the new weights are auxiliary.
Fewer than \(\alpha n/4\) have squared weight below \(1/2\), and among the others at most \(\alpha n/2\) entries exceed \(2\|g\|_w/\sqrt\alpha\) in modulus.
Hence every selected coordinate of the previous projection vanishes on the old domain intersected with the new null space.
For the quotient map \(Q:V'\to V'/\ker\|\cdot\|_w\), each coordinate factors on \(Q(V)\) with norm at most \(2C/\sqrt\alpha\).
Composing with orthogonal projection onto \(Q(V)\) and then evaluating on \(Qg\) preserves the old coordinate.
The new exception allowance \(\eta'/2\) gives \(\|g\|_w\le\sqrt2 u\).
Maximum-volume interpolation costs at most \(\dim\mathscr L\) in sup norm and recovers the previous output everywhere.
This verifies extension even with rank loss, arbitrarily ill-conditioned lists or choices based on earlier steps.
The zero range is immediate, and the bounded number of steps gives uniform constants.

For \(B\ne0\) the failure set in (4) lies in the open disk of radius \(r/6\) about \(-A/B\).
If its mass exceeded \(3/4\), centering at any of its unit points would give an admissible radius \(r/3\).
A minimizing disk exists by continuity of measure on decreasing closed enlargements and intersects that set, forcing \(r\le r/2\) for \(r>0\).
The zero cases are automatic.
Thus each good violation of the \(6u\) threshold costs at least \(1/4\) in the weighted sum, leaving at most \(5\epsilon n\) exceptions including bad positions.
The common projection fixes \(a\) and annihilates every centered summand in (2).
For \(z\ne0\), more than \(\alpha n\) entries must exceed \(\|z\|_\infty/(2C)\) before the additional weights, which proves (2) after the allowed losses.
At fixed size the required count with a weak lower bound is closed under the indicated limits.

### The fresh conditional test

Write \(S=T^{(1)}+T^{(2)}\operatorname{diag}q^0\) at each selected incidence.
Its \(i\)-th column belongs to the prescribed joint \(V_i\).
Cutting \(K_0H^{-1}\) at \(L\) loses at most \(C_0 n/L^2\) directions, so the singular count in (5) transfers to \(HS\) with fixed smaller constants.
The common output projection in the random row argument costs at most \(\delta n+b_0|I|\) dimensions.
Removing \(F\) and the bad triples costs at most \(O(h^2)+o(mn)\) incidences before the inclusion factor.
Thus small \(\xi\) and \(m\le h\) preserve the positive fraction required for (82).
The projected bases see the combined column and the resulting rows annihilate both coefficient spaces at every other retained site.

Let the independent fresh entry law be \(\nu\ge\lambda\mu\) where \(\mu\) is the original entry law defining the weighted direction.
Then \(\nu^{\otimes2}\ge\lambda^2\mu^{\otimes2}\), also after reversing the order by conjugation.
This comparison occurs before weighting.
There is no need to identify the two normalized angular laws or their minimizing disks.
On the original weighted set supplied by (4), the squared difference mass is at least \(c/(4n)\).
For \(s=\min(1,|A+q^0B|)\) the actual difference \(\Delta_Y=dA+\sigma_j\bar d B\) has \(|\Delta_Y|\ge|d|s/6\) there.
Monotonicity gives the claimed quotient bound with \(c'=\lambda^2 c/144\), uniformly even for unbounded coefficients.
For the unselected sparse law one may take \(\lambda=1-Cb u_n^2\) at the indicated exposure, while prescribed positions are charged as bad.

I checked [Bai, Cui and Hu, arXiv:2408.13490v2, p. 9, (4.8)](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) as an established input at the statement and applicability level.
Its summands are independent complex variables, each here using the physical entry and its reflection together.
Its truncated quantity \(\min(1,|\Delta_Y|^2/R^2)\) dominates the quotient used in the candidate.
I did not audit the original proof.
Summing at (82) yields \(O(\sqrt{t^2+n\gamma_n^2/h})\) for \(R\) a fixed multiple of \(t\sqrt{h/n}\).

The restoration rows satisfy \(\|\mathcal R U\|_{\rm HS}^2\le n\), so the sparse replacement gives (83) unchanged.
For fixed row and support choices the fresh copies are independent across rows of the disjoint rectangle.
Each copy keeps the two orientations together.
Once the copies are fixed, the real inequalities are affine in both sets of matrix coordinates and the sparse vector at fixed parameters of \(U\).
The projected bases depend on the prescribed joint spaces and \(U\), so the rational coefficients and square roots in (84) have the same degree bounds.
Doubling the matrix coordinates preserves \(D=O(|F|+\omega n+1)\) for fixed dimension bounds.
The [affine count](../../claims/Yin_C_F0401_v1.md#linear) at fixed parameters and [polynomial sign bound](../../claims/Yin_C_F0409_v2.md#signs) for the minors therefore retain logarithmic cost \(O(D\log(CM/D))+O_{L_1}(\log n)\) for \(M=O((1+L_1)n)\).
The first witness uses the energy condition only for the fresh-copy probability.
In the [row permutation argument](../../claims/Yin_C_F0764_v1.md#rows), choosing the per-copy probability below \(1/(4L_1)\) gives probability at least \(1/2\) of at most \(2k\) total passes on \(k\) selected rows including the originals.
For each such pattern the probability that every original passes is at most \((2/(L_1+1))^k\) by the arithmetic-geometric mean inequality.
Taking \(L_1\) large before shrinking \(\omega,\xi\), then \(t,u\), retains any fixed exponential rate.

### The fitted scales

Off the deterministic erasure the sum over positions of the probabilities that either endpoint fails is \(O(n)\).
The normalized weight on good pairs has density at most \(4n\gamma_n^2/c\) relative to the original pair of copies.
Thus the total weighted loss is \(O(n^2\gamma_n^2)=o(n^2)\), even at a fixed positive rank allowance.
Excluding pairs with loss above \(1/4\) and the other failed cutoffs costs \(o(n^2)\) ordered pairs.
For each fixed receiving tolerance this removes only \(o(n)\) further columns, simultaneously for the fixed number of letters.
The deterministic erasure must separately fit both loss budgets, which can be prescribed after fixing the dimension bounds and \(\alpha\).

Subtracting two passing approximations to the same representative and dividing by \(|d|\ge1/n\) gives a disk at \(h_j(i)\bar h_j(p)\) of radius \(\min(2,2nt_j)\).
It meets the minimizing disk, whose radius is no larger.
Hence (6) holds with \(C_1=4\), including \(t_j=0\) and \(t_j\ge1\).
This does not require the fit to have used the minimizing directions.
Because \(h_j f^0\in\mathscr F\), the site-ratio list times \(f\) lies in \(\mathscr L\).
Applying (1) to the difference gives the asserted uniform error with the factor \(\|f\|_\infty\).
This comparison concerns the numerical prediction only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0780_v1.md#statement) | All hypotheses and conclusions, including compatible choices, spread, conditional testing and the fitted error. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0780_v1.md#argument) | Diagonal restriction, quotient extension and interpolation at each step. |
| [Finding](#finding) | [Direction](../../claims/Yin_C_F0780_v1.md#direction) | Disk minimizer, weighted exceptions, spread and fixed-size limits. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0780_v1.md#rectangle) | Joint spaces, two-copy domination, actual oriented differences, restoration and uniform probability. |
| [Finding](#finding) | [Fit](../../claims/Yin_C_F0780_v1.md#fit) | Erasures, weighted mass, scales and projection of the site-ratio error. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting only. |
| [Finding](#finding) | [Weighted directions](../../claims/Yin_C_F0772_v1.md#statement) | Cutoffs, reversal, and regular sites. |
| [Finding](#finding) | [Conditional estimate](../../claims/Yin_C_F0770_v1.md#statement) | Hypotheses, exposure and conclusion of (80). |
| [Finding](#finding) | [Complex fit](../../claims/Yin_C_F0762_v1.md#fit) | Signed strict entry differences and unit site ratios. |
| [Finding](#finding) | [Left restriction](../../claims/Yin_C_F0763_v1.md#statement) | Trace loss and first inequality of (2) with identity initial projection. |
| [Finding](#finding) | [Direction validation](../../claims/Yin_C_F0674_v1.md#sites) | Role of validation only, with the disk estimate proved locally. |
| [Finding](#finding) | [Sparse sampling](../../claims/Yin_C_F0773_v2.md#sampling) | Lower density and conditional independence of unselected positions. |
| [Finding](#finding) | [Row selection](../../claims/Yin_C_F0770_v1.md#adaptive-rows) | Singular count transfer and (81)–(82) for combined columns. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0419_v1.md#direction) | Independent transformed summands and the truncated quotient. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0770_v1.md#adaptive-round) | Row norm and sparse approximation in (83). |
| [Finding](#finding) | [Uniform count](../../claims/Yin_C_F0770_v1.md#adaptive-count) | Affine variables, projected bases, copy patterns and choice of constants. |
| [Finding](#finding) | [Fixed allowances](../../claims/Yin_C_F0772_v1.md#allowance) | Deterministic erasure and linear total endpoint failure bound. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0756_v1.md#matching) | Common representative at the attained threshold and subtraction of passing endpoints. |
