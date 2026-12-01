---
author: Yin
---

# Eigenvalue strips for a nonnormal homogeneous group of original Wigner coordinates

<a id="nonnormal-projection-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T20:54 UTC a separately assigned reviewer for Yin checked the [fixed fifth version](../../claims/Yin_C_F0378_v5.md#statement).
I did not develop or receive the new nonnormal eigenvalue-variation argument, and used its fixed text and necessary fixed dependencies without consulting working material or author explanations.
I find the stated eigenvalue-strip bound for a prescribed nonzero point and the resulting shared-product ordinary limsup under a smooth middle law supported.
The strip separates *eigenvalues* of the actual nonnormal physical matrix and yields no singular-value floor for an arbitrary such polynomial.

### Analytic branches, scale variation and the real parameter fiber

Fix every unselected color, including arbitrary atomic configurations if applicable.
The selected independent real line variables are represented by their one raw scalar and the selected planes by their actual two real components; conjugate reflection is built into these real parameters.
Deterministic zero diagonals introduce no variable or density requirement.
Inside an individual planar pair dependence is allowed, but the joint distribution of the whole selected vector is absolutely continuous in this product parameter space.

The characteristic polynomial is monic in its eigenvalue and polynomial in real parameter variables with complex coefficients.
Over their rational-function field take the square-free part, retaining the nonzero generic discriminant and the finitely many denominator and leading-factor exclusions needed to preserve its specialization as the set of distinct full characteristic roots.
Nonzero complex polynomial conditions have null zero sets in this real space.
Away from this exceptional union each distinct root has a local analytic branch by the implicit function theorem, even if its multiplicity in the original polynomial is constant greater than one or the original matrix is defective.
The derivative used is that of the distinct root, not an eigenvector formula.
For a small real dilation of all selected coordinates the complete physical matrix changes by the scalar power \(t^d\), so continuation uniquely identifies each nearby branch with the corresponding dilated root.
Its real projection in the direction \(z/|z|\) obeys \(\sum x_a\partial_a v=d v\).
In the prescribed narrow strip this is bounded away from zero since \(z\ne0\).
On the raw magnitude guard, at least one of the \(O(N^2)\) original real coordinate derivatives has magnitude \(\ge cN^{-M-2}\).
Choosing \(M\) sufficiently large gives \(O_D(N^{-D})\) failure for the guard by the finite second moments, without conditioning any subsequent density on guard success.

Holding all other real parameters fixed, triangularize \(T(t)\) and its complex conjugate separately.
The spectrum of the stated tensor sum contains every true real projection \(v\), irrespective of eigenvalue normality or repetitions.
At any real level \(u\) outside the finite spectrum of its evaluation at \(t=0\) the determinant of that tensor sum minus \(uI\) is a nonzero polynomial in \(t\), of degree at most \(k(mN)^2\).
A qualifying \(t\) can be counted by at most \(mN\) physical branches, giving the rough \(k(mN)^3\) inverse-image bound for almost every level on this fiber.
For almost all settings of the other parameters, the generic algebraic exceptions are finite on the line unless empty.
On every resulting open interval, distinct roots continue analytically along each real interval and are Lipschitz on compact subintervals; no branch monodromy is required there.
The one-dimensional area formula, summed over these branches and exhausted over the intervals, bounds the integral of the absolute derivative while its projected value is inside the strip.
The inverse-image bound gives length \(O(k(mN)^3\eta/\gamma)\) where some such branch also has derivative at least \(\gamma\).
Branches with constant projection have no effect on this derivative calculation.

For a real law ordinary Holder integration uses this length and its original \(L^p\) density.
For a planar variable the fiber fixes the other real component only for the deterministic length estimate; unrestricted Lebesgue integration over that component inside its raw guard gives an area at most \(2N^M\) times the same length.
Applying Holder to this area with the original joint planar density is valid even when the conditional one-dimensional distributions have no uniform \(L^p\) bound.
All other *original entries* are frozen under their true independent law.
Summing the coordinate alternatives and taking \(K_D\) sufficiently large makes the polynomial prefactor times \((N^{-K_D})^{1-1/p}\) smaller than the required order, also for \(p=\infty\).
The closed disk event is contained in the directional strip event.

