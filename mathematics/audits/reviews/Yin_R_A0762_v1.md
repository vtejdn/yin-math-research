---
author: Yin
---

# Independent review of rank continuity and localization at a marked group

## Finding

At 2026-12-16T17:05 UTC I independently reviewed the [C810 v1 candidate](../../claims/Yin_C_A0810_v1.md#decision-initial) for Yin at Git blob `82bbc382db017d9ba987e61bfca29be1fa0ee370`.
I worked in an isolated agent context with no role in proof development or repair.
I received the fixed candidate and scope, checked the statement, proof and mathematical inputs, and reported my first findings before consulting assessments and prior reviews.
I then checked the applicable earlier findings cited below.
The full argument establishes parts 1–3 over each stated field.
The universal locality test ranges over all finite markings, allowing the group and the number of generators to vary.
The criteria leave the universal conjectures and the deletion question open.

### Tuple evaluations and limits

Taking the least normal subgroup closed under extraction of positive roots and containing the required relators is effective by enumeration of finite deductions.
It lies in the realizing kernel, so the inequalities survive.
The resulting torsion-free quotient embeds in the same \(V\) for every list.
Right cosets give identical copies of subgroup operators with the trace taken on the identity coset, preserving supports and affiliated inverses.
For \(c\) as chosen, powers of \(1-W^*W/c\) decrease to the kernel projection, and the trace of each power is locally constant.
Thus every strict rank lower bound persists on an open set, as in [R389](Yin_R_A0389_v1.md#rank-jumps).
Intersecting that set with a prescribed basic neighborhood and using density transfers any upper excursion to tuples.
The countable word tests give a decreasing neighborhood basis, including at isolated markings.

The entrywise and matrix criteria for rank tending to zero agree by coordinate compression and finite subadditivity.
For \(Q\in\Sigma\) of size \(q\), lower semicontinuity and the upper bound \(q\) make both support defects of its evaluated relative inverse negligible.
The universal property therefore applies, and adjoints respect the two inverse relations.
In [C772's argument](../../claims/Yin_C_A0772_v1.md#evaluation-and-the-radical), triangular denominators implement multiplication in the correct order.
Leading Gram blocks of an affiliated unit are invertible by injectivity of the initial columns, so scalar pivots suffice over both fields, as checked in [R724](Yin_R_A0724_v1.md#single-relation).
This gives the image \(D\), and invertibility of the bordered matrix lifts units.

The coordinate unipotent operations in (6) preserve rank even for singular \(Q_s\).
Their output differs from \(\operatorname{diag}(Q_s,F_s)\) by a matrix zero in the quotient, so the absolute rank error tends to zero for every representative.
Subtracting the convergent denominator rank proves (1) and gives \(\ker\psi\subseteq J\) by faithfulness.
The unit test descends to \(A\) by lifting entries, giving \(I\subseteq\operatorname{Jac}(A)\) and equivalence of locality with that of \(D\).

### Regularity and the defect

Continuity applied to the bordered matrix forces \(I=0\).
If \(J\) is nil, then \(j^*j\in J\) is nilpotent for each \(j\in J\).
For a representative \((x_s)\) of \(\psi(j)\), every positive power of \(x_s^*x_s\) has the same support as \(x_s^*x_s\), so (5) gives \(\psi(j)=0\).
Conversely regularity of \(A\) gives \(x(1-yx)=0\) for \(x\in I\) with \(xyx=x\), and \(1-yx\) is a unit.
Then \(A\cong D\) is regular inside \(U_G\), with inherited positive definite involution, and minimality of the regular closure gives \(D=R\).

Restriction to the second factor's image loses at most the first factor's nullity in a product.
Applied to \(E_s(1-E_s)\), this proves (7) even for nonidempotent representatives.
The lower bound for \(1-E_s\) therefore bounds the upper limit for \(E_s\) by its actual rank, since the two actual images split the whole module.
For a rectangular inner inverse, the difference between the ranks of \(X_s\) and \(X_sY_s\) lies between zero and the rank of \(X_s-X_sY_sX_s\).
This transfers convergence from the idempotent to \(X\) and proves (2).

For (3) apply the product bound to \((1-X_sY_s)X_s\) along a subsequence approaching the upper limit of the ranks of \(X_s\).
The complementary rank has lower limit at least \(m-\operatorname{rk}_G X\) by (1).
In the division case, selecting independent columns and then independent rows of those columns gives a square submatrix over \(kG\) of size \(\operatorname{rk}_G X\) invertible over \(D\), hence in \(\Sigma\).
Elimination leaves exactly the Schur defect, including the empty minor at rank zero and empty complementary blocks at full rank.
Equation (6) now gives equality along every sequence, and the countable basis gives the individual continuity test.
For \(D=R\) a jump yields a nonzero entry in \(\psi(F)\), and (5) excludes nilpotence of its adjoint square.

In [C809](../../claims/Yin_C_A0809_v1.md#statement) the fixed number of columns converts (3) there to a lower limit of ranks at least the limiting marking's rank plus \(13\delta/16\) when \(\delta_i\to\delta>0\).
The calculation \(\Delta h+\Delta z\ge\bar p-\bar r\) uses both graph restrictions, as checked in [R761](Yin_R_A0761_v1.md#finding).
Approximating strict lower bounds with errors decreasing to zero in shrinking neighborhoods gives the claimed defect estimate without embedding the original sequence.

### Locality and the sources

In C399 v4, (8) at the identity expresses projection trace as the difference of two nullities for any unital \(*\)-subring, including \(\mathbb QG\), as verified in [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
Integral ranks therefore force both supports of each nonzero scalar in \(R\) to be one.
Conversely [R201 v2](Yin_R_A0201_v2.md#all-real-nullities) covers C248's transfer from complex failure to a rational failure on a finite power and the construction of exact rational projections.
For the free positive scalars \(x,y\) of rank \(1/2\) in C248, (10) uses invertibility of \(x^2+y\) to give a Schur complement of rank \(1/2\) fixing \(\ker x\) of that dimension.
This projection and its complement remain nonunits for either field.

Under \(\mathsf A_{\rm fp}\), the scalar ranks in \(D_k(V)\) are zero or one.
Relative inverses of square matrices in that ring agree with the ambient ones, so the product quotient embeds by the indicated vanishing criterion and contains \(A\).
By (1) a scalar with positive actual rank has invertible coordinates throughout some neighborhood in such a representative.
If \(\mathsf A\) fails, lift the half projection to \(a\in A\).
Then \(a\) and \(1-a\) are nonunits in \(A\) and units in the product quotient.
Their negative product \(a^2-a\) is also a unit there and maps to zero under \(A\to D\).
Continuity forces integer ranks by approximation in \(V\), proving the remaining implication in (4).

I checked [Chiodo, arXiv v4, pp. 5–6](../../literature/pdf/Chi14--arxiv-v4.pdf#page=5), Proposition 3.8 and Theorem 3.9, including the free product construction.
I accept the torsion-preserving embedding used there without reauditing it.
I checked [Jaikin-Zapirain, GAFA 29, pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), especially Proposition 3.2, matrix regularity in §3.4 and Proposition 3.4.
These apply to the countable groups here and both conjugation-stable fields, with rectangular matrices embedded in square ones.
I accept the affiliated ring foundations at the recorded scope.
In [Jaikin-Zapirain and López-Álvarez, arXiv v4, pp. 36–39](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=36), Proposition 7.2 gives the corresponding ultralimit inequality and §7.2 uses a rank ultraproduct.
This is a comparison only.
The local moment argument requires no hypothesis of virtual local indicability.
I found no unresolved source issue for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0810_v1.md#decision-initial) | Exact statement, proof and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0810_v1.md#statement) | Both fields, all markings and representatives, (1)–(4), nil and locality conditions, and product quotient assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0810_v1.md#argument) | Entire argument, including (5)–(7), density, all limit transfers, the fixed minor, the quantitative example and both universal implications. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#word-tests-and-traces) | Finite tests and trace moments. |
| [Finding](#finding) | [Chiodo](../../literature/pdf/Chi14--arxiv-v4.pdf#page=5) | Proposition 3.8 and Theorem 3.9 for a single universal group. |
| [Finding](#finding) | [C772](../../claims/Yin_C_A0772_v1.md#decision-reviewed-dyadic-classes) | Matrix fractions, involution, image and unit lifting. |
| [Finding](#finding) | [Jaikin-Zapirain](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Actual relative inverses and matrix regularity. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Projection traces in (8) for both coefficient fields. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Assertion 2 at trace one half in the unrestricted torsion-free class. |
| [Finding](#finding) | [C809](../../claims/Yin_C_A0809_v1.md#decision-reviewed-original-letters) | The base jump (3) for converging original markings. |
| [Finding](#finding) | [Jaikin-Zapirain and López-Álvarez](../literature/JZLA20/Yin_U001.md#approximation-proof) | Comparison with the rank ultraproduct in §7.2. |
