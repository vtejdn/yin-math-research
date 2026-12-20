---
author: Yin
---

# Almost unitary identification under tightness of the irreducible dimensions

## Finding

At 2026-12-20T15:06 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0970_v1.md#statement) and [argument](../../claims/Yin_C_A0970_v1.md#argument) in the working version registered at 2026-12-20T15:03 UTC.
I had no role in proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the human requirements, with the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed the finding without proposer discussions, defenses or prior reviews of this claim.
I checked the cited results at their uses and the underlying arguments relevant to these finite lists.

**Mathematical finding.**
The three conditions are equivalent under (1), and the perturbation statements hold in both directions.
I found no missing mathematical premise.
This is a finite matrix comparison under a dimension hypothesis and supplies no completion finding for the Task.

### Decomposition and the two uniform tests

An invariant subspace for the star algebra reduces every generator because its adjoint preserves that subspace.
Each nonzero irreducible restriction generates the full matrix algebra by Burnside's theorem.
On a copy of size \(d\), multiplying the normalized block trace by \(d/n_j\) gives the ordinary trace divided by \(n_j\), also after summing the pencil diagonal.
Thus C968 applies with precisely (1) and the enlarged alphabet.
Its alternating selectors distinguish each fixed dimension up to a cutoff, and taking \(H=n_j\) gives decomposition-independent weights at an individual index.
Only fixed cutoffs are needed in the asymptotic comparison, where the image projection bounds the uncontrolled tail and the determinant quotient bounds the reverse test at each pencil size.

For \(3\Rightarrow1\), C958 bounds the pencil defect rank by the sum of the \(2g\) individual defect ranks times the corresponding coefficient ranks.
These ranks of coefficients are bounded at fixed shape.
The graph intersection therefore loses \(o(n_j)\) dimensions uniformly, and replacing the graph transport by the corresponding unitary moves the projections by \(o(1)\) in norm.
The input corner gives exactly the trace in (2), even for unbounded sequences.

### Bounded total sizes

Words through length \(d^2\) span by stabilization.
The extra letter allows left multiplication by any generator or adjoint on that spanning family.
Traces through length \(2d^2+2\) give the entire Gram matrix of this enlarged list, so matching words respects every linear dependence.
The resulting bijection fixes the identity and intertwines left multiplication by each word, hence preserves products and the involution.
The matrix unit relations give \(\langle F_{a1}v,F_{b1}v\rangle=\delta_{ab}\) and \(F_{ab}F_{c1}v=\delta_{bc}F_{a1}v\), verifying the unitary implementation.

The squared distance to a moving trace vector is allowed at fixed complexity because conjugated traces are word traces.
Paired with zero it tests the complement of that vector by the common-zero convention.
Subtracting from the size mass gives uniform comparison of the atom masses.
If \(n_j\le M\), a nonzero discrepancy has magnitude at least \(1/M\), and only \(d\le M\) occur.
Exact matching thus holds eventually without any lower bound on distances between distinct vectors.

### Growing sizes and a common operator

Along any subsequence with \(n_j\to\infty\), diagonal extraction gives limits for every fixed size on both sides.
The constant test makes these limits equal.
For either side the missing mass after size \(H\) converges to \(1-\sum_{d\le H}w_d\), bounded by the upper limit of the original combined tail.
Hence \(\sum_d w_d=1\).

Write \(a_j,b_j\) for the two masses at a fixed size with \(w_d>0\), and \(e_j\) for the supremum of the test differences there at one fixed bound.
After trimming, the discrepancy for the two uniform lists is at most
\[
             \frac{e_j+|a_j-b_j|}{\min(a_j,b_j)}\longrightarrow0 .
\]
Indeed each deleted test value lies in \([0,1]\), and the denominator equals \(dN_j/n_j\to w_d>0\).
Thus \(N_j\to\infty\).
C969 selects one basis per position for every fixed degree, including moving coefficients and conjugates.
The \(gd^2\) diagonal entry matrices together with their adjoints form commuting normal tuples.
C961 applied once to this enlarged list gives a single \(T_j\) for the size, including the conjugate equations.

