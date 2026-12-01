---
author: Yin
---

# Independent review of the real alternating pencil with overlapping colors and drift

<a id="overlapping-alternating"></a>
## Finding on the ordinary logarithm at the prescribed center

Review performed on 2026-12-01T19:28 UTC for Yin.
The reviewer worked outside development of the overlapping-color and drift argument and had previously reviewed the original three-color moment comparison.
This review used the fixed v5 statement and proof, the necessary fixed dependencies, and no working draft, development correspondence or prior finding on this revision.
The formula for the finite free logarithm, the even marginal convergence in probability, the dyadic almost-sure convergence under every coupling and the all-size almost-sure limsup all hold as stated.
The centered finite pencil is exactly singular at odd physical sizes.
The argument assumes rank three for the real axial coefficient matrix, fourth upper moments and second diagonal moments, and it yields no polynomial lower bound for an individual least singular value.

### Congruence and the physical Dyson branch

The identity \(S[x]_\times S^{\mathsf T}=[(\det S)S^{-\mathsf T}x]_\times\), with \(S=(\det L)^{1/2}L^{-\mathsf T}\), changes the whitened coefficients to the original ones in the same \(g\) samples.
There are two determinant factors of \(|\det S|^N\), so normalization by \(3N\) adds \((\log\det C)/6\), also for the free normalized Fuglede–Kadison logarithm.
The real rotation aligning \(L^{-1}a\) preserves the covariance identity on \(\mathbb R^3\).
In circular basis the ordinary physical transpose exchanges the two circular indices as well as interchanging row and column.
It gives the stated diagonal self-energies and \(m_+=m_{\rm sc}(-d+i(\eta+c))\), \(m_-=-\bar m_+\), \(m_0=ic\).
The scalar equation for \(c\) has strictly increasing left side, with endpoint values \(0,+\infty\) for \(\eta>0\) and \(0,2\) at zero height.
At zero the left endpoint follows from atomlessness and dominated convergence.
Testing two brackets around its unique positive boundary root proves convergence of these solutions as height decreases.
The two imaginary-part identities give strictly contractive row and column maps after conjugating the difference of two positive-height solutions by their imaginary parts.
This proves uniqueness on the entire matrix space and selects the free Stieltjes branch.

At zero, \(2bc=1\) and \(|m_+|^2=(1+2c^2)^{-1}\).
The two self-paired off-diagonal entries have derivative multiplier \(|m_+|^2\); the other four have a two-step multiplier \(c^2|m_+|^2<1\).
On the diagonal, elimination of the two circular variables leaves \(1+2c^2\Re(m_+^2/(1-m_+^2))\ge 1/(1+c^2)>0\).
Thus the full complex derivative of the residual is invertible, the limiting root is isolated, and all its imaginary eigenvalues are positive.
The free mass in \([-t,t]\) is \(O(t)\) by the imaginary trace at height \(t\), and the free spectrum is compact.
The truncated scalar integral of \(\eta/(1+\eta^2)-\eta/(x^2+\eta^2)\) tends to \(\log|x|\); the mass bound permits removal of the small-height cutoff and compact support permits removal of the high one.
The trace averages the three channels and gives the displayed \( (2b_\eta+c_\eta)/3\).
At \(d=0\) the covariance of the identity is \(2I\), giving the stated variance-two semicircular value.

### Moving prefixes and the channel gap

Dividing a prefix by \(\sqrt{M/N}\) changes the fixed drift by \(O((N-M)/N)=o(1)\), uniformly for the \(O(N^{1/25})\) tested prefixes.
In the fixed-height Schur equation this contributes an additive deterministic \(o(1)\) to the inverse residual.
The fixed positive-height uniqueness, the residual gap on the compact zero-height annulus, and the grid continuity in the physical block proof then apply with the same constants for large sizes.
This step uses the residual in the Schur equation; multiplying the small resolvent height by an operator-norm perturbation bound would give a different estimate.
The independent base row, high-edge sampling, separate original diagonal and one full-array tail exception in the fourth-moment comparison remain valid for these fixed \(g\) colors.

For each fixed unit axial direction the two complementary color-coordinate rows are orthonormal, and a real rotation makes their constants \((\alpha,0)\).
The two free color combinations are free standard semicirculars.
If \(\|s_2h\|\le\delta\), then \(\|\ell_2^*h\|\ge1-\delta\); orthogonality of the creation ranges bounds \(\|\ell_1^*h\|\) by \(\sqrt{2\delta}\).
Completing the square in \(\alpha\) then gives the claimed positive lower bound for \(\|(s_1+\alpha)h\|\), uniformly in \(\alpha\); the complementary case already has second norm \(>\delta\).
Anderson's fixed Theorem 2 applies to the single squared-norm polynomial in the \(g\) original independent zero-diagonal colors including the fixed scalar drift.
Its hypotheses were checked at statement level for this real fourth-moment model; no independence is required of the two rotated matrices.
The finite core, scalar shifts, independent coordinate replacements and finite direction net give the prefix gap with the v3 probability budget.
The squared norm on a pure channel and the operator-norm guard then exclude concentration of a whole near-zero vector on any one channel.

