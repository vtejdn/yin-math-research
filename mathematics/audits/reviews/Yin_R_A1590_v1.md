---
author: Yin
---
# The random support basis and the omitted-zero logarithm

## Finding

At 2026-12-24T10:17 UTC I independently checked the full [C1630 proposal](../../claims/Yin_C_A1630_v1.md#decision-initial) dated 2026-12-24T10:15 UTC.
I was an isolated reviewing agent with no role in developing the proof.
I read the fixed submission and the invoked portions of C1414 and C1311 without proposer discussion, defenses or prior findings on this submission.
The statement and proof pass, with the coefficient sum understood as the total absolute coefficient sum used in [C1414](../../claims/Yin_C_A1414_v1.md#tests-for-torsion-free-groups).
This review covers the claim alone.

### The two cuts and completeness

The joint law of the operator entries and labels supplies the translation space for C1414.
Exchanging the two indices in the expected sum of squared entries by translation gives equal traces for the initial and final projections of a covariant partial isometry, including rectangular ones.
Zero expected diagonal sum for a projection forces every root column to vanish almost surely, hence every column by invariance and countability.
The closed spans are measurable by finite exhaustion.

The reverse kernel residual has coordinate at the site equal to its squared norm and vanishes on the future.
Its normalization to coordinate one gives the exact relation even for an infinite past, since bounded operators preserve convergence of the coordinate expansions.
Conversely this relation pairs to one with the kernel column and to zero with every future kernel column.

For fixed cuts, adjoining \(E\) preserves the closure of the image.
Every kernel vector supported on \(A\cup E\) is orthogonal to \(KF_B\ell^2(I)\), so its coordinates on \(E\) vanish.
The restricted kernel is therefore unchanged, and the difference of the two domain traces is zero.
After conditioning, the two zero sets in (5) are an upper and a lower interval.
The interior of their intersection is covered by countably many open intervals with rational endpoints in the intersection.
Every such interval forces membership in the corresponding null \(E\), and conditional atomlessness discards the endpoints and ties.
This reasoning needs no independence and works in particular for independent uniform labels independent of \(T\).

The two residual families give a single isometry whose range projection has full trace.
Its unitarity proves both completeness assertions and (1), including zero or full support.
Expanding the projected past in this basis excludes all the current and later support residuals by orthogonality.
The reverse inclusion follows from the construction, so applying \(T\) and closing gives (6) without requiring a closed image.

### Interpolation and the singular case

On the past the inverse compression is uniformly bounded along the path.
Differentiating the inverse gives the same uniform control for its derivative, and the derivative of the minimizer lies in the past.
Thus the cross terms vanish and the logarithmic derivative is uniformly bounded.
The normalized images under \(C(t)^{1/2}\) are orthogonal in order and again form a unitary.
Their diagonal sum for \(C(t)^{-1/2}DC(t)^{-1/2}\) gives the claimed derivative after expectation.
Both logarithmic primitives vanish at zero.
The vector \(Cw_x/m_x\) has coordinate one, is supported at and after \(x\), and has inverse image \(w_x/m_x\) orthogonal to the future, proving the reciprocal minimum even for singular \(T\) at positive regularization.
Testing fixed competitors gives convergence to squared distances.
Subtracting both logarithms from a common upper bound permits monotone convergence, and injectivity removes the zero atom in (7).

The first stack has Gram matrix \(V^*(T^*T+K)V\), so kernel zeros are replaced by ones and the other spectral values are unchanged.
Its retained distances give the ratio before taking expectations.
For example, on two sites over the trivial group take \(T=P\) projecting onto the unit vector \((e^{-Z},\sqrt{1-e^{-2Z}})\), where \(Z\ge1\) is finite almost surely with infinite mean.
Take independent uniform labels independent of \(Z\).
With probability one half the first site precedes the second and its two log distances equal \(-Z\).
Both separate integrals diverge while the retained ratio is identically one.

For \(B=TV/s\) and \(Q=F_{S_s}\), the upper spectral space of \(|BQ|\) above \(h>0\) lies in the range of \(Q\).
Each nonzero vector there satisfies \(\|Bv\|=\|BQv\|>h\|v\|\), so the intersection with the spectral space of \(|B|\) on \([0,h]\) is trivial.
The dimension comparison bounds the compressed upper tail by the original one.
Integrating at \(h=e^t\) for \(t\ge0\) bounds the positive logarithm, while deleting predecessors can only increase retained distances.
This gives (3) since sites with \(a_x=s\) contribute zero.
For \(0<z\le1\), subtracting \(\log^+(e^u z)\) from \(u\) gives the truncated loss in (4).
Both sides have the same mass by (1), and monotone convergence with (2) gives the common limit, possibly infinite.
For total absolute coefficient sum \(M>0\), the triangle inequality gives \(\|T\|\le M\) and the limiting loss is \(r(T)\log M-\mathcal P(T)\).
On nonzero integral matrices \(M\ge1\), so bounded size and bounded \(M\) bound the scaling term uniformly.

### Source scope

The two cited arguments supply the stated trace and spectral comparison mechanisms at the required scope.
The interpolation proves the unrestricted distance identity locally, so the finite propagation assumption in the older distance proof is immaterial.
I found no missing substantive source input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1630_v1.md#statement) | Joint invariance, conditional atomlessness, exact relations, both bases, (1)–(4) and the two group-ring tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1630_v1.md#argument) | Both cuts, trace completeness, (6), the positive path, reciprocal minimum, (7), both stacks, truncation and limits. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Expected root trace and intersection dimensions in the covariant algebra, and the normalization convention. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | The low-space comparison for a product with a right projection, specialized to bounded covariant operators. |
