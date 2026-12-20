---
author: Yin
---

# Independent review of coefficient fields for graph ranks and free products

## Finding

At 2026-12-20T20:47 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1026_v1.md#statement) and [argument](../../claims/Yin_C_A1026_v1.md#argument) in the [revision registered at 2026-12-20T20:43 UTC](../../claims/Yin_C_A1026_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I received the fixed claim, the applicable rules and human scope, the relevant Task contracts and the named mathematical inputs.
I checked the argument and its inputs before comparing the earlier findings on those inputs.
I received no development dialogue, author defense or earlier finding on C1026.

**Mathematical conclusion.**
The argument establishes (1)–(5), greatestness on \(KG\) and the stated logarithmic equivalence for general graphs.
I found no unresolved mathematical step.
The rank statements use arbitrary subfields of \(\mathbb C\), and the passage from \(\mathrm{DC}_k(G)\) to the regular closure uses the stated conjugation stability.
No common lattice assumption enters either argument.

### The two incidence calculations

The tree identifies all copies of \(K\), and the edge relations make the other letters commute with \(K\).
Hence the graph ring maps to \(KG\) and the group presentation gives the inverse on generators.
Right cosets give the same trace and spectral measures at either embedding of an edge, so the vertex ranks are compatible.
By C839 the reduced path trace is the group trace, since an edge expectation keeps exactly the elements in its subgroup and a positive-length reduced path has trace zero.
This applies also after adding the identity leaf.

