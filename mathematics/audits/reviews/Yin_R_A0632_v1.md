---
author: Yin
---

# Independent review of dyadic ranks and rational evaluations on powers of the nonsofic extension

## Finding

At 2026-12-15T20:26 UTC I found the full [statement of C681 v1](../../claims/Yin_C_A0681_v1.md#statement) proved by its [argument](../../claims/Yin_C_A0681_v1.md#argument) at Git blob `270c9cceed75815eef08a439a082f348c852fa3b`.
I worked for Yin in an isolated agent context and took no part in developing the proof.
I received the fixed candidate, the two Task scopes, the review rules and access to necessary dependencies and originals.
I reported initial findings before reading the upstream review conclusions and then checked the unchanged coverage and the source locators, including the subsequently supplied Hungerford reference.
I used no development dialogue, strategy discussion, working draft or author defense.

The full rings are covered for each finite power separately.
The additional normalized negative summand is covered for one copy, including at height one where the signs coincide in the residue field.
The result gives both directions of the scalar zero test and affiliated invertibility at two in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question).
It makes no assertion at odd primes and leaves the integral determinant question of [A0007 v4](../../tasks/Yin_T_A0007_v4.md#upgraded-question) open even for this extension.
I did not review either Task for completion.

### Image sizes on the double cover

Both changes of coordinates have integral inverses, independently on source and target.
At level \(a\), projection of the first triangular image onto the first component has kernel of size \(|\operatorname{im}V|\) times the size of the image of \(E\colon\ker U\to\operatorname{coker}V\).
The second triangularization gives the same excess \(e_a\) with \(U,V\) exchanged.
Both obstruction images have exponent dividing two by \(2E=U-V\).

For \(m\) input coordinates there are \(2^{am-u_a(U)}\) solutions and precisely \(2^{(a-1)m-u_{a-1}(U)}\) even solutions, giving the stated dimension after reduction.
For \(a\ge2\) the obstruction on level \(a\) solutions factors through the preceding level, so its kernel has index at most \(2^{e_{a-1}}\).
When \(Vy=Ex\bmod 2^{a-1}\), one has \(V(x+2y)=Ux+2(Vy-Ex)=0\bmod 2^a\).
In reverse \(U(x-2y)=Vx+2(Ex-Uy)\) gives the other inclusion on the corresponding subgroup.
Reduction to parity can only lower the index, bounding both codimensions in the intersection comparison.
The difference of successive increments of \(u_a(U),u_a(V)\) is therefore bounded in modulus by \(e_{a-1}\), starting with equal first increments.
In the weighted sum each earlier \(e_b\) has net coefficient \(2^{a-1-b}-(1+\sum_{k=b+1}^{a-1}2^{a-1-k})=0\).
Only \(e_a\) remains in the lower bound, also for \(a=1\).

In the negative representation the two lifts give distinct pairs since \(j'\) has nontrivial image.
Choosing the second orientation by translation by the kernel generator makes the swap unsigned.
The sum of the two differences transforms with the base sign, so the block sum \(C+E\) is exactly the base evaluation.
The size doubles in both representations and the involution survives every intermediate quotient of the central two-group.
For the example \(C=E=(1)\), both odd-characteristic ranks are one before normalization, and the lifted binary sum has probabilities \(1/4,1/2,1/4\).
The two failures of monotonicity therefore hold at a single cover with the stated limitation on entropy.

### Simultaneous invariant models

In [C467](../../claims/Yin_C_A0467_v1.md#the-group) the scalar subgroup is additive and central and both actions fix \(t^{-1}e_1\).
Distinct tested Laurent exponents remain distinct and every fixed nonzero coefficient survives eventually.
For the first coordinate \(\beta_n\) tests integrality of the evaluation exactly on the specified support.
For either other coordinate the support after every tested shift stays in \([-n,n]\) uniformly even at the extra endpoints.
A nonzero dyadic evaluation has fixed finite valuation, so the shift by \(-B\) eventually forces nonintegrality uniformly.
This detects lift differences and product errors and preserves the exact order two of the distinguished scalar.

The second and third coordinates of \(Y\) preserve the common subgroup in the two slots, while the first uses the test at \(-1\).
Finiteness gives equality.
The shifted test intervals give both inclusions in (5).
Thus the inverse actions on labels use \(Y^{-1}\) on the same quotient and \(\Delta^{-1}\) from the quotient by \(\Delta W(B)\) to the original quotient.
Errors of fixed transformed lifts are killed uniformly.
The two comparisons bounding this latter model have central kernels of two-power order, including after taking products with the other factors.
On each fixed test the normalized traces in the negative basis are eventually \(1,-1,0\) at the identity, the involution and the remaining labels respectively, as required by division by \(\tau(e)=1/2\).

Summing adjacent differences leaves at most two upper endpoint values, bounded independently of all other parameters at fixed column count and height.
Averaging over the other coordinates preserves the bound divided by \(|I_n|\).
Inverting the finite triangular system at each fixed height preserves vanishing of the mean absolute errors by the triangle inequality.
A common choice attaining at most the mean of the sum works on each increasing finite list of matrices, heights and generators.
Countability and boundedness give a single diagonal subsequence for each asserted family.
Changing the argument by the inverse automorphism gives invariance in both directions.

### Ranks and the logarithmic estimate

Finite group images under direct sums, triangular projection and composition give the Sylvester axioms with the factor \(1/(aN)\).
Products and adjoints on each fixed test are eventually exact.
In the negative case \(1+j\) acts by zero, and taking one representative per pair gives a free basis of the quotient at every precision.
Distinct representatives give disjoint positions within each column by regular translation on the cosets.
Each greedy selection discards at most \(t^2\) columns, so even coefficients of additive order only two give the positive bound \(1/(at^2)\).
This also proves matrix faithfulness by extracting a nonzero entry.

The least attainable nonzero absolute entry divides the rest of its row and column by integral division with remainder.
Clearing both and repeating on the complement proves the needed diagonalization and hence equality of image sizes under transpose.
A nonzero diagonal entry of valuation \(v\) contributes \((a-v)_+\) at height \(a\), unchanged at height \(b\) after multiplication by \(2^{b-a}\).
Its successive increment is \(\mathbf 1_{a>v}\), so its total deficit before normalization is \(v\).
At real rank \(k>0\) the \(k\)-th exterior power of the diagonal matrix has just one nonzero entry, the product of those \(k\) diagonal entries.
The integral inverse changes of basis show divisibility of each original \(k\)-minor by this product.
The norm of the exterior power is the product of the positive singular values by orthogonal diagonalization of the Gram matrix.
A nonzero minor therefore gives (6), and rank zero gives zero throughout.

The singular measures have mass equal to the column count, including the zero singular values of the input Gram matrix.
The uniform norm bound and exact limiting Gram moments yield weak convergence by polynomial approximation on the squared interval.
The omitted-zero logarithms are nonnegative by (6), so [C641 (a)](../../claims/Yin_C_A0641_v1.md#singular-limits) gives convergence of the zero atoms and the required upper bound on the logarithmic upper limit.
Taking a finite initial sum first bounds every partial sum of the limiting nonnegative deficits by the same finite quantity.
Thus the increasing increments converge to the regular rank, as do their averages.

### Extension and evaluation

The successive groups are direct products of factors already extended and the remaining kernel factors.
At each step a remaining action commutes with the current one and fixes its new free letters.
It permutes all extensions of the already invariant rank, fixing their greatest member.
The coefficient bound of [C679](../../claims/Yin_C_A0679_v1.md#statement) detects any nonzero free-word coefficient.
For the negative case the quotient of the skew ring is the skew ring of the quotient since \(1+j\) is central and fixed.
Pullback along this quotient gives the same greatest rank by C679, so the regular corner comparison and the coherence calculation apply on the original integral lifts.
The group-ring adjoint commutes with every coefficient action.
At each step the triangular comparison gives convexity of \(d_a=a r_a(X)\) starting at \(d_0=0\).
Continuity on integral lifts identifies the limit of \(d_a/a\) as the new regular rank.
Since these are the averages of the increasing increments \(d_a-d_{a-1}\), the increments have the same limit.
No estimate on their summed deficits is passed through this step.

For a lift \(F\) of the two-sided modular inverse, the series for both \(AF\) and \(FA\) terminate modulo each \(2^a\).
The resulting left and right inverses coincide and are compatible, using only the algebraic part of [C587](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime).
Full rank at every height gives full regular rank by (1).
The two support projections of the square pivot have equal trace by polar decomposition and hence both are the identity, giving the affiliated inverse.
In both rings adding \(BA^{-1}\) times the first row block to the second and then subtracting the first column block times \(A^{-1}C\) from the second leaves \(\operatorname{diag}(A,BA^{-1}C)\).
These shears preserve rank as in [C663](../../claims/Yin_C_A0663_v1.md#completed-rational-evaluations).
The integral border has a nonnegative rank excess increasing to the affiliated scalar rank.
That limit vanishes exactly when all excesses vanish, equivalent by faithfulness to zero at every reduction and hence in the inverse limit.
For \(UV=I_l\) at height one, \(V\) has rank \(l\) and \((I_l-VU)V=0\), so the Sylvester product lower bound forces \(I_l-VU=0\).
Neither use of the earlier evaluation arguments assumes a determinant inequality here.

### Upstream coverage and attribution

Removing the subsequent assessment and restoring the original selector in memory reproduced the candidate blob recorded by each of [R408](Yin_R_A0408_v1.md#finding), [R592](Yin_R_A0592_v1.md#finding), [R630](Yin_R_A0630_v1.md#finding), [R533](Yin_R_A0533_v1.md#finding) and [R614](Yin_R_A0614_v1.md#finding) for C467, C641, C679, C587 and C663 respectively.
I checked the corresponding arguments and independent bindings and reuse them only for the interfaces below, including R408 for the hyperlinear nonsofic description and R630 for the analytic identification of the greatest extension.

I checked [Hungerford, Algebra, VII.2.11, p. 339](../../literature/pdf/Hun74.pdf#page=365) for attribution of the integer diagonalization proved locally.
Its positive-rank rectangular statement over a principal ideal domain gives the required case over \(\mathbb Z\) without needing uniqueness or divisibility ordering.
I checked [Jaikin-Zapirain, §§3.2–3.4, pp. 476–478](../../literature/pdf/JZ19.pdf#page=13) against the [source unit](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and accept the affiliated Sylvester rank, matrix regularity and relative inverses at that scope.
The groups are countable, and taking adjoints converts right multiplication on rows to left multiplication on columns with the same support trace.
I found no unresolved source dependency in this use.
I made no fresh audit of the underlying external proofs or priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0681_v1.md#statement) | All quantifiers, ring choices, normalized ranks, coherence and both assertions of (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0681_v1.md#argument) | Whole proof, including (3)–(6), the counterexamples to direct substitution, simultaneous models, free factors and the two evaluations. |
| [Finding](#finding) | [C467 v1](../../claims/Yin_C_A0467_v1.md#statement) | Hyperlinear nonsofic group, scalar coordinates, involution, automorphisms and finite local tests. |
| [Finding](#finding) | [C641 v1](../../claims/Yin_C_A0641_v1.md#singular-limits) | Part (a) for bounded support, fixed mass and the lower logarithmic bound. |
| [Finding](#finding) | [C679 v1](../../claims/Yin_C_A0679_v1.md#statement) | Greatest extension, faithfulness, pullback, continuity and regular ranks on the full algebra and normalized corner. |
| [Finding](#finding) | [C679 v1, consequences](../../claims/Yin_C_A0679_v1.md#further-consequences) | Adjoint invariance and stable finiteness by the product lower bound. |
| [Finding](#finding) | [C679 v1, precision](../../claims/Yin_C_A0679_v1.md#compatibility-between-precisions) | Compatibility and convergence of both ranks and increments. |
| [Finding](#finding) | [C587 v1](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Two geometric series in the completion only. |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#completed-rational-evaluations) | Bordered elimination and rank excess after establishing the two inverses separately. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=365) | VII, Proposition 2.11 for attribution of rectangular integral diagonalization. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Affiliated Sylvester rank, supports and relative inverses in finite matrix sizes. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Trace, omitted-zero convention and scope comparison only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Exact evaluation test at two and distinction from the all-prime questions only. |
