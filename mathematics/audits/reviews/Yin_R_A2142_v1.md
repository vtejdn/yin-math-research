---
author: Yin
---

# Plane nullity bounds and exclusion of four large kernels

## Finding

At 2026-12-28T09:28 UTC I independently reviewed for Yin the complete proposal in [C2177 v1, initial decision](../../claims/Yin_C_A2177_v1.md#decision-initial).
I was a separate agent outside proof development and received the fixed proposal, its required input interfaces and the review instructions.
I read the proposal and the relevant parts of C378 v2 and C1092 v1 without prior findings on the proposal, development dialogue or author defenses.
I find the argument valid for all three statement entries at the declared input scopes.

### Multiplicities

The polar decomposition on affiliated columns gives dimension additivity for the finite maps used here, with a free column of dimension one.
Modulo a linear factor of the leading form, the top multiplier is a unit times the coordinate on its line.
The scalar factor can be cancelled in the polynomial module before repeating the test, including for repeated factors.
Consequently the filtered map is injective, and finite codimension makes the dimension increase exactly the degree of the curve for large filtration indices.
Surjectivity onto the lower cokernel and equality of kernel and cokernel dimensions for the lower square map give (4).

At each point \(yI_p\subseteq J_p\), and the difference of adjacent thresholds is \(h_i\).
Thus the indicated summands have precisely the prescribed jet actions, since \(h_i\le h_0\).
The Chinese remainder decomposition respects both ideals, and counting the indices with \(h_i\ge j\) gives \(m_j\).
The possible constant coefficients form decreasing spaces under truncation.
Their dimensions are the increments because the solutions with zero constant coefficient are the preceding kernel shifted by \(u\).
For fixed finite initial segments with square sum \(S>0\), the least permitted degree divided by \(N\) tends to \(\sqrt S\), while the weighted nullity divided by \(N\) tends to \(S\).
This covers arbitrary finite subsums by enlargement, with zero sums immediate.
The line recurrence recovers every coefficient from the last, and the square-zero origin contributes \((1-r)^2+r^2\) to (1).
For infinite-order \(g\) the cyclic shift has no eigenvectors on any right coset of its cyclic subgroup, giving the required affiliated direction units.

### Four distinct parameters

At three collinear parameters satisfying (3), the kernels would be in direct sum with total dimension greater than one.
The distinct projective roots therefore give the three stated values of (8), allowing a root at infinity.
The splitting of the kernel of \(P_i(P_i-I)\) gives exactly (7).
For the two applications of the rank inequality, the ranks of \(EC,DF\) are respectively \((\eta_2,\delta_1)\) and \((\delta_1,\eta_2)\).
The common codimension term is \(1-2r+\eta_3\).
This gives \(12\epsilon\) each and \(24\epsilon\) for the commutator without assuming \(P\) idempotent.
After clearing denominators the product of support size and rank is at most \(432/(1000m)<1\), forcing (9) by the coefficient norm estimate.

The double coset relation identifies exactly the monomials with the same group label.
Its primitive factors give domains in which both Laurent variables are nonconstant, so every nonzero component of \(Y\) forces equality of the two rational functions.
Their degrees after parametrization have the common positive factor \(\deg R_0/d\) multiplying \(|\beta|\) and \(\alpha\) respectively.
The generic fiber has size at most two, allowing at most one nonidentity symmetry across all components.
This yields the common Laurent polynomial in (10), including the possible inversion symmetry.
The support estimates in both remaining cases suffice since \(2\epsilon(2m^2+3m)<1\) for \(m\ge2\).
For \(d_i=a+bs\) the two possible norms are \(a^2-b^2H\) and \(a^2+b^2\xi+abH\).
Nonzero constants cause no obstruction, and a common root otherwise would identify two distinct values of (8) on a single symmetry orbit.
The Bézout coefficients commute with \(Y\), giving \(YZY=Y\) and \(\operatorname{rk}(ZY)=\operatorname{rk}Y\).

For the finite scalar idempotent \(e=ZY\) with range projection \(Q\), one has \(Qe=e\) and \(eQ=Q\).
Thus \(\tau(e)=\tau(Q)=r\) even without self-adjointness.
[C378 v2, (13)](../../claims/Yin_C_A0378_v2.md#the-source-support-theorem-excludes-these-projections-for-torsion-free-groups) makes this trace the augmentation, which is zero or one, contradicting (7).

### Applications and scope

The [Følner limit in C1092](../../claims/Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) applies to these finite convolutions and gives the stated annihilator criterion.
The finite equations retain their ranks under coefficient automorphisms, so the normalized kernel dimensions have identical limits on each orbit.
Translation of a transcendence basis element would give an infinite orbit.
For an algebraic pair, extension of embeddings and separability identify the orbit size with the degree.
Counting the first increments gives the stated bounds, using (2) only away from the origin and (3) only under its torsion-free and size hypotheses.
The bound three can be combined with \(\eta^{-2}\) by taking their minimum.

In the example, \((1+u)(1-u)=0\), and the Laurent coefficients at \(1,t\) are \(14,-7\).
Together with both reflection choices and the labels \(v,uv\), these verify the square-zero and generation assertions.
The two positive specializations give disjoint pairs of moduli for every nonzero \(n\), so a fixed nonzero parameter pair leaves at least one specialized matrix invertible, including when one coefficient vanishes.
The resulting nonzero Laurent determinant vanishes on a Haar null set of the circle, giving injectivity.

I found no missing substantive source input at these interfaces.
I used the support theorem as adopted in C378 v2 and checked its scalar application here.
This review covers neither a fresh audit of the external proof nor completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2177_v1.md#statement) | All pencil hypotheses, jet and square-zero inequalities, annihilator criterion and four-point threshold. |
| [Finding](#finding) | [Coefficient fields](../../claims/Yin_C_A2177_v1.md#consequences-over-a-coefficient-field) | All three degree bounds and their hypotheses. |
| [Finding](#finding) | [Example with torsion](../../claims/Yin_C_A2177_v1.md#a-limit-on-forcing-more-singular-points) | Generation, square zero and injectivity off the origin for every infinite-order direction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2177_v1.md#argument) | Whole proof including filtration, jet ideals, rank and support estimates, Laurent symmetries, idempotent and applications. |
| [Finding](#finding) | [C378 v2](../../claims/Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits) | Adopted support theorem and scalar trace consequence for the finite idempotent in (3). |
| [Finding](#finding) | [C1092 v1](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Amenable finite kernel criterion and limit used to transport nullities under field automorphisms. |
