---
author: Yin
---

# Exterior estimates and ordinary sites with an independent deformation

## Finding

At 2026-12-15T21:52 UTC I independently checked the complete [F0457 v1 candidate of 2026-12-15T21:49 UTC](../../claims/Yin_C_F0457_v1.md#decision-exterior-candidate) for Yin.
I was a separate Codex reviewer with no role in proof development.
I formed the initial findings from the statement, proofs, Task scope and necessary mathematical inputs without earlier verdicts, development dialogue or proposer defenses.
I then checked the contextual ledger reference and the applicable findings and source records for the inputs.

All three assertions follow with the stated quantifiers.
The sites are common to the later tests for fixed noise coefficients.
The conditional bounds apply at a single size given \((A,L)\), uniformly for \(\|A\|\le C\) and the indicated rank bounds.
The pair is independent of the strict upper entries, with no independence required between \(A\) and \(L\).
The extra norm test in assertion 1 has its own almost-sure guarantee.
The integrated conclusion in assertion 2 requires the stated disk bound and leaves the first \(\lceil200\log n\rceil\) losses outside its scope.

### Testing the exterior

Each orientation of the zero-diagonal sum has off-diagonal second moments \(1/n\) and inherits (L-off) by bounding the finite sum by the largest scaled summand times the number of colors.
For fixed \(F\) the rows tested against \(u_F\) use disjoint unordered pairs.
On good rows the bound in F0398 (6) at the relaxed coordinate and output thresholds is \(O(c+\eta_n/\sqrt\theta)\), with \(\eta_n\to0\), even using only \(m/40\) large coordinates.
The offset \(Au+y\) is fixed for each tested pair and depends linearly on the parameters.

For \(N=|D_0\setminus F|\ge\sigma n/2\), loss of the \(o(n)\) bad rows still permits the copied test on \(N/3\) good successes if half the rows are small.
With \(p\) copies and single-row probability below \(1/(2p)\), the first witness has at most \(N\) further successes with probability at least one half.
Permuting copies independently per row then costs at most \(\binom{2N}{\lceil N/3\rceil}p^{-\lceil N/3\rceil}\) per pattern.
Thus \(p\) and then \(c\) can be fixed independently of \(\sigma,\theta\).
The hyperplane count uses at most \(2(|F|+\operatorname{rank}L)\le14m\) real parameters, including all translations, with a common contraction handling threshold equalities.
The support and pattern cost fits the negative exponent of order \(\sigma n\) for small enough \(\theta\).
Leakage for the noise and the squared norm bound for \(A u_{F^c}\) leave at least \(\sigma n/10\) large outputs at half the threshold if the exterior input energy is sufficiently small compared with \(m\).
This gives the scalar constant independently of \(\theta\).

At a first crossing the union has size at most \(m/2+5m\).
In one orientation there are at least \(m/8\) distinct designated sites with variance at least one after Gaussian combination.
The expected failure fraction at modulus \(1/2\) is at most \(1-e^{-1/4}\), so the probability of at least \(m/40\) successes is bounded below by a positive constant without independence between sites.
The final exterior lies inside every individual exterior.
Independence of the Gaussian columns therefore gives expected energy below \(5c_\sigma m\), contradicting the scalar lower bound for small \(c_\sigma\).
The combined extra output stays in the same range.
Writing \(B=LK\) in that orientation permits dense tests for strict violations in \(U,K\) at each finite width.
Hence the chosen first admissible set uses only the reserved edges, even though leakage was verified on the full sample.

In the second range the support size is at most \(6l\), the translation dimension at most \(l\), and \(\eta_n/\sqrt{l/n}=o(1)\) uniformly at fixed \(\theta\).
The full exterior gives an exponent of order \(n\) and a leakage fraction independent of both shrinking parameters.
Choosing \(\xi_*\) small absorbs all supports, patterns and levels.
A single Gaussian column now tests \(l\) designated sites, giving the uniform \(c_*\).
The same full-row scalar estimates at scale \(m\) allow any initial set of size at most \(m/2\) before enlargement.

### Choosing sites and normalizing columns

Every fixed step eventually qualifies along any deterministic sequence with vanishing rank fraction.
The largest eligible step thus tends to infinity, \(m\to\infty\), \(m(1+c_\sigma^{-1})/n\to0\), and the common failures beat every fixed inverse power.
The two projection traces cost at most \(8r_n(|T|+\operatorname{rank}L)=o(n)\) removed sites.
On inputs supported on \(r\) or fewer allowed force sites the projection \(Q\) has norm at most \(\sqrt{r/r_n}/2\).
The projection \(I-Q\) kills both the Schur correction and \(L_{O,O}\), leaving a norm bound \(n^2+C+R\) under the test.
Thus the residual off those sites gives the asserted \(n^3\) bound, including empty \(T\).
The test fails with probability at most \((n-1)n^{-4}\).
The transpose uses \(\operatorname{ran}L^{\mathsf T}\) and the adjoint follows by conjugation.

For the Schur lift, \(B=Lu\) makes the tested output exactly the ordinary residual plus \(zu\).
Force sites miss the first output set and adding them to the second test preserves the \(l\)-th largest modulus since \(l>m\to\infty\).
The exterior energy is bounded by \((1+2R^2)\sum_{i>l}u_i^2+2\delta_n^2\|v\|^2\) in the decreasing-modulus notation of F0450.
The logarithm of the recurrence product is \(O_R((\log n)^2)\), permitting absorption of the residual term and ruling out zero trimmed norm for nonzero \(v\).
The last half of the trimming interval lies in the second range eventually and gives a fixed cap.

In F0456 take the erasure allowance before \(\xi\) and the cap.
Division by the trimmed norm \(a(v)\) leaves squared mass at least \(1/4\) after removing the additional force sites, since they cost at most \(r C_\xi^2/n\).
At most \(1/16\) comes from moduli below \(1/(4\sqrt n)\).
The cap supplies the fixed positive fraction, and \(-Lu/a(v)\) is an allowed translation, leaving residual at most \(e^{(\log n)^3}\delta_n=o(1)\).
The spread implication is simultaneous over the erased sets, so it applies to these data-dependent choices.
The zero vector satisfies the strict counts directly.

For a full column rank input \(D\) of width one or two, the feasible set \(a(Dw)\le1\) contains the ball of radius \(1/\|D\|\) and lies in the ball of radius \(e^{(\log n)^3}/s_{\min}(D)\).
Continuity and homogeneity allow Borel selection of columns \(H_1\) achieving more than half the maximum absolute determinant by dense search.
Column replacement gives \(\|H_1^{-1}w\|_\infty\le2a(Dw)\).
Scaling by \(\sqrt n\) gives the required inverse and directional lower bounds.
Removing the union of the two half lists gives the directional upper bound, and the individual column caps cost at most \(2\lfloor\xi n\rfloor\) sites.
These estimates and the two ball bounds give all of F0450 (3), allowing the exceptional lower set to depend on the direction.

### Restoring rows and integrating

For a \(d\)-column isometry the residual energy is at most \(d e^{-2t}\) and the squared mass beyond \(\lfloor d/2\rfloor\) is at least \(d/2\).
The harmonic sum from there to \(\lfloor\xi_*n\rfloor\), when needed, costs at most a fixed multiple of \(\log(en/d)+(1+c_\sigma^{-1})\log^+(4m/d)\) in the logarithm of the product.
For \(\alpha=1/32\) and the stated level at \(k\), every \(d\ge k/2\) thus leaves squared mass \(s^2\ge d e^{-\alpha t}/4\) and \(n e^{-2\alpha t}\le s^2/4\) after enlarging the constants.
The second-range cap \(O(s/\sqrt n)\) makes the loss on \(D_0\) negligible and gives a fixed detectable fraction \(\beta\).

Vanishing at previous sites on the left and through the current site on the right leaves dimension at least \(k/2\) in each original low space throughout the list.
Dividing the projected left residual bound \(e^{-t}+e^{-t/2}\) by the detected coordinate gives F0450 (9).
The right restrictions are within \(e^{-t/2}\) of the new low projection on unit vectors, giving (10) on fresh coordinates.
The two exposures fix \(O\), the correction where defined and all terms touching \(D_0\).
For a prescribed list the projection in (10) is known before revealing either direction of each new edge.
In Gaussian testing, at least \(\beta n\) fresh coefficients have standard deviation at least \(e^{-\alpha t}/2\), even though the projection also acts on frozen coordinates.
All frozen terms become translations conditional on the Gaussian.
The relative radius \(4e^{-(1/2-2\alpha)t}\) gives conditional probability at most \(\beta/4\) for a good row by increasing \(C_3\) and then \(n\).
This conditioning imposes neither the common events nor invertibility of the full matrix.

Against at least \((\beta n/2)^{\lfloor k/2\rfloor}\) lists, the expected count is at most \((\beta n/4)^{\lfloor k/2\rfloor}\).
The summed ratio for \(k>h\) is \(O(n^{-100\log 2})\), summable even after the \(n^{10}\) area factor.
The finite spectra cost zero area for each sample.
For each fixed test, the eventual uniform rank threshold for a summable bound such as \(n^{-2}\) follows by contradiction, selecting successively larger violating sizes of rank fraction tending to zero and filling other sizes with zero data.
Thus one can sum failures intersected with the single-size rank prerequisite, which holds eventually almost surely under every allowed coupling.
The normalized sum of the second logarithmic term is at most \(8C_2(1+c_\sigma^{-1})m/n=o(1)\).
The first term plus the constant has integrable decreasing majorant in \(k/n\), proving (1).
The assumed disk norm bounds the normalized contribution on the discarded area by \(O(n^{-5}\log n)\).

### Removing variable axes

For fixed small \(\theta\) the initial \(T\) eventually fits within \(m/2\).
On \(F^c\) minimizing separately over translation columns projects exactly off the restricted range.
For \(H_0=\Pi Y_{F^c,F}\), the test on \([H_0^\dagger,a\pi_{\ker H_0}]\) has output energy \(\operatorname{rank}H_0\le n\).
At \(l=\lceil |J|/4\rceil\) and sufficiently large \(a\), fewer than \(l\) sites in nonempty \(J\) can have a nonzero kernel row or an inverse row above \(\sqrt{n/(cl)}\).
These exceptions are independent of the triples.
For \(y\in V'_0\) approximating \(v_{F^c}\), the vector \(\Pi(zI-Y_{F^c,F^c})y\) approximates \(H_0 v_F\) within \((1+n^3+R)\epsilon\) because \(\Pi\) kills the whole contribution from \(L\).
The restricted inverse costs at most \(n/\sqrt c\).
Adding its image of the projected space of dimension at most \(2d\) to \(V'_0\) gives dimension at most \(3d\) and preserves the residual with the enlarged tolerance.
At most \(1+\log_4|J|\) steps give the stated dimension and precision, also for zero tolerance or dimension.
Empty \(J\) needs no step.
This recovers the conclusion of F0434 without requiring a polynomial norm bound on any columns of \(L\).

### Sources and limits

I found no unresolved source dependency.
I compared the applicable reviews of [row tests](Yin_R_F0402_v1.md#finding), [leakage](Yin_R_F0403_v1.md#finding), [the two ranges](Yin_R_F0420_v1.md#finding), [axis removal](Yin_R_F0438_v1.md#finding), [normalization and restoration](Yin_R_F0454_v1.md#finding) and [translated spread](Yin_R_F0460_v1.md#finding).
I used the recorded inspections of [BCH24 v2, (4.8)–(4.10) and Lemma 4.1](../literature/BCH24/Yin_U001.md#section-by-section-verification) on independent row summands and [GNT14 v1, Theorem 3.7 and Corollary 3.8, p. 30](../literature/GNT14/readme.md) on the independent bounded blocks in F0456, without a fresh audit of the external proofs.
The additive polynomial example supplies motivation only.
This finding establishes neither planar convergence nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordinary estimates](../../claims/Yin_C_F0457_v1.md#statement) | All three assertions, fixed tests, independence, conditional probabilities and almost-sure limits. |
| [Finding](#finding) | [Exterior rows](../../claims/Yin_C_F0457_v1.md#proof) | Full proof including arbitrary widths, extra ranges, both orientations, simultaneous supports and choices of constants. |
| [Finding](#finding) | [Fractions and forces](../../claims/Yin_C_F0457_v1.md#schedule) | Frozen schedule, Borel exposures, projection ranges and norm prerequisite. |
| [Finding](#finding) | [Normalization and restoration](../../claims/Yin_C_F0457_v1.md#normalization) | Lift, spread, one or two columns, ordered lists, disk area, integration and random rank. |
| [Finding](#finding) | [Variable axes](../../claims/Yin_C_F0457_v1.md#axes) | Projected exterior operator, inverse and kernel rows, iteration for all triples and transpose. |
| [Finding](#finding) | [Noise and spread](../../claims/Yin_C_F0456_v1.md#statement) | Normalization, conditional spread, erasures, orientations and order of parameters. |
| [Finding](#finding) | [Ordinary normalization](../../claims/Yin_C_F0450_v1.md#statement) | Exact residual, force and column conclusions in (1)–(3) with the stated change of norm test. |
| [Finding](#finding) | [Integrated losses](../../claims/Yin_C_F0450_v1.md#tail) | Formula (4) with the additional disk hypothesis of F0457. |
| [Finding](#finding) | [Axis reduction](../../claims/Yin_C_F0434_v1.md#statement) | Family quantifiers, dimension and precision in the conclusion. |
| [Finding](#finding) | [Additive example](../../ledger/Yin_L_F0080_v10.md#deformation) | Motivating frozen decomposition only. |
| [Finding](#finding) | [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Triangular-array scope and cross-size couplings only. |
| [Finding](#finding) | [Two ranges](../../claims/Yin_C_F0416_v1.md#choice) | Reserved and full rows, Gaussian combinations and measurability. |
| [Finding](#finding) | [Row tests](../../claims/Yin_C_F0398_v1.md#proof) | Linear and projection bounds (6)–(7) on fresh sublists with translations. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0456_v1.md#rectangle) | Relaxed thresholds, permutations and hyperplane count with unbounded translations. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 for arbitrary adaptive inputs and fixed exceptional fractions. |
| [Finding](#finding) | [Force projection](../../claims/Yin_C_F0450_v1.md#choice) | Two orientations, restricted projections and force bound. |
| [Finding](#finding) | [Trimming](../../claims/Yin_C_F0450_v1.md#trim) | Recurrence, half lists and Borel determinant choice. |
| [Finding](#finding) | [Restoration count](../../claims/Yin_C_F0450_v1.md#restoration) | Isometries, visibility, two singular spaces, reverse filtration and summability. |
| [Finding](#finding) | [Inverse and kernel](../../claims/Yin_C_F0434_v1.md#inverse) | Joint row test and dimension and error growth under iteration. |
