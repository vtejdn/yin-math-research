---
author: Yin
---

# Independent review of the inverse examples with isolated edges and stars

## Finding

At 2026-12-15T22:17 UTC I independently checked the entire [F0462 v1 candidate dated 2026-12-15T22:11 UTC](../../claims/Yin_C_F0462_v1.md#decision-stars-candidate) for Yin.
I worked in an isolated Codex context outside proof development, without strategy notes, development dialogue or proposer defenses.
I formed my findings from the candidate, applicable Task and rules and necessary mathematical inputs before consulting the reviews of those inputs.

The proof establishes the stated counterexamples.
For each prescribed pair \((a_n,f)\) one pair of array laws works for both denominators.
The lower bounds in (1) hold on a common event for all the indicated inverse choices and exponents.
Weak and centered convergence hold for each admissible measurable rule under each coupling across sizes.
This review covers an intermediate result for F0012 and leaves Task completion open.

### Free targets and entry laws

The semicircle law has no atom at either shift, has positive density near zero and stays at least one unit from \(3\).
The logarithm at zero is integrable.
Substitution of \(cI\) for the second letter makes the denominator singular.
Normality would force the real and imaginary parts to commute in the affiliated algebra, so \(s_1\) would commute with the bounded inverse \(b\) of one plus the imaginary part.
Freeness gives \(\tau(s_1 b s_1 b)=\tau(b)^2\) and \(\tau(s_1^2 b^2)=\tau(b^2)\).
The squared \(L^2(\tau)\) norm of the commutator is twice the variance of \(b\), which is positive since \(b\) is a nonconstant function on the semicircle support.

For \(Q=c-s_2\), the upper triangular two-block pencil with both pivots \(Q\) and superdiagonal \(-1\) has inverse corner \(Q^{-2}\).
Schur subtraction with row \((-i,0)\), column \((0,1)^T\) and direct term \(s_1\) gives precisely the free output.
This pencil has the same invertibility and bounded inverse classification as \(Q\).
Applying F0394 on even sizes with independent fixed real sign laws and zero diagonals suffices to obtain the free log moments.
For \(c=3\) the output has norm at most three and hence compact Brown support.
Finite regularization in the claim acts on \(Q_c(V)\) itself.

Increasing gaps between the \(R_j\) give decreasing positive slopes.
On each segment the minimum in the envelope is at least the left endpoint height, and \(g\) rises by one.
Consequently \(L\to\infty\), \(L=O(1+\log\log n)\) and \(k^2=o(\log L)\), without monotonicity of \(a_n\).
The same envelope in terms of \(1/\lambda\) gives \(\lambda\sqrt k\to0\), so the two positive edge magnitudes are distinct eventually.
We have \(q=o(1)\), \(\lambda^2+du^2=1\) and vanishing normalized upper bounds in both colors.
Signs give centering, the raw diagonal variances are at most \(n^{-7}/3\), and both (L-off) and (D-trunc) follow.

### Conditioning and inverse tests

At a fixed size it suffices to condition on the other independent entries of \(V\).
There is no conditioning on other sizes or on the regularization choice.
Writing \(a\) for the off-diagonal column of \(A\) and \(G^{(j)}\) for the deleted resolvent gives \(w=-c+i\epsilon+a^*G^{(j)}a\).
Its imaginary part is at least \(\epsilon\), and the conditional density of \(v\) is bounded by \(n^4/2\).
The integral of \(\operatorname{Im}(v-w)^{-1}\) is \(\pi\) by the real arctangent integral.
Summing over the \(n\) sites and using a contribution of at least \(1/(2\epsilon)\) from any eigenvalue in \([-\epsilon,\epsilon]\) gives the stated probability bound.
It excludes a zero singular value at each size and gives a summable \(\pi n^{-3}\) bound for inverse norms exceeding \(n^8\).

Each inverse multiplier is bounded by \(1/s\) on \(s>0\).
With \(\nu_n\) the singular probability of \(A\), the second test of F0461 therefore satisfies eventually
\[
 \frac{b_n}{\log n}\le \frac{\log^+(1/\epsilon)}{\log n}
                      +8\nu_n([0,\epsilon]).
\]
F0397 bounds the limsup of the last mass by the corresponding free mass, which tends to zero.
The diagonal test vanishes identically.
The positive parameters tend to zero along all sizes where used.
The joint data for selecting the inverse must remain independent of the strict uppers of \(W\) at that size, as required by F0461.
Thus its weak, mean and centered conclusions apply to the scalar deformation \(i(I')^*I'\).

### Component counts and transfer

For the isolated edge the two endpoints exclude \(2(n-2)\) other edges.
For the star the center is unique eventually, and one must exclude all edges to the complement and all pairs of leaves.
This gives exactly the two expectations displayed in the claim.
The binomial and edge factors for the star, apart from the center count, are at least \((d/(2k))^k\), and the absent edges cost at most \(O(k^2)\) in the negative logarithm.
For the edge this latter cost is \(O(k)\).
Hence both means divided by \(n/\sqrt L\) tend to infinity.

With the past fixed, average over identical future edges for each possible value of the next edge.
Only the components containing its two endpoints can change, so these conditional averages have range at most two.
The squared difference from the zero-edge average vanishes on the zero-edge event of probability \(1-q\) and is at most four otherwise.
This gives the variance bound \(4q\) and absolute increment bound two.
The conditional exponential estimate over \(\binom n2\) steps yields a lower-tail exponent at most
\[
      -tn/\sqrt L+4n(d+1)t^2=-3n/(64(d+1)L).
\]
This gives summable failures since \((d+1)L=o(\sqrt n)\).
Both counts therefore reach the required thresholds eventually under every coupling.

The signed star on the center and normalized signed leaf vector has off-diagonal coefficient \(u\sqrt k\).
Its positive eigenvalue and the positive eigenvalue of each isolated edge give the required multiplicities before diagonal perturbation.
The ordered eigenvalue displacement is at most \(n^{-4}=o(\lambda)\).
On the resulting interval, \(s>\lambda^2\) eventually and \(s/(s^2+t_n)\ge(\lambda/2)/(5\lambda^2)\).
Thus at least \(M_c\) eigenvalues of \(H\) are at least \(1/(100\lambda^2)\) for every allowed inverse.

In a complex Schur basis for \(W+iH\) the imaginary diagonal equals the diagonal of \(H\) in that basis.
Its entries are nonnegative, and the squared moduli of the entries of the unitary change of basis to an eigenbasis of \(H\) have row and column sums one.
Concavity applied in each row and summation over columns give the lower bound \(\sqrt L\) for the empirical \(g\)-average.
The double logarithm grows more slowly than every positive power of \(\log t\), so the same event gives (1) for all stated powers and for the prescribed \(f\).
For \(c=0\) comparison with a finite \(f\)-integral retains the qualification in the claim.
The first log moment forces \(r_n\to+\infty\) because the target moment is finite.
On any disk of area \(A_D>0\), the ordinary error norm is at least \(A_D^{1/p}|r_n|\) minus the centered error norm.
This gives the claimed divergence, also in probability, and Fatou's lemma applies to each positive power of every nonnegative divergent quantity.

### Sources and scope

I checked the applied interfaces against the earlier findings on [singular comparison](Yin_R_F0401_v1.md#finding), [array limits with an additive color](Yin_R_F0465_v1.md#finding), [affine realization](Yin_R_F0431_v1.md#finding) and [fixed-law log powers](Yin_R_F0398_v3.md#finding).
I used these results at their stated scopes without repeating the earlier proof chains.
For the finite matrix steps I checked [Mec19, Theorem 2.16, pp. 15–16](../../literature/pdf/Mec19.pdf#page=15) for complex triangularization, [Corollary 3.7, p. 23](../../literature/pdf/Mec19.pdf#page=23) for Hermitian perturbations and [Theorem 3.18, p. 29](../../literature/pdf/Mec19.pdf#page=29) for the diagonal weights.
The diagonal integration is rank-one spectral averaging as in [Combes, Germinet and Klein, CGK09, arXiv:0804.3202v3, Appendix A, pp. 12–13, (A.1)–(A.2) and (A.10)](https://arxiv.org/pdf/0804.3202v3#page=12), with the coordinate unit vector, the remaining selfadjoint matrix fixed and spectral parameter \(i\epsilon\).
The claim derives this estimate directly.
These checks cover the indicated passages and applicability, without a full source audit.
I found no outstanding mathematical or source issue in the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0462_v1.md#statement) | All hypotheses and conclusions, including common laws, choices, quantifiers, modes and target moments. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_F0462_v1.md#proof) | Free domains, nonnormality, concave envelope, parameters and entry distributions. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_F0462_v1.md#inverse) | Conditional averaging, summability, both logarithmic tests and convergence hypotheses. |
| [Finding](#finding) | [Components](../../claims/Yin_C_F0462_v1.md#components) | Expected counts, martingale tails, simultaneous multiplicities and bounds for every allowed inverse. |
| [Finding](#finding) | [Divergence](../../claims/Yin_C_F0462_v1.md#divergence) | Schur diagonal, concavity, all tests, ordinary disk norms and positive moments. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, raw normalization, Lindeberg and diagonal tests. |
| [Finding](#finding) | [Denominator regimes](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Classification under R2 and R3, including singular scalar substitutions. |
| [Finding](#finding) | [Independent additive color](../../claims/Yin_C_F0461_v1.md#statement) | Scalar deformation, inverse choices, switching, joint independence and both growth tests. |
| [Finding](#finding) | [Centered convergence](../../claims/Yin_C_F0461_v1.md#limits) | Almost-sure weak limits, mean measures, centering constant and centered disk norm moments. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0394_v3.md#statement) | Free log powers under an auxiliary fixed-law realization only. |
| [Finding](#finding) | [Bidiagonal realization](../../claims/Yin_C_F0427_v1.md#realization) | Affine realization of the exact inverse square with an additive term. |
| [Finding](#finding) | [Polynomial singular comparison](../../claims/Yin_C_F0397_v1.md#weak) | Almost-sure singular limits for the two fixed affine denominators under arbitrary cross-size couplings. |
