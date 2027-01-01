---
author: Yin
---

# Submodularity and the height of translated exterior coordinates

## Finding

At 2027-01-01T05:13 UTC an isolated agent for Yin independently checked the full statement and argument of C2876 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, specified background and source passages without prior findings or proposer discussion.
The argument establishes both assertions, taking the indicated rotation and tree facts as given.
The examples rule out two proposed estimates and leave the lower bounds in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) undecided.

### The two strict inequalities

I recomputed the minors by wedging one column at a time, inserting each new row index with the sign of the permutation into increasing order and discarding repeated indices.
For \(12,123,124,1234\) this gives absolute sums \(17,50,36,110\) for \(A\) and \(28,132,92,436\) for the corresponding columns of \(B\) at \(u=1\).
The Gram matrices on the first four columns are diagonal with entries \((5,5,10,4)\) and \((6,6,11,5)\), respectively.
The Euclidean factors therefore cancel, leaving strict product excesses \(70\) and \(64\).
Column normalization preserves the ratios, and the spare coordinates allow an oriented completion in dimension six.
The rotation approximation applies there since plane rotations generate \(\mathrm{SO}(6)\), and strict failure persists by continuity at full rank.

For \(u=1\) the upper blocks of \(B^{-1}\) are \(I+A^*A,-A^*\) and the lower blocks are \(-A,I\).
The largest absolute row sum is \(17\), so \(r=20\) suffices.
Both \(B\) and \(L^*L+I\) are bounded below by positive constants.
The tree equations solve \((L^*L+I)f=B^{-1}y\) with the two factors acting on separate coordinates.
Each column has at least \(19\) child rows per coordinate to accommodate the expanded output and at most two inherited terms, while a row needs only two child columns.
All placements can be fixed before \(y\) is given.
Restricting to the inputs touched by finitely many output rows and setting the other outputs to zero gives a finite right inverse.
Transposition gives exactly the claimed column sparsity because \(T=T^*\).

For \(x\otimes C\), repeating a row of \(C\) gives a zero minor even with distinct indices of \(x\).
Otherwise the indices of \(x\) are independent choices, giving the factor \(\|x\|_p^m\) in the exterior norm for \(p=1,2\).
The contribution to \(\Phi\) is additive in the number of columns.
The identity word contributes zero on the input side.
Each extra site can avoid the previous finite supports by right translation in the infinite free group.
Disjoint blocks multiply the exterior norms, so the common completion and the two separate increments cancel in the defect.
The four sets have multiplicities \(1,2,2,3\) per type.
Each disjoint repetition thus adds the same positive defect \(\log(12208/12144)\) at a fixed increase in union size.

### Height for every finite selection

The primitive wedge of a saturated basis has relatively prime integral coordinates by basis extension.
Clearing powers of two in \(w(D)\) gives a sum of squares equal to a power of two, excluding any odd prime in the common divisor.
Since \(\|w(D)\|_2=1\), the covolume is \(2^{h(D)}\), in agreement with [C751 (4)](../../claims/Yin_C_A0751_v1.md#a-height-from-finite-models) after changing the logarithm base.
Injectivity ensures a nonzero output minor, so Cauchy–Binet gives the stated elementary lower bound on \(\log v(TD)\).

The conjugates used for the shifts are free since consecutive distinct conjugating exponents leave nonzero intervening powers of \(x\) after grouping equal generators.
Reversal of a letter at a gate would retrace the same edge, so the undirected graph is a forest.
At most one of the four directed exits goes toward the root.
Every three-row, three-column submatrix of the reflection is invertible by the cofactor formula, which also gives the required rank on two columns.
Each chosen first minor has modulus \(1/2\).
Every chosen leaf has its originating gate as unique ancestor \(n\) steps back.
An equally long path from any other first gate must start deeper, giving triangularity even when different origins have the same depth.
Uniqueness of the path within a diagonal block gives valuation \(-(n-1)r-t\) for the resulting minor.

The appended dual rows select precisely the omitted columns by orthonormality.
Each has entries in \(2^{-n}\mathbb Z\), so Cauchy–Binet gives
\[
  -(n-1)r-t\ \ge\ -n(m-r)-h(D).
\]
The resulting contributions for occupancies \(1,2,3,4\) are \(n,2n-1,3n-2,2n-2\), respectively.
They cover full gates and \(n=1\) as well.
Disjoint copies add heights, and undoing \(Q_0\otimes I\) costs at most \(l m\) in valuation for \(m\) columns, uniformly over all labels.

Precomposing \(U_n\) with a diagonal shift \(b_j\) on type \(j\) translates its identity column on the right by \(b_j\) and permutes arbitrary input labels by \(g\mapsto b_jg\).
Thus the four identity columns can have disjoint supports while the universal height estimate survives.
Their unit norms preserve each original energy with multiplicity four.
On the indicated lifted selections the four additional terms \(m_0\log\|u_j\|_1\) occur on both sides, so the difference and the cardinality both quadruple.
The equality of relative prices per column concerns these corresponding selections.

### Source scope

[Ope26k, Proposition B.4(3)–(4), p. 30](../../literature/pdf/Ope26k.pdf#page=30) concerns valuation and submodularity of coordinate projections in the normalized presentation calculus.
[Proposition A.12, pp. 26–27](../../literature/pdf/Ope26k.pdf#page=26) pairs translated bits and cancels the two linear sign-matrix corrections against the scalar \(1/2\).
[Sko26, arXiv v1, Theorem 3.1, p. 3](../../literature/pdf/Sko26--arxiv-v1.pdf#page=3) gives the strict zonotope volume inequality in dimensions \(d\ge4\).
These passages support the stated motivations.
The argument uses none of the three results as a premise.
I found no missing source support in this scope and did not audit the original proofs or the full upstream Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2876 v1 statement](../../claims/Yin_C_A2876_v1.md#statement) | Both failures of submodularity, the uniform height bound and the product extension. |
| [Finding](#finding) | [C2876 v1 argument](../../claims/Yin_C_A2876_v1.md#argument) | Complete local proof, applications of the given inputs and source comparisons. |
| [Finding](#finding) | [C2870 v2 statement](../../claims/Yin_C_A2870_v2.md#statement) | Allowed operations, dimensions and column energies. |
| [Finding](#finding) | [C2870 v2 rotations](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) | Applicability of the given density result in dimension six. |
| [Finding](#finding) | [C2865 v1 statement](../../claims/Yin_C_A2865_v1.md#statement) | Signed inverse convention. |
| [Finding](#finding) | [C2865 v1 incidence](../../claims/Yin_C_A2865_v1.md#the-two-incidence-estimates) | The free incidence forest and its degrees. |
| [Finding](#finding) | [C2865 v1 recursion](../../claims/Yin_C_A2865_v1.md#lifting-by-signed-copies) | Applicability with the expanded right side \(B^{-1}y\). |
| [Finding](#finding) | [C2874 v1 statement](../../claims/Yin_C_A2874_v1.md#statement) | Balanced sites and the normalization of (2) at \(p=1\). |
| [Finding](#finding) | [C751 v1 (4)](../../claims/Yin_C_A0751_v1.md#a-height-from-finite-models) | Saturated lattice convention only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
