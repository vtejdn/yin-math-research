---
author: Yin
---

# The determinant sign for graph wreath products with nonsofic lamps

For A0006 v2 on S42, the measured tests of [C2585](Yin_C_A2585_v1.md#statement) use a finite graph of colors and finite permutation approximations for its vertex groups.
One can keep the actual vertex groups instead, under the product hypothesis of [C2586](Yin_C_A2586_v1.md#statement).
This gives a common lower bound zero through iterated restricted wreath products, including examples in which **neither** the lamp group nor the position group admits any nontrivial homomorphism to a sofic group.

## Statement

### A test on probability spaces

Use countable groups and standard probability spaces.
For an orbit equivalence relation of a countable probability preserving action, use MDC in the sense of [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition).
Thus for every rectangular matrix \(T\) over its integral ring,
\[
                 \mathcal P(T)=\int_{(0,\infty)}\log t\,d\mu_{|T|}(t)
                                      \ \ge\ 0 .                     \tag{1}
\]
The kernels have bounded integer entries and uniformly bounded numbers of entries per row and column on almost every class.
They act by left multiplication on columns.
The trace is the integral of the diagonal, summed on matrix diagonals.
Use the probability preserving full group of a relation, namely invertible probability preserving transformations with graph in that relation, modulo null sets.

Write \(B_H=[0,1]^H\) with independent uniform labels and the Bernoulli shift \((g x)_h=x_{g^{-1}h}\).
For a finite nonempty list \(G_i\), the hypothesis of C2586 (1) is MDC of the **product** of the separate orbit relations on the \(B_{G_i}\) with product probability.
This hypothesis is equivalent to the following finite tests.

* Use a countable generating list in each \(G_i\), allowing all elements as the list.
  For any finite list of words in each such alphabet with inverses and any \(\epsilon>0\), take probability preserving orbit relations \(\mathcal R_i\) on \(X_i\).
  Require MDC of their product.
* Represent each used generator by an element of the full group of \(\mathcal R_i\), using its actual inverse for the inverse letter.
  For each test word \(w\) require
  \[
               \left|\Pr\{w x=x\}
                      -\mathbf1_{\{w=1\ {\rm in}\ G_i\}}\right|
                                      <\epsilon .                     \tag{2}
  \]
  The spaces, relations and transformations may depend on the whole finite test.
  No exact action of \(G_i\) in the model is required.

The assertion is existence of such models at every finite test, for any choice of generating lists.
Sufficiency already holds for one choice.

### Closure under graph actions

Let \(\mathcal C\) be a class of countable groups satisfying the product hypothesis for every finite nonempty list from the class, with repetitions.
Take \(P\in\mathcal C\) acting on a countable simple graph on \(E\) by graph automorphisms.
Use vertex groups from \(\mathcal C\), identical along each orbit with the action transporting their elements unchanged.
Write \(K\) for the graph product and \(G=K\rtimes P\).
Suppose the following property holds.

For every finite \(F\subset E,\ D\subset P\) and \(\epsilon>0\) there is a finite simple graph on \(A\) and a measurable assignment \(x\mapsto c_x:E\to A\) on \(B_P\) such that, with probability greater than \(1-\epsilon\),
\[
 \begin{split}
   &c_x\text{ is injective on }F\text{ and preserves the induced graph there in both directions},\\
   &c_{p x}(p v)=c_x(v)\qquad (p\in D,\ v\in F).                       \tag{3}
 \end{split}
\]
Then \(\mathcal C\) can be enlarged by **all** such \(G\) while retaining the same product hypothesis.
Condition (3) holds whenever all vertex stabilizers are amenable, by the construction of C2585.
In particular arbitrary regular restricted wreath products \(A_0\wr P=A_0^{(P)}\rtimes P\) of members are allowed.
An unchanged group can always be used in a list without a graph operation.

The enlarged class can also be closed under subgroups, countable directed unions, countable graph products, countable groups embedded in arbitrary direct products of members, and marked limits with a fixed finite number of marks.
One may add all countable sofic groups.
These operations and the graph actions can be iterated, requiring (3) at each such action.
In particular the resulting countable groups satisfy the Bernoulli condition \(\mathsf B\), and every matrix over their integral group rings has (1) with the regular trace summed on matrix diagonals.
This gives both lower bounds of A0006 on this class, including the torsion-free members.

One can start with the whole family in [C2588](Yin_C_A2588_v1.md#statement).
At any nonhalting index take the resulting group \(H\).
In particular \(H\wr H\) and all nonempty finite iterated wreath products with this sole leaf group, in any bracketing, are finitely generated torsion-free groups having no nontrivial homomorphism to a sofic group and satisfying (1) and \(\mathsf B\).
There is no assertion here about arbitrary extensions or about deriving the product hypothesis just from the individual group-ring signs.

## Argument

### Testing the product of actions

Necessity uses the product of the given Bernoulli actions themselves, since the individual actions are essentially free.
For sufficiency we give all the label details since the model probability spaces have no prescribed independent coordinates.

On the target use the reductions of C2535 and C2586 to finite sums of group translations with bounded integer coefficients given by finite tables of bits at finitely many addresses in each block.
Indeed, one may truncate the translations in each kernel since the product action is essentially free.
This preserves row and column size bounds and converges in trace square norm by integration of the squared entries.
Approximate the coefficient level sets by disjointified cylinder sets, preserving uniform bounds.
The two approximations each preserve a common operator norm bound and give convergence of fixed Gram moments by telescoping.
For passage to (1), the logarithm with value zero at zero is upper semicontinuous and bounded above on the common bounded interval.
Thus a weak limit of squared singular measures with nonnegative logarithmic integrals again has a nonnegative logarithmic integral, and passing to singular values halves the integral.
The same reasoning applies to averages of measures.
Equivalently one can use the polynomial majorants in C2535.

Fix one finite table matrix, representing each translation by a fixed word in each block.
On the models use the corresponding transformations, which give permutation kernels of the relations.
For an address \(q\) in block \(i\) at the current model point \(x_i'\), use the point reached by applying the model inverse of a fixed word for \(q\) to \(x_i'\).
This corresponds to \(q^{-1}g\) at a target point \(g x_i\) if labels are indexed by \(b\mapsto (x_i)_{b^{-1}}\) as in C2585.

Test finitely many Gram moments.
Include the paths of all terms in their expansion, all intermediate positions, address paths and the initial positions in each block.
An adjoint reverses the transformations and reads a coefficient at the corresponding endpoint of the reversed step.
Include in (2) all inverse products comparing any two of these finitely many paths in the same block.
By a union bound the endpoint equalities in every block are the exact group equalities outside a set of arbitrarily small measure.
The return of a path for the full trace is the simultaneous return in all blocks.

Choose a finite measurable name on each \(X_i\) that distinguishes all the distinct tested endpoints in its block except on a set of arbitrarily small measure.
Indeed use longer and longer initial membership codes of a countable separating family on a standard Borel model.
For every fixed pair of random endpoints the indicator of distinct points with still equal codes tends to zero almost surely.
Bounded convergence and the finite union bound give the assertion, including for atomic spaces.

Take independent external tables of fair bits indexed by these names and the required bit indices, separately for each block.
Use the name at the indicated address endpoint to read a label.
For **each fixed choice** of the tables this gives bounded measurable integer coefficients, hence a matrix over the given product relation with (1).
The norm bound depends only on the target word matrix and sup norms of its coefficients.
The good event for endpoints and names is independent of the tables.
Conditionally on a good starting point, averaging over tables supplies exactly the required joint law of all the reads, including repeated addresses and agreements in just one block.
The model trace of each tested term is the integral over the starting point of the product of the coefficients along the path times the return indicator.
On the good event, after the table average this gives exactly its target value by the Bernoulli formula and essential freeness.
The bounded errors on the complement tend to zero.
Taking successively larger finite lists and vanishing errors gives the target Gram law by bounded moments, with the original summed trace and no division by the number of blocks.
The upper semicontinuity argument proves (1).

### Keeping the actual groups on the finite colors

Work with one proposed graph action group at a time in the list.
The test moves may first be taken from \(P\) and from individual vertex groups, since these generate.
For each tested word move the shifts to the right, retaining the original order of the lamp syllables.
A syllable from \(v\) with product \(a\) of shift letters strictly to its left becomes a syllable from \(a v\).
Write the total as \((k,p)\).
Include the needed sites and shifts in the tests (3) as below.

Use just the finitely many orbits of vertices occurring in the test.
Refine the color at a site by its orbit index, using the old adjacency between different refined colors whenever their old colors are adjacent.
This preserves (3) since the old colors on the finite test set are distinct on success.
Place the corresponding actual vertex groups at the refined colors and form their finite graph product \(K'\).
With no tested vertex one may omit \(K'\).

Take the model space \(B_{K'}\times B_P\) with the product of the two Bernoulli orbit relations.
Use an ordinary shift on \(B_P\) for each position letter.
For a vertex letter at \(v\), act only on \(B_{K'}\) by that group element at the refined color of \(v\) read from the **current** point of \(B_P\).
The resulting map belongs to the full group.
It acts by a specified translation on each piece of a finite measurable partition of the other factor, leaves that factor fixed and has the indicated inverse.

In order of application, at the syllable with left product \(a\) the current position in \(P\) is \(a^{-1}p\).
Thus the color chosen there from the initial point \(x\in B_P\) satisfies
\[
                        c_{a^{-1}px}(v)=c_{px}(a v)
\]
except on an arbitrarily small event.
Indeed include \(a\) and \(v\) in (3) and apply it at \(a^{-1}px\), which has the same distribution.
Include also all moved sites \(a v\) in the induced graph test at \(p x\).
The joint exceptional probability tends to zero because the lists of words and syllables are fixed before the choice of the coloring.
On success the model lamp word is the image of the word for \(k\) by an isomorphism of the two finite induced graph products.
Both embed by retraction deleting the other vertices.
The identity test for \(k\) is therefore exact there.

If \(p\ne1\) the shift already moves almost every \(x\).
If \(p=1\), condition on \(x\) on the good event.
The true regular Bernoulli action of \(K'\) gives the correct fixed-point probability on the first factor, since the chosen element is the identity exactly for \(k=1\).
This gives (2) without any finite permutation approximation of \(K'\).

For the entire finite list take all these pairs \(K',P\), along with any unchanged entries.
The product of all their Bernoulli actions has MDC by C2586, part 1, applied to the list of the individual color groups with singleton blocks for the positions and unchanged groups.
Repetitions in the original hypothesis are needed here.
Thus the product of the model relations has exactly the property used in the test proved above.
It follows that the asserted product hypothesis holds for the new list.

### Iterating the result

For amenable stabilizers use just the coloring construction in C2585 from the section on amenable vertex stabilizers.
For each of the finitely many tested orbits choose a representative and lift its vertices to the position group by minimizing independent labels over translates of a finite Følner set of the stabilizer.
The lifts of finitely many paired vertices agree under the tested moves with arbitrarily high probability by the intersection over union computation there.
On the disjoint copies of \(P\) the stabilizers are trivial.
Recording independent finite names and the names of the outgoing neighbors for the finitely many edge orbits needed among the possible lifts gives the equivariant induced graph test with arbitrarily high probability, as in that proof.
Indeed each oriented pair orbit there gives at most one outgoing neighbor per site, and the names can be made distinct on all tested sites and their finite lists.
The labels on the finitely many copies and for the separate choices are available by splitting the independent uniform coordinates on \(B_P\).
The construction uses no property of the vertex groups.
For a regular wreath product use the complete graph on \(P\) with the regular left action.
Its graph product is the restricted direct sum.

For the other operations, C2586, parts 1 and 2, give ordinary finite graph products, adding sofic groups, subgroups and directed unions simultaneously in any finite list.
A countable graph product also follows by the directed union of its finite induced parts.
For marked limits, any finite list of tests (2) uses only finitely many identity decisions in each changing entry.
Choose approximating markings matching all of these, then use their actual Bernoulli actions with the original product hypothesis.
For a countable group embedded in an arbitrary product, first take a finitely generated subgroup.
For each finite identity test in its generators retain a coordinate detecting each nonidentity word.
Its image in that finite subproduct, with the projected generators, gives exactly the desired decisions.
The trivial image is allowed when all tests are identities.
Finite products and subgroups are available by the earlier operations, so passage through (2) and then directed unions proves the assertion.
These arguments allow unchanged entries throughout.
Apply them successively, taking unions of the increasing classes at limit stages since each finite list already belongs to one earlier stage.

For the individual sign use constant coefficients in the Bernoulli action as in C2535.
The choice of starting family follows from C2588, including the torsion-free nonhalting instance.
For two finitely generated groups a restricted wreath product is generated by the finite lists in the base lamp and the positions.
Torsion-freeness passes by projection to the position group.
If both groups have only trivial maps into sofic groups, any such map on the wreath product is trivial on the positions and the base lamp and hence everywhere.
This proves the final example and both determinant bounds claimed for it.

## Current assessment

[Selected decision](#decision-reviewed-graph-wreath)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Measured approximation criterion for finite products, graph wreath closure, other operations and the torsion-free family. |
| argument | [Argument](#argument) | Finite names for orbit endpoints, independent table averages, actual color groups, permutations and simultaneous closure. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions, finite translation and cylinder reductions, integral sign on constant coefficients. |
| dependency | [C2585](Yin_C_A2585_v1.md#decision-reviewed-graph-colors) | Condition on finite graph colors, address and moved-site calculation and construction for amenable stabilizers. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Separate Bernoulli shifts, finite graph products in blocks, external tables and the simultaneous closure operations. |
| dependency | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Product hypothesis for the initial family and torsion-free examples without nontrivial homomorphisms to sofic groups. |

### Decision reviewed-graph-wreath

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:18 |
| status | proved |
| reason | The probability-space test keeps each block of addresses separate. True Bernoulli translations on the finite graph of colors therefore replace the sofic lamp models and give the simultaneous sign, including both nonsofic factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Measured approximation criterion for finite products, graph wreath closure, other operations and the torsion-free family. |
| argument | [Argument](#argument) | Finite names for orbit endpoints, independent table averages, actual color groups, permutations and simultaneous closure. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions, finite translation and cylinder reductions, integral sign on constant coefficients. |
| dependency | [C2585](Yin_C_A2585_v1.md#decision-reviewed-graph-colors) | Condition on finite graph colors, address and moved-site calculation and construction for amenable stabilizers. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Separate Bernoulli shifts, finite graph products in blocks, external tables and the simultaneous closure operations. |
| dependency | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Product hypothesis for the initial family and torsion-free examples without nontrivial homomorphisms to sofic groups. |
| review | [R2678](../audits/reviews/Yin_R_A2678_v1.md#finding) | Independent check of the criterion, measured moment limit, graph operation, all iterations and the stated example. |
