---
author: Yin
---

# Independent review of the cross-side coefficient comparison

Review time: 2026-12-01T23:02 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of L84 and read no D24 or proposing-agent development discussion.
The complete fixed comparison and its necessary fixed input were inspected independently.
The initial inspection identified an overly strong inference from differing coefficient blocks.
The final text was checked after that inference was narrowed to the absence of an established shared transform, with the scalar-multiple observation explicitly restricted to complex scalars.
The formulas were unchanged, and no new kernel-transport or recovery argument was supplied or adopted.

## Inputs and scope

The target is the final worktree revision of [L84](../../ledger/Yin_L_A0084_v1.md), inspected in full at the review time.
Coverage includes every equation (1)--(12), actual right and left endpoint bases, all coefficient and operator matrix directions, the rank-two equivalence, the coordinates of \(1,u\), the individual fractional relations and the final failed-substitution boundary.
The accepted C193 v9 input is used at its exact actual-witness and common-kernel scope.
This review does not certify injectivity, orthogonality or a new trace bound for either affiliated-operator stack.

## Actual blocks and the missing transport

The formulas and the final bounded conclusion are mathematically supported under the retained original-witness hypotheses.
No unresolved gap remains in this comparison after the scope clarification.
The result is an exact coefficient formulation and identification of a missing justification.
It is not a theorem that kernel transport is impossible or that the operator stacks are injective.

### Actual bases, labels and tensor blocks

The two-sided binomial-unit assumptions make
\((l_i,l_i g_i)\) a right \(B\)-basis of \(E_i\), and
\((r_i,g_i r_i)^{\mathsf T}\) a left \(B\)-basis of \(F_i\).
The projections of a third-plane basis onto the two complementary planes are isomorphisms on each side.
Thus the chosen actual bases satisfy \(e_3=e_1+e_2\) and \(f_3=f_1+f_2\), and the matrices \(R_i,S_i\) are invertible over \(B\).

Their two sides are correct: \(R_i\) multiplies the first row on the right, and \(S_i\) multiplies the second column on the left.
The entries \(d_i,n_i\) and \(\alpha_i,\beta_i\) are the coefficients of these actual basis vectors.
In particular \(d_i,\alpha_i\) are nonzero elements of their binomial spaces and hence actual units.
No invertibility of \(l_i\) or \(r_i\) is assumed.

With the stated
\(\Omega=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\), the native tensor product is
\(l_i g_i\otimes_B r_i-l_i\otimes_Bg_i r_i\).
Changing the two coordinate bases therefore gives exactly
\[
 Z_i=R_i^{-1}\Omega S_i^{-1},\qquad t_i=e_i Z_i f_i.
\]
At this point the products denote balanced tensor coordinates.
They are not products of the two tensor factors in \(U\).
The matrices retain the original labels and primitive pairings.

### The four-by-four rank equivalence

Expansion of the third term with the two projection identities gives exactly the block matrix (6).
All four blocks have the stated signs and order.
Because the total bases are actual \(B\)-bases and \(\delta_Bu\) has tensor rank two, its coefficient matrix has ordinary rank two over \(B\).

The claimed inverse-block equivalence is correct even though the two-by-two matrices need not commute.
For
\(\mathscr D=\operatorname{diag}(Z_1,Z_2)\),
write a kernel vector as
\[
 x=-\mathscr D^{-1}U_0Z_3s,\qquad s=V_0x.
\]
Substitution yields
\([I+(Z_1^{-1}+Z_2^{-1})Z_3]s=0\).
Conversely, an \(s\) satisfying this equation gives the displayed \(x\), and its \(V_0\)-image is again \(s\).
Thus the kernels are isomorphic, giving
\[
 \operatorname{rank}\mathscr Z
 =2+\operatorname{rank}[I+(Z_1^{-1}+Z_2^{-1})Z_3].
\]
Rank two is equivalent to that two-by-two matrix being zero, and hence to (7), not merely to a zero determinant.

The common changes \(e_i\mapsto e_iR\) and \(f_i\mapsto Sf_i\) give
\(Z_i\mapsto R^{-1}Z_iS^{-1}\) and
\(Z_i^{-1}\mapsto SZ_i^{-1}R\).
They preserve the inverse-sum identity.
Independent basis changes generally destroy the two common projection identities and cannot be used to replace the three actual blocks independently.
This computation is an equivalence for the already specified coefficient rank.

### Identity and detected-element coordinates

