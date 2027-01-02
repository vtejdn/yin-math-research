---
author: Yin
---
# Independent review of descent over the original coefficient ring

## Finding

At 2027-01-02T06:34 UTC I checked the entire statement and argument of C3037 v1 for Yin as a separate agent uninvolved in their development.
This initial review used the fixed text, the A0006 v2 contract and the mathematical inputs below, without proposer discussion, prior assessments or review findings on C3037.
I find the argument valid, including the equivalence for every \(L\le N\) under the standing hypothesis \(d_k(N)<\infty\).
I checked the cited results for applicability and found no unresolved source dependency in this deduction.
The upstream results are inputs to this review, which does not independently certify their full proofs or the external literature behind them.

### The corner and its rows

C1436 applies to the original conjugation-stable unital subring.
In particular \(p\) is the identity of both division rings \(F\subseteq D\), and \(pU_N\) carries a unital left \(F\)-action even though no right support \(p\) is imposed.
Expanding in a left basis detects a nonzero kernel tensor by at least one nonzero coefficient in \(D\).
Choose a shortest \(D\)-dependent family of left \(F\)-independent vectors.
From any second relation subtract the left multiple of the first matching its first coefficient.
The result is either the zero relation or a shorter one.
After normalization \(x_1=p\), this proves uniqueness for that family.

The restriction in C1431 preserves the minimizing trees and all formal labels, so the finitely generated \(H\) contains expressions for every \(x_i\).
The trivial \(H\) contradicts independence over \(F\).
Otherwise local indicability supplies \(\chi\), and C1436 gives the embedded skew Laurent ring and fraction description for this choice.
The common left denominator is legitimate over a division ring with an automorphism, and moving coefficients to the right of \(t^n\) keeps them in \(D_J\).
The resulting sums \(\sum_i a_{ni}u_i\) lie in \(pU_{\widetilde J}\) since \(N\le\widetilde J\).
The character action fixes them and separates the finitely many distinct powers even for unbounded entries.
The inverse power restores their left support \(p\).
Some \(a_{n1}\ne0\) because the denominator is nonzero, so uniqueness gives \(a_{ni}=a_{n1}x_i\).
All \(x_i\) thus belong to \(D_J\).
Their nonzero Laurent terms have degree zero, and the strict decrease in C1431 (3) forces each chosen minimizing label set into \(\ker\chi\), contradicting surjectivity on the subgroup they generate.
This proves (5) without assuming a division ring for the full group.

For each block one lift transports all its minimal projections into the representative block, where equivalences have degree zero.
This gives the common degree \(q_b\) of the \(y_i\) and makes \(x_b y_i\in R_N\), as required to form (6).
Equality of two cosets \(L_z q_b=L_z q_{b'}\) forces \(q_b^{-1}z=q_{b'}^{-1}z\) under the block action.
For the affiliated coset coefficients the common multiplier \(h=(1+\sum_b c_bc_b^*)^{-1/2}\) belongs to the subgroup algebra, has zero kernel and satisfies \((hc_b)(hc_b)^*\le1\).
The translated bounded coefficients have disjoint Fourier supports, so a zero total product implies \(\sum_j a_jy_bv_j=0\) separately for each block \(b\) in (6).

After right translation by \(g_b^{-1}\), (5) now applies.
For the return map the balancing identity is
\[
 (ac)y_b\otimes x_b w g_b
 =a y_b(x_b c y_b)\otimes x_b w g_b
 =a y_b\otimes x_b c w g_b
 \qquad(c\in F).
\]
Here \(x_b c y_b\in R_N\), \(y_bx_b=p\) and \(pw=w\).
The second factor on returning a term of (6) is \(x_by_b v_j=v_j\).
The paired maps \(y_i,x_i\) recover each other row, and the orbit sums exhaust the identity.
This verifies (1).
The left module retraction sends \(1\) to \(1\) and gives (2).
On the right, semisimplicity makes \(R_G\) flat over \(R_N\) and splits off \(R_N\), so tensoring preserves and reflects injectivity.
Associativity followed by (1) gives both directions for \(L\), without normality of \(L\).

### Fields and determinant tests

