---
author: Yin
---
# One unrestricted row and column around abelian blocks

## Finding

At 2026-12-23T14:17 UTC I independently checked the full statement and argument of [C1420 through its initial decision](../../claims/Yin_C_A1420_v1.md#decision-initial) for Yin.
I was an isolated reviewing agent with no role in developing the proof.
I inspected the proposal and its mathematical inputs without proposer discussion, defenses or prior findings on this submission.
The proof passes for the total **absolute** coefficient sum in (2), as required by the last paragraph of the argument.
Both occurrences of “total coefficient sum” should specify this convention explicitly.
For example \(N(1-g)\) with \(g\ne1\) and \(N>0\) integral has signed coefficient sum zero and two terms of magnitude \(N\).
The argument gives no bound in terms of a signed sum alone.

### Rank and logarithms

Eliminating the selected full-rank block minors leaves zero in the interior since each block has zero residual rank over its own field.
Every term involving an inverse in the border has just one such field between two group labels.
Conjugating the field by the left label gives exactly the right translate required in C1419, with no change of the ambient order.
The inverse of a nonzero residual entry lies in both rings by the scalar dichotomy and division closure.
The residual matrix factors through two coordinates by separating its last row and the rest of its last column.
If both arms survive, the chosen \(2\times2\) submatrix becomes triangular with invertible pivots after a column swap.
With at most one surviving arm, the asserted scalar or empty choice attains the upper bound from the support.
The same elimination restricts to the submatrix obtained by adjoining those indices to the original minors.
Affiliated rank invariance applies also to rectangular matrices by placing the matrix in a square corner and extending each multiplier by the identity.
This proves the rank and inverse claims, including empty blocks, zero rank and dummy borders.

The determinant computation uses shears and permutations of logarithm zero, keeping the scalar determinant identity inside each commutative block.
The summed matrix trace makes the contributions additive without factors of block size.
Deletion compares the two regularized logarithms of bounded matrices, and the common rank cancels the same multiple of \(\log t\) on both sides.
The limits are twice the omitted-zero logarithms, finite from below for the larger matrix since the selected square has its inverse in the logarithmic ring.
In the integral case the adjugates have integral coefficients, and conjugation preserves the required binomial denominators.
The finitely many labels of a stated factorization can all be taken in the original abelian subgroup together with the block labels.
Each denominator factor has logarithm zero by infinite order.
For a \(2\times2\) matrix a single entry on a translated abelian subgroup supplies the whole interior, of rank zero or one.
The sign conclusion retains integrality of the entire matrix.
The separate \(1+g\) calculation is valid since \(g^2\ne1\) and \((1-g)(1+g)=1-g^2\).

### Supports and inverse

The complementary Schur block after the selected square has rank zero, so the inserted inverse gives \(AYA=A\).
For \(B\ge I\) in the intersection ring the scalar pivot has bounded inverse, and \(L^*(B-I)L\) is a positive affiliated square by factoring \(B-I\) with its positive square root.
Thus each successive pivot again has bounded inverse and the induction only uses scalar division.
For an idempotent \(e\), the two summands of \(B_e\) annihilate one another and commute with its inverse.
In particular \(B_e e=ee^*e\) gives \(p_e e=e\), and \(e p_e=p_e\) follows by idempotence.
The self-adjoint idempotents are bounded projections by spectral calculus.
The stated factorizations give minimality for \(A\) and \(A^*\), hence the correct range closure and kernel.
For \(X=qYp\), the identities \(AX=p\), \(XA=q\), \(pA=A\) and \(qX=X\) imply all four Moore–Penrose equations in the affiliated algebra.

### Finite tests

Collecting parallel labels before testing the support handles zero coefficients and cancellations.
Tree normalization realizes the closed path group in each component and arbitrary translations only conjugate it at the root.
Thus commutation of the normalized labels tests the block condition even when some vertices are isolated.
The scalar identities of C1419 use only finitely many rational functions over the specialized coefficient field.
Each reassembly and each cancellation can be verified after checking subgroup inclusions, translating representatives and clearing nonzero denominators inside one commutative group algebra.
Equality with a smaller common subgroup suffices whenever the identities hold there.
For a nonzero certificate the largest-label comparisons on the finite numerators and denominators suffice for the ordered matrix estimate in C1419.
This verifies soundness without any test of an infinite expansion.
Existence follows from the two alternatives of C1419.

A complete assignment realizes the marked quotient group and a characteristic-zero fraction field generated by finitely many elements over \(\mathbb Q\).
Sequentially choosing algebraically independent complex values and extending across the remaining algebraic generators realizes exactly the indicated polynomial zeros.
The countably many finitary axioms and certificates therefore admit the stated finite truth-table stopping test by diagonal selection.
Keeping the cover fixed in the two-order test is essential.
A persistent conflict would give the same conflicting pair along a subsequence and hence two actual orders with different ranks for one matrix over one marked group, which is impossible.
The remaining tests give local constancy at fixed coefficients.

Writing \(a=A_0/D_0\) and \(p_j=P_j/D_j\) with scalar denominators gives the numerator term \(\log|A_0\prod_jD_j|\) after clearing denominators.
The subtracted terms are bounded above by degrees and absolute coefficient sums, using the triangle inequality even if some labels coincide.
Every extra factor from a possibly unrealizable finite ordering is nonzero by the retained coefficient tests and has the same effective upper bound by a power of \(2+\max |z_j|\).
One actual order supplies the lower estimate, so the product and increased constant work without order comparisons.
The empty product works for no terms.
For (2) the absolute sum bounds both the number and magnitudes of collected nonzero integral coefficients, and a nonzero integer polynomial value has modulus at least one.

### Source scope

I checked the cited interfaces below, including the [closed-product rank inequalities](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) underlying L6.
I used the recorded source inspections at their stated scopes without re-auditing the original operator-algebra papers.
For attribution I also checked [Rice COMP 409, Lecture 23, §1, p. 1](https://www.cs.rice.edu/~vardi/comp409/lec23.pdf#page=1) for compactness of propositional logic with countably many propositions.
The diagonal arguments prove the needed instances directly.
I found no unresolved external input at the scope used here.
This finding concerns the bordered class only and assesses no Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1420 statement](../../claims/Yin_C_A1420_v1.md#statement) | All three parts and two by two examples, with total absolute coefficient sum in (2). |
| [Finding](#finding) | [C1420 argument](../../claims/Yin_C_A1420_v1.md#argument) | Entire elimination, projections, finite tests, both compactness arguments, lower estimates and integral specialization. |
| [Finding](#finding) | [C1419](../../claims/Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Field embeddings, finite identities, scalar units, ordered bound, binomial denominators and circle integral. |
| [Finding](#finding) | [L6](../../ledger/Yin_L_A0006_v1.md#affiliated-rank-and-the-kernel-dimension-statement) | Closed affiliated products and rank invariance. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion criterion, involution and multiplicativity. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed matrix trace and shears. |
| [Finding](#finding) | [C1418](../../claims/Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Deletion, equal-rank limit, coset restriction and tree normalization. |
