---
author: Yin
---
# Rationality of meromorphic cyclic coefficients under a linear \(q\)-difference equation

## Finding

On 2026-12-23T10:04 UTC an independent agent for Yin checked the whole [initial submission of C1390 v1](../../claims/Yin_C_A1390_v1.md#decision-initial) dated 2026-12-23T09:57 UTC.
The reviewer had no part in developing the proof and received the fixed proposal, access to the mathematical inputs at their invoked scope and the applicable rules.
The review excluded development discussions, defenses, strategies and prior findings on this submission.

**The proof establishes (2), its countable formulation using commutators with the stated events and both examples.**
I found no missing hypothesis or unresolved implication.
The conclusion for nonrational solutions is a necessary condition on the cyclic subgroup.
Existence under relative property (T) remains open in this argument.

### Group reduction and dilation

The Haar law makes every nonzero polynomial in \(h\) invertible in the affiliated algebra, so the regular closure contains the rational functions.
The countably many labels in the approximating sequence suffice by the [subgroup inclusion used by C547](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
On each right coset one has the same subgroup representation, preserving supports, relative inverses and rank.
For the countable subgroup, the strengthened finite test in C540 applies with the convention of C533.
In the induced representation the identity coset reduces \(h\), so a unit test vector there has distance one from the full fixed space if the inducing representation has no \(h\)-fixed vector.
This contradicts the \(1/4\) test and justifies using C547 (8)–(9) under the stated absence of a finitely generated witness.
The cyclic crossed product retains the trace, and the expected diagonal at every index equals the trace by conjugation by powers of the shift.

Twisting that shift by a phase fixes the event.
The compact path meets only finitely many relevant pole radii, with finitely many forbidden phases on its segments.
After cutting away those phases in arcs of total measure at most \(\delta\), uniform separation on the compact remainder gives norm holomorphy of the commutator on a connected tube.
The exceptional set in C852 cannot contain a unit subarc by the rectangle argument in C1374.
Thus the rank bound incurs at most \(2\delta\) at each of truncation and restoration, proving (4) even for initially unbounded coefficients.
The regular commutator rules apply to fixed rational modifications, and replacing \(h\) by its inverse preserves (3).

Shifting the summation index by \(m\) in C1388's absolutely convergent Gaussian series gives the factor \(e^{cm^2}z^m\).
The series is nonzero at \(1\), hence a unit almost everywhere on the circle, and its two infinite Laurent tails preclude rationality since it is holomorphic on the punctured plane.
The two commutator costs give \(2\epsilon_j\) uniformly over \(m\), contradicting the conditional mean in (5).
For a periodic rational function the coefficient of each Laurent power \(k\ne0\) at zero vanishes since \(q^k\ne1\).

### The two pole cases

Reindexing the dilations allows \(|q|=\rho>1\), and order zero already gives rationality.
Clearing finitely many poles keeps rational coefficients in (1).
After inversion if needed, the infinite positive tail forces \(B_m/\rho^{nm}\to\infty\) for each fixed \(n\), by testing any nonzero coefficient at a larger index.
At \(k+l\) the exponent comparison in (6) differs from the comparison of \(d_{l'}k+ml'\) only by bounded shifts.
Distinct integral slopes give at least the distance to the crossing in (7), and equal slopes cost at least \(m\).
Far out, equal highest degrees lead only to larger indices after choosing the largest such \(l\), so the supremum term with factor \(C_1\rho^{-m}\) can be absorbed.
This gives a summable bound there, while the finitely many geometric peaks, the \(O(m)e^{-cm}\) remainder and the negative tail give the claimed uniform \(\ell^1\) estimate.
The maximum therefore lies within bounded distance of a positive rational slope times \(m\).
Equation (8) controls displacement at that index uniformly in \(m\).
Taking \(A\) divisible by the numerators of all positive slopes makes each \(A/\sigma_m\) a bounded integer.
The bounded remainders in \(Am-(A/\sigma_m)k_m\) and then modulo \(A\) yield uniform invariance under all positive powers in contradiction with (5).

For infinitely many poles, inversion permits the outer end to be infinite.
The nonzero end coefficients make the companion transition invertible over the rational functions.
Away from its singularities and those of its inverse, the highest polar vector transforms by an invertible matrix in the same local coordinate at successive levels.
The products of the forward and inverse norm bounds cost \(e^{O(k^2)}\), giving both bounds needed for (10).
The residue multiplier for an order \(s\) term is \(-\lambda^t\binom{-t-1}{s-1}\), so the leading coefficient loses only a fixed factorial.
The reciprocal system gives the negative tail estimate even with an empty inner pole list.
Subtracting central principal parts preserves both tails of poles.
The disk estimate loses probability at most \(1/(2bL)\) per outer node, so one combination works for all \(bL\) nodes, and the fixed number of entries gives (11) uniformly.

### Finite matrices and the trace

Equal moduli occur within one annulus, leaving finitely many unit phase lists up to rotation.
On the scaled diagonal blocks the Euler derivatives at distinct nonzero nodes detect all indicated multiplicities.
For an off-diagonal entry the intervening midpoints give decay at least \(\Delta T|\alpha-\beta|/2\) in the negative exponent.
The nearest gap to the column block also gives at least \(\Delta(|i-c_\alpha|-p)/2\).
Splitting the exponent between these bounds absorbs the polynomial and makes the off-diagonal row and column sums uniformly small.
Undoing the scalings costs at most \(e^{2N\max\theta_\alpha}\), as needed in (12).

The opposite diagonal of each polynomial block determines its determinant independently of the shift.
The cofactor bound is therefore uniform in \(A\) apart from the displayed polynomial factor.
Pulling the first half of the annuli back through \(V^{\mathsf T}\) preserves the dimension \(p\lfloor L/2\rfloor\).
In units of \(RL\log\rho\) the negative logarithm of the lower bound is at most \(1+2k_0/L+1/4+o(1)\), while that of the error is at least \(2-1/4-o(1)\).
This leaves the margin claimed in (14).

The two conditional run probabilities approach \(1/2\) in \(L^1\) since the cost of extending either event to \(p\) consecutive indices is at most \(\binom p2\Pr(D_j\triangle hD_j)\).
For each sufficiently large fixed \(j\), translating the ergodic averages preserves their \(L^2\) errors, so both lists exist together with probability at least \(1/2\) for large \(N\).
The restrictions of \(D_j y_L(h)^* Q_j\) give the adjoint of (13) with the stated indices.
On the two exterior half-lines the retained translates span at most \((p+p')L'\) dimensions, and the squared geometric tails give the stated residual norm after choosing \(B\).
Intersecting the input space with the kernel of the retained exterior operator leaves at least \(pL/4\) dimensions.
Dividing the residual bound by (14) gives squared exterior mass at most \(\rho^{-RL}\) per unit image vector.
The measurable range projection dominates each such image projection pointwise.
Summing its interior diagonal and averaging therefore needs no measurable choice of basis.
Equation (15) gives a lower limit at least \(p\kappa/(16B)>0\) as \(N\to\infty\), independent of large \(j\), contrary to (11).

### Source completeness

I checked the cited project interfaces at the scopes below and found no unresolved source use.
[Bergweiler, arXiv:1912.09897v2, (1.1)–(1.2)](../../literature/pdf/Ber21--arxiv-v2.pdf#page=1) and [Theorem 1.1](../../literature/pdf/Ber21--arxiv-v2.pdf#page=4) concern Taylor asymptotics of transcendental entire solutions with polynomial coefficients, \(0<|q|<1\) and the specified growth.
I checked that statement for comparison only, without auditing its proof.
The estimates here handle Laurent coefficients directly and avoid the support restriction of C1373.
This review covers neither a general cyclic rationality assertion outside (1) nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1390_v1.md#statement) | Both directions of (2) under (1), the countable event test and the Gaussian and periodic examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1390_v1.md#argument) | Whole proof through (15), including both tails, conditioning, choices of constants, event probabilities and the trace contradiction. |
| [Finding](#finding) | [C533](../../claims/Yin_C_A0533_v1.md#decision-reviewed-relative-rigidity) | Finite-test convention for relative property (T). |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Strengthened finite test, crossed-product trace and rank costs of regular operations. |
| [Finding](#finding) | [C547](../../claims/Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Half-circle events, conditional expectations, (8)–(9), subgroup restriction and cyclic fiber model. |
| [Finding](#finding) | [C1374](../../claims/Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Circular arc consequence and truncation in the proof of (5). |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Exceptional set for rank below the supremum of a norm-holomorphic family in a finite tracial algebra. |
| [Finding](#finding) | [Ber21](../../literature/pdf/Ber21--arxiv-v2.pdf#page=4) | Equation (1.1), growth (1.2) and Theorem 1.1 for comparison. |
| [Finding](#finding) | [C1373](../../claims/Yin_C_A1373_v1.md#decision-reviewed-holonomic) | Future half-line support assumption in the finite section comparison. |
| [Finding](#finding) | [C1388](../../claims/Yin_C_A1388_v1.md#decision-reviewed-cyclic-gaussian-test) | Gaussian series convention and the realization hypothesis in its bounded torsion application. |
