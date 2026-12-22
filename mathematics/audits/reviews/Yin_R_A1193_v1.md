---
author: Yin
---
# Independent review of the two graph estimates for the binary counter

## Finding

At 2026-12-22T05:56 UTC I found that the [argument of C1242 v1](../../claims/Yin_C_A1242_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1242_v1.md#statement), including (1)–(6), at Git blob `d138acaef8a6b3aa2f907e6154d898b828d63140`.
I read the fixed polynomial as using the specified dyadic coefficients, with the chosen central compression included in the fixed group ring data.
I make no Task completion assessment.

I reviewed the proof for Yin in an isolated Codex context outside its development and repair.
I received the fixed input, scope and applicable requirements without proposer discussion or defenses.
I formed my initial findings from the mathematics and declared inputs before consulting assessment decisions and earlier project reviews.

### Realization and singular counts

In C1237 each labelled forward step has the same initial and final projections as the unlabelled step.
The label accumulated before returning to the anchor records the \(y\)-digits at exactly the sites passed by the carry.
The binary value, length and list index distinguish strings even with initial zeros.
The commutator therefore detects precisely the all-ones value of the selected first \(k\) digits.
The position projections cover \(e\) by the almost sure prefix condition, and the independent central compression multiplies their traces by its trace.
The compression commutes with the coefficients, so a completed factor in (7) or its adjoint preserves the compressed corner.

For each monomial the pivot has diagonal \(D_i\) and superdiagonal \(-C_i'\).
Back substitution from \(v_m\) down to \(v_1\) gives the monomial with a plus sign in \(X_0-CA^{-1}B\).
The two triangular multipliers in C12 (18) reduce the bordered matrix to \(X\oplus A\), giving both directions of invertibility and the two factors in (2) in the stated order.
Terms without inverses require no auxiliary coordinates.
All matrix entries before inversion use fixed dyadic words, since the list label is a marking.

Cutting a chain of \(m\) sites into segments of length at most \(\lfloor e^h\rfloor\) costs at most \(m/\lfloor e^h\rfloor\) in summed rank.
The inverse norm on each segment is at most \(\lfloor e^h\rfloor\).
This verifies the strict count in C1237 (10) for the three required steps, including unitary labels.
Polar decomposition gives the corresponding upper count for inverses and adjoints.
Under closed products a discarded factor bounds the rank of the resulting term by initial and final support comparison.
Thus truncating the finitely many occurrences at \(e^{\epsilon t}\) costs exponentially small rank, while the retained norm is below \(e^t\) for small fixed \(\epsilon\) and large \(t\).
The high spectral projection intersects the kernel of the difference trivially, proving (3) with the summed trace.

### Intermediate positions and the common cut

The anchor excludes a predecessor for the first forward chain.
After \(j\) initial ones, the projection keeps only its last position, and the flip creates a current one with exactly \(j\) preceding zeros before the anchor.
That is a start for \(R\).
In reverse, \(R^*\) starts immediately to the right of the anchor and crosses the initial zeros.
Only the first one survives the flip followed by \(\pi_{0,0}\), leaving a current zero at which the chain for \(A_1^*\) starts.
It crosses the same number of preceding zeros.
In each case a chain position determines the start by unique backward moves and hence determines the run length at that start.
The ranges for distinct lengths or positions are orthogonal, also with the labels, giving squared cost \(j+1\) for either intermediate inverse, including \(j=0\).

Separate auxiliary coordinates make each auxiliary row of the first graph a suffix of a monomial and each auxiliary row of the second graph, up to sign, a suffix of its adjoint.
Before the unfinished factor these words only translate the input bits by a bounded integer or act by bounded operators commuting with the bit tests.
Thus (8) uses a fixed finite set of translates for both graphs.
On bounded cuts the finite chain sums act on the actual vectors.
Convergence in the weighted norm makes the images of the cut vectors Cauchy, so closedness gives (8) on the finite form domain.

Translation permutes residues at every depth.
The union bound on the translated runs costs \(O(2^{-t})\) in trace, giving (4) with the same cut on every coordinate.
For each sign and translation, exactly \(\ell 2^{-h}\) residues have the prescribed first \(h\) digits for \(1\le h\le k\).
Only one residue can contribute beyond \(k\), at cost at most \(t\) on the cut.
This proves (5) uniformly in the length distribution.
The bound on \(P_{\ell,i}WQ_\ell\) contributes \(b_\ell^2/\ell\) in squared norm, and orthogonality of the inputs gives (6) after summing, also over any subset of lengths.

### Evidence and sources

Restoring the initial selector in C1237 and omitting the appended decision reproduced the blob inspected in [R1189](Yin_R_A1189_v1.md#finding).
I checked that review on the counter and truncation steps and compared [R38](Yin_R_A0038_v1.md#whole-argument-finding) with the constant coefficient recursion in C12.
Only the algebraic block identities are used here.
I accept the [finite trace and affiliated inverse conventions](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) and checked the [closed product rank argument](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) at their recorded scope.
I found no unresolved source use and did not re-audit original literature proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1242_v1.md#statement) | Counter data, central compression, fixed dyadic realization, estimates (1)–(6) and uniformity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1242_v1.md#argument) | Whole argument including both intermediate inverse costs in (7), the adjoint, domains in (8), the common cut and position averages. |
| [Finding](#finding) | [C1237](../../claims/Yin_C_A1237_v1.md#decision-reviewed-critical-tails) | Counter, prefix test and interval projections (3)–(5), chains and inverse truncation (10) for the indicated steps. |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant coefficient triangular product and Schur inverse in (13)–(19) for actual affiliated units. |
