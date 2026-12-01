---
author: Yin
---

# Independent review of critical Wigner restoration with fixed matrix polynomial factors

<a id="matrix-cube-whole-proof"></a>
## Finding on the original matrix product and its affine realization

Review performed on 2026-12-01T21:39 UTC for Yin.
The reviewer had inspected the scalar negative-index and semialgebraic steps but did not develop the present contraction-cube, matrix-pulse or normalization argument.
The inspection used the fixed v7 and its necessary fixed predecessors without developer discussion or the working draft.
For fixed \(q\), fixed complex-coefficient formally selfadjoint matrix polynomials \(A,B\), and \(A\) nonnegative on the operator cube of radius two, the stated comparison holds at each prescribed nonreal point outside the exact pulse set.
The physical normalized ordinary log converges at all dimensions in probability and along every dyadic size almost surely, and has the stated full almost-sure limsup under each coupling.
The first factor may have a free kernel of positive trace.
The affine \(2q\)-channel normalization is exactly half the \(q\)-channel product normalization.

### The finite negative index and the exact exceptional set

For the unperturbed semicircular sample the nonzero spectrum of \(AB=A^{1/2}(A^{1/2}B)\) agrees with that of the reversed selfadjoint sandwich at nonzero spectral parameters by the cyclic inverse identity.
This gives a bounded inverse at each nonreal \(z\) and a finite free logarithmic target with no injectivity assumption on \(A\).
Under the real vacuum pulse of one color \(s_j\mapsto s_j+tP_\Omega\), every occurrence of that color in an \(A\)-monomial contributes a telescoping term with a middle factor \(I_q\otimes tP_\Omega\), of rank at most \(q\).
Thus the rank of the full difference is uniformly bounded in \(t\) by a finite model constant \(r_j\).
The resulting first factor is selfadjoint, and its negative spectral space has dimension at most \(r_j\), since a subspace of larger dimension would meet the kernel of this finite-rank difference where the form agrees with the nonnegative unperturbed one.
The pulsed \(B_t\) also stays selfadjoint.
Writing \(S=|A_t|^{1/2}\) and \(J=I-2{\bf1}_{(-\infty,0)}(A_t)\), cyclic reversal takes eigenvectors at nonzero eigenvalues to nonzero eigenvectors of \(JC\) with \(C=SB_tS=C^*\).
For any family of distinct points in the same open half-plane the \(J\)-inner products of their eigenvectors all vanish by the factors \(\bar\lambda-\mu\ne0\).
The span projects injectively onto the negative space.
Consequently at most \(r_j\) distinct values occur in each half-plane separately, even for complex coefficient matrices for which conjugating need not preserve \(P\).

The word-chain linearization may be formed separately for every scalar monomial coefficient in every matrix entry, connecting its endpoints to the appropriate two physical channels.
The auxiliary pivot is triangular with unit diagonal at the original and the pulsed sample and its inverse is polynomial.
The ordinary finite determinant and the amplified free trace-log transfer through the same unit triangular eliminations.
The affine color coefficient \(C_j\) at the vacuum insertion and \(M=(\operatorname{id}\otimes\tau)(L_z^{-1})\) give the exact finite pulse detector \(\det(I+t C_jM)\), with a genuine nonzero kernel in both directions as in v5.
Hermitization uses \(C_j,C_j^*\); all coefficients of its finite real Dyson formula are in the field of the real and imaginary parts of the given model coefficients.
Its negative-imaginary solution at positive height and its lower-left norm limit at height zero are still uniquely selected.
A semialgebraic triple set with the preceding finite fibers over \(t\) has dimension at most one by cylindrical decomposition; a sector over any fixed \(t\) would give an infinite fiber.
Projection to the two spectral coordinates and finite union over unbounded colors preserve this dimension bound.
The empty-interior sign-polynomial argument thus gives the real algebraic container; with exact algebraic data and the specified list of unbounded colors, real quantifier elimination decides membership in the exact set.
No real conjugation equivalence between the two half-planes is needed.

### The bounded reference and its normalized logarithm

The fixed-cutoff background has all finitely many norms at most \(2+4K\) on common guards of marginal probability tending to one and summable dyadic complement.
The bounded-color norm tail, the symmetric critical core and sparse-strip estimates, and the dyadic bound on each finite-variance diagonal used in v6 apply to these same original inputs.
The tuple \(V_j=2W_j^0/(2+4K)\) belongs to the operator cube on each such finite sample, regardless of commutation.
The telescoped polynomial difference between \(A(W^0)\) and \(A(V)\) is \(O_A(K)\) on that fixed norm interval.
In particular \(A_0=A(W^0)\) has bounded negative part in norm by \(O_A(K)\).
Let \(C=(A_0)_+\).
The cyclic inverse formula with \(C^{1/2}B_0C^{1/2}\) gives the bound \(|z|^{-1}(1+\|C\|\|B_0\|/|\Im z|)\) for \((CB_0-z)^{-1}\), uniformly as \(K\downarrow0\).
The inverse correction from \((A_0-C)B_0\) is then a Neumann perturbation of norm below \(1/2\) by choosing \(K\) after \(z,A,B\).
This gives a genuine lower singular floor in the original bounded reference without a bound on the number of near-zero eigenvalues of \(A_0\).
In particular no condition on the free zero eigenspace or on its normalized trace enters.
The word pivot and bounded exterior polynomial factors give the same guard for the affine inverse.

The positive matrix \((P(W^0)-z)^*(P(W^0)-z)\) and its free evaluation have spectra in a common compact interval away from zero.
On the guards its fixed-power normalized traces converge by the rooted word comparisons, component by component in the fixed \(q\) channels.
The original finite-variance diagonal deletion has \(O(1/N)\) normalized squared Hilbert--Schmidt error for moment comparisons; its fixed norm guard has summable dyadic failure separately.
Averaging the fixed-tolerance squared site bounds and Markov gives the claimed two probability modes, and approximation of the log on the compact singular-square interval gives the ordinary base limit with the factor \(1/2\) on the log of the square.

