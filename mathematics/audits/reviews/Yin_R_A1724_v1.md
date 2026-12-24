---
author: Yin
---

# Independent review of the determinant and rank tests above \(3/\sqrt2\)

## Finding

At 2026-12-24T20:19 UTC I checked the full [C1764 v1 proposal](../../claims/Yin_C_A1764_v1.md#decision-initial) dated 2026-12-24T20:17 UTC.
I was an isolated reviewing agent outside proof development.
I formed my findings from the fixed proposal and its mathematical prerequisites without proposer discussion, defenses or prior findings on this submission.
I then checked the existing reviews of the prerequisites at the scopes used below.
The construction, bounds and all three testing assertions pass.

### Incidences and connectivity

The doubled spanning tree gives at least two occurrences at every type even for the empty input list and for \(m=n=1\).
A column of length \(p\) uses \(p-1\) copy equations with \(2(p-1)\) incidences.
A row of length \(q\) uses \(q-1\) sum equations and the original output, with \(2+3(q-2)+2=3q-2\) incidences including the terms.
This gives \(2s-m-n\) auxiliary pairs and \(5s-2m-2n\) edges.
The two ends of each copy chain have degree two including their designated uses.
The internal copies have degree three, and every sum variable occurs twice.
The row counts also give the claimed degrees at \(q=2\).

Contracting the identity trees and the added identity connections joins every original type at each group coordinate.
An occurrence then permits passage from \(x\) to \(gx\) and its reverse, so generation suffices for connectivity.
For a signed label \(\epsilon g\), choosing \((-1)^{r_e}=\epsilon\) leaves \(g\) at the row end and identities elsewhere.
Each lifted path has the original transport and every new vertex lies on such a path.
Distinct interiors ensure simplicity, and branch-to-branch travel and cycles require respectively at least one and two complete paths.
At most \(5s(r+1)\) further pairs are needed.

### Elimination and estimates

The two diagonal inverse blocks of \(K\) have norms at most \(s\) by partial summation.
The intervening signed partial permutation has norm at most one since each new copy has only one designated use.
Block inversion therefore gives \(\|K^{-1}\|\le s+s^2\), and the row and column degree bounds give \(\|U\|,\|V\|\le3\).
Solving first for copies and then for sums recovers exactly the signed list in the Schur complement, including the zero contribution of every added pair.
All these operations and their inverses use entries in \(\mathbb ZG\).
For fixed \(s,r\) there are only finitely many chain patterns with formal letters, and evaluation cannot increase the absolute coefficient sums of the changes or their inverses.

The invertible pivot meets all hypotheses of [C482 (4)](../../claims/Yin_C_A0482_v1.md#positive-singular-values-under-elimination).
The graph over the original spectral space through \(t\) has unchanged dimension and output \((Bx,0)\), and at zero gives exactly the kernel.
This checks the comparison including atoms as in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding).
Since \(A\) is equivalent to \(B\oplus K\), it has the same two nullities as \(B\) and its rank exceeds that of \(B\) by the size of \(K\).

In the [change of metric](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) used by [C1763](../../claims/Yin_C_A1763_v1.md#elimination-and-mass), the right shear preserves the range and its inverse lifts the kernel by \(-K^{-1}V\).
The inverse adjoint of the left shear lifts the adjoint kernel by \(-(UK^{-1})^*\).
The pivot and both shears have logarithm zero by unit triangularity.
Zero padding contributes identity metrics, so the rectangular calculation uses the same inherited traces.
Each graph metric is the compression of \(I+F^*F\) with \(\|F\|\le3(s+s^2)\).
Half the sum of the traces of the two logarithms thus gives the first factor inside the logarithm in (2).
The path metrics contribute the second factor since \(\sum_{e\sim v}r_e\le3(r+1)\) at each old vertex \(v\).
Both corrections are finite and nonnegative even at negative divergence, and both vanish at square injectivity.

The subdivision also preserves the two nullities and increases the positive count weakly by C1763 (2).
In its norm proof the excess of the neighbor weight over \(1/\sqrt2\) is \(2^{-r_e}/(2(1+2^{-r_e-1/2}))\).
At most three neighbors contribute, giving (1) in every unitary representation because the quadratic form comparison uses only unitarity.
These applications agree with [R1723](Yin_R_A1723_v1.md#finding) for C1763 (1)–(3).

### Testing and source scope

One choice of \(r\) achieves the strict full norm bound and both girth and distance requirements independently of the labels.
For size and coefficient bounds one may take a list of length equal to the absolute coefficient sum and bound the two nullities by \(n,m\).
For a template the formal list instead stays fixed across all evaluations.
In both cases the logarithmic loss is uniformly bounded, and the restricted output has at most three terms per row.
Subtracting this loss from a common lower bound for the possible outputs proves the claimed transfer.
Inclusion gives the converse.

Square padding preserves rank, and scaling by a nonzero scalar also preserves it.
For \(0<\rho\le1\), phases with arguments \(\alpha\pm\arccos(\rho/2)\) sum to \(\rho e^{i\alpha}\).
The subdivision only modifies phases by signs, so the same degree and norm estimates apply.
For the integral tests across groups, [C779 (1)–(2)](../../claims/Yin_C_A0779_v1.md#a-single-direct-power) and [R731](Yin_R_A0731_v1.md#finding) allow \(L=1\) without a conjugacy class hypothesis.
Contraposition yields an integral failure on a finite direct power, which preserves torsion-freeness and finite presentability when required.
In the unrestricted torsion-free class the support subgroup preserves rank by the regular action on right cosets with the trace taken at the identity.
In the finitely presented class the whole power already has a finite generating list.
Adding canceling pairs for generators therefore imposes the connected cover in both cases.

The cited project results cover the substantive inputs at these scopes.
I found no missing source for the deductions in C1764.
This review accepts the prerequisites at their stated interfaces and does not reassess their entire ancestry or certify completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1764_v1.md#statement) | Entire construction, (1)–(2), both nullities, positive counts and all three testing consequences including connected covers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1764_v1.md#argument) | Full proof including incidence and size counts, elimination, kernel metrics, subdivision, uniformity, phases and class restrictions. |
| [Finding](#finding) | [C1763](../../claims/Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Path signs, geometry, representation bound, kernel metrics and transfers (1)–(3). |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Graph comparison (4) with invertible pivot. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Torsion-free specialization of the single direct power implication (1)–(2). |
