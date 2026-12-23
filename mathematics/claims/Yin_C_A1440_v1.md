---
author: Yin
---
# A computable loss bound on locally indicable extensions from finitely many kernel matrices

For groups with locally indicable quotient and a common rank denominator on the kernel, a uniform logarithmic bound on the kernel gives one on the whole group.
The quotient needs no size or complexity bound.
For each fixed word matrix we give a computable finite list of tests using kernel words and estimate the negative logarithmic integral by the corresponding integrals on this list.
No rank integrality or sign of the logarithmic determinant is assumed.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1439](Yin_C_A1439_v1.md#statement) for the finite algebraic data and [C1437](Yin_C_A1437_v1.md#a-test-on-a-formal-series) for the logarithmic estimates.
Compare the [bounded support conditions over a right-orderable quotient in C1428](Yin_C_A1428_v1.md#integral-version).

## Statement

Use left convolution and group traces summed on matrix diagonals.
For an affiliated matrix \(X\) let \(L_\pm(X)\) be the trace integrals of \(\max(0,\pm\log t)\) on the positive singular values omitting the kernel.
For bounded \(X\) let \(\mathcal P(X)=L_+(X)-L_-(X)\).

### Word matrices

Fix a positive integer \(d\), finitely many group letters, a finite tuple of parameters \(z\), and a finite rectangular matrix \(X\) of sums of group words with coefficients in \(\mathbb Z[z,\bar z]\).
There is an algorithm returning a positive integer \(C\) and a finite list \(\mathcal T\) of rectangular matrices of the same kind, possibly of other sizes.
Use a normal subgroup \(N\lhd G\) with locally indicable quotient.
Take any marking \(s\) in \(G\) and any \(z\) in a conjugation-stable subfield \(k\subseteq\mathbb C\).
Assume
\[
                             d_k(N)\mid d
\]
for the [rank denominator of C1436](Yin_C_A1436_v1.md#statement).
On the list use a test \(T\) if every group word in its specified presentation evaluates in \(N\).
Then
\[
   \boxed{\quad L_-\big(X(s,z)\big)
      \ \le\ C\left(1+\sum_{T\in\mathcal T\ {\rm used}}
                                     L_-\big(T(s,z)\big)\right).\quad} \tag{1}
\]
The right hand side uses only the regular trace of \(N\).
The list includes possible constant words.
The assumption on ranks concerns the kernel as a whole, independently of this list.

### Integral consequence

There is a computable positive integer \(F=F(n,m,d)\) for positive integers \(n,m,d\) with the following property.
Use all the above extensions with \(d_{\mathbb Q}(N)\mid d\).
Take any integral matrix over \(G\) of dimensions at most \(n\) and total absolute coefficient sum at most \(m\).
If all integral matrices over \(N\) with both dimensions and total absolute coefficient sum at most \(F\) have \(\mathcal P\ge-D\) for \(D\ge0\), the given matrix satisfies
\[
                      \mathcal P\ \ge\ -F(1+D+F\log F).                 \tag{2}
\]
The kernel tests can be restricted to words of length at most \(F\) in the original labels and their inverses.
Consequently in any such family of extensions, the fixed-template uniform lower bounds in A0006 hold on the groups **if and only if** they hold on the family of kernels.
This applies in particular within the torsion-free question.
The algorithm does not use or decide the word problem of an input group.

## Argument

### Operations with bounded logarithmic cost

For a fixed list of tests that are known to be used, a bound by a computable positive integer times one plus the sum of their \(L_-\)'s will be called a bound from that list.
All estimates with this list may assume the sum finite.
Larger lists preserving the tests used can only improve the right hand side available.

By [C516, (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), each expression in the parameters and kernel words by arithmetic, adjoints and matrix relative inverses has bounds for both \(L_+\) and \(L_-\) from two kernel matrices.
Indeed the [graph equations there](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) use sums, products and adjoints of the original entries and integer coordinate matrices.
After expanding the group words and coefficients the two matrices have the required syntax, effectively and with no denominators in the scalar parameters.
This includes the parameters themselves and words with no letters.

Bounds for \(L_+\) pass through any fixed further sums, products and adjoints with computable constants as in [C1311, (4)](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
In detail the upper tails at thresholds \(u+v\) for the sum and \(uv\) for the product are at most the sum of the upper tails at \(u,v\) of the factors.
Use \(u=v=e^s/2\) in the first estimate and \(u=v=e^{s/2}\) in the second, integrating for \(s>0\).
The translation costs at most the sum of the input dimensions, and the change of scale costs a factor two.
Polar decomposition handles adjoints.
This includes assembly of a fixed matrix by coordinate embeddings.
Thus any element of the form of a finite sum of kernel coefficients times words has such a bound, with each coefficient tested as in the preceding paragraph.
In particular we may bound both this cost and that of a specified inverse of the same form.
All actual corner costs below use the ambient trace restricted to that corner, without division by the trace of the corner.

### A finite calculation for a corner unit

Fix the tables of [C1439](Yin_C_A1439_v1.md#statement).
Every test below means a finite condition on table coordinates.
We describe finite calculations that prove bounds for \(L_+(y)\) and \(L_+(y^{-1})\) when the expression \(y\) represents a unit in the corner of a nonzero kernel projection \(p\).
An inverse in this corner is taken to be zero on the complement, so equals the relative inverse in the whole algebra.
Always test the projection, corner support and two inverse identities.

One possible calculation presents \(y\) and its inverse as finite sums of kernel coefficients times words.
Use the bounds just proved and test the asserted equalities.
Another calculation writes \(y=\beta u\), with \(u\) and its inverse given and tested in the same elementary form, and \(\beta\) an expression by sums, products and inverses on homogeneous units in the corner.
Use the [finite tests in C1439](Yin_C_A1439_v1.md#finite-tests-for-leading-terms) for a nontrivial tuple, including all the word, coefficient and order conditions there.
Use relative inverses in table expressions and test both corner inverse equations at every prescribed inversion and at the output.
For each occurrence of an inverse input and for the output provide a further finite calculation of the same kind for its whole leading term \(z_a\) as specified by those tests.
Only finite trees of calculations are accepted.
Take all kernel tests for the leaves and tuple lifts of C1439, their indicated homogeneous inverses, and the elementary data for \(u,u^{-1}\).
Also take every test from the child calculations.

We verify the second calculation at an actual instance passing the conditions.
On the preimage group for the tuple use the chosen direction and the fixed projection \(p\).
There is a homogeneous unit \(t\) of degree one in the corner, obtained by multiplying the specified tuple lifts and their inverses.
It and its inverse belong to the logarithmic ring by the collected tests.
The exponents in this choice need no uniform bound.
By C1439 the formal test for each inverse input and the output has whole leading term \(z_a\).
By the child calculations each such operator and its inverse belong to the logarithmic ring and have the asserted bounds.
Thus each formal leading coefficient \(z_a t^{-v_a}\) and its inverse belong to the logarithmic ring, as required by C1437.
All inputs are in the indicated subgroup corner with their spectral laws unchanged by inclusion.

Apply [C1437, (1)](Yin_C_A1437_v1.md#a-test-on-a-formal-series) to each subexpression \(a\) which is an inverse input, and finally to the output, in that order from inside to outside.
For its original Schur pivot \(B_a\) and its own list \(\mathcal I_a\) of occurrences, this gives
\[
           L_+(a^{-1})
              \ \le\ L_+(a)+L_+(B_a)
                          +\sum_{b\in\mathcal I_a} L_+(z_b^{-1}).     \tag{3}
\]
Indeed \(L_+(a^{-1})=L_+(a)-\ell(a)\) and \(-\ell(z_b)\le L_+(z_b^{-1})\).
The pivot uses only sums and products of the original homogeneous leaves, with identity, signs and coordinate matrices, by the recursion of C1437.
It therefore has a computable bound.
The first term on the right has such a bound from the previously treated inverses and the leaves by sums and products.
This proves the assertion at the output and hence for \(y\) by using \(u,u^{-1}\).
In (3) there is no individual cost for \(t\) or any power of it.

### Why there are enough calculations

We prove existence at each allowed table, where we use the letters \(A,B,W,F,L,D\) of C1439.
Fix an orbit and its chosen \(p\).
Every nonzero \(y\in D\) has such a finite calculation, by induction on the least [tree of C1431](Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) over the homogeneous units of \(F*L\).

Multiply a minimizing expression on the right by a homogeneous unit so that its formal set of labels contains the identity.
Use the removed unit for \(u\) above, so that the value of the new expression \(\beta\) is \(y u^{-1}\).
Both \(u,u^{-1}\) are homogeneous and can be written as kernel coefficients times words.
Restrict the expression to the subgroup \(H\) generated by the new label set, preserving its tree and formal label set by C1431.
If \(H=1\) then \(y\) is homogeneous and the elementary calculation applies.
Otherwise choose a finite generating tuple of \(H\) and use C1439 for this tuple.
Every homogeneous leaf over \(H\) is a kernel coefficient times a tuple word by changing representatives.
All necessary representatives of elements of \(A\) have kernel expressions by definition.

The finite tests of C1439 give whole leading terms for a single cyclic step \(\eta\pi\) on this \(H\) in the table division ring.
By [C1431, (3)](Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term) the leading term of the output has an expression of strictly smaller tree since the label set contains the identity and generates \(H\).
For each inverse input its own tree is already strictly smaller, so the weak estimate at that input suffices.
All the resulting terms are units in \(D\).
Their least trees over \(L\) can be no larger than these smaller trees over \(H\).
Apply induction to obtain every child calculation.
This proves existence.
The comparisons of trees are used for termination only and are not tests on the actual inputs.

For each entry of \(X^\dagger\) in \(W\) use the matrix descriptions in C1439 over the finitely many orbits.
This gives an expression as a sum of products of elements of \(B\) and nonzero elements of the indicated \(D\)'s, omitting zero terms.
Use an empty sum for zero.
Equality with this entry of \(X^\dagger\) is a table test.
Record the forms over kernel coefficients for the elements of \(B\) and the finite calculations for the corner entries.
This gives an \(L_+\) bound on the actual \(X^\dagger\) at any matching actual instance.
The argument on actual instances only uses the tested equalities and the corner calculations.
It does not assume that the given decomposition is a decomposition into minimal projections there.
Now \(L_+(X^\dagger)=L_-(X)\) by polar decomposition.

### Extracting the list

Enumerate the forbidden finite patterns of C1439 together with all finite calculations for the entries of \(X^\dagger\).
Each calculation consists of the finite syntax above and its conditions on coordinates, including all conditions certifying the use of kernel words.
A decomposition at the last step can use any finite list of corner projections given by kernel expressions and any such sums of products, with the equality tests just described.
We need no test that a given table comes from an actual instance.
The prescribed calculations are enumerable since the polynomial fraction identities and whole leading terms are finite data as in [C1439](Yin_C_A1439_v1.md#fractions-and-formal-identities-on-a-finite-list).

Stop when the patterns and calculations seen so far cover all assignments, tested by a truth table on the finite coordinates mentioned.
This terminates by the [compactness argument of C1428](Yin_C_A1428_v1.md#finite-search).
Indeed an assignment avoiding each initial segment would, by a diagonal subsequence eventually constant at each coordinate, give an allowed table with no finite calculation, contrary to existence above.
Every actual instance, with any choices of directions, therefore satisfies the finite conditions of one of the recorded calculations.
Use the union of their kernel tests and the largest bound constant, increasing it to absorb repetitions if needed.
All tests for the successful calculation are used in (1), and adding other used tests cannot decrease its right hand side.
This proves (1).

For the integral assertion enumerate signed placements of at most \(m\) terms in matrices of the specified dimensions, using a distinct group letter per term and allowing coincident values.
There are finitely many such forms and no parameters are needed.
Use (1) on each, taking \(k=\mathbb Q\).
Choose \(F\ge1\) at least all resulting test dimensions, absolute coefficient sums, word lengths and products \(C\max(1,|\mathcal T|)\).
An integral test with these bounds has norm at most \(F\) and thus \(L_+\le F\log F\).
The assumed lower bound on \(\mathcal P\) gives \(L_-\le D+F\log F\) for each used test.
Now (1) gives (2).
Restriction to \(N\) preserves the spectral laws, giving the reverse assertion for uniform bounds.

## Current assessment

[Selected decision](#decision-reviewed-uniform-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:15 |
| status | open |
| reason | The effective estimates, finite certificates and all quantifiers on uniformity await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable comparison of negative logarithmic integrals to a finite list on the kernel of a locally indicable quotient with a common rank denominator, including the uniform integral equivalence. |
| argument | [Argument](#argument) | Finite tests for whole leading terms, logarithmic accounting without costs for the cyclic lifts, tree induction in the table division rings and extraction by finite covers. |
| dependency | [C1439](Yin_C_A1439_v1.md#statement) | Allowed tables, formal division rings in each orbit and finite descriptions of whole leading terms at actual instances. |
| dependency | [C1437](Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Inequality in the affiliated corner with only the whole leading operators and the original pivot in the cost. |
| dependency | [C1431](Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Formal restriction, homogeneous normalization and smaller trees for the leading terms. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Effective graph systems controlling both logarithmic integrals on each kernel expression. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Bounds for the positive logarithm under sums, products and adjoints. |
| dependency | [C1428](Yin_C_A1428_v1.md#decision-reviewed-finite-kernel-tests) | Finite cover extraction by enumeration and diagonal subsequence. |
| support | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Rank denominator convention. |

### Decision reviewed-uniform-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:18 |
| status | proved |
| reason | I accept the proof after R1396. The premise on the formal tables is established by the separately reviewed C1439. All leading terms are charged before removing powers of the chosen unit, so that its length has no effect on the bound. The common rank denominator on the whole kernel remains a hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable comparison of negative logarithmic integrals to a finite list on the kernel of a locally indicable quotient with a common rank denominator, including the uniform integral equivalence. |
| argument | [Argument](#argument) | Finite tests for whole leading terms, logarithmic accounting without costs for the cyclic lifts, tree induction in the table division rings and extraction by finite covers. |
| dependency | [C1439](Yin_C_A1439_v1.md#decision-reviewed-corner-tables) | Allowed tables, formal division rings in each orbit and finite descriptions of whole leading terms at actual instances. |
| dependency | [C1437](Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Inequality in the affiliated corner with only the whole leading operators and the original pivot in the cost. |
| dependency | [C1431](Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Formal restriction, homogeneous normalization and smaller trees for the leading terms. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Effective graph systems controlling both logarithmic integrals on each kernel expression. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Bounds for the positive logarithm under sums, products and adjoints. |
| dependency | [C1428](Yin_C_A1428_v1.md#decision-reviewed-finite-kernel-tests) | Finite cover extraction by enumeration and diagonal subsequence. |
| support | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Rank denominator convention. |
| review | [R1396](../audits/reviews/Yin_R_A1396_v1.md#finding) | Independent inspection of both estimates, effectiveness of the finite cover and the uniform equivalence, taking C1439 at its stated scope. |
