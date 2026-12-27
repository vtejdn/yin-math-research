---
author: Yin
---

# Exact comparison on kernels over a direct product with a free product

## Finding

At 2026-12-27T11:20 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2072_v1.md#statement) and [argument](../../claims/Yin_C_A2072_v1.md#argument) of [C2072 v1, initial decision](../../claims/Yin_C_A2072_v1.md#decision-initial) for Yin.
I was an isolated agent outside proof development.
I formed my findings from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the pertinent source arguments before checking the selected decisions and review coverage of the five dependencies.
I received no development discussion, author defense or earlier verdict on C2072.

I find (1)–(5) correct at their stated scopes.
The comparison matrix can have rational entries even when the kernel projection used to measure its action is unavailable over \(D_G\).
For finitely generated torsion-free products in the contract the criterion still requires the existence of all the opposite classes to give complete deletion.
The proof gives neither that assertion nor descent from \(G\) to \(K\).

### The order and the rank estimates

Since \(b\ge0\), mutual comparison is exactly equality modulo the vector subspace of functions bounded in absolute value by a multiple of \(b\).
Adding constants in the error bounds gives transitivity and compatibility with addition, and the cone in the quotient is pointed by mutual comparison.
Evaluation at \(1\) preserves the order since \(b(1)=0\).

For a generator \(s\) the rank of \([e,s]\) is twice the increase in trace from \(e\) to \(e\vee ses^*\), also for the inverse generator.
The product rule controls any finite change of marking, and the sum of the individual increases bounds the increase for the join.
Replacing \(e\) by \(1-e\) preserves each commutator rank, giving the asserted bound for \(b(1-e)\).
Every letter of \(L\) contributes zero.
The [three corners of a relative inverse](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) each cost at most the original commutator rank.
Thus C2071 applies before normalization to each fixed expression over \(R_G\), even without a finite marking of \(L\).

Writing \(E\) for the diagonal cut, \(XYE-XEY=X[Y,E]\) has rank \(O(b(e))\), while \(XYE=X(YE)\) gives the other bound directly.
Factoring \(X\) through each support and each support through \(X\) proves equality of their classes.
For a projection \(P\), \(EPE=(PE)^*PE\) has rank \(f_P(e)\).
Its spectral projection on \((0,1)\) has trace equal to the rank of \(EP(I-E)PE\), hence at most the commutator bound.
This controls the difference from \(\mathrm t(PE)\), proving the complementary cut formula and additivity on orthogonal supports.

### Attaining the two bounds

For the common left multiplier \(H=(I+T_0T_0^*+T_1T_1^*)^{-1/2}\), each \((HT_i)(HT_i)^*\le I\) and \(H\) is invertible over \(U\).
C22's Vandermonde estimate therefore applies to the bounded pencil with exactly the original ranks.
For degree one the sum of the deficits from the supremum on any finite set is at most that supremum.
Thus a parameter outside a finite union of countable exceptional sets preserves all requested lower bounds.
Only the original rational pencils are evaluated to construct the maps.

For \(A'=A\oplus I_j\) over the group ring and \(k'=k+j>0\), the quantity tested by the single-copy formula of C2009 with \(F=S\) satisfies
\[
  k'(1-\tau(e))+f_{A'}(e_S)
  \ \ge\ j+k(1-\tau(e))+f_A(e)+j b(e).
