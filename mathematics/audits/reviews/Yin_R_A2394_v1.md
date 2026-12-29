---
author: Yin
---

# Independent review of the determinant sign under Fourier restrictions and limits

## Finding

At 2026-12-29T19:24 UTC I found the full [initial proposal of C2423](../../claims/Yin_C_A2423_v1.md#decision-initial) valid under its stated hypotheses.
I reviewed the fixed statement and argument in an isolated agent context for Yin, with no role in proof development.
I read the proposal and the relevant passages of the declared inputs without prior findings on the proposal, development discussion or author defenses.
I checked those inputs at their uses in this proof.
The finding does not re-audit their proofs or assess completion of a Task.

### Logarithmic limits

In (5) the preimage condition costs at most the trace of the upper spectral projection of the first factor, since the second factor is bounded on its cut and the discarded map lands in that projection.
Integrating at thresholds \(2s\) and \(s^2\) gives the two tail estimates in (6).
The fixed input mass after normalization makes bounded truncation valid even as the multiplicity varies.
Applying the sum estimate in both directions transfers (7) to differences, and the product estimate controls their products with sequences converging for \(L\).

The sign on square integral matrices suffices for the two logarithms of regular expressions by zero padding and C516.
The nonnegative height of C676 and the graph estimates of C2401 apply in every size.
In particular \(q(T)+\mathcal P(T)\ge0\), so (8) dominates the inverse cost even if \(\mathcal P(T)<0\).
Repetition scales the cost and trace together, and each coordinate insertion or selection costs at most a fixed factor on the expression it acts on.
This validates the matrix, ring, limit and embedding steps in (10).

For the approximants the normalized negative logarithm is bounded by the positive logarithm plus the cost.
Dividing this bound by \(|\log\epsilon|\) controls the mass strictly between zero and \(\epsilon<1\).
This separates the zero atom in weak convergence and gives rank convergence, also for sequences in the resulting ring by (1).
Truncation of the negative logarithm with that atom removed gives the upper limit in (11), while (9) gives a nonnegative lower limit.
When \(\mathcal P(X)=0\), the two logarithmic integrals therefore converge separately.
The negative tail is precisely the positive tail for the inverse between supports.
The regularization error on \(s\ge\epsilon\) is at most \(\delta/\epsilon^3\) and vanishes on the kernel.
This gives convergence for \(L\) of the inverses and (8) gives vanishing normalized cost.

### Permutation models and extraction

Only the second group needs sofic word tests.
The product sign follows from the general product argument in C559.
For each fixed expression (6), (8) and (9) bound both logarithms and the cost at every node after division by the model size.
Replacing outer inverses first is valid because the block resolvents with a fixed parameter have uniform norm bounds, and the unchanged factors have uniformly small upper counts at large thresholds.
After the replacements, polynomial approximation and the product trace of words apply on common bounded intervals.
Removing the replacements gives weak convergence even for the difference with a fixed comparison polynomial.
The small positive mass bound gives rank convergence for the expressions themselves.

On the common subsequence the difference between the positive logarithm and its tail at fixed \(K\ge1\) is a bounded continuous test.
Thus (6) bounds the excess at sums and products after \(K\) tends to infinity.
For inversion the change in excess equals \(\mathcal P(T)-\lim_N\mathcal P(T_N)\), so twice the new excess cancels the model logarithm in the inverse cost.
This proves (12) with the required sign.
Adding or subtracting a uniformly bounded polynomial leaves the excess unchanged on every further convergent subsequence, as required in (13).

Integrating C2358 (2) against \(dt/(1+t)\) gives finite \(L\) for each coefficient of \(X-Y\).
The order of choices in (14) fixes \(p\) from the approximation to \(Y\) and the finite list of labels before \(K\), the first-factor approximations and the expression are chosen.
In (15) the limit of \(b_K(W_N)/(Nm)\) in summed traces is at most \(3p\epsilon+p\epsilon\) by (12)–(14).
After excluding fixed sites, deleting the source of each sampled pair costs at most \(dNp^2\) sites in expectation.
The surviving principal restriction removes every unwanted label.
Only the clipped part needs a gain from sampling.
The two positive compressions in the trace norm estimate each have expected trace at most \(p\,\mathrm t|U|\).
The other part already has logarithmic bound \(15Nmp\epsilon\).
Consequently the error and cost together have expectation at most \((38+8)Nmp\epsilon\), giving the claimed nonempty restriction even when \(d=0\).
Trace norm contractivity and (6) then give (10) for the desired coefficient including the restricted remainder.

### Consequences and source scope

The graph embedding preserves the trace and sends distinct kernel cosets to distinct second labels.
Part 3 retains the hypothesis \(X\in\mathcal B(G)\) and places recovered terms in that same ring.
Translation and restriction isolate a singleton coefficient, and conjugation in the group basis makes it real.
Any nonzero difference from the nearest integer would have absolute value at most \(1/2\), contradicting the sign.
Approximation in trace norm gives vanishing at infinity and Fourier uniqueness gives the integral conclusion.

For a projection the diagonal sign test and the projection equation eliminate off-diagonal entries.
For a scalar projection the approximating image projections satisfy \(h(P_i)/m_i\to0\) by (9) and (11).
The contraction \(P_i g_i\) preserves the image, has no unit modulus eigenvalue for infinite-order \(g\), and has graph cost at most \(2h(P_i)\).
In C2401 (4) cyclicity removes the final \(P_i\) from the trace, and the dimension divided by \(m_i\) is at most one.
Taking \(i\) to infinity first leaves \(C\log(l)/l\).
Sending \(l\) to infinity eliminates every nonidentity coefficient in the torsion-free case.
The coordinate supports have equal trace by polar decomposition, which gives the deletion conclusion including the empty case.
The sign confines the singular spectrum of a contraction to zero and one, so a nonzero scalar contraction with full supports is unitary.

I found the declared project references sufficient for the substantive inputs used here.
C2396 supplies the sampling comparison only.
The argument makes no general assertion of the determinant sign for torsion-free groups.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2423_v1.md#statement) | All four parts, including the integrable remainder, the ring containing the recovered terms and the torsion-free conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2423_v1.md#argument) | Whole proof, including (5)–(15), model and sampling limits, homomorphisms and coordinate projections. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated calculus, trace, subgroup embeddings and the spectral law of infinite-order elements. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithms for rectangular matrices over the actual rational regular closure. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence of a nonnegative height under the square integral determinant sign. |
| [Finding](#finding) | [C2401](../../claims/Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | Graph estimates (3), projection bound and uniform contraction estimate (4). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#decision-reviewed-simultaneous-bounds) | Direct product sign with a sofic second factor. |
| [Finding](#finding) | [C974](../../claims/Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Finite permutation convention and fixed word tests. |
| [Finding](#finding) | [C2358](../../claims/Yin_C_A2358_v1.md#decision-reviewed-cyclic-cosets) | Individual tail bound (2) on distinct right cosets. |
| [Finding](#finding) | [C2396](../../claims/Yin_C_A2396_v1.md#decision-reviewed-integer-recovery) | Principal sampling and comparison with the trace integrable case. |
