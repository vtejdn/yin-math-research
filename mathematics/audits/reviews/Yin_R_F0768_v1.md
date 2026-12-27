---
author: Yin
---

# Exterior bounds for matrices acting on whole random columns

## Finding

On 2026-12-27T14:21 UTC an isolated Codex reviewer for Yin independently checked the complete [candidate](../../claims/Yin_C_F0764_v1.md#decision-column-matrices-candidate) at its fixed first version.
I took no part in its development and worked from the statement and argument, the listed inputs and their relevant source passages, without development dialogue, defenses or prior review findings.

**Verdict.** The proof establishes (5) with the stated simultaneous quantifiers, including all finite widths and the additional assertion for fresh probes.
I found no mathematical gap or unresolved source obligation in this scope.
The probability estimate concerns failure intersected with (4).
The singular evaluation question of Axis B remains outside this conclusion.

### Conditional rectangle and row separation

Fix the supports first and sample under the prescribed conditional law.
For the long range one can also fix the chosen changes by conditional independence.
The two orientations of a crossing pair represent one variable, so exposing the two diagonal squares leaves independent variables in the rectangle, with (2) unchanged.
The spaces and offsets used in each test are already fixed at this stage.

For each selected large site the normalization gives squared Hilbert–Schmidt norm \(n\), with at most \(6C^2h\) lost inside \(F\).
The global bad count costs only \(o(nh)\) before thinning since \(h\ge m\).
In the projection loss the indicator of \(i\in I\) is independent of the span omitting \(i\).
After extracting its mean \(\rho\), enlargement to a common span of rank at most \(\delta n+b|I|\) bounds the loss by the squared operator norm times that rank for each \(D_p\).
Thus the expected loss is at most \(6\rho C^2(\delta+b\rho)nh\), leaving (7) for sufficiently small fixed parameters.
For \(v=D_pe_i\), the identity \(\langle v,P_i v\rangle=\|P_i v\|^2\) gives the claimed basis estimate even for intersecting \(V_i\)'s.
A positive fraction of the incidences in (7) have squared norm bounded below, so averaging over the \(b\) basis slots and using \(w_p\ge g^{-1/2}\) gives (8) with a single slot.
Zero spaces contribute no such incidences.

For each fixed subset and slot, \(R\) annihilates \(\mathcal N\) and its \(i\)-th row kills \(V_l\) for every other selected \(l\).
This gives (10) after the other rows are exposed.
Taking \(z=-\pi_U RY\) gives (9) since \(\|\pi_{U^\perp}R\|\le L_0\) and \(\dim U\le\|R\|_{\rm HS}^2/L_0^2\le n/L_0^2\).
Here \(U\) is fixed before sampling while \(z\) may depend on \(Y\).

### Unbounded coefficients and source checks

I checked and accept [BCH24, arXiv v2, p. 9, (4.8)](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) for the independent complex summands in (10).
It allows arbitrary disk centers and needs no centering or upper moment assumption.
For radius \(s>0\), on the cutoff,
\[
 \min\{1,|z'\Delta|^2/s^2\}
 \ge \min\{1,|z'|^2\}\,|\Delta|^2/(s^2+\gamma_n^2).
\]
Thus (2) and half of (8) give the required bound even for a disk enclosing the doubled square, since \(n\gamma_n^2/h=o(1)\) uniformly.
I checked the statement and complex reduction, taking the underlying real concentration inequality as established.

At most \((L_0u/t)^2n\) rows can exceed the prescribed width in (9).
The relaxed tests admit a first dense witness, fixed before the extra copies.
The expected number of extra passes is then at most \(|I_0|/4\).
After permutation a pattern with row counts \(q_i\) has probability \(\prod_i q_i/(L+1)^{|I_0|}\) of covering every original slot, at most \((2/(L+1))^{|I_0|}\) when \(\sum_i q_i\le2|I_0|\).
Enlarging the square by a sufficiently small common positive amount preserves every strict failure on the finite array.
The resulting open regions of \(H\le4(L+1)n\) hyperplanes in dimension \(D\) number at most \(\sum_{j\le D}\binom Hj\), by adding each hyperplane and counting the regions it cuts on that hyperplane.
Energy enters the probability estimate for the first witness on the copies and can be omitted from this count.
After choosing \(L\) for the desired rate and the union over subsets and slots, one can make the remaining logarithmic cost arbitrarily small relative to \(n\) since \(D/n\le12gb\xi+2/L_0^2+O(1/n)\).
The union covers choices of separating rows made using the coefficients.

### Exterior inputs and the omission

The sum of \(V_i\) for \(i\in F\) absorbs all reflected crossing entries from exterior columns.
The remaining exterior map uses only the complementary square.
Summing on normalized coefficient bases bounds its squared Hilbert–Schmidt norm by \(bC^2\sum_j\|X_j\|_{\rm HS}^2\).
Capping the number of removed singular directions before testing gives the required dimension for every sample and the residual bound \(L_1\) on (4).
The extra short-range removal costs at most \(6bga_nm=o(n)\).
Thus the union over \(F,S,h\) is legitimate before intersecting with (4).

Compression to the row span in the width coordinate preserves the Gram matrix of the scalar coefficient and translation rows, hence also the output norms.
At most \(ngb+n\) rows suffice.
The order statistic and the universal test (2a) can therefore be expressed with finitely many real quantifiers.
I checked and accept [Coste, October 2002, Theorem 2.6, p. 28](../../literature/pdf/Cos00--october-2002.pdf#page=29) for these formulas with parameters.
I read the projection and complementation argument, taking the projection theorem as established.
The first admissible short-range omission is Borel and uses no realized change values.

At the first crossing the disjoint sets give \(m/4\le\sum k\le5m\), and their translations all lie in the final space for the union of the auxiliary supports.
Each selected site's Gaussian squared norm \(W\) has mean at least one and second moment at most \(2(\mathbb EW)^2\), giving \(\Pr(W\ge1/4)\ge9/32\) by Cauchy–Schwarz.
The bounded count then gives a positive probability of \(\beta m\) large sites after doubling, without independence across sites.
On the final \(F\) all short-range changes vanish modulo the enlarged space.
On \(F^c\) each witness separately obeys (2a) by setting its other inputs to zero.
Independence and centering of the Gaussian multipliers eliminate cross terms even for different chosen changes.
After doubling, the expected sum of the three squared errors is at most \(20cm(1+L_1^2+C^2)\).
The squared sum of the norms costs at most three times this, so small \(c\) gives the contradiction to (6).
For a single violation in the long range the same bounds hold with \(k\) in place of \(m\) and the prescribed changes as offsets in (6), for every eligible omission.

### Masked probes

The first estimate in (2) of the contraction result supplies (1) on its image with \(C=\eta^{-1/2}\).
The Gaussian proof requires just this norm comparison, available for the extra space by taking \(\eta\) small.
With normalized squared Hilbert–Schmidt sum \(n\), the mask and output projection together lose at most \(n/4\), and the covariance norm is at most \(1/(\eta n)\).
The stated exponential moment bound and the net of size \(\exp(o(n))\) consequently allow the claimed exponential list of spaces.
For the sampled member the full exterior map has squared Hilbert–Schmidt norm at most \(2bC^2(C+gC^2)n\) on (4).
Hence the dimension of \(V\) is bounded by
\[
 \dim\mathcal L+d(|F|+|S|)+gb|F|+2bC^2(C+gC^2)n/L_2^2 .
\]
Large \(L_2\) and small \(\xi\) meet both the dimension and support count bounds.
The common mask, matrix space and full list are fixed before the fresh Gaussian draws.
Writing \(y'=f+r+\sum_l A_l Zg_l\), the Gaussian lower bound with constant \(c_0\) gives
\(\|f+r\|\le c_0^{-1}\|y'\|+(1+c_0^{-1})\|r\|\).
Squaring and summing transfers (5) with the same omission.
This argument covers the sampled member and permits dependence of the mask on its preceding data.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0764_v1.md#statement) | All assumptions, both ranges, finite widths, simultaneous choices and probability on (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0764_v1.md#argument) | Complete proof through the additional probe assertion. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0764_v1.md#separation) | Deterministic gain and a common slot in (7)–(8). |
| [Finding](#finding) | [Row tests](../../claims/Yin_C_F0764_v1.md#rows) | Singular directions, conditioning, concentration and uniform counting. |
| [Finding](#finding) | [Exterior restoration](../../claims/Yin_C_F0764_v1.md#outside) | Reflections, dimension bounds and the capped complementary map. |
| [Finding](#finding) | [Common choice](../../claims/Yin_C_F0764_v1.md#choice) | Measurability, Gaussian combination with differing changes and the long range. |
| [Finding](#finding) | [Probes](../../claims/Yin_C_F0764_v1.md#probes) | Fresh masked columns after selection for the sampled member. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Earlier exterior argument](../../claims/Yin_C_F0419_v1.md#exterior) | Disjoint supports and Gaussian combination. |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_F0763_v1.md#statement) | First estimate in (2) as an optional source of (1). |
| [Finding](#finding) | [Scalar comparison](../../claims/Yin_C_F0419_v1.md#direction) | Actual differences and copied-row pattern argument. |
| [Finding](#finding) | [Real quantifiers](../../claims/Yin_C_F0583_v1.md#convention) | Finite semialgebraic tests for omission selection. |
| [Finding](#finding) | [Gaussian estimate](../../claims/Yin_C_F0763_v1.md#gaussian) | Proof of (5) from the norm comparison and its conditional use for the full list. |
