---
author: Yin
---

# Independent review of the reduction from permutation tests to local coloring rules

## Finding

At 2026-12-13T21:07 UTC I found both implications and the presentation consequences in [C494 v1](../../claims/Yin_C_A0494_v1.md#statement) valid given the stated extraction theorem of [C493 v1](../../claims/Yin_C_A0493_v1.md#statement).
I checked the entire C494 argument at its [initial decision](../../claims/Yin_C_A0494_v1.md#decision-initial) of 2026-12-13T21:04 UTC, unfiltered Git blob hash `abea77ced3ba582dbfeafa79b29accc3d791e9da`.
I was a separate Codex reviewer for Yin with no role in developing either argument.
I received the fixed candidates, their hashes and the review assignment without the development discussion, an author defense or a proposed verdict.
I formed my findings from the candidates, the [A0007 contract](../../tasks/Yin_T_A0007_v1.md#contract), the selected C492 material and the cited source passages before consulting [R434](Yin_R_A0434_v1.md#finding) for its coverage of C492 and R405 for format.

I checked the application of C493 at unfiltered Git blob hash `740723fa1c3144e3a56a47399e9b374dc7cd9c4b`.
Its proof requires separate review and its statement was open at the inspected revision.
The forward construction stands independently of C493.
The reverse implication and the consequence for tests of value below one require that input.

### Effective words and finite rules

The three distinct outer indices in the elementary commutator give products in the indicated order, even for noncommuting ring entries.
Addition, inversion and induction on monomial length therefore give words for every elementary entry.
Matrix multiplication over the free ring decides equality to the identity, and the subgroup of integer transvections is infinite.
The same group and finite symmetric generating set work for all \(a\).

On an internal basis vector of index \(k\), the shift by \(a-j\) followed by projection kills it unless \(k=j\), and the final shift takes the surviving vector to index \(i\).
Thus the prescribed entry gives the matrix unit \(E_{ij}\), including for \(j=0\).
Multiplication by \(x_b\) supplies \(T_b\) on the transferred coordinate.
For distinct coordinates in the same block the intermediate coordinate in another block gives three distinct indices in the specialized \(r\)-coordinate action.
There the reverse product of the off-diagonal terms vanishes, and the commutator gives exactly the desired addition.
This calculation works even though the two outer block positions are opposite.

Over \(\mathbb F_2\) no nontrivial pivot scaling is needed, and three additions exchange two coordinates.
Reversing the elimination steps gives \(t_M\) for the matrix acting on columns.
The first three factors of the two-coordinate formula give \(\left(\begin{smallmatrix}0&U\\-U^{-1}&0\end{smallmatrix}\right)\), and multiplication by the remaining three gives the claimed diagonal.
For \(h_b\) the word uses the same variable for both multipliers up to sign, since \(T_b^{-1}=T_b\) in the perfect model.
Every position is covered since \(3a\) is even.
These word choices require neither a model nor inversion of a ring variable.

For each pair \(a,l\) the alphabet, relator prefix, commutators, linear group and word ball are effectively finite.
The global relators concern only \(H\) and its commutation with \(B\).
The comparisons involving \(h_b,t_M\) and the loops are color tests at the root.
Only the selected \(L\) is tested for loops, while the inequality for \(J\) holds for every choice, including the empty set.
A choice containing \(J\) cannot succeed, and C492 allows the entire pattern list to be empty.

### The perfect model

The fixed-point-free involution \(J\) partitions \(X\) into pairs, so a function taking opposite values on each pair has \(d(f)=1\).
This gives a nonempty \(Y\) by using that function in one position and zeros elsewhere.
Since \(b^{-1}Jx=Jb^{-1}x\), every \(T_b\) preserves \(V_0\) and satisfies \(d(T_bf)=d(f)\).
Applying \(d\) coordinatewise intertwines each elementary block addition with the corresponding addition obtained by replacing \(T_b\) by the identity.
The latter is invertible, so the nonzero difference vector stays nonzero under generators and inverses.

The two actions on \(X\times Y\) commute exactly.
The successful choice at \(x\) is unchanged by \(H\), and each generator of \(H\) changes only its row block.
Evaluation commutes with the action of \(M\) because its entries are scalars.
For a signed letter the pullback evaluates at \(b^{-1}x=bx\) in this model.
The selected words fix \(x\), and \(F(Jx,f)+F(x,f)=(d(f_j))_{j=1}^r\ne0\) at every point.
This verifies simultaneous exact satisfaction for every pair of indices.

### Approximation and quantifiers

With \(r=3a\) the left side of C493 (1) equals \(2/(2^{2a}+2^a+1)\), so a single even \(a\) works for the fixed positive \(\kappa\).
Enumerating all pairs needs no knowledge of this choice.
At this \(a\), choose models with joint error below \(1/l\) for successive \(l\).
Every fixed relation eventually belongs to every prefix.
Using one generator per inverse pair realizes the symmetric labels in C493 by mutually inverse permutations, so relations written with those labels reduce to the same tests.
The commutator error gives the commutation error by a change of variable, and taking an inverse preserves that bound by bi-invariance of normalized Hamming distance.

For the finite set of nonidentity words of length at most \(l\), a nonzero coefficient in each selected entry survives reduction by the common modulus and truncation.
The discarded monomials span a two-sided ideal, and only finitely many monomials remain.
Thus one finite group image separates all these words from the identity.
On the product with its regular action every separated word moves every point.
For an identity word the second coordinate is always fixed, and for a mixed commutator it is also fixed since \(B\) acts trivially there.
All color comparisons pull back from the first coordinate, preserving the joint error exactly.
The resulting approximation satisfies the fixed-word freeness and relation requirements even if the original actions had a kernel.
Two fixed representatives of one element differ by a fixed relation, so their evaluations agree up to vanishing Hamming error.

Now C493 applies with \(I_s\) the row block of \(s\), \(L_i=i\) and \(N_i=\{J\}\) for \(i\in\mathcal L\).
All its tests are simultaneous and the word \(h_{b^{-1}}\) is the inverse of \(h_b\).
Its conclusion gives passing fraction greater than \(1-\epsilon\) for every \(\epsilon>0\) in the unrestricted supremum.
It imposes no global square or centrality requirements on the extracted action.

By conclusion 1 of C492, exact models give detection separately for every listed presentation.
Conversely, if every listed word had a detecting sofic quotient, each associated instance would admit models at every positive tolerance.
The preceding implication would force value one.
Thus value below one implies that some listed word dies in every sofic quotient of its presentation.
This argument selects neither a computable failing index nor a common quotient and does not decide A0007.

### Sources and limits

I accept EJZ10, arXiv:0809.4095v2, Theorem 1.1 at statement level.
The unital free associative ring has finitely many generators and the matrix size is three.
Any finite Kazhdan set has bounded word length in \(S\), so the triangle inequality gives the positive constant in the convention of C493.
I did not recheck the original proof.
In BCLV24, arXiv:2408.00110v1, Definition 7.1, the sole negative membership check is for \(J\), and the square and commutator checks explain the perfect-model hypotheses.
This is motivation only.
I found no missing substantive source for the reduction.

For C492 I checked the local rule, argument and conclusion 1 against their use here.
The change from the candidate reviewed in R434 to the [selected decision](../../claims/Yin_C_A0492_v1.md#decision-reviewed-local-coloring) affects only the assessment and its selection.
I reuse that finding for the unchanged presentation theorem, with no reliance on the conditional algorithm or the displacement hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0494_v1.md#statement) | Both quantified implications, unrestricted value and separate sofic quotient conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0494_v1.md#argument) | Whole reduction including effective words, binary functions, simultaneous finite rules, separating quotients and extraction assuming C493. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0494_v1.md#decision-initial) | Open candidate and its declared dependencies and supporting input. |
| [Finding](#finding) | [C493](../../claims/Yin_C_A0493_v1.md#statement) | All hypotheses of (1) and (2) and the use of (3), with the extraction proof left to separate review. |
| [Finding](#finding) | [C492](../../claims/Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | Conclusion 1 only, with the exact finite data, strict error and both directions of (2). |
| [Finding](#finding) | [R434](Yin_R_A0434_v1.md#finding) | Unchanged C492 presentation, exact witness and recovery of arbitrarily accurate models. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | ArXiv v2, Theorem 1.1, p. 1, property (T) at size three over the free unital associative ring. |
| [Finding](#finding) | [BCLV24](../../literature/pdf/BCLV24.pdf#page=38) | ArXiv v1, Definition 7.1 and Remark 7.2, p. 38, motivation for the test only. |
| [Finding](#finding) | [A0007](../../tasks/Yin_T_A0007_v1.md#contract) | Scope of the original question relative to the reduction. |
