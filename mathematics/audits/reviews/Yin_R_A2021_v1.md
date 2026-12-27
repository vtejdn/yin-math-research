---
author: Yin
---

# Uniqueness for finite-rank witnesses on a fixed marking

## Finding

At 2026-12-27T08:51 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A2054_v1.md#statement) and [argument](../../claims/Yin_C_A2054_v1.md#argument) of [C2054 v1](../../claims/Yin_C_A2054_v1.md#decision-initial).
I worked in a separate agent context outside proof development, with no development discussion, author defense or prior verdict on this proof.
I formed my findings from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary input passages before checking the selected decisions and review coverage of the direct dependencies.

**Both equivalences hold.**
There is one local sign slip in the endpoint calculation, detailed below.
It has no effect on the proof of either implication.
The marking can be fixed before the input, while the tuple and its adjoint ranges still depend on the input.
Removing uniqueness recovers precisely the existential equation in the contract.
The universal deletion question remains open.

### The boundary and its sign

The trace pairing gives adjoint line \(\mathbb C r^*\) for a nonzero simple tensor and identifies \(\Psi_g\) with the commutator in the stated order, since \(\tau(r\xi g)=\tau(gr\xi)\).
Outer division of the Task tensor \(s\otimes b-a\otimes t\) gives \(-\delta u\).
For the other test, the wedge supplies a basis \(w,wu\) and full support of \(W\) gives full left support of \(w\).
Equality of the support traces makes \(w\) a unit in \(U\).
In the tensor \(wu\otimes t-w\otimes b\), multiplication annihilates each boundary, so \(w(ut-b)=0\).
Thus \(b^*=t^*u^*\), and the same argument on \(Z\) makes \(t\) a unit.
Here outer division gives \(\delta u\).

Conversely the proposed \(c\) satisfies \(czz^*c,cz^*zc\le c-c^2\) by multiplying each summand inequality on both sides by \(c\).
Thus both products are bounded and \(c\) is a positive contractive affiliated unit.
The cleared boundary \(cu\otimes c-c\otimes uc\) has rank two for nonscalar \(u\), since both pairs are independent by cancellation of \(c\).
Each range contains \(c\), and \(w=c\) passes the wedge test.
Negation gives the Task sign with \(s=t=c,\ a=cu,\ b=uc\).
The product expansion cancels \(la\otimes br\) and the inverse expansion follows by expanding the identity.
Grouping on the original positions and conversely extending by zero prove the unrestricted equivalence without transferring uniqueness through expansion.

