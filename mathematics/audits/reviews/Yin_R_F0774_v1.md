---
author: Yin
---

# Independent review of the conditional column estimate with an adaptive contraction

## Finding

On 2026-12-27T14:56 UTC an isolated agent for Yin reviewed the complete statement and argument of [F0770 v1](../../claims/Yin_C_F0770_v1.md#statement), identified by its [candidate decision](../../claims/Yin_C_F0770_v1.md#decision-adaptive-contraction-candidate) of 2026-12-27T14:52 UTC.
The reviewer had no part in development and received the fixed candidate, its dependency and Task scope, and the applicable rules.
The inspection included the linked concentration inequality and the counting inputs.
No prior findings, development discussion or author defense were supplied or used.

**Verdict.** The conditional estimate (80) and the complementary restoration in (85) are proved at their stated scopes.
I found no mathematical gap requiring a further argument.
There is a minor attribution issue concerning equality signs, explained below.
The fixed data include the positive lower bound \(\alpha\) in (2) of F0764 v1 and the bound on the number of letters.
In particular the small radius may depend on \(\alpha\).
This finding concerns a conditional estimate within Axis B and gives no conclusion on completion of that Task.

### The sample and the choice of directions

Fix the prescribed data, including the coefficient spaces, the offsets, the translation space and the polynomial formulas for \(U\).
A pair crossing from \(F^c\) to \(F\) occurs only once in the rectangle for each letter, even when its entry is obtained by conjugation.
Its reflection supplies no extra conditioning datum.
No choice of \(K_0\), values of the matrix parameters, or global bound on a sampled norm enters this conditioning.

At a witness write \(B=K_0H^{-1}\).
Then \(BB^*=K_0UU^*K_0^*\).
Removing singular values of \(B\) above \(L\) changes each \(BHT_{pj}\) by rank at most \(C_0 n/L^2\).
By the singular value min-max principle the retained product has at least \(\beta n-C_0 n/L^2\) singular values above \(\beta\) at each selected pair.
The corresponding singular values of \(HT_{pj}\) exceed \(\beta/L\).
This comparison needs no upper bound on the other singular values of \(T_{pj}\).

The random selection of \(I\) is a deterministic existence argument at this witness.
Removing the inclusion indicator for \(i\) gives the factor \(\rho\) because \(N_i\) omits its own site.
Replacing \(N_i\) afterwards by the common larger span decreases every projected norm.
With probability at least one half this common projection loses at most half the retained rank, by the dimension bound and Markov's inequality.
Capping the singular values at one by a left contraction bounds the resulting squared Hilbert–Schmidt norm above by the sum of clipped column energies.
Thus the common projection gives a lower bound of order \(n\) per selected pair on that event.
The exclusions cost at most \(6h\) per pair and \(o(mn)\) in total for bad triples, before multiplication by \(\rho\).
Since \(m\le h\), this leaves order \(nh\) useful incidences for small \(\xi\).

For each such incidence \(P_iHT_{pj}e_i\) belongs to \(P_iHV_i\).
The sum of clipped squared coordinates in its orthonormal basis dominates its clipped squared norm.
Summing first over the bounded number of basis indices and then using the row bound \(6gh\) gives (82) with a single common index.
The rows kill \(N_i\), and \(HUU^*H=I\) gives \(\|\mathcal R U\|_{\rm HS}^2\le |I|\).
The sampling approximation is unbiased after applying \(\mathcal R U\), including when some columns have zero weight.
Its second moment bound gives (83) without any bound on the size of the new sparse coefficients.
At most \(u^2 n/(\omega t^2)\) rows can then fail the square test of half-width \(t\sqrt{h/n}\).

### Uniformity over the parameters

For fixed \(I\), basis index and sparse support, expose the unused rows.
Annihilation of the other \(V_l\)'s removes all unexposed entries from each test except its own row for every fixed parameter value.
I checked and accept [Bai, Cui and Hu, arXiv:2408.13490v2, p. 9, (4.8)](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) for these independent complex summands and arbitrary centers.
This checks the statement and its use, without a new audit of the source proof.
For an entry multiplied by \(\lambda\), the contribution at disk radius \(r\) on a good triple satisfies
\[
  \mathbb E\min(1,|\lambda\Delta|^2/r^2)
  \ \ge\ \frac{\alpha\min(1,|\lambda|^2)}{n(r^2+\gamma_n^2)}.
\]
Use the cutoff in (2) and sum over a row with even half the energy of (82).
For a disk containing the enlarged square the probability is \(O(\sqrt{t^2+n\gamma_n^2/h})\), uniformly in the center and the coefficients.

At each nonzero Gram–Schmidt step the projection removes the image under \(H\) of the span of \(N_i\) and the earlier independent generators of \(V_i\).
Invertibility of \(H\) fixes all independence choices before specialization.
With \(N\) a basis of this span, the matrix in the unnormalized test is \(Z-ZN(N^*ZN)^{-1}N^*Z\).
Its quadratic form on the next generator is strictly positive.
The two inversions have polynomial degree in \(n\) by determinants, with positive denominators.
Zero padding contributes constant tests.
Consequently (84) is affine in the matrix and sparse coordinates for fixed \(a\), and its dependence on \(a\) remains continuous even for arbitrarily large parameters.

For finitely many inequalities an arbitrarily small common additive slack realizes each weak pattern by strict signs.
After homogenization the constant-coordinate row enforces positive last coordinate.
Separation from zero characterizes strict feasibility of the signed rows.
A smallest positive dependence has a one-dimensional kernel, since a second relation permits moving to the boundary of the positive orthant with smaller support.
The rank and alternating cofactors of independent columns therefore suffice, including rank loss and zero rows.
The signs of the original minors determine those after any row sign changes.
There are at most \(\sum_{q\le D+1}\binom{M+1}{q}\binom{D+1}{q}\) minors.
At fixed \(a\) the affine region bound follows by adding one hyperplane at a time and counting the regions it cuts on that hyperplane.

After clearing a common positive denominator, weight each radical by half the degree of its squared polynomial.
Reduction of its square cannot increase weighted degree.
At one elimination the three sign tests for \(A+B\sqrt b\) at most double the degree bound and retain the zero case.
Thus the number of tests per minor is at most \(3^{D+1}\), with degree \(2^{O(D)}n^{O(1)}\) for fixed copy count.
The cited [polynomial estimate](../../claims/Yin_C_F0409_v2.md#signs) states the strict bound only.
The phrase “used there” overstates the attribution of the small-threshold step.
Take one representative per realized ternary pattern and choose a common \(\epsilon>0\) smaller than all nonzero absolute values across these finitely many representatives.
The strict signs of \(f-\epsilon,f+\epsilon\) distinguish the three signs of each \(f\), including identically zero tests.
This verifies the indicated threshold step directly with the same logarithmic cost.
In the fixed number of variables \(a\), combining both counts gives \(O(D\log(CM/D))+O_{L_1}(\log n)\).

Continuity permits selecting the first witness from an enumerated dense set with enlarged square and relaxed energy on a fixed positive fraction of rows.
The copies are independent of this witness conditional on the original data.
With fixed-witness probability at most \(1/(4L_1)\), Markov's inequality leaves at most one extra pass per tested row on average with probability at least one half.
For \(s\) tested rows, independent permutations then give at most \((2/(L_1+1))^s\) for any one pattern with at most \(2s\) passes.
Only output patterns are needed.
Choosing \(L_1\) first pays for the subset choices, including \(2^{C_0 n}\) sparse supports and the requested rate.
Then \(\omega,\xi\) make \(D/n\) small, \(t\) gives the fixed-witness bound at large sizes, and \(u\) ensures enough passing rows.
In particular this reasoning never freezes the parameters at their values on the original sample during the permutation count.

### Restoration and its limits

The prescribed spanning list applied to the leading left singular vectors of \(Z^0\) covers the discarded terms for every parameter choice.
The rank budget \(\lceil C n/L^2\rceil\) per generator can be fixed before imposing the norm bound.
For \(G_\theta=G+\theta I\), the matrices with coefficient columns \(a_\alpha=G_\theta^{-1/2}e_\alpha\) have measured norm at most one because \(G\le G_\theta\).
The exact expansion uses \(t_{\cdot p}=G_\theta^{1/2}c_p\) and costs
\[
   \sum_p\|t_{\cdot p}\|^2
   = \sum_p |KA(c_p)|_2^2+\theta\sum_p\|c_p\|^2 .
\]
This handles a singular or zero \(G\) with arbitrarily small positive allowance at the witness, without deleting raw kernel terms.
The entries of \(a_\alpha\) may themselves serve as free parameters of the bounded list.

Since \(K_0\pi=K_0\), the comparison uses \(K_0 A^0=K_0A\pi\).
The block Hilbert–Schmidt bound follows from \(\|Z'\|\le L\).
For a full signal matrix \(B\), the difference \(KB-K_0\pi B\pi=(K-K_0)B+K_0B(I-\pi)\) has rank at most \(2|F|\).
Rescaling the surviving singular threshold to one before clipping makes the allowed dimension loss depend on the rank fraction alone.
This permits choosing the exterior cutoff first and decreasing the disk radius later.

The restoration applies to the complementary intermediate sites.
The actual equation must account separately for intermediate sites in \(F\) and must supply a raw residual or its representation in \(U\).
An estimate solely on a contracted residual or a common omission for changing input norms would need additional justification.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0770_v1.md#statement) | All quantifiers, conditional data, signal count, rate and restoration scope. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0770_v1.md#argument) | Singular value transfer, selection of rows and projected basis in (81)–(82). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_F0770_v1.md#adaptive-round) | Sparse representation after applying the testing rows and error (83). |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_F0770_v1.md#adaptive-count) | Conditional copies, rational projections, affine and radical sign counts, and choice of constants. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0770_v1.md#restore) | Complementary terms in (85), Gram regularization, prescribed discarded directions, rank losses and residual limitations. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation in singular evaluation only. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0764_v1.md#separation) | Conditional experiment with the difference and bad-triple assumptions (2)–(3). |
| [Finding](#finding) | [Independent copies](../../claims/Yin_C_F0764_v1.md#rows) | Fixed-parameter concentration, relaxed witnesses, independent permutations and subset costs. |
| [Finding](#finding) | [Linear patterns](../../claims/Yin_C_F0401_v1.md#linear) | Real hyperplane bound at fixed parameters. |
| [Finding](#finding) | [Polynomial patterns](../../claims/Yin_C_F0409_v2.md#signs) | Strict polynomial estimate and its direct proof, with the equality extension verified above. |
| [Finding](#finding) | [Exterior directions](../../claims/Yin_C_F0764_v1.md#outside) | Prescribed truncation budget before imposing the norm event. |
| [Finding](#finding) | [Difference test](../../claims/Yin_C_F0419_v1.md#direction) | Concentration on the actual differences, specialized to a single complex multiplier. |
| [Finding](#finding) | [Bai, Cui and Hu, v2](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) | Statement and applicability of (4.8) only. |
