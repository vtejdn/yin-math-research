---
author: Yin
---

# Independent review of logarithmic row splitting

## Finding

At 2026-12-31T16:20 UTC an isolated agent outside proof development reviewed the whole [statement](../../claims/Yin_C_A2770_v1.md#statement) and [argument](../../claims/Yin_C_A2770_v1.md#argument) of C2770 v1 for Yin.
The initial inputs were the mathematical text, the interfaces identified below, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and applicable rules.
The reviewer saw no earlier assessments, development discussion or author defenses.
The argument establishes the stated conclusions for group-ring rows and their specified families.
In particular the review reads \(W\) in the membership assertion of (3) in the row space of (1).
The result tests injective positive inputs and does not decide the omitted-zero lower bounds in the contract.

### Integrability, powers and the limit

With the summed trace, [C1311 (4)](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) passes to \(J\) by monotone convergence at each index, with constants independent of the group.
Coordinate inclusions and projections thus give uniform assembly and extraction at fixed sizes.
Taking a minimum over finitely many row exponents costs only right multiplication by contractions.
This proves module closure and permits a single positive exponent for all coordinate rows, giving the full-space criterion in both directions.
For injective rectangular \(W\), the positive singular values of \(W^\dagger\) give \(J(W^\dagger)=\mathrm t\log^-|W|\), uniformly bounded under the stated condition since the row norms are uniformly bounded.
Left multiplication then recovers \(P^{-\eta}\) without losing any input projection.

The [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) supplies ordinary determinant multiplicativity.
In (6) both block eliminations use invertible shears and the positive complement is at least \(I\).
The other complement \(I+YZ_n\) is therefore invertible and has the same logarithmic determinant.
Writing \(Z_n=Zc_n(Z)\) with \(0\le c_n\le1\) justifies the upper bound by \(2(I+(YZ)(YZ)^*)\) for the squared product in the proof.
Its half trace logarithm is at most \(k\log 2+J(YZ)\).
For positive operators converging in measure, the resolvents at \(-1\) converge in measure by the [C1926 measure calculus](../../claims/Yin_C_A1926_v1.md#construction-with-no-moment-assumption).
Polynomials in these contractions converge in trace by boundedness.
Uniform approximation therefore gives trace convergence for each bounded truncation of \(\log(1+t)\), continuous also at infinity.
Taking the supremum proves the required lower semicontinuity.
The limit \(Y^{1/2}ZY^{1/2}=XX^*\) with \(X=Y^{1/2}Z^{1/2}\) controls \(2J(X)\) by its trace logarithm with identity added.
Thus each dyadic step works with uniform bounds.
Choosing \(\delta=2^{-n}\) below the common exponent for \(W\) relative to \(Q\) gives the product \((WQ^{-\delta})(Q^\delta P^{-\eta\delta})=WP^{-\eta\delta}\) in the affiliated algebra, proving (2).

For (3) congruence uses bounded invertibles before the limit.
The two rectangular Gram operators have identical positive spectral measures, and the zero contribution to \(\log(1+t)\) vanishes.
The output Gram \(C[P(P+\epsilon I)^{-1}]C^*\) increases to \(CC^*\) in measure since \(P\) is injective.
Order supplies the upper bound and the preceding lower semicontinuity gives equality even at infinity.
The scalar bounds by \(2\log^+t\) and \(2\log^+t+\log 2\) give the asserted uniform equivalence without interchanging an index limit with a trace or subtracting infinite logarithms.

### Cosets and least subgroups

The comparison with [C2160](../../claims/Yin_C_A2160_v1.md#a-finite-list-of-double-cosets) needs no uniformity of its factor-dependent constants.
In (7) the cross terms of \(V^*V\) vanish under \(E_H\) since \(g_i^{-1}g_j\notin H\) for \(i\ne j\).
On \(p=\mathbf1_{(t,N]}(B)\) the trace is consequently \(\mathrm t p\) and the norm at most \(r\).
The upper spectral space of the compression above \(1/2\) has dimension at least \(\mathrm t p/(2r)\).
On that space \(B^\dagger\) has lower bound \(1/N\) and upper bound \(1/t\), so its image is closed of equal dimension and disjoint from the spectral space of \(|Z|\) below or at \(t/\sqrt2\).
Letting \(N\) increase and integrating yields \(J(Z_i)\le 2r(J(Z)+k\log\sqrt2)\).
This applies after factoring off each left representative because the inverse power of a subgroup input acts over the subgroup.

Compression preserves strict positivity of the quadratic form, and right translates give injectivity of \(P_H\) on the full group.
Applying [C2075 (2)](../../claims/Yin_C_A2075_v1.md#a-subgroup-determined-by-a-positive-form) to \(P\) as a Gram factor gives \(P^2\le bP_H\).
Thus \(P P_H^{-1/2}\) is bounded on the dense range of \(P_H^{1/2}\), giving \(\mathcal I(P)\subseteq\mathcal I(P_H)\) by (2).
The reverse inclusion uses \(P_H\in\mathcal I(P)\), and necessity uses the identity coset of \(P\).
For \(A^*A=P\), adding the stack of parts adds \(P_H\), so the excess over (4) lies between zero and \(k\log(1+s)\) by \(P\le sP_H\).
The stack times \(P^{-1/2}\) has the absolute value of \(P_H^{1/2}P^{-1/2}\), whose inverse is bounded by \(\sqrt s\).
Right multiplication in both directions gives equality of the modules, hence splitting by (7).
Since \(AP^{-1/2}\) is an isometry, each row of \(A\) lies in \(\mathcal B(P)\) and splitting gives necessity.

Fixed sizes, bounded label counts and coefficient bounds allow zero padding and arbitrary choices of cosets index by index.
Successive restrictions to cosets through one label realize finite intersections.
For a single \(P\), one witness per excluded support label gives a finite intersection with exactly the retained labels of the full intersection.
The subgroup generated by the retained labels lies in every splitting subgroup and gives the same \(P_H\), so it splits.
Module equality transfers divergence to the restriction, with Gram coefficients preserved by stacking and translation.
The trivial restriction is numerical and positive definite, with a uniform lower bound in the normalized integral case by the unscaled integer determinant and common norm bound.
The family argument uses that lower bound and requires no infinite intersection.

### Constant in (5)

The positive block argument applies to the unital map \(\Phi\) at each shifted input, and the subtracted resolvent integral converges in norm by strict spectral bounds.
It gives \(f(\Phi(Z))\le\Phi(f(Z))\).
Since \(E_HE_K=E_{H\cap K}\), tracing \(D^{-1}E_K A_0\) gives \(k\), as does tracing \(Z\).
Both linear terms cancel, leaving precisely the two logarithmic differences in (5).
The untranslated stack has at most \(s\) labels, so the second use of the Gram bound gives \(B\le sD\) including the cutoff since \(s\ge1\).
Hence \(B^{1/2}D^{-1}B^{1/2}\le sI\), bounding the trace of \(\Phi(f(Z))\) by \(s\,\mathrm t f(Z)\).
Nonnegativity follows from \(f\ge0\).

The cited fixed interfaces suffice for these uses.
Source inspection covered those interfaces and their applicability, without a new audit of their underlying literature or a completion review of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2770_v1.md#statement) | All row, transfer, subgroup, least subgroup and family assertions with the stated hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2770_v1.md#argument) | Whole proof including the affiliated powers, regularized limit, uniform coset estimate, both splitting tests, intersections and fixed-cutoff constant. |
