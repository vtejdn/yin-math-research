---
author: Yin
---

# Independent review of Lindeberg necessity for products with quadratic factors

## Finding

At 2026-12-15T15:34 UTC an isolated Codex reviewer for Yin checked the statements and complete argument of [F0397 v2](../../claims/Yin_C_F0397_v2.md#statement), including the example.
The reviewer took no part in developing the proof.
The initial inspection used the candidate, the applicable rules, the Task questions and the mathematical inputs, without proposer dialogue, defenses or separate prior findings.
After forming the initial conclusions the reviewer checked the existing findings for the reused inputs at the interfaces below.

**Mathematical finding.**
The argument establishes both converses, the specified equivalences and the almost-sure expansion (3) with the stated quantifiers.
The comparisons concern fixed polynomials and rows, and the determinant test concerns the specified \(b\).
The conclusion on a deterministic subsequence requires the hypotheses only there.
Sufficiency for the prescribed logarithm assumes every \(t_f>0\), and sufficiency for the weak law uses the stated representation.
This is a partial answer to [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and [F0014](../../tasks/Yin_T_F0014_v2.md#contract), with both completion questions outside this review.

### Ordered vectors and the row resolvent

Diagonalizing the row coefficient Gram matrix by a unitary change of columns gives the positive weights and orthonormal coefficient rows, preserving every color's coefficient norm and each diagonal row norm.
At either orientation the second moment matrix is \(\Lambda/n\) by independence and centering of colors.
This calculation never pairs a coordinate with an unconjugated copy of another coordinate.

In (4) the extra zero singular directions of the dilation contribute zero to the log modulus at \(i\).
In either direction the determinant ratio is \(\det(I+E)\) with \(\operatorname{rank}E\le2\) and \(\|E\|\) at most the norm of the vector change.
The total expected squared vector norm is \((n-1)S\), giving the claimed deletion bound.
The recentering matrix has Hilbert--Schmidt norm at most \(S/K\), and the dilation resolvent has Hilbert--Schmidt norm at most \(\sqrt{(r+1)n}\).
At fixed \(K\) this makes the normalized cost vanish.
In the centered moment expansion each nonsingleton unordered edge costs \(O(1/n)\) by Cauchy--Schwarz even when both orientations occur.
Only trees can survive the count of site labels.
Parity on each tree fixes the side of every site, so a repeated edge uses one ordered vector with its entire joint law.
The pattern bound gives even moments at most \((Ck)^{2k}\), sufficient for an exponential moment by the factorial bound.
Higher moments pass to joint subsequential limits and the second moment controls the logarithm's tails.
The dilation test has the factor \(2/(r+1)\) relative to the normalized Gram logarithm, common to the two arrays.
This proves the comparison with the size limit taken first.

Every coordinate derivative of the directed sample log is between zero and \(1/\lambda_h\), by \(0\le I-Q\le I\).
This justifies differentiation locally, and summing the coordinate traces gives (5).
Restoring the missing covariance block at site \(i\) costs at most \(S/n\), and replacing \(Q_i\) by \(Q\) costs at most \(\|\Lambda\|/n\) in (6) since their positive difference has rank at most one and norm at most one.
Schur complementation gives \(R_{ii}=f(Z_i)\) with an independent row and deleted-row resolvent.

If the failing raw tail has threshold \(t_0\) and lower bound \(b_0>0\), the sum of normalized squared moduli on that strict-upper tail is at least \((n-1)b_0/2\) in expectation.
For a coordinate with coefficient \(c_{hj}\ne0\), the sum of the other colors in the unweighted form has modulus at most \(|c_{hj}|t_0/2\) except with probability \(O(1/n)\), independently of the exceptional summand.
On the retained event the squared modulus of the coordinate is at least \(\lambda_h|c_{hj}|^2/4\) times the original squared modulus.
The lower weight bound and the upper row bound \(S\) thus yield (8) uniformly on a compact positive box.

Conditioning on \(G_i\) preserves block independence and the squared norm of the row mean is \(O(n^{-1})\).
The centered conditional covariance bound loses \(M_i\) before the factor \(1+O(1/n)\), with the remaining trace bounded uniformly.
The deleted Gram matrix has mean at most \(I_n\otimes\Lambda\).
Scalar Jensen on each averaged vector spectral law thus gives \(\mathbb E Q_i\ge I/(1+\|\Lambda\|)\), so the lost trace against this expectation is at least \(\delta/(1+\|\Lambda\|)\).
This proves (9).
The tangent remainder is convex in its first argument.
At the conditional mean its numerator is bounded away from zero and its denominator bounded above by (9) and \(z_n\le S\).
The probability of \(G_i\) is bounded below and the unconditional linear term costs \(O(1/n)\) by (6).
Averaging proves the strict improvement in (7) without an assumption on fourth moments of the entries.

### Free gradient and integration

In the alternating word the first letter pairs only with starred letters, and the covariance is \(\delta_{h\ell}\) even for complex coefficient rows.
The inner word in the \(j\)-th contribution has trace \(\tau(A_hX^{j-1})\) by cyclicity.
The resulting identity \(V_h=M+z\lambda_hV_hM\) continues to \(-1\) because \(X\ge0\) is bounded.
The local logarithm series may be differentiated inside the trace by uniform geometric convergence of its differentiated terms.
This proves (10), and the denominator in \(\Phi\) at the free gradient is \(1/m\).
The tangent inequality for the convex function of \(p\) therefore has precisely the direction and sign of (11).

Along the proposed path, \(\lambda_h m=vu_h/(1-vu_h)\), so the unique solution is \(1-vU_*\).
Logarithmic differentiation gives \(d\log\lambda_h/dv=(1+\lambda_hm^2)/(vm)\).
The starting error is bounded uniformly in \(n\) by \(\sum_h\lambda_h(v_0)\), which vanishes as \(v_0\downarrow0\).
For a fixed positive shift the terminal half of the path remains in a common compact positive box for all small additional regularizers.
For a shift decreasing to zero the ratio of extreme weights stays at least \(\min a_h/\max a_h\), since \((1-vu_{\max})/(1-vu_{\min})\) is nonincreasing.
On the segment with maximum weight from \(1/2\) to \(1\) the integral of \(dv/(vm)\) is at least \((\log 2)/2\).
Thus the strict loss survives regularizer removal after the size limit.
There is no need for a uniform finite-size comparison at the singular endpoint.

### Products and convergence modes

For a normalized linear form the squared singular law is that of \(s_1^2\), with integrable logarithm.
The inequality \(Y(s)Y(s)^*\ge a_1 L_1(s)L_1(s)^*\), first regularized, gives finiteness and continuity from above for the free row logarithm.
The factor singular values and multiplicativity give (2) with the stated \(\beta_f\), including repeated factors.
Outside the norm disk the trace derivative of the regular logarithm gives \(dU_{T(s)}(z)=\Re[\tau((z-T(s))^{-1})\,dz]\).
This is locally the differential of a harmonic function, so the Brown support lies in the closed disk.
The exterior-power bound works also for \(k=0,n\), and the \(n-k\) remaining terms on the right of (14) each cover \(\gamma\log\epsilon\) after summing over factors.
For a fixed regularizer, small diagonal row norms are controlled in average by the square root of their average squared norm and large ones by the log in (1).
On exceptional events the zero-diagonal sum is bounded below by \(\gamma\log\epsilon\).
Thus bounded clipped tests or the high-probability determinant lower bound give (15) without any expected diagonal log estimate.
One strict deficit in the finite sum contradicts (15) as \(\epsilon\downarrow0\).
Local \(L^1\) convergence in probability gives convergence of smooth compact tests by the Laplacian and hence of their bounded expectations, enough for mean weak convergence by full mass.

Padding the two factors to size \(l\) and rotating the square products gives weight \(1/l\) to the original law and \(1-1/l\) to zero in both models.
Equality of Brown potentials away from zero suffices for equality of their distributional Laplacians.
The selfadjoint representative transfers bounded continuous tests by composition with \(q\).
Under (D-trunc) alone, the off-diagonal second moment makes the input lists tight in probability, and diagonal removal has arbitrarily small norm error plus vanishing rank fraction.
At a large fixed cut the polynomial has bounded norm apart from a small rank fraction by telescoping.
Compact approximation then transfers the bounded test expectations before (L-off) is invoked.
Necessity follows on the erased array, and sufficiency uses the selfadjoint comparison with (L-off).
The raw diagonal bound now gives the exact hypotheses of the local potential moment result.

### Positive shifts and compensation

In (17) each independent modulus enters twice, and \(\psi^p\le v^2\) for \(p=1,2,4\).
Single and paired indices in the centered fourth moment therefore give \(O(n+n^2)\), yielding summable fixed deviations after normalization.
The half-power bound controls the logarithm on every \(o(n)\) leading list and allows removal of countably many upper clips on sample paths.
The expected second moment gives the corresponding mean tail bound.
The clipped tests have bounded variation and changes in independent upper-row groups have bounded rank, so (16) holds under every coupling without (L-off).
With (L-off), weak comparison and the mean tail bound give convergence of the expected logarithm.
Together with (13) and its subsequence deficit this gives both directions for \(d_n\).
The raw diagonal bound gives pathwise log control and total expected squared input size \(O(n)\).
The conditional root moment result applies for each fixed power eventually, and the reverse implication uses positivity of the limiting root.

For (18) the compression of the sum attains its top \(k\) singular values, while compression of either summand can only decrease each corresponding singular value.
The rank-one bound applied to the singular expansion of the compressed error gives the factor two without a clipping error.
Under (D-trunc) the count \(k\) above each fixed diagonal threshold is \(o(n)\) almost surely by independence across sites and summable fourth-moment deviations.
Disjoint row supports bound the norm of the discarded part by the threshold.
The leading \(k\) logarithms therefore recover the large diagonal contribution up to \(o(n)\) by (17)–(18).
Interlacing bounds the loss on the remaining list by \(H_{2k}(A)=o(n)\), also for \(k=0\).
Sending the threshold down through a countable sequence proves (3), with no bound on the largest spike.
The uniform eigenvalue distance from \(b\) makes the prescribed logarithm differ from the positive log moment by a bounded continuous test on the common support.
The centered kernel then gives the stated local norm equivalence, also in probability by the subsequence criterion.
In the example the strict-upper exception probability is \(O(n^{-4})\), the diagonal truncated average is \(1/n\), and \(U_n(-1)\) and \(C_n\) both tend to \(c>0\) while the empirical law tends to \(\delta_0\).

### Source scope

The cited sources cover the external inputs used here.
I checked the row event in [Bai, Cui and Hu, v2, p. 23](../../literature/pdf/BCH24--arxiv-v2.pdf#page=23) and the scalar specialization of [Nica and Speicher, p. 228, (14.5)](../../literature/pdf/NS06.pdf#page=245).
The conditional resolvent estimate and the weighted recursion are local deductions.
I checked [Haagerup and Schultz, author edition, pp. 7–8](../../literature/pdf/HS07--author.pdf#page=7), Proposition 2.5 and Theorem 2.7, including (2.16)–(2.17) for all levels.
All operators used there are bounded in finite tracial algebras, including the normalized amplifications.
These established inputs are accepted at that scope without a new audit of their full source proofs.
The earlier [scalar comparison review](Yin_R_F0401_v1.md#finding) and the other existing project reviews apply only to their unchanged interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Product converses](../../claims/Yin_C_F0397_v2.md#statement) | Model, active colors, factor classes, (1)–(2) and both necessity implications. |
| [Finding](#finding) | [Exact regimes](../../claims/Yin_C_F0397_v2.md#exact) | All equivalences, moments, quantifiers and the almost-sure expansion (3). |
| [Finding](#finding) | [Complete argument](../../claims/Yin_C_F0397_v2.md#proof) | Row normalization and the entire proof through the example. |
| [Finding](#finding) | [Directed comparison](../../claims/Yin_C_F0397_v2.md#directed) | Fixed-weight rectangular comparison, joint coordinate laws and truncation limits. |
| [Finding](#finding) | [Row inequality](../../claims/Yin_C_F0397_v2.md#jensen) | Derivatives, deleted-row independence, covariance and strict Jensen estimate. |
| [Finding](#finding) | [Free gradient](../../claims/Yin_C_F0397_v2.md#free) | Alternating recursion, analytic continuation and convexity. |
| [Finding](#finding) | [Integration](../../claims/Yin_C_F0397_v2.md#path) | Characteristic path and uniform strict loss after taking the size limit. |
| [Finding](#finding) | [Products](../../claims/Yin_C_F0397_v2.md#product) | Free logarithm, clipping, exceptional events and both contradictions. |
| [Finding](#finding) | [Weak laws](../../claims/Yin_C_F0397_v2.md#weak) | Normalized padding, selfadjoint comparison and diagonal removal. |
| [Finding](#finding) | [Diagonal contribution](../../claims/Yin_C_F0397_v2.md#offset) | Concentration, singular tails, root moments, additivity and local norms. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0397_v2.md#example) | Compensating diagonal and failure of weak convergence. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, active-color tails and diagonal hypotheses. |
| [Finding](#finding) | [Scalar comparison](../../claims/Yin_C_F0397_v1.md#proof) | Dilation bound and parity argument adapted to vectors. |
| [Finding](#finding) | [Tail transfer](../../claims/Yin_C_F0397_v1.md#volume) | Independent remaining colors on the failing upper sites. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | Section 5 event of no large entry in a row. |
| [Finding](#finding) | [NS06](../literature/NS06/Yin_U004.md#ns06-u004) | Equation (14.5) with scalar coefficients. |
| [Finding](#finding) | [Scalar law and product](../../claims/Yin_C_F0397_v1.md#test) | Free integrability, affine change and exterior powers. |
| [Finding](#finding) | [Multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Proposition 2.5 for bounded factors. |
| [Finding](#finding) | [Brown formula](../../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, all levels and distributional Laplacian. |
| [Finding](#finding) | [Array comparison](../../claims/Yin_C_F0397_v1.md#weak) | Weak convergence for selfadjoint polynomials and rank and norm comparison without (L-off). |
| [Finding](#finding) | [Cyclic identity](../../claims/Yin_C_F0397_v1.md#cyclic) | Finite and free rotation after padding. |
| [Finding](#finding) | [Row concentration](../../claims/Yin_C_F0186_v4.md#row-concentration) | Bounded variation tests on independent row groups. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0398_v2.md#proof) | The two-sided compression in (7) adapted to (18). |
| [Finding](#finding) | [Diagonal bound](../../claims/Yin_C_F0394_v4.md#proof) | Raw second moments imply truncated and pathwise log control. |
| [Finding](#finding) | [Root moments](../../claims/Yin_C_F0385_v16.md#array) | Moment transfer under the total second moment bound. |
| [Finding](#finding) | [Potential estimates](../../claims/Yin_C_F0393_v1.md#statement) | Item 3 for the almost-sure weak law under the raw diagonal bound. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Local norm criterion given weak convergence. |
| [Finding](#finding) | [Rare entries](../../claims/Yin_C_F0392_v1.md#a-prescribed-shift-where-the-tail-condition-is-unnecessary) | Unit-variance upper law and summable exception probabilities. |
