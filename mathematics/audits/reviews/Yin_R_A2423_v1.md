---
author: Yin
---

# Independent review of determinant bounds over quotients with invariant random forests

## Finding

At 2026-12-29T21:03 UTC I found the full statement and argument of [C2453 through its initial decision](../../claims/Yin_C_A2453_v1.md#decision-initial) valid (Git blob `3dc396a12f2e32a8dc47f5e81e2811feaa2b5c5c`).
I was an isolated reviewing agent outside proof development.
I read the proposal, then checked the [A0006 conventions](../../tasks/Yin_T_A0006_v2.md#contract), the cited source and the fixed dependencies without proposer discussion or prior findings on this proposal.
I used the three proved Claims below at their stated scopes and checked their applicability here.
This review covers neither a fresh audit of their underlying sources nor completion of A0006.

### Pairings and walks

For the treeing example, replacing \(z\) by \(tz\) pulls the tree back along \(q\mapsto qt\), which preserves the law by invariance of the point distribution.
Countability permits simultaneous freeness and removal of exceptional orbits up to a null set.
Independent continuous labels allow consistent orientations even for involutive displacements.
Right translation by \(q^{-1}\) interchanges the roles of the endpoint types in (5).
After truncation there are finitely many displacements and at most one incidence per displacement at each site.
The rational system on the prescribed support admits positive approximants there by elimination, and even scaling permits pairings also within a self-reverse class.

Every positive triple identifies the two opposite marks as inverses and matches the neighbour's ball through radius \(R-1\).
After \(i\) steps the residual radius \(R-i\) therefore suffices to read all further walks within budget in either model.
This compares sequences of traversals even if different vertices in the tree correspond to one finite site.
The reverse of a selected path has no immediate reversal and so reads as a simple path to \(q^{-1}\) in the endpoint type.
Uniqueness there and the same argument for \(q^{-1}\) give inverse partial bijections, including the empty paths for kernel elements.
The ordered mark product projects to \(q\), giving entries in \(P\) and the asserted adjoints.

### Traces and the logarithm

For a word of length \(m\) with \(mL\le R\), partial injectivity loses at most \(m\eta\) of the starting sites.
A nonidentity first component kills the trace even on a short finite cycle.
For an identity word the displacement product closes the walk in the initial tree, where successive immediate reversals reduce it to the empty walk.
Each reversal retraces the paired edge by uniqueness of the inverse displacement, so every surviving start returns with trivial mark product.
This proves convergence of each fixed Gram moment since \(R/L\) tends to infinity and the finitely many required path probabilities tend to one, also for inverses.

The fixed circuit and contractions give a common norm bound.
Dividing only by the site count keeps the full domain mass, so polynomial approximation in the squared singular value gives weak convergence.
The open positive half-line gives \(r\le\liminf r_j\), the needed direction because \(\log t>0\).
After subtracting \(r\log t\) the limiting integral on that half-line has integrand \(\log(x^2+t^{-1})\), decreasing from a bounded upper envelope to \(2\log x\).
This yields the claimed lower bound without any kernel convergence assumption and proves (2) on square tests.

### Prices and heights

The splitting sends \(w\) to \((\sigma(w),w)\), leaving \(g\sigma(w)^{-1}\) as the left kernel factor in (3).
C2369 applies to the resulting action with the assumed flag bounds.
Integer routing and zero filling cost zero, and each defined column can approach its price independently in a finite circuit.
Each connection uses a finite path, so finite mark sets and length cutoffs can approximate the connection probabilities simultaneously for the finitely many gates.
Every retained path has its original word, so truncation cannot increase the integral of the nonnegative cost over the connection event.
The rational approximation tests finitely many finite prices at each stage.
Along a finite liminf subsequence the original sums plus the kernel costs and \(1/j\) thus supply convergent upper bounds on normalized prices.
An infinite liminf gives a vacuous bound.
At zero kernel price the common sequence permits summation over the finite multiplier list, with one occurrence per unit of absolute coefficient in the stated expansion.

C676 restricts the height to \(N\), where conjugating a projection by a diagonal copy of \(g\) realizes the required action because \(N\) is normal.
The resulting invariance includes every lifted free generator, exactly the hypothesis for sufficiency in C677.
Automorphisms preserve the regular closure, integral maps and traces, and inner automorphisms fix each height.
Convex averaging over the finite outer image therefore gives a fixed height under \(D(N)\).
Under (1) one can always use a countable free group surjecting onto \(Q\) for this consequence.

### Source check

Elek and Lippner, arXiv:0906.3619v1, Theorem 4, page 15, give (1)–(3), credit Bowen for rational approximation and use random bijections or matchings.
The allowance for arbitrary short cycles follows from the local walk argument checked above.
I found no missing source for the substantive inputs used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2453_v1.md#statement) | All forest hypotheses, pullback implication, free lift equivalence, finite outer image and individual bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2453_v1.md#argument) | Whole proof including arbitrary pairings, inverse paths, trace and logarithm limits, transport prices and heights. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, restriction, translation invariance and convexity of heights on the specified subspaces. |
| [Finding](#finding) | [C677](../../claims/Yin_C_A0677_v1.md#decision-reviewed-free-quotient) | Sufficiency of height invariance for the lifted free action on the kernel. |
| [Finding](#finding) | [C2369](../../claims/Yin_C_A2369_v1.md#decision-reviewed-flag-prices) | Price axioms, height and flag hypotheses and their circuit lower bound including rectangular outputs. |
| [Finding](#finding) | [EL10](../../literature/pdf/EL10--arxiv-v1.pdf#page=15) | Theorem 4 proof, balance equations (1)–(3), attribution and finite pairings. |
