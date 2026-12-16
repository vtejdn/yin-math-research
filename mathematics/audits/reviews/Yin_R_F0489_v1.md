---
author: Yin
---

# Independent review of path expansions with local linear systems

## Finding

At 2026-12-16T00:05 UTC an isolated agent independent of proof development checked the full argument of [Yin_C_F0485_v1](../../claims/Yin_C_F0485_v1.md#statement) at its [candidate decision](../../claims/Yin_C_F0485_v1.md#decision-local-candidate).
The reviewer formed the mathematical findings from the candidate, the earlier ordinary expansion and the two Task contracts before consulting any prior review conclusions.
No development discussion, proposer defense or earlier verdict supplied a proof step.
The identity and estimates (2)–(4) hold under the stated rules, with the norm bound \(C_0\) understood to be positive as required by (1).

### Expansion and regularity

Fix the diagonal data throughout the conditional argument.
The ordinary row kills every previously used incident color, and each projected local row kills every unselected used term there.
The selected terms are on the left in \(D_S\), whose left inverse recovers the requested block for every assignment of the selected entries.
Hence only unused edges continue a branch, even if the departure site changes.
Each new destination either increases the vertex count by one or uses a return.
Thus \(\ell+1-h\le n\), and the bound on \(h\) gives a finite substitution proving (2).
Stopping immediately or taking a residual at the root also covers length zero and \(n=1\).

For \(L=D_S\), the identities \(JJ^*=(L^*L)^{-1}\) and \(LJ=I-\Pi\) give both displayed differentiation formulas by the product rule.
In particular \(LJJ^*=J^*\) removes the potentially unbounded factor \(L\) in \(\partial\Pi\).
The bounds \(\|J\|\le C_0\) and \(\|\Pi\|\le1\) and the bounded constant first derivatives of \(L\) close the induction at every fixed order.
At most \(b\) local systems, including any terminal local residual, expose at most \(db^3\) distinct colored edges.
Differentiating their factors leaves all ordinary continuation norms in \(a_\sigma\) intact.
The fixed block dimensions suffice to pass from operator to Hilbert–Schmidt norm for the one output block.

### Conditional integration and multiplicity

Each edge is one complex variable, with conjugation fixed by orientation.
The coordinate averages commute under the conditional product law.
After the projections, a variable present in just one remaining set has zero mean there with all other variables fixed, giving orthogonality.
For the \(u\) integrated variables, each term lost in replacing the coefficient by its mixed difference omits dependence on at least one of them and vanishes against that centered entry.
The uniform derivative bound holds on the whole product of segments to zero by (1).
It supplies one extra absolute entry per integrated variable, so the integral costs \(C a_\sigma n^{-u}\) times the remaining absolute entries.
Squaring and averaging costs \(n^{-(\ell-u)}\) for those entries, giving (5) after the remaining contractions.
Neither separate independence of real and imaginary parts nor moments above two enter.

With the root known, every vertex missing from the remaining edge endpoints and root needs a distinct deleted edge toward the known vertices in a spanning forest.
This costs at most \(n^u\) for their labels, with polynomially many endpoint and color choices for bounded \(u\).
For \(\ell>0\), cutting at local departures gives at most \(b+1\) trails.
If \(r\) vertices have degree one, the total excess above two at higher degrees is \(2h-2+r\le4b\), so the sum of those higher degrees is at most \(12b\).
Their incident orders, the trail starts and the first choices suffice even for parallel colored edges, since arrival at a degree-two vertex forces any continuation in the same trail.
Local positions and departure labels cost only a polynomial in \(1+\ell\).
Consequently Cauchy–Schwarz within each fixed root and remaining set cancels exactly the extra power \(n^{-u}\) in (5).

For a fixed ordered vertex list, return instructions and local positions and departures, summation over colors costs at most \(d^k\rho^{\ell-k}\) up to a constant for terminal choices, where \(k\le b\) counts local continuations.
This follows by bounding the sum over children at each ordinary node uniformly in its history.
Counting the distinct labels contributes at most \(n^{\ell+1-h}\), which proves (3).
After marking \(q\) distinct positions, independence of exceptional membership bounds the sum of their joint probabilities by \(\Lambda^q\) even for unequal site laws.
This step is unconditional and applies after the uniform color bound, so diagonal-dependent choices introduce no bias.
There are no such terms if fewer than \(q\) sites occur.
The square roots of the length bounds are summable by \(0<\rho<1\), giving (4) and, with \(q=0\) and at most \(b+1\) return counts, the asserted estimate for \(T\).

### Sources and scope

The earlier trail argument supplies the ordinary comparison, and all estimates for the new expansion are derived locally.
The differentiation and finite coordinate projection calculations require no additional external theorem.
Both Task models provide the conditional entry normalization, but applications must still supply admissible expansion rules and any required control of the stopped terms.
This finding covers neither a determinant limit nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0485_v1.md#statement) | Both rules, uniform bound (1), formal selections, identity (2), estimates (3)–(4) and the bound for \(T\). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0485_v1.md#proof) | Exact expansion, finite length, derivatives of the left inverse and uniform bounds for the coefficient products. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0485_v1.md#center) | Conditional projections, mixed differences, orthogonality and the second moment in (5). |
| [Finding](#finding) | [Counting](../../claims/Yin_C_F0485_v1.md#count) | Restoration of deleted edges, trail multiplicity, adaptive color sums, exceptional labels and summation in mean square. |
| [Finding](#finding) | [Ordinary steps](../../claims/Yin_C_F0483_v1.md#proof) | Comparison with the earlier stopped expansion and trail count only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, Hermitian reflection and strict upper normalization shared by both Tasks. |
| [Finding](#finding) | [Pencil questions](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Scope of the intended application only. |
| [Finding](#finding) | [Polynomial questions](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scope of the intended scalar application only. |
