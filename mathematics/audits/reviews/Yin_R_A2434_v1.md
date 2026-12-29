---
author: Yin
---

# Independent review of rational configurations in the tensor square

## Finding

At 2026-12-29T21:33 UTC an isolated agent for Yin reviewed the full [initial proposal of C2461 v1](../../claims/Yin_C_A2461_v1.md#decision-initial).
The reviewer took no part in development and received the proposal and necessary inputs without earlier findings, development discussion or author defenses.
After forming the initial findings I rechecked the statement with condition 1 made explicit in the size bound.
The four-way equivalence, the bound with this hypothesis and the projection assertion pass.

### Quotients and finite restrictions

Each independent circuit coordinate gives a separate copy of \(D\).
Quotienting by the respective kernels leaves one coordinate per occurrence, even for repeated functionals.
The omitted member then maps its copy of \(D\) onto the evaluation image in (1).
The row space of the quotient list is therefore the bilinear annihilator of the row space of the functional list.
Restriction of relations and extension by zero exchange contraction and deletion on the actual representations.
Rescalings pass to inverse rescalings, and the annihilator of the rows of \([I_n\mid -A^{\mathsf T}]\) has basis the rows of \([A\mid I_m]\).
Kernel columns, the omitted member and inactive coordinates all use labels disjoint from the retained coordinates.
Choosing bases of contracted spans and lifting through successive quotients gives a single independent contraction.

Both density assumptions pass to each coset block by the splitting in C2223.
The two spaces of finite relations are the finite parts of the opposite projection spaces, so the circuit connectivity argument there applies to both lists.
For a circuit of \(N\) on \(D_0\), finitely many kernel vectors suffice to span all their restrictions to \(D_0\).
On any finite list containing their supports and \(D_0\), the conjugate of a functional vanishing off \(D_0\), extended by zero, therefore lies in the range of \(P\).
Circuit minimality gives dimension one, attained by the circuit relation.
This ensures the hyperplane property even after enlargement of the list.
The later restriction to independent \(T\) costs at most the rank of the list by contraction of complementary dual basis vectors.

### Separation and simultaneous choice of pairs

The basis graph proof in C2381 works inside each finite chain, including after quotienting.
The shortest path cancellations leave the endpoint coefficients nonzero and determine all multipliers up to scale.
For circuits joining \(1\) to escaping labels, bounded size would leave an independent nonempty constant part on a subsequence.
Finite detectors separate its span by density and eventually vanish on the entire escaping part, contradicting nonzero circuit coefficients.
This works also inside \(J\) for \(N\), since translates of \(B\) cover its generator steps.
A circuit exceeding the size of two radius \(s\) balls permits three separated sites.

The finite relation on \(B\) excludes cyclic \(J\) by the cyclic support argument in C2223.
This subgroup is finitely generated, torsion-free and amenable, so its almost invariant subsets are finite or cofinite by the argument there.
The components outside the ball have finite edge boundary, so filling the finite ones leaves a connected exterior.
Right translation preserves distances for the stated left steps.
The radius \(R_1\) detours cannot enter another forbidden translate and each replacement removes at least one encounter.
Each step's detectors therefore kill all contracted sites and keep the step's chain injective in the quotient.
Consecutive chains still share their nonzero junction column.

Taking a high power excludes all nonzero address differences at once, since only finitely many powers of the original element lie in the finitely many forbidden sets.
The quotient circuit leaves the pair nonzero and proportional after contraction of its other members.
The algebraic relation needs only finitely many additional periodic sites.
Using those sites and the other members already enforces the ratio, and adding the other sites of \(T\) cannot kill an endpoint since even the full contraction did not.
Basis extension inside any larger \(Y\) gives the claimed hyperplane.
Translating the relation fixes the ratio for each ordered pair of positions and offset.

The fixed step chains and bounded detours put all their labels in translates \(Fh^i\) along the address interval.
If the single-site detector has support \(S\), each extra site \(z\) with nonzero coefficient must satisfy \(Sz\cap Fh^i\ne\varnothing\) for some such \(i\), since its detector kills every other periodic site.
Thus \(z\in S^{-1}Fh^i\).
This bound is independent of the pair and survives the common enlargement by \(E_0\).
One list of size \(O(P_0)\) suffices, with word lengths \(O(P_0)\) using fixed generators.

### Coefficients, routing and cost

Changing bit \(k\) from zero to one multiplies \(\gamma_j\) by precisely \(c_k\).
The resulting edge differences impose equality in the \(w\) coordinates.
The low two bits of a block start vanish, so eliminating the two separate coordinates yields the same nonzero \(\alpha,\beta\) in each block.
The shorter equations determine the fresh variables uniquely, leaving precisely \(x-y-z=0\).
This permits subtraction and repeated summands without introducing an extra constraint.
C2384's presentation uses at most the sum of the bit lengths for the doublings and again for the signed additions, with \(O(m+n)\) further occurrences.
Zero outputs are covered by the initial zero symbols.

The occurrence arrows are a partial permutation because occurrences have separate slots.
The alternating coloring in C482 routes its completion in \(2p-1\) steps, including parallel matches.
The reflected order closes by one bit change and the padded step count is even.
Within each swap the two starting values use different extra bits, and adjacent steps use opposite parities even at layer zero.
Other pairs have disjoint position sets and the ordinary layer positions are permuted bijectively.
Hence the required paths identify exactly the intended symbols, with no internal intersection with the operation or distinguished slots.
There are \(O(L)\) arrows of length \(O(p)\), and \(2^p=O(L)\), \(2^l=O(p)\) give \(P_0=O(W)\).
The number of functional occurrences including restriction is \(O(W)\).

The projection case requires only an arbitrarily long first circuit, and right translation gives any indicated coset.
Under condition 1, restriction to the subgroup generated by the two finite supports preserves the annihilation.
C1092's Følner boundary estimate applies to this finite convolution, giving density in its kernel.
The adjoint outputs are dense in the initial space, on which multiplication by \(x\) is injective and sends \(p_g\) to \(xg\).
C2381 supplies a first circuit of at least the required length with both size and radius \(O(W)\).
Combining the two fixed generating sets gives the length bound, and the entire product has \(O(W^2)\) labels.
Columnwise denominator clearing and deletion of the identity allow arbitrary rational targets, including zero and repeated columns.
Distinct slopes give condition 3 and three such columns give dependence.
Without an annihilator both the original list and its tensor square are independent, which persists under the specified minors.

### Source scope

For the ends input I used [Stallings, 5.B.1, as inspected in Sta71](../literature/Sta71/Yin_U001.md#ends) through C2223, without auditing the original splitting proof.
C482 proves the binary routing result locally and gives its Beneš attribution.
The BKT26 record describes the comparison for graphs without isolated vertices and supplies no prescribed-endpoint routing premise.
I found no missing substantive source input at these interfaces.
This review covers neither the other results of the cited Claims nor a Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2461 statement](../../claims/Yin_C_A2461_v1.md#statement) | Equivalence, bounds under condition 1 and projection version on any one component. |
| [Finding](#finding) | [C2461 argument](../../claims/Yin_C_A2461_v1.md#argument) | Whole proof, including simultaneous finite realization, arithmetic, routing, counts and converse. |
| [Finding](#finding) | [C2223](../../claims/Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) | Dual restrictions, density, connectivity, cyclic support and almost invariant subsets on the finitely generated subgroup. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) | Density for the scalar kernel. |
| [Finding](#finding) | [C2381](../../claims/Yin_C_A2381_v1.md#decision-reviewed-tensor-circuits) | Common circuits, length and radius, composition of contractions and the two-circuit comparison. |
| [Finding](#finding) | [C2384](../../claims/Yin_C_A2384_v1.md#relations-with-at-most-three-terms) | Formal additive presentation and occurrence count. |
| [Finding](#finding) | [C2384 paths](../../claims/Yin_C_A2384_v1.md#connecting-occurrences) | Joining occurrences by a partial permutation. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Binary permutation routing and layer count. |
| [Finding](#finding) | [BKT26](../literature/BKT26/readme.md#yin) | Comparison only, using the recorded preprint scope. |
