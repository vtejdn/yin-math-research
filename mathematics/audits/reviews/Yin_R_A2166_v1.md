---
author: Yin
---

# Independent review of the window increments for one central entry

## Finding

At 2026-12-28T14:04 UTC I independently checked for Yin the entire statement and argument of [C2201 v1](../../claims/Yin_C_A2201_v1.md#decision-initial) as proposed at 2026-12-28T14:02 UTC.
I worked in a separate context outside proof development, with the fixed proposal and needed dependency texts, without prior findings or proposer discussion.
The proof passes in both stated scopes.

The overlap identity of C136 applies to the direct product with the indicated unnormalized trace.
On the closed image of the window, evaluation at height \(n\) has rank at most one since only row \(r\) can occur there.
The projection onto its kernel lies under both the global range projection and the window projection, hence under the window compression of the former.
This gives \(n\nu-d_n\le1\), including equality for \([1,z]\) since the last input in the second column must vanish and the others determine the first column.
The nonnegative tails count each \(a_h\) exactly \(h\) times, and the sum over the last half of the interval bounds \(nD_n/2\) and tends to zero.
Integrality applies both to the finite height matrix over \(J\) and to the original matrix over the product in each scope.
Two positive integer deficits would violate the sum bound, so only \(D_1\) can be nonzero and the series is a polynomial with computable coefficients.

In (4) the cyclic sector sums reduce \(t,p\).
At height \(n-1\) the distinct translated projections read \(q_\lambda u_{n-1-i}\) up to the unitary \(t^i\), with negative indices zero.
The terminal equation for \(w\) kills precisely those components, including \(i=0\) even for period one.
Every other component of \(u\) is free because the finite forward recursion gives bounded reconstruction, with zero state on the unused sector.
This checks (5) for windows shorter than, equal to or longer than a period.

The graph equations of C2189 constrain \(y\) to the initial support of \(T\) and give \(Ty=(TT^\dagger)x\).
They give surjectivity on affiliated columns, sufficient for dimension addition on each finite height list.
Over zero old variables the witness systems split by height with no extra equation at height \(n\), giving exactly \(n\kappa\).
Copies and partial sums preserve each window and the separate row \(zr-w=0\), with at most two equality uses and one term use per copy.
The first differences of the minima in (5) are \(1_{M_\lambda\ge n}\), so the coefficient at \(n=M_\lambda\) survives in (6) and the constant fiber increment cancels.

In C2196 the \(N_j\) translates partition each selected \(F_l\), and distinct \(l\) have disjoint invariant supports.
The trace product therefore gives (3) without any further factor.
The enumerable complement suffices for the first scope and right cosets preserve the window traces in \(U\).
In the unrestricted scope the empty and full domains realize both endpoints, and the prescribed delays give ratios exceeding \(2^{l+2}\).

Canonical first halts and positive answer witnesses ensure uniqueness in each even row of the graph, with errors in negative answers enumerable.
Thus membership is decidable in \(0'\) and the domain is enumerable in \(0'\), coding \(0''\) exactly on even positions.
This excludes dyadic ambiguity, so approximations recover each digit by strict comparisons and the geometric tail gives the converse reduction.
Truncating in \(l\) computes each increase in \(0'\), and the bound \(1/(2N_h)\) controls all omitted columns \(j\ge h\) for the deficits.
An empty column is a \(\Pi^0_2\) condition, complete by the odd columns testing enumeration of every integer.
Any halt at time \(m\) on input \(h\) forces \(N_jD_{N_j}\ge 2^{-2h-2}\), twice the tolerance at \(k=2h+3\), with \(N_j\ge j\ge m\).
Either cutoff bounds the simulation with \(0'\).
In particular there is a positive increase beyond height two and no \(0'\)-computable rate.
A finite second moment would bound \(nD_n\) by an integer multiple of \(1/n\), contradicting that rate obstruction.
The infinite second moment makes the second Euler derivative unbounded radially at every dyadic root of unity by positivity of the eventual tail.
Their density excludes continuation through any arc.

The cited project inputs cover the uses checked here, including the universal deletion equivalence only in the second scope.
I found no missing source input in the new deduction.
This review accepts the declared dependencies at their interfaces and does not re-audit their proofs, external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2201 statement](../../claims/Yin_C_A2201_v1.md#statement) | All bounds, equivalences, prescriptions and simultaneous conclusions in both scopes. |
| [Finding](#finding) | [C2201 argument](../../claims/Yin_C_A2201_v1.md#argument) | Whole proof from the window compression to the natural boundary. |
| [Finding](#finding) | [C136](../../claims/Yin_C_A0136_v1.md#decision-interval-increments) | Overlap formula and its limit. |
| [Finding](#finding) | [C2174](../../claims/Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Group scopes and universal embedding. |
| [Finding](#finding) | [C2196](../../claims/Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Period projections, selection by the graph and complete predicate. |
| [Finding](#finding) | [C2189](../../claims/Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Affiliated graph equations and sparse copies. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal deletion in the unrestricted torsion-free scope. |
