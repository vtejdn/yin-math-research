---
author: Yin
---

# Kernel-projection cross corners and their exact rank cost

## Statement

Let \(G\) be a finitely generated discrete group, put \(A=\mathbb CG\), \(M=\mathcal N(G)\), \(U=U_G\), and let \(D=D_G\) be the actual division closure of \(A\) in \(U\).
For \(x\in D\), let \(z=x^{[-1]}\), \(p=1-zx=p_{\ker x}\), and \(q=zx=1-p\).
Fix a finite symmetric marking \(S\subset G\setminus\{e\}\) and a finite identity
\[
 \delta x=\sum_{g\in S}\Psi_g(c_g),\qquad
 c_g\in D\otimes_{\mathbb C}D,\qquad
 \delta x=x\otimes1-1\otimes x,
\]
where \(\Psi_g(l\otimes r)=lg\otimes r-l\otimes gr\).
Such an identity exists by the finite ring-and-unit-inverse construction for \(x\), with finite word telescoping on the chosen marking.
Let \(k_g\) be the complex tensor rank of \(c_g\), set \(a_g=z c_g p\), and let \(\kappa_g\) be the complex tensor rank of \(a_g\).
Outer multiplication is used on these tensors.
Then
\[
 \begin{split}
 a_g&\in qU\otimes_{\mathbb C}Up,\qquad \kappa_g\le k_g,\\
 q\otimes p&=\sum_{g\in S}\Psi_g(a_g),\\
 \delta p&=-\sum_{g\in S}\Psi_g(a_g+Ja_{g^{-1}}),
       \qquad J(v\otimes w)=w^*\otimes v^*.
 \end{split}
\]

Choose minimal corner decompositions \(a_g=\sum_j e_{gj}\otimes f_{gj}\), with \(e_{gj}\in qU\), \(f_{gj}\in Up\), and define
\[
 c=\left(1+\sum_{g,j}(e_{gj}e_{gj}^*+f_{gj}^*f_{gj})\right)^{-1/2}.
\]
This is a positive injective contraction in \(M\), commutes with \(p\), and makes all \(ce_{gj}\) and \(f_{gj}c\) bounded.
For the finite-rank identification \(\Theta(v\otimes w)\xi=v\tau(w\xi)\), put
\[
                 K_g=\Theta(ca_gc),\qquad T_g=K_g+K_{g^{-1}}^*.
\]
If \(\rho_g\) denotes right multiplication by \(g\) and \(P_e\) is projection onto the constants, these actual bounded finite-rank operators satisfy
\[
 \begin{split}
 \sum_{g\in S}[\rho_g,K_g]&=cqP_e pc,\\
 \sum_{g\in S}[\rho_g,T_g]&=cP_e(pc)-(cp)P_e c,\\
 T_{g^{-1}}&=T_g^*,\qquad
 p=c^{-1}(cp)=(pc)c^{-1}.
 \end{split}
\]
Thus \(s=t=c\), with both fraction numerators equal to \(cp=pc\), gives an original finite-rank witness for the kernel projection.
No membership of \(p,z,c\) in \(D\) is assumed or concluded.

The ranks of this constructed tuple obey the exact equalities
\[
 \operatorname{rank}_{\mathbb C}K_g=\kappa_g,\qquad
 \operatorname{rank}_{\mathbb C}T_g=\kappa_g+\kappa_{g^{-1}},\qquad
 \sum_{g\in S}\operatorname{rank}_{\mathbb C}T_g
                       =2\sum_{g\in S}\kappa_g
                       \le2\sum_{g\in S}k_g.
\]
When \(0<p<1\) and every \(g\) with \(a_g\ne0\) has infinite order, \(\sum_g\kappa_g\ge2\); therefore this automatic paired construction has total rank at least four.
The infinite-order condition holds for torsion-free \(G\).

There is an external-rank version.
Let \(H=\langle h\rangle\) be infinite cyclic and \(B=\mathbb C(h)\).
For every \(g\in S\setminus H\) with \(a_g\ne0\), assume that every nonzero element of both \(B+gB\) and \(B+Bg\) is an affiliated unit.
If \(0<p<1\), then
\[
 \sum_{g\in S\setminus H}\kappa_g\ge2,\qquad
 \sum_{g\in S\setminus H}\operatorname{rank}_{\mathbb C}T_g
              =2\sum_{g\in S\setminus H}\kappa_g\ge4.
\]
No bound is imposed on the finite contribution at labels in \(H\).
These lower bounds concern only the specified automatic paired tuple.
They are not lower bounds for every possible original witness of a projection and do not rule out a different construction with other ranks.

The cross-corner rank-one boundary and its equivalence with rational separation are the retained [C157 v1](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) input.
This version supplies the direct construction and its exact rank accounting.
It proves neither that the separating projection belongs to \(D\), nor a reduction of arbitrary rational inputs to the external-rank-at-most-three regime, nor completion of A0003.

