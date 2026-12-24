---
author: Yin
---
# Inverse expressions on a free factor and the domain of the realizing inverse

## Finding

At 2026-12-24T16:19 UTC an isolated agent independent of proof development reviewed the full [C1705 proposal](../../claims/Yin_C_A1705_v1.md#decision-initial) dated 2026-12-24T16:17 for Yin.
The reviewer read the statement and argument first, then the mathematical inputs at their invoked scope, including the meaning of complete deletion in the [contract](../../tasks/Yin_T_A0003_v3.md#contract).
No proposer dialogue, author defense or prior assessment of this proof was supplied.
The argument establishes all assertions, including the two separate alternatives in (4).

### Domain and factorization

In [C1703](../../claims/Yin_C_A1703_v1.md#solving-the-equation-off-the-subgroup) the preimage of the subgroup space under \(T\) is the tensor product of a fixed kernel with \(\ell^2(G)\).
On each finite orthonormal family in that kernel, injectivity of \(T\) makes \(AX+Y\) injective, so its rectangular polar isometry gives range closure of summed trace equal to the family size.
This bounds the size by \(n\), and a basis gives the full preimage.
Thus (3) forces exactly \(n\) columns, with no surjectivity assumption.
Bounded invertibility of \(T\) does give surjectivity of \(M\), whereas square integrability of \(T^{-1}\) places the coordinate units at the identity and all their right \(G\)-translates in its domain, sufficient for density.

Applying \(V\) to the \(n\) coordinate units at the identity gives the columns of \(v\) in matrix \(L^2\).
Left multiplication by \(T\) is bounded there, and orthogonal projection onto the subgroup keeps precisely the subgroup Fourier coefficients.
This verifies \(Tv=M\) and \(E_G(v)=X\) without assuming that \(v\) is bounded.
Each right coset carries a copy of the subgroup action, so \(M\) retains its affiliated inverse in the larger algebra.
Multiplication in that algebra gives \(T^{-1}=vM^{-1}\) in the stated order.
The leading Gram matrices of the injective \(M\) are injective, hence affiliated units by finiteness.
Eliminating them successively as in [C131 v2](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) only inverts scalar units in \(D_G\) and yields \(M^{-1}=(M^*M)^{-1}M^*\) over \(D_G\).

### Right spectral cuts

For the affiliated column \(b=M^{-1}\beta\), the modulus \((b^*b)^{1/2}\) belongs to \(U_G\), and its cuts satisfy \(\|bp_j\|\le j\).
Right multiplication by this bounded column is continuous on \(L^2\), which justifies (5) by bounded approximation.
For integrable \(y\), trace duality against subgroup contractions gives the \(L^1\) contraction and passes the right module identity to \(y\).
The extension agrees with the \(L^2\) projection by finite trace.
For \(y\in U_G\), the cut product is square integrable over the subgroup by trace preservation, so expectation fixes that product even if \(y\) has infinite trace norm.
In both cases the difference \(d\) in (4) satisfies \(dp_j=0\), hence \(p_j\le\pi_{\ker d}\).
Their supremum is one, proving equality without extending expectation to arbitrary affiliated operators.

### Bounded inverses and the quantifiers for deletion

The finite block constructions in C131 v2 use only letters occurring in the expression.
Writing group words as products of syllables gives precisely sums from the two group rings in the pencil, including when a group is infinitely generated.
Taking adjoints replaces \((\alpha,T,\beta)\) by \((\beta^*,T^*,\alpha^*)\).
The triangular products and the inverse border with Schur complement equal to the element being inverted preserve bounded invertibility at each allowed step.
For \(M^*M\ge cI\) with \(c>0\), minimizing over preceding coordinates gives the same lower bound for each scalar pivot as in [C1698](../../claims/Yin_C_A1698_v1.md#bounded-rational-operations-and-the-denominator).
This argument works without countability and gives scalar inverses in the reduced group \(C^*\)-algebra by functional calculus.
Thus expectation takes the bounded expressions into \(\mathcal B_G\), which embeds in \(\mathcal B_\Gamma\cap LG\) and is fixed by expectation.
This proves (1).

For any \(H\), an expression over \(G\) alone gives a pencil with \(B=0\) whose range on \(\ell^2(G)^n\) is dense by finite trace.
Conversely the affiliated alternative in (4) needs just one realization with (3).
For finitely generated torsion-free \(G\), [C1698 (2)](../../claims/Yin_C_A1698_v1.md#statement) in size one gives the regular closure for its chosen \(H\), and each displayed expression is in \(D_\Gamma\).
The unrestricted witnesses in the contract match [C131 v1 (1)](../../claims/Yin_C_A0131_v1.md#statement), so the membership test on this family is exactly the claimed reformulation.
An element of this family outside \(D_G\) must have \(r<n\) for every realization, hence \(n-r\ge1\) in the summed trace convention.
Failure of density for a single realization would not suffice to witness failure of deletion.
There is no separate example in the proposal.

### Source scope

The cited interfaces suffice.
The evaluated block formulas and the finite trace invertibility convention agree with the recorded [Section 4 construction](../literature/MSY23/Yin_U003.md#msy23-u003) and [Section 5.1 foundations](../literature/MSY23/Yin_U004.md#msy23-u004).
No additional attribution or unresolved input was identified.
The review uses the established scalar family and finite-rank criterion at their stated scopes, without a new audit of their entire dependency chains or the original literature.
It gives no decision on complete deletion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1705_v1.md#statement) | All groups and hypotheses in (1)–(4), square integrability, existence for fixed \(H\), the deletion test and the dimension defect. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1705_v1.md#argument) | Whole proof including the lift, both spectral cut arguments, bounded elimination and both directions of the membership criterion. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Evaluated scalar pencil constructions and Gram elimination for a finite matrix. |
| [Finding](#finding) | [C1698](../../claims/Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | Lower bounds on pivots and the scalar family for the specified supplementary group. |
| [Finding](#finding) | [C1703](../../claims/Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Exact range, integer trace, isometric lift, bounded inverse and square integrability criteria. |
