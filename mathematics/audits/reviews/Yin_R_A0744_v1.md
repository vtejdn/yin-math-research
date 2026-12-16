---
author: Yin
---

# Independent review of the cost of modular factorizations with few group labels

## Finding

At 2026-12-16T14:11 UTC I found the full [C792 v1 proposal](../../claims/Yin_C_A0792_v1.md#decision-initial) at Git blob `14287abb52d8b06729ea22d087833e4267c4b93a` proved.
I worked for Yin in an isolated agent context and took no part in developing or repairing the proof.
I received the fixed proposal and assignment without development discussion, author defenses or prior verdicts.
I formed and reported my first findings from the proposal, the Task contract and the necessary mathematical inputs before consulting assessments and prior findings.

### Scalar rank and volume

The attainable ranks form a nonempty finite set.
At a maximizer in the chosen bases, the only first-order term of each bordered minor takes its varying entry at the new corner.
Thus every coefficient sends the last \(n-s\) inputs into the first \(s\) outputs.
The other input space has dimension \(s\), so the group rank is at most \(2s\).
This includes the zero pencil and the full-rank case.
Indeed polar decomposition gives equal dimensions of the initial and final supports, so invertible changes of bases preserve rank.
Addition maps the direct sum of two range closures densely into their closed span, whose dimension is thus at most the sum of their dimensions.
Applying this to \(UV-QZ\) and using \(\operatorname{rk}_G(UV)\le m\) gives the other rank bound.

The integer minor for the torus argument is taken in the original bases.
One nonzero coefficient has absolute value at least one and is bounded by the supremum by Fourier integration on the finite torus.
The same phases apply to the whole product expansion, even when different pairs of labels have the same product.
Each middle block of \(W\) has squared Hilbert–Schmidt norm at most \(ab\), including empty blocks.
The identity coordinates in the two outer factors make each additional Gram–Schmidt length at least one.
The chosen volumes therefore contribute at most \(\exp(H(F)+H(J))\).
Compressing the middle factor between the orthonormal systems bounds each of its \(s\) singular values by \(M\).
This gives (7) even when \(Q\le M\), with \(s=0\) immediate.

### Comparing heights

In \(UU^*\) the identity coefficient pairs only equal labels within the same column, giving \(FF^*\).
The sum of the squared norms of the individual translated components of \(U^*v\) is \(\langle Bv,v\rangle\).
Cauchy–Schwarz within each column therefore supplies \(A\le aB\).
For any admissible \(c\) and \(0\le t\le1\), the inverse difference \((I+tA)^{-1}-(I+tcB)^{-1}\) is positive.
Sandwiching by \(A^{1/2}\) and taking the trace needs no commutation between \(A\) and \(B\).
The second resolvent is scalar on the group coordinate, so the identity coefficient gives precisely the scalar trace in the proposal.
Integration on the compact interval uses bounded norm-continuous functions and gives \(2cH(U)\ge\log\det(I+cFF^*)\).
If \(U\ne0\) the two operators \(A,B\) have equal positive trace, forcing \(c\ge1\) and hence \(2cH(U)\ge\log\det(I+FF^*)\).
The zero case gives zero on both sides.
For \(V^*\) the column lists are the inverses of the row lists and the scalar array is \(J^*\).
This gives the two independent improvements with the original \(M\).

### Elimination and computation

Lower and upper shears with respective off-diagonals \(-U/Q\) on the left and \(-V/Q\) on the right give \(\operatorname{diag}(QI_m,-D/Q)\).
Injectivity gives full initial support of \(D\), hence full final support by equality of traces and faithfulness.
Both diagonal blocks are weak isomorphisms and the shears are invertible with zero logarithm by the triangular rule, after interchanging summands for the lower shear.
Boundedness and the hypothesis \(\mathcal P_G(D)\ge0\) give finiteness, so multiplicativity gives
\[
          -\mathcal P_G(K)=(n-m)\log Q-\mathcal P_G(D).
\]
The right side is nonpositive when \(m\ge n\).
Otherwise \(Q\le M\) gives an upper bound \(n\log M\), while \(Q>M\) allows \(n-m\le2s\) on the term \((n-m)\log(Q/M)\).
This proves (4) without a bounded inverse of \(D\).

I checked the stack argument of C791 with \(m\) inputs and \(n\) outputs.
Setting unused inputs to zero and collecting signed translates cannot increase a coefficient sum.
For a stack \(S\), \(S(I+S^*S)^{-1/2}\) is a contraction.
Each normalized added row thus has norm at most \(b_i\) and support trace at most one.
The positive invertible sandwich in C791 gives an increment at most \(\log(1+b_i^2)/2\) with the summed trace.
The initial stack contributes \(m\log(2)/2\) and appending the selected outputs costs at most \(n\log(2)/2\), including repetitions.
Deleting rows decreases the Gram matrix and cannot increase its height by the same sandwich argument.
Reversing \(m,n\) proves the other bound with the same budget, or with the sum of separate budgets.
Right cosets give regular copies of each final block and the identity vector measures the original copy, regardless of intermediate translations.
With bounded \(a,b,L_D\), substitution in (4) yields the stated \(O(n+m+C)\) upper bound on loss.

### Applications and scope

In C782 the multiplication of (4) on the left by \(T_a\) keeps the order of all factors.
Each point gives at most \(R\) labels on either side before this multiplication and at most \(2R\) on the left afterwards.
Each target diagonal entry is a signed sum of four labels, giving \(L_D\le4\) even with coincidences.
The two infinite-order differences have zero kernel by square summability on infinite orbits.
Their product with the intervening unitary and diagonal unitary is injective.
Since \(n>5m\), one has \(s\ge(n-m)/2>2k/17\).
For fixed \(R\) the right side of (2) is \(O(k+C)\), while its left side is bounded below by a positive constant times \(k\log p\) eventually.
This forces the asserted cost for every allowed lift.
The actual positions in \(A_p\) are the last block row and first block column for \(T_aL\), and the first block row and third block column for \(J\).
The loss comparison uses C782 (5) for the original matrix only.

For the comparison with C787, a fixed left grid point and sheet \((z,\sigma)\) select the distinct right sheets \(Y_{p,z}X_{p,z}^{-1}\sigma\) in C786 (5).
The weights \((Q/p)c_p\) are nonzero and every selected grid row has a nonzero coefficient by its prescribed residue.
At a fixed right tip the corresponding parallel edges remain distinct in the group of C787.
Indeed equality after killing \(\zeta\) would give homotopic edges by the tree path description, hence lifts with the same endpoints in the \(\mathrm{CAT}(0)\) cover.
Each lifted edge splits into finitely many geodesic pieces by local straightness along its length and radial distance at its endpoints.
Triangle comparison bounds the distance between points at a common small fraction along two adjacent pieces from their join by that fraction of the endpoint distance.
Local straightness forces equality with the fraction of the sum of the lengths, so the pieces concatenate geodesically.
Uniqueness excludes two distinct lifts.
Thus the indicated row of \(\Pi J\) uses at least one different label for each of the \(h\) primes, with \(h\) unbounded.
C791 tests the other block.
The present bounds require the actual submatrices and do not address a circuit producing only a system with the requested Schur complement.
The [A0006 v2 questions](../../tasks/Yin_T_A0006_v2.md#contract) about individual finiteness and fixed templates remain unresolved by this argument.

### Sources and scope of reuse

I checked [Anantharaman and Popa, draft, pp. 33–34](../../literature/pdf/AP18.pdf#page=39), including Proposition 2.2.4.
In the enlarged matrix algebra the polar partial isometry identifies the two nonzero spectral parts, and \(\log(1+t)\) vanishes at zero.
I checked [Lück, arXiv:1901.00827v2, pp. 21–24](../../literature/pdf/Luc22.pdf#page=21), including Definition 14.14 and Theorem 14.18(1)–(2), with the spectral distribution on the nonnegative axis as in the cited source unit.
Inverting the group basis converts left convolution to right multiplication by inverse labels and fixes the trace vector.
I accept these inputs and the inspected finite-tracial adaptation of FK52 for the invertible sandwiches, without re-auditing the general external proofs.
For attribution, the [proof of Davidson, Marcoux and Radjavi, Proposition 5.1, author PDF p. 14](../literature/DMR08/Yin_U001.md#finite-dimensional-transitive-invertible) gives the same zero corner at maximal rank before using transitivity.
Here the minor argument proves that step directly and C420 supplies a comparison only.

I checked the relevant arguments and bindings of [R704](Yin_R_A0704_v1.md#finding), [R705](Yin_R_A0705_v1.md#finding), [R734](Yin_R_A0734_v1.md#finding), [R738](Yin_R_A0738_v1.md#finding), [R739](Yin_R_A0739_v1.md#finding) and [R743](Yin_R_A0743_v1.md#finding).
Restoring the initial selectors and omitting later decisions reproduced their proposal hashes for C753, C782 and C787.
For C786 and C791 I checked the relevant current arguments directly at blobs `f75d89589160ddc3e23350db8790eee098efc7eb` and `7d7c2f170d35c24f07f1d9337623149d49f6d7fa` against the earlier findings.
I used the prior coverage of the constructions at these matching interfaces only.
I found no unresolved mathematical or source issue at the uses reviewed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A0792_v1.md#decision-initial) | Full proposal and declared dependencies at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0792_v1.md#statement) | All three parts, independent multipliers, arbitrary modulus, rectangular computations, overgroups and limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0792_v1.md#argument) | Whole proof from the scalar variation through the single-prime cost and the final comparison. |
| [Finding](#finding) | [Polar decomposition](../../literature/pdf/AP18.pdf#page=39) | Proposition 2.2.4, pp. 33–34, supports and spectral transfer. |
| [Finding](#finding) | [C791](../../claims/Yin_C_A0791_v1.md#decision-reviewed-cost) | Stack increments, free operations, rectangular adaptation and the scope of the monomial test. |
| [Finding](#finding) | [C782](../../claims/Yin_C_A0782_v1.md#decision-reviewed-logarithmic-loss) | Identity (4), orders, sizes, labels, block positions and loss (5). |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Elimination and trace conventions of (10) applied with general modulus. |
| [Finding](#finding) | [Lück](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Positive singular values, triangular and product hypotheses. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible sandwiches in C791. |
| [Finding](#finding) | [DMR08](../literature/DMR08/Yin_U001.md#finite-dimensional-transitive-invertible) | Attribution for the maximal-rank corner calculation. |
| [Finding](#finding) | [C420](../../claims/Yin_C_A0420_v1.md#a-multiplier-of-bounded-word-length) | Comparison with variation at a maximal rank. |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) | The product with the middle scalar matrix in (3). |
| [Finding](#finding) | [C787 group](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Tree paths and the universal cover for distinct parallel edges. |
| [Finding](#finding) | [C786 sheets](../../claims/Yin_C_A0786_v1.md#permutations-of-the-sheets) | Matching and nonzero integer weights. |
| [Finding](#finding) | [C786 grid](../../claims/Yin_C_A0786_v1.md#interpolation-and-the-identity) | Nonzero rows at grid indices. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