## Argument

### What is new in this check and what is already retained

The proposed passage from a projection to one cross-corner rank-one boundary is already established in [C157](../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking).
Its [rational-separator formulation](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) is equivalent to complete deletion, not an independently easier sufficient theorem.
The bounded calculation here gives a direct construction from a specified rational scalar \(x\), keeps the exact ordinary ranks through a projection-commuting denominator, and identifies why that automatic construction cannot be fed into the three-rank results.
It supplies no new general rationality claim for kernel projections.

Let \(A=\mathbb CG\), \(M=\mathcal N(G)\), \(U=U_G\), and \(D=D_G\).
Take \(x\in D\), let \(z=x^{[-1]}\) be its actual relative inverse, and put
\[
                   p=1-zx=p_{\ker x},\qquad q=zx=1-p.
\]
The cases \(p=0,1\) are already rational.
The interesting case below is \(0<p<1\).
The relative inverse \(z\) and the projection \(p\) belong to the regular closure by [C131](../claims/Yin_C_A0131_v1.md#which-rationality-is-detected); they are not assumed to belong to \(D\).

### A direct normalized identity from the rational scalar

Choose a finite symmetric marking \(S\subset G\setminus\{e\}\) containing the labels needed for a rational expression for \(x\).
The finite scalar ring-and-unit-inverse expression in [C131 v2](../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) gives a finite identity
\[
                  \delta x=\sum_{g\in S}\Psi_g(c_g),
                      \qquad c_g\in D\otimes_{\mathbb C}D,
                                                               \tag{1}
\]
where \(\delta x=x\otimes1-1\otimes x\).
Indeed the identities for \(\delta(ab)\), \(\delta(a^{-1})\), and finite word telescoping preserve rational primitive factors.
This construction uses only closure under actual unit inverses; it does not assume that the whole \(D\) is a division ring.
Let \(k_g\) be the complex tensor rank of \(c_g\).
These finite numbers depend on the expression and marking.
Nothing in this construction bounds their sum, or the number of auxiliary coordinates in an affine realization, by three.

The relative inverse gives
\[
                   zx=q,\qquad xp=0,\qquad qz=z.
\]
Consequently one has the exact cross-corner identity
\[
                      q\otimes p=z(\delta x)p.             \tag{2}
\]
Put
\[
                         a_g=z c_g p
                         \in qU\otimes_{\mathbb C}Up.
\]
Outer multiplication preserves the boundary label, so (2) becomes
\[
                         q\otimes p=\sum_{g\in S}\Psi_g(a_g).
                                                               \tag{3}
\]
Write \(\kappa_g=\operatorname{rank}_{\mathbb C}a_g\); then
\(\kappa_g\le k_g\).
The inequality permits rank loss under the nonunit support compressions.

For the conjugate-linear flip \(J(v\otimes w)=w^*\otimes v^*\),
\[
                         J\Psi_g(a)=-\Psi_{g^{-1}}(Ja).
\]
Applying it to (3) and subtracting the original cross corner gives
\[
 \begin{split}
 \delta p&=p\otimes q-q\otimes p\\
          &=-\sum_{g\in S}\Psi_g\big(a_g+Ja_{g^{-1}}\big).
 \end{split}                                               \tag{4}
\]
Equivalently, before grouping labels,
\[
                     \delta p=-z(\delta x)p-p(\delta x^*)z^*.
\]
This identity never differentiates the relative inverse or assumes a rational formula for it.

### An actual positive denominator preserving the two corners

Choose minimal finite decompositions
\[
                     a_g=\sum_j e_{gj}\otimes f_{gj},
                     \qquad e_{gj}\in qU,\quad f_{gj}\in Up.
\]
They can be chosen in these corner subspaces because (3)'s tensors already belong to their tensor product.
Set
\[
 c=\left(1+\sum_{g,j}
               (e_{gj}e_{gj}^*+f_{gj}^*f_{gj})\right)^{-1/2}.
                                                               \tag{5}
\]
This is a positive injective contraction in \(M\).
Each term \(e_{gj}e_{gj}^*\) belongs to the \(q\)-corner and each
\(f_{gj}^*f_{gj}\) to the \(p\)-corner.
Hence \(c\) commutes with \(p\) and \(q\).
The positive inequalities
\[
 c e_{gj}e_{gj}^*c\le1,\qquad
 c f_{gj}^*f_{gj}c\le1
\]
show that \(ce_{gj}\) and \(f_{gj}c\) are bounded.
Their adjoints clear the factors of \(Ja_{g^{-1}}\) as well.
This is the actual affiliated denominator argument used in [C135](../claims/Yin_C_A0135_v1.md#transport-of-the-finite-rank-witnesses), with the corner-preserving choice made explicit.
No membership of \(c\) in \(D\) is asserted.

Using \(\Theta(v\otimes w)\xi=v\tau(w\xi)\), define bounded finite-rank operators
\[
                         K_g=\Theta(ca_gc),\qquad
                         T_g=K_g+K_{g^{-1}}^*.             \tag{6}
\]
The cross-corner identity yields
\[
                 F:=\sum_{g\in S}[\rho_g,K_g]
                           =cqP_e pc.
\]
Its ordinary complex rank is one when \(0<p<1\).
Let \(a=cp\), \(b=cq\).
They are positive bounded operators with supports exactly \(p,q\), and \(F=bP_ea\).
Thus this construction produces precisely the positive-factor boundary in C157, now directly from (1).

Since adjointing a commutator reverses its sign and replaces \(g\) by \(g^{-1}\), (6) gives
\[
 \sum_{g\in S}[\rho_g,T_g]
       =F-F^*
       =cP_e(pc)-(cp)P_e c.                               \tag{7}
\]
Take \(s=t=c\) and the two fraction numerators equal to \(cp=pc\).
Then \(p=c^{-1}(cp)=(pc)c^{-1}\), so (7) is an original finite-rank witness for the actual kernel projection.
It also has \(T_{g^{-1}}=T_g^*\).
The construction and its denominators are finite for every specified rational \(x\), with no scalar regular-injectivity assumption.

### The rank cost is a sum, not a projection-driven reduction

Multiplication by the affiliated unit \(c\) on each tensor side preserves the complex tensor rank before placing the factors in \(L^2(G)\).
The finite-rank identification therefore gives
\[
                         \operatorname{rank}_{\mathbb C}K_g=\kappa_g.
\]
The operator \(K_g\) maps \(pL^2(G)\) into \(qL^2(G)\) and vanishes on \(qL^2(G)\).
The operator \(K_{g^{-1}}^*\) maps \(qL^2(G)\) into \(pL^2(G)\) and vanishes on \(pL^2(G)\).
Their domains and ranges lie in the two opposite orthogonal corners.
Thus their finite ranks add exactly:
\[
 \operatorname{rank}_{\mathbb C}T_g=\kappa_g+\kappa_{g^{-1}},
 \qquad
 \sum_{g\in S}\operatorname{rank}_{\mathbb C}T_g
                  =2\sum_{g\in S}\kappa_g
                  \le2\sum_{g\in S}k_g.                  \tag{8}
\]
This is an exact statement for the tuple constructed in (6), not a claim about the minimum rank of all possible witnesses for \(p\).
Other homogeneous changes or a different construction could have different ranks.
If a fixed nonsymmetric marking is required, rewriting inverse labels by the usual boundary identity gives finite witnesses, but no bound of three or preservation of individual ranks is inferred.

There is also a lower bound relevant to the attempted three-rank use.
Suppose all nonidentity labels in (3) have infinite order, as in a torsion-free group.
If \(\sum_g\kappa_g=1\), exactly one nonzero primitive tensor is simple, say \(l\otimes r\) at \(g\).
The vectors \(l,lg\) are complex-linearly independent: a nonzero affine polynomial in an infinite-order group element is an affiliated unit, so a dependence would force \(l=0\).
Likewise \(r,gr\) are independent.
Their boundary \(lg\otimes r-l\otimes gr\) therefore has complex tensor rank two.
It cannot equal the rank-one tensor \(q\otimes p\).
The zero-term case is impossible as well, so
\[
                              \sum_g\kappa_g\ge2
                              \quad(0<p<1).               \tag{9}
\]
The automatic paired witness (6) consequently has total rank at least four.

The same obstruction applies to the external rank budget in C193.
Take \(H=\langle h\rangle\), \(B=\mathbb C(h)\), retain its binomial-unit assumptions for every occupied external label, and balance (3) over \(B\).
All subgroup boundaries vanish and \(q\otimes_Bp\) remains a nonzero elementary tensor, because \(B\) is a division field and both factors are nonzero.
One external simple primitive would again have rank two over \(B\), by the two binomial-unit hypotheses on its endpoint planes.
Hence the cross-corner external complex rank is at least two.
The set of external labels is invariant under inversion, so (8) makes the reconstructed external rank at least four.
Arbitrary finite rank on \(h\) does not change this count.

Thus this automatic cross-corner-plus-adjoint procedure does not enter the external-rank-at-most-three range of C193.
This lower bound concerns the procedure, not all original witnesses for a projection.
In particular no assertion that every nontrivial projection requires original rank at least four is made.

### Why the apparent endpoint-dimension improvement does not recover rationality

After balancing over \(B\), the cross-corner left side has tensor rank one rather than the rank two of \(\delta_Bp\).
The corresponding rank inequality for a sum of \(k\) external simple boundaries is indeed
\[
                         a+b\le2k+1.
\]
It is not the same input as C193's rank-two endpoint argument.
All first endpoint vectors of (3) lie in \(qU\), so their span cannot contain \(1\) when \(p\ne0\).
The first factor space of its left side is only \(qB\), and the second is only \(Bp\).

The common-multiplier recovery in [C189](../claims/Yin_C_A0189_v1.md#endpoint-spaces) and [C193 v2](../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration) uses the simultaneous presence of \(1\) and the detected element.
It obtains an actual unit from an equality \(1=wd\).
For this corner tensor, the analogous containment supplies at most \(q=wd\), not \(1=wd\).
Neither \(w\) nor \(d\) is thereby an affiliated unit.
The missing support cannot be restored by silently replacing \(q\) with the identity.
Consequently the smaller dimension bound alone gives no new contradiction to the three-term nonunit configuration.
The original simultaneous constraints for an uncompressed witness remain necessary and have not been strengthened by that replacement.

### Relation to the existing complete-deletion equivalence

The positive factors in (7) have complementary supports.
A rational separating projection \(e\) for the rank-one boundary \(F=bP_ea\) must annihilate the closed left-translation span \(L^2(G)q\) of \(\operatorname{Ran}F\) and fix the span \(L^2(G)p\) of \(\operatorname{Ran}F^*\), by right multiplication.
These conditions give \(qe=0\) and \(pe=p\), hence \(e=p\).
This is exactly the [separator equivalence in C157](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one).
Calling the boundary rank one supplies no independent rationality information about that separator.
Nor does it make the tuple \(K_g\), whose boundary is \(F\), have total rank one.

The [matrix-size equivalence in C137](../claims/Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors) and [joint-range equivalence in C157](../claims/Yin_C_A0157_v1.md#commutators-for-a-compression-of-the-kernel-projection) already control the correct separate size parameter.
A group-ring scalar has the recorded small joint-range construction, but an arbitrary rational scalar has a finite affine realization of expression-dependent size.
No argument here compresses that realization, its joint witness space, or its total external rank to the three-rank regime.
The positive denominator in (5) preserves the ranks actually constructed; it does not lower them.

The precise obstruction in this probe is therefore twofold.
The automatic adjoint completion adds opposite-corner ranks, while the isolated corner loses the unit endpoint needed by the low-rank rationality proofs.
The rational separator remaining in C157 is the original kernel-projection problem.
No extra injective relation matrix or rational separator has been produced from \(x\)'s existing rational realization alone.

### Allocation judgment

Retain (2)--(9) as the exact construction and rank accounting needed to avoid a false rank reduction.
The bare proposal “use \(p=p^*=p^2\), isolate one cross corner, and add its adjoint” is already exhausted by the existing projection-separator interface plus this accounting.
It should not be allocated as a new independent route to complete deletion or advertised as a reduction to C193's unresolved rank-three case.
A further concrete investigation would have to provide new rational information about the separator, or a separately justified construction whose joint-space or external-rank bound is small enough before those theorems are invoked.
This unit supplies neither, and stops at this verified obstruction.

The direct construction and the rank bounds do not change the full A0003 contract.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:01 |
| status | open |
| reason | The direct kernel-projection construction, exact constructed-rank formulas and scoped lower bounds await independent whole-argument inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Actual projection witness, commuting positive denominator, exact rank equality, conditional total and external lower bounds, and their precise limitations. |
| argument | [Argument](#argument) | Whole direct construction, corner identities, bounded realization, rank addition, lower bounds and retained separator boundary. |
| dependency | [Retained projection-separator equivalence](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) | Rational separation of the complementary cyclic ranges is the original projection-rationality obligation; the earlier equivalence is reused rather than reproved. |

### Decision reviewed-projection-rank-cost

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:18 |
| status | proved |
| reason | Independent whole-argument review verifies the actual bounded projection witness, exact opposite-corner rank addition, conditional lower bounds and the missing unit endpoint, without a lower bound for all possible witnesses or projection-rationality conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire actual construction, exact ranks, conditional total and external bounds, and their precise limitations. |
| argument | [Argument](#argument) | Whole relative-inverse calculation, commuting denominator, original operator identity, rank accounting, compressed endpoint and separator comparison. |
| dependency | [Retained projection-separator equivalence](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) | Rational separation of the complementary cyclic ranges is the original projection-rationality obligation; the earlier equivalence is reused rather than reproved. |
| review | [Independent complete finding](../audits/reviews/Yin_R_A0278_v1.md#direct-construction-and-exact-constructed-rank-bounds) | Entire statement and argument, exact declared separator dependency, all signs, noncommutative orders, rank equalities and scope restrictions. |

## Current assessment

[Selected decision](#decision-reviewed-projection-rank-cost)