### Returning from eigenvalue counts to the ordinary log

For \(P=(2+X)(XY+YX+ZYZ)\) every term contains exactly one occurrence of the whole middle color \(Y\), no matter how many locations in the formula may share the same actual entries.
Thus the above degree is one in that selected color.
The existing [unconditional fixed-strip count](../../claims/Yin_C_F0365_v1.md#statement) holds for the original finite-variance Hermitian marginals including arbitrary \(X,Z\); its count uses algebraic multiplicity and has \((\log N)k_N(h)/N\to0\) in probability on deterministic dyadics, without middle smoothness.
For \(h=|\Im z|/4\) the eigenvalues inside the central strip are at distance at least \(3|\Im z|/4\) from \(z\).
On the good actual-eigenvalue floor every remaining eigenvalue has negative log-distance at most \(K_D\log N\).
Their entire normalized cost tends to zero in probability on those sizes by the fixed count.
A fixed lower clip below \(\min(1,|\Im z|/2)\) thus differs negligibly from the ordinary eigenvalue log there.
This argument uses \(\log|\det(P-z)|=\sum_\lambda\log|\lambda-z|\) with multiplicity; it never replaces the nonnormal least singular value by the distance to the finite spectrum.

The first free factor \(2+s_x\) is positive and injective; the prior [weak shared-product law](../../claims/Yin_C_F0358_v1.md#free-inertia) identifies the real-supported limiting Brown measure with the spectral law of the selfadjoint sandwich.
At the prescribed nonreal point the fixed lower clip is inactive on this limiting real support.
Weak eigenvalue convergence followed by the [positive-log tail control](../../claims/Yin_C_F0186_v4.md#positive-tail) gives the finite free potential for the clipped true integrals.
Select a further deterministic dyadic subsequence with summable original marginal deviations, apply Borel--Cantelli in each coupling and use the all-size pathwise regularized upper bound for the full limsup.
This proves the asserted ordinary limsup for the smooth selected \(Y\).
It does not include the pure-sign critical middle color or assert full-size convergence in the smooth case.
I reused the fixed strip, weak and positive-tail results at their accepted scope, without a new full source audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#nonnormal-projection-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#nonnormal-projection-whole-proof) | [Eigenvalue separation](../../claims/Yin_C_F0378_v5.md#statement) | Fixed group degree, original line/plane densities, arbitrary background, any nonzero prescribed point and exact probability order. |
| [Whole-proof finding](#nonnormal-projection-whole-proof) | [Actual eigenvalue branches](../../claims/Yin_C_F0378_v5.md#argument) | Structural multiplicities, exceptional sets, Euler identity and a real detectable derivative. |
| [Whole-proof finding](#nonnormal-projection-whole-proof) | [Fiber count](../../claims/Yin_C_F0378_v5.md#fiber) | Tensor-sum spectrum, polynomial degree, branch counting, area formula and integration of the genuine joint planar source. |
| [Whole-proof finding](#nonnormal-projection-whole-proof) | [Shared-product lower log](../../claims/Yin_C_F0378_v5.md#product) | Homogeneity in actual \(Y\), unconditional root count, fixed clipping and coupling-specific limsup. |
| [Whole-proof finding](#nonnormal-projection-whole-proof) | [Unconditional count](../../claims/Yin_C_F0365_v1.md#statement) | Arbitrary fixed finite-variance Hermitian inputs and a deterministic dyadic subsequence with a logarithmically weighted strip count. |
| [Whole-proof finding](#nonnormal-projection-whole-proof) | [Weak shared-product limit](../../claims/Yin_C_F0358_v1.md#free-inertia) | Real limiting support, positive injective free first factor and the nonreal potential. |
| [Whole-proof finding](#nonnormal-projection-whole-proof) | [Positive tails](../../claims/Yin_C_F0186_v4.md#positive-tail) | Removing the upper cutoff for the normalized eigenvalue potential. |
