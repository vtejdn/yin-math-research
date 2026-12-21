---
author: Yin
---

# Graph limits and the derivative of a vanishing rational expression

## Finding

At 2026-12-21T12:28 UTC I found that the [argument of C1083 v1](../../claims/Yin_C_A1083_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1083_v1.md#statement) at the indicated scales.
I read (6) under the local algebraic hypotheses of the preceding sentence, with an eventually positive spectral threshold \(s(t)\) as in C1080.
At \(k=1\) the first order hypotheses alone suffice for (4), (5) and the identification of the finite positive mass with the rank of \(B_1\).
This finding concerns the Claim and makes no Task completion assessment.

I inspected the working file with Git blob ID `a9b4c21a050757d302faccfd7825a5f91c637c2a` for Yin in a separate agent context.
I had no role in developing or repairing the proof.
I received the fixed input, scope, human requirements and rules without proposer dialogue or defenses.
I formed my initial findings from the statement, argument and relevant mathematics of the inputs before consulting assessment tables and previous reviews.

### Graphs and approximation

Every weak cluster point of the projected pair satisfies the kernel and compressed derivative equations by the norm expansion.
The correction \(\theta w\) approximates every permitted vertical displacement because \((1-Q)\mathcal H^m\) is the closure of the range of \(X_a\).
Weak lower semicontinuity and the resulting upper bound on distance force the unique nearest point and convergence of the residual norms.
This proves (1) even for a nonclosed range.
For the section of C1080 both translation actions have finite phase range for each fixed multiplier.
The terms containing differentiated right translations vanish under the two compressions, giving the asserted fiber membership.

In (11) a fixed approximation controls large tails of the original family and hence, by the sum inequality, those of every sufficiently accurate approximation.
This permits a common large cutoff before choosing the small errors in a product.
For target zero, the closed tail of an approximant at \(2\epsilon\) has upper limiting mass bounded by its open tail at \(\epsilon\) at the center, by convergence of moments.
Adding the approximation error gives convergence in measure.

For (12) the two resolvents are contractions, so the resolvent identity carries the error in the selfadjoint block matrix to a small error in measure for every graph block.
For a bounded difference \(E\) with \(n\) inputs the squared \(L^2\)-norm \(\mathrm t_t(E^*E)\) is at most \(n r^2+\|E\|^2N_E(r)\).
It bounds the squared error on any one coordinate basis vector by right translation at that same character.
This gives strong convergence without interchanging traces.
Conversely the top left block of the limiting graph is injective, so a continuous cutoff of its inverse discards arbitrarily small trace uniformly near the center.
Multiplication by the lower left block recovers the operator in the affiliated algebra.
The same cutoff for each full pivot gives (13), including when its inverse at the center is unbounded.

### The two recursions

The central normalization leaves the ideals in C1080 unchanged and \(u_t^k/\theta^k\to1\) from both sides.
The lifted inner inverse puts the residual in \(I^{j+1}\) and (14) supplies the next coefficient modulo \(I^{k+1}\).
Reduction modulo \(I^k\) gives the recursion of C1080 at index \(k-1\).
Its two rank inequalities force idempotence of the evaluated products, also for the adjoint recursion.
In (16) the discrepancy after division has order \(O_{\mathrm{meas}}(d)\), so (13) gives equality of the two evaluations.

For a square affiliated unit each initial set of columns defines an injection on the corresponding free module.
Properness of the amplified involution then gives zero kernel for each leading Gram block, hence a unit by finiteness.
The successive scalar Schur complements of C131 thus work over \(D_a\).
The complementary supports in the idempotent formula follow from the equality of the image of \(e\) and the kernel of \(1-e\) over \(U_a\).
Their positive sum has full support, giving the orthogonal projection over \(D_a\).

The graph and its complement give the two signs in (18), since \(\theta\) is real.
For (19) the recursion applied to the top row of \(\Gamma_t\) leaves order \(d^k\) before division by \(u_t^{j+1}\), with remainder of order \(d^{k+1}\) in measure.
Every term of the telescoping sum then tends to zero in measure.
The bottom row of \(1-\Gamma_t\) obeys the adjoint estimate.
Taking the adjoint of (16) and using \(p_0P=P\) and \(q_0^*Q=Q\) gives \(PW_0^*Q=B^*\).
The two column identities therefore control both complementary projections after lifting, because the graph block coefficients lie in \(D_a\) and their lifts are bounded in measure.
The resulting approximation by \(R_t\) proves (2) by (12) and (13).
The horizontal domain closure, vertical space and remaining graph recover the triple uniquely.

### Spectral conclusions

The continuous transform of the top left block sends the missing horizontal space to infinity.
The finite parameter identity needed in (4) follows from [C1074 (2)](../../claims/Yin_C_A1074_v1.md#representation-and-topology) and appears in the [opening integral in its spectral recovery proof](../../claims/Yin_C_A1074_v1.md#spectral-recovery-and-localization).
The label C1074 (4) refers to the subsequent rank limit.
The parameter \(\lambda^{-2}d^{-2k}\) acts on the squared singular value and the total trace is \(n\).

At a finite positive continuity point the limiting spectral projection of the singleton vanishes by faithfulness, giving strong convergence of the cuts.
The choice \(d_i<\delta_i^2\) puts \(\delta_i d_i^k\) strictly between the two successive scales asymptotically.
Hence C1080 gives mass \(m_k(a)\) at zero in (5).
The lower and upper bounding projections in (6) are then ordered with equal traces, forcing equality and the input recursion.
Weak convergence of projections to a projection gives strong convergence, and the graph complement gives the output recursion.
The mass on \((0,\infty)\) is the rank of \(B_k\).

The regular ring argument splits the first coordinate ideal, lifts its section and leaves a finitely generated summand in the remaining coordinates.
This justifies inner inverses at every size and hence the exclusion tests, using integral ranks over a division ring.
For \(j\alpha\ge1\), divergence at exponent \(1/j\) contradicts the finite lower limit at \(\alpha\), including equality.
Consequently \(m_j(a)=f(a)\) throughout this range.
The difference between the intermediate cut and the kernel projection has vanishing trace along the stated sequences, so the basis vector estimate applies again.
If the almost everywhere value were strictly below \(f(a)\), the one-sided estimate of C1080 would give the same contradiction.

### Differentiation and second order

Elimination over \(U_a\) identifies the kernels of the border and its adjoint with the images of \(\alpha\) and \(\beta\) respectively.
The last block of \(\beta\) is the identity, and \(\beta^*\) is injective on the range of \(Q\).
Thus the kernel equation for \(Z\) gives precisely \(y=-\beta^*B\alpha x\) over \(U_a\).
The first coordinate on this graph is injective with dense range, so the projection has trace \(n\).
The top block defect of \(X_t\alpha_t\) has rank tending to zero even after division, proving (20) for every representative.

At fixed \(l\) the bound \(\sqrt l/2\) converts (20) to convergence in measure of \((1-F_{l,t})\Pi_t\) to zero, hence to convergence in \(L^2\) by contractivity.
The mixed trace therefore tends to \(n\), giving exactly the displayed squared difference.
Taking \(l\) large after the limit in \(t\) proves (7) by the same basis vector estimate.
Uniqueness in (12) removes the choice of border.
The product rule for (11) gives both module actions and kills \(I^2\).
Surjectivity of \(\alpha\) onto the image of \(P\) and injectivity of \(\beta^*\) on the image of \(Q\) give (9).

Reduction by \(uS\) gives the indicated quotient \(I/(uS+I^2)\).
Applying \(\partial\) to \(u\widetilde b\) recovers \(b\), proving the injection and the asserted cokernel description without regularity.
For (10) the closed small singular intervals can each be made to cost less than \(2\epsilon\) in trace for the chosen multipliers.
The truncated inverses then recover the scaled matrix up to rank at most \(4\epsilon\).
For this fixed choice their norms are uniformly bounded, which suffices since the allowed rank loss was arbitrary.

### Evidence and limits

I checked the relevant arguments against [R1037](Yin_R_A1037_v1.md#finding), [R1031](Yin_R_A1031_v1.md#finding) and the [self-review of C131](Yin_R_A0165_v2.md#division-closure-criterion).
For C1080 and C1074, restoring the initial selector and omitting the later decision reproduced the reviewed Git blob IDs.
The [block constructions](../literature/MSY23/Yin_U003.md#msy23-u003) and [affiliated rank convention](../literature/MSY23/Yin_U004.md#msy23-u004) agree with the uses in C131.
For attribution I checked the matrix regularity statement in [Jaikin-Zapirain and López-Álvarez, arXiv v4](../literature/JZLA20/readme.md#arxiv-v4), §2.1, p. 6.
C1083 supplies its own splitting argument.

I checked the [338-page Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition), pp. 97–99 and 102–106, including Theorems 7.1.1 and 7.2.8 and Propositions 7.2.1, 7.2.3 and 7.2.4.
The fibers are tracial standard representations, and affiliation uses the [unitary commutation test](../literature/AP18/Yin_U003.md#polar-commutation).
Square amplifications have faithful normal normalized traces and rectangles occur as corners, with ranks measured here by summed traces.
I accept these source interfaces without a full review of their foundational proofs.
I found no unresolved mathematical or source dependency within this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1083_v1.md#statement) | First and higher graph limits, spectral data, kernel projections, exclusion tests, derivative and second order condition. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1083_v1.md#argument) | Whole argument through (20), both local alternatives, the conormal sequence and the multiplier estimate. |
| [Finding](#finding) | [C1080](../../claims/Yin_C_A1080_v1.md#decision-reviewed-central-scales) | Fibers, differentiable section, compression, localization and estimates (8)–(12), intermediate scales and power bound consequences. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Finite parameter trace identity, squared spectral variable, rank limit (4) and matrix normalization. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Block realizations and successive Gram inversions, including the extension to affiliated entries in C1083. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Spectral and polar calculus, graph dimension, affiliated operations and finite tracial amplifications. |
