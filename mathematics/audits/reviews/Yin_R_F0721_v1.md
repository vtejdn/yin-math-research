---
author: Yin
---

# Independent review of the rectangular estimate for ordered coefficients

## Finding

At 2026-12-27T08:28 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_F0717_v1.md#statement) and [argument](../../claims/Yin_C_F0717_v1.md#argument) in the [candidate dated 2026-12-27T08:25](../../claims/Yin_C_F0717_v1.md#decision-ordered-coefficients-candidate).
The reviewer took no part in development and received the fixed candidate, the scoped dependency and Task references and the review instructions, without development dialogue, defenses or prior findings.
I checked the cited estimates at their uses and the modifications needed for different orientations.
I found no gap in (3) or in the per-test linear recovery conclusion.
This finding covers the intermediate estimate only.
Application to a particular singular evaluation still requires the stated hypotheses on its coefficients, inputs and prescribed tests.

### Dimension and order

Projection of the augmented image onto \(L\) gives \(TE\).
Its kernel contains \(G(E\cap\ker T)\) in the \(H\) coordinate, and when \(E\cap\ker T=0\) it still contains a nonzero noise image for \(E\ne0\).
Rank-nullity gives (4), with a uniform lower eigenvalue threshold by compactness at each rank.
For a nonexceptional site in a group of close projections, deleting its whole interval leaves at least \(\beta n\) group members on either side.
The two averages of their projections enter the two noise sums with masses at least \(\beta\).
Factoring out \(\beta\) in positive semidefinite order also leaves at least the required drift contribution inside the comparison.
The diameter choice thus gives the threshold \(\beta\lambda_0/2\).
With \(m\) groups the possible deficit is at most \(2m\lceil2\beta n\rceil(d+1)\), so choosing \(\beta\) first and \(k\) sufficiently large gives the claimed cost.
At a zero plane, each nonzero plane in a different interval contributes at least its weight times the uniform lower bound for the squared least singular value of the appropriate stack.
Here only the combined mass outside the interval is needed, even if it all comes from one side.
Hence the gain is at least \(|J|-\eta n/4\), allowing \(\zeta=\eta/10\) independently of the cap \(M\).
The threshold may depend on \(M\) but remains uniform for all sufficiently large fixed \(k\).

### Large coordinates and allowed conditioning

