---
author: Yin
---
# Cyclic coordinate maps for the interval construction

## Finding

At 2026-12-30T16:15 UTC an isolated agent for Yin, uninvolved in developing the proof, independently checked the full statement and argument of C2573 v1.
The initial inputs were the mathematical texts identified below, the review requirements and the applicable rules.
The reviewer used no prior findings or development discussion.

The proof establishes all three obstructions for the specified realization of \(X\).
The last corollary about a bounded left inverse retains the preceding injective-target hypothesis, or more generally the vanishing kernel error in (6).
Indeed, for \(X\) of size \(k\), the maps \(F,G\) and the adjoint of \(H\) each have \(k\) input coordinates, so their trace \(2\)-norms are at most \(\sqrt{k}\) times their operator norms.
For singular targets the kernel test is essential even with these bounds.
Taking \(Y=G=0\) and \(F=H=I_k\) makes the first two errors zero and the third \(\sqrt{k}\).

### Construction and exact identities

In C2571 the interval bit comes from the origin lamp of the separate wreath factor.
The two cyclic subgroups are disjoint apart from the identity before the final HNN extension, and base injection preserves this fact.
For the earlier amalgam, the exponent of \(a\) vanishes on the edge group while the map killing the base is injective on the stable-letter subgroup.
Thus \(a u^n a^{-1}\) for \(n\ne0\) is reduced across the amalgam and lies outside \(U\).
Each \(b_i\) takes \(U\) into the free factor complementary to \(U\), and the shift commutes with \(U\).
These checks give exactly the two types of letters used after separating products into gates, also for inverse letters and after any further embedding.

The new graph retains the old input and makes all four added outputs zero, since \(2gp=g+D\).
The multiplier \(2g\) is injective because its two zeros have Haar measure zero.
Consequently the kernel stays trivial and the graph comparison preserves the lower singular counts up to a fixed threshold factor from row scaling.
This only translates the logarithmic parameter in C2571 (1).
The new bit row and its input column still form a distinct pair for \(K\).
Substituting \(L\) cancels the lower block by \(DS=g\) and leaves \(A_0+D(I-K^*K)\) on the upper block by \(gS=D\).
This verifies \(XL=MB\) and the reduction of (3) by the coordinate left inverse.

For each fixed sign, the cosets \(u^l r^{\pm1}U\) are pairwise disjoint as \(l\) varies and miss \(U\).
The two indicated columns therefore force finite Fourier support of \(G_0d_a,G_0d_w\).
In row \(R_c\) of (1), \(B(e_a+e_c)p\) gives \((g-D)p=0\), so the stacked Laurent equations for \(G_0q\) are consistent on an arc of positive measure.
Generic ranks coincide there and hence over \(\mathbb C(z)\).
The support inverse of \(|Y|\) recovers \(I-\pi_{\ker Y}\), so (3) forces \(v=B^{-1}q=H_0 f\) to be cyclic.
Common right cutoffs reduce \(v_w=r(v_c-1)\) to orthogonal bounded columns on \(U,rU\), forcing \(v_c=1\) in conflict with \(v_c=pv_a\).
For a reducing pair, \(XF^*=G^*Y\) and injectivity give the required kernel condition.

### Uniform estimates

For (5), the only noncyclic term in \(Xe\) is \(-dr\), and the output diagonal at \(d\) is \(D\).
The two residuals independently bound the omitted Fourier norms for \(Gd,Fd\) by \(\epsilon\), using the supports of \(Y,Y^*\), respectively.
The retained column \(Q\) has norm at most \(\sqrt m\) by its unit upper bound in trace \(2\)-norm and its at most \(m\) modes.
The two substitutions in the compression cost at most \(m\epsilon\) and \(m\sqrt m\,\epsilon\).
Projecting onto \(U\) leaves at most \(m^3\) frequencies.
Integrating the two cosine terms of frequencies \(2l\pm1\) gives the stated coefficient, whose minimum modulus over \(1\le l\le m^3+1\) gives (5).