In particular the adjoint defect is exactly
\[
   \sum_{a,b}(A_{j,i,ab}^*T_j-T_j B_{j,i,ab}^*)\otimes E_{ba}.
\]
Each summand has the rank of its first factor.
For either alphabet the relative rank on the amplified part is bounded by \(d\) times the maximum relative entry defect, which vanishes for this fixed \(d\).
Tensoring with \(I_d\) preserves the distance to the chosen unitary.

At fixed \(H\) the finitely many retained parts have vanishing maximal norm error and vanishing total relative rank error.
The two complements have the same dimension, including all trimmed positions and sizes of zero limiting mass.
Any unitary between them costs at most their dimension in rank per coordinate.
Independent unitary changes of the two bases preserve both errors.
Taking the upper limit of the infimum of their sum and then increasing \(H\) gives zero.
A subsequence bounded away from zero would contain a bounded-size subsequence or one tending to infinity, both excluded.
Approximation within \(1/j\) therefore suffices on the full sequence.

### Transport

Multiplication by \(S_j\) preserves rank, so the displayed transport identity bounds either perturbation rank by the other plus the original defect rank.
Simultaneous similarity preserves the algebraic relations in the original letters exactly.
Since the least singular value of \(S_j\) is at least \(1-\|S_j-U_j\|\), the inverses are uniformly bounded eventually and approach \(U_j^*\).
For bounded changed tuples the transported entries and their adjoints thus approach the corresponding unitary conjugates in norm.
Telescoping gives the norm comparison at each fixed matrix size and the normalized trace comparison by the norm bound.
No exact preservation of adjoints is used.

### Sources and limits

I checked [CKMYZ26, arXiv v2, p. 43](../../literature/pdf/CKMYZ26--arxiv-v2.pdf#page=43), Lemma 5.3, directly.
Its hypotheses hold over the algebraically closed field \(\mathbb C\) on each nonzero finite-dimensional summand for the unital restricted algebra.
I accepted that theorem at statement and applicability depth and used the recorded [Procesi theorem](../literature/Pro76/readme.md#yin) for the invariant polynomials in C969.
I did not audit the original proofs of these external theorems.

The bounded-size argument is a finite irreducible case of the unitary similarity criterion usually associated with Specht and Wiegmann.
The precise bibliographic attribution of that connection remains to be checked outside the supplied references.
The Gram argument itself supplies the required length bound and the entire implication independently of that attribution.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0970_v1.md#statement) | Tight dimension weights, the three uniform comparisons with adjoints, and transport of changes in the original letters in both directions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0970_v1.md#argument) | Whole proof including bounded and unbounded size subsequences, trimming, one basis choice per copy, simultaneous amplification, infimum argument and bounded transport. |
| [Finding](#finding) | [CKMYZ26](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3 in arXiv v2 at p. 43 for irreducible unital complex algebras. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#an-almost-unitary-comparison) | Uniform graph comparison on all original and adjoint coordinates. |
| [Finding](#finding) | [C968](../../claims/Yin_C_A0968_v1.md#decision-reviewed-trace-polynomials) | Dimension selectors, normalized traces, both tests with a tight tail, common zeros and bounded quotients. |
| [Finding](#finding) | [C969](../../claims/Yin_C_A0969_v1.md#entry-lists-at-fixed-block-size) | Selection on equal growing empirical lists at each fixed size for all degrees and conjugate coordinates. |
| [Finding](#finding) | [C961](../../claims/Yin_C_A0961_v1.md#decision-reviewed-normal-classification) | From the two-polynomial test to one almost unitary similarity for the enlarged diagonal list. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Relative inverse systems and graph projections in finite matrices used by C958 and C968. |
| [Finding](#finding) | [Pro76](../literature/Pro76/readme.md#yin) | Theorem 1.3 for conjugation invariants of the independent formal matrices in C969. |
| [Finding](#finding) | [C959](../../claims/Yin_C_A0959_v1.md#argument) | Sign patterns for C969 and the uniform permutation for C961. |
| [Finding](#finding) | [C960](../../claims/Yin_C_A0960_v1.md#argument) | Weighted interpolation on the common retained subspaces of C961. |
| [Finding](#finding) | [C962](../../claims/Yin_C_A0962_v1.md#balancing-all-pencils) | Signed average bound with unit summand bound in C969. |
