---
author: Yin
---

# Independent review of the denominator determined by the two ranges

## Finding

At 2026-12-27T04:43 UTC I independently reviewed the full statement and argument of [C2022 v1 dated 2026-12-27T04:41 UTC](../../claims/Yin_C_A2022_v1.md#decision-initial) for Yin.
I was an isolated Codex reviewer with no role in the proof's development.
I formed my judgment from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical inputs, without drafts, development discussion, author defenses or prior verdicts on C2022.
I then checked the decisions and review coverage of the two direct dependencies.
The proof is correct, including the conclusion for every denominator in (2), the optional conditions, minimum rank and finite lists.
This replacement criterion leaves open the deletion question for the original equation in the contract.

### The omitted power and evaluation at the identity

The group trace vanishes on every nonzero power of the chosen infinite-order element.
The marking generates the group algebra as a complex star algebra, so [C2000 (1)](../../claims/Yin_C_A2000_v1.md#preserving-a-fraction-of-the-rank-with-one-column) applies before \(u\) is chosen.
Its rank estimate on a single row over the actual regular closure \(R\) forces the row to vanish if it annihilates the column of powers.
Adjoints give the other direction of independence since \(x=x^*\).

For the bounded finite-rank operators of the contract, the functional with second factor \(b\) has representing vector \(b^*\).
The identity \(\tau(b\xi X_j)=\tau(X_jb\xi)\) gives the sign and factor order of \(\Psi_j\).
In (2), cancellation of \(h\) gives \(m-1\) independent vectors in the \(m\)-dimensional adjoint range.
Completing them to a basis gives second factors \(x^ih^*\) and \(zh^*\), with \(z\) obtained by right division in \(U\).
The corresponding functionals map onto \(\mathbb C^m\), so their first factors span \(W\) and are independent.
Likewise the range condition puts the tensor of each \(T_j\) in \(W\otimes H\).
For any allowed \(w\), the two outer divisions commute with the inner multiplications by \(X_j\) in the algebraic tensor product over \(\mathbb C\).
This yields (3) without requiring bounded inverses on \(H\).
Applying \(\phi\) and multiplying kills every \(\Psi_j\) term even with \(\phi(1)\) unrestricted, proving (4).

Writing \(X_0=1\), the prescription \(v_iX_j\mapsto y_iX_j\) descends to \(V^+\) exactly when \(yL=0\).
Thus \(P=I-LL^\dagger\) fixes all such rows on the right, where \(\dagger\) denotes the relative inverse.
For \(A=[L\ e_m]\), the rows with last value zero are precisely those fixed by \(Q=I-AA^\dagger\).
The entries of \(Q\) belong to \(R\) since \(A\) has group-ring entries and the matrix ring over \(R\) is star-regular, using a square block embedding for rectangular matrices.
Equation (4) applied to each row of \(Q\) now has zero last term.
Left independence forces \(Q=0\), including when \(m=2\) and the sole power is \(1\).
This proves injectivity for arbitrary affiliated rows without assuming their entries lie in \(R\).

For a column \(d\) set \(a=Pd\).
On \(U^{1\times m}P\) the kernel of right multiplication by \(d\) is \(U^{1\times m}(P-aa^\dagger)\), since \(aa^\dagger\le P\) and \(ya=0\) exactly when \(yaa^\dagger=0\).
The summed trace of \(aa^\dagger\) is \(\tau(a^\dagger a)\le1\) by polar decomposition.
Taking \(d=e_m\) thus gives \(\mathrm t(P)\le1\).
For the coefficient column of \(1\) in the basis, every value is attained by left multiplication, so some row satisfies \(ya=1\), forcing \(a^\dagger a=1\).
Faithfulness gives \(P=aa^\dagger\) for this second column too.
Hence evaluation at \(1\) is injective, precisely the local uniqueness needed in [C137, part 1](../../claims/Yin_C_A0137_v1.md#statement).
It follows elementwise that \(w^{-1}W\subset D\), with no requirement \(h\in W\).
In (1) the projection always lies in both ranges, so its invertibility permits \(h=w=s\) even if the intersection is larger.
The resulting space contains \(1,u\) and has dimension \(m\), proving the lower bound.

### Attainment with a common bounded denominator

C137 gives a minimizing space for one input, and restriction to each summand proves local uniqueness on a finite sum of such spaces.
Starting with \(1\), successive powers of a nonidentity marked generator preserve uniqueness because each predecessor is already present.
Infinite order guarantees that dimension three is reached without overshoot if padding is needed, including for scalar inputs.
All these spaces lie in \(D\subset R\) by C137 and closure of \(R\) under inversion of affiliated units.

In the [converse of C2000 (6)](../../claims/Yin_C_A2000_v1.md#recovering-all-the-local-relations-at-once), deleting the identity coordinate of \(V^+\) leaves a matrix with zero left kernel by local uniqueness and the translate identities.
Its relative inverse is a right inverse, and multiplication detects any remaining discrepancy in \(1\otimes U\).
Thus the individual differences \(v_i\otimes1-1\otimes v_i\) are available before any range projection.
Right multiplication on the second factors by \(x^i\) gives (5) with exactly the stated \(z\).
The common positive injective contraction satisfies \(cyy^*c,cy^*yc\le1\) for each listed factor.
Consequently the cleared input tensors have bounded factors and first factors in \(cV\).

In a scalar relation among the powers and \(z\), substitution of \(z\) gives left coefficients \(\alpha_i-\beta v_i\) in \(R\).
Independence gives \(\alpha_i=\beta v_i\) for each \(i\), and each \(v_i\) is nonscalar, forcing all coefficients of the original relation to vanish.
Hence the full sum has rank \(m\) with the two stated ranges, using \((zc)^*=cz^*\).
After cancelling \(c\), membership of \(\sum_i\alpha_i x^i+\beta z^*\) in \(V\) forces the right coefficients \(\alpha_i-\beta v_i^*\) to vanish for \(i\ge1\).
The index \(1\) exists because \(m\ge3\), and \(v_1^*\) is nonscalar, so only the constant term survives.
Both ranges contain \(c\), and the projection onto their intersection is therefore \(s=c\,\tau(c)/\tau(c^2)\) at \(\delta_e\).
Faithfulness makes the scalar strictly positive.
This proves all the boundedness and containment requirements for the same tuple throughout a finite list and attains \(\max(3,m_*(u))\) for one input.
The trivial group has the separate scalar convention, with no rank requirement.

### Dependency and source coverage

The selected [R1967](Yin_R_A1967_v1.md#finding) covers C2000's fixed rank estimate, tensor pairing and converse construction, and [R167](Yin_R_A0167_v1.md#finite-dimensional-tests) covers C137's relation matrix and whole-space equivalence.
I checked those uses against the underlying arguments.
In particular, adjoining the identity column in C137 recovers the basis row via \(K^*(KK^*)^{-1}\) when the left kernel vanishes.
The [Gram elimination and affine realization](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) give entries in \(D\) by successive injective principal blocks and supply the converse space via the row \(\alpha L^{-1}\).
The [JZ19 inspection of Sections 3–4](../literature/JZ19/Yin_U001.md#regular-rings-relative-inverses-and-the-three-closure-operations) supplies the regular-ring conventions behind the relative inverses.
I used the existing source coverage for these inputs and found no unresolved source or mathematical dependency in the stated argument.
C2000 (2) serves only for comparison, and the approximation attribution in C2000 supplies no extra hypothesis here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2022 v1 initial decision](../../claims/Yin_C_A2022_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T04:41 UTC with the two direct dependencies below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2022_v1.md#statement) | All quantifiers of (1) and (2), optional conditions, minimum rank, finite lists and the trivial group convention. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2022_v1.md#argument) | Whole proof, including outer divisions, equations (3)–(5), both module maps, enlargement, simultaneous clearing, exact ranges and projection. |
| [Finding](#finding) | [C2000 v1](../../claims/Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | Fixed positive operator, independence over the regular closure on both sides, trace pairing and the converse construction in (6) before projection. |
| [Finding](#finding) | [C137 v1](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Relation matrix and whole-space test in part 1 for the given marking, including existence and elementwise application to the entire space. |
