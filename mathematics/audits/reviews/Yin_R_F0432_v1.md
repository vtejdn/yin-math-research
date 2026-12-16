---
author: Yin
---

# Spread of approximate solutions with unrestricted exceptional coordinates

## Finding

At 2026-12-15T19:33 UTC an isolated Codex reviewer for Yin checked the [F0428 v1 candidate of 2026-12-15T19:30 UTC](../../claims/Yin_C_F0428_v1.md#decision-fraction-candidate).
I took no part in its development.
I inspected the statement, all three parts of the proof, the applicable contracts and necessary inputs without development discussion, proposer defenses or prior findings on this candidate.
After forming my findings I compared the selected reviews of the input Claims at the scopes below.

The full implication holds with \(\delta\) chosen before \(\theta,a\), including the consequence for each fixed cap \(L\).
The probability estimate is simultaneous over the tuples, exceptional sets and vectors at those fixed parameters.
It gives no lower bound on the least singular value and does not settle Brown measure convergence or determinant limits in [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), [F0013](../../tasks/Yin_T_F0013_v2.md#contract) or [F0014](../../tasks/Yin_T_F0014_v2.md#contract).

### Uniform count on principal restrictions

At a fixed cutoff \(d>0\), the sum of upper tail probabilities divided by \(n\) is at most \((n-1)/(2nd^2)\) times the sum of the raw Lindeberg averages.
Thus a slow cutoff exists for all colors together.
For independent indicators of total mean \(o(n)\), the exponential moment at one gives a tail at \(rn\) bounded by \(\exp(-rn+o(n))\).
This applies separately to the erased edges and to sites with any large diagonal, by (D-trunc) at a fixed cutoff.
Their respective rank costs are \(2qrn\) and \(qrn\), uniformly in the labels, and the remaining diagonal costs at most its cutoff times \(\sum_j\|B_j\|\).

For \(m=|J|\ge n/2\), the rescaled entries have variance \(1/m\) off the diagonal.
The raw tail threshold \(d\sqrt m\) is at least \(d\sqrt{n/2}\), the pair averaging factor increases by a bounded ratio, and the truncated diagonal average increases by at most \((n/m)^2\).
The fixed-coefficient comparison in F0397 therefore applies in probability along every deterministic subsequence, with the noise coefficients scaled in the limit by \(\sqrt{m/n}\to\sqrt u\).
The erased inputs have bounded expected squared Hilbert–Schmidt norm divided by \(m\).
Consequently the varying coefficients cost vanishing normalized mean square there, even though the original diagonals need have no second moments.
The rank and norm comparison and bounded tests give the asserted convergence of expected laws.
Only the free logarithm criterion of F0385 is needed.
Positive scaling preserves each image sum, so that criterion excludes a zero atom.
Failure of the uniform expectation bound along \(b\downarrow0\) would force mass at least \(\eta/(4q)\) at zero on a subsequential limiting law by comparison with every fixed larger \(f_b\).

In singular vector bases a rank-\(k\) partial isometry has diagonal moduli bounded by one with sum at most \(k\), by writing it as \(UV^*\) for isometries \(U,V\) with \(k\) columns and applying Cauchy–Schwarz to their row norms.
The projection on the first \(k\) coordinates attains the trace maximum in these bases.
Thus \(H_t=\sum_i(s_i-t)^+\) is a maximum of affine functions with slopes of Hilbert–Schmidt norm at most \(\sqrt{qm}\).
The required statistic is \(qm+(H_{3b}-H_{2b})/b\).
Reflection and application of the bounded coefficients have bounded real operator norm from the entry product space to Hilbert–Schmidt space.
Concentration applies to each \(H_t\) on the independent truncated coordinates, with mean to median error \(O(\epsilon_n\sqrt n)\).
Deviations of order \(bn\) then give the exponent of order \(n/\epsilon_n^2\), absorbing \(2^n\) restrictions and a polynomial net.
The \(n^{-2}\) mesh costs \(O_b(n^{-1/2})\) in the statistic since each erased input has Hilbert–Schmidt norm at most \(n\) eventually.
A norm error below \(b\) moves the count threshold from \(b\) to at most \(2b\), where \(f_b=1\), and the rank cost is strictly below the reserved \(\eta n/4\).

### Conditional rectangle estimate

The outside data consist of the remaining entries at this size, omitting both orientations in every color of every tested pair.
Conditional on them the tested rows are independent, with their original individual laws.
For a fixed relaxed witness the color and channel selected by the two pigeonhole bounds give a scalar sum with at least \(\theta_0 n/(gq)\) coefficients of modulus at least \(a_0/(2\sqrt{qn})\).
The two coordinate tests in that channel imply a disk of radius \(2\sqrt2 h/\sqrt n\).
Freezing the other independent summands in that scalar sum only moves the center.
The relative radius in F0398 (6) is \(4\sqrt{2q}\,h/a_0\), so the desired \(p\) is available after fixing the copy count.
This use imposes neither component independence in a complex entry nor the diagonal log hypothesis of the planar theorem.

Write \(m_I=|I|\).
Discarding \(o(n)\) deterministic rows leaves at least \(m_I/3\) successes from \(m_I/2\) for large \(n\).
The strict slack in the relaxed thresholds allows a rational witness in a basis fixed given the outside data.
For the first such witness on the original rows, the expected number of successes on good rows of the other copies is at most \((L-1)m_Ip<m_I/2\).
Markov gives the factor two when limiting the total good-row count to \(2m_I\).
The independent permutations are within each row, so the laws need not agree across rows.
Selecting \(r=\lceil m_I/3\rceil\) successes from a fixed pattern costs at most \(\binom{2m_I}{r}L^{-r}\), since repetitions in one row are impossible.
This is at most \(4^{m_I}L^{-m_I/3}\).
For each fixed sample the \(4qLm_I\) affine inequalities in at most \(2\gamma n\) real variables suffice, since contraction preserves every row indicator and the coefficient count can be dropped at this stage.
The logarithm of the region count divided by \(n\) is at most \(2\gamma\log(2eqL/\gamma)+o(1)\) for small \(\gamma\).
Thus one can first pay any fixed exponential cost by choosing \(L\), then fix \(\gamma\) independently of the two lower thresholds.

### Deletion and the unrestricted values

After the diagonal enlargement at most half the required large sites have been lost.
There are at least \((\kappa-2\delta)n\) small sites outside the enlarged \(E\) on failure, enough for \(I\), and \(c<a\) excludes every remaining large site from \(I\).
The scalar leakage estimate applies to padded vectors component by component, with smaller fractions for the finite unions.
For fixed vectors the good sites work for all tuples and differences by taking the coefficient norms outside the scalar estimates.
The bounded diagonal and drift on \(J\) cost \(O(\xi)\) in norm for the tuple difference.
Together with leakage from \(v_I\) and the residual this gives (3), since the entire contribution of \(v_E\) is in the stated column spaces.

Writing \(A=M(T_0)_{J,J}\), the product \(GA\) projects onto the right singular directions at or above \(b\), and \(\|G\|\le1/b\).
For \(Av_J=y+e\) as in (3), take \(w=(1-GA)v_J+Gy\).
The errors satisfy \(\|v_J-w\|\le C(c+\xi)/b\), so at most \(4nC^2(c+\xi)^2/(a^2b^2)\) large sites can fall below the halved threshold.
Compactness gives a uniform positive lower bound for \(\max_j\|B_{0j}x\|\) on unit vectors.
The strict expansion example follows by testing a common kernel line when \(q>1\), and nonzero noise suffices at \(q=1\).

For fixed labels the coefficient space uses only \(A\), the \(J,E\) blocks and the labeled exceptional sites of \(J\).
The two costs \(qg|E|\) allow the column spaces in (3) and unrestricted coefficients on \(E\) in (2), respectively.
Adding \(q\tau n+\eta n\) fits the chosen bound and replacing an oversized space by zero depends only on outside data.
The selected \(w\) may depend on the tested rows because the estimate is existential over this whole space.
Finite-dimensional spectral projections and bases can be chosen measurably, for example by projecting the coordinate vectors and applying ordered orthogonalization.

On \(I\) the exact choice \(B_jv_l\) on \(E\) eliminates any need to approximate unbounded entries.
Outside at most \(3\tau n\) sites the total error in units of \(1/\sqrt n\) is at most \(C(c+\xi)(1+b^{-1})+c/\sqrt\tau\), including the pointwise term on \(I\).
This leaves at least half of \(I\) and can be made less than \(h\) after every other parameter has been fixed.
The four labels per site and fixed finite tuple net cost \(O_\xi(4^n)\) against \(e^{-4n}\).
No common count or leakage event enters the conditioning.
For the capped consequence the sites below \(1/(2\sqrt n)\) contribute at most \(1/4\) of the unit squared norm, giving the stated count with slack.

### Source scope

I checked the bounded-block inequality in [Götze, Naumov and Tikhomirov, arXiv v1, p. 30, Theorem 3.7 and Corollary 3.8](../../literature/pdf/GNT14--arxiv-v1.pdf#page=30).
Each coordinate lies in a real Euclidean plane and its support scales to diameter at most one, as in [the complex-block review](Yin_R_F0191_v2.md#complex-intermediate-bound-reviewed).
I checked [Bai, Cui and Hu, arXiv v2, pp. 9–11, (4.7)–(4.9) and Lemma 4.1](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) for the independent scalar sums, symmetrization and pattern argument.
The Hermitian adaptation uses independent rows within each strict triangle for leakage and disjoint unordered edges on the rectangle for the copied samples.
I accept these inputs at those scopes without re-auditing the underlying external inequalities.
I found no outstanding source issue in this use.
I compared the applicable checks of [strict expansion](Yin_R_F0428_v1.md#finding), [weak comparison](Yin_R_F0401_v1.md#finding), [the free criterion](Yin_R_F0395_v2.md#finding), [the row estimates](Yin_R_F0402_v1.md#finding) and [uniform leakage](Yin_R_F0403_v1.md#finding) without reopening unrelated parts of those theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0428_v1.md#statement) | Complete implication, quantifier order, exceptional values, examples and capped consequence. |
| [Finding](#finding) | [Principal restrictions](../../claims/Yin_C_F0428_v1.md#minor) | Full argument from the uniform count through the final union bound, including the following two sections. |
| [Finding](#finding) | [Independent rectangle](../../claims/Yin_C_F0428_v1.md#rows) | Conditional estimate, witnesses, copy permutations, hyperplanes and exponent. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0428_v1.md#proof) | Leakage, subspace construction, independence, free values and final constants. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within a size, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Joint noise kernel and full image in the example. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Input regime and scope of the application only. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0397_v1.md#weak) | Rescaled deterministic principal restrictions and bounded tests. |
| [Finding](#finding) | [Free criterion](../../claims/Yin_C_F0385_v17.md#statement) | Finite free log and absence of a zero atom under positive rescaling. |
| [Finding](#finding) | [Convex concentration](../../claims/Yin_C_F0187_v2.md#argument) | Inequality (9) for independent two-dimensional blocks and median conversion. |
| [Finding](#finding) | [Row concentration](../../claims/Yin_C_F0398_v1.md#proof) | Estimate (6) for one color, all centers and deterministic good rows. |
| [Finding](#finding) | [Copies and triangles](../../claims/Yin_C_F0398_v1.md#spread) | Triangular symmetrization and the copied-row pattern method. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | First input bound for all scalar vectors at fixed exceptional fractions. |
