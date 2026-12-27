---
author: Yin
---

# Recovery of the signed sum and both weighted terms on ordinary sites

## Finding

At 2026-12-27T04:19 UTC an isolated agent outside proof development reviewed the whole [statement](../../claims/Yin_C_F0684_v1.md#statement) and [argument](../../claims/Yin_C_F0684_v1.md#argument) of Yin_C_F0684_v1 in the [candidate decision](../../claims/Yin_C_F0684_v1.md#decision-three-observations-candidate).
This initial review used the fixed candidate, the listed mathematical inputs and necessary linked definitions, without development dialogue or previous findings.

**Verdict.** Both (3) and (4) hold under the stated hypotheses, including zero weight and repeated use of the same input.
I found no gap requiring repair.
I checked the cited results at their interfaces below, taking their underlying theorems as inputs.
The estimates concern ordinary sites in the singular denominator problem and leave convergence of the Moore–Penrose evaluations open.

### Common preparation and the projected discrepancy

The deterministic diagonal gauges preserve independence within each size, Hermitian symmetry, entry moduli and the diagonal conditions.
The fitted shifts use only the diagonals and deterministic data.
The [finite equations](../../claims/Yin_C_F0679_v1.md#statement) therefore apply with a fixed rational strict first tuple and noisy strict lower lists independent of the level, including the small drift changes on the common minus list.
The reduced equations put the variable couplings and the fit \(G\) in the channel maps into these systems.
The first systems have uniformly bounded noise left inverses on the regular compact sets, and the second systems can be fixed given the auxiliary data.
For \(0<\rho<\min(\eta/3,1/4)\) the all-site estimate thus serves the three systems on one event.
Its two orientations require no independence between \(W\) and \(Z\).
The fitted independent spans, their conjugates and the failed endpoints have the required dimension and exposure bounds.
On further restriction, extend any test input by zero and restrict a closest translation to the new output sites.
This preserves the projected upper bound when the new translation space contains the restricted one.
The eventual norm estimates hold throughout the regular compact sets for arbitrary coupling across sizes.

Write \(\Pi\) for projection off \(\mathcal E\) repeated in the output channels.
The change from the actual minus equation to the common one adds exactly \(\mathcal D y_-\), since its drift changes by \(R-\sum_{j>0}\delta_jH_j^-\).
For \(\zeta<1\), summing (7) of the drift fit against the bounded basis functions gives \(\|\Pi\sum_{j>0}\Delta_j\otimes K_j\|\le C n e_*\).
If \(M_j=L K_j N\) in the original coordinates, then \(\sigma_jM_j^{\mathsf T}=\tau N^{\mathsf T}K_jL^{\mathsf T}\), so both lists inherit this bound by channel multiplication.
The [denominator corner](../../claims/Yin_C_F0621_v1.md#statement) gives it for \(Q_j\).
Since \(\overline{\Delta_j}=-\sigma_j\Delta_j\) and \(\Pi\) commutes with conjugation, conjugating the sum for \(Q_j\) gives the bound for both outer minus blocks \(\sigma_j\bar Q_j\).
The [links of the unbordered pencil](../../claims/Yin_C_F0628_v1.md#actions) have no noise.
All further changes, the output surjection and a right inverse of the input surjection act on the channel factors by the same bounded maps for every \(j\).
This proves (5) after adding \(R=O(h_*)\).
For \(\zeta=1\) the ordinary \(O(n^3)\) letter bound suffices.

### Sparse sources and the common input

In (6) the measured rows on \(w_+,w_-,w_c\) are respectively \(\zeta s_+,\zeta s_-,s_++s_-\).
The first two equations with sparse forcing give the individual bounds in (7).
The third equation costs at most \(C n^3\|\zeta y_-\|\) beyond the sparse sources after projection, and \(\zeta y_-=L_-w_-\).
Thus (7) follows by another all-site estimate, with the polynomial loss absorbed.
The signed target differs from \(L_cw_c\) by a channel map of norm \(O(h_*)\) on the reduced inputs, with \(h_*\le C\zeta\) eventually.
The individual identities for \(\zeta y_\pm\) give (3), including when the two unweighted observations cancel.
At \(\zeta=0\) the projected residual and target error both vanish exactly.

For (4), discarding at most \(r\) large right singular directions of \(\mathcal L_P\) and imposing \(\pi_{P^3}((\mathcal L u)|_I)=0\) costs at most \(r+3\dim P=k-1\) dimensions.
On this subspace each test supported on \(k\) sites in \(O_1\) satisfies (7) with observation norm at most \(M\|u\|\).
Projection of (6), using (5) once more for the common equation, bounds the three projected forces in (8) by \(e^{C(\log n)^2}M\|u\|\).

Let \(J\) extend scalar inputs by zero from \(O_1\), and let \(U\) have \(k\) orthonormal columns in \(\ker(\pi_{\mathcal E}J)\).
There is room since \(|O_1|-\dim\mathcal E=n-o(n)\) and \(k\le m_n=o(n)\).
Expanding \(\det(U^*U)=1\) as the sum of squared maximal minors gives a set \(S\) of \(k\) rows with \(|\det U_S|\ge\binom{|O_1|}{k}^{-1/2}\).
For \(a\) supported there,
\[
 \|\Pi Ja\|\ge\|U^*a\|=\|U_S^*(a|_S)\|
                  \ge|\det U_S|\,\|a\|,
\]
since \(JU\) is isometric with range orthogonal to \(\mathcal E\) and \(U_S\) is contractive.
For each channel \(t\), some unit input \(a\otimes e_t\) on these sites survives the codimension cut.
For each force coefficient \(C'\) in (8) its projected norm on this input equals \(\|\Pi Ja\|\,\|C'e_t\|\).
This gives (9) before projection by the binomial bound and fixed channel count, even for \(M=0\).
Both roles use this same test input throughout.

### One family of spaces for all levels

The two individual reconstructions use \(P\) and zero extra equation space.
Taking scalar coordinate images costs a fixed factor and permits arbitrary channel maps acting identically at all sites.
Consequently \(\zeta y_-\) is within \(e^{C(\log n)^2}b(u)\) of the copies of \(V_-\).
For \(\zeta>0\), the image of an approximant under \(\mathcal D/\zeta\) lies in copies of \(U_*\) regardless of its size, while the error costs at most \(C n^3\) times the approximation error after projection by (5).
For \(\zeta=0\) the residual already lies in the translations.
The common reconstruction may use \(U_*\) because the all-site estimate holds for every extra space, including spaces chosen from the sample.
The scalar space \(U_*\) has dimension at most \((1+2g)\dim V_-\), and passing to channel copies costs a fixed factor.
This gives the second logarithmic factor in dimension, and the signed target error transfers through the bounded map \(R_c/\zeta\) on the weighted inputs whenever \(\zeta>0\).
Together with (9) this yields (4), with zero output space when \(P=0\).

The sparse test subspace and its minor enter no reconstruction space.
The initial inverse can be selected by testing finitely many deletion sets using the kernel and the norm of the restricted Moore–Penrose inverse.
The exterior step tests kernel blocks and inverse row norms independently of the level.
The final coefficient spans use all the boundedly many minor formulas, each with numerator degree \(O(1+\log n)\).
These finite choices give a measurable family indexed by \(I,P\) before probes when the preparation excludes them.
If \(I,P\) themselves are selected using probes, evaluation at those indices need not be independent of the probes.
For (3) one may instead add the allowed independent columns and their conjugates masked off \(A\) before restriction to \(O\), preserving \(T\).
The two versions use their respective translations in (1).
Finite lists of rows cost only finite intersections of events.

**Source scope.** The cited fixed inputs cover the non-elementary steps used here.
The coordinate minor calculation is explicit above.
I found no missing substantive source for this deduction.
Priority and an independent audit of the full chain of earlier results were outside the review scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0684_v1.md#statement) | Both estimates, all three measurements and targets, weight endpoints, quantifiers and probe choices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0684_v1.md#argument) | Whole proof from the common preparation and (5) through (9) and the final simultaneous reconstruction. |
| [Finding](#finding) | [Three equations](../../claims/Yin_C_F0684_v1.md#three) | Sparse recovery and the signed target error on reduced inputs. |
| [Finding](#finding) | [Sparse tests](../../claims/Yin_C_F0684_v1.md#sparse) | Codimension and one coordinate restriction for all three force coefficients. |
| [Finding](#finding) | [Spaces](../../claims/Yin_C_F0684_v1.md#spaces) | Error after projection, dimensions, measurability and joint use over levels. |
| [Finding](#finding) | [Rational evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular denominator context only. |
| [Finding](#finding) | [Strict numerator](../../claims/Yin_C_F0671_v1.md#statement) | Signs, active letters and deterministic gauges. |
| [Finding](#finding) | [Reduced equations](../../claims/Yin_C_F0682_v1.md#statement) | Surjections, input recovery, drift correction, measured sums and fixed enlarged systems. |
| [Finding](#finding) | [Drift fit](../../claims/Yin_C_F0586_v1.md#field) | Equations (7) and (8), diagonal shifts, translations and error scale. |
| [Finding](#finding) | [All-site estimate](../../claims/Yin_C_F0680_v1.md#statement) | Both orientations, sparse and arbitrary extra spaces, masked columns and level uniformity. |
| [Finding](#finding) | [Sparse force](../../claims/Yin_C_F0647_v1.md#forcing) | Coordinate argument for a sitewise map after extension and projection. |
| [Finding](#finding) | [Exterior inverse](../../claims/Yin_C_F0680_v1.md#exterior) | Level-independent selections of recovered coordinates and inverses. |
| [Finding](#finding) | [Coefficient count](../../claims/Yin_C_F0680_v1.md#dimension) | Uniform spans and logarithmic dimension cost per reconstruction. |
