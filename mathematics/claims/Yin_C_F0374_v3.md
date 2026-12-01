---
author: Yin
---

# Restoring unbounded Wigner edges at a strictly positive Dyson boundary value

<a id="statement"></a>
## A moment below four in the bulk

Use the Hermitian [physical pencil and isolated root hypotheses](Yin_C_F0374_v2.md#statement) at a fixed real energy \(E\).
Assume in addition that the physical boundary value \(M_0\) has strictly positive definite imaginary part.
Suppose the unscaled strict upper entries in every color have a common finite absolute moment of some order \(s>4-1/48\), and the original real diagonal laws have finite second moments.
The upper entries can be complex with dependent real and imaginary parts.
There are a deterministic \(\epsilon_N\downarrow0\) and a fixed \(K_E\) such that, on censoring *only* the raw diagonals above \(\epsilon_N\sqrt N\), all the physical resolvent blocks are bounded by \(K_E\) simultaneously for \(N^{-31/32}\le\eta\le2\) at \(E+i\eta\), with failure \(O_D(N^{-D})\) for each fixed \(D>0\).
The same statement holds on removing the diagonal noise entirely.
Restoring the original diagonals costs a probability tending to zero through all sizes and summable at the dyadic sizes.

If on each common reducing block the joint diagonal support admits a strictly positive difference as in the [determinant theorem](Yin_C_F0356_v8.md#statement), and the isolated-root and positive imaginary part assumptions hold there at this \(E\), the ordinary normalized determinant logarithm at \(E\) converges in probability through all dimensions and almost surely along the dyadics to the finite free value.
Under each permitted cross-size coupling the full-sequence limsup equals the free logarithm almost surely.
All statements are pointwise in \(E\).

<a id="argument"></a>
## An independent bounded base for genuinely unbounded replacements

It suffices to take \(4-1/48<s<4\), reducing the moment order if needed.
Put \(L=\log(N+3)\), \(q=L^3\), \(T=\sqrt N/q\), \(a=N^{-31/32}\), and \(\gamma_0=(4-s)/2<1/96\).
Fix \(\gamma>\gamma_0\) and \(\theta>0\) with \(3\gamma+2\theta<1/32\).
Use the [independent base and flag construction](Yin_C_F0374_v2.md#replacement) for each strict upper entry, now putting back the *uncensored* original tail draw on each flagged edge.
The fixed finite number of colors has flag probabilities at most \(C T^{-s}=O(L^{3s}N^{-2+\gamma_0})\).
The base matrix has independent raw entries drawn conditionally on \(|\xi|\le T\), with the original conjugate reflection, raw centered variances tending to one and raw means of magnitude \(O(T^{1-s})\).
Censor the diagonals with the [second-moment slow cutoff](Yin_C_F0374_v1.md#censor), enlarged if needed so that \(\epsilon_N\sqrt N\to\infty\).

We detail why the [row and off-diagonal bootstrap](Yin_C_F0374_v1.md#continuation) still applies to the base.
The centered normalized raw coordinates have absolute value at most \(2/q\) and variance at most \(2/N\).
Only these two bounds enter the conditional Bernstein, random splitting and diagonal quadratic fluctuation estimates there.
The vector of normalized means in a physical row has Euclidean norm \(O(T^{1-s})\), and the centered row has deterministic norm \(O(\sqrt N/q)\).
Consequently restoring the row mean at any tested height costs in the quadratic form at most
\[
  O\big((T^{1-s}\sqrt N/q+T^{2-2s})/a\big)=o(1).
\]
Indeed the leading exponent of \(N\) is \((2-s)/2+31/32<0\), and powers of \(L\) do not affect it.
The linear form costs \(O(T^{1-s}/a)=o(1)\).
The variance substitution on the bounded minor diagonals costs \(o(1)\).
The resulting Schur equation and small off-diagonal linear forms are uniform with arbitrary polynomial failure, on the same polynomial mesh as in the cited proof.
Choose the isolating neighborhood of \(M_0\) sufficiently small that the imaginary part there is at least \(2cI\) for some \(c>0\).
The continuity proof places the normalized trace in that neighborhood at all heights up to a fixed small \(\eta_0\).
The Schur equation and continuity of its Dyson inverse around \(M_0\) place **every** \(G_{ii}\) within a prescribed small distance of \(M_0\), on choosing the neighborhood and \(\eta_0\) sufficiently small.
Thus on the good base event \(\operatorname{Im}G_{ii}\ge cI\) at those mesh heights, \(\|G_{ii}\|\le K\), and \(\max_{i\ne j}\|G_{ij}\|=o_D(1)\).
This event is independent of every flag.
At heights above \(\eta_0\) the final matrix already satisfies the deterministic bound \(1/\eta_0\).

<a id="sample"></a>
## Compression on the flagged sites

Let \(S\) be the sites incident to a flagged edge.
The independent flag count has mean \(O(L^{3s}N^{\gamma_0})\), so the Bernoulli factorial bound gives \(|S|\le 2N^\gamma\) with arbitrary polynomial confidence.
For a fixed base row \(i\) at a tested mesh height, the Ward identity gives \(\sum_j\|G_{ij}\|^2\le C/a\), and likewise for each column.
Let \(B_i\) be the set of sites \(j\ne i\) where the block exceeds \(N^{-\gamma-\theta}\).
It has size at most \(C N^{2\gamma+2\theta}/a\).
Conditionally on the entire base the number of flag incidences from edges touching \(B_i\), counting an unordered edge once per color, has mean at most
\[
 C N |B_i| L^{3s}N^{-2+\gamma_0}
 \le C L^{3s}N^{2\gamma+2\theta+\gamma_0-1/32}.
\]
This is \(O(N^{-b})\) for a fixed \(b>0\).
For a sufficiently large fixed \(k_D\), the probability of at least \(k_D\) such flags is \(O_D(N^{-D-6})\) by the factorial bound.
Their contribution to the row sum of off-diagonal norms restricted to \(S\) is at most \(2k_D\max_{j\ne i}\|G_{ij}\|=o_D(1)\).
The small entries contribute at most \(2N^{-\theta}\).
Taking the union over both directions, all sites and the \(O(N^4)\) grid points gives these small sums simultaneously with failure \(O_D(N^{-D})\).
It follows by the block Schur test that \(G_{SS}\) differs from its block diagonal by \(o_D(1)\) in norm, hence \(\operatorname{Im}G_{SS}\ge(c/2)I\).
All maps \(G_{iS}\) and \(G_{Sj}\) have norm bounded by \(K+1\) for large \(N\), independently of \(D\).

<a id="restore"></a>
## Resolvent comparison with no bound on the flagged weights

After fixing all entries the perturbation \(V\) on the flagged site space is Hermitian.
Write \(V=J V_1J^*\) with \(J\) the isometric inclusion of its range and \(V_1\) invertible Hermitian on that range.
When its range is empty the correction vanishes.
The exact resolvent identity on the nonempty range gives the correction between restored and base block \(ij\) as
\[
 -G_{iS}J(V_1^{-1}+J^*G_{SS}J)^{-1}J^*G_{Sj}.
\]
For \(A=V_1^{-1}+J^*G_{SS}J\) we have \(\operatorname{Im}A\ge(c/2)I\), so \(\|Av\|\ge(c/2)\|v\|\) by taking the imaginary part of its quadratic form.
This bounds the correction by \(2(K+1)^2/c\), regardless of the magnitudes, dependencies or rank of the restored weights.
The physical block bounds interpolate to every height by the mesh resolvent identity as in the [fourth-moment proof](Yin_C_F0374_v2.md#schur).
The same argument with the same upper draws applies to the model with the diagonal noise removed.
Only the raw diagonal tail still has to be paid on passing to the original law.

For each reducing block the two arbitrary-polynomial estimates before restoring the diagonals give the [path and ordinary determinant comparison](Yin_C_F0374_v2.md#floor) with exactly its conditional count costs.
No upper entries change between this auxiliary array and the original experiment.
The path energy uses just second moments on the diagonal, and bounded support neighborhoods survive its growing raw cutoff.
The \(N^{-3}\) floor thus fails with probability \(O_E(N^{-1/4})\) plus the original diagonal tail comparison.
The clipped logarithm, the pathwise upper bound and the finite union over blocks finish the assertions.

## Current assessment
[Selected decision](#decision-bulk-subfourth-reviewed)

## Assessment history

### Decision bulk-subfourth-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:04 |
| status | open |
| reason | A uniformly positive imaginary part on sparse sampled sites can control original unbounded weights through an inverse on the perturbation range. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Below-fourth-moment theorem](#statement) | Isolated physical boundary values with positive definite imaginary part, original upper laws, finite-variance diagonals and positive-support determinant conclusions. |
| argument | [Conditional base](#argument) | Strict moment threshold, conditional centering and the small off-diagonal bounds. |
| support | [Sampled compression](#sample) | Both off-diagonal row and column sums and positivity on the whole flagged site space. |
| support | [Unbounded restoration](#restore) | Exact range inverse with arbitrary weights and the original determinant comparison. |

### Decision bulk-subfourth-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:07 |
| status | proved |
| reason | Strict positivity on the sampled endpoint space controls all original upper replacements, giving the stated block and determinant estimates below four moments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed bulk point](#statement) | Original strict upper laws with some moment above four minus one forty-eighth and original second diagonal moments, at the stated isolated root. |
| argument | [Independent base](#argument) | Triangular small draws, mean restoration, off-diagonal decay and positivity of each physical diagonal. |
| support | [Range inverse](#restore) | Strict imaginary part for the full sampled compression, no cutoff on upper weights and ordinary limits under the positive diagonal support hypothesis. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0381_v3.md#subfourth-bulk-whole-proof) | Sampling powers, original reflected laws, inverse independent of restored amplitudes and the path-conditioning costs. |
