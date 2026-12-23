---
author: Yin
---
# Rank groups from finite subgroup preimages

## Finding

At 2026-12-23T16:38 UTC I independently checked the full statement and argument of [C1445 v1 through its initial decision](../../claims/Yin_C_A1445_v1.md#decision-initial).
I was the reviewing agent in a separate context and took no part in developing the proof.
I read the submission, then its mathematical inputs at their invoked scopes and the corresponding questions in the Task contracts.
I received no proposer discussion, defense or earlier finding on this submission.
The proof establishes (1), the class assertions and all three consequences.
I found no gap requiring correction.

### The hierarchy

The tree presentation in C399 v3 applies even when the action has a kernel, and restricting to a subgroup preserves absence of inversions.
At a surjection step the new quotient for \(J\le Q\) is \(q(J)\), and each required preimage is \(J\cap q^{-1}(B)\).
Both are at the preceding stage by subgroup closure there.
Intersections also give directed unions, and the same extension and union argument works for elementary amenable groups starting from finite and abelian groups.
Single vertices and suprema of sets of stage indices justify the common stages even for infinite graphs.

The trivial finite subgroup supplies the kernel for the inclusion in \(\mathcal R\).
For a torsion-free top quotient this is the only preimage needed, which covers the extension operation of \(\mathcal Q^+\).
For an elementary amenable kernel every finite subgroup preimage is elementary amenable.
In particular \(A\times E\to A\) has such a kernel for finite \(E\), justifying the second projection argument for \(A\times B\).
For several trees, fixing a first vertex and then a tuple in the remaining factors gives exactly the prescribed tuple stabilizer.
Factor preservation makes these restricted actions well defined.

### The rank calculation

With the sum trace, subgroup restriction preserves matrix ranks by the coset decomposition of C373 v3.
This proves necessity and one inclusion in (1).
Every rank group contains \(1\), so inclusion in \(b^{-1}\mathbb Z\) is equivalent to having finite least denominator dividing \(b\).
The locally indicable case uses C1436 with \(k=\mathbb C\) and the bound on \(N=G_1\).
C456 (3) uses exactly the common bound on preimages for an elementary amenable quotient, even without a bound on finite subgroup orders.

For the graph step each finite subgroup of \(Q_x\) has the same preimage in \(G_x\) as in \(G\).
Thus induction places \(\Lambda(G_x)\) in the proposed sum \(L\) and gives \(d(G_x)\mid b\) before the use of C1443.
For each endpoint the extension with total group \(G_x\) has quotient \(Q_x\in\mathcal R\), and \(G_e\cap N=N\).
The identity comparison on \(N\) gives the required rank agreement, also after conjugating to orbit representatives.
C399 v4 (2) now applies to the induced graph of stabilizers without assuming finiteness of \(d(G)\).

Finite matrix support suffices for the directed union step.
For the composite surjection the induction hypothesis first applies to every restriction with quotient \(q^{-1}B\), including \(B=1\).
It puts each \(\Lambda(J_B)\) in \(L\subseteq b^{-1}\mathbb Z\).
The second application has quotient \(P\) and kernel \(J_1\), with the required common bound already available.
Both applications are at the preceding stage.
The algebraic sum has precisely the common denominators of its summands, which proves the least common multiple assertion.

### Consequences and limits

The index of \(N\) in \(G_F\) is \(|F|\) even without a splitting, so C399 v4 (4) gives the asserted divisibility.
In the direct product the projection onto the closure of the range of \(X\otimes p_F\) is the tensor product of the corresponding projection for \(X\) and \(p_F\), whose trace is \(1/|F|\).
Thus \(\Lambda(N)/|F|\subseteq\Lambda(G)\) by additive generation, without needing a matrix of rank \(1/d(N)\).
It follows that each \(|F|d(N)\) divides \(d(G)\), giving the matching bound for the trivial action.

Once (1) gives a finite total denominator, C1443 and C1444 apply to the original extension.
They give the stated stable flatness, closure implication, determinant class equivalence and both subgroup comparisons, with logarithmic agreement conditional on determinant class.
For \(N=1\) and \(G=Q\) torsion-free, the scalar starting case gives denominator one, determinant class and equality of closures.
Nullity is the number of input coordinates minus rank, and the omitted-zero integral includes the individual integral-matrix case.
C131 identifies the existential equation with membership in \(R_G=D_G\) for each finite generating list.
These conclusions concern the specified class and give no uniform determinant bound or completion of the four general questions.
I checked the cited results as established inputs at the interfaces below, without a new audit of their entire dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1445 v1 statement](../../claims/Yin_C_A1445_v1.md#statement) | Entire hierarchy, extension, equivalence, rank identity, least denominator and consequences 1–3. |
| [Finding](#finding) | [C1445 v1 argument](../../claims/Yin_C_A1445_v1.md#argument) | All constructions and inductions, graph incidences, composite surjection, product calculation and applications. |
| [Finding](#finding) | [C456 v1](../../claims/Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | Formula (3) with the common bound on finite subgroup preimages. |
| [Finding](#finding) | [C1436 v1](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Formula (1) over the complex numbers with finite kernel denominator. |
| [Finding](#finding) | [C1443 v1](../../claims/Yin_C_A1443_v1.md#decision-reviewed-quotient-filtrations) | Rank agreement at each incidence and both conclusions for the total extension. |
| [Finding](#finding) | [C1444 v1](../../claims/Yin_C_A1444_v1.md#decision-reviewed-local-denominators) | Part 1 for determinant class and conditional logarithmic agreement. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Quotient classes, elementary amenable generation, tree actions and stabilizer presentations. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Rank conventions, graph formula (2) and finite-index bounds (4). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Trace and rank preservation under subgroup inclusion. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The finite-rank equation for an arbitrary affiliated element with equality of closures. |
