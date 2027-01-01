---
author: Yin
---
# Independent review of the signed lifts and finite sections in C2865

## Finding

At 2027-01-01T03:42 UTC I found the full [statement](../../claims/Yin_C_A2865_v1.md#statement) supported by the [argument](../../claims/Yin_C_A2865_v1.md#argument).
I was the separate reviewing agent and took no part in developing the proof.
I read the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the fixed mathematics of C2865 v1, then checked the comparisons and source passage listed below.
I received no prior verdicts, development discussion or author defenses.
This finding covers the reduction on torsion-free groups and makes no decision on either lower-bound question.

### Spectrum and finite sections

At either endpoint of an edge, its free letter determines the other endpoint.
Cancellation in the word of a closed walk would therefore force an immediate reversal.
Every component is an infinite tree, and orienting toward an end gives each vertex exactly one parent.
In \(D^*\) the parent-row term repeats each entry \(e\) times, while the child-row sums use every entry once in blocks of \(d\).
The reverse triangle inequality gives the stated gap for \(DD^*\).
The final projection of the polar part of \(D\) is the row identity, so its initial projection has summed trace \(r\).
The remaining projection on the column side has trace \(k-r=1\).
Tensoring that projection with the spectral projections of \(A\) gives exactly \(\mu_A\), including its atom at zero.
On the other summand positivity and the operator bounds give the interval in (2) with mass \(rm\).
This makes the omitted-zero logarithmic correction finite even for singular \(A\) or divergent logarithmic integral.
Counting \(r\) products per entry of \(D^*D\) and \(k\) copies of \(A\) gives the claimed coefficient bound.

In \(D\) the corresponding multiplicity is \(d\) and the child blocks have size \(e\).
For \(p=2/(1+\epsilon)\), the difference \(d^{1/p}-e^{1-1/p}\) is eventually positive since \(d/e\to1\) and \(2/p-1=\epsilon>0\).
The support bound \(rN\) applies to scalar entries, including the group and type coordinates.
Using \(\|Df\|_2\ge(rN)^{1/2-1/p}\|Df\|_p\) and \(\|f\|_p\ge\|f\|_2\) gives (3) with \(c=r^{-\epsilon}(d^{1/p}-e^{1-1/p})^2\).
Restriction of a row combination to the same columns can only decrease its norm, giving the asserted distance estimate.

### The two lifts

With the new orientation toward roots, (6) first determines values on child rows, then values on their child columns.
Each step has finite depth from its root.
There are at most \(M+2\) terms per output type at a column and two at a row.
Distinct slots within a type suffice since the slots for different types are separate scalar coordinates.
Each signed group term translates a whole field by a permutation.
Consequently one scalar slot receives at most one signed predecessor, and the same assignments work in every abelian group.
Summing restores both equations, including the root equation, and hence \(HRy=y\) on the full product.

Each selected row touches at most \(1+r(k-1)+M\) scalar columns, so the proposed weight counts at most \((rk+M)N\) tree columns.
At a column at least \(a\) children have weight no smaller than that of the heaviest assigned child, counting that child itself.
At a row the corresponding count is at least \(b\).
For one copy in \(f_v\), counting all \(A\)-occurrences with multiplicity costs at most \(M(N_v/a)^\alpha\) in powers of descendant weights.
The direct subtraction of \(f_v\) uses one grandchild through each child row, costing at most \(b^{-\alpha}\sum_u N_u^\alpha\).
Here \(\sum_u N_u^\alpha\le d^{1-\alpha}N_v^\alpha\) by concavity.
For a copy in \(z_u\), there is one direct child and one grandchild through each of the \(e\) child columns, giving the second coefficient in (7).
Both coefficients tend to zero for fixed \(M,\epsilon\) since \(1-2\alpha<0\).
All strict tests on \(r\) can be met simultaneously by effective search with rational exponents.

Only finitely many weighted columns lie below any vertex.
For positive subtree weight the maximum distance to one of them decreases at each relevant use, and (7) leaves \(N_w^\alpha\ge1\) for the current copy.
An output coordinate enters a single nonroot row even when prescribed at a root.
Thus the induction bounds each inverse column by (4), while the single predecessor property bounds each inverse row.
Discarding inputs outside \(T\) leaves all selected equations unchanged.

For \(A=0\) the generation-\(l\) ball has \(r(de)^l\) outgoing rows, each seeing one value of magnitude \(e^{-l}\).
The interior rows see zero.
Pairing \(H_{S,T}v=\delta_o\) against the proposed \(x\) gives \(1\le r e^{-l}\|v\|_1\) for the root column \(v\) of any right inverse.
Since \(N\asymp_r(de)^l\) and \(e>d\), signed copies cannot satisfy an \(O_r(\sqrt N)\) bound.
Also \(\|Dx\|_2^2=r(d/e)^l\to0\), so \(\|Hx\|_2\to0\) despite the coefficient one at the root.
This verifies the limitation of the finite distance estimate for real prediction.

### Congruences and quantifiers

Surjectivity of each finite map gives equal fiber sizes over \(\mathbb Z/q\mathbb Z\), including composite moduli.
Independence from the entire earlier field follows from independence on its finite cylinders, even without countability.
For common modulus \(Q\), the tuple over all divisors determines the residue modulo \(Q\) and has conditional entropy \(\log Q\).
Each component modulo \(q\mid Q\) has conditional entropy \(\log q\) given all earlier tuples.
The independence is between sites.

For \(A=B^*B\), squaring the positive singular values doubles the omitted-zero integral and preserves divergence.
With \(M=\|B\|_1^2\), a lower bound \(-L\) on the enlarged tests at size \(km\) and coefficient sum at most \(mrk^2+kM\) gives
\[
     \mathcal P(B)\ge-\tfrac12\bigl(L+rm\log(rk+M)\bigr).
\]
One may take a finite maximum over exact coefficient sums.
The enlargement is torsion-free when \(G\) is, and a common coefficient bound permits a common free factor for a family on one \(G\).
For a fixed word template \(Y\), taking \(M=\|Y\|_1^2\) before evaluation makes (1) with \(A=Y^*Y\) one fixed template on the enlarged marking.
Evaluation on the two commuting factors realizes every required test.
The reverse implications follow by inclusion.
The transfer preserves existence of bounds and their effectiveness when supplied, with no claim of preserving a particular growth rate.

### Source scope

[Banks, Garza-Vargas and Mukherjee, §3.1, p. 10](../../literature/pdf/BGVM20--arxiv-v2.pdf#page=10) give the mass \((k-r)/(k+r)\) at zero for the complete bipartite cover with zero potential and part sizes \(r<k\).
The unit edge weights here qualify, and normalization on the full adjacency divides the column nullity by \(r+k\).
The argument establishes the mass and gap directly.
I checked the statements of [C2608](../../claims/Yin_C_A2608_v1.md#statement) and [C1417](../../claims/Yin_C_A1417_v1.md#statement) for the tree comparisons, [C2858](../../claims/Yin_C_A2858_v1.md#statement) for the real observation setting and [C1203](../../claims/Yin_C_A1203_v1.md#statement) for its Gram tests under a frame identity.
These comparisons supply no necessary proof premise.
I found no unresolved attribution in the reviewed argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2865_v1.md#statement) | All hypotheses and conclusions, including singular inputs, common moduli and the torsion-free restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2865_v1.md#argument) | Entire proof, including both incidence estimates, both lifts, the lower example, the entropy and determinant transfers, and the scope of the comparisons. |