Choosing a representative in \(G\) for each element of \(Q\) gives one conjugate of the free rank-two factor per coset in \(N^+\).
An intervening product \(g_b^{-1}n g_{b'}\) with \(n\in N\) can be trivial only for equal representatives and \(n=1\).
This checks the reduced-word argument and leaves at least two infinite cyclic factors even when \(N=1\).
The cyclic field is rational and the cyclic rank group is \(\mathbb Z\) by the Laurent minor calculation in C1026.
With \(K=kF(N)\), C1025 and C1026 therefore give \(F(N^+)=F(N)\) and \(\Lambda_k(N^+)=\Lambda_K(N)\), since the latter already contains the integers.
These formulas allow arbitrarily many factors.
Consequently (2) applies over \(k\) to \(N^+\lhd G^+\), whose quotient is still \(Q\).
All complex scalars belong to \(U_{N^+}\), so C1025 (2) on \(G^+\) and (3) on \(N^+\) give exactly (3) of C3037.
Taking \(k=\mathbb Q\) yields the stated specialization, and restriction of coefficients suffices under the complex denominator hypothesis.

In the separate conjugacy-class case C1436 gives a finite rational rank denominator on \(G\).
Its rank lattice for the regular closure separates distinct elements by a positive distance, so the rank closure adds no scalars.
The ICC identification in C1025 and (2) place \(F(G)\) in \(R_{\mathbb Q}(N)\cap\mathbb C\subseteq F(N)\), with the reverse inclusion by subgroup monotonicity.
For \(G=1\) equality is immediate.

The field \(K\) is conjugation-stable and has the assumed finite denominator on \(N\), so C1437 (2) applies.
For \(J=G,N\) with \(J\ne1\), C1026 (4) on \(J*\mathbb Z\) uses \(kF(J)=K\).
Its cyclic factor satisfies determinant class over \(\mathbb C\) by the Laurent calculation in C1026.
For \(J=1\) the two-nontrivial-factor hypothesis of that criterion is absent, but the same cyclic calculation and finite-dimensional scalar matrices give both tests directly.
Group-ring matrices are bounded, so the positive logarithmic part is finite and the negative part off zero is the only issue.
At \(k=\mathbb Q\) clearing a common denominator changes the omitted-zero logarithm by a finite multiple of the rank.
This checks (4) with the contract's trace convention.
It gives no removal of \(F(N)\), general lower bound or completion of A0006 v2.

The comparison for complex coefficients uses C1436 to pass the finite denominator to \(G\), then C1443 at \(H=N\) and C417 (3) with both rank closures discrete.
C158 v3 supplies the shortest-relation method, and the action choices in C3035 motivate the question.
Neither comparison imports an extra hypothesis or establishes a denominator bound for those actions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3037 v1 statement](../../claims/Yin_C_A3037_v1.md#statement) | All hypotheses, quantifiers and conclusions (1)–(4), including the subgroup equivalence and the separate conjugacy-class case. |
| [Finding](#finding) | [C3037 v1 argument](../../claims/Yin_C_A3037_v1.md#argument) | Whole proof, including (5), (6), the transition to scalars and all cited interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted kernel and scope of the individual test only. |
| [Finding](#finding) | [C1436 v1](../../claims/Yin_C_A1436_v1.md#statement) | Finite denominators, actual rings, orbit matrices and Hughes-free corners. |
| [Finding](#finding) | [C1436 v1 argument](../../claims/Yin_C_A1436_v1.md#argument) | Homogeneous choices, subgroup corners, character action, coset independence and rank lattice. |
| [Finding](#finding) | [C1431 v1](../../claims/Yin_C_A1431_v1.md#statement) | Embedded skew Laurent fraction hypothesis (1). |
| [Finding](#finding) | [C1431 v1 trees](../../claims/Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) | Restriction with the same trees and labels. |
| [Finding](#finding) | [C1431 v1 terms](../../claims/Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term) | Strict decrease criterion (3) at degree zero. |
| [Finding](#finding) | [C1025 v1](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | Real field, scalar identifications (1)–(3) and ICC case. |
| [Finding](#finding) | [C1025 v1 graph fields](../../claims/Yin_C_A1025_v1.md#groups-and-fields) | Free products and subgroup monotonicity. |
| [Finding](#finding) | [C1026 v1](../../claims/Yin_C_A1026_v1.md#free-products) | Additive rank groups (2) and determinant criterion (4). |
| [Finding](#finding) | [C1026 v1 argument](../../claims/Yin_C_A1026_v1.md#argument) | Infinite cyclic ranks and logarithmic integrability. |
| [Finding](#finding) | [C1437 v1](../../claims/Yin_C_A1437_v1.md#group-extensions) | Extension equivalence (2) over the compositum. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#multiplication-over-the-normal-subgroup) | Method of shortest relations only. |
| [Finding](#finding) | [C1443 v1](../../claims/Yin_C_A1443_v1.md#statement) | Complex rank agreement at the normal subgroup. |
| [Finding](#finding) | [C417 v1](../../claims/Yin_C_A0417_v1.md#conclusions) | Complex comparison via (3) at finite denominator. |
| [Finding](#finding) | [C3035 v1](../../claims/Yin_C_A3035_v1.md#the-choice-of-action) | Motivating action choices only. |
