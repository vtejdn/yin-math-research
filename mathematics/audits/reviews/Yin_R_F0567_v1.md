---
author: Yin
---

# Independent review of bounded-degree comparisons on a central Schur cube

## Finding

At 2026-12-26T06:35 UTC I checked the [statement](../../claims/Yin_C_F0564_v1.md#statement) and complete argument of Yin_C_F0564_v1 in the [candidate revision](../../claims/Yin_C_F0564_v1.md#decision-cube-candidate).
I was the isolated Codex reviewer for Yin and took no part in developing the proof.
I received the fixed candidate, its specified mathematical inputs, the two Task scopes and the governing rules.
I formed the finding without proposer discussion, development notes or other reviews.
I checked the cited results at the interfaces used below, without reauditing their entire proofs.

**The proof establishes (1) and (2)**, including their simultaneous choices and the transposed assertion, under the stated tests at one specified regular evaluation.
I found no gap requiring repair.
The dimensions, degree bounds, number of lists and axis count are fixed as \(n\) grows.
The exception bound concerns the original exterior product for the prescribed event and lists.
It gives no conditional probability bound on the event itself and no uniform choice over all possible lists.

### Maximal rank and separation

In the filtration by polynomial degree plus exterior index, repeating a variable in a Boolean product drops the filtration degree relative to multiplication by a fresh variable.
In associated degree \(t\le d\), a group with total degree \(h\) thus contributes the map from square-free degree \(h-1\) to \(h\) with repeated variables set to zero.
For multiplication \(T\) by the group sum, the adjoint deletes one index, so the off-diagonal exchanges cancel in \(T^*T-TT^*\).
The scalar on the source is \(2d-2(h-1)>0\) whenever the source is present.
The top degree \(h=d\) is included.
Fixing the unused monomial and all group totals imposes no further truncation inside this tensor product.
Splitting each injection into an isomorphism onto its image and a complement in exterior degree zero gives the asserted positive-degree exactness, which lifts by descent in the finite filtration.

Exactness at exterior index one saturates the sum of the first two ranks.
If the first could increase, its larger minor and the witnessed second minor would be simultaneously nonzero somewhere, since their product is a nonzero polynomial over \(\mathbb C\).
That contradicts the complex identity, including the case of absent second map where the first is already injective.
At most \(k\) independent evaluations on \(U\) suffice by the triangular square-free evaluation matrix on subsets of size at most \(d\).
At least \(m-kd\) positions remain, enough for all \(2r^2\) groups of size \(2d\).
These forms make \(W\) vanish on the selected evaluations while attaining maximal rank.
This proves the requisite augmented minor exists for every basis, including the empty one.
Compactness of each orthonormal basis space and finitely many dimensions give the uniform coefficient bound even as the original polynomial evaluations lose rank.

### From one member to a pair

For either padded frame, let \(c_0\) and \(c_+\) denote the coefficients of the constant and positive blocks in a column combination \(y\).
The central coordinates give \(\|y\|\ge\|c_0\|\).
Off that site the forces are disjoint, so \(\|c_+\|/(3n)\le\|L_s(0)y\|\le n^4\|y\|\) in the forward orientation, with the corresponding transposed inequality in the other.
Only the central site and primary leaves occur as sources.
This proves the claimed \(n^{-6}\) minimum stretch regardless of the central residual.
The first \(r\) rows at each available site supply all the coefficient variables up to the two invertible changes of column basis and a permutation.
At fixed degree the inverse substitutions cost only a polynomial factor in \(n\).
The minor polynomial is homogeneous in these variables, and its basis and index choice are common across sites of the member.
The joint test therefore applies on the diagonal, including to the finitely many positive sublist determinants.
The size hypothesis on available sites permits the total exceptional fraction to leave \(n/2\) regular centers.

After splitting by the finitely many minor choices and dimensions, each mixed factor is a finite sum of products of a row function and a column function.
Expanding the fixed product preserves bounded rank, while the response bounds and unit basis columns give subexponential upper bounds.
The exceptional block of ones and the two zero off-diagonal blocks preserve the packet hypotheses.
Selection at the regular centers therefore gives both ordered alternatives with one pool, retaining the original product exception exponent.
The product lower bound gives each individual lower bound by dividing by the other upper bounds.
This uses no independent observation of a pair of different members.

For \(R=R(s,t)\), either selected augmented minor certifies \(b_*\) independent product columns, hence a basis of the entire \(W(R)\).
The cofactor estimate on that minor bounds the quotient map \(q\colon V_d\to V_d/W(R)\) below on its corresponding \(U_s\) or \(U_t\), with loss \(e^{\delta_0 n+o(n)}\).
The identity \(S_t-S_s=g_t(D_t-D_s)f_s\) has the sign and factor order in (3).
In a telescoping difference each changed entry contributes one factor from \(R\) and one affine factor, leaving degree at most \(d-2\) elsewhere.
The two functions therefore have the same image under \(q\).
Using the lower bounds separately and contractivity of \(q\) in the coefficient quotient norm gives both comparisons, also when a function vanishes.
The fixed norm equivalence absorbs the remaining constants.
The argument applies to every subsequent linear combination, without dividing by any coefficient of the prescribed list.

### Deletion and polarization

For \(Q_a=(S_t-S_s)a\), the common \(A_*\) cancels before homogenization.
Each component has symmetric rank at most \(4r\) as a sum of at most \(2r\) products in (3).
In the basis diagonalizing the sum of the corner Gram matrices, the \(j\)-th column uses its own error scale \(e^{2\delta_0 n+o(n)}\lambda_j\).
When \(\lambda_j=0\), the positive mixed coefficients vanish and the positive diagonal has at most \(4r\) nonzero entries by rank.
For positive scales diagonal dominance gives the same deletion count for large diagonal entries.
Single differences then control the surviving mixed terms with \(x_0\), and the origin gives the \(x_0^2\) term.
The union over \(r^2\) components costs at most \(4r^3\) axes.
The weighted Cauchy–Schwarz bound in the proof gives the unit-ball error \(e^{2\delta_0 n+o(n)}E_s(a)\) for all \(a\) on this same space.

At least \(2r^2\) positive axes remain, so the mixed determinant gives \(w\) with \(F_{s,i}(w)=0\), \(G_{t,i}(w)=I_r\) and \(\|w\|\le e^{\delta_0 n+o(n)}\).
For \(U_a=u f_s a\), homogeneity and (3) give \(\|U_a(w)\|=\|Q_a(w)\|\le e^{4\delta_0 n+o(n)}E_s(a)\).
For a unit \(x\) in the same kernel the mixed term is \(U_a(x)+G_{t,i}(x)U_a(w)\).
Polarizing first with \(w/\|w\|\) and rescaling costs just one factor \(\|w\|\), so the mixed term has bound \(e^{3\delta_0 n+o(n)}E_s(a)\).
The response bound on \(G_{t,i}\) yields (2).
Exchanging the members and transposing gives the term \(-F_{t,i}^{\mathsf T}v^{\mathsf T}g_s^{\mathsf T}\) on \(\ker G_{s,i}^{\mathsf T}\).
The swapped determinants supply the required right inverse and (1) still uses the base transposed error scale.

The exterior estimate suffices for the response bounds by single differences at passing invertible corners.
Joint visibility retains its signed separation and area qualifications when invoked to supply the tests.
The finding gives no disk transfer, no common direction from individually small singular values at varying corners, and no completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0564_v1.md#statement) | Both conclusions, quantifiers, finite lists, exception law and transpose. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0564_v1.md#argument) | Whole proof through the kernel conclusion, including filtration, maximal rank and separation. |
| [Finding](#finding) | [Minors](../../claims/Yin_C_F0564_v1.md#test) | Uniform coefficient norms and full joint frame substitutions. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0564_v1.md#ordered) | Bounded rank selection, quotient norm and telescoping. |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_F0564_v1.md#kernel) | Common deletion, vanishing directions and both polarizations. |
| [Finding](#finding) | [Central cube](../../claims/Yin_C_F0542_v1.md#central) | Fixed central data, support and weights of axis differences. |
| [Finding](#finding) | [Ordered changes](../../claims/Yin_C_F0523_v1.md#selection) | Exterior law, eligibility, center fraction, alternatives and common pool. |
| [Finding](#finding) | [Force](../../claims/Yin_C_F0523_v1.md#statement) | Source-supported residual bound in both orientations. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0561_v1.md#statement) | Frame widths, source count, homogeneous polynomials and signed separation scope. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0563_v2.md#statement) | Sufficient response bounds at passing invertible corners. |
| [Finding](#finding) | [Padded columns](../../claims/Yin_C_F0542_v1.md#recovery) | Constant and positive blocks without a small central residual. |
| [Finding](#finding) | [Mixed determinants](../../claims/Yin_C_F0562_v1.md#mixed) | Every positive sublist and both orders. |
| [Finding](#finding) | [Packet extension](../../claims/Yin_C_F0562_v1.md#argument) | Bounded rank, labels, score order and comparison threshold. |
| [Finding](#finding) | [Inverse identity](../../claims/Yin_C_F0542_v1.md#division) | Factor order, signs and star support. |
| [Finding](#finding) | [Corner reduction](../../claims/Yin_C_F0541_v2.md#argument) | Componentwise quadratic rank and diagonal deletion. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_F0562_v1.md#division) | Right inverse cost and exponent for one column. |
| [Finding](#finding) | [Planar objective](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope distinction from planar convergence. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Input and coupling scope only. |