For (6), the projection onto deleted input coordinates is dominated by \(\pi_{\ker Y}\).
Trace Cauchy–Schwarz bounds the change in \(HF\) as claimed, and the surviving kernel is the restriction on the active coordinates.
The integer coefficient sum bounds both remaining dimensions and the number of group labels.
On a noncommuting double coset, uniqueness of \(u^i y u^j\) gives the separate squared error bound for each discarded set of modes.
The commuting terms give Laurent equations on each arc, so (7) has bounded dimensions and coefficient sums with the same unknown coefficient vector on both arcs.

Subtracting \(L\xi\) in an augmented minor of order \(d+1\) leaves it unchanged because every such determinant using only columns in the image of \(L\) vanishes.
Grouping frequencies at bounded differences gives the asserted uniform arc estimate even for unbounded exponents.
Collecting equal powers in each minor thus leaves small residuals for one of finitely many integer matrices, allowing a single small correction of \(\gamma\).
After this correction the residual lies in the column space almost everywhere.
A maximal minor solves for its correction, with no equation left over at full row rank and zero residual at rank zero.
Multiplying any nonzero integral Laurent denominator by a power of \(z\) gives a polynomial of the same modulus on the circle with leading coefficient of modulus at least one.
The circle formula thus gives mean logarithm at least zero and the stated uniform reciprocal estimate.
It applies both to (8) and to the rational solution for \(G'_0q\), whose numerators have uniformly bounded coefficient sums.
For unbounded corrected columns the arc comparison can again be made after a common cyclic cutoff on the right.

The kernel projection fixes \(f-F'_0v\) by the support inverse identity.
This difference is bounded in measure since \(v\) has fixed law and \(F'_0-F_0\) tends to zero in measure.
The summed-trace product estimate also gives \(H_0(F'_0-F_0)\to0\) in measure.
These facts justify both terms of (9) without bounding the inverse of \(Y\).
Subgroup inclusion puts the convergence of \(H_0 f\) to \(v\) in a single algebra, where completeness of measurable columns on the circle forces the same impossible cyclicity.

### Sources and limits

The cited local inputs suffice for these uses.
C448 supplies the interval pattern and dimension comparison without requiring its conditional group construction.
C377 supplies the ordinary normal forms, and C1793 gives the circle formula including roots on the circle.
The review took the earlier example of C2571 as input and checked the effect of the gate choices.
It did not re-audit the upstream construction, external originals or background comparisons.
The conclusion concerns the full displayed system with cyclic coordinate maps.
It gives no conclusion for maps restricted to shrinking singular subspaces or for the integral determinant questions of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2573 statement](../../claims/Yin_C_A2573_v1.md#statement) | All quantifiers, three obstructions and consequences with the kernel condition above. |
| [Finding](#finding) | [C2573 argument](../../claims/Yin_C_A2573_v1.md#argument) | Whole proof, including the gate choice, constants, both arc systems and varying rectangular targets. |
| [Finding](#finding) | [C2571 statement](../../claims/Yin_C_A2571_v1.md#statement) | First power in (1), group, injectivity and tail. |
| [Finding](#finding) | [C2571 argument](../../claims/Yin_C_A2571_v1.md#argument) | Letters, interval realization, transfer through (8) and preservation under embedding. |
| [Finding](#finding) | [C448 dimension comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Graph lifting and summed trace. |
| [Finding](#finding) | [C448 interval](../../claims/Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) | Role of the interval bit in (6). |
| [Finding](#finding) | [C1793 circle formula](../../claims/Yin_C_A1793_v1.md#controlling-the-logarithmic-derivative) | Leading coefficient estimate for integral Laurent minors. |
| [Finding](#finding) | [C377 HNN reductions](../../claims/Yin_C_A0377_v3.md#matching-both-possible-britton-pinches) | Base injection and orientations of the conjugator. |
| [Finding](#finding) | [C377 normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam and HNN reduced words only. |
| [Finding](#finding) | [C373 subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inverses and distribution functions in overgroups. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and scope of the integral questions only. |
