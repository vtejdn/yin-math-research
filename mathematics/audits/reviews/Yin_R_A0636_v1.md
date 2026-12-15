---
author: Yin
---

# Independent review of weighted image sizes on finite covers and evaluation through free quotients

## Finding

At 2026-12-15T20:54 UTC I found the full [statement of C685 v1](../../claims/Yin_C_A0685_v1.md#statement) proved by its [argument](../../claims/Yin_C_A0685_v1.md#argument) at Git blob `22cf9509e2402962fd9213ccef5e4de226736245`.
I reviewed it for Yin as a separate agent with no role in proof development.
I received the fixed candidate, the two Task scopes, the review rules and access to necessary mathematical inputs and original sources.
I formed and reported my initial findings before reading the upstream review conclusions.
I used no development discussions, working drafts, strategies or author defenses.

For the specified prime the hypotheses give one family invariant under all the tested automorphisms, with the regular limit and coherence in (3).
Under (4) they give both conclusions of (5) for every finite positive power and every countable sofic factor, with a choice of ranks for each such group.
The proof gives no summed deficit estimate after adjoining free groups and no conclusion at primes for which the local hypothesis is unavailable.
It leaves the general determinant question in [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) and the all-prime characterization questions in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) open.
This finding assesses neither Task for completion.

### Weighted comparison

In \(A=(\mathbb Z/p^h)C_p\) the ideal \(I\) of elements with augmentation zero modulo \(p\) satisfies \(I^p\subseteq pA\), hence \(I^{ph}=0\).
Thus the pivots outside \(I\) are units, and the operations remain invertible in every reduction and after augmentation.
Each cleared identity contributes \(ap\) to \(u_a(M)\) and \(a\) to \(u_a(U)\).

For the remaining matrix the chosen \(e\) independent regular columns are vectors over \(\mathbb F_p C_p\) with entrywise zero augmentation.
Their scalar span contains all the original columns, which gives the required group-ring factorization even for \(e=0\).
The augmentation of each lifted entry on the left lies in \(p(\mathbb Z/p^h)\), so subtracting that augmentation at the identity preserves its reduction.
This gives \(U=pU'\) and \(pM'=M-L_*\), with \(L_*\) factoring through \(pe\) ordinary coordinates.
At level \(a\ge2\) the image of \(pM'\) has size \(p^{u_{a-1}(M')}\) and lies in the sum of the images of \(M\) and \(L_*\).
The latter summand costs at most \(ape\) in the logarithm.
The first level gains \(e\), whereas the total subsequent cost is at most \(ep((1-\lambda)^{-2}-1)\le 32e/49\) since \(p\ge2\).
This proves (6) by shifting the remaining levels down one, including the initial case \(h=1\).

The class equation gives a central element of order \(p\) after taking a power in each nontrivial kernel quotient.
For each adjacent pair only \(P_i\triangleleft P_{i+1}\) is needed to define the right action on \(H/P_i\).
It acts freely, and each left translation takes a chosen orbit representative to another representative times a unique right factor.
Consequently the block on that orbit acts by left multiplication, and augmentation gives exactly the induced translation on \(H/P_{i+1}\).
The factor \(p\) cancels the ratio of the two set sizes.
This proves (1), including equality for a trivial kernel and arbitrary integral blocks after expansion.
The induction controls a weighted sum and supplies no separate monotonicity at its highest precision.

### Joint invariance

All suffixes of a word in the chosen ball act on the original labels inside \(T\).
For an inverse letter apply (2) to its preimage and invert the corresponding \(\beta\).
Thus every product of tuple generators and inverses projects in coordinate \(w\) to \(\beta_w(b)\) for one common \(b\in B\).
Deletion onto a nonempty subtuple is surjective on the generated groups, and a single retained identity coordinate forces \(b=1\).
The kernel therefore lies in a finite product of \(p\)-groups.
Each individual coordinate already gives injectivity and the prescribed partial products.

Fix the sofic permutations at the current stage.
They give identical integral blocks on both sides of each deletion, so the normalized weighted values increase with the coordinate set.
Right multiplication by a formal letter bijects \(W_i\) with \(W_i s\) and identifies the two tuples on every label of \(D\) after the change by \(\alpha_s\).
The generated subgroups on these labels agree under reindexing.
Restriction to either subgroup gives one copy per right coset, cancelling the ambient multiplicity in the normalization.
For \(F=F_{D,h}\), summing the bounds on the changes leaves
\[
  F(W_{m+1})+F(W_m)-F(W_1)-F(W_0)
     \le 2l\sum_{a=1}^h a\lambda^{a-1}.
\]
Thus some common \(i\) works after summing finitely many tests and dividing by \(m\), including vacuous tests when no automorphisms are requested.
Countability and the uniform bounds for each fixed test give a common diagonal subsequence.
Subtracting successive sums recovers the individual limits with the fixed factor \(\lambda^{1-a}\), so no uniform bound in \(a\) is needed.

### Faithfulness and the regular limit

