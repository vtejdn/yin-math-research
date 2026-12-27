---
author: Yin
---

# Independent review of the sparse border and the scalar cancellation test

## Finding

On 2026-12-27T20:45 UTC an isolated agent for Yin independently checked the complete [candidate of 2026-12-27T20:41](../../claims/Yin_C_F0822_v1.md#decision-scalar-cancellation-candidate), including the matching assertion and the deterministic example.
The reviewer had no part in development and received the fixed candidate, the permitted inputs below and the applicable rules.
The review used no development discussions, author defenses or prior review conclusions.

**Verdict.** The argument establishes (14) and the equivalence with (15) at the original weight, with the stated coupling quantifiers.
The matching assertion and the deterministic example also hold.
I found no mathematical gap requiring repair.
The probability of exponential cancellation for the Bernoulli model remains uncontrolled by this argument.
This finding gives no unconditional almost sure limit at weight one and no completion decision for Axis B.

### The two borders

The support bound uses both the count of exceptional columns and [injectivity on the remaining columns](../../claims/Yin_C_F0820_v1.md#singular), which forces every kernel vector to vanish there.
With this common support \(S\), one has \(\|\mathbf1^*U\|\le\sqrt{|S|}\), without an extra factor of \(\sqrt k\).
The three signs in \(V-\widehat V=c_n f b\) follow by substitution, and the [letter norm bound](../../claims/Yin_C_F0820_v1.md#volume) gives \(\|f\|=O(\sqrt n)\).
Thus \(I+V^*\widehat V\) differs in norm by \(o(1)\) from \(I+V^*V\ge I\).
The difference of \(K+\widehat V\) and \(K(I+V^*\widehat V)\) lies in \(\ker L_1^*=\operatorname{ran}Q\).
Each column therefore has a preimage orthogonal to \(\operatorname{ran}K\), so subtracting the corresponding combinations of denominator columns preserves the bottom border.
This proves the stated leading coefficient formula by the same complementary determinant as in (9).
The multiplier contributes \(O(k/n)=o(1)\) to its normalized logarithm.
A unitary change of kernel basis acts inversely on the two border lists and leaves both determinants and their quotient invariant.
The empty border gives multiplier one.

### Adaptive omissions and the matching assertion

At fixed fractions the scalar support test and leakage bound in the first range hold on one event for all supports of size at most \(6m_n\).
At the first crossing of \(m_n\) added sites the total added size is at most \(5m_n\), and the starting set contributes at most \(m_n/2\).
The Gaussian witness contradiction on that event is deterministic in the starting set.
This permits the second starting set to depend on the sample without another probability union over choices.
The second range is already simultaneous.
Both cutoff schedules are possible because \(n^{-\delta}(1+\log n)^4\to0\) at each fixed pair of fractions, and the first-range constant is independent of the smaller fraction.

The input \(x,-x,0,\ldots,0\) in (4) has zero exterior input and zero tested output for \(x\in\ker\Gamma\).
Any nonempty support outside \(T_0\) would give a positive right side at its own size, eventually within the preliminary cutoff.
The restricted kernel can therefore be used first and identified with the true kernel on the eventual event.
The diagonal \(c_n I\) in \(\widehat X\) preserves the support, and each of \(\widehat X,Y,Z\) grows it by at most one closed neighborhood because the means cancel in the latter two matrices.
The maximum degree bound follows by a binomial exponential bound with a sufficiently large multiple of \(\log n\), summed over sites and sizes.
The three neighborhoods and \(T_0\) thus fit the second initial allowance.

For a fixed record of the procedure, its occurrence is determined by the entries read along that record.
Inductively each requested edge set is fixed before its new values are read.
All read edges meet the reserved interval or the eventual omissions.
In particular, changing entries wholly outside these sets preserves the record, the restricted kernel and both border lists computed for the auxiliary determinant.
Conditioning on equality of the restricted and true kernels would require a separate justification of independence.
That equality, the graph bounds and the simultaneous exterior tests are used on the original samples only.
One can bound failures of the conditional implications on the records where construction continues and discard the stopped sizes separately by eventual success.

At the specified probability, an isolated coordinate in the kernel implies \(b\ne0\) since projecting \(\mathbf1\) onto the kernel retains that coordinate.
The omission removes the support and all first-letter success neighbors, giving \((XU)_i=-ap\,b\) on each ordinary site \(i\).
For each fixed \(t>0\) the sixth-channel force in the [Gaussian comparison](../../claims/Yin_C_F0803_v1.md#obstruction) gives limiting scalar
\(-\sqrt t\,ap\,b(D_t^*D_t)^{-1}b^*<0\), where \(D_t=S_t^{-1}L_1\).
Hence the functional is nonzero except at finitely many levels, giving \(bu\ne0\) almost surely for almost every regular level.
Ordinary variations kill the kernel inputs in the first five and sixth equations.
Vanishing at a primary center forces \(bu'=0\), and the seventh equation then forces the homogenizing coordinate to vanish because every coefficient of \(Y\) is nonzero.
Extra noncoordinate kernel directions do not affect either inference.

### Strict comparison with the enlarged principal block

The [expansion check](../../claims/Yin_C_F0804_v1.md#statement) applies to \(X=W_1\) and \(Z=W_3-W_4\).
The coefficient span contains the first row and column units after isolating the \(Y\) slot with letters five and six.
An invertible scalar denominator substitution supplies the dimension bound on subspaces supported in the denominator.
Letter twenty-four gives precisely the two entries in the seventh denominator column specified in the candidate.
Real reflection and variance \(1/n\) give energy \(2-4/n+2|\sum_i\lambda_i|^2/n^2\).
Constant channel changes preserve expansion and the site supports.

The deterministic perturbation works for all records at a given size by finiteness, polynomial nonvanishing in the perturbation and convergence in area at fixed size.
The principal block includes all extra coordinates.
Its cross blocks vanish on those coordinates, so the two correction ranges lie in the prescribed crossing ranges even for an arbitrarily large principal inverse.
This is enough for the visibility recurrence and the uniform recovery estimate with additional source sites.
The erasure tests are simultaneous, and reverse restoration uses the unconditioned interior product law on each exposed record.
Thus the ordinary tail keeps the same constants and cutoff \(h_n\).

I checked the following features of the two projection proofs where the enlarged block or the order of exposure could matter.

* On the [candidate representation](../../claims/Yin_C_F0441_v1.md#statement), one may fix the other colors and the candidates first and then read only marks required by the adaptive record.
  The available sites are determined by the crossing ranges before the remaining marks are used.
  Removing sites with large coordinate projections costs \(o(n)\) by the dimension bound \(25|T|\) and a sufficiently slowly increasing threshold parameter.
  This gives the source norm test by projecting off the correction range, also after transposition.
  The cut and energy tests apply to the full graph with the original laws.
  Ordered selection is on the independent remaining marks, with the needed tests included in its event.
* For every ordinary minor the common factor \(\det H\) gives the determinant of the submatrix retaining all principal rows and columns.
  Degree is at most \(9n+k\), including for cofactors and minors deleting two individual coordinates.
  Consecutive exterior norms cancel this same factor, with ordinary size \(9|O|\).
  Hence the oscillation bounds and the pivot-column and residual estimates use the same degree constants up to a fixed factor.
  A reflected change acts only on the two first-channel coordinates of the ordinary edge.
  The two-column combination killing its center entry eliminates the column increment, leaving exactly the wedge in the row test.
* In the isolated comparison, deleting the first channel at the center leaves a common minor across the central star.
  Its scaled cofactor controls the relative heights by regularity and the first singular gap.
  On an exterior fiber changing the star at another site, the cofactor deleting that site's first channel is likewise unchanged.
  The central row and column are fixed on that exterior fiber.
  These facts give the common scales for the [ordered response labels](../../claims/Yin_C_F0473_v1.md#statement), with constant increments and the same bordered-minor bounds.
  The forced columns have sources only at the center and the changed leaves.
  The two-site identities, recovery in both orientations and the comparison of the reflected increments with the phase energy therefore use the same ordinary equations.
  No lower bound on \(|\det H|\) enters.

For the projected inverse, the two-sided estimate below the gap costs at most \(2\alpha+o(1)\) after normalization.
Above the gap the phase alternative is excluded and the first term costs at most \(2(\alpha/20)\).
The one-sided estimates through \(h_n\) survive taking sums of the excluded spaces.
After removing just the first rank-one term, the logarithm of the remaining norm is at most \(n/(\log n)^2+O((\log n)^2+\log h_n)\), including the inverse transfer error of norm at most one.
Multiplication by \(h_n/n\) still gives \(o(1)\).
This explains why the whole initial sum tends to zero, even though a norm bound of \(e^{o(n)}\) alone would not suffice.
The countable exhaustion allows the dimension fractions and the exceptional areas on each fixed disk to tend to zero.
The transpose space must be conjugated on the input side of the inverse, as in the candidate.

### Removing the regularization and testing the scalar

For the prescribed minors the order is \(9n+k\), the excluded dimension sum is \(o(n)\), and both comparison matrices are the same bounded matrix on each compact set eventually.
For fixed \(u>0\) the entropy and norm terms divided by \(n\) tend to zero.
The regularized trace differs from that of the strict pencil by \(o(1)\) after normalization by \(n\), including the \(k\) padded zeros.
The [weak singular limit](../../claims/Yin_C_F0477_v1.md#arrays) applies to the fixed transformed pencil.
Compression only decreases the ordered singular values, and adding one to them costs at most a shift of \(\log 2\) in the positive logarithm threshold.
Consequently the tail excess can be made small before sending \(u\) down to zero.
The algebraic estimate for level-independent spaces uses degree zero for the two prescribed exterior vectors and gives one scalar for all disks.
After undoing the channel changes, the [free Schur identity](../../claims/Yin_C_F0394_v1.md#proof) gives \(h+U_\mu\) with the unnormalized channel trace.
The [four-difference lower bound](../../claims/Yin_C_F0740_v1.md#pencil) makes \(h\) finite.

Taking differences on a disk squared removes the scalar, and the centered kernels are uniformly bounded in disk \(L^2\).
Convergence in product area measure therefore gives \(L^1\) convergence of the differences.
The Laplacian gives vague convergence with a probability limit.
The upper bound from interlacing and the leading coefficient then forces convergence of the positive log moments by lower semicontinuity and the centered-kernel limit, yielding (14) in every stated local norm.

The determinant update has one column direction and row \(b\pi_b\), giving exactly \(1+\psi_n\).
The almost everywhere upper bound for the numerator and convergence in measure of the reference logarithm make the normalized positive part vanish in measure.
Condition (15) is precisely the remaining negative-part test.
For the converse, weak convergence of the actual eigenvalue probabilities supplies ordinary potential convergence by (10).
Almost sure convergence under every coupling is equivalent to summability, for each positive integer disk radius and positive rational \(\epsilon,\eta\), of the probabilities that the area in (15) exceeds \(\eta\).
Using \(\eta=\epsilon\) alone suffices by decreasing the common threshold.
The union bound on tails proves sufficiency, and independence across sizes gives infinitely many violations for a divergent series by the product bound for avoiding all violations.
The same reasoning makes the identically zero reference events summable, so their extensions do not matter.

### Deterministic check

All tensor letters are symmetric with zero diagonal by the first factor for \(X\) and by the translation factor for the other specified nonzero letters.
The corrective choice \(W_7=W_8\) retains those properties, realizes \(Y\) exactly and cancels in \(\Gamma\).
Here \(\Gamma^*\Gamma=P_\perp\otimes I_4\), so the kernel has dimension four on eight sites and the triangular range solution has uniformly bounded norm.
The identity \(X_0u=-\sqrt2c_n\mathbf1_m\) gives \(\widehat V=0\).
The symmetric formula for \(C_8^0\) sends \(w/\lambda\) to \(d_0\) and has norm at most \(3\|d_0\|\), uniformly bounded since \(\|y\|/\lambda=\sqrt{m/(m-2)}\).

On \(v^\perp\), \(W_{15}=YW_{16}\) and \(X=0\) yield \(R_t=-W_{24}W_{16}=G\otimes I\).
On \(v\), the sixth and seventh pairings cancel in \(L_1^*B\), leaving \(u^*\).
The corrected eighth component is \(tw u^*/(1+t\rho)\), and subtracting its image by \(Z\) from the corrected seventh source gives \(F_m-t(y+w)u^*/(1+t\rho)\).
Hence the closing coefficient on this component is \(\theta-t\lambda/(1+t\rho)\), zero exactly at \(t=1\).
At \(t=0\) the reference uses the complementary solution \(T_0\).
The other three components all have closing coefficient \(\theta\).
Their polynomials and the nonzero fourth coefficient for each fixed \(t\ne1\) give the circle limit by \(\log\lambda=o(m)\).
At weight one the fourth component contributes mass \(1/4\) at zero.
The common determinant sign cancels, leaving \((1+\rho)z^m/(z^m-\theta)\).
On \(|z|\le r<1\) with \(r>0\), its normalized log has upper limit at most \(\tfrac14\log r\), as claimed.
These deterministic tuples do not have the required centered Bernoulli laws.

**Source scope.** The review checked the fixed project inputs at their uses, including the changed interfaces in the projection proofs.
It relies on the established background results at the linked scopes, including the Brown potential formula recorded with the free Schur identity.
No fresh external proof audit or novelty search was performed.
I found no missing substantive source for the new argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scalar reduction](../../claims/Yin_C_F0822_v1.md#statement) | Full model, convergence assertions and quantifiers. |
| [Finding](#finding) | [Mean term](../../claims/Yin_C_F0822_v1.md#argument) | Rank-one update, support estimate and leading coefficient. |
| [Finding](#finding) | [Adaptive omissions](../../claims/Yin_C_F0822_v1.md#exposure) | Both schedules, kernel computation, conditional laws and matching failure. |
| [Finding](#finding) | [Enlarged principal block](../../claims/Yin_C_F0822_v1.md#principal) | Complete adapted strict comparison, regularization and (14). |
| [Finding](#finding) | [Scalar condition](../../claims/Yin_C_F0822_v1.md#single) | Both directions of (15), empty border and summability. |
| [Finding](#finding) | [Deterministic tuple](../../claims/Yin_C_F0822_v1.md#deterministic) | Realization, inverse bounds, four components, limits and exponential cancellation. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular Moore–Penrose realization only. |
| [Finding](#finding) | [Long chain](../../claims/Yin_C_F0821_v1.md#statement) | Input laws, (1)–(3), normalizations and coupling scope. |
| [Finding](#finding) | [Complementary solution](../../claims/Yin_C_F0821_v1.md#reference) | Right and left kernels, weighted equations and zero-weight convention. |
| [Finding](#finding) | [Border factorization](../../claims/Yin_C_F0821_v1.md#polynomial) | Complementary determinant, upper estimate and ordinary potential implications. |
| [Finding](#finding) | [Earlier test](../../claims/Yin_C_F0821_v1.md#resonance) | Comparison with (13) and every-coupling criterion. |
| [Finding](#finding) | [First matching](../../claims/Yin_C_F0821_v1.md#obstruction) | Force and matching equations with an arbitrary kernel basis. |
| [Finding](#finding) | [Norm control](../../claims/Yin_C_F0820_v1.md#volume) | Eventual letter bounds and volume normalization. |
| [Finding](#finding) | [Graph estimates](../../claims/Yin_C_F0820_v1.md#columns) | Exceptional columns and their count. |
| [Finding](#finding) | [Kernel support](../../claims/Yin_C_F0820_v1.md#singular) | Consequence of (7) for the kernel and (3). |
| [Finding](#finding) | [Isolated coordinates](../../claims/Yin_C_F0820_v1.md#isolation) | Existence through all sufficiently large sizes at the specified probability. |
| [Finding](#finding) | [Range solutions](../../claims/Yin_C_F0820_v1.md#local) | Triangular inverse estimate for the deterministic tuple. |
| [Finding](#finding) | [Site construction](../../claims/Yin_C_F0502_v1.md#ordinary) | Scheduled exterior tests (4) and the two cutoffs. |
| [Finding](#finding) | [Exterior proof](../../claims/Yin_C_F0416_v1.md#choice) | Simultaneous first-range enlargement and uniform second range. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0502_v1.md#spread) | Both orientations and corrections in the crossing ranges. |
| [Finding](#finding) | [Partial recovery](../../claims/Yin_C_F0495_v1.md#statement) | Uniformity over omissions and source sets. |
| [Finding](#finding) | [Ordinary tail](../../claims/Yin_C_F0502_v1.md#tail) | Reverse restoration and normalized excess above the cutoff. |
| [Finding](#finding) | [Phase energy](../../claims/Yin_C_F0526_v1.md#statement) | Real symmetric coefficient and deterministic lower bound. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0526_v1.md#strict) | Gap split, dimension fractions and compact exhaustion. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0509_v1.md#ordinary) | Invertibility and transfer to the compressed inverse. |
| [Finding](#finding) | [Projection estimates](../../claims/Yin_C_F0524_v1.md#statement) | Both orientations from the second index and their use in compression. |
| [Finding](#finding) | [Scaled minors](../../claims/Yin_C_F0524_v1.md#heights) | Common factor, degree, oscillations and singular ratios. |
| [Finding](#finding) | [Ordered columns](../../claims/Yin_C_F0524_v1.md#columns) | Conditional marks, frozen blocks and pivot-column comparisons. |
| [Finding](#finding) | [First index](../../claims/Yin_C_F0525_v1.md#statement) | Isolated leading singular directions and phase alternative. |
| [Finding](#finding) | [Disk test](../../claims/Yin_C_F0525_v1.md#failure) | Adaptation through the single-coordinate cofactors, response comparisons and disk recovery. |
| [Finding](#finding) | [Ordinary tests](../../claims/Yin_C_F0523_v1.md#statement) | Available sites, source estimate, ordered selection and two-column recovery. |
| [Finding](#finding) | [Prescribed minors](../../claims/Yin_C_F0508_v1.md#statement) | Regularized inequality and level-independent scalar replacement. |
| [Finding](#finding) | [Potential test](../../claims/Yin_C_F0510_v1.md#centering) | Two-level convergence, Laplacian and the probability limit. |
