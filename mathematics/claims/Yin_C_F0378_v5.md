---
author: Yin
---

# Eigenvalue separation for homogeneous nonnormal Wigner polynomials

<a id="statement"></a>
## Polynomial separation from a prescribed nonzero point

Take the original real or complex Hermitian [Wigner inputs of F0014](../tasks/Yin_T_F0014_v1.md#contract) with fixed finite second moments, and any fixed square matrix-valued polynomial \(P\) of fixed channel size.
Suppose \(P\) is homogeneous of positive total degree \(d\) under simultaneous real scaling of the colors in a selected group.
For each selected color suppose its raw upper law has an \(L^p\) density on a real line through the origin or on the complex plane, and its raw real diagonal is identically zero or has an \(L^p\) density, all for a common \(p>1\) including infinity.
The other colors may have any permitted original laws.
For every fixed \(z\ne0\) and \(D>0\) there is a fixed \(K_D<\infty\) such that
\[
  \Pr\{\operatorname{dist}(z,\operatorname{spec}P(W_N))\le N^{-K_D}\}
            =O_D(N^{-D}).
\]
In fact the same bound holds for the strip of this width in the direction \(z/|z|\) about the real projection of \(z\).
This concerns eigenvalue distances of the physical polynomial; it does not assert a singular-value floor for general nonnormal \(P\).

In the shared product \(P=(2+X)(XY+YX+ZYZ)\), take just \(Y\) as the selected color.
At each prescribed nonreal \(z\), with arbitrary original finite-variance \(X,Z\), the ordinary normalized logarithm converges to the free potential along a deterministic dyadic subsequence almost surely under every coupling, and its full-sequence almost-sure limsup equals the free potential.
The pure sign middle law in the [critical atomic problem](Yin_C_F0373_v13.md#statement) is outside the present density hypothesis.

<a id="argument"></a>
## Local branches at actual draws

Condition on all colors outside the selected group.
Parametrize each upper coordinate in a real line law by its one real scalar, and each planar coordinate by its real and imaginary parts; conjugate reflection is built into these variables.
Exclude identically zero diagonal coordinates.
The remaining raw vector \(x\) has a Lebesgue density in its real parameter space, since different original coordinates are independent and each planar pair has a joint density.
There are \(O(N^2)\) real parameters.

Away from an exceptional real algebraic set of Lebesgue measure zero the distinct complex eigenvalues are locally analytic functions of these parameters, possibly with constant algebraic multiplicities exceeding one.
Indeed reduce the characteristic polynomial to its square-free part over the field of complex rational functions in the *real* parameters.
Remove the zeros of its discriminant, the denominators and the exceptional leading coefficients in the factorization relating it to the full characteristic polynomial; if only one distinct root occurs its discriminant is one.
These finitely many nonzero polynomials have a common exceptional union of real measure zero (a nonzero complex polynomial cannot vanish on an open set of real points).
At the remaining parameters the complex implicit function theorem supplies the local distinct roots.
This permits structurally repeated eigenvalues and defective matrices without differentiating singular vectors.

For such a branch \(\lambda(x)\) set \(v(x)=\operatorname{Re}(e^{-i\phi}\lambda(x))\), \(e^{i\phi}=z/|z|\).
Along a positive scalar dilation of all the selected real parameters, the *whole* polynomial matrix is multiplied by the \(d\)-th power of that scalar.
Local separation of distinct roots and continuity thus give \(\sum_a x_a\partial_a v=d v\) also for a branch of structural multiplicity.
When \(|v-|z||\le\eta\le |z|/2\), the right side is bounded away from zero in modulus.
Given a prescribed failure order, the raw-magnitude guard \(\max_a |x_a|\le N^M\) has complement \(O_D(N^{-D})\) for \(M\) sufficiently large by the union bound and the original second moments.
It follows that \(|\partial_a v|\ge c N^{-M-2}=\gamma\) for some coordinate at every such good draw.

<a id="fiber"></a>
## Counting projected roots on a real coordinate fiber

Fix every parameter but one, denoted \(t\), and write \(T(t)=P(W_N)\), of size \(n=mN\).
For a planar variable hold its other component fixed for this deterministic calculation.
The polynomial matrix
\[
   \mathcal L(t)=\tfrac12\big(e^{-i\phi}T(t)\otimes I_n+
                        e^{i\phi} I_n\otimes\overline{T(t)}\big)
\]
has degree at most the fixed polynomial degree \(k\) in the real variable \(t\).
The bar conjugates the polynomial coefficients on this real fiber.
For every eigenvalue of \(T(t)\), its real projection \(v\) is an eigenvalue of \(\mathcal L(t)\), by triangularizing \(T(t)\) and its conjugate separately.
Hence for every real level \(u\) outside the finite spectrum of \(\mathcal L(0)\), the admissible real values of \(t\) are roots of the nonzero polynomial \(\det(\mathcal L(t)-u I)\) of degree at most \(k n^2\).
At each such \(t\) there are at most \(n\) physical branches, giving the rough inverse-image bound \(k n^3\) for almost every level.
This costs only a polynomial in the physical size.

For almost every setting of the remaining parameters, the preceding generic branch argument fails on at most finitely many points of this fiber, by Fubini and polynomiality.
On each interval left after their removal the distinct roots can be continued as analytic branches: compact subintervals have no collisions and the interval has no monodromy.
For each branch its real projection is Lipschitz on each compact subinterval.
The one-dimensional area formula on those subintervals, followed by exhaustion, bounds the total integral of the absolute derivative over all branches with \(v\in[|z|-\eta,|z|+\eta]\) by \(2kn^3\eta\).
Thus the length of the set where some such branch also has \(|\partial_t v|\ge\gamma\) is bounded by \(2kn^3\eta/\gamma\).
Branches constant in this projection have zero derivative and present no exception.

For a real draw apply Holder's inequality with its actual \(L^p\) density.
For a planar draw integrate the length bound over the other component inside \([-N^M,N^M]\) and then apply Holder to the resulting area with the original joint planar density.
Condition on all other original entries, not on the raw magnitude guard, the selected branch, or a favorable parameter value.
Sum over the \(O(N^2)\) coordinate choices.
The exceptional algebraic sets have zero original conditional probability.
The total strip probability is at most \(O_D(N^{-D})+C N^2(C N^{M+3}\eta/\gamma)^{1-1/p}\).
Taking \(\eta=N^{-K_D}\) with a sufficiently large fixed \(K_D\) proves the bound.

<a id="product"></a>
## The ordinary logarithm of the shared product

This \(P\) is homogeneous of degree one in \(Y\), even though all three occurrences involve the same matrix.
For \(h=|\operatorname{Im}z|/4\) the [unconditional fixed-strip count](Yin_C_F0365_v1.md#statement) gives deterministic dyadic dimensions along which the number of roots with \(|\operatorname{Im}\lambda|\ge h\), times \((\log N)/N\), tends to zero in probability.
No smoothness of any color is needed for this counting assertion.
Almost surely eventually under every coupling all eigenvalue distances to \(z\) exceed \(N^{-K_D}\) by the new bound with \(D>1\).
Consequently the normalized sum of the negative logarithms for the roots outside the real strip is at most \(K_D\log N\) times their normalized count on the good event, and tends to zero in probability along the chosen dimensions.
To pass to the ordinary log one can take a fixed lower clip below \(\min(1,|\operatorname{Im}z|/2)\).
Roots in the real strip are unaffected, and the difference for the other roots has just been bounded.
The [weak eigenvalue convergence for the free positive first factor](Yin_C_F0358_v1.md#free-inertia) and the [positive-log tail control](Yin_C_F0186_v4.md#positive-tail) give convergence of the fixed-clip integrals to the free logarithmic potential.
Indeed the limiting Brown measure is real-supported and its potential at this nonreal point equals the log for the selfadjoint sandwich.
The same clipped-log and upper-bound passage is used in the [original strip proof](Yin_C_F0365_v1.md#dilation).
Choose a further deterministic dyadic subsequence with summable marginal deviations and use the original regularized pathwise upper bound for the full limsup.
This proves the assertion under every coupling of the original inputs without using a total-variation bound for dilations of the middle law.

## Current assessment
[Selected decision](#decision-projected-euler-reviewed)

## Assessment history

### Decision projected-euler-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:51 |
| status | open |
| reason | Euler scaling of nonnormal eigenvalue branches and a tensor-sum level count bound the chance that a true eigenvalue approaches the prescribed nonzero point. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Physical eigenvalue separation](#statement) | A homogeneous group with real or planar densities, arbitrary finite-variance background, and a shared-product ordinary consequence at nonreal points. |
| argument | [Generic projected branches](#argument) | Conditioning, structural eigenvalue multiplicities, simultaneous radial scaling and a detectable real coordinate. |
| support | [One real-coordinate fiber](#fiber) | A polynomial tensor-sum level count, locally analytic branches, real and joint planar measures. |
| support | [Ordinary product log](#product) | The actual middle-color scaling, existing strip count, fixed clipping and every-coupling limsup. |

### Decision projected-euler-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:02 |
| status | proved |
| reason | Homogeneous eigenvalue branches have detectable real-projection velocities. The tensor-sum level count gives a summable physical spectral strip estimate and the claimed shared-product consequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Nonnormal eigenvalue strip and product log](#statement) | Homogeneous smooth colors, nonzero fixed projection level, true eigenvalues with arbitrary rough background and the nonreal ordinary log of the specified shared product. |
| argument | [Generic branch velocities](#argument) | Whole input conditioning, structural multiplicities, simultaneous scaling and original coordinates. |
| support | [Real fiber count](#fiber) | Tensor sum and conjugate, one-dimensional area formula, joint planar density and the polynomial failure bound. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0384_v5.md#nonnormal-projection-whole-proof) | Distinction between physical eigenvalue distance and singular values, and use of the unconditional nonreal-root count. |