The first coordinates are columns over \(B\), while the second coordinates are rows over \(B\).
Their two matrices have rank two because \(1,u\) are independent on each indicated side.
The sign in (8) is correct:
\[
 X\Omega Y=y\xi-x\eta,
\]
which is precisely the coefficient matrix of \(u\otimes_B1-1\otimes_Bu\).

Using (7), direct multiplication gives both annihilator formulas, with their different multiplication orders:
\[
 [Z_1^{-1}\ Z_2^{-1}]\mathscr Z=0,\qquad
 \mathscr Z(Z_1^{-1},Z_2^{-1})^{\mathsf T}=0.
\]
Each annihilator has rank two.
Since \(X\) has full column rank and \(Y\) has full row rank, (8) then gives all four actual coordinate constraints in (9).
Their kernels have dimension two and identify the first and second tensor factor spaces inside the respective four-dimensional coefficient spaces.

These are statements about finite \(B\)-linear coordinate spaces.
They do not give Hilbert-space orthogonality or regular affiliated-operator kernel intersections.

### Individual fractional identities without cancelling primitives

The orders
\[
 F_i=d_i^{-1}n_i,\qquad \Phi_i=\beta_i\alpha_i^{-1}
\]
give \(e_i=w_i(1,F_i)\) and
\(f_i=(1,\Phi_i)^{\mathsf T}v_i\).
Taking adjoints of the second basis gives denominator \(\alpha_i^*\), numerator \(\beta_i^*\), and fraction
\[
 (\alpha_i^*)^{-1}\beta_i^*=\Phi_i^*.
\]
Thus these are exactly the fractions for the corresponding actual adjoint-flipped endpoint basis.

The genuine coefficient identities are
\[
 [d_i,n_i]=[1,g_i]R_i,\qquad
 (\alpha_i,\beta_i)^{\mathsf T}=S_i(1,g_i)^{\mathsf T}.
\]
Multiplying by the actual units on their indicated sides proves the two identities preceding (10).
They reduce its left side to
\[
 d_i^{-1}(1,g_i)\Omega(1,g_i)^{\mathsf T}\alpha_i^{-1}=0.
\]
The vanishing is \(g_i-g_i=0\).
No possibly nonunit \(l_i\) or \(r_i\) is cancelled.

Expanding (10) gives
\[
 (z_{i,12}+F_i z_{i,22})\Phi_i
 =-(z_{i,11}+F_i z_{i,21}).
\]
The second column of \(Z_i\) is nonzero, and \(F_i\notin B\), so its displayed coefficient is nonzero.
The equality
\[
 B+F_iB=d_i^{-1}(B+g_iB)
\]
follows from the right basis \((d_i,n_i)\).
Every nonzero member of this space is a unit.
Left multiplication by that coefficient's inverse gives exactly (11), including its noncommutative order.
The coefficients are on the right of \(F_i\), not central in \(U\).

### The actual operator label matrices

For the vectors and rows in (12), cancellation of the invertible coordinate matrices gives
\[
 e_i a_i=(l_i,l_i g_i)(-g_i,1)^{\mathsf T}=0,\qquad
 b_i f_i=(-g_i,1)(r_i,g_i r_i)^{\mathsf T}=0.
\]
The third column of \(K_E\) is annihilated because
\((e_1+e_2)a_3=e_3a_3=0\).
The third row of \(K_F\) is zero on the total second basis because
\(b_3(f_1+f_2)=b_3f_3=0\).
This verifies all block placements and module directions.

The entries lie in the actual \(D_K\), since they are products of \(B\)-coefficients and the retained group labels \(g,g,k\).
The equations are operator equations in \(U\).
They do not identify the ranks or kernels of these \(D_K\)-matrices with those of the scalar-coordinate matrix \(\mathscr Z\).

### Common kernels and the corrected stopping boundary

The accepted v9 result applies to the actual first simultaneous fractions \(F_i\), and to the actual adjoint-side fractions \(\Phi_i^*\).
It gives their respective necessary common-kernel constructions.
The two inputs were not replaced by freely chosen rational fractions.

For \(v\in Q\), the identity
\[
 (F_i-F_3)bv=[F_i-F_3,b]v
\]
is correct.
The right-module property gives \((F_i-F_3)(vb)=0\), which is a different multiplication order.
It does not itself justify \(bv\in Q\).
The comparison has not proved left \(B\)-invariance of \(Q\), commutation of its kernel projection with \(h\), or a relation making the displayed commutator vanish.
The analogous missing justification on the adjoint side is also retained.
This identifies why the proposed direct substitution is not justified; it does not prove that the commutator is nonzero in an actual remaining witness.