For every fixed product or adjoint the kernel labels are eventually exact and only a vanishing fraction of permutation columns fail the finitely many tests on \(J\).
A change on \(k\) columns changes \(u_a\) by at most \(ak\), using the image sum bound in both directions.
Integral lifts of the same residue matrix have identical evaluations at that precision.
The finite image inequalities therefore pass to the limit, including the triangular inequality by projection on the bottom rows and adjoint invariance by integral diagonalization.
Distinct kernel labels separate the corresponding entries in every column.
With equal kernel labels and unequal \(J\)-labels, coincidence requires a fixed point of the permutation for their difference outside a vanishing error set.
For \(t\) nonzero terms a greedy choice among the good columns loses at most \(t^2\) columns per choice, and disjoint supports give independent additive images of size at least \(p\).
This yields the positive bound \(1/(at^2)\), also for coefficients killed by \(p\).

Write \(N=|H_{W_i}|N_n\) at the chosen stage.
The singular measure from the input Gram matrix has mass \(l\) with weight \(1/N\) per eigenvalue after taking square roots.
The trace tests give convergence of all Gram moments since each fixed word has the required normalized trace up to a vanishing error.
Polynomial approximation on the common bounded squared interval gives weak convergence.
A nonzero integral diagonal entry of valuation \(v\) contributes \((a-v)_+\) before dividing by \(N\), so multiplication by \(p^{b-a}\) at height \(b\) preserves the contribution.
Its increment is \(\mathbf 1_{a>v}\) and its total deficit from one is \(v\).
The product of the nonzero diagonal entries divides each minor of full rank size, and a nonzero such minor is bounded in absolute value by the product of the positive singular values.
This proves the bound of C681 (6) at \(p\), with zero on both sides for rank zero.
The lower bound zero for the finite omitted-zero logarithms permits C641 (a) to give convergence of the zero atoms and the required logarithmic upper bound.
Each finite sum of limiting nonnegative deficits times \(\log p\) is therefore bounded by the same finite regular logarithm.
The increasing increments converge to the regular rank, and so do their increasing averages.

### Extension and evaluation

For each finite test on \(\Gamma^r\), combine the finitely many coordinate labels and conjugations in one test on \(\Gamma\) before taking the product of the finite models.
Inner automorphisms of \(J\) preserve ranks by multiplication by units.
Each enlargement along (4) has free quotient and hence a section obtained by lifting a free basis, including the trivial quotient.
The induced action preserves the current ranks by ambient conjugation invariance and commutes with the group-ring involution.
Normality of both adjacent groups in the ambient product makes conjugation an order automorphism of the set of all extensions of the current rank.
It fixes the greatest extension even if it changes the chosen section.
This closes the induction without requiring the successive actions to commute.
C679 detects a nonzero coefficient at any free word, preserves adjoints and coherence, and identifies the limit on integral lifts with the enlarged regular rank.
Its convexity inequality for \(d_a=a r_a(X)\) gives increasing differences starting at \(d_0=0\), with the same limit as their averages.

For a square pivot \(A\) of size \(d\), lift its two-sided inverse modulo \(p\) to \(F\).
Both \(AF\) and \(FA\) invert by geometric sums at every height, yielding coincident left and right inverses of \(A\) compatible under reduction.
Thus the regular rank of \(A\) is \(d\) by (3).
Its two support projections have equal trace by polar decomposition and so are both the identity, giving the affiliated inverse.
In both evaluations the border with rows \((A,C)\) and \((-B,0)\) reduces by invertible shears to \(\operatorname{diag}(A,BA^{-1}C)\).
The modular rank excess over \(d\) increases to the affiliated scalar rank because the border is integral.
Hence the latter vanishes precisely when all modular excesses vanish, equivalent by faithfulness to zero in the inverse limit.
At height one, \(UV=I_d\) gives \(r_1(V)=d\), so the Sylvester product lower bound applied to \((I_d-VU)V=0\) forces \(I_d-VU=0\) by faithfulness.

### Local models and coordinate actions

For local embeddings into finite \(p\)-groups the choice \(B=1\) works for all actions.
For the Laurent ring example the additive subgroup \(W_n\) defines a central subgroup because the \(Z\)-coordinates commute and their pairwise products vanish.
The kernel of \(H\to B\) is the additive quotient \(A_n^3/W_n\), of \(p\)-power order.
Fixed failed scalar equalities survive reduction by separation of exponents and growth of the modulus.
For every tested scalar the shifted supports stay in \([-n,n]\) uniformly for \(|l|\le b_n\) once \(n\) is large.
The test at \(l=0\) detects integrality because \(\epsilon_p(x)\in\mathbb Z[1/p]\).
If this value is nonzero with valuation \(v\), then \(n-b_n+v\) eventually lies in \([0,n-1]\), so the shift by \(-b_n\) detects it.
These tests on lift differences and product errors give exactly the required finite partial embedding.
A coordinate matrix and its inverse reduce over \(A_n\), preserving the full scalar subgroup by the formula for \(X(v)U(r)\).
The discrepancy between two lifts of a transformed element is killed in \(B\), proving (2) simultaneously for the countable stabilizer without requiring preservation of \(W_n\).
The dyadic example follows by taking \(p=2\) and the two indicated matrices in C467.
This use concerns the full group ring only.

