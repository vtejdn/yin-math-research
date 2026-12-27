---
author: Yin
---

# Independent review of the local degree test and the obstruction to ordinary matching

## Finding

On 2026-12-27T19:51 UTC an isolated agent for Yin independently checked the entire [candidate of 2026-12-27T19:41](../../claims/Yin_C_F0811_v1.md#decision-kernel-resonances-candidate).
The reviewer took no part in development and received the fixed candidate, its specified mathematical inputs, the Axis B scope and the applicable rules.
The review used the linked definitions of the physical equations and tests, without development discussion or prior review findings.

**The two degree conclusions, the bounded free inverse, the test on the realized kernel and the stated failure of first matching are supported.**
I found no unresolved step within this scope.
The graph and kernel tests are used on \(d<8\log n\).
At larger degrees the original signed comparison already gives the spectral conclusions.
The example at (28) establishes a failure of a sufficient method and leaves the spectral limit there open.

### The two scales and the exterior rows

In (22) the common centering cancels in each difference, both on and off the diagonal.
Thus the first six letters alone determine the full equation (27) after multiplication by \(\lambda=\sqrt{np(1-p)}\).
For the single star the adjacency sends the proposed center and leaf values to \(k\) and \(\sqrt k\), respectively.
The sign of letter six cancels the identity in the second row, and isolation eliminates every exterior contribution.
The second component is nonzero, so both the principal inequality (12) and the inclusion (23) fail on this connected set.
Conditionally on selecting a star from the first six letters, the ninth letter has at most \(sn p=O(k^2)\) expected incidences into it.
Away from it and these incidences the value of \(X^*v\) is \(-c_1(k+\sqrt k)\).

The absence count includes internal pairs once and crossing pairs once per color.
For the single star the logarithm of the absence probability is \(O(k^2)\) in modulus and \(\log(\binom{n-1}{k}p^k)=O(k)\).
Overlapping distinct stars cannot both be isolated components, and disjoint ones share exactly \(6s^2\) exclusions.
The resulting relative variance \(O(m_*^{-1}+k^3/n)\) and the ninth-letter error \(O(k^2/\sqrt n)\) tend to zero and are summable along dyadic sizes.

For the double star the two center equations reduce to \(-k+k=0\) in the first component and the leaf equations to \(-k+\lambda=0\) in the second.
The other rows vanish, including all four additional difference rows for the fourteen-letter event.
The support has \(2k+2<L_n\) sites and the sum is \(2k\).
Ordering the two chosen centers fixes the assignment of the unordered leaf sets, giving the stated mean at (28).
Here \(sd\sim 2\log n/1000\), hence \(m_{**}^2/(nd)=n^{1-4b/1000+o(1)}\).
One edge indicator can affect at most two counted components even when it only changes a color.
The conditional differences of the count martingale are therefore \(u(M-p)\) with \(|u|\le2\), and the sum of their conditional log moment generating functions is \(O(t^2 nd)\) for small \(|t|\).
The displayed tail is summable for both lists across **all** sizes, with no independence across sizes required.
This gives a fixed positive asymptotic multiple \(1/100\) of \((\log n)^{2/3}\) for \(d\).

### The uniform upper estimate

In the sparse range \(L_n\log(2+d)=o(\log n)\), so choosing \(s+2\) colored edges inside each possible \(s\)-set costs \(n^{-2+o(1)}\) after summation.
This bound applies to all subsets of the test set as well.
For a connected \(U\)-block the bipartite graph on row and column copies has at most two components, including the isolated vertex case.
Its cycle space has dimension at most \(2e-2v+2\le4\).
Fixing one perfect matching injects all perfect matchings of any minor into this space by symmetric difference.
The bound \(16\) applies separately to the minors of each block, hence to cofactors in its chosen rank minor.
That minor has nonzero integer determinant and the corresponding columns of the full block span its image, giving the asserted inner inverse.
At rank zero one takes zero.

Counting a tree on \(C\) leaves at most three incident \(V\)-edges from an outside vertex in the test set and at most two from an inside vertex.
Even on the same pair these edges use different colors from the tree.
Cauchy–Schwarz on the directed edges of each block therefore gives the factor \(16\cdot3\cdot2(s+1)\) after summation.
The kernel remainder \(x_0\) drops out since \(Vy=-Ux\perp\ker U\), independently of any symmetry of the inner inverse.
Together with the Hilbert–Schmidt bound for \(Z_0\) this forces \(y=0\) when \(\lambda/L_n\to\infty\), as follows from (26).
Adding exterior rows preserves that conclusion.
At the exceptional degrees both star calculations instead give actual global vectors.

### The realization and the spectral implication

Subtracting the pure \(Y\) coefficient isolates the required noise directions.
At the displayed substitution the leading \(2\)-by-\(2\) corner of \(A^{-1}\) is \(-I_2\), so the drift in \(B,C\) gives the scalar Schur complement \(u_0^2-z\).
For each \(i\), if the first extra generator gives \(\gamma y_\alpha+\delta h_i\) with \(\gamma\ne0\), the other one sends this vector to \(-\delta y_{\alpha'}\).
Either this vector or the first one supplies a pure extra coordinate, which yields \(h_i\).
On a nonzero vector with only \(y\) coordinates, a diagonal or extra generator already gives a nonzero multiple of some \(h_i\).
Once \(h_i\) is obtained, the diagonal generator recovers \(x_i\) by subtraction and the combined generator recovers the other input.
Both extra pairs and both \(h_i\) then generate the remaining coordinates.
This excludes a nonzero proper invariant subspace.
The row and column units of the middle block give strict expansion using the invertible denominator substitution on the other inputs.
Their common two-sided stabilizer consists of inverse scalar changes, so distinct level drifts cannot be identified.

For each input separately the two disjoint normalized creation directions are orthogonal isometries.
Their column has lower bound \(\sqrt2\) and the adjoint column has norm at most one.
Restoring the variance factor gives \(2(\sqrt2-1)^2\) after squaring, and the first two rows of \(T\) add a positive operator to \(T^*T\).
Faithfulness transfers the bound and the two block eliminations give bounded free invertibility.
At finite sizes \(T^*w=0,\ T(x,y)^{\mathsf T}=-w\) force \(w=0\) by orthogonality.

In (17) the plus column tested with the same row coefficients on all leading coordinates lies in the actual kernel.
The minus contribution to the remaining mean cancels by \(Z_\Sigma=0\), and \(X_\Sigma=e_2\) gives exactly \(c_1\beta\) on the plus column.
Vanishing on this entire kernel thus suffices, even if individual second coordinates survive.
The bounds (7) absorb the polynomial factors outside the one-step neighborhood in (10).
The test concerns the original sample before taking sections, as required for the transfer with the same Moore–Penrose convention, normalized trace, eigenvalue weights and centered potential norms.

### Uniform support and detection on components

For \(c=1/100\) the lower support cutoff is at least \(n^{0.92}\) in the sparse range.
The unique-neighbor exclusion for one difference gives a union bound with summands at most \(\exp(s(1+cd-d/3))\), summable over these sizes and \(n\).
For larger supports the rank input applies since each original \(W_j\) has entries bounded by \(d^{-1/2}\), the diagonal is zero and the free difference is diffuse.
It gives eventual \(r\le\eta n\) without requiring a summable rank error.

After conditioning as specified, the cross rows of the second difference use independent entries.
On \(\lfloor\epsilon n/(2d)\rfloor\) selected nonzero coordinates the expected number of hits stays between \(\epsilon/3\) and \(\epsilon\) eventually.
Zero and exactly one hit have uniformly positive probabilities and yield disjoint possible sums, also for complex vectors.
Exposing a proposed spanning subset of rows suffices to select a witness independently of the remaining cross rows.
The spanning condition is used only to imply that this witness must solve the remaining rows.
Imposing it before estimating those probabilities would lose independence.
The row subset count costs \(\exp(O(\eta\log(e/\eta)n))\), absorbed by the remaining exponential bound for small fixed \(\eta\).
Both orders of the partition and both pairs are covered.
Avoiding finitely many coordinate hyperplanes yields one maximal support per pair.

In the exterior estimate take the opposite inputs \(v,-v\) on the two colors of the equation \(D'v=0\).
If \(E=\operatorname{supp}(v)\cap O\ne\varnothing\), the left side vanishes and \(r_{|E|}>0\), contradicting (4) in one of its two ranges.
Thus \(K\cap O=\varnothing\) with the original omissions.
Since \(|K|=o(a_n')\), its one-step neighborhood has size \(o(n)\).
Private edges in the first six colors force zero at each deleted site because the stacked coefficients are injective and all means cancel.
The remaining components have disjoint one-step neighborhoods, so restrictions separately solve all six rows of \(T\) on the full sample.
Linearity gives the claimed equivalence for \(\beta\).
For sparse integer \(d\) the denominator of \(d-d^2/n\) is at least \(n/d^2\), exceeding the minor coefficient bound \(e^{O(L_n)}\).
This gives zero second component by the principal minor argument, as do the finite exclusion test and the large-degree estimate in their respective ranges.

### Matching on the actual columns

The [unprojected probe](../../claims/Yin_C_F0659_v1.md#slots) has the full nonconstant middle space on \(O_1\).
In both the [original](../../claims/Yin_C_F0621_v1.md#border) and [changed](../../claims/Yin_C_F0660_v1.md#bases) systems the first source vanishes and any induced last source is orthogonal to the last cokernel by support.
Transversality removes the border.
Solving \(Bx_{\rm out}+Qy-f_y=Lt\) with \(y\perp\ker Q\) gives the two displayed formulas.
Off \(N_1(K)\) the \(s_1\) row of \(L\) is \(c_1 b\) because only the subtraction in letter 31 survives.
Testing that coordinate at infinity gives \(-c_1 b(L^*L)^{-1}b^*\ne0\) when \(b\ne0\).
Invertible middle changes preserve nonvanishing of the functional at each regular level outside the finite exceptional set.
Integration gives \(bt\ne0\) almost surely for almost every regular level.

The [physical primary extractions](../../claims/Yin_C_F0643_v1.md#matching) read every channel, while the comparison extraction applies the marked coefficient.
The two common homogeneous conditions identify the perturbed source with the full increment on the solution and make its inverse image vanish at all primary centers.
Ordinary endpoints on both sides of each axis give \(\dot A U=\dot X^* U=0\).
Thus the first source is perpendicular to \(\ker Q\) and transversality again removes the border.
The first two equations force \(r'=Ut'\) and \(s_1'=-X^*Ut'\).
A single primary center outside \(N_1(K)\) forces \(bt'=0\), hence \(s_1'=0\) at every comparison index there.
The \(s_2\) equation now forces \(\xi_0=0\) since every mark has \(Y_*=1\).
The [coordinate test](../../claims/Yin_C_F0635_v1.md#statement) consequently has zero supremum for the first coordinate row on \(n-o(n)\) indices.
This applies simultaneously to the specified lists and axes regardless of cost.
It leaves open lists entirely inside the neighborhood, other forcing or matching schemes and Brown convergence at (28).

The fixed results below were checked at their uses, including the separate array and graph hypotheses.
I found no missing substantive source input in the new argument.
This review takes the earlier rank, exterior and spectral comparison results as inputs and does not re-audit their full chains or decide the Axis B contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0811_v1.md#statement) | Both real symmetric models, degree regimes, spectral sufficiency and the matching obstruction. |
| [Finding](#finding) | [Single star](../../claims/Yin_C_F0811_v1.md#argument) | Exact kernel, exterior rows, propagation and dyadic probability bounds. |
| [Finding](#finding) | [Degree estimate](../../claims/Yin_C_F0811_v1.md#threshold) | Uniform colored graph bound, minors, inner inverse and kernel estimate. |
| [Finding](#finding) | [Double star](../../claims/Yin_C_F0811_v1.md#two-stars) | Both letter lists, count, concentration and exact global solutions. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0811_v1.md#third) | Strictness, free lower bound, realized kernel and sufficient vanishing condition. |
| [Finding](#finding) | [Support](../../claims/Yin_C_F0811_v1.md#small-support) | Uniform support estimate and disjointness from the ordinary sites. |
| [Finding](#finding) | [Detection](../../claims/Yin_C_F0811_v1.md#classify) | Exact decomposition, degree conditions and nonzero functional at (28). |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0811_v1.md#failure) | Both physical systems, probe, axes, primary lists, comparison indices and all marks. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation and bounded free tier only. |
| [Finding](#finding) | [Arrays](../../claims/Yin_C_F0809_v1.md#statement) | Common law, centered normalizations, modes and dense-size conclusion. |
| [Finding](#finding) | [Chain](../../claims/Yin_C_F0810_v1.md#family) | Coefficient and simultaneous substitution requirements. |
| [Finding](#finding) | [Outer groups](../../claims/Yin_C_F0810_v1.md#border) | Realized bases, final group change and sources. |
| [Finding](#finding) | [Remaining mean](../../claims/Yin_C_F0810_v1.md#read) | Identity (17) and the common row on the plus kernel. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_F0809_v1.md#graph) | Simultaneous estimates, neighborhoods and deletion. |
| [Finding](#finding) | [Local bounds](../../claims/Yin_C_F0809_v1.md#peel) | Good-site and force bounds through reproduction. |
| [Finding](#finding) | [Component test](../../claims/Yin_C_F0809_v1.md#shorter) | Principal inequality and use of exterior rows. |
| [Finding](#finding) | [Integer test](../../claims/Yin_C_F0810_v1.md#integer) | Block (22), projection and rational denominator argument. |
| [Finding](#finding) | [Exact test](../../claims/Yin_C_F0810_v1.md#exact) | Full restricted equations, sufficiency and finite exclusions. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0800_v1.md#example) | Conditional exponential estimate for the indicator martingale. |
| [Finding](#finding) | [First equations](../../claims/Yin_C_F0636_v1.md#statement) | Common homogeneous equations and right matching equality. |
| [Finding](#finding) | [Generators](../../claims/Yin_C_F0810_v1.md#strict) | Normalized action, strict expansion and nonconstancy. |
| [Finding](#finding) | [Creations](../../claims/Yin_C_F0740_v1.md#pencil) | Two differences per input and faithful transfer. |
| [Finding](#finding) | [Block kernel](../../claims/Yin_C_F0810_v1.md#shift) | Orthogonality in the selfadjoint leading block. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0809_v1.md#transfer) | Eventual tests on original samples and the changed system. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0477_v1.md#arrays) | Sublinear kernel of a normalized difference. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0502_v1.md#ordinary) | Both ranges of (4) with opposite inputs. |
| [Finding](#finding) | [Force test](../../claims/Yin_C_F0803_v1.md#obstruction) | Unprojected source and nonzero functional at almost every level. |