For (3) as written, comparing coefficients of \(1,u\) in the second factor gives
\[
             lJ=(u,-1,0,\ldots,0).
\]
For instance, \(u=g\ne 1_G\) with \(l_1=r_1=1\) gives \(J=(g,-1)\).
The displayed opposite row in [Boundary coordinates](../../claims/Yin_C_A2054_v1.md#boundary-coordinates) is the row for \(-l\).
The same convention is needed in [C2031 (6)](../../claims/Yin_C_A2031_v1.md#the-two-spaces-of-variations) relative to its (5).
Taking the row there to be \((-l_i)_i\) gives exactly the announced right hand side and leaves all homogeneous equations unchanged.

For each marked position minimal rank gives independent right factors, so the adjoint range inclusions in (1) allow precisely arbitrary Hilbert vectors against these factors before outer division.
The zero commutator sum imposes the homogeneous row equation.
The common right unit preserves their linear relations in \(U\).
Conversely an affiliated variation can be cleared on the left and its original right factors restored, preserving nonzero variations by independence within each position.
Both \(1,u\) belong to the endpoint span by applying linear functionals on the independent first factors of \(\delta u\).
Writing \(J=[J_1\ J']\), we have \(J_1=-J'v_{\rm tail}\), so (1) kills the entire left kernel of \(J'\).
A nonzero kernel projection for \(J'(J')^*\) would give a nonzero row in this kernel.
Each leading Gram block is therefore injective and invertible over \(U\) by finiteness.
Successive scalar Schur complements are units and have inverses in \(D\), starting with entries in \(\mathbb CG\).
Consequently \(l=-e_1^*(J')^*(J'(J')^*)^{-1}\) and \(u=lJ_1\) lie entrywise in \(D\) with the sign of (3).

### Constructing the tuple

For an independent list starting at \(1\), the coordinate row \(b\) of \(\delta u\) satisfies \(bv=0\) by multiplication.
Solving \(lJ'=b'\) also matches the first coefficient because \(Jv=0\).
Reversing an inverse edge multiplies its row on the left by \(-h_i^{-1}\).
Clearing and grouping may shrink adjoint ranges, but every allowed variation still lifts to a row against the cleared factors and hence vanishes by invertibility.
This works for repeated labels and zero positions.
Scalars use the zero tuple, including for the trivial group.
A rooted tree for a group polynomial gives diagonal \(-1\) after deleting the root column.
For a single generator of the whole infinite group, the affine construction supplies witnesses on that position alone.
Any nonzero commuting finite-rank operator would give a finite-dimensional invariant range and hence an eigenvector of an infinite shift, contrary to square summability.

The affine realization uses only scalar operations and Schur complements of evaluated units.
Its auxiliary equations have unit pivots on the new variables, and dependence of the numerical rows would contradict invertibility.
Eliminating a full numerical minor leaves a square invertible system.
Any \(m\) remaining rows factor through the scalar span of their \(C_i,D_i\), which must have dimension at least \(m\) by summed trace rank.
For a single pair a nonzero choice suffices.
For a nonempty proper subset attaining equality, adjoining it to any subset of the complement gives the required dimension bound modulo its span.
Otherwise quotienting by one nonzero choice loses at most one dimension against at least one unit of slack.
This proves the selection, including pairs with one zero choice.
Multiplication by \(-g_i^{-1}\) places a selected \(D_i\) in the letter coefficient.
The invertible numerical change of variables then leaves one letter on each diagonal, and subtracting the letter coefficients of the right side from the variables leaves constant right sides.
The nonscalar output ensures a nonempty system and \(\gamma\ne0\).

In (9) there are \(3n+2\) entries beyond the tree and exactly that many equations in (10).
With root coordinate zero all tree coordinates vanish.
Then \(R_i=0\) forces \(P_i=0\) and \(q_i=0\) in the homogeneous system.
The remaining equations give \(LX=0\), hence \(X=Y=0\).
This checks square invertibility over the finite affiliated matrix ring.

For a fixed \(j\), a product \(b_i a_i\) equal to a power of one generator would express a different member of the minimal generating set in terms of the others.
Likewise \(b_j a_j^2\) cannot be a power of \(a_j\).
Equality with \(a_0\) for \(j=j_*\) would give either redundancy of \(a_0\) or \(a_j^2=1_G\).
Thus (11) avoids the designated labels.
Each separation or avoidance condition excludes finitely many choices of the next \(w_{jh}\).
Right translation transports the bounded detours around the identity, and the separation of deleted vertices keeps each detour clear of all the others.
A finite tree avoiding every \(p_{jh}\) can therefore carry all \(R_i\).

In a relation on (9) the possibly nonpolynomial part belongs to \(V\cap\mathbb CG\) and is supported in \(F\).
At \(p_{j,a_j^2}\) the sole surviving multiplier is the leading term of \(P_j\), since no letter of \(S^{\pm1}\) is \(a_j^2\).
After these coefficients vanish, \(p_{j_*,a_0}\) detects \(P_0\) with coefficient \(\gamma_{j_*}\ne0\).
The points for \(a_j\) then eliminate \(Y_j\), and those for \(1_G\) leave \(c(q_0-\gamma X)=c(u_0-u)\) against the tree.
Nonpolynomiality forces \(c=0\), proving independence.

### The marking and source scope

Each forest step joins distinct trees, so \(m-1\) steps suffice.
Right translation at each internal vertex separates its two neighbors upon deletion.
A shortest return segment or an original edge closing the walk would connect such neighbors without that vertex.
The new closing edge thus gives a simple cycle whose translates realize all forest joins after puncturing.
Its label has length at most \(m\le 2d-1\) in the required case.
If \(m=2d\), the distinct neighbors lie in different components, excluding a shortest reduced relator.
In right-edge coordinates only the edge from \(e\) to \(g\) crosses the chosen cut among positive steps.
Cyclicity with finite-rank factors gives the matrix entries \(\langle\lambda_b S_g\delta_{ag},\delta_e\rangle\) for all \(a,b\), proving injectivity.

I checked the used interfaces directly.
The selected findings for C131 [v1](Yin_R_A0165_v1.md#group-algebra-criterion) and [v2](Yin_R_A0165_v2.md#division-closure-criterion) are self-reviews.
Those for [v4](Yin_R_A0165_v5.md#prescribed-witness-space) and [C2031](Yin_R_A1998_v1.md#finding) are independent.
The latter also uses the opposite row convention in the coefficient comparison.
The recorded Gurvits Theorem 2.7 interface matches the paired choices with coordinate columns \(e_i\) repeated and rows \(C_i,D_i\), discarding zero terms.
It supplies attribution only, since the dimension induction proves the needed case.
I found no missing source input at this scope.
I did not re-audit the original publications, unrelated conclusions of the dependencies or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2054_v1.md#decision-initial) | Fixed C2054 v1 proposal and the inputs below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2054_v1.md#statement) | Both tests, bounded witnesses, marking fixed before the input, word bound and scope without uniqueness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2054_v1.md#argument) | Whole proof including the coefficient sign, realization, two translations, independence, graph construction and all exceptional cases. |
| [Finding](#finding) | [C2031](../../claims/Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Rank-two normalization and homogeneous endpoint coordinates, with the opposite row convention in (6) identified above. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Evaluated affine realization, witnesses on the selected generators and scalar Gram elimination. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Finite-rank tensor identification, fraction sign and unrestricted change of marking. |
| [Finding](#finding) | [C131 v4](../../claims/Yin_C_A0131_v4.md#decision-prescribed-space) | Homogeneous injectivity for a free marking, also checked with the cut projections. |
| [Finding](#finding) | [Gur04 U001](../literature/Gur04/Yin_U001.md#edmonds-rado-property) | Source attribution for independent selection using two copies of each coordinate column. |
