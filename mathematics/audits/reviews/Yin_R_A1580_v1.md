---
author: Yin
---
# Inverses at every exponential weight and superlinear logarithmic loss

## Finding

At 2026-12-24T09:30 UTC I independently checked the full [C1620 proposal](../../claims/Yin_C_A1620_v1.md#decision-initial) dated 2026-12-24T09:26 UTC for Yin.
I find the statement supported, including the two explicit powers and the inverse estimates for both types of graph operators.
I was the isolated reviewing agent and took no part in developing the argument.
I read the fixed submission and checked the cited results at the interfaces below, including R1065 for the earlier arithmetic estimates.
I received no development discussion, defense or earlier verdict on this submission.
This review uses the established prerequisite results at their indicated scopes and does not reassess their full proofs or certify completion of a broader problem.

### Kernel and group embeddings

The affine action in C465 gives a rank-three translation lattice of index four.
The relator row annihilating \(W\) has dense range and \(W_{11}\) is injective, so \(S=W^*W\) has kernel trace one.
The augmentation \(4I_2\) of \(W\) gives \(16I_2\) for \(S\).
C513 applies to the positive spectral integral because the lattice is locally indicable.
On the complement of the kernel, \(F(\delta)\ge S/2\) gives a uniform integrable lower bound for its logarithm, leaving just \(\log(16\delta)\) from the kernel.

Each doubling relation is an isomorphism onto the subgroup of even powers.
Binary division uses two stable letters and at most one base letter per digit, including for negative powers by inversion.
Thus the \(O((1+j)^3)\) possible coefficients per entry of \(T_\delta^j\) have ambient weight \(O_\rho((2+j)^{C\rho})\).
The column square sum estimate and the geometric decay of the regular norm give the summable bound (5) with exponent \(1+3/2+C\rho\).
The same real series inverts \(F(\delta)\) at every weight.
Any fixed Banach algebra substitution is continuous for a sufficiently large one of these weights by the bound on words in the finite generating list and their inverses.

The later cyclic identifications also have infinite order on both sides.
The affine membership tests and C1114's quotient and exponent tests give the rewritings needed in successive HNN reductions.
The short code in C1222 applies to the resulting effective list, with the fixed distortion generators first and polynomial index for the labels through \(P\).
Balance survives substitution into any given generating list of either ambient group in C561.
Right cosets preserve the regular calculations, while the actual words for the fixed generators preserve the length upper bounds.

### Arithmetic estimates

I checked the sign of (6) against C1108 (13), the binomial bound \(\log|c_i|=O(P^{1-\epsilon})\), and the pivot cost.
The main diagonal pivots cost \(m_0\ell\) per copy because the prime products belong to disjoint tables.
The extra positions and the scalar \(D_0\) contribute at most \(O(SP^9\ell+k\log P)\) per copy with \(S\) the sheet count and \(k\) the size of one copy.

The exponent of \(W_{\rm list}\) is at most \(22.109003+o(1)\).
With the padding in C1108 this gives \(22.554503+o(1)\) for \(q\), and C1110 gives \(T=O(K_*^{90}q^8)\) with exponent below \(180.44\).
In C1107 the bit matrices for ordinary convolution have sides \(O(H^{0.775})\), also when the period used as size parameter is \(32PR+1\).
The retained matrices use shorter sides at most \(O(l^2+H/l^4)\), the correction has \(O(P)\) input columns and the other square tiles have sides \(O(P^\omega)\) or \(K_*^5\).
The batches are powers of the same fixed integer, so the largest is a common multiple and is \(O(P)\).
Transposition on these same copies introduces no extra batch, giving \(n=O(P^{22.001+180.44+1})\).

The digit shifts have total width \(O(H)\) on a path, including the recurrence in C1108 (10) since its right stacks are independent.
The routing differences use separately prepared kernels and the large binomial enters the residual only after division by \(Q\).
The fixed recursive formulas, subset operations, balanced sums, transposition and copying therefore leave depth at most \(H(1+\log P)^{O(1)}\).
I recomputed the four relative gate exponents from C1108 and C1107.
They are bounded respectively by \(-7.979\cdot10^{-6}\), \(-9.798\cdot10^{-7}\), \(-7.199\cdot10^{-7}\) and \(\omega+21\epsilon+\nu-1.7(0.4455)/32767<-2\cdot10^{-5}\), apart from logarithms.
In particular the digit matrices of (21) cost \(O(H P^{-0.74\omega+\nu})\) per position, and their count relative to \(n_0\) is \(O(P^{0.1+20\epsilon})\).
The strict margin over \(\alpha\) absorbs word lengths and clearing costs.

### Elimination and inverse bounds

Left multiplication by \(t_x\Xi_{ii}^{-1}\) and input translation by \(t_x^{-1}\) give \(1-x\) in that order by centrality of \(\zeta_P\) in its own group.
The sign changes give \(|c_i|\), and left coefficients in the augmentation ideal decomposition yield precisely (8).
The four independent pivot blocks survive this combination.
In the serial system the last map is \(H_P^r\) and all intervening identity pivots have zero logarithm.
At augmentation the last map is \((16D_0)^r I_{2n}\), giving the stated \(E\).
Fresh sources and separate repeated terms in C781 keep the labels in distinct rows and columns, with positive letter pivots for inverse steps.
Hence the commuting determinant has only nonnegative exponents.

Projection onto the first input identifies the small graph with \((\ker S)^n\), also after lifting through the auxiliary equations.
The last output on this graph has the stated bound because each kernel scalar is \(16D_0\delta_i\).
The spectral projection up to that bound must have trace at least \(n\) by the dimension inequality for intersection with its complement.
Multiplicativity and the pivot costs give the logarithm in (9).

Only the original variables couple successive stages.
After division by signed unit pivots the strictly triangular part of the auxiliary matrix has bounded weighted row norm and vanishes on taking powers beyond the path length.
Thus the auxiliary inverse and the recovered blocks cost at most \(\exp(P^{0.9+o(1)})\) for each fixed weight.
Backward substitution uses one \(H_P^{-1}\) per stage, at cost \(\exp(O_\rho(P))\) by (5), or at most \(e^\ell\) in regular norm.
The auxiliary solves are parallel across stages and the logarithmic overhead for summing rows or combining block norms is \(O(\log(2rP))\).
This gives (10) and the upper bound in (11) uniformly in \(r\), with the matching lower bound from (9).

### Sizes, lists and graph transfer

The geometric spacing of the permitted \(P\)'s gives \(P\asymp M^\beta\) and \(rP\asymp M^\theta\).
The slack \(203.45-203.441>0\) makes the block size \(o(M)\) even at equality in the parameter constraint.
Repetition therefore retains mass of order at least \(M P^\alpha/(rP)\), and the logarithmic loss is at least a constant times \(M P^\alpha\).
Padding and repetition add only \(O(\log M)\) to the inverse logarithm bound.
At \(\theta=2/409\) one has \(\beta=2/409>1/205\), absorbing the constant in the stated example.

For (3) the rounding error in the integral is at most \(h\ell/L\), the logarithmic errors sum to \(O_f(P^{-\epsilon})\) after normalization and positive logarithms cost at most \(M\log3/(DL)\).
Counting the first \(i\) blocks controls the negative part of the list difference, so the integral comparison suffices for \(L^1\) convergence with the stated step function rate.
The relative error in (11) tends to zero uniformly in the repetitions.
The largest repetition thus gives the essential supremum limit even if the first mean diverges or \(f=0\).
For bounded \(f\), \(r_1P=O_f(L)\) controls every weighted inverse after the polynomial number of blocks is summed.

The C1483 construction retains connectivity by the spanning identity subgraph and the occurrences of all generators.
The final C1484 edge blocks have identity labels internally and inverse row sums at most \(\sqrt{l_g}\,3^{l_g}\).
The last shears therefore have weighted row norms at most \(\exp(O_\rho(l_g))\), since their connecting blocks have bounded degree and fixed labels.
The factors before edge replacement have bounded weighted row norms for fixed weight, so the weighted estimate survives.
The regular logarithms change by \(O(l_g)\) per singular quantile, giving \(O(Nl_g/(DL))\) in the list and \(o(L)\) for the inverse logarithm.
Adjunction preserves the weight, and the two inverse blocks of adjacency have the same regular norm.
Finally the edge determinant correction is \(O(N)\), and \((1+\lambda/4)(1+\lambda/2)<1+\lambda\) for \(\lambda=\alpha/205\).
This proves the claimed power at logarithmic girth.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1620 statement](../../claims/Yin_C_A1620_v1.md#statement) | Both groups, arbitrary generating lists, (1)–(3), both explicit powers, all weights, Banach algebra evaluations and cubic covers. |
| [Finding](#finding) | [C1620 argument](../../claims/Yin_C_A1620_v1.md#argument) | Whole proof through (4)–(11), size and list choices, inverse estimates and graph transfer. |
| [Finding](#finding) | [C465](../../claims/Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) | Affine lattice, rank and augmentation of the unconditional relator matrix (4). |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Positive spectral integral for the virtually abelian group, multiplicativity and unit shears. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | HNN normal form, base embedding and torsion control. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Arithmetic input, serial elimination, countable code, sparse equations and decreasing rearrangement estimates. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Effective groups, Schur sign, pivots, binomial, dimensions, shifts, routing and cost estimates. |
| [Finding](#finding) | [C1107](../../claims/Yin_C_A1107_v1.md#decision-reviewed-convolution) | Repeated columns, tile shapes, bit sizes, formula depth, convolution stages and transposes. |
| [Finding](#finding) | [R1065](Yin_R_A1065_v1.md#integer-circuit-estimates) | Earlier gate calculations compared with the stricter exponents here. |
| [Finding](#finding) | [C1110](../../claims/Yin_C_A1110_v1.md#decision-reviewed-recovery) | Copy formula, subset maps and cyclic matrix costs. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Uniform quotient word test and recovery of the central power. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Two-generator embeddings, linear representations, finite presentation and separate word problem choice. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Word equations, row and column counts and determinant under commuting substitution. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Connectivity, cubic construction, elimination factors and determinant correction. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Edge size and inverse bounds, girth and comparison of all singular quantiles. |
