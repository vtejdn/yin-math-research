---
author: Yin
---

# Dense directions and centered Bernoulli letters in the sparse propagation test

<a id="finding"></a>
## Independent assessment

On 2026-12-27T19:10 an isolated reviewing agent for Yin independently checked the full [candidate](../../claims/Yin_C_F0801_v1.md#decision-dense-directions-candidate) of 2026-12-27T19:05.
The reviewer had no part in developing the proof and received the fixed claim, the specified Task scope, its mathematical inputs and the applicable rules without prior review findings or development discussion.

**The proof establishes the stated sufficient criteria and both examples.**
I found no mathematical gap requiring repair.
I checked the fixed project inputs at their uses, including the actual force masks and the interfaces on either side of the changed propagation argument.
This review takes the unchanged spectral comparison and its underlying results as inputs.
It gives no independent completion finding for Axis B, no necessity of the rank conditions and no conclusion for general dense contributions on silent factors.

### Recovery of the forces

The quantile estimate uses the individual entry laws and the count of rows passing the diagonal tests.
After that estimate, the selection of columns through (10) uses the minor bounds and the pool size.
Neither step uses adjacency of nonzero entries.
In particular the new graph still supplies the needed diagonal count since its closed exceptional neighborhood contains \(J_n\).

The unprojected slots matter here.
The transverse border term vanishes on a pure middle drive, and each right side is a sitewise combination of the original probes masked to \(O_1\).
Even the [prescribed column](../../claims/Yin_C_F0647_v1.md#pivots) uses a Gaussian site vector with the prescribed vector acting on multiplicities.
In the [signed polynomial](../../claims/Yin_C_F0655_v1.md#polynomials) a probe in two roles uses the same column with ordinary transpose.
The [signed omissions](../../claims/Yin_C_F0641_v1.md#projection) remove the negative-sign diagonal exceptions before choosing probes.
Thus the mask is one on \(I=O_1\setminus E\), whose diagonals are bounded by one, and is common at the other sites.

For each \(\rho,\mu\), multiplication of (5) by \(\rho C_\mu'\) gives the vector \(G_{I,:}a_0\) on \(I\).
All \(C_\mu' N_j\), including the drift, belong to \(N_*\mathcal V\) by stability under normalized generators.
For \(h\notin E\) the resulting scalar inputs are bounded by a fixed multiple of \(e^{g/10^4}M(\rho)\) by (10).
Summing and taking the Euclidean norm costs only a polynomial in \(n\), since off-diagonal entries are eventually bounded by \(n^3\).
Every uncontrolled term is a column of \(W_{j,I,E}\) times a scalar, with the transposed rectangles in the separate transpose.
There is no drift from \(E\).

The projection away from these ranges loses at most \(d|E|\) dimensions.
Conditionally on the arrays, for each fixed candidate \(E\) and fixed unit column the projected squared norm multiplied by \(n\) has the gamma law with shape at least \(|O_1|-(d+1)|E|\) and scale one.
When \(|O_1|\ge 3n/4\) this shape is at least \(n/2\) eventually.
The exponential lower tail and the full Gaussian upper tail therefore allow a fixed fine net, followed by a union over all lists and all \(E\).
Indeed the logarithmic cost is \(O(a_n\log(en/a_n)+\log\log n)=o(n)\).
This gives a summable failure bound on the size test and permits \(E\), \(a_0\), the row and the level to be selected afterwards.
The lower bound controls \(\|a_0\|\), and the full norm controls every masked row, yielding (D) since \(\log n=o(g)\).
If \(M(\rho)=0\), the projected equation forces \(a_0=0\) exactly for a nonempty list.
An empty list already gives zero.

### Propagation and the comparison

At a nonedge the whole sum for that neighbor vanishes by \(HZ(a)=0\), with both ordered lists tested even if \(V\) is not closed under conjugation.
At every other neighbor, including the same site, the coefficient descends one step in (C).
The forcing uses \(HP\) and hence (D).
Outside \(N_R(E\cup J_n)\) every required equation is valid and every terminal evaluation from \(\mathcal L_0\) is controlled by (10).
The fixed depth costs \(\exp(O_R(\log n+v_n))=\exp(o(g))\), leaving the claimed \(e^{g/3000}\) bound.

The finite-dimensional duality step gives one coefficient vector for the entire stack.
Indeed the image of the closed \(\ell^1\) ball of that radius under the selected column matrix is compact and convex with support function \(e^{g/3000}M(\rho)\) at \(x\mapsto\operatorname{Re}(\rho x)\).
An outside point would be strictly separated by the residual from its nearest point, contradicting the bound for every row.
This checks the Hahn–Banach step also for a zero selected span.
Expanding the selected matrices by (3) now gives (11) at cost at most \(e^{g/1000}\) on regular compact sets.
Partitioning \(E\) into boundedly many sets of size at most \(a_n\) makes the loss \(o(n)\) by (2).
The projection test can be imposed on the member before the sections are taken.
Neither the projection nor the new coefficients enter the polynomial kernel or have to be fixed across corners.
The original prescription tolerances and final compression thus apply to the actual Moore–Penrose realization.

### Output action and rank

Write \(\widehat D=D'\otimes I_b\).
In the induction for \(A\in\mathscr I^l\) the first multiplier \(AU^{-1}\widehat D U\) belongs to the stable input ideal.
The positive-letter terms use
\[
 A(I-U^{-1}\widehat D U)U^{-1}(N_j\otimes E')\in\mathscr I^{l+1}
\]
for every auxiliary matrix \(E'\).
The remaining multiplier \(H'\) annihilates each \(Z(a)\otimes I_b\) by (E).
The blocks of \(H'(P\otimes I_b)\) belong to \(N_*\mathcal T\) because \((I-D')P\) belongs to the stable output ideal by (S5).
These facts give exactly (C) by descending from stabilization to \(l=0\), including immediate stabilization.

For (F), right multiplication by \(U^{-1}\) preserves the image of each amplified direction, also on each strict diagonal block.
The image of the output noise ideal in the product over inequivalent simple factors is full on every noisy factor and zero on silent ones.
The same is true of its stable power since this image is idempotent as an ideal.
The prescribed right inverses on the sums of images can be chosen on representatives and transported by conjugacy, because each \(T_j\) is itself an output action.
This avoids any assumption of independent choices on equivalent copies.

For \(T=\sum_j T_j B_j\), the defect \(T^2-T\) is strictly block triangular.
The two polynomial congruences give an idempotent in the stable ideal whose range lies in \(\sum_j\operatorname{ran}T_j\).
Its trace counts the full sum of diagonal ranks with multiplicities, which by (F) equals the dimension of that range sum.
It therefore fixes every amplified direction.
Taking a diagonal auxiliary block gives (E) without needing that block itself to be idempotent.
A zero space of directions allows the zero action.
Taking the space of lists vanishing on the selected colors and requiring \(HP=0\) gives precisely the old permitted substitutions.
The argument uses the rank of the horizontal concatenation, including the actual signed or separate orientation required.

### Applications and scope

With all signs positive, the rank of the sum in the doubled tuple is twice the rank of the numerator sum plus four times that of the denominator sum.
The same identity holds for the sum of the strict diagonal ranks by the reversed adjoint and transpose flags.
The couplings between groups are drift terms.
Thus (A) and (B) give (F) even after the flag changes.

For normalized centered Bernoulli entries the absolute second moment is \(1/n\), the maximum modulus is at most \(d_n^{-1/2}\), and a ball of radius \(n^{-4}\) misses mass at least \(d_n/n\) eventually.
The smaller-degree parameters give (1) and \(\log(2+d C_0 d_n)=o(t_n)\), with \(C_0=1\) for the common law.
The success indicators retain independence across unordered pairs and letters, so the degree estimate applies to their graph, which contains every new edge.
At \(d_n\ge8\log n\) the old test works with \(n\alpha_n/\log n=4\).
The deterministic split preserves almost sure convergence for arbitrary cross-size coupling.
The mean measures and all stated local moments concern the same normalized eigenvalue measures and disk-centered potentials as in the sparse theorem.

For phases and unequal probabilities the no-success vector is the stated vector times \(-1/\sqrt n\), and the reverse list is its conjugate.
Here the real pair-dependent specialization using just (A) and (B) requires probabilities common across letters at each pair.
For probabilities also varying across letters the stated subspace test applies with both lists.

In the two examples the first four coefficients sum to \(-9E_{34}\) and \(-12E_{34}\), respectively.
Removing the recovered \(E_{34}\) terms gives all first row and column units and the missing denominator diagonal units.
A subspace meeting the complement of the first-coordinate hyperplane has full image span.
On that hyperplane the corrected drift is identity and every nonzero subspace also produces the first coordinate.
This proves strict expansion.
A pair of invertible changes fixing the first row and column units consists of inverse scalars, so it cannot remove the level.
The first numerator's total noise sum has rank two with zero denominator part.
In the second denominator only the added diagonal slot survives the sum, giving rank one on both sides of (A).

The first free diagonal entry is semicircular of variance two by the free semicircular pairings, and the extra slot is standard semicircular.
Neither has a kernel, giving free injectivity by triangularity.
At a site isolated for successes in letters one and four the two centered columns coincide.
The isolation mean is \(m_n=n(1-p_n)^{2(n-1)}=n^{1-o(1)}\) for \(d_n=o(\log n)\).
Each revealed edge still changes the count by at most two, and doubling the number of indicators keeps the conditional variance bound \(O(nd_n)\).
The resulting tails at any fixed relative error are summable, proving growing nullity in both examples.

For the first kernel calculation one takes \(T_1-T_4\) invertible in the initial Hermitian test.
Varying letter two fixes this difference, and the derivative of \(Y\) multiplying the old \(Xu=0\) contributes zero.
The fourth transfer component still contains \(ZY\).
Its ordered coefficient at \(3,*\) is \(1\) or \(-12\), including repeated letter three.
Higher words vanish, contradicting stable membership by (5) of the kernel calculation.
In the enlarged example the original \(Q^*\) restricted to coordinates two through four has identity drift and strictly lower triangular noises.
The inverse substitution preserves that flag, so products with at least three normalized noises vanish there.
Every mark still acts through the nonzero \(Y\) coefficient on that subspace.
This rules out the original static identity, without asserting a failure of convergence.

### Source coverage

The cited project arguments supply the required interfaces at the scopes below.
The Gaussian projection, finite-dimensional duality and rank calculations were checked directly.
No additional substantive external input was needed for the extension.
I did not re-audit the literature underlying the fixed comparison or check bibliographic priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Centered Bernoulli statement](../../claims/Yin_C_F0801_v1.md#statement) | Both rank hypotheses, actual evaluation, almost sure, mean and centered potential conclusions. |
| [Finding](#finding) | [Dense directions](../../claims/Yin_C_F0801_v1.md#criterion) | Fixed subspace, graph in both orders, (C), depths and orientation hypotheses. |
| [Finding](#finding) | [Force recovery](../../claims/Yin_C_F0801_v1.md#argument) | Whole argument for (D), uniformity, propagation, duality and return to (11). |
| [Finding](#finding) | [Output action](../../claims/Yin_C_F0801_v1.md#direction) | Stable ideals and the induction from (E) to (C). |
| [Finding](#finding) | [Horizontal ranks](../../claims/Yin_C_F0801_v1.md#rank) | Simultaneous lifts, idempotent, dimension comparison and auxiliary extraction from (F). |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0801_v1.md#means) | Rank conversion, degree regimes, phases and pair-dependent laws. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_F0801_v1.md#centered-example) | Both pencils, strictness, nullity and the stated static obstructions. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | All-size pseudoinverse question and normalizations only. |
| [Finding](#finding) | [Sparse conclusion](../../claims/Yin_C_F0800_v1.md#statement) | Fixed model, free injectivity, couplings and claimed modes. |
| [Finding](#finding) | [Sparse hypotheses](../../claims/Yin_C_F0800_v1.md#conditions) | Orientation and diagonal requirements, concentration and neighborhood quantifiers. |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_F0800_v1.md#paths) | Identities (3)–(5), stability, drift induction and expansion cost. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0800_v1.md#selection) | Quantile input, exceptional set and simultaneous estimates through (10). |
| [Finding](#finding) | [Unprojected slots](../../claims/Yin_C_F0659_v1.md#slots) | Force support and sitewise raw probes in both orientations. |
| [Finding](#finding) | [Projected probes](../../claims/Yin_C_F0735_v1.md#exterior) | Gaussian estimate (5) with the actual loss of rows and ranges. |
| [Finding](#finding) | [First matching](../../claims/Yin_C_F0800_v1.md#matching) | Bounds, exceptional fraction and applicability of the unchanged comparison after (11). |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_F0653_v1.md#flip) | (S5), input and output ideals and auxiliary blocks. |
| [Finding](#finding) | [Diagonal density](../../claims/Yin_C_F0628_v1.md#actions) | Physical groups, amplified simple actions and equivalent copies. |
| [Finding](#finding) | [Noisy factors](../../claims/Yin_C_F0643_v1.md#actions) | Stable power, simultaneous prescriptions and the original static identity. |
| [Finding](#finding) | [Degree bound](../../claims/Yin_C_F0800_v1.md#graph) | Independent success indicators and every fixed depth. |
| [Finding](#finding) | [Large degrees](../../claims/Yin_C_F0659_v1.md#statement) | Entry concentration threshold and signed alternative. |
| [Finding](#finding) | [Kernel obstruction](../../claims/Yin_C_F0663_v1.md#obstruction) | Original pencil, strictness and polynomial transfer (4)–(5) after the change of letters. |
| [Finding](#finding) | [Isolation](../../claims/Yin_C_F0800_v1.md#example) | Martingale estimate for two independent colors. |
