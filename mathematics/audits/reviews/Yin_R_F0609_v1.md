---
author: Yin
---

# Independent review of the common set when a color is missing

## Finding

At 2026-12-26T13:22 UTC I checked the full statement and argument of [Yin_C_F0605_v1](../../claims/Yin_C_F0605_v1.md#decision-isolated-candidate) as an isolated agent who had no role in developing the proof.
I received the fixed candidate, the specified dependencies and Task scope, and the review instructions.
I used no development discussion, author defense or earlier review finding.

**Verdict.** The argument proves the common set assertion with the stated quantifiers.
I found no mathematical gap requiring repair.
The set works simultaneously for the permitted attachments with the fixed core, defaults, matrix \(H\), isolated sites and designated colors.
The conclusion concerns identities on entire products of infinite sets.
It gives no probability estimate or completion of the bounded free inverse problem.

### The two projections

For \(q>1\), a nonzero vector in \(U_i\cap\ker D\) generates a line whose image span has dimension at most one, contrary to strict expansion.
The transpose test gives \(U_i'\cap\ker D^{\mathsf T}=0\).
For \(q=1\) every noise is nonzero, and the odd order hypothesis excludes \(D=0\) even when \(g=1\) and \(U_i=\mathbb C\).
The minimum of the lower norms of these restrictions over nonzero domains is positive whenever such domains occur, since the tuple is fixed and only finitely many colors can be omitted.
Both direct sums retain this bound, and transposition preserves the operator norm of the perturbation on \(I\).

Restrict first to vectors supported at \(Z\) whose coordinates at each \(i\) are killed by all \(B_j\) with \(j\ne j_i\).
The designated variables enter the rows at \(V\) in only one orientation.
In the scaling limit these rows test \(B_{j_i}\), forcing the coordinates on \(Z\setminus I\) to vanish by the joint noise kernel test.
The rows at \(I\) then see exactly \(H_{II}\).
The transpose uses the opposite orientation.
For each further list the leading rows separately test all colors on \(V\) and the remaining colors on \(Z\), leaving precisely the subspace tested inside the enlarged border.
Conjugating the transpose minors puts both tests in the same polynomial variables at each stage.
The product of the nonzero minors remains nonzero somewhere on the independent infinite sets, even with one scalar excluded per position.

Write \(\widehat F,\widehat G,\widehat H\) for the enlarged border blocks.
After prescribing one or two regular sites, one full list \(P\) remains disjoint from them.
Both \([\widehat G_P\ \widehat H]\) and \([\widehat F_P^{\mathsf T}\ \widehat H^{\mathsf T}]\) are onto, so the remaining coordinates at \(P\) and the border variables solve either constraint for arbitrary prescribed values.
An empty list requires only the invertible border test.
With \(n=m-|V|\), the border order is at most \(2qt\) and each list has at most \((2g-1)t\) sites, both below \(n^{1/3}\) for large \(m\).
The required graph conditions including the deletion budget are assumed for these lists.
This justifies the infinite product conclusion with rank at most \(4qt\).

### A single family and a uniform choice of tolerance

If \(V\ne\varnothing\) and no three choices are disjoint, the union of a maximal disjoint collection has at most \(2t\) sites and meets every choice.
When three disjoint choices exist, their regular complements cover every core edge.
The infinite sets determine unique lines, and the pairwise intersections have connected nonbipartite colors by the deletion hypothesis.
The restricted ranks are \(o(m)\), so comparison and normalization at one common site glue the families.
Restoring one deleted set costs at most \(2q|V|\) in rank.
For \(V=\varnothing\) one identity supplies the whole family directly, and if there is no identity the empty set suffices.

The comparison argument supplies an invertible site.
Even walks transport the products by phases because the two line directions are conjugate, and odd walks give the transpose signs.
Thus, for \(Q=\sum_j B_jB_j^*>0\), the matrices \(S_l Q S_l^*\) are identical at all sites.
This gives invertibility everywhere and upper and lower bounds on the Hilbert–Schmidt norms after normalizing one of them to one.

The block diagonal contraction with blocks \(K_{ll}/\|K_{ll}\|_{\rm HS}\) at nonzero blocks realizes the diagonal sum in the Hilbert–Schmidt pairing.
The trace norm bound and (2) give an average over \(A\) of order \(O(\sqrt t\,m^{-1/4})=O(m^{-1/6})\).
Changing the normalization to a minimizing site therefore gives defect at most \(2\eta+O(m^{-1/6})\) at \(D\).
Every limit for vanishing tolerance and growing \(m\) has norm one and satisfies (1) after fixing the signs on a subsequence.
Its transpose kernel maps under all coefficients into its kernel of equal dimension, so strict expansion forces invertibility.
This excludes odd \(q\) under the stated hypothesis and odd rank of \(D\) by even rank of an alternating matrix.
In the remaining case compactness bounds the least singular value away from zero for all sufficiently small tolerances and large sizes, since any sequence violating this would give a singular limit.
The identity with \(Q\) transfers the bound to all sites.
These bounds remain valid when the tolerance is subsequently reduced.

### The first parity test

The stacked matrix in the proof is fixed before testing any further attachment and has rank at most \(6qt+qt+qt\).
The sites of a column basis therefore number at most \(8qt\), within the stated bound in either construction of \(D_0\).
Assume all its chosen column sites are avoided by the incident variable edges.
The full core pivots test every noise off \(I\) and leave only the two restricted tests on \(I\), by the same scaling argument.
The full core has its own assumed graph conditions, at most \(gt\) pivot sites and border order \(qt\).
Polynomial restriction extends the identity to independent parameters on the core lines.
Since \(K\) is constant there and \(6qt<m^{2/3}\), the second alternative of the affine result gives (5) for this same family and generic nullity one.
No new projection hypothesis on the full core is needed.

The map \(G\) followed by the quotient modulo \(\operatorname{im}H\) is onto by the row test, so \(X\) has codimension \(f\).
Taking \(x=0\) in (5) shows that \(SF(\ker H)\) annihilates \(X\), and the column test and invertibility of \(S\) give its dimension \(f\).
Hence \(SF(\ker H)=X^\perp\).
For a linear lift \(x\mapsto(x,y(x))\), (5) makes the form \((x',x)\mapsto (x')^{\mathsf T}S(M_C x+F y(x))\) alternating.
Over the function field of the core parameters, a vector in its radical satisfies \(S(M_C x+F y(x))=SFz\) for some \(z\in\ker H\).
Subtracting \(z\) from the lift gives a full kernel vector.
Conversely every full kernel vector differs from the chosen lift by such a correction, and projection is injective since \(\ker F\cap\ker H=0\).
Thus even rank and generic nullity one give \(qm-f\) odd and hence \(f\) odd.
This uses no nullity assertion at the special core values in (2).

### Correcting the defaults and testing parity again

The selected columns span the image of the entire stack, so the correction on \(D_0\) is linear and kills all three outputs simultaneously.
No changed crossing coefficient meets the correction, and distinct endpoints keep every unselected changed coefficient off the prescribed support.
Consequently \(u_{ij}/d_{ij}\) contributes \(B_j u_{ij}\) to \(Gx\) and the phase \(\bar d_{ij}/d_{ij}\) to the bilinear pairing with \(SF\).
This proves (6) without size restrictions on the defaults or a lower bound on the differences.

At an isolated site the annihilator of \(\operatorname{im}L_i+\operatorname{im}D\) is \(U_i'\cap\ker D^{\mathsf T}=0\), and \(\ker J_i\cap\ker D=U_i\cap\ker D=0\).
Hence the quotient map after \(L_i\) has a right inverse and \(J_i\) restricted to \(\ker D\) has a left inverse.
These give separate nonzero determinant polynomials in \(P_i\), whose product allows one choice for both tests.
The full noise tests give the same conclusion off \(I\).
In (7) the quotient first forces the auxiliary vector to vanish and the restriction then kills the vector in \(\ker D\).
The compact family of phases and uniformly bounded invertible site matrices with bounded inverses preserves each required kernel.
A finite cover therefore permits choices of \(P_i\) with one inverse bound for (7).
The direct sum has the same bound, so a single further reduction of \(\eta\) handles the perturbation by \(H_{II}\) for every size of \(I\).
In the kernel of (8) the second output first kills \(y\) off \(I\), the perturbed sum kills both variables on \(I\), and the other first equations kill \(v\) off \(I\).
No bound on the remaining blocks of \(H\) enters.

By invertibility of (8), \(a\) parametrizes all pairs with first output zero bijectively.
Putting \(v=Ta\) in (6) gives \(a^{\mathsf T}(T^{\mathsf T}+T)a'=0\) for arbitrary \(a,a'\).
The parameters in \(\ker T\) correspond exactly to \((y,0)\) with \(Hy=0\).
Both \(q\) and \(f_0\) are even, so \(d\) is even and this same \(f\) must be even, a contradiction.
The argument includes \(I=\varnothing\), \(I=Z\), \(D=0\) when allowed, and \(f_0=0\), for which (7) reduces to \(D\) and even \(d=0\) is harmless.

**Source scope.** I checked the applications of the fixed project results below and the arguments used for projection, comparison and strict expansion.
I treated their established general conclusions as inputs without a fresh audit of their entire dependency chains.
I found no additional substantive external input or missing attribution in this deduction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0605_v1.md#statement) | All quantifiers, fixed data, smallness and graph hypotheses, and the simultaneous set bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0605_v1.md#argument) | Whole argument beginning with the two restricted rank tests and all three lists. |
| [Finding](#finding) | [Family](../../claims/Yin_C_F0605_v1.md#family) | Gluing, normalization, uniform limits and the parity of the drift rank. |
| [Finding](#finding) | [Core form](../../claims/Yin_C_F0605_v1.md#core) | Column sites, affine recovery and the radical over the function field. |
| [Finding](#finding) | [Default terms](../../claims/Yin_C_F0605_v1.md#equations) | Common correction and both orientations of the coefficient differences. |
| [Finding](#finding) | [Border form](../../claims/Yin_C_F0605_v1.md#parity) | Simultaneous choices, uniform perturbation and identification of the second kernel. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free invertibility as motivation only. |
| [Finding](#finding) | [Attachment data](../../claims/Yin_C_F0602_v1.md#attachments) | Core, coefficient spaces, disjoint lists and deletion assumptions. |
| [Finding](#finding) | [Infinite products](../../claims/Yin_C_F0602_v1.md#statement) | Enlarged border hypotheses, lines and rank bound. |
| [Finding](#finding) | [Pivot tests](../../claims/Yin_C_F0602_v1.md#pairing) | Oriented minors and projections after prescribing two sites. |
| [Finding](#finding) | [Overlaps](../../claims/Yin_C_F0602_v1.md#overlap) | Comparison on complements and rank cost of restoration. |
| [Finding](#finding) | [Bordered affine result](../../claims/Yin_C_F0601_v1.md#statement) | Graph and rank requirements, second alternative, nullity one and constrained identity. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0601_v1.md#gradient) | Transport on connected nonbipartite colors, invertible site and uniqueness on large intersections. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Expansion on proper spaces and nonzero noise hypotheses. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_F0424_v1.md#pairs) | Transpose expansion, joint noise kernels and image spans. |
| [Finding](#finding) | [Kernel test](../../claims/Yin_C_F0598_v1.md#uniqueness) | Invertibility for the exact limiting identities. |
