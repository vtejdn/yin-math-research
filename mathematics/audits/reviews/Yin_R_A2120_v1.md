---
author: Yin
---

# Independent review of the fixed reflection and signed permutation tests

## Finding

At 2026-12-27T22:17 UTC I independently reviewed for Yin the [initial decision of C2151 v1](../../claims/Yin_C_A2151_v1.md#decision-initial) dated 2026-12-27T22:15 UTC.
I had no part in developing the proof and received no development discussion, defense or earlier verdict on this claim.
I formed my findings from the fixed statement and argument, the relevant contracts and mathematical inputs before checking the selected decisions and review coverage of the dependencies.
The whole [statement](../../claims/Yin_C_A2151_v1.md#statement) follows from the [argument](../../claims/Yin_C_A2151_v1.md#argument).
This finding concerns the reductions and examples only and makes no Task completion decision.

### Trace and projections

The skew block containing \(M\) is unitary, and \(J_4^2=4J_4\) makes the second factor a reflection.
Thus \(2(I-U)\) is normal.
In the opposite half of each row and column, the signed permutation and the four distinct positions of a row or column of \(2H\) give four unit terms.
These positions are disjoint from the diagonal, so the signed integral case costs \(8m(2+4)=48m\) in absolute coefficient sum.
The algebraic calculation uses only unitarity of the labels and works in every unitary representation.

Conjugation by \(\operatorname{diag}(I,M)\) gives the top right block \(MHM^*=S\) and bottom left block \(-H=-T\).
The second fixed vector equation gives the graph of \(-T\), and the first restricts its domain to \(\ker(S+T)\) since \(S\) is an involution.
The normalized graph isometry and the conjugation have group-ring entries, so multiplying and compressing transport the projection both ways without changing its summed trace.

The eigenvalue one space of \(Z^*Z\) is \(\ker B\oplus\ker B^*\).
The maps \(Z,Z^*\) are mutually inverse isometries on the two eigenvalue one spaces.
Thus compression really recovers both diagonal projections.
For \(P_B=\pi_{\ker B}\), the matrix \((B^*B+P_B)^{-1}B^*\) is the relative inverse in the affiliated algebra.
C1985 gives rationality of the inverse matrix in this formula when \(P_B\) is rational, and multiplication recovers both support projections.
Applying the same argument to \(B^*\) proves the converse.
In particular no global regularity of \(D_G\) is assumed.

Polar decomposition gives the extra \(4m-2m\) zero mass of \(ZZ^*\) relative to \(Z^*Z\).
Under \(x\mapsto4(1-x)\) this gives mass \(2m\) at four.
On the input side the off-diagonal block matrix changes sign by conjugation and its absolute value after scaling has two copies of the law of \(|B|\).
This proves the stated law, including the zero mass \(2r\).
Consequently
\[
 \mathcal P(S+T)=2\mathcal P(B)+2m\log4-(4m-2r)\log2.
\]
The two atoms at \(1,-1\) of \(U'\) each have mass \(2r\) by sign symmetry.
At each atom the two omitted-zero logarithms sum to \(\log2\), while the logarithm for \(1-z^2\) contributes zero.
The two blocks of \(I-U'^2\) are unitarily conjugate, and \(I+ST=S(S+T)\).
It follows that \(2\mathcal P(I-U)=2\mathcal P(S+T)+4r\log2\).
Scaling by two adds \((8m-2r)\log2\) to \(\mathcal P(I-U)\), yielding (2), even for \(B=0\).
All positive parts are bounded and the steps use no subtraction of divergent integrals.

### Completion and the individual tests

In C2150 the row and column counts for both maps are at most two, giving at most four paths in each direction in the active product.
Its square size \(b\) is at least \(k\), and equivalence to the original matrix stabilized by an identity gives exactly its original nullity.
The complex rescaling is nonzero and preserves the kernel.
If \(a\) incidences are missing on each side, then \(a\le4b\) and \(m=b+2a\le9b\).
In the added block the inverse has rows \((0,1/2)\) and \((1/2,-1/4)\).
The lower right canceling pair completes the second row and column, and the two attachments complete the first row and column.
Each Schur correction vanishes separately by the zero inverse entry.
This also covers \(a=0\) with empty auxiliary block.
Giving each listed occurrence a distinct input and output slot defines a bijection of the \(4m\) slots, and the two constant coefficients multiply to \(1/4\) before scaling.

The connecting matrices have norms at most four by their row and column sums in absolute value.
Both eliminating shears and their inverses therefore have bounded norms independently of the group and the number of copies.
For singular inputs the positive singular quantile comparison of C2150 applies since the changes are invertible and preserve the zero mass.
For injective inputs C513 gives the exact increase \(a\log4\), including divergence, by ordinary multiplicativity on the active square and zero shear cost.
C1985 applies to the invertible rational changes in either direction.

Padding a rectangular input by zero rows keeps its kernel, and padding by zero columns adds an identity to the projection.
Thus even nullity of the phase walks detects integer ranks on the given group.
The two-way projection argument and the kernel criterion of C2150 give exactly complete deletion on the finitely generated torsion-free groups of [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

### Universal tests and examples

Under failure of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), the successful \(G_e\) in C2101 embeds at each of two distinct sites in the base of \(M\wr\mathbb Z\) there, which embeds in the fixed torsion-free two-generator \(P\).
The two sites form a direct product.
For the integral matrix \(T_e\) at that index the sum of the two tensor placements of \(T_e^*T_e\) has kernel the intersection of the two kernels by positivity.
Their projections commute and their product has trace \(\alpha_e^2\) by the product trace.
Right cosets preserve this trace in \(P\).
Hence \(1/2\le2\alpha_e^2\le2(65/128)^2<1\), so the signed walk violates integrality already on \(P\).
The forward implication follows by applying universal integrality to the walk itself.

For [A0006](../../tasks/Yin_T_A0006_v2.md#contract), a circuit of at most \(2\|D\|_{\ell^1}+k\) gates suffices by C2150.
The preceding size and norm estimates, (2) and \(0\le r\le m\) transfer a supplied uniform bound by taking finite maxima over smaller budgets.
The reverse implication uses the exact cost \(48m\).
Individual finiteness needs no uniform estimates.
Under universal integrality C2090 gives a division ring on the finitely generated support subgroup, which retains the original singular law by right cosets.
Elimination selects \(l\) columns and then \(l\) rows of rank \(l\) when \(l>0\).
For the column selection \(E\) and row selection \(F\) one has
\[
 (DE)(DE)^*\le DD^*,\qquad (FDE)^*FDE\le (DE)^*DE.
\]
The positive masses agree by rank, so comparison of spectral quantiles gives \(\mathcal P(D)\ge\mathcal P(FDE)\).
The submatrix is injective and its cost does not increase.
Rank zero contributes zero.
In the other case C1108 supplies the injective torsion-free divergent example, refuting both restricted bounds.
Its general finitely generated divergent example needs no rank hypothesis.

For the finite examples the padding by identities and the completion preserve injectivity and cost \(O(nP^{1-10^{-9}})\) in size and logarithmic error.
Thus \(-\mathcal P(A)\ge 2cnP-O(nP^{1-10^{-9}})\).
The size \(8m\) tends to infinity and is polynomially bounded in \(P\), so the ratio of this loss to size dominates every fixed power of \(\log(8m)\).

### Ordinary partial sums and source scope

For \(d=|1-z|>0\) put \(K=\min(n,\lfloor1/d\rfloor)\).
Up to \(K\) the replacement error is at most \(Kd\le1\).
A nonempty tail has absolute value at most \(2/(d(K+1))\le2\) by summation by parts.
The harmonic sum through \(K\) differs from \(\log\min(n,d^{-1})\) by at most one, including \(K=0\) since \(d\le2\).
This gives (4) with error at most four.
For fixed \(d>0\) the same tail estimate gives convergence, and geometric averaging gives the radial logarithm limit.
Removing the atom at one subtracts \(\nu(A)\) from each trace coefficient.
On the remaining measure the common lower bound \(-4-\log2\) permits Fatou's lemma in the divergent case.
In the finite case \(4+|\log d|\) gives domination, and the limit is
\((8m-\nu(A))\log2-\mathcal P(A)\).
The supremum is between this limit and the limit plus \(32m\), so uniform bounds transfer quantitatively in both directions.
For a walk with no fixed vector each summand needs only the finitely many identity tests in a path expansion.
These comparisons supply no numerical bound for the whole torsion-free class.

I checked the six selected decisions below and their independent coverage in [R2119](Yin_R_A2119_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding), [R2070](Yin_R_A2070_v1.md#finding), [R2057](Yin_R_A2057_v1.md#finding) and [R1065](Yin_R_A1065_v1.md#finding), respectively.
The word issue in R2070 is outside the embedding and successful-index calculation used here.
I used these reviewed inputs at the specified interfaces without repeating their full proofs or the original external source audits.
I found no missing substantive source at this scope.
C1483 supplies the earlier degree-completion method and C2137 a comparison for rank calculation.
Neither its hyperbolicity assumption nor the positive cubic construction is needed for the present deductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2151_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T22:15 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2151_v1.md#statement) | All hypotheses, (1)–(3), phase variant, individual and class tests, divergence and finite growth. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2151_v1.md#argument) | Whole proof including both spectral laws, rationality, completion, rank and cost transfers, two lamp sites, examples and (4). |
| [Finding](#finding) | [C2150](../../claims/Yin_C_A2150_v1.md#decision-reviewed-nilpotent-squares) | Active square, circuit size and degree, phase rescaling, rationality, singular comparison, injective equality and deletion criterion. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational inverse and support formulas and two-way projection transport. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant multiplication for injective squares with summed traces and zero shear cost. |
| [Finding](#finding) | [C2101](../../claims/Yin_C_A2101_v1.md#decision-reviewed-pair-at-one-degree) | Fixed first factor, two independent lamp sites and successful integral nullity interval conditional on failure of A0001. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Integral ranks force the actual division closure to be a division ring. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Both finitely generated injective divergence results and (1) for the unconditional finite losses, groups and circuit sizes. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) | Precedent for using a zero inverse entry to remove the Schur correction. |
| [Finding](#finding) | [C2137](../../claims/Yin_C_A2137_v1.md#integrality-on-each-sample) | Comparison for the agreement of division-ring and affiliated ranks. |
