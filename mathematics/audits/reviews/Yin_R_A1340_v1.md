---
author: Yin
---

# Graph laws on cosets and compression to almost invariant projections

## Finding

At 2026-12-23T09:09 UTC I found that the [argument of C1384 v1](../../claims/Yin_C_A1384_v1.md#argument) establishes the full [statement](../../claims/Yin_C_A1384_v1.md#statement).
I checked the working file through the [initial decision](../../claims/Yin_C_A1384_v1.md#decision-initial) of 2026-12-23T09:05 UTC, with SHA-256 7ac128b55c549bad2491a33f58421787afad186a673e3ce662dbac33db3cd58c.
I conducted this initial independent review for Yin as a separate agent with no role in developing or repairing the proof.
I received the fixed submission and review scope without development discussion, author defenses or prior findings on it.
I checked the conclusions against the argument, the mathematical inputs and the scope of the [deletion question](../../tasks/Yin_T_A0003_v3.md#contract) before comparing the reviews of the supporting results.

### Restriction and the cyclic formula

The group algebra generates the tracial von Neumann algebra by unitaries, as required in C1115.
The two support modules of a rectangular matrix over the actual regular closure are isomorphic via that matrix and its relative inverse.
Thus the summed traces of their projections agree for each law, giving the kernel expression in (1) with the indicated sign.
C1115 supplies nonnegativity on the division closure and the uniqueness test already on the group algebra.
The subgroup representation on each right coset is regular, so its normal inclusion respects spectral cuts, polar decomposition and the operations on affiliated matrices.
The corner identities defining a module isomorphism persist under this inclusion, verifying the restriction condition even for a nonfaithful law.

In (9) the matrix \(J_F\) is a row of group unitaries with multiplicity \(n\).
Its product with its adjoint is \(|F|I_n\), while \(J_FP_F\) has image in the kernel of \(X\).
This proves the square identity in the bounded algebra, where summing the state over the diagonal of the square gives a nonnegative number.
Canonical restriction controls the square seminorm of the error in approximating each entry of \(P_F\) by subgroup polynomials.
Multiplication by group unitaries on either side preserves that seminorm by traciality.
For distinct left cosets \(c,d\), the identity lies outside \(g_c H g_d^{-1}\), which kills the corresponding mixed traces in the limit.
The surviving diagonal terms sum to \(\tau_H(P_F)\).

For the rank bound the coordinate inclusion from copies of \(\ell^2(H)\) into \(\ell^2(G)\) is an isometry.
The image projection in those coordinates lies under the compression of the global image projection to \(SF\).
Right translation gives the same diagonal trace at every representative, hence \(\operatorname{rk}_H X_F\le |SF|\operatorname{rk}_G X\).
Only this finite calculation of C134 is needed, independently of its finite generation and rational annihilator hypotheses.
Subtracting from \(n|F|\), dividing by \(|F|\) and passing to Følner sets forces the reverse of the kernel inequality in (1).
This proves (2) also for nonnormal subgroups.

The block \(t^{-i}X_{i-j}t^j\) has height zero.
Undoing the row and column factors over the larger group ring preserves any Sylvester rank.
Since \(N>w\), each diagonal wraps at most once, with multiplier \(z^N\), and the \(w\) deleted block rows cost between zero and \(wm\) in rank.
The scalar diagonalization on the two coordinate spaces yields the \(N\) blocks at \(z\zeta\).
For any rational level strictly below the supremum, C1022 (2) gives a proper closed algebraic subset of the complex line, hence only finitely many exceptions.
The union over those levels and finitely many rotations cannot cover the circle.
One phase therefore attains the supremum simultaneously for all blocks, giving (3), with equality when \(w=0\).
The diagonal character unitary fixes the trace vector and preserves the canonical ranks.
The two errors in (3) belong to the same interval of length \(wm\), giving exactly the bound in (4) after subtraction.
Dividing by \(N\) proves the stated positive excess criterion.

### Compression and extension

Tensoring with an independent projection scales both trace and support rank by its trace, including for affiliated inputs.
In C540 the block of the relative inverse commutator between the supports factors through the original commutator.
The two side blocks have the same rank bound by adjunction, and the remaining block vanishes.
These identities hold for every projection in a finite tracial extension.
The product rule, adjunction and finite construction of each entry therefore give the required \(o(a_i)\) estimate without bounds on intermediate operators.
For fixed bounded \(b,c\), the trace of \([e_i,b]c\) is bounded in absolute value by its support rank times \(2\|b\|\|c\|\).
This gives traciality after normalization.

For \(A_i=e_iPe_i\) the trace defect from its support is bounded by the mass of its spectrum in \((0,1)\), exactly the rank of \(A_i-A_i^2\).
The latter factors through the off-diagonal part of \(P\).
The error in compressing a product is \(e_iX(1-e_i)Ye_i\), whose rank is bounded by that of \([e_i,X]\) even for affiliated factors.
Factoring each of \(X\) and \(q_X\) through the other thus gives equal limiting normalized ranks, and the initial projection gives the same limit.
For a corner isomorphism the inverse extended by zero satisfies the relative inverse identities, so the two module projections have equal limiting trace.
This proves membership in \(\mathcal L_J\) and (6).
A strict upper limit gap persists along a subnet, and weak-star compactness of the state space of \(M_J\) then yields a limiting law with that gap.
The converse uses (1) on group-ring matrices.

For (7), normality of \(H\) preserves \(B_H\) under conjugation, and traciality gives invariance on restriction.
In the reverse direction both inclusions of \(M_H\) preserve its faithful normal trace.
The factor expectations in the amalgamated product put each generating factor in the centralizer of the composed state as in C1299.
The tensor unitaries \(g\otimes u_{\bar g}\) have the regular joint moments and agree with the first inclusion on \(H\), so the trace Hilbert space identification yields the required normal copy.
For distinct sites \(c,d\) in \(D\), the index \(c^{-1}d\) belongs to \(D^{-1}D\setminus\{1\}\).
The opposite requirements at \(d\) give orthogonality, and each translated projection has trace \(2^{-|D^{-1}D|}\), also when \(D\) is a singleton.
Each unmatched site costs one copy of \(\tau(e)\tau_{\rm aux}(f)\) in the difference of projections.
At a matched site, conjugating by \(s_{\bar g c}^{-1}\) leaves the difference of \(e\) and its conjugate by \(h_{g,c}\).
Dividing the sum by the trace of \(E\) gives (10).
Off \(H\) the shift has zero identity coefficient after multiplication by any of the lamp projections.
On \(B_H\) invariance identifies the limit of every summand of the finite average.
Choosing \(F\) before the realizing projection leaves only finitely many subgroup commutators and readings to control at each tolerance.
Taking a convergent subnet retains all those limits, and (2) gives the final uniqueness implication.

### Spectral gap and deletion

Integrating the central spectral projections gives \(h/\|h\|\), with trace \(1/\|h\|\), so the normalized readings give exactly the specified densities.
In reverse, expectation onto \(M_J\) preserves the readings against \(M_J\).
The difference of two projections has norm at most one, so its trace norm is bounded by its rank.
Dividing by \(a_i\) controls the norm of the difference of the two states, and the Powers–Størmer inequality applies to the positive square roots of their densities in trace \(L^2\).
The invariant Fourier vectors are precisely the closed span of the finite class sums, which is \(L^2(Z(M_J))\).
Subtracting the projected vector \(b_i\) leaves all displacements unchanged, so (8) bounds the residual norm by a quantity tending to zero.
The trace norm estimate for the squares then gives \(\tau_J(b_i^2)\to1\), justifying both the scalar perturbation and normalization without any uniform inverse bound.

For torsion-free \(J\), the characters indexed by \(\Delta\) separate points of the compact dual and their span is a unital selfadjoint algebra.
Uniform density thus converts convergence on \(\Delta\) into weak convergence to Haar.
Conversely expectation of a density onto the center preserves both scalar bounds and every pairing with a center-valued trace.
Continuity of the center-valued group readings gives the required group moments, so C1115 (3) applies to precisely this family for each \(X\) over \(D_J\).
For ICC groups the center is scalar, and failure of (8) supplies unit vectors off the identity with arbitrarily small displacements on finite sets.
Squaring their absolute values increases these displacements by at most a factor two from \(\ell^2\) to \(\ell^1\), giving an invariant probability mean by weak-star compactness.
If the complement is zero, (8) holds and the antecedent is impossible.

Every finite matrix on the lamp base uses finitely many sites, and the kernel projections and ranks are preserved under the corresponding subgroup inclusions.
Both classes of laws restrict to those sites, so (1) gives uniqueness on the base in each case.
The cyclic quotient then gives uniqueness on the wreath product.
Positive excess forces a kernel entry in \(R_J\setminus D_J\) by C1115, and C131 gives the existential fractions and finite-rank witnesses for that same entry in the finitely generated case.
The binary lamplighter has unique law but unequal closures by the example of C1115, using [C788 (4)](../../claims/Yin_C_A0788_v1.md#the-binary-lamplighter).
This example has torsion and the review establishes no decision on universal deletion for torsion-free groups.

### Source completeness and limits

I found no unresolved substantive source input or attribution issue for these conclusions.
I checked the cited project arguments at their uses and compared [R1070](Yin_R_A1070_v1.md#finding), [R166](Yin_R_A0166_v1.md#coamenable-subgroups), [R981](Yin_R_A0981_v1.md#finding), [R483](Yin_R_A0483_v1.md#finding) and [R1250](Yin_R_A1250_v1.md#finding).
For the lamplighter I checked the scope of the [kernel obstruction](../../claims/Yin_C_A0173_v1.md#statement) and [R740](Yin_R_A0740_v1.md#finding).
The selected [R165](Yin_R_A0165_v1.md#group-algebra-criterion) is a self-review.
I checked the forward implication of C131 using [JZ19, Proposition 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and the balancing calculation.
Clearing the two outer denominators gives \(a\otimes t-s\otimes b\), so negating the finite-rank tuple gives the sign required in the Task.

I inspected [Giorgetti–Yuan, arXiv v1, Appendix A](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra), pp. 30–32, for Definition A.1, the existence assertion after Proposition A.2 and the compatible expectations in Proposition A.3.
I checked the [Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition) at [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) for the trace-preserving orthogonal projection and at [Proposition 10.1.2 (iv)](../../literature/pdf/AP18.pdf#page=166) for the left Følner convention.
These expectations apply without a separability assumption on the ambient algebras.
I checked [Theorem 7.3.7 (7.5)](../../literature/pdf/AP18.pdf#page=115), including the bounded positive case of the proof on printed pp. 109–110.
With the inner product in the submission linear in the first variable the same vector functional is \(x\mapsto\tau_J(h_i x)\).
I checked [Definition 15.4.1 and the proof of Proposition 15.4.2](../../literature/pdf/AP18.pdf#page=273) on printed pp. 267–268 for the Fourier probability construction alone.
The submission obtains the vectors from failure of the stated gap and uses no property Gamma assumption.
I accept the external statements at these uses without a full audit of their proofs or of unrelated parts of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial submission](../../claims/Yin_C_A1384_v1.md#decision-initial) | Fixed proposal of 2026-12-23T09:05 UTC and its stated inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1384_v1.md#statement) | All laws, restrictions, interval inequalities, compression and extension assertions, spectral gap consequences and applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1384_v1.md#argument) | Whole proof including (1)–(10), limiting nets, wreath products and the deletion obstruction. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#comparing-two-projection-lattices) | Actual algebraic closures and summed matrix trace conventions. |
| [Finding](#finding) | [C1115](../../claims/Yin_C_A1115_v1.md#decision-reviewed-vertical-excess) | State correspondence, rank comparison, uniqueness, central densities, Fourier model and binary lamplighter. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Finite coset trace and image rank calculation alone. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial sublevels for arbitrary normalized Sylvester matrix ranks. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Three commutator blocks of a rectangular relative inverse. |
| [Finding](#finding) | [C1299](../../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Tracial amalgamation, normal inclusions from moments and preservation of affiliated operations. |
| [Finding](#finding) | [GY19](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A, common base, inclusions, generation and compatible expectations. |
| [Finding](#finding) | [AP18 §9.1](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3 for both trace-preserving expectations. |
| [Finding](#finding) | [AP18 §§7.3 and 15.4](../../claims/Yin_C_A1384_v1.md#reduction-to-central-densities) | Theorem 7.3.7 for positive square roots and the invariant mean construction in the proof of Proposition 15.4.2. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted finite-rank equation for an element of the regular closure of a finitely generated group. |
