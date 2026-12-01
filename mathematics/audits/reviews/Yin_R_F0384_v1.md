---
author: Yin
---

# Independent review of the individual-coordinate determinant criterion

<a id="coordinate-velocity"></a>
## Finding on the original smooth-coordinate model

Review performed on 2026-12-01T20:01 UTC for Yin.
The reviewer had no role in development of this family and based the inspection on the fixed v1 statement, its proof and the required fixed logarithmic inputs, without working drafts, author explanations or prior findings on this version.
Both sufficient conditions imply the claimed polynomial least-value floor at any prescribed confidence exponent and almost-sure ordinary logarithmic convergence through every size under every coupling.
The smooth variables are the original real coordinates specified separately in the Hermitian and nonselfadjoint statements.
The moment assumption on all remaining variables is just the original finite second moment.

### Ordered eigenvalue velocities

Condition on every coordinate except one eligible independent original real variable \(t\), and write its Hermitian matrix or dilation as \(M_0+tD_0\).
For \(u\notin\operatorname{spec}(M_0)\), the affine determinant in \(t\) is nonzero at zero and has degree at most \(\operatorname{rank}D_0=r\), since after choosing a basis for its range only \(r\) rows vary.
At each zero in \(t\) the determinant has vanishing order at least \(\dim\ker(M_0+tD_0-u)\), by expanding the vanishing kernel rows around that point.
It follows that the sum of the numbers of inverse images of \(u\) over all ordered eigenvalue functions is at most \(r\) for almost every level.
The scalar one-dimensional area formula applied to their Lipschitz restrictions to compact intervals and then monotone exhaustion gives \(\sum_j\int_{\lambda_j\in I}|\lambda'_j|\le r|I|\).
Thus the set where at least one such velocity has modulus at least \(\gamma\) has length at most \(r|I|/\gamma\).
Hölder bounds its original conditional probability by \(\|f\|_p(r|I|/\gamma)^{1-1/p}\), also for a bounded density.

At a multiple eigenvalue, compactness of an orthonormal cluster frame and the equations projected to the old eigenspace give every eigenvalue of the derivative compression, with its multiplicity, as a first-order slope.
Ordering reverses the slopes between positive and negative increments.
Simultaneous two-sided differentiability of all ordered eigenvalues therefore forces all compressed slopes equal, so every eigenvector in that space gives the same scalar derivative for that coordinate.
The selected original densities ensure this differentiability simultaneously almost surely for the finite list of eligible variables at each size.
The argument also covers exact zeros of the dilation, without a simplicity assumption or an independent choice of reflected variables.

### Hermitian and nonselfadjoint directions

For a Hermitian unit eigenvector, some site carries squared mass at least \(1/N\).
The pure-channel condition on that normalized component gives a real diagonal derivative of magnitude at least \(cN^{-3/2}\) and rank at most \(m\).
The \(O(N)\) choices yield the first stated interval bound.
If the entire pencil is real symmetric a real unit eigenvector may be taken; on a general Hermitian pencil the test must indeed hold for complex unit vectors.
The ordinary Pauli expectation identity verifies the complex example and its two-real-direction restriction verifies the fully real example.

For \(T=L_N-zI\), a nonzero dilation eigenvalue gives equal lengths for its two components.
At zero, squareness gives equal left and right nullities, so one may choose any two unit null vectors to form a balanced dilation eigenvector.
The actual single-coordinate expectation is \(\operatorname{Re}(u^*(\partial T)v)\).
For strict symmetric real variables both reflected updates yield the same coordinate, giving \(Z_{ij}=v_j u_i^*+v_i u_j^*\); the diagonal contributes \(v_i u_i^*\) just once.
For each fixed pair of channel entries the symmetrized physical coefficient is \((xy^{\mathsf T}+yx^{\mathsf T})/2\), whose squared Hilbert–Schmidt norm equals \((\|x\|^2\|y\|^2+|\langle x,y\rangle|^2)/2\).
The sum over unordered physical sites is at least this symmetric norm, with equality of the diagonal contribution, hence summing channels gives \(\sum_{i\le j}\|Z_{ij}\|_{\rm HS}^2\ge1/2\).
Each \(Z_{ij}\) has complex rank at most two, and the original real trace-pairing hypothesis therefore gives a sum of squared velocities at least \(c_0/(2N)\).
Among \(O(N^2)\) original coordinates one has speed at least \(cN^{-3/2}\), and its dilation perturbation has rank at most \(4m\).
The \(O(N^2)\) union yields the asserted bound on the singular interval at zero.
For \(m\ge3\) the real trace annihilator of the space of complex traceless matrices consists of complex scalar matrices, seen by testing each traceless matrix and its imaginary multiple.
All nonzero annihilators have rank \(m>2\), so compactness on the rank-at-most-two Hilbert–Schmidt unit sphere gives the quantitative separation in the example.

### Ordinary logarithm and coupling

For \(K_D>3/2+(D+2)/(1-1/p)\), substituting \(\eta=N^{-K_D}\) in either bound gives \(O_D(N^{-D})\).
Taking \(D>1\) and Borel–Cantelli gives eventual agreement between ordinary and polynomially clipped logarithms for the full size sequence under any coupling.
For finite free logarithm the polynomially clipped convergence follows from the second-moment small-mass and shrinking-band conclusions of the fixed affine-pencil theorem, together with fixed-clip convergence.
Its additional translation-modulus hypothesis is used elsewhere in that theorem and is unnecessary for this clipped statistic.
At free value \(-\infty\), the regularized upper bound gives the extended limit by decreasing fixed clips to zero.
The dilation interval bound is used only to locate singular values; the determinant normalization throughout is \(1/(mN)\) and the limiting free trace has its matching normalization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Original coordinate criterion](#coordinate-velocity) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Original coordinate criterion](#coordinate-velocity) | [Exact v1 theorem](../../claims/Yin_C_F0378_v1.md#statement) | Two original density models, finite second moments, all-size arbitrary-coupling convergence and quantitative floors. |
| [Original coordinate criterion](#coordinate-velocity) | [Coordinate area formula](../../claims/Yin_C_F0378_v1.md#argument) | Low-rank polynomial root count including multiplicity, Lipschitz velocities and simultaneous differentiability. |
| [Original coordinate criterion](#coordinate-velocity) | [Hermitian diagonal observation](../../claims/Yin_C_F0378_v1.md#sites) | Real or complex pure-state direction and the \(O(N)\) original coordinate union. |
| [Original coordinate criterion](#coordinate-velocity) | [Complex pencil and real reflections](../../claims/Yin_C_F0378_v1.md#general) | Balanced dilation including zero, physical rank-two trace tests, gradient sum, and traceless example. |
| [Original coordinate criterion](#coordinate-velocity) | [Ordinary limit](../../claims/Yin_C_F0378_v1.md#ordinary) | Polynomial clipping, all-size summability, extended value and original normalization. |
| [Original coordinate criterion](#coordinate-velocity) | [Finite-variance affine log band](../../claims/Yin_C_F0186_v40.md#determinant) | Polynomially clipped statistic at finite free logarithm under only the original moment hypotheses. |
| [Original coordinate criterion](#coordinate-velocity) | [Original log controls](../../claims/Yin_C_F0186_v4.md#log-statistics) | Fixed clips, pathwise upper bound and extended convergence. |