Differing blocks alone do not rule out a shared fractional transformation.
For example, the coefficient blocks \(Z,2Z,-2Z/3\), with \(Z\) invertible, obey (7) and give the same transformation in (11): a nonzero complex scalar multiplying a block cancels from the fraction.
This is a coefficient calculation, not a construction of an original nonmember witness.
For a general multiplier \(\lambda\in B^\times\), replacing \(Z_i\) by \(\lambda Z_i\) instead replaces the value by \(\lambda^{-1}\Phi_i\lambda\), so the restriction to complex scalars is material.
The final text now expressly leaves these special cases open.

Accordingly the supported conclusion is that this comparison has not supplied conditions identifying the three actual transformations as one shared transform with the required kernel action.
It does not prove that such conditions, a different transport, or stack injectivity are impossible.
The common-transform theorem in v9 uses one shared coefficient matrix and its precise vector identities; those hypotheses cannot simply be presumed for (11).

The finite block identity, the identity coordinates and the individual label equations are valid retained data.
No new cross-side positivity, orthogonality, trace bound, injectivity, nonmember construction or recovery theorem has been obtained from them here.
The final stopping point is understood at that bounded methodological scope.

### Verification limits

The complete final L text, all formulas and all scope qualifications were checked.
The accepted v9 dependency was inspected at its common-kernel, shared-transform and actual adjoint-side interfaces.
The revision narrowed an unsupported inference; it did not alter the block formulas or add an operator-kernel theorem.
No full re-audit of external foundations, numerical evidence, formal verification or Task conclusion is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [L84 complete comparison](../../ledger/Yin_L_A0084_v1.md) | Entire final text, equations (1)--(12), original-witness scope and the narrowed conclusion that no common kernel transport was established. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [L84 actual blocks](../../ledger/Yin_L_A0084_v1.md#original-planes-and-their-actual-two-by-two-blocks) | Right and left basis directions, actual native coefficients, group labels and tensor blocks. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [L84 rank-two matrix](../../ledger/Yin_L_A0084_v1.md#the-four-by-four-coefficient-matrix) | The four-by-four block formula, both directions of the exact inverse-sum equivalence and common basis-change scope. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [L84 identity coordinates](../../ledger/Yin_L_A0084_v1.md#the-actual-coordinates-of-the-identity-and-the-detected-element) | Actual 1,u coordinates, the Omega sign, both annihilators and the four coordinate constraints. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [L84 individual pairings](../../ledger/Yin_L_A0084_v1.md#individual-operator-pairings-and-the-retained-label-equations) | Unit-based derivation of the operator identity and ordered fraction, adjoint fractions, and the actual K_E,K_F label matrices. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [L84 missing transport](../../ledger/Yin_L_A0084_v1.md#the-missing-connection-to-the-two-common-kernel-stacks) | Right versus left module action, unproved commutator control, complex-scalar qualification and absence of an established shared transform; no general impossibility claim. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [L84 bounded outcome](../../ledger/Yin_L_A0084_v1.md#bounded-outcome-and-stopping-point) | Equivalence of the coefficient-rank reformulation and the precise absence of new operator-kernel, trace or recovery conclusions. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [Accepted C193 v9 decision](../../claims/Yin_C_A0193_v9.md#decision-reviewed-common-kernels) | Exact retained original mixed-label input, simultaneous common-kernel necessity and distinct finite-character and recovery scopes. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [C193 v9 common kernel](../../claims/Yin_C_A0193_v9.md#a-nonmember-forces-a-common-kernel-not-just-two-separate-kernels) | Nonzero common kernel for the actual simultaneous first-side fractions, not for arbitrary pairs of nonunits. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [C193 v9 shared transform](../../claims/Yin_C_A0193_v9.md#the-shared-fractional-coefficients-give-one-common-transform) | Exact shared coefficient and vector conditions that establish kernel transport there; not automatically present for the three blocks in L84. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [C193 v9 second endpoints](../../claims/Yin_C_A0193_v9.md#what-is-and-is-not-used-from-the-second-endpoints) | Actual adjoint-flipped endpoint fractions, their necessary stack and the retained cross-side coupling limitation. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [C193 v2 endpoint geometry](../../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration) | Actual two-sided complementary plane triples used to project the third bases. |
| [Actual blocks and the missing transport](#actual-blocks-and-the-missing-transport) | [C193 v2 simultaneous bases](../../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions) | Right basis coefficients, actual unit denominators, non-B fractions and the original simultaneous coordinate scope. |
