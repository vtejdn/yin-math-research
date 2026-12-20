---
author: Yin
---

# Normal extension and decay on individual conjugacy classes

## Finding

At 2026-12-20T09:08 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A0911_v1.md#statement) and [argument](../../claims/Yin_C_A0911_v1.md#argument) of C911 v1 [registered at 2026-12-20T09:04 UTC](../../claims/Yin_C_A0911_v1.md#decision-initial).
I worked in an isolated agent context for Yin, outside proof development.
For this initial review I received the claim, its mathematical inputs, the applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract) for scope.
I formed my initial findings from the claim and its inputs before consulting the reviews of C908 and C834.
I received no proposer discussion, defense or earlier review of C911.

The proof establishes all three equivalent conditions, simultaneous normal extension of \(b,c\), uniform approximation, (1)–(3) and the application to every indicated functional.
I found no remaining mathematical gap.
The criterion concerns extension of coefficients and gives no conclusion about integrality of regular kernel dimensions.
I make no Task completion assessment.

### Averaging and the classwise infimum

With \(\theta_d(y)=\tau(dy)\), conjugation of the argument replaces \(d\) by \(u_x^*du_x\).
Inversion of \(x\) preserves the orbit.
The convex hull in \(L^2\) is invariant under these isometries, so its closure's unique nearest point to zero is fixed by all \(u_x\).
A weak-star cluster point of the approximants in the operator norm ball of radius \(\|d\|\) gives the same \(L^2\) vector by the pairings with \(M\), dense in \(L^2\).
Generation of \(M\) then puts the point in \(Z\).
Pairing with \(z\in Z\) gives \(\tau(dz)\), identifying it as \(E_Z(d)\).
The same trace pairing gives \(\theta_{E_Z(d)}=\theta_d\circ E_Z\).

The state normalization gives \(\|\theta_d\|\le\|d\|_2\).
The linear space of these functionals separates \(M=(M_*)^*\) by testing a nonzero \(y\) with \(d=y^*\), hence is norm dense in \(M_*\).
Approximating \(\varphi\) by \(\theta_d\) costs at most \(2\|\varphi-\theta_d\|\) in addition to the error for \(\theta_d\), by contractivity on both sides.
Evaluation on all \(u_h\) at once therefore gives uniform approximation.
For fixed \(\mu\) the averaged functional still agrees with \(\varphi\) on the center.
Averaging it again at \(g\) puts \(c(g)\) in the closed convex hull of \(b_\mu(D)\), bounding \(|c(g)|\) by each supremum in (1).
The reverse bound follows by uniform approximation since \(E_Z\) is tracial and \(c\) is constant on \(D\).
This also covers finite classes and the zero functional.

### The two coordinate maps

Write \(W_H\) for the joint algebra.
Finite joins of projections in \(\ker k\) belong to the kernel by taking supports of sums.
Normality then gives arbitrary joins, and invariance under unitary conjugation gives centrality of \(p_H\).
For \(a\in\ker k\) the support of \(a^*a\) lies under \(p_H\), so \(a=ap_H\).
Thus \(k\) is isometric on \(W_H(I-p_H)\).
The image of this summand's unit ball is weak-star compact and equals the unit ball of \(k(W_H)\).
Since \(k(W_H)\) contains the regular group algebra, Kaplansky density gives strong density of its unit ball in the unit ball of \(\mathcal N(H)\).
Bounded strong convergence gives ultraweak convergence, establishing surjectivity.
The order isomorphism on the complementary summand preserves increasing bounded suprema in both directions.

A normal extension pulled back by \(k\) agrees with \(\theta\circ j\) on the generating group span and hence on \(W_H\) by bounded strong density.
Evaluation at \(p_H\) gives (4).
Conversely positivity and Cauchy–Schwarz make \(\theta\circ j\) vanish on \(W_Hp_H\) under (4), so the transport by the inverse on the complementary summand gives a positive normal extension.
For \(H=G\), \(j(p_G)\) commutes with the generators of \(M\), hence is fixed by \(E_Z\), giving the simultaneous criterion.

Products and inverses preserve finiteness of conjugacy classes, and conjugation preserves the class itself, so \(\Delta\) is a normal subgroup.
For \(H=\Delta\) the permutation \(\delta_h\mapsto\delta_{xhx^{-1}}\) implements the corresponding normal automorphism of \(\mathcal N(\Delta)\).
Composing a subgroup extension with this automorphism gives an extension for each conjugate functional.
Their convex averages satisfy (4) at the same \(p_\Delta\), so their predual norm limit satisfies it too.
This step requires no centrality of \(j(p_\Delta)\) in \(M\).

### Restriction, compression and counting

For \(d\in\mathcal N(G)\), \(\tau_G(d\lambda_g)\) is the \(g^{-1}\)-coordinate of \(d\delta_e\) by traciality.
The resulting square summability gives finite threshold sets even for uncountable \(G\).
Uniform limits preserve this property, and the regular action of \(\Delta\) on each right coset gives the normal amplification needed for restriction.
This proves \(1\Rightarrow2\).
Each finite average preserves \(c_0(D)\) because conjugations permute \(D\).
Its uniform limit is constant there and must vanish if \(D\) is infinite, proving \(2\Rightarrow3\).
For \(3\Rightarrow1\) use the subgroup extension for \(c\) just checked.
Compression to \(\ell^2(\Delta)\) is normal and positive and takes \(\lambda_g\) to \(\lambda_\Delta(g)\) on \(\Delta\) and to zero otherwise.
Bounded strong density puts its entire range in \(\mathcal N(\Delta)\).
Composition thus extends \(c\), and (4) gives the assertion for \(b\).
For the trivial representation of \(\mathbb Z\) with its scalar state, all classes are singletons and the constant coefficient fails to vanish at infinity.

