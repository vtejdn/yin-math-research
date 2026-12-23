---
author: Yin
---
# Determinant class and logarithmic filtrations over graph quotients

## Finding

At 2026-12-23T16:34 UTC an isolated AI reviewer for Yin checked the [initial submission of C1444](../../claims/Yin_C_A1444_v1.md#decision-initial) dated 2026-12-23T16:32 UTC.
The reviewer had no part in development and received the fixed proposal, its necessary mathematical inputs and the review instructions, without proposer discussions, defenses or prior findings on the submission.
The whole argument passes **conditional on the [statement of C1443](../../claims/Yin_C_A1443_v1.md#statement)**, whose proof is for separate inspection.
The other cited results were checked at their invoked interfaces.
This finding covers neither Task completion nor a new audit of the proofs of the prerequisites.

### Extension and comparison

Actual subgroup inclusion preserves the singular law by the right coset decomposition, including its mass at zero.
Consequently the subgroup rank group lies in the ambient rank group and its finite denominator divides the ambient one whenever the latter is finite.
For a fixed quotient \(Q\), the hypothesis needed to deduce logarithmic agreement is (1) for **all** extensions with this quotient and finite total denominator.
Take \(K=H\cap N\) and assume \(\mathcal L(K,N)\), so \(N\) has determinant class and (1) gives determinant class for \(G\).
Agreement of logarithmic filtrations at \(K\le N\) gives rank agreement there by [C1345 v2](../../claims/Yin_C_A1345_v2.md#a-single-graph).
C1443 then gives rank agreement at \(H\le G\).
This supplies both the ray hypothesis of [C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) and the extra hypothesis of [C1346 (3)](../../claims/Yin_C_A1346_v1.md#a-criterion-by-copies), which allows finite denominators other than one.

In the ray tree, an incident stabilizer pair has the form \(aHa^{-1}\le aG_i a^{-1}\) for a common \(a\in\Omega\).
For \(g\in G_i\), the image of \(aga^{-1}\) in \(Q\) is conjugate to \(\pi(f(g))\), with \(f\) identifying \(G_i\) with \(G\).
Intersection with \(V\) therefore gives the pair \(K\le N\) up to isomorphism, at either endpoint and independently of orbit representatives.
The [tree presentation](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) and C1345 give determinant class for \(V\).
The ray has denominator \(d(G)\), and its map to \(Q\) is onto even on one copy.
Thus the fixed-quotient hypothesis gives determinant class for \(\Omega\), proving the required implication by the criterion.

There is no circular use of agreement at the new stage.
For each vertex stabilizer in the graph step, the extension and the implication just checked are available at the earlier stage.
Every incident edge stabilizer contains \(N\), so the kernel comparison is the identity inclusion.
The graph theorem again applies.
For a normal tower both quotient factors occur earlier, and the intermediate preimage inherits its denominator from \(G\).
In a directed union a single preimage contains the support of the given matrix, and limit stages require no further operation.
The locally indicable base uses [C1437 (2)](../../claims/Yin_C_A1437_v1.md#group-extensions) with \(k=\mathbb C\) and finite \(d(N)\).

For the converse, \(\pi(H)\) belongs to the same hierarchy by subgroup closure.
Applying the established implication to \(K\lhd H\) and the subgroup \(K\) gives agreement at \(K\le H\).
For every permitted sequence of metrics over \(K\), ultrafilter and parameter, the same objective and nested lattices give [transitivity and restriction](../../claims/Yin_C_A1346_v1.md#passing-to-the-copies-and-back) through \(G\) to \(N\).
For \(N\le H\) the kernel comparison is automatic.
For \(K=1\) every scalar projection \(p\) uniquely maximizes the rank objective at \(0<t<1\), since equality in the bound \((1-t)\operatorname{tr}p\) requires \(W\wedge p=W=p\).
The trivial-edge case of [C515](../../claims/Yin_C_A0515_v1.md#statement) then supplies the determinant hypothesis on the copies of \(N\).

### Local denominators and arbitrary subgroups

Every finite support lies in a finitely generated \(J\), and \(J/(J\cap N)\) embeds in \(Q\).
This proves the local determinant assertion, including the case \(N=1\) for groups in the hierarchy.
Finite regular expressions and actual inclusions give \(R_G=\bigcup_J R_J=\bigcup_J D_J\subseteq D_G\), and regularity gives the opposite inclusion.
The same directed system has common kernel \(1\), exactly as required by [C1442, part 3](../../claims/Yin_C_A1442_v1.md#statement) for stable flatness.

For \(x\in U_J\cap U_H\), its bounded transform \(b\) has Fourier support in \(J\cap H\).
The operator \(1-b^*b=(1+x^*x)^{-1}\) has zero kernel, so \(b(1-b^*b)^{-1/2}\) recovers \(x\) in \(U_{J\cap H}\).
For a projection over \(R_J\), entrywise Fourier restriction to \(H\) is restriction to \(J\cap H\).
Both applications of [C399 v4](../../claims/Yin_C_A0399_v4.md#filtrations-with-finitely-many-possible-traces) therefore require rank agreement only inside \(J\).
For the tensor assertion the right support \(W\) of the row \(X\) is over the regular closure.
For any subgroup projection \(F\), \(XF=0\) is equivalent to \(FWF=0\), hence by bimodularity and faithfulness to \(F\mathbb E_H(W)F=0\).
This makes \(P=1-s(\mathbb E_H(W))\) the largest such projection.
If \(Xy=0\), the range projection \(yy^\dagger\) of the affiliated column lies below \(P\), where \(y^\dagger\) is the relative inverse.
Thus \(Py=y\) and \(XP=0\) justify the balancing for every finite tensor sum.

In the final graph case each vertex supplies agreement for every incident subgroup by C1443.
The words generating any given finitely generated subgroup and their connecting tree paths use only a finite connected subgraph.
Its group embeds and has denominator equal to the least common multiple of the finitely many vertex denominators by [C399 v4](../../claims/Yin_C_A0399_v4.md#cutting-a-graph).
This suffices even for unbounded vertex denominators.
The conclusions give individual finiteness for the indicated integral matrices, including zero, without a uniform bound or a claim that every finite denominator is one.

### Source scope

The [Luc22 transfer record](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) gives the finite-index determinant power law, which suffices for the finite base.
The stronger singular-measure scaling in the argument follows directly from the [coset representation](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index).
Each spectral projection of the absolute value has the same diagonal trace contribution at every coset representative by right translation, giving precisely the index factor with summed traces.
This also checks the left convolution convention for rectangular complex matrices.
The cited interfaces suffice at this scope, with the original external proofs outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1444 statement](../../claims/Yin_C_A1444_v1.md#statement) | All three parts, including special inclusions, local denominators, (3), arbitrary graphs and the individual integral consequence. |
| [Finding](#finding) | [C1444 argument](../../claims/Yin_C_A1444_v1.md#argument) | Whole argument and cited interfaces through the initial decision, conditional on C1443 as stated. |
| [Finding](#finding) | [C1443 statement](../../claims/Yin_C_A1443_v1.md#statement) | Applicability of the rank comparison and the finite-denominator consequences for closure equality and stable flatness only. |
