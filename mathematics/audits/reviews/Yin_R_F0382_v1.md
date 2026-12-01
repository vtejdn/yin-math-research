---
author: Yin
---

# Independent proof review of the finite-field first moment and the maximal real alternating rank

<a id="alternating-rank-whole-proof"></a>
## Finding for the original zero-diagonal sign law

Review performed on 2026-12-01T18:56 UTC for Yin.
A separately assigned reviewer outside development of this proof checked the fixed [rank theorem](../../claims/Yin_C_F0376_v1.md#statement) and its complete Fourier, counting and field-transfer argument.
The reviewer had inspected the earlier fixed parity example for this skew coefficient triple, but had no finite-field development notes, working draft, author explanations or earlier findings about the present proof.
The stated polynomial rates for failure of maximal real rank hold for both parities.
The argument controls the multiplicity at exactly zero and gives no bound on a nonzero singular value or its logarithmic contribution.

### Fourier expansion on the actual site edges

The physical-site ordering has blocks \(K_{ij}=K_{ji}=\sum_c (Z_c)_{ij} B_c\), skew within each \(3\)-square block, and zero physical diagonal.
For example \(y_i^{\mathsf T}B_1 x_j\) is minus the first component of \(x_j\times y_i\); including the reflected physical term gives the sum of the two cross products with the same sign.
The other two colors give the other coordinates, with three independent fair signs per *unordered* physical edge.
Fourier inversion of a \(3N\)-dimensional kernel equation contributes \(p^{-3N}\) with a sum over two \(3N\)-vectors.
Each nonzero coordinate of the cross-product sum contributes an absolute cosine bounded by \(e^{-c/p^2}\) since \(p\) is odd.
This derivation uses the shared reflected variable once, and requires no independence between matrix elements from the same raw site/color pair.

### Compatible families and their entropy

There are \(p^6\) site types.
With frequency threshold \(\delta N/p^6\), the nonfrequent types together account for at most \(\delta N\) sites.
Two incompatible frequent types contribute at least a constant times \((\delta N/p^6)^2\) bad unordered edges, including distinct sites of one type when it is incompatible with itself.
The threshold exceeds two uniformly in the stated growing-prime range.
This gives the \(p^{3N}\exp(-cN^2/p^{14})\) bound after normalization, even taking absolute values of every summand.

Self-compatibility over an odd prime forces \(x\times y=0\).
Each nonzero compatible type has a unique channel line and projective ratio, and the pairing of types is the product of their ratio determinant and their channel-vector cross product.
Thus when two frequent channel lines differ they have the same ratio and every further nonzero frequent type has that ratio as well.
If there is only one channel line, allowing all \(p^2\) types on it and \(p^6\) per exceptional site gives \((p^2+p+1)(N+1)e^{Nh(\delta)}p^{-(1-4\delta)N}\).
This also upper-bounds the case with no nonzero frequent type; the exponent is uniformly negative since \(p\ge3\).

Each of the \(p+1\) common-ratio families has \(p^{3N}\) configurations with all products equal to one, and intersections of distinct families consist solely of the everywhere-zero configuration.
Counting their union first therefore gives \((p+1)p^{3N}-p\), including the correction at the origin.
In the remaining two-frequent-line case each site outside the common-ratio family pairs nontrivially with all sites of at least one of the frequent lines.
The vector \(sy-tx\) remains nonzero even for the ratios with \(s=0\) or \(t=0\).
Thus the \(k\) outside sites give at least \(k\delta N/p^6\) bad edges without counting any edge twice.
Summing the outside labels, inside labels and positions gives the stated binomial bound with \(p^3\exp(-cN/p^8)\).

For \(a<1/14\), the negative \(N^{2-14a}\) exponent dominates \(N\log p\), and \(N^{1-8a}\) dominates every fixed multiple of \(\log N\).
This controls the binomial bound even after multiplication by \(p+1\) and its \(N\) factor.
The single-line bound and the normalized overlap correction are uniformly negligible as well.
Hence the error in \(p+1+o(1)\) is additive and uniform over all odd primes up to \(N^a\), including when it is used after subtracting \(p\) in odd dimension.

### Real minors, prime choice and probability

All entries of \(K_N\) are integers; a vanishing real minor stays zero on reduction modulo the chosen prime.
The alternating ranks are even both in characteristic zero and in the odd characteristic used here.
When \(N\) is even the finite-field kernel cardinality is at least one, or at least \(p^2\) on real singularity.
When \(N\) is odd it is at least \(p\) everywhere, or at least \(p^3\) on real nullity greater than one.
These two baselines give precisely the two displayed first-moment tail inequalities.
For any fixed \(\alpha<a<1/14\), the central binomial lower bound with \(M=\lfloor N^a/2\rfloor\) guarantees a prime between \(N^\alpha\) and \(N^a\): each prime contributes a power at most \(2M\), so all primes at most \(N^\alpha\) together could not give an exponential in \(M\).
The uniform additive error thus gives the exponents \(-\alpha\) and \(-3\alpha\) claimed in the two parities.
Applying the first Borel--Cantelli lemma on any subsequence with the respective summable bounds proves the asserted eventual ranks for every coupling.
Complexification and multiplication by the nonzero scalar \(i/\sqrt N\) do not change the nullity.
The free finite-log statement is consistent with the shifted semicircle calculation for the Hermitian skew coefficient example; the finite parity statement alone would not give that free value.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Alternating rank](#alternating-rank-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Alternating rank](#alternating-rank-whole-proof) | [Exact statement](../../claims/Yin_C_F0376_v1.md#statement) | Original zero-diagonal signs, \(3N\) real dimension, both rank estimates and summable subsequences. |
| [Alternating rank](#alternating-rank-whole-proof) | [Fourier argument](../../claims/Yin_C_F0376_v1.md#fourier) | Joint edge dependence, \(p^{-3N}\) normalization and nonzero-coordinate cosine decay. |
| [Alternating rank](#alternating-rank-whole-proof) | [Family counts](../../claims/Yin_C_F0376_v1.md#families) | Self-pairing, ratio/line classification, overlap, entropy, outside edges and uniform growing-prime summation. |
| [Alternating rank](#alternating-rank-whole-proof) | [Return to real rank](../../claims/Yin_C_F0376_v1.md#real) | Integer minor reductions, parity-sensitive baselines, existence of a suitable prime and Borel--Cantelli. |
| [Alternating rank](#alternating-rank-whole-proof) | [Hermitian skew example](../../claims/Yin_C_F0356_v5.md#pauli) | Coefficients, free semicircle logarithm at zero and the parity obstruction independent of site diagonals. |
