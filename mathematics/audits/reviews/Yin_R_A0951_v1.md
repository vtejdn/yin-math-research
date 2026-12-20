---
author: Yin
---

# Nullity of a rectangular pencil and the eigenmodules of its corner

## Finding

At 2026-12-20T17:16 UTC I independently reviewed for Yin the [open version of 2026-12-20T17:13 UTC](../../claims/Yin_C_A0993_v1.md#decision-initial).
I had no part in developing the proof.
For this initial review I received the fixed claim, its named inputs, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I checked the statement and argument against the cited passages and formed my findings before consulting the reviews of the supporting claims.
I received no earlier verdict on this claim, development discussion or author defense.

The entire argument establishes (1)–(3), the minimum, the asserted ring of definition and compatibility with central cuts.
This finding concerns the pencil lemma alone.

### Coefficients and limits

The [relative inverse identities](../literature/JZ19/Yin_U001.md#regular-closure-definitions) apply to the unital star-regular subring with the inherited involution.
Uniqueness identifies its relative inverse with the ambient one.
In the [column construction](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the orthogonal remainders give \(XV=XX^\dagger\) with \(V\) over that ring.
Applying the construction to \(X^*\) gives \(X^\dagger X\) there too, so \(X^\dagger=(X^\dagger X)V\) has entries in the ring.
This works for rectangular affiliated matrices, including zero remainders, without adjoining complex parameters.
The range on affiliated columns is the full final support module since \(XX^\dagger\) fixes it.
Initial and final supports have equal summed traces by polar decomposition.

In [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits), the last two terms reduce to \(X^\dagger(I-YY^\dagger)\) and \(-(I-X^\dagger X)Y^\dagger\) for the pair \(X,Y\).
Expansion of the first gives the stated difference of inverses.
The three terms have ranks at most \(\operatorname{rk}(X-Y)\) each.
This proves the required continuity in any finite tracial algebra, including for the rank closure of the generated ring.
Supports follow by products, finite joins by concatenation and meets by complements.
Matrix convergence agrees with entrywise rank convergence by coordinate compression and subadditivity.
For nested projections the rank of the difference equals the absolute trace difference.
Thus normality gives both the limits in (4) and the decreasing limit of the finite intersections defining \(L\).
In particular passing to the limit in both recursions gives (5) without finite stabilization.

### The tensor substitution and quotient

The [finite-trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) applies also in the product and its finite matrix algebras.
Bounded spectral truncations converge there because the omitted supports have trace tending to zero.
Continuity of multiplication passes the intertwining identity
\[
 (X\otimes I_d)(I_b\otimes Z)=(I_a\otimes Z)(X\otimes I_d)
\]
to all affiliated \(a\)-by-\(b\) matrices \(X\) and affiliated \(Z\).
Amplification preserves the relative inverse equations and hence the supports, multiplying the summed dimensions by \(d\).

The two recursions preserve inclusions.
At the first step \(D P_1\) has image \(Q_1\) since \(A P_1=0\).
At step \(j>1\), the \(Z\)-term sends \(P_j\) into \(Q_{j-1}\), already in the image of \(D\) on \(P_{j-1}\).
Subtracting that term within the image on \(P_j\) recovers every \(B\)-output there.
Both terms land in \(Q_j\), giving equality.
The rank of \(D((P-P_j)\otimes I_d)\) is at most \(d\dim(P-P_j)\).
Continuity of final supports therefore gives surjectivity onto the amplified \(Q\) on affiliated columns.

For \(x\) in the amplified \(H\) with \(KDx=0\), the vector \(Dx\) lies in \(Q\).
There is \(p\) in the amplified \(P\) with \(Dp=-Dx\), so \(x+p\) lifts \(x\) to \(\ker D\).
The kernel of \(H\) restricted to \(\ker D\) is the kernel on \(P\), of dimension \(d(\dim P-\dim Q)\).
Equality of the support traces for this restricted map gives (6).

### The corner and its eigenmodules

The kernel of \(KA\) is \(P\) by (5), so \(A'=KAH\) has initial support \(H\).
Writing \(F=A'(A')^\dagger\le K\), multiplication by \(K-F\) and \((A')^\dagger\) yields (7) with the indicated minus sign.
Conversely \(Cx=0\) gives \(FB'x=B'x\), so applying \(A'\) to the second equation recovers the quotient equation.
For a solution, \(CT_0^j x=(I_a\otimes Z^j)Cx=0\) with identity amplifications understood.
The finite intersections amplify exactly and their rank limit is the amplified \(L\).
Shifting the tests by one gives \(T_0 L=L T_0 L\), so compression loses no equation on \(L\).
This gives (2) and its scalar specialization.
For the upper Jordan block put \(S=T-\lambda L\).
The equations are \(x_{i+1}=Sx_i\) for \(i<j\) and \(Sx_j=0\).
Projection onto the first coordinate and the column \((L,S,\ldots,S^{j-1})^{\mathsf t}\) are inverse on the indicated kernels, proving (3) with no extra factor on the power kernel.

Central restriction preserves the relative inverse equations and both monotone limits, even for a central projection outside \(E\).
Testing (1) on every central projection separates the center-valued traces.
For any finite list of distinct parameters, scalar interpolation in the ambient corner with unit \(L\) separates the eigenmodules, exactly as in [C488](../../claims/Yin_C_A0488_v1.md#other-matrices-fields-and-eigenvalues).
Their sum is direct without orthogonality and has dimension at most \(\dim L\).
For each positive integer \(n\), only finitely many can have dimension at least \(1/n\).
This proves attainment of the minimum off a countable set without the determinant hypothesis of C488.
If \(A=0\) then \(P=I\) and \(L=0\), leaving the constant nullity of \(B\).
If \(B=0\) then \(P=\ker A,\ Q=0,\ L=H,\ T=0\), giving the full input at scalar zero and the kernel of \(A\) elsewhere.
The argument also gives zero internal nullity whenever \(L=0\).

### Source checks

I checked [IKQS13, arXiv:1307.6429v2, Definition 4, p. 6](../../literature/pdf/IKQS13--arxiv-v2.pdf#page=6) against (4).
Its second sequence is \(Q_{j+1}=B(A^{-1}(Q_j))\) for the spaces spanned by the respective coefficients.
The description as one-dimensional applies when the respective coefficient is nonzero.
A zero coefficient spans the zero space, which the same definition allows.
The [bounded cyclic comparison](../../claims/Yin_C_A0534_v1.md#the-two-increasing-sequences) inserts an automorphism before applying \(B\).
Both references supply context only.

I compared the relevant arguments with [R791](Yin_R_A0791_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations), [R430](Yin_R_A0430_v1.md#transcendental-rank-finding) and [R477](Yin_R_A0477_v1.md#finding) at their original scopes.
I accept the recorded JZ19 and FK86 inputs at the cited passages without re-auditing the original proofs.
The cited sources cover the uses checked here.
I found no unresolved mathematical or source dependency.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0993_v1.md#statement) | All hypotheses and conclusions, including the ring of definition, central cuts, minimum, tensor variables and Jordan blocks. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0993_v1.md#argument) | Whole argument through (1)–(7), both monotone limits, quotient dimensions, invariant intersection and all cited interfaces. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Relative inverses, rectangular matrix closure and operations on affiliated columns. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Intrinsic inverses and generation of a star-regular subring in Propositions 3.2 and 3.4. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Formula (8), rank continuity and monotone limits in finite trace. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Sections 1.2 and 1.4–1.5 for the finite-trace algebra and measure continuity. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#other-matrices-fields-and-eigenvalues) | The finite interpolation argument alone. |
| [Finding](#finding) | [C534](../../claims/Yin_C_A0534_v1.md#the-two-increasing-sequences) | Comparison with increasing projections in a bounded cyclic extension. |
| [Finding](#finding) | [IKQS13 v2](../../literature/pdf/IKQS13--arxiv-v2.pdf#page=6) | Definition 4 for the second Wong sequence in finite dimensions. |
