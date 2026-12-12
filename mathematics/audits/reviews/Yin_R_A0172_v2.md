---
author: Yin
---

# Independent review of exact subgroup supports and graph descent

## Whole finding

At 2026-12-12T19:31 UTC I independently reviewed for Yin the complete [statement](../../claims/Yin_C_A0158_v2.md#statement) and [argument](../../claims/Yin_C_A0158_v2.md#argument) of the [12 December candidate](../../claims/Yin_C_A0158_v2.md#decision-exact-subgroup-supports).
I had no part in developing or repairing the proof.
I received the fixed worktree version and the review scope, without development dialogue, drafts, defenses or earlier findings on this candidate.
I first reconstructed the implications and applications from their hypotheses and the mathematical inputs, then consulted the earlier reviews of those inputs.
The proof establishes all three equivalent conditions, their consequence for the actual intersection and both classes of applications.
I found no missing mathematical premise at this scope.

### Relative inverses, coordinates and tensor relations

The right cosets \(Hg\) give identical copies of the subgroup representation, including its spectral projections and affiliated inverses.
Thus full initial and final support are reflected as well as preserved.
The inherited involution is positive definite in every subring used here.
Uniqueness of the relative inverse in the larger matrix ring identifies the inverses computed in any of the smaller regular rings, including rectangular inverses by zero padding.
This proves the required closure under relative inverses in the intersection and the inclusion \(R_H\subseteq R_G\).

In (3), writing \(e=x^{[-1]}x\) and \(f=xx^{[-1]}\), the two equations give \(ey=y\) and \(f(xy-v)=0\).
Hence \(xy=fv\) and \(y=x^{[-1]}v\).
Conversely this \(y\) belongs to \(eU_G=x^*U_G\) and satisfies the second equation, also for \(x=0\).
Applying the same construction to \(x^*\) handles adjoints.
Every expression uses finitely many ring operations and relative inverses, irrespective of how many generators \(G\) needs.
The resulting homogeneous system for a projection \(r\) has output module \(rU_G^n\) since all input columns are allowed.

For bounded positive \(a\), an \(H\)-projection dominates \(s(a)\) exactly when its complementary compression of \(a\) vanishes.
Bimodularity and faithfulness allow this to be tested on \(E_H(a)\).
With \(a=LpL^*\), the null space of the expectation consists of the \(\xi\) with \(Q_H(p)L^*\xi=0\), giving (4).
For the kernel projection \(p\) of the auxiliary system the coordinate image over \(U_G\) is exactly \(\operatorname{lp}(Lp)U_G^n\) by the relative inverse.
Thus (4) and regularity of \(E\) transfer condition 2 to \(r\), without assuming closed Hilbert space image.
The converse uses \(1-X^{[-1]}X\) for each group-ring kernel.

The largest \(H\)-projection below \(p=\pi_{\ker X}\) is \(q=1-Q_H(1-p)\).
For a column over \(U_H\), its left support lies over \(M_H\), so \(Xv=0\) is equivalent to \(qv=v\).
Condition 1 then gives \(q\) over \(E\), allowing the entries in \(qv\) to move across the balanced tensor sign in the indicated order.
The coefficients become those of \(Xq=0\) for the row of first factors.

Conversely \(E\) contains \(\mathbb C\), and the algebraic quotient by the span of the balancing relations gives a finite identity (6) for each row and each fixed solution.
Expansion in a basis of the finite span of first factors uses only complex scalars and left multiplication by the \(e_j\) on the other side.
Separate auxiliary columns for different rows leave the same \(v\) in all rows.
Multiplication of each identity sends every lifted solution to an element of the original kernel.
The coordinate projection of this new kernel over \(U_H\) is therefore a module contained in \(qU_H^n\) and containing \(v\).
Its range projection is over \(E\) by rectangular regularity.
Applying the construction to the finitely many columns of \(q\) suffices, since their span over \(U_H\) equals \(qU_H^n\).
Concatenation realizes the requisite join, even for \(q=0\).
Taking \(X=r\) a projection gives \(q=1-Q_H(r)\), as needed for condition 1.

For \(x\in R_G\cap U_H\), the kernel of \((x,-1)\) already comes from \(H\), so its projection equals \(q\).
For \(V=(1,x)^{\mathsf T}\), the projection \(V(V^*V)^{-1}V^*\) has first column \((h,xh)^{\mathsf T}\), where \(h=(1+x^*x)^{-1}\).
The affiliated unit \(h\) has relative inverse \(h^{-1}\) in \(E\), giving \(x=(xh)h^{-1}\) even when \(x\) is unbounded.
This proves equality with the intersection as a consequence of the conditions.

### The separable case

Finite intersections of preimages of finite quotient images of \(H\) exclude successively every element outside \(H\), with a constant tail allowed.
In the left-coset representation for \(G_i\), the identity corner of a translation is its subgroup expectation.
Normality extends this to \(p\), and functional calculus gives the represented kernel of the finite matrix over \(\mathbb CG_i\).
Taking the support of the corner therefore gives \(Q_i\) over \(R_{G_i}\).
Least domination orders these projections increasingly, and every tail supremum lies in the corresponding subgroup algebra.
Fourier support puts the common supremum over \(M_H\), where minimality identifies it with \(Q_H(p)\).
Finite length of \(R_G^n\) stabilizes their image modules, and equal image modules of projections give equal projections by mutual absorption.
This puts the support over \(R_G\cap U_H\).
For torsion-free \(G\) with complex strong Atiyah, the division-ring criterion gives \(R_G=D_G\), and inverse reflection makes the intersection a division ring.
Stabilization in this proof need not locate the entries in \(D_H\).

### The two vertex supports

Matrix amplification preserves freeness by expanding alternating products of centered entries.
The kernel projections of \(L_iQ\) are \(e_i+1-Q\), with meet \(p+1-Q\) of full expected support.
The [independent two-row review](Yin_R_A0020_v13.md#whole-finding) applies to this calculation.
In particular, the [BBL21 boundary theorem](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) is used only with boundedly invertible expectation.
For full support alone, adjoining the base spectral cut below \(t\) to both projections gives the lower bound \(t/2\) for the expectation of the enlarged meet.
The trace of the cut tends to zero, forcing the original join to be the identity.
This also agrees with the [checked trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) using \(X_j-b_j\).
Subtracting the complementary summand gives the stated trace of \(p\).

Now \(f=s(E_{M_1}(p))\) lies between \(p\) and \(e_1\) by least domination.
Hence \(f\wedge e_2=p\), and the rows \(1-f,1-e_2\) have that same kernel and expected support \(Q\).
Their restricted kernel projections are \(f,e_2\), since both are below \(Q\).
The second trace computation forces \(\operatorname{tr}(e_1-f)=0\), so \(f=e_1\).
Exchanging the two indices gives (7) for both vertices, including \(Q=0\).

### Omitted edges and iteration

I checked the [graph proof](../../claims/Yin_C_A0145_v1.md#argument) and reused its [independent review](Yin_R_A0170_v1.md#graphs-of-groups) only for the edge restriction, normal forms, linearization and HNN model.
For the optional action hypothesis, the [coset estimate](../../claims/Yin_C_A0119_v1.md#exact-solutions-supported-on-finitely-many-cosets) bounds the missing kernel trace by \(m\sum_{s\in S}|sF\triangle F|/|F|\) on a selected orbit.
One closed span uses the translates from all the orbits, so that orbit may vary as the bound tends to zero.
Each \(C\cap xKg\), if nonempty, lies in a translate of \(C\cap g^{-1}Kg\), finite by the pointwise stabilizer assumption.
The restricted vectors are therefore group-ring columns, with right \(C\)-invariant span dense in the range of \(s(E_C(p))\).
Finite length over \(D_C\) selects finitely many generating columns whose range projection fixes them all and lies in \(M_n(D_C)\).
This argument requires no vertex division-ring assumption and can be applied separately at each omitted edge.

For an amalgam, alternating centered group-ring terms have product supported off the edge by normal form.
This gives freeness by normality and weak density in each variable.
Splitting a word forces the added coordinate uniquely and decreases the total number of multiplications.
Stacking the additive rows next forces the extra output to equal \(Y_1x=-Y_2x\).
The edge hypothesis applies to this actual enlarged group-ring system.
Its \(Q\) is over both vertex regular closures, so (7) computes each vertex support there using only the corresponding row.
Formula (4) then deletes all auxiliary coordinates.

For the HNN relation \(tC_2t^{-1}=C_1\), conjugating by \(\operatorname{diag}(1,t^{-1})\) places \(C_2\) in the second diagonal corner and gives \(t e_{12}\) off the diagonal.
Its adjoint and the first algebra's matrix units supply both stable letters in all required corners.
The reversed incidence has the same condition 2 by unitary conjugation of the kernel and expectation.
After block linearization of \(X_{ij}I_2\), each diagonal block of the base expectation is a compression of the full entrywise \(C_i\)-expectation of the stacked kernel.
By (4) its support belongs to the matrix ring over \(R_{C_i}\).
The assembled support and first row are consequently over \(R_A\) in ordinary coordinates.
The first algebra's expectation is entrywise \(E_A\), so (7) followed by (4) retains the original kernel on one copy.
The common trace scaling on both copies does not change supports.

The [DW13 normal forms](../../claims/Yin_C_A0377_v2.md#normal-form-source), with the [recorded source inspection](Yin_R_A0304_v2.md#review-arrangement-and-inputs) of arXiv v3, pp. 20–25, apply to the injective edge maps.
Proposition 3.7, Corollary 3.9 and Remark 3.13(ii) give the tree presentation, vertex inclusions and survival of reduced edge sequences.
Starting with the specified subtree and retained letters, order the remaining tree edges outward from the subtree so that each attaches one new vertex, then add the remaining stable letters.
Kernels and expectations restrict at each inclusion by coset decomposition, and the same actions restrict for finite sets in the intermediate group.
Every \(H\)-projection above \(p\) is above \(Q_A(p)\) for \(H\le A\), proving the composition formula.
It also covers the identity inclusion when no edge is omitted.

### Free factors, sources and limits

The trivial edge qualifies by the one-point action.
Thus \(R_{A*B}\cap U_A=R_A\), and \(D_{A*B}\subseteq R_{A*B}\) gives the second containment in (2).
If \(D_A\) is regular, its adjoint stability and inherited proper involution give \(D_A=R_A\).
The inclusion \(D_A\subseteq D_{A*B}\) follows from preservation of actual inverses, without regularity of \(D_B\).

The [original C131 review](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
I checked the needed equivalence independently.
[JZ19, Propositions 6.1 and 4.2](../literature/JZ19/Yin_U001.md#epic-rank-linearization) give the tensor equality for the generated regular closure and the reverse implication by its dominion in the affiliated ring.
Indeed multiplication of the two legs under any maps agreeing on that closure is balanced over the group algebra.
Balancing a word telescopes into the generator relations, including inverses by substituting the inverse on both adjacent legs with a minus sign.
The [outer denominator and tensor calculations](../../claims/Yin_C_F0068_v1.md#2-an-affiliated-tensor-criterion) apply before any uniqueness assertion.
Include \(u\) in both lists and write \(V\) for the row of first factors and \(W\) for the column of second factors.
Then \((1+VV^*)^{-1/2}\) and \((1+W^*W)^{-1/2}\) are bounded, invertible in the affiliated ring and clear the indicated sides.
The map \(\Theta(v\otimes w)\xi=v\tau(w\xi)\) intertwines the generator differences with the right-multiplication commutators by traciality.
Negating the resulting tuple gives \(sP_e b-aP_e t\).
In reverse every finite-rank operator has such an algebraic tensor in two \(L^2\) factors, and canceling the outer units after balancing gives the equality for the same \(u\).
Hence for finite markings the [unrestricted equation](../../tasks/Yin_T_A0003_v3.md#contract) has the same truth value on each \(u\in U_A\) before and after the free product.
The witnesses may change.

I found the source coverage adequate for these uses.
I checked the recorded edition-specific statements and their applicability, reusing the cited source inspections and the unchanged portions of the independent findings.
The external theorems, including LL18 Theorem 2.3(3) for the actual complex regular representation and Ueda's arXiv v4 Proposition 2.1, are accepted at those scopes without a new audit of the original proofs.
The [earlier support theorem](../../claims/Yin_C_A0158_v1.md#statement), [compatible graph theorem](../../claims/Yin_C_A0377_v8.md#statement) and [finite-edge comparison](../../ledger/Yin_L_A0001_v1.md#known-positive-results) supply no extra premises.
This review makes no priority finding and establishes no general identification of an enlarged coefficient field with the edge division closure.
For arbitrary torsion-free groups the argument leaves open complex rank integrality and absence of zero divisors.
For finitely generated torsion-free groups it leaves open whether the unrestricted equation always detects the division closure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0158_v2.md#statement) | All quantifiers, equivalent conditions, intersection, separability, graph and free-factor assertions. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0158_v2.md#argument) | Entire proof through (1)–(7), both cut constructions, composition, applications and limits. |
| [Whole finding](#whole-finding) | [Regular closures](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, relative inverses, iterative closure and matrix regularity. |
| [Whole finding](#whole-finding) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup embedding, supports, preservation and reflection of units. |
| [Whole finding](#whole-finding) | [Finite index](../../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) | Coset matrices, identity compression and preservation of kernel projections. |
| [Whole finding](#whole-finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) in the torsion-free complex case. |
| [Whole finding](#whole-finding) | [Two-row proof](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | General free projections, arbitrary expected support and the two uses of the trace identity. |
| [Whole finding](#whole-finding) | [Graph proof](../../claims/Yin_C_A0145_v1.md#decision-graph-regularity) | Action estimate, stabilizers, finite-length argument, group inclusions, linearization and HNN compression only. |
| [Whole finding](#whole-finding) | [Ueda's model](../literature/Ued08/Yin_U001.md#ued08-u001) | Proposition 2.1 with the two specified diagonal subgroups and trace-preserving expectation. |
| [Whole finding](#whole-finding) | [Finite-rank criterion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular-closure membership and existence of a bounded fraction pair and finite-rank tuple for the same affiliated element. |