\]
Here \(e\le e_S\).
In the injection case the right side is at least \(k'\) for \(j\) dominating the comparison constant.
In the surjection case \(f_A(e)\ge\operatorname{rk}A-f_A(1-e)\), so the right side is at least \(j+\operatorname{rk}A\) for \(j\) absorbing the complementary error.
The same \(j\) works for all cuts, including those with zero boundary.
Both lower bounds equal the relevant maximum by input dimension or range inclusion.
The free factors meet C2009's size hypotheses and \(K\) is countable.
Its single-copy coefficients belong to \(D_G\) since the indicated inverses in the reduced algebra remain inverses in \(U\).
No coverage hypothesis on \(\mathbb CK\) enters this implication.

Moving the last square block to the identity along a line gives full rank there while retaining the achieved rank of the product at a common parameter.
Every initial segment of the columns of an injection is injective, so each leading Gram block is an affiliated unit.
C1985's scalar pivots then give rational inverses, in particular for the chosen square block \(J\).
Eliminating \(AF\) against \(J\) and clearing \(H\) in the bottom row leaves the block \(A(E-FJ^{-1}H)\) and loses exactly \(j\) in rank.
The group-ring border of a rational presentation \(\alpha L^{-1}\beta\) is equivalent over \(D_G\) to \(I_l\oplus A\), with \(l\) the size of \(L\).
The input transformation acts on the chosen columns, the output transformation preserves rank, and the same elimination removes \(l\).
Width zero gives the empty injection and gives surjection precisely for rank zero.
Necessity follows from (6) on the initial or final support.
At equality faithfulness turns equality of dimensions and inclusion into equality of the image modules.

### Kernels, opposite classes and projectives

For \(C\oplus A\) the top \(h\) rows of the column map can likewise be made invertible and normalized to \(I_h\).
The kernel of the resulting stack is \(\ker C\cap\ker(AV)\).
Over any fixed first output in \(\operatorname{im} C\) the possible second outputs form a translate of \(AV(\ker C)\), giving exactly the second row of (1).
Conversely \(\binom{I_h}{V}\) supplies the column map for either property.
At equality the same map has both properties.

A rational kernel projection supplies the opposite by the complementary support identity and the rational border.
Conversely a witness \(B\) for the opposite gives \(m=\operatorname{rk}A+\operatorname{rk}B\ge0\) integral.
The \(m\)-column injection onto \(\operatorname{im}(A\oplus B)\) gives its rational Gram projection, including the zero case.
Its first block \(Q\) is the range projection of \(A\).
On \(Q\) the operator \(AA^*+I-Q\) is invertible in the affiliated corner, and on \(I-Q\) it is the identity.
This gives the stated relative inverse and kernel projection.
Closure under scalar relative inverses suffices for star-regularity, and conversely matrix regularity gives all these projections when \(D_G=R_G\).
Since integer shifts are already invertible in \(\mathcal B\), testing the group-ring generators suffices.

For an idempotent \(a\), the stack with \(I-a\) has left inverse \((I,I)\), and a pair of elements of the two images lifts by their sum.
The first diagonal block of the range projection of this stack gives \(p\) with \(pa=a\) and \(ap=p\), so the rational modules coincide.
A split embedding gives \(q\) as a product through \(p\), forcing the class inequality.
Conversely \([f_{I-q}]=hu-[f_q]\) for size \(h\), so (1) gives \(Y=pVq\) with initial support \(q\).
The proposed inverse on that corner has product \(q\) with \(Y\) and reverse product the range projection of \(Y\), equal to \(p\) at equality.
All these identities restrict to rational columns.

For \(a=[f_X]-ju\ge0\), a negative \(j\) is absorbed by adjoining identities.
Removing the rational projection \(q\) of an injective \(j\)-column image inside \(\operatorname{im} X\) leaves exactly \(\operatorname{lp}X-q\) as the range projection of \((I-q)X\).
Orthogonal additivity subtracts \(ju\), even for \(j=0\).
The assumption \(-a\in\mathcal B\) now makes this residual projection rational by (2), proving surjectivity in (3).

### Gap and source scope

After enlarging the marking, (4) applied to \(e-\tau(e)\) gives \(\gamma^2 t(1-t)\le 2b(e)\) for \(t=\tau(e)\), since a difference of projections has norm at most one.
The displayed rank error is at most \(n\min(t,1-t)\le 2nt(1-t)\).
Hence the rank classes reduce to scalar multiples of \(u\), including at the endpoints.
The two possible orders of \(\operatorname{rk}A\) and \(\nu C\) give the two alternatives of (5).
For a numerical rank with denominator \(d\), bordering \(d-1\) copies adds only an integer to the complementary rank.
At integral rank the empty block suffices.

The direct sources suffice for these uses.
I checked the applicable independent coverage in [R2038](Yin_R_A2038_v1.md#finding), [R1976](Yin_R_A1976_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding) and [R53](Yin_R_A0053_v1.md#whole-argument-finding).
[R165](Yin_R_A0165_v1.md#group-algebra-criterion) is a self-review.
I checked C131 v1's equalizer and both directions of the finite-rank interface, including the sign from \(a\otimes t-s\otimes b\) after clearing denominators and the existential choice of both fractions for the same \(u\).
I used [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [Propositions 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) at the recorded JZ19 scope.
I did not repeat the underlying literature audits or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2072 v1 statement](../../claims/Yin_C_A2072_v1.md#statement) | All hypotheses, the ordered quotient, (1)–(5), module classification and numerical consequences. |
| [Finding](#finding) | [C2072 v1 argument](../../claims/Yin_C_A2072_v1.md#argument) | Whole argument including (6), both stabilizations, kernel comparison, realization of the monoid and limits on deletion. |
| [Finding](#finding) | [C2071 v1](../../claims/Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Marking, commutators, trace comparison before normalization, complementary cuts and the conjugation gap. |
| [Finding](#finding) | [C2009 v1](../../claims/Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Single-copy (1) at positive stabilized width with the marking as translation set and rational coefficients. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur borders, Gram inversion and rational support recovery for countable groups. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous generic ranks of bounded pencils after a common affiliated left multiplication. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of complete deletion with equality of the closures on the finitely generated torsion-free products. |
