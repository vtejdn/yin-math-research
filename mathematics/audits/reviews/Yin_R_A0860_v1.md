---
author: Yin
---

# Scalars on projections and the growth of rank denominators on direct powers

## Finding

At 2026-12-20T08:17 UTC an isolated Codex reviewer for Yin checked the full [statement](../../claims/Yin_C_A0903_v1.md#statement) and [argument](../../claims/Yin_C_A0903_v1.md#argument) of the [2026-12-20T08:13 UTC candidate](../../claims/Yin_C_A0903_v1.md#decision-initial).
I took no part in developing the proof.
I read the candidate, its necessary inputs and the relevant [Task scope](../../tasks/Yin_T_A0009_v1.md#contract) without proposer discussion, defenses or prior findings on this candidate.
After forming my findings I compared the corresponding steps in [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R132](Yin_R_A0132_v1.md#whole-finding) and [R438](Yin_R_A0438_v1.md#finding) for the earlier inputs.

**Mathematical conclusion.**
The argument proves (1)–(5) at the stated scope for arbitrary discrete groups.
The common projection may depend on the chosen finite list and hence on the representation of \(r\), but is fixed for all \(n\).
The result concerns the field \(F\) of (1) and exponential growth on powers.
It does not establish equality of denominators at each power, transfer to arbitrary complex coefficients, or completion of the Task.

### The two uses of the regular closure

The right coset decomposition in [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) copies each operator with its supports and relative inverse, preserving the trace at the identity.
On distinct direct factors these copies commute, also for affiliated fractions since the bounded elements and their invertible denominators commute across factors.
Thus taking the product of the witnesses gives a projection of strictly positive product trace.
Replacing one factor \(p_i\) by \(c_i p_i\) realizes \(c_i p\).
Addition, multiplication, adjoint and the relative inverse of a nonzero scalar multiple of \(p\) yield the required field operations.
The unit witnesses every element of \(k\).

By [JZ19, Proposition 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) every expression uses finitely many coefficients.
The map \(x\mapsto x\otimes p\) preserves the algebra operations with unit \(I\otimes p\).
The products in either order with \(x^\dagger\otimes p\) are the corresponding support projections tensored with \(p\), and the inverse is supported between them.
Uniqueness therefore gives the relative inverse even in the full ambient ring.
This proves descent of each chosen expression over \(F\) to the smaller closure on the enlarged power.
Applying it simultaneously to \(q,cq\) gives the witness \(q\otimes p\ne0\) in (1), proving idempotence of the field construction since \(k\subseteq F\).

I checked [C399 v4, (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with \(S=kJ\), a unital star-subring by conjugation stability.
Positive definite involution gives matrix regularity, including rectangular supports by adjoining zero blocks.
In [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) the equation \(y=x^*w\) puts \(y\) on the initial support of \(x\), and \(x^*(xy-v)=0\) forces \(xy\) to equal the component of \(v\) on the final support of \(x\).
The resulting finite graph equations encode relative inversion without any extra coefficients.
For a projection over the closure, its image is consequently a coordinate image of \(\ker X\) over affiliated columns.
The kernel of that coordinate map is the kernel of the auxiliary restriction \(X'\).
Equality of the support traces of this map gives the projection trace \(\nu(X)-\nu(X')\), with zero subtraction for no auxiliary coordinates.
Since rank plus nullity is the number of input columns and the group contains \(1\), this belongs to \(\Lambda_k(J)\).
This also covers the range projection of any matrix over the closure and the witness trace itself.

### Linear independence in the actual affiliated algebra

For \(X=(x_1,\ldots,x_l)\), the affiliated unit \(h=(I+XX^*)^{-1/2}\) satisfies
\[
  (hX)(hX)^*=XX^*(I+XX^*)^{-1}\le I.
\]
Thus \(hx_i\) are bounded and their trace vectors remain independent by faithfulness and invertibility of \(h\) in the affiliated ring.
As in [C96](../../claims/Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings), the squared norm of the cleared alternating tensor on the product trace vector is \(l!\) times their positive Gram determinant.
This proves \(W\ne0\) without requiring \(h\) to lie in the regular closure.
The multilinear replacement in [C496](../../claims/Yin_C_A0496_v1.md#recovering-the-coordinates-on-powers) cancels every repeated entry and leaves \(c_i W\) in the closure.
Right multiplication by \(W^\dagger\) yields \(WW^\dagger\ne0\) and its scalar multiple.
Applying (1) with the field now known to be unchanged gives \(c_i\in F\), including zero coefficients and lists of length one.
Neither the division-ring conclusion nor the integrality hypotheses of the earlier arguments enter here.
Any member outside a maximal complex independent sublist would therefore give an \(F\)-linear dependence.
The empty sublist case consists entirely of zero entries.
Writing a tensor in an \(F\)-basis of the finite span of its first factors now proves (2).

### Denominators and a single factor of the trace

Polar decomposition gives product range projections for tensor products of rectangular matrices.
The sum of diagonal traces gives product ranks.
With a common \(p\) for the finite signed sum representing \(r\), every product of \(n\) entries in disjoint coordinates uses the same last block, where \(p^n=p\).
The resulting tensor matrix lies over \(R_k(G^{mn+s})\) and its rank acquires precisely one factor \(t=\tau(p)\).
Taking the signed sum and applying the preceding rank calculation proves (4).

Write \(d_j=d_E(G^j)\).
If \(d_j\) is finite, then \(d_j\Lambda_E(G^j)\) is a subgroup of the integers containing \(d_j\), and a generator larger than one would contradict minimality.
Hence \(d_j\Lambda_E(G^j)=\mathbb Z\) and \(1/d_j\in\Lambda_E(G^j)\).
Tensor products and distributivity give \(d_u d_v\mid d_{u+v}\) whenever all three are finite.
A single infinite denominator persists by subgroup inclusion.
Otherwise \(d_j\ge d_u^{\lfloor j/u\rfloor}\) gives (3) even for an infinite supremum.

For finite \(k\)-denominators the trace \(t\) is positive rational and (4) at \(n=1\) gives rationality of \(r\).
Write \(t=A/D\) and \(r=a/b\) in lowest terms, with positive denominators.
Then \(Db^n\mid A a^n d_k(G^{mn+s})\).
Coprimality of \(a\) and \(b\) gives (5) with no factor \(D\) on its right, also when \(r=0\) or \(r<0\).
For finite \(B_k(G)\), taking roots gives \(b\le A^{1/n} B_k(G)^{m+s/n}\) for every \(n\).
The resulting uniform bound \(b\le B_k(G)^m\) first implies a finite common denominator by taking a least common multiple.
Applying the bound to its reciprocal then bounds that common denominator itself.
This order avoids assuming that an upper bound on a list bounds its least common multiple.
The inclusion \(k\subseteq F\) gives the reverse growth inequality and settles the case \(B_k(G)=\infty\).

### Source scope

I verified the cited uses against the linked arguments and the retained [GAFA edition audit](../literature/JZ19/Yin_U001.md#regular-closure-definitions), Sections 3–4, pp. 476–481.
I accept its relative-inverse and matrix regularity conventions and Proposition 3.4 for the actual closure.
I did not re-audit the original source or its analytic foundations.
After the mathematical check I verified the attribution of the limit in (3) against [Zuiddam, arXiv:1807.00169v2, §1.1, p. 1](../../literature/pdf/Zui19--arxiv-v2.pdf#page=1).
For finite \(d_j\), \(x_j=\log d_j\) is nonnegative and superadditive as required by the stated Fekete lemma.
The candidate proves this limit directly, including an unbounded supremum, and handles an infinite individual denominator separately.
This source supplies attribution only.
I found no unresolved source dependency at the checked uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0903_v1.md#statement) | All quantifiers, (1)–(5), arbitrary discrete groups and both finite and infinite growth. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0903_v1.md#argument) | Whole proof, including simultaneous descent, actual scalar extension, fixed auxiliary projection, divisibility and equality of rates. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Subgroup inclusions, supports and (8) at the identity for any conjugation-stable group ring. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace and affiliated operations under right coset decomposition. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse graphs and coordinate images over affiliated columns. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) | Common left factor and nonvanishing only. |
| [Finding](#finding) | [C496](../../claims/Yin_C_A0496_v1.md#recovering-the-coordinates-on-powers) | Alternating replacement before division. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses, matrix regularity and finite expressions in the uncompleted closure. |
| [Finding](#finding) | [Zuiddam, §1.1](../../literature/pdf/Zui19--arxiv-v2.pdf#page=1) | Statement of Fekete’s lemma for attribution of the limit when each denominator is finite. |
