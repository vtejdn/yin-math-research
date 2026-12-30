---
author: Yin
---

# Random finite index subgroups of a kernel and the Bernoulli determinant bound

I studied [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) for Yin on 30 December 2026 UTC along [S42](../strategies/Yin_S_A0042.md#route).
In a double the kernel of the fold is free, even for an arbitrary edge group.
One can label finite quotients of this kernel without finding a single finite quotient respected by the whole group.
The same argument permits an extension which does not split.

## Statement

Use countable discrete groups and standard probability spaces.
Use the conventions in [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) for the measure-theoretic determinant conjecture (MDC).
The sign in question is
\[
           \mathcal P(T)=\int_{(0,\infty)}\log t\,d\mu_{|T|}(t)\ge0,    \tag{1}
\]
with left convolution, the trace summed on matrix diagonals and zero omitted.
For a probability preserving action this means (1) on every finite rectangular matrix over the integral ring of its orbit relation.
For a group MDC requires this property of every essentially free probability preserving action.
Write \(\mathsf B(G)\) for the single case of the shift on \([0,1]^G\) with independent uniform coordinates, with \((g\omega)_h=\omega_{g^{-1}h}\).

Take an exact sequence
\[
                  1\longrightarrow N\longrightarrow G
                    \xrightarrow{p} J\longrightarrow 1 .
\]
For every finite \(F\subset N\setminus\{1\}\) and \(\epsilon>0\) suppose we can choose a random subgroup \(L\le N\) such that
\[
    [N:L]<\infty\ \text{almost surely},\qquad
    g L g^{-1}\ \text{has the law of } L\quad(g\in G),\qquad
    \Pr(L\cap F\ne\varnothing)<\epsilon.                               \tag{2}
\]
Use membership coordinates for the subgroup.
Neither normality of \(L\) nor a common bound on the indices in successive tests is required.

1. If \(J\) satisfies MDC, then \(\mathsf B(G)\) holds.
   In fact for **any** probability preserving \(G\)-action on \(W\) with finite \(N\)-orbits almost everywhere, the diagonal action on \(W\times[0,1]^G\) with product measure satisfies MDC.
   For finite \(N\) one has MDC of \(G\) itself.
2. Condition (2) holds if \(N\) is finitely generated residually finite, countable residually finite abelian, or free of any countable rank.
   The conjugation action on a free kernel need not preserve any chosen free basis.
3. For the same conclusion about \(W\times[0,1]^G\) one may instead take for \(J\) the fundamental group of a countable connected graph of countable groups over amenable edges, with the following test for each choice in (2).
   At each vertex group \(V\le J\) it suffices to have MDC of \(V\), or both of the following properties.
   * There is a homomorphic section \(s:V\to G\) of \(p\) on \(V\).
   * For \((L,w)\) with the product distribution from (2) and \(W\), the action of \(V\) by
     \[
                (L,w)\longmapsto
                    (s(v)Ls(v)^{-1},s(v)w)
     \]
     times the independent Bernoulli shift \([0,1]^V\) satisfies MDC.

In the last test \(J\) itself can be a single vertex.
In particular, for \(W\) a point, at a vertex with a section one may use just \(\mathsf B(V)\) if the subgroup is deterministic.
We need the vertex tests for a choice of laws satisfying (2) for arbitrarily accurate finite tests.

All Bernoulli conclusions give (1) on the integral group ring by constant coefficients.
Thus they give the common lower bound zero in A0006, in particular on all torsion-free extensions meeting the hypotheses.
No all-action conclusion for infinite kernels is asserted.

## Argument

### Finite orbits

Let \(G\) act by probability preserving transformations on \(Z\) with almost surely finite \(N\)-orbits and stabilizers contained in \(N\).
Write \(Y=N\backslash Z\) with the image probability measure.
We always discard invariant null sets, using standard Borel models for the countably many transformations involved.
Order the members of each finite orbit by a Borel injection of \(Z\) into the unit interval.
The order, cardinality and ordered sections are measurable by enumerating the translates by \(N\).
Taking the first section as a representative thus gives a standard model for \(Y\).
Normality gives an action of \(J\) preserving the measure.
If \(g z\in Nz\) then \(n^{-1}g\) fixes \(z\) for some \(n\in N\), so \(p(g)=1\).
Thus the action on \(Y\) is essentially free.

Suppose this \(J\)-action satisfies MDC.
The orbit size \(d\) is \(G\)-invariant.
On each stratum of positive measure, condition on that stratum both above and below.
MDC below passes to it by extending kernels by zero.
On that stratum the probability on \(Z\) under the ordered sections is the product of the probability below and the uniform measure on \(d\) points.
Indeed between any two sections above a given Borel subset the bijection is piecewise a translate by \(N\), by choosing the first translating element.
Every pair of fibers over points related below belongs to one orbit upstairs, with all pairs of their elements related.
Hence the integral relation ring above is exactly the \(d\)-square matrix ring over that below.
The row and column bounds pass in both directions since \(d\) is fixed on the stratum.
Multiplication and adjoint agree, and the trace above is \(1/d\) times the summed trace below.
This identifies singular measures with the same factor by the Gram moments and bounded support.
It carries (1) upstairs on every stratum.

For a fixed matrix upstairs, the entry and support bounds give a common norm bound on the strata.
The global Gram moments are the mixture of the conditional moments, hence so are the singular measures by compact support.
The positive part of the logarithm has a common integral bound, and the negative part on \(t>0\) integrates to at most this bound on each stratum by (1).
The mixture therefore satisfies (1).
This proves MDC on \(Z\).
In particular with \(N\) finite and \(J\) satisfying MDC this applies to any essentially free \(G\)-action.

### Labeling the cosets

Independently choose \(w\in W\) with its given law and \(L\) from (2).
Over each such pair put independent uniform labels on \(L\backslash G\).
Equivalently write
\[
             x_h=\eta_{Lh}\quad(h\in G),\qquad Z=\{(L,w,x)\}
\]
with this probability distribution.
One can use an enumeration of \(G\) and a fresh label at each first occurrence of a coset to obtain a measurable law.
The action
\[
           g(L,w,x)=(g L g^{-1},gw,gx),\qquad (gx)_h=x_{g^{-1}h}
\]
preserves the law since it permutes the coset coordinates between the appropriate fibers.
Almost surely all distinct cosets have distinct labels.
The stabilizer of \((L,x)\) equals \(L\), since fixing the identity coordinate forces \(Lg^{-1}=L\), and every member of \(L\) fixes both the subgroup and all labels.
The stabilizer after adding \(w\) is \(L\cap G_w\), still of finite index in \(N\).
We can apply the preceding argument whenever the action of \(J\) on its quotient space \(Y\) satisfies MDC.
Part 1 supplies this automatically.

For part 3 apply [C2536](Yin_C_A2536_v1.md#statement) to this free action on \(Y\).
At a vertex satisfying MDC the required restriction has MDC.
At any other vertex use its section.
Under \(s(V)\) the space \(Z\) is a factor of the tested product action.
To see this explicitly, partition \(J\) into right cosets \(Vj_i\).
Above \(j_i\) list the \(L\)-cosets of elements in \(p^{-1}(j_i)\) by their first representatives.
At \(v j_i\) use the list from \(s(v)^{-1}Ls(v)\) at \(j_i\), left translated by \(s(v)\).
This is a bijection of lists onto the desired cosets because \(s(v)\) covers \(v\).
Under translation by \(s(u)\) the indexing changes from \(v\) to \(uv\), keeping \(i\) and the position in the list, by the homomorphism property.
At every \(v\) use independent labels for all these pairs of indices from its Bernoulli coordinate, by the countable splitting in C2535.
The ordering choices are measurable, and for fixed \((L,w)\) these are exactly independent uniform labels on the cosets.
This proves the factor assertion.

The map to \(Y\) is also \(V\)-equivariant.
MDC descends here because both the tested action and the target \(V\)-action on \(Y\) are essentially free.
Pull back the coefficients of a finite translation matrix on \(Y\), keeping the translations.
All products and adjoints agree, and the traces agree by the identity coefficient formula.
Thus (1) passes by C2535's finite translation reduction.
This gives the vertex hypotheses and hence MDC on \(Y\) and \(Z\).

### Passing to the free action

On \(W\times[0,1]^G\) it suffices to use finite translation matrices with coefficients that read finite bit tables at finitely many sites, allowing the table to depend measurably on \(w\).
Indeed the algebra of finite unions of rectangles of measurable sets in \(W\) and bit cylinders approximates all measurable sets in measure by closure of the approximable sets under complements and countable unions.
Approximate the level sets of each bounded integer function, disjointify and retain the same bounded range.
Use the finite translation and bounded moment arguments of [C2535](Yin_C_A2535_v1.md#action-rings-and-moments).

Use the same finite matrix on \(Z\), reading the coefficients from \((w,x)\) and taking translations on its orbit relation.
The kernel of translation by \(g\) has entry one from a point to its \(g\)-translate.
Even though the action can have stabilizers, these kernels multiply as the group does.
The diagonal readout following any translation uses the translated pair \((gw,gx)\).
Each matrix so obtained belongs to the integral relation ring and has norm bounded in terms of just the initial finite list and the coefficient bounds.

Fix a Gram moment.
In its expansion starting at \((L,w,x)\), each term uses a fixed finite list of group elements \(a\) to reach points along a path and has a fixed final position \(b\in G\).
Its diagonal contribution requires \(b\in L\cap G_w\).
At a point reached by \(a\), a read at \(h\) uses \(aw\) and \(x_{a^{-1}h}\).
Take a finite set \(P\) of all these label addresses over the expansion.
Use (2) with the nonidentity final positions in \(N\) and all nonidentity \(r t^{-1}\in N\) for \(r,t\in P\).
Off the event of probability less than \(\epsilon\), precisely the terms with \(b=1\) close and distinct addresses are in distinct cosets.
Indeed \(Lr=Lt\) exactly when \(r t^{-1}\in L\).
Conditional on such an \(L\), the joint distribution of the reads and \(w\) is the desired product distribution.
Consequently the moment differs from that on the product probability space \(W\times[0,1]^G\) by at most a constant times \(\epsilon\).
The same reasoning covers any finite list of moments at once.
Applying the polynomial majorants in C2535 with a common bound proves (1), including for singular matrices.
Taking \(W\) a point gives \(\mathsf B(G)\).

### Checking the kernel hypothesis

For a finitely generated residually finite group use the intersection of all subgroups of index at most \(k\) for \(k\) large enough for \(F\).
There are only finitely many by the permutation actions with a specified initial point.
The intersection is characteristic and separates \(F\).

For an abelian residually finite group each specified nonidentity element is detected by some homomorphism to a finite abelian group \(A\).
On \(\operatorname{Hom}(N,A)\) take the uniform probability on every finite restriction, meaning uniform on the finite subgroup of restrictions of global homomorphisms.
These probabilities are consistent by equal fiber sizes of surjective homomorphisms of finite groups.
They give a probability on the full space by sampling successive restrictions with uniform conditional choices along an enumeration.
The resulting assignment is a homomorphism since every group equation uses finitely many entries.
Its law is invariant under every automorphism of \(N\), by the same restriction description.
Detection of the specified element has positive probability.

For a free kernel and a finite group \(A\), choose independent uniform values in \(A\) on a free basis.
The distribution on homomorphisms is basis independent, also in infinite rank.
In fact take finitely many letters of a second basis and a finite subset of the first basis whose generated subgroup \(H\) contains them.
Those second letters extend to a free basis of \(H\).
Here is a direct verification.
Use the graph on \(H\backslash N\) with one positive edge per second letter out of each coset by right multiplication, and a formal reverse for each such edge.
Reduced loops at \(H\) identify with \(H\) by their words since each letter has a unique continuation and its inverse traverses back.
Take a spanning tree, obtainable by choosing a parent one step closer to \(H\) for each other vertex.
The positive edges off the tree yield a free basis by going out in the tree to the edge, crossing it and returning in the tree.
Indeed any loop is the product of those loops and their inverses by inserting and canceling the tree paths, and deleting the tree edges from any such product recovers the word in the chosen edges up to free reduction.
The specified letters give loops of length one and hence belong to this basis.
The basis is finite since \(H\) is finitely generated.
The uniform law on \(\operatorname{Hom}(H,A)\) arising from the first basis is therefore uniform and independent on the specified second letters.
This proves invariance under all automorphisms.

For a given nonempty reduced word choose a finite permutation group \(A\) detecting it.
For example have the letters of the word in order of application send each point of a chain to the next, prescribing the reverse step for the associated positive generator at an inverse occurrence.
These partial permutations are consistent and injective since adjacent letters never cancel and the chain points are distinct.
Extend each to a permutation of this finite set.
This particular assignment on finitely many letters has positive probability.

In both random constructions take sufficiently many independent repetitions for each tested element and intersect the kernels.
The probability of missing any one detection tends to zero by the finite union bound.
Each resulting kernel intersection has finite index and its law is invariant under every automorphism, proving (2).
For the empty test one can take \(L=N\).

### Comparison

I used the local determinant and Bernoulli records C2535 and C2536, the tree question in [D115](../drafts/Yin_D_A0115.md#a-criterion-for-doubles-and-hnn-extensions), the [local source overview](../audits/literature/LSW10/readme.md#unaudited-discovery-overview) and the [public discovery check](Yin_C_A2516_v1.md#argument).
On 30 December 2026 UTC I checked the statements of [Lück, Sauer and Wegner, arXiv v2, Theorems 1.8 and 1.9](../literature/pdf/LSW10--arxiv-v2.pdf#page=3).
Theorem 1.8(4) passes MDC from the total group to its quotient by a finite kernel.
Here we start on the quotient and use finite orbits in the opposite direction.
Theorem 1.9 gives the group ring sign for a measure equivalent group under MDC.
The proofs above use neither theorem.
An external search on measured determinants, extensions and invariant random subgroups provided general comparisons at search-result level and no additional proof input.

For the two classical free group assertions compare Kapovich and Myasnikov, [arXiv v1, Lemma 6.1](../literature/pdf/KM02--arxiv-v1.pdf#page=12) on the spanning tree basis and [Remark 8.12](../literature/pdf/KM02--arxiv-v1.pdf#page=24) on subgroup separability applied to the trivial subgroup.
In the latter assertion taking the core gives a finite quotient separating any prescribed nonidentity.
Both comparisons are for a finite alphabet as specified on [p. 2](../literature/pdf/KM02--arxiv-v1.pdf#page=2).
The proofs above include the countable case directly.

## Current assessment

[Selected decision](#decision-reviewed-finite-orbits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:54 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bernoulli and auxiliary action bounds under (2), finite kernel MDC, three families of kernels and the vertex test. |
| argument | [Argument](#argument) | Finite orbit matrix rings, the lifted labels, the fixed path calculation and invariance for infinite rank. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions, finite translation and cylinder reductions, moment limits and the integral sign. |
| dependency | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Graph closure for the prescribed essentially free quotient action in part 3. |
| support | [LSW10](../literature/pdf/LSW10--arxiv-v2.pdf#page=3) | Comparison with Theorem 1.8(4) and Theorem 1.9 only. |

### Decision reviewed-finite-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:01 |
| status | proved |
| reason | R2563 verifies the moment argument on finite orbits, the vertex test and the kernel examples. The two requested classical attributions are recorded in the comparison with KM02, with the finite alphabet convention kept explicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bernoulli and auxiliary action bounds under (2), finite kernel MDC, three families of kernels and the vertex test. |
| argument | [Argument](#argument) | Finite orbit matrix rings, the lifted labels, the fixed path calculation and invariance for infinite rank. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions, finite translation and cylinder reductions, moment limits and the integral sign. |
| dependency | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Graph closure for the prescribed essentially free quotient action in part 3. |
| support | [LSW10](../literature/pdf/LSW10--arxiv-v2.pdf#page=3) | Comparison with Theorem 1.8(4) and Theorem 1.9 only. |
| support | [KM02](../audits/literature/KM02/readme.md#yin) | Attribution of the finite alphabet cases of the spanning tree basis and residual finiteness. |
| review | [R2563](../audits/reviews/Yin_R_A2563_v1.md#finding) | Independent review of all statements and proofs and their direct inputs, prior to the two attribution additions. |
