---
author: Yin
---

# Review of the two factor domains and square integrability of the inverse

## Finding

At 2026-12-24T16:22 UTC I independently checked the full [proposal](../../claims/Yin_C_A1706_v1.md#decision-initial) dated 2026-12-24T16:20 UTC, including the scalar case and the example.
I worked in a separate agent context with no role in developing the proof.
I read the fixed proposal and the invoked mathematics in C1703 v1 without development discussions, defenses or prior findings on the proposal.
The statement and proof pass at the stated scope for injective \(T=A+B\).

**Factor decompositions.**
In C1703 (3) the row off the subgroup acts on every subgroup coordinate by the same operator \([c\ \ d]\).
Indeed, left multiplication by the subgroup on a nonempty representative leaves its last syllable in the opposite factor, and the opposite factor acts on the representatives including the identity.
These block restrictions persist under weak closure.
Any finite orthonormal family in the row kernel lifts isometrically, and composing the lift with \(T\) gives an injective rectangular matrix over the subgroup.
Its polar isometry has initial trace the family size and final trace at most \(n\).
Taking a basis therefore accounts for the whole kernel and gives exactly the trace of the closed factor domain, in either orientation.

**Recursions.**
For \(h\ne e\) in \(H\), the slice of \(TV\) at \(h\) vanishes because its words end in \(H\) and \(M\) is supported on \(G\).
Thus the corresponding slice of \(V\) lies columnwise in the row kernel for \(H\), with coordinates \(b(h)\) in the basis \(U\).
The identity slice consists solely of \(X\).
Consequently \(\sum_{h\ne e}\|b(h)\|_{\rm HS}^2=r-\|X\|_{\rm HS}^2\), including the case of an empty basis.
For a finite truncation \(b_F\), concatenation gives the disjoint translated slices of \(U b_F\).
Polar decomposition and trace Cauchy–Schwarz give \(\|U(b-b_F)\|_1\le\|U\|_2\|b-b_F\|_2\).
Hilbert convergence also implies trace norm convergence here, so the Hilbert limit agrees with the affiliated product.
The same check with the factors interchanged gives \(a\).
Bounded left multiplication by \(T\) then yields \(Y=BX+Nb\) and \(W=AZ+Ma\).

**Constant data.**
The two identity slices of any solution have the forms \(Vu\) and \(Uv\) by the two row equations.
They cover all words and overlap only at \(x=Xu=Zv\) at the identity.
Conversely, subtracting one copy of this coefficient cancels \(Ax+Bx\) after applying \(T\), leaving the constant datum \(Yu+Wv\).
The squared solution norm is \(\|u\|^2+\|v\|^2-\|x\|^2\), at least the larger squared parameter norm.
Injectivity of \(T\) therefore forces \(u=v=0\) for zero datum, which is also the kernel test for \(P\) on \((u,-v)\).
The matching space has dimension \(r+s-\operatorname{rank}[X\ \ Z]\) since changing the sign of \(Z\) preserves the rank.

**Endpoints.**
For \(r=s=n\) the resulting subspace of \(\mathbb C^n\) has dimension at least \(n\).
By spectral truncation, \(\sum_{j=1}^n\|T^{-1}\delta_e e_j\|^2=\mathrm t((TT^*)^{-1})\) with an infinite summand for a vector outside the domain.
Thus all coordinate vectors at the identity are admissible exactly when the inverse entries are square integrable.
In that case right translation gives both dense domains.
For \(n=1\), the case \((r,s)=(1,0)\) forces \(V=X\) of modulus one and \(BX=Y\), hence constant \(B\).
The reversed case forces constant \(A\), and zero dimensions give zero domains.
For \(1-g\) with \(g\) of infinite order in \(G\), the bilateral shift has no nonzero invariant square summable vector, and the same holds for its adjoint, giving injectivity and dense range on \(G\).
Each orbit meeting \(H\) meets it once, so a solution with data on \(H\) is constant on both infinite half-lines of that orbit and must vanish there.
This verifies the claimed one-sided example.

**Sources and limits.**
The [C1703 argument](../../claims/Yin_C_A1703_v1.md#argument) supplies the required interfaces in both orientations, including the [column test and shift example](../../claims/Yin_C_A1703_v1.md#solving-the-equation-off-the-subgroup).
I found no missing substantive source input.
This finding concerns C1706 v1 only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1706_v1.md#statement) | Both factor domains, recursions, block rank, parametrization, dimension, norm, square integrability and scalar dichotomy. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1706_v1.md#argument) | Whole proof, including affiliated products, both directions of the matching argument and the one-sided example. |
| [Finding](#finding) | [C1703 v1](../../claims/Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Both applications of the multiplicity space decomposition, domain dimensions, column lifts, square integrability test and bilateral shift example. |
