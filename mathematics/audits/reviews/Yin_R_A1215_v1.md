---
author: Yin
---
# Independent review of recovery of a weight by finite corners

## Finding

At 2026-12-22T09:28 UTC I found that the [argument of C1264 v1](../../claims/Yin_C_A1264_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1264_v1.md#statement) for normal semifinite weights.
I reviewed Git blob `afc3da8df2d5a649cda2eb2606246d44fa62e9f0` for Yin as an isolated agent with no role in developing the proof.
I formed my initial findings from the statement, argument and necessary inputs before consulting assessment rows and the earlier review of C1253.
This review makes no Task completion judgment.

### Exhaustions and the reduction to a countable corner

The identity for \(u_j^{1/2}(1-e)\) uses only the left ideal property when \(e\) has finite weight.
The spectral cutoff has finite weight by \(f_j\le 2r u_j r\), and the complementary estimate makes the next deficiency arbitrarily small for a prescribed normal state.
Faithfulness of that state suffices to obtain supremum one.
The weight itself may vanish on nonzero projections.

For each fixed vector, the join of the chosen countably many operator supports fixes it since the squared norm of its component outside that join is bounded by each displayed deficiency.
If \(u_j^{1/2}\zeta_\beta=0\), the same operator kills \(\mathcal M'\zeta_\beta\).
Thus only countably many vector supports meet the chosen join nonorthogonally.
This verifies the countable component argument, including the faithfulness of the state on each component corner.
The residual blocks carry zero weight, covering also the case of the zero weight.
Every block sum satisfies (4) because each vector is fixed or killed.
The finite positive approximants in that corner give semifiniteness by the bounded sandwich approximation, so finite sums of the individual exhausting sequences give the required net.

For a witness \(x\) to failure of adjoint invariance, compression to a finite sum of blocks contracts the left cost by (4) and the left ideal estimate.
As the finite sets increase, lower semicontinuity gives \(\psi(x_Fx_F^*)\to\infty\).
The countable union retains the witness since \(p_{F_n}xp_{F_n}=p_{F_n}(pxp)p_{F_n}\) and (4) bounds those adjoint costs by \(\psi(pxp x^*p)\).
On the product of the two exhaustion index sets the compressed witness is independent of the complementary index.
Unboundedness on every tail therefore persists.

### Convergence and the converse bound

The lower semicontinuity argument proves completeness in the sum norm even when the weight seminorm has a kernel.
For fixed \(x\), right invariance makes the seminorm of \(xb\) finite on all of \(\mathcal M\), so the closed sublevel argument applies.
In the factorization for \(a_i\pm b_i\), the row and column have norm at most one and \(|b_i^*|^{1/2}v_i|b_i|^{1/2}=b_i\).
Strong* convergence gives both defect factors converging strongly to the identity.
On a cofinal set where the images of \(b_i\) have norm at least \(\delta\), the parallelogram identity leaves at most \(\|T\|^2-\delta^2\) for the squared norm of the image of \(a_i\).
Lower semicontinuity contradicts the supremum defining \(\|T\|\).
This proves (2), and the contraction bound at the identity supplies convergence of adjoints for the extension of (1).

The compressed resolvents agree with the corner inverses on the marks and converge strongly by the inverse identity.
For finite costs the summable squared vector norms control the tail uniformly under bounded left multiplication.
For an infinite cost the uniform positive lower bound for the resolvents forces divergence, even for projections of infinite weight.
Adjunction gives the right formula, and empty marks give zero.
An empty fitting with the single mark \(x\) tests precisely the squared compressed seminorm.
Taking \(h=x^*x\) tests the other squared seminorm, which dominates it.

If (5) fails, after each extension one can choose a larger finite-weight projection whose compression map has norm greater than the next integer, then extend again to make the state deficiency arbitrarily small.
Eventual boundedness on this sequence implies pointwise boundedness on the entire sequence, contradicting the closed sublevel argument on \(E\).
For \(p\le r\) of finite weight, subtracting the two compressions bounds \(\|gxp\|_\psi\) by \(2C\|x\|_E\).
The diagonal estimate adds at most \((C+\psi(e)^{1/2})\|x\|_E\).
The threshold averages approximate a positive contraction within \(1/n\), including at the upper endpoint.
Compression by the exhaustion of \(r\) then gives (6) without prior right invariance.

If \(xb\) lies outside the ideal, \(xbe\) and \(xrbr\) still belong to it, forcing \(ebr\) to have initial support \(q\) of infinite weight.
By (6) the corner at \(q\) admits an exhausting sequence of finite-weight projections, and normality allows the successive differences to be grouped as stated.
Each pair \(g_j^\pm\) splits a block of finite weight at least \(j\).
The two choices need not have equal weight.
The heavier choice and \(g_je g_j=g_j/2\) give the squared cost bound \(j/8\) because the other summands are orthogonal blocks for the compression of \(e\).
The even steps complete the blocks and the other summands exhaust the complement, yielding the contradiction for sequences.

### Joins and the trace criterion

The final support of the polar part of \((1-p)q\) is the complement of \(p\) in \(p\vee q\), while its initial support is dominated by \(q\).
Adjoint invariance therefore gives the claimed finite join.
Any finite-weight projection can begin an exhaustion by the complementary corner construction.
Thus monotone recovery gives (3), which implies the boundedness test and permits the finite spectral approximation of every projection.
Contractivity descends through the null space of \(\Lambda\).
The resulting orthogonal projections respect orthogonality of the original projections, so spectral sums converge in operator norm and agree with right multiplication on the dense image by boundedness of \(T\).
The reversed product gives \(R_{v^*}^*R_{v^*}=R_{v^*v}\), fixing \(\Lambda(|x|)\).
This proves the trace equality on the ideal and adjoint invariance gives simultaneous infinity outside it.
Conversely the trace moves the compression inside the two factors \(h^{1/2}\), where normality gives monotone recovery.

### Inputs and attribution

I found no unresolved source issue in the inspected uses.
I checked [C1253 (3)](../../claims/Yin_C_A1253_v1.md#recognition-and-finite-approximations) and its argument for both orientations and the entry tests, also covered by [R1204](Yin_R_A1204_v1.md#finding).
The diagonal sum uses the restricted weight without rescaling, and the resolvent bound works at every finite matrix size.
The [extension problem in C1254](../../claims/Yin_C_A1254_v1.md#data-and-the-mass-test) starts with given local functionals and supplies no premise here.

I checked the external statements and their applicability without re-auditing the source proofs.
[Hiai, arXiv v1](../../literature/pdf/Hia20--arxiv-v1.pdf#page=63), p. 5, Definition 7.1 and Theorem 7.2 (i), (vi), pp. 63–64, support the ideal, trace convention, finite positive approximation and vector formula at the stated generality.
[Blackadar, 8 February 2017, III.2.1.4](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=270), (ii) and (iv), gives weak operator continuity of each ultraweakly continuous functional on the unit ball, sufficient by scaling for the bounded approximants.
I also checked the support and polar identities in [I.5.2](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=31) and the bicommutant, corner and spectral projection facts in [I.9.1–2](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=57).
[Halpern, Kaftal and Zsidó, Theorem 1, p. 120](../../literature/pdf/HKZ91.pdf#page=41), concerns the lattice condition for a faithful semifinite normal weight on a \(\sigma\)-finite algebra.
The classification serves only as a comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1264_v1.md#statement) | Exhaustions, four equivalent tests, both bounds, stronger convergence, finite joins and monotone recovery. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1264_v1.md#argument) | Whole proof, including support blocks, strong* continuity, uniform bounds, mixing, countable reduction and the trace criterion. |
| [Finding](#finding) | [C1253](../../claims/Yin_C_A1253_v1.md#decision-reviewed-weights) | Both quadratic formulas, finite domains, empty fittings and extended costs. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Finite ideals, approximation of the unit and vector sums for normal weights. |
| [Finding](#finding) | [Blackadar III.2.1.4](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Weak operator and ultraweak convergence on bounded sets. |