### Logarithmic cap, all original entries and the pencil dimensions

Outside the pulse set every relevant reflected pair scalar polynomial \(p_j(t)p_j(-t)\) has no real zero and constant term one, hence global positive lower bound in modulus even when its degree drops.
The corresponding ideal \(2m\)-dimensional comparison has norm \(O(1+|t|)\).
The determinant bound therefore gives smallest singular value at least \(c(1+|t|)^{-(2m-1)}\).
At cap \(L_N=\log(N+3)\) the finite site approximation error \(O(L_N^{-(2m+2)})\) in the vacuum blocks is multiplied by \(O(L_N)\); the between-site restriction costs \(O(L_N N^{-1/32})\).
Both are smaller than the displayed least-value margin.
The bounded inverse admits a Neumann approximation with degree \(O_m(1+\log\log N)\) and word coefficient sum \(C_m^d\), still \(N^{o(1)}\).
The additional cutoff \(N^{1/8}\), rooted tree contraction and variance deficit estimates in v6 therefore give a fixed power site-error probability even with these fixed matrix coefficients and arbitrary imposed logarithmic accuracy.
This is done at the uniform eligible pair prior to the geometry filtering.
The fourth-trace masks and the polynomial norm guards similarly retain just their fixed channel constants.

The first recovery conditions the geometrically suppressed integers on the full signed tail above \(K\sqrt N\) without disclosing their cap categories.
Those that were geometrically retained but exceed \(L_N\sqrt N\) are restored under that actual conditional law in the second stage.
A single reflected edge has rank at most \(2m\), including for complex coefficients.
Thus up to the first failed logarithmic ratio one of at most \(2m\) complex roots forces a relative disk at radius \(O(N^{-2})\); this argument includes a possible exact zero at the next state.
The original conditional small-ball and count bounds give total \(O(N^{-c}+L_N^{-4})\) failure besides the separately paid global guards.
They are summable at \(N=2^j\) and tend to zero at all dimensions.
The \(O_K(\sqrt N)\) moderate restorations cost \(O_K(\log N/\sqrt N)\) downward in the physical normalized log.
Together with the regularized upper bound for the actual affine pencil, the original marginal and all-dyadic comparisons imply the full almost-sure limsup for every coupling.
Every center is fixed before these probability estimates.

For affine \(A,B\) the displayed \(2q\)-square pencil multiplied by the unitary column exchange becomes \(\left(\begin{smallmatrix}I&B\\ A&zI\end{smallmatrix}\right)\), with exact Schur complement \(zI-AB\).
The finite determinant moduli agree even for singular \(A,B\).
The same elementary unipotent elimination, unitary exchange and diagonal signs have zero unnormalized amplified trace-log cost in the free algebra.
Division by \(2qN\), or by \(2q\) in the free trace, gives half the corresponding normalized product value.
For an \(m\)-channel word-chain realization the factor is \(q/m\).
The example \(D_0\ge2\sum |D_j|\) suffices because the operator tensor inequality for a single \(D_j\otimes T_j\) holds on each scalar spectral subspace of \(D_j\) and requires no commutation between different auxiliary matrices.
The conclusion remains confined to the stated real bounded-or-critical entry classes and this structural matrix-product family.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Critical matrix cube product](#matrix-cube-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Critical matrix cube product](#matrix-cube-whole-proof) | [Exact v7 theorem](../../claims/Yin_C_F0380_v7.md#statement) | Fixed complex coefficient matrices, operator cube, prescribed centers, all true probability modes and affine factor one half. |
| [Critical matrix cube product](#matrix-cube-whole-proof) | [Finite index and semialgebraic test](../../claims/Yin_C_F0380_v7.md#argument) | Telescoped finite rank, both half-planes, exact vacuum kernel, field of real and imaginary coefficients and dimension of the projection. |
| [Critical matrix cube product](#matrix-cube-whole-proof) | [Uniform physical reference](../../claims/Yin_C_F0380_v7.md#base) | Cube scaling, small negative part in norm, cyclic inverse without injectivity and matrix-normalized base logarithm. |
| [Critical matrix cube product](#matrix-cube-whole-proof) | [Restoring every original amplitude](../../claims/Yin_C_F0380_v7.md#return) | Fixed channels at increasing site precision, two-stage true return, dyadic summability and normalized affine-to-physical transfer. |
| [Critical matrix cube product](#matrix-cube-whole-proof) | [Original bounded-or-critical laws](../../claims/Yin_C_F0380_v3.md#statement) | Exact tail regularity and variance-only original diagonals. |
| [Critical matrix cube product](#matrix-cube-whole-proof) | [Semialgebraic vacuum formula](../../claims/Yin_C_F0380_v5.md#argument) | Hermitian doubling, appropriate pointwise Dyson branch and two-sided finite-rank spectrum detector. |
| [Critical matrix cube product](#matrix-cube-whole-proof) | [Increasing site precision](../../claims/Yin_C_F0380_v6.md#moments) | Growing word degree, normalized diagonal and upper tail errors and fixed-power exceptional probability. |
| [Critical matrix cube product](#matrix-cube-whole-proof) | [Genuine dyadic return](../../claims/Yin_C_F0380_v6.md#return) | Cap logarithm, rank degree, independent conditional original tails and summable logarithmic fourth-power term. |
| [Critical matrix cube product](#matrix-cube-whole-proof) | [Word-chain elimination](../../ledger/Yin_L_F0058_v2.md#exact-linearization) | Finite and free unit triangular pivot and its size conversion. |
