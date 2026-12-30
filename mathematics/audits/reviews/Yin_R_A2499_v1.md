---
author: Yin
---

# Amenable incidences with finite tests on the normal subgroup

## Finding

At 2026-12-30T08:15 UTC I independently checked the full statement, argument and examples of [C2519 v3](../../claims/Yin_C_A2519_v3.md#statement) in the working revision identified by its [initial decision](../../claims/Yin_C_A2519_v3.md#decision-initial) of 2026-12-30T08:13 UTC.
I was the isolated reviewing agent and took no part in developing the proof.
I received the fixed target and read its mathematical inputs without development discussions, author defenses or prior review findings.
I find the vertex inequality and the graph and example conclusions proved at the stated scope.

### The two compressions and the comparison

On restricting to a countable subgroup \(J_0\) carrying the Fourier supports, the quotient \(J_0/(J_0\cap N)\) embeds in \(J/N\).
For a test in \(J_0\cap N\) the same \(X\) works and \(\mathbb Z^{(Y)}\rtimes J_0\) embeds in the given lamp group.
Decomposition over right cosets preserves the regular spectral measure with the same coordinate sum, so both this group and \(J_0\) inherit the sign.
The intersections with the amenable blocks remain amenable and the intersections with the new kernel remain abelian.
C2521 part 1 ensures consistency of the intrinsic projections when passing between countable supports.

In the notation of v2 the partition tests use the amenable images \(q(A_i)\) in the sofic quotient.
Distinct labels in a part give distinct cosets in both compressions.
Since \(a_x,a_y\in A_i\), retaining \(L_i=N\cap A_i\) in \(a_y^{-1}W_{ii}a_x\) is unchanged by first restricting \(W_{ii}\) to \(A_i\).
This gives \(E_{L_i}M_I\le V_I\).
Both real forms lie between \((\|T\|^2+\|H\|)^{-1}I\) and \(e^L I\) on nonempty inputs.
The test for a retained coefficient of \(g\) is \(q(g)b_i(x)=b_i(y)\), valid also for nonabelian \(N\).
The inside and outside tests therefore give v2 (5) for finite sums, and compression bounds each column error by the full column error in the square norm approximation.

Use \(C=M^{-1}\), \(T_kU_k\) and \(U_k^*H_kU_k\) in v1 (4).
The metric and added matrix are at least \(e^{-L}I\).
The logarithm on the left of (4) is \(\ell(T_k^*T_k+H_k)+\ell M\).
With the full blocks over \(J\), the error before taking its positive part is
\[
 M^{-1/2}\big(\mathbb E_{\mathcal D_k}(U_k^*W_kU_k)-M\big)M^{-1/2}.
\]
Its square norm for \(\mathrm t/m_k\) tends to zero by the uniform bounds.
The normalized trace of the identity is the fixed original input width, so Cauchy–Schwarz gives an unnormalized positive-part trace of \(o(m_k)\).

C2522 gives one height fixed by the finite permutation twists, hence C2352 splits the minimizing projections for \(C\) over \(J\).
In C2522 (3) take \(D=M_I^{-1}\) over \(N\), \(A=L_i\), \(R'=V_I\) on each part.
The order just checked is precisely \(E_A D^{-1}\le R'\le e^L I\).
The theorem allows all the parts together with the same map \(T_kU_k\).
Indeed, if \(S_t\subseteq S'_t\) are the two sums of spaces being compared, then \(S_t\cap\ker(T_kU_k)\subseteq S'_t\cap\ker(T_kU_k)\).
Subtracting the integrated dimensions of these intersections on the respective sides of the dimension comparison gives the required direction for rank even with coupling.
This replaces \(-\ell M\) and the rank integral together by the lower bound with \(-\ell V\) and the projections over \(L_i\).
No equality of the minimizers over \(J\) and \(N\) is used.

### Limit and graph

Each \(L_i\) is torsion-free abelian, as required in C2521 (7).
For fixed finite \(E\subset A_i\) the tests on \(q(E)\) give \(Ea_x\subseteq\bigcup_{y\in I}a_yL_i\) at a proportion tending to one of the sites.
Thus (7) bounds the mean squared column error there by the error at the identity, which tends to zero as \(E\) exhausts \(A_i\).
The exceptional sites have bounded error and the exceptional parameters form a null set after the countable union for these inputs.
Returning by \(U_k\) gives the intrinsic projection in v2 (2).
The logarithms converge after division by \(m_k\) on fixed positive spectral intervals.
Continuous tests \(\min(1,l x)\) of the Grams give the limiting rank as a lower bound for the lower limit of the normalized ranks.
Fatou's lemma now gives v2 (2).
For trivial block groups and regular finite quotient models, an exact permutation twist retains a label on each diagonal copy precisely when its quotient permutation is the identity.
Eventual separation in \(J/N\) gives the asserted square norm convergence by summability of the squared coefficients.

The projection on a shared inverse form \(c^{-1}\) agrees under the edge identification by the finite restriction definition, including between the two types of vertex.
The trivial private groups satisfy condition 3 and give the full projection for \(0<t<L\).
With private widths \(n_0,n_1\) and stack kernel trace \(\nu\), the two rank integrals sum to at least \((n_0+n_1-\nu)L-\ell(c)\) by rank-nullity and C2521 (5).
The other terms of the graph identity sum to \(\ell(c)-(n_0+n_1)L\), leaving \(-\nu L\), exactly the logarithm on the kernel.
Removing it before taking \(L\) to infinity gives the omitted-zero sign on the stack.
The path lift and chain elimination of v1 apply with the same bound independent of chain length, giving \(4l\mathcal P(B)\ge -O_B(1)\) for every length \(l\) and fixed original matrix \(B\).
Only finitely many paths enter each such calculation.
A cyclically reduced loop of positive length has nontrivial powers, so the torsion-free vertex assumption suffices.

### Examples and source scope

C700 (3)–(8) supplies torsion-free \(K\) and residually finite \(P_0\).
Its diagonal list includes both \(Q\) and \(K\), products with repetitions and cyclic wreath operations, hence includes the sign tests for the product actions in C2522.
The subgroup generated by each projected test has finite image in its chosen target, and each nonidentity element of the original finite test is detected in some coordinate.
By the free group argument in C728 an amenable subgroup of the product of free kernels has cyclic or trivial coordinate images and is abelian.
Restriction to any subgroup preserves the three hypotheses with the intersected kernel.
For a nonhalting instance C700 (12) supplies the countably generated free group of infinite rank killed by all sofic images of \(K\).
Its nonidentity elements generate infinite cyclic subgroups, and restriction to the embedded vertex preserves the vanishing after the indicated HNN construction.
Free products use trivial edges.

I found no missing substantive source for the uses in v3.
I checked the seven fixed inputs below at the invoked statements and proof passages, taking their established upstream results as inputs.
This review does not independently reprove their entire dependency chains.
The sign gives zero as a uniform lower bound for both [A0006 questions](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) on this family only.
I draw no conclusion on completion of A0006, on general nonamenable edges or on the action hypothesis for the later groups of C700.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2519 v3 statement](../../claims/Yin_C_A2519_v3.md#statement) | Both types of vertex, all indicated blocks and paths, determinant sign, torsion and the entire example family. |
| [Finding](#finding) | [C2519 v3 argument](../../claims/Yin_C_A2519_v3.md#argument) | Whole proof including comparison before the limit, regular quotient models, mixed incidences, products, restrictions and cyclic gluings. |
| [Finding](#finding) | [C2519 v2](../../claims/Yin_C_A2519_v2.md#decision-reviewed-amenable-incidences) | Vertex estimate (2), countable reduction, partitions, (3)–(5), intrinsic limit, graph and torsion argument. |
| [Finding](#finding) | [C2519 v1](../../claims/Yin_C_A2519_v1.md#decision-reviewed-abelian-incidences) | Full block error (4), approximation and rank tests, graph identity (6), path elimination and reduced powers. |
| [Finding](#finding) | [C2522](../../claims/Yin_C_A2522_v1.md#decision-reviewed-lamp-comparison) | Action hypothesis, common height, (3) with coupled blocks and finite actions on the selected products. |
| [Finding](#finding) | [C2521](../../claims/Yin_C_A2521_v1.md#decision-reviewed-quotient-metrics) | Subgroup consistency, intrinsic definition (2), shared dimensions (5) and finite coset estimate (7). |
| [Finding](#finding) | [C2352](../../claims/Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Splitting of the projections for the chosen height and block diagonal metric. |
| [Finding](#finding) | [C700](../../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) | Structure and residual finiteness in (3)–(8), invisible subgroup in (12) and simultaneous choice of the tested groups. |
| [Finding](#finding) | [C728](../../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) | Tree and projection argument for amenable subgroups of finite products of free groups. |
