---
author: Yin
---

# Independent review of colored paths and determinants of polynomials of a linear form

## Finding

At 2026-12-15T22:30 UTC I independently reviewed the full statement and proof of the [F0465 v1 candidate of 2026-12-15T22:27 UTC](../../claims/Yin_C_F0465_v1.md#decision-paths-candidate) for Yin.
I worked in an isolated Codex context outside proof development and received no development dialogue, strategy notes or proposer defenses.
I formed my initial findings from the candidate, the two Task scopes, applicable rules and necessary mathematical inputs before consulting earlier reviews of those inputs.

The proof establishes the spectral sets, both simultaneous counterexamples, the universal classification under (1), the exact criteria without (1) off the attainable set and the stated matrix reduction.
The classification concerns guarantees over the indicated triangular laws for fixed coefficients and level.
It leaves individual laws at attainable levels unrestricted by the negative examples.
For instance the [GUE theorem](../../claims/Yin_C_F0186_v3.md#statement) gives almost-sure convergence for \(X=x_1,\ q(t)=t,\ z=0\) although \(0\in E\).
This is an intermediate finding for F0013 and F0014.

### Paths and the two arrays

Taking a unit eigenvector works even for a nonnormal sum and puts its eigenvalue in \(E\).
One vertex and a single weighted edge cover the center and every displacement parallel to a coefficient, with either sign.
Otherwise all squared ratios have nonzero argument modulo \(2\pi\), and at least two phases differ because two coefficient directions differ modulo \(\pi\).
The two off-diagonal factors in elimination are both \(-c_j s\), so their product gives precisely (5) after normalization.
Every \(\alpha>0\) is available.
The first zero pivot ends a singular path, and any nonzero pivot at a prescribed phase allows that final step.

Under avoidance, for every reachable \(\theta\in(-q',p)\) the direction \(\phi_j-\theta-\pi\) belongs to \((-\pi,\pi)\).
The ray starting at one cannot pass through zero, and its continuous argument approaches that direction.
Crossing either boundary at finite parameter would attain a prescribed phase, even if the other boundary lies outside the principal argument interval.
Taking the limiting directions for the largest phase near the lower angle extremum and the smallest phase near the upper extremum gives both inequalities for \(r_{l+1},s_{l+1}\).
Neither extremum needs to be attained.
The angular width \(r_l+s_l\) grows by at least \(2\pi-p-q'>0\) per step while bounded by \(p+q'\), a contradiction.

Triangularization transfers the attained eigenvalue to \(q(X)\).
For each listed level choose one realizing path.
The polynomial \(q(X)-z\) is nonconstant by its pure degree-\(k\) word in any active color, so its free logarithm is finite.
For the density alternative one can also realize \(X=tI\) by scalar Hermitian inputs with \(t\in E\) avoiding the finitely many roots, at every size.
The [tree result](../../claims/Yin_C_F0464_v1.md#statement) thus supplies both arrays with the claimed entry bounds.
Its summable errors give one event per coupling for the countable list, with eventual indices allowed to depend on the member.
Both parities inherit the failure, and the perturbed roots have the asserted positive moment limits.

### Outside the image

Noncollinearity would give \(q(E)=\mathbb C\).
In the remaining case \(X_n-bI\) and \(x-b\) are normal and supported spectrally on the same line through zero.
The bounded continuous remainder of the log test on \(E\) has limit \(\log|q_k|\) at infinity for leading coefficient \(q_k\).
Weak convergence applies on that closed line, for instance by projecting onto it.
For \((X_n-bI)/a\) with \(a=(\sum |c_j|^2)^{1/2}>0\), the positive singular log comparison (9) of F0398 v2 needs no smoothing.
Normality makes the two shifted positive logs uniformly Lipschitz, so disk convergence recovers the value at zero as used in F0447.
For each color the centered average of independent truncated diagonal squares has fourth moment \(O(n^{-2})\).
Thus (D-trunc) gives almost-sure negligibility in every coupling and also for the fixed linear combination by the triangle inequality.
The bounded continuous change in the log test under scaling is zero at zero, giving a vanishing diagonal term and the claimed comparison after restoring \(a\).

For (6) use the full singular list in (7) of F0398 v2 with the diagonal of \(X_n-bI\) as base and the zero-diagonal part as perturbation.
The cost after division by \(n\) is at most \(\log 2+\log H_n\) before multiplying by \(k\).
Approximating \(U+U^*\) by rank at most \(2j-2\) bounds the next pair of singular values by \(2s_j(U)\), including the last singleton.
The inequality \((1+2t)^2\le5(1+t^2)\) and row orthogonalization give the claimed product bound.
The strict upper rows are independent of each other and of all diagonals, with expected squared norms at most \(a^2\) by centering and independence across colors.
Concavity for \(n\ge p\) bounds \(\mathbb E H_n^p\) uniformly for each fixed \(p>0\).
This yields uniform integrability of every fixed power of the error in (2) without requiring integrable diagonal logs.

### Convergence tests

Since \(R(z)>0\), (2) reduces both probability and pathwise convergence to the corresponding vanishing of \(D_n\).
Summability suffices for every coupling, and independent sizes force failure infinitely often if a threshold sum diverges.
Independence across sites gives the Laplace product, whose deficits are comparable to \(\mathbb E\min(u_{ni},1)\).
This proves (3).
For \(r>0\), the two-sided comparison of log errors uses \((s+t)^r\le\max(1,2^{r-1})(s^r+t^r)\) for \(s,t\ge0\).
Under (3) the sum of small terms tends to zero in probability, and its exponential moment bound gives convergence to zero in every positive finite absolute mean.
For large summands the probability that any other site is large is uniformly \(o(1)\).
Independence therefore gives the lower bound by disjoint single exceedances.
The upper bound uses subadditivity for \(r\le1\) and the count to power \(r-1\) for \(r>1\).
After removing the indicated site the count is independent of its contribution and has bounded exponential moment.

In (7) the factor \(H_n\) is independent of \(J_n\), and \(\mathbb E H_n^{-kr}\ge(\mathbb E H_n)^{-kr}\) stays bounded away from zero.
Convergence of the roots in absolute mean of order \(r\) forces \(J_n\to1\) in probability and a vanishing \(r\)-moment contribution of the roots on \(J_n>2\).
The lower bound transfers this to \(J_n^r\), while on the complement bounded convergence in probability suffices.
Conversely \(\mathbb E J_n^r\to1\) implies \(\mathbb E|J_n^r-1|\to0\), which controls the tail on \(J_n>2\).
The upper bound transfers this control back by independence, and higher moments of \(H_n\) suffice on the complement.
The product of the exponential moments converges to one exactly under (4).

Under (1) Cauchy–Schwarz against the vanishing average exceedance probability yields \(\sum_i\mathbb E(Y_i-1)^+=o(n)\).
Thus \(\mathbb E e^{nD_n}\le e^{o(n)}\) gives summable deviations and by concavity all fixed positive exponential moments tending to one.
A single normalized sign spike of size \(e^n\) costs only \(1/n\) in (D-trunc) and contributes \(1+n^{-1}\log|c_j|\) eventually.

### Matrix reduction and sources

Triangularization by physical coordinates gives diagonal blocks \(F(\lambda)\) with multiplicities, hence the exact ordinary determinant \(\det q_0(X_n)\).
The finite determinant compared with the free one is its absolute \(1/(mn)\)-th root.
At \(x\) every nonzero scalar rational function and its inverse lie in the logarithmic class by factorization and the finite scalar shift logs.
The [affiliated ring and multiplicativity rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) apply in the normalized finite matrix algebra.
Thus the F0463 elimination applies directly for \(q_0\ne0\), since swaps have determinant modulus one and each shear is unitarily conjugate to its inverse.
The trace weight is \(1/m\), including for nonzero constant \(q_0\).
If \(q_0\equiv0\), a polynomial kernel column has at least one injective evaluated entry, and the closure of its range gives a nonzero kernel projection of positive trace.
For nonconstant \(q_0\) the log correction and root exponential test therefore use \(k/m\), and requesting speed \(mb_n\) suffices.

I checked the source interfaces at their recorded scopes, including the affiliated rules used through F0463.
The earlier reviews cover the [tree construction](Yin_R_F0468_v1.md#finding), [scalar finiteness](Yin_R_F0389_v15.md#all-affine-scalar-contracts), [weak limit](Yin_R_F0459_v1.md#finding) with its [separate first-direction input](Yin_R_F0458_v1.md#finding), [line comparison](Yin_R_F0451_v1.md#finding), [singular log bounds](Yin_R_F0402_v2.md#finding) and [field elimination](Yin_R_F0467_v1.md#finding).
I found no unresolved source dependence in the new argument.
I used the established inputs at these scopes without re-auditing their full proof chains or external originals.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exceptional levels](../../claims/Yin_C_F0465_v1.md#statement) | Exact spectral sets, simultaneous negative examples, normalized diagonal bound and universal classification. |
| [Finding](#finding) | [Path proof](../../claims/Yin_C_F0465_v1.md#proof) | Complete argument including pivot recurrence, finite termination, singularity and density alternatives. |
| [Finding](#finding) | [Diagonal tests](../../claims/Yin_C_F0465_v1.md#unbounded) | Corrected log, probability, coupling and moment equivalences, and spike example. |
| [Finding](#finding) | [Matrix version](../../claims/Yin_C_F0465_v1.md#matrix) | Polynomial matrices, shifts, all determinant cases, rates and normalization. |
| [Finding](#finding) | [Line comparison](../../claims/Yin_C_F0465_v1.md#line) | Full pathwise argument, scale change, singular values and independent row moment bounds. |
| [Finding](#finding) | [Convergence modes](../../claims/Yin_C_F0465_v1.md#modes) | Both directions of every test, all positive finite orders and sufficiency of (1). |
| [Finding](#finding) | [Matrix proof](../../claims/Yin_C_F0465_v1.md#reduction) | Finite triangularization, free elimination, polynomial kernel and scalar transfer. |
| [Finding](#finding) | [Tree criterion](../../claims/Yin_C_F0464_v1.md#statement) | Zero-diagonal path witnesses, countable lists, finite invertibility, coupling and moment conclusions. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence, scaling, truncation and cross-size couplings. |
| [Finding](#finding) | [Prescribed levels](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Fixed polynomial and level, determinant conventions, parity and convergence modes. |
| [Finding](#finding) | [Scalar theorem](../../claims/Yin_C_F0385_v15.md#scalar) | Finite free log for every shift of each nonconstant polynomial used. |
| [Finding](#finding) | [Affine limit](../../claims/Yin_C_F0455_v1.md#statement) | Almost-sure weak convergence after scaling and translation in any coupling. |
| [Finding](#finding) | [Collinear comparison](../../claims/Yin_C_F0447_v1.md#proof) | Positive log at zero with the combined diagonal adjustment. |
| [Finding](#finding) | [Positive singular logs](../../claims/Yin_C_F0398_v2.md#proof) | Formula (7) with the full list and the scope of (9) in the line case. |
| [Finding](#finding) | [Rational elimination](../../claims/Yin_C_F0463_v1.md#proof) | Evaluation in the affiliated ring and determinant normalization for nonzero polynomial determinant. |
| [Finding](#finding) | [Affiliated logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, inverses and multiplicativity at the recorded source scope. |
| [Finding](#finding) | [GUE example](../../claims/Yin_C_F0186_v3.md#statement) | Illustrative individual law at an attainable level only. |
