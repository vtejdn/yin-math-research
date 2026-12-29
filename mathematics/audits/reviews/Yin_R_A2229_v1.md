---
author: Yin
---

# Independent review of scaling for equal cyclic poles and orders

## Finding

At 2026-12-29T06:01 UTC an isolated agent working for Yin found the full argument of [C2262 v1](../../claims/Yin_C_A2262_v1.md#argument) valid for the stated hypotheses.
The reviewer had no part in proof development and examined the 2026-12-29T05:58 proposal through its initial decision (Git blob eb0865a802c4b2a77856c9932f4218d254792bbb), then the specified inputs and the scope of the A0006 v2 contract.
No proposer discussion, defense or earlier review of this argument was supplied.

On each \(Hy\), the numerator residue at \(\xi\) detects whether the pole has the full multiplicity in \(a\).
Thus (1) requires a nonzero residue somewhere for each numerator and each root, with the witnessing cosets allowed to differ.
Cancelling a common right factor \(g-\xi\) conjugates the pair and preserves this condition at surviving roots because \((g-\eta)R\) is a right ideal.
If the denominator disappears, each ordinary member \(u\) has the form \((1-g)^{-1}((1-g)u)\), so C2255 applies with both subgroups equal to \(H\).

For (3), different \(Hy\) give conjugate subgroups with pairwise trivial intersection, and the labels \(xy\) at fixed \(y\) are distinct modulo \(y^{-1}Hy\) on the right.
The leading coefficient test of C2251 therefore separates the scalar principal parts after partial fractions, order by order.
The surviving Laurent identity holds in the group ring by faithfulness, so the lift needs only invertibility of \(a\) and its conjugates in the new representation.
Modulo each \(z-\xi\), a nonzero \(b_x\) paired with a nonzero \(d^y\) forces \(d_x,b^y\) nonzero, and the converse works if one starts with \(d_x\).
The ratio \(\lambda d_x/b_x\) in the full local ring then gives (4), including the repeated roots.

In (5) freeness of \(R_0\) as a right \(B\)-module preserves injectivity of the second component of the relation map.
The induced quotient has a permutation basis, so lifting that basis extends the old integral basis without requiring an equivariant splitting.
Outside the coset \(H\), malnormality makes each \(g^p\)-orbit of cosets infinite.
The image of a kernel vector for \(e\) must therefore lift from \(1\otimes m\) modulo \(M_j\).
Applying \(e\) forces \(m\in eM_j\), reducing the kernel to the preceding zero kernel.
Since \(M_j\subset eM_{j+1}\), the next cokernel is free on the orbits of the quotient basis.
The union thus has an integral inverse to left \(e\) commuting with the right action.
Its map to \(U\) respects balancing and the defining relations, which suffices for nonvanishing of the product vectors.

Moving \(P\) past \(Q^m\) gives \(Za=\lambda^mYb\).
The two expressions for \(Q\) give
\[
 tZ+CY=\lambda^{1-n}\bigl(\lambda^{-m-1}Zt+YD\bigr),
\]
confirming the exponent \(-n-m\) in (6).
Testing the finitely many residue fields in (7) permits reduction to smaller total degree beyond a finite threshold, with the reversed pair covering the other axis.
Both reductions preserve every preceding layer.
Consequently one zero in the eventual quotient would force zeros at every pair of indices at least as large in each coordinate, contradicting minimality of the layer or nonvanishing in layer zero.

The original \(2n+1\) operations for either diagonal vector use fixed scalar multiples of integral maps.
Selecting quotient coordinates preserves this description, so a single clearing polynomial gives linear degree bounds independently of all recurrence inverses.
The ratio of corresponding nonzero entries is \(\lambda^{n^2}\), excluding a transcendental \(\lambda\).
For each embedding of the resulting number field, specialization respects all coordinate identities by monic reduction in the power basis, including vanishing above the chosen layer.
Only fixed denominators are needed for these identities.

For \(|\rho|>1\) the left Bézout estimate absorbs the term with factor \(|\rho|^{-l}\).
For \(|\rho|<1\) the right estimate after multiplication by \(\rho^l\) leaves factors of magnitudes at most \(|\rho|^m\) on the preceding vector.
Converting the reversed estimate back to \(z\) costs exactly \(|\rho|^n\min(1,|\rho|^{-n})\) in addition to its recurrence constant.
For \(|\rho|=1\) a common smaller polydisk avoids modulus one for all nonconstant ratios on the finitely many branches.
The constant ratios are algebraic by coefficient comparison, including the case of no variables.
The determinant counts each root pair with its local multiplicity, giving an inverse bound of \(O(\delta_l^{-(\deg a)^2})\) which bounded-degree monic division preserves.
After discarding exact collisions, the field norm gives loss \(O(l+1)\) in the logarithm at any one return.
For every fixed \(u\) the sufficiently close returns to each constant occur at most once in \(u\) consecutive degrees.
Their total cost through \(2n\) is \(O(n^2/u)+O_u(n)\), with the first constant independent of \(u\).
Each degree occurs once on the path from the fixed corner, giving \(o(n^2)\) logarithmic cost for both products.
The bounded Vandermonde change and Cauchy estimates at linear degree preserve this order uniformly in the coordinate.
The integer norms therefore preclude a ratio of absolute value \(|\lambda|^{n^2}\) when \(|\lambda|\ne1\).

The cited separation, ordinary case and specialization method supply the stated inputs at the locations below.
No unresolved source dependency was found in these uses.
The review does not reassess the other conclusions of C2251 or C2255, cover unequal pole orders or decide the determinant bounds in A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2262_v1.md#statement) | All stated groups and affiliated units, equal actual cyclic pole orders, arbitrary complex coefficients and the modulus conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2262_v1.md#argument) | Entire proof from cancellation and formal lifting through the integral module, two recurrences, layer estimates and field norms. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Leading coefficient separation for the finite collection of conjugate cyclic subgroups in (3). |
| [Finding](#finding) | [C2255](../../claims/Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | Exclusion for two ordinary affiliated units after all poles cancel. |
| [Finding](#finding) | [C2255 specialization](../../claims/Yin_C_A2255_v1.md#size-estimates-from-pure-powers-and-sparse-sums) | Multiplication matrices, specialization on all branches, sparse near returns and coefficient recovery as adapted to (6). |
