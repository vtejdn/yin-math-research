---
author: Yin
---

# Independent review of determinant growth under a change at one site

## Finding

At 2026-12-16T03:13 UTC I independently checked the complete [candidate of 2026-12-16T03:11 UTC](../../claims/Yin_C_F0520_v1.md#decision-growth-candidate) for Yin.
I worked as a separate Codex reviewer outside proof development and formed my findings from the candidate, its mathematical inputs, the relevant Task scopes and applicable rules.
I received no development dialogue, strategy notes, defenses or prior review findings before that assessment.
I then checked the earlier reviews of the inputs at the scopes identified below.

The proof establishes (1)–(3), including stabilization, the changes of presentation and the stated quantifiers on directions.
The maximum in (2) allows both the Hermitian tuple and the level to vary at each size.
One size threshold works for every polynomial path.

### Finite tests

Only the \(b\) rows at the first site can supply a factor of \(y\) in a determinant term.
Interpolation in \(z\) uses the original polynomial entries before either change of basis and so includes exceptional levels.
On a regular chart each noisy block has no shrunk subspace, and a noiseless strict block is a nonzero scalar.
Planar GUE upper entries preclude the odd obstruction in every noisy block.
For each of the finitely many basis levels the block conclusions hold on a common event, giving invertible witnesses in every sufficiently large dimension.
Placing a witness after a test of size \(m\) preserves the first site and multiplies the test by a nonzero constant at every size \(n\) with \(n-m\) large enough.
Taking a maximum of these thresholds gives stabilization.
Nonzero factors depending on size preserve each such span, and two finite bases control each other by fixed constants.

For a regular basis test, choosing the rows from the perturbation and expanding along them uses only minors of its first-site block.
The complementary determinants and the two basis factors are fixed for this test.
Evaluation on each separating set defines a norm on the corresponding product span, so it controls evaluation of all these minors at the test level.
By singular value decomposition the largest exterior norm over all orders is the product of the singular values above one, with the empty product allowed.
This gives the upper estimate on multiplying the block bounds.
If every block is noiseless, all tests are constant in \(y\) and the empty sum is zero.

### One exceptional diagonal

Failure of a uniform reverse bound would give one deterministic sequence with gap above \(n^3\).
In each color the normalized diagonal truncation average is at most \(1/n\), regardless of the inserted value, and the raw Gaussian upper tail satisfies (L-off).
With raw independent copies \(\xi,\xi'\), the left side of the column test is
\[
 \frac{n-1}{n}\mathbb E\!\left[|\xi-\xi'|^2
       \mathbf 1_{\{|\xi-\xi'|\le\sqrt{n/d_n}\}}\right]\longrightarrow 2 .
\]
The choice \(d_n=\lceil\log^2 n\rceil\) eventually exceeds every fixed multiple of \(\log n\) and is at most \(n\).
The full active set gives both joint ranks by strict expansion and duality, including order one by activity.
Every strict upper has two independent real coordinates of standard deviation \((2n)^{-1/2}\).
The Gaussian example applies with weight one, radius \((2n)^{-1/2}n^{-4}\) and \(a_n=O(\log n)=o(n/\log n)\).

Thus (5) applies to all the noisy blocks on a common event for this one sequence.
Only site one can contribute to the sum of diagonal terms.
On a common regular sheet with triangularizing bases \(U,V\), division by \(n\) leaves the inverse basis correction \(-\log|\det U|-\log|\det V|\).
Each noisy block contributes \(q_\alpha l_\alpha\) after subtraction of its diagonal term divided by \(n\), and each noiseless block contributes the log modulus of its drift.
These functions are finite almost everywhere on the disk, and the error tends to zero in local \(L^1\), hence in area measure on the disk.
This argument uses no simultaneous fixed-law event over a continuum of levels.

Separating real vectors exist because a polynomial vanishing on \(\mathbb R^g\) is zero and the span has finite dimension.
For the unperturbed tuple the probability of any entry exceeding \(n^3\) in modulus is \(O(n^{-5})\) by the normalized second moments.
Eventually at the fixed vectors every matrix entry is \(O(n^3)\) uniformly on the disk, giving the elementary determinant bound \((bn)!(C n^3)^{bn}\).
The fixed evaluation map has a bounded left inverse, so the same bound up to a constant controls the basis coefficients, independently of the inserted values.
Consequently the normalized difference in the candidate is at most \(-n^2+O(\log n)\) throughout the disk.
This contradicts convergence in measure to a finite function on a set of positive area.
In particular (1) needs no uniform probability estimate over choices of \(y\).

### Degrees and directions

Subtracting the real shift at \(y(0)\) from an invertible test tuple leaves a Hermitian tuple and ensures some substituted polynomial is nonzero.
The maximal degree of a linear span equals the maximum among its generators.
In each block a nonzero highest coefficient of a minor survives at some separating point, and all entries of the exterior matrices are minors.
The logarithm of the largest exterior norm over the finite tests and orders therefore has the maximal degree as its coefficient of \(\log t\), even for constant paths by the empty minor.
Summing and applying (1) proves (2).
On rays every nonzero minor has degree its order, so vanishing of the sum forces each rank to vanish.
Conversely, vanishing of all the indicated noise combinations leaves the diagonal blocks unchanged for every Hermitian \(H\), and polynomiality extends determinant equality to exceptional levels.

Tight-space reduction covers numerical nonshrunk pencils.
For rational numerators an invertible denominator evaluation gives a nonzero leading coefficient in the level, hence the required algebraic flag.
The word-chain pivot has polynomial inverse and determinant one, also allowing the affine case without auxiliary channels.
At each fixed shift the scalar theorem excludes shrinkage for a nonconstant polynomial, including at its constant term.
If the free translation identity fails, substitution of \(t h\) gives a positive top degree \(d\) with nonzero scalar free coefficient \(Q\).
At zero shift the finite free log and the scalar limsup for nonconstant \(Q\) supply arbitrarily large invertible Hermitian evaluations in the enlarged list of letters.
A nonzero constant coefficient already has that property.
Then \(\det Q(X,H)\) is the coefficient of \(t^{dn}\) independently of the prescribed level, contradicting invariance even if only large dimensions are tested.
The free identity itself implies invariance by evaluation.

### Sources and limits

I checked the input coverage for [strict flags and duality](Yin_R_F0428_v1.md#finding), [generic numerator invertibility](Yin_R_F0422_v6.md#finding), [diagonal asymptotics](Yin_R_F0522_v1.md#finding) and [Gaussian directions](Yin_R_F0519_v1.md#finding).
I also checked the [fixed-law result](Yin_R_F0395_v2.md#finding), [scalar theorem and word chains](Yin_R_F0389_v15.md#all-affine-scalar-contracts) and [polynomial realization](Yin_R_F0398_v1.md#finding).
The new argument uses these project results at their stated scopes and elementary finite-dimensional estimates.
I found no unresolved source or applicability issue in these uses.
I did not repeat the underlying source audits or assess completion of either exploratory Task.
The scalar conclusion identifies the zero directions for growth on rays and supplies no general convergence criterion for arbitrary input laws.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Determinant family](../../claims/Yin_C_F0520_v1.md#statement) | All hypotheses, stabilization, uniform comparison, changes of presentation, path degrees and ranks. |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_F0520_v1.md#upper) | Complete argument beginning with regular interpolation, direct sums and minor estimates. |
| [Finding](#finding) | [Invariant directions](../../claims/Yin_C_F0520_v1.md#invisible) | All dimensions versus large dimensions, arbitrary Hermitian increments, scalar fixed and varying shifts. |
| [Finding](#finding) | [One exceptional site](../../claims/Yin_C_F0520_v1.md#lower) | All law tests, block factorization, convergence in measure, coefficient bound and contradiction. |
| [Finding](#finding) | [Degrees and free identities](../../claims/Yin_C_F0520_v1.md#degree) | Nonzero substitution, exterior powers, both invariance implications and the scalar leading coefficient. |
| [Finding](#finding) | [Strict flag](../../claims/Yin_C_F0424_v1.md#flag) | Common finite extension, two bases and regular specialization. |
| [Finding](#finding) | [Generic numerator](../../claims/Yin_C_F0418_v6.md#generic) | Injective denominator, finite witness, algebraic flag and basis factor. |
| [Finding](#finding) | [Diagonal formula](../../claims/Yin_C_F0518_v1.md#strict) | Numerical and algebraic cases, product span, scale and normalization in (5). |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0385_v15.md#linearization) | Exact Schur determinant and nonshrunk fixed-shift pencil. |
| [Finding](#finding) | [Scalar scope](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Prescribed levels for nonconstant scalar polynomials. |
| [Finding](#finding) | [Planar scope](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Variable-level potential for the scalar case. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0385_v17.md#statement) | Finite logarithm and eventual GUE invertibility without a parity restriction. |
| [Finding](#finding) | [Gaussian coordinates](../../claims/Yin_C_F0515_v1.md#examples) | Independent directions and normalized concentration radius. |
| [Finding](#finding) | [Column test](../../claims/Yin_C_F0518_v1.md#statement) | Both kernel tests and truncated differences in every column. |
| [Finding](#finding) | [Strict duality](../../claims/Yin_C_F0424_v1.md#pairs) | Joint noise ranks for all active letters. |
| [Finding](#finding) | [Scalar theorem](../../claims/Yin_C_F0385_v15.md#scalar) | Free finiteness and arbitrarily large witnesses for the leading polynomial. |
| [Finding](#finding) | [Polynomial realization](../../claims/Yin_C_F0394_v1.md#planar) | Polynomial inverse for the denominator in the variable-level construction. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, (L-off) and uncentered (D-trunc) for the auxiliary test. |
