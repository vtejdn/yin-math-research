---
author: Yin
---

# Visibility and a summable singular-value tail for ordinary strict pencils

## Finding

At 2026-12-16T01:44 UTC I independently checked the [F0502 v1 candidate of 2026-12-16T01:42 UTC](../../claims/Yin_C_F0502_v1.md#decision-cutoff-candidate) for Yin.
I was an isolated Codex reviewer with no role in developing the proof.
I formed my findings from the candidate, applicable rules, Task scope and necessary mathematical inputs before consulting the reviews of those inputs.
I received no development dialogue, strategy notes or proposer defenses.

The argument proves the site selection and both assertions, including the transpose and the stated probability and uniformity bounds.
The simultaneous assertion for arbitrary corrections is (1).
The tail estimate applies to each measurable choice made with the specified information, uniformly in the probability bound at individual deterministic points.
It leaves the first \(h_n\) losses and the integral on the exceptional area uncontrolled.
This finding covers an intermediate result for F0012 v4 and gives no Task completion verdict.

### Choosing the sites

The sum of the truncated diagonal squares over colors at each site lies in \([0,g]\), and the sum of their expectations over sites is \(o(n)\).
The variables are independent across sites and dominate the large-diagonal indicators.
At fixed positive tolerance the probability of exceeding that tolerance in the average is exponentially small by applying the exponential moment bound to the bounded variables.
This covers the initial count at \(m_n/2\) including a prescribed fixed interval, and permits a separate tolerance tending to zero in steps.

At fixed \(\sigma\) the comparison on at least \(\sigma n/2\) reserved rows in F0416 has exponent proportional to \(\sigma n\), which absorbs the support and pattern cost \(O_g(n\theta\log(1/\theta))\) for small enough \(\theta\).
The leakage estimate has exponential failure at that fixed row fraction.
The stacked Gaussian test is then a deterministic implication, with \(c_\sigma\) independent of \(\theta\).
Given the initial set, admissibility uses only the reserved rows and can be tested on countably many rational matrices, so the first choice and fallback use the claimed information.
For \(l>m_n\) the support has size at most \(6l\) and the good row error is \(o(1)/\sqrt{l/n}=o(1)\) uniformly at fixed \(\theta\).
The full exterior exponent absorbs the support cost at small fixed \(\xi_*\) and the union over \(l\), simultaneously for all eligible \(T\).
Thus the deterministic starting sizes can enforce failure at most \(n^{-j}\), \(m_n\ge j\) and \(1+c_\sigma^{-1}\le b\) in step \(j\), with \(\theta(1+c_\sigma^{-1})\to0\).
This gives all fixed polynomial rates and requires no coefficient choices.

### Frames of arbitrary width

Strict expansion rules out a common noise kernel line for \(q>1\), including for the transpose by duality.
For \(q=1\) nonzero noise suffices away from its exceptional zeros.
The two joint margins are uniform on the fixed regular compact set.
For a Schur complement the left cross block and the adjoint of the right cross block have the required range by Hermitian reflection.
For general \(K\), the free columns on \(T\) represent \(-Kv\) with no size cost in (4).
The drift and the remaining diagonals are bounded sitewise.
The first range misses \(J\) and the second can add \(J\) to the largest \(l\) sites since eventually \(|J|\le3l\) there.
Hence \(c_l l(r'_l)^2\le C f(l)\).
The logarithmic cost of iteration is \(O(b\sum_{l\le n}l^{-1})=O(b^2)\).
Subtracting the residual square \(e^{-2b^4}\) still leaves the asserted lower norm outside any permitted deletion.

For the \(q\) copies with coefficients \(u_i^{\mathsf T}\), the squared lower bounds add with weights \(\|u_i\|^2\) summing to one, as do the squared residual bounds.
The trace uses the bilinear pairing in (1).
Upon restriction, the lost columns on \(J\) and the restricted original correction both lie in the correction range for \(T\cup J\).
This omission has size \(o(n)\) on the scheduled events, hence fits the fixed allowance in F0495 after choosing its enlargement fraction below \(\xi_*/4\).
At least \(\eta n/2\) small observations survive if (1) holds at \(\eta n\) sites.
Taking \(U=0\) forces \(U'=0\), and the upper bound \(e^{O(b^2)}(e^{-b^4}+\sqrt n e^{-b^3})\) contradicts the lower bound \(e^{-O(b^2)}\) outside the enlargement.
All these events precede the choices of frame, functional, correction and point.
The proof uses only \(q\) copies regardless of \(h\).
Conjugating the arrays and transposing the tuple gives the second orientation, with the conjugate correction space by the condition on \(K^*\).
The two finite exceptional sets can be combined.

### Uniform probability at a deterministic point

For width \(d\) each site carries at most \(q\) squared mass.
Iterating after \(\lfloor d/(2q)\rfloor\) costs at most a fixed multiple of \(\log(eqn/d)\) in the second range and \(O(1+c_\sigma^{-1})\log^+(4qm_n/d)\) in the first.
If the starting index already exceeds the final one, monotonicity suffices.
With \(\gamma=1/(16(q+1))\), enlarging the threshold constants makes the total cost at most \(\gamma t/2\).
After subtracting \(d e^{-2t}\) the retained squared mass \(s^2\) is at least \(d e^{-\gamma t}/2\).
At \(\lfloor\xi_0 n\rfloor>m_n\) the same recurrence caps each remaining squared norm by \(O(s^2/(\xi_0 n))\), independently of the shrinking fractions.

This permits deleting \(A\) and \(\beta n\) sites at cost at most \(s^2/4\) for fixed small \(\beta\).
If detection fails, the dual margin gives a channel direction with total squared mass at most \(C n e^{-2\gamma t}\) on the retained sites.
The Gaussian selection and fourth moment clipping in F0416 then give a fixed cap after normalization, with directional mass at most \(C(n/d)e^{-\gamma t}\) and residual at most \(Ce^{-t+\gamma t/2}\) apart from the diagonal term.
The latter term has squared norm bounded by a constant times the scheduled truncated average.
The logarithmic threshold makes both other errors small even for \(d\) comparable to \(n\).

At width one the erased column images, including the free inputs on \(T\), are known in the old square for each fixed erasure and cross group.
The free inputs cost at most \(qg\) extra dimensions per erased site beyond the usual row and column deletions.
The projected drift trace is bounded by \(9g\) times the noise trace, so the compact expansion margin still gives linearly many covariance directions.
The real covariance comparison preserves a linear count even with singular entry laws.
The fixed erasure and net costs fit the Gaussian exponent before the cap is fixed.
For any such cap qualitative Lindeberg convergence gives arbitrarily small fixed coupling error probability uniformly on good rows, by the subsequence argument in F0399.
Independent row couplings then give exponential failure for too many errors.
The other common input failures there are exponential as well.
This verifies the claimed rate for each deterministic point with common constants, including adjoints.
At \(q=1\) the normalized retained covariance already equals one.
The simultaneous test for erasures avoids conditioning on their actual choice.

### Reverse exposure and excess

After the two revelations fixing \(T\) and the correction, edges within \(O\setminus A\) retain their product law.
On a violation the left vanishing constraints cost at most \(qj_k\) dimensions and the right ones including both additional projections cost at most \(qj_k+q^2+q\le k/2\) for \(q>1\).
For \(q=1\) each cost is at most \(j_k\).
Thus \(t_k\) dominates the visibility threshold with slack \(C'\) throughout.
Restriction of the right vectors preserves their norm and projection to the principal low space costs at most \(e^{-t_k/2}\).
The left test gives upper bound \(Ce^{-t_k/2+\gamma t_k}\) after division by the current block norm.
For \(q>1\) projecting away the frozen range leaves the ratio to the \(q\)-th power of the detection threshold at most \(2^q C e^{-7t_k/16}\).
For \(q=1\) the translated scalar test has relative radius at most \(2C e^{-t_k/2+2\gamma t_k}\).
Both permit conditional probability at most \(\beta/4\) by taking \(C'\) large and then \(n\) large.

Only fixed lists of distinct deterministic good sites need be counted.
In reverse order the principal projection and frozen offsets are known before revealing both directions of the new edges.
The simultaneous visibility event enters only in the lower count \((\beta n/2)^{j_k}\), since \(o(n)\) bad rows can be discarded and previous sites have zero left blocks.
The expected count is at most \((n\beta/4)^{j_k}\).
For \(k>h_n\), \(j_k\ge200\log n-1\) in both cases, so even \(qn\) times the largest bound \(2^{-j_k}\) is \(O_q(n^{-60})\).
Adding the common failures once gives \(O(n^{-40})\).
Measurability of the correction permits integration of the violation indicator on the compact chart.
The probability of area above \(n^{-10}\) is \(O(n^{-30})\), summable under any cross-size coupling, as is the single-point failure.

The first two terms of \(t_k\) have normalized excess bounded by the integral of \((C\log(2eq/x)+C'-H)^+\) on \(0<x\le q\), tending to zero.
The third contributes at most \(8q C_n m_n/n=o(1)\) even before taking excess.
Also \(C_n=O(b)\) yields \(t_{h_n+1}=O(b^2)\).
Transposition preserves all singular values.

### Sources

I compared the fixed reviews of [partial recovery](Yin_R_F0499_v1.md#finding), [joint margins](Yin_R_F0428_v1.md#finding), [the schedule](Yin_R_F0454_v1.md#finding), [ordinary restoration](Yin_R_F0420_v1.md#finding), [arbitrary drift](Yin_R_F0421_v2.md#finding), [erased columns](Yin_R_F0415_v1.md#finding) and [the rectangular and exterior power estimates](Yin_R_F0403_v1.md#finding) at the interfaces above.
I accept the recorded checks of [BCH24, arXiv v2, §§4.1–4.2](../literature/BCH24/Yin_U001.md#bch24-u001) for independent row sums, [Chi21, arXiv v1, §3, Theorem 3](../literature/Chi21/Yin_U001.md#lindeberg-array) for normalized positive-variance real projections and [Coste, Theorem 2.6](../literature/Cos00/readme.md#ordered-real-field) for the finite real tests in reverse restoration.
I found no unresolved source issue and did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordinary matrices](../../claims/Yin_C_F0502_v1.md#statement) | Full hypotheses, sites, corrections, (1)–(3), transpose and exceptional sets. |
| [Finding](#finding) | [Site selection](../../claims/Yin_C_F0502_v1.md#ordinary) | Complete argument from (4) and the schedule through both conclusions. |
| [Finding](#finding) | [All widths](../../claims/Yin_C_F0502_v1.md#spread) | Residual recurrence, deletion, trace copies and zero-space recovery. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_F0502_v1.md#tail) | Dimension bounds, visibility, conditional count, rates, area and excess. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off), (D-trunc) and coupling. |
| [Finding](#finding) | [Strict tuple](../../claims/Yin_C_F0493_v1.md#statement) | Algebraic evaluations, active noise and trace convention. |
| [Finding](#finding) | [Application](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intermediate comparison scope only. |
| [Finding](#finding) | [Exterior ranges](../../claims/Yin_C_F0416_v1.md#choice) | Both constants, measurable choice and uniform verification. |
| [Finding](#finding) | [Schedule](../../claims/Yin_C_F0450_v1.md#choice) | Fixed-fraction rates and deterministic starting sizes. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_F0424_v1.md#pairs) | Joint margins in both orientations. |
| [Finding](#finding) | [Drift](../../claims/Yin_C_F0417_v2.md#spread) | Recurrence, diagonal cost and new row with arbitrary drift. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0495_v1.md#statement) | Equation (2) with zero observation space, additional omissions and uniform parameters. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0416_v1.md#visibility) | Equations (7)–(10), width, mass, cap and Gaussian selection. |
| [Finding](#finding) | [Rectangular estimate](../../claims/Yin_C_F0417_v2.md#flat) | Width one, strict expansion and projected drift. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0399_v1.md#flat) | Rank, covariance and fixed meshes. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0399_v1.md#cross) | Uniform fixed-accuracy comparison, entropy and exponential probabilities. |
| [Finding](#finding) | [Added terms](../../claims/Yin_C_F0411_v1.md#flat) | Unrestricted inputs and erasure budget. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0416_v1.md#deletion) | Equations (11)–(13), filtration, budgets, scalar and matrix tests, ordered lists. |
| [Finding](#finding) | [Restored channel](../../claims/Yin_C_F0399_v1.md#exterior) | Threshold ratio and linear count on the unexposed sites. |
| [Finding](#finding) | [Row estimates](../../claims/Yin_C_F0398_v1.md#proof) | Good rows and translated single-color concentration in (6)–(7). |
| [Finding](#finding) | [Shared input events](../../claims/Yin_C_F0399_v1.md#proof) | Clipping, Gaussian witnesses and high singular counts. |
