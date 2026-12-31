---
author: Yin
---

# Independent review of integral matrix realizations of invariant rings

## Finding

At 2026-12-31T04:45 UTC an isolated agent who had no part in developing the proof independently checked the full statement and argument of [A2672 v1](../../claims/Yin_C_A2672_v1.md#statement).
The mathematical inputs were the claim through the end of its argument and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for the application.
The reviewer received no prior findings, assessments or development discussion concerning this claim.
The three conditions are equivalent as stated, and the asserted matrix size and trace scaling follow.
I found no mathematical gap.

### Realizations and spectral measures

For \(g_2 r_i=r_j a\) and \(g_1 r_j=r_l b\) the product label is \(ba\), giving the required order in the embedded subgroup even when it is noncommutative.
The inverse has the adjoint labels, and a diagonal identity label forces \(g r_i=r_i\) by injectivity.
Thus the construction works on all of \(\mathbb ZG\) with precisely the index as its order.
Restriction and evaluation on the orbit sums give (2) with \(D=1\), including all multiplicities.

For \(B\in M_k(R)\), the summed trace of each power of the image of \(B^*B\) is \(s\) times the original trace, with total masses \(ks\) and \(k\).
Both operators are bounded, so polynomial density on a common compact interval determines the measures including their masses at zero.
Taking square roots and restricting to positive values preserves the measure identity.
The positive part of the logarithm is bounded there, and monotone truncation of its negative part gives the factor \(s\) even for an infinite negative integral.
The zero matrix has omitted integral zero on both sides.

### The kernel and the actions

In (2) the normalized trace of the adjoint square detects every polynomial relation by faithfulness, in particular \(F(1)=L I_s\) and \(F(g^{-1})=F(g)^*\).
The common lattice and square summability make each entry finitely supported.
For any finite list, the polar decomposition of the \(L\)-by-\(m\) orbit matrix identifies the support of its Gram matrix with a projection of trace at most \(L\) on the output side.
The trace of each block matrix power expands into joint moments, so the selfadjoint image has the same measure multiplied by \(s\), including the atom at zero.
Faithfulness excludes a negative spectral part and the support has trace at most \(sL\).
The square root thus realizes the kernel on the list, with closed span equal to the support space and with the right translations intertwined.
The bound is independent of the list.

In (1) of the argument the scalar used is the \(ij\) coefficient at \(hh'^{-1}\).
Translation on the right varies this label bijectively when one vector is fixed.
On the left the group argument varies as \(g^{-1}xg'\).
The elements \(F(g)\) are constant within each orbit and orthogonal across distinct orbits for the inner product induced by \(s^{-1}\mathrm t_s\), with squared norm \(L|\operatorname{Stab}_A(g)|\le L^2\).
Each scalar coefficient is a bounded trace Hilbert space functional, so projection onto any finite collection of these normalized orthogonal elements gives the asserted vanishing off finitely many orbits for each positive threshold.
Finite orbits and density then give vanishing for both actions on all vectors.
Each nonzero vector has finite stabilizers, and the right stabilizer is trivial by torsion-freeness.
For \(x\ne1\) every \(\alpha(x)\ne1\), so the diagonal sum at \(x\) vanishes while the sum at the identity is \(sL>0\).
This detects each such \(x\) on at least one generator.

### Weak limits and finite index

For any \(G'\le G\), the actions of \(G'\) and \(H\) permute the generators and preserve the weak closure of the joint orbit.
For an integral combination, separate weak continuity first against orbit points and then against closure points keeps every pairing in the same closed lattice.
Hence positive squared norms have a minimum \(d\), and distinct points in the minimizing orbit are separated by squared distance at least \(1/D\).
From infinitely many distinct neighbors of \(w\) one could take a weakly convergent subnet of a sequence of distinct neighbors by weak compactness of the Hilbert ball.
The pairing with \(w\) stays of modulus at least \(1/D\) in the limit.
Weak lower semicontinuity and minimality force the limit to have squared norm \(d\), hence convergence in norm, contradicting separation.
Transitivity gives the same finite neighbor count \(b\) throughout the orbit, including the point itself.
The absolute Gram row and column sums are bounded by \(bd\), proving (2) of the argument.

Freeness on the right and the choice of distinct orbits ensure that all labels used by the synthesis map correspond to distinct vectors.
For the projected map, right equivariance identifies the input and output sums of squared coefficients by inversion of the group label.
Moreover \(T_E T_E^*\) is bounded above by \(bd\) times the support projection for the finite list.
Thus \(\sum_i\|P_E w_i\|^2\le bd\,sL\) for every finite list, while the projections on the original space increase strongly to the identity along the directed set of finite subsets.
For arbitrary finite \(q\) as in the argument this gives \(q\le bsL\).
Neither countability nor a uniform \(b\) across different choices of the starting vector is required.

The stabilizer of the right orbit has finite index and \(x(yw)=(xw)\rho(y)=w\rho(x)\rho(y)\) gives the homomorphism by uniqueness.
Its finite kernel is normal in \(U\), so each kernel element has finite conjugacy orbit under \(U\) and finite-index centralizer in \(G\).
For a nonidentity kernel element \(k\), the nonzero difference \(u-ku\) lies in the orthogonal complement of the fixed space of \(k\).
That complement is weakly closed and invariant under the centralizer and the right action.
If \(k\) belonged to the new subgroup, its finite order would force trivial image in \(H\), fixing the new nonzero minimizing vector in that complement.
This contradiction excludes \(k\), and the finite intersection kills the original kernel, including the case of an already trivial kernel.
No division by an orbit stabilizer or freeness of the \(A\)-action enters the proof.

### Dependencies and scope

The argument uses foundational Hilbert space, spectral calculus and regular trace facts at the scopes checked above.
I found no substantive external theorem or other project result needed from the background links.
I did not inspect external sources or investigate priority.
The application transfers the singular law and omitted logarithm for matrices over the invariant ring under a realization.
It settles neither determinant-class finiteness nor the uniform lower-bound questions in the contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2672_v1.md#statement) | All three conditions, quantifiers, subgroup index, multiplicities and singular measure and logarithm conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2672_v1.md#argument) | Whole proof, including all moment and trace interfaces, weak closure, finite orbit bound and kernel removal. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, omitted-zero convention and limits of the application to the lower-bound questions only. |
