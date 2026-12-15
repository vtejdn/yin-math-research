---
author: Yin
---

# Independent review of parity and moments for Wigner determinants

## Parity and moments

At 2026-12-15T11:20 UTC I independently reviewed for Yin the full [F0385 v16 candidate](../../claims/Yin_C_F0385_v16.md#decision-parity-moments-candidate) dated 2026-12-15T11:15 UTC.
I worked in a separate agent context, took no part in proof development and received the fixed input and review assignment without proposer dialogue or prior findings on this argument.
I formed my mathematical findings from the candidate, the relevant [matrix](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [scalar](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) questions and the supporting mathematical inputs before consulting the source checks below.
I checked the interfaces to the earlier proved Claims at the scopes identified below, without independently repeating their proofs.

The argument establishes the fixed-law criterion and both moment conclusions, including the conditional result for arrays.
It gives no general probability limit for arrays, almost-sure limit along every eligible dimension or convergence of expected logarithms.
This review addresses the Claim alone and leaves both exploratory Tasks open.

### Fixed laws

In the [block reduction](../../claims/Yin_C_F0385_v15.md#blocks) a shrunk subspace forces a nonzero kernel at every finite size and a free kernel of positive trace.
In its absence the restriction and quotient at a tight subspace both satisfy the original dimension inequality, since a shrunk quotient would lift to a shrunk subspace.
Each terminal block has full combined image, and a block of size greater than one must have an active noise coefficient since the drift alone cannot strictly expand a line.
Deleting inactive colors on that block preserves the remaining independent fixed laws.

In size one a constant factor is nonzero.
For a nonconstant factor, a nonzero scalar \(T\) in (1) forces \(D=0\) and \(\epsilon_j=-1\) on every active color.
With zero imaginary-color diagonals this is exactly the [scalar affine exception](../../claims/Yin_C_F0186_v11.md#scalar-affine-statement), and then \(T=1\) works.
For larger blocks the centered upper covariance has trace one, so either it has rank two or the random variable lies on the line orthogonal to a null direction.
One active rank-two or oblique law suffices in the strict-block part of [v12](../../claims/Yin_C_F0385_v12.md#statement).
With only axial laws, positive diagonal variance on one active imaginary color suffices in [v13](../../claims/Yin_C_F0385_v13.md#statement).
In the remaining case centering makes every such diagonal zero almost surely, as required in [v14](../../claims/Yin_C_F0385_v14.md#statement).

For the [signed transpose operation](../../claims/Yin_C_F0385_v14.md#matrix-base), write \(C_j=\gamma_j B_j\) with \(\gamma_j=1\) or \(i\) as appropriate.
Equation (1) gives \(TC_j=\epsilon_j C_j^{\mathsf T}(-T^{\mathsf T})\) and \(TD=D^{\mathsf T}(-T^{\mathsf T})\).
Conversely the [alternating pair](../../claims/Yin_C_F0385_v14.md#forms) has \(Q=-P^{\mathsf T}\), so taking \(T=P\) and canceling \(\gamma_j\) gives (1) without complex conjugation.
The physical transpose signs now make the transformed block skew-symmetric.
Only odd \(q\) and odd \(N\) give odd total size, forcing exact vanishing on the specified supports.
The quoted limits cover every other size sequence required here, including odd \(N\) for an even alternating block.

The [weighted identities](../../claims/Yin_C_F0385_v15.md#coupling) use the same positive weights \(q/m\) in both algebras, summing to one.
Thus deviation of the sum by more than \(\delta>0\) requires such a deviation in some block, counting a singular block as a deviation from its finite target.
The finite union bound needs no independence of blocks or sizes.
An obstruction in any decomposition contradicts a finite odd-size probability limit in any other decomposition, and the odd-size error of the root determinant then equals its strictly positive free target.

### Prescribed scalar points

The [word chains](../../claims/Yin_C_F0385_v15.md#linearization) have a unit triangular auxiliary pivot and Schur complement \(P-z\) in the original order of multiplication.
The finite determinant modulus is unchanged and the free logarithm carries the same factor \(m_P\) as the finite normalized logarithm.
This gives the power \(m_P\) on the pencil root determinant even at singular evaluations and with arbitrary finite input arrays.
For nonconstant \(P\), [free finiteness](../../claims/Yin_C_F0385_v15.md#scalar) excludes a shrunk subspace.
At \(z\ne P(0)\) the constant matrix remains invertible after the two unitary basis changes.
Every diagonal block is therefore invertible, ruling out an odd skew-symmetric \(TD\).
This excludes the structural exception while allowing individual singular samples.
At \(z=P(0)\) the general criterion still applies, also for a linear polynomial with \(m_P=1\).
A constant polynomial gives the stated deterministic value, including zero.

### Moment estimate

For channel \(a\) and site \(i\), the row of each tensor summand has norm at most \(\|A_j\|\) times the norm of physical row \(i\), using norm one for the identity row.
Cauchy–Schwarz over the summands gives \(R_i\).
Orthogonalizing the rows bounds the determinant modulus by their product of norms, also when the rows are dependent since then the determinant is zero.
The \(m\) rows per site and exponent \(1/(mN)\) leave \(1/N\) per site.

Treat one complex upper entry as a single coordinate with its full distribution.
Its reflection uses the same coordinate, so it occurs at two sites, whereas a diagonal occurs at one.
Integrating one coordinate by Cauchy–Schwarz replaces each incident factor by the square root of its integrated square and introduces no new dependence on any remaining coordinate.
Induction therefore gives exactly one \(L^2\) norm per original factor.
Truncation followed by monotone convergence justifies this argument for unbounded nonnegative functions.

For \(0<r\le N\), Jensen's inequality for the power \(r/N\) gives \(\mathbb E R_i^{2r/N}\le(\mathbb E R_i^2)^{r/N}\).
The arithmetic mean of \(\mathbb E R_i^2\) over the sites is at most \(C^2(1+M)\), so the geometric mean satisfies the same bound, yielding (5).
In (4) each color with unit raw upper second moments contributes \((N-1)/N+N^{-2}\sum_i\mathbb E|\zeta_{j,ii}^{(N)}|^2\), bounded under the indicated diagonal benchmark.
Applying (5) at \(m_Pr\) for scalar polynomials requires only \(N\ge m_Pr\).
For either root determinant \(X_N\), a finite constant \(c\) and fixed \(r>p>0\), the elementary bound \(|X_N-c|^r\le 2^r(X_N^r+|c|^r)\) bounds the \(r/p\) moment of \(|X_N-c|^p\) on the resulting tail.
Uniform integrability and convergence in probability suffice even for \(p<1\).
Exponentiation is continuous at the finite logarithmic targets, and the identically zero cases need no limit argument.

### Source scope

For Hadamard's inequality I used the [existing check of Mec19, p. 58 before Theorem 6.14](Yin_R_A0530_v1.md#finding), applying the column version to the transpose.
For attribution of the row product inequality I checked [BCLM11, Section 4.2.4, p. 2208](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/IntMathResNotices-2011-Barthe-2177-216.pdf#page=32), which states Finner's theorem for projections of a product probability space.
Taking the functions there to be \(f_i^2\) and every weight to be \(1/2\) satisfies the required weight sum at each coordinate and gives precisely the bound used here.
This is secondary attribution to Fin92.
I checked the local proof directly and did not review the original proof in Fin92.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Parity and moments](#parity-and-moments) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Parity and moments](#parity-and-moments) | [Fixed laws](../../claims/Yin_C_F0385_v16.md#statement) | All fixed pencils, zero and finite free targets, parity criterion and every positive exponent in (2). |
| [Parity and moments](#parity-and-moments) | [Scalar polynomials](../../claims/Yin_C_F0385_v16.md#scalar) | All fixed polynomials and prescribed shifts, including constants and the exceptional point in (3). |
| [Parity and moments](#parity-and-moments) | [Independent arrays](../../claims/Yin_C_F0385_v16.md#array) | Conditional transfer under (4) on arbitrary sequences tending to infinity. |
| [Parity and moments](#parity-and-moments) | [Block argument](../../claims/Yin_C_F0385_v16.md#argument) | Complete classification, signed transpose, exact odd singularity, common dimensions and decomposition independence. |
| [Parity and moments](#parity-and-moments) | [Scalar transfer](../../claims/Yin_C_F0385_v16.md#transfer) | Word-chain normalizations and the invertible drift outside the constant term. |
| [Parity and moments](#parity-and-moments) | [Moment proof](../../claims/Yin_C_F0385_v16.md#moments) | Row and product bounds, (5), exponent rescaling and uniform integrability for both models. |