In the reduction of [C983](../../claims/Yin_C_A0983_v1.md#general-matrices-and-the-value-on-subgraphs), \(j\) crossings add \(j\) columns and a triangular pivot with diagonal entries \(1\) or \(u_e\).
Thus the incidence matrix has rank \(j+r(X)\) and the same nullity as \(X\) for each competing rank.
At the added leaf of width \(n\) there is no output.
For its projection \(p\) and root coefficient \(H\), passing to the full input increases the root image dimension by at most
\[
                       r(H(I-p))\le n-{\rm t}(p).
\]
The right side equals the gain in input dimension.
For a projected system \(V\) the corresponding estimate is \(n-d(V)\), since the addition map from the other images times \(V\) has kernel contained in the kernel of the corresponding map on the enlarged domain.
Consequently C981's greatest optimum has full leaf and C983 permits the full formula.
No automorphism has to act on an infinite leaf algebra.
These calculations also cover a single original vertex without edges and zero block sizes.

### Descent and comparison

Once the leaf input is full, all remaining edge ranges are right submodules in finite regular representations.
For idempotents \(p,q\), inclusion of the first image in the second is equivalent to \(qp=p\), which is preserved and reflected by each faithful embedding.
Thus idempotents with equal ranges give identical incident images.
The trace is ordinary complex rank divided by the group order, with no division by the block width.
In (6) each vertex image is the range of the horizontal concatenation, including separate variables for both occurrences of a loop.

C1025 gives \(F(J_v)\subseteq K\) for every vertex.
Each \(\sigma\in\operatorname{Aut}(\mathbb C/K)\) therefore preserves the rank of the whole concatenation over \(\mathbb C J_v\) after transport of its idempotents.
It preserves the finite edge traces by minors and permutes the trial subspaces in order, with inverse induced by \(\sigma^{-1}\).
The greatest optimum from C981 is unique in that order, so its ranges are fixed even though the transported idempotents need not be selfadjoint.

In fixed group coordinates the reduced echelon basis of each range is unique.
The fixed-field argument of C7 v10 applies to arbitrary \(K\) by separability and translations of a transcendence basis.
Hence the basis entries belong to \(K\).
Right translations preserve its \(K\)-span because the pivot coordinates of translated vectors are in \(K\).
Every conjugate of a \(K\)-linear projection onto that span under the group action lands there and fixes it pointwise.
Their average has these same properties and is right \(KC\)-linear, so its values on the standard free generators give the required matrix over \(KC\).
Extending scalars recovers the original range.

On any left module the solutions of \(px=x\) are the image of \(p\) on the full domain.
C982 (2) therefore gives dimension \(\rho(p)\) and gives the rank of the same horizontal matrix for the sum of the incident images.
Thus C983 (3) admits a trial with the full canonical nullity.
Its supremum is at most that nullity because the greatest extending rank dominates the canonical rank.
Equality and the common pivot shift give greatestness on every matrix.

In (6) each edge rank is a vertex rank by either embedding, the leaf contributes \(n\), and all image ranks belong to the respective vertex groups.
Subtracting the nullity from the width and removing the pivot rank uses only integer linear combinations, with \(1\) available at any vertex.
Right cosets and coefficient inclusion give the other inclusions in (1).
Finite support words and their connecting tree paths suffice for any matrix on an infinite graph.
Reduced paths in this subgraph remain reduced, its vertex fields are still contained in the chosen \(K\), and every competitor restricts to it.
Thus only finite sums are required, even for unbounded edge orders.

### The coefficient change in a free product

I checked C1025 (3) first with ground field \(\mathbb Q\).
It gives \(F(G)\subseteq R_{\mathbb Q}(G)\) in the group itself, including \(C_2*C_2\), where both vertex fields are rational.
This is the actual regular closure, so each scalar uses finitely many operations.
The equations in C837 for \(y=X^\dagger v\) place \(y\) on the initial support by \(y=X^*w\) and prescribe \(Xy\) on the final support by \(X^*(Xy-v)=0\).
The resulting graph has all inputs and unique outputs on affiliated columns, allowing nonunique witnesses.
This construction uses only ring operations and adjoints in \(\mathbb QG\).

The field \(K\) is the fraction field of the subring generated by \(k\) and \(F(G)\).
A common nonzero denominator preserves rank and leaves a polynomial expression in finitely many of the indicated scalars over \(k\).
After their rational graphs are fixed, sums, products and multiplication by coefficients in \(kG\) use separate witnesses and identification of intermediate variables.
No adjoint of a new coefficient occurs.
The image of \(C\) on \(\ker S\) is exactly the image of the scaled matrix, and its kernel there is \(\ker\binom{S}{C}\).
Dimension subtraction gives \(r\binom{S}{C}-r(S)\), an element of the additive group over \(k\).
Together with (1) this proves (2) without requiring individual ranks to be realized by a single smaller-field matrix.

The trivial group has field \(\mathbb Q\) by ordinary minors and C1025 (1).
The trivial loop presentation gives the same field for \(\mathbb Z\).
Fourier transformation identifies its matrix rank with the almost everywhere constant rank given by the largest nonzero Laurent minors.
Hence \(\Lambda_K(\mathbb Z)=\mathbb Z\), already contained in \(\Lambda_K(J)\), giving (3) and handling trivial \(J\) directly.

### Logarithms and scope

Since \(F\) is real, conjugation preserves \(K\) and its algebraic closure \(L\) inside \(\mathbb C\) when it preserves \(k\).
For a free product C516's regular closure implication applies over \(k\), and C1025 (3) now gives \(KG\subseteq R_k(G)\).
This proves \(\mathrm{DC}_K(G)\) from \(\mathrm{DC}_k(G)\).
For a general graph the argument starts at \(\mathrm{DC}_K(G)\).

Restriction to vertices preserves the positive singular-value measures.
Each matrix over \(LJ_v\) uses only a finite extension of \(K\).
In C516's restriction of scalars the separable multiplication matrices split simultaneously by bounded invertible scalar changes on the input and output.
For an invertible left multiplier \(B\), the two Gram matrices are comparable with constants \(\|B^{-1}\|^{-2}\) and \(\|B\|^2\) and have equal kernel.
Adjoints handle right multiplication, and the negative logarithmic integral adds over the resulting direct sum.
Finiteness passes to the original summand without any equality of conjugate ranks.
Conversely \(L\) is algebraically closed, stable under conjugation and contains every \(F(J_v)\).
C1025 (1) supplies C515's automorphism hypothesis at every vertex, so the vertex tests at \(L\) imply \(\mathrm{DC}_L(G)\), which restricts to \(K\) and \(k\).
This gives (4) and the general graph equivalence.

Clearing rational denominators changes the omitted-zero logarithm by rank times the logarithm of the scaling factor.
For the cyclic vertex, powers of the variable are units and polynomial division reduces rows and columns to diagonal form by decreasing degrees of nonzero remainders.
The Laurent operations and their inverses are bounded on the circle.
At each zero of a nonzero diagonal entry the singularity is an integer multiple of \(\log|t-t_0|\) up to a bounded term in a local angular coordinate.
Zero entries contribute zero.
Thus the cyclic vertex imposes no extra test in (5), also when \(J\) is trivial.

### Source coverage and limits

I found no unresolved source use at these interfaces.
I used [R984](Yin_R_A0984_v1.md#finding) for C1025's field and exact scalar results, [R20 v10](Yin_R_A0020_v10.md#whole-finding) for the fixed-field argument and [R791](Yin_R_A0791_v1.md#finding) for finite regular expressions.
I compared [R793](Yin_R_A0793_v1.md#finding), [R939](Yin_R_A0939_v1.md#finding), [R940](Yin_R_A0940_v1.md#finding) and [R941](Yin_R_A0941_v1.md#finding) on the reduced trace, the greatest optimizer, projected images and graph linearization.
I used [R458](Yin_R_A0458_v1.md#finding) and [R459](Yin_R_A0459_v1.md#finding) for the graph logarithm and regular closure theorems at the indicated hypotheses.
The [Sylvester rank conventions](../literature/JZLA20/Yin_U001.md#rank-and-closures), [relative inverses and iteration in JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [omitted-zero convention in Lück, Definition 14.14](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) agree with these uses.
I accepted the recorded source checks without a fresh audit of the original external proofs.
This finding covers C1026 only and makes no Task completion assessment, universal integrality assertion or uniform logarithmic estimate.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1026_v1.md#statement) | All graph and free product hypotheses, greatestness, (1)–(5), the two field scopes and the logarithmic assertion for general graphs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1026_v1.md#argument) | Whole argument including (6), the extra leaf, descent, both rank comparisons, finite systems, coefficient changes and logarithmic transfers. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#statement) | Real rank fields, automorphism invariance, graph compositum and (3) for the actual regular closures over the rationals and conjugation-stable fields. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#the-two-extreme-optimizers) | Canonical incidence nullity and greatest maximizing family on the augmented graph. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension of images of full domains and transport of the idempotent tests. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#incidence-formula) | Greatest rank, independent incident images, linearization, full leaf and restriction to finite subgraphs. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Group trace and edge orientations in the reduced graph, including the identity leaf. |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Fixed fields of complex automorphisms over arbitrary subfields, independent of soficity. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Rational finite equations for relative inverses and the rank of a projected solution space. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#statement) | Determinant class over the common algebraically closed field with rank invariance and preservation by bounded invertible changes. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Logarithmic integrability on the actual regular closure and extension over algebraic coefficients. |
