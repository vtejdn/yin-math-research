---
author: Yin
---

# Independent review of the sparse limit for nested Moore–Penrose expressions

## Finding

At 2026-12-27T19:14 UTC an isolated agent for Yin reviewed the complete [candidate of 2026-12-27T19:05](../../claims/Yin_C_F0802_v1.md#decision-nested-sparse-candidate).
The reviewer took no part in development and received the fixed candidate, its specified inputs and the review scope without development discussion or prior findings.

**The proof establishes both displayed models and the more general sufficient condition**, including the almost sure, mean and centered potential conclusions for every cross-size coupling.
I found no gap requiring repair.
I checked the application of the fixed results below, taking their established conclusions as inputs.
Their underlying proofs and literature are outside this review.
The direct sources cover the ingredients used here.
This finding addresses the specified singular evaluations in Axis B and leaves the broader Task and eventual ordinary invertibility undecided.

### The two evaluations

For a rectangular node with output and input channel orders \(u,v\), site conjugation acts on the left by \(I_u\otimes D\) and on the right by \(I_v\otimes D^*\) for the common diagonal unitary \(D\).
The Penrose equations exchange these two channel orders under inversion, so induction gives unitary conjugacy at the square output.
The change preserves independence, entry moduli and centered second absolute moments.
One can add the independent auxiliary letters in the resulting coordinates.

In the completion, the auxiliary rows map the original kernel onto the added row space, while the auxiliary columns inject into the quotient by the original range.
Consequently the original graph equations can be solved with the added rows imposed, and the added column variables vanish in every solution.
This explains why the minimum norm solution gives the same output even at finite rank drops.
The fixed-size assertion is for each fixed original tuple with a probability-one set of auxiliary values that may depend on it.
Measurability of finite pseudoinversion follows, for example, by taking the limit of \((A^*A+\varepsilon I)^{-1}A^*\) as \(\varepsilon\downarrow0\).
Independence, integration and countable intersection give equality through all sufficiently large sizes.
At the free tuple the completed denominator is injective and its affiliated inverse gives the original nested output.
Enlarging the semicircular family preserves the original generated tracial algebra and hence its support projections and affiliated reciprocals.

### The joint rank and the graph

The end blocks in the completion have the row and column spaces specified in the flag construction.
The added rows act only on \(S\), and the added columns have range in \(S'\).
The identities \(C_0 S=0\) and \(I_{S'}^*B_0=0\) permit the shift and the output channels to be inserted in the middle.
Refining that middle leaves every auxiliary coefficient supported entirely on strict diagonal copies.
The outer \(Q^*\) groups use reversed adjoint flags.
The couplings between the three groups are drift terms.

For a basis of auxiliary directions let \(Z_l\) denote the corresponding channel maps on the full tuple.
In these coordinates the image of the horizontal concatenation is
\[
  \sum_l\operatorname{ran} Z_l
       =\bigoplus_\alpha \left(\sum_l\operatorname{ran} Z_l^\alpha\right).
\]
Indeed each input to each map can be chosen independently on every diagonal copy.
This proves (F) even for proportional coefficients and repeated types.
Reversing the flags after transposition leaves the same block support, so the image argument applies afresh to the transposed maps.
Multiplying each transposed coefficient by its sign and adjoining this second tuple as a direct summand preserve the decomposition.
Invertible flag-preserving basis changes preserve both ranks in (F).
This checks the full concatenations without assuming that horizontal ranks in opposite orientations agree.
An empty auxiliary list gives rank zero on both sides.

For the coordinate subspace of the auxiliary letters, either ordered entry list lies outside that subspace precisely when an active original coordinate is nonzero.
Hermitian symmetry gives the same edges in both orders.
Discarding inactive original letters can only shrink the prescribed graph.
No mean subtraction is removed from an original entry.
All new diagonals vanish, so the prescribed exceptional sites cover the required ones.
The fixed-depth hypothesis covers the stabilization index for each required tuple, and a finite partition by deterministic sign choices suffices.

### Orientation and sampling

The individual real and imaginary auxiliary letters have signs \(+1,-1\), respectively.
The neighborhood test includes all nonzero diagonals of negative-sign letters and implies their exceptional count is \(o(n)\).
In the other option every new letter has vanishing off-diagonal second complex moment.
For any signed equivalence to a transpose the active sets agree, since invertible two-sided changes preserve the zero coefficients.
On a noisy pair this common set is nonempty.
Each defect is nonnegative by \(n|\mathbb E W_{j,ih}^2|\le1\), so the sum dominates the uniform bound from any single active letter, including for noisy constant types.
Each nonconstant type admits a mark since an invertible drift alone is equivalent to a constant tuple.
Signed partners admit the same mark, and the empty nonconstant list needs no marks.

Both auxiliary choices have independent centered strict upper entries of second absolute moment \(1/n\) with bounded raw components.
They preserve (L-off) and (D-trunc).
One real coordinate of each law bounds the small-ball probability by \(O(\sqrt n e^{-v_n})=O(n^{-7/2})\).
Thus the auxiliary contribution to each per-letter test is \((n-1)\lambda_n/n\) with the original sequences and exceptional columns.
The letters omitted from propagation still satisfy the concentration requirement.

For both displayed laws each strict upper entry is centered with second absolute moment \(1/n\), and its modulus is at most \(d_n^{-1/2}\).
Two phases give the exact signs, while four phases give zero pseudovariance.
At most one atom lies in a ball of radius \(n^{-4}\) for large \(n\), and the largest mass is at most \(\max(1-p,p/2)\) for \(p=p_{j,ih}\).
The complement therefore has mass at least \(p/2\), including at \(p=1\).

Below \(8\log n\), one has \(d_n/8\le\lambda_n\le d_n/2\), so \(t_n=\sqrt{\lambda_n}\) diverges and is \(o(\lambda_n)\).
Every pair attains the cap, and the expected incident count across the fixed original letters is \(O(d_n)\).
Its logarithmic growth is \(o(t_n)\), giving the simultaneous neighborhood bound at each fixed depth by the independent crossing-edge estimate.
At and above the threshold, the complement mass for each original or auxiliary strict upper entry is at least \(4\log n/n\) eventually.
The comparison ratio is \(4>2\), the diagonals vanish and both regimes satisfy \((v_n+\log n)\log n=o(n/(\log n)^6)\).

The two deterministic ranges give the same free limit.
The exact output identity transfers the empirical probabilities with algebraic weights \(1/(mn)\) and the potentials with their respective unit disk averages.
Their limiting free trace is normalized on the \(m\) output channels.
The convergence event on the enlarged space thus yields a probability-one event for the original arrays.
Equality of the observables for each sufficiently large size transfers the means and all stated disk error moments as well.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sparse limit](../../claims/Yin_C_F0802_v1.md#statement) | Both phase models, nested rectangular inverses, all sizes, coupling, trace and all convergence modes. |
| [Finding](#finding) | [General inputs](../../claims/Yin_C_F0802_v1.md#general) | Signs or per-letter separation, concentration and the original graph with diagonal exceptions. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_F0802_v1.md#argument) | Entire completion, orientation, full rank and propagation argument and projection to the original experiment. |
| [Finding](#finding) | [Degree ranges](../../claims/Yin_C_F0802_v1.md#rates) | Both deterministic ranges, atom bounds, graph growth and recombination. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations, output measure and trace convention. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, qualitative conditions and arbitrary cross-size coupling. |
| [Finding](#finding) | [Sparse tests](../../claims/Yin_C_F0800_v1.md#conditions) | Common parameters, cap, diagonal exceptions and neighborhoods. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_F0798_v1.md#statement) | Exact finite equality at rank drops and injective free denominator. |
| [Finding](#finding) | [Complex choice](../../claims/Yin_C_F0798_v1.md#complex) | Two real directions, density and vanishing pseudovariance. |
| [Finding](#finding) | [Affine comparison](../../claims/Yin_C_F0659_v1.md#statement) | Both orientations, marks, all noisy types, large-degree assumptions and conclusions. |
| [Finding](#finding) | [Subspace criterion](../../claims/Yin_C_F0801_v1.md#criterion) | Ordered lists, fixed depth and conclusion on the enlarged tuple. |
| [Finding](#finding) | [Rank test](../../claims/Yin_C_F0801_v1.md#rank) | Horizontal rank over every strict copy on each full tuple. |
| [Finding](#finding) | [Auxiliary blocks](../../claims/Yin_C_F0798_v1.md#flags) | Strict end groups, middle refinement and support under adjoints and signed transposes. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0799_v1.md#argument) | Free tracial identification, independent extension and exact-output transfer. |
| [Finding](#finding) | [Neighborhood estimate](../../claims/Yin_C_F0800_v1.md#graph) | Expected degree and simultaneous growth for arbitrary exceptional sets. |
