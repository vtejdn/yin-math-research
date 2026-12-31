---
author: Yin
---

# Review of rank stability and logarithmic bounds with torsion outside marked balls

## Finding

At 2026-12-31T03:14 UTC I independently checked the full [statement](../../claims/Yin_C_A2659_v1.md#statement) and [argument](../../claims/Yin_C_A2659_v1.md#argument) of C2659 v1 for Yin.
I had no role in developing the proof.
This initial review used the fixed mathematics, the direct inputs identified below, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules, without prior findings or development discussion.
I find the proof valid, including the uniformity in the parameters, the finite radius and both tree assertions.

### The finite quotient and the denominator

At height zero there are finitely many marked quotients \(E\) of order at most \(c(m)\), with identity padding available for the empty marking.
Along a constant choice, each limit relation dies in \(E\), giving the asserted surjection.
The identity \(xs_e=s_{xe}(s_{xe}^{-1}xs_e)\) gives the kernel generators by iteration, and every test in those generators is a fixed word test upstairs.
Free images preserving successively larger balls therefore converge to the finitely generated limit kernel.
The two unipotents act on the two strict cones as claimed, and conjugating a reduced word with unlike end types can give like end types without cancelling an entire end power.
Distinct conjugating powers give free generators since the intervening differences of powers are nonzero.
Thus each free image embeds in \(\mathrm{SL}_2(\mathbb C)\).
The [Noetherian argument](../../claims/Yin_C_A1584_v1.md#a-finite-product-for-each-finitely-generated-group) applies in a fixed number of variables.
Once the finitely many generating relation equations hold, every limit relation holds in that free image, while any prescribed finite set of nonidentities survives eventually.

This verifies the hypothesis of [Wise, §17.a, Theorem 17.4, p. 169](../../literature/pdf/Wis21--author.pdf#page=169) in the finitely generated case.
The special finite cover is compact, and its group has finite index also in \(G_\infty\).
With trivial multiplier, [C1177 (1)](../../claims/Yin_C_A1177_v1.md#statement) gives ordinary ranks in \(b^{-1}\mathbb Z\) because all finite subgroup orders divide \(b\).
Using [C1582](../../claims/Yin_C_A1582_v1.md#finite-data) with trivial quotient and \(\delta=1/b\) transfers this grid to relative inverse expressions.
This step does not require \(|E|\) to divide \(b\).

The coset unitary transports the entire matrix before each relative inversion, including its kernel and polar decomposition.
Each diagonal kernel trace evaluates the original operator at a translate of the identity vector, so the block trace is \(|E|\) times the group trace.
This scales ranks and both integrals by the same factor via spectral projections.
For the kernel markings [C1584 at \((0,1)\)](../../claims/Yin_C_A1584_v1.md#consequences) supplies local indicability and compact containment in [the required class](../../claims/Yin_C_A1580_v1.md#a-class-of-groups).
With trivial kernel in the block calculation, every used word becomes the identity, so the tests are numerical polynomial matrices and their positive rank increments are at least one.
Once the finite word comparisons agree, the same numerical ranks are compared at each \(z\), with no dependence of the index threshold on \(z\).
[C1583 (2)](../../claims/Yin_C_A1583_v1.md#two-logarithmic-tails) then gives the claimed cost after division by \(|E|\) and union over the finite quotient choices.

### Induction and finite radius

The top quotient limit lies in the prescribed compact family and is an image of the marked limit by persistence of each relation.
Validity of the finitely many test presentations stabilizes before any rank gap is invoked.
Each used tuple generates a convergent sequence of subgroups whose limit inherits the finite subgroup condition.
Intersecting the shorter series preserves adjacent normality and embeds each new factor in its old factor, including the one bounded by \(c\).
Right cosets give copies of the subgroup operator with the same spectral measure at the identity.
Induction thus gives simultaneous agreement of all used rank functions on the grid, so adjoining rows gives either zero gain or at least \(1/b\).
This justifies both finite rules, with the integer rank combination preserving the grid.
For top constant \(C\) and inductive constants \(A_T\), the choice \(C(1+\sum_T A_T)\) works with the concatenated numerical lists over all candidate tests, since every cost is nonnegative.
These choices precede subsequence selection, so a subsequence of failures even at varying parameters is impossible.

A limit finite subgroup has fixed word representatives with a finite table of equalities and inequations.
Eventually the corresponding subgroup is contained in the growing ball, giving the required divisibility.
Two sequences agreeing on growing balls have a common subsequential limit, so eventual agreement with its entire rank function proves the radius assertion.
Full column rank detects zero kernel by faithfulness.
Omitting zero gives \(\mathcal P\ge -L_-\), including the zero matrix, and finitely many signed placements with identity padding suffice for a fixed coefficient budget.
This yields restricted lower bounds under the stated ball hypothesis and leaves the general contract open.

### Tree actions and source scope

I checked the [C399 v3 presentation](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) against [Diekert and Weiß, arXiv v3, Remark 3.13(ii) and the coset incidences, pp. 25–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=25), [Theorem 3.19](../../literature/pdf/DW13--arxiv-v3.pdf#page=30) and [Corollary 3.20](../../literature/pdf/DW13--arxiv-v3.pdf#page=31).
The inversion-free actions qualify even for infinite graphs.
Killing vertex groups leaves one free generator per unoriented edge outside a spanning tree.
In the kernel quotient graph each lift of the spanning tree is a copy indexed by that free group, and the remaining incidences connect these copies along its Cayley tree.
Rooting at any vertex now gives consistent linear extensions along unique paths, hence a retraction onto that vertex group.
The commutator subgroup misses every vertex stabilizer and acts freely, while the abelianization has exponent dividing \(p\), giving the bound \(p^m\).

In (3) the marking recovers \(a\) and its rotations, and finite subgroups fix a vertex and hence embed in \(A_i\), itself of order \(2^i\).
In a reduced word shorter than \(i\), a single added power \(z^{\pm i}\) cannot disappear against the original letters.
Two facing added powers give \(z^i z^k z^{-i}\) with \(k\ne0\) by reducedness.
Direct adjacency of two copies of \(a\) before combining powers would require \(y^{-1}y\), also excluded.
Every first-factor block with a nonempty \(t\)-run has nonzero height, proving the free limit.

I found the direct source identifications and applicability sufficient.
I accepted the cited external statements at the indicated passages and checked the fixed project inputs at their uses, without re-auditing the external proofs or the full chains behind those inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2659_v1.md#statement) | All family hypotheses, simultaneous ranks, both costs, radius, integral consequences and tree examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2659_v1.md#argument) | Whole proof, including finite-index transport, induction, uniform choices, compactness, tree actions and direct dependency applications. |
