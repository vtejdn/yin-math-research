---
author: Yin
---

# Independent review of sphere ranks and quadratic annihilators of linear forms

## Finding

At 2026-12-21T16:29 UTC I found that each of the two arguments proves its full statement.
I inspected [C1112](../../claims/Yin_C_A1112_v1.md#decision-initial) at Git blob hash `50d606ca098620962975329d8142e1687ff47127` and [C1113](../../claims/Yin_C_A1113_v1.md#decision-initial) at `4e73482fbb0c9e2ba53aefdd04f4a0fd5c1db1e7`.
I worked for Yin in a separate agent context and took no part in developing or repairing either proof.
I received the fixed inputs, scope and objective without proposer dialogue or defenses.
I formed my initial findings from the statements, arguments and mathematical inputs, including the dependency and support locators, before consulting assessment outcomes or earlier reviews.
I verified the sphere comparison used in C1113 directly in C1112.

C1112 gives the two rank bounds, the homogeneous monotone limits and the joint estimates for sections with conjugates.
C1113 excludes quadratic annihilators through four variables and gives the strict rank bound and the conditional restrictions on a quadratic partner in five.
The existence of a five-variable quadratic partner remains open here.
This finding gives no Task completion verdict.

### Sphere evaluation and ranks

The dual action sends the coordinate of \(v\) to that of \(\rho(g)v\) under conjugation by \(g\).
Invariance and the two commuting regular actions give the trace and the normal copy of the group algebra as in C540.
The identity coefficient gives the factorization of \(\mathrm t(fa)\) used in (4), also for a nonfree sphere action.
The holomorphic degrees separate by rotations.
For the mixed spaces the two distinct real roots over the open ball force both remainder coefficients to vanish, including for \(r=1\).
This gives the stated dimensions and \(d_{n+m}/d_n=1+O((n+1)^{-1})\) for fixed \(m,r\).

The unitary invariance of each scalar space gives the constant diagonal \(d_n\).
In \(\|U_n c\|_2^2\), cyclicity puts the two basis functions together, so orthonormality leaves precisely \(\sum_i\|c_i\|_2^2\).
The common right denominator has full support and \(b c_i^*c_i b\le1\), proving injectivity on affiliated columns.
The same fraction argument extends the coefficient transport, and elimination preserves the twisted inverses over \(D\).
Taking adjoints and conjugating the sphere coordinates implements the reversal of C1102, including the transpose for matrices.

Writing \(k=\operatorname{rk}_M X_n\) and \(p\) for the column count, the two support inclusions in (5) give
\[
             p-k/d_n\le p-\alpha(X),\qquad k/d_{n+m}\le\alpha(X).
\]
The two deficits are \(k/d_n-\alpha(X)\) and \(\alpha(X)-k/d_{n+m}\).
Both satisfy the claimed error estimate, even for zero rank or constant dimension.
A strict rank loss gives a right kernel over \(D\) in large degree by the second inequality and elimination.
Conversely an evaluated nonzero polynomial column in the kernel has positive support trace.
Reversal yields the left test and preserves analytic rank.
In a zero product the top homogeneous product vanishes, giving the scalar domain criterion.

### Monotonicity and mixed sections

The normalization \(Y_n=\sqrt{d_{n+m}/d_n}\,X_n\) follows by dividing (5) by \(\sqrt{d_n}\).
The normalized graph column is an isometry by spectral calculus, with range the closed graph.
The two diagonal graph blocks therefore have traces summing to \(p d_n\) before evaluation.
Dividing these traces by \(d_n,d_{n+m}\), respectively, gives a sum at least \(p d_n/d_{n+m}\), hence a trace norm error at most \(p(1-d_n/d_{n+m})\).

Comparing coefficients of the homogeneous diagonal identity gives the symmetric tensor metric on the normalized rows.
Appending a letter twists the coefficients and then symmetrizes by the coisometry \(L\).
The multiplication identity sends each twisted kernel, range or graph into the next one.
For the range this uses the right factor \(Y_n^\dagger\) after twisting.
Thus \(L\Phi_V(B_n)L^*\le B_{n+1}\) in each case.
Evaluating the left side gives exactly \(W B_n W^*\) since the last letter intertwines the twist and its row is coisometric.
Normality and faithfulness identify all three increasing limits from the trace bounds.

In the mixed spaces the bounded sections compress multiplication on the trace Hilbert space, giving exact adjoints.
The invariant orthogonal complements allow a right denominator to pass through truncation on the input side and its adjoint on the output side.
Cancellation gives (6) without boundedness.
For a relative inverse the equations require \(y\) in the image of \(Y^*\) and \(Yy-x\) in the kernel of \(Y^*\).
The support identities determine precisely \(Y^\dagger x\), including at a singular section.
Introducing intermediate variables leaves only linear equations in the original entries and their adjoints, so the same system describes the section expressions.

Selecting coordinates on the kernel gives the difference of the two nullities, with the isometric inclusion on the added rows.
The resulting evaluated image is below \(P\) by (5).
Using the lower rank bound on \(L'\) and the upper one on \(L\) gives (8).
Removing rows adds at most \(b(d_{n+m}-d_n)\) dimensions even before selection.
This proves the rank estimate and bounds the cost of replacing each truncated projection in a fixed word.
In the evaluated word, each term containing \(I-W^*W\) has two end factors whose squared \(L^2\) norms are bounded by the respective \(\mathrm t(P-D_n)\), since \(D_n-D_n^2\le P-D_n\).
A single complementary projection can be squared to provide both factors.
The scalar insertions commute with the corresponding degree projections, so Cauchy–Schwarz gives the full \(O((n+1)^{-1})\) rate.
This controls joint observations even when relative inverses have no common norm bound.

### Rank profiles and five variables

I checked the normalization of C1109 on the two corners by dividing both traces by \(\mathrm t(A)\), as required by [C1106](../../claims/Yin_C_A1106_v1.md#decision-reviewed-optimal-law).
Complementing the cut gives (3) of C1113, since \((z-y)_+=z-y+(y-z)_+\).
The intersection formula gives monotonicity under \(U\le X\) and controls the upper endpoint.
On \([0,y]\) the bound on \(J\) follows from monotonicity of \(f\), and on \([y,x]\) it is the endpoint secant.
For \(U\le B_n\), integrating and subtracting \(f(y)\mathrm t(U)\) leaves at most the positive part term for \(B_n\).
The supremum gives the next positive part since \(Y(U)=B_{n+1}\wedge\Phi(U)\).
Multiplying by \(f(x)/(f(x)-f(y))\) yields the recurrence for \(K_n\), and the full cut gives the bound on \(b_{n+1}\).

Linear injectivity in C1104 gives \(a_1=0\) in both dimensions.
For \(r=5\), C1109 gives \(b_3\le21\).
In its (15) the lines with slopes \(7/3,63/22\) come from the exterior cut and enlargement, independently of the lower slope in (12).
The first line of (19) uses the positive partner estimate before any lower bound on \(a_2\).
Thus the two cases apply also when \(a_2=0\).
The bound \(D_{B_2}(7/3)\le49/33\) gives \(K_2=441/55\).

I recomputed the rational bounds using \(P_n(c)/P_{n-1}(c)=1+4/(n+c)\).
The two alternatives in (5) give common successive integer bounds \(40,70,115,178,264\) and \(K_8=414206520/1696651\) in the first case.
Subtracting the recurrence for \(K_n\) makes the remaining term grow by at most the factor \(y_{n+1}\) in (4).
The two leading coefficient ratios are \(2997133481/6065527325\) and \(31120364/63143275\), both strictly below \(99/200\).
Since \(\dim_D(FS_n)=d_{n+1}-b_{n+1}\), C1112 gives the asserted strict lower bound.
For \(FG=0\), the range of \(G\) lies in the kernel of \(F\).
In degree two the dimensions of \(GS_j\) for \(2\le j\le5\) are at most \(14,31,58,99\) by (5), leaving kernel dimensions at least \(1,4,12,27\), respectively.
The first supplies the required nonzero quadratic \(H\).

### Four variables

Injectivity on the complementary symmetric cut gives \(4(1-w)\le10(1-s)\).
For the reversed form the complementary cut has image rank at most \(1-s\) by C1102 (2), giving \(w\ge2s/5\).
If \(Y(E)=0\), the exterior square gives the second line in the maximum in (6).
Otherwise elimination gives a symmetric partner over \(D\).
Twisting the initial projection of the row cut gives rank at least \(2w/5\) on this partner.
On bottom spectral cuts the exchange bound then forces \(f(c_F)\ge2/5\), hence \(c_F\ge1/2\).

Under \(a_2\ge1\) the bounds \(t_2\le67/28,\ t_3\le80/41\) force \(b_3=11\).
A proper support of \(Z_{B_n}\) costs at least one unit of trace by the kernel description using the trace adjoint in C1109 (9).
This applies to the zero cut of a space defined over \(D\), with no integrality assumption on general spectral cuts.
The strict dimension tests for \(B_2,B_3\) give \(z_{B_2}\ge2/5\).
For \(Y(E)=0\), the two initial lengths give \(\int G_1(l')=9/16\).
Replacement from the right gives slopes \(2,75/32\) for the corresponding lower bound on \(w_1\).
Together with \(2/5\) these give the breakpoints \(45/128,15/11\) and \(\int J(L')=195213/17792<11\).

For \(Y(E)\ne0\) I checked the corrected second moment using \(D_1R=R\) and \(\mathrm t(I)=4\mathrm t(X)\).
The eigenvalue on \(K_1\) is \(-7/6\).
The two equal exchange compressions on \(K_2\) sum to \(-1\), and the subtracted lifted projection is positive.
The bound \(-2/3\) and the last-letter trace factor \(5/2\) give \(C_2=(5/2)(3/2)^2=45/8\).
The twisted changes on old rows preserve all three constrained dimensions, so an infimum of the moment suffices.
At the cut \(7/10\) the partial sum argument in C1109 bounds the rank of the projected symmetric partner by the sum of the positive dimensions.
This gives a subtraction of at least \(5\mathrm t(e)/36\) inside the moment bound up to the cut.
After factoring out \(v-1/2\), the remaining factors including \(C_j\) are at most \(176/245,11/2\), below \(12/7,40/7\).
On the upper interval convexity gives the same bounds using the values at \(7/10\) and \(4\).
This verifies both bounds in (8).

The first bound gives \(t_2\le16/7\), hence the stated three subsequent upper endpoints.
For \(X=S_2\ominus GD\) the full support test and secant give \(\mathrm t(Y(X))\le160/9\).
Thus \(a_3\ge3\) and \(18\le b_4\le242/13<19\).
The degree-four kernel contains all linear multiples of the preceding kernel, giving \(35-a_4\le(7/4)(20-a_3)\) and \(b_5\ge27\).
The two further full supports give the successive lower bounds \(1/4,2/5,1/2,4/7\) back to \(B_2\).
Strict convexity and equality in the last secant force masses \(1/2,5/2\) at \(4/7,16/7\).
The partial exchange bound at price one applies on precisely the old rows defining \(w_2\) and gives \(w_2\le1/7\).
Equations (7) and (8) then require \(41/7\le40/7\).
The contradiction proves the assertion, including smaller dimensions by the invariant direct sum embedding.
Conjugate reversal interchanges the sides and their dimensions throughout.

### Input coverage and source scope

After my initial findings I checked the relevant coverage in [R483](Yin_R_A0483_v1.md#finding), [R1060](Yin_R_A1060_v1.md#finding), [R1061](Yin_R_A1061_v1.md#finding), [R1063](Yin_R_A1063_v1.md#finding) and [R1066](Yin_R_A1066_v1.md#finding).
The C540 diff against the reviewed blob changes only assessment material.
Restoring the initial selectors and omitting the later decisions in memory reproduced the reviewed hashes for C1102, C1104, C1106 and C1109.
I used this coverage for the unchanged inputs and checked their applications above.
The [relative inverse conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) used in C540 match the support equations.

I accept the [Anantharaman–Popa source evidence](../literature/AP18/readme.md#central-spectral-variables) and the checks in R1060 and [R1067](Yin_R_A1067_v1.md#inputs-and-source-scope) at statement and applicability depth.
In the undated 338-page draft, §2.2 and §7.2, especially Proposition 7.2.3 and Theorem 7.2.8, give the spectral, polar and closed algebra operations in the finite tracial setting.
Nonempty amplifications admit the normalized trace, and rectangles are corners.
The unitary conjugations and normal inclusions here avoid the [problem with a neighboring remark](../literature/AP18/Yin_U003.md#polar-commutation).
I did not re-audit the external proofs.

For comparison I checked C426 with [R368](Yin_R_A0368_v1.md#twisted-polynomials) for its ordinary generic rank bounds and its domain result under soficity.
I checked the affiliated graph and inverse conventions of C1111 with [R1067](Yin_R_A1067_v1.md#finding).
The sections in C1112 can be singular and the argument uses the relative inverse equations directly.
Both comparisons serve only to locate the results in their mathematical context.
I found no unresolved source use within the two arguments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1112 proposal](../../claims/Yin_C_A1112_v1.md#decision-initial) | Fixed proposal, including sphere evaluation, product rule and rank comparison used in C1113. |
| [Finding](#finding) | [C1112 statement](../../claims/Yin_C_A1112_v1.md#statement) | All groups, degree systems, rank and division ring consequences, projection limits, expressions and rates. |
| [Finding](#finding) | [C1112 argument](../../claims/Yin_C_A1112_v1.md#argument) | Whole proof through the joint moment estimates. |
| [Finding](#finding) | [Evaluation and ranks](../../claims/Yin_C_A1112_v1.md#polynomial-evaluation) | Right coefficients, all dimension formulas, both rank bounds, reversal and kernel criteria. |
| [Finding](#finding) | [Monotonicity](../../claims/Yin_C_A1112_v1.md#monotonicity-in-homogeneous-degree) | Change of metric, added letter, three increasing contractions and trace norm errors. |
| [Finding](#finding) | [Mixed sections](../../claims/Yin_C_A1112_v1.md#sections-with-conjugates) | Exact adjoints, linear systems, relative inverses, two nullities, boundary ranks and joint moments. |
| [Finding](#finding) | [C1113 proposal](../../claims/Yin_C_A1113_v1.md#decision-initial) | Fixed proposal including the precise use of C1112. |
| [Finding](#finding) | [C1113 statement](../../claims/Yin_C_A1113_v1.md#statement) | Both sides, all indicated dimensions, asymptotic and analytic rank, and the conditional quadratic kernel bounds. |
| [Finding](#finding) | [C1113 argument](../../claims/Yin_C_A1113_v1.md#argument) | Whole proof including both partner cases, smaller dimensions and reversal. |
| [Finding](#finding) | [Upper part](../../claims/Yin_C_A1113_v1.md#propagating-the-upper-part-of-a-rank-profile) | Complement formula, secant and both recurrences. |
| [Finding](#finding) | [Five variables](../../claims/Yin_C_A1113_v1.md#the-five-variable-calculation) | Unconditional endpoint estimates, integer iteration, limits, strict inequalities and dimensions in (2). |
| [Finding](#finding) | [Four variables](../../claims/Yin_C_A1113_v1.md#four-variables) | Both cases of (6), corrected moments, support tests, forced equality and partial cut. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Crossed product trace, normal inclusion and relative inverse supports. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Unitary twists, denominators, division coefficients, complementary cuts and conjugate reversal in both proofs. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#central-spectral-variables) | Spectral calculus, polar data and affiliated operations in finite tracial algebras. |
| [Finding](#finding) | [C1104](../../claims/Yin_C_A1104_v1.md#decision-reviewed-exterior-cut) | Linear injectivity through dimension five. |
| [Finding](#finding) | [C1109](../../claims/Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Profiles, exchange and interval estimates, support tests, enlargement, corrected moments and the dimension-five bounds. |
| [Finding](#finding) | [C426](../../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Comparison with ordinary generic ranks and with the sofic domain result through four variables. |
| [Finding](#finding) | [C1111](../../claims/Yin_C_A1111_v1.md#decision-reviewed-graphs) | Affiliated graph observations and exchange for true inverses as context. |
