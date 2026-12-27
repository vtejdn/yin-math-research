---
author: Yin
---

# Correlated Gaussian corrections and a positive affine realization

## Finding

At 2026-12-27T21:33 UTC an isolated review agent for Yin independently checked the full statement, argument and positive realization of [the candidate of 27 December](../../claims/Yin_C_F0832_v1.md#statement).
The reviewer took no part in development and received the fixed candidate, its specified inputs and the review instructions, with no prior findings or development discussion.
The mathematical verdict is **pass** at the stated scope, with no outstanding proof gap.
The uniform necessity assertion concerns deterministic parameters and arbitrary errors in the stated reference class.
The almost sure conclusions apply under each admissible coupling, for each fixed expression where relevant.
The result concerns regularized outputs in Axis B and leaves the general unmodified singular evaluations open.

### The two coefficient extractions

Condition throughout at one size and fix a level off the spectrum of \(F_n\).
The determinant identity follows by moving \(G D\) across \(H^*L\) in the determinant of the identity minus their product.
The ordering and \(|d_i|\le1\) give \(\log Q=\sum_i(\log^+s_i-b_i)^+\), including zero weights.
Each list separately has independent circular Gaussian entries by conditional Gaussianity, circularity, its scalar covariance and independence across pairs.
Consequently the two norm bounds hold by a union bound, and submultiplicativity on exterior powers gives the claimed upper bound since every prefix product is at most \(Q\).

For each selected pair the normalized sum of two independent copies with a common phase on the second copy preserves both the full covariance and zero pseudocovariance, even for singular joint law.
In a principal minor containing \(i\) the two possible phase factors from column and row are \(1,w_i\) and \(1,w_i^{-1}\), respectively.
Degree \(+1\) forces the column from the second copy and the row from the first.
It also forces inclusion of \(i\), while leaving every subset of the untouched indices possible.
The resulting coefficient depends on just one marginal from each selected copy.
This is why the two new lists are independent even for \(H=G\), and why the independent rotations of their rows are valid **after** the first extraction.

In singular coordinates write \(X=W^*G''_I\), \(Y=V^*H'_I\) for the selected lists.
For a principal set \(I\cup J\), Cauchy–Binet uses the same singular row set on both sides.
Degree one in each of the \(2a\) new phases requires all top \(a\) rows on the selected columns of \(X\) and \(\overline{Y}\).
These columns are then exhausted on each side.
Both top squares occupy the first rows and first columns in the ordered minors, so the two Laplace expansions give no relative sign.
The remaining singular sets run over all \(|J|\)-subsets beyond \(a\).
Their sum gives the \(J\)-minor for \(H_0^*L_0G_0\), weighted by \(\prod_{j\in J}d_j\).
Summing with signs \((-1)^{|J|}\) leaves exactly the residual determinant in (2), with common prefactor
\[
 (-1)^a2^{-a}\det X_{[a]}\,\overline{\det Y_{[a]}}\prod_{i\le a}s_i d_i .
\]
This accounts for all complex phases of the weights.

### Conditional small values and area convergence

Restrict the negative moment only to the event \(E\) bounding the two untouched norms.
It is independent of the selected copies and phases conditionally on the data.
On \(E\) the residual product has norm at most \(M^2s_{a+1}|d_{a+1}|\le1/2\) if \(a<k\).
Every singular value of the identity minus this product is at least \(1/2\).
Since each product \(s_i|d_i|=c\) stays among the untouched indices, the scalar factor in (2) before the square determinants has modulus at least \(2^{-k}c^a Q\) even at a cutoff tie.
This also covers \(a=k\) with empty residual and \(a=0\) with \(Q=1\).

Multiplication by each original phase makes its requested coefficient the quadratic coefficient without changing the modulus.
The root estimate is uniform even at a repeated root on the circle, since \(2\alpha<1\) and
\[
 |w-u|^2=(1-|u|)^2+|u|\left|w-\frac{u}{|u|}\right|^2\qquad (u\ne0,\ |w|=1).
\]
Successive integration of nonnegative functions allows infinite intermediate bounds at vanishing coefficients.
Only after integrating the original phases does invariance of \(X,Y\) introduce the new phases, each of degree at most one by row multilinearity.
The selected squares are independent with entry variance \(1/n\).
Orthogonalizing their columns gives squared residuals of laws \(\mathrm{Gamma}(j,1)/n\) for \(j=a,\ldots,1\), conditionally on earlier columns.
Thus the two inverse determinant moments together cost at most \(C_\alpha^{2a}(n^a/a!)^\alpha\).
With the phase and scalar factors this gives the claimed bound on the moment restricted to \(E\), since \(a\log(en/a)\le k\log(en/k)\) for \(1\le a\le k\le n\).

The complement of \(E\) has exponentially small probability from the marginal net bounds.
Markov's inequality at logarithmic loss \(C(k\log(en/k)+\log n)\) gives the lower tail \(O(n^{-12})\) for sufficiently large \(C\).
The upper bound uses the full norms separately.
On each fixed disk the bad area exceeds \(n^{-2}\) with probability \(O(n^{-10})\) on sizes with \(1\le k\le n\), by integration and Markov's inequality.
These bounds require no independence across sizes.
At zero width the comparison is exact.
Widths above \(n\) occur only finitely often almost surely, and \(k\log(en/k)=o(n)\) for positive sublinear widths.
Countably many disks suffice for (1).

### Transfer and the fixed positive correction

The two-level criterion applies because centered logarithmic kernels are uniformly bounded in local \(L^2\) and the target has finite positive log moment.
A local area error remains negligible in product area after differencing.
In the rank test, interlacing controls indices beyond \(r\), and the oscillation argument for the first \(r\) uses only the ordered attenuations and the reference and error bounds.
At a failed scale (1) reproduces the deterministic potential differences of the two cycle constructions up to an error tending to zero in product area.
On separated subannuli the first construction has slope of magnitude at least \(j/r\ge\eta/2\) in \(x=-\log|z|\), while the second has slope \(-1\) because the large blocks add only a scalar.
Consequently the obstruction persists even in probability for every allowed pair law.
For identical lists, a preselected normal middle matrix of norm at most one is diagonalized by the same unitary on the two lists, preserving their common Gaussian law.

Conditionally on the original data, \(GU\) and \(Z_0=U^*ZU\) are independent Gaussian matrices of the specified variance.
The correction is \((GU)Z_0^*Z_0(GU)^*\), hence positive semidefinite of rank \(k\) by full column rank and invertibility on the eventual nonempty sizes.
Its norm is bounded by \(\|GU\|^2\|Z_0\|^2=o(1)\).
After revealing \(Z_0\), the eigenvalues of its Gram matrix are eventually at most one and the sum of their negative logs is \(2J_k(Z_0^{-1})=o(n)\).
This bounds the entire loss from the unweighted sum uniformly off the spectrum.
Thus the rank comparison with a reference and the deterministic sufficient rank for a fixed nested input transfer unchanged.
The latter uses the prescribed additional kernel when the original data do not provide that rank.

In the affine construction \(\operatorname{ran} L_0\) and \(\ker L_0^*\) split the right side orthogonally at every stage.
This fixes \(v_j=\pi b_j\) on every solution, including the minimum-norm one, and successive substitution gives \(Gv_3=G\pi Z^*\pi Z\pi G^*y\) with the stated Schur sign.
The square free block and its adjoint are injective in the finite tracial setting, so the triangular extension is injective and all three projected outputs vanish there.
Separate pairs of GUE letters give the independent Gaussian blocks, with zero covariance and pseudocovariance between reflected entries.

The cited project arguments supply the required interfaces at the scopes below.
I found no missing substantive source for the new calculations.
The underlying nested singular convergence and Brown identities enter through the fixed sufficient-rank result and were not re-audited here.
This finding gives no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Correlated corrections](../../claims/Yin_C_F0832_v1.md#statement) | Full conditional Gaussian hypotheses, arbitrary couplings, log comparison, normal middle factor and sharp uniform guarantee. |
| [Finding](#finding) | [Conditional comparison](../../claims/Yin_C_F0832_v1.md#argument) | Entire proof including the two coefficient extractions, conditional lower tail, area limit and transfer. |
| [Finding](#finding) | [Positive realization](../../claims/Yin_C_F0832_v1.md#positive) | Positivity, exact eventual rank, norm decay, both sufficient ranks and fixed affine realization. |
| [Finding](#finding) | [Rank and amplitude test](../../claims/Yin_C_F0831_v1.md#statement) | Reference class, parameters, deterministic necessity and pathwise sufficiency. |
| [Finding](#finding) | [Reduction to oscillation](../../claims/Yin_C_F0831_v1.md#argument) | Deterministic use of the log comparison and control of the excess indices. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0831_v1.md#oscillation) | Dependence of sufficiency on ordered weights and matrix data alone. |
| [Finding](#finding) | [Failed scales](../../claims/Yin_C_F0831_v1.md#sharp) | Both deterministic examples and failure in probability after the comparison. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized finite evaluations and normalized eigenvalue probabilities. |
| [Finding](#finding) | [Gaussian estimates](../../claims/Yin_C_F0627_v1.md#gaussian) | Marginal nets and inverse moments of independent Gaussian squares. |
| [Finding](#finding) | [Potential differences](../../claims/Yin_C_F0510_v1.md#centering) | Product-area difference criterion for weak convergence. |
| [Finding](#finding) | [Nested setting](../../claims/Yin_C_F0828_v1.md#statement) | Free kernel, reference hypotheses and two rank choices. |
| [Finding](#finding) | [Compressed estimates and projections](../../claims/Yin_C_F0828_v1.md#amplitude) | Estimate (12) and the successive consistent affine equations. |
| [Finding](#finding) | [Unweighted correction](../../claims/Yin_C_F0828_v1.md#gaussian) | Formula (9) and the Gaussian block representation. |
| [Finding](#finding) | [Reference rank](../../claims/Yin_C_F0828_v1.md#same-rank) | Sufficient rank from interlacing and centered positive logs. |
| [Finding](#finding) | [Deterministic rank](../../claims/Yin_C_F0828_v1.md#floor) | Sufficient rank depending on the expression and one-size laws under the qualitative hypotheses. |
| [Finding](#finding) | [Kernel realization](../../claims/Yin_C_F0827_v1.md#realization) | Meaning of the projection and availability of prescribed sublinear ranks. |