Failure only on \(G\) supplies \(g\notin\Delta\) with \(c(g)\ne0\).
An error strictly below \(|c(g)|/2\) gives (2) by the triangle inequality at every \(h\) in its class.
Each large coefficient in \(D\cap B_{R+2L}\) can account for at most \(|F|\) elements of \(D\cap B_R\), one per inverse conjugation, giving (3).
Finite generation enters the growth estimate through local finiteness of the connected infinite conjugacy graph.
A shortest path of length \(r=\lfloor(R-|g|)/2\rfloor\) from \(g\) gives \(r+1\) distinct elements in \(D\cap B_R\) for \(R\ge |g|\).
This proves the linear lower bound with \(F,\eta,D\) allowed to depend on the functional.

### Application and source scope

For the [simultaneous alternatives](../../claims/Yin_C_A0834_v1.md#simultaneous-alternatives) the lattice \(T\) commutes with the free subgroup and has finite orbits under the sign action.
Outside \(T\), a nontrivial linear part moves a lattice vector, giving infinitely many conjugates by its multiples.
With trivial linear part and nontrivial free component, free conjugacy already suffices.
Thus \(\Delta=T\), and fixing the edge gives regular restriction.
The trace is faithful and normal on the algebra generated by the substituted tuple.
The map \(\delta_h\mapsto\widehat{u_h}\) identifies \(\ell^2(\Delta)\) unitarily with the subgroup trace space, intertwining left multiplication.
Faithfulness gives the normal identification of the subgroup algebras, so every positive normal functional restricts normally there.

I used [R788](Yin_R_A0788_v1.md#finding) for the unchanged construction and [R865](Yin_R_A0865_v1.md#finding) for the comparison and maximality in [C908](../../claims/Yin_C_A0908_v1.md#decision-reviewed-regular-comparison).
The regular and fractional ranks are distinct extremes, so \(d_1=1\), while the lattice measure of the cut is dominated by Haar probability.
Formula (2) of C908 therefore gives \(\tau(q)=0\), hence \(q=0\).
The cut \(e=I-j(p_G)\) satisfies (4) for \(\tau(e\,\cdot\,)\) since \(e j(p_G)=0\).
Its normal extension is tracial by separate normality and agreement on the group span.
Maximality gives \(e\le q=0\), so (4) for \(\varphi\) would force \(\varphi(I)=0\).
This excludes every nonzero positive normal functional.
The matrix functional has bounded positive density \(\sum_iP_{ii}\) with mass \((\operatorname{Tr}_n\otimes\tau)(P)>0\) for \(P\ne0\), using the summed trace.
At the regular tuple the same density calculation gives square summability.
[C909](../../claims/Yin_C_A0909_v1.md#decision-reviewed-regular-sequence) provides a comparison for tracial states only and supplies no premise here.

I found no unresolved source use.
I checked the retained Anantharaman–Popa draft at [Theorem 2.3.1](../../literature/pdf/AP18.pdf#page=40) for bounded strong density and [Theorem 2.5.5](../../literature/pdf/AP18.pdf#page=48) for continuity of positive normal functionals on balls.
Its [Proposition 2.4.15](../../literature/pdf/AP18.pdf#page=46), [Corollary 2.5.9](../../literature/pdf/AP18.pdf#page=50) and [Proposition 2.5.12](../../literature/pdf/AP18.pdf#page=51) match the ideal, inverse and range arguments for the normal unital coordinate map.
I accept [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) and [Proposition 9.1.6](../../literature/pdf/AP18.pdf#page=148) for the normal trace-preserving expectation, trace pairing and traciality at \(Z\).
The separability convention in Section 9.2 does not apply to Section 9.1.
[Exercise 9.2](../../literature/pdf/AP18.pdf#page=157) treats the full unitary orbit, whereas the subgroup and predual steps here are proved locally.
I checked statements and applicability without undertaking a fresh audit of the external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0911_v1.md#statement) | All discrete groups, positive normal functionals, all equivalences, uniform averages, class estimates and the competing and regular applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0911_v1.md#argument) | Whole proof including (1)–(4), normality for both restrictions, arbitrary cardinality and the finite generation condition for counting. |
| [Finding](#finding) | [AP18 U001](../literature/AP18/Yin_U001.md#ap18-u001) | Strong density on unit balls for the coordinate range, equality of normal functionals and compression. |
| [Finding](#finding) | [AP18 expectations](../../literature/pdf/AP18.pdf#page=146) | Section 9.1 on trace-preserving conditional expectation and the center-valued trace. |
| [Finding](#finding) | [C908](../../claims/Yin_C_A0908_v1.md#decision-reviewed-regular-comparison) | Identification of the finite conjugacy subgroup, regular restriction, zero maximal normal cut and its use for the unnormalized complementary trace. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#simultaneous-alternatives) | The substituted representations, their generated algebra, edge restriction and distinct extreme ranks. |
| [Finding](#finding) | [C909](../../claims/Yin_C_A0909_v1.md#decision-reviewed-regular-sequence) | Scope of the tracial comparison only. |
