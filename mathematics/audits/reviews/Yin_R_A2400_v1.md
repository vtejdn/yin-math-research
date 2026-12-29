---
author: Yin
---

# Simultaneous correction and the three faces of a free unitary matrix quotient

## Finding

At 2026-12-29T19:46 UTC a separate agent for Yin independently reviewed the entire [statement](../../claims/Yin_C_A2429_v1.md#statement) and [argument](../../claims/Yin_C_A2429_v1.md#argument) of C2429 v1, Git blob 4c71b5f185066f380c912ab42c9139b35dc57fc7 prepared at HEAD b075449367e127e1b7e84e268dccc4733fedba97.
The reviewer took no part in proof development and received the fixed Claim, the [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) for scope, applicable rules and mathematical dependencies, without development discussions, author defenses or prior findings on C2429.
The reviewer checked the earlier C2422 argument at its uses here and consulted [R2393](Yin_R_A2393_v1.md#finding) for that dependency.

**The proof establishes (1) with common choices, the finite matrix assertions and all three identifications in (2) for both classes.**
The two zero conditions on joint limits can differ as claimed.
This finding covers the analytic and tracial comparison for these quotients only and leaves Task completion outside its scope.

### The presentation and the two errors

The matrix unit relations with diagonal sum one and the corner relations for each generator and its inverse present the target over the rationals.
Indeed the matrix units transport the first corner to all entries, giving the inverse homomorphism by sending an elementary matrix with word entry \(w\) in position \((i,j)\) to \(e_{i1}w e_{1j}\), with empty word \(e_{11}\).
Imposing these relations on lifts gives a section of the induced quotient map once the expressions for the original generators and inverses are imposed.
The section hits all those generators and inverses, hence is onto.
Clearing denominators preserves the rational ideal.

For any chosen generating list, \(\ker H(X)=\bigcap_i\ker b_i(X)\) and \(\tau(H(X))=\sum_i c_2(b_i(X))\).
Thus \(c_j(b_i(X))\le\eta_j\) for each \(i\) and both indices \(j\).
Polar decomposition identifies the summed traces of the two support projections of a rectangular operator.
Its range and kernel give the two product bounds for rank, and the sum of two ranges lies in the range closure of the concatenated row, of rank at most the sum of the ranks.
Taking square roots preserves subadditivity.
For the tracial \(L^2\) norm, \(\tau(Z^*B^*BZ)\le\|B\|^2\tau(Z^*Z)\), with the bound for right multiplication following by adjoints.
Finite expressions in the ideal have the required estimates by the triangle inequalities and the uniform norm bounds from their fixed coefficients.
The bounds for fixed arrays and telescoping products therefore use constants independent of the model.

### One cut for both estimates

The matrix identities follow from \(e_{1i}e_{j1}=\delta_{ij}e_{11}\), \(\sum_i e_{i1}e_{1i}=1\) and \(e_{i1}e_{11}=e_{i1}\).
At the threshold \(1/2\) either rounding choice satisfies the factor two bound.
The scalar inequality controls the squared error after integration and the inclusion of its support controls rank.
Consequently \((AP)^*(AP)-P\) has both required bounds and acts as \(-1\) on the kernel inside \(P\).
For each cost this gives
\[
  \tau(h)\le c_j((AP)^*(AP)-P),\qquad
  \tau(P-P')=q\,\tau\Big(\bigvee_i h_i\Big)\le q^2\tau(h).
\]
Here the initial support of each coordinate row of \(h\) lies under \(h\), while its final support is \(h_i\).
Every coordinate of a vector in the range of \(h\) is killed by \(p'\).
Thus \(P'h=0\), so the restriction of \(AP\) to \(P'\) is injective even if its range is not closed.

The polar part has \(V_i^*V_j=\delta_{ij}p'\).
On \(P'\), the bound \(|1-t|\le |1-t^2|\) for \(t\ge0\) gives \(c_j(V-G)\le c_j(P'-G^*G)\) in both cases.
Hence \(VV^*\) is close to \(AA^*\) and \(\tau(1-e)=c_j(1-e)\) has the claimed order.
The same scalar bound includes zero for a compressed generator \(Z_l\).
Its two support projections are equivalent in \(p'Mp'\), so their complements have equal trace after every central cut of that corner.
Comparison on two central summands followed by faithfulness makes each subequivalence an equivalence.
Any resulting unitary extension satisfies \(Y'_l|Z_l|=Z_l\) and works for both costs.

The free group \(F_d\) admits the resulting tuple of unitaries as the images of its generators without further conditions.
Conjugation by \(V\) is multiplicative on the amplified corner since \(V^*V=P'\), and takes its unit to \(e\).
Replacing \(V_i,Y'_l,p'\) in the expansion by \(A_i,W_l,a\), with adjoints for inverse letters, changes its value by \(O(\sqrt{\eta_j})\) in each distance \(\sqrt{c_j}\).
The lifted polynomial has image \(\varphi(u_s)\), so its difference from \(u_s\) is controlled by the ideal estimate.
Adding \(1-e\) contributes its trace to either cost of the added term and preserves every specified word identity.
Squaring the triangle bounds and summing gives (1) with the larger of the two constants.
The construction allows \(p'=0\), and zero defect forces \(e=1\) and equality of the tuples by faithfulness.

### Matrix sizes and optimal order

The \(q\) equivalent diagonal projections force the dimension of \(e\) to be a multiple of \(q\).
When the ambient size is divisible by \(q\), filling the complement changes each generator by an operator of norm at most two supported there, so the two costs of this change are at most \(4\tau(1-e)\).
For \(q>1\) the trivial character cannot annihilate the whole kernel, since a unital scalar image of the matrix units would have \(q\) equal diagonal idempotents summing to one.
Writing \(\lambda:=\sum_i |b_i(1)|^2>0\), the example in size \(nq+1\) has defects \(\eta_2=\lambda/(nq+1)\) and \(\eta_r=1/(nq+1)\).
Divisibility forces loss at least \(1/(nq+1)\) for every extraction, proving sharpness for the discarded trace in both estimates.

### Joint limits, ranks and traces

Scalar extension to \(k\) preserves the surjection and the involution.
The normalized block rank and diagonal trace are continuous affine functions of the stated coordinates.
Lifting each entry into the first matrix corner recovers the original rank after multiplication by \(q\), and lifting a word there recovers its moment by the same factor.
These equalities persist on the compact joint closure and its projections.
For an actual tuple the rank agrees with the rank of its law, since the support trace of \(Z^*Z\) is determined by its moments on a bounded interval.

For a net approaching \(r(H)=0\), telescoping makes the rank of the difference tend to zero for each fixed matrix.
Subadditivity gives \(|\operatorname{rk}U-\operatorname{rk}W|\le\operatorname{rk}(U-W)\) for the two evaluations.
Moment changes vanish too, since \(c_2(X_i-Y_i)\le4c_r(X_i-Y_i)\).
For \(\sigma(H)=0\) in the trace projection, the squared norm estimate alone gives moment convergence by Cauchy–Schwarz.
In both cases the corrected observations are weighted sums from \(e\) and \(1-e\).
Renormalizing on \(e\) changes a word moment by at most \(2\tau(1-e)\) and an \(a\times b\) rank by at most \(\min(a,b)\tau(1-e)\).
Eventually \(\tau(e)=q\tau(p')>0\), and for a matrix \(T\) over \(p'Mp'\) of size \(q\),
\[
 \frac{\tau(VTV^*)}{\tau(e)}
   =\frac1q\sum_i\frac{\tau(T_{ii})}{\tau(p')}.
\]
The same formula on support projections at each matrix size gives the required rank normalization.
The normalized corner on \(p'\) is an allowed model in each case, including a full matrix algebra for finite matrix tuples.
Compactness gives the two image equalities, and projection of the joint equality gives the rank equality because its condition depends only on rank.

Exact amplified models satisfy every indicated group restriction, so the restricted closures still contain the images and lie inside the respective unrestricted closures.
Direct sums preserve all these restrictions, with repetition approximating arbitrary weights for matrices.
The nonnegative continuous affine coordinates therefore expose the indicated faces whenever proper.
Finally C2422 applies to the unrestricted models for this \(k\) and the finite nonempty alphabet.
Take a finite amplified model, whose trace belongs to \(B_m\) in both classes.
Its pair with the greatest rank lies in \(K_m\).
The trivial character forces the greatest rank of \(H\) to be one for \(q>1\), whereas the amplified trace kills \(H\).
This use of the greatest rank requires no assertion about its fiber under extra group restrictions.

### Source checks

The reviewer checked the statements in the undated Anantharaman–Popa draft and Conway's second edition at the locators below and accepts them for the indicated uses.
Rectangular polar decomposition follows by placing the operator in an off-diagonal block of a square amplification.
The von Neumann algebra results keep the polar parts and spectral projections in that amplification.
The source checks cover applicability and do not constitute fresh audits of the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2429_v1.md#statement) | All hypotheses, simultaneous estimates, word identities, matrix sizes, sharpness and three faces for both model classes, including the distinction on pairs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2429_v1.md#argument) | Entire proof including the presentation in the statement, common kernel cut, polar extensions, reconstruction, divisibility, both limits and group restrictions. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Analytic and tracial comparison for these free unitary matrix quotients only. |
| [Finding](#finding) | [C2422](../../claims/Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Model classes, compact convex closures, ranks determined by actual laws and the unrestricted greatest-rank fiber in both classes. |
| [Finding](#finding) | [R2393](Yin_R_A2393_v1.md#finding) | Earlier independent coverage of C2422 at these interfaces. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8, printed p. 38, comparison in the coefficient corner on central summands. |
| [Finding](#finding) | [AP18 on supports](../../literature/pdf/AP18.pdf#page=38) | Propositions 2.2.1 and 2.2.4, printed pp. 32–34, Borel calculus, support projections and polar parts inside the algebra. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Edition and inner product conventions applied to the summed matrix trace. |
| [Finding](#finding) | [Con90 on inner products](../../literature/pdf/Con90.pdf#page=18) | I.1.4–5, printed p. 3, Cauchy–Schwarz and the triangle inequality. |
| [Finding](#finding) | [Con90 on polar decomposition](../../literature/pdf/Con90.pdf#page=257) | VIII.3.11, printed pp. 242–243, initial space and closure of the range. |
| [Finding](#finding) | [Con90 on spectral calculus](../../literature/pdf/Con90.pdf#page=278) | IX.2.2–3, printed pp. 263–264, spectral projections and bounded Borel functional calculus. |
