---
author: Yin
---
# Independent review of relative rank convergence for tensor products and transports

## Finding

At 2026-12-21T17:45 UTC I found that the [argument of C1128 v1](../../claims/Yin_C_A1128_v1.md#argument) proves its full [statement](../../claims/Yin_C_A1128_v1.md#statement).
I checked the working file with Git blob ID `e305d0e9fb62d4e2028278db07250cdd01014156`.
I worked for Yin in an isolated agent context and took no part in developing or repairing the proof.
I formed my findings from the fixed proposal and its mathematical inputs without proposer discussion, author defenses or prior verdicts, then checked the assessments and earlier reviews.
This finding concerns the Claim alone.

### Passage to the quotient and the graphs

For each matrix the compact interval from zero to the smaller size contains every rank.
The [product compactness theorem](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) applies to all these intervals together, including for an uncountable algebra.
Every convergent subnet of rank functions has a limit satisfying all normalized Sylvester axioms since each condition involves only finitely many coordinates.
Adjoint invariance also passes to this limit.
A generator or its adjoint contributes zero rank even after multiplication on either side, and finite addition and entry insertion cover every matrix over the ideal.
The bound on rank differences therefore gives descent to the quotient, including for a noninjective coefficient map.
Greatestness there bounds the cluster rank from above, while C1074 (4) bounds it from below by the supremum of the limiting continuous observations.
The two bounds agree.
A subnet outside an open neighborhood of this common rank would have a cluster point in its closed complement, proving convergence of the whole net.

Both \(S\) and its stack with \(C\) now satisfy the rank hypothesis of C1076, for every fixed output system.
On affiliated columns the two equations for a relative inverse force \(y\) onto the initial support of \(X\) and \(Xy\) to be the final support applied to \(v\).
They admit a witness because \(X^*\) maps onto the entire initial summand.
This includes zero supports.
The construction in C837 and its adjoint thus produce fixed finite systems for the graph and its output even with unbounded coefficients.
The latter has trace dimension \(r([S;C])-r(S)\), and joint moments of the graph projections follow for every finite list.
No closed Hilbert space image assumption enters the algebraic elimination.

### Tensor ranks and infinite quotients

For identity transports on the whole vertex, a centered separator at a reversal vanishes.
The remaining nonempty reduced words have zero group trace, so C839 identifies the tensor law.
At a finite quotient \(P\), the regular permutation matrices commute with all vertex coefficients in the amplification.
Its normalized copy trace divides the expanded rank by \(\lvert P\rvert\), exactly as in C1125.
C1003 compares these evaluations on the full affiliated vertex, hence also after applying \(\pi\).
For each \(j\) use the selected finite quotient itself in C1125 (1).
The error tends to zero on every fixed matrix by the word estimate.
This gives the lower bound by the greatest extension, and the tensor evaluation itself gives the opposite bound.
Iteration uses monotonicity of the greatest extension in the coefficient rank from C1125.
A trivial factor changes nothing, and finite supports suffice for arbitrary generator sets and restricted products since the regular trace restricts to the regular trace on each subgroup.

The free-symbol assertion retains the stated joint convergence in law.
In exact tensor products the transformed coefficient symbols stay in the first factor and the group symbols transform to \(u/\sqrt{2}\).
Splitting each mixed moment therefore verifies this hypothesis by C1077.
In a separating sequence each group word has eventually the correct trace, including identity words.
With approximate relations the rank conditions kill the relation ideal in the cluster rank argument.

For (2) the coefficients twisted by \(Q\) belong to the same enlarged affiliated algebra for both tests.
The bound of C1125 is applied to the finite group \(P\) over that algebra.
The map \(x\mapsto(\bar x,x)\) embeds \(F\) in \(Q\times F\), while \(q\mapsto(q,\bar q)\) embeds \(Q\) in \(Q\times P\).
In each case the identity coefficient gives the subgroup trace and the original \(M\) remains a separate tensor factor.
Thus (1) identifies the first rank with \(\rho_F\), and the finite test has the regular rank of \(Q\), with no division by the size of \(Q\).
Neither the two dimensions nor the word lengths change under the twist, giving the same \((3b+a)/j\) and \(4n_k/j\) bounds.

### Projected systems at the edges

The kernel of \(\pi\) already contains the adjoints of its elements, so the competing rank kills the generated ideal by its restriction alone.
The transport equations on the chosen lifts consequently act on the actual \(E_i\).
On every left module each letter carries a solution and its witnesses to a solution of the transported equations.
The resulting inclusion \(TV\subseteq W'\) gives
\[
 b-r_{\mathrm{comp}}(T)\ \ge\ d(V\cap\ker T)
       =d(V)-d(TV)\ \ge\ d(V)-d(W')
\]
by C982.
Both \(d(V)\) and \(d(W')\) use coefficient systems only.
In the affiliated evaluation their values are the summed traces of the output projections.
The two-scale formula of C1076 commutes with the normal inclusions and isomorphisms, which preserve the trace norm, so transport sends \(q_i'\) to \(\theta_i(q_i')\).

On \(p\) the equations for membership in all \(V_i\) lose at most the sum of the ranks of \((I-q_i')p=(q_i-q_i')p\).
Thus the loss is less than \(\epsilon\).
Modulo \(W\) the \(Y_0\) term kills \(V\cap p\), costing at most \(d(V)-\dim(V\cap p)\).
Each transported term modulo \(W\) factors through \(\theta_i(q_i'-q_i)\), costing less than \(\epsilon\) in total.
After cancellation of \(d(V)\) this gives the claimed \(2\epsilon\) error at the chosen optimizer of C1003.
The estimate needs no common approximant across pencils.

If \(E_i=D_i\), the projection \(q_i\) itself is an output map.
For entrywise approximation, rank of the matrix error is bounded by the sum of the entry errors.
If \(P,Q\) are the range projections of \(X,Y\), respectively, then \((I-Q)X=(I-Q)(X-Y)\) bounds the dimension of the first range modulo the intersection by \(r(X-Y)\).
Interchanging the matrices bounds the other loss, and \(P-Q\) vanishes on the intersection and off the join.
C837 realizes the approximating ranges as outputs.
Finally the auxiliary block for a word is triangular with unit pivots, including the letter itself for an inverse step.
Splitting off this block gives the same rank shift in every evaluation.

For the group assertion the tracial GNS identification in C1077 matches the polynomial vectors for the vertex unitaries with those of the regular representation.
It gives a normal trace-preserving copy of the vertex algebra, and normality extends the subgroup relations to their von Neumann closures.
This supplies precisely the ambient comparison of C1003, with the regular law identified by C839.
The upper bound applies to each of the given laws separately, and lower semicontinuity at the regular limit gives the matching lower bound.
C1076 then applies as before.

### Evidence and source scope

I checked the invoked arguments and compared their scope with [R791](Yin_R_A0791_v1.md#finding), [R793](Yin_R_A0793_v1.md#finding), [R940](Yin_R_A0940_v1.md#finding) and [R961](Yin_R_A0961_v1.md#finding).
The Claim and review pairs match commits `8fd94012` for C837 and C839, `06928169` for C982 and `3f1ef033` for C1003.
For C1074, C1076, C1077 and C1125, restoring each initial selector and omitting the later decision reproduced the reviewed blob IDs in [R1031](Yin_R_A1031_v1.md#finding), [R1033](Yin_R_A1033_v1.md#finding), [R1034](Yin_R_A1034_v1.md#finding) and [R1078](Yin_R_A1078_v1.md#finding).

I used the recorded source inspections of Keh25, Theorem 1.22, [JZLA20, §2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures), [AP18, Theorem 7.2.8](../literature/Miy26/Yin_U004.md#miy26-u004) and [JZ19, Proposition 3.2](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for compactness, rank conventions, closed affiliated operations and relative inverses.
For the reduced construction I used R793's inspection of Fima and Freslon, §6, and [Ueda, Proposition 2.1](../literature/Ued08/Yin_U001.md#ued08-u001).
I found no unresolved source issue in these uses and did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1128_v1.md#statement) | All convergence conclusions, free groups and products, quotient bounds, edge criterion and group comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1128_v1.md#argument) | Whole proof, including both quotient passages, finite systems, tensor evaluations, subgroup traces and the edge estimates. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graphs, supports and outputs for expressions with relative inverses. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced word vanishing, uniqueness, orientation and regular group trace. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Inclusions on all left modules, dimension addition and pullback along ring maps. |
| [Finding](#finding) | [C1003](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Attained minimum for one input, least containing edge projections and greatest ambient rank. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Affiliated tracial laws, pointwise topology and lower semicontinuity for every fixed matrix. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Output trace, two-scale projection formula and joint moments under rank convergence. |
| [Finding](#finding) | [C1077](../../claims/Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Contraction coordinates, generated tracial representations and convergence on arbitrary generating sets. |
| [Finding](#finding) | [C1125](../../claims/Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Uniform finite regular tests, word estimates, greatest extension, monotonicity and iteration. |
| [Finding](#finding) | [Keh25](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Theorem 1.22 for the product of compact intervals indexed by matrices. |
