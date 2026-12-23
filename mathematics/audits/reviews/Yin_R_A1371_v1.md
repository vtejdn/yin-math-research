---
author: Yin
---
# Independent review of the positive singular tail after erasures on a tree

## Finding

At 2026-12-23T13:30 UTC I found that the full argument of [C1417 v1 through its initial decision](../../claims/Yin_C_A1417_v1.md#decision-initial) establishes both estimates, the kernel description, the repetition bound and both equivalences.
I reviewed the proposal for Yin in an isolated agent context outside proof development.
I received the fixed proposal, its mathematical prerequisites and the applicable rules without proposer discussion, defenses or previous reviews of this submission.
I checked the proposed argument and the invoked mathematical interfaces before consulting the findings on those prerequisites.

### Trace and tree

Right translation by \(h^{-1}\) takes a pair of sites \((1,h)\) to \((h^{-1},1)\) and preserves the sample law.
Summing over \(h\) and both type indices therefore exchanges incoming and outgoing nonnegative quantities.
Applied to squared matrix entries, this yields the rectangular trace identity.
The finite sum of root vector states on the direct integral is normal, and vanishing of the expected squared root columns forces all columns to vanish almost surely by countability.

The adjacency form estimate gives weight \(4/\sqrt3\) at the root and \(3/\sqrt3+\sqrt3\) elsewhere.
Thus the boundary has full range and its kernel has trace one in the two edge types.
The two summands of \(B^*B\) act on separate factors.
On that kernel the singular law is exactly the original law with its summed trace, while the other summand contributes at most \(n\log(1/\sqrt c)\) to the distance.
Injectivity excludes an atom at zero on the first summand even when the spectrum accumulates there.
The bound \(\sqrt{r^2+8}\le L\) works for both \(B\) and \(M\).

### Components and the kernel

Each column meets at most \(r+4\) equations, each involving at most \(r+4\) columns.
A component of size at least \(l\) contains a connected set of exactly \(l\) locations through the given location, even if the component is infinite.
The traversal count in (3) and independence give
\[
   \mathbb E N_x^2\le q\sum_{l\ge1}(2l-1)2^{1-l}=6q.
\]
Countability gives simultaneous finiteness almost surely.
The disjoint row supports of distinct components make the kernel of \(M_Q\) on \(Q\) their orthogonal sum.

Injectivity of \(T\) first forces the vertex sum of \(v\) to vanish.
Solving the finite boundary equation then forces \(T\xi=u\) by leaf removal.
Injectivity again ensures that every tree edge used by \(\xi\) occurs in \(u\).
At each group coordinate and input type, the sum on one side of a cut uses at most \(l\) vertex entries, and at most \(l\) edges contribute.
This yields (4) without any bound on path lengths or on the inverse of \(T\).

The projection \(E\delta_x\) has norm at most one and lies in the actual range of \(Z\) by this construction.
Thus spectral truncation on the \(3n\) root vectors gives \(\mathrm t|Z^\dagger|^2\le18nq\).
Integral vectors span each finite kernel by rational elimination, and the path construction preserves integrality.
Their primitives form a countable family with measurable membership and equivariant closed span.
Both this span and \(K\) map injectively with dense image in \(E\), so their nested projections have equal trace and coincide almost surely.
This avoids assuming continuity of the inverse on a dense range.
For example, with \(T=1\), erasing the three entries of a single edge column puts its basis vector in the kernel with probability \(q^3\).
At \(q=0\) the kernel is zero.

### Logarithmic comparison

On each finite component, the sum of squares of all minors of order equal to the rank is the product of squared positive singular values, including the empty product in rank zero.
Integrality gives a lower bound of one, so the negative logarithmic cost is at most \(l\log L\).
The exchange of nonnegative sums above applies to redistribution over the component, proving (6) even before integrability is known.

In the affiliated algebra, \(M_Q^\dagger M_Q=Q-E\) and \(ZZ^\dagger=E\).
Thus \(MB=0\) gives \(RA=(Q-E)B\), while \(ZH=EB(1-K)\) accounts for the remaining off-diagonal block.
The supports give \(R^2=H^2=0\), verifying (7) with invertible multipliers.
For (8), on the spectral space of \(|D|\) up to \(e^s/2\) the norm of \(1\pm D\) is at most \(1+e^s/2\le e^s\) for \(s\ge\log2\).
At smaller nonnegative levels the kernel of \(D\) suffices.
The inverse exchanges negative and positive logarithms by polar decomposition.

The ranks of \(M_Q^\dagger\) and \(Z^\dagger\) are at most \(3nq\).
Multiplication by the bounded factors therefore gives
\[
   \mathrm t\log^+|R|\le6nq\log L,\qquad
   \mathrm t\log^+|H|\le(18+3\log L)nq.
\]
Both \(B\) and \(B_0\) have rank \(2n\), so their positive lower tail difference is the negative of their strict upper tail difference.
Equation (3) of C1192 controls the latter in logarithmic integral without any moment assumption on \(B\).
The direct sum in \(B_0\) adds to \(b_A\) only the tail of \(Z\), of integral at most \(18nq\).
Together these checks allow \(C_r=54+12\log2+18\log L\) in (2).

### Repetitions and scope of the tests

Survival of each row depends on a disjoint set of trials, with failure probability \(q^m\).
The repeated Gram form lies between the collapsed form and \(m\) times that form, with identical kernel.
At each positive singular value the shift in the logarithmic threshold costs at most \(\log\sqrt m\) in integrated indicators.
Integrating against mass at most \(2n\) proves the extra \(n\log m\) by Tonelli, even for an infinite negative logarithmic moment.
For fixed \(q<1\), bounded \(r\) bounds \(m\), including \(m=1\) at \(q=0\).

The positive logarithmic parts are uniformly bounded by the norm and width bounds.
Part 1 of C1397 at \(k=1\) includes an injective Gram test inside the proposed injective class, and right cosets preserve the deterministic law on restriction to the countable support subgroup.
Part 3 gives the unconditional single-group reduction for the uniform question, including the alternative of rank failure.
These are equivalences for the expected measure, leaving the [torsion-free questions](../../tasks/Yin_T_A0006_v2.md#contract) open.
They give neither a single-group reduction for general individual finiteness nor an integral realization of the random erasures.

### Sources and limits

I found no missing source input at the stated scope.
I checked the [affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004) and [support and rank identities](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) for finite tracial algebras.
The tree bound agrees with the [recorded free adjacency law](../literature/Miy26/Yin_U003.md#miy26-u003) at \(d=2\) in the discussion of Remark 3.6 and is proved directly here.
I used [R1143](Yin_R_A1143_v1.md#finding) and [R1352](Yin_R_A1352_v1.md#finding) at the invoked scopes after checking the relevant arguments.
I did not re-audit all transitive prerequisites or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1417_v1.md#statement) | Both bounds, almost sure integral generation, repetitions and the two torsion-free tests with the single-group restriction for uniformity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1417_v1.md#argument) | Whole proof including the expected trace, tree summands, finite primitives, inverse moments, affiliated factorization, tail comparison and transfer. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Equation (3) for rectangular affiliated matrices, equal-rank tails and the absence of a moment hypothesis. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Parts 1 and 3 at trivial finite subgroup for individual and uniform injective testing, including the unconditional uniform test on one group. |