### Fresh sites, endpoint variables and limiting modes

Standardizing the axial matrix gives \(WW^{\mathsf T}=I\); each actual edge is \(Wy\) with \(g\) independent original coordinates.
For a projected unit direction the variance is exactly the squared norm of the tested three-channel vector after applying \(W^{\mathsf T}\), hence equals the original axial variance.
The individual coefficient bound and local characteristic-function calculation apply to the \(gM\) independent raw variables.
The resulting small frame loses \(O(M^{-1/8})\) conditionally.
On a balanced split the edge mass is \(2\|Wy\|^2/N\) and has a positive probability to exceed \(c/N\); the union over all splits preserves the macroscopic singular-count estimate.
The on-site drift commutes with the site projection.
Thus transfer to the true inverse commutator and extraction of a matching in formal axial variables use all their original rank margins.

For a selected \(j\)-tuple of distinct sites, the degree \(j\) coefficient is a multilinear tensor.
Evaluating the substituted raw tensor on \(W^{\mathsf T}e_{a_1},\ldots,W^{\mathsf T}e_{a_j}\) gives the desired formal component.
Each preimage has \(\ell^1\)-norm at most \(\sqrt g\), proving a raw coefficient threshold \(\lambda g^{-j/2}\).
The site tuples were disjoint, so the resulting original-coordinate monomials remain disjoint, including after choosing one common axial output in the quadratic comparison.
The independent two-endpoint experiment and the fixed-degree real sign interval theorem yield \(M^{-1/4+o(1)}\) failure on the genuine fresh coordinate law.
The deterministic drift and original diagonal of the new site enter only lower-order terms.
All three gap remainders and true odd or even product restorations use the v3 comparisons, with finite fixed clipping and the pathwise upper-log estimate applying to the drifted Hermitian polynomial.
The original-law cumulative costs tend to zero through even sizes and are summable along dyadic sizes under every coupling.
Combining the all-size upper bound and the dyadic lower bound gives exactly the stated almost-sure limsup.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Overlapping alternating pencil](#overlapping-alternating) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Overlapping alternating pencil](#overlapping-alternating) | [Exact v5 theorem](../../claims/Yin_C_F0376_v5.md#statement) | Rank-three real coefficients, arbitrary alternating drift, moments, finite free value and all limit quantifiers. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Whole proof](../../claims/Yin_C_F0376_v5.md#argument) | Constant covariance change, moving prefixes, free physical root and original product experiment. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Congruence](../../claims/Yin_C_F0376_v5.md#white) | Original \(g\) coordinates and both determinant normalizations. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Drifted physical equation](../../claims/Yin_C_F0376_v5.md#dyson) | Circular transpose, all-height uniqueness, full boundary derivative and logarithmic integral. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Prefix and directional estimates](../../claims/Yin_C_F0376_v5.md#spread) | Triangular deterministic residual, shifted creation operators and true channel covariance. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Raw coordinate tests](../../claims/Yin_C_F0376_v5.md#mixing) | Same-site mixed dependence, tensor lifts and two-copy endpoint matching. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Fourth-moment input theorem](../../claims/Yin_C_F0376_v3.md#statement) | Real original entry laws, parity and ordinary-product modes transferred with replaced guards. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Ordinary comparison](../../claims/Yin_C_F0376_v3.md#return) | Gap remainders, errors and full normalized logarithm. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Native physical bound](../../claims/Yin_C_F0374_v2.md#statement) | High-censored block estimates and the original common exception. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Continuity of the physical equation](../../claims/Yin_C_F0374_v1.md#continuation) | Fixed-height initialization and isolation annulus for the small triangular drift. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Inverse commutator and coefficients](../../claims/Yin_C_F0376_v2.md#cubic) | Formal axial directions prior to substitution at quadratic and cubic transitions. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Fixed-edition spectral inclusion](../literature/And13/Yin_U001.md#and13-u001) | Self-adjoint polynomial of the original independent colors with two deterministic scalars. |
| [Overlapping alternating pencil](#overlapping-alternating) | [Real matching theorem](../literature/MNV16/Yin_U001.md#matching-rank) | Fixed degree two or three on truly independent fair endpoint selectors. |