### Source coverage and reuse

I checked [Bergeron, Linnell, Lück and Sauer, arXiv:1204.3298v3, Lemma 4.1 and proof, pp. 9–10](../../literature/pdf/BLLS14--arxiv-v3.pdf#page=9).
For \(k=\mathbb F_p\), \(\Lambda=1\), \(\Gamma=C_p\) and the cokernel of the reduced rectangular matrix, the proof compares image dimensions with the factor \(p\) in (6) at \(h=1\).
This is attribution for that level, whose proof here is self-contained.
The [filtered matrices of C660](../../claims/Yin_C_A0660_v1.md#filtered-regular-matrices) likewise concern characteristic \(p\).
I checked the [BS15 unit](../literature/BS15/Yin_U001.md#bs15-u001) against [Balci and Skandalis, arXiv:1501.05753v1, Definition 3.2, Remark 3.3 and Proposition 3.4, pp. 6–7](../../literature/pdf/BS15.pdf#page=6).
For the countable group \(J\), the multiplication test at \((1,1)\) makes the permutation at \(1\) converge to the identity in normalized Hamming distance, so replacing it by the identity preserves the tests.
I accept this permutation criterion at that scope.

I checked the independent bindings and reproduced each upstream candidate blob in memory by omitting the later assessment and restoring the original selector.
I reuse [R408](Yin_R_A0408_v1.md#finding) for the group construction in C467, [R592](Yin_R_A0592_v1.md#finding) for C641 (a), [R611](Yin_R_A0611_v1.md#finding) for the comparison with C660 and [R630](Yin_R_A0630_v1.md#finding) for the greatest extension in C679, including its regular rank identification.
For C681 I reuse [R632](Yin_R_A0632_v1.md#finding) for the finite rank calculations, the dyadic comparison and the bordered test, including the recorded attribution of integral diagonalization to Hungerford VII.2.11 and the [affiliated rank conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The uses of [R533](Yin_R_A0533_v1.md#finding) and [R614](Yin_R_A0614_v1.md#finding) are confined to the geometric sums in C587 and the shear calculation in C663 once both inverses exist.
No determinant assumption from those claims is needed here.
I found no unresolved source dependency or missing substantive attribution at this scope.
I made no full audit of the external proofs or assessment of priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C685 v1 statement](../../claims/Yin_C_A0685_v1.md#statement) | All quantifiers, (1)–(5), arbitrary integral blocks, finite powers, sofic factors and both classes of examples. |
| [Finding](#finding) | [C685 v1 argument](../../claims/Yin_C_A0685_v1.md#argument) | Whole proof, including (6), the tower, choice of simultaneous models, limits, iteration and the coordinate construction. |
| [Finding](#finding) | [BS15](../literature/BS15/Yin_U001.md#bs15-u001) | Permutation criterion and the adjustment at the identity. |
| [Finding](#finding) | [C681 v1](../../claims/Yin_C_A0681_v1.md#ranks-on-the-kernel) | Finite images, disjoint supports, diagonalization, minor bound and convergence at the specified prime. |
| [Finding](#finding) | [C681 v1, evaluation](../../claims/Yin_C_A0681_v1.md#evaluation-at-two) | Inversion, border and both zero tests with the prime replaced. |
| [Finding](#finding) | [C681 v1, models](../../claims/Yin_C_A0681_v1.md#a-family-of-central-quotients) | Comparison with dyadic central quotients, widths and the additional summand. |
| [Finding](#finding) | [C641 v1](../../claims/Yin_C_A0641_v1.md#singular-limits) | Part (a) with fixed mass, compact support and nonnegative logarithms. |
| [Finding](#finding) | [C679 v1](../../claims/Yin_C_A0679_v1.md#statement) | Greatest extension, coefficient bound, continuity and regular rank on the full ring. |
| [Finding](#finding) | [C679 v1, consequences](../../claims/Yin_C_A0679_v1.md#further-consequences) | Adjoint invariance and the Sylvester product bound. |
| [Finding](#finding) | [C679 v1, precision](../../claims/Yin_C_A0679_v1.md#compatibility-between-precisions) | Coherence and convergence of the extended ranks and increments. |
| [Finding](#finding) | [C467 v1](../../claims/Yin_C_A0467_v1.md#the-group) | Algebra, central embedding, coordinate automorphisms and dyadic labels. |
| [Finding](#finding) | [C587 v1](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Geometric series on both sides in the completion. |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#completed-rational-evaluations) | Elimination in the two rings with separately established pivot inverses. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support projections and relative inverses in matrix rings. |
| [Finding](#finding) | [Bergeron, Linnell, Lück and Sauer](../../literature/pdf/BLLS14--arxiv-v3.pdf#page=9) | Lemma 4.1 and the image dimension calculation at first precision. |
| [Finding](#finding) | [C660 v1](../../claims/Yin_C_A0660_v1.md#filtered-regular-matrices) | Comparison with augmentation filtration over a field. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Comparison with the omitted-zero determinant question only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Exact pivot and scalar evaluation tests, stable finiteness and limits of the single-prime conclusions. |
