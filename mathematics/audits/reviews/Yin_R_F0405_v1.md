---
author: Yin
---

# Short deletion lists and approximate kernels at a random planar level

<a id="finding"></a>
## Independent finding

At 2026-12-15T14:21 UTC an isolated Codex reviewer for Yin checked the complete [F0401 v1 candidate](../../claims/Yin_C_F0401_v1.md#statement) dated 2026-12-15T14:16, including the strengthened relative error in (5).
The reviewer took no part in proof development and formed initial findings from the candidate, the Task scope, the rules and the necessary mathematical inputs without proposer discussion, author defenses or prior verdicts.
After those findings the reviewer consulted existing reviews of the inputs and received the proposed extension of (5) and its estimate for (11).
The reviewer checked the revised text and its affected interfaces before this finding.

**Mathematical finding.**
The argument proves (2) in both stated probability modes and the exclusion in (3) for \(M\) and \(M^{\mathsf T}\).
The exclusion of (5) holds for each deterministic sequence of diagonal phases satisfying (4) and each pair of deterministic sequences \(r_n=o(n)\) and \(\delta_n\ge0\) with \(\delta_n\to0\).
The level is uniform on the fixed disk and independent of the arrays.
In (2) the smallest singular value remains excluded.
The estimates give neither an almost-sure conclusion nor a prescribed-level exclusion.
This is an intermediate result for [Axis A of F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), with no Task completion assessment.

### Short lists and planar averages

The [array hypotheses](../../tasks/Yin_T_F0013_v2.md#input-model) give a second moment of \(1/n\) for either directed off-diagonal entry by centering and the coefficient normalization.
Distinct unordered pairs are independent within each size.
Any subsequence admits a further subsequence with almost-sure convergence in (1).
Filling missing sizes with normalized independent signs and zero diagonal preserves the hypotheses of F0398.
Its positive log estimate uses the [half-power bound](../../claims/Yin_C_F0393_v1.md#paths) only on the zero-diagonal inputs.
The scalar negative log and its square have finite area integrals uniformly in the center, so both estimates in (6) hold with normalized area.

For \(d=\lfloor j/2\rfloor\), the left and right dimensions at every step are at least \(j-d+1\) and \(j-d\) respectively, including \(j=2\).
Either compression alternative would give at least \(j/4\) compressed singular values at the stated cutoff, contradicting (7).
The visibility threshold applies since \(t/\log n\to\infty\) for each fixed fraction.
Zeroing the current coordinate on the right makes restriction isometric.
Projection at cutoff \(e^{-t/2}\) loses at most \(e^{-t/2}\) in norm, so visible coordinates still have size at least \(e^{-t/10}/2\) on projected witnesses.
On the left, division by the current coordinate bounds the projected row norm by \(2e^{-2t/5}\).

For each fixed list the projection and its diagonal count are known before either direction of a restored edge is exposed.
The relative radius \(4e^{-3t/10}\) in F0398 (7) gives a uniform \(o(1)\) conditional bound for each step.
The original singular spaces and the common compression enter only in forcing at least \((\theta n/3)^d\) successful lists.
Dividing the expected count over at most \(n^d\) lists by this lower bound gives \(p_n^d\) with \(p_n\to0\).
On the truncated event the relevant dyadic levels lie in \([\epsilon n/(2j^2),Bn/j]\), so their number costs only \(O_{B,\epsilon}(1+\log j)\).
The resulting sum of probabilities is \(O_{B,\epsilon}(p_n)\).
Each compressed index \(\lceil j/4\rceil\) occurs at most four times, giving the factor \(8/\alpha\) independently of \(\theta\).

For each realization the same space works for the entire disk, so one bounds the exceptional area using the supremum outside the integral in (6).
The measurable list counts need no conditioning on this space.
Bounded conditional probabilities allow reverse Fatou along the extracted subsequence and then the indicated limits in \(\theta,B,\epsilon\).
For the average, at tolerance \(q>0\) the integral is at most \(q+\|L_M/n\|_2\sqrt{p}\), where \(p\) is the conditional area fraction above \(q\).
The latter tends to zero in probability by its mean and the norm is tight.
The subsequence criterion gives both conclusions under (1).

### Uniform row test and small coordinates

For fixed disjoint \(A,B\) the unfrozen edges used by distinct tested rows are disjoint.
For a witness with input threshold \(s/2\), the small square is contained in a disk of radius \(2\sqrt2\delta s\), giving a relative radius \(4\sqrt2\delta\) in F0398 (6).
The relaxed thresholds permit a countable witness even at equality.
Given its selection the expected copied count is at most \(n/4\).
After the row permutations each admissible pattern has first-trial mean at most \(2n/(L+1)\).
For independent indicators of total mean \(\mu\), bounding the exponential moment by \(\exp(\mu(e^t-1))\) gives the claimed tail at \(\lambda n/3\).
There are four real hyperplanes per row and trial in at most \(2\omega n\) variables, and contraction toward zero preserves the closed tests while avoiding equality.
Taking \(L\) first and \(\omega\) second gives a bound of \(2e^{-12n}\) before unions, with only \(\delta\) and the starting size requiring \(\nu\).
This order permits the later choice of the visible fraction.

In any principal set with at least \(\omega n\) low singular values, projection trace after the restrictions is at least \(\omega n/2\).
With diagonal entries at most one, at least \(\omega n/4\) must reach \(\omega/4\).
Projection on the right leaves diagonal threshold \(\omega/16\), so the relative radius on restoration is at most \(16e^{-\zeta n/2}/\omega\).
The resulting \(o(1)^{\lfloor\omega n/4\rfloor}\) bound absorbs all principal sets.

For (3) the assertion is immediate when \(\rho\ge1\) by normalization.
Otherwise the compression alternative at \(5vn\) costs at most \(\int L_{M_U}\,dm_R/(5\alpha vn)\) in exceptional area.
The \(n^3\) off-diagonal norm bound fails with probability \(O(n^{-5})\), and (1) on the extracted paths bounds the full norm by \(e^{o(n)}\).
Deleting \(A\) costs at most \(n^3\sqrt n e^{-bn}\) in the principal residual.
The subsequent projection error \(e^{-5vn}\) preserves the visible coordinates at scale \(e^{-vn}\), while the full output on \(A\) is \(o(e^{-vn})\).
For each fixed \(A\) the space, replaced by zero if too large, is independent of the cut edges, so (8) applies simultaneously.
Conjugating the adjoint gives the ordinary transpose with unchanged coordinate magnitudes and compressed singular values.

### Phase constraint

Writing \(b_n=\mathbb E\|E\|_{\rm HS}^2/n\), at most \(n\sqrt{b_n}\) columns have variance sum above \(\sqrt{b_n}\).
Within either strict triangle the rows are independent, and the expected squared output on each permitted unit vector is at most \(\sqrt{b_n}\).
Thus the mean clipped average is \(O(b_n^{1/4}/\epsilon)\), and the uniform symmetrization error is \(O(\sqrt{b_n}/\epsilon)\).
Using threshold \(\epsilon/4\) and exceptional fraction \(\gamma/4\) separately on the four real components proves (9) without independence between triangles.

The lower bound \(s_0\ge e^{-an/4}\) follows from (3) since \(|F_0|<n/2\).
F0398 (8) at \(q=m\) gives \(u_m^2=O_R(s_0^2/m)\), so the extra \(o(n)\) sites remove \(o(s_0^2)\) mass for fixed \(\theta\).
Clip each difference \(w_i-P_{ii}y_i\) on \(I\) radially at \(\delta_n|y_i|\).
The clipped part \(v\) has norm at most \(\delta_n s\), and the remainder has norm at most \(\sqrt n e^{-an}\).
Adding \(P_I(My)_I\) to \((M^{\mathsf T}w)_I\) gives (11), with two copies of \(-zP_Iy_I\) before rearrangement.
The unrestricted \(w_F\) enters only as a coefficient vector of the displayed columns.

The uniform bound for the transposed triangles applies to the extension of \(v\) by zero, even though the vector depends on the matrix.
Outside \(\theta n/3\) sites the norm of its output on \(I\), including the diagonal, is at most \((C_\theta+1+R)\delta_n s=o(s)\).
Using (9) with \(\epsilon=\xi/4\) and dropping \(|D_i|>\xi/8\) costs at most two more sets of size \(\theta n/3\) and leaves a combined bound \(\xi s/2\) on those first two terms.
The absolute remainder after multiplication costs \(e^{-an+o(n)}=o(s)\).
Dividing by \(2|z|s\) now gives an approximation error at most \((\xi+o(1))/(2z_0)\).

Axes on \(F\cup J\) absorb arbitrary errors there.
The dimension bound is \(3|F|+|J|\), and for fixed \(F,J,A\) the spanning columns avoid all edges between \(A\) and \(I\setminus A\).
By (10) at least \(3n/(4C_\theta^2)\) coordinates on \(I\) reach \(1/(2\sqrt n)\), and an error of norm \(\tau\) loses at most \(16\tau^2 n\) at the halved threshold.
There is room to choose \(A\) leaving the required fraction on \(B\), and \(8^n\) choices fit the union bound.
After fixing \(\theta\) and the resulting row-test constant, take \(\tau\) small enough that \(C_R'\tau<\delta/8\), then choose \(\xi\) accordingly.
The residual and uniform triangle bound leave at most \(n/16\) possible large outputs against the required \(n/8\).
Finally the discarded disk has probability \((z_0/R)^2\) for \(0<z_0<R\).

### Source scope

I checked the [F0398 review](Yin_R_F0402_v1.md#finding), the [F0393 tail review](Yin_R_F0397_v1.md#power-tests) and the [Bai, Cui and Hu source audit](../literature/BCH24/Yin_U001.md#bch24-u001).
I reuse the verified interfaces of arXiv v2, Sections 4.1–4.3, in particular (4.8) and Lemmas 4.1–4.3 as adapted in F0398.
The independent directed-entry circular law is unnecessary here.
I found no unresolved source issue for these uses and did not repeat the original source proof audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0401_v1.md#statement) | Normalized fixed sum, diagonal convergence in probability, joint and averaged (2), and both versions of (3). |
| [Finding](#finding) | [Paired states](../../claims/Yin_C_F0401_v1.md#paired) | Deterministic phases and exceptional counts, vanishing relative allowance and unrestricted exceptional entries. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0401_v1.md#proof) | Entire argument from the subsequence reduction through the phase exclusion, including short lists and both planar limits. |
| [Finding](#finding) | [Independent rows](../../claims/Yin_C_F0401_v1.md#linear) | Conditional tests, permutations, pattern count, parameter order and simultaneous choices. |
| [Finding](#finding) | [Small coordinates](../../claims/Yin_C_F0401_v1.md#gaps) | All principal sets, restrictions, projections and the transpose case. |
| [Finding](#finding) | [Phase test](../../claims/Yin_C_F0401_v1.md#skew) | Erasure, uniform bounds, retained mass, two residual equations with the relative error in (11), spanning columns and contradiction. |
| [Finding](#finding) | [Scalar model](../../claims/Yin_C_F0398_v1.md#statement) | Fixed coefficients, active colors and the pathwise diagonal hypothesis on extracted subsequences. |
| [Finding](#finding) | [Row concentration](../../claims/Yin_C_F0398_v1.md#proof) | Upper log control and (6)–(7) on independent row entries or sublists. |
| [Finding](#finding) | [Exceptional set](../../claims/Yin_C_F0398_v1.md#spread) | Triangle bounds, hyperplane count and simultaneous estimate (8). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0398_v1.md#compression) | Both orientations, line and higher-dimensional alternatives and uniform exponent. |
| [Finding](#finding) | [Principal deletion](../../claims/Yin_C_F0398_v1.md#deletion) | Projection tests and reverse restoration of reflected pairs for the modified list lengths. |
| [Finding](#finding) | [Integral bounds](../../claims/Yin_C_F0398_v1.md#integral) | Whole-space squared integral and compression estimates with a space fixed across levels. |