Fix \(P,J\) and a list index before conditioning on the auxiliary data and the records meeting \(P\).
The joint independence assumption leaves the product law on edges inside \(O\).
For small \(\alpha,\delta\), one may use \(\lfloor n/8\rfloor\) opposite rows outside \(P\cup F\).
Dividing the input on \(F\) and the translation by \(a\sqrt n\) gives the threshold required in the copied-row test.
One color and one coordinate carry a positive fraction of coefficients of magnitude at least \(b_0/\sqrt{qn}\) with the same orientation throughout these rows.
The [scalar concentration bound (6)](../../claims/Yin_C_F0398_v1.md#proof) is uniform in the center and in the remaining coefficients outside a deterministic set of \(o(n)\) rows.
In each fixed row other terms use distinct entries, and different rows use disjoint unordered pairs.
The other orientations may vary with the row because the copied component tests remain linear in the same \(2(d\delta+\alpha)n\) or fewer real parameters, including the translation.
The permutation estimate therefore permits the exponent \(A_0\) first, the small dimension allowance next, and the row threshold \(b_1\) last.
Intersecting the resulting large rows with the marginal and residual bounds gives the cap in (7) with \(c\le c_3a_*\) sufficiently small.

For the two Hermitian marginals the factors \(1\) and \({\rm i}\) on the upper entries preserve the second moments and (L-off).
The two half-combinations give both triangles, with the singular count obtained by intersecting the two good right singular subspaces and then restricting.
All global input estimates are used as implications and paid once.
In particular the bound on the sum of the truncated within-interval squares holds before restricting to any old square.
After each old square loses its own large-entry rows, its remaining within-interval sum of squares is bounded by that same sum, without using any fresh edge to define its erasures.

### Cell ranks and the projected drift

The spectral gap leaves at least half the trace on nonzero cells.
The cap forces those cells to occupy at least \(n/(2M^2)\) sites, and the approximating projections have exactly the same cell ranks.
This occupancy restriction on the rank patterns is what permits (6) with \(\sqrt2 M\) throughout the net argument.
The group covariance average has a convex representation on at most \(d_1^2+1\) groups in the real Hermitian space.
Their sum dominates that average.
The vector and projection replacements cost at most \(2\epsilon+\sigma\epsilon\) per cell in (8).
For fixed \(k,c_4\), the logarithmic cost divided by \(n\) is \(O_{k,c_4}((1+\log h)/h)+o(1)\).

For fixed sets and centers the old projection is determined by the frozen square and the previously allowed data.
The three losses beyond the plane image are at most \(\zeta n\) each, including the deletion of \(U\).
The trace of a spectral projection loses at most one per deleted dimension even when the projections do not commute.
This proves (9).
For (10) the discarded left singular directions of \(X_{jt}^I\) are killed after applying \(N_{jt}\).
The remaining scalar factor has norm at most 8 and commutes on the tensor product with the channel projection.
The weighted sum of the resulting squared channel norms is exactly \(\operatorname{Tr}(\mathcal P_R\Phi^I)\) because \(N_{jt}\) vanishes in the interval of \(t\).
For \(w_t<\kappa\), each projected summand has squared Hilbert–Schmidt norm \(O(d\kappa n)\) by its column rank and the same truncation.
Separating the local term before Cauchy–Schwarz over the \(2kg\) other terms keeps \(C_5\) independent of \(k\).
One can therefore fix \(k\) after \(\lambda,\zeta\), then \(\kappa\), obtaining a noise trace of at least \(2\lambda\zeta n/(1+C_k/\kappa)\).
There is no dependence on the later mesh or spectral gap index.

### Fresh rows and recovery

For each fixed center, scaling by \(\sqrt n\) cancels the entry variance.
Distinct rows have independent fresh entries even after the old exposure.
Terms within an interval give positive semidefinite covariance and each other cell has constant orientation in that row.
Equation (8) thus gives the stated covariance lower bound since \(|O_t|/n\le1\).
Bounded norm and the noise trace give linearly many eigenvalues bounded below before the factor \(\sigma\), and choosing \(c_4\) small absorbs the mesh loss.
The sum of the real covariance and its rotation by \({\rm i}\) is the realification of the complex covariance.
Intersecting their low spectral spaces proves the required real eigenvalue count even for singular row laws.
The Gaussian lower tail can consequently have any prescribed fixed exponent by reducing \(c_8\).

The cap on the centers bounds each scaled summand by \(CM|X_{j,il}|\).
Summing (L-off) over rows and discarding a deterministic set of \(o(n)\) rows gives the uniform Lindeberg condition at every fixed accuracy.
The [row comparison](../../claims/Yin_C_F0399_v1.md#cross) applies also along subsequences with singular limiting covariances.
Use independent row couplings before choosing \(R\).
The two relative approximation errors are controlled by \(c_4\sqrt{\sigma}\) and \(\sqrt{d_1/h}\), so choosing \(h\) large and then \(a_*\) small works for every tier.
Enlarging the erased set kills all mismatch coordinates and decreases the projected norm.
The union over deterministic \(R\) avoids conditioning on any realized mismatch pattern.
The factors \(3^n 2^{3n}e^{(C_1+1)n}\) fit the chosen exponent.
The estimates are per size, allowing arbitrary coupling across sizes.

Finally take the combined map projected off \(\mathcal E\) as the map in the inverse argument.
Its rank is at most \(qn\).
The Gaussian second moment test at fraction \(\theta/8\) bounds the number of large inverse blocks, including every block that sees the kernel after sufficiently large kernel scaling.
On the other sites the restricted Moore–Penrose inverse recovers all inputs simultaneously and has norm at most \(n^{3/2}\le n^2\).
The exceptional sites and inverse may vary with the test.
No claim of recovery on the exceptional sites or of Task completion follows.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordered array](../../claims/Yin_C_F0717_v1.md#statement) | Both conclusions with the stated compact family, lists, deletions, translations and coupling. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0717_v1.md#argument) | Whole proof, including (4)–(6), the threshold and the order of constants. |
| [Finding](#finding) | [Large inputs](../../claims/Yin_C_F0717_v1.md#cap) | Common events, opposite rows and rescaling to (7). |
| [Finding](#finding) | [Cell covariances](../../claims/Yin_C_F0717_v1.md#planes) | Occupancy, selection of columns and (8). |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0717_v1.md#old) | Rank losses, (9)–(10), local error and noise trace. |
| [Finding](#finding) | [Fresh rows](../../claims/Yin_C_F0717_v1.md#cross) | Covariances, erasures, probability bounds and linear inverse. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of singular evaluations only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Averaged (L-off) with unit raw second moments and zero diagonal. |
| [Finding](#finding) | [Inverse statement](../../claims/Yin_C_F0700_v1.md#statement) | Per-test meaning, domain and norm of recovery. |
| [Finding](#finding) | [Input estimates](../../claims/Yin_C_F0399_v1.md#proof) | Items 1 and 3 for both Hermitian marginals. |
| [Finding](#finding) | [Cap argument](../../claims/Yin_C_F0700_v1.md#cap) | Conditional parameter count with translations and arbitrary fixed exponent. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0428_v1.md#rows) | Permutations and real hyperplane counts for the adapted row tests. |
| [Finding](#finding) | [Scalar estimate](../../claims/Yin_C_F0398_v1.md#proof) | Concentration (6) at the large-column threshold. |
| [Finding](#finding) | [Column selection](../../claims/Yin_C_F0700_v1.md#planes) | First gap, covariance averaging and nets. |
| [Finding](#finding) | [Old equations](../../claims/Yin_C_F0700_v1.md#old) | Projected truncation and trace identities at the adapted interface. |
| [Finding](#finding) | [Gaussian comparison](../../claims/Yin_C_F0700_v1.md#cross) | Realification, exponential lower tail and fixed-set union. |
| [Finding](#finding) | [Row coupling](../../claims/Yin_C_F0399_v1.md#cross) | Uniform fixed-accuracy comparison including singular limits. |
| [Finding](#finding) | [Inverse argument](../../claims/Yin_C_F0700_v1.md#inverse) | Gaussian block test, kernel projection and simultaneous recovery. |
