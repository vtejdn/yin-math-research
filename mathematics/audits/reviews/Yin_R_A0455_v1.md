---
author: Yin
---

# Independent review of the matching bound for a quotient graph

## Finding

At 2026-12-13T23:00 UTC I reviewed [C512 v1](../../claims/Yin_C_A0512_v1.md#decision-initial) for Yin in a separate agent context.
The unfiltered candidate had Git blob hash `333777516e5bef2a88d4c656d20a64ee0b6fdf4a`.
I took no part in developing the proof and received its locator and the review scope without development dialogue, defenses or prior findings on the candidate.
I formed my conclusions from the statement, argument, contract, strategy and the two relevant calculations of C468 before reading the earlier review of C468.

**The whole proof establishes (2) and (3), including both lamp criteria.**
The two conditions on closed walks and simple cycles serve different purposes in the proof.
The resulting bound applies to the specified matrices even if setting every lamp equal to one gives zero.
This leaves the unrestricted individual and uniform bounds in [A0006](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Matching size and cost

In the finite graph, every reached column is matched and its partner is reached.
Conversely every reached matched row has its partner among the reached columns.
Thus the indicated cover takes one endpoint of each matched edge and no unmatched vertex.
For its row and column projections \(P,Q\), the range of \(A\) lies in the orthogonal sum of the range of \(P\) and the closure of the range of \((I-P)AQ\).
The latter has trace dimension at most \(\operatorname{tr} Q\) by polar decomposition, giving the upper bound \(r\).

On a fractional cycle the two alternating adjustments preserve all vertex sums, including on a pair of parallel edges.
On a path between leaves each end has its full capacity available to its single fractional edge.
Each adjustment therefore reaches an integral edge before any constraint can fail, and the number of fractional edges strictly decreases in both branches.
The convex decomposition at total \(r\) uses only matchings of size \(r\), since none can be larger.
This gives the minimum in (1) as a lower bound even for negative costs.

### Stationarity and attainment in (6)

The column at the identity sees edge \(e\) at row \(\bar g_e\).
Invariance under \(S_{\bar g_e}\) identifies its expected contribution with the one at row \(1\), including a factor evaluated at the column endpoint.
This change of variables gives both the adjoint shifts in the Lagrangian and the finite vertex inequalities for \(\mathbb E f_e(1)\).
All vertex constraints imposed almost surely at the identity hold simultaneously on the countable graph.

The box is bounded and weakly closed in the finite sum of real Hilbert spaces, and the vertex maps are bounded sums of isometries.
The objective and each Lagrangian are weakly continuous on the box by the second moment hypothesis.
A positive violation on a set of positive measure permits arbitrarily large multiples of its indicator as a penalty.
For \(b\) above the maximum, the finite subcover therefore gives a compact convex image at positive distance from the closed upper orthant based at \(b\).
The normal directed toward the nearest point of that orthant has nonnegative entries.
After normalization its minimum on the orthant is \(b\), strictly above its maximum on the image.
This yields one pair of nonnegative potentials by convex combination.

Maximizing independently over the box takes exactly the positive parts of the edge deficits.
Their sum at each row is square integrable and raises the potential cost by exactly the total deficit.
Clipping either endpoint at its nonnegative local maximum preserves feasibility because a clipped endpoint alone then dominates the weight of each incident edge.
These bounds give a weakly compact feasible set for minimization, so equality of optimal values yields actual optimizers.
The nonnegative slack terms have zero expectation and force \(f\) to vanish off \(D_T\).
On a cycle of equality edges the endpoint potentials cancel in alternating order, contradicting the second hypothesis.
Repeating a largest finite matching gives feasible edges at every site because each shift is bijective.
Its weight and the optimal weight differ from their respective size terms by at most \(\langle |x|\rangle\) each, proving (7).

### Approximation on the stationary graph

For fixed \(l\) the possible paths through a vertex have uniformly bounded cardinality.
Fresh labels give every listed path a uniformly positive conditional probability of selection.
The disjoint reversals increase the number of matched rows at the identity by exactly the number of selected paths starting there.
Summing the expected increments over rounds gives at most \(m\), hence some deterministic finite round has expected starting count of listed paths at most \(\eta\).

Every unmatched column of \(C_j\) is the end of such a path for \(0\le j\le l\).
A matched edge from a reached row to its partner returns to an already reached column, and removing repetitions from alternating walks preserves parity by bipartiteness.
For each path type the endpoint differs from the start by a fixed left multiplication, so invariance equates the expected counts by starts and by ends.
The matched part of \(C_j\) has the same expected count as \(R_{j+1}\setminus R_0\).
Counting \(f\) at the covering endpoints consequently bounds \(\langle f\rangle-a\) by \(\eta+|R_{j+1}|_0-|R_j|_0\).
The increments \(|R_{j+1}|_0-|R_j|_0\) sum to at most \(m\), so one is at most \(m/(l+1)\).
Taking \(l\) large and \(\eta\) small gives the claimed approximation with finite rounds and no assumption of an optimal measurable ordinary matching.

### Trace and the two comparisons

For the first calculation of [C468](../../claims/Yin_C_A0468_v1.md#trace-on-the-changed-orbits), use right translations by \(G\) and the probability action through \(\pi\).
The covariant fields are fixed points in the decomposable operator algebra, with one orbit per scalar index.
The expected diagonal sum is normal as a finite sum of vector states and faithful by positivity and translation to every index.
Cauchy–Schwarz bounds the sum of absolute products of a row and a column, so translation by the inverse of the intermediate group index gives cyclicity even with the added path labels.
Embedding the rectangular corners in the direct sum leaves the column trace of the identity equal to \(n\).

For imaginary \(z\), each diagonal term of a Gram power follows a closed walk upstairs.
The alternating sum of the slacks is the negative of the alternating sum of the projected weights, since both endpoint potentials and \(T\) cancel.
The first hypothesis therefore gives phase one term by term, with conjugation precisely on the adjoint traversals.
The squared norm bound \(M^2=(\sum_e |a_e|)^2\) gives equality of the regularized log traces by polynomial approximation on \([0,M^2]\).

For the second calculation of [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison), the column version uses \(B_0=I+W^*W\).
The resolvent derivative under the trace has an integrable bound proportional to \((1+s)^{-2}\) locally in \(z\), since \(B_0\ge I\).
Differentiating \(\operatorname{tr}(B_0^{-1}W^*W')\) in \(\bar z\) gives the trace of \(H^*H\) for \(H=(I+WW^*)^{-1/2}W'B_0^{-1/2}\).
This proves the required sign and factor of two for rectangular inputs.
On each interior neighborhood with \(\operatorname{Re}z\ge c>0\), the bounds on \(d^j e^{-cd}\) for \(j=1,2\) control the derivative and its norm remainder.
At the imaginary axis and in the limit along the positive real axis, bounded convergence of the finitely many multipliers gives trace \(L^2\) convergence.
Products on the common norm ball preserve this continuity, and uniform polynomial approximation transfers it to the regularized logarithm.

For fixed \(\epsilon>0\) the disk means lie between \(\tfrac n2\log\epsilon\) and \(\tfrac n2\log(M^2+\epsilon)\).
The one exceptional boundary point therefore costs nothing in the limit, giving \(L_\epsilon(A_t)\le L_\epsilon(A)\).
Letting \(t\) increase retains exactly the terms with zero slack.
For the second comparison, every closed walk on the retained graph projects to a walk crossing each forest edge equally often in opposite directions.
The phase on the edges outside the matching cancels for every such walk.
The disk inequality at zero thus gives the lower bound by the matching alone.

### Spectral conclusions and lamps

At either endpoint of a lifted matched edge the type determines the unique other endpoint.
The Gram operator is diagonal, with expected spectral measure \(\sum_e p_e\delta_{|a_e|^2}+(n-a)\delta_0\).
Take \(T\to\infty\) with approximation loss tending to zero, keeping \(\epsilon\) fixed.
A convergent subsequence of the finite edge probabilities has a fractional limit of total \(r\), so the finite cost bound yields (3).
For \(0<\epsilon<e^{-1}\), the ratio \(\log(s+\epsilon)/\log\epsilon\) on \([0,M^2]\) is bounded in absolute value by \(1+\log(1+M^2)\) and tends to the indicator of zero.
Division by the negative denominator reverses the inequality, giving nullity at most \(n-r\).
The cover gives equality, so subtracting the entire zero term and applying monotone convergence from a constant upper bound gives (2).
The empty list gives \(r=B=0\), and every integral nonzero coefficient contributes nonnegative cost.

Right translation of the weights in (4) permutes the independent site variables, even for an action with stabilizers.
The identity \(b_e k_e(k_e^{-1}s\,c)=s(s^{-1}b_e+c)\) makes the signed sum telescope on closed walks upstairs.
Conditioning on one site of nonzero coefficient excludes zero for each prescribed nonzero vector, and the cycles are countable.
For (5) the coefficient at the identity of each original lamp vector distinguishes the terms.
On a simple cycle each fixed term contributes at most two signed units per site before scaling.
Reduction modulo three after division by the smallest remaining power forces every such coefficient to vanish separately.
The resulting finitely supported signed function would be constant on the infinite right orbits of \(h_e\), hence zero, contradicting use of an edge.
The opposite coefficients with equal shifts give the asserted zero specialization, and projection of any torsion element to torsion-free \(K\) puts it in the torsion-free lamp subgroup.

### Source coverage

I checked the covariant trace and logarithm differentiation directly and compared their scope with [R409](Yin_R_A0409_v1.md#lamp-comparison).
Neither transitivity of a lamp action nor the resampling conclusion of C468 enters these calculations.
The finite matching facts are König's matching and vertex cover theorem and integrality of the bipartite matching polytope.
I verified both local proofs.
I found no corresponding attribution in the candidate or in my search of the local source units and bibliography.
The source references for these two facts remain a separate attribution check for the author of the Claim.
This review establishes mathematical validity without certifying that bibliographic follow-up.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0512_v1.md#decision-initial) | Fixed open candidate and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0512_v1.md#statement) | All quotient hypotheses, rectangular rank, regularized and omitted-zero bounds and both lamp criteria. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0512_v1.md#argument) | Whole proof including (6)–(8), both phase comparisons, limits and examples. |
| [Finding](#finding) | [C468 decision](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Scope of the two calculations used from the reviewed version. |
| [Finding](#finding) | [Orbit trace](../../claims/Yin_C_A0468_v1.md#trace-on-the-changed-orbits) | Covariance, trace normalization and cyclicity on finite unions of orbits. |
| [Finding](#finding) | [Logarithm](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Resolvent differentiation and positivity of the mixed derivative. |
| [Finding](#finding) | [R409](Yin_R_A0409_v1.md#lamp-comparison) | Comparison with the earlier review of these two calculations. |
| [Finding](#finding) | [S23](../../strategies/Yin_S_A0023.md#current-question-and-mechanism) | Motivation from a specialization with kernel only. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omission of zero and limits of the restricted result. |
