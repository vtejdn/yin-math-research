---
author: Yin
---

# Independent review of kernel dimensions at central characters in C770

## Finding

At 2026-12-16T11:44 UTC I independently reviewed for Yin the entire [C770 v1 proposal](../../claims/Yin_C_A0770_v1.md#decision-initial) at Git blob `409b73cd54cefc23c1bfbba0ae509b91db4d0952` against the [A0005 v1 contract](../../tasks/Yin_T_A0005_v1.md#contract).
I worked in a separate agent context and took no part in development.
I formed my initial findings from the fixed argument, contract, applicable rules and needed mathematical and source inputs before consulting the independent reviews of the dependencies.
I received no proposer discussion, strategy commentary, author defense or prior review verdict on C770.
The contract and supporting materials below were checked at commit `7e6fa4381dd1a0051d60825e3177473f16f68ab8`.

The argument proves all three parts, including the weighted limits and the application on the selected determinant level.
It gives equivalent tests for A0005 on the specified quotients.
C770 leaves the integrality of arbitrary twisted dimensions for the torsion-free bases in the application open, and this finding does not establish Task completion.

### From the fibers to the spectral limits

The section law gives the stated phases under Fourier transformation of the central coordinates, with Haar probability and the identity vectors constant in the fibers.
The commuting right translations make the identity vector separating, and its state is tracial since its value on a group element vanishes off the kernel and is a character on that central subgroup.
For a central multiplier \(f\), polynomial moments therefore identify the two finite complex measures on a common compact spectral interval.
The fiber spectral cuts are measurable by continuous approximation.
Their traces use the sum over all \(n\) input coordinates, including for rectangular \(L\).

For a fixed letter the sets of \(y\) giving each exponent partition \(Q\) into finitely many parts by boundedness of the integral cocycle.
The coefficients of the Laurent polynomial are translations restricted to those parts, so the operator norm estimate (4) holds at every root.
Since \(T_w=|L_w|^4+R(w)I_n\), only the finite grid can carry kernels and on it the kernel agrees with that of \(L_w\).
This proves injectivity on the cover and the lower bounds for both positive operators.
Away from the null set \(p_1(w_1)=0\), the scalar lower bound controls the negative logarithmic part.
Each factor has integrable logarithm of mean zero by the double-angle integral in C753 and rotation invariance.
The positive part is bounded, so \(\mathcal P_H(T)\ge0\) is finite and \(\mathcal P_H(A)=r\mathcal P_H(T)\).

At each grid point the angular linear coefficient of \(p_j\) is \(i\lambda_j p_j'(\lambda_j)\).
The positive definite quadratic term of \(R\) confines \(\theta/\sqrt t\) to a fixed ball, and compactness excludes the complement of the chosen neighborhoods.
Inside the limiting ellipsoid the perturbation has norm \(O(\sqrt t)\) at each fixed rescaled point, whereas the cutoff \(a_t\) is asymptotic to a positive multiple of \(t^{1/4}\).
The ratio tends to zero, which gives strong convergence to the identity on \(\ker L_\lambda\).
The bound \(\|\pi_t L_\lambda^*\|\le a_t+\|L_w-L_\lambda\|\) gives convergence to zero on the range of \(L_\lambda^*\), hence on its closure by contractivity.
This covers continuous spectrum at zero as well as a zero matrix.
Outside the ellipsoid the projection eventually vanishes, and the boundary is null.
The common vectors allow dominated convergence with bound \(n\|f\|_\infty\) on the fixed ball.
Scaling each coordinate by \(|p_i'(\lambda_i)|\) gives the weight \(b_r/J_\lambda\) after Haar normalization.
The substitution \(t\mapsto t^{1/r}\) for \(T^r\) then gives the second limit.

### The determinant and the interpolation

Since \(A\) is injective, shifting its spectrum by \(s^2\) adds no contribution from an atom formerly omitted at zero.
The nonnegative integral for \(\log(1+s^2/x)\) counts exactly \((0,t]\) in the spectral variable.
For \(s>0\), the rescaling \(t=s^2v\) and division by \(s\) give the majorant \(C/(\sqrt v(1+v))\) since \(N_A(t)/\sqrt t\) is bounded near zero and \(N_A(t)\le n\) elsewhere.
Dominated convergence gives the coefficient \(b_r W\int_0^\infty dv/(\sqrt v(1+v))=\pi b_r W\), also when \(W=0\).
Evenness gives the two-sided expansion.
For the modified scalar example factoring out two cancels \(\log 2\) in the difference and replaces \(s\) by \(s/\sqrt2\).
This gives \(1/\sqrt2\) in place of the kernel dimension one.

At a fixed character all central phases can be absorbed into complex coefficients of section letters.
The products of Lagrange polynomials select those lifts independently.
Each extra factor raised to the power \(k\) equals one on the grid and vanishes to order at least \(k\) at its designated outside point.
The four factors of \(L_w\) or \(L_w^*\) give order at least \(4k\) in the difference from the scalar term, which persists on taking the positive integer power \(r\).
Choosing \(4k\) larger than the prescribed derivative order matches all angular derivatives through that order while keeping all grid values.

### Quotients and the example

The finite central subgroup has exactly \(M\) elements, including when some or all \(l_i=1\).
Orthogonality with probability weights gives the average of the twisted kernel traces, and each derivative product \(J_\lambda\) is \(M\).
Every matrix lifts letter by letter, preserving integral coefficients when present, and the defining operations for \(T,A\) then preserve integrality.
Preimages of finite subgroups of \(Q\) have orders multiplied by \(M\), while the order of each finite subgroup of \(G\) divides the order of the preimage of its image.
These two divisibilities give \(\ell(G)=M\ell(Q)\) for finite \(\ell(Q)\).
The average proves the forward lattice implication from the twisted tests.
For the converse, adjoining zero rows allows a given test and \(I_n\) elsewhere to have the same size without changing any kernels.
The one surviving summand is divided by \(M\), proving the precise twisted lattice condition for all finite rectangular sizes.
This converse uses complex interpolation.

The embedding of \(C_h\) projects onto \(Q_h\) and contains the full cyclic kernel, so every lift of a point of \(Q_h\) lies in the embedded subgroup.
Restriction, normalization at the identity and formation of finite product sections preserve boundedness.
Torsion-freeness gives \(\ell(Q_h)=1\).
In C753 (10) the diagonal difference on this level is \((1-\zeta)I_{a n_h}\), giving the Schur complement \(-(1-\lambda)I_{a n_h}/p\).
Only \(\lambda=1\) contributes, and the normalized graph column has initial projection \(I_{a n_h}\), so its final projection has trace \(a n_h\).
The derivative for \(X^l-1\) is \(a n_h/l\) since \(\pi b_1=1\).
The closing integrality criterion concerns the single-character logarithmic coefficient for these cyclic quotients.
For direct powers the dimension is recovered with the factor \(1/(\pi b_r)\) in (3).

### Sources and prior coverage

I checked the [Luc22 trace](../literature/Luc22/Yin_U001.md#luc22-von-neumann-dimension) and [determinant conventions](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) against the left convolution convention of A0005.
Inversion of the group labels fixes the trace vector and interchanges left translation with right translation by the inverse.
The omitted-zero integral and the summed trace agree under this change.
I checked the central Fourier argument directly in C766 and compared it with [R718](Yin_R_A0718_v1.md#finding), whose qualification about the based labeling does not enter this argument.
For the circle integral and the block construction I checked [R704](Yin_R_A0704_v1.md#finding) and [R705](Yin_R_A0705_v1.md#finding).
I reused [R708](Yin_R_A0708_v1.md#finding) for the infinite central kernel, torsion-free hyperbolic quotient and bounded section, and [R717](Yin_R_A0717_v1.md#finding) for the embedding, restricted factorization and negative logarithm.
Their bindings cover the cited sections of C753, C756 and C765, whose initial proposals match the reviewed blobs on restoring the initial selectors and omitting the subsequent assessment decisions.
The [Neumann–Reeves source check](../literature/NR97/readme.md#yin) and R708 cover arXiv v1, Theorem 3.1, pp. 6–7, on the ambient word-hyperbolic base with trivial action on \(\mathbb Z\).
I accept the established external inputs at their recorded scopes without a new audit of their original proofs.
I found no unresolved source issue for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0770_v1.md#statement) | All hypotheses and conclusions of parts 1–3 for arbitrary finite rectangular sizes and the single-character specialization. |
| [Finding](#finding) | [Spectral projections](../../claims/Yin_C_A0770_v1.md#spectral-projections-near-a-specified-character) | Positivity, kernels, logarithmic bounds, strong limits, weights and both spectral asymptotics. |
| [Finding](#finding) | [Logarithmic determinant](../../claims/Yin_C_A0770_v1.md#the-logarithmic-determinant-at-zero) | Integral identity, domination, coefficient and modified Gram example. |
| [Finding](#finding) | [Independent tests](../../claims/Yin_C_A0770_v1.md#independent-tests-and-prescribed-derivatives) | Twisted lifts, interpolation and simultaneous angular derivative matching. |
| [Finding](#finding) | [Finite central kernel](../../claims/Yin_C_A0770_v1.md#the-quotient-by-powers-of-the-central-generators) | Fourier weights, integral lifts, subgroup orders and both directions of the denominator test. |
| [Finding](#finding) | [Determinant level](../../claims/Yin_C_A0770_v1.md#scope-on-the-determinant-level) | Restricted and product sections, Schur complement, graph projection and single-character tests. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#the-hilbert-spaces-and-the-rank-near-the-trivial-character) | Twisted translations, trace vectors, norm continuity and central Fourier decomposition. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Circle integral, block matrix (10) and summed determinant calculation. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Infinite cyclic kernel, quotient and bounded section used on restriction. |
| [Finding](#finding) | [C765](../../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) | Embedding over the torsion-free factor, central generator and integral matrix with the indicated sizes. |
| [Finding](#finding) | [Luc22 trace](../literature/Luc22/Yin_U001.md#luc22-von-neumann-dimension) | Summed trace, side convention and dimension of a kernel projection. |
| [Finding](#finding) | [Luc22 determinant](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Positive spectral variable and removal of the atom at zero. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Trace, denominator and quantifiers on the indicated quotient class only. |
